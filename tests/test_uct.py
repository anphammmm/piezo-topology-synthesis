import json
import unittest

from piezo_synth.circuit import parse_circuit, topology_hash, validate
from piezo_synth.uct import UCTProposer


def _props(p):
    return json.loads(p.ask([], think=False).answer)["proposals"]


def _toy(d):
    return {"kind": "evaluated", "scalar": float(sum(c["type"] == "D" for c in d["components"]))}


class UCTTest(unittest.TestCase):
    def _drive(self, p, rounds):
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
            scores.append(sum(r["scalar"] for r in res) / len(res))
            p.tell(res)
        return hashes, scores

    def test_uct_proposals_valid_and_never_repeated(self):
        hashes, _ = self._drive(UCTProposer(seed=2), 30)
        self.assertEqual(len(hashes), len(set(hashes)))

    def test_uct_moves_uphill_on_a_toy_score(self):
        _, scores = self._drive(UCTProposer(seed=1), 30)
        self.assertGreater(sum(scores[20:]) / 10, sum(scores[:10]) / 10)

    def test_uct_tree_grows_and_visits_add_up(self):
        p = UCTProposer(seed=3)
        self._drive(p, 10)
        root = p.root
        self.assertEqual(root.n, 30)
        self.assertEqual(sum(ch.n for ch in root.children.values()) + root.stopped, 30)
        self.assertGreater(len(root.children), 1)

    def test_short_tell_is_safe(self):
        p = UCTProposer(seed=1)
        _props(p)
        p.tell([])
        props = _props(p)
        p.tell([_toy(props[0])])
        _props(p)


if __name__ == "__main__":
    unittest.main()


class RewardScaleTest(unittest.TestCase):
    def test_reward_separates_designs_across_the_whole_score_range(self):
        from piezo_synth.uct import reward
        r = [reward({"kind": "evaluated", "scalar": s}) for s in (0.0, 35.0, 60.0, 90.0)]
        self.assertEqual(r, sorted(r))
        self.assertEqual(len(set(r)), 4)                 # 6 search conditions: scores reach about 90
        self.assertLessEqual(r[-1], 1.0)
        self.assertGreater(reward({"kind": "screen_failed", "worst_ratio": 0.5}), 0.0)
        self.assertEqual(reward({"kind": "invalid"}), 0.0)


class ExplorationScaleTest(unittest.TestCase):
    def test_default_exploration_beats_c1_on_toy_score(self):
        """Rewards span a narrow band of [0, 1]; c=1 makes the tree search close to random."""
        def late_mean(c):
            tot = 0.0
            for seed in (1, 2, 3):
                p = UCTProposer(seed=seed, **({} if c is None else {"c": c}))
                sc = []
                for _ in range(60):
                    props = _props(p)
                    res = [{"kind": "evaluated", "scalar": 10.0 * sum(x["type"] == "D" for x in d["components"])}
                           for d in props]
                    sc.append(sum(r["scalar"] for r in res) / 3)
                    p.tell(res)
                tot += sum(sc[40:]) / 20
            return tot / 3
        self.assertGreater(late_mean(None), late_mean(1.0))
