"""Paper-2 Pareto-A (G vs hardware complexity), Pareto-B (fixed uniform V_rect operating-range
profile and 2D hypervolume), off-resonance frequency sweeps (strictly LTspice), and fast_solver-vs-
LTspice 25-circuit validation."""
from __future__ import annotations

import copy
import math
import statistics
from typing import Dict, List, Optional, Sequence, Tuple

from .evo_arena import Arena, with_tech
from .evo_eval import AVG_CYCLES, _point, evaluate_genome
from .evo_genome import Genome, parse_genome, to_dict
from .evo_netlist import build_arena_netlist

VRECT_UNIFORM_GRID: Tuple[float, ...] = (0.45, 0.90, 1.80, 2.80, 3.80, 4.50)


def pareto_a_cost(hw: dict) -> float:
    """Paper-2 Pareto-A hardware complexity cost.

    Prices every active power switch, comparator/ZCS detector, active diode (DACT), passive diode
    (DSCH/DSI/DZ33 at 0.5 each), phase timer, flying/startup capacitor, and total inductance (1 per 100 uH)."""
    return (
        float(hw.get("n_switch", 0))
        + float(hw.get("n_det", 0))
        + float(hw.get("n_act", 0))
        + 0.5 * float(hw.get("n_pass_diode", 0))
        + float(hw.get("n_phase", 0))
        + float(hw.get("n_cap", 0))
        + float(hw.get("l_total_h", 0.0) or 0.0) / 100e-6
    )


def _trapz_avg(xs: Sequence[float], ys: Sequence[float]) -> float:
    if not xs or not ys:
        return 0.0
    if len(xs) == 1:
        return float(ys[0])
    pairs = sorted(zip(xs, ys), key=lambda t: t[0])
    span = pairs[-1][0] - pairs[0][0]
    if span <= 1e-12:
        return float(sum(y for _, y in pairs) / len(pairs))
    area = sum(0.5 * (b[1] + a[1]) * (b[0] - a[0]) for a, b in zip(pairs, pairs[1:]))
    return float(area / span)


def evaluate_vrect_grid(
    g: Genome,
    a: Arena,
    sim,
    grid: Sequence[float] = VRECT_UNIFORM_GRID,
    variation: Optional[dict] = None,
    title: str = "",
) -> dict:
    """Evaluate one genome across a fixed uniform V_rect grid in one parallel LTspice batch.

    Uses canonical title="" (header falls back to g.name) by default so sim_cache.jsonl hits 100%
    across restarts and post-hoc Pareto evaluations. Never aborts on a single-point failure or rating
    violation: infeasible / failed / non-positive points score 0.0 at that grid coordinate."""
    vrects = [float(v) for v in grid]
    if not vrects:
        return {
            "grid": [], "gains": [], "feasible": [], "ok": [], "vmax": [],
            "g_peak": 0.0, "g_wide_v": 0.0, "g_mean": 0.0, "g_low_band": 0.0, "g_high_band": 0.0,
            "n_feasible": 0, "n_sims": 0,
        }
    f_scale = float((variation or {}).get("f_scale", 1.0))
    jobs = [
        (f"{title or g.name}@{v:.4g}", build_arena_netlist(g, a, v, avg_cycles=AVG_CYCLES,
                                                           variation=variation, title=title))
        for v in vrects
    ]
    results = sim.run(jobs)
    gains: List[float] = []
    feas: List[bool] = []
    oks: List[bool] = []
    vmaxs: List[Optional[float]] = []
    for v, r in zip(vrects, results):
        p = _point(g, a, v, r, f_scale=f_scale)
        oks.append(bool(p.ok))
        feas.append(bool(p.ok and p.feasible))
        vmaxs.append(float(p.meas["vmax_abs"]) if (p.ok and "vmax_abs" in p.meas) else None)
        gains.append(max(0.0, float(p.g_net)) if (p.ok and p.feasible) else 0.0)

    low_vals = [gn for v, gn in zip(vrects, gains) if v <= 2.0]
    high_vals = [gn for v, gn in zip(vrects, gains) if v > 2.0]
    return {
        "grid": vrects,
        "gains": gains,
        "feasible": feas,
        "ok": oks,
        "vmax": vmaxs,
        "g_peak": max(gains),
        "g_wide_v": _trapz_avg(vrects, gains),
        "g_mean": sum(gains) / len(gains),
        "g_low_band": (sum(low_vals) / len(low_vals)) if low_vals else 0.0,
        "g_high_band": (sum(high_vals) / len(high_vals)) if high_vals else 0.0,
        "n_feasible": sum(1 for ok_f in feas if ok_f),
        "n_sims": len(vrects),
    }


def evaluate_freq_sweep(
    g: Genome,
    a: Arena,
    sim,
    vrect: float,
    f_scales: Sequence[float] = (0.90, 0.95, 1.00, 1.05, 1.10),
    title: str = "",
) -> dict:
    """Off-resonance excitation frequency sweep strictly in LTspice (evo_netlist.py keeps beam
    resonance fixed at a.freq_hz while scaling excitation frequency Vf by f_scale)."""
    scales = [float(fs) for fs in f_scales]
    vrect = float(vrect)
    if not scales:
        return {"vrect": vrect, "f_scales": [], "gains": [], "feasible": [], "ok": [],
                "g_nom": 0.0, "g_mean": 0.0, "bw_3db_frac": 0.0, "n_sims": 0}
    jobs = [
        (f"{title or g.name}@f{fs:.3g}",
         build_arena_netlist(g, a, vrect, avg_cycles=AVG_CYCLES,
                             variation=None if abs(fs - 1.0) < 1e-12 else {"f_scale": fs}, title=title))
        for fs in scales
    ]
    results = sim.run(jobs)
    gains: List[float] = []
    feas: List[bool] = []
    oks: List[bool] = []
    for fs, r in zip(scales, results):
        p = _point(g, a, vrect, r, f_scale=fs)
        oks.append(bool(p.ok))
        feas.append(bool(p.ok and p.feasible))
        gains.append(max(0.0, float(p.g_net)) if (p.ok and p.feasible) else 0.0)
    nom_idx = min(range(len(scales)), key=lambda i: abs(scales[i] - 1.0))
    g_nom = gains[nom_idx]
    bw_hits = sum(1 for gn in gains if g_nom > 0.0 and gn >= 0.5 * g_nom)
    return {
        "vrect": vrect,
        "f_scales": scales,
        "gains": gains,
        "feasible": feas,
        "ok": oks,
        "g_nom": g_nom,
        "g_mean": sum(gains) / len(gains),
        "bw_3db_frac": bw_hits / len(scales),
        "n_sims": len(scales),
    }


def _to_max_2d(pt: Tuple[float, float], maximize: Tuple[bool, bool]) -> Tuple[float, float]:
    return (float(pt[0]) if maximize[0] else -float(pt[0]),
            float(pt[1]) if maximize[1] else -float(pt[1]))


def pareto_front_indices_2d(
    points: Sequence[Tuple[float, float]],
    maximize: Tuple[bool, bool] = (False, True),
) -> List[int]:
    """Indices of non-dominated 2D points (deduplicated on identical coordinates), ordered by axis 0 ascending."""
    valid: List[Tuple[int, float, float, float, float]] = []
    for idx, pt in enumerate(points):
        x, y = float(pt[0]), float(pt[1])
        if not (math.isfinite(x) and math.isfinite(y)):
            continue
        mx, my = _to_max_2d((x, y), maximize)
        valid.append((idx, x, y, mx, my))
    if not valid:
        return []
    # Sort by mx descending, then my descending so a single linear sweep extracts the exact Pareto front
    valid.sort(key=lambda t: (-t[3], -t[4], t[0]))
    front: List[Tuple[int, float, float, float, float]] = []
    best_my = -math.inf
    seen_coords = set()
    for item in valid:
        idx, x, y, mx, my = item
        if my > best_my + 1e-15:
            best_my = my
            seen_coords.add((mx, my))
            front.append(item)
        elif abs(my - best_my) <= 1e-15 and (mx, my) not in seen_coords:
            # Equal my at strictly smaller mx is dominated; equal mx & equal my is duplicate
            continue
    front.sort(key=lambda t: (t[1], -t[2] if maximize[1] else t[2]))
    return [t[0] for t in front]


def pareto_front_2d(
    points: Sequence[Tuple[float, float]],
    maximize: Tuple[bool, bool] = (False, True),
) -> List[Tuple[float, float]]:
    """Non-dominated 2D points sorted by axis 0 ascending."""
    idxs = pareto_front_indices_2d(points, maximize=maximize)
    return [(float(points[i][0]), float(points[i][1])) for i in idxs]


def hypervolume_2d(
    points: Sequence[Tuple[float, float]],
    ref: Tuple[float, float],
    maximize: Tuple[bool, bool] = (True, True),
) -> float:
    """Exact 2D hypervolume dominated by `points` relative to reference point `ref`.

    Supports arbitrary min/max axis directions via `maximize=(bool, bool)`. Points that do not
    strictly dominate `ref` on both axes contribute 0.0."""
    rx, ry = _to_max_2d(ref, maximize)
    if not (math.isfinite(rx) and math.isfinite(ry)):
        return 0.0
    dom: List[Tuple[float, float]] = []
    for pt in points:
        x, y = float(pt[0]), float(pt[1])
        if not (math.isfinite(x) and math.isfinite(y)):
            continue
        mx, my = _to_max_2d((x, y), maximize)
        if mx > rx and my > ry:
            dom.append((mx, my))
    if not dom:
        return 0.0
    # Extract non-dominated front in maximized space sorted by mx ascending (my strictly decreasing)
    dom.sort(key=lambda t: (-t[0], -t[1]))
    nd: List[Tuple[float, float]] = []
    best_y = -math.inf
    for mx, my in dom:
        if my > best_y:
            best_y = my
            nd.append((mx, my))
    nd.reverse()  # now mx strictly ascending, my strictly decreasing
    hv = 0.0
    prev_x = rx
    for mx, my in nd:
        hv += (mx - prev_x) * (my - ry)
        prev_x = mx
    return float(hv)


def envelope_auc(
    g_vecs: Sequence[Sequence[float]],
    grid: Sequence[float] = VRECT_UNIFORM_GRID,
) -> float:
    """Normalized trapezoidal area under the archive's upper Pareto-B envelope max_c G_c(V_rect)."""
    if not g_vecs or not grid:
        return 0.0
    env = [max(max(0.0, float(v[k])) for v in g_vecs if k < len(v)) for k in range(len(grid))]
    return _trapz_avg(grid, env)


def _ranks(xs: Sequence[float]) -> List[float]:
    n = len(xs)
    order = sorted(range(n), key=lambda i: xs[i])
    out = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg_r = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            out[order[k]] = avg_r
        i = j + 1
    return out


def spearman_rho(xs: Sequence[float], ys: Sequence[float]) -> Optional[float]:
    """Pure-Python Spearman rank correlation (returns None if < 2 points or zero variance)."""
    if len(xs) != len(ys) or len(xs) < 2:
        return None
    rx, ry = _ranks(xs), _ranks(ys)
    mx = sum(rx) / len(rx)
    my = sum(ry) / len(ry)
    dx = [a - mx for a in rx]
    dy = [b - my for b in ry]
    den = math.sqrt(sum(a * a for a in dx) * sum(b * b for b in dy))
    if den <= 1e-18:
        return None
    return float(sum(a * b for a, b in zip(dx, dy)) / den)


def default_validation_circuits(a: Arena) -> Dict[str, Tuple[Genome, Arena]]:
    """Stratified 25-circuit portfolio for fast_solver-vs-LTspice validation covering passive rectifiers,
    SSHI/ZCS/blocked/series SSHI, SECE/SAECE/hybrid/multi-inductor, SSHC/FCR switched-cap arrays,
    v2 repeat/burst DSL, strongly coupled high-Qm stress tests, and adversarial body-diode/ringing controls."""
    from . import core_library, evo_humans

    pub = core_library.all_published_circuits()
    a_caps = with_tech(a, cshunt_f=max(a.cshunt_f, 1e-15))
    a_coupled = with_tech(a, k2=0.05, qm=50.0)

    fbr_dsch_d = to_dict(evo_humans.fbr(a))
    fbr_dsch_d["name"] = "fbr-dsch"
    for c in fbr_dsch_d["components"]:
        if c["type"] == "D":
            c["model"] = "DSCH"

    # Adversarial control 1: single NMOS across piezo (body-diode leakage bug)
    single_sw = parse_genome({
        "name": "ctrl-single-switch-sshi",
        "components": to_dict(evo_humans.fbr(a))["components"] + [
            {"id": "L1", "type": "L", "nodes": ["pzp", "x"], "value": 120e-6},
            {"id": "S1", "type": "S", "nodes": ["x", "pzn"]},
        ],
        "detectors": [
            {"id": "Z1", "plus": "out", "minus": "pzp", "edge": "rise"},
            {"id": "Z2", "plus": "out", "minus": "pzn", "edge": "rise"},
        ],
        "phases": [
            {"id": "F1", "trigger": "Z1", "switches": ["S1"], "dur_kind": "lc", "dur": 1.0, "lc": ["L1", "Cp"]},
            {"id": "F2", "trigger": "Z2", "switches": ["S1"], "dur_kind": "lc", "dur": 1.0, "lc": ["L1", "Cp"]},
        ],
    })

    # Adversarial control 2: mistimed quarter-period hard cut-off + DZ33 clamp
    mistimed = copy.deepcopy(evo_humans.sshi(a, 120e-6))
    mistimed.name = "ctrl-mistimed-dur0.5"
    for ph in mistimed.phases:
        ph.dur = 0.5

    return {
        # 1. Passive rectifiers & multipliers (4)
        "fbr-dact": (evo_humans.fbr(a), a),
        "fbr-dsch": (parse_genome(fbr_dsch_d), a),
        "lit-greinacher-doubler": (pub["lit-greinacher-doubler"], a),
        "lit-cockcroft-cw2": (pub["lit-cockcroft-cw2"], a),
        # 2. Standard, blocked, series, & ZCS SSHI (5)
        "human-sshi-120u": (evo_humans.sshi(a, 120e-6), a),
        "human-sshi-1000u": (evo_humans.sshi(a, 1000e-6), a),
        "ext-zcs-p-sshi": (pub["ext-zcs-p-sshi"], a),
        "lit-p-sshi-blocked": (pub["lit-p-sshi-blocked"], a),
        "known-s-sshi": (evo_humans.KNOWN_TOPOLOGIES["s-sshi"], a),
        # 3. SECE / Rectifier-less / Hybrid / Multi-inductor (6)
        "ext-zcs-sece": (pub["ext-zcs-sece"], a),
        "lit-dssh": (pub["lit-dssh"], a),
        "lit-saece": (pub["lit-saece"], a),
        "lit-biased-sece": (pub["lit-biased-sece"], a),
        "lit-energy-investing": (pub["lit-energy-investing"], a),
        "lit-hybrid-sshi-heavy": (pub["lit-hybrid-sshi-heavy"], a),
        # 4. Inductorless SSHC & FCR switched-capacitor arrays (4)
        "lit-sshc-1cap": (pub["lit-sshc-1cap"], a_caps),
        "human-sshc-2cap": (core_library.sshc_multi(2, a.cp_f), a_caps),
        "human-sshc-4cap": (core_library.sshc_multi(4, a.cp_f), a_caps),
        "ext-fcr-7phase": (pub["ext-fcr-7phase"], a_caps),
        # 5. DSL v2 repeat/burst + multi-detector (2)
        "ext-nstep-sshi-5step": (pub["ext-nstep-sshi-5step"], a),
        "ext-sense-and-track": (pub["ext-sense-and-track"], a),
        # 6. Strongly coupled high-Qm stress tests (2)
        "coupled-sshi-120u": (evo_humans.sshi(a_coupled, 120e-6), a_coupled),
        "coupled-zcs-p-sshi": (pub["ext-zcs-p-sshi"], a_coupled),
        # 7. Adversarial controls (2)
        "ctrl-single-switch-sshi": (single_sw, a),
        "ctrl-mistimed-dur0.5": (mistimed, a),
    }


def validate_fast_vs_ltspice(
    a: Arena,
    sim,
    circuits: Optional[Dict[str, Genome]] = None,
) -> dict:
    """Validate fast_solver against LTspice across a circuit suite (default: 25 stratified topologies).

    Compares matched-V_rect pure solver accuracy (Mode A) and end-to-end V_rect-swept gain (Mode B),
    reporting Spearman rank correlation, median/p90 relative errors, and feasibility agreement."""
    from .fast_solver import fast_evaluate_genome, fast_point

    if circuits is None:
        suite = default_validation_circuits(a)
    else:
        suite = {k: (v if isinstance(v, tuple) else (v, a)) for k, v in circuits.items()}

    rows: List[dict] = []
    lt_matched_g: List[float] = []
    fast_matched_g: List[float] = []
    lt_swept_g: List[float] = []
    fast_swept_g: List[float] = []
    rel_errs_matched: List[float] = []
    feas_matches: List[bool] = []
    fast_ms_list: List[float] = []

    for name, (g, ar) in suite.items():
        ev_lt = evaluate_genome(g, ar, sim, f"fastval-{name}")
        ev_fast = fast_evaluate_genome(g, ar, n_cycles=None)
        fast_ms_list.append(float(ev_fast.elapsed_ms))

        pt_matched = None
        rel_err_m = None
        if ev_lt.ok:
            pt_matched = fast_point(g, ar, ev_lt.vrect, n_cycles=None)
            if pt_matched.ok:
                lt_matched_g.append(float(ev_lt.g_net))
                fast_matched_g.append(float(pt_matched.g_net))
                rel_err_m = abs(pt_matched.g_net - ev_lt.g_net) / max(abs(ev_lt.g_net), 0.1)
                rel_errs_matched.append(rel_err_m)
                feas_matches.append(bool(pt_matched.feasible))  # ev_lt.ok implies LTspice feasible at ev_lt.vrect
        elif "voltage rating" in (ev_lt.error or "").lower() and ev_fast.ok:
            feas_matches.append(not ev_fast.feasible)

        if ev_lt.ok and ev_fast.ok:
            lt_swept_g.append(float(ev_lt.g_net))
            fast_swept_g.append(float(ev_fast.g_net if ev_fast.feasible else 0.0))

        rows.append({
            "name": name,
            "arena": ar.id,
            "k2": ar.k2,
            "qm": ar.qm,
            "lt_ok": bool(ev_lt.ok),
            "g_lt": round(float(ev_lt.g_net), 4) if ev_lt.ok else None,
            "vrect_lt": round(float(ev_lt.vrect), 4) if ev_lt.ok else None,
            "lt_error": ev_lt.error,
            "fast_ok": bool(ev_fast.ok),
            "fast_feasible": bool(ev_fast.feasible),
            "g_fast": round(float(ev_fast.g_net), 4) if ev_fast.ok else None,
            "vrect_fast": round(float(ev_fast.vrect), 4) if ev_fast.ok else None,
            "g_fast_at_lt_vrect": round(float(pt_matched.g_net), 4) if (pt_matched and pt_matched.ok) else None,
            "fast_feasible_at_lt_vrect": bool(pt_matched.feasible) if (pt_matched and pt_matched.ok) else None,
            "rel_err_matched": round(float(rel_err_m), 4) if rel_err_m is not None else None,
            "fast_ms": round(float(ev_fast.elapsed_ms), 2),
        })

    rho_m = spearman_rho(lt_matched_g, fast_matched_g)
    rho_s = spearman_rho(lt_swept_g, fast_swept_g)
    sorted_errs = sorted(rel_errs_matched)
    med_err = statistics.median(sorted_errs) if sorted_errs else None
    p90_err = sorted_errs[min(len(sorted_errs) - 1, math.ceil(0.9 * len(sorted_errs)) - 1)] if sorted_errs else None
    feas_agree = (sum(1 for ok in feas_matches if ok) / len(feas_matches)) if feas_matches else None
    med_ms = statistics.median(fast_ms_list) if fast_ms_list else None
    passed = bool(
        (rho_m is None or rho_m >= 0.90)
        and (med_err is None or med_err <= 0.10)
        and (feas_agree is None or feas_agree >= 0.85)
    )
    return {
        "n_circuits": len(rows),
        "n_matched": len(lt_matched_g),
        "spearman_rho_matched": round(rho_m, 4) if rho_m is not None else None,
        "spearman_rho_swept": round(rho_s, 4) if rho_s is not None else None,
        "median_rel_err_matched": round(med_err, 4) if med_err is not None else None,
        "p90_rel_err_matched": round(p90_err, 4) if p90_err is not None else None,
        "feasibility_agreement": round(feas_agree, 4) if feas_agree is not None else None,
        "median_fast_ms": round(med_ms, 2) if med_ms is not None else None,
        "passed": passed,
        "rows": rows,
    }
