import json
import random
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from piezo_synth import core_synth
from piezo_synth.core_data import record_key, run_records
from piezo_synth.core_library import literature
from piezo_synth.core_tokens import encode, library
from piezo_synth.evo_genome import structure_problems


def seeds():
    return dict(library(), **literature())


class MutateTest(unittest.TestCase):
    def test_every_mutant_is_valid_tokenizable_and_new(self):
        rng = random.Random(3)
        for name, g in seeds().items():
            for _ in range(15):
                out = core_synth.mutate(g, rng)
                self.assertIsNotNone(out, name)
                child, ops = out
                self.assertEqual(structure_problems(child), [], (name, ops))
                encode(child)
                self.assertNotEqual(record_key(child), record_key(g), (name, ops))
                self.assertTrue(ops and set(ops) <= set(core_synth.OPS), ops)

    def test_mutation_leaves_the_parent_alone(self):
        g = seeds()["lit-dssh"]
        before = record_key(g)
        rng = random.Random(0)
        for _ in range(20):
            core_synth.mutate(g, rng, n_ops=3)
        self.assertEqual(record_key(g), before)


class CorpusTest(unittest.TestCase):
    def test_deterministic_unique_and_traceable(self):
        a = core_synth.corpus(seeds(), n=60, seed=1)
        b = core_synth.corpus(seeds(), n=60, seed=1)
        self.assertEqual(len(a), 60)
        self.assertEqual([e["name"] for e in a], [e["name"] for e in b])
        self.assertEqual([record_key(e["genome"]) for e in a], [record_key(e["genome"]) for e in b])
        keys = {record_key(e["genome"]) for e in a} | {record_key(g) for g in seeds().values()}
        self.assertEqual(len(keys), 60 + len(seeds()))
        names = set(seeds()) | {e["name"] for e in a}
        for e in a:
            self.assertIn(e["parent"], names)
            self.assertEqual(e["genome"].name, e["name"])

    def test_changes_both_structure_and_program(self):
        used = Counter(op for e in core_synth.corpus(seeds(), n=200, seed=2) for op in e["ops"])
        for op in ("add_part", "remove_part", "rewire", "series", "value",
                   "trigger", "switch_set", "add_phase", "timing", "detector"):
            self.assertGreater(used[op], 0, op)

    def test_walks_go_beyond_one_step_from_the_seeds(self):
        c = core_synth.corpus(seeds(), n=200, seed=2)
        made = {e["name"] for e in c}
        self.assertTrue(any(e["parent"] in made for e in c))


class HoldoutTest(unittest.TestCase):
    def test_held_out_circuits_seed_no_mutant(self):
        self.assertNotIn("sece", sorted(core_synth.seeds()))    # core_data holds sece out by default
        self.assertIn("sece", sorted(core_synth.seeds(holdout=())))
        c = core_synth.corpus(core_synth.seeds(), n=300, seed=4)
        made = {e["name"]: e for e in c}
        for e in c:
            while e["parent"] in made:
                e = made[e["parent"]]
            self.assertNotEqual(e["parent"], "sece")

    def test_label_run_records_its_holdout(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            (d / "cal.json").write_text(json.dumps({"fitted": {}, "human_bar": {"bar": 7.19}}), encoding="utf-8")
            argv = ["--fake", "--n", "3", "--out", str(d / "s"), "--calibration", str(d / "cal.json"),
                    "--holdout", "sece", "doubler"]
            self.assertEqual(core_synth.main(argv), 0)
            self.assertEqual(json.loads((d / "s" / "progress.json").read_text(encoding="utf-8"))["holdout"],
                             ["sece", "doubler"])
            argv[-2:] = ["sece"]                                  # another holdout: another corpus
            self.assertEqual(core_synth.main(argv), 2)


class LabelRunTest(unittest.TestCase):
    def _cal(self, d: Path) -> Path:
        f = d / "cal.json"
        f.write_text(json.dumps({"passed": True, "fitted": {}, "human_bar": {"bar": 7.19}}), encoding="utf-8")
        return f

    def test_fake_label_run_resumes_and_feeds_the_dataset(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            out = d / "synth"
            argv = ["--fake", "--n", "6", "--out", str(out), "--calibration", str(self._cal(d)), "--workers", "2"]
            self.assertEqual(core_synth.main(argv), 0)
            rows = [json.loads(x) for x in (out / "synth.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(rows), 6)
            for r in rows:
                self.assertIn("parent", r)
                self.assertIn("ops", r)
                self.assertIn("in_class", r)
                self.assertTrue(r["ok"])
                self.assertGreater(r["g_net"], 0)
            prog = json.loads((out / "progress.json").read_text(encoding="utf-8"))
            self.assertEqual((prog["done"], prog["n"], prog["bar"]), (6, 6, 7.19))
            self.assertEqual(core_synth.main(argv), 0)          # resume: nothing left to label
            self.assertEqual(len((out / "synth.jsonl").read_text(encoding="utf-8").splitlines()), 6)
            stats = Counter()
            recs = run_records(out, stats)
            self.assertEqual(stats["source:synthetic"], 6)
            self.assertTrue(all(r.bar == 7.19 and r.g_net is not None for r in recs))

    def test_a_larger_n_labels_only_the_new_genomes(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            out = d / "synth"
            base = ["--fake", "--out", str(out), "--calibration", str(self._cal(d)), "--workers", "2"]
            core_synth.main(base + ["--n", "4"])
            first = (out / "synth.jsonl").read_text(encoding="utf-8").splitlines()
            core_synth.main(base + ["--n", "7"])
            rows = (out / "synth.jsonl").read_text(encoding="utf-8").splitlines()
            self.assertEqual(rows[:4], first)
            self.assertEqual(len({json.loads(r)["name"] for r in rows}), 7)

    def test_needs_a_bar(self):
        with tempfile.TemporaryDirectory() as t:
            self.assertEqual(core_synth.main(["--fake", "--n", "2", "--out", str(Path(t) / "s")]), 2)


if __name__ == "__main__":
    unittest.main()
