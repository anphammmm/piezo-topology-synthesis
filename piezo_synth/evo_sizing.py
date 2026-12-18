"""Size one genome with CMA-ES: component values and phase durations in log space, plus V_rect
(linear), all in one search; each generation is one batch of simulations. IPOP: when the search
stops and budget remains, restart from the best point with a doubled population. The best genome is
then scored the standard way (V_rect search by evaluate_genome).

The starting point is simulated first and is the best point until a better one is found, so sizing never
returns worse than the genome it was given. Flip durations work in narrow corridors (a flip that ends far from
the inductor current's zero leaves a residual current that breaks the voltage rating), so they take smaller
steps than component values, and a generation that falls off the corridor entirely sends the search back to
the best point with a halved step instead of letting it drift."""
from __future__ import annotations

import math
from typing import Dict, List, Optional, Tuple

from .evo_arena import Arena, ClassLimits
from .evo_cmaes import CMAES
from .evo_eval import AVG_CYCLES, ArenaEval, _point, active_vrect_min, evaluate_genome
from .evo_genome import Genome, hardware, param_bounds, param_values, params, with_params
from .evo_netlist import build_arena_netlist

SIGMA0 = 0.5          # in log space: a factor of about 1.6 per sigma (component values)
STEP_DUR = 0.15       # first step of a phase duration, in log space: about 16 %
STEP_VRECT = 0.5      # first step of V_rect, in volts
FAIL_F = 1e3          # a failed simulation ranks below every working one
INFEASIBLE_F = 1e2    # above the voltage rating: ranked by how far above
OUT_OF_CLASS_F = 5e2  # sized out of the hardware class: not simulated, ranked by how far out


def class_excess(g: Genome, limits: Optional[ClassLimits]) -> float:
    """How far the sized values put the genome outside the class (0 = inside): relative excess of the
    total inductance and of the total capacitance."""
    if limits is None:
        return 0.0
    hw = hardware(g)
    out = max(0.0, hw["l_total_h"] / limits.l_total_h - 1) if limits.l_total_h > 0 else 0.0
    if hw["c_flying_f"] > 0:
        out += max(0.0, hw["c_flying_f"] / limits.c_flying_f - 1) if limits.c_flying_f > 0 else 1.0
    return out if out > 1e-9 else 0.0


def default_v_margin(a: Arena) -> float:
    """Recommended nominal sizing margin below V_rating (0.18 V on a 5 V arena -> 4.82 V safe ceiling)
    so +/-10 % L/Cp and +/-3 % timer Monte Carlo draws do not trip the hard 5.0 V breakdown cliff."""
    return min(0.18, 0.036 * float(a.v_rating))


def _margin_penalty(vmax_abs: float, a: Arena, v_margin: float) -> float:
    if v_margin <= 0.0:
        return 0.0
    over = max(0.0, float(vmax_abs) - (a.v_rating - v_margin))
    if over <= 0.0:
        return 0.0
    # Smooth linear + quadratic repulsion: ~4.03 G-units at +0.18 V (5.00 V), strictly below INFEASIBLE_F.
    return 8.0 * over + 80.0 * over * over


def effective_sizing_dim(g: Genome) -> int:
    """Effective sizing complexity combining tunable parameters (+ V_rect) and structural stage count."""
    d_param = len(params(g)) + 1
    d_struct = len([c for c in g.components if c.type in ("C", "L", "S")]) // 2 + len(g.phases) // 2
    return max(d_param, d_struct)


def adaptive_sizing_budget(
    g: Genome,
    base_budget: int,
    base_warmstart: int = 0,
    base_popsize: int = 8,
) -> Tuple[int, int, int]:
    """Scale (ltspice_budget, fast_warmstart_evals, popsize) with circuit complexity for real runs (base_budget >= 100)."""
    b = int(base_budget)
    w = int(base_warmstart)
    p = max(4, int(base_popsize))
    if b < 100:
        return b, w, p
    d_eff = effective_sizing_dim(g)
    if d_eff <= 6:
        return b, w, max(p, 8)
    if d_eff <= 11:
        return max(b, 32 * d_eff), (max(w, 36 * d_eff) if w > 0 else 0), max(p, 10)
    if d_eff <= 18:
        return max(b, 36 * d_eff), (max(w, 45 * d_eff) if w > 0 else 0), max(p, 12)
    return min(800, max(b, 38 * d_eff)), (min(1000, max(w, 50 * d_eff)) if w > 0 else 0), max(p, 16)


def _fitness(p, a: Arena, v_margin: float = 0.0) -> float:
    if not p.ok:
        return FAIL_F
    if not p.feasible:
        return INFEASIBLE_F + max(0.0, p.meas.get("vmax_abs", 0.0) - a.v_rating)
    return -p.g_net + _margin_penalty(p.meas.get("vmax_abs", 0.0), a, v_margin)


def _fast_fitness(fp, a: Arena, v_margin: float = 0.0) -> float:
    if not fp.ok:
        return FAIL_F
    if not fp.feasible:
        return INFEASIBLE_F + max(0.0, fp.vmax_abs - a.v_rating)
    return -fp.g_net + _margin_penalty(fp.vmax_abs, a, v_margin)


def _fast_warmstart(x0: List[float], bounds: List[Tuple[float, float]], scale: List[float],
                    decode, limits: Optional[ClassLimits], a: Arena,
                    max_evals: int, seed: int, popsize: int,
                    v_margin: float = 0.0) -> Optional[List[float]]:
    """Run an offline fast-solver CMA-ES warm-start (0 LTspice sims). Returns an improved parameter
    vector x_warm (in raw x coordinates) if fast_point improved strictly over x0, else None."""
    from .fast_solver import fast_default_cycles, fast_point

    nc = min(30, fast_default_cycles(a, avg_cycles=4))

    def f_one(x: List[float]) -> float:
        gg, vr = decode(x)
        exc = class_excess(gg, limits)
        if exc > 0.0:
            return OUT_OF_CLASS_F + exc
        fp = fast_point(gg, a, vr, n_cycles=nc, avg_cycles=4)
        return _fast_fitness(fp, a, v_margin=v_margin)

    f0 = f_one(x0)
    best_f, best_x = f0, list(x0)
    used = 1
    lam = max(4, min(popsize, max_evals - used))
    if max_evals - used < lam:
        return None
    start = list(x0)
    restart = 0
    while max_evals - used >= lam:
        es = CMAES([v / s for v, s in zip(start, scale)], SIGMA0, popsize=lam, seed=seed + 7000 + 1000 * restart,
                   bounds=[(lo / s, hi / s) for (lo, hi), s in zip(bounds, scale)], tolx=1e-4, tolfun=1e-4,
                   plateau=INFEASIBLE_F)
        while es.stop() is None and max_evals - used >= lam:
            zs = es.ask()
            xs = [[v * s for v, s in zip(z, scale)] for z in zs]
            fs = [f_one(x) for x in xs]
            used += len(xs)
            for x, f in zip(xs, fs):
                if f < best_f:
                    best_f, best_x = f, list(x)
            es.tell(zs, fs)
            if min(fs) >= INFEASIBLE_F and best_f < INFEASIBLE_F:
                es.recenter([v / s for v, s in zip(best_x, scale)], 0.5)
        restart += 1
        lam *= 2
        start = list(best_x)
    if best_f < f0 - 1e-9 and any(abs(a_ - b_) > 1e-6 for a_, b_ in zip(best_x, x0)):
        return best_x
    return None


def _fast_rank(ev) -> Tuple[int, float]:
    """Higher is better: feasible positive > infeasible (lower vmax) > failed."""
    if not ev.ok:
        return (0, -math.inf)
    if not ev.feasible:
        return (1, -float(ev.vmax_abs))
    return (2, float(ev.g_net))


def fast_micro_size(
    g: Genome,
    a: Arena,
    evals: int = 24,
    seed: int = 0,
    limits: Optional[ClassLimits] = None,
    n_cycles: Optional[int] = 12,
    avg_cycles: int = 4,
    v_margin: float = 0.0,
) -> Tuple[Genome, object]:
    """Ultra-fast Python CMA-ES sizing over fast_point (< 1 s) respecting ClassLimits.

    Strictly elitist: evaluates x0 first and never returns worse than g's initial fast evaluation.
    Returns (best_genome, best_fast_eval) with fast_evaluate_genome populated at (n_cycles, avg_cycles)."""
    from .fast_solver import fast_default_cycles, fast_evaluate_genome, fast_point

    nc = fast_default_cycles(a, avg_cycles) if n_cycles is None else int(n_cycles)
    ps = params(g)
    if not ps or evals <= 0:
        return g, fast_evaluate_genome(g, a, n_cycles=nc, avg_cycles=avg_cycles)

    lo_v = active_vrect_min(g, a)
    hi_v = float(a.vrect_range[1])
    pb = param_bounds(g)
    if limits is not None:
        comps = {x.id: x for x in g.components}
        pb = [(lo, min(hi, limits.l_total_h)) if kind == "comp" and comps[i].type == "L" and limits.l_total_h > 0
              else (lo, min(hi, limits.c_flying_f)) if kind == "comp" and comps[i].type == "C" and limits.c_flying_f > 0
              else (lo, hi) for (kind, i, _f), (lo, hi) in zip(ps, pb)]

    # Compact 3c/1c inner transient keeps micro-CMA-ES < 1 s while final winner is evaluated at (nc, avg_cycles)
    nc_in = min(nc, 3)
    avg_in = 1
    raw_vals = param_values(g)
    x0_params = [math.log(min(max(v, lo), hi)) for v, (lo, hi) in zip(raw_vals, pb)]

    # Quick 3-point V_rect probe on initial g (sharing matrix inverse cache) to pick best starting V_rect
    v_eff_top = max(lo_v, a.v_rating - max(0.0, v_margin))
    v_lo = min(max(0.5 * a.voc_v, lo_v), hi_v)
    v_mid = min(max(0.45 * v_eff_top, lo_v), hi_v)
    v_hi = min(max(0.88 * v_eff_top, lo_v), hi_v)
    probe_vs: List[float] = []
    for vp in (v_lo, v_mid, v_hi):
        if all(abs(vp - prev) > 0.1 for prev in probe_vs):
            probe_vs.append(vp)
    g_init = with_params(g, [math.exp(v) for v in x0_params])
    exc_init = class_excess(g_init, limits)
    inv_c: dict = {}
    dio_c: dict = {}
    f0 = math.inf
    v0 = v_mid
    for vp in probe_vs:
        if exc_init > 0.0:
            fp_f = OUT_OF_CLASS_F + exc_init
        else:
            fp = fast_point(g_init, a, vp, n_cycles=nc_in, avg_cycles=avg_in, _inv_cache=inv_c, _dio_rhs_cache=dio_c)
            fp_f = _fast_fitness(fp, a, v_margin=v_margin)
        if fp_f < f0:
            f0 = fp_f
            v0 = vp

    healthy0 = bool(f0 < -0.25)
    if not healthy0:
        v0 = v_mid
    micro_step_dur = 0.035 if healthy0 else 0.30
    x0 = x0_params + [v0]
    bounds = [(math.log(lo), math.log(hi)) for lo, hi in pb] + [(lo_v, hi_v)]
    scale = [micro_step_dur / SIGMA0 if (kind == "phase" and _f == "dur") else 1.0
             for kind, _i, _f in ps] + [STEP_VRECT / SIGMA0]

    def decode(x: List[float]) -> Tuple[Genome, float]:
        return with_params(g, [math.exp(v) for v in x[:-1]]), x[-1]

    def f_one(x: List[float]) -> float:
        gg, vr = decode(x)
        exc = class_excess(gg, limits)
        if exc > 0.0:
            return OUT_OF_CLASS_F + exc
        fp = fast_point(gg, a, vr, n_cycles=nc_in, avg_cycles=avg_in)
        return _fast_fitness(fp, a, v_margin=v_margin)

    best_f, best_x = f0, list(x0)
    used = len(probe_vs)

    # Probe nominal LC durations (dur=1.0 half-period, fallback dur=0.5 quarter-period for SECE) if off-resonance
    if (not healthy0) and evals - used >= 1 and any(kind == "phase" and _f == "dur" for kind, _i, _f in ps):
        ph_map = {ph.id: ph for ph in g.phases}
        for nom_d in (1.0, 0.5):
            if evals - used < 1 or best_f < -1.0:
                break
            x_nom = list(x0)
            changed_nom = False
            for idx_p, ((kind, pid, fld), (lo, hi)) in enumerate(zip(ps, pb)):
                if kind == "phase" and fld == "dur" and ph_map[pid].dur_kind == "lc":
                    target = math.log(min(max(nom_d, lo), hi))
                    if abs(x_nom[idx_p] - target) > 0.05:
                        x_nom[idx_p] = target
                        changed_nom = True
            if changed_nom:
                g_nom, _ = decode(x_nom)
                if class_excess(g_nom, limits) <= 0.0:
                    inv_n: dict = {}
                    dio_n: dict = {}
                    nom_vs = [v_mid] + ([v_hi] if abs(v_hi - v_mid) > 0.1 else [])
                    for vn in nom_vs:
                        if evals - used < 1:
                            break
                        fpn = fast_point(g_nom, a, vn, n_cycles=nc_in, avg_cycles=avg_in,
                                         _inv_cache=inv_n, _dio_rhs_cache=dio_n)
                        fn = _fast_fitness(fpn, a, v_margin=v_margin)
                        used += 1
                        if fn < best_f:
                            best_f = fn
                            best_x = list(x_nom[:-1]) + [vn]
                        if vn == v_mid and fn >= -1.0:
                            break  # off-resonance at v_mid -> skip v_hi and try next nom_d
        if best_f < -1.0:
            # Rescued into clean non-ringing corridor: tighten dur step so CMA-ES tunes L/C/V_rect without tripping vmax
            scale = [0.035 / SIGMA0 if (kind == "phase" and _f == "dur") else 1.0
                     for kind, _i, _f in ps] + [STEP_VRECT / SIGMA0]

    lam = max(4, min(6, evals - used))
    start = list(best_x)
    restart = 0
    while evals - used >= lam:
        es = CMAES([v / s for v, s in zip(start, scale)], SIGMA0, popsize=lam, seed=seed + 1000 * restart,
                   bounds=[(lo / s, hi / s) for (lo, hi), s in zip(bounds, scale)], tolx=1e-4, tolfun=1e-4,
                   plateau=INFEASIBLE_F)
        while es.stop() is None and evals - used >= lam:
            zs = es.ask()
            xs = [[v * s for v, s in zip(z, scale)] for z in zs]
            fs = [f_one(x) for x in xs]
            used += len(xs)
            for x, f in zip(xs, fs):
                if f < best_f:
                    best_f, best_x = f, list(x)
            es.tell(zs, fs)
            if min(fs) >= INFEASIBLE_F and best_f < INFEASIBLE_F:
                es.recenter([v / s for v, s in zip(best_x, scale)], 0.5)
        restart += 1
        lam *= 2
        start = list(best_x)

    # Compare x0 at cand's V_rect (reusing inv_c/dio_c) so pure V_rect shift never triggers redundant full evals
    if exc_init <= 0.0 and all(abs(best_x[-1] - vp) > 0.05 for vp in probe_vs):
        fp0_v = fast_point(g_init, a, best_x[-1], n_cycles=nc_in, avg_cycles=avg_in,
                           _inv_cache=inv_c, _dio_rhs_cache=dio_c)
        f0 = min(f0, _fast_fitness(fp0_v, a, v_margin=v_margin))

    min_margin = 0.02 if healthy0 else 1e-9
    if best_f >= f0 - min_margin or not any(abs(a_ - b_) > 1e-6 for a_, b_ in zip(best_x[:-1], x0_params)):
        return g, fast_evaluate_genome(g, a, n_cycles=nc, avg_cycles=avg_cycles)
    cand_g, _cand_v = decode(best_x)
    if class_excess(cand_g, limits) > 0.0:
        return g, fast_evaluate_genome(g, a, n_cycles=nc, avg_cycles=avg_cycles)
    fev_cand = fast_evaluate_genome(cand_g, a, n_cycles=nc, avg_cycles=avg_cycles)
    # Guarantee strict elitism against g's full fast evaluation (skip fev0 only when initial probes were clearly dead and cand is strong)
    if (not healthy0) and fev_cand.ok and fev_cand.feasible and fev_cand.g_net > 1.0:
        return cand_g, fev_cand
    fev0 = fast_evaluate_genome(g, a, n_cycles=nc, avg_cycles=avg_cycles)
    if _fast_rank(fev_cand) >= _fast_rank(fev0):
        return cand_g, fev_cand
    return g, fev0


def widen_zcs_watchdogs(g: Genome, min_lc_dur: float = 1.22) -> Optional[Genome]:
    """Return a copy of `g` with `dur >= min_lc_dur` on ZCS-terminated LC phases (`until="zcs:<Lid>"`).

    At nominal L and Cp, hardware ZCS terminates at 1.0 * pi * sqrt(L*Cp), leaving CMA-ES flat above 1.0;
    under +/-10% L and Cp Monte Carlo draws, `sqrt(1.1*1.1)/0.97 = 1.134`, so `dur = 1.0` truncates ZCS early
    in ~50% of MC draws and causes inductive kickback > 5 V. Widening the backup watchdog to 1.22 preserves
    nominal ZCS turn-off while preventing premature timer cutoff across MC corners."""
    import copy
    from .evo_genome import DUR_LIMITS

    hi_lc = DUR_LIMITS["lc"][1]
    target = min(float(min_lc_dur), hi_lc)
    changed = False
    g2 = copy.deepcopy(g)
    for ph in g2.phases:
        if (ph.until or "").startswith("zcs:") and ph.dur_kind == "lc" and 0.75 <= ph.dur < target - 1e-6:
            ph.dur = target
            changed = True
    return g2 if changed else None


def size_genome(g: Genome, a: Arena, sim, budget: int, seed: int, label: str,
                popsize: int = 8, limits: Optional[ClassLimits] = None,
                init_vrect: Optional[float] = None,
                fast_warmstart_evals: int = 0,
                v_margin: float = 0.0,
                min_param_bounds: Optional[Dict[Tuple[str, str, str], float]] = None) -> Tuple[Genome, ArenaEval, int]:
    """limits: keep the sized genome inside this hardware class (pass it for an in-class genome, so that
    sizing cannot buy G with hardware the class does not allow). init_vrect: a V_rect known to work for g
    (its evaluation's optimum) to start from, instead of the middle of the arena's range.
    fast_warmstart_evals: when > 0, run fast Python CMA-ES over fast_point for up to this many fast
    evaluations, then score both original x0 and x_warm in LTspice on generation 0 (elitist).
    min_param_bounds: optional per-parameter lower bounds {(kind, id, field): min_val} used e.g. to preserve
    passive cold-start startup capacitors during CMA-ES sizing."""
    ps = params(g)
    if not ps:
        ev = evaluate_genome(g, a, sim, label)
        return g, ev, 1
    lo_v = active_vrect_min(g, a)
    hi_v = float(a.vrect_range[1])
    pb = param_bounds(g)
    if min_param_bounds:
        pb = [(max(lo, float(min_param_bounds[key])), max(hi, float(min_param_bounds[key])))
              if key in min_param_bounds else (lo, hi)
              for key, (lo, hi) in zip(ps, pb)]
    if limits is not None:   # no single inductor or capacitor beyond the class total
        comps = {x.id: x for x in g.components}
        def _cap_hi(key, lo, hi):
            kind, i, _f = key
            if kind == "comp" and comps[i].type == "L" and limits.l_total_h > 0:
                hi2 = min(hi, limits.l_total_h)
                return (min(lo, hi2), hi2)
            if kind == "comp" and comps[i].type == "C" and limits.c_flying_f > 0:
                hi2 = min(hi, limits.c_flying_f)
                return (min(lo, hi2), hi2)
            return (lo, hi)
        pb = [_cap_hi(key, lo, hi) for key, (lo, hi) in zip(ps, pb)]
    v0 = 0.5 * (lo_v + hi_v) if init_vrect is None else min(max(float(init_vrect), lo_v), hi_v)
    x0 = [math.log(min(max(v, lo), hi)) for v, (lo, hi) in zip(param_values(g), pb)] + [v0]
    bounds = [(math.log(lo), math.log(hi)) for lo, hi in pb] + [(lo_v, hi_v)]
    # CMA-ES runs on x / scale with one step SIGMA0: per coordinate the first step is SIGMA0 * scale
    scale = [STEP_DUR / SIGMA0 if (kind == "phase" and _f == "dur") else 1.0 for kind, _i, _f in ps] + [STEP_VRECT / SIGMA0]

    def decode(x: List[float]) -> Tuple[Genome, float]:
        return with_params(g, [math.exp(v) for v in x[:-1]]), x[-1]

    def score(xs: List[List[float]], first: int) -> List[float]:
        cands = [decode(x) for x in xs]
        excess = [class_excess(gg, limits) for gg, _vr in cands]
        run = [i for i, e in enumerate(excess) if e == 0.0]
        jobs = [(f"{label}#s{first + i}", build_arena_netlist(cands[i][0], a, cands[i][1], avg_cycles=AVG_CYCLES,
                                                              title=label)) for i in run]
        res = dict(zip(run, sim.run(jobs))) if jobs else {}
        return [OUT_OF_CLASS_F + e if e > 0 else _fitness(_point(gg, a, vr, res[i]), a, v_margin=v_margin)
                for i, ((gg, vr), e) in enumerate(zip(cands, excess))]

    x_warm: Optional[List[float]] = None
    if fast_warmstart_evals > 0 and budget >= 2:
        x_warm = _fast_warmstart(x0, bounds, scale, decode, limits, a, int(fast_warmstart_evals), seed, popsize,
                                 v_margin=v_margin)

    used = 0
    best_f, best_x = math.inf, None
    if x_warm is not None and budget >= 2:
        f0, fw = score([x0, x_warm], 0)
        used = 2
        best_f, best_x = (fw, list(x_warm)) if fw < f0 else (f0, list(x0))
    elif budget >= 1:   # the genome as given: the point to beat
        (best_f,) = score([x0], 0)
        best_x = list(x0)
        used = 1
    start = list(best_x) if best_x is not None else list(x0)
    lam = popsize
    restart = 0
    while budget - used >= lam:
        es = CMAES([v / s for v, s in zip(start, scale)], SIGMA0, popsize=lam, seed=seed + 1000 * restart,
                   bounds=[(lo / s, hi / s) for (lo, hi), s in zip(bounds, scale)], tolx=1e-4, tolfun=1e-4,
                   plateau=INFEASIBLE_F)
        while es.stop() is None and budget - used >= lam:
            zs = es.ask()
            xs = [[v * s for v, s in zip(z, scale)] for z in zs]
            fs = score(xs, used)
            used += len(xs)
            for x, f in zip(xs, fs):
                if f < best_f:
                    best_f, best_x = f, x
            es.tell(zs, fs)
            if min(fs) >= INFEASIBLE_F and best_f < INFEASIBLE_F:   # the whole generation fell off the corridor
                es.recenter([v / s for v, s in zip(best_x, scale)], 0.5)
        restart += 1
        lam *= 2
        start = best_x if best_x is not None else start
    if best_x is None:
        ev = evaluate_genome(g, a, sim, label)
        return g, ev, used + ev.n_sims
    best_g, best_v = decode(best_x)
    if class_excess(best_g, limits) > 0:   # never found an in-class point: keep the original values
        ev = evaluate_genome(g, a, sim, label)
        return g, ev, used + ev.n_sims
    if v_margin > 0.0:
        g_zcs = widen_zcs_watchdogs(best_g)
        if g_zcs is not None and class_excess(g_zcs, limits) == 0.0:
            ev_zcs = evaluate_genome(g_zcs, a, sim, f"{label}#zcs", vrect=round(best_v, 6))
            ev_nom = evaluate_genome(best_g, a, sim, f"{label}#nom", vrect=round(best_v, 6))
            if ev_zcs.ok and (
                not ev_nom.ok
                or (ev_zcs.g_net - _margin_penalty(ev_zcs.vmax_abs, a, v_margin))
                >= (ev_nom.g_net - _margin_penalty(ev_nom.vmax_abs, a, v_margin)) - 0.02
            ):
                best_g = g_zcs
    searched = evaluate_genome(best_g, a, sim, label)
    at_best = evaluate_genome(best_g, a, sim, label, vrect=round(best_v, 6))
    cands_ev = [searched, at_best]
    if v_margin > 0.0:
        # If golden-section evaluate_genome climbed back into the [v_rating - v_margin, v_rating] cliff
        # and at_best is also inside the cliff, probe one backed-off rail so final ev stays MC-safe.
        ok_cands = [e for e in cands_ev if e.ok]
        if ok_cands and all(e.vmax_abs > a.v_rating - v_margin for e in ok_cands):
            v_ref = min(e.vrect for e in ok_cands)
            v_back = round(max(lo_v, v_ref * 0.93), 6)
            if v_back < v_ref - 1e-4:
                cands_ev.append(evaluate_genome(best_g, a, sim, label, vrect=v_back))
        ev = max(
            (e for e in cands_ev if e.ok),
            key=lambda e: e.g_net - _margin_penalty(e.vmax_abs, a, v_margin),
            default=searched,
        )
    else:
        ev = max((e for e in cands_ev if e.ok), key=lambda e: e.g_net, default=searched)
    return best_g, ev, used
