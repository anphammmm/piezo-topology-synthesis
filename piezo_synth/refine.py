"""Value tuning for a fixed topology: coordinate search, multiplicative for R/C/L/ton, additive for phase."""
from __future__ import annotations

import random
from typing import Callable, List, Optional, Tuple

from .circuit import Circuit, design_hash, get_param, numeric_params, with_param
from .evaluate import Evaluation, is_better

MIN_FACTOR = 1.05
MIN_ADD = 0.005


def _initial_step(fld: str) -> float:
    if fld == "phase":
        return 0.05
    if fld == "ton":
        return 1.3
    return 2.0


def refine(circuit: Circuit, start: Evaluation, evaluate_fn: Callable[[Circuit], Evaluation], budget: int,
           rng: random.Random, should_stop: Callable[[], bool] = lambda: False, state: Optional[dict] = None
           ) -> Tuple[Circuit, Evaluation, List[Tuple[Circuit, Evaluation]]]:
    """Return (best circuit, its evaluation, every (circuit, evaluation) tried in this call).

    Stops as soon as the best design meets the whole spec (all_pass). `state` (a dict, filled in place) makes
    the search resumable: a call interrupted by should_stop() leaves state["finished"] False, and the next call
    with the same state continues from the best design and step sizes reached so far (`circuit` and `start` are
    then ignored); state["finished"] becomes True when the search ended by itself (spec met, steps converged or
    `budget` evaluations used in that call)."""
    st = state if state is not None else {}
    params = numeric_params(circuit)
    tried: List[Tuple[Circuit, Evaluation]] = []
    if "best" in st:
        best, best_ev = st["best"], st["best_ev"]
    else:
        best, best_ev = circuit, start
        st.update(best=best, best_ev=best_ev, step={p: _initial_step(p[1]) for p in params}, seen=set(),
                  finished=False)
    if not params or budget <= 0 or best_ev.all_pass:
        st["finished"] = True
        st["reason"] = "spec_met" if best_ev.all_pass else ("no_parameters" if not params else "budget")
        return best, best_ev, tried
    ncomp = len(circuit.components)
    step, seen = st["step"], st["seen"]

    def small(p) -> bool:
        return step[p] < (MIN_ADD if p[1] == "phase" else MIN_FACTOR)

    def keep(b, e):
        st["best"], st["best_ev"] = b, e

    while len(tried) < budget and not all(small(p) for p in params):
        improved = False
        order = list(params)
        rng.shuffle(order)
        for p in order:
            if small(p):
                continue
            cid, fld = p
            cur = get_param(best, cid, fld)
            if fld == "phase":
                cands = [cur + step[p], cur - step[p]]
            else:
                cands = [cur * step[p], cur / step[p]]
            for v in cands:
                if len(tried) >= budget:
                    st["finished"], st["reason"] = True, "budget"
                    return best, best_ev, tried
                if should_stop():
                    return best, best_ev, tried
                cand = with_param(best, cid, fld, v)
                newv = get_param(cand, cid, fld)
                key = (p, round(newv, 15), design_hash(best))
                if abs(newv - cur) <= 1e-15 * max(1.0, abs(cur)) or key in seen:
                    continue   # clamped at a bound, or already tried from this point
                seen.add(key)
                ev = evaluate_fn(cand)
                tried.append((cand, ev))
                if is_better(ev, best_ev, ncomp, ncomp):
                    best, best_ev = cand, ev
                    keep(best, best_ev)
                    improved = True
                    if best_ev.all_pass:
                        st["finished"], st["reason"] = True, "spec_met"
                        return best, best_ev, tried
                    break
        if not improved:
            for p in params:
                step[p] = step[p] / 2 if p[1] == "phase" else step[p] ** 0.5
    st["finished"] = True
    st["reason"] = "converged" if all(small(p) for p in params) else "budget"
    return best, best_ev, tried
