"""(mu/mu_w, lambda)-CMA-ES with the default parameters of Hansen's tutorial (arXiv:1604.00772),
in pure Python (the problems here have at most a few tens of parameters, and the simulations dominate
the cost), with box bounds handled by clipping the samples (the clipped points are what is evaluated
and what the update learns from)."""
from __future__ import annotations

import math
import random
from typing import List, Optional, Tuple


def _eigh(a_in: List[List[float]]) -> Tuple[List[float], List[List[float]]]:
    """Eigenvalues and eigenvectors (columns of the returned matrix) of a symmetric matrix, by cyclic
    Jacobi rotations."""
    n = len(a_in)
    a = [row[:] for row in a_in]
    v = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    scale = sum(a[i][i] ** 2 for i in range(n)) or 1.0
    for _sweep in range(100):
        off = sum(a[i][j] ** 2 for i in range(n) for j in range(i + 1, n))
        if off <= 1e-30 * scale:
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                if a[p][q] == 0.0:
                    continue
                theta = (a[q][q] - a[p][p]) / (2.0 * a[p][q])
                t = (1.0 if theta >= 0 else -1.0) / (abs(theta) + math.sqrt(theta * theta + 1.0))
                c = 1.0 / math.sqrt(t * t + 1.0)
                s = t * c
                for k in range(n):
                    akp, akq = a[k][p], a[k][q]
                    a[k][p], a[k][q] = c * akp - s * akq, s * akp + c * akq
                for k in range(n):
                    apk, aqk = a[p][k], a[q][k]
                    a[p][k], a[q][k] = c * apk - s * aqk, s * apk + c * aqk
                for k in range(n):
                    vkp, vkq = v[k][p], v[k][q]
                    v[k][p], v[k][q] = c * vkp - s * vkq, s * vkp + c * vkq
    return [a[i][i] for i in range(n)], v


class CMAES:
    def __init__(self, x0: List[float], sigma0: float, popsize: int = 8, seed: int = 0,
                 bounds: Optional[List[Tuple[float, float]]] = None, tolx: Optional[float] = None,
                 tolfun: float = 1e-12, maxiter: Optional[int] = None, plateau: Optional[float] = None):
        """plateau: fitness values at or above it are penalties (failed or infeasible points). A run whose
        recent values are all penalties is crossing a flat plateau, not converging: tolfun does not stop it."""
        n = len(x0)
        self.n = n
        self.bounds = bounds
        self.plateau = plateau
        self.m = [self._clip(i, float(v)) for i, v in enumerate(x0)]
        self.sigma = float(sigma0)
        self.sigma0 = float(sigma0)
        self.lam = max(2, int(popsize))
        self.mu = self.lam // 2
        w = [math.log(self.mu + 0.5) - math.log(i + 1) for i in range(self.mu)]
        sw = sum(w)
        self.w = [x / sw for x in w]
        self.mueff = 1.0 / sum(x * x for x in self.w)
        self.cs = (self.mueff + 2) / (n + self.mueff + 5)
        self.ds = 1 + 2 * max(0.0, math.sqrt((self.mueff - 1) / (n + 1)) - 1) + self.cs
        self.cc = (4 + self.mueff / n) / (n + 4 + 2 * self.mueff / n)
        self.c1 = 2 / ((n + 1.3) ** 2 + self.mueff)
        self.cmu = min(1 - self.c1, 2 * (self.mueff - 2 + 1 / self.mueff) / ((n + 2) ** 2 + self.mueff))
        self.chin = math.sqrt(n) * (1 - 1 / (4 * n) + 1 / (21 * n * n))
        self.pc = [0.0] * n
        self.ps = [0.0] * n
        self.C = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
        self.B = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
        self.D = [1.0] * n
        self.gen = 0
        self.rng = random.Random(seed)
        self.tolx = 1e-12 * self.sigma0 if tolx is None else tolx
        self.tolfun = tolfun
        self.maxiter = maxiter or int(100 + 150 * (n + 3) ** 2 / math.sqrt(self.lam))
        self.history: List[float] = []
        self._stop: Optional[str] = None

    def _clip(self, i: int, v: float) -> float:
        if self.bounds is None:
            return v
        lo, hi = self.bounds[i]
        return min(max(v, lo), hi)

    def ask(self) -> List[List[float]]:
        out = []
        n = self.n
        for _ in range(self.lam):
            z = [self.rng.gauss(0.0, 1.0) for _ in range(n)]
            dz = [self.D[k] * z[k] for k in range(n)]
            y = [sum(self.B[i][k] * dz[k] for k in range(n)) for i in range(n)]
            out.append([self._clip(i, self.m[i] + self.sigma * y[i]) for i in range(n)])
        return out

    def tell(self, xs: List[List[float]], fs: List[float]) -> None:
        n = self.n
        order = sorted(range(len(xs)), key=lambda i: fs[i])[:self.mu]
        ys = [[(xs[i][k] - self.m[k]) / self.sigma for k in range(n)] for i in order]
        yw = [sum(self.w[j] * ys[j][k] for j in range(self.mu)) for k in range(n)]
        self.m = [self._clip(k, self.m[k] + self.sigma * yw[k]) for k in range(n)]
        # C^(-1/2) yw = B D^-1 B^T yw
        bt = [sum(self.B[i][k] * yw[i] for i in range(n)) for k in range(n)]
        bt = [bt[k] / self.D[k] for k in range(n)]
        cy = [sum(self.B[i][k] * bt[k] for k in range(n)) for i in range(n)]
        a = math.sqrt(self.cs * (2 - self.cs) * self.mueff)
        self.ps = [(1 - self.cs) * self.ps[k] + a * cy[k] for k in range(n)]
        nps = math.sqrt(sum(v * v for v in self.ps))
        hs = nps / math.sqrt(1 - (1 - self.cs) ** (2 * (self.gen + 1))) < (1.4 + 2 / (n + 1)) * self.chin
        b = math.sqrt(self.cc * (2 - self.cc) * self.mueff)
        self.pc = [(1 - self.cc) * self.pc[k] + (b * yw[k] if hs else 0.0) for k in range(n)]
        dh = 0.0 if hs else self.cc * (2 - self.cc)
        keep = 1 - self.c1 - self.cmu
        for i in range(n):
            for j in range(i, n):
                rank_mu = sum(self.w[q] * ys[q][i] * ys[q][j] for q in range(self.mu))
                v = (keep * self.C[i][j] + self.c1 * (self.pc[i] * self.pc[j] + dh * self.C[i][j])
                     + self.cmu * rank_mu)
                self.C[i][j] = self.C[j][i] = v
        self.sigma *= math.exp((self.cs / self.ds) * (nps / self.chin - 1))
        lam, vecs = _eigh(self.C)
        self.D = [math.sqrt(max(x, 1e-30)) for x in lam]
        self.B = vecs
        self.gen += 1
        self.history.append(min(fs))
        self._stop = self._check(fs)

    def _check(self, fs: List[float]) -> Optional[str]:
        n = self.n
        if self.gen >= self.maxiter:
            return "maxiter"
        if all(self.sigma * math.sqrt(self.C[i][i]) < self.tolx and self.sigma * abs(self.pc[i]) < self.tolx
               for i in range(n)):
            return "tolx"
        k = 10 + int(math.ceil(30 * n / self.lam))
        if len(self.history) >= k:
            recent = self.history[-k:] + list(fs)
            on_plateau = self.plateau is not None and min(recent) >= self.plateau
            if max(recent) - min(recent) < self.tolfun and not on_plateau:
                return "tolfun"
        return None

    def recenter(self, x: List[float], sigma_factor: float = 0.5) -> None:
        """Move the mean back to x (e.g. the best point so far, when a whole generation fell off a narrow
        feasible corridor) with a smaller step, and forget the evolution paths that led away."""
        self.m = [self._clip(i, float(v)) for i, v in enumerate(x)]
        self.sigma *= sigma_factor
        self.ps = [0.0] * self.n
        self.pc = [0.0] * self.n

    def stop(self) -> Optional[str]:
        return self._stop
