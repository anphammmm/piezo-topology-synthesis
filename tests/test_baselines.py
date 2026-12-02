import json
import unittest

from piezo_synth.baselines import TemplateProposer, template_circuits
from piezo_synth.circuit import topology_hash, validate

NAMES = ["FBR", "FBR+Z", "doubler", "doubler+Z", "P-SSHI", "P-SSHI+Z", "S-SSHI", "S-SSHI+Z",
         "SECE", "SECE+Z", "SSHC", "SSHC+Z"]


class TemplateTest(unittest.TestCase):
    def test_template_library_is_valid_and_distinct(self):
        cs = template_circuits()
        self.assertEqual(len(cs), 12)
        for c in cs:
            self.assertEqual(validate(c), [], c.name)
        self.assertEqual(len({topology_hash(c) for c in cs}), 12)
        names = [c.name for c in cs]
        for n in NAMES:
            self.assertIn(n, names)

    def _order(self, seed):
        p = TemplateProposer(seed=seed, per_round=3)
        out = []
        for _ in range(4):
            props = json.loads(p.ask([], think=False).answer)["proposals"]
            self.assertEqual(len(props), 3)
            out += [x["name"] for x in props]
        return p, out

    def test_template_proposer_order_and_exhaustion(self):
        p, o3 = self._order(3)
        self.assertEqual(sorted(o3), sorted(NAMES))
        _, o4 = self._order(4)
        self.assertNotEqual(o3, o4)
        props = json.loads(p.ask([], think=False).answer)["proposals"]
        self.assertTrue(props)
        self.assertTrue(all(x["done"] is True for x in props))
        self.assertTrue(all(x["name"] in o3 for x in props))


class OneShotTest(unittest.TestCase):
    def test_oneshot_forwards_once(self):
        from piezo_synth.baselines import OneShotLLM
        from piezo_synth.llm import ScriptedLLM, proposals_from
        names = ["FBR", "SECE"]
        circs = {c.name: c for c in template_circuits()}
        from piezo_synth.circuit import to_dict
        r1 = json.dumps({"proposals": [to_dict(circs[n]) for n in names]})
        inner = ScriptedLLM([r1, "second"])
        o = OneShotLLM(inner)
        first = o.ask([{"role": "user", "content": "x"}], think=True)
        again = [o.ask([], think=True), o.ask([], think=True)]
        self.assertEqual(len(inner.received), 1)
        self.assertEqual(first.answer, r1)
        for r in again:
            props = proposals_from(r.answer)
            self.assertEqual([p["name"] for p in props], names)
            self.assertTrue(all(p["done"] is True for p in props))
            self.assertEqual(r.prompt_tokens, 0)
            self.assertEqual(r.completion_tokens, 0)
        # the first reply is not mutated
        self.assertFalse(any(p.get("done") for p in proposals_from(first.answer)))

    def test_oneshot_unparseable_first_reply_is_returned_again(self):
        from piezo_synth.baselines import OneShotLLM
        from piezo_synth.llm import LLMReply, ScriptedLLM
        bad = LLMReply(answer="", error="boom")
        inner = ScriptedLLM([bad, "x"])
        o = OneShotLLM(inner)
        self.assertIs(o.ask([], think=True), bad)
        self.assertIs(o.ask([], think=True), bad)
        self.assertEqual(len(inner.received), 1)

    def test_fake_oneshot_run(self):
        import tempfile
        from pathlib import Path
        from piezo_synth import run as run_mod
        with tempfile.TemporaryDirectory() as d:
            cfg = Path(d) / "c.json"
            cfg.write_text(json.dumps({"drain_top": 3, "stagnation": 10 ** 6, "max_sims": 400,
                                       "mc_samples": 0, "size_budget": 4, "size_lambda": 2}))
            out = Path(d) / "o"
            run_mod.main(["--fake", "--baseline", "oneshot", "--config", str(cfg), "--out", str(out)])
            self.assertEqual(json.loads((out / "run_meta.json").read_text())["baseline"], "oneshot")
            oc = json.loads((out / "outcome.json").read_text())
            self.assertIn(oc["stop_reason"], ("model_done", "sim_budget", "time_budget"))


if __name__ == "__main__":
    unittest.main()


# ---------------------------------------------------------------- SA and GA structure proposers

import math as _math

from piezo_synth.baselines import AnnealingProposer, GeneticProposer, fitness
from piezo_synth.circuit import parse_circuit


def _props(p):
    return json.loads(p.ask([], think=False).answer)["proposals"]


def _toy(d):
    """Toy score: number of diodes, so more diodes is better."""
    return {"kind": "evaluated", "scalar": float(sum(c["type"] == "D" for c in d["components"]))}


class ClassicProposerTest(unittest.TestCase):
    def test_fitness_orders_kinds(self):
        self.assertGreater(fitness({"kind": "evaluated", "scalar": 0.5}),
                           fitness({"kind": "screen_failed", "worst_ratio": 0.9}))
        self.assertGreater(fitness({"kind": "screen_failed", "worst_ratio": 0.9}),
                           fitness({"kind": "screen_failed", "worst_ratio": 0.1}))
        self.assertGreater(fitness({"kind": "screen_failed", "worst_ratio": 0.1}), fitness({"kind": "invalid"}))
        self.assertEqual(fitness({"kind": "duplicate"}), float("-inf"))

    def _drive(self, p, rounds=30):
        hashes, scores = [], []
        for _ in range(rounds):
            props = _props(p)
            self.assertEqual(len(props), 3)
            res = []
            for d in props:
                c = parse_circuit(d)
                self.assertEqual(validate(c), [], d)
                hashes.append(topology_hash(c))
                res.append(_toy(d))
            scores.append([r["scalar"] for r in res])
            p.tell(res)
        return hashes, scores

    def test_annealing_never_repeats_a_topology(self):
        hashes, _ = self._drive(AnnealingProposer(seed=2))
        self.assertEqual(len(hashes), len(set(hashes)))

    def test_annealing_moves_uphill_on_a_toy_score(self):
        _, scores = self._drive(AnnealingProposer(seed=1))
        self.assertGreater(max(max(s) for s in scores), max(scores[0]))

    def test_genetic_fills_population_then_breeds(self):
        p = GeneticProposer(seed=4)
        hashes = []
        for r in range(12):
            props = _props(p)
            want = "random initialisation" if r < _math.ceil(12 / 3) else "ga offspring"
            for d in props:
                self.assertTrue(d["rationale"].startswith(want), (r, d["rationale"]))
                hashes.append(topology_hash(parse_circuit(d)))
            p.tell([_toy(d) for d in props])
        self.assertEqual(len(hashes), len(set(hashes)))

    def test_tell_accepts_short_result_lists(self):
        for cls in (AnnealingProposer, GeneticProposer):
            p = cls(seed=1)
            _props(p)
            p.tell([])
            props = _props(p)
            p.tell([_toy(props[0])])
            _props(p)


class RescoreTest(unittest.TestCase):
    """Sizing improves a structure after it was scored: the optimisers get the improved score, like the model."""

    def _round(self, p, scores):
        props = _props(p)
        hs = [topology_hash(parse_circuit(d)) for d in props]
        p.tell([{"kind": "evaluated", "scalar": s, "topo_hash": h} for s, h in zip(scores, hs)])
        return hs

    def test_annealing_best_follows_rescore(self):
        p = AnnealingProposer(seed=1)
        hs = self._round(p, [3.0, 2.0, 1.0])
        p.rescore({hs[2]: 50.0})
        self.assertEqual(topology_hash(p.best), hs[2])
        self.assertEqual(p.f_best, 50.0)

    def test_genetic_population_follows_rescore(self):
        p = GeneticProposer(seed=1)
        hs = self._round(p, [3.0, 2.0, 1.0])
        p.rescore({hs[2]: 50.0, "unknown": 99.0})
        self.assertEqual(p.pop[0][0], 50.0)
        self.assertEqual(topology_hash(p.pop[0][1]), hs[2])

    def test_uct_credits_the_path_with_the_improvement(self):
        from piezo_synth.uct import UCTProposer, reward
        p = UCTProposer(seed=1)
        hs = self._round(p, [3.0, 2.0, 1.0])
        w0 = p.root.w
        gain = reward({"kind": "evaluated", "scalar": 50.0}) - reward({"kind": "evaluated", "scalar": 3.0})
        p.rescore({hs[0]: 50.0})
        self.assertAlmostEqual(p.root.w - w0, gain)
        p.rescore({hs[0]: 10.0})                            # never lowers a score already credited
        self.assertAlmostEqual(p.root.w - w0, gain)



class NegativeScreenRatioTest(unittest.TestCase):
    """Random structures often drain the 1.8 V storage node: worst ratios of -1e4 (Panda trial run, P1). The score
    must still tell a mildly negative design from a short, or SA/GA/UCT walk at random."""

    def test_screen_failures_with_negative_ratio_are_graded(self):
        f = [fitness({"kind": "screen_failed", "worst_ratio": r}) for r in (-9778.3, -12.76, -0.5, 0.0, 0.5, 0.99)]
        self.assertEqual(f, sorted(f))
        self.assertEqual(len(set(f)), len(f))
        self.assertTrue(all(-10.0 <= x < -5.0 for x in f))
        self.assertLess(f[-1], fitness({"kind": "evaluated", "scalar": -5.0}))

    def test_uct_reward_also_separates_them(self):
        from piezo_synth.uct import reward
        self.assertLess(reward({"kind": "screen_failed", "worst_ratio": -9778.3}),
                        reward({"kind": "screen_failed", "worst_ratio": -12.76}))
