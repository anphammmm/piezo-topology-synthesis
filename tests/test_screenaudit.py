import contextlib
import csv
import io
import json
import tempfile
import unittest
from pathlib import Path

from piezo_synth import screenaudit, spec
from piezo_synth.circuit import to_dict
from piezo_synth.netlist import build_screen_netlist, reference_circuit
from piezo_synth.records import PROPOSAL_FIELDS, RunRecorder
from piezo_synth.search import SearchConfig, run_search
from piezo_synth.sim import Simulator
from tests.fakes import FakeBackend, FakeLLM
from tests.test_search import BRIDGE_CLAMP, WITNESS, multi, physics


def hand_run(root: Path, name: str, designs: dict) -> Path:
    """A run folder with one screen_failed proposal per design (name -> circuit dict)."""
    root.mkdir(parents=True)
    rows = []
    with (root / "events.jsonl").open("w") as f:
        for k, (nm, d) in enumerate(designs.items()):
            f.write(json.dumps({"kind": "proposal", "iteration": 1, "k": k, "name": nm, "circuit": d}) + "\n")
            rows.append({"round": 1, "k": k, "name": nm, "status": "screen_failed", "worst_ratio": 0.3})
    with (root / "proposals.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, PROPOSAL_FIELDS)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    (root / "run_meta.json").write_text(json.dumps({"spec": "P1"}))
    return root


def screen_meas_any(text):
    return {"isn": 1e-6, "vout": 1.8}


class _StubSized:
    class best_ev:
        all_pass = False
        cond_pass = 0
    n_evals = 0


class ScreenAuditTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_rejected_structures_join(self):
        out = self.dir / "run"
        out.mkdir()
        sim = Simulator(FakeBackend(physics), out, workers=2)
        cfg = SearchConfig(max_rounds=2, min_rounds=1, proposals_per_round=3, size_budget=4, size_lambda=4,
                           size_min_gens=1, mc_samples=0, heartbeat_s=0.01, drain_top=1)
        run_search(cfg, FakeLLM([multi(BRIDGE_CLAMP, WITNESS)]), sim, RunRecorder(out, quiet=True))
        items = screenaudit.rejected_structures([out])
        self.assertGreaterEqual(len(items), 1)
        it = items[0]
        self.assertLess(it["worst_ratio"], 0.5)
        self.assertEqual(it["spec"], "P1")
        self.assertEqual(it["name"], "bridge + clamp")
        self.assertTrue(screenaudit.parse_circuit(it["circuit"]).components)

    def test_no_rejections_is_not_an_error(self):
        empty = self.dir / "empty"
        empty.mkdir()
        (empty / "proposals.csv").write_text(",".join(PROPOSAL_FIELDS) + "\n")
        self.assertEqual(screenaudit.rejected_structures([empty]), [])
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = screenaudit.main(["--roots", str(empty), "--out", str(self.dir / "o"), "--fake"])
        self.assertEqual(rc, 0)
        self.assertIn("no screen-rejected structures", buf.getvalue())

    def test_screen_vstore_override(self):
        cond = spec.condition(spec.SCREEN["conditions"][0])
        c = reference_circuit()
        self.assertIn("Vst vsn 0 2.4", build_screen_netlist(c, cond, vstore=2.4))
        self.assertIn(f"Vst vsn 0 {spec.SCREEN['vstore']:g}", build_screen_netlist(c, cond))

    def test_alpha_sweep_counts(self):
        items = [{"worst_ratio": r, "met": m} for r, m in zip([0.1, 0.3, 0.6, 0.9], [False, True, False, False])]
        rows = {r["alpha"]: r for r in screenaudit.alpha_sweep(items)}
        self.assertEqual((rows[0.5]["rejected"], rows[0.5]["false_rejections"]), (2, 1))
        self.assertEqual((rows[1.0]["rejected"], rows[1.0]["false_rejections"]), (4, 1))

    def test_fake_audit_cli(self):
        a = hand_run(self.dir / "a", "a", {"ref": to_dict(reference_circuit()), "clamp": BRIDGE_CLAMP})
        out = self.dir / "audit"
        with contextlib.redirect_stdout(io.StringIO()):
            rc = screenaudit.main(["--roots", str(a), "--n", "2", "--seed", "1", "--out", str(out), "--fake"])
        self.assertEqual(rc, 0)
        data = json.loads((out / "audit.json").read_text())
        self.assertEqual(len(data["items"]), 2)
        self.assertTrue((out / "audit.md").exists())
        self.assertIn("monotone", data["items"][0])

    def test_fake_audit_cli_with_scratch_packs_sim_folders(self):
        import os
        from unittest import mock
        a = hand_run(self.dir / "a", "a", {"ref": to_dict(reference_circuit()), "clamp": BRIDGE_CLAMP})
        out, scratch = self.dir / "audit", self.dir / "scratch"
        scratch.mkdir()
        with contextlib.redirect_stdout(io.StringIO()), mock.patch.dict(os.environ, {"PIEZO_SIM_SCRATCH": str(scratch)}):
            rc = screenaudit.main(["--roots", str(a), "--n", "2", "--seed", "1", "--out", str(out), "--fake"])
        self.assertEqual(rc, 0)
        self.assertFalse((out / "sims").exists())
        self.assertTrue((out / "sims.tar.gz").exists())
        self.assertEqual(list(scratch.iterdir()), [])

    def test_audit_screens_at_the_active_spec_vstore_and_06_above(self):
        item = {"run": "r", "spec": "P2", "name": "ref", "circuit": to_dict(reference_circuit()),
                "worst_ratio": 0.1}
        backend = FakeBackend(lambda text: screen_meas_any(text))
        sim = Simulator(backend, self.dir / "p2", workers=1)
        orig = screenaudit._size
        screenaudit._size = lambda *a, **k: (None, _StubSized())
        try:
            res = screenaudit.audit([item], sim, seed=1)
        finally:
            screenaudit._size = orig
        self.assertTrue(any("Vst vsn 0 4.5" in t for t in backend.calls))
        self.assertTrue(any("Vst vsn 0 5.1" in t for t in backend.calls))
        self.assertFalse(any("Vst vsn 0 1.8" in t for t in backend.calls))
        self.assertEqual((res[0]["vstore_low"], res[0]["vstore_high"]), (4.5, 5.1))
        self.assertNotIn("worst_ratio_2v4", res[0])

    def test_audit_checkpoints_each_item_and_skips_done_ones(self):
        c1 = to_dict(reference_circuit())
        c2 = BRIDGE_CLAMP
        items = [{"run": "r", "spec": "P1", "name": "a", "circuit": c1, "worst_ratio": 0.1},
                 {"run": "r", "spec": "P1", "name": "b", "circuit": c2, "worst_ratio": 0.2}]
        sim = Simulator(FakeBackend(lambda text: screen_meas_any(text)), self.dir / "ck", workers=1)
        calls = []
        orig = screenaudit._size
        screenaudit._size = lambda *a, **k: (calls.append(1), (None, _StubSized()))[1]
        try:
            seen = []
            res = screenaudit.audit(items, sim, seed=1, checkpoint=lambda es: seen.append(len(es)))
            self.assertEqual(seen, [1, 2])
            self.assertEqual(len(calls), 2)
            again = screenaudit.audit(items, sim, seed=1, done=res[:1])
            self.assertEqual(len(calls), 3)               # only the second item was sized again
            self.assertEqual([e["name"] for e in again], ["a", "b"])
        finally:
            screenaudit._size = orig

    def test_main_resumes_from_audit_json(self):
        a = hand_run(self.dir / "rs", "rs", {"ref": to_dict(reference_circuit()), "clamp": BRIDGE_CLAMP})
        out = self.dir / "res"
        args = ["--roots", str(a), "--n", "2", "--seed", "1", "--out", str(out), "--fake"]
        with contextlib.redirect_stdout(io.StringIO()):
            screenaudit.main(args)
            data = json.loads((out / "audit.json").read_text())
            data["items"][0]["marker"] = "kept"
            del data["items"][1]
            (out / "audit.json").write_text(json.dumps(data))
            screenaudit.main(args)
        data = json.loads((out / "audit.json").read_text())
        self.assertEqual(len(data["items"]), 2)
        self.assertEqual(sum(1 for e in data["items"] if e.get("marker") == "kept"), 1)

    def test_bad_inputs_are_skipped_with_a_message(self):
        good = hand_run(self.dir / "g", "g", {"ref": to_dict(reference_circuit())})
        # a row with no proposal event, a truncated events line and a circuit that does not parse
        with (good / "proposals.csv").open("a", newline="") as f:
            w = csv.DictWriter(f, PROPOSAL_FIELDS)
            w.writerow({"round": 9, "k": 9, "name": "orphan", "status": "screen_failed", "worst_ratio": 0.2})
            w.writerow({"round": 1, "k": 5, "name": "bad", "status": "screen_failed", "worst_ratio": 0.2})
        with (good / "events.jsonl").open("a") as f:
            f.write(json.dumps({"kind": "proposal", "iteration": 1, "k": 5, "name": "bad",
                                "circuit": {"components": "nonsense"}}) + chr(10))
            f.write('{"kind": "proposal", "iterat')
        noevents = hand_run(self.dir / "n", "n", {"x": to_dict(reference_circuit())})
        (noevents / "events.jsonl").unlink()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            items = screenaudit.rejected_structures([good, noevents])
        self.assertEqual([i["name"] for i in items], ["ref"])
        out = buf.getvalue()
        for word in ("orphan", "bad", "events.jsonl"):
            self.assertIn(word, out)

    def test_n_zero_is_not_an_error(self):
        a = hand_run(self.dir / "z", "z", {"ref": to_dict(reference_circuit())})
        with contextlib.redirect_stdout(io.StringIO()):
            rc = screenaudit.main(["--roots", str(a), "--n", "0", "--out", str(self.dir / "o0"), "--fake"])
        self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
