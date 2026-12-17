"""Zero-duplicate guarantees across all 3 layers:
Layer 1: Canonical bloat-stripping graph reduction & motif fingerprints (core_canon.py)
Layer 2: Tabu motif prompting & active in-turn novelty retry (evo_prompts.py, evo_engine.py)
Layer 3: Exact prefix-trie token banning & unique-structure batch sampling (core_grammar.py, core_model.py)
"""
import copy
import csv
import json
import random
import tempfile
import unittest
from pathlib import Path

from piezo_synth import core_canon, core_grammar, core_model, core_tokens as T
from piezo_synth import evo_arena, evo_humans, evo_prompts
from piezo_synth.circuit import Component
from piezo_synth.core_library import p_sshi_blocked
from piezo_synth.evo_engine import Engine, EvoConfig
from piezo_synth.evo_genome import Detector, Genome, Phase, parse_genome, structure_problems, to_dict
from piezo_synth.llm import LLMReply
from piezo_synth.records import RunRecorder
from piezo_synth.sim import Simulator
from piezo_synth.spec import LIMITS
from tests.fakes import FakeBackend
from tests.test_evo_eval import meas

A = evo_arena.arena("yue2024_sshi")
PFBR = evo_arena.p_fbr_star(A)


def _children_reply(kids):
    return "```json\n" + json.dumps({"children": kids}) + "\n```"


def _simple_sim(g_val=4.2):
    def fn(text):
        import re
        v = float(re.search(r"vrect=(\S+)", text.splitlines()[0]).group(1))
        return meas(PFBR * g_val * (1 - 0.02 * (v - 2.0) ** 2), vmax=v + 0.5)

    return Simulator(FakeBackend(fn), Path(tempfile.mkdtemp()), workers=4)


class Layer1CanonicalReductionTest(unittest.TestCase):
    def test_sshi_bloat_variants_share_identical_reduced_hash_and_motif(self):
        base = T.library()["human-sshi-120u"]
        base_snapshot = copy.deepcopy(to_dict(base))

        # 1. + 10 MOhm dummy shunt resistor across out-0
        d_shunt = to_dict(base)
        d_shunt["name"] = "sshi-dummy-10meg-out"
        d_shunt["components"].append({"id": "Rbleed", "type": "R", "nodes": ["out", "0"], "value": 10e6})
        g_shunt = parse_genome(d_shunt)

        # 2. k x 100 MOhm parallel bleed resistors across pzp-pzn (the exact legacy tag=7 bloat trick)
        d_par_bleed = to_dict(base)
        d_par_bleed["name"] = "sshi-7x100meg-bleed"
        d_par_bleed["components"] += [
            {"id": f"Rb{i}", "type": "R", "nodes": ["pzp", "pzn"], "value": 1e8} for i in range(7)
        ]
        g_par_bleed = parse_genome(d_par_bleed)

        # 3. L1 split into two 60 uH series inductors sharing degree-2 internal node m_ind,
        #    with F1 referencing L1a and F2 referencing L1b
        d_ser_l = to_dict(base)
        d_ser_l["name"] = "sshi-split-series-l"
        d_ser_l["components"] = [c for c in d_ser_l["components"] if c["id"] != "L1"] + [
            {"id": "L1a", "type": "L", "nodes": ["pzp", "m_ind"], "value": 60e-6},
            {"id": "L1b", "type": "L", "nodes": ["m_ind", "x"], "value": 60e-6},
        ]
        d_ser_l["phases"][0]["lc"] = ["L1a", "Cp"]
        d_ser_l["phases"][1]["lc"] = ["L1b", "Cp"]
        g_ser_l = parse_genome(d_ser_l)

        # 4. L1 split into two 240 uH parallel inductors + parallel duplicate DACT diode
        d_par_ld = to_dict(base)
        d_par_ld["name"] = "sshi-parallel-l-and-d"
        d_par_ld["components"] = [c for c in d_par_ld["components"] if c["id"] != "L1"] + [
            {"id": "La", "type": "L", "nodes": ["pzp", "x"], "value": 240e-6},
            {"id": "Lb", "type": "L", "nodes": ["x", "pzp"], "value": 240e-6},
            {"id": "D1dup", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
        ]
        d_par_ld["phases"][0]["lc"] = ["La", "Cp"]
        d_par_ld["phases"][1]["lc"] = ["Lb", "Cp"]
        g_par_ld = parse_genome(d_par_ld)

        # 5. Renamed internal nodes (x -> alpha, y -> beta) and reordered components
        d_ren = to_dict(base)
        d_ren["name"] = "completely-different-title"
        for c in d_ren["components"]:
            c["nodes"] = [{"x": "alpha", "y": "beta"}.get(n, n) for n in c["nodes"]]
        d_ren["components"].reverse()
        g_ren = parse_genome(d_ren)

        # 6. Self-looped passive/diode components (na == nb) on raw Genome
        g_selfloop = copy.deepcopy(base)
        g_selfloop.name = "sshi-self-loops"
        g_selfloop.components.append(Component(id="Rloop", type="R", nodes=("out", "out"), value=1e3))
        g_selfloop.components.append(Component(id="Dloop", type="D", nodes=("pzp", "pzp"), model="DSCH"))

        h0 = core_canon.reduced_core_hash(base)
        m0 = core_canon.motif_signature(base)
        self.assertEqual(to_dict(base), base_snapshot, "canonical_reduce must never mutate input Genome")
        self.assertIn("4D(DACT)", m0)
        self.assertIn("1L", m0)
        self.assertIn("2S", m0)
        self.assertIn(f"#{h0}", m0)
        self.assertNotIn(base.name, m0)

        for variant in (g_shunt, g_par_bleed, g_ser_l, g_par_ld, g_ren, g_selfloop):
            red = core_canon.canonical_reduce(variant)
            self.assertEqual(structure_problems(red), [], variant.name)
            self.assertEqual(core_canon.reduced_core_hash(variant), h0, variant.name)
            self.assertEqual(core_canon.motif_signature(variant), m0, variant.name)

    def test_reduction_preserves_structural_validity_and_detector_nodes_and_zcs(self):
        # 1. Degree-2 internal node sensed by a detector MUST NOT be merged away
        base = to_dict(T.library()["human-sshi-120u"])
        base["components"] += [
            {"id": "R1", "type": "R", "nodes": ["pzp", "sense"], "value": 1e5},
            {"id": "R2", "type": "R", "nodes": ["sense", "pzn"], "value": 1e5},
        ]
        base["detectors"][0]["minus"] = "sense"
        g_det_mid = parse_genome(base)
        red_mid = core_canon.canonical_reduce(g_det_mid)
        self.assertEqual(structure_problems(red_mid), [])
        self.assertIn("sense", {n for c in red_mid.components for n in c.nodes})

        # 2. High-value resistor (>= 5 MOhm) that is the SOLE bridge connecting out to piezo MUST stay
        g_sole_bridge = parse_genome({
            "name": "sole-high-r-bridge",
            "components": [
                {"id": "R1", "type": "R", "nodes": ["pzp", "out"], "value": 10e6},
                {"id": "R2", "type": "R", "nodes": ["pzn", "0"], "value": 1e3},
            ],
        })
        red_bridge = core_canon.canonical_reduce(g_sole_bridge)
        self.assertEqual(structure_problems(red_bridge), [])
        self.assertEqual(len(red_bridge.components), 2)

        # 3. Series inductors with zcs:<id> remap cleanly and clamp value to LIMITS["L"]
        d_zcs = to_dict(T.library()["human-sshi-120u"])
        d_zcs["components"] = [c for c in d_zcs["components"] if c["id"] != "L1"] + [
            {"id": "La", "type": "L", "nodes": ["pzp", "midl"], "value": 7e-3},
            {"id": "Lb", "type": "L", "nodes": ["midl", "x"], "value": 7e-3},
        ]
        d_zcs["phases"][0]["lc"] = ["La", "Cp"]
        d_zcs["phases"][0]["until"] = "zcs:Lb"
        d_zcs["phases"][1]["lc"] = ["Lb", "Cp"]
        d_zcs["phases"][1]["until"] = "zcs:Lb"
        g_zcs = parse_genome(d_zcs)
        red_zcs = core_canon.canonical_reduce(g_zcs)
        self.assertEqual(structure_problems(red_zcs), [])
        inds = [c for c in red_zcs.components if c.type == "L"]
        self.assertEqual(len(inds), 1)
        self.assertLessEqual(inds[0].value, LIMITS["L"][1])
        self.assertEqual(red_zcs.phases[0].until, f"zcs:{inds[0].id}")

    def test_genuinely_different_topologies_have_distinct_reduced_hashes_and_motifs(self):
        lib = T.library()
        distinct = [
            lib["human-sshi-120u"],
            lib["sece"],
            lib["s-sshi"],
            lib["human-fbr"],
            lib["doubler"],
            p_sshi_blocked(),
        ]
        r_hashes = [core_canon.reduced_core_hash(g) for g in distinct]
        motifs = [core_canon.motif_signature(g) for g in distinct]
        self.assertEqual(len(set(r_hashes)), len(distinct))
        self.assertEqual(len(set(motifs)), len(distinct))

    def test_three_resistor_comparator_divider_preserved_while_dummy_bleeds_stripped(self):
        base = to_dict(T.library()["human-sshi-120u"])
        base["name"] = "sshi-3r-vref-divider"
        base["components"] += [
            {"id": "Rdiv1", "type": "R", "nodes": ["out", "vref"], "value": 10e6},
            {"id": "Rdiv2", "type": "R", "nodes": ["pzp", "vref"], "value": 10e6},
            {"id": "Rdiv3", "type": "R", "nodes": ["0", "vref"], "value": 10e6},
        ]
        base["detectors"][0]["minus"] = "vref"
        g_div = parse_genome(base)

        red_div = core_canon.canonical_reduce(g_div)
        self.assertEqual(structure_problems(red_div), [])
        r_nodes = [tuple(sorted(c.nodes)) for c in red_div.components if c.type == "R"]
        self.assertEqual(len(r_nodes), 3, "All 3 comparator divider resistors touching vref must be preserved")
        self.assertEqual(
            set(r_nodes),
            {tuple(sorted(("out", "vref"))), tuple(sorted(("pzp", "vref"))), tuple(sorted(("0", "vref")))},
        )

        # Adding 10 MOhm dummy bleed resistors across ("pzp", "pzn") and ("out", "0") must STILL strip them
        with_bleeds = copy.deepcopy(base)
        with_bleeds["name"] = "sshi-3r-vref-plus-dummy-bleeds"
        with_bleeds["components"] += [
            {"id": "Rbleed1", "type": "R", "nodes": ["pzp", "pzn"], "value": 10e6},
            {"id": "Rbleed2", "type": "R", "nodes": ["out", "0"], "value": 10e6},
        ]
        g_bleeds = parse_genome(with_bleeds)
        red_bleeds = core_canon.canonical_reduce(g_bleeds)
        self.assertEqual(structure_problems(red_bleeds), [])
        self.assertEqual(len([c for c in red_bleeds.components if c.type == "R"]), 3)
        self.assertEqual(core_canon.reduced_core_hash(g_bleeds), core_canon.reduced_core_hash(g_div))

    def test_core_hash_max_leaves_wl_fallback_is_100_percent_permutation_invariant(self):
        # 9 identical parallel R-C branches between pzp and out => 9 automorphic internal nodes (9! = 362,880 > 20,000)
        base_comps = [{"id": "R0", "type": "R", "nodes": ["pzn", "0"], "value": 1e3}]
        for i in range(1, 10):
            m = f"m{i}"
            base_comps.append({"id": f"Ra{i}", "type": "R", "nodes": ["pzp", m], "value": 1e3})
            base_comps.append({"id": f"Cb{i}", "type": "C", "nodes": [m, "out"], "value": 10e-9})
        g0 = parse_genome({"name": "sym-9branch-0", "components": base_comps})
        h0 = core_canon.core_hash(g0)
        self.assertTrue(h0.startswith("wl-"), f"Expected 9-branch symmetric graph to trigger wl- fallback, got {h0}")
        self.assertEqual(len(h0), 15)  # "wl-" + 12 hex digits

        rng = random.Random(2026)
        hashes = set()
        for k in range(10):
            node_perm = [f"xnode_{j}" for j in range(1, 10)]
            rng.shuffle(node_perm)
            nmap = {f"m{i}": node_perm[i - 1] for i in range(1, 10)}
            comps_k = copy.deepcopy(base_comps)
            rng.shuffle(comps_k)
            for idx, c in enumerate(comps_k, 1):
                c["id"] = f"{c['type']}{idx}"
                c["nodes"] = [nmap.get(n, n) for n in c["nodes"]]
            gk = parse_genome({"name": f"sym-9branch-perm-{k}", "components": comps_k})
            hk = core_canon.core_hash(gk)
            self.assertTrue(hk.startswith("wl-"))
            hashes.add(hk)
        self.assertEqual(hashes, {h0}, f"10 random permutations produced multiple wl- hashes: {hashes}")


class Layer2TabuAndNoveltyRetryTest(unittest.TestCase):
    def test_operator_and_novelty_retry_prompts_include_tabu_motifs(self):
        human_g = evo_humans.sshi(A, 120e-6)
        human = {"g_paper": 7.40, "bar": 6.9, "best": "sshi", "genome": to_dict(human_g)}
        motif_h = core_canon.motif_signature(human_g)
        hist = [{"name": "try1", "op": "mutate", "motif": motif_h, "g_net": 5.1, "note": "screened"}]
        msgs = evo_prompts.operator_messages("mutate", A, [], "explore staged flips", 2, hist, human,
                                             tabu_motifs=[motif_h])
        user_txt = msgs[-1]["content"]
        self.assertIn("TABU STRUCTURAL MOTIFS", user_txt)
        self.assertIn(motif_h, user_txt)
        retry_msgs = evo_prompts.novelty_retry_messages(
            msgs,
            bad_reply='{"children": []}',
            collisions=[f"'bloated-sshi' -> {motif_h}"],
            tabu_motifs=[motif_h],
            n_needed=2,
        )
        self.assertEqual(len(retry_msgs), 4)
        self.assertEqual(retry_msgs[2]["role"], "assistant")
        self.assertEqual(retry_msgs[3]["role"], "user")
        self.assertIn(motif_h, retry_msgs[3]["content"])
        self.assertIn("bloated-sshi", retry_msgs[3]["content"])
        self.assertIn("Return exactly 2 children", retry_msgs[3]["content"])

    def test_engine_catches_bloated_duplicates_and_triggers_in_turn_novelty_retry(self):
        human_g = evo_humans.sshi(A, 120e-6)
        human_motif = core_canon.motif_signature(human_g)
        human = {"g_paper": 7.40, "bar": 5.0, "best": "sshi", "genome": to_dict(human_g)}

        # 4 bloated copies of human-sshi (including the k x 100 MOhm parallel-bleed tag trick!)
        b1 = to_dict(human_g)
        b1["name"] = "sshi-tag-bleed-3x100M"
        b1["components"] += [{"id": f"R{9 + i}", "type": "R", "nodes": ["pzp", "pzn"], "value": 1e8} for i in range(3)]

        b2 = to_dict(human_g)
        b2["name"] = "sshi-out-shunt-10M"
        b2["components"].append({"id": "Rsh", "type": "R", "nodes": ["out", "0"], "value": 10e6})

        b3 = to_dict(human_g)
        b3["name"] = "sshi-series-split-L"
        b3["components"] = [c for c in b3["components"] if c["id"] != "L1"] + [
            {"id": "L1a", "type": "L", "nodes": ["pzp", "m1"], "value": 60e-6},
            {"id": "L1b", "type": "L", "nodes": ["m1", "x"], "value": 60e-6},
        ]
        b3["phases"][0]["lc"] = ["L1a", "Cp"]
        b3["phases"][1]["lc"] = ["L1b", "Cp"]

        b4 = to_dict(human_g)
        b4["name"] = "sshi-renamed-nodes"
        for c in b4["components"]:
            c["nodes"] = [{"x": "nx", "y": "ny"}.get(n, n) for n in c["nodes"]]

        # Retry call returns 2 genuinely novel circuits: sece and p-sshi-blocked
        novel1 = to_dict(T.library()["sece"])
        novel1["name"] = "novel-sece"
        novel2 = to_dict(p_sshi_blocked())
        novel2["name"] = "novel-psshi-blocked"

        class ScriptedRetryLLM:
            def __init__(self):
                self.op_calls = []

            def ask(self, messages, think, max_tokens=None, temperature=None, timeout=None):
                sysm = messages[0]["content"]
                if "head of a circuit-research lab" in sysm:
                    d = [{"hypothesis": "H", "mechanism": "m", "try": "t", "falsify": "f"}]
                    return LLMReply(answer=json.dumps({"directions": d, "notebook": []}), finish="stop")
                if "the lab's analyst" in sysm:
                    return LLMReply(answer=json.dumps({"diagnoses": [], "lessons": []}), finish="stop")
                self.op_calls.append(messages)
                if len(self.op_calls) == 1:
                    return LLMReply(answer=_children_reply([b1, b2, b3, b4]), finish="stop")
                return LLMReply(answer=_children_reply([novel1, novel2]), finish="stop")

        out = Path(tempfile.mkdtemp())
        llm = ScriptedRetryLLM()
        cfg = EvoConfig(n_islands=1, children_per_call=2, g_lab=2, size_budget=4,
                        llm_concurrency=1, mc_samples=2, seed=0, max_generations=1)
        self.assertTrue(cfg.ban_reduced_duplicates)
        self.assertEqual(cfg.max_novelty_retries, 2)

        eng = Engine(cfg, A, llm, _simple_sim(4.2), RunRecorder(out, quiet=True), human)
        res = eng.run()

        self.assertEqual(res["generations"], 1)
        self.assertEqual(len(llm.op_calls), 2, "Engine must trigger in-turn novelty retry in generation 0")
        # Initial prompt already carried human_motif in TABU STRUCTURAL MOTIFS
        self.assertIn(human_motif, llm.op_calls[0][-1]["content"])
        # Retry prompt explicitly cites the colliding motif signature
        self.assertIn(human_motif, llm.op_calls[1][-1]["content"])
        # All 4 bloated copies rejected; both novel retry children evaluated
        self.assertEqual(eng.stats["duplicates"], 4)
        self.assertEqual(eng.stats["evaluated"], 2)
        self.assertGreaterEqual(len(eng.archive), 1)

        with (out / "llm_calls.csv").open(encoding="utf-8") as f:
            roles = [r["role"] for r in csv.DictReader(f)]
        self.assertTrue(any(r.endswith("_retry") for r in roles), roles)

    def test_engine_deduplicates_within_same_reply_batch(self):
        human_g = evo_humans.sshi(A, 120e-6)
        human = {"g_paper": 7.40, "bar": 5.0, "best": "sshi", "genome": to_dict(human_g)}

        s1 = to_dict(T.library()["sece"])
        s1["name"] = "sece-clean"
        s2 = to_dict(T.library()["sece"])
        s2["name"] = "sece-with-20M-bleed"
        s2["components"].append({"id": "Rb", "type": "R", "nodes": ["out", "0"], "value": 20e6})
        fbr = to_dict(T.library()["human-fbr"])
        fbr["name"] = "clean-fbr"

        class BatchDupLLM:
            def __init__(self):
                self.n = 0

            def ask(self, messages, think, max_tokens=None, temperature=None, timeout=None):
                sysm = messages[0]["content"]
                if "head of a circuit-research lab" in sysm:
                    d = [{"hypothesis": "H", "mechanism": "m", "try": "t", "falsify": "f"}]
                    return LLMReply(answer=json.dumps({"directions": d, "notebook": []}), finish="stop")
                if "the lab's analyst" in sysm:
                    return LLMReply(answer=json.dumps({"diagnoses": [], "lessons": []}), finish="stop")
                self.n += 1
                if self.n == 1:
                    return LLMReply(answer=_children_reply([s1, s2]), finish="stop")
                return LLMReply(answer=_children_reply([fbr]), finish="stop")

        out = Path(tempfile.mkdtemp())
        cfg = EvoConfig(n_islands=1, children_per_call=2, g_lab=2, size_budget=4,
                        llm_concurrency=1, mc_samples=2, seed=0, max_generations=1)
        eng = Engine(cfg, A, BatchDupLLM(), _simple_sim(3.8), RunRecorder(out, quiet=True), human)
        eng.run()
        self.assertEqual(eng.stats["duplicates"], 1)
        self.assertEqual(eng.stats["evaluated"], 2)

    def test_unsized_positive_overflow_child_is_not_permanently_banned_and_can_be_sized_next_gen(self):
        import re
        from piezo_synth.core_library import literature
        from piezo_synth.evo_genome import genome_hash

        human_g = evo_humans.sshi(A, 120e-6)
        human = {"g_paper": 7.40, "bar": 5.0, "best": "sshi", "genome": to_dict(human_g)}

        # 3 genuinely distinct topologies for generation 0
        c1 = to_dict(T.library()["sece"])
        c1["name"] = "cand-top1-sece"
        c2 = to_dict(p_sshi_blocked())
        c2["name"] = "cand-top2-blocked"
        c3_gen0 = to_dict(literature()["lit-dssh"])
        c3_gen0["name"] = "cand-top3-dssh-gen0"
        c3_gen1 = to_dict(literature()["lit-dssh"])
        c3_gen1["name"] = "cand-top3-dssh-gen1"
        # Different initial L1 value in gen 1, same exact topology & reduced_core_hash
        for comp in c3_gen1["components"]:
            if comp["id"] == "L1":
                comp["value"] = 220e-6

        g3 = parse_genome(c3_gen0)
        h3 = genome_hash(g3)
        rh3 = core_canon.reduced_core_hash(g3)
        self.assertEqual(genome_hash(parse_genome(c3_gen1)), h3)
        self.assertEqual(core_canon.reduced_core_hash(parse_genome(c3_gen1)), rh3)

        def sim_fn(text):
            v = float(re.search(r"vrect=(\S+)", text.splitlines()[0]).group(1))
            # Distinguish the 3 topologies by component count / specific element names
            if "C_C2 " in text:  # lit-dssh has C1 and C2
                m = re.search(r"^L_L1 \S+ \S+ (\S+)", text, re.M)
                l_val = float(m.group(1)) if m else 100e-6
                g_val = 5.4 if l_val > 180e-6 else 0.2
            elif "D_Db1 " in text:  # p_sshi_blocked
                g_val = 6.1
            else:  # sece
                g_val = 6.5
            return meas(PFBR * g_val * (1 - 0.02 * (v - 2.0) ** 2), vmax=v + 0.5)

        class TwoGenOverflowLLM:
            def __init__(self):
                self.gen_calls = 0

            def ask(self, messages, think, max_tokens=None, temperature=None, timeout=None):
                sysm = messages[0]["content"]
                if "head of a circuit-research lab" in sysm:
                    d = [{"hypothesis": "H", "mechanism": "m", "try": "t", "falsify": "f"}]
                    return LLMReply(answer=json.dumps({"directions": d, "notebook": []}), finish="stop")
                if "the lab's analyst" in sysm:
                    return LLMReply(answer=json.dumps({"diagnoses": [], "lessons": []}), finish="stop")
                self.gen_calls += 1
                if self.gen_calls == 1:
                    return LLMReply(answer=_children_reply([c1, c2, c3_gen0]), finish="stop")
                return LLMReply(answer=_children_reply([c3_gen1]), finish="stop")

        out1 = Path(tempfile.mkdtemp())
        llm = TwoGenOverflowLLM()
        cfg1 = EvoConfig(
            n_islands=1, children_per_call=3, size_per_island=1, g_lab=5,
            size_budget=4, llm_concurrency=1, mc_samples=2, seed=0, max_generations=1,
            max_novelty_retries=0,
        )
        sim = Simulator(FakeBackend(sim_fn), Path(tempfile.mkdtemp()), workers=4)
        eng = Engine(cfg1, A, llm, sim, RunRecorder(out1, quiet=True), human)
        eng.run()

        # After gen 0: only top-1 (c1, G=6.5) was sized -> c3 (G=0.2) MUST NOT be permanently banned!
        self.assertEqual(eng.stats["evaluated"], 3)
        self.assertEqual(eng.stats["sized"], 1)
        self.assertNotIn(h3, eng.seen, "Un-sized positive child #3 must not be permanently added to seen")
        self.assertNotIn(rh3, eng.seen_reduced, "Un-sized positive child #3 must not be permanently added to seen_reduced")
        self.assertEqual(eng.attempts.get(h3), 1)
        self.assertEqual(eng.attempts_reduced.get(rh3), 1)

        # Generation 1: c3_gen1 is proposed again, MUST NOT be rejected as duplicate, and MUST be sized now!
        eng.cfg.max_generations = 2
        eng.run()
        self.assertEqual(eng.stats["duplicates"], 0)
        self.assertEqual(eng.stats["evaluated"], 4)
        self.assertEqual(eng.stats["sized"], 2)
        self.assertIn(h3, eng.seen)
        self.assertIn(rh3, eng.seen_reduced)

    def test_two_stage_fast_prescreen_rescues_slow_capacitor_stage_and_fast_rejects_shorted_bridge(self):
        from unittest import mock
        from piezo_synth.core_library import literature
        from piezo_synth.fast_solver import FastEvalResult

        human_g = evo_humans.sshi(A, 120e-6)
        human = {"g_paper": 7.40, "bar": 5.0, "best": "sshi", "genome": to_dict(human_g)}

        # Child A: zero-capacitor topology (sece has C1? No: p_sshi_blocked has 0 capacitors!)
        no_cap = to_dict(p_sshi_blocked())
        no_cap["name"] = "shorted-zero-cap"
        self.assertFalse(any(c["type"] == "C" for c in no_cap["components"]))

        # Child B: capacitor-containing topology (lit-bipolar-recless-sshi has C1)
        slow_cap = to_dict(literature()["lit-bipolar-recless-sshi"])
        slow_cap["name"] = "slow-charging-bipolar-recless"
        self.assertTrue(any(c["type"] == "C" for c in slow_cap["components"]))

        calls = []

        def fake_fast_eval(g, arena, n_cycles=14, avg_cycles=4, **kw):
            calls.append((g.name, n_cycles, avg_cycles))
            if g.name == "shorted-zero-cap":
                # p_out <= 0 and no stage capacitor -> must fail stage 1 with NO stage-2 call
                return FastEvalResult(
                    ok=True, feasible=True, g_net=-0.01, p_out=-1e-7, p_ctrl=1e-7,
                    vrect=1.0, port_vs_fbr=0.5, vmax_abs=1.2, vring_est=1.2,
                    nflip_per_period=2.0, tried=[(1.0, -0.01)], elapsed_ms=25.0,
                    warnings=[], diagnosis="harvests nothing",
                )
            if n_cycles == 6:
                # Stage 1: capacitor still charging at cycle 6 -> p_out <= 0, but port_vs_fbr >= 0.08!
                return FastEvalResult(
                    ok=True, feasible=True, g_net=-0.02, p_out=-2e-7, p_ctrl=1e-7,
                    vrect=1.8, port_vs_fbr=0.45, vmax_abs=2.1, vring_est=2.1,
                    nflip_per_period=2.0, tried=[(1.8, -0.02)], elapsed_ms=30.0,
                    warnings=[], diagnosis="charging stage cap",
                )
            # Stage 2 (n_cycles=18, avg_cycles=4): settled positive power -> rescued!
            return FastEvalResult(
                ok=True, feasible=True, g_net=0.97, p_out=3.6e-5, p_ctrl=1e-7,
                vrect=2.2, port_vs_fbr=1.15, vmax_abs=2.4, vring_est=2.4,
                nflip_per_period=2.0, tried=[(2.2, 0.97)], elapsed_ms=80.0,
                warnings=[], diagnosis="",
            )

        class PrescreenLLM:
            def ask(self, messages, think, max_tokens=None, temperature=None, timeout=None):
                sysm = messages[0]["content"]
                if "head of a circuit-research lab" in sysm:
                    d = [{"hypothesis": "H", "mechanism": "m", "try": "t", "falsify": "f"}]
                    return LLMReply(answer=json.dumps({"directions": d, "notebook": []}), finish="stop")
                if "the lab's analyst" in sysm:
                    return LLMReply(answer=json.dumps({"diagnoses": [], "lessons": []}), finish="stop")
                return LLMReply(answer=_children_reply([no_cap, slow_cap]), finish="stop")

        out = Path(tempfile.mkdtemp())
        cfg = EvoConfig(
            n_islands=1, children_per_call=2, size_per_island=1, g_lab=5,
            size_budget=2, llm_concurrency=1, mc_samples=2, seed=0, max_generations=1,
            max_novelty_retries=0, fast_prescreen=True,
        )
        with mock.patch("piezo_synth.fast_solver.fast_evaluate_genome", side_effect=fake_fast_eval):
            eng = Engine(cfg, A, PrescreenLLM(), _simple_sim(3.5), RunRecorder(out, quiet=True), human)
            eng.run()

        self.assertEqual(
            calls,
            [
                ("shorted-zero-cap", 6, 2),
                ("slow-charging-bipolar-recless", 6, 2),
                ("slow-charging-bipolar-recless", 18, 4),
            ],
        )
        self.assertEqual(eng.stats.get("fast_rejected"), 1)
        self.assertEqual(eng.stats["evaluated"], 1)

    def test_two_stage_fast_prescreen_rescues_bipolar_recless_when_cycle6_port_below_threshold(self):
        from unittest import mock
        from piezo_synth.core_library import bipolar_recless_sshi
        from piezo_synth.fast_solver import FastEvalResult

        human_g = evo_humans.sshi(A, 120e-6)
        human = {"g_paper": 7.40, "bar": 5.0, "best": "sshi", "genome": to_dict(human_g)}
        birel1 = to_dict(bipolar_recless_sshi())
        birel1["name"] = "bipolar-recless-low-port-6c"
        birel2 = to_dict(T.library()["doubler"])
        birel2["components"].append({"id": "C1", "type": "C", "nodes": ["pzp", "out"], "value": 100e-9})
        birel2["name"] = "tiny-pout-low-port-6c"

        stage_calls = []

        def fake_stage_eval(g, arena, n_cycles=14, avg_cycles=4, **kw):
            stage_calls.append((g.name, n_cycles, avg_cycles))
            if n_cycles == 6:
                if g.name == "bipolar-recless-low-port-6c":
                    # Exact Finding #3 regression: p_out <= 0 AND port_vs_fbr < 0.08 at cycle 6!
                    return FastEvalResult(
                        ok=True, feasible=True, g_net=-0.005, p_out=-1.8e-7, p_ctrl=1e-7,
                        vrect=2.0, port_vs_fbr=0.02, vmax_abs=2.2, vring_est=2.2,
                        nflip_per_period=2.0, tried=[(2.0, -0.005)], elapsed_ms=25.0,
                        warnings=[], diagnosis="unsettled series tank at 6 cycles",
                    )
                # Also test p_out > 0 but port_vs_fbr < 0.08 at cycle 6 on a capacitor stage
                return FastEvalResult(
                    ok=True, feasible=True, g_net=0.01, p_out=5e-7, p_ctrl=0.0,
                    vrect=2.0, port_vs_fbr=0.03, vmax_abs=2.2, vring_est=2.2,
                    nflip_per_period=0.0, tried=[(2.0, 0.01)], elapsed_ms=20.0,
                    warnings=[], diagnosis="charging cap",
                )
            return FastEvalResult(
                ok=True, feasible=True, g_net=0.903, p_out=3.3e-5, p_ctrl=1e-7,
                vrect=2.4, port_vs_fbr=1.05, vmax_abs=2.6, vring_est=2.6,
                nflip_per_period=2.0, tried=[(2.4, 0.903)], elapsed_ms=75.0,
                warnings=[], diagnosis="",
            )

        class TwoChildLLM:
            def ask(self, messages, think, max_tokens=None, temperature=None, timeout=None):
                sysm = messages[0]["content"]
                if "head of a circuit-research lab" in sysm:
                    d = [{"hypothesis": "H", "mechanism": "m", "try": "t", "falsify": "f"}]
                    return LLMReply(answer=json.dumps({"directions": d, "notebook": []}), finish="stop")
                if "the lab's analyst" in sysm:
                    return LLMReply(answer=json.dumps({"diagnoses": [], "lessons": []}), finish="stop")
                return LLMReply(answer=_children_reply([birel1, birel2]), finish="stop")

        out = Path(tempfile.mkdtemp())
        wide = evo_arena.arena("yue2024_wide")
        cfg = EvoConfig(
            n_islands=1, children_per_call=2, size_per_island=0, g_lab=5,
            size_budget=2, llm_concurrency=1, mc_samples=2, seed=0, max_generations=1,
            max_novelty_retries=0, fast_prescreen=True,
        )
        with mock.patch("piezo_synth.fast_solver.fast_evaluate_genome", side_effect=fake_stage_eval):
            eng = Engine(cfg, wide, TwoChildLLM(), _simple_sim(3.5), RunRecorder(out, quiet=True), human)
            eng.run()
        self.assertEqual(
            stage_calls,
            [
                ("bipolar-recless-low-port-6c", 6, 2),
                ("bipolar-recless-low-port-6c", 18, 4),
                ("tiny-pout-low-port-6c", 6, 2),
                ("tiny-pout-low-port-6c", 18, 4),
            ],
        )
        self.assertEqual(eng.stats["fast_rejected"], 0, "Slow-charging C stages with port_vs_fbr < 0.08 at 6c must trigger Stage 2")
        self.assertEqual(eng.stats["evaluated"], 2)

    def test_engine_init_stats_and_legacy_resume_hygiene(self):
        from piezo_synth.evo_genome import genome_hash

        human_g = evo_humans.sshi(A, 120e-6)
        human_h = genome_hash(human_g)
        human_rh = core_canon.reduced_core_hash(human_g)
        human = {"g_paper": 7.40, "bar": 5.0, "best": "sshi", "genome": to_dict(human_g)}

        out = Path(tempfile.mkdtemp())
        cfg = EvoConfig(n_islands=2, children_per_call=1, max_generations=1)
        eng0 = Engine(cfg, A, None, _simple_sim(3.5), RunRecorder(out, quiet=True), human)
        self.assertIn("fast_rejected", eng0.stats)
        self.assertEqual(eng0.stats["fast_rejected"], 0)

        arch_g = T.library()["sece"]
        isl_g = p_sshi_blocked()
        arch_entry = {
            "name": "arch-sece", "hash": genome_hash(arch_g), "genome": to_dict(arch_g),
            "g_net": 4.1, "in_class": False, "audit": {"passed": True},
            "hardware": {"l_total_h": 1e-3, "n_switch": 1, "n_phase": 2, "n_det": 2, "n_act": 5, "n_cap": 0},
        }
        isl_member = {
            "name": "isl-blocked", "hash": genome_hash(isl_g), "genome": to_dict(isl_g),
            "g_net": 3.9, "in_class": False,
        }
        # Legacy state.json: seen omits human_h, seen_reduced is omitted (None), stats omits fast_rejected
        legacy_state = {
            "generation": 3,
            "archive": {"entries": [arch_entry]},
            "islands": [
                {"id": 0, "directive": "d0", "members": [isl_member], "failures": [], "best_g": 3.9,
                 "since_improve": 0, "reseed": False},
                {"id": 1, "directive": "d1", "members": [], "failures": [], "best_g": None,
                 "since_improve": 1, "reseed": False},
            ],
            "seen": [genome_hash(arch_g)],
            "stats": {"evaluated": 12, "duplicates": 3},
        }
        (out / "state.json").write_text(json.dumps(legacy_state), encoding="utf-8")

        eng = Engine(cfg, A, None, _simple_sim(3.5), RunRecorder(out, quiet=True), human)
        self.assertTrue(eng.resume())
        self.assertIn(human_h, eng.seen, "resume() must never erase human baseline genome_hash from self.seen")
        self.assertIn(genome_hash(arch_g), eng.seen)
        self.assertEqual(eng.stats["fast_rejected"], 0, "resume() must preserve default 0 keys like fast_rejected")
        self.assertEqual(eng.stats["evaluated"], 12)
        self.assertIn(human_rh, eng.seen_reduced)
        self.assertIn(core_canon.reduced_core_hash(arch_g), eng.seen_reduced)
        self.assertIn(core_canon.reduced_core_hash(isl_g), eng.seen_reduced,
                      "legacy resume() must backfill seen_reduced from island members as well as archive")


class Layer3PrefixTrieAndUniqueSamplingTest(unittest.TestCase):
    def test_prefix_trie_ban_exact_and_forced_continuation_pruning(self):
        lim = A.limits
        seq = T.encode(T.library()["human-sshi-56u"])
        trie = core_grammar.PrefixTrieBan(limits=lim)
        trie.add(seq)

        # Exact terminal token <eos> is banned at seq[:-1]
        self.assertIn(T.EOS, trie.banned_next(seq[:-1], grammar_allowed={T.EOS}))

        # Under yue2024_sshi limits (n_ind=1, n_cap=0, n_phase=2), at seq[:-3] (right after V0xx in P2 LC):
        # only L1 -> CP -> <eos> is grammar-allowed, so L1 MUST be recursively pruned BEFORE reaching <eos>!
        gr = core_grammar.Grammar(limits=lim)
        for tok in seq[:-3]:
            gr.push(tok)
        self.assertEqual(gr.allowed(), {"L1"})
        banned_at_l = trie.banned_next(seq[:-3], grammar_allowed=gr.allowed(), grammar=gr)
        self.assertEqual(banned_at_l, {"L1"})

        # Exhausted toy prefix check: when grammar_allowed <= banned, returns banned cleanly
        toy = core_grammar.PrefixTrieBan()
        toy.add(["<bos>", "VSS", "A"])
        toy.add(["<bos>", "VSS", "B"])
        self.assertEqual(toy.banned_next(["<bos>", "VSS"], grammar_allowed={"A", "B"}), {"A", "B"})

    def test_sample_batch_prevents_exact_duplicates_and_yields_unique_reduced_structures(self):
        target = T.encode(T.library()["human-sshi-56u"])
        ids = [T.TOKEN_ID[t] for t in target]
        lim = A.limits

        def peaked_model(prefixes):
            rows = []
            for p in prefixes:
                row = [0.0] * len(T.VOCAB)
                if len(p) < len(ids):
                    row[ids[len(p)]] = 50.0
                # Slight deterministic preference to close walks cleanly once diverged
                row[T.TOKEN_ID[T.ATTR]] += 2.0
                row[T.TOKEN_ID[T.EOS]] += 2.0
                rows.append(row)
            return rows

        # 1. ban_sequences prevents ever emitting target, with 0 exact duplicates across batch
        got_seq_ban = core_model.sample_batch(
            peaked_model,
            n=6,
            rng=random.Random(0),
            temperature=0.5,
            max_len=256,
            limits=lim,
            ban_sequences=[target],
        )
        valid_seq_ban = [s for s in got_seq_ban if s is not None]
        self.assertEqual(len(valid_seq_ban), 6)
        self.assertNotIn(target, valid_seq_ban)
        self.assertEqual(len({tuple(s) for s in valid_seq_ban}), 6, "0 exact token duplicates across batch")
        self.assertTrue(all(core_grammar.accepts(s, limits=lim) for s in valid_seq_ban))

        # 2. unique_structures=True + ban_hashes yields 100% pairwise-distinct unseen reduced_core_hash topologies
        banned_rh = {core_canon.reduced_core_hash(T.library()["human-sshi-56u"])}
        got_uniq = core_model.sample_batch(
            peaked_model,
            n=8,
            rng=random.Random(1),
            temperature=0.5,
            max_len=256,
            limits=lim,
            ban_sequences=[target],
            ban_hashes=banned_rh,
            unique_structures=True,
            max_resample_rounds=4,
        )
        valid_uniq = [s for s in got_uniq if s is not None]
        self.assertEqual(len(valid_uniq), 8)
        self.assertEqual(len({tuple(s) for s in valid_uniq}), 8, "0 exact token duplicates allowed")
        r_hashes = [core_canon.reduced_core_hash(T.decode(s)) for s in valid_uniq]
        self.assertEqual(len(set(r_hashes)), 8, "every sampled slot must have a distinct reduced_core_hash")
        self.assertFalse(set(r_hashes) & banned_rh, "banned reduced_core_hash must never appear")

    def test_prefix_trie_ban_collapses_multi_resistor_lt_5meg_and_dummy_ge_5meg_separately(self):
        # Circuit with TWO resistors: walk starts at VSS ("0"), so ("0", "pzn") is R1 (< 5 MOhm)
        # and ("pzp", "out") is R2 (>= 5 MOhm dummy bleed)
        g2r = parse_genome({
            "name": "two-resistor-collapse",
            "components": [
                {"id": "R1", "type": "R", "nodes": ["0", "pzn"], "value": 1e3},
                {"id": "R2", "type": "R", "nodes": ["pzp", "out"], "value": 10e6},
            ],
        })
        seq = T.encode(g2r)
        trie = core_grammar.PrefixTrieBan(collapse_values=True)
        trie.add(seq)

        # Locate R1 and R2 attribute value token indices in seq
        attr_idx = seq.index(T.ATTR)
        r1_val_idx = seq.index("R1", attr_idx) + 1
        r2_val_idx = seq.index("R2", attr_idx) + 1

        lo_toks = {f"V{k:03d}" for k in range(T.N_BINS) if T.bin_value("R", k) < 5e6}
        hi_toks = {f"V{k:03d}" for k in range(T.N_BINS) if T.bin_value("R", k) >= 5e6}
        self.assertIn(seq[r1_val_idx], lo_toks)
        self.assertIn(seq[r2_val_idx], hi_toks)

        # Even though gram.count["R"] == 2, at R2's value position (with R1 taking ANY < 5 MOhm bin!),
        # ALL >= 5 MOhm dummy-R bins must be banned while ALL < 5 MOhm bins remain unbanned!
        alt_r1_lo = next(t for t in sorted(lo_toks) if t != seq[r1_val_idx])
        prefix_at_r2 = list(seq[:r2_val_idx])
        prefix_at_r2[r1_val_idx] = alt_r1_lo
        gr = core_grammar.Grammar()
        for tok in prefix_at_r2:
            gr.push(tok)
        self.assertEqual(gr.count["R"], 2)
        banned_at_r2 = trie.banned_next(prefix_at_r2, grammar_allowed=gr.allowed(), grammar=gr)
        self.assertEqual(banned_at_r2, hi_toks)
        self.assertFalse(banned_at_r2 & lo_toks)

        # Conversely, if R1 takes a >= 5 MOhm dummy-R bin, _V_DUMMY_R != _V_R_LO so R2 is completely unbanned
        prefix_r1_hi = list(seq[:r2_val_idx])
        prefix_r1_hi[r1_val_idx] = next(iter(sorted(hi_toks)))
        gr_hi = core_grammar.Grammar()
        for tok in prefix_r1_hi:
            gr_hi.push(tok)
        self.assertEqual(trie.banned_next(prefix_r1_hi, grammar_allowed=gr_hi.allowed(), grammar=gr_hi), set())

    def test_prefix_trie_ban_never_overbans_series_parallel_or_cutset_resistor_crossovers(self):
        # 1. Series < 5 MOhm crossover: R1=3M + R2=3M -> 6M (>=5M, stripped!) vs R1=1k + R2=1k -> 2k (<5M, kept!)
        def make_ser(val):
            return parse_genome({
                "name": f"ser-{val}",
                "components": [
                    {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
                    {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DACT"},
                    {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
                    {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"},
                    {"id": "R1", "type": "R", "nodes": ["out", "n1"], "value": val},
                    {"id": "R2", "type": "R", "nodes": ["n1", "0"], "value": val},
                ],
            })

        g_ser_3m = make_ser(3e6)
        g_ser_1k = make_ser(1e3)
        self.assertNotEqual(core_canon.reduced_core_hash(g_ser_3m), core_canon.reduced_core_hash(g_ser_1k))
        trie_ser = core_grammar.PrefixTrieBan([T.encode(g_ser_3m)], collapse_values=True)
        seq_1k = T.encode(g_ser_1k)
        gr_1k = core_grammar.Grammar()
        for i, tok in enumerate(seq_1k):
            banned = trie_ser.banned_next(seq_1k[:i], grammar_allowed=gr_1k.allowed(), grammar=gr_1k)
            self.assertNotIn(tok, banned, f"Series 1k falsely banned at step {i} ({tok})")
            gr_1k.push(tok)

        # 2. Parallel >= 5 MOhm crossover: R1=20M || R2=20M -> 10M (>=5M, stripped!) vs R1=6M || R2=6M -> 3M (<5M, kept!)
        def make_par(val):
            return parse_genome({
                "name": f"par-{val}",
                "components": [
                    {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
                    {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DACT"},
                    {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
                    {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"},
                    {"id": "R1", "type": "R", "nodes": ["out", "0"], "value": val},
                    {"id": "R2", "type": "R", "nodes": ["out", "0"], "value": val},
                ],
            })

        g_par_20m = make_par(20e6)
        g_par_6m = make_par(6e6)
        self.assertNotEqual(core_canon.reduced_core_hash(g_par_20m), core_canon.reduced_core_hash(g_par_6m))
        trie_par = core_grammar.PrefixTrieBan([T.encode(g_par_20m)], collapse_values=True)
        seq_6m = T.encode(g_par_6m)
        gr_6m = core_grammar.Grammar()
        for i, tok in enumerate(seq_6m):
            banned = trie_par.banned_next(seq_6m[:i], grammar_allowed=gr_6m.allowed(), grammar=gr_6m)
            self.assertNotIn(tok, banned, f"Parallel 6M falsely banned at step {i} ({tok})")
            gr_6m.push(tok)

        # 3. Cutset competing >= 5 MOhm dummy tie-break: deleting larger dummy first leaves distinct topology
        def make_cutset(v1, v2):
            return parse_genome({
                "name": f"cut-{v1}-{v2}",
                "components": [
                    {"id": "D1", "type": "D", "nodes": ["pzp", "n1"], "model": "DACT"},
                    {"id": "D3", "type": "D", "nodes": ["0", "n1"], "model": "DACT"},
                    {"id": "D2", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"},
                    {"id": "R1", "type": "R", "nodes": ["pzp", "out"], "value": v1},
                    {"id": "R2", "type": "R", "nodes": ["n1", "out"], "value": v2},
                ],
            })

        g_cut_a = make_cutset(20e6, 6e6)
        g_cut_b = make_cutset(6e6, 20e6)
        self.assertNotEqual(core_canon.reduced_core_hash(g_cut_a), core_canon.reduced_core_hash(g_cut_b))
        trie_cut = core_grammar.PrefixTrieBan([T.encode(g_cut_a)], collapse_values=True)
        seq_cb = T.encode(g_cut_b)
        gr_cb = core_grammar.Grammar()
        for i, tok in enumerate(seq_cb):
            banned = trie_cut.banned_next(seq_cb[:i], grammar_allowed=gr_cb.allowed(), grammar=gr_cb)
            self.assertNotIn(tok, banned, f"Cutset competing dummy R falsely banned at step {i} ({tok})")
            gr_cb.push(tok)

        # 4. Self-annihilating C1+C2 loop on pzn exposing competing >= 5 MOhm dummy tie-break after C1+C2 reduction
        def make_annihilating_c_loop(v1, v2):
            return parse_genome({
                "name": f"cloop-{v1}-{v2}",
                "components": [
                    {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
                    {"id": "C1", "type": "C", "nodes": ["pzn", "n1"], "value": 1e-9},
                    {"id": "C2", "type": "C", "nodes": ["n1", "pzn"], "value": 1e-9},
                    {"id": "R1", "type": "R", "nodes": ["pzn", "0"], "value": v1},
                    {"id": "R2", "type": "R", "nodes": ["pzn", "pzp"], "value": v2},
                ],
            })

        g_cl_a = make_annihilating_c_loop(50e6, 10e6)
        g_cl_b = make_annihilating_c_loop(10e6, 50e6)
        self.assertNotEqual(core_canon.reduced_core_hash(g_cl_a), core_canon.reduced_core_hash(g_cl_b))
        trie_cl = core_grammar.PrefixTrieBan([T.encode(g_cl_a)], collapse_values=True)
        seq_clb = T.encode(g_cl_b)
        gr_clb = core_grammar.Grammar()
        for i, tok in enumerate(seq_clb):
            banned = trie_cl.banned_next(seq_clb[:i], grammar_allowed=gr_clb.allowed(), grammar=gr_clb)
            self.assertNotIn(tok, banned, f"Annihilating C-loop dummy R falsely banned at step {i} ({tok})")
            gr_clb.push(tok)


if __name__ == "__main__":
    unittest.main()
