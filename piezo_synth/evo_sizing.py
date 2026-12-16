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
from typing import List, Optional, Tuple

from .evo_arena import Arena, ClassLimits
from .evo_cmaes import CMAES
from .evo_eval import AVG_CYCLES, ArenaEval, _point, evaluate_genome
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


def _fitness(p, a: Arena) -> float:
    if not p.ok:
        return FAIL_F
    if not p.feasible:
        return INFEASIBLE_F + p.meas.get("vmax_abs", 0.0) - a.v_rating
    return -p.g_net


def size_genome(g: Genome, a: Arena, sim, budget: int, seed: int, label: str,
                popsize: int = 8, limits: Optional[ClassLimits] = None,
                init_vrect: Optional[float] = None) -> Tuple[Genome, ArenaEval, int]:
    """limits: keep the sized genome inside this hardware class (pass it for an in-class genome, so that
    sizing cannot buy G with hardware the class does not allow). init_vrect: a V_rect known to work for g
    (its evaluation's optimum) to start from, instead of the middle of the arena's range."""
    ps = params(g)
    if not ps:
        ev = evaluate_genome(g, a, sim, label)
        return g, ev, 1
    lo_v, hi_v = a.vrect_range
    pb = param_bounds(g)
    if limits is not None:   # no single inductor or capacitor beyond the class total
        comps = {x.id: x for x in g.components}
        pb = [(lo, min(hi, limits.l_total_h)) if kind == "comp" and comps[i].type == "L" and limits.l_total_h > 0
              else (lo, min(hi, limits.c_flying_f)) if kind == "comp" and comps[i].type == "C" and limits.c_flying_f > 0
              else (lo, hi) for (kind, i, _f), (lo, hi) in zip(ps, pb)]
    v0 = 0.5 * (lo_v + hi_v) if init_vrect is None else min(max(float(init_vrect), lo_v), hi_v)
    x0 = [min(max(math.log(v), math.log(lo)), math.log(hi)) for v, (lo, hi) in zip(param_values(g), pb)] + [v0]
    bounds = [(math.log(lo), math.log(hi)) for lo, hi in pb] + [(lo_v, hi_v)]
    # CMA-ES runs on x / scale with one step SIGMA0: per coordinate the first step is SIGMA0 * scale
    scale = [STEP_DUR / SIGMA0 if kind == "phase" else 1.0 for kind, _i, _f in ps] + [STEP_VRECT / SIGMA0]

    def decode(x: List[float]) -> Tuple[Genome, float]:
        return with_params(g, [math.exp(v) for v in x[:-1]]), x[-1]

    def score(xs: List[List[float]], first: int) -> List[float]:
        cands = [decode(x) for x in xs]
        excess = [class_excess(gg, limits) for gg, _vr in cands]
        run = [i for i, e in enumerate(excess) if e == 0.0]
        jobs = [(f"{label}#s{first + i}", build_arena_netlist(cands[i][0], a, cands[i][1], avg_cycles=AVG_CYCLES,
                                                              title=label)) for i in run]
        res = dict(zip(run, sim.run(jobs))) if jobs else {}
        return [OUT_OF_CLASS_F + e if e > 0 else _fitness(_point(gg, a, vr, res[i]), a)
                for i, ((gg, vr), e) in enumerate(zip(cands, excess))]

    used = 0
    best_f, best_x = math.inf, None
    if budget >= 1:   # the genome as given: the point to beat
        (best_f,) = score([x0], 0)
        best_x = list(x0)
        used = 1
    start = list(x0)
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
    searched = evaluate_genome(best_g, a, sim, label)
    at_best = evaluate_genome(best_g, a, sim, label, vrect=round(best_v, 6))
    ev = max((e for e in (searched, at_best) if e.ok), key=lambda e: e.g_net, default=searched)
    return best_g, ev, used
