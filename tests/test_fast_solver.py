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

        hard_pt = fast_point(hard, A, 2.0)
        zcs_pt = fast_point(zcs, A, 2.0)
        self.assertTrue(hard_pt.ok, hard_pt.error)
        self.assertTrue(zcs_pt.ok, zcs_pt.error)
        self.assertGreater(hard_pt.vring_est, 5.0)
        self.assertTrue(any("ring" in w.lower() or "cut" in w.lower() or "vring" in w.lower()
                            for w in hard_pt.warnings), hard_pt.warnings)
        self.assertLess(zcs_pt.vring_est, 0.35 * hard_pt.vring_est)
        self.assertLess(zcs_pt.vring_est, 5.0)
        self.assertGreater(zcs_pt.g_net, hard_pt.g_net)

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
                {"id": "D5", "type": "D", "nodes": ["0", "pzp"], "model": "DZ33"},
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


if __name__ == "__main__":
    unittest.main()
