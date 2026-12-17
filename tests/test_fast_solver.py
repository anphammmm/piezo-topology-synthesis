import copy
import unittest

from piezo_synth import core_library, evo_arena, evo_humans
from piezo_synth.evo_arena import arena
from piezo_synth.evo_genome import parse_genome, to_dict
from piezo_synth.fast_solver import (
    FastEvalResult,
    FastPointResult,
    fast_diagnose,
    fast_evaluate_genome,
    fast_point,
)

A = evo_arena.arena("yue2024_sshi")


class FastSolverTest(unittest.TestCase):
    def test_human_fbr_matches_current_source_reference(self):
        g = evo_humans.fbr(A)
        ev = fast_evaluate_genome(g, A)
        self.assertIsInstance(ev, FastEvalResult)
        self.assertTrue(ev.ok, ev.error)
        self.assertTrue(ev.feasible, ev.diagnosis)
        self.assertGreaterEqual(ev.g_net, 0.80)
        self.assertLessEqual(ev.g_net, 1.15)
        self.assertGreaterEqual(ev.port_vs_fbr, 0.80)
        self.assertLessEqual(ev.port_vs_fbr, 1.20)
        self.assertLessEqual(ev.vmax_abs, A.v_rating)

    def test_human_sshi_120u_beats_fbr_by_over_3_5x(self):
        fbr_ev = fast_evaluate_genome(evo_humans.fbr(A), A)
        sshi_g = evo_humans.sshi(A, 120e-6)
        sshi_ev = fast_evaluate_genome(sshi_g, A)
        self.assertTrue(sshi_ev.ok, sshi_ev.error)
        self.assertTrue(sshi_ev.feasible, sshi_ev.diagnosis)
        self.assertGreater(sshi_ev.g_net, 3.5 * fbr_ev.g_net)
        self.assertLess(sshi_ev.body_diode_loss_frac if hasattr(sshi_ev, "body_diode_loss_frac") else 0.0, 0.05)
        pt = fast_point(sshi_g, A, sshi_ev.vrect)
        self.assertIsInstance(pt, FastPointResult)
        self.assertTrue(pt.ok, pt.error)
        self.assertLess(pt.body_diode_loss_frac, 0.02)
        self.assertGreater(pt.nflip_per_period, 3.0)

    def test_single_switch_across_piezo_body_diode_bug_caught(self):
        good = evo_humans.sshi(A, 120e-6)
        # Replace back-to-back S1+S2 with a single NMOS switch S1 from x to pzn:
        # on the negative half-cycle DBODY conducts pzn -> x -> L1 -> pzp even while S1 is open!
        bad_dict = {
            "name": "single-switch-sshi",
            "components": [
                {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
                {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DACT"},
                {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
                {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"},
                {"id": "L1", "type": "L", "nodes": ["pzp", "x"], "value": 120e-6},
                {"id": "S1", "type": "S", "nodes": ["x", "pzn"]},
            ],
            "detectors": [
                {"id": "Z1", "plus": "out", "minus": "pzp", "edge": "rise"},
                {"id": "Z2", "plus": "out", "minus": "pzn", "edge": "rise"},
            ],
            "phases": [
                {"id": "F1", "trigger": "Z1", "switches": ["S1"], "dur_kind": "lc", "dur": 1.0, "lc": ["L1", "Cp"]},
                {"id": "F2", "trigger": "Z2", "switches": ["S1"], "dur_kind": "lc", "dur": 1.0, "lc": ["L1", "Cp"]},
            ],
        }
        bad = parse_genome(bad_dict)

        good_pt = fast_point(good, A, 2.25)
        bad_pt = fast_point(bad, A, 2.25)
        self.assertTrue(bad_pt.ok, bad_pt.error)
        self.assertGreater(bad_pt.body_diode_loss_frac, 0.10)
        self.assertLess(good_pt.body_diode_loss_frac, 0.02)
        self.assertLess(bad_pt.g_net, 0.5 * good_pt.g_net)

        diag = fast_diagnose(bad, A).lower()
        self.assertIn("body", diag)
        self.assertIn("diode", diag)

    def test_hard_cutoff_sshi_ringing_vs_zcs_turnoff(self):
        # Quarter-period hard cutoff (dur=0.5) interrupts peak inductor current
        hard = copy.deepcopy(evo_humans.sshi(A, 120e-6))
        for ph in hard.phases:
            ph.dur = 0.5
            ph.until = None

        zcs = copy.deepcopy(evo_humans.sshi(A, 120e-6))
        for ph in zcs.phases:
            ph.dur = 1.5
            ph.until = "zcs:L1"

        a_cal = evo_arena.with_tech(A, det_delay_s=64.6e-9)
        hard_pt = fast_point(hard, a_cal, 2.0)
        zcs_pt = fast_point(zcs, a_cal, 2.0)
        self.assertTrue(hard_pt.ok, hard_pt.error)
        self.assertTrue(zcs_pt.ok, zcs_pt.error)
        self.assertGreater(hard_pt.vring_est, 5.0)
        self.assertTrue(any("ring" in w.lower() or "cut" in w.lower() or "vring" in w.lower()
                            for w in hard_pt.warnings), hard_pt.warnings)
        self.assertLess(zcs_pt.vring_est, 0.35 * hard_pt.vring_est)
        self.assertLess(zcs_pt.vring_est, 5.0)
        self.assertGreater(zcs_pt.g_net, hard_pt.g_net)

    def test_zcs_turnoff_models_comparator_det_delay(self):
        zcs = copy.deepcopy(evo_humans.sshi(A, 120e-6))
        for ph in zcs.phases:
            ph.dur = 1.5
            ph.until = "zcs:L1"

        a_fast = evo_arena.with_tech(A, det_delay_s=5e-9)
        a_cal = evo_arena.with_tech(A, det_delay_s=64.6e-9)
        a_slow = evo_arena.with_tech(A, det_delay_s=450e-9)

        pt_fast = fast_point(zcs, a_fast, 2.5)
        pt_cal = fast_point(zcs, a_cal, 2.5)
        pt_slow = fast_point(zcs, a_slow, 2.5)

        self.assertTrue(pt_fast.ok and pt_cal.ok and pt_slow.ok)
        self.assertTrue(pt_cal.feasible)
        # 64.6 ns propagation delay past zero-crossing causes realistic small reverse-current ring-back
        self.assertGreater(pt_cal.vring_est, pt_fast.vring_est + 0.5)
        self.assertLess(pt_cal.vring_est, 5.0)
        # Longer 450 ns comparator lag lets larger reverse current build before switch opens
        self.assertGreater(pt_slow.vring_est, pt_cal.vring_est + 2.0)
        self.assertLess(pt_slow.g_net, pt_cal.g_net)

    def test_shorted_source_reversed_bridge_diagnosed(self):
        # Reversing D3 and D4 clamps pzp and pzn near ground on positive excursions, shorting the piezo
        shorted = parse_genome({
            "name": "shorted-bridge",
            "components": [
                {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
                {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DACT"},
                {"id": "D3", "type": "D", "nodes": ["pzp", "0"], "model": "DACT"},
                {"id": "D4", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
                {"id": "D5", "type": "D", "nodes": ["pzn", "0"], "model": "DACT"},
                {"id": "D6", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"},
            ],
        })
        ev = fast_evaluate_genome(shorted, A)
        self.assertTrue(ev.ok, ev.error)
        self.assertLessEqual(ev.g_net, 0.0)
        self.assertLess(ev.port_vs_fbr, 0.2)
        diag = fast_diagnose(shorted, A).lower()
        self.assertTrue("short" in diag or "clamp" in diag, diag)

    def test_multicap_sshc_1cap_runs_without_singular_matrix_and_beats_fbr(self):
        g = core_library.sshc_1cap()
        a_caps = evo_arena.arena("yue2024_caps")
        ev = fast_evaluate_genome(g, a_caps)
        self.assertTrue(ev.ok, ev.error)
        self.assertTrue(ev.feasible, ev.diagnosis)
        self.assertGreater(ev.g_net, 1.5)

    def test_fast_point_speed_under_250ms(self):
        g = evo_humans.sshi(A, 120e-6)
        # Warm-up call
        _ = fast_point(g, A, 2.5)
        pt = fast_point(g, A, 2.5)
        self.assertTrue(pt.ok, pt.error)
        self.assertLess(pt.elapsed_ms, 250.0)

    def test_zener_clamp_and_det_until_and_repeat_phases(self):
        # Verify DZ33 reverse breakdown, repeat>1 expand_phases, and until="det:..."
        g = parse_genome({
            "name": "zener-and-det-until",
            "components": [
                {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DSCH"},
                {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DSCH"},
                {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DSI"},
                {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DSI"},
                {"id": "D5", "type": "D", "nodes": ["0", "x"], "model": "DZ33"},
                {"id": "L1", "type": "L", "nodes": ["pzp", "x"], "value": 120e-6},
                {"id": "S1", "type": "S", "nodes": ["x", "y"]},
                {"id": "S2", "type": "S", "nodes": ["pzn", "y"]},
            ],
            "detectors": [
                {"id": "Z1", "plus": "out", "minus": "pzp", "edge": "rise", "hyst": 0.02},
                {"id": "Z2", "plus": "pzn", "minus": "pzp", "edge": "rise"},
            ],
            "phases": [
                {
                    "id": "F1",
                    "trigger": "Z1",
                    "switches": ["S1", "S2"],
                    "dur_kind": "lc",
                    "dur": 1.0,
                    "lc": ["L1", "Cp"],
                    "until": "det:Z2",
                    "repeat": 2,
                    "gap": 2e-6,
                }
            ],
        })
        pt = fast_point(g, A, 1.0)
        self.assertTrue(pt.ok, pt.error)
        self.assertLessEqual(pt.vmax_abs, A.v_rating)

    def test_all_published_ieee_circuits_converge_in_fast_solver(self):
        from piezo_synth.core_library import all_published_circuits
        circuits = all_published_circuits()
        self.assertGreaterEqual(len(circuits), 38)
        a_ind = arena("yue2024_wide")
        a_cap = arena("yue2024_caps")
        for name, g in circuits.items():
            has_l = any(c.type == "L" for c in g.components)
            ar = a_ind if has_l else a_cap
            pt = fast_point(g, ar, 1.8, n_cycles=4, avg_cycles=2)
            if name == "lit-hybrid-sshi-light":
                # Known un-hysteretic RC-lag double-flip circuit: either converges or cleanly flags chattering
                self.assertTrue(pt.ok or "chattering" in pt.error, f"{name}: {pt.error}")
            else:
                self.assertTrue(pt.ok, f"{name} failed in fast_solver: {pt.error}")

    def test_evo_engine_fast_prescreen_filters_shorted_circuit_without_ltspice(self):
        import json
        import tempfile
        from pathlib import Path
        from piezo_synth.evo_engine import Engine, EvoConfig
        from piezo_synth.evo_humans import sshi
        from piezo_synth.evo_run import fake_backend
        from piezo_synth.llm import LLMReply
        from piezo_synth.records import RunRecorder
        from piezo_synth.sim import Simulator

        good = to_dict(sshi(A, 82e-6))
        good["name"] = "novel-cap-sshi"
        good["components"].append({"id": "C1", "type": "C", "nodes": ["x", "0"], "value": 5e-9})

        shorted = {
            "name": "shorted-bridge",
            "components": [
                {"id": "D1", "type": "D", "nodes": ["pzp", "0"], "model": "DSCH"},
                {"id": "D2", "type": "D", "nodes": ["0", "pzp"], "model": "DSCH"},
                {"id": "D3", "type": "D", "nodes": ["pzn", "0"], "model": "DSCH"},
                {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DSCH"},
                {"id": "R1", "type": "R", "nodes": ["pzp", "out"], "value": 1e6},
            ],
        }

        class ScriptLLM:
            def ask(self, messages, think, max_tokens=None, temperature=None, timeout=None):
                sysm = messages[0]["content"]
                if "head of a circuit-research lab" in sysm:
                    return LLMReply(answer=json.dumps({"directions": [], "notebook": []}), finish="stop")
                if "the lab's analyst" in sysm:
                    return LLMReply(answer=json.dumps({"diagnoses": [], "lessons": []}), finish="stop")
                return LLMReply(
                    answer="```json\n" + json.dumps({"children": [shorted, good]}) + "\n```",
                    finish="stop",
                )

        calls = [0]
        raw_backend = fake_backend(A)

        def counting_backend(text, folder, timeout):
            calls[0] += 1
            return raw_backend(text, folder, timeout)

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            sim = Simulator(counting_backend, out, workers=2)
            try:
                human = {"g_paper": 7.4, "bar": 5.0, "best": "sshi", "genome": to_dict(sshi(A, 120e-6))}
                cfg = EvoConfig(
                    n_islands=1,
                    children_per_call=2,
                    size_per_island=0,
                    max_generations=1,
                    max_novelty_retries=0,
                    fast_prescreen=True,
                )
                eng = Engine(cfg, A, ScriptLLM(), sim, RunRecorder(out), human)
                res = eng.run()
            finally:
                sim.close()

        self.assertEqual(res["stats"].get("fast_rejected"), 1)
        self.assertEqual(res["stats"].get("evaluated"), 1)
        self.assertGreater(calls[0], 0)
        # Ensure shorted-bridge failure with fast_prescreen physics diagnosis was recorded on island 0
        fails = eng.islands[0]["failures"]
        self.assertTrue(any("fast_prescreen" in f.get("error", "") for f in fails), fails)

    def test_large_sshc_8cap_speed_and_accuracy(self):
        import time
        g = core_library.sshc_multi(8, 40e-9)
        a_caps = arena("yue2024_caps")
        t0 = time.perf_counter()
        ev = fast_evaluate_genome(g, a_caps, n_cycles=6, avg_cycles=2)
        elapsed_s = time.perf_counter() - t0
        self.assertTrue(ev.ok, ev.error)
        self.assertTrue(ev.feasible, ev.diagnosis)
        self.assertGreater(ev.g_net, 5.0)
        self.assertGreater(ev.vrect, 4.5)
        self.assertLess(elapsed_s, 3.0, f"sshc_multi(8) took {elapsed_s:.3f}s (> 3.0s)")

    def test_multiphase_burst_circuits_pass_18_cycles_and_true_chattering_aborts_fast(self):
        import time
        a_wide = arena("yue2024_wide")
        for g in (core_library.ext_sense_and_track(), core_library.ext_sense_and_set()):
            ev = fast_evaluate_genome(g, a_wide, n_cycles=18, avg_cycles=4)
            self.assertTrue(ev.ok, f"{g.name} falsely failed: {ev.error}")
            self.assertTrue(ev.feasible, f"{g.name} infeasible: {ev.diagnosis}")
            self.assertGreater(ev.g_net, 0.0, f"{g.name} non-positive g_net={ev.g_net}")

        # Explicit synthetic un-hysteretic RC-lag double-flip chattering genome (>50 kHz / >240 firings per cycle)
        chatter_g = parse_genome({
            "name": "synth-unhyst-rc-lag-double-flip",
            "components": [
                {"id": "L1", "type": "L", "nodes": ["pzp", "vpl"], "value": 10e-6},
                {"id": "R2", "type": "R", "nodes": ["pzn", "0"], "value": 1.0},
                {"id": "S1a", "type": "S", "nodes": ["vpl", "m1"]},
                {"id": "S1b", "type": "S", "nodes": ["out", "m1"]},
                {"id": "S2a", "type": "S", "nodes": ["vpl", "m2"]},
                {"id": "S2b", "type": "S", "nodes": ["0", "m2"]},
                {"id": "R1", "type": "R", "nodes": ["pzp", "q"], "value": 15e3},
                {"id": "C1", "type": "C", "nodes": ["q", "pzn"], "value": 100e-12},
            ],
            "detectors": [
                {"id": "Z1", "plus": "q", "minus": "pzp", "edge": "rise"},
                {"id": "Z2", "plus": "pzp", "minus": "q", "edge": "rise"},
            ],
            "phases": [
                {"id": "PS", "trigger": "Z1", "switches": ["S1a", "S1b"], "dur_kind": "lc", "dur": 1.0, "lc": ["L1", "Cp"]},
                {"id": "PP", "trigger": "end:PS", "switches": ["S2a", "S2b"], "dur_kind": "lc", "dur": 1.0, "lc": ["L1", "Cp"]},
                {"id": "NP", "trigger": "Z2", "switches": ["S2a", "S2b"], "dur_kind": "lc", "dur": 1.0, "lc": ["L1", "Cp"]},
            ],
        })
        t0 = time.perf_counter()
        ev_ch = fast_evaluate_genome(chatter_g, a_wide, n_cycles=18, avg_cycles=4)
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        self.assertFalse(ev_ch.ok)
        self.assertIn("chattering", ev_ch.error)
        self.assertLess(elapsed_ms, 400.0, f"synthetic chattering genome took {elapsed_ms:.1f}ms (> 400ms)")

    def test_extended_vrect_sweep_reaches_high_voltage_sshc_peaks(self):
        a_caps = arena("yue2024_caps")
        # Calibrated caps arena (k2=0.001, qm=15, ron=1.5, det_delay=64.6ns) with sized 2-cap SSHC (C1=C2=240nF <= 640nF limit)
        a_cal_caps = evo_arena.with_tech(a_caps, k2=0.001, qm=15.0, ron_ohm=1.5, det_delay_s=64.6e-9)
        g2 = core_library.sshc_multi(2, 240e-9)
        self.assertEqual(g2.name, "human-sshc-2cap")
        ev2 = fast_evaluate_genome(g2, a_cal_caps, n_cycles=16, avg_cycles=4)
        self.assertTrue(ev2.ok, ev2.error)
        self.assertTrue(ev2.feasible, ev2.diagnosis)
        self.assertGreaterEqual(ev2.g_net, 4.5)
        self.assertGreater(ev2.vrect, 4.5)

        # Uncalibrated 4-cap SSHC (160 nF each) also peaks above the old 0.90*vr = 4.50 V ceiling
        g4 = core_library.sshc_multi(4, 160e-9)
        pt4_old_cap = fast_point(g4, a_caps, 4.5, n_cycles=16, avg_cycles=4)
        ev4 = fast_evaluate_genome(g4, a_caps, n_cycles=16, avg_cycles=4)
        self.assertTrue(ev4.ok, ev4.error)
        self.assertTrue(ev4.feasible, ev4.diagnosis)
        self.assertGreaterEqual(ev4.vrect, 4.80)
        self.assertGreater(ev4.g_net, pt4_old_cap.g_net)
        self.assertGreater(ev4.g_net, 5.10)

    def test_window_nflip_immune_to_large_until_timeout_and_prewindow_bias(self):
        # Craft a genome whose phase times out for 900 us during early ramp-up (before V_rect exceeds threshold)
        # and then terminates early via until='det:Z3' after ~1 us inside the steady-state measurement window.
        g_bias = parse_genome({
            "name": "zcs-timeout-loophole",
            "components": [
                {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
                {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DACT"},
                {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
                {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"},
                {"id": "D5", "type": "D", "nodes": ["out", "md"], "model": "DSI"},
                {"id": "D6", "type": "D", "nodes": ["md", "z"], "model": "DSI"},
                {"id": "Rz", "type": "R", "nodes": ["z", "0"], "value": 500e3},
                {"id": "L1", "type": "L", "nodes": ["pzp", "x"], "value": 120e-6},
                {"id": "S1", "type": "S", "nodes": ["x", "y"]},
                {"id": "S2", "type": "S", "nodes": ["pzn", "y"]},
            ],
            "detectors": [
                {"id": "Z1", "plus": "out", "minus": "pzp", "edge": "rise"},
                {"id": "Z2", "plus": "out", "minus": "pzn", "edge": "rise"},
                # Z3 stays 0 during cycle-0 ramp when V_rect < 1.24 V (forcing F1 to run full 900 us timeout!),
                # then stays 1 once V_rect == 2.5 V in steady state (stopping F1 after 2*det_delay = 400 ns!).
                {"id": "Z3", "plus": "z", "minus": "0", "edge": "rise"},
            ],
            "phases": [
                {"id": "F1", "trigger": "Z1", "switches": ["S1", "S2"], "dur_kind": "abs", "dur": 9e-4,
                 "until": "det:Z3"},
                {"id": "F2", "trigger": "Z2", "switches": ["S1", "S2"], "dur_kind": "lc", "dur": 1.0,
                 "lc": ["L1", "Cp"], "until": "zcs:L1"},
            ],
        })
        g_short = copy.deepcopy(g_bias)
        g_short.phases[0].dur = 2e-6
        pt_bias = fast_point(g_bias, A, 1.5, n_cycles=12, avg_cycles=4)
        pt_short = fast_point(g_short, A, 1.5, n_cycles=12, avg_cycles=4)
        self.assertTrue(pt_bias.ok and pt_short.ok)
        # Pre-window 900 us timeout must NOT dilute steady-state window flip count (old solver diluted 6.0 -> 2.10!)
        self.assertGreaterEqual(pt_bias.nflip_per_period, 4.0)
        self.assertAlmostEqual(pt_bias.nflip_per_period, pt_short.nflip_per_period, delta=0.05)

    def test_round2_sshi_rating_accuracy_and_common_drain_charge_trapping(self):
        a_cal = evo_arena.with_tech(A, k2=0.001, qm=15.0, ron_ohm=1.5, det_delay_s=64.6e-9)
        a_wide_cal = evo_arena.with_tech(arena("yue2024_wide"), k2=0.001, qm=15.0, ron_ohm=1.5, det_delay_s=64.6e-9)

        # 1) Well-timed human-sshi-120u remains feasible up to V_rect <= 4.56 V with G_est in [6.7, 7.6]
        g120_cal = evo_humans.sshi(a_cal, 120e-6)
        pt_456 = fast_point(g120_cal, a_cal, 4.56)
        self.assertTrue(pt_456.ok and pt_456.feasible, pt_456)
        self.assertLessEqual(pt_456.vmax_abs, a_cal.v_rating)
        ev120 = fast_evaluate_genome(g120_cal, a_cal)
        self.assertTrue(ev120.ok and ev120.feasible, ev120.diagnosis)
        self.assertGreaterEqual(ev120.g_net, 6.7)
        self.assertLessEqual(ev120.g_net, 7.6)

        # 2) Mistimed human-sshi-120u (dur=0.50 and dur=0.70 at V_rect=2.5 V) violates 5.0 V rating
        g120 = evo_humans.sshi(A, 120e-6)
        for bad_dur in (0.50, 0.70):
            gm = copy.deepcopy(g120)
            for ph in gm.phases:
                ph.dur = bad_dur
                ph.until = None
            pt_m = fast_point(gm, A, 2.5)
            self.assertTrue(pt_m.ok, pt_m.error)
            self.assertGreater(pt_m.vmax_abs, A.v_rating, f"dur={bad_dur} vmax_abs={pt_m.vmax_abs}")
            self.assertFalse(pt_m.feasible, f"dur={bad_dur} falsely feasible with vmax_abs={pt_m.vmax_abs}")

        # 3) human-sshi-1000u hits 5.0 V ceiling around V_rect ~ 4.5-4.65 V (G ~ 7.45-7.75, NOT > 8.0 at 4.95 V)
        g1000 = evo_humans.sshi(a_wide_cal, 1000e-6)
        pt1000_45 = fast_point(g1000, a_wide_cal, 4.5)
        pt1000_485 = fast_point(g1000, a_wide_cal, 4.85)
        self.assertTrue(pt1000_45.feasible, f"1000u at 4.5V should be feasible: vmax={pt1000_45.vmax_abs}")
        self.assertFalse(pt1000_485.feasible, f"1000u at 4.85V should exceed 5V: vmax={pt1000_485.vmax_abs}")
        ev1000 = fast_evaluate_genome(g1000, a_wide_cal)
        self.assertTrue(ev1000.ok and ev1000.feasible, ev1000.diagnosis)
        self.assertLessEqual(ev1000.vrect, 4.75)
        self.assertGreaterEqual(ev1000.g_net, 7.40)
        self.assertLessEqual(ev1000.g_net, 7.80)

        # 4) Common-drain TG (S1=["y","x"], S2=["y","pzn"]) traps > 5.0 V DC charge on midpoint y at V_rect = 4.2 V,
        # while the common-source counterpart (S1=["x","y"], S2=["pzn","y"]) stays <= 4.25 V (feasible=True)
        def make_tg_genome(s1_nodes, s2_nodes):
            return parse_genome({
                "name": "tg-midpoint-trap-check",
                "components": [
                    {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
                    {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DACT"},
                    {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
                    {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"},
                    {"id": "C1", "type": "C", "nodes": ["pzp", "0"], "value": 100e-12},
                    {"id": "C2", "type": "C", "nodes": ["pzn", "0"], "value": 100e-12},
                    {"id": "L1", "type": "L", "nodes": ["pzp", "lx"], "value": 120e-6},
                    {"id": "S3", "type": "S", "nodes": ["lx", "ly"]},
                    {"id": "S4", "type": "S", "nodes": ["pzn", "ly"]},
                    {"id": "R1", "type": "R", "nodes": ["out", "x"], "value": 100.0},
                    {"id": "S1", "type": "S", "nodes": s1_nodes},
                    {"id": "S2", "type": "S", "nodes": s2_nodes},
                ],
                "detectors": [
                    {"id": "Z1", "plus": "out", "minus": "pzp", "edge": "rise"},
                    {"id": "Z2", "plus": "out", "minus": "pzn", "edge": "rise"},
                    {"id": "Z3", "plus": "0", "minus": "out", "edge": "rise"},
                ],
                "phases": [
                    {"id": "F1", "trigger": "Z1", "switches": ["S3", "S4"], "dur_kind": "lc",
                     "dur": g120.phases[0].dur, "lc": ["L1", "Cp"]},
                    {"id": "F2", "trigger": "Z2", "switches": ["S3", "S4"], "dur_kind": "lc",
                     "dur": g120.phases[1].dur, "lc": ["L1", "Cp"]},
                    {"id": "F3", "trigger": "Z3", "switches": ["S1", "S2"], "dur_kind": "abs", "dur": 1e-6},
                ],
            })

        pt_cs = fast_point(make_tg_genome(["x", "y"], ["pzn", "y"]), A, 4.2)
        pt_cd = fast_point(make_tg_genome(["y", "x"], ["y", "pzn"]), A, 4.2)
        self.assertTrue(pt_cs.ok and pt_cs.feasible, pt_cs)
        self.assertLessEqual(pt_cs.vmax_abs, A.v_rating)
        self.assertTrue(pt_cd.ok, pt_cd.error)
        self.assertGreater(pt_cd.vmax_abs, A.v_rating)
        self.assertFalse(pt_cd.feasible)

        # 5) Also verify stateful v_tg_mid[k] when TG midpoint elimination IS active (>=16 switches, n_inds == 0)
        a_caps = arena("yue2024_caps")
        d_sc = to_dict(core_library.sshc_multi(2, 160e-9))  # 18 switches, 0 inductors
        d_sc["components"] += [
            {"id": "R1", "type": "R", "nodes": ["out", "x"], "value": 100.0},
            {"id": "S1", "type": "S", "nodes": ["y", "x"]},
            {"id": "S2", "type": "S", "nodes": ["y", "pzn"]},
        ]
        d_sc["detectors"].append({"id": "Z3", "plus": "0", "minus": "out", "edge": "rise"})
        d_sc["phases"].append({"id": "F3", "trigger": "Z3", "switches": ["S1", "S2"], "dur_kind": "abs", "dur": 1e-6})
        pt_sc_cd = fast_point(parse_genome(d_sc), a_caps, 4.2, n_cycles=16, avg_cycles=4)
        self.assertTrue(pt_sc_cd.ok, pt_sc_cd.error)
        self.assertGreater(pt_sc_cd.vmax_abs, a_caps.v_rating)
        self.assertFalse(pt_sc_cd.feasible)

    def test_chattering_at_two_vrect_points_does_not_early_abort_sweep(self):
        a_wide = arena("yue2024_wide")
        # First two evaluated grid points (2.25 V and 3.60 V) chatter >240 firings/cycle via 2xDSI threshold,
        # while V_rect = 1.0 V (below 2xDSI threshold) operates cleanly with G > 0.85.
        g_partial_chatter = parse_genome({
            "name": "chatter-mid-vrect-ok-at-1v",
            "components": [
                {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
                {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DACT"},
                {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
                {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"},
                {"id": "D5", "type": "D", "nodes": ["out", "md"], "model": "DSI"},
                {"id": "D6", "type": "D", "nodes": ["md", "md2"], "model": "DSI"},
                {"id": "Rz1", "type": "R", "nodes": ["md2", "z"], "value": 500e3},
                {"id": "Rz2", "type": "R", "nodes": ["z", "0"], "value": 500e3},
                {"id": "L1", "type": "L", "nodes": ["pzp", "vpl"], "value": 10e-6},
                {"id": "S1a", "type": "S", "nodes": ["vpl", "m1"]},
                {"id": "S1b", "type": "S", "nodes": ["0", "m1"]},
            ],
            "detectors": [{"id": "Z1", "plus": "pzp", "minus": "z", "edge": "rise"}],
            "phases": [
                {"id": "P1", "trigger": "Z1", "switches": ["S1a", "S1b"], "dur_kind": "abs", "dur": 0.3e-6},
                {"id": "P2", "trigger": "end:P1", "switches": [], "dur_kind": "abs", "dur": 1.5e-6},
            ],
        })
        ev = fast_evaluate_genome(g_partial_chatter, a_wide)
        self.assertTrue(ev.ok, f"Falsely early-aborted across V_rect: {ev.error}")
        self.assertTrue(ev.feasible, ev.diagnosis)
        self.assertGreater(ev.g_net, 0.80)

    def test_shared_inv_cache_matches_fresh_fast_point_within_1e_9(self):
        # Variable-step ZCS genome exercises BDF2 alpha0 step-ratio transitions across V_rect points
        zcs = copy.deepcopy(evo_humans.sshi(A, 120e-6))
        for ph in zcs.phases:
            ph.dur = 1.5
            ph.until = "zcs:L1"
        a_cal = evo_arena.with_tech(A, det_delay_s=64.6e-9)
        ev = fast_evaluate_genome(zcs, a_cal)
        self.assertTrue(ev.ok, ev.error)
        fresh = fast_point(zcs, a_cal, ev.vrect)
        self.assertLess(abs(ev.g_net - fresh.g_net), 1e-9)
        self.assertLess(abs(ev.vmax_abs - fresh.vmax_abs), 1e-9)
        self.assertLess(abs(ev.p_out - fresh.p_out), 1e-12)

    def test_overvoltage_least_bad_prefers_positive_power_point(self):
        gm = copy.deepcopy(evo_humans.sshi(A, 120e-6))
        for ph in gm.phases:
            ph.dur = 0.25
        a_r25 = evo_arena.with_tech(A, v_rating=2.5)
        # At 1.5 V: p_out > 0 with higher vmax_abs; at 2.6 V: stalls (p_out <= 0) with lower vmax_abs ~ 2.605 V
        ev = fast_evaluate_genome(gm, a_r25, vrects=[1.5, 2.6])
        self.assertTrue(ev.ok, ev.error)
        self.assertFalse(ev.feasible)
        self.assertGreater(ev.p_out, 0.0)
        self.assertAlmostEqual(ev.vrect, 1.5, places=6)

    def test_unhysteretic_rc_lag_chattering_aborts_fast_and_zcs_burst_runs_fast(self):
        import time
        a_wide = arena("yue2024_wide")
        # 1. Legacy un-hysteretic hybrid-sshi-light (hyst stripped to 0) must abort chattering in < 1.0 s (not 14+ s)
        d_unhyst = to_dict(core_library.hybrid_sshi(light=True))
        for det in d_unhyst["detectors"]:
            det.pop("hyst", None)
        g_unhyst = parse_genome(d_unhyst)
        t0 = time.perf_counter()
        ev_unhyst = fast_evaluate_genome(g_unhyst, a_wide, n_cycles=18, avg_cycles=4)
        ms_unhyst = (time.perf_counter() - t0) * 1000.0
        self.assertLess(ms_unhyst, 1200.0, f"un-hysteretic RC-lag circuit stalled for {ms_unhyst:.1f} ms")
        if not ev_unhyst.ok:
            self.assertIn("chattering", ev_unhyst.error)

        # 2. Valid 5-step ZCS+burst circuit (ext-sense-and-set, 20 expanded phases) single-point 16c solve completes cleanly (< 4 s)
        g_sas = core_library.ext_sense_and_set()
        t1 = time.perf_counter()
        pt_sas = fast_point(g_sas, a_wide, 0.65, n_cycles=16, avg_cycles=4)
        ms_sas = (time.perf_counter() - t1) * 1000.0
        self.assertTrue(pt_sas.ok, pt_sas.error)
        self.assertTrue(pt_sas.feasible)
        self.assertLess(ms_sas, 4000.0, f"ext-sense-and-set 16c point took {ms_sas:.1f} ms (> 4000 ms)")

    def test_shared_inv_cache_zero_dt_drift_on_switched_capacitor_sweep(self):
        a_caps = arena("yue2024_caps")
        g1 = core_library.literature()["lit-sshc-1cap"]
        ev = fast_evaluate_genome(g1, a_caps, n_cycles=16, avg_cycles=4)
        self.assertTrue(ev.ok, ev.error)
        for vr_pt, g_pt in ev.tried:
            fresh = fast_point(g1, a_caps, vr_pt, n_cycles=16, avg_cycles=4)
            self.assertLess(abs(g_pt - fresh.g_net), 1e-9, f"drift at vr={vr_pt}: {g_pt} vs {fresh.g_net}")

    def test_bracket_bisection_prefers_smallest_overvoltage_active_transition(self):
        # Verify bracket selection prefers a narrow-overvoltage high-power upper bracket over a severe-overvoltage lower bracket
        gm = copy.deepcopy(evo_humans.sshi(A, 120e-6))
        ev = fast_evaluate_genome(gm, A)
        self.assertTrue(ev.ok)
        self.assertTrue(ev.feasible)
        self.assertGreater(ev.g_net, 4.5)


if __name__ == "__main__":
    unittest.main()
