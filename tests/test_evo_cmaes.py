import math
import random
import re
import tempfile
import unittest
from pathlib import Path

from piezo_synth import evo_arena
from piezo_synth.evo_cmaes import CMAES, _eigh
from piezo_synth.evo_sizing import size_genome
from piezo_synth.sim import Simulator
from tests.fakes import FakeBackend
from tests.test_evo_eval import meas
from tests.test_evo_netlist import sshi

A = evo_arena.arena("yue2024_sshi")


def run_es(es, f, max_evals):
    n = 0
    best = math.inf
    while n < max_evals and es.stop() is None:
        xs = es.ask()
        fs = [f(x) for x in xs]
        n += len(xs)
        best = min(best, *fs)
        es.tell(xs, fs)
    return best, n


def random_rotation(n, seed):
    rng = random.Random(seed)
    q = []
    for _ in range(n):   # Gram-Schmidt on random vectors
        v = [rng.gauss(0, 1) for _ in range(n)]
        for u in q:
            d = sum(a * b for a, b in zip(v, u))
            v = [a - d * b for a, b in zip(v, u)]
        s = math.sqrt(sum(a * a for a in v))
        q.append([a / s for a in v])
    return q


class CMAESTest(unittest.TestCase):
    def test_eigh_reconstructs(self):
        rng = random.Random(3)
        m = [[rng.gauss(0, 1) for _ in range(5)] for _ in range(5)]
        s = [[sum(m[i][k] * m[j][k] for k in range(5)) for j in range(5)] for i in range(5)]
        lam, v = _eigh(s)
        for i in range(5):
            for j in range(5):
                r = sum(v[i][k] * lam[k] * v[j][k] for k in range(5))
                self.assertAlmostEqual(r, s[i][j], places=9)

    def test_sphere(self):
        es = CMAES([3.0] * 5, 1.0, popsize=8, seed=0)
        best, n = run_es(es, lambda x: sum(v * v for v in x), 2000)
        self.assertLess(best, 1e-10)
        self.assertLessEqual(n, 2000)

    def test_rotated_ellipsoid(self):
        n = 6
        q = random_rotation(n, 1)

        def f(x):
            y = [sum(q[i][j] * x[j] for j in range(n)) for i in range(n)]
            return sum((1e4 ** (i / (n - 1))) * y[i] ** 2 for i in range(n))
        es = CMAES([1.0] * n, 0.5, popsize=10, seed=1)
        best, _ = run_es(es, f, 4000)
        self.assertLess(best, 1e-8)

    def test_bounds_respected(self):
        b = [(-1.0, 1.0), (0.0, 2.0), (5.0, 6.0)]
        es = CMAES([0.9, 1.9, 5.1], 2.0, popsize=8, seed=2, bounds=b)
        for _ in range(20):
            xs = es.ask()
            for x in xs:
                for v, (lo, hi) in zip(x, b):
                    self.assertTrue(lo <= v <= hi, (v, lo, hi))
            es.tell(xs, [sum(v * v for v in x) for x in xs])

    def test_size_genome_uses_budget(self):
        def fn(text):
            lv = float(re.search(r"^L_L1 \S+ \S+ (\S+)", text, re.M).group(1))
            d1 = float(re.search(r"^Bph_F1 .*delay\(V\(evo_t_Z1\),([^)]+)\)", text, re.M).group(1))
            dur = d1 / (math.pi * math.sqrt(lv * A.cp_f))
            v = float(re.search(r"vrect=(\S+)", text.splitlines()[0]).group(1))
            loss = math.log(lv / 80e-6) ** 2 + ((dur - 0.45) / 0.45) ** 2 + 0.05 * (v - 2.5) ** 2
            return meas(evo_arena.p_fbr_star(A) * (6.0 - 5.0 * loss), vmax=v + 0.5)
        sim = Simulator(FakeBackend(fn), Path(tempfile.mkdtemp()), workers=8)
        g, ev, used = size_genome(sshi(), A, sim, budget=300, seed=0, label="t")
        self.assertTrue(ev.ok, ev.error)
        self.assertLessEqual(used, 300)
        lv = next(x.value for x in g.components if x.id == "L1")
        self.assertLess(abs(lv / 80e-6 - 1), 0.05)
        self.assertLess(abs(g.phases[0].dur / 0.45 - 1), 0.05)
        self.assertGreater(ev.g_net, 5.9)


    def test_size_genome_stays_in_the_hardware_class(self):
        # the fake rewards more inductance without bound: with the class limits the sizer must stop at
        # 120 uH total, so an in-class child stays in class
        def fn(text):
            lv = float(re.search(r"^L_L1 \S+ \S+ (\S+)", text, re.M).group(1))
            v = float(re.search(r"vrect=(\S+)", text.splitlines()[0]).group(1))
            return meas(evo_arena.p_fbr_star(A) * (2.0 + math.log10(lv / 1e-5)) * (1 - 0.02 * (v - 2.5) ** 2),
                        vmax=v + 0.5)
        sim = Simulator(FakeBackend(fn), Path(tempfile.mkdtemp()), workers=8)
        g, ev, used = size_genome(sshi(), A, sim, budget=200, seed=0, label="t", limits=A.limits)
        self.assertTrue(ev.ok, ev.error)
        lv = next(x.value for x in g.components if x.id == "L1")
        self.assertLessEqual(lv, A.limits.l_total_h * (1 + 1e-9))
        self.assertGreater(lv, 0.8 * A.limits.l_total_h)

if __name__ == "__main__":
    unittest.main()
