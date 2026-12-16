import copy
import unittest

from piezo_synth.circuit import CircuitError
from piezo_synth.evo_arena import arena
from piezo_synth import evo_genome
from piezo_synth.evo_genome import (genome_hash, hardware, param_values, params, parse_genome,
                                    to_dict, validate_genome, with_params)

BRIDGE = [
    {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DSCH"},
    {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DSCH"},
    {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DSCH"},
    {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DSCH"},
]
SSHI = {"name": "p-sshi", "components": BRIDGE + [
    {"id": "L1", "type": "L", "nodes": ["pzp", "x"], "value": "120u"},
    {"id": "S1", "type": "S", "nodes": ["x", "y"]},
    {"id": "S2", "type": "S", "nodes": ["y", "pzn"]}],
    "detectors": [{"id": "Z1", "plus": "pzp", "minus": "pzn", "edge": "rise"}],
    "phases": [{"id": "F1", "trigger": "Z1", "switches": ["S1", "S2"], "dur_kind": "lc", "dur": 0.5,
                "lc": ["L1", "Cp"]}]}


def _problems(obj):
    with self_assert_raises() as cm:
        parse_genome(obj)
    return cm


class self_assert_raises:
    def __enter__(self):
        return self

    def __exit__(self, et, ev, tb):
        if et is None:
            raise AssertionError("CircuitError not raised")
        if not issubclass(et, CircuitError):
            return False
        self.problems = ev.problems
        return True


class GenomeTest(unittest.TestCase):
    def test_parses_sshi(self):
        g = parse_genome(SSHI)
        hw = hardware(g)
        self.assertEqual(hw["n_switch"], 2)
        self.assertEqual(hw["n_ind"], 1)
        self.assertAlmostEqual(hw["l_total_h"], 120e-6)
        self.assertEqual(hw["n_phase"], 1)
        self.assertEqual(hw["n_cap"], 0)
        self.assertEqual(validate_genome(g, arena("yue2024_sshi").limits), [])

    def test_rejects_sync(self):
        obj = copy.deepcopy(SSHI)
        obj["components"].append({"id": "G1", "type": "SYNC", "ton": "1u"})
        cm = _problems(obj)
        self.assertTrue(any("SYNC" in p for p in cm.problems), cm.problems)

    def test_rejects_unknown_switch_in_phase(self):
        obj = copy.deepcopy(SSHI)
        obj["phases"][0]["switches"] = ["S1", "S9"]
        cm = _problems(obj)
        self.assertTrue(any("S9" in p for p in cm.problems), cm.problems)

    def test_rejects_hidden_node(self):
        obj = copy.deepcopy(SSHI)
        obj["detectors"][0]["plus"] = "pzi"
        cm = _problems(obj)
        self.assertTrue(any("pzi" in p for p in cm.problems), cm.problems)

    def test_rejects_hidden_node_in_component(self):
        obj = copy.deepcopy(SSHI)
        obj["components"][4]["nodes"] = ["pzm1", "x"]
        cm = _problems(obj)
        self.assertTrue(any("pzm1" in p for p in cm.problems), cm.problems)

    def test_active_diode_allowed_and_counted(self):
        obj = copy.deepcopy(SSHI)
        for c in obj["components"][:4]:
            c["model"] = "DACT"
        g = parse_genome(obj)
        self.assertEqual(hardware(g)["n_act"], 4)
        self.assertEqual(hardware(parse_genome(SSHI))["n_act"], 0)

    def test_passive_diodes_counted_and_limited(self):
        self.assertEqual(hardware(parse_genome(SSHI))["n_pass_diode"], 4)       # DSCH bridge
        obj = copy.deepcopy(SSHI)
        obj["components"][0]["model"] = "DACT"
        obj["components"][1]["model"] = "DZ33"
        obj["components"][2]["model"] = "DSI"
        hw = hardware(parse_genome(obj))
        self.assertEqual((hw["n_act"], hw["n_pass_diode"]), (1, 3))
        lim = arena("yue2024_sshi").limits
        self.assertEqual(validate_genome(parse_genome(SSHI), lim), [])             # 4: a passive bridge fits
        obj = copy.deepcopy(SSHI)                                                   # two more, free before
        obj["components"][6]["nodes"] = ["x", "m"]
        obj["components"] += [{"id": "D5", "type": "D", "nodes": ["m", "y"], "model": "DSCH"},
                              {"id": "D6", "type": "D", "nodes": ["pzn", "m"], "model": "DSCH"}]
        probs = validate_genome(parse_genome(obj), lim)
        self.assertTrue(any("6 passive diodes" in p and "allows 4" in p for p in probs), probs)

    def test_ideal_diode_not_allowed(self):
        obj = copy.deepcopy(SSHI)
        obj["components"][0]["model"] = "DIDEAL"
        cm = _problems(obj)
        self.assertTrue(any("D1" in p for p in cm.problems), cm.problems)

    def test_limits(self):
        obj = copy.deepcopy(SSHI)
        obj["components"][4]["value"] = "150u"
        g = parse_genome(obj)
        probs = validate_genome(g, arena("yue2024_sshi").limits)
        self.assertTrue(any("inductance" in p for p in probs), probs)

    def test_phase_trigger_cycle(self):
        obj = copy.deepcopy(SSHI)
        obj["phases"] = [
            {"id": "F1", "trigger": "end:F2", "switches": ["S1"], "dur_kind": "abs", "dur": 1e-6},
            {"id": "F2", "trigger": "end:F1", "switches": ["S2"], "dur_kind": "abs", "dur": 1e-6}]
        cm = _problems(obj)
        self.assertTrue(any("detector" in p for p in cm.problems), cm.problems)

    def test_unused_switch(self):
        obj = copy.deepcopy(SSHI)
        obj["phases"][0]["switches"] = ["S1"]
        cm = _problems(obj)
        self.assertTrue(any("S2" in p for p in cm.problems), cm.problems)

    def test_hash_ignores_values(self):
        a = parse_genome(SSHI)
        obj = copy.deepcopy(SSHI)
        obj["components"][4]["value"] = "56u"
        obj["phases"][0]["dur"] = 0.4
        self.assertEqual(genome_hash(a), genome_hash(parse_genome(obj)))

    def test_hash_sees_program(self):
        a = parse_genome(SSHI)
        obj = copy.deepcopy(SSHI)
        obj["detectors"][0]["edge"] = "fall"
        self.assertNotEqual(genome_hash(a), genome_hash(parse_genome(obj)))

    def test_detector_hysteresis(self):
        # a comparator watching a clamped or slowly crossing node chatters (smoke3: 12 switch-ons per cycle);
        # hysteresis is optional, 0 by default (the human circuit is unchanged), at most 0.5 V
        base = parse_genome(SSHI)
        self.assertEqual(base.detectors[0].hyst, 0.0)
        self.assertNotIn("hyst", to_dict(base)["detectors"][0])
        obj = copy.deepcopy(SSHI)
        obj["detectors"][0]["hyst"] = 0.05
        g = parse_genome(obj)
        self.assertEqual(g.detectors[0].hyst, 0.05)
        self.assertEqual(to_dict(g)["detectors"][0]["hyst"], 0.05)
        self.assertNotEqual(genome_hash(base), genome_hash(g))          # hysteresis or not: structure
        obj2 = copy.deepcopy(obj)
        obj2["detectors"][0]["hyst"] = 0.2
        self.assertEqual(genome_hash(g), genome_hash(parse_genome(obj2)))  # its size: a value
        for bad in (-0.01, 0.6, "x"):
            o = copy.deepcopy(SSHI)
            o["detectors"][0]["hyst"] = bad
            with self.assertRaises(CircuitError) as cm:
                parse_genome(o)
            self.assertIn("hyst", str(cm.exception))

    def test_hysteresis_is_sized(self):
        # its size is a value (not in the hash), so the sizer tunes it, like a duration
        obj = copy.deepcopy(SSHI)
        obj["detectors"][0]["hyst"] = 0.05
        g = parse_genome(obj)
        self.assertIn(("det", "Z1", "hyst"), params(g))
        self.assertNotIn(("det", "Z1", "hyst"), params(parse_genome(SSHI)))   # no hysteresis: nothing to size
        vals = param_values(g)
        i = params(g).index(("det", "Z1", "hyst"))
        self.assertEqual(vals[i], 0.05)
        vals[i] = 9.0                                                          # clamped to the limit
        self.assertEqual(with_params(g, vals).detectors[0].hyst, evo_genome.MAX_HYST)

    def test_hash_sees_switch_orientation(self):
        # a switch has a body diode, so which node is its source is structure
        a = parse_genome(SSHI)
        obj = copy.deepcopy(SSHI)
        obj["components"][6]["nodes"] = ["pzn", "y"]
        self.assertNotEqual(genome_hash(a), genome_hash(parse_genome(obj)))

    def test_hash_ignores_names(self):
        obj = copy.deepcopy(SSHI)
        obj["components"][4]["nodes"] = ["pzp", "q"]
        obj["components"][5]["nodes"] = ["q", "y"]
        obj["detectors"][0]["id"] = "ZC"
        obj["phases"][0]["trigger"] = "ZC"
        self.assertEqual(genome_hash(parse_genome(SSHI)), genome_hash(parse_genome(obj)))

    def test_params_round_trip(self):
        g = parse_genome(SSHI)
        ps = params(g)
        self.assertIn(("comp", "L1", "value"), ps)
        self.assertIn(("phase", "F1", "dur"), ps)
        self.assertEqual(param_values(g), [g.components[4].value, 0.5])
        self.assertEqual(with_params(g, param_values(g)), g)
        g2 = with_params(g, [56e-6 if p[1] == "L1" else 0.45 for p in ps])
        self.assertAlmostEqual(hardware(g2)["l_total_h"], 56e-6)
        self.assertEqual(g.phases[0].dur, 0.5)

    def test_to_dict_round_trip(self):
        g = parse_genome(SSHI)
        self.assertEqual(parse_genome(to_dict(g)), g)


    def test_with_params_clamps_float_round_off_at_bounds(self):
        # CMA-ES works in log space: exp(log(1e8)) can land a hair above the limit and must not
        # make the sized genome invalid.
        import math
        g = evo_genome.parse_genome(SSHI)
        vals = [math.exp(math.log(hi)) * (1 + 1e-15) for _lo, hi in evo_genome.param_bounds(g)]
        g2 = evo_genome.with_params(g, vals)
        evo_genome.parse_genome(evo_genome.to_dict(g2))
        for v, (lo, hi) in zip(evo_genome.param_values(g2), evo_genome.param_bounds(g2)):
            self.assertTrue(lo <= v <= hi)

    def test_ids_equal_ignoring_case_are_duplicates(self):
        # LTspice ignores case: S_s1 and S_S1 would be the same element
        d = copy.deepcopy(SSHI)
        d["components"].append({"id": "s1", "type": "S", "nodes": ["x", "pzn"]})
        for p in d["phases"]:
            p["switches"] = p["switches"] + ["s1"]
        with self.assertRaises(CircuitError) as cm:
            parse_genome(d)
        self.assertIn("duplicate", str(cm.exception).lower())

    def test_active_diodes_count_toward_the_class(self):
        from piezo_synth.evo_arena import arena
        a = arena("yue2024_sshi")
        d = copy.deepcopy(SSHI)
        for c in d["components"]:
            if c["type"] == "D":
                c["model"] = "DACT"          # the human's four active diodes: in class
        self.assertEqual(evo_genome.validate_genome(parse_genome(d), a.limits), [])
        d["components"].append({"id": "D5", "type": "D", "nodes": ["x", "out"], "model": "DACT"})
        probs = evo_genome.validate_genome(parse_genome(d), a.limits)
        self.assertTrue(any("active diodes" in q for q in probs), probs)

if __name__ == "__main__":
    unittest.main()
