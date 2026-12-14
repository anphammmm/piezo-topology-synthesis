import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

from piezo_synth.core_canon import core_hash
from piezo_synth.core_data import build
from piezo_synth.core_grammar import accepts
from piezo_synth.core_tokens import TOKEN_ID, VOCAB, encode, library

HAS_TORCH = importlib.util.find_spec("torch") is not None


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


if __name__ == "__main__":
    unittest.main()
