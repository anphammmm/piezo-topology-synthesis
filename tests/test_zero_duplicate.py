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


if __name__ == "__main__":
    unittest.main()
