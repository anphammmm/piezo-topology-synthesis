import json
import sys
import tempfile
import unittest
from pathlib import Path

from piezo_synth import run as run_mod

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))


class DumpReproTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        cfg = self.root / "c.json"
        cfg.write_text(json.dumps({"max_rounds": 2, "mc_samples": 0, "size_budget": 4, "size_lambda": 2}))
        for spec in ("P1", "P2"):
            run_mod.main(["--fake", "--spec", spec, "--config", str(cfg), "--seed", "1",
                          "--out", str(self.root / "bench2" / spec / "full" / "seed1")])

    def tearDown(self):
        self.tmp.cleanup()

    def test_dump_from_fake_runs(self):
        from dump_repro import dump
        out = self.root / "supp"
        files = dump([self.root / "bench2", self.root / "missing"], out)
        for spec in ("P1", "P2"):
            p = out / "prompts" / f"{spec}-neutral-2.txt"
            self.assertTrue(p.exists())
            self.assertTrue(p.read_text(encoding="utf-8").startswith("You are an expert"))
        s = json.loads((out / "settings.json").read_text(encoding="utf-8"))
        for k in ("SIM", "SCREEN", "TOLERANCES", "CONTROLLERS", "CAMPAIGN_BASE", "llm"):
            self.assertIn(k, s)
        self.assertEqual(set(s["llm"]), {"model", "think", "no_think"})
        self.assertIn("max_tokens", s["llm"]["think"])
        self.assertTrue((out / "models.lib").read_text(encoding="utf-8").startswith(".model"))
        self.assertIn("models.lib", (out / "README.md").read_text(encoding="utf-8"))
        self.assertIn(out / "README.md", files)


if __name__ == "__main__":
    unittest.main()
