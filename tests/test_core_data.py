"""Training dataset of the core model, built from the human library and a fake evolution run folder."""
import copy
import json
import math
import tempfile
import unittest
from pathlib import Path

from piezo_synth import core_data as D
from piezo_synth import core_tokens as T
from piezo_synth.core_canon import core_hash
from piezo_synth.core_library import literature
from piezo_synth.evo_genome import parse_genome, to_dict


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


class HygieneAndHoldoutTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def _variant(self, base_name: str, extra_r_val: float, name: str) -> dict:
        d = to_dict(T.library()[base_name])
        d["name"] = name
        d["components"].append({"id": "Rx", "type": "R", "nodes": ["out", "0"], "value": extra_r_val})
        return d

    def _rich_run(self) -> Path:
        run = self.root / "hygiene-run"
        (run / "llm").mkdir(parents=True)
        (run / "progress.json").write_text(json.dumps({"bar": 7.19}), encoding="utf-8")
        good_hi = self._variant("human-fbr", 1e5, "syn-hi")
        good_lo = self._variant("human-fbr", 2e4, "syn-lo")
        crashed = self._variant("human-fbr", 5e3, "syn-crash")
        failed = self._variant("human-fbr", 9e3, "fail-valid")
        llm_only = self._variant("human-fbr", 3e5, "llm-unscreened")
        synth_rows = [
            {"name": "syn-hi", "ok": True, "g_net": 6.4, "genome": good_hi},
            {"name": "syn-lo", "ok": True, "g_net": 1.1, "genome": good_lo},
            {"name": "syn-crash", "ok": False, "g_net": None, "genome": crashed},
        ]
        (run / "synth.jsonl").write_text("\n".join(json.dumps(r) for r in synth_rows) + "\n", encoding="utf-8")
        state = {"islands": [{"members": [], "failures": [{"name": "fail-valid", "genome": failed}]}]}
        (run / "state.json").write_text(json.dumps(state), encoding="utf-8")
        (run / "llm" / "g001.json").write_text(
            json.dumps({"reply": {"answer": json.dumps({"children": [llm_only]})}}), encoding="utf-8")
        return run

    def test_sequences_record_g_net_and_ok(self):
        run = self._rich_run()
        out = self.root / "out-meta"
        D.build([run], out, augment_n=2, seed=0)
        recs = {r["name"]: r for r in read_jsonl(out / "genomes.jsonl")}
        seqs_by_key = {}
        for s in read_jsonl(out / "sequences.jsonl"):
            seqs_by_key.setdefault(s["key"], []).append(s)
        self.assertIn("syn-hi", recs)
        hi_seq = seqs_by_key[recs["syn-hi"]["key"]][0]
        self.assertAlmostEqual(hi_seq["g_net"], 6.4)
        self.assertIs(hi_seq["ok"], True)
        crash_seq = seqs_by_key[recs["syn-crash"]["key"]][0]
        self.assertIsNone(crash_seq["g_net"])
        self.assertIs(crash_seq["ok"], False)
        fail_seq = seqs_by_key[recs["fail-valid"]["key"]][0]
        self.assertIsNone(fail_seq["g_net"])
        self.assertIs(fail_seq["ok"], False)
        llm_seq = seqs_by_key[recs["llm-unscreened"]["key"]][0]
        self.assertIsNone(llm_seq["g_net"])
        self.assertIsNone(llm_seq["ok"])

    def test_min_g_and_exclude_sources_filtering(self):
        run = self._rich_run()
        # min_g=3.0 with keep_seeds=True drops crashed, low-G, failure, llm; keeps high-G and human/lit seeds
        out1 = self.root / "out-ming"
        D.build([run], out1, augment_n=2, seed=0, min_g=3.0)
        names1 = {r["name"] for r in read_jsonl(out1 / "genomes.jsonl")}
        self.assertIn("syn-hi", names1)
        self.assertIn("human-fbr", names1)
        self.assertIn("sece", names1)
        for dropped in ("syn-lo", "syn-crash", "fail-valid", "llm-unscreened"):
            self.assertNotIn(dropped, names1)

        # min_g=3.0 with keep_seeds=False drops unsimulated seeds too, while keeping heldout sece
        out2 = self.root / "out-ming-noseed"
        D.build([run], out2, augment_n=2, seed=0, min_g=3.0, keep_seeds=False)
        recs2 = read_jsonl(out2 / "genomes.jsonl")
        names2 = {r["name"] for r in recs2}
        self.assertIn("syn-hi", names2)
        self.assertNotIn("human-fbr", names2)
        self.assertEqual([r["name"] for r in recs2 if r["split"] == "heldout"], ["sece"])
        seqs2 = read_jsonl(out2 / "sequences.jsonl")
        self.assertTrue(all(s["g_net"] is not None and s["g_net"] >= 3.0 and s["ok"] is True for s in seqs2))

        # exclude_sources drops specified sources only
        out3 = self.root / "out-excl"
        D.build([run], out3, augment_n=2, seed=0, exclude_sources=("failure", "llm"))
        names3 = {r["name"] for r in read_jsonl(out3 / "genomes.jsonl")}
        self.assertNotIn("fail-valid", names3)
        self.assertNotIn("llm-unscreened", names3)
        self.assertIn("syn-hi", names3)
        self.assertIn("syn-lo", names3)
        self.assertIn("syn-crash", names3)

        # only_ok drops ok=False and unscreened llm while keeping ok=True (even low-G) and seeds
        out4 = self.root / "out-ok"
        D.build([run], out4, augment_n=2, seed=0, only_ok=True)
        names4 = {r["name"] for r in read_jsonl(out4 / "genomes.jsonl")}
        self.assertIn("syn-hi", names4)
        self.assertIn("syn-lo", names4)
        self.assertIn("human-fbr", names4)
        for dropped in ("syn-crash", "fail-valid", "llm-unscreened"):
            self.assertNotIn(dropped, names4)

    def test_holdout_protect_excludes_one_edit_neighbors_of_holdout(self):
        sece = to_dict(T.library()["sece"])

        # 1. Diode model edit (same power stage)
        m_model = copy.deepcopy(sece)
        m_model["name"] = "sece-dsch"
        m_model["components"][-1]["model"] = "DSCH"

        # 2. Program edit (abs duration instead of lc, same power stage)
        m_prog = copy.deepcopy(sece)
        m_prog["name"] = "sece-abs"
        m_prog["phases"][0] = {"id": "E1", "trigger": "Z1", "switches": ["S1"], "dur_kind": "abs", "dur": 1e-5}

        # 3. add_part (1 extra resistor across piezo)
        m_add = copy.deepcopy(sece)
        m_add["name"] = "sece-add-r"
        m_add["components"].append({"id": "R1", "type": "R", "nodes": ["pzp", "pzn"], "value": 1e5})

        # 4. rewire (rewire D5 anode from x to r)
        m_rewire = copy.deepcopy(sece)
        m_rewire["name"] = "sece-rewire"
        m_rewire["components"][-1]["nodes"] = ["r", "out"]

        # 5. series (insert R1 in series with L1)
        m_series = copy.deepcopy(sece)
        m_series["name"] = "sece-series"
        for c in m_series["components"]:
            if c["id"] == "L1":
                c["nodes"] = ["m_ser", "x"]
        m_series["components"].append({"id": "R1", "type": "R", "nodes": ["r", "m_ser"], "value": 100.0})

        # Control: unrelated mutant from human-sshi-120u
        control = self._variant("human-sshi-120u", 1e5, "sshi-control")

        for gdict in (m_model, m_prog, m_add, m_rewire, m_series, control):
            T.encode(parse_genome(gdict))

        run = self.root / "near-sece"
        run.mkdir()
        (run / "progress.json").write_text(json.dumps({"bar": 7.19}), encoding="utf-8")
        rows = [{"name": d["name"], "ok": True, "g_net": 6.0, "genome": d}
                for d in (m_model, m_prog, m_add, m_rewire, m_series, control)]
        (run / "synth.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")

        # Default (holdout_protect=False) keeps them for backward compatibility
        out_unprot = self.root / "unprot"
        D.build([run], out_unprot, augment_n=2, seed=0)
        unprot_names = {r["name"] for r in read_jsonl(out_unprot / "genomes.jsonl")}
        for n in ("sece-dsch", "sece-abs", "sece-add-r", "sece-rewire", "sece-series", "sshi-control"):
            self.assertIn(n, unprot_names)

        # With holdout_protect=True, all 5 1-edit neighbors are dropped while sece & unrelated circuits stay
        out_prot = self.root / "prot"
        st = D.build([run], out_prot, augment_n=2, seed=0, holdout_protect=True)
        prot_recs = read_jsonl(out_prot / "genomes.jsonl")
        prot_names = {r["name"] for r in prot_recs}
        for n in ("sece-dsch", "sece-abs", "sece-add-r", "sece-rewire", "sece-series"):
            self.assertNotIn(n, prot_names, f"1-edit neighbor {n} leaked past holdout_protect")
        self.assertIn("sshi-control", prot_names)
        self.assertEqual([r["name"] for r in prot_recs if r["split"] == "heldout"], ["sece"])
        # All other library and literature circuits must survive without false positives
        expected_lib = (set(T.library()) | set(literature())) - {"sece"}
        self.assertTrue(expected_lib <= prot_names, expected_lib - prot_names)
        self.assertEqual(st["filtered"]["holdout_neighbor"], 5)

    def test_cli_hygiene_flags(self):
        run = self._rich_run()
        out = self.root / "cli-hygiene"
        rc = D.main(["--runs", str(run), "--out", str(out), "--augment", "2",
                     "--min-g", "3.0", "--exclude-sources", "failure", "llm",
                     "--no-keep-seeds", "--holdout-protect"])
        self.assertEqual(rc, 0)
        seqs = read_jsonl(out / "sequences.jsonl")
        self.assertTrue(seqs)
        self.assertTrue(all(s["g_net"] is not None and s["g_net"] >= 3.0 and s["ok"] is True for s in seqs))

    def test_split_handles_wl_fallback_hash(self):
        # core_canon.core_hash falls back to "wl-<12 hex>" on highly symmetric graphs; build() must not crash
        from unittest import mock
        run = self.root / "wl-run"
        run.mkdir()
        (run / "progress.json").write_text(json.dumps({"bar": 7.19}), encoding="utf-8")
        sym = self._variant("human-fbr", 1e5, "sym-wl")
        (run / "synth.jsonl").write_text(json.dumps({"name": "sym-wl", "ok": True, "g_net": 5.0, "genome": sym}) + "\n",
                                         encoding="utf-8")
        real_hash = D.core_hash
        target_h = real_hash(parse_genome(sym))

        def fake_hash(g):
            h = real_hash(g)
            return f"wl-{h}" if h == target_h else h

        with mock.patch.object(D, "core_hash", side_effect=fake_hash):
            out = self.root / "wl-out"
            D.build([run], out, augment_n=2, seed=0)
        recs = read_jsonl(out / "genomes.jsonl")
        wl = [r for r in recs if r["hash"].startswith("wl-")]
        self.assertEqual(len(wl), 1)
        self.assertIn(wl[0]["split"], ("train", "val"))


if __name__ == "__main__":
    unittest.main()
