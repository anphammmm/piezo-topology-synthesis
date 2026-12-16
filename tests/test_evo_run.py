import contextlib
import csv
import io
import json
import tempfile
import unittest
from pathlib import Path

from piezo_synth import evo_arena, evo_humans, evo_run
from piezo_synth.evo_genome import parse_genome, to_dict

A = evo_arena.arena("yue2024_sshi")


def run_quiet(argv, **kw):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = evo_run.main(argv, **kw)
    return code, buf.getvalue()


class EvoRunTest(unittest.TestCase):
    def test_fake_run_writes_outputs(self):
        out = Path(tempfile.mkdtemp()) / "fake"
        code, log = run_quiet(["--fake", "--out", str(out), "--islands", "2", "--max-generations", "2"])
        self.assertEqual(code, 0, log)
        for f in ("state.json", "report.md", "pareto.csv", "llm_calls.csv", "calibration.json", "outcome.json"):
            self.assertTrue((out / f).exists(), f)
        rep = (out / "report.md").read_text(encoding="utf-8")
        self.assertIn("Human bar", rep)
        self.assertIn("FAKE", rep)
        with (out / "pareto.csv").open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertTrue(any(r["source"] == "human" for r in rows))
        self.assertTrue(any(r["source"] == "ai" for r in rows))
        with (out / "llm_calls.csv").open(encoding="utf-8") as f:
            roles = {r["role"] for r in csv.DictReader(f)}
        self.assertTrue({"labhead", "analyst"} <= roles)
        self.assertEqual(json.loads((out / "outcome.json").read_text())["generations"], 2)

    def test_missing_key_stops_before_any_simulation(self):
        out = Path(tempfile.mkdtemp()) / "nokey"
        calls = []

        def backend(text, folder, timeout):
            calls.append(text)
            raise AssertionError("no simulation may run")
        with self.assertRaises(SystemExit) as cm:
            run_quiet(["--out", str(out), "--llm-key", str(out / "missing-key")], backend=backend)
        self.assertIn("missing-key", str(cm.exception))
        self.assertEqual(calls, [])

    def test_resume_continues(self):
        out = Path(tempfile.mkdtemp()) / "res"
        run_quiet(["--fake", "--out", str(out), "--islands", "2", "--max-generations", "1"])
        code, log = run_quiet(["--fake", "--out", str(out), "--islands", "2", "--max-generations", "1"])
        self.assertEqual(code, 2)
        self.assertIn("--resume", log)
        code, log = run_quiet(["--fake", "--out", str(out), "--islands", "2", "--max-generations", "3", "--resume"])
        self.assertEqual(code, 0, log)
        self.assertEqual(json.loads((out / "state.json").read_text())["generation"], 3)

    def test_calibrate_only(self):
        out = Path(tempfile.mkdtemp()) / "cal"
        code, _ = run_quiet(["--fake", "--out", str(out), "--calibrate-only"])
        self.assertEqual(code, 0)
        self.assertTrue((out / "calibration.json").exists())
        self.assertFalse((out / "state.json").exists())

    def test_simulation_timeout_is_short_and_settable(self):
        # most arena simulations take seconds (calibration p99 55 s); a rare stiff circuit took 470 s and held
        # a whole CMA-ES batch for that long
        root = Path(tempfile.mkdtemp())
        seen = []
        fake = evo_run.fake_backend(A)

        def backend(text, folder, timeout):
            seen.append(timeout)
            return fake(text, folder, timeout)
        run_quiet(["--fake", "--out", str(root / "a"), "--calibrate-only"], backend=backend)
        self.assertEqual(set(seen), {150.0})
        seen.clear()
        run_quiet(["--fake", "--out", str(root / "b"), "--calibrate-only", "--sim-timeout", "40"], backend=backend)
        self.assertEqual(set(seen), {40.0})

    def test_reuses_a_calibration_file(self):
        root = Path(tempfile.mkdtemp())
        run_quiet(["--fake", "--out", str(root / "cal"), "--calibrate-only"])

        def backend(text, folder, timeout):
            raise AssertionError("calibration must not run again")
        code, _ = run_quiet(["--fake", "--out", str(root / "b"), "--calibrate-only",
                             "--calibration", str(root / "cal" / "calibration.json")], backend=backend)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads((root / "b" / "calibration.json").read_text())["human_bar"]["bar"],
                         json.loads((root / "cal" / "calibration.json").read_text())["human_bar"]["bar"])


class NoveltyTest(unittest.TestCase):
    def test_known_and_new(self):
        self.assertEqual(evo_humans.novelty(evo_humans.sshi(A, 56e-6)), "known:p-sshi")
        d = to_dict(evo_humans.sshi(A, 56e-6))
        d["components"].append({"id": "C1", "type": "C", "nodes": ["x", "pzn"], "value": 10e-9})
        self.assertEqual(evo_humans.novelty(parse_genome(d)), "new")

    def test_same_stage_other_program(self):
        d = to_dict(evo_humans.sshi(A, 56e-6))
        for p in d["phases"]:
            p["trigger"] = "Z1"
        d["detectors"] = [x for x in d["detectors"] if x["id"] == "Z1"]
        self.assertEqual(evo_humans.novelty(parse_genome(d)), "known-stage:p-sshi")

    def test_known_topologies_are_valid(self):
        self.assertEqual(set(evo_humans.KNOWN_TOPOLOGIES),
                         {"fbr", "p-sshi", "s-sshi", "sece", "doubler", "p-sshi-blocked"})
        hashes = {evo_humans.novelty(g) for g in evo_humans.KNOWN_TOPOLOGIES.values()}
        self.assertEqual(hashes, {f"known:{k}" for k in evo_humans.KNOWN_TOPOLOGIES})

    @staticmethod
    def blocked(model, x="x", y="y", dur=3.83):
        """lowL-sym-single (runs/evo/yue2024-s1, gen 20): reported "new", it is the diode-blocked P-SSHI."""
        bridge = to_dict(evo_humans.fbr(A))["components"]
        lc = {"dur_kind": "lc", "dur": dur, "lc": ["L1", "Cp"]}
        return parse_genome({
            "name": "lowL-sym-single",
            "components": bridge + [{"id": "Db1", "type": "D", "nodes": ["pzp", x], "model": model},
                                    {"id": "Db2", "type": "D", "nodes": ["pzn", y], "model": model},
                                    {"id": "L1", "type": "L", "nodes": [x, y], "value": 1012.57e-6},
                                    {"id": "S1", "type": "S", "nodes": [y, "pzn"]},
                                    {"id": "S2", "type": "S", "nodes": [x, "pzp"]}],
            "detectors": [{"id": "Z1", "plus": "out", "minus": "pzp", "edge": "rise"},
                          {"id": "Z2", "plus": "out", "minus": "pzn", "edge": "rise"}],
            "phases": [dict(lc, id="F1", trigger="Z1", switches=["S1"]),
                       dict(lc, id="F2", trigger="Z2", switches=["S2"])]})

    def test_diode_blocked_p_sshi_is_known(self):
        # Lu and Boussaid, TPEL 2015 (7084647): the blocking diodes' model does not count (DACT or DSCH)
        for model in ("DACT", "DSCH", "DSI"):
            self.assertEqual(evo_humans.novelty(self.blocked(model)), "known:p-sshi-blocked", model)
        self.assertEqual(evo_humans.novelty(self.blocked("DACT", x="na", y="nb", dur=1.0)), "known:p-sshi-blocked")
        d = to_dict(self.blocked("DSCH"))
        d["phases"][1]["trigger"] = "Z1"
        d["detectors"] = d["detectors"][:1]
        self.assertEqual(evo_humans.novelty(parse_genome(d)), "known-stage:p-sshi-blocked")

    def test_diode_blocked_p_sshi_with_active_blockers_is_out_of_the_wide_class(self):
        from piezo_synth.evo_genome import validate_genome
        wide = evo_arena.arena("yue2024_wide").limits
        self.assertTrue(any("active diodes" in p for p in validate_genome(self.blocked("DACT"), wide)))
        self.assertEqual(validate_genome(self.blocked("DSCH"), wide), [])


if __name__ == "__main__":
    unittest.main()
