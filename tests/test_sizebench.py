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
            roots = sorted({r["root_id"] for r in rows})
            self.assertTrue(1 <= len(roots) <= 2)                  # --top 2 structures per run
            for rid in roots:
                self.assertEqual(sorted((r["sizer"], r["seed"]) for r in rows if r["root_id"] == rid),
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
                self.assertEqual(len(list(csv.DictReader(f))), len(rows))


if __name__ == "__main__":
    unittest.main()


class RootPickTest(unittest.TestCase):
    def _run(self, d):
        run = Path(d) / "P1" / "full" / "seed1"
        rows = [("c1", "1", "llm", "tA", "5"), ("c2", "1", "llm", "tB", "20"), ("c3", "2", "llm", "tC", "12"),
                ("c4", "2", "size", "tA", "40"), ("c5", "3", "llm", "tB", "21")]
        (run / "candidates").mkdir(parents=True)
        with (run / "candidates.csv").open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "iteration", "origin", "topo_hash", "split", "scalar"])
            for r in rows:
                w.writerow([*r[:4], "search", r[4]])
        from piezo_synth.circuit import to_dict
        from piezo_synth.netlist import witness_circuit
        for cid, *_ in rows:
            (run / "candidates" / cid).mkdir()
            (run / "candidates" / cid / "circuit.json").write_text(json.dumps(to_dict(witness_circuit())))
        (run / "outcome.json").write_text(json.dumps({"selected_id": "c4"}))
        return run

    def test_roots_are_the_best_unsized_structures_not_the_selected_one(self):
        """The selected structure won through ES sizing: picking it would favour ES."""
        with tempfile.TemporaryDirectory() as d:
            got = [c.name for c in sizebench.roots_of(self._run(d), 2)]
            self.assertEqual(got, ["c2", "c3"])

    def test_odd_seed_folder_names_do_not_stop_the_bench(self):
        with tempfile.TemporaryDirectory() as d:
            run = self._run(d)
            odd = run.parent / "seed3_old"
            odd.mkdir()
            (odd / "outcome.json").write_text("{}")
            self.assertEqual(sizebench.main([d, "--out", str(Path(d) / "sb"), "--sizers", "es", "--seeds", "1",
                                             "--fake", "--specs", "P1"]), 0)


class PowerSignTest(unittest.TestCase):
    def test_reversed_output_is_no_power(self):
        from piezo_synth import spec
        from piezo_synth.evaluate import Evaluation
        conds = spec.search_conditions()[:2]
        ev = Evaluation(meas={conds[0].id: {"vavg": -2.0}, conds[1].id: {"vavg": 2.0}},
                        sim_ok={conds[0].id: True, conds[1].id: True})
        self.assertEqual(sizebench.worst_pout_uw(ev, conds), 0.0)
