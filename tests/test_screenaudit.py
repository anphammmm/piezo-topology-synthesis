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


if __name__ == "__main__":
    unittest.main()
