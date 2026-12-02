import random
import unittest

from piezo_synth.circuit import design_hash
from piezo_synth.classic_sizers import AnnealingSizer, GeneticSizer, make_sizer
from piezo_synth.sizer import Sizer
from tests.test_sizer import drive, objective, start


class ClassicSizerTest(unittest.TestCase):
    def test_both_reach_the_toy_optimum(self):
        for cls in (AnnealingSizer, GeneticSizer):
            c = start()
            sz = cls(c, objective(c), budget=800, rng=random.Random(3), lam=8)
            drive(sz, max_gens=400)
            self.assertTrue(sz.best_ev.all_pass, cls.__name__)
            self.assertEqual(sz.reason, "spec_met")
            self.assertLessEqual(sz.n_evals, 800)

    def test_never_asks_a_design_twice_and_respects_the_budget(self):
        for cls in (AnnealingSizer, GeneticSizer):
            c = start()
            sz = cls(c, objective(c), budget=40, rng=random.Random(1), lam=8)
            seen = {design_hash(c)}
            while not sz.done:
                batch = sz.ask()
                for x in batch:
                    self.assertNotIn(design_hash(x), seen)
                    seen.add(design_hash(x))
                sz.tell(batch, [objective(x) for x in batch])
            self.assertLessEqual(sz.n_evals, 40)
            self.assertIn(sz.reason, ("budget", "spec_met", "converged"))

    def test_make_sizer(self):
        c = start()
        ev = objective(c)
        self.assertIsInstance(make_sizer("es", c, ev, 10, random.Random(1)), Sizer)
        self.assertIsInstance(make_sizer("sa", c, ev, 10, random.Random(1)), AnnealingSizer)
        self.assertIsInstance(make_sizer("ga", c, ev, 10, random.Random(1)), GeneticSizer)
        with self.assertRaises(ValueError):
            make_sizer("xx", c, ev, 10, random.Random(1))


if __name__ == "__main__":
    unittest.main()
