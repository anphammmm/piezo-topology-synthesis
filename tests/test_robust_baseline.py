import json
import random
import re
import tempfile
import unittest
from pathlib import Path

from piezo_synth import spec
from piezo_synth.baselines import RandomProposer, random_circuit
from piezo_synth.circuit import get_param, parse_circuit, validate
from piezo_synth.netlist import witness_circuit
from piezo_synth.robust import monte_carlo, perturb
from piezo_synth.sim import Simulator
from tests.fakes import FakeBackend

GOOD = dict(vavg=2.5, vavg_prev=2.49, vpp=0.02, vmax=2.6, tup=0.2, pload=1e-5, pext=2e-5)
BAD = dict(GOOD, vavg=1.0, vavg_prev=1.0)


def ton_sensitive(text):
    ton = float(re.search(r"PULSE\(0 1 \S+ 100n 100n (\S+) ", text).group(1))
    return GOOD if abs(ton / 34e-6 - 1) < 0.025 else BAD


class RobustTest(unittest.TestCase):
    def test_perturb_stays_within_tolerance(self):
        rng = random.Random(1)
        w = witness_circuit()
        for _ in range(50):
            p = perturb(w, rng)
            self.assertLessEqual(abs(get_param(p, "L1", "value") / 4.7e-3 - 1), spec.TOLERANCES["L"] + 1e-12)
            self.assertLessEqual(abs(get_param(p, "C1", "value") / 2.2e-6 - 1), spec.TOLERANCES["C"] + 1e-12)
            self.assertLessEqual(abs(get_param(p, "G1", "phase")), spec.TOLERANCES["phase"] + 1e-12)

    def test_monte_carlo_pass_rates(self):
        with tempfile.TemporaryDirectory() as d:
            sim = Simulator(FakeBackend(ton_sensitive), Path(d), workers=4)
            conds = spec.search_conditions()[:2]
            r = monte_carlo(witness_circuit(), conds, sim, random.Random(4), 40, "mc")
        self.assertEqual(r["n"], 40)
        self.assertGreater(r["pass_all"], 0.2)
        self.assertLess(r["pass_all"], 0.8)
        self.assertEqual(sorted(r["per_condition"]), ["S1", "S2"])
        self.assertEqual(r["tolerances"], spec.TOLERANCES)


class RandomBaselineTest(unittest.TestCase):
    def test_random_circuits_are_valid_and_seeded(self):
        a = [random_circuit(random.Random(s)) for s in range(30)]
        for c in a:
            self.assertEqual(validate(c), [])
        b = [random_circuit(random.Random(s)) for s in range(30)]
        self.assertEqual([len(x.components) for x in a], [len(x.components) for x in b])

    def test_proposer_reply_is_parseable(self):
        p = RandomProposer(seed=2, per_round=3)
        r = p.ask([{"role": "user", "content": "x"}], think=True)
        props = json.loads(r.answer)["proposals"]
        self.assertEqual(len(props), 3)
        for d in props:
            parse_circuit(d)
        self.assertEqual((r.prompt_tokens, r.completion_tokens), (0, 0))


if __name__ == "__main__":
    unittest.main()


class VariationTest(unittest.TestCase):
    VAR = {"zener_bv_scale": 1.03, "is_scale": 2.0, "dtemp": 4.0}

    def test_variation_does_not_change_hash(self):
        from dataclasses import replace
        from piezo_synth.circuit import topology_hash, design_hash
        c = witness_circuit()
        v = replace(c, variation=dict(self.VAR))
        self.assertEqual(topology_hash(c), topology_hash(v))
        self.assertEqual(design_hash(c), design_hash(v))

    def test_to_dict_omits_none_and_canonical_carries(self):
        from dataclasses import replace
        from piezo_synth.circuit import canonical, to_dict
        c = witness_circuit()
        self.assertNotIn("variation", to_dict(c))
        self.assertEqual(canonical(replace(c, variation=dict(self.VAR))).variation, self.VAR)

    def test_perturb_sets_variation_within_tolerances(self):
        rng = random.Random(3)
        w = witness_circuit()
        for _ in range(200):
            v = perturb(w, rng).variation
            self.assertTrue(0.97 <= v["zener_bv_scale"] <= 1.03)
            self.assertTrue(1 / 1.5 - 1e-9 <= v["is_scale"] <= 1.5 + 1e-9)
            self.assertTrue(-5 <= v["dtemp"] <= 5)

    def test_perturbed_netlist_uses_variation(self):
        from dataclasses import replace
        from piezo_synth.netlist import build_netlist
        text = build_netlist(replace(witness_circuit(), variation=dict(self.VAR)), spec.search_conditions()[0])
        self.assertIn("BV=3.399", text)
        self.assertIn("Is=1e-07", text)
        cond = spec.search_conditions()[0]
        self.assertIn(f".temp {cond.temp + 4:g}", text)

    def test_monte_carlo_reports_ci(self):
        with tempfile.TemporaryDirectory() as d:
            sim = Simulator(FakeBackend(ton_sensitive), Path(d), workers=4)
            r = monte_carlo(witness_circuit(), spec.search_conditions()[:2], sim, random.Random(4), 16, "ci")
        lo, hi = r["pass_all_ci"]
        self.assertTrue(lo <= r["pass_all"] <= hi)
