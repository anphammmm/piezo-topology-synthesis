"""A structure hash for the core model's data that names and orders cannot change, symmetric circuits included.

genome_hash (evo_genome) canonicalises by colour refinement and breaks ties between nodes that refinement cannot
tell apart by their names; in a symmetric circuit (the SSHC's switch pairs, for example) two writings of one
circuit can then hash differently. core_hash adds individualisation: when a class of internal nodes stays tied,
each member is tried as the first, refinement runs again, and the smallest rendering wins. The evolution keeps
genome_hash; this hash is only used to deduplicate and split the training data.

Structure means: component types, diode models, which pin of a diode or switch is where (a switch's body diode
makes its orientation count), detectors (nodes, edge, hysteresis or not), and the phase program (trigger,
switches closed, duration kind, LC pair). Values and durations do not count."""
from __future__ import annotations

import hashlib
from typing import Dict, List, Optional, Tuple

from .circuit import RESERVED_NODES
from .evo_genome import Genome, genome_hash

MAX_LEAVES = 20000   # beyond this many tie-breaking branches, fall back to genome_hash (marked "wl-")


def _h(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()[:16]


def _incidences(g: Genome) -> Dict[str, List[Tuple[str, List[str]]]]:
    """node -> [(role, other nodes of that element)], for components and detectors."""
    inc: Dict[str, List[Tuple[str, List[str]]]] = {}
    for x in g.components:
        polar = x.type in ("D", "S")
        for k, n in enumerate(x.nodes):
            role = f"{x.type}/{x.model if x.type == 'D' else ''}/{k if polar else '-'}"
            inc.setdefault(n, []).append((role, [o for j, o in enumerate(x.nodes) if j != k]))
    for d in g.detectors:
        for k, (n, o) in enumerate(((d.plus, d.minus), (d.minus, d.plus))):
            inc.setdefault(n, []).append((f"Z/{d.edge}/{d.hyst > 0}/{k}", [o]))
    return inc


def _refine(colors: Dict[str, str], inc) -> Dict[str, str]:
    while True:
        new = {n: c if n in RESERVED_NODES else
               _h(c + "|" + ";".join(sorted(f"{r}:{','.join(colors[o] for o in others)}" for r, others in inc.get(n, []))))
               for n, c in colors.items()}
        if len(set(new.values())) == len(set(colors.values())):
            return new
        colors = new


def _render(g: Genome, colors: Dict[str, str]) -> str:
    rank = {c: k for k, c in enumerate(sorted({colors[n] for n in colors if n not in RESERVED_NODES}))}
    node = lambda n: n if n in RESERVED_NODES else f"n{rank[colors[n]]}"
    comp = {}
    for x in g.components:
        pins = [node(n) for n in x.nodes]
        if x.type not in ("D", "S"):
            pins.sort()
        comp[x.id] = f"{x.type}{'.' + x.model if x.type == 'D' else ''}({','.join(pins)})"
    det = {d.id: f"Z({node(d.plus)}>{node(d.minus)},{d.edge},{'h' if d.hyst > 0 else ''})" for d in g.detectors}
    by_id = {ph.id: ph for ph in g.phases}

    def phase(ph, depth=0) -> str:
        t = ph.trigger
        trig = f"end[{phase(by_id[t[4:]], depth + 1)}]" if t.startswith("end:") and depth < len(by_id) else det.get(t, t)
        lc = "" if ph.lc is None else f"/{comp.get(ph.lc[0], ph.lc[0])}*{comp.get(ph.lc[1], ph.lc[1])}"
        return f"{trig}:{'+'.join(sorted(comp[s] for s in ph.switches))}/{ph.dur_kind}{lc}"

    return "|".join([";".join(sorted(comp.values())), ";".join(sorted(det.values())),
                     ";".join(sorted(phase(ph) for ph in g.phases))])


def core_hash(g: Genome) -> str:
    inc = _incidences(g)
    nodes = sorted({n for x in g.components for n in x.nodes} | {n for d in g.detectors for n in (d.plus, d.minus)})
    start = _refine({n: (n if n in RESERVED_NODES else "int") for n in nodes}, inc)
    best: List[Optional[str]] = [None]
    leaves = [0]

    def search(colors: Dict[str, str]) -> bool:
        groups: Dict[str, List[str]] = {}
        for n in nodes:
            if n not in RESERVED_NODES:
                groups.setdefault(colors[n], []).append(n)
        tied = sorted((c for c, ns in groups.items() if len(ns) > 1), key=lambda c: (len(groups[c]), c))
        if not tied:
            leaves[0] += 1
            r = _render(g, colors)
            if best[0] is None or r < best[0]:
                best[0] = r
            return leaves[0] <= MAX_LEAVES
        for v in groups[tied[0]]:
            c2 = dict(colors)
            c2[v] = _h(c2[v] + "*")
            if not search(_refine(c2, inc)):
                return False
        return True

    if not search(start):
        return "wl-" + genome_hash(g)
    return _h(best[0])[:12]
