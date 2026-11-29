import contextlib
import io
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

    def _manual(self, name, meta, cfg=None, text="You are an expert X", llm=True):
        d = self.root / "man" / name
        d.mkdir(parents=True)
        (d / "run_meta.json").write_text(json.dumps(meta))
        if cfg is not None:
            (d / "config.json").write_text(json.dumps(cfg))
        if llm:
            (d / "llm").mkdir()
            (d / "llm" / "iter-01-1.json").write_text(json.dumps(
                {"messages": [{"role": "system", "content": text}, {"role": "user", "content": "u"}]}))

    def _dump(self):
        from dump_repro import dump
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            dump([self.root / "man"], self.root / "o")
        return sorted(p.name for p in (self.root / "o" / "prompts").iterdir()), err.getvalue()

    def test_missing_prompt_labels_from_config(self):
        self._manual("a", {"spec": "P1"}, {"hinted_prompt": True})
        self._manual("b", {"spec": "P2"}, {"hinted_prompt": False})
        self._manual("c", {"spec": "P3"}, {})
        self._manual("d", {"spec": "P4"}, None)
        names, _ = self._dump()
        self.assertEqual(names, ["P1-hinted.txt", "P2-neutral-1.txt", "P3-hinted.txt", "P4-hinted.txt"])

    def test_same_key_different_text_keeps_both_with_warning(self):
        import hashlib
        self._manual("a", {"spec": "P1", "prompt": "neutral-2"}, text="You are an expert A")
        self._manual("b", {"spec": "P1", "prompt": "neutral-2"}, text="You are an expert B")
        self._manual("c", {"spec": "P1", "prompt": "neutral-2"}, text="You are an expert B")
        names, err = self._dump()
        sha = lambda t: hashlib.sha256(t.encode()).hexdigest()[:8]
        self.assertEqual(names, sorted(f"P1-neutral-2-{sha(t)}.txt" for t in
                                       ("You are an expert A", "You are an expert B")))
        self.assertIn("warning", err.lower())
        readme = (self.root / "o" / "README.md").read_text(encoding="utf-8")
        for n in names:
            self.assertIn(n, readme)

    def test_baseline_without_llm_skipped(self):
        self._manual("a", {"spec": "P1", "prompt": "neutral-2"}, llm=False)
        names, _ = self._dump()
        self.assertEqual(names, [])


if __name__ == "__main__":
    unittest.main()
