import json
import math
import re
import tempfile
import unittest
from pathlib import Path

from piezo_synth import evo_arena, evo_humans
from piezo_synth.evo_genome import parse_genome, validate_genome
from piezo_synth.evo_netlist import esr, phase_seconds
from piezo_synth.sim import Simulator
from tests.fakes import FakeBackend
from tests.test_evo_eval import meas

A = evo_arena.arena("yue2024_sshi")


def inductance(text):
    m = re.search(r"^L_L1 \S+ \S+ (\S+)", text, re.M)
    return float(m.group(1)) if m else None


def vrect(text):
    return float(re.search(r"vrect=(\S+)", text.splitlines()[0]).group(1))


def scripted(scale):
    """Peak powers = scale * paper values, parabolic in V_rect around 1 V (FBR) or 4 V (SSHI)."""
    t = A.targets
    def fn(text):
        lv = inductance(text)
        if lv is None:
            peak, v0 = t["p_fbr_w"], 1.0
        else:
            peak = t["p_sshi_w"][min(t["p_sshi_w"], key=lambda k: abs(k - lv))]
            v0 = 4.0
        return meas(scale * peak * (1 - 0.05 * (vrect(text) - v0) ** 2), vmax=vrect(text) + 0.3)
    return fn


class HumansTest(unittest.TestCase):
    def sim(self, fn):
        return Simulator(FakeBackend(fn), Path(tempfile.mkdtemp()), workers=8)

    def test_genomes_validate(self):
        self.assertEqual(validate_genome(evo_humans.fbr(A), A.limits), [])
        for l_h in (27e-6, 56e-6, 120e-6):
            self.assertEqual(validate_genome(evo_humans.sshi(A, l_h), A.limits), [])

    def test_sshi_flips_after_each_conduction(self):
        g = evo_humans.sshi(A, 120e-6)
        self.assertEqual({(d.plus, d.minus, d.edge) for d in g.detectors},
                         {("out", "pzp", "rise"), ("out", "pzn", "rise")})
        self.assertEqual([p.dur_kind for p in g.phases], ["lc", "lc"])

    def test_sshi_flip_switch_is_back_to_back(self):
        # two NMOS sharing their source: together they block both polarities of the piezo voltage
        g = evo_humans.sshi(A, 120e-6)
        s1, s2 = [x for x in g.components if x.type == "S"]
        self.assertEqual(s1.nodes[1], s2.nodes[1])
        self.assertNotIn(s1.nodes[1], ("0", "pzp", "pzn", "out"))

    def test_flip_efficiency_closed_form(self):
        # series: ESR + two switches + the inductor's parallel resistance seen in series at the flip resonance
        z0 = math.sqrt(120e-6 / A.cp_f)
        r = esr(A, 120e-6) + 2 * A.tech.ron_ohm + z0 ** 2 / (A.tech.l_rp_k * math.sqrt(120e-6 / A.tech.coss_f))
        want = math.exp(-math.pi * r / (2 * z0))
        self.assertAlmostEqual(evo_humans.flip_efficiency(A, 120e-6), want, places=12)

    def test_calibration_errors(self):
        # the gate covers the arena's class: one inductor <= 120 uH flips at the 120 uH frequency
        errs = evo_humans.calibration_errors(A, self.sim(scripted(1.1)))
        self.assertEqual(set(errs), {"p_fbr", "p_sshi_120u", "flip_eff"})
        for k in ("p_fbr", "p_sshi_120u"):
            self.assertAlmostEqual(errs[k], 0.1, places=3)
        self.assertAlmostEqual(errs["flip_eff"], evo_humans.flip_efficiency(A, 120e-6) / 0.82 - 1, places=9)

    def test_calibrate_runs_and_reports(self):
        a2, rep = evo_humans.calibrate(A, self.sim(scripted(1.0)), budget=16)
        self.assertIsInstance(a2, evo_arena.Arena)
        self.assertEqual(set(rep["errors"]), {"p_fbr", "p_sshi_120u", "flip_eff"})
        self.assertEqual(set(rep["context_errors"]), {"p_sshi_27u", "p_sshi_56u"})
        self.assertIn("passed", rep)
        self.assertTrue(A.fit_ranges["p_det_w"][0] <= a2.tech.p_det_w <= A.fit_ranges["p_det_w"][1])

    def test_smaller_inductors_do_not_gate(self):
        # the model's flip loss scales as R/Z0, the paper's about as 1/L: the out-of-class points are context
        base = scripted(1.0)

        def fn(text):
            r = base(text)
            lv = inductance(text)
            if lv is not None and lv < 100e-6:
                r = meas(r["pout"] * 0.6, vmax=r["vmax_abs"])
            return r
        a2, rep = evo_humans.calibrate(A, self.sim(fn), budget=8)
        self.assertAlmostEqual(rep["context_errors"]["p_sshi_27u"], -0.4, places=3)
        self.assertTrue(all(abs(rep["errors"][k]) < 0.01 for k in ("p_fbr", "p_sshi_120u")))
        self.assertEqual(rep["passed"], abs(rep["errors"]["flip_eff"]) < evo_humans.GATE)

    def test_g_paper(self):
        self.assertLess(abs(evo_humans.g_paper(A) / (272.5 / 36.8) - 1), 0.005)

    def test_human_bar_takes_max(self):
        def fn(text):
            lv = inductance(text)
            p = evo_arena.p_fbr_star(A) * (3.0 if lv is None else 5.0)
            return meas(p * (1 - 0.05 * (vrect(text) - 2.0) ** 2), vmax=vrect(text) + 0.3)
        bar = evo_humans.human_bar(A, self.sim(fn), budget=16, seed=0,
                                   circuits={"fbr": evo_humans.fbr(A), "sshi": evo_humans.sshi(A, 120e-6)})
        self.assertEqual(bar["best"], "sshi")
        self.assertAlmostEqual(bar["bar"], bar["circuits"]["sshi"]["g_resized"])
        self.assertGreater(bar["circuits"]["sshi"]["g_resized"], bar["circuits"]["fbr"]["g_resized"])
        self.assertIn("genome", bar)

    def test_human_bar_is_sized_inside_the_class(self):
        def fn(text):
            lv = inductance(text) or 1e-5
            return meas(evo_arena.p_fbr_star(A) * (2.0 + math.log10(lv / 1e-5)) * (1 - 0.05 * (vrect(text) - 2.0) ** 2),
                        vmax=vrect(text) + 0.3)
        bar = evo_humans.human_bar(A, self.sim(fn), budget=24, seed=0)
        g = parse_genome(bar["genome"])
        self.assertEqual(validate_genome(g, A.limits), [])

    def test_human_bar_out_of_class_may_size_beyond_the_class(self):
        # the AI's out-of-class structures are sized without the class limits; the matching human check must be too
        def fn(text):
            lv = inductance(text) or 1e-5
            return meas(evo_arena.p_fbr_star(A) * (2.0 + math.log10(lv / 1e-5)) * (1 - 0.05 * (vrect(text) - 2.0) ** 2),
                        vmax=vrect(text) + 0.3)
        bar = evo_humans.human_bar(A, self.sim(fn), budget=24, seed=0,
                                   circuits={"sshi-1000u": evo_humans.sshi(A, 1e-3)}, in_class=False)
        g = parse_genome(bar["genome"])
        l1 = next(c.value for c in g.components if c.id == "L1")
        self.assertGreater(l1, A.limits.l_total_h)

    def test_sshi_flip_ends_at_the_current_zero(self):
        # dur is in units of pi*sqrt(L*Cp), half the LC period; the damped flip's current returns to zero a
        # little later, at pi/omega_d
        g = evo_humans.sshi(A, 120e-6)
        r = evo_humans.flip_r(A, 120e-6)
        w0 = 1 / math.sqrt(120e-6 * A.cp_f)
        alpha = r / (2 * 120e-6)
        want = math.pi / math.sqrt(w0 ** 2 - alpha ** 2)
        secs = phase_seconds(g, A)
        self.assertAlmostEqual(secs["F1"] / want, 1.0, places=6)
        self.assertGreater(g.phases[0].dur, 1.0)
        self.assertLess(g.phases[0].dur, 1.01)

    def test_calibrated_arena_loads_file(self):
        d = Path(tempfile.mkdtemp())
        self.assertEqual(evo_humans.calibrated_arena("yue2024_sshi", d), A)
        (d / "calibration.json").write_text(json.dumps({"arena": "yue2024_sshi",
                                                         "fitted": {"k2": 0.07, "ron_ohm": 3.0}}))
        a = evo_humans.calibrated_arena("yue2024_sshi", d)
        self.assertEqual((a.k2, a.tech.ron_ohm), (0.07, 3.0))


class CalibrateCliTest(unittest.TestCase):
    def test_writes_calibration_json(self):
        from piezo_synth import evo_calibrate
        d = Path(tempfile.mkdtemp())
        code = evo_calibrate.main(["--arena", "yue2024_sshi", "--out", str(d), "--budget", "16",
                                   "--bar-budget", "16", "--workers", "4"], backend=FakeBackend(scripted(1.0)))
        rep = json.loads((d / "calibration.json").read_text())
        self.assertEqual(code, 0 if rep["passed"] else 2)
        self.assertEqual(rep["arena"], "yue2024_sshi")
        self.assertIn("bar", rep["human_bar"])
        self.assertEqual(evo_humans.calibrated_arena("yue2024_sshi", d).tech.p_det_w, rep["fitted"]["p_det_w"])


if __name__ == "__main__":
    unittest.main()
