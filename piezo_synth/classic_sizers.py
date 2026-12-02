"""Classical value-sizing optimisers to compare with the evolution strategy (sizer.py): simulated annealing and a
genetic algorithm in the same log-parameter space, with the same ask/tell interface, budget and stopping rules
(spec met, budget used, converged), so the search and sizebench.py can use any of them."""
from __future__ import annotations

import math
import random
from typing import List, Optional

from .circuit import Circuit, design_hash, get_param, numeric_params, with_param
from .evaluate import Evaluation, is_better
from .sizer import PHASE_SCALE, SIGMA_MIN, Sizer

SIZERS = ("es", "sa", "ga")


def _genome(c: Circuit, params) -> List[float]:
    """Log of every value (phase stays additive, scaled so one unit is PHASE_SCALE periods)."""
    return [get_param(c, cid, f) / PHASE_SCALE if f == "phase" else math.log(get_param(c, cid, f))
            for cid, f in params]


def _build(c: Circuit, params, g: List[float]) -> Circuit:
    for (cid, f), x in zip(params, g):
        c = with_param(c, cid, f, x * PHASE_SCALE if f == "phase" else math.exp(x))
    return c


class _ClassicSizer:
    """Shared bookkeeping, as in Sizer: best, best_ev, n_evals, generations, budget, done, reason, params."""

    def __init__(self, circuit: Circuit, start_ev: Evaluation, budget: int, rng: random.Random, lam: int = 8):
        self.params = numeric_params(circuit)
        self.start = circuit
        self.best, self.best_ev = circuit, start_ev
        self.ncomp = len(circuit.components)
        self.budget, self.rng, self.lam = budget, rng, max(1, lam)
        self.n_evals = self.generations = 0
        self.seen = {design_hash(circuit)}
        self.done, self.reason = False, ""
        self.sigma = 0.6
        self._check_done()

    def _check_done(self) -> None:
        if self.done:
            return
        if self.best_ev.all_pass:
            self.done, self.reason = True, "spec_met"
        elif not self.params:
            self.done, self.reason = True, "no_parameters"
        elif self.n_evals >= self.budget:
            self.done, self.reason = True, "budget"
        elif self.sigma < SIGMA_MIN:
            self.done, self.reason = True, "converged"

    def _fresh(self, make) -> List[Circuit]:
        """Up to min(lam, budget left) new designs from make(); none seen before."""
        if self.done:
            return []
        n = min(self.lam, self.budget - self.n_evals)
        out, tries = [], 0
        while len(out) < n and tries < 50 * n:
            tries += 1
            c = make()
            h = design_hash(c)
            if h not in self.seen:
                self.seen.add(h)
                out.append(c)
        if not out:
            self.done, self.reason = True, "converged"
        return out

    def _record(self, circuits: List[Circuit], evs: List[Evaluation]) -> Optional[Circuit]:
        self.n_evals += len(circuits)
        self.generations += 1
        improved = None
        for c, ev in zip(circuits, evs):
            if is_better(ev, self.best_ev, self.ncomp, self.ncomp):
                self.best, self.best_ev, improved = c, ev, c
        return improved


class AnnealingSizer(_ClassicSizer):
    """Simulated annealing on one design, a batch of lam Gaussian moves (log space) per generation. The best move
    of a batch replaces the current design if better, else with probability exp(delta / T). T and the step size
    fall each generation (T = T0 * cooling^g, sigma = 0.6 * sqrt(T / T0))."""

    def __init__(self, circuit, start_ev, budget, rng, lam: int = 8, t0: float = 2.0, cooling: float = 0.85):
        super().__init__(circuit, start_ev, budget, rng, lam)
        self.t0, self.T, self.cooling = t0, t0, cooling
        self.cur, self.cur_ev = circuit, start_ev

    def _move(self) -> Circuit:
        g = _genome(self.cur, self.params)
        return _build(self.cur, self.params, [x + self.rng.gauss(0.0, 1.0) * self.sigma for x in g])

    def ask(self) -> List[Circuit]:
        return self._fresh(self._move)

    def tell(self, circuits: List[Circuit], evs: List[Evaluation]) -> Optional[Circuit]:
        improved = self._record(circuits, evs)
        if circuits:
            c, ev = max(zip(circuits, evs), key=lambda x: x[1].scalar)
            delta = ev.scalar - self.cur_ev.scalar
            if delta >= 0 or self.rng.random() < math.exp(delta / max(self.T, 1e-9)):
                self.cur, self.cur_ev = c, ev
        self.T *= self.cooling
        self.sigma = 0.6 * math.sqrt(self.T / self.t0)
        self._check_done()
        return improved


class GeneticSizer(_ClassicSizer):
    """Real-coded genetic algorithm: population lam, size-2 tournaments, blend crossover (BLX-0.5) of the log
    genomes, Gaussian mutation (sigma 0.3, falling 5 % a generation), elitism 1. The first generation is lam
    mutations of the start design."""

    def __init__(self, circuit, start_ev, budget, rng, lam: int = 8, sigma: float = 0.3, decay: float = 0.95):
        super().__init__(circuit, start_ev, budget, rng, lam)
        self.sigma, self.decay = sigma, decay
        self.pop = [(circuit, start_ev)]

    def _pick(self):
        a, b = self.rng.choice(self.pop), self.rng.choice(self.pop)
        return a if a[1].scalar >= b[1].scalar else b

    def _child(self) -> Circuit:
        ga = _genome(self._pick()[0], self.params)
        gb = _genome(self._pick()[0], self.params)
        g = [x + self.rng.uniform(-0.5, 1.5) * (y - x) for x, y in zip(ga, gb)]
        return _build(self.start, self.params, [x + self.rng.gauss(0.0, 1.0) * self.sigma for x in g])

    def ask(self) -> List[Circuit]:
        return self._fresh(self._child)

    def tell(self, circuits: List[Circuit], evs: List[Evaluation]) -> Optional[Circuit]:
        improved = self._record(circuits, evs)
        elite = max(self.pop, key=lambda x: x[1].scalar)
        kids = sorted(zip(circuits, evs), key=lambda x: -x[1].scalar)[:self.lam - 1]
        self.pop = [elite] + kids
        self.sigma *= self.decay
        self._check_done()
        return improved


def make_sizer(kind: str, circuit: Circuit, start_ev: Evaluation, budget: int, rng: random.Random, lam: int = 8):
    if kind == "es":
        return Sizer(circuit, start_ev, budget, rng, lam=lam)
    if kind == "sa":
        return AnnealingSizer(circuit, start_ev, budget, rng, lam=lam)
    if kind == "ga":
        return GeneticSizer(circuit, start_ev, budget, rng, lam=lam)
    raise ValueError(f"unknown sizer {kind!r}; one of {', '.join(SIZERS)}")
