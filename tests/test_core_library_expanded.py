"""TDD test suite for the expanded IEEE-167 circuit library and 167-paper topology catalog."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from piezo_synth import core_library as L
from piezo_synth import core_tokens as T
from piezo_synth.core_canon import core_hash
from piezo_synth.core_data import HoldoutGuard
from piezo_synth.core_grammar import accepts
from piezo_synth.evo_arena import arena
from piezo_synth.evo_genome import (
    expand_phases,
    genome_hash,
    hardware,
    parse_genome,
    structure_problems,
    to_dict,
)
from piezo_synth.evo_netlist import build_arena_netlist

REPO_ROOT = Path(__file__).resolve().parents[1]
CATALOG_JSON = REPO_ROOT / "docs" / "ieee_167_topology_catalog.json"
CATALOG_MD = REPO_ROOT / "docs" / "ieee_167_topology_catalog.md"

ORIGINAL_8 = {
    "lit-sshc-1cap",
    "lit-dssh",
    "lit-saece",
    "lit-biased-sece",
    "lit-energy-investing",
    "lit-hybrid-sshi-heavy",
    "lit-hybrid-sshi-light",
    "lit-p-sshi-blocked",
}

REQUIRED_NEW_LIT = {
    "lit-osece",
    "lit-msce-2shot",
    "lit-s3bi-3step",
    "lit-greinacher-doubler",
    "lit-cockcroft-cw2",
    "lit-karthaus-multiplier",
    "lit-nvc-active-fbr",
    "lit-split-s-sshi",
    "lit-bipolar-recless-sshi",
    "lit-piling-up-recless",
    "lit-sbfr-self-bias",
    "lit-sice-complete",
    "lit-iece-indirect",
    "lit-twomode-doubler-sshi",
    "lit-dualphase-sc",
    "lit-resonant-doubler-sshi",
}

REQUIRED_EXT = {
    "ext-fcr-7phase",
    "ext-multistep-bf-5step",
    "ext-nstep-sshi-5step",
    "ext-flying-sc-4cap",
    "ext-sense-and-track",
    "ext-sense-and-set",
    "ext-zcs-p-sshi",
    "ext-zcs-sece",
    "ext-zcs-energy-investing",
    "ext-sshc-4cap",
    "ext-sshc-8cap",
}

FORMER_NOT_WRITTEN_IDS = {"7870416", "8494272", "10067389", "11409317", "10904749", "8662341"}

VALID_CONTRIBUTION_LAYERS = {
    "power_stage_topology",
    "cmos_control_mppt_coldstart",
    "system_modeling_review",
}

VALID_FAMILIES = {
    "P-SSHI",
    "S-SSHI",
    "SECE",
    "OSECE",
    "Biased-SECE",
    "SAECE",
    "MSCE/PSCE",
    "DSSH",
    "S3BI/Split-Phase",
    "Multi-step-SSHI",
    "BMRR",
    "SSHC/FCR",
    "Hybrid-SSHI-SC",
    "Energy-Investing",
    "Sense-and-Set/Track",
    "Rectifier-less-SSHI",
    "Voltage-Doubler/Multiplier",
    "Active-FBR/NVC",
    "Passive-FBR/Impedance-Match",
}


class ExpandedLiteratureTest(unittest.TestCase):
    def test_public_entrypoints_and_counts(self):
        self.assertTrue(hasattr(L, "literature"))
        self.assertTrue(hasattr(L, "extended_literature"))
        self.assertTrue(hasattr(L, "all_published_circuits"))
        self.assertTrue(hasattr(L, "NOT_WRITTEN"))
        self.assertTrue(hasattr(L, "FORMERLY_NOT_WRITTEN"))

        lit = L.literature()
        ext = L.extended_literature()
        all_c = L.all_published_circuits()

        self.assertTrue(ORIGINAL_8 <= set(lit.keys()), ORIGINAL_8 - set(lit.keys()))
        self.assertTrue(REQUIRED_NEW_LIT <= set(lit.keys()), REQUIRED_NEW_LIT - set(lit.keys()))
        self.assertGreaterEqual(len(lit), 24)

        self.assertTrue(REQUIRED_EXT <= set(ext.keys()), REQUIRED_EXT - set(ext.keys()))
        self.assertGreaterEqual(len(ext), 11)

        self.assertFalse(set(lit.keys()) & set(ext.keys()))
        self.assertEqual(set(all_c.keys()), set(lit.keys()) | set(ext.keys()))
        self.assertGreaterEqual(len(all_c), 35)

    def test_literature_is_100_percent_core_417_token_compatible_and_netlist_valid(self):
        wide = arena("yue2024_wide")
        sece_guard = HoldoutGuard([T.library()["sece"]])
        lit = L.literature()
        for name, g in lit.items():
            with self.subTest(circuit=name):
                self.assertTrue(name.startswith("lit-"), name)
                self.assertEqual(g.name, name)
                self.assertRegex(g.notes, r"\b\d{7,8}\b", name)

                g_rt = parse_genome(to_dict(g))
                self.assertEqual(structure_problems(g_rt), [])

                toks = T.encode(g)
                self.assertTrue(accepts(toks), f"grammar rejected {name}")
                g_dec = T.decode(toks, name=name)
                self.assertEqual(core_hash(g_dec), core_hash(g))

                # Must not collide with sece 1-edit holdout protection
                self.assertFalse(sece_guard.is_neighbor(g), f"{name} is within 1 edit of heldout sece")

                # Inductorless circuits must not carry 'sshi' in their name (CAPS class invariant)
                if hardware(g)["n_ind"] == 0:
                    self.assertNotIn("sshi", name.lower())

                net = build_arena_netlist(g, wide, 2.5)
                self.assertIn(".tran ", net)
                self.assertTrue(net.strip().endswith(".end"))

    def test_extended_literature_uses_v2_dsl_and_builds_valid_netlists(self):
        wide = arena("yue2024_wide")
        ext = L.extended_literature()
        has_repeat = False
        has_zcs = False
        has_det_until = False
        has_many_phases = False

        for name, g in ext.items():
            with self.subTest(circuit=name):
                self.assertTrue(name.startswith("ext-"), name)
                self.assertEqual(g.name, name)
                self.assertRegex(g.notes, r"\b\d{7,8}\b", name)

                g_rt = parse_genome(to_dict(g))
                self.assertEqual(structure_problems(g_rt), [])

                # Every extended_literature entry requires v2 DSL beyond the 417-token core vocab
                with self.assertRaises(T.TokenError):
                    T.encode(g)

                if any(ph.repeat > 1 for ph in g.phases):
                    has_repeat = True
                if any(ph.until and ph.until.startswith("zcs:") for ph in g.phases):
                    has_zcs = True
                if any(ph.until and ph.until.startswith("det:") for ph in g.phases):
                    has_det_until = True
                if len(g.phases) > T.CORE_MAX_PHASES:
                    has_many_phases = True

                exp = expand_phases(g)
                self.assertTrue(all(ph.repeat == 1 for ph in exp.phases))
                net = build_arena_netlist(g, wide, 2.5)
                self.assertIn(".tran ", net)
                self.assertTrue(net.strip().endswith(".end"))

        self.assertTrue(has_repeat, "extended_literature must exercise repeat > 1")
        self.assertTrue(has_zcs, "extended_literature must exercise until='zcs:<Lid>'")
        self.assertTrue(has_det_until, "extended_literature must exercise until='det:<Zid>'")
        self.assertTrue(has_many_phases, "extended_literature must exercise > 8 phases")

    def test_formerly_not_written_are_all_encoded(self):
        ext = L.extended_literature()
        fnw = L.FORMERLY_NOT_WRITTEN
        self.assertEqual(len(fnw), 6)
        joined_keys = " ".join(fnw.keys())
        for aid in FORMER_NOT_WRITTEN_IDS:
            self.assertIn(aid, joined_keys)
        for k, target_name in fnw.items():
            self.assertIn(target_name, ext, f"{k} -> {target_name} missing from extended_literature()")

    def test_100_percent_unique_core_hash_across_all_published_and_human_library(self):
        all_pub = L.all_published_circuits()
        human_lib = T.library()

        pub_hashes = {}
        for name, g in all_pub.items():
            h = core_hash(g)
            self.assertNotIn(h, pub_hashes, f"core_hash collision between {name} and {pub_hashes.get(h)}")
            pub_hashes[h] = name

        human_hashes = {core_hash(g): name for name, g in human_lib.items()}
        overlap = set(pub_hashes.keys()) & set(human_hashes.keys())
        self.assertEqual(
            overlap,
            set(),
            f"core_hash collision with core_tokens.library(): "
            f"{[(pub_hashes[h], human_hashes[h]) for h in overlap]}",
        )


class IEEE167CatalogTest(unittest.TestCase):
    def test_catalog_json_covers_all_167_papers_with_valid_schema(self):
        self.assertTrue(CATALOG_JSON.exists(), f"Missing {CATALOG_JSON}")
        payload = json.loads(CATALOG_JSON.read_text(encoding="utf-8"))
        self.assertIn("papers", payload)
        self.assertIn("summary", payload)

        papers = payload["papers"]
        self.assertEqual(len(papers), 167)
        aids = [str(p["article_id"]) for p in papers]
        self.assertEqual(len(set(aids)), 167)

        valid_genomes = set(L.all_published_circuits().keys()) | set(T.library().keys())

        for p in papers:
            aid = p["article_id"]
            with self.subTest(article_id=aid):
                self.assertTrue(str(aid).isdigit())
                self.assertIsInstance(p["year"], int)
                self.assertTrue(2000 <= p["year"] <= 2027)
                self.assertTrue(isinstance(p["venue"], str) and len(p["venue"].strip()) > 0)
                self.assertTrue(isinstance(p["title"], str) and len(p["title"].strip()) > 0)
                self.assertIsInstance(p["citations"], int)
                self.assertGreaterEqual(p["citations"], 0)
                self.assertIn(p["power_stage_family"], VALID_FAMILIES)
                self.assertIn(p["primary_contribution_layer"], VALID_CONTRIBUTION_LAYERS)
                self.assertIn(p["library_genome_name"], valid_genomes)

        # Verify summary totals match paper records
        summary = payload["summary"]
        self.assertEqual(summary["total_papers"], 167)
        self.assertEqual(sum(summary["by_contribution_layer"].values()), 167)
        self.assertEqual(sum(summary["by_power_stage_family"].values()), 167)

    def test_catalog_markdown_exists_and_documents_breakdown(self):
        self.assertTrue(CATALOG_MD.exists(), f"Missing {CATALOG_MD}")
        md = CATALOG_MD.read_text(encoding="utf-8")
        self.assertIn("167", md)
        for fam in ("P-SSHI", "S-SSHI", "SECE", "SSHC/FCR", "DSSH", "OSECE", "Biased-SECE"):
            self.assertIn(fam, md)
        for layer in VALID_CONTRIBUTION_LAYERS:
            self.assertIn(layer, md)


if __name__ == "__main__":
    unittest.main()
