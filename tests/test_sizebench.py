import csv
import json
import tempfile
import unittest
from pathlib import Path

from piezo_synth import run as run_mod
from piezo_synth import sizebench


class SizebenchTest(unittest.TestCase):
    def test_fake_bench_writes_one_row_per_sizer_and_seed(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "bench3"
            cfg = Path(d) / "c.json"
            cfg.write_text(json.dumps({"max_rounds": 2, "mc_samples": 0, "size_budget": 4, "size_lambda": 2}))
            run_mod.main(["--fake", "--config", str(cfg), "--label", "full", "--spec", "P1",
                          "--out", str(root / "P1" / "full" / "seed1")])
            out, gen = Path(d) / "sb", Path(d) / "gen"
            rc = sizebench.main([str(root), "--out", str(out), "--sizers", "es,sa,ga", "--seeds", "1,2", "--fake",
                                 "--paper", str(gen)])
            self.assertEqual(rc, 0)
            with (out / "sizebench.csv").open() as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(sorted((r["sizer"], r["seed"]) for r in rows),
                             sorted((s, k) for s in ("es", "sa", "ga") for k in ("1", "2")))
            for k in ("spec", "run", "met_search", "met_all", "evals_to_met", "best_scalar", "worst_pout_uw",
                      "wall_s"):
                self.assertIn(k, rows[0])
            self.assertTrue(all(r["spec"] == "P1" for r in rows))
            t = (gen / "tab_sizers.tex").read_text()
            self.assertTrue(t.isascii())
            for s in ("es", "sa", "ga"):
                self.assertIn(s, t)
            # resumable: a second call adds nothing
            sizebench.main([str(root), "--out", str(out), "--sizers", "es,sa,ga", "--seeds", "1,2", "--fake"])
            with (out / "sizebench.csv").open() as f:
                self.assertEqual(len(list(csv.DictReader(f))), 6)


if __name__ == "__main__":
    unittest.main()
