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
            d1 = float(re.search(r"^Bs_F1 .*V\(evo_tm_F1\)>=([^,)]+)", text, re.M).group(1))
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


def flip_corridor(d_opt=1.03, l_opt=100e-6, v_opt=4.4, width=0.08):
    """An SSHI whose two flips work only within +-width (log) of a full half period, the way the human SSHI's
    durations do in LTspice: outside the corridor the residual inductor current breaks the 5 V rating.
    Inside, G peaks at (d_opt, l_opt, v_opt). Records (L, d1, d2, V_rect) of every simulation."""
    seen = []

    def fn(text):
        lv = float(re.search(r"^L_L1 \S+ \S+ (\S+)", text, re.M).group(1))
        ds = [float(re.search(rf"^Bs_{p} .*V\(evo_tm_{p}\)>=([^,)]+)", text, re.M).group(1))
              / (math.pi * math.sqrt(lv * A.cp_f)) for p in ("F1", "F2")]
        v = float(re.search(r"vrect=(\S+)", text.splitlines()[0]).group(1))
        seen.append((lv, ds[0], ds[1], v))
        ok = all(abs(math.log(d)) < width for d in ds)
        g = 7.0 - sum(30 * math.log(d / d_opt) ** 2 for d in ds) - math.log(lv / l_opt) ** 2 - 0.1 * (v - v_opt) ** 2
        return meas(evo_arena.p_fbr_star(A) * g, vmax=v + 0.3 if ok else 6.0)
    return fn, seen


class SizingCorridorTest(unittest.TestCase):
    """wide-bar and lcheck2 on Panda: g_resized == g_rebuilt for the human SSHI. The sizer never scored its
    starting point, stepped both flip durations by a factor 1.6 (almost never both inside the corridor) and
    let a generation of infeasible samples carry the mean away."""

    def sim(self, fn):
        return Simulator(FakeBackend(fn), Path(tempfile.mkdtemp()), workers=8)

    def test_the_starting_point_is_scored_first_and_never_lost(self):
        fn, seen = flip_corridor(d_opt=1.0, l_opt=120e-6, width=0.01)   # the start is the optimum
        g, ev, used = size_genome(sshi(), A, self.sim(fn), budget=40, seed=0, label="t", init_vrect=4.4)
        lv, d1, d2, v = seen[0]
        self.assertAlmostEqual(lv, 120e-6, places=12)
        self.assertAlmostEqual(d1, 1.0, places=4)
        self.assertAlmostEqual(d2, 1.0, places=4)
        self.assertAlmostEqual(v, 4.4, places=6)                        # V_rect warm-started, not 2.65 V
        self.assertTrue(ev.ok, ev.error)
        self.assertGreater(ev.g_net, 6.9)
        self.assertLessEqual(used, 40)

    def test_without_a_known_vrect_it_starts_mid_range(self):
        fn, seen = flip_corridor()
        size_genome(sshi(), A, self.sim(fn), budget=16, seed=0, label="t")
        self.assertAlmostEqual(seen[0][3], 0.5 * sum(A.vrect_range), places=6)

    def test_narrow_flip_corridor_converges(self):
        fn, seen = flip_corridor()
        g, ev, used = size_genome(sshi(), A, self.sim(fn), budget=200, seed=0, label="t")
        self.assertTrue(ev.ok, ev.error)
        lv = next(x.value for x in g.components if x.id == "L1")
        for ph in g.phases:
            self.assertLess(abs(ph.dur / 1.03 - 1), 0.03, ph)
        self.assertLess(abs(math.log(lv / 100e-6)), 0.15)
        self.assertGreater(ev.g_net, 6.9)
        feasible = sum(all(abs(math.log(d)) < 0.08 for d in s[1:3]) for s in seen)
        self.assertGreater(feasible / len(seen), 0.3, (feasible, len(seen)))


class CMAESPlateauTest(unittest.TestCase):
    def test_a_flat_penalty_plateau_is_not_convergence(self):
        es = CMAES([0.0] * 3, 0.5, popsize=8, seed=0, tolfun=1e-4, plateau=100.0)
        for _ in range(60):
            xs = es.ask()
            es.tell(xs, [1e3] * len(xs))
        self.assertIsNone(es.stop())
        plain = CMAES([0.0] * 3, 0.5, popsize=8, seed=0, tolfun=1e-4)
        for _ in range(60):
            xs = plain.ask()
            plain.tell(xs, [1e3] * len(xs))
        self.assertEqual(plain.stop(), "tolfun")
        # a converged run below the plateau still stops
        es = CMAES([0.0] * 3, 0.5, popsize=8, seed=0, tolfun=1e-4, plateau=100.0)
        for _ in range(60):
            xs = es.ask()
            es.tell(xs, [-5.0] * len(xs))
        self.assertEqual(es.stop(), "tolfun")

    def test_recenter_moves_the_mean_and_shrinks_the_step(self):
        es = CMAES([0.0, 0.0], 1.0, popsize=6, seed=0, bounds=[(-1.0, 1.0), (-1.0, 1.0)])
        xs = es.ask()
        es.tell(xs, [sum(v * v for v in x) for x in xs])
        s = es.sigma
        es.recenter([0.5, 3.0], 0.5)
        self.assertEqual(es.m, [0.5, 1.0])                 # clipped into the bounds
        self.assertAlmostEqual(es.sigma, 0.5 * s)
        self.assertEqual((es.ps, es.pc), ([0.0, 0.0], [0.0, 0.0]))

if __name__ == "__main__":
    unittest.main()
