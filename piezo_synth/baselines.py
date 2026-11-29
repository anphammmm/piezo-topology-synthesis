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


def _families() -> List[Circuit]:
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
    fams.append(("SECE", _bridge(top="nr", store=False) + [
        Component("C2", "C", ("nr", "0"), value=10e-9),
        Component("S1", "S", ("nr", "n1"), ctrl="G1"),
        Component("L1", "L", ("n1", "out"), value=4.7e-3),
        Component("D5", "D", ("0", "n1"), model="DSCH"),
        Component("C1", "C", ("out", "0"), value=2.2e-6), _sync(50e-6)]))
    fams.append(("SSHC", _bridge() + [Component("S1", "S", ("pzp", "n1"), ctrl="G1"),
                                      Component("C2", "C", ("n1", "pzn"), value=25e-9), _sync(34e-6)]))
    out = []
    for name, comps in fams:
        out.append(Circuit(name=name, components=comps, move="new_topology",
                           rationale=f"template: known {name} interface family"))
        zed = [Component(c.id, c.type, c.nodes, c.value, c.model, c.ctrl, c.ton, c.phase, c.edges) for c in comps]
        zed.append(Component("DZ", "D", ("0", "out"), model="DZ33"))
        out.append(Circuit(name=f"{name}+Z", components=zed, move="new_topology",
                           rationale=f"template: {name} with a 3.3 V zener clamp on out"))
    return out


def template_circuits() -> List[Circuit]:
    """Twelve known interface families (six, each with and without a 3.3 V zener clamp on out)."""
    return _families()


class TemplateProposer:
    """Stands in for the model with a fixed library of known interfaces, sent in a seed-dependent
    order; once it is exhausted it repeats the first one with done=true, so the search ends and the
    remaining budget sizes the structures."""

    def __init__(self, seed: int = 1, per_round: int = 3):
        self.queue = template_circuits()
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


# ---------------------------------------------------------------- one-shot LLM baseline

class OneShotLLM:
    """One model call, no simulator feedback: the first ask() goes to `inner`; every later ask() answers
    with the first reply's proposals marked done=true (so they are duplicates, nothing new is simulated,
    the search ends and the remaining budget sizes what the first call proposed). Later calls never reach
    `inner` and record no tokens. If the first reply has an error or no parseable proposals, it is
    returned again unchanged (the model is not retried)."""

    def __init__(self, inner):
        self.inner = inner
        self.first: Optional[LLMReply] = None
        self.props: Optional[list] = None

    def ask(self, messages, think: bool, max_tokens: Optional[int] = None, temperature: Optional[float] = None,
            timeout: Optional[float] = None) -> LLMReply:
        if self.first is None:
            self.first = self.inner.ask(messages, think, max_tokens=max_tokens, temperature=temperature,
                                        timeout=timeout)
            self.props = None if self.first.error else proposals_from(self.first.answer)
            return self.first
        if not self.props:
            return self.first
        props = []
        for p in self.props:
            d = dict(p)
            d["done"] = True
            props.append(d)
        return LLMReply(answer=json.dumps({"proposals": props}), seconds=0.0, prompt_tokens=0,
                        completion_tokens=0, reasoning_tokens=0, finish="stop")
