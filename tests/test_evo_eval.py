import re
import tempfile
import unittest
from pathlib import Path

from piezo_synth import evo_arena, evo_eval
from piezo_synth.evo_netlist import LEDGER_NAMES, STEPS_PER_PERIOD
from piezo_synth.sim import Simulator
from tests.fakes import FakeBackend
from tests.test_evo_netlist import sshi

A = evo_arena.arena("yue2024_sshi")
PFBR = evo_arena.p_fbr_star(A)


def vrect_of(text):
    return float(re.search(r"vrect=([-+0-9.eE]+)", text.splitlines()[0]).group(1))


def is_fine(text):
    # the audit's fine run has a 10x smaller maximum time step
    step = float(re.search(r"^\.tran 0 \S+ \S+ (\S+)", text, re.M).group(1))
    return step < 0.5 / (A.freq_hz * STEPS_PER_PERIOD)


def is_shifted(text):
    tstop = float(re.search(r"^\.tran 0 (\S+)", text, re.M).group(1))
    to = float(re.search(r"^\.meas TRAN e_port .* TO=(\S+)", text, re.M).group(1))
    return to < tstop - 1e-9


def meas(pout, nflip=20.0, vmax=3.0, ledger_err=0.0):
    """A consistent ledger for the given output power (window of 10 periods)."""
    tw = 10 / A.freq_hz
    e_out = pout * tw
    parts = {"e_out": e_out, "e_sw": 0.1 * abs(e_out), "e_lesr": 0.05 * abs(e_out), "e_diode": 0.02 * abs(e_out),
             "e_res": 0.01 * abs(e_out), "e_cap_delta": 0.0}
    m = dict(parts)
    m["e_port"] = sum(parts.values()) * (1 + ledger_err)
    m.update(pout=pout, nflip=nflip, vmax_abs=vmax)
    return m


class EvalTest(unittest.TestCase):
    def sim(self, fn):
        self.backend = FakeBackend(fn)
        return Simulator(self.backend, Path(tempfile.mkdtemp()), workers=4)

    def test_p_ctrl_formula(self):
        g = sshi()
        g.detectors = g.detectors[:1]
        g.phases[1].trigger = "end:F1"
        t = A.tech
        want = 1 * t.p_det_w + 2 * t.p_timer_w + 2.0 * 2 * t.qg_c * t.vdrive_v * A.freq_hz + 4 * t.p_det_w
        self.assertAlmostEqual(evo_eval.p_ctrl(g, A, 2.0), want, places=15)

    def test_golden_section_finds_peak(self):
        sim = self.sim(lambda text: meas(-(vrect_of(text) - 2.3) ** 2 * 1e-4 + 2e-4))
        ev = evo_eval.evaluate_genome(sshi(), A, sim, "t")
        self.assertTrue(ev.ok, ev.error)
        self.assertLessEqual(len(self.backend.calls), 8)
        self.assertEqual(ev.n_sims, len(self.backend.calls))
        self.assertLess(abs(ev.vrect - 2.3), 0.05)

    def test_given_vrect_is_one_sim(self):
        sim = self.sim(lambda text: meas(1e-4))
        ev = evo_eval.evaluate_genome(sshi(), A, sim, "t", vrect=2.0)
        self.assertEqual((len(self.backend.calls), ev.vrect), (1, 2.0))
        want = (1e-4 - evo_eval.p_ctrl(sshi(), A, 2.0)) / PFBR
        self.assertAlmostEqual(ev.g_net, want, places=9)
        self.assertEqual(set(LEDGER_NAMES) <= set(ev.ledger), True)

    def test_evaluate_marks_failed_sim(self):
        sim = self.sim(lambda text: None)
        ev = evo_eval.evaluate_genome(sshi(), A, sim, "t")
        self.assertFalse(ev.ok)
        self.assertIn("singular matrix", ev.error)
        self.assertEqual(ev.g_net, 0.0)

    LOG = ("LTspice 26.1.1 for Windows\nCircuit: Z:\\scratch\\sims\\4b69\\circuit.net\nStart Time: Sat Dec 12 2026\n"
           "Options:plotwinsize:0 reltol:1e-4\nsolver : Normal\nMaximum thread count: 64\ntnom : 27\n"
           "method : trap\nPer .tran options, skipping operating point for transient analysis.\n"
           "Singular matrix:  Check node pzn\n   Iteration No. 3\nTotal elapsed time: 0.000 seconds.\n")

    def test_a_simulation_error_is_explained_not_dumped(self):
        # the model reads the error: the log's header said nothing and cut off the cause
        e = evo_eval.explain_sim_error(self.LOG)
        self.assertTrue(e.startswith("singular matrix at node pzn"), e)
        self.assertIn("DC path", e)
        # diag6 on Panda: a detector that re-fires during its own flip (12 flips per cycle) also ends this way
        self.assertIn("re-fires", e)
        self.assertNotIn("Circuit:", e)
        self.assertIn("time step too small", evo_eval.explain_sim_error("x\nTime step too small; t=0.01\ny"))
        self.assertIn("ran out of time", evo_eval.explain_sim_error("timeout after 150 s"))
        # ltspice_run's own wording on Panda (smoke3)
        self.assertIn("ran out of time", evo_eval.explain_sim_error("LTspice didn't finish within 150.0 s"))
        e = evo_eval.explain_sim_error("a\nb\nUnknown device type: Q1\nc")
        self.assertEqual(e, "Unknown device type: Q1")
        self.assertLessEqual(len(evo_eval.explain_sim_error("z\n" * 500 + "w" * 900)), 300)
        self.assertEqual(evo_eval.explain_sim_error(""), "simulation failed")

    def test_failed_simulation_reports_the_explained_error(self):
        sim = Simulator(lambda text, folder, timeout: type("R", (), {"ok": False, "meas": {}, "error": self.LOG})(),
                        Path(tempfile.mkdtemp()))
        ev = evo_eval.evaluate_genome(sshi(), A, sim, "t")
        self.assertFalse(ev.ok)
        self.assertTrue(ev.error.startswith("singular matrix at node pzn"), ev.error)

    def test_port_power_relative_to_the_full_bridge(self):
        # a shorted or clamped source converts almost nothing: the model must see that, not loss fractions of ~0
        tw = evo_eval.AVG_CYCLES / A.freq_hz
        self.assertAlmostEqual(evo_eval.port_vs_fbr({"e_port": 2 * PFBR * tw}, A), 2.0, places=6)
        self.assertIsNone(evo_eval.port_vs_fbr({}, A))

    def test_negative_pout_is_not_harvest(self):
        sim = self.sim(lambda text: meas(-5e-6))
        ev = evo_eval.evaluate_genome(sshi(), A, sim, "t", vrect=2.0)
        self.assertTrue(ev.ok)
        self.assertLessEqual(ev.g_net, 0.0)

    def test_voltage_rating(self):
        sim = self.sim(lambda text: meas(1e-4, vmax=5.3))
        ev = evo_eval.evaluate_genome(sshi(), A, sim, "t")
        self.assertFalse(ev.ok)
        self.assertIn("voltage rating", ev.error)

    def test_voltage_rating_limits_the_search(self):
        # power grows with V_rect, but above 3 V the node voltages break the 5 V rating
        sim = self.sim(lambda text: meas(1e-5 * vrect_of(text), vmax=vrect_of(text) + 2.0))
        ev = evo_eval.evaluate_genome(sshi(), A, sim, "t")
        self.assertTrue(ev.ok, ev.error)
        self.assertLessEqual(ev.vrect + 2.0, A.v_rating)

    def test_audit_balance(self):
        for err, passed in ((0.05, False), (0.01, True)):
            sim = self.sim(lambda text, err=err: meas(1e-4, ledger_err=err))
            ev = evo_eval.evaluate_genome(sshi(), A, sim, "t", vrect=2.0)
            au = evo_eval.audit(sshi(), A, sim, ev, "t")
            self.assertEqual(au.passed, passed, au)

    def test_audit_step_and_window(self):
        sim = self.sim(lambda text: meas(1e-4 * (0.97 if is_fine(text) else 1.0)))
        ev = evo_eval.evaluate_genome(sshi(), A, sim, "t", vrect=2.0)
        au = evo_eval.audit(sshi(), A, sim, ev, "t")
        self.assertFalse(au.passed)
        self.assertGreater(au.step_err, 0.02)
        sim = self.sim(lambda text: meas(1e-4 * (0.99 if is_shifted(text) else 1.0)))
        ev = evo_eval.evaluate_genome(sshi(), A, sim, "t", vrect=2.0)
        au = evo_eval.audit(sshi(), A, sim, ev, "t")
        self.assertTrue(au.passed, au)
        self.assertGreater(au.window_err, 0.005)

    def test_audit_requires_steady_state(self):
        # energy released from storage inside the window closes the ledger but is not harvest
        def fn(text):
            m = meas(1e-4)
            m["e_cap_delta"] = -0.05 * m["e_port"]      # 5 % of the port energy came out of a store
            m["e_port"] = sum(m[k] for k in ("e_out", "e_sw", "e_lesr", "e_diode", "e_res", "e_cap_delta"))
            return m
        sim = self.sim(fn)
        ev = evo_eval.evaluate_genome(sshi(), A, sim, "t", vrect=2.0)
        au = evo_eval.audit(sshi(), A, sim, ev, "t")
        self.assertFalse(au.passed)
        self.assertTrue(any("stored energy" in w for w in au.warnings), au.warnings)

    def test_audit_reports_the_raw_switch_off_peak(self):
        # the rating is checked on sustained voltages; a raw transient above it is reported, not failed
        sim = self.sim(lambda text: dict(meas(1e-4, vmax=4.6), vpeak_abs=6.8))
        ev = evo_eval.evaluate_genome(sshi(), A, sim, "t", vrect=4.5)
        au = evo_eval.audit(sshi(), A, sim, ev, "t")
        self.assertTrue(au.passed, au)
        self.assertTrue(any("6.8 V" in w and "transient" in w for w in au.warnings), au.warnings)

    def test_audit_fails_when_a_check_run_breaks_the_rating(self):
        # the fine step resolves ringing the normal step smooths over: above the rating there, the point is not
        # feasible, even though its power agrees
        for check, name in ((is_fine, "fine step"), (is_shifted, "shifted window")):
            sim = self.sim(lambda text, check=check: meas(1e-4, vmax=6.2 if check(text) else 4.0))
            ev = evo_eval.evaluate_genome(sshi(), A, sim, "t", vrect=3.0)
            self.assertTrue(ev.ok, ev.error)
            au = evo_eval.audit(sshi(), A, sim, ev, "t")
            self.assertFalse(au.passed, (name, au))
            self.assertLess(max(au.step_err, au.window_err), 0.02)     # power agrees: the rating alone fails it
            self.assertTrue(any(name in w and "6.2 V" in w and "rating" in w for w in au.warnings),
                            (name, au.warnings))

    def test_nan_measurement_is_a_failed_point(self):
        sim = self.sim(lambda text: dict(meas(1e-4), pout=float("nan")))
        ev = evo_eval.evaluate_genome(sshi(), A, sim, "t", vrect=2.0)
        self.assertFalse(ev.ok)
        self.assertIn("not finite", ev.error)

    def test_family_bound_is_warning(self):
        a = evo_arena.with_tech(A, family_bound_g=1.0)
        sim = self.sim(lambda text: meas(5 * PFBR))
        ev = evo_eval.evaluate_genome(sshi(), a, sim, "t", vrect=2.0)
        au = evo_eval.audit(sshi(), a, sim, ev, "t")
        self.assertTrue(au.passed)
        self.assertTrue(any("family bound" in w for w in au.warnings), au.warnings)


if __name__ == "__main__":
    unittest.main()
