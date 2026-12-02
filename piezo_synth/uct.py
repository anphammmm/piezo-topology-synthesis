"""UCT (Monte Carlo tree search) over circuit structure: the reinforcement-learning baseline.

Our re-implementation of UCT topology search as in Fan et al., "From Specification to Topology: Automatic
Power Converter Design via Reinforcement Learning" (ICCAD 2021) and its parallel MCTS journal version
(ACM TODAES 2022, doi 10.1145/3549538); the authors' code is not public. A tree state is a set of parts, an
action adds one part (type, diode model, two nodes); values are drawn at random when a circuit is built,
because sizing them is the evolution strategy's job, as for every other arm. Selection is UCB1 with
progressive widening, a rollout completes the circuit at random, and the search's score of the circuit
(baselines.fitness) is backed up along the path. A round's per_round passes carry a virtual loss, so they differ.
"""
from __future__ import annotations

import math
import random
from typing import Dict, List, Optional, Tuple

from .baselines import TYPE_WEIGHTS, _StructureSearch, _logu, _reply, fitness
from .circuit import DIODE_MODELS, RESERVED_NODES, Circuit, Component, topology_hash, validate
from .llm import LLMReply
from . import spec
from .spec import LIMITS
from .topo_ops import _finish, _prune

Action = Tuple[str, Optional[str], str, str]          # (type, diode model or None, node a, node b)
INTERNAL = ("n1", "n2", "n3")
MIN_PARTS = 3


class Node:
    __slots__ = ("action", "children", "n", "w", "stopped")

    def __init__(self, action: Optional[Action] = None):
        self.action = action
        self.children: Dict[Action, "Node"] = {}
        self.n = 0              # visits (a pass counts when it is sent, with reward 0 until it is scored)
        self.w = 0.0            # sum of rewards
        self.stopped = 0        # passes whose tree path ended here (no child taken)


def max_scalar() -> float:
    """Highest search scalar under the active spec (evaluate.py: 10 per passing condition, 1 per passing check,
    up to 0.025 per check for margin)."""
    n_checks = len(spec.search_conditions()) * len(spec.CRITERIA)
    return 10.0 * len(spec.search_conditions()) + 1.025 * n_checks


def scaled(f: float) -> float:
    """A fitness mapped onto [0, 1]: screen failures (-10..-5) near 0, the best possible design at 1."""
    return 0.0 if f == float("-inf") else min(1.0, max(0.0, (f + 10.0) / (max_scalar() + 10.0)))


def reward(result: dict) -> float:
    return scaled(fitness(result))


class UCTProposer(_StructureSearch):
    tag = "uct"

    # rewards of real designs fall in a band about 0.4 wide, so c = 1 would let the exploration term swamp
    # the differences in mean reward (an almost random search). Wide progressive widening (4 sqrt(N) children)
    # keeps a run's few hundred passes at depth 1-2, where c does not matter. c = 0.1 with widen_k = 1 lets the
    # tree deepen to 5-9 parts; on the toy score of tests/test_uct.py it nearly doubles the late-round score of
    # c = 1, widen_k = 4. Hyperparameters chosen on that toy problem, not on circuits: report them as such.
    def __init__(self, seed: int = 1, per_round: int = 3, c: float = 0.1, max_parts: int = 10,
                 widen_k: float = 1.0, widen_alpha: float = 0.5):
        super().__init__(seed, per_round)
        self.c, self.max_parts, self.widen_k, self.widen_alpha = c, max_parts, widen_k, widen_alpha
        self.root = Node()
        self.paths: List[List[Node]] = []
        self.path_of: Dict[str, List[Node]] = {}     # topology hash -> tree path that produced it

    # ---------------------------------------------------------------- actions
    def _action(self, parts: List[Action]) -> Action:
        n_sw = sum(p[0] == "S" for p in parts)
        t = self.rng.choices(list(TYPE_WEIGHTS), weights=list(TYPE_WEIGHTS.values()))[0]
        if t == "S" and n_sw >= LIMITS["max_switches"]:
            t = "D"
        used = {n for p in parts for n in p[2:] if n in INTERNAL}
        fresh = [n for n in INTERNAL if n not in used][:1]
        pool = list(RESERVED_NODES) + sorted(used) + fresh
        a, b = self.rng.sample(pool, 2)
        if t in ("R", "C", "L"):
            a, b = sorted((a, b))                     # orientation does not matter for these
        return (t, self.rng.choice(DIODE_MODELS) if t == "D" else None, a, b)

    def _circuit(self, parts: List[Action]) -> Circuit:
        comps = []
        for t, model, a, b in parts:
            if t in ("R", "C", "L"):
                comps.append(Component("X", t, (a, b), value=_logu(self.rng, *LIMITS[t])))
            elif t == "D":
                comps.append(Component("X", t, (a, b), model=model))
            else:
                comps.append(Component("X", "S", (a, b), ctrl="G1"))
        return Circuit(name="uct", components=_finish(_prune(comps), self.rng), move="new_topology",
                       rationale="uct rollout")

    # ---------------------------------------------------------------- tree passes
    def _ucb(self, parent: Node, ch: Node) -> float:
        if ch.n == 0:
            return float("inf")
        return ch.w / ch.n + self.c * math.sqrt(math.log(max(1, parent.n)) / ch.n)

    def _select(self) -> Tuple[List[Node], List[Action]]:
        node, path, parts = self.root, [self.root], []
        while len(parts) < self.max_parts:
            limit = math.ceil(self.widen_k * max(1, node.n) ** self.widen_alpha)
            if len(node.children) < limit:
                for _ in range(20):
                    act = self._action(parts)
                    if act not in node.children:
                        child = Node(act)
                        node.children[act] = child
                        path.append(child)
                        parts.append(act)
                        return path, parts
            if not node.children:
                break
            node = max(node.children.values(), key=lambda ch: self._ucb(path[-1], ch))
            path.append(node)
            parts.append(node.action)
        return path, parts

    def _rollout(self, parts: List[Action]) -> List[Action]:
        out = list(parts)
        while len(out) < self.max_parts:
            if len(out) >= MIN_PARTS and self.rng.random() < 0.25:
                break
            out.append(self._action(out))
        return out

    def _pass(self) -> Circuit:
        path, parts = self._select()
        for node in path:
            node.n += 1                               # virtual loss until tell() brings the reward
        if len(path) == 1:
            self.root.stopped += 1
        for _ in range(200):
            c = self._circuit(self._rollout(parts))
            if not validate(c) and topology_hash(c) not in self.sent:
                c = self._new(lambda c=c: c, "uct rollout")
                break
        else:
            c = self._random()
        self.paths.append(path)
        return c

    def ask(self, messages, think: bool, max_tokens: Optional[int] = None, temperature: Optional[float] = None,
            timeout: Optional[float] = None) -> LLMReply:
        self.paths = []
        self.pending = [self._pass() for _ in range(self.per_round)]
        return _reply(self.pending)

    def tell(self, results: List[dict]) -> None:
        for path, c, r in zip(self.paths, self.pending, results):
            g = reward(r)
            for node in path:
                node.w += g
            self.path_of[(r or {}).get("topo_hash") or topology_hash(c)] = path
        self._scored(results)
        self.paths = []

    def _rescored(self, h: str, old: float, new: float) -> None:
        """Sizing raised a structure's score: credit its tree path with the difference."""
        delta = scaled(new) - scaled(old)
        for node in self.path_of.get(h, []):
            node.w += delta
