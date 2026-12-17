"""Hardening tests for Core Tokenizer v2 (VOCAB_V2, encode_v2, decode_v2, augment_v2),
DSL v2 prompt schema exposure, and arena-aware seed filtering (--seed-arena) in core_data.py.
"""
import json
import tempfile
import unittest
from pathlib import Path

from piezo_synth import core_data as D
from piezo_synth import core_library as L
from piezo_synth import core_tokens as T
from piezo_synth import evo_arena, evo_humans, evo_prompts
from piezo_synth.core_canon import core_hash
from piezo_synth.evo_genome import DUR_LIMITS, GAP_LIMITS, HYST_LIMITS, parse_genome, structure_problems, to_dict
from piezo_synth.spec import LIMITS


def _read_jsonl(f: Path):
    return [json.loads(ln) for ln in f.read_text(encoding="utf-8").splitlines() if ln.strip()]


def _value_groups_v2(g):
    out = {}
    for x in g.components:
        if x.type in ("R", "C", "L"):
            out.setdefault(x.type, []).append(x.value)
    for ph in g.phases:
        out.setdefault(ph.dur_kind, []).append(ph.dur)
        if getattr(ph, "repeat", 1) > 1:
            out.setdefault("gap", []).append(ph.gap)
    for d in g.detectors:
        if d.hyst > 0:
            out.setdefault("hyst", []).append(d.hyst)
    return {k: sorted(v) for k, v in out.items()}


_RANGES_V2 = {
    "R": LIMITS["R"],
    "C": LIMITS["C"],
    "L": LIMITS["L"],
    "abs": DUR_LIMITS["abs"],
    "lc": DUR_LIMITS["lc"],
    "hyst": HYST_LIMITS,
    "gap": GAP_LIMITS,
}


class CoreTokensV2Test(unittest.TestCase):
    def test_vocab_v2_preserves_exact_417_prefix_for_warm_start(self):
        self.assertEqual(len(T.VOCAB), 417)
        self.assertEqual(T.VOCAB_V2[:417], T.VOCAB)
        self.assertGreater(len(T.VOCAB_V2), 417)
        self.assertEqual(len(set(T.VOCAB_V2)), len(T.VOCAB_V2))
        for i, tok in enumerate(T.VOCAB):
            self.assertEqual(T.TOKEN_ID[tok], i)
            self.assertEqual(T.TOKEN_ID_V2[tok], i)
        for tok in ("UZCS", "UDET", "GAP", "Z5", "Z8", "P9", "P48", "REP2", "REP20", "N17", "N80", "S17", "S68", "S68.1", "S68.2"):
            self.assertIn(tok, T.TOKEN_ID_V2)
            self.assertNotIn(tok, T.TOKEN_ID)
        # VALUE_RANGE keys must remain untouched for v1 backward compatibility
        self.assertEqual(set(T.VALUE_RANGE.keys()), {"R", "C", "L", "abs", "lc", "hyst"})
        self.assertEqual(T.GAP_RANGE, GAP_LIMITS)

    def test_v1_library_sequences_are_identical_under_encode_v2(self):
        for name, g in T.library().items():
            toks_v1 = T.encode(g)
            toks_v2 = T.encode_v2(g)
            self.assertEqual(toks_v2, toks_v1, name)
            g_dec = T.decode_v2(toks_v2, name=name)
            self.assertEqual(structure_problems(g_dec), [])
            self.assertEqual(core_hash(g_dec), core_hash(g), name)

    def test_all_40_published_circuits_round_trip_losslessly_in_v2(self):
        pub = L.all_published_circuits()
        self.assertEqual(len(pub), 40)
        for name, g in pub.items():
            with self.subTest(circuit=name):
                toks = T.encode_v2(g)
                self.assertEqual(toks[0], "<bos>")
                self.assertEqual(toks[-1], "<eos>")
                self.assertTrue(all(t in T.TOKEN_ID_V2 for t in toks), name)

                g2 = T.decode_v2(toks, name=name)
                self.assertEqual(structure_problems(g2), [], name)
                h1 = core_hash(g)
                h2 = core_hash(g2)
                self.assertFalse(h1.startswith("wl-"), f"{name} unexpectedly fell back to order-dependent wl- hash")
                self.assertEqual(h2, h1, f"core_hash mismatch after encode_v2/decode_v2 round-trip on {name}")

                # Verify numeric values (including gap) round-trip within half a bin
                a_vals, b_vals = _value_groups_v2(g), _value_groups_v2(g2)
                self.assertEqual(sorted(a_vals.keys()), sorted(b_vals.keys()), name)
                for kind in a_vals:
                    lo, hi = _RANGES_V2[kind]
                    tol = (hi / lo) ** (1 / (2 * T.N_BINS)) * (1 + 1e-9)
                    for v, w in zip(a_vals[kind], b_vals[kind]):
                        v_c = min(max(v, lo), hi)
                        self.assertLessEqual(max(w / v_c, v_c / w), tol, (name, kind, v, w))

                # Also verify augment_v2 variants decode to identical core_hash
                aug = T.augment_v2(g, 3, seed=11)
                self.assertGreaterEqual(len(aug), 1)
                self.assertEqual(aug[0], toks)
                for s in aug:
                    self.assertEqual(core_hash(T.decode_v2(s, name=name)), h1, name)

    def test_v2_eight_detectors_high_repeat_until_and_error_reporting(self):
        # Construct an 8-detector, 9-phase v2 circuit exercising Z1..Z8, P1..P9, UZCS, UDET, and REP12+GAP
        d = to_dict(T.library()["human-sshi-120u"])
        d["name"] = "v2-8det-9ph-zcs-udet-rep12"
        d["detectors"] = [
            {"id": f"Z{k}", "plus": "out" if k % 2 else "pzp", "minus": "pzn" if k <= 4 else "0",
             "edge": "rise" if k % 2 else "fall", "hyst": 0.02 if k == 8 else 0.0}
            for k in range(1, 9)
        ]
        d["phases"] = [
            {"id": "F1", "trigger": "Z1", "switches": ["S1", "S2"], "dur_kind": "lc", "dur": 1.0,
             "lc": ["L1", "Cp"], "until": "zcs:L1"},
            {"id": "F2", "trigger": "Z2", "switches": ["S1", "S2"], "dur_kind": "abs", "dur": 2e-5,
             "until": "det:Z8", "repeat": 12, "gap": 1.5e-5},
        ] + [
            {"id": f"F{k}", "trigger": f"Z{k - 1}", "switches": [], "dur_kind": "abs", "dur": 1e-6}
            for k in range(3, 9)
        ] + [
            {"id": "F9", "trigger": "end:F8", "switches": ["S1"], "dur_kind": "abs", "dur": 2e-6}
        ]
        g = parse_genome(d)
        toks = T.encode_v2(g)
        for must_have in ("Z8", "P9", "UZCS", "UDET", "REP12", "GAP"):
            self.assertIn(must_have, toks)
        g2 = T.decode_v2(toks, name=g.name)
        self.assertEqual(structure_problems(g2), [])
        self.assertEqual(core_hash(g2), core_hash(g))

        # Malformed v2 token and truncated UZCS / REP must raise TokenError
        with self.assertRaises(T.TokenError):
            T.decode_v2(toks[:-1] + ["BOGUS_TOK", "<eos>"])
        bad_rep = list(toks)
        gap_idx = bad_rep.index("GAP")
        del bad_rep[gap_idx:gap_idx + 2]  # REP12 without GAP Vnnn
        with self.assertRaises(T.TokenError):
            T.decode_v2(bad_rep)


class PromptSchemaDslV2Test(unittest.TestCase):
    def test_schema_text_exposes_until_zcs_det_repeat_and_gap(self):
        a = evo_arena.arena("yue2024_wide")
        human = {"g_paper": 7.40, "bar": 6.9, "best": "sshi", "genome": to_dict(evo_humans.sshi(a, 120e-6))}
        txt = evo_prompts._schema_text(a, human)
        for expected in (
            '"until"',
            "zcs:",
            "det:",
            '"repeat"',
            '"gap"',
            f"{a.tech.det_delay_s * 1e9:.3g} ns",
            f"{a.tech.p_det_w * 1e9:.3g} nW",
            f"{a.limits.n_phase}",
            "P_ctrl",
        ):
            self.assertIn(expected, txt)
        # Preserve existing test_evo_prompts invariants
        self.assertIn("runs its whole duration", txt)
        self.assertNotIn("ends early", txt)


class SeedArenaFilteringTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_default_seed_arena_none_preserves_unsimulated_seeds(self):
        out = self.root / "default-seeds"
        st = D.build([], out, augment_n=1, seed=0, only_ok=True)
        recs = {r["name"]: r for r in _read_jsonl(out / "genomes.jsonl")}
        self.assertIn("lit-bmrr-single-stage", recs)
        self.assertIsNone(recs["lit-bmrr-single-stage"]["ok"])
        self.assertIsNone(recs["lit-bmrr-single-stage"]["g_net"])
        self.assertEqual(st["filtered"]["quality"], 0)

    def test_seed_arena_labels_seeds_and_drops_5v_violating_high_voltage_seeds(self):
        out = self.root / "yue2024-wide-seeds"
        rc = D.main([
            "--out", str(out),
            "--augment", "1",
            "--seed-arena", "yue2024_wide",
            "--only-ok",
        ])
        self.assertEqual(rc, 0)
        st = json.loads((out / "stats.json").read_text(encoding="utf-8"))
        recs = {r["name"]: r for r in _read_jsonl(out / "genomes.jsonl")}
        seqs = _read_jsonl(out / "sequences.jsonl")

        # High-voltage 10-19V series circuits that violate 5 V rating must be dropped
        self.assertNotIn("lit-bmrr-single-stage", recs)
        self.assertNotIn("lit-piling-up-recless", recs)
        self.assertGreater(st["filtered"]["quality"], 0)

        # Valid 5V-safe seeds must be labeled with ok=True and positive g_net > 0
        for safe_name in ("human-fbr", "human-sshi-120u", "lit-s3bi-3step"):
            self.assertIn(safe_name, recs)
            self.assertIs(recs[safe_name]["ok"], True)
            self.assertIsNotNone(recs[safe_name]["g_net"])
            self.assertGreater(recs[safe_name]["g_net"], 0.0)

        # Heldout circuit (sece) remains in genomes.jsonl as heldout, excluded from sequences.jsonl
        self.assertEqual(recs["sece"]["split"], "heldout")
        self.assertTrue(all(s["ok"] is True and s["g_net"] is not None and s["g_net"] > 0.0 for s in seqs))

    def test_seed_arena_verified_seeds_survive_core_train_min_g_with_keep_seeds(self):
        from piezo_synth import core_train

        out = self.root / "seed-arena-train-filter"
        D.build([], out, augment_n=1, seed=0, val_mod=999999, only_ok=True, seed_arena="yue2024_wide")
        recs = [r for r in _read_jsonl(out / "genomes.jsonl") if r["split"] == "train"]
        low_g_seeds = [r for r in recs if r["source"] in ("human", "literature") and r["ok"] is True and r["g_net"] < 5.0]
        self.assertGreater(len(low_g_seeds), 5, "Expected multiple verified seeds with 0 < g_net < 5.0 (e.g. human-fbr)")

        # With keep_seeds=True, ALL ok=True verified seeds must survive min_g=5.0
        kept_ks, _ = core_train.load_weighted_split(out, "train", ctx=512, min_g=5.0, keep_seeds=True)
        self.assertEqual(len(kept_ks), len(recs))

        # With keep_seeds=False, only seeds with g_net >= 5.0 survive
        kept_strict, _ = core_train.load_weighted_split(out, "train", ctx=512, min_g=5.0, keep_seeds=False)
        self.assertEqual(len(kept_strict), sum(1 for r in recs if r["g_net"] >= 5.0))
        self.assertLess(len(kept_strict), len(kept_ks))

        # Failed seeds (ok=False, when built without --only-ok) must still be dropped even with keep_seeds=True
        out_all = self.root / "seed-arena-with-failed"
        D.build([], out_all, augment_n=1, seed=0, val_mod=999999, only_ok=False, seed_arena="yue2024_wide")
        recs_all = [r for r in _read_jsonl(out_all / "genomes.jsonl") if r["split"] == "train"]
        self.assertTrue(any(r["ok"] is False for r in recs_all))
        kept_no_fail, _ = core_train.load_weighted_split(out_all, "train", ctx=512, min_g=5.0, keep_seeds=True)
        self.assertEqual(len(kept_no_fail), sum(1 for r in recs_all if r["ok"] is True))

    def test_seed_calibration_explicit_and_auto_discovered_from_runs(self):
        from unittest import mock
        from piezo_synth.fast_solver import fast_evaluate_genome as real_fast_eval

        cal_payload = {
            "arena": "yue2024_sshi",
            "passed": True,
            "fitted": {"ron_ohm": 7.75, "k2": 0.045, "family_bound_g": 12.9},
            "human_bar": {"arena": "yue2024_wide", "bar": 8.42},
        }
        cal_file = self.root / "wide_cal.json"
        cal_file.write_text(json.dumps(cal_payload), encoding="utf-8")

        seen_arenas = []

        def spy_fast_eval(g, a, **kw):
            seen_arenas.append(a)
            return real_fast_eval(g, a, **kw)

        # 1. Explicit --seed-calibration via CLI
        out_explicit = self.root / "explicit-cal"
        with mock.patch("piezo_synth.fast_solver.fast_evaluate_genome", side_effect=spy_fast_eval):
            rc = D.main([
                "--out", str(out_explicit),
                "--augment", "1",
                "--seed-arena", "yue2024_wide",
                "--seed-calibration", str(cal_file),
                "--only-ok",
            ])
        self.assertEqual(rc, 0)
        self.assertTrue(seen_arenas)
        self.assertAlmostEqual(seen_arenas[0].tech.ron_ohm, 7.75)
        self.assertAlmostEqual(seen_arenas[0].k2, 0.045)
        recs_exp = _read_jsonl(out_explicit / "genomes.jsonl")
        train_seeds = [r for r in recs_exp if r["source"] in ("human", "literature") and r["split"] != "heldout"]
        self.assertTrue(train_seeds)
        self.assertTrue(all(r["bar"] == 8.42 for r in train_seeds))

        # 2. Auto-discovered calibration.json from run_dirs when seed_calibration is None
        run_dir = self.root / "run-with-cal"
        run_dir.mkdir()
        (run_dir / "calibration.json").write_text(
            json.dumps({"arena": "yue2024_sshi", "fitted": {"ron_ohm": 6.25, "l_q": 14.0}}),
            encoding="utf-8",
        )
        seen_arenas.clear()
        out_auto = self.root / "auto-cal"
        with mock.patch("piezo_synth.fast_solver.fast_evaluate_genome", side_effect=spy_fast_eval):
            D.build([run_dir], out_auto, augment_n=1, seed=0, only_ok=True, seed_arena="yue2024_wide")
        self.assertTrue(seen_arenas)
        self.assertAlmostEqual(seen_arenas[0].tech.ron_ohm, 6.25)
        self.assertAlmostEqual(seen_arenas[0].tech.l_q, 14.0)

        # 3. Explicit --seed-calibration from a DIFFERENT arena must apply fitted device models but NOT leak cross-arena bar
        cross_cal = self.root / "sshi_only_cal.json"
        cross_cal.write_text(json.dumps({
            "arena": "yue2024_sshi",
            "fitted": {"ron_ohm": 5.5},
            "human_bar": {"arena": "yue2024_sshi", "bar": 7.19},
        }), encoding="utf-8")
        out_cross = self.root / "explicit-cross-cal"
        D.build([], out_cross, augment_n=1, seed=0, only_ok=True,
                seed_arena="yue2024_wide", seed_calibration=cross_cal)
        recs_cross = _read_jsonl(out_cross / "genomes.jsonl")
        cross_seeds = [r for r in recs_cross if r["source"] in ("human", "literature") and r["split"] != "heldout"]
        self.assertTrue(cross_seeds)
        self.assertTrue(all(r["bar"] is None for r in cross_seeds),
                        f"Cross-arena bar leaked: {[r['bar'] for r in cross_seeds[:3]]}")

    def test_value_key_includes_gap_bin_for_repeated_phases(self):
        d1 = to_dict(L.extended_literature()["ext-nstep-sshi-5step"])
        d2 = json.loads(json.dumps(d1))
        for ph in d2["phases"]:
            if ph.get("repeat", 1) > 1:
                ph["gap"] = 250e-6
        g1, g2 = parse_genome(d1), parse_genome(d2)
        vk1, vk2 = D.value_key(g1), D.value_key(g2)
        self.assertIn("gap=", vk1)
        self.assertIn("gap=", vk2)
        self.assertNotEqual(vk1, vk2)
        self.assertNotEqual(D.record_key(g1), D.record_key(g2))
        # Non-repeated genome must NOT emit gap= in value_key
        self.assertNotIn("gap=", D.value_key(T.library()["human-sshi-120u"]))


class Round2LibraryRebarAndGrammarHygieneTest(unittest.TestCase):
    def test_evo_rebar_class_humans_includes_in_class_v2_champions(self):
        from piezo_synth import evo_rebar

        narrow = evo_rebar.class_humans(evo_arena.arena("yue2024_sshi"))
        wide = evo_rebar.class_humans(evo_arena.arena("yue2024_wide"))
        caps = evo_rebar.class_humans(evo_arena.arena("yue2024_caps"))

        self.assertIn("ext-zcs-p-sshi", narrow)
        self.assertIn("ext-zcs-p-sshi", wide)
        self.assertIn("ext-zcs-energy-investing", wide)
        for cap_champ in ("ext-fcr-7phase", "ext-flying-sc-4cap", "ext-spfcr-split-phase",
                          "human-sshc-2cap", "human-sshc-4cap", "human-sshc-8cap"):
            self.assertIn(cap_champ, caps)

    def test_all_40_published_circuits_converge_cleanly_including_hybrid_sshi_light(self):
        from piezo_synth.core_grammar import accepts
        from piezo_synth.fast_solver import fast_evaluate_genome

        g_light = L.hybrid_sshi(True)
        self.assertTrue(all(d.hyst > 0.0 for d in g_light.detectors))
        toks_light = T.encode(g_light)
        self.assertTrue(accepts(toks_light))

        wide = evo_arena.arena("yue2024_wide")
        pub = L.all_published_circuits()
        self.assertEqual(len(pub), 40)
        failed = {}
        false_prescreen_rejects = {}
        for name, g in pub.items():
            fev = fast_evaluate_genome(g, wide)
            if not fev.ok or fev.p_out <= 0.0:
                failed[name] = (fev.ok, fev.g_net, fev.p_out, fev.error, fev.diagnosis)
            pre = fast_evaluate_genome(g, wide, n_cycles=6, avg_cycles=2)
            if pre.ok and (pre.p_out <= 0.0 or pre.port_vs_fbr < 0.08) and any(c.type == "C" for c in g.components):
                pre = fast_evaluate_genome(g, wide, n_cycles=18, avg_cycles=4)
            if (not pre.ok) or pre.p_out <= 0.0 or pre.port_vs_fbr < 0.08:
                false_prescreen_rejects[name] = (pre.ok, pre.p_out, pre.port_vs_fbr, pre.error)
        self.assertEqual(failed, {}, f"Published circuits failed default fast_evaluate_genome: {failed}")
        self.assertEqual(false_prescreen_rejects, {}, f"Two-stage fast_prescreen false rejections: {false_prescreen_rejects}")

    def test_grammar_push_explicitly_rejects_vocab_v2_tokens(self):
        from piezo_synth.core_grammar import Grammar

        for v2_tok in ("UZCS", "UDET", "GAP", "REP2", "P9", "Z5", "N17", "S17", "S17.1"):
            gr = Grammar()
            with self.assertRaises(T.TokenError) as cm:
                gr.push(v2_tok)
            self.assertIn("VOCAB_V2 token", str(cm.exception))
            self.assertIn("417-token v1 VOCAB only", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
