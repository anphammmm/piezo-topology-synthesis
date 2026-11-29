import unittest

from piezo_synth.experiments import fisher_two_sided
from piezo_synth.stats import (clopper_pearson, exact_stratified_test, holm, kaplan_meier, logrank)


class StatsTest(unittest.TestCase):
    def test_clopper_pearson(self):
        lo, hi = clopper_pearson(4, 16)
        self.assertAlmostEqual(lo, 0.0727, delta=1e-3)
        self.assertAlmostEqual(hi, 0.5238, delta=1e-3)
        lo, hi = clopper_pearson(7, 25)
        self.assertAlmostEqual(lo, 0.1207, delta=1e-3)
        self.assertAlmostEqual(hi, 0.4939, delta=1e-3)
        self.assertAlmostEqual(clopper_pearson(0, 3)[1], 0.7076, delta=1e-3)
        self.assertEqual(clopper_pearson(0, 3)[0], 0.0)
        self.assertEqual(clopper_pearson(3, 3)[1], 1.0)

    def test_holm(self):
        out = holm({"a": 0.01, "b": 0.04, "c": 0.03})
        for k, v in {"a": 0.03, "b": 0.06, "c": 0.06}.items():
            self.assertAlmostEqual(out[k], v, places=12)
        self.assertEqual(holm({"x": 0.6, "y": 0.9}), {"x": 1.0, "y": 1.0})
        self.assertEqual(holm({}), {})

    def test_stratified_single_stratum_is_fisher(self):
        p = exact_stratified_test([(5, 5, 0, 5)])
        self.assertAlmostEqual(p, fisher_two_sided(5, 5, 0, 5), places=12)
        self.assertAlmostEqual(p, 0.0079, delta=1e-4)

    def test_degenerate_strata_do_not_change_p(self):
        base = [(5, 5, 0, 5), (3, 5, 1, 5)]
        p0 = exact_stratified_test(base)
        for extra in ((5, 5, 5, 5), (0, 5, 0, 5), (2, 5, 0, 0)):
            self.assertAlmostEqual(exact_stratified_test(base + [extra]), p0, places=12)
        self.assertEqual(exact_stratified_test([(5, 5, 5, 5)]), 1.0)

    def test_stratified_two_strata_hand_value(self):
        # two identical strata (4,4,0,4): only the extreme table has probability 1/70^2
        p = exact_stratified_test([(4, 4, 0, 4), (4, 4, 0, 4)])
        self.assertTrue(0 < p < 1e-3)

    def test_kaplan_meier(self):
        km = kaplan_meier([1, 2, 3], [True, False, True])
        self.assertEqual(len(km), 2)
        self.assertEqual(km[0][0], 1)
        self.assertAlmostEqual(km[0][1], 2 / 3)
        self.assertEqual(km[1][0], 3)
        self.assertAlmostEqual(km[1][1], 0.0)

    def test_logrank(self):
        t, e = [1, 2, 3, 4, 5], [True, True, False, True, True]
        self.assertGreater(logrank(t, e, t, e), 0.99)
        fast = logrank([1, 2, 3, 4, 5, 6], [True] * 6, [20, 30, 40, 50, 60, 70], [True] * 6)
        self.assertLess(fast, 0.01)
        self.assertEqual(logrank([1], [False], [2], [False]), 1.0)


if __name__ == "__main__":
    unittest.main()
