"""Model-free baseline: proposes random valid circuits over the same vocabulary, through the same
screen -> evaluation -> sizing pipeline, so a run with it measures what the language model adds."""
from __future__ import annotations

import json
import math
import random
from typing import List, Optional

from .circuit import DIODE_MODELS, EDGES, Circuit, Component, to_dict, validate
from .llm import LLMReply, proposals_from
from .spec import LIMITS

TYPE_WEIGHTS = {"D": 0.35, "C": 0.2, "L": 0.15, "S": 0.15, "R": 0.15}


def _logu(rng: random.Random, lo: float, hi: float) -> float:
    return math.exp(rng.uniform(math.log(lo), math.log(hi)))


def _attempt(rng: random.Random) -> Circuit:
    internal = [f"n{k}" for k in range(1, rng.randint(0, 3) + 1)]
    pool = ["0", "pzp", "pzn", "out", *internal]
    n = rng.randint(4, 12)
    types = rng.choices(list(TYPE_WEIGHTS), weights=list(TYPE_WEIGHTS.values()), k=n)
    n_sw = 0
    comps: List[Component] = []
    count = {}
    for t in types:
        if t == "S" and n_sw >= LIMITS["max_switches"]:
            t = "D"
        a, b = rng.sample(pool, 2)
        count[t] = count.get(t, 0) + 1
        cid = f"{t}{count[t]}"
        if t in ("R", "C", "L"):
            comps.append(Component(cid, t, (a, b), value=_logu(rng, *LIMITS[t])))
        elif t == "D":
            comps.append(Component(cid, t, (a, b), model=rng.choice(DIODE_MODELS)))
        else:
            n_sw += 1
            comps.append(Component(cid, t, (a, b), ctrl="G1"))
    if n_sw:
        comps.append(Component("G1", "SYNC", (), ton=_logu(rng, *LIMITS["ton"]),
                               phase=rng.uniform(*LIMITS["phase"]), edges=rng.choice(EDGES)))
    return Circuit(name="random", components=comps, move="new_topology", rationale="random baseline")


def random_circuit(rng: random.Random, max_tries: int = 20000) -> Circuit:
    for _ in range(max_tries):
        c = _attempt(rng)
        if not validate(c):
            return c
    raise RuntimeError("no valid random circuit found")


class RandomProposer:
    """Stands in for the model: same ask() interface, zero tokens, instant replies."""

    def __init__(self, seed: int = 1, per_round: int = 3):
        self.rng = random.Random(seed)
        self.per_round = per_round
        self.n = 0

    def ask(self, messages, think: bool, max_tokens: Optional[int] = None, temperature: Optional[float] = None,
            timeout: Optional[float] = None) -> LLMReply:
        props = []
        for _ in range(self.per_round):
            self.n += 1
            c = random_circuit(self.rng)
            c.name = f"random-{self.n:03d}"
            props.append(to_dict(c))
        return LLMReply(answer=json.dumps({"proposals": props}), seconds=0.0, prompt_tokens=0,
                        completion_tokens=0, reasoning_tokens=0, finish="stop")


# ---------------------------------------------------------------- classical structure search: SA and GA

def fitness(result: dict) -> float:
    """Score of one design from the search's per-round results (search._process): evaluated designs by their
    search scalar; screen failures in [-10, -5), graded by their worst power ratio (below an evaluated design
    unless its simulations failed badly); invalid designs and repeats never count.

    Random structures often drain the storage node, with worst ratios down to about -1e4, so the ratio enters
    through a signed logarithm, sign(r) log10(1 + |r|), clipped to [-5, 0.3]: a ratio of -10 still scores
    above one of -10000, which a clip at 0 would flatten."""
    kind = (result or {}).get("kind")
    if kind == "evaluated":
        return float(result["scalar"])
    if kind == "screen_failed":
        try:
            r = float(result.get("worst_ratio"))
        except (TypeError, ValueError):
            r = float("-inf")
        s = math.copysign(math.log10(1.0 + abs(r)), r) if math.isfinite(r) else -5.0
        return -10.0 + 4.99 * (min(0.3, max(-5.0, s)) + 5.0) / 5.3
    return float("-inf")


def _reply(circuits: List[Circuit]) -> LLMReply:
    return LLMReply(answer=json.dumps({"proposals": [to_dict(c) for c in circuits]}), seconds=0.0,
                    prompt_tokens=0, completion_tokens=0, reasoning_tokens=0, finish="stop")


class _StructureSearch:
    """Shared bookkeeping: never send a structure twice, pair the search's results with what was sent."""

    tag = "x"

    def __init__(self, seed: int, per_round: int):
        self.rng = random.Random(seed)
        self.per_round = per_round
        self.sent: set = set()
        self.pending: List[Circuit] = []
        self.n = 0
        self.known: dict = {}           # topology hash -> fitness credited so far
        self.by_hash: dict = {}         # topology hash -> circuit sent
        self.seeds: List[Circuit] = []  # initial structures sent before any random one (seeded variants)
        self.seeding = False

    def _seed_with_templates(self, seed: int, version: int) -> None:
        """Start from the template library, in the template arm's seed-dependent order (TemplateProposer)."""
        q = template_circuits(version)
        random.Random(seed).shuffle(q)
        self.seeds, self.seeding = q, True

    def _initial(self) -> Circuit:
        """The next seed structure while any is left, else a random one."""
        from .circuit import topology_hash
        while self.seeds:
            s = self.seeds.pop(0)
            if topology_hash(s) not in self.sent:
                return self._new(lambda s=s: s, f"template seed ({s.name})")
        return self._random()

    def _new(self, make, rationale: str, max_tries: int = 50) -> Circuit:
        from .circuit import topology_hash
        for _ in range(max_tries):
            c = make()
            if topology_hash(c) not in self.sent:
                break
        else:
            rationale = "random initialisation (no new structure nearby)"
            while True:
                c = random_circuit(self.rng)
                if topology_hash(c) not in self.sent:
                    break
        self.sent.add(topology_hash(c))
        self.n += 1
        c.name, c.move = f"{self.tag}-{self.n:03d}", "new_topology"
        c.rationale = rationale if not c.rationale.startswith("mutation") else f"{rationale} ({c.rationale})"
        return c

    def _random(self) -> Circuit:
        return self._new(lambda: random_circuit(self.rng), "random initialisation")

    def _scored(self, results: List[dict]):
        from .circuit import topology_hash
        out = []
        for c, r in zip(self.pending, results):
            f = fitness(r)
            h = (r or {}).get("topo_hash") or topology_hash(c)
            if f > float("-inf"):
                self.known[h], self.by_hash[h] = f, c
            out.append((f, c))
        self.pending = []
        return out

    def rescore(self, scores: dict) -> None:
        """Best search scalar per structure after sizing (topology hash -> scalar), sent every round as the model
        gets it in its prompt. Only raises a structure's credited score; unknown structures are ignored."""
        for h, v in scores.items():
            old = self.known.get(h)
            if old is not None and v > old:
                self.known[h] = v
                self._rescored(h, old, v)

    def _rescored(self, h: str, old: float, new: float) -> None:
        pass


class AnnealingProposer(_StructureSearch):
    """Simulated annealing over circuit structure, one chain, a batch of per_round neighbours per round.
    The best neighbour of a round replaces the current structure if it is better, or with probability
    exp(delta / T); T falls by `cooling` each round; after `restart_after` rounds without an accepted move the
    chain restarts from the best structure seen, at T0. Starts from random structures (no domain knowledge)."""

    tag = "sa"

    def __init__(self, seed: int = 1, per_round: int = 3, t0: float = 5.0, cooling: float = 0.9,
                 restart_after: int = 10):
        super().__init__(seed, per_round)
        self.t0, self.cooling, self.restart_after = t0, cooling, restart_after
        self.T = t0
        self.current: Optional[Circuit] = None
        self.f_cur = float("-inf")
        self.best: Optional[Circuit] = None
        self.f_best = float("-inf")
        self.since_accept = 0

    def ask(self, messages, think: bool, max_tokens: Optional[int] = None, temperature: Optional[float] = None,
            timeout: Optional[float] = None) -> LLMReply:
        from .topo_ops import mutate_topology
        if self.current is None or self.seeds:
            self.pending = [self._initial() for _ in range(self.per_round)]
        else:
            cur = self.current
            self.pending = [self._new(lambda: mutate_topology(cur, self.rng), "sa neighbour")
                            for _ in range(self.per_round)]
        return _reply(self.pending)

    def tell(self, results: List[dict]) -> None:
        scored = [x for x in self._scored(results) if x[0] > float("-inf")]
        if scored:
            self._step(scored)
        if self.seeding and not self.seeds and self.best is not None:
            # every seed was scored: anneal from the best of them, at T0
            self.seeding = False
            self.current, self.f_cur, self.T, self.since_accept = self.best, self.f_best, self.t0, 0

    def _step(self, scored) -> None:
        f, c = max(scored, key=lambda x: x[0])
        if f > self.f_best:
            self.best, self.f_best = c, f
        if self.current is None or f > self.f_cur or self.rng.random() < math.exp((f - self.f_cur) / self.T):
            self.current, self.f_cur, self.since_accept = c, f, 0
        else:
            self.since_accept += 1
        self.T *= self.cooling
        if self.since_accept >= self.restart_after:
            self.current, self.f_cur, self.T, self.since_accept = self.best, self.f_best, self.t0, 0

    def _rescored(self, h: str, old: float, new: float) -> None:
        from .circuit import topology_hash
        if self.current is not None and topology_hash(self.current) == topology_hash(self.by_hash[h]):
            self.f_cur = new
        if new > self.f_best:
            self.best, self.f_best = self.by_hash[h], new


class GeneticProposer(_StructureSearch):
    """Steady-state elitist genetic algorithm over circuit structure. Random structures until the population
    holds pop_size scored members; then each child comes from two size-`tournament` tournaments, crossover with
    probability p_cross (else a copy of the first parent), and one structural mutation."""

    tag = "ga"

    def __init__(self, seed: int = 1, per_round: int = 3, pop_size: int = 12, tournament: int = 2,
                 p_cross: float = 0.7):
        super().__init__(seed, per_round)
        self.pop_size, self.tournament, self.p_cross = pop_size, tournament, p_cross
        self.pop: List[tuple] = []          # (fitness, circuit), best first

    def _parent(self) -> Circuit:
        return max(self.rng.sample(self.pop, min(self.tournament, len(self.pop))), key=lambda x: x[0])[1]

    def _child(self) -> Circuit:
        from .topo_ops import crossover, mutate_topology
        a = self._parent()
        if self.rng.random() < self.p_cross:
            a = crossover(a, self._parent(), self.rng)
        return mutate_topology(a, self.rng)

    def ask(self, messages, think: bool, max_tokens: Optional[int] = None, temperature: Optional[float] = None,
            timeout: Optional[float] = None) -> LLMReply:
        if len(self.pop) < self.pop_size or self.seeds:
            self.pending = [self._initial() for _ in range(self.per_round)]
        else:
            self.pending = [self._new(self._child, "ga offspring") for _ in range(self.per_round)]
        return _reply(self.pending)

    def tell(self, results: List[dict]) -> None:
        self.pop += [x for x in self._scored(results) if x[0] > float("-inf")]
        self.pop.sort(key=lambda x: -x[0])
        del self.pop[self.pop_size:]

    def _rescored(self, h: str, old: float, new: float) -> None:
        c = self.by_hash[h]
        if any(m is c for _, m in self.pop):
            self.pop = [(new if m is c else f, m) for f, m in self.pop]
        elif len(self.pop) < self.pop_size or new > self.pop[-1][0]:
            self.pop.append((new, c))
        self.pop.sort(key=lambda x: -x[0])
        del self.pop[self.pop_size:]


# ---------------------------------------------------------------- template-library baseline

def _bridge(top: str = "out", pzp: str = "pzp", store: bool = True) -> List[Component]:
    comps = [Component("D1", "D", (pzp, top), model="DSCH"),
             Component("D2", "D", ("pzn", top), model="DSCH"),
             Component("D3", "D", ("0", pzp), model="DSCH"),
             Component("D4", "D", ("0", "pzn"), model="DSCH")]
    if store:
        comps.append(Component("C1", "C", ("out", "0"), value=2.2e-6))
    return comps


def _sync(ton: float) -> Component:
    return Component("G1", "SYNC", (), ton=ton, phase=0.0, edges="both")


def _families(version: int = 1) -> List[Circuit]:
    fams = []
    fams.append(("FBR", _bridge()))
    fams.append(("doubler", [Component("D1", "D", ("0", "pzp"), model="DSCH"),
                             Component("D2", "D", ("pzp", "out"), model="DSCH"),
                             Component("C1", "C", ("pzn", "0"), value=1e-6),
                             Component("C2", "C", ("out", "0"), value=2.2e-6)]))
    fams.append(("P-SSHI", _bridge() + [Component("L1", "L", ("pzp", "n1"), value=4.7e-3),
                                        Component("S1", "S", ("n1", "pzn"), ctrl="G1"), _sync(34e-6)]))
    fams.append(("S-SSHI", [Component("L1", "L", ("pzp", "n1"), value=4.7e-3),
                            Component("S1", "S", ("n1", "n2"), ctrl="G1")]
                 + _bridge(pzp="n2") + [_sync(34e-6)]))
    if version == 1:
        # the original library, kept unchanged so benchmark 3's template arm stays reproducible. Its "SECE" is a
        # buck stage (switch from the rectified node, freewheel diode to ground: it cannot charge out above the
        # rectified voltage) and its "SSHC" one switch to one capacitor (charge sharing that never inverts the
        # piezo voltage: V+ = Vr Cp / (Cp + 2 C2)); template_v2 replaces both
        fams.append(("SECE", _bridge(top="nr", store=False) + [
            Component("C2", "C", ("nr", "0"), value=10e-9),
            Component("S1", "S", ("nr", "n1"), ctrl="G1"),
            Component("L1", "L", ("n1", "out"), value=4.7e-3),
            Component("D5", "D", ("0", "n1"), model="DSCH"),
            Component("C1", "C", ("out", "0"), value=2.2e-6), _sync(50e-6)]))
        fams.append(("SSHC", _bridge() + [Component("S1", "S", ("pzp", "n1"), ctrl="G1"),
                                          Component("C2", "C", ("n1", "pzn"), value=25e-9), _sync(34e-6)]))
    elif version == 2:
        # SECE (Lefeuvre et al.): at each voltage peak the switch grounds L1 behind the bridge, so the piezo
        # capacitance discharges into L1 for a quarter LC period, pi/2 sqrt(L1 Cp) (17 us at 4.7 mH, 25 nF); when
        # it opens, L1 flies back through D5 into out at whatever voltage out holds (a boost)
        fams.append(("SECE-boost", _bridge(top="nr", store=False) + [
            Component("L1", "L", ("nr", "n1"), value=4.7e-3),
            Component("S1", "S", ("n1", "0"), ctrl="G1"),
            Component("D5", "D", ("n1", "out"), model="DSCH"),
            Component("C1", "C", ("out", "0"), value=2.2e-6), _sync(17e-6)]))
        # one flying capacitor in an H-bridge of the four allowed switches, two controllers: at each peak G1
        # connects C2 across the piezo (charge sharing), then G2 connects it reversed. With beta = C2/Cp the steady
        # flip is V_after = -V (beta - 1) / (1 + beta + 2 beta^2): a true inversion for beta > 1 (about 9 % at
        # beta = 2.5). The multi-phase SSHC of Du & Seshia (with a shorting phase) needs a fifth switch.
        fams.append(("SSHC-flycap", _bridge() + [
            Component("S1", "S", ("pzp", "n1"), ctrl="G1"),
            Component("S2", "S", ("pzn", "n2"), ctrl="G1"),
            Component("C2", "C", ("n1", "n2"), value=62e-9),
            Component("S3", "S", ("pzp", "n2"), ctrl="G2"),
            Component("S4", "S", ("pzn", "n1"), ctrl="G2"),
            Component("G1", "SYNC", (), ton=2e-6, phase=0.0, edges="both"),
            Component("G2", "SYNC", (), ton=2e-6, phase=1e-3, edges="both")]))
    else:
        raise ValueError(f"template library version must be 1 or 2, got {version!r}")
    out = []
    for name, comps in fams:
        out.append(Circuit(name=name, components=comps, move="new_topology",
                           rationale=f"template: known {name} interface family"))
        zed = [Component(c.id, c.type, c.nodes, c.value, c.model, c.ctrl, c.ton, c.phase, c.edges) for c in comps]
        zed.append(Component("DZ", "D", ("0", "out"), model="DZ33"))
        out.append(Circuit(name=f"{name}+Z", components=zed, move="new_topology",
                           rationale=f"template: {name} with a 3.3 V zener clamp on out"))
    return out


def template_circuits(version: int = 1) -> List[Circuit]:
    """Twelve known interface families (six, each with and without a 3.3 V zener clamp on out). version 1 is
    benchmark 3's library (unchanged); version 2 replaces its buck "SECE" and non-inverting "SSHC" by a true
    boost SECE and a flying-capacitor SSHC (template_v2)."""
    return _families(version)


class TemplateProposer:
    """Stands in for the model with a fixed library of known interfaces, sent in a seed-dependent
    order; once it is exhausted it repeats the first one with done=true, so the search ends and the
    remaining budget sizes the structures."""

    def __init__(self, seed: int = 1, per_round: int = 3, version: int = 1):
        self.queue = template_circuits(version)
        random.Random(seed).shuffle(self.queue)
        self.per_round = per_round
        self.pos = 0

    def ask(self, messages, think: bool, max_tokens: Optional[int] = None, temperature: Optional[float] = None,
            timeout: Optional[float] = None) -> LLMReply:
        props = []
        if self.pos >= len(self.queue):
            d = to_dict(self.queue[0])
            d["done"] = True
            props.append(d)
        else:
            for c in self.queue[self.pos:self.pos + self.per_round]:
                props.append(to_dict(c))
            self.pos += len(props)
        return LLMReply(answer=json.dumps({"proposals": props}), seconds=0.0, prompt_tokens=0,
                        completion_tokens=0, reasoning_tokens=0, finish="stop")


class TemplateMultiStartProposer(TemplateProposer):
    """template_ms: the template library as a multi-start sizer that spends the whole budget. The twelve
    templates go first, exactly as TemplateProposer sends them; afterwards every round asks for per_round value
    restarts, round robin over the library in the same order: the template's structure with every R, C, L and
    switch on-time drawn log-uniformly within a factor `spread` of its nominal value (clamped to the allowed
    range; switch phases kept). Each restart is marked "restart": true, which the search (value_restarts) treats
    as a new start of a known structure - screen, evaluation and its own sizer - instead of a duplicate. It never
    says done, so the run stops only on the spec, the simulation budget or the wall clock."""

    value_restarts = True

    def __init__(self, seed: int = 1, per_round: int = 3, version: int = 1, spread: float = 10.0):
        super().__init__(seed, per_round, version)
        self.rng = random.Random(seed + 104729)
        self.spread = spread
        self.k = 0

    def _restart_circuit(self) -> Circuit:
        base = self.queue[self.k % len(self.queue)]
        self.k += 1
        comps = []
        for x in base.components:
            y = Component(x.id, x.type, x.nodes, x.value, x.model, x.ctrl, x.ton, x.phase, x.edges)
            if x.type in ("R", "C", "L"):
                lo, hi = LIMITS[x.type]
                y.value = _logu(self.rng, max(lo, x.value / self.spread), min(hi, x.value * self.spread))
            elif x.type == "SYNC":
                lo, hi = LIMITS["ton"]
                y.ton = _logu(self.rng, max(lo, x.ton / self.spread), min(hi, x.ton * self.spread))
            comps.append(y)
        return Circuit(name=f"{base.name} restart-{self.k:03d}", components=comps, move="new_topology",
                       rationale=f"template_ms: value restart {self.k} of {base.name} (log-uniform within "
                                 f"x/{self.spread:g} of the template values)")

    def ask(self, messages, think: bool, max_tokens: Optional[int] = None, temperature: Optional[float] = None,
            timeout: Optional[float] = None) -> LLMReply:
        if self.pos < len(self.queue):
            return super().ask(messages, think, max_tokens=max_tokens, temperature=temperature, timeout=timeout)
        props = []
        for _ in range(self.per_round):
            d = to_dict(self._restart_circuit())
            d["restart"] = True
            props.append(d)
        return LLMReply(answer=json.dumps({"proposals": props}), seconds=0.0, prompt_tokens=0,
                        completion_tokens=0, reasoning_tokens=0, finish="stop")


# ---------------------------------------------------------------- template-seeded classical structure search

class SeededAnnealingProposer(AnnealingProposer):
    """seeded_sa: AnnealingProposer whose first rounds send the twelve templates (in the template arm's order
    for the same seed) instead of random structures; once they are scored, the chain anneals from the best."""

    tag = "ssa"

    def __init__(self, seed: int = 1, per_round: int = 3, version: int = 1, **kw):
        super().__init__(seed, per_round, **kw)
        self._seed_with_templates(seed, version)


class SeededGeneticProposer(GeneticProposer):
    """seeded_ga: GeneticProposer whose initial population is the twelve templates (same order as the template
    arm) instead of random structures; random ones only fill places the templates could not take."""

    tag = "sga"

    def __init__(self, seed: int = 1, per_round: int = 3, version: int = 1, **kw):
        super().__init__(seed, per_round, **kw)
        self._seed_with_templates(seed, version)


# ---------------------------------------------------------------- one-shot LLM baseline

def _usable(props: Optional[list]) -> bool:
    """True if at least one proposal parses into a valid circuit (what search.py needs to skip its repair)."""
    from .circuit import CircuitError, parse_circuit
    for p in props or []:
        try:
            parse_circuit(p)
            return True
        except CircuitError:
            continue
    return False


class OneShotLLM:
    """One model call, no simulator feedback: the first ask() goes to `inner`; every later ask() answers
    with the frozen reply's proposals marked done=true (so they are duplicates, nothing new is simulated,
    the search ends and the remaining budget sizes what the call proposed). Later calls record no tokens.

    The one exception is the search's own round-1 syntax repair (search.py: a non-thinking retry that shows the
    model only its JSON/schema errors, no simulator result): if the first reply had no error but not a single
    valid design, the next ask() - that repair, think=False - is forwarded to `inner` once, exactly as in the
    full arm, and its reply is frozen instead. If the frozen reply has an error or no parseable proposals, it is
    returned again unchanged (the model is not retried again)."""

    def __init__(self, inner):
        self.inner = inner
        self.first: Optional[LLMReply] = None
        self.frozen: Optional[LLMReply] = None
        self.props: Optional[list] = None
        self.repaired = False

    def _forward(self, messages, think, max_tokens, temperature, timeout) -> LLMReply:
        r = self.inner.ask(messages, think, max_tokens=max_tokens, temperature=temperature, timeout=timeout)
        self.frozen = r
        self.props = None if r.error else proposals_from(r.answer)
        return r

    def ask(self, messages, think: bool, max_tokens: Optional[int] = None, temperature: Optional[float] = None,
            timeout: Optional[float] = None) -> LLMReply:
        if self.first is None:
            self.first = self._forward(messages, think, max_tokens, temperature, timeout)
            return self.first
        if not self.repaired:
            self.repaired = True                  # only the call right after the first can be the repair
            if not think and not self.first.error and not _usable(self.props):
                return self._forward(messages, think, max_tokens, temperature, timeout)
        if not self.props:
            return self.frozen
        props = []
        for p in self.props:
            d = dict(p)
            d["done"] = True
            props.append(d)
        return LLMReply(answer=json.dumps({"proposals": props}), seconds=0.0, prompt_tokens=0,
                        completion_tokens=0, reasoning_tokens=0, finish="stop")
