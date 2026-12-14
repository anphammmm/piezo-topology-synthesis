"""Training dataset of the core model, built from the human library and a fake evolution run folder."""
import json
import math
import tempfile
import unittest
from pathlib import Path

from piezo_synth import core_data as D
from piezo_synth import core_tokens as T
from piezo_synth.core_canon import core_hash
from piezo_synth.core_library import literature
from piezo_synth.evo_genome import to_dict


def read_jsonl(f):
    return [json.loads(ln) for ln in Path(f).read_text(encoding="utf-8").splitlines() if ln.strip()]


def fake_run(root: Path) -> Path:
    """What a Panda run folder holds, warts included."""
    run = root / "yue-s1"
    (run / "llm").mkdir(parents=True)
    lib = T.library()
    sshi = to_dict(lib["human-sshi-120u"])
    loop = to_dict(lib["human-sshi-120u"])
    loop["name"] = "with-a-loose-tank"
    loop["components"] += [{"id": "La", "type": "L", "nodes": ["q", "r"], "value": 1e-4},
                           {"id": "Ca", "type": "C", "nodes": ["q", "r"], "value": 1e-9}]
    (run / "archive.json").write_text(json.dumps({"entries": [
        {"name": "sshi-copy", "genome": sshi, "g_net": 7.19, "audit": {"passed": True}},
        {"name": "loose", "genome": loop, "g_net": 1.0, "audit": {"passed": False}}], "pareto": []}),
        encoding="utf-8")
    state = {"elapsed_s": math.nan, "islands": [{
        "members": [{"name": "fbr", "genome": to_dict(lib["human-fbr"]), "g_net": -math.inf}],
        "failures": [{"name": "bad", "op": "mutate", "error": "invalid", "genome": {"name": "bad", "components": []}}]}]}
    (run / "state.json").write_text(json.dumps(state), encoding="utf-8")   # writes NaN and -Infinity
    (run / "progress.json").write_text(json.dumps({"phase": "evo", "bar": 7.19}), encoding="utf-8")
    kids = {"children": [dict(sshi, name="again"), {"name": "nonsense", "components": [{"id": "X1", "type": "Q"}]}]}
    (run / "llm" / "g001-s1-mutate-i0.json").write_text(json.dumps(
        {"role": "mutate", "reply": {"answer": "Here you go:\n" + json.dumps(kids), "error": None}}), encoding="utf-8")
    (run / "llm" / "g001-s1-analyst-i0.json").write_text(json.dumps(
        {"role": "analyst", "reply": {"answer": "", "error": "timeout"}}), encoding="utf-8")
    (run / "llm" / "g002-s1-mutate-i1.json").write_text('{"reply": {"answer": "{\\"chil', encoding="utf-8")
    return run


class BuildTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.run = fake_run(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def test_build_from_a_fake_run(self):
        out = self.root / "data"
        st = D.build([self.run], out, augment_n=8, seed=0)
        self.assertEqual(st["invalid"], 2)
        self.assertEqual(st["untokenizable"], 1)
        self.assertEqual(st["unreadable"], 1)
        recs = read_jsonl(out / "genomes.jsonl")
        h = core_hash(T.library()["human-sshi-120u"])
        sshi = [r for r in recs if r["hash"] == h and r["g_net"]]
        self.assertEqual(len(sshi), 1)
        self.assertAlmostEqual(sshi[0]["g_net"], 7.19)
        self.assertTrue(sshi[0]["audit_passed"])
        self.assertTrue(all(r["g_net"] is None or math.isfinite(r["g_net"]) for r in recs))
        self.assertEqual(len({r["key"] for r in recs}), len(recs))
        held = {r["key"] for r in recs if r["split"] == "heldout"}
        self.assertTrue(held)                                   # sece from the human library
        seqs = read_jsonl(out / "sequences.jsonl")
        self.assertTrue(seqs)
        self.assertFalse(held & {s["key"] for s in seqs})
        by_key = {r["key"]: r for r in recs}
        for r in recs:
            self.assertEqual(core_hash(T.decode(r["tokens"].split())), r["hash"])
        for s in seqs:
            self.assertEqual(core_hash(T.decode(s["tokens"].split())), by_key[s["key"]]["hash"])
        lit = {core_hash(g) for g in literature().values()}
        self.assertEqual({r["hash"] for r in recs if r["source"] == "literature"}, lit)
        self.assertEqual(st["by_source"]["literature"], len(lit))
        self.assertEqual(json.loads((out / "vocab.json").read_text(encoding="utf-8")), T.VOCAB)
        saved = json.loads((out / "stats.json").read_text(encoding="utf-8"))
        self.assertEqual(saved["records"]["heldout"], len([r for r in recs if r["split"] == "heldout"]))
        self.assertEqual(sum(saved["sequences"].values()), len(seqs))

    def test_labels_from_runs_with_different_bars_compare_as_ratios(self):
        # an older run under another arena model: its bar is higher, and so is its raw G for the same circuit
        old = self.root / "yue-s0"
        old.mkdir()
        sshi = to_dict(T.library()["human-sshi-120u"])
        (old / "archive.json").write_text(json.dumps({"entries": [
            {"name": "sshi-old", "genome": sshi, "g_net": 7.3, "audit": {"passed": True}}]}), encoding="utf-8")
        (old / "progress.json").write_text(json.dumps({"bar": 7.5}), encoding="utf-8")
        out = self.root / "two"
        st = D.build([old, self.run], out, augment_n=2, seed=0)
        recs = read_jsonl(out / "genomes.jsonl")
        h = core_hash(T.library()["human-sshi-120u"])
        best = [r for r in recs if r["hash"] == h and r["g_net"]]
        self.assertEqual(len(best), 1)
        self.assertEqual((best[0]["run"], best[0]["bar"]), ("yue-s1", 7.19))    # 7.19/7.19 beats 7.3/7.5
        self.assertEqual(st["bars"], {"yue-s0": 7.5, "yue-s1": 7.19})
        self.assertTrue(all(r["bar"] is None for r in recs if r["source"] in ("human", "literature")))

    def test_same_inputs_same_bytes(self):
        a, b = self.root / "a", self.root / "b"
        D.build([self.run], a, augment_n=4, seed=1)
        D.build([self.run], b, augment_n=4, seed=1)
        for f in ("genomes.jsonl", "sequences.jsonl", "stats.json"):
            self.assertEqual((a / f).read_bytes(), (b / f).read_bytes(), f)

    def test_unknown_holdout_name(self):
        with self.assertRaises(ValueError) as cm:
            D.build([], self.root / "x", holdout=("s3bi",))
        self.assertIn("sece", str(cm.exception))

    def test_cli(self):
        out = self.root / "cli"
        rc = D.main(["--runs", str(self.run), "--out", str(out), "--augment", "4"])
        self.assertEqual(rc, 0)
        self.assertTrue((out / "stats.json").exists())


if __name__ == "__main__":
    unittest.main()
