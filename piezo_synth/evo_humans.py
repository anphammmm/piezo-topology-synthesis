"""Human circuits of arena 1 rebuilt as genomes, the calibration of the arena's unstated losses against
the paper's measurements, and the human bar the search must beat.

Rebuilds (JSSC 2024, Sec. III and V): the rectifier is a bridge with near-zero drop (the paper's
analysis sets V_D = 0 and its measured FBR equals the ideal one), modelled with DACT active diodes;
the SSHI flips the piezo through one inductor and two switches after each half cycle's conduction,
detected at the bridge (the piezo terminal falls below the output), for half an LC period.

The JSSC 2025 BMRR is not rebuilt: its schematic (Fig. 3, ten switches) is not readable from the
text and the paper gives no measurement at this arena's piezo and excitation to calibrate it
against, so by the spec's rule it is not a calibrated bar; its reported 9.3x is kept as context."""
from __future__ import annotations

import copy
import json
import math
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Dict, Optional, Tuple

from .evo_arena import Arena, apply_calibration, arena, p_fbr_star, with_tech
from .evo_cmaes import CMAES
from .evo_eval import AVG_CYCLES, evaluate_genome, p_ctrl
from .circuit import Circuit, topology_hash
from .evo_genome import Genome, genome_hash, hardware, parse_genome, to_dict
from .evo_netlist import esr
from .evo_sizing import adaptive_sizing_budget, default_v_margin, size_genome

FIT_KEYS = ("k2", "qm", "ron_ohm", "l_q", "det_delay_s")
GATE = 0.15
TARGET_L = (27e-6, 56e-6, 120e-6)
GATED_L = (120e-6,)          # the arena's class: one inductor <= 120 uH, so every flip runs at this frequency
CONTEXT_L = (27e-6, 56e-6)   # reported, not gated: the model's flip loss scales as R/Z0, the paper's about as 1/L


def _bridge():
    return [{"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
            {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DACT"},
            {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
            {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"}]


def fbr(a: Arena) -> Genome:
    return parse_genome({"name": "human-fbr", "components": _bridge(),
                         "notes": "full-bridge rectifier with near-zero drop (JSSC 2024 reference)"})


def flip_r(a: Arena, l_h: float) -> float:
    """Series resistance of the flip loop: ESR, two switches, and the inductor's parallel resistance seen in
    series at the flip resonance (Z0^2/Rp)."""
    z0sq = l_h / a.cp_f
    return esr(a, l_h) + 2 * a.tech.ron_ohm + z0sq / (a.tech.l_rp_k * math.sqrt(l_h / a.tech.coss_f))


def flip_dur(a: Arena, l_h: float) -> float:
    """The flip's duration in units of pi*sqrt(L*Cp) (half the LC period): the damped RLC current returns to
    zero at pi/omega_d, a little after pi/omega_0, and a well-tuned flip opens the switches there."""
    r = flip_r(a, l_h)
    w0 = 1 / math.sqrt(l_h * a.cp_f)
    alpha = r / (2 * l_h)
    return w0 / math.sqrt(w0 ** 2 - alpha ** 2) if alpha < w0 else 1.0


def sshi(a: Arena, l_h: float) -> Genome:
    flip = {"switches": ["S1", "S2"], "dur_kind": "lc", "dur": flip_dur(a, l_h), "lc": ["L1", "Cp"]}
    return parse_genome({
        "name": f"human-sshi-{l_h * 1e6:.0f}u",
        "components": _bridge() + [{"id": "L1", "type": "L", "nodes": ["pzp", "x"], "value": l_h},
                                   {"id": "S1", "type": "S", "nodes": ["x", "y"]},
                                   {"id": "S2", "type": "S", "nodes": ["pzn", "y"]}],   # back-to-back
        "detectors": [{"id": "Z1", "plus": "out", "minus": "pzp", "edge": "rise"},
                      {"id": "Z2", "plus": "out", "minus": "pzn", "edge": "rise"}],
        "phases": [dict(flip, id="F1", trigger="Z1"), dict(flip, id="F2", trigger="Z2")],
        "notes": "parallel SSHI of JSSC 2024 Fig. 5: bridge, inductor through two switches across the piezo, "
                 "flip for half an LC period when a half cycle's conduction ends"})


def flip_efficiency(a: Arena, l_h: float) -> float:
    """Closed form of the RLC flip: V_after/V_before = exp(-pi*R/(2*sqrt(L/Cp))), R = flip_r."""
    r = flip_r(a, l_h)
    return math.exp(-math.pi * r / (2 * math.sqrt(l_h / a.cp_f)))


def g_paper(a: Arena) -> float:
    p = a.targets["p_sshi_w"]
    return p[max(p)] / p_fbr_star(a)


def family_bound(a: Arena) -> float:
    """Lossless-voltage SSHI bound 2/(1-eta) at the class's largest inductance: a G above it in this
    class is a warning to check the physics by hand."""
    return 2.0 / (1.0 - flip_efficiency(a, a.limits.l_total_h))


def calibration_report(a: Arena, sim, max_sims: int = 6, l_list=GATED_L, with_fbr: bool = True) -> dict:
    gs = {"p_fbr": fbr(a)} if with_fbr else {}
    for l_h in l_list:
        gs[f"p_sshi_{l_h * 1e6:.0f}u"] = sshi(a, l_h)
    with ThreadPoolExecutor(len(gs)) as ex:
        evs = dict(zip(gs, ex.map(lambda k: evaluate_genome(gs[k], a, sim, f"cal-{k}", max_sims=max_sims), gs)))
    t = a.targets
    want = {"p_fbr": t["p_fbr_w"], **{f"p_sshi_{l * 1e6:.0f}u": t["p_sshi_w"][l] for l in l_list}}
    values, errors = {}, {}
    for k, ev in evs.items():
        values[k] = ev.p_out if ev.ok else None
        errors[k] = (ev.p_out / want[k] - 1) if ev.ok else math.inf
    ev120 = evs.get(f"p_sshi_{max(TARGET_L) * 1e6:.0f}u")
    if ev120 is not None:
        values["flip_eff"] = flip_efficiency(a, max(TARGET_L))
        errors["flip_eff"] = values["flip_eff"] / t["flip_eff"] - 1
    return {"errors": errors, "values": values,
            "nflip_120u": ev120.ledger.get("nflip") if ev120 is not None and ev120.ok else None,
            "vrect": {k: ev.vrect for k, ev in evs.items()},
            "failures": {k: ev.error for k, ev in evs.items() if not ev.ok}}


def calibration_errors(a: Arena, sim) -> Dict[str, float]:
    return calibration_report(a, sim)["errors"]


def _loss(errors: Dict[str, float]) -> float:
    return sum(min(e * e, 1e6) for e in errors.values())


def _fit_p_det(a: Arena, nflip: Optional[float]) -> float:
    """Comparator quiescent power such that the rebuilt SSHI's control power equals the paper's 307 nW."""
    g = sshi(a, max(TARGET_L))
    hw = hardware(g)
    rest = p_ctrl(g, with_tech(a, p_det_w=0.0), (nflip or 0.0) / AVG_CYCLES)
    lo, hi = a.fit_ranges["p_det_w"]
    return min(max((a.targets["p_system_w"] - rest) / (hw["n_det"] + hw["n_act"]), lo), hi)


def calibrate(a: Arena, sim, budget: int = 240, seed: int = 0) -> Tuple[Arena, dict]:
    keys = [k for k in FIT_KEYS if k in a.fit_ranges]
    cur = {"k2": a.k2, "qm": a.qm, **{f: getattr(a.tech, f) for f in keys if hasattr(a.tech, f)}}
    x0 = [math.log(cur[k]) for k in keys]
    bounds = [(math.log(a.fit_ranges[k][0]), math.log(a.fit_ranges[k][1])) for k in keys]
    es = CMAES(x0, 0.3, popsize=8, seed=seed, bounds=bounds, tolx=1e-3, tolfun=1e-4)

    def arena_of(x):
        return with_tech(a, **{k: math.exp(v) for k, v in zip(keys, x)})

    best = (math.inf, a, None)
    used = 0
    while used + es.lam <= budget and es.stop() is None:
        xs = es.ask()
        arenas = [arena_of(x) for x in xs]
        with ThreadPoolExecutor(len(arenas)) as ex:
            reps = list(ex.map(lambda aa: calibration_report(aa, sim), arenas))
        fs = [_loss(r["errors"]) for r in reps]
        used += len(xs)
        for f, aa, r in zip(fs, arenas, reps):
            if f < best[0]:
                best = (f, aa, r)
        print(f"[cal] {used}/{budget} best loss {best[0]:.4g} errors "
              + " ".join(f"{k}={v:+.3f}" for k, v in (best[2] or {"errors": {}})["errors"].items()), flush=True)
        es.tell(xs, fs)
    loss, ab, rep = best
    if rep is None:
        rep = calibration_report(a, sim)
        loss = _loss(rep["errors"])
    p_det = _fit_p_det(ab, rep.get("nflip_120u"))
    ab = with_tech(ab, p_det_w=p_det)
    ab = with_tech(ab, family_bound_g=family_bound(ab))
    fitted = {k: (getattr(ab, k) if hasattr(ab, k) else getattr(ab.tech, k)) for k in keys}
    fitted.update(p_det_w=p_det, family_bound_g=ab.family_bound_g)
    g120 = sshi(ab, max(TARGET_L))
    nflip = rep.get("nflip_120u") or 0.0
    ctx = calibration_report(ab, sim, l_list=CONTEXT_L, with_fbr=False)
    report = {"arena": a.id, "fitted": fitted, "errors": rep["errors"], "values": rep["values"],
              "context_errors": ctx["errors"], "context_values": ctx["values"], "context_vrect": ctx["vrect"],
              "vrect": rep.get("vrect"), "failures": rep.get("failures"), "loss": loss, "evaluations": used,
              "gate": GATE, "passed": all(abs(e) < GATE for e in rep["errors"].values()),
              "p_ctrl_sshi_w": p_ctrl(g120, ab, nflip / AVG_CYCLES), "p_system_target_w": a.targets["p_system_w"]}
    return ab, report


def human_bar(a: Arena, sim, budget: int, seed: int, circuits: Optional[Dict[str, Genome]] = None,
              in_class: bool = True) -> dict:
    """Each human circuit as rebuilt and as re-sized by the same CMA-ES budget the AI's structures get;
    the bar is the best re-sized G (re-sizing never lowers a circuit below its rebuilt value).
    in_class=False sizes without the class limits, as the engine sizes out-of-class AI structures."""
    circuits = circuits or {"sshi": sshi(a, max(TARGET_L))}
    out = {}
    for name, g in circuits.items():
        rebuilt = evaluate_genome(g, a, sim, f"human-{name}")
        if int(budget) >= 100:
            eff_budget, eff_warm, eff_pop = adaptive_sizing_budget(
                g, int(budget), base_warmstart=120, base_popsize=8,
            )
            v_margin = default_v_margin(a) if a.coldstart is not None else 0.0
        else:
            eff_budget, eff_warm, eff_pop, v_margin = int(budget), 0, 8, 0.0
        g2, sized, used = size_genome(
            g, a, sim, eff_budget, seed, f"human-{name}-sized",
            popsize=eff_pop,
            limits=a.limits if in_class else None,
            init_vrect=rebuilt.vrect if rebuilt.ok else None,
            fast_warmstart_evals=eff_warm,
            v_margin=v_margin,
        )
        if not sized.ok or (rebuilt.ok and rebuilt.g_net >= sized.g_net):
            g2, sized = g, rebuilt
        out[name] = {"g_rebuilt": rebuilt.g_net if rebuilt.ok else None,
                     "g_resized": sized.g_net if sized.ok else None, "vrect": sized.vrect,
                     "p_out_w": sized.p_out, "p_ctrl_w": sized.p_ctrl, "evaluations": used,
                     "error": sized.error, "genome": to_dict(g2)}
    ok = {k: v for k, v in out.items() if v["g_resized"] is not None}
    best = max(ok, key=lambda k: ok[k]["g_resized"]) if ok else None
    return {"g_paper": g_paper(a), "g_bmrr_paper": a.targets.get("g_bmrr_paper"), "circuits": out,
            "best": best, "bar": ok[best]["g_resized"] if best else None,
            "genome": ok[best]["genome"] if best else None}


# ---------------------------------------------------------------- novelty check
# Classic interface circuits, used only to flag a rediscovery (values and diode types do not count: the
# diode-blocked P-SSHI is known with passive or active blocking diodes).
# The verdict is a screen, not a proof: the user confirms novelty before any paper claim.

def _series_sshi() -> Genome:
    flip = {"switches": ["S1"], "dur_kind": "lc", "dur": 0.5, "lc": ["L1", "Cp"]}
    return parse_genome({
        "name": "s-sshi", "notes": "series SSHI: inductor and switch in series between the piezo and the bridge",
        "components": [{"id": "L1", "type": "L", "nodes": ["pzp", "x"], "value": 100e-6},
                       {"id": "S1", "type": "S", "nodes": ["x", "r"]},
                       {"id": "D1", "type": "D", "nodes": ["r", "out"], "model": "DACT"},
                       {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DACT"},
                       {"id": "D3", "type": "D", "nodes": ["0", "r"], "model": "DACT"},
                       {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"}],
        "detectors": [{"id": "Z1", "plus": "pzp", "minus": "pzn", "edge": "rise"},
                      {"id": "Z2", "plus": "pzp", "minus": "pzn", "edge": "fall"}],
        "phases": [dict(flip, id="F1", trigger="Z1"), dict(flip, id="F2", trigger="Z2")]})


def _sece() -> Genome:
    xfer = {"switches": ["S1"], "dur_kind": "lc", "dur": 0.5, "lc": ["L1", "Cp"]}   # a quarter LC period
    return parse_genome({
        "name": "sece", "notes": "SECE: bridge, then the piezo's whole charge into an inductor once per half "
                                 "cycle, released into the output through a diode",
        "components": [{"id": "D1", "type": "D", "nodes": ["pzp", "r"], "model": "DACT"},
                       {"id": "D2", "type": "D", "nodes": ["pzn", "r"], "model": "DACT"},
                       {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
                       {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"},
                       {"id": "L1", "type": "L", "nodes": ["r", "x"], "value": 1e-3},
                       {"id": "S1", "type": "S", "nodes": ["x", "0"]},
                       {"id": "D5", "type": "D", "nodes": ["x", "out"], "model": "DACT"}],
        "detectors": [{"id": "Z1", "plus": "pzp", "minus": "pzn", "edge": "rise"},
                      {"id": "Z2", "plus": "pzp", "minus": "pzn", "edge": "fall"}],
        "phases": [dict(xfer, id="E1", trigger="Z1"), dict(xfer, id="E2", trigger="Z2")]})


def _doubler() -> Genome:
    return parse_genome({
        "name": "doubler", "notes": "half-wave voltage doubler (piezo low side to ground)",
        "components": [{"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
                       {"id": "D2", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
                       {"id": "R1", "type": "R", "nodes": ["pzn", "0"], "value": 1.0}]})


def _known() -> Dict[str, Genome]:
    from .core_library import p_sshi_blocked
    a = arena("yue2024_sshi")
    return {"fbr": fbr(a), "p-sshi": sshi(a, 56e-6), "s-sshi": _series_sshi(), "sece": _sece(),
            "doubler": _doubler(), "p-sshi-blocked": p_sshi_blocked()}


def _generic(g: Genome) -> Genome:
    g2 = copy.deepcopy(g)
    for x in g2.components:
        if x.type == "D":
            x.model = "DACT"
    return g2


def stage_hash(g: Genome) -> str:
    """The power stage alone (components, any diode type), without the switching program."""
    return topology_hash(Circuit(name=g.name, components=list(_generic(g).components)))


KNOWN_TOPOLOGIES: Dict[str, Genome] = _known()
_KNOWN_FULL = {genome_hash(_generic(g)): k for k, g in KNOWN_TOPOLOGIES.items()}
_KNOWN_STAGE = {stage_hash(g): k for k, g in KNOWN_TOPOLOGIES.items()}


def novelty(g: Genome) -> str:
    """"known:<name>" (same stage and program as a classic circuit), "known-stage:<name>" (same power stage,
    another switching program) or "new"."""
    full = _KNOWN_FULL.get(genome_hash(_generic(g)))
    if full:
        return f"known:{full}"
    stage = _KNOWN_STAGE.get(stage_hash(g))
    return f"known-stage:{stage}" if stage else "new"


def calibrated_arena(name: str, out_dir: Path) -> Arena:
    f = Path(out_dir) / "calibration.json"
    a = arena(name)
    if not f.exists():
        return a
    # an evo_rebar calibration names the source arena: its class-bound values stay there
    return apply_calibration(a, json.loads(f.read_text(encoding="utf-8")))
