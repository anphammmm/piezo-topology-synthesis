"""Paper-2 Core Stack tests (Slice 3):
- S4-1: HoldoutGuard cold-start leakage closure (0% leakage across 5 held-out targets x 10 cold-start motifs, 0 new FPs)
- S4-2: Boundary bin clamp (`quantize_in_class`, `encode`/`encode_v2` with `limits`) for Grammar(limits) & PrefixTrieBan
- Pod 15: `core_synth.py` `--coldstart`, `--auto-coldstart-repair`, `--fast-prescreen`, `--pareto-grid`, `--samples-jsonl`
- S5-1: `docs/ieee_167_topology_catalog.json` 21-pair strict deduplication & 0 family/genome mismatches
"""
from __future__ import annotations

import copy
import json
import re
import tempfile
import unittest
from dataclasses import dataclass
from pathlib import Path

from piezo_synth import core_data as D
from piezo_synth import core_library as L
from piezo_synth import core_synth
from piezo_synth import core_tokens as T
from piezo_synth.core_canon import core_hash
from piezo_synth.core_grammar import Grammar, PrefixTrieBan
from piezo_synth.evo_arena import ClassLimits, arena, p_fbr_star
from piezo_synth.evo_genome import Genome, parse_genome, to_dict, validate_genome


REPO_ROOT = Path(__file__).resolve().parents[1]
CATALOG_JSON = REPO_ROOT / "docs" / "ieee_167_topology_catalog.json"


def _augment_coldstart(base: Genome, motif: str) -> Genome:
    d = copy.deepcopy(to_dict(base))
    d["name"] = f"{base.name}+{motif}"
    used_ids = (
        {c["id"].lower() for c in d["components"]}
        | {z["id"].lower() for z in d["detectors"]}
        | {p["id"].lower() for p in d["phases"]}
    )
    used_nodes = {n for c in d["components"] for n in c["nodes"]} | {"0", "pzp", "pzn", "out"}

    def nid(pref: str) -> str:
        k = 1
        while f"{pref}{k}".lower() in used_ids:
            k += 1
        used_ids.add(f"{pref}{k}".lower())
        return f"{pref}{k}"

    def nnode(stem: str) -> str:
        k = 1
        while f"{stem}{k}" in used_nodes:
            k += 1
        used_nodes.add(f"{stem}{k}")
        return f"{stem}{k}"

    def add(t: str, a: str, b: str, val=None, model=None) -> None:
        item = {"id": nid(t), "type": t, "nodes": [a, b]}
        if val is not None:
            item["value"] = val
        if model is not None:
            item["model"] = model
        d["components"].append(item)

    if motif == "cs_fbr_dsch":
        for a, b in (("pzp", "out"), ("pzn", "out"), ("0", "pzp"), ("0", "pzn")):
            add("D", a, b, model="DSCH")
    elif motif == "cs_bypass_1d":
        add("D", "pzp", "out", model="DSCH")
    elif motif == "cs_bypass_2d":
        add("D", "pzp", "out", model="DSCH")
        add("D", "pzn", "out", model="DSCH")
    elif motif == "cs_greinacher_1c":
        vc = nnode("vc")
        add("C", "pzp", vc, val=200e-9)
        add("D", "0", vc, model="DSCH")
        add("D", vc, "out", model="DSCH")
    elif motif == "cs_greinacher_2c":
        vc = nnode("vc")
        add("C", "pzp", vc, val=200e-9)
        add("C", "out", "0", val=10e-6)
        add("D", "0", vc, model="DSCH")
        add("D", vc, "out", model="DSCH")
    elif motif == "cs_delon_2c":
        add("C", "pzn", "out", val=200e-9)
        add("C", "pzn", "0", val=200e-9)
        add("D", "pzp", "out", model="DSCH")
        add("D", "0", "pzp", model="DSCH")
    elif motif == "cs_cw2_3c":
        v1, v2, v3 = nnode("cw"), nnode("cw"), nnode("cw")
        add("C", "pzp", v1, val=200e-9)
        add("C", v2, "0", val=200e-9)
        add("C", "pzp", v3, val=200e-9)
        for a, b in (("0", v1), (v1, v2), (v2, v3), (v3, "out")):
            add("D", a, b, model="DSCH")
    elif motif == "cs_cw2_4c":
        v1, v2, v3 = nnode("cw"), nnode("cw"), nnode("cw")
        add("C", "pzp", v1, val=200e-9)
        add("C", v2, "0", val=200e-9)
        add("C", v1, v3, val=200e-9)
        add("C", "out", v2, val=200e-9)
        for a, b in (("0", v1), (v1, v2), (v2, v3), (v3, "out")):
            add("D", a, b, model="DSCH")
    elif motif == "cs_cw2_rgnd":
        v1, v2, v3 = nnode("cw"), nnode("cw"), nnode("cw")
        add("C", "pzp", v1, val=200e-9)
        add("C", v2, "0", val=200e-9)
        add("C", "pzp", v3, val=200e-9)
        add("R", "pzn", "0", val=100e3)
        for a, b in (("0", v1), (v1, v2), (v2, v3), (v3, "out")):
            add("D", a, b, model="DSCH")
    elif motif == "cs_cstor_10u":
        add("C", "out", "0", val=10e-6)
    else:
        raise ValueError(motif)
    return parse_genome(d)


class HoldoutGuardColdStartTest(unittest.TestCase):
    ALL_MOTIFS = (
        "cs_bypass_1d",
        "cs_bypass_2d",
        "cs_fbr_dsch",
        "cs_greinacher_1c",
        "cs_greinacher_2c",
        "cs_delon_2c",
        "cs_cw2_3c",
        "cs_cw2_4c",
        "cs_cw2_rgnd",
        "cs_cstor_10u",
    )

    def test_zero_coldstart_leakage_across_all_five_holdout_targets_and_ten_motifs(self):
        all_g = {**T.library(), **L.all_published_circuits()}
        for target in ("sece", "human-sshi-120u", "human-fbr", "lit-saece", "lit-sshc-1cap"):
            guard = D.HoldoutGuard([all_g[target]])
            for motif in self.ALL_MOTIFS:
                with self.subTest(target=target, motif=motif):
                    aug = _augment_coldstart(all_g[target], motif)
                    self.assertTrue(
                        guard.is_neighbor(aug),
                        f"Holdout leakage: {target} + {motif} bypassed HoldoutGuard!",
                    )

    def test_zero_new_false_positives_on_non_heldout_library_families(self):
        all_g = {**T.library(), **L.all_published_circuits()}
        sece_guard = D.HoldoutGuard([all_g["sece"]])
        for name, g in all_g.items():
            if name == "sece":
                continue
            with self.subTest(circuit=name):
                self.assertFalse(sece_guard.is_neighbor(g), f"False positive on plain {name}")
                if len(g.components) <= 74:
                    self.assertFalse(
                        sece_guard.is_neighbor(_augment_coldstart(g, "cs_fbr_dsch")),
                        f"False positive on {name} + cs_fbr_dsch",
                    )
                    self.assertFalse(
                        sece_guard.is_neighbor(_augment_coldstart(g, "cs_greinacher_1c")),
                        f"False positive on {name} + cs_greinacher_1c",
                    )

    def test_strip_passive_coldstart_preserves_passive_circuits_and_rc_peak_detectors(self):
        cw2 = L.literature()["lit-cockcroft-cw2"]
        self.assertEqual(len(D.strip_passive_coldstart(cw2).components), len(cw2.components))

        msce = L.literature()["lit-msce-2shot"]
        self.assertEqual(len(D.strip_passive_coldstart(msce).components), len(msce.components))

        blocked = L.literature()["lit-p-sshi-blocked"]
        self.assertEqual(len(D.strip_passive_coldstart(blocked).components), len(blocked.components))

        # Active topology + 4-DSCH FBR + 1-edit mutation is still caught
        sece_plus = _augment_coldstart(T.library()["sece"], "cs_fbr_dsch")
        d = to_dict(sece_plus)
        d["components"].append({"id": "R99", "type": "R", "nodes": ["pzp", "pzn"], "value": 1e5})
        sece_fbr_mut = parse_genome(d)
        self.assertTrue(D.HoldoutGuard([T.library()["sece"]]).is_neighbor(sece_fbr_mut))

    def test_holdout_guard_blocks_evo_specialists_coldstart_grafts(self):
        from piezo_synth.evo_specialists import attach_coldstart_candidates

        sece = T.library()["sece"]
        sshi = T.library()["human-sshi-120u"]
        wide_cs = arena("yue2024_wide_cs")
        lowv_cs = arena("yue2024_lowv_cs")
        for target in (sece, sshi):
            guard = D.HoldoutGuard([target])
            for a in (wide_cs, lowv_cs):
                cands = attach_coldstart_candidates(target, a)
                for motif, g_cs in cands:
                    with self.subTest(target=target.name, arena=a.id, motif=motif):
                        self.assertTrue(guard.is_neighbor(g_cs))

    def test_core_data_build_holdout_protect_drops_coldstart_augmented_sece(self):
        sece = T.library()["sece"]
        sshi = T.library()["human-sshi-120u"]
        def _named(g, nm):
            d = to_dict(g)
            d["name"] = nm
            return d

        rows = [
            {"name": "leak-fbr", "ok": True, "g_net": 5.5, "genome": _named(_augment_coldstart(sece, "cs_fbr_dsch"), "leak-fbr")},
            {"name": "leak-gr1", "ok": True, "g_net": 5.6, "genome": _named(_augment_coldstart(sece, "cs_greinacher_1c"), "leak-gr1")},
            {"name": "leak-cw2", "ok": True, "g_net": 5.7, "genome": _named(_augment_coldstart(sece, "cs_cw2_3c"), "leak-cw2")},
            {"name": "safe-sshi-fbr", "ok": True, "g_net": 7.1, "genome": _named(_augment_coldstart(sshi, "cs_fbr_dsch"), "safe-sshi-fbr")},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            run = root / "cs-run"
            run.mkdir()
            (run / "progress.json").write_text(json.dumps({"bar": 7.19}), encoding="utf-8")
            (run / "synth.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
            out = root / "data"
            st = D.build([run], out, augment_n=1, seed=0, holdout_protect=True)
            names = {json.loads(ln)["name"] for ln in (out / "genomes.jsonl").read_text(encoding="utf-8").splitlines()}
            self.assertNotIn("leak-fbr", names)
            self.assertNotIn("leak-gr1", names)
            self.assertNotIn("leak-cw2", names)
            self.assertIn("safe-sshi-fbr", names)
            self.assertEqual(st["filtered"]["holdout_neighbor"], 3)


class BoundaryBinClampTest(unittest.TestCase):
    def test_quantize_in_class_clamps_exact_boundary_values_and_multi_cap_sums(self):
        # 120 uH (yue2024_sshi), 200 nF (yue2024_wide), 2.0 mH (yue2024_wide)
        l120 = T.quantize_in_class("L", [120e-6], 120e-6)
        self.assertLessEqual(T.bin_value("L", l120[0]), 120e-6 * (1 + 1e-9))

        c200 = T.quantize_in_class("C", [200e-9], 200e-9)
        self.assertLessEqual(T.bin_value("C", c200[0]), 200e-9 * (1 + 1e-9))

        l2m = T.quantize_in_class("L", [2.0e-3], 2.0e-3)
        self.assertLessEqual(T.bin_value("L", l2m[0]), 2.0e-3 * (1 + 1e-9))

        # Multi-cap sum right below budget: 195 nF + 1 nF = 196 nF <= 200 nF
        mc = T.quantize_in_class("C", [195e-9, 1e-9], 200e-9)
        self.assertLessEqual(sum(T.bin_value("C", k) for k in mc), 200e-9 * (1 + 1e-9))

    def test_grammar_and_prefix_trie_accept_all_in_class_boundary_genomes(self):
        all_g = {**T.library(), **L.all_published_circuits()}
        # Include synthetic 2.0 mH boundary genome and 120 uH + FBR + 200 nF Greinacher cold-start variants
        d2m = copy.deepcopy(to_dict(all_g["human-sshi-120u"]))
        d2m["name"] = "sshi-2m-boundary"
        for c in d2m["components"]:
            if c["type"] == "L":
                c["value"] = 2.0e-3
        all_g["sshi-2m-boundary"] = parse_genome(d2m)
        all_g["sshi-120u+fbr"] = _augment_coldstart(all_g["human-sshi-120u"], "cs_fbr_dsch")
        all_g["sshi-120u+gr1"] = _augment_coldstart(all_g["human-sshi-120u"], "cs_greinacher_1c")

        for aid in ("yue2024_sshi", "yue2024_wide", "yue2024_caps", "yue2024_wide_cs", "yue2024_lowv_cs"):
            lim = arena(aid).limits
            trie = PrefixTrieBan(limits=lim, collapse_values=True)
            for name, g in all_g.items():
                if validate_genome(g, lim):
                    continue
                try:
                    t1 = T.encode(g, limits=lim)
                    t2 = T.encode_v2(g, limits=lim)
                except T.TokenError:
                    continue
                with self.subTest(arena=aid, circuit=name):
                    self.assertEqual(t1, t2)
                    self.assertTrue(Grammar(limits=lim).accepts(t1), f"Grammar({aid}) rejected {name}")
                    g_dec = T.decode(t1, name=name)
                    self.assertEqual(validate_genome(g_dec, lim), [], f"Decoded {name} out-of-class in {aid}")
                    self.assertEqual(core_hash(g_dec), core_hash(g))
                    trie.add(t1)
                    # Verify PrefixTrieBan did not silently disable grammar walking
                    node, walk_gram = trie._walk(t1[:-1])
                    self.assertIsNotNone(node)
                    self.assertIsNotNone(walk_gram)

        # Out-of-class genome must NOT be silently clamped down when limits is passed
        g_ooc = all_g["sshi-2m-boundary"]
        lim_sshi = arena("yue2024_sshi").limits
        self.assertEqual(T.encode(g_ooc, limits=lim_sshi), T.encode(g_ooc))

        # augment(..., limits=lim) also produces 100% grammar-accepted in-class sequences
        lim_s = arena("yue2024_sshi").limits
        for seq in T.augment(all_g["human-sshi-120u"], 4, seed=7, limits=lim_s):
            self.assertTrue(Grammar(limits=lim_s).accepts(seq))
            self.assertEqual(validate_genome(T.decode(seq), lim_s), [])


@dataclass
class _StubSimRes:
    ok: bool
    meas: dict
    error: str
    folder: str


def _coldstart_aware_backend(a):
    """Deterministic fast fake backend handling both Phase-2 arena and Phase-1 coldstart netlists."""
    def backend(text: str, folder: str, timeout: float):
        lines = text.splitlines()
        hdr = lines[0]
        body = [ln for ln in lines if re.match(r"^[RCLDS]_", ln)]
        has_pass_d = any(ln.startswith("D_") and ("DSCH" in ln or "DSI" in ln) for ln in body)
        has_cap = any(ln.startswith("C_") for ln in body)
        if hdr.startswith("* evo coldstart arena"):
            started = has_pass_d and (a.voc_v >= 1.5 or has_cap)
            if started:
                m = {"t_uvlo": 0.045, "t_target": 0.080, "vout_max": 2.4, "vout_end": 2.2,
                     "uvlo_end": 1.0, "vmax_cs": 4.2, "vpeak_cs": 4.4}
            else:
                m = {"t_uvlo": None, "t_target": None, "vout_max": 0.95, "vout_end": 0.90,
                     "uvlo_end": 0.0, "vmax_cs": 2.1, "vpeak_cs": 2.2}
            return _StubSimRes(True, m, "", folder)
        vrect = float(re.search(r"\| vrect=(\S+)", hdr).group(1))
        n_sw = sum(ln.startswith("S_") for ln in body)
        g = 1.5 + 2.5 * min(n_sw, 2) + (0.4 if has_pass_d else 0.0)
        vopt = 2.6
        pout = p_fbr_star(a) * g * max(0.1, 1.0 - 0.06 * (vrect - vopt) ** 2)
        e_out = pout * 10.0 / a.freq_hz
        parts = {"e_out": e_out, "e_sw": 0.08 * e_out, "e_lesr": 0.04 * e_out,
                 "e_diode": 0.02 * e_out, "e_res": 0.01 * e_out, "e_cap_delta": 0.0}
        m = dict(parts, e_port=sum(parts.values()), pout=pout, nflip=20.0 if n_sw else 0.0,
                 vmax_abs=vrect + 0.3, vpeak_abs=vrect + 0.35)
        return _StubSimRes(True, m, "", folder)
    return backend


class CoreSynthPaper2Test(unittest.TestCase):
    def _write_cal(self, root: Path, arena_id: str = "yue2024_wide_cs") -> Path:
        cal = root / "cal.json"
        cal.write_text(json.dumps({"arena": arena_id, "passed": True, "fitted": {},
                                   "human_bar": {"bar": 7.19}}), encoding="utf-8")
        return cal

    def test_core_synth_coldstart_auto_repair_pareto_and_samples_jsonl(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cal = self._write_cal(root, "yue2024_wide_cs")
            # Build a small samples.jsonl: one DACT-only SSHI (needs repair) and one DSCH-repaired SSHI
            sshi = T.library()["human-sshi-120u"]
            sshi_cs = _augment_coldstart(sshi, "cs_fbr_dsch")
            samples_f = root / "samples.jsonl"
            samples_f.write_text(
                "\n".join([
                    json.dumps(" ".join(T.encode(sshi))),
                    json.dumps(None),
                    json.dumps(" ".join(T.encode(sshi_cs))),
                ]) + "\n",
                encoding="utf-8",
            )
            out = root / "pod15"
            a = arena("yue2024_wide_cs")
            rc = core_synth.main(
                [
                    "--arena", "yue2024_wide_cs",
                    "--out", str(out),
                    "--calibration", str(cal),
                    "--samples-jsonl", str(samples_f),
                    "--n", "10",
                    "--workers", "2",
                    "--parallel", "2",
                    "--coldstart",
                    "--auto-coldstart-repair",
                    "--fast-prescreen",
                    "--pareto-grid",
                ],
                backend=_coldstart_aware_backend(a),
            )
            self.assertEqual(rc, 0)
            rows = [json.loads(ln) for ln in (out / "synth.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(rows), 2)
            # First sample (DACT-only) must have been repaired by auto-coldstart-repair!
            repaired = [r for r in rows if r.get("coldstart_repair") is not None]
            self.assertEqual(len(repaired), 1, f"Expected 1 repaired sample, got {rows}")
            for r in rows:
                self.assertTrue(r["ok"])
                self.assertTrue(r["coldstart_passed"])
                self.assertTrue(r["audit_passed"])
                self.assertTrue(r["verified_ok"])
                self.assertGreater(r["pareto_a_cost"], 0.0)
                self.assertIn("pareto_grid", r)
                self.assertGreater(r["g_wide_v"], 0.0)
                self.assertGreater(r["g_peak"], 0.0)
                self.assertFalse(r["fast_prescreened"])

            prog = json.loads((out / "progress.json").read_text(encoding="utf-8"))
            self.assertEqual(prog["done"], 2)
            self.assertEqual(prog["coldstart_ok"], 2)
            self.assertEqual(prog["verified_ok"], 2)
            self.assertEqual(prog["repaired"], 1)
            self.assertGreater(prog["pareto_a_hv"], 0.0)
            self.assertGreater(prog["pareto_b_hv"], 0.0)

    def test_core_synth_fast_prescreen_drops_shorted_circuit_with_zero_ltspice_sims(self):
        # A shorted piezo (R=1 Ohm across pzp-pzn) must be rejected by fast_prescreen with n_sims=0
        dead = parse_genome({
            "name": "shorted-piezo",
            "components": [
                {"id": "R1", "type": "R", "nodes": ["pzp", "pzn"], "value": 1.0},
                {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DSCH"},
                {"id": "D2", "type": "D", "nodes": ["0", "pzn"], "model": "DSCH"},
            ],
        })
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cal = self._write_cal(root, "yue2024_wide_cs")
            samples_f = root / "dead.jsonl"
            samples_f.write_text(json.dumps({"genome": to_dict(dead)}) + "\n", encoding="utf-8")
            out = root / "pre"
            calls = []

            def counting_backend(text, folder, timeout):
                calls.append(folder)
                return _coldstart_aware_backend(arena("yue2024_wide_cs"))(text, folder, timeout)

            rc = core_synth.main(
                ["--arena", "yue2024_wide_cs", "--out", str(out), "--calibration", str(cal),
                 "--samples-jsonl", str(samples_f), "--n", "5", "--fast-prescreen", "--coldstart"],
                backend=counting_backend,
            )
            self.assertEqual(rc, 0)
            self.assertEqual(calls, [], "fast_prescreen should skip LTspice on shorted piezo")
            rows = [json.loads(ln) for ln in (out / "synth.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(rows), 1)
            self.assertTrue(rows[0]["fast_prescreened"])
            self.assertFalse(rows[0]["ok"])
            self.assertEqual(rows[0]["n_sims"], 0)

    def test_core_synth_cli_fake_coldstart_end_to_end(self):
        """End-to-end integration of `core_synth --fake --coldstart` against evo_run.fake_backend."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cal = self._write_cal(root, "yue2024_wide_cs")
            out = root / "fake_cs"
            rc = core_synth.main([
                "--fake",
                "--arena", "yue2024_wide_cs",
                "--out", str(out),
                "--calibration", str(cal),
                "--n", "3",
                "--workers", "2",
                "--parallel", "2",
                "--coldstart",
                "--auto-coldstart-repair",
                "--pareto-grid",
            ])
            self.assertEqual(rc, 0)
            rows = [json.loads(ln) for ln in (out / "synth.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(rows), 3)
            for r in rows:
                self.assertIn("coldstart_passed", r)
                self.assertIn("audit_passed", r)
                self.assertIn("verified_ok", r)
                self.assertIn("pareto_a_cost", r)
            prog = json.loads((out / "progress.json").read_text(encoding="utf-8"))
            self.assertEqual(prog["done"], 3)
            self.assertTrue(prog["coldstart"])
            self.assertGreaterEqual(prog["coldstart_ok"], 1)
            self.assertGreater(prog["pareto_a_hv"], 0.0)


class IEEE167CatalogDedupTest(unittest.TestCase):
    def test_catalog_21_strict_pairs_zero_family_genome_mismatches_and_exact_dedup_counts(self):
        data = json.loads(CATALOG_JSON.read_text(encoding="utf-8"))
        papers = data["papers"]
        self.assertEqual(len(papers), 167)
        by_id = {p["article_id"]: p for p in papers}

        # 1. Exact deduplication summary integrity
        self.assertIn("summary_dedup_strict", data)
        ded = data["summary_dedup_strict"]
        self.assertEqual(ded["total_unique_works"], 146)
        self.assertEqual(ded["dropped_conf_precursors"], 21)
        self.assertEqual(ded["dropped_by_layer"]["power_stage_topology"], 14)
        self.assertEqual(ded["dropped_by_layer"]["cmos_control_mppt_coldstart"], 7)
        self.assertEqual(len(ded["strict_conf_to_journal_pairs"]), 21)
        self.assertEqual(ded["by_contribution_layer"], {
            "cmos_control_mppt_coldstart": 77,
            "power_stage_topology": 57,
            "system_modeling_review": 12,
        })
        self.assertAlmostEqual(ded["contribution_layer_percentages"]["reusing_established_stage_pct"], 60.96, places=2)
        self.assertAlmostEqual(ded["contribution_layer_percentages"]["power_stage_topology_pct"], 39.04, places=2)
        self.assertEqual(sum(ded["by_power_stage_family"].values()), 146)

        # 2. Every paper has canonical_work_id & dedup_status; bidirectional pair links consistent
        canonical_ids = {p["canonical_work_id"] for p in papers}
        self.assertEqual(len(canonical_ids), 146)
        precursors = [p for p in papers if p["dedup_status"] == "conf_precursor"]
        canonicals = [p for p in papers if p["dedup_status"] == "canonical"]
        self.assertEqual(len(precursors), 21)
        self.assertEqual(len(canonicals), 146)
        for p in precursors:
            jid = p["superseded_by_journal_id"]
            self.assertEqual(p["canonical_work_id"], jid)
            self.assertIn(jid, by_id)
            self.assertEqual(by_id[jid]["dedup_status"], "canonical")
            self.assertEqual(by_id[jid]["supersedes_conf_id"], p["article_id"])
            self.assertEqual(by_id[jid]["primary_contribution_layer"], p["primary_contribution_layer"])
            self.assertEqual(by_id[jid]["power_stage_family"], p["power_stage_family"])

        # 3. 100% consistency between power_stage_family and summary.family_to_encoded_genomes
        fam_map = data["summary"]["family_to_encoded_genomes"]
        genome_to_fam = {g: fam for fam, gs in fam_map.items() for g in gs}
        for p in papers:
            self.assertEqual(
                genome_to_fam[p["library_genome_name"]],
                p["power_stage_family"],
                f"Family/genome mismatch on {p['article_id']}: {p['power_stage_family']} vs {p['library_genome_name']}",
            )

        # 4. Companion cross-layer pair flagged cleanly
        self.assertEqual(by_id["11201854"].get("companion_of"), "10962553")


if __name__ == "__main__":
    unittest.main()
