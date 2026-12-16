import importlib.util
import json
import math
import tempfile
import unittest
from pathlib import Path

from piezo_synth import core_train
from piezo_synth.core_canon import core_hash
from piezo_synth.core_data import build
from piezo_synth.core_grammar import accepts
from piezo_synth.core_tokens import TOKEN_ID, VOCAB, encode, library
from piezo_synth.evo_genome import to_dict

HAS_TORCH = importlib.util.find_spec("torch") is not None


class RewardWeightingUnitTest(unittest.TestCase):
    """Pure-Python tests for min-G filtering, reward weighting, and CLI parsing (run without torch)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def _variant(self, val: float, name: str) -> dict:
        d = to_dict(library()["human-fbr"])
        d["name"] = name
        d["components"].append({"id": "Rx", "type": "R", "nodes": ["out", "0"], "value": val})
        return d

    def _dataset_with_quality(self) -> Path:
        run = self.root / "run"
        run.mkdir()
        (run / "progress.json").write_text(json.dumps({"bar": 7.19}), encoding="utf-8")
        rows = [
            {"name": "hi", "ok": True, "g_net": 7.2, "genome": self._variant(1e5, "hi")},
            {"name": "mid", "ok": True, "g_net": 2.5, "genome": self._variant(2e4, "mid")},
            {"name": "lo", "ok": True, "g_net": 0.4, "genome": self._variant(5e3, "lo")},
            {"name": "crash", "ok": False, "g_net": None, "genome": self._variant(8e3, "crash")},
        ]
        (run / "synth.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
        data = self.root / "data"
        build([run], data, augment_n=2, seed=0, val_mod=999999)   # put all non-heldout in train
        return data

    def test_sequence_weight_modes_and_edge_cases(self):
        self.assertEqual(core_train.sequence_weight(7.2, True, "none"), 1.0)
        self.assertEqual(core_train.sequence_weight(None, False, "none"), 1.0)
        # exp mode: exp(g_net / temp), capped at max_weight, 0 on ok=False, 1 on unlabeled
        self.assertAlmostEqual(core_train.sequence_weight(6.0, True, "exp", temp=2.0), math.exp(3.0))
        self.assertAlmostEqual(core_train.sequence_weight(0.0, True, "exp", temp=2.0), 1.0)
        self.assertEqual(core_train.sequence_weight(100.0, True, "exp", temp=1.0, max_weight=50.0), 50.0)
        self.assertEqual(core_train.sequence_weight(None, False, "exp", temp=2.0), 0.0)
        self.assertEqual(core_train.sequence_weight(5.0, False, "exp", temp=2.0), 0.0)
        self.assertEqual(core_train.sequence_weight(None, None, "exp", temp=2.0), 1.0)
        # linear mode: 1 + max(0, g_net)
        self.assertAlmostEqual(core_train.sequence_weight(7.2, True, "linear"), 8.2)
        self.assertAlmostEqual(core_train.sequence_weight(-1.5, True, "linear"), 1.0)
        self.assertEqual(core_train.sequence_weight(200.0, True, "linear", max_weight=50.0), 50.0)
        self.assertEqual(core_train.sequence_weight(None, False, "linear"), 0.0)
        self.assertEqual(core_train.sequence_weight(None, None, "linear"), 1.0)
        with self.assertRaises(ValueError):
            core_train.sequence_weight(3.0, True, "bogus")
        with self.assertRaises(ValueError):
            core_train.sequence_weight(3.0, True, "exp", temp=0.0)

    def test_normalize_weights_preserves_token_weighted_mean_and_ratios(self):
        seqs = [[1, 2, 3, 4], [1, 2, 3, 4, 5, 6], [1, 2, 3]]
        raw = [1.0, 10.0, 2.0]
        nw = core_train.normalize_weights(seqs, raw)
        self.assertAlmostEqual(nw[1] / nw[0], 10.0)
        self.assertAlmostEqual(nw[2] / nw[0], 2.0)
        toks = [len(s) - 1 for s in seqs]
        self.assertAlmostEqual(sum(w * t for w, t in zip(nw, toks)), sum(toks))
        self.assertEqual(core_train.normalize_weights(seqs, [3.0, 3.0, 3.0]), [1.0, 1.0, 1.0])

    def test_load_weighted_split_filters_min_g_and_weights_rewards(self):
        data = self._dataset_with_quality()
        # Default: everything loaded with unit weight
        seqs0, w0 = core_train.load_weighted_split(data, "train", ctx=256)
        self.assertTrue(seqs0)
        self.assertTrue(all(w == 1.0 for w in w0))

        # min_g=2.0 (strict by default): keeps only hi (7.2) and mid (2.5), drops lo, crash, and unsimulated seeds
        seqs_g, w_g = core_train.load_weighted_split(data, "train", ctx=256, min_g=2.0)
        self.assertEqual(len(seqs_g), 4)   # 2 records x augment_n=2
        self.assertTrue(all(w == 1.0 for w in w_g))

        # min_g=2.0 with keep_seeds=True retains human/literature seeds too
        seqs_ks, _ = core_train.load_weighted_split(data, "train", ctx=256, min_g=2.0, keep_seeds=True)
        self.assertGreater(len(seqs_ks), len(seqs_g))

        # reward_weight="exp" drops crashed ok=False rows and up-weights hi over mid
        seqs_rw, w_rw = core_train.load_weighted_split(
            data, "train", ctx=256, min_g=2.0, reward_weight="exp", reward_temp=2.0)
        self.assertEqual(len(seqs_rw), 4)
        uniq_w = sorted(set(round(w, 6) for w in w_rw))
        self.assertEqual(len(uniq_w), 2)
        self.assertAlmostEqual(uniq_w[1] / uniq_w[0], math.exp((7.2 - 2.5) / 2.0), places=4)

        # reward_weight="linear" without min_g still drops crashed ok=False rows
        seqs_lin, w_lin = core_train.load_weighted_split(data, "train", ctx=256, reward_weight="linear")
        self.assertEqual(len(seqs_lin), len(seqs0) - 2)   # crashed record had 2 augmented sequences
        self.assertGreater(max(w_lin), min(w_lin))

        # Legacy sequences.jsonl without g_net/ok falls back to genomes.jsonl
        legacy = self.root / "legacy"
        legacy.mkdir()
        (legacy / "genomes.jsonl").write_text((data / "genomes.jsonl").read_text(encoding="utf-8"), encoding="utf-8")
        stripped = [json.dumps({"key": r["key"], "split": r["split"], "tokens": r["tokens"]})
                    for r in (json.loads(x) for x in (data / "sequences.jsonl").read_text(encoding="utf-8").splitlines())]
        (legacy / "sequences.jsonl").write_text("\n".join(stripped) + "\n", encoding="utf-8")
        seqs_leg, w_leg = core_train.load_weighted_split(
            legacy, "train", ctx=256, min_g=2.0, reward_weight="exp", reward_temp=2.0)
        self.assertEqual(len(seqs_leg), 4)
        self.assertEqual(sorted(round(w, 6) for w in w_leg), sorted(round(w, 6) for w in w_rw))

        # Threshold above every record returns empty split cleanly
        seqs_empty, w_empty = core_train.load_weighted_split(data, "train", ctx=256, min_g=99.0)
        self.assertEqual((seqs_empty, w_empty), ([], []))

    def test_weighted_batches_preserve_sequence_weight_alignment(self):
        import random
        seqs = [[i, i + 1] for i in range(10)]
        weights = [float(i + 1) for i in range(10)]
        seen = []
        for bs, bw in core_train._weighted_batches(seqs, weights, size=3, rng=random.Random(42)):
            for s, w in zip(bs, bw):
                self.assertEqual(w, float(s[0] + 1))
                seen.append(s[0])
        self.assertEqual(sorted(seen), list(range(10)))

    def test_cli_parses_min_g_and_reward_weight_options(self):
        a0 = core_train._parse_args(["--data", "d", "--out", "o"])
        self.assertIsNone(a0.min_g)
        self.assertEqual(a0.reward_weight, "none")
        self.assertAlmostEqual(a0.reward_temp, 2.0)
        self.assertAlmostEqual(a0.reward_max, 100.0)
        self.assertFalse(a0.keep_seeds)
        self.assertEqual(a0.device, "auto")
        self.assertFalse(a0.enforce_class)

        a1 = core_train._parse_args(["--data", "d", "--out", "o", "--reward-weight", "--epochs", "5",
                                     "--device", "cuda", "--enforce-class"])
        self.assertEqual(a1.reward_weight, "exp")
        self.assertEqual(a1.epochs, 5)
        self.assertEqual(a1.device, "cuda")
        self.assertTrue(a1.enforce_class)

        a2 = core_train._parse_args(["--data", "d", "--out", "o", "--min-g", "2.5", "--keep-seeds",
                                     "--reward-weight", "linear", "--reward-temp", "1.5", "--reward-max", "50",
                                     "--device", "cpu"])
        self.assertAlmostEqual(a2.min_g, 2.5)
        self.assertTrue(a2.keep_seeds)
        self.assertEqual(a2.reward_weight, "linear")
        self.assertAlmostEqual(a2.reward_temp, 1.5)
        self.assertAlmostEqual(a2.reward_max, 50.0)
        self.assertEqual(a2.device, "cpu")

    def test_resolve_device_modes(self):
        self.assertEqual(core_train.resolve_device("auto", cuda_available=True), "cuda")
        self.assertEqual(core_train.resolve_device("auto", cuda_available=False), "cpu")
        self.assertEqual(core_train.resolve_device("cpu", cuda_available=True), "cpu")
        self.assertEqual(core_train.resolve_device("cuda", cuda_available=False), "cuda")
        with self.assertRaises(ValueError):
            core_train.resolve_device("tpu", cuda_available=False)

    def test_length_bucketed_batches_cut_pad_waste_by_over_half(self):
        import random
        rng = random.Random(0)
        seqs = [[i] + [1] * rng.randint(30, 204) for i in range(512)]
        weights = [float(i + 1) for i in range(512)]

        def pad_tokens(batches):
            return sum(max(len(s) for s in b) * len(b) - sum(len(s) for s in b) for b in batches)

        # Baseline: unbucketed random batches
        order = list(range(len(seqs)))
        random.Random(1).shuffle(order)
        naive_batches = [[seqs[i] for i in order[k:k + 64]] for k in range(0, len(order), 64)]
        naive_pads = pad_tokens(naive_batches)

        # Bucketed unweighted batches
        b_unw = list(core_train._batches(seqs, 64, random.Random(1)))
        self.assertEqual(sorted(s[0] for b in b_unw for s in b), list(range(512)))
        self.assertLess(pad_tokens(b_unw), 0.5 * naive_pads)

        # Bucketed weighted batches preserve exact (seq, weight) pairing and also cut padding >50%
        b_w = list(core_train._weighted_batches(seqs, weights, 64, random.Random(2)))
        seen = []
        for bs, bw in b_w:
            for s, w in zip(bs, bw):
                self.assertEqual(w, float(s[0] + 1))
                seen.append(s[0])
        self.assertEqual(sorted(seen), list(range(512)))
        self.assertLess(pad_tokens([bs for bs, _ in b_w]), 0.5 * naive_pads)

    def test_load_weighted_split_counts_dropped_overlong_sequences(self):
        data = self._dataset_with_quality()
        all_seqs, _ = core_train.load_weighted_split(data, "train", ctx=512)
        ctx = 60
        expected_dropped = sum(len(s) > ctx for s in all_seqs)
        self.assertGreater(expected_dropped, 0)
        stats = {}
        kept, _ = core_train.load_weighted_split(data, "train", ctx=ctx, stats=stats)
        self.assertEqual(stats["dropped_too_long"], expected_dropped)
        self.assertEqual(len(kept) + expected_dropped, len(all_seqs))


@unittest.skipUnless(HAS_TORCH, "torch is not installed (the core model trains in a Panda job)")
class TrainTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.data = Path(self.tmp.name) / "data"
        build([], self.data, augment_n=2)

    def tearDown(self):
        self.tmp.cleanup()

    def test_model_shapes_and_causality(self):
        import torch
        from piezo_synth.core_train import ModelConfig, build_model
        m = build_model(ModelConfig(d_model=32, n_layer=1, n_head=2, dropout=0.0)).eval()
        x = torch.randint(0, len(VOCAB), (3, 10))
        y = m(x)
        self.assertEqual(tuple(y.shape), (3, 10, len(VOCAB)))
        x2 = x.clone()
        x2[:, 6:] = TOKEN_ID["<pad>"]            # later tokens cannot change earlier logits
        self.assertTrue(torch.allclose(m(x2)[:, :6], y[:, :6], atol=1e-5))

    def test_training_lowers_the_loss_and_writes_every_output(self):
        from piezo_synth import core_train
        out = Path(self.tmp.name) / "run"
        argv = ["--data", str(self.data), "--out", str(out), "--epochs", "25", "--d-model", "32", "--layers", "1",
                "--heads", "2", "--dropout", "0", "--batch", "8", "--lr", "3e-3", "--samples", "6", "--threads", "1"]
        self.assertEqual(core_train.main(argv), 0)
        log = [json.loads(x) for x in (out / "log.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual(len(log), 25)
        self.assertLess(log[-1]["train_loss"], 0.6 * log[0]["train_loss"])
        m = json.loads((out / "metrics.json").read_text(encoding="utf-8"))
        for k in ("n", "valid", "unique", "novel", "rediscovered", "in_class", "best_val_loss", "params"):
            self.assertIn(k, m)
        self.assertEqual(m["n"], 6)
        rows = [json.loads(x) for x in (out / "samples.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual(len(rows), 6)
        for r in rows:                              # a barely trained model may not finish; what finishes is grammatical
            self.assertTrue(r is None or accepts(r.split()), r)
        self.assertEqual(json.loads((out / "config.json").read_text(encoding="utf-8"))["model"]["d_model"], 32)

    def test_a_model_trained_on_one_circuit_samples_that_circuit(self):
        from piezo_synth import core_train
        g = library()["human-fbr"]
        toks = " ".join(encode(g))
        d = Path(self.tmp.name) / "one"
        d.mkdir()
        (d / "sequences.jsonl").write_text(json.dumps({"key": "k", "split": "train", "tokens": toks}) + "\n",
                                           encoding="utf-8")
        (d / "genomes.jsonl").write_text(json.dumps({"name": "human-fbr", "hash": core_hash(g), "split": "train"})
                                         + "\n", encoding="utf-8")
        cfg = core_train.ModelConfig(d_model=64, n_layer=2, n_head=2, dropout=0.0)
        m = core_train.train(d, Path(self.tmp.name) / "fit", cfg, epochs=200, batch=1, lr=3e-3, seed=0, threads=1,
                             max_minutes=None, n_samples=8, temperature=0.5, arena_id=None)
        self.assertLess(m["best_val_loss"], 0.05)
        self.assertEqual((m["valid"], m["unique"], m["novel"]), (1.0, 1 / 8, 0.0))

    def test_a_saved_model_loads_with_the_same_outputs(self):
        import torch
        from piezo_synth import core_train
        out = Path(self.tmp.name) / "run"
        core_train.main(["--data", str(self.data), "--out", str(out), "--epochs", "1", "--d-model", "32",
                         "--layers", "1", "--heads", "2", "--batch", "8", "--samples", "2", "--threads", "1"])
        m = core_train.load_model(out / "model.pt").eval()
        again = core_train.load_model(out / "model.pt").eval()
        x = torch.randint(0, len(VOCAB), (2, 7))
        self.assertTrue(torch.equal(m(x), again(x)))

    def test_weighted_loss_matches_unweighted_when_uniform_and_shifts_with_weights(self):
        import torch
        torch.manual_seed(0)
        m = core_train.build_model(core_train.ModelConfig(d_model=32, n_layer=1, n_head=2, dropout=0.0)).eval()
        s1 = [TOKEN_ID[t] for t in encode(library()["human-fbr"])]
        s2 = [TOKEN_ID[t] for t in encode(library()["doubler"])]
        l_unw = core_train._loss(m, [s1, s2]).item()
        l_uni = core_train._loss(m, [s1, s2], [1.0, 1.0]).item()
        self.assertAlmostEqual(l_unw, l_uni, places=5)
        l_s1 = core_train._loss(m, [s1]).item()
        l_s2 = core_train._loss(m, [s2]).item()
        nw_hi = core_train.normalize_weights([s1, s2], [100.0, 1.0])
        l_hi = core_train._loss(m, [s1, s2], nw_hi).item()
        self.assertLess(abs(l_hi - l_s1), abs(l_hi - l_s2))


if __name__ == "__main__":
    unittest.main()
