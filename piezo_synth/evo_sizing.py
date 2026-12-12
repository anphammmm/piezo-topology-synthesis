"""Size one genome with CMA-ES: component values and phase durations in log space, plus V_rect
(linear), all in one search; each generation is one batch of simulations. IPOP: when the search
stops and budget remains, restart from the best point with a doubled population. The best genome is
then scored the standard way (V_rect search by evaluate_genome)."""
from __future__ import annotations

import math
from typing import List, Tuple

from .evo_arena import Arena
from .evo_cmaes import CMAES
from .evo_eval import AVG_CYCLES, ArenaEval, _point, evaluate_genome
from .evo_genome import Genome, param_bounds, param_values, params, with_params
from .evo_netlist import build_arena_netlist

SIGMA0 = 0.5          # in log space: a factor of about 1.6 per sigma
FAIL_F = 1e3          # a failed simulation ranks below every working one
INFEASIBLE_F = 1e2    # above the voltage rating: ranked by how far above


def _fitness(p, a: Arena) -> float:
    if not p.ok:
        return FAIL_F
    if not p.feasible:
        return INFEASIBLE_F + p.meas.get("vmax_abs", 0.0) - a.v_rating
    return -p.g_net


def size_genome(g: Genome, a: Arena, sim, budget: int, seed: int, label: str,
                popsize: int = 8) -> Tuple[Genome, ArenaEval, int]:
    ps = params(g)
    if not ps:
        ev = evaluate_genome(g, a, sim, label)
        return g, ev, 1
    lo_v, hi_v = a.vrect_range
    x0 = [math.log(v) for v in param_values(g)] + [0.5 * (lo_v + hi_v)]
    bounds = [(math.log(lo), math.log(hi)) for lo, hi in param_bounds(g)] + [(lo_v, hi_v)]
    # V_rect is linear; give it a step comparable to the log-space ones
    scale = [1.0] * len(ps) + [(hi_v - lo_v) / 4 / SIGMA0]

    def decode(x: List[float]) -> Tuple[Genome, float]:
        return with_params(g, [math.exp(v) for v in x[:-1]]), x[-1]

    used = 0
    best_f, best_x = math.inf, None
    start = list(x0)
    lam = popsize
    restart = 0
    while budget - used >= lam:
        es = CMAES([v / s for v, s in zip(start, scale)], SIGMA0, popsize=lam, seed=seed + 1000 * restart,
                   bounds=[(lo / s, hi / s) for (lo, hi), s in zip(bounds, scale)], tolx=1e-4, tolfun=1e-4)
        while es.stop() is None and budget - used >= lam:
            zs = es.ask()
            xs = [[v * s for v, s in zip(z, scale)] for z in zs]
            cands = [decode(x) for x in xs]
            jobs = [(f"{label}#s{used + i}", build_arena_netlist(gg, a, vr, avg_cycles=AVG_CYCLES, title=label))
                    for i, (gg, vr) in enumerate(cands)]
            res = sim.run(jobs)
            fs = [_fitness(_point(gg, a, vr, r), a) for (gg, vr), r in zip(cands, res)]
            used += len(xs)
            for x, f in zip(xs, fs):
                if f < best_f:
                    best_f, best_x = f, x
            es.tell(zs, fs)
        restart += 1
        lam *= 2
        start = best_x if best_x is not None else start
    if best_x is None:
        ev = evaluate_genome(g, a, sim, label)
        return g, ev, used + ev.n_sims
    best_g, best_v = decode(best_x)
    searched = evaluate_genome(best_g, a, sim, label)
    at_best = evaluate_genome(best_g, a, sim, label, vrect=round(best_v, 6))
    ev = max((e for e in (searched, at_best) if e.ok), key=lambda e: e.g_net, default=searched)
    return best_g, ev, used
