"""Edit operators on circuit structure for the model-free search baselines (simulated annealing, genetic
algorithm in baselines.py). Every operator returns a valid circuit whose structure (topology_hash) differs
from its input: value changes alone are the sizer's job, and the search does not simulate a structure twice.
"""
from __future__ import annotations

import copy
import random
from typing import Callable, Dict, List, Optional

from .baselines import TYPE_WEIGHTS, _logu, random_circuit
from .circuit import (DIODE_MODELS, EDGES, RESERVED_NODES, TWO_TERMINAL, Circuit, Component, topology_hash,
                      validate)
from .spec import LIMITS

OPERATORS = ("add", "remove", "rewire", "retype", "diode_model", "series_split", "flip")
PASSIVE = ("R", "C", "L")


def _nodes(comps: List[Component]) -> List[str]:
    found = {n for x in comps if x.type in TWO_TERMINAL for n in x.nodes}
    return sorted(found | set(RESERVED_NODES))


def _fresh(comps: List[Component]) -> str:
    used = set(_nodes(comps))
    k = 1
    while f"n{k}" in used:
        k += 1
    return f"n{k}"


def _n_switches(comps: List[Component]) -> int:
    return sum(x.type == "S" for x in comps)


def _part(t: str, a: str, b: str, rng: random.Random) -> Component:
    if t in PASSIVE:
        return Component("X", t, (a, b), value=_logu(rng, *LIMITS[t]))
    if t == "D":
        return Component("X", t, (a, b), model=rng.choice(DIODE_MODELS))
    return Component("X", "S", (a, b), ctrl="G1")


def _pick_type(comps: List[Component], rng: random.Random) -> str:
    t = rng.choices(list(TYPE_WEIGHTS), weights=list(TYPE_WEIGHTS.values()))[0]
    return "D" if t == "S" and _n_switches(comps) >= LIMITS["max_switches"] else t


def _sync(rng: random.Random, donor: Optional[Component] = None) -> Component:
    if donor is not None:
        s = copy.deepcopy(donor)
        s.id = "G1"
        return s
    return Component("G1", "SYNC", (), ton=_logu(rng, *LIMITS["ton"]), phase=rng.uniform(*LIMITS["phase"]),
                     edges=rng.choice(EDGES))


def _finish(comps: List[Component], rng: random.Random, donor: Optional[Component] = None) -> List[Component]:
    """One SYNC (named G1) exactly when there are switches; ids renumbered per type; switches point at G1."""
    parts = [copy.deepcopy(x) for x in comps if x.type != "SYNC"]
    syncs = [x for x in comps if x.type == "SYNC"]
    count: Dict[str, int] = {}
    for x in parts:
        count[x.type] = count.get(x.type, 0) + 1
        x.id = f"{x.type}{count[x.type]}"
        if x.type == "S":
            x.ctrl = "G1"
    if any(x.type == "S" for x in parts):
        parts.append(_sync(rng, syncs[0] if syncs else donor))
    return parts


def _two_terminal(comps: List[Component]) -> List[int]:
    return [i for i, x in enumerate(comps) if x.type in TWO_TERMINAL]


# ---------------------------------------------------------------- operators (None: not applicable here)

def _add(comps, rng):
    nodes = _nodes(comps)
    a, b = rng.sample(nodes, 2)
    return comps + [_part(_pick_type(comps, rng), a, b, rng)]


def _remove(comps, rng):
    idx = _two_terminal(comps)
    if len(idx) < 2:
        return None
    i = rng.choice(idx)
    return comps[:i] + comps[i + 1:]


def _rewire(comps, rng):
    idx = _two_terminal(comps)
    if not idx:
        return None
    out = copy.deepcopy(comps)
    x = out[rng.choice(idx)]
    k = rng.randrange(2)
    other = x.nodes[1 - k]
    choices = [n for n in _nodes(out) if n not in x.nodes and n != other]
    if not choices:
        return None
    nodes = list(x.nodes)
    nodes[k] = rng.choice(choices)
    x.nodes = tuple(nodes)
    return out


def _retype(comps, rng):
    idx = [i for i, x in enumerate(comps) if x.type in PASSIVE]
    if not idx:
        return None
    out = copy.deepcopy(comps)
    i = rng.choice(idx)
    t = rng.choice([p for p in PASSIVE if p != out[i].type])
    out[i] = Component("X", t, out[i].nodes, value=_logu(rng, *LIMITS[t]))
    return out


def _diode_model(comps, rng):
    idx = [i for i, x in enumerate(comps) if x.type == "D" or x.type == "SYNC"]
    if not idx:
        return None
    out = copy.deepcopy(comps)
    x = out[rng.choice(idx)]
    if x.type == "D":
        x.model = rng.choice([m for m in DIODE_MODELS if m != x.model])
    else:
        x.edges = rng.choice([e for e in EDGES if e != (x.edges or "both")])
    return out


def _series_split(comps, rng):
    idx = _two_terminal(comps)
    if not idx:
        return None
    out = copy.deepcopy(comps)
    x = out[rng.choice(idx)]
    m = _fresh(out)
    a, b = x.nodes
    x.nodes = (a, m)
    return out + [_part(_pick_type(out, rng), m, b, rng)]


def _flip(comps, rng):
    idx = [i for i, x in enumerate(comps) if x.type == "D"]
    if not idx:
        return None
    out = copy.deepcopy(comps)
    x = out[rng.choice(idx)]
    x.nodes = (x.nodes[1], x.nodes[0])
    return out


_OPS: Dict[str, Callable] = {"add": _add, "remove": _remove, "rewire": _rewire, "retype": _retype,
                             "diode_model": _diode_model, "series_split": _series_split, "flip": _flip}


def _circuit(comps: List[Component], name: str, rationale: str) -> Circuit:
    return Circuit(name=name, components=comps, move="new_topology", rationale=rationale)


def mutate_topology(c: Circuit, rng: random.Random, max_tries: int = 200) -> Circuit:
    """One structural edit of c: valid, and with a topology_hash different from c's."""
    h0 = topology_hash(c)
    for _ in range(max_tries):
        op = rng.choice(OPERATORS)
        comps = _OPS[op](list(c.components), rng)
        if comps is None:
            continue
        donor = next((x for x in c.components if x.type == "SYNC"), None)
        new = _circuit(_finish(comps, rng, donor), c.name, f"mutation: {op}")
        if not validate(new) and topology_hash(new) != h0:
            return new
    while True:                         # nothing worked from here: jump to a fresh random structure
        new = random_circuit(rng)
        if topology_hash(new) != h0:
            new.name, new.rationale = c.name, "mutation: restart"
            return new


def _prune(comps: List[Component]) -> List[Component]:
    """Drop two-terminal parts on a dangling internal node until none is left."""
    comps = list(comps)
    while True:
        deg: Dict[str, int] = {}
        for x in comps:
            if x.type in TWO_TERMINAL:
                for n in x.nodes:
                    deg[n] = deg.get(n, 0) + 1
        bad = [x for x in comps if x.type in TWO_TERMINAL
               and any(n not in RESERVED_NODES and deg[n] < 2 for n in x.nodes)]
        if not bad:
            return comps
        comps = [x for x in comps if x not in bad]


def crossover(a: Circuit, b: Circuit, rng: random.Random, max_tries: int = 200) -> Circuit:
    """A child with parts of both parents: a random half of a's parts and of b's parts (b's internal nodes either
    renamed apart or merged onto a's), dangling parts pruned. Falls back to mutating a."""
    pa = [x for x in a.components if x.type in TWO_TERMINAL]
    pb = [x for x in b.components if x.type in TWO_TERMINAL]
    donor = next((x for x in a.components + b.components if x.type == "SYNC"), None)
    for _ in range(max_tries):
        keep_a = [copy.deepcopy(x) for x in pa if rng.random() < 0.5]
        internal_a = [n for n in _nodes(keep_a) if n not in RESERVED_NODES]
        rename: Dict[str, str] = {}
        taken = set(_nodes(keep_a))
        for n in sorted({n for x in pb for n in x.nodes if n not in RESERVED_NODES}):
            if internal_a and rng.random() < 0.5:
                rename[n] = rng.choice(internal_a)
            else:
                k = 1
                while f"n{k}" in taken:
                    k += 1
                rename[n] = f"n{k}"
                taken.add(rename[n])
        keep_b = []
        for x in pb:
            if rng.random() < 0.5:
                y = copy.deepcopy(x)
                y.nodes = tuple(rename.get(n, n) for n in y.nodes)
                if y.nodes[0] != y.nodes[1]:
                    keep_b.append(y)
        if not keep_a or not keep_b:
            continue
        comps = _prune(keep_a + keep_b)
        while _n_switches(comps) > LIMITS["max_switches"]:
            i = max(i for i, x in enumerate(comps) if x.type == "S")
            comps = _prune(comps[:i] + comps[i + 1:])
        child = _circuit(_finish(comps, rng, donor), a.name, "crossover")
        if not validate(child):
            return child
    return mutate_topology(a, rng)
