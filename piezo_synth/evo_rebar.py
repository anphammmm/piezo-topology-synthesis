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
from pathlib import Path
from typing import Callable, Dict, Optional, Sequence

from .evo_arena import Arena, apply_calibration, arena
from .evo_genome import Genome, genome_hash, validate_genome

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


def _args(argv):
    ap = argparse.ArgumentParser(prog="piezo_synth.evo_rebar")
    ap.add_argument("--arena", default="yue2024_wide")
    ap.add_argument("--calibration", required=True, help="calibration.json whose fitted device models are reused")
    ap.add_argument("--out", required=True)
    ap.add_argument("--budget", type=int, default=200, help="CMA-ES evaluations per circuit (the engine's --size-budget)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--sim-timeout", type=float, default=150.0)
    return ap.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None, backend: Optional[Callable] = None) -> int:
    from .evo_humans import human_bar
    from .sim import Simulator, ltspice_backend, scratch_from_env

    args = _args(argv)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    cal_file = out / "calibration.json"
    if cal_file.exists():
        print(f"{cal_file} exists: use a new --out", flush=True)
        return 2
    src = json.loads(Path(args.calibration).read_text(encoding="utf-8"))
    a = arena(args.arena)
    if backend is None:
        a = apply_calibration(a, src)   # the device models; the target class keeps its own family bound
    circuits = class_humans(a)
    print(f"[rebar] arena {a.id}: {len(circuits)} human circuits in class: {', '.join(sorted(circuits))}", flush=True)
    sim = Simulator(backend or ltspice_backend(), out, workers=args.workers, timeout=args.sim_timeout,
                    scratch=None if backend else scratch_from_env(), start_spacing=0.0 if backend else 0.3)
    try:
        hb = human_bar(a, sim, args.budget, args.seed, circuits=circuits)
    finally:   # packs the scratch folders into sims.tar.gz and gives /scratch back, also after a crash
        sim.close()
    for k, c in sorted(hb["circuits"].items(), key=lambda kv: -(kv[1]["g_resized"] or -1)):
        print(f"[rebar] {k}: rebuilt G {c['g_rebuilt']}, re-sized G {c['g_resized']} ({c['error'] or 'ok'})", flush=True)
    hb.update(arena=a.id, source_bar=(src.get("human_bar") or {}).get("bar"), source_calibration=str(args.calibration))
    cal = {k: v for k, v in src.items() if k != "human_bar"}
    cal["human_bar"] = hb
    cal_file.write_text(json.dumps(cal, indent=1), encoding="utf-8")
    print(f"[done] bar G {hb['bar']} ({hb['best']}); was {hb['source_bar']} in the source class; "
          f"sim stats {dict(sim.stats)}", flush=True)
    return 0 if hb["bar"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
