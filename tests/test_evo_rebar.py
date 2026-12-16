import json
import tempfile
import unittest
from pathlib import Path

from piezo_synth import evo_arena, evo_rebar
from piezo_synth.evo_genome import parse_genome, validate_genome
from tests.fakes import FakeBackend
from tests.test_evo_lcheck import rising_with_l

NARROW = evo_arena.arena("yue2024_sshi")
WIDE = evo_arena.arena("yue2024_wide")


class WideArenaTest(unittest.TestCase):
    def test_medium_class_limits(self):
        lim = WIDE.limits
        self.assertEqual((lim.n_switch, lim.n_cap, lim.n_ind, lim.n_phase, lim.n_act), (4, 1, 1, 6, 4))
        self.assertAlmostEqual(lim.c_flying_f, 200e-9)
        self.assertAlmostEqual(lim.l_total_h, 2e-3)

    def test_same_piezo_and_rating_as_the_narrow_arena(self):
        for f in ("cp_f", "freq_hz", "voc_v", "k2", "qm", "vrect_range", "v_rating", "tech", "targets"):
            self.assertEqual(getattr(WIDE, f), getattr(NARROW, f), f)


class ClassHumansTest(unittest.TestCase):
    def test_every_candidate_is_inside_the_class(self):
        for a in (NARROW, WIDE):
            for name, g in evo_rebar.class_humans(a).items():
                self.assertEqual(validate_genome(g, a.limits), [], name)

    def test_wide_class_lets_in_the_larger_published_circuits(self):
        names = set(evo_rebar.class_humans(WIDE))
        for n in ("human-sshi-2000u", "human-sshi-1000u", "lit-hybrid-sshi-heavy", "lit-hybrid-sshi-light",
                  "lit-energy-investing"):
            self.assertIn(n, names)
        for n in ("lit-sshc-1cap", "lit-dssh", "lit-saece"):
            self.assertNotIn(n, names)

    def test_no_circuit_twice(self):
        from piezo_synth.core_data import record_key
        hs = [record_key(g) for g in evo_rebar.class_humans(WIDE).values()]
        self.assertEqual(len(hs), len(set(hs)))
        self.assertNotIn("known-fbr", evo_rebar.class_humans(WIDE))

    def test_narrow_class_keeps_only_the_sshi(self):
        names = set(evo_rebar.class_humans(NARROW))
        self.assertIn("human-sshi-120u", names)
        self.assertNotIn("human-sshi-1000u", names)
        self.assertNotIn("lit-hybrid-sshi-heavy", names)


class RebarRunTest(unittest.TestCase):
    def test_writes_a_calibration_with_the_fitted_values_and_a_new_bar(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            src = d / "cal.json"
            src.write_text(json.dumps({"passed": True, "fitted": {"ron_ohm": 2.5},
                                       "human_bar": {"bar": 7.19}}), encoding="utf-8")
            out = d / "wide"
            argv = ["--arena", "yue2024_wide", "--calibration", str(src), "--out", str(out), "--budget", "8",
                    "--workers", "2"]
            self.assertEqual(evo_rebar.main(argv, backend=FakeBackend(rising_with_l)), 0)
            cal = json.loads((out / "calibration.json").read_text(encoding="utf-8"))
            self.assertEqual(cal["fitted"], {"ron_ohm": 2.5})
            self.assertTrue(cal["passed"])
            hb = cal["human_bar"]
            self.assertEqual(set(hb["circuits"]), set(evo_rebar.class_humans(WIDE)))
            self.assertGreater(hb["bar"], 0)
            self.assertEqual(hb["source_bar"], 7.19)
            self.assertEqual(hb["arena"], "yue2024_wide")
            self.assertEqual(validate_genome(parse_genome(hb["genome"]), WIDE.limits), [])

    def test_does_not_overwrite_an_existing_bar(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            src = d / "cal.json"
            src.write_text(json.dumps({"fitted": {}, "human_bar": {"bar": 7.19}}), encoding="utf-8")
            out = d / "wide"
            out.mkdir()
            (out / "calibration.json").write_text("{}", encoding="utf-8")
            self.assertEqual(evo_rebar.main(["--arena", "yue2024_wide", "--calibration", str(src), "--out", str(out)],
                                            backend=FakeBackend(rising_with_l)), 2)


if __name__ == "__main__":
    unittest.main()
