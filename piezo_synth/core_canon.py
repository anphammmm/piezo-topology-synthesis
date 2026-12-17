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

import copy
import hashlib
from collections import Counter
from typing import Dict, List, Optional, Tuple

from .circuit import RESERVED_NODES
from .evo_genome import Genome, Phase, genome_hash, structure_problems
from .spec import LIMITS

DUMMY_R_OHM = 5e6
MAX_LEAVES = 20000   # beyond this many tie-breaking branches, fall back to converged WL rendering (marked "wl-")


def _h(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()[:16]


def _incidences(g: Genome) -> Dict[str, List[Tuple[str, List[str]]]]:
    """node -> [(role, other nodes of that element)], for components, detectors and switch phase roles."""
    inc: Dict[str, List[Tuple[str, List[str]]]] = {}
    for x in g.components:
        polar = x.type in ("D", "S")
        for k, n in enumerate(x.nodes):
            role = f"{x.type}/{x.model if x.type == 'D' else ''}/{k if polar else '-'}"
            inc.setdefault(n, []).append((role, [o for j, o in enumerate(x.nodes) if j != k]))
    for d in g.detectors:
        for k, (n, o) in enumerate(((d.plus, d.minus), (d.minus, d.plus))):
            inc.setdefault(n, []).append((f"Z/{d.edge}/{d.hyst > 0}/{k}", [o]))
    if g.phases:
        nodes = sorted({n for x in g.components for n in x.nodes}
                       | {n for d in g.detectors for n in (d.plus, d.minus)})
        det_c = _refine({n: (n if n in RESERVED_NODES else "int") for n in nodes}, inc)
        det_sig = {d.id: f"Z({det_c[d.plus]}>{det_c[d.minus]},{d.edge},{'h' if d.hyst > 0 else ''})"
                   for d in g.detectors}
        by_id = {ph.id: ph for ph in g.phases}

        def ph_sig(ph: Phase, depth: int = 0) -> str:
            t = ph.trigger
            trig = (f"end[{ph_sig(by_id[t[4:]], depth + 1)}]"
                    if t.startswith("end:") and t[4:] in by_id and depth < len(by_id)
                    else det_sig.get(t, "?"))
            u = ""
            until = getattr(ph, "until", None)
            if until is not None:
                uk, ur = until.split(":", 1) if ":" in until else (until, "")
                u = f"/u:{uk}:{det_sig.get(ur, '?') if uk == 'det' else 'L'}"
            r = f"/r:{ph.repeat}" if getattr(ph, "repeat", 1) > 1 else ""
            return f"{trig}/{len(ph.switches)}/{ph.dur_kind}{u}{r}"

        sw_sigs = {ph.id: ph_sig(ph) for ph in g.phases}
        for x in g.components:
            if x.type == "S":
                tag = ",".join(sorted(sw_sigs[ph.id] for ph in g.phases if x.id in ph.switches))
                if tag:
                    for k, n in enumerate(x.nodes):
                        inc[n].append((f"Sph/{tag}/{k}", [o for j, o in enumerate(x.nodes) if j != k]))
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
        extra = ""
        if getattr(ph, "until", None) is not None:
            uk, ur = ph.until.split(":", 1)
            uref = comp.get(ur, ur) if uk == "zcs" else det.get(ur, ur)
            extra += f"/u:{uk}:{uref}"
        if getattr(ph, "repeat", 1) > 1:
            extra += f"/r:{ph.repeat}"
        return f"{trig}:{'+'.join(sorted(comp[s] for s in ph.switches))}/{ph.dur_kind}{lc}{extra}"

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
        return "wl-" + _h(_render(g, start))[:12]
    return _h(best[0])[:12]


def _clamp_val(ctype: str, val: float) -> float:
    lo, hi = LIMITS[ctype]
    return min(max(float(val), lo), hi)


def _remap_phase_refs(phases: List[Phase], old_id: str, new_id: str) -> None:
    for ph in phases:
        if ph.lc is not None:
            li, ci = ph.lc
            ph.lc = (new_id if li == old_id else li, new_id if ci == old_id else ci)
        if getattr(ph, "until", None) == f"zcs:{old_id}":
            ph.until = f"zcs:{new_id}"


def _phase_references_comp(phases: List[Phase], cid: str) -> bool:
    for ph in phases:
        if ph.lc is not None and cid in ph.lc:
            return True
        if getattr(ph, "until", None) == f"zcs:{cid}":
            return True
        if cid in ph.switches:
            return True
    return False


def _detector_nodes_preserved(before: Genome, after: Genome) -> bool:
    det_nodes = {n for d in after.detectors for n in (d.plus, d.minus)}
    if not det_nodes:
        return True
    before_nodes = {n for x in before.components for n in x.nodes}
    after_nodes = {n for x in after.components for n in x.nodes}
    return all((n not in before_nodes) or (n in after_nodes) for n in det_nodes)


def canonical_reduce(g: Genome) -> Genome:
    """Return a structurally reduced deep copy of g (never mutating g) that iteratively strips
    trivial fake-novelty bloat until fixed point:
    1. Removes shorted passive/diode self-loops (na == nb);
    2. Merges parallel passive components (R||R, C||C, L||L) and parallel identical diodes;
    3. Merges series passive components (R+R, C+C, L+L) across unmonitored internal degree-2 nodes;
    4. Removes dummy/bleed shunt resistors (R >= 5 MOhm) when structural validity and detector
       node connectivity are preserved."""
    cur = copy.deepcopy(g)
    while True:
        changed = False

        # 1. Remove shorted passive/diode self-loops (na == nb)
        for idx, x in enumerate(cur.components):
            if x.type in ("R", "C", "L", "D") and len(x.nodes) == 2 and x.nodes[0] == x.nodes[1]:
                cand = copy.deepcopy(cur)
                if _phase_references_comp(cand.phases, x.id):
                    alt = next((c.id for k, c in enumerate(cand.components) if k != idx and c.type == x.type), None)
                    if alt is None:
                        continue
                    _remap_phase_refs(cand.phases, x.id, alt)
                del cand.components[idx]
                if _detector_nodes_preserved(cur, cand):
                    cur = cand
                    changed = True
                    break
        if changed:
            continue

        # 2. Merge parallel passives (R, C, L) and parallel identical diodes (D with same (na, nb, model))
        groups: Dict[tuple, List[int]] = {}
        for idx, x in enumerate(cur.components):
            if len(x.nodes) != 2 or x.nodes[0] == x.nodes[1]:
                continue
            if x.type in ("R", "C", "L"):
                key = (x.type, tuple(sorted(x.nodes)))
            elif x.type == "D":
                key = ("D", x.nodes[0], x.nodes[1], x.model)
            else:
                continue
            groups.setdefault(key, []).append(idx)
        for indices in groups.values():
            if len(indices) < 2:
                continue
            i1, i2 = indices[0], indices[1]
            cand = copy.deepcopy(cur)
            c1, c2 = cand.components[i1], cand.components[i2]
            if c1.type == "C":
                v_eq = float(c1.value or 0.0) + float(c2.value or 0.0)
                c1.value = _clamp_val("C", v_eq)
            elif c1.type in ("R", "L"):
                v1, v2 = float(c1.value or 0.0), float(c2.value or 0.0)
                v_eq = (v1 * v2) / (v1 + v2) if (v1 > 0.0 and v2 > 0.0) else 0.0
                c1.value = _clamp_val(c1.type, v_eq)
            _remap_phase_refs(cand.phases, c2.id, c1.id)
            del cand.components[i2]
            if not structure_problems(cand) and _detector_nodes_preserved(cur, cand):
                cur = cand
                changed = True
                break
        if changed:
            continue

        # 3. Merge series passives (R+R, C+C, L+L) sharing an unmonitored internal degree-2 node
        det_nodes = {n for d in cur.detectors for n in (d.plus, d.minus)}
        deg = Counter(n for x in cur.components for n in x.nodes)
        for mid in sorted(deg):
            if mid in RESERVED_NODES or mid in det_nodes or deg[mid] != 2:
                continue
            inc = [idx for idx, x in enumerate(cur.components) if mid in x.nodes]
            if len(inc) != 2:
                continue
            i1, i2 = inc
            x1, x2 = cur.components[i1], cur.components[i2]
            if x1.type != x2.type or x1.type not in ("R", "C", "L"):
                continue
            if len(x1.nodes) != 2 or len(x2.nodes) != 2:
                continue
            o1 = x1.nodes[1] if x1.nodes[0] == mid else x1.nodes[0]
            o2 = x2.nodes[1] if x2.nodes[0] == mid else x2.nodes[0]
            if o1 == o2:
                if not _phase_references_comp(cur.phases, x1.id) and not _phase_references_comp(cur.phases, x2.id):
                    cand = copy.deepcopy(cur)
                    cand.components = [c for k, c in enumerate(cand.components) if k not in (i1, i2)]
                    if not structure_problems(cand) and _detector_nodes_preserved(cur, cand):
                        cur = cand
                        changed = True
                        break
                continue
            cand = copy.deepcopy(cur)
            c1, c2 = cand.components[i1], cand.components[i2]
            if c1.type in ("R", "L"):
                v_eq = float(c1.value or 0.0) + float(c2.value or 0.0)
            else:
                v1, v2 = float(c1.value or 0.0), float(c2.value or 0.0)
                v_eq = (v1 * v2) / (v1 + v2) if (v1 > 0.0 and v2 > 0.0) else 0.0
            c1.nodes = (o1, o2)
            c1.value = _clamp_val(c1.type, v_eq)
            _remap_phase_refs(cand.phases, c2.id, c1.id)
            del cand.components[i2]
            if not structure_problems(cand) and _detector_nodes_preserved(cur, cand):
                cur = cand
                changed = True
                break
        if changed:
            continue

        # 4. Strip high-value dummy/bleed shunt resistors (R >= 5 MOhm) when structure stays valid
        det_internal = {n for d in cur.detectors for n in (d.plus, d.minus) if n not in RESERVED_NODES}
        dummy_rs = sorted(
            (idx for idx, x in enumerate(cur.components)
             if x.type == "R" and x.value is not None and x.value >= DUMMY_R_OHM
             and not any(n in det_internal for n in x.nodes)),
            key=lambda idx: (-float(cur.components[idx].value), tuple(sorted(cur.components[idx].nodes)),
                             cur.components[idx].id),
        )
        for idx in dummy_rs:
            cand = copy.deepcopy(cur)
            del cand.components[idx]
            if not structure_problems(cand) and _detector_nodes_preserved(cur, cand):
                cur = cand
                changed = True
                break
        if not changed:
            break
    return cur


def reduced_core_hash(g: Genome) -> str:
    """Canonical structure hash after bloat-stripping reduction."""
    return core_hash(canonical_reduce(g))


def motif_signature(g: Genome) -> str:
    """Compact human- and LLM-readable canonical topology signature computed on canonical_reduce(g),
    e.g. '4D(DACT)+1L+2S | 2Z | 2PH[Z->2S/lc] #a1b2c3d4e5f6'."""
    rg = canonical_reduce(g)
    rh = core_hash(rg)

    parts: List[str] = []
    diodes = [x for x in rg.components if x.type == "D"]
    if diodes:
        m_counts = Counter(x.model or "?" for x in diodes)
        if len(m_counts) == 1:
            model = next(iter(m_counts))
            parts.append(f"{len(diodes)}D({model})")
        else:
            inner = ",".join(f"{cnt}{m}" for m, cnt in sorted(m_counts.items()))
            parts.append(f"{len(diodes)}D({inner})")
    for t in ("L", "C", "S", "R"):
        cnt = sum(1 for x in rg.components if x.type == t)
        if cnt:
            parts.append(f"{cnt}{t}")
    comp_seg = "+".join(parts) or "0C"

    n_z = len(rg.detectors)
    n_h = sum(1 for d in rg.detectors if d.hyst > 0)
    det_seg = f"{n_z}Z({n_h}h)" if n_h else f"{n_z}Z"

    if not rg.phases:
        ph_seg = "0PH"
    else:
        pats: List[str] = []
        for ph in rg.phases:
            trig = "end" if ph.trigger.startswith("end:") else "Z"
            extra = ""
            if getattr(ph, "until", None):
                extra += f"/{ph.until.split(':', 1)[0]}"
            if getattr(ph, "repeat", 1) > 1:
                extra += f"*r{ph.repeat}"
            pats.append(f"{trig}->{len(ph.switches)}S/{ph.dur_kind}{extra}")
        p_counts = Counter(pats)
        if len(p_counts) == 1:
            ph_seg = f"{len(rg.phases)}PH[{next(iter(p_counts))}]"
        else:
            body = ",".join(
                f"{cnt}x({p})" if cnt > 1 else p
                for p, cnt in sorted(p_counts.items())
            )
            ph_seg = f"{len(rg.phases)}PH[{body}]"

    return f"{comp_seg} | {det_seg} | {ph_seg} #{rh}"
