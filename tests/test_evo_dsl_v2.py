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
        self.assertIn("evo_zf_", net)

    def test_repeat_counts_toward_hardware_n_phase_limit(self):
        a = arena("yue2024_sshi")
        self.assertEqual(a.limits.n_phase, 2)

        # Plain 2-phase SSHI (repeat=1 on each) has n_phase == 2 and passes yue2024_sshi
        d_ok = _base_sshi_dict()
        g_ok = parse_genome(d_ok)
        self.assertEqual(hardware(g_ok)["n_phase"], 2)
        from piezo_synth.evo_genome import validate_genome
        self.assertEqual(validate_genome(g_ok, a.limits), [])

        # Single phase with repeat=10 represents 10 switching pulses and must fail yue2024_sshi (allows 2)
        d_loophole = _base_sshi_dict()
        d_loophole["detectors"] = [d_loophole["detectors"][0]]
        d_loophole["phases"] = [dict(d_loophole["phases"][0], dur=0.1, repeat=10, gap=1e-6)]
        g_loophole = parse_genome(d_loophole)
        self.assertEqual(len(g_loophole.phases), 1)
        self.assertEqual(hardware(g_loophole)["n_phase"], 10)
        probs = validate_genome(g_loophole, a.limits)
        self.assertTrue(any("10 phases" in p and "allows 2" in p for p in probs), probs)

    def test_zcs_until_netlist_models_inertial_det_delay(self):
        import math
        from piezo_synth.evo_arena import with_tech
        from piezo_synth.evo_netlist import LATCH_C, LATCH_G, fmt

        a_cal = with_tech(arena("yue2024_sshi"), det_delay_s=64.6e-9)
        d = _base_sshi_dict()
        d["phases"][0]["until"] = "zcs:L1"
        g = parse_genome(d)

        net = build_arena_netlist(g, a_cal, 3.0)
        gl = fmt(LATCH_G)
        gf = fmt(LATCH_C * math.log(1.0 / 0.4) / 64.6e-9)
        raw_zcs = "if(((V(evo_zp_F1)>0.5)&(I(L_L1)<=0))|((V(evo_zn_F1)>0.5)&(I(L_L1)>=0)),1,0)"
        self.assertIn(
            f"Bzdf_F1 0 evo_zf_F1 I=if(V(evo_g_F1)<0.5,-{gl}*V(evo_zf_F1),{gf}*({raw_zcs}-V(evo_zf_F1)))",
            net,
        )
        self.assertIn("Czdf_F1 evo_zf_F1 0 1e-12", net)
        self.assertIn("Rzdf_F1 evo_zf_F1 0 1G", net)
        self.assertIn("|(V(evo_zf_F1)>0.6)", net)
        # F2 has until=None, so it must NOT get ZCS comparator filter nodes
        self.assertNotIn("evo_zf_F2", net)

        # delay_scale variation scales ZCS comparator delay just like Bdf_*
        net_slow = build_arena_netlist(g, a_cal, 3.0, variation={"delay_scale": 2.0})
        gf_slow = fmt(LATCH_C * math.log(1.0 / 0.4) / (2.0 * 64.6e-9))
        self.assertIn(f",{gf_slow}*(", net_slow)

    def test_backward_compatible_netlist_unchanged_for_plain_genome(self):
        a = arena("yue2024_sshi")
        g = sshi(a, 120e-6)
        self.assertIs(expand_phases(g), g)
        net = build_arena_netlist(g, a, 3.5)
        self.assertNotIn("evo_zp_", net)
        self.assertNotIn("evo_zn_", net)
        self.assertNotIn("evo_zf_", net)
        self.assertNotIn("pls_", net)

    def test_nflip_netlist_counts_latch_pulses_when_until_set_and_preserves_legacy(self):
        from piezo_synth.evo_netlist import LATCH_C, fmt, phase_seconds

        a = arena("yue2024_sshi")
        d = _base_sshi_dict()
        # F1 uses early ZCS turn-off with a large max timeout dur=4.0; F2 keeps legacy fixed duration (until=None)
        d["phases"][0]["dur"] = 4.0
        d["phases"][0]["until"] = "zcs:L1"
        d["phases"][1]["until"] = None
        g = parse_genome(d)
        secs = phase_seconds(g, a)
        net = build_arena_netlist(g, a, 3.0)

        # F1 (until is not None) must count rising latch charge transitions on Cs_F1, NOT on_F1 / secs[F1]
        self.assertIn(".meas TRAN pls_F1 INTEG max(0,I(Cs_F1)) ", net)
        self.assertNotIn(".meas TRAN on_F1 ", net)
        self.assertIn(f"2*pls_F1/{fmt(LATCH_C)}", net)

        # F2 (until is None) must remain 100% bit-identical to legacy gate integral
        self.assertIn(".meas TRAN on_F2 INTEG V(evo_g_F2) ", net)
        self.assertNotIn(".meas TRAN pls_F2 ", net)
        self.assertIn(f"2*on_F2/{fmt(secs['F2'])}", net)

    def test_zcs_until_zp_and_zn_latches_are_mutually_exclusive(self):
        a = arena("yue2024_sshi")
        d = _base_sshi_dict()
        d["phases"][0]["until"] = "zcs:L1"
        g = parse_genome(d)
        net = build_arena_netlist(g, a, 3.0)

        self.assertIn("((I(L_L1)>5e-6)&(V(evo_zn_F1)<0.5))|(V(evo_zp_F1)>0.5)", net)
        self.assertIn("((I(L_L1)<-5e-6)&(V(evo_zp_F1)<0.5))|(V(evo_zn_F1)>0.5)", net)

    def test_repeat_17_two_phase_in_class_genome_expands_cleanly(self):
        from piezo_synth.evo_genome import structure_problems, validate_genome

        a_caps = arena("yue2024_caps")
        self.assertEqual(MAX_PHASES, 128)
        self.assertEqual(a_caps.limits.n_phase, 34)

        g = parse_genome({
            "name": "caps-34pulse-repeat17",
            "components": [
                {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
                {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DACT"},
                {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
                {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"},
                {"id": "C1", "type": "C", "nodes": ["pzp", "x"], "value": 40e-9},
                {"id": "S1", "type": "S", "nodes": ["x", "y"]},
                {"id": "S2", "type": "S", "nodes": ["pzn", "y"]},
            ],
            "detectors": [
                {"id": "Z1", "plus": "out", "minus": "pzp", "edge": "rise"},
                {"id": "Z2", "plus": "out", "minus": "pzn", "edge": "rise"},
            ],
            "phases": [
                {"id": "F1", "trigger": "Z1", "switches": ["S1", "S2"], "dur_kind": "abs", "dur": 1e-6,
                 "repeat": 17, "gap": 1e-6},
                {"id": "F2", "trigger": "Z2", "switches": ["S1", "S2"], "dur_kind": "abs", "dur": 1e-6,
                 "repeat": 17, "gap": 1e-6},
            ],
        })
        self.assertEqual(hardware(g)["n_phase"], 34)
        self.assertEqual(validate_genome(g, a_caps.limits), [])

        g_exp = expand_phases(g)
        # 2 * (17 pulses + 16 inter-pulse gaps) = 66 expanded phase objects <= MAX_PHASES (96)
        self.assertEqual(len(g_exp.phases), 66)
        self.assertEqual(structure_problems(g_exp), [])

    def test_schedule_accounts_for_unexpanded_repeat_and_gap(self):
        from piezo_synth.evo_netlist import _schedule, phase_seconds

        a = arena("yue2024_wide")
        d = _base_sshi_dict()
        d["phases"][0]["repeat"] = 4
        d["phases"][0]["gap"] = 1.5e-6
        d["phases"].append({
            "id": "F1post",
            "trigger": "end:F1",
            "switches": ["S1", "S2"],
            "dur_kind": "abs",
            "dur": 2e-6,
        })
        g = parse_genome(d)
        secs = phase_seconds(g, a)
        sched = _schedule(g, secs)
        root, offset = sched["F1post"]
        self.assertEqual(root, "Z1")
        self.assertAlmostEqual(offset, 4 * secs["F1"] + 3 * 1.5e-6, places=15)

    def test_size_genome_handles_zero_gap_and_uses_unit_scale_for_gap(self):
        import copy
        import math
        import re
        import tempfile
        from pathlib import Path
        from piezo_synth import evo_arena
        from piezo_synth.evo_genome import GAP_LIMITS
        from piezo_synth.evo_sizing import SIGMA0, size_genome
        from piezo_synth.sim import Simulator
        from tests.fakes import FakeBackend
        from tests.test_evo_eval import meas

        a = arena("yue2024_wide")
        d = _base_sshi_dict()
        d["phases"][0]["repeat"] = 3
        d["phases"][0]["gap"] = 1e-5
        g = parse_genome(d)
        # Programmatically set gap=0.0 (e.g. uninitialized mutant) to ensure math.log clamps before logging
        g_zero = copy.deepcopy(g)
        g_zero.phases[0].gap = 0.0

        seen_gaps = []
        seen_durs = []

        def fn(text):
            # Extract F1 pulse duration and inter-pulse gap duration F1g1 from expanded netlist
            m_f1 = re.search(r"^Bs_F1 .*V\(evo_tm_F1\)>=([^,)|]+)", text, re.M)
            m_g1 = re.search(r"^Bs_F1g1 .*V\(evo_tm_F1g1\)>=([^,)|]+)", text, re.M)
            if m_f1:
                seen_durs.append(float(m_f1.group(1)))
            if m_g1:
                seen_gaps.append(float(m_g1.group(1)))
            return meas(evo_arena.p_fbr_star(a) * 3.0, vmax=2.5)

        with tempfile.TemporaryDirectory() as tmp:
            sim = Simulator(FakeBackend(fn), Path(tmp), workers=2)
            try:
                # 1) Must not raise ValueError: math domain error when gap=0.0
                sized_z, ev_z, _ = size_genome(g_zero, a, sim, budget=1, seed=0, label="zg")
                self.assertTrue(ev_z.ok)
                self.assertAlmostEqual(seen_gaps[0], GAP_LIMITS[0], places=14)

                # 2) Check generation-1 step size for gap uses scale=1.0 (SIGMA0=0.5), NOT STEP_DUR=0.15
                seen_gaps.clear()
                seen_durs.clear()
                _ = size_genome(g, a, sim, budget=9, seed=7, label="sg", popsize=8)
            finally:
                sim.close()

        # Index 0 is x0; indices 1..8 are first CMA-ES generation around x0
        gap_log_devs = [abs(math.log(v / 1e-5)) for v in seen_gaps[1:9]]
        dur_log_devs = [abs(math.log(v / seen_durs[0])) for v in seen_durs[1:9]]
        # With scale=1.0 (sigma=0.5), max |d log(gap)| across 8 draws is well above STEP_DUR (0.15)
        self.assertGreater(max(gap_log_devs), 0.30, gap_log_devs)
        self.assertGreater(sum(gap_log_devs) / len(gap_log_devs), 1.8 * (sum(dur_log_devs) / len(dur_log_devs)))


if __name__ == "__main__":
    unittest.main()
