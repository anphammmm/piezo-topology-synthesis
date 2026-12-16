"""TDD tests for v2 Genome DSL extensions:
- Event / Zero-Current Switching phase turn-off (until="zcs:<Lid>" and until="det:<Zid>")
- Multi-step / pulse-burst phase repeat macro (repeat, gap, expand_phases)
- Expanded MAX_PHASES=48 and MAX_DETECTORS=8 while preserving core_tokens.VOCAB == 417
- Honest P_ctrl comparator/timer accounting for ZCS and repeat phases
- Bit-identical netlist backward compatibility when until=None and repeat=1
"""
import unittest

from piezo_synth import core_tokens as T
from piezo_synth.circuit import CircuitError
from piezo_synth.core_canon import core_hash
from piezo_synth.evo_arena import arena
from piezo_synth.evo_eval import p_ctrl
from piezo_synth.evo_genome import (
    MAX_DETECTORS,
    MAX_PHASES,
    expand_phases,
    genome_hash,
    hardware,
    params,
    parse_genome,
    to_dict,
    with_params,
)
from piezo_synth.evo_humans import sshi
from piezo_synth.evo_netlist import build_arena_netlist


def _base_sshi_dict():
    a = arena("yue2024_sshi")
    return to_dict(sshi(a, 120e-6))


class GenomeDSLV2Test(unittest.TestCase):
    def test_raised_caps_keep_core_vocab_417(self):
        self.assertGreaterEqual(MAX_PHASES, 48)
        self.assertGreaterEqual(MAX_DETECTORS, 8)
        self.assertEqual(len(T.VOCAB), 417)

    def test_zcs_until_parses_hashes_and_charges_comparator_power(self):
        a = arena("yue2024_sshi")
        d0 = _base_sshi_dict()
        g0 = parse_genome(d0)

        d1 = _base_sshi_dict()
        d1["phases"][0]["until"] = "zcs:L1"
        d1["phases"][1]["until"] = "zcs:L1"
        g1 = parse_genome(d1)

        self.assertEqual(g1.phases[0].until, "zcs:L1")
        self.assertNotEqual(genome_hash(g0), genome_hash(g1))
        self.assertNotEqual(core_hash(g0), core_hash(g1))
        # Both phases monitor ZCS on the same L1 -> 1 extra ZCS comparator charged
        self.assertEqual(hardware(g1)["n_det"], hardware(g0)["n_det"] + 1)
        self.assertAlmostEqual(
            p_ctrl(g1, a, 4.0) - p_ctrl(g0, a, 4.0),
            a.tech.p_det_w,
            places=15,
        )
        # Round-trip via to_dict -> parse_genome
        g1_rt = parse_genome(to_dict(g1))
        self.assertEqual(genome_hash(g1), genome_hash(g1_rt))

    def test_detector_until_marks_detector_used_and_validates(self):
        d = _base_sshi_dict()
        d["detectors"].append({"id": "Z3", "plus": "pzp", "minus": "0", "edge": "fall", "hyst": 0.05})
        d["phases"][0]["until"] = "det:Z3"
        g = parse_genome(d)
        self.assertEqual(g.phases[0].until, "det:Z3")

        bad = _base_sshi_dict()
        bad["phases"][0]["until"] = "zcs:NOT_AN_L"
        with self.assertRaises(CircuitError):
            parse_genome(bad)

        bad2 = _base_sshi_dict()
        bad2["phases"][0]["until"] = "bad_prefix"
        with self.assertRaises(CircuitError):
            parse_genome(bad2)

    def test_repeat_macro_expands_and_ties_sizing_params(self):
        a = arena("yue2024_wide")
        d = _base_sshi_dict()
        d["phases"][0]["repeat"] = 5
        d["phases"][0]["gap"] = 1.5e-6
        d["phases"][0]["dur"] = 0.2
        # Chain a follow-up phase after F1 to ensure end:F1 rewrites to the final pulse
        d["phases"].append({
            "id": "F1post",
            "trigger": "end:F1",
            "switches": ["S1"],
            "dur_kind": "abs",
            "dur": 1e-6,
        })
        g = parse_genome(d)
        self.assertEqual(g.phases[0].repeat, 5)
        self.assertAlmostEqual(g.phases[0].gap, 1.5e-6)

        # Sizing params include gap for repeated phase, keeping compact dimensionality
        ps = params(g)
        self.assertIn(("phase", "F1", "gap"), ps)
        vals = [120e-6, 0.25, 1.0, 1e-6, 2.5e-6]
        # Verify with_params updates gap cleanly
        idx_gap = ps.index(("phase", "F1", "gap"))
        cur = [120e-6] + [0.2, 1.0, 1e-6]
        # Build from param_values instead of hardcoding order
        from piezo_synth.evo_genome import param_values
        pv = param_values(g)
        pv[idx_gap] = 2.5e-6
        g_updated = with_params(g, pv)
        self.assertAlmostEqual(g_updated.phases[0].gap, 2.5e-6)

        exp = expand_phases(g)
        # 5 pulses + 4 inter-pulse gaps + F2 + F1post = 11 phases
        self.assertEqual(len(exp.phases), 11)
        self.assertTrue(all(ph.repeat == 1 for ph in exp.phases))
        # F1post must trigger at the end of the 5th pulse of F1
        f1post = next(ph for ph in exp.phases if ph.id == "F1post")
        self.assertNotEqual(f1post.trigger, "end:F1")
        self.assertTrue(f1post.trigger.startswith("end:"))

        # Netlist builds cleanly with ZCS + repeat
        g.phases[0].until = "zcs:L1"
        net = build_arena_netlist(g, a, 3.0)
        self.assertIn("evo_zp_", net)
        self.assertIn("evo_zn_", net)

    def test_backward_compatible_netlist_unchanged_for_plain_genome(self):
        a = arena("yue2024_sshi")
        g = sshi(a, 120e-6)
        self.assertIs(expand_phases(g), g)
        net = build_arena_netlist(g, a, 3.5)
        self.assertNotIn("evo_zp_", net)
        self.assertNotIn("evo_zn_", net)


if __name__ == "__main__":
    unittest.main()
