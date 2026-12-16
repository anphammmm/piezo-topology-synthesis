import json
import math
import tempfile
import unittest
from pathlib import Path

from piezo_synth import evo_arena, evo_lcheck
from tests.fakes import FakeBackend
from tests.test_evo_eval import meas
from tests.test_evo_humans import inductance, vrect

A = evo_arena.arena("yue2024_sshi")


def rising_with_l(text):
    lv = inductance(text) or 1e-5
    return meas(evo_arena.p_fbr_star(A) * (2.0 + math.log10(lv / 1e-5)) * (1 - 0.05 * (vrect(text) - 2.0) ** 2),
                vmax=vrect(text) + 0.3)


class LCheckTest(unittest.TestCase):
    def test_sizes_sshi_at_each_inductance_and_compares_with_the_bar(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            cal = d / "cal.json"
            cal.write_text(json.dumps({"passed": True, "fitted": {}, "human_bar": {"bar": 7.19}}), encoding="utf-8")
            out = d / "lcheck"
            argv = ["--calibration", str(cal), "--out", str(out), "--l-uh", "120", "1000", "--budget", "16",
                    "--workers", "2"]
            self.assertEqual(evo_lcheck.main(argv, backend=FakeBackend(rising_with_l)), 0)
            res = json.loads((out / "lcheck.json").read_text(encoding="utf-8"))
            self.assertEqual(res["bar"], 7.19)
            self.assertEqual([r["l_start_uh"] for r in res["rows"]], [120.0, 1000.0])
            for r in res["rows"]:
                self.assertGreater(r["g_resized"], 0)
                self.assertGreaterEqual(r["g_resized"], r["g_rebuilt"])
                self.assertAlmostEqual(r["ratio_to_bar"], r["g_resized"] / 7.19)
                self.assertIn("l_sized_uh", r)
            self.assertGreater(res["rows"][1]["g_rebuilt"], res["rows"][0]["g_rebuilt"])

    def test_needs_a_bar(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            cal = d / "cal.json"
            cal.write_text(json.dumps({"fitted": {}}), encoding="utf-8")
            self.assertEqual(evo_lcheck.main(["--calibration", str(cal), "--out", str(d / "o")],
                                             backend=FakeBackend(rising_with_l)), 2)

    def test_simulator_is_closed_even_when_sizing_fails(self):
        # close() packs the scratch folders into sims.tar.gz and frees /scratch: a crash must not skip it
        from unittest import mock
        from piezo_synth.sim import Simulator
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            cal = d / "cal.json"
            cal.write_text(json.dumps({"fitted": {}, "human_bar": {"bar": 7.19}}), encoding="utf-8")
            argv = ["--calibration", str(cal), "--out", str(d / "o"), "--l-uh", "120", "--budget", "8"]
            with mock.patch.object(Simulator, "close") as close:
                self.assertEqual(evo_lcheck.main(argv, backend=FakeBackend(rising_with_l)), 0)
            close.assert_called_once()
            with mock.patch.object(Simulator, "close") as close, \
                    mock.patch("piezo_synth.evo_humans.human_bar", side_effect=RuntimeError("boom")):
                with self.assertRaises(RuntimeError):
                    evo_lcheck.main(argv, backend=FakeBackend(rising_with_l))
            close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
