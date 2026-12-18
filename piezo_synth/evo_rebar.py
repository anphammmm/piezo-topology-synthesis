"""The human bar of a wider class: every human circuit that fits the arena's class, each sized inside the class
with the AI's CMA-ES budget, on the device models fitted by an earlier calibration (reused, not refitted).

Runs LTspice: only as a Panda job, e.g.
    python3 -u -m piezo_synth.evo_rebar --arena yue2024_wide \\
        --calibration runs/evo/yue2024-s1/calibration.json --out runs/evo/wide-bar
then evolve with  python3 -u -m piezo_synth.evo_run --arena yue2024_wide --calibration runs/evo/wide-bar/calibration.json ...
Writes calibration.json (the source's fitted values and passed flag, a new human_bar) in --out.
"""
import argparse
import json
import math
from pathlib import Path
from typing import Callable, Dict, Optional, Sequence

from .evo_arena import Arena, ColdStartConfig, apply_calibration, arena
from .evo_genome import Genome, genome_hash, hardware, parse_genome, to_dict, validate_genome

SSHI_L = (120e-6, 250e-6, 500e-6, 1e-3, 2e-3)
SSHC_K = (2, 4, 8)


def class_humans(a: Arena) -> Dict[str, Genome]:
    """Human circuits inside a's class: the SSHI at each inductance of SSHI_L, the SSHC with SSHC_K capacitors,
    all published circuits encoded from papers (both 417-token core and v2-DSL extended champions), and the classic
    topologies (series SSHI, SECE, doubler, FBR)."""
    from .core_data import value_key
    from .core_library import all_published_circuits, sshc_multi
    from .evo_humans import KNOWN_TOPOLOGIES, fbr, sshi
    cands: Dict[str, Genome] = {"fbr": fbr(a)}
    for l_h in SSHI_L:
        g = sshi(a, l_h)
        cands[g.name] = g
    for k in SSHC_K:
        g = sshc_multi(k, a.cp_f)
        cands[g.name] = g
    for k, g in all_published_circuits().items():   # before the classic list: a circuit in both keeps its paper's name
        cands.setdefault(k, g)
    for k, g in KNOWN_TOPOLOGIES.items():
        cands.setdefault(f"known-{k}", g)
    out: Dict[str, Genome] = {}
    seen = set()
    for k, g in cands.items():                  # first name wins for a circuit listed twice (FBR, P-SSHI)
        h = genome_hash(g) + ":" + value_key(g)   # structure and value bins: SSHIs at other inductors stay
                                                  # (not core_hash: it takes seconds on an 8-capacitor SSHC)
        if h not in seen and not validate_genome(g, a.limits):
            seen.add(h)
            out[k] = g
    return out


def _finite(x: Optional[float]) -> Optional[float]:
    return None if x is None or not math.isfinite(float(x)) else round(float(x), 6)


def _cs_dict(cs) -> dict:
    return {
        "passed": bool(cs.ok and cs.started and cs.feasible),
        "ok": bool(cs.ok),
        "started": bool(cs.started),
        "feasible": bool(cs.feasible),
        "t_uvlo_s": _finite(cs.t_uvlo_s),
        "t_target_s": _finite(cs.t_target_s),
        "vout_max": _finite(cs.vout_max),
        "vout_end": _finite(cs.vout_end),
        "vmax_cs": _finite(cs.vmax_cs),
        "error": cs.error,
    }


def _rebar_coldstart(hb: dict, a: Arena, sim, budget: int, seed: int, auto_repair: bool) -> None:
    """Evaluate Phase-1 cold-start on every working human circuit, optionally repairing non-starters."""
    from .evo_eval import evaluate_coldstart, evaluate_genome
    from .evo_sizing import adaptive_sizing_budget, default_v_margin, size_genome
    from .evo_specialists import attach_coldstart_candidates

    cs_cfg = a.coldstart or ColdStartConfig()
    hb["bar_raw"] = hb["bar"]
    hb["best_raw"] = hb["best"]
    hb["genome_raw"] = hb["genome"]
    cs_circuits: Dict[str, dict] = {}
    v_marg = default_v_margin(a) if (int(budget) >= 100 and a.coldstart is not None) else 0.0

    for k, c in hb["circuits"].items():
        if c.get("g_resized") is None or not c.get("genome"):
            c["coldstart"] = None
            continue
        g = parse_genome(c["genome"])
        cs = evaluate_coldstart(g, a, sim, label=f"rebar-cs-{k}", cfg=cs_cfg)
        cs_info = _cs_dict(cs)
        c["coldstart"] = cs_info
        if cs_info["passed"]:
            cs_circuits[k] = {
                "source": k,
                "repair_motif": None,
                "g_resized": float(c["g_resized"]),
                "vrect": c.get("vrect"),
                "p_out_w": c.get("p_out_w"),
                "p_ctrl_w": c.get("p_ctrl_w"),
                "coldstart": cs_info,
                "genome": c["genome"],
            }
            continue
        if not auto_repair:
            continue

        orig_c_ids = {comp.id for comp in g.components if comp.type == "C"}
        best_rep = None  # (g_net, tag, g_best, ev_best, cs_best)
        for tag, g_cs in attach_coldstart_candidates(g, a):
            cs2 = evaluate_coldstart(g_cs, a, sim, label=f"rebar-cs-{k}-{tag}", cfg=cs_cfg)
            if not (cs2.ok and cs2.started and cs2.feasible):
                continue
            ev2 = evaluate_genome(g_cs, a, sim, f"rebar-rep-{k}-{tag}")
            grafted_c_ids = {comp.id for comp in g_cs.components if comp.type == "C"} - orig_c_ids
            min_pb = {
                ("comp", comp.id, "value"): 0.60 * float(comp.value)
                for comp in g_cs.components
                if comp.id in grafted_c_ids and comp.value is not None
            }
            if int(budget) >= 100:
                eff_b, eff_warm, eff_pop = adaptive_sizing_budget(
                    g_cs, int(budget), base_warmstart=120, base_popsize=8,
                )
                rep_budget = min(eff_b, 240)
            else:
                rep_budget, eff_warm, eff_pop = max(8, int(budget)), 0, 8

            g_sz, ev_sz, _ = size_genome(
                g_cs, a, sim, rep_budget, seed, f"rebar-rep-{k}-{tag}-sz",
                popsize=eff_pop, limits=a.limits,
                init_vrect=ev2.vrect if ev2.ok else None,
                fast_warmstart_evals=eff_warm, v_margin=v_marg,
                min_param_bounds=min_pb or None,
            )
            g_b, ev_b, cs_b = (g_cs, ev2, cs2)
            if ev_sz.ok and (not ev2.ok or ev_sz.g_net > ev2.g_net):
                cs_post = evaluate_coldstart(g_sz, a, sim, label=f"rebar-cs-{k}-{tag}-post", cfg=cs_cfg)
                if cs_post.ok and cs_post.started and cs_post.feasible:
                    g_b, ev_b, cs_b = g_sz, ev_sz, cs_post
                elif grafted_c_ids:
                    min_pb_strict = {
                        ("comp", comp.id, "value"): 0.95 * float(comp.value)
                        for comp in g_cs.components
                        if comp.id in grafted_c_ids and comp.value is not None
                    }
                    g_sz2, ev_sz2, _ = size_genome(
                        g_cs, a, sim, min(40, rep_budget), seed + 17, f"rebar-rep-{k}-{tag}-szlock",
                        popsize=min(eff_pop, 8), limits=a.limits,
                        init_vrect=ev2.vrect if ev2.ok else None,
                        fast_warmstart_evals=min(eff_warm, 80), v_margin=v_marg,
                        min_param_bounds=min_pb_strict or None,
                    )
                    if ev_sz2.ok and (not ev2.ok or ev_sz2.g_net > ev2.g_net):
                        cs_post2 = evaluate_coldstart(g_sz2, a, sim, label=f"rebar-cs-{k}-{tag}-postlock", cfg=cs_cfg)
                        if cs_post2.ok and cs_post2.started and cs_post2.feasible:
                            g_b, ev_b, cs_b = g_sz2, ev_sz2, cs_post2
            if ev_b.ok and ev_b.g_net > 0.0:
                if best_rep is None or ev_b.g_net > best_rep[0]:
                    best_rep = (float(ev_b.g_net), tag, g_b, ev_b, cs_b)

        if best_rep is not None:
            g_val, tag, g_b, ev_b, cs_b = best_rep
            rep_entry = {
                "source": k,
                "repair_motif": tag,
                "g_resized": g_val,
                "vrect": ev_b.vrect,
                "p_out_w": ev_b.p_out,
                "p_ctrl_w": ev_b.p_ctrl,
                "coldstart": _cs_dict(cs_b),
                "genome": to_dict(g_b),
            }
            c["coldstart_repaired"] = rep_entry
            cs_circuits[f"{k}+{tag}"] = rep_entry

    hb["coldstart_circuits"] = cs_circuits
    if cs_circuits:
        best_cs = max(cs_circuits, key=lambda n: cs_circuits[n]["g_resized"])
        hb["best_coldstart"] = best_cs
        hb["bar_coldstart"] = cs_circuits[best_cs]["g_resized"]
        hb["genome_coldstart"] = cs_circuits[best_cs]["genome"]
        hb["best"] = best_cs
        hb["bar"] = hb["bar_coldstart"]
        hb["genome"] = hb["genome_coldstart"]
    else:
        hb["best_coldstart"] = None
        hb["bar_coldstart"] = None
        hb["genome_coldstart"] = None
        hb["coldstart_fallback"] = True


def _rebar_pareto(hb: dict, a: Arena, sim, use_coldstart: bool) -> None:
    """Evaluate fixed uniform V_rect Pareto-B grid and Pareto-A hardware complexity over human circuits."""
    from .evo_pareto import (
        VRECT_UNIFORM_GRID, envelope_auc, evaluate_vrect_grid, hypervolume_2d,
        pareto_a_cost, pareto_front_2d,
    )

    pool = hb.get("coldstart_circuits") if (use_coldstart and hb.get("coldstart_circuits")) else hb["circuits"]
    pts_a = []
    pts_b = []
    grid_vecs = []
    for k, c in pool.items():
        if c.get("g_resized") is None or not c.get("genome"):
            continue
        g = parse_genome(c["genome"])
        cost = round(float(pareto_a_cost(hardware(g))), 4)
        pb = evaluate_vrect_grid(g, a, sim)
        c["pareto_a_cost"] = cost
        c["pareto_b"] = pb
        c["g_wide_v"] = pb.get("g_wide_v")
        pts_a.append((cost, float(c["g_resized"])))
        if pb.get("gains"):
            gs = [float(x) for x in pb["gains"]]
            grid_vecs.append(gs)
            pts_b.append((float(pb.get("g_peak") or 0.0), float(pb.get("g_wide_v") or 0.0)))

    front_a = pareto_front_2d(pts_a, maximize=(False, True)) if pts_a else []
    ref_a = max([p[0] for p in pts_a], default=0.0) + 10.0
    hv_a = hypervolume_2d(pts_a, (ref_a, 0.0), maximize=(False, True)) if pts_a else 0.0

    front_b = pareto_front_2d(pts_b, maximize=(True, True)) if pts_b else []
    hv_b = hypervolume_2d(pts_b, (0.0, 0.0), maximize=(True, True)) if pts_b else 0.0
    env = [max(v[i] for v in grid_vecs) for i in range(len(VRECT_UNIFORM_GRID))] if grid_vecs else []
    env_mean = sum(env) / len(env) if env else 0.0
    env_auc = envelope_auc(grid_vecs, VRECT_UNIFORM_GRID) if grid_vecs else 0.0

    hb["pareto_a"] = {
        "n_points": len(pts_a),
        "front": [list(p) for p in front_a],
        "hv": round(hv_a, 4),
        "ref": [round(ref_a, 2), 0.0],
    }
    hb["pareto_b"] = {
        "n_points": len(pts_b),
        "front": [list(p) for p in front_b],
        "hv": round(hv_b, 4),
        "ref": [0.0, 0.0],
        "grid": list(VRECT_UNIFORM_GRID),
        "envelope": [round(x, 4) for x in env],
        "envelope_mean": round(env_mean, 4),
        "envelope_auc": round(env_auc, 4),
    }


def _args(argv):
    ap = argparse.ArgumentParser(prog="piezo_synth.evo_rebar")
    ap.add_argument("--arena", default="yue2024_wide")
    ap.add_argument("--calibration", required=True, help="calibration.json whose fitted device models are reused")
    ap.add_argument("--out", required=True)
    ap.add_argument("--budget", type=int, default=200, help="CMA-ES evaluations per circuit (the engine's --size-budget)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--sim-timeout", type=float, default=150.0)
    ap.add_argument("--coldstart", action="store_true",
                    help="verify Phase-1 cold-start on every human circuit and record cold-start human bar")
    ap.add_argument("--auto-coldstart-repair", action="store_true",
                    help="graft in-class passive startup circuits onto non-starting human baselines (implies --coldstart)")
    ap.add_argument("--pareto-grid", action="store_true",
                    help="evaluate fixed uniform V_rect Pareto-B grid and Pareto-A hardware cost on human circuits")
    ap.add_argument("--fast-validate", action="store_true",
                    help="run 25-circuit fast_solver vs LTspice validation suite and write fast_vs_ltspice.json")
    return ap.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None, backend: Optional[Callable] = None) -> int:
    from .evo_humans import human_bar
    from .sim import Simulator, ltspice_backend, scratch_from_env

    args = _args(argv)
    do_coldstart = bool(args.coldstart or args.auto_coldstart_repair)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    cal_file = out / "calibration.json"
    if cal_file.exists():
        print(f"{cal_file} exists: use a new --out", flush=True)
        return 2
    src = json.loads(Path(args.calibration).read_text(encoding="utf-8"))
    a = arena(args.arena)
    fitted_out = dict(src.get("fitted") or {}) if isinstance(src.get("fitted"), dict) else src.get("fitted")
    if isinstance(fitted_out, dict):
        from .evo_arena import ARENAS
        ref_a = ARENAS.get(src.get("arena") or "yue2024_sshi", ARENAS["yue2024_sshi"])
        if abs(a.k2 - ref_a.k2) > 1e-12 and "k2" in fitted_out:
            fitted_out["k2"] = a.k2
        if abs(a.qm - ref_a.qm) > 1e-12 and "qm" in fitted_out:
            fitted_out["qm"] = a.qm
    src_eff = dict(src, fitted=fitted_out) if isinstance(fitted_out, dict) else src
    if backend is None:
        a = apply_calibration(a, src_eff)   # the device models; target arena keeps its own family bound and piezo k2/qm
    circuits = class_humans(a)
    print(f"[rebar] arena {a.id}: {len(circuits)} human circuits in class: {', '.join(sorted(circuits))}", flush=True)
    sim = Simulator(backend or ltspice_backend(), out, workers=args.workers, timeout=args.sim_timeout,
                    scratch=None if backend else scratch_from_env(), start_spacing=0.0 if backend else 0.3)
    fast_val = None
    try:
        hb = human_bar(a, sim, args.budget, args.seed, circuits=circuits)
        if do_coldstart:
            _rebar_coldstart(hb, a, sim, args.budget, args.seed, auto_repair=bool(args.auto_coldstart_repair))
        if args.pareto_grid:
            _rebar_pareto(hb, a, sim, use_coldstart=do_coldstart)
        if args.fast_validate:
            from .evo_pareto import validate_fast_vs_ltspice
            fast_val = validate_fast_vs_ltspice(a, sim)
    finally:   # packs the scratch folders into sims.tar.gz and gives /scratch back, also after a crash
        sim.close()
    for k, c in sorted(hb["circuits"].items(), key=lambda kv: -(kv[1]["g_resized"] or -1)):
        cs_s = ""
        if do_coldstart and isinstance(c.get("coldstart"), dict):
            cs_s = f", cs={'PASS' if c['coldstart']['passed'] else 'FAIL'}"
            if c.get("coldstart_repaired"):
                cs_s += f" (repaired +{c['coldstart_repaired']['repair_motif']} G={c['coldstart_repaired']['g_resized']:.3f})"
        print(f"[rebar] {k}: rebuilt G {c['g_rebuilt']}, re-sized G {c['g_resized']} ({c['error'] or 'ok'}){cs_s}",
              flush=True)
    if fast_val is not None:
        (out / "fast_vs_ltspice.json").write_text(json.dumps(fast_val, indent=1), encoding="utf-8")
        hb["fast_vs_ltspice"] = {
            k: fast_val.get(k) for k in (
                "n_circuits", "n_matched", "spearman_rho_matched", "spearman_rho_swept",
                "median_rel_err_matched", "p90_rel_err_matched", "feasibility_agreement",
                "median_fast_ms", "passed",
            )
        }
        print(f"[rebar] fast_vs_ltspice: n={fast_val['n_circuits']}, rho={fast_val['spearman_rho_matched']}, "
              f"med_err={fast_val['median_rel_err_matched']}, passed={fast_val['passed']}", flush=True)
    hb.update(arena=a.id, source_bar=(src.get("human_bar") or {}).get("bar"), source_calibration=str(args.calibration))
    cal = {k: v for k, v in src_eff.items() if k != "human_bar"}
    cal["human_bar"] = hb
    cal_file.write_text(json.dumps(cal, indent=1), encoding="utf-8")
    print(f"[done] bar G {hb['bar']} ({hb['best']}); was {hb['source_bar']} in the source class; "
          f"sim stats {dict(sim.stats)}", flush=True)
    return 0 if hb["bar"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
