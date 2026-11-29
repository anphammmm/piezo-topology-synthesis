"""Small exact statistics for the benchmark (standard library only)."""
from __future__ import annotations

import math
from typing import Dict, List, Sequence, Tuple

_TOL = 1e-9


def _binom_sf(k: int, n: int, p: float) -> float:
    """P(X >= k) for X ~ Binomial(n, p)."""
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def _binom_cdf(k: int, n: int, p: float) -> float:
    """P(X <= k) for X ~ Binomial(n, p)."""
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, k + 1))


def _bisect(f, lo: float, hi: float, increasing: bool, iters: int = 80) -> float:
    for _ in range(iters):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == increasing:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def clopper_pearson(k: int, n: int, conf: float = 0.95) -> Tuple[float, float]:
    """Exact two-sided confidence interval of a binomial proportion (bisection on the binomial CDF)."""
    if n <= 0:
        return (0.0, 1.0)
    alpha = 1.0 - conf
    lo = 0.0 if k <= 0 else _bisect(lambda p: _binom_sf(k, n, p) - alpha / 2, 0.0, 1.0, increasing=True)
    hi = 1.0 if k >= n else _bisect(lambda p: _binom_cdf(k, n, p) - alpha / 2, 0.0, 1.0, increasing=False)
    return (lo, hi)


def holm(pvals: Dict[str, float]) -> Dict[str, float]:
    """Holm-Bonferroni adjusted p-values."""
    order = sorted(pvals, key=lambda k: pvals[k])
    m = len(order)
    out: Dict[str, float] = {}
    run = 0.0
    for i, k in enumerate(order):
        run = max(run, min(1.0, (m - i) * pvals[k]))
        out[k] = run
    return {k: out[k] for k in pvals}


def exact_stratified_test(strata: Sequence[Tuple[int, int, int, int]]) -> float:
    """Two-sided exact conditional test of a common odds ratio of 1 over strata (a_success, a_runs,
    b_success, b_runs): convolution of the per-stratum hypergeometric laws of a_success. A stratum whose
    support is one point (all successes, all failures or an empty arm) is a point mass and changes nothing."""
    dist: Dict[int, float] = {0: 1.0}
    obs = 0
    for a, na, b, nb in strata:
        k = a + b
        lo, hi = max(0, k - nb), min(k, na)
        obs += a
        if lo == hi:
            dist = {s + lo: p for s, p in dist.items()}
            continue
        total = math.comb(na + nb, k)
        h = {x: math.comb(na, x) * math.comb(nb, k - x) / total for x in range(lo, hi + 1)}
        new: Dict[int, float] = {}
        for s, p in dist.items():
            for x, q in h.items():
                new[s + x] = new.get(s + x, 0.0) + p * q
        dist = new
    p_obs = dist.get(obs, 0.0)
    return min(1.0, sum(p for p in dist.values() if p <= p_obs * (1 + _TOL)))


def kaplan_meier(times: List[float], events: List[bool]) -> List[Tuple[float, float]]:
    """Kaplan-Meier estimate: (event time, survival just after it), event times only."""
    data = sorted(zip(times, events))
    out: List[Tuple[float, float]] = []
    surv = 1.0
    n = len(data)
    i = 0
    while i < n:
        t = data[i][0]
        j = i
        d = 0
        while j < n and data[j][0] == t:
            d += bool(data[j][1])
            j += 1
        if d:
            surv *= 1.0 - d / (n - i)
            out.append((t, surv))
        i = j
    return out


def _logrank_terms(t1, e1, t2, e2) -> Tuple[float, float]:
    """(sum of observed-minus-expected events of group 1, hypergeometric variance) of one stratum."""
    data = [(t, bool(e), 0) for t, e in zip(t1, e1)] + [(t, bool(e), 1) for t, e in zip(t2, e2)]
    oe = var = 0.0
    for t in sorted({t for t, e, _ in data if e}):
        at_risk = [g for tt, _, g in data if tt >= t]
        n, n1 = len(at_risk), at_risk.count(0)
        d = sum(1 for tt, e, _ in data if tt == t and e)
        d1 = sum(1 for tt, e, g in data if tt == t and e and g == 0)
        oe += d1 - d * n1 / n
        if n > 1:
            var += d * (n1 / n) * (1 - n1 / n) * (n - d) / (n - 1)
    return oe, var


def logrank_stratified(strata: Sequence[Tuple[List[float], List[bool], List[float], List[bool]]]) -> float:
    """Stratified log-rank p-value: chi2 = (sum O-E)^2 / sum V over strata (t1, e1, t2, e2), 1 d.o.f."""
    oe = var = 0.0
    for t1, e1, t2, e2 in strata:
        o, v = _logrank_terms(t1, e1, t2, e2)
        oe += o
        var += v
    if var <= 0:
        return 1.0
    return math.erfc(math.sqrt(oe ** 2 / var / 2))


def logrank(t1: List[float], e1: List[bool], t2: List[float], e2: List[bool]) -> float:
    """Two-sample log-rank test p-value (chi-square, 1 degree of freedom)."""
    return logrank_stratified([(t1, e1, t2, e2)])
