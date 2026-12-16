import json
import random
import tempfile
import unittest
from pathlib import Path

from piezo_synth import core_model
from piezo_synth.core_canon import core_hash
from piezo_synth.core_data import build
from piezo_synth.core_grammar import accepts
from piezo_synth.core_tokens import ATTR, EOS, HUB_OF, PAD, TOKEN_ID, VOCAB, decode, encode, library
from piezo_synth.evo_arena import arena


def teacher(target):
    ids = [TOKEN_ID[t] for t in target]

    def step(prefixes):
        rows = []
        for p in prefixes:
            row = [0.0] * len(VOCAB)
            row[ids[len(p)]] = 50.0
            rows.append(row)
        return rows
    return step


class SamplerTest(unittest.TestCase):
    def test_a_teacher_model_is_reproduced_exactly(self):
        target = encode(library()["human-sshi-56u"])
        self.assertEqual(core_model.sample_batch(teacher(target), n=3, rng=random.Random(0)), [target] * 3)

    def test_samples_follow_the_grammar_whatever_the_model_wants(self):
        def greedy_for_the_wrong_tokens(prefixes):
            # Model strongly prefers illegal PAD and premature ATTR/EOS; lightly favors closing
            # already-started devices so walks finish within max_len now that up to 80 devices are legal.
            rows = []
            for p in prefixes:
                row = [0.0] * len(VOCAB)
                row[TOKEN_ID[PAD]] = 100.0
                row[TOKEN_ID[ATTR]] = 20.0
                row[TOKEN_ID[EOS]] = 20.0
                for h in HUB_OF.values():
                    row[TOKEN_ID[h]] = 2.0
                for tok in (VOCAB[i] for i in p):
                    if "." in tok:
                        d = tok.split(".")[0]
                        row[TOKEN_ID[f"{d}.1"]] = 2.0
                        row[TOKEN_ID[f"{d}.2"]] = 2.0
                rows.append(row)
            return rows
        got = core_model.sample_batch(greedy_for_the_wrong_tokens, n=20, rng=random.Random(1), max_len=400)
        done = [s for s in got if s is not None]
        self.assertGreater(len(done), 0)
        for s in done:
            self.assertTrue(accepts(s), s)
            self.assertNotIn(PAD, s)
            decode(s)

    def test_the_model_sees_unfinished_prefixes_of_one_length(self):
        seen = []

        def uniform(prefixes):
            seen.append({len(p) for p in prefixes})
            return [[0.0] * len(VOCAB) for _ in prefixes]
        core_model.sample_batch(uniform, n=8, rng=random.Random(2), max_len=40)
        self.assertTrue(all(len(s) == 1 for s in seen))
        self.assertEqual([next(iter(s)) for s in seen], list(range(1, len(seen) + 1)))

    def test_too_long_samples_are_none(self):
        self.assertEqual(core_model.sample_batch(lambda ps: [[0.0] * len(VOCAB)] * len(ps), n=4,
                                                 rng=random.Random(3), max_len=5), [None] * 4)

    def test_sample_batch_with_class_limits_is_100pct_valid_and_in_class(self):
        lim = arena("yue2024_sshi").limits
        rng_logits = random.Random(7)

        def adversarial_step(prefixes):
            rows = []
            for _ in prefixes:
                row = [rng_logits.uniform(-1.5, 1.5) for _ in range(len(VOCAB))]
                row[TOKEN_ID[PAD]] = 100.0
                rows.append(row)
            return rows

        got = core_model.sample_batch(adversarial_step, n=32, rng=random.Random(4), max_len=256, limits=lim)
        m = core_model.sample_metrics(got, set(), {}, limits=lim)
        self.assertEqual(m["valid"], 1.0)
        self.assertEqual(m["in_class"], 1.0)


class MetricsTest(unittest.TestCase):
    def test_validity_uniqueness_novelty_and_rediscovery(self):
        lib = library()
        train = {core_hash(lib["human-fbr"])}
        held = {"sece": core_hash(lib["sece"])}
        samples = [encode(lib["human-fbr"]), encode(lib["sece"]), encode(lib["sece"]), encode(lib["doubler"]),
                   None, ["<bos>", "VSS"]]
        m = core_model.sample_metrics(samples, train, held)
        self.assertEqual(m["n"], 6)
        self.assertAlmostEqual(m["valid"], 4 / 6)
        self.assertAlmostEqual(m["unique"], 3 / 4)       # of the valid samples, distinct structures
        self.assertAlmostEqual(m["novel"], 3 / 4)        # of the valid samples, structures not in training
        self.assertAlmostEqual(m["unique_novel"], 2 / 3)       # distinct novel / distinct valid
        self.assertAlmostEqual(m["unique_novel_of_n"], 2 / 6)  # distinct novel / total n
        self.assertEqual(m["rediscovered"], ["sece"])

    def test_mode_collapse_onto_one_novel_circuit_is_exposed(self):
        lib = library()
        train = {core_hash(lib["human-fbr"])}
        held = {"sece": core_hash(lib["sece"])}
        samples = [encode(lib["sece"])] * 10
        m = core_model.sample_metrics(samples, train, held)
        self.assertAlmostEqual(m["valid"], 1.0)
        self.assertAlmostEqual(m["unique"], 0.1)
        self.assertAlmostEqual(m["novel"], 1.0)
        self.assertAlmostEqual(m["unique_novel"], 1.0)
        self.assertAlmostEqual(m["unique_novel_of_n"], 0.1)

    def test_empty_and_all_invalid_samples(self):
        for samples in ([], [None, ["<bos>", "VSS"]]):
            m = core_model.sample_metrics(samples, set(), {})
            self.assertEqual(m["valid"], 0.0)
            self.assertEqual(m["unique"], 0.0)
            self.assertEqual(m["novel"], 0.0)
            self.assertEqual(m["unique_novel"], 0.0)
            self.assertEqual(m["unique_novel_of_n"], 0.0)


class DataTest(unittest.TestCase):
    def test_splits_and_hashes_from_a_dataset_folder(self):
        with tempfile.TemporaryDirectory() as t:
            build([], Path(t), augment_n=2)
            train = core_model.load_split(Path(t), "train")
            val = core_model.load_split(Path(t), "val")
            self.assertTrue(train)
            self.assertTrue(all(s[0] == TOKEN_ID["<bos>"] and s[-1] == TOKEN_ID[EOS] for s in train + val))
            train_h, held = core_model.dataset_hashes(Path(t))
            self.assertEqual(held, {"sece": core_hash(library()["sece"])})
            self.assertNotIn(held["sece"], train_h)
            rows = [json.loads(x) for x in (Path(t) / "genomes.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(train_h, {r["hash"] for r in rows if r["split"] == "train"})


if __name__ == "__main__":
    unittest.main()
