"""A circuit plus its switching program: the unit the evolutionary search mutates and sizes.

The program replaces the ideal SYNC controller of the main pipeline with hardware a chip would have:
comparators (detectors) that fire when V(plus)-V(minus) crosses zero on a chosen edge, and one-shot
phases that close a set of switches for a fixed time, either absolute or a factor of the LC
half-period pi*sqrt(L*C). A phase starts on a detector edge or at the end of another phase."""
import copy
import hashlib
import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from . import circuit
from .circuit import CircuitError, Component, parse_value
from .evo_arena import ClassLimits
from .spec import LIMITS

TYPES = ("R", "C", "L", "D", "S")
VALUED = ("R", "C", "L")
EDGES = ("rise", "fall")
DUR_KINDS = ("abs", "lc")
DUR_LIMITS = {"abs": (1e-8, 1e-3), "lc": (0.05, 4.0)}
MAX_DETECTORS = 4
# Genome size caps, above the main pipeline's LIMITS["max_components"] so that an 8-capacitor SSHC (4 bridge
# diodes, 8 capacitors, 66 switches, 34 phases) can be written; the class limits of an arena are the real bound.
# The trained core model keeps its own smaller caps (core_tokens.CORE_MAX_PHASES, MAX_DEV).
MAX_COMPONENTS = 80
MAX_PHASES = 34
MAX_HYST = 0.5     # V, comparator hysteresis
HYST_LIMITS = (0.005, MAX_HYST)   # sizing range of a detector that has hysteresis
CP_REF = "Cp"     # the piezo's own capacitance, usable in an "lc" duration
# DACT: active diode (a comparator-driven switch, near-zero drop); each one costs a detector's quiescent power
DIODE_MODELS = circuit.DIODE_MODELS + ("DACT",)


@dataclass
class Detector:
    id: str
    plus: str
    minus: str
    edge: str
    hyst: float = 0.0   # comparator hysteresis (V): fires above offset + hyst/2, releases below offset - hyst/2


@dataclass
class Phase:
    id: str
    trigger: str
    switches: List[str]
    dur_kind: str
    dur: float
    lc: Optional[Tuple[str, str]] = None


@dataclass
class Genome:
    name: str
    components: List[Component]
    detectors: List[Detector] = field(default_factory=list)
    phases: List[Phase] = field(default_factory=list)
    notes: str = ""


def hidden_node(n: str) -> bool:
    """Nodes inside the piezo model (pz* other than its terminals) and harness nodes (evo*)."""
    return (n.startswith("pz") and n not in ("pzp", "pzn")) or n.startswith("evo")


# ---------------------------------------------------------------- parsing

def parse_genome(obj: dict) -> Genome:
    """Build a Genome from the model's JSON; raise CircuitError listing every structural problem
    (class limits are checked separately by validate_genome)."""
    if not isinstance(obj, dict):
        raise CircuitError(["the reply is not a JSON object"])
    problems: List[str] = []
    comps_in = obj.get("components")
    if not isinstance(comps_in, list) or not comps_in:
        raise CircuitError(["'components' must be a non-empty list"])
    comps: List[Component] = []
    for k, raw in enumerate(comps_in):
        if not isinstance(raw, dict):
            problems.append(f"component #{k + 1} is not an object")
            continue
        cid = str(raw.get("id", f"#{k + 1}"))
        ctype = str(raw.get("type", "")).upper()
        if ctype == "SYNC":
            problems.append(f"{cid}: type SYNC is not allowed here (an ideal controller); drive switches "
                            f"with 'detectors' and 'phases'")
            continue
        nodes = raw.get("nodes", [])
        if not isinstance(nodes, list):
            problems.append(f"{cid}: 'nodes' must be a list")
            nodes = []
        value = None
        if raw.get("value") is not None:
            value = parse_value(raw["value"])
            if value is None:
                problems.append(f"{cid}: value={raw['value']!r} is not a number")
        comps.append(Component(id=cid, type=ctype, nodes=tuple(str(n) for n in nodes), value=value,
                               model=(str(raw["model"]).upper() if raw.get("model") else None)))
    dets: List[Detector] = []
    for k, raw in enumerate(_list(obj, "detectors", problems)):
        if not isinstance(raw, dict):
            problems.append(f"detector #{k + 1} is not an object")
            continue
        did = str(raw.get("id", f"#{k + 1}"))
        try:
            hyst = float(raw.get("hyst", 0.0) or 0.0)
        except (TypeError, ValueError):
            hyst = math.nan
        if not 0.0 <= hyst <= MAX_HYST:   # also NaN
            problems.append(f"{did}: hyst must be a number of volts in 0-{MAX_HYST:g}")
            hyst = 0.0
        dets.append(Detector(id=did, plus=str(raw.get("plus", "")), minus=str(raw.get("minus", "")),
                             edge=str(raw.get("edge", "")).lower(), hyst=hyst))
    phases: List[Phase] = []
    for k, raw in enumerate(_list(obj, "phases", problems)):
        if not isinstance(raw, dict):
            problems.append(f"phase #{k + 1} is not an object")
            continue
        pid = str(raw.get("id", f"#{k + 1}"))
        sw = raw.get("switches", [])
        if not isinstance(sw, list):
            problems.append(f"{pid}: 'switches' must be a list")
            sw = []
        dur = parse_value(raw.get("dur"))
        if dur is None:
            problems.append(f"{pid}: dur={raw.get('dur')!r} is not a number")
            dur = float("nan")
        lc = raw.get("lc")
        if lc is not None:
            if isinstance(lc, list) and len(lc) == 2:
                lc = (str(lc[0]), str(lc[1]))
            else:
                problems.append(f"{pid}: 'lc' must be [inductor id, capacitor id or \"Cp\"]")
                lc = None
        phases.append(Phase(id=pid, trigger=str(raw.get("trigger", "")), switches=[str(s) for s in sw],
                            dur_kind=str(raw.get("dur_kind", "")).lower(), dur=dur, lc=lc))
    g = Genome(name=str(obj.get("name", "unnamed"))[:80], components=comps, detectors=dets,
               phases=phases, notes=str(obj.get("notes", "")))
    problems += structure_problems(g)
    if problems:
        raise CircuitError(problems)
    return g


def _list(obj: dict, key: str, problems: List[str]) -> list:
    v = obj.get(key, [])
    if v is None:
        return []
    if not isinstance(v, list):
        problems.append(f"'{key}' must be a list")
        return []
    return v


# ---------------------------------------------------------------- validation

def structure_problems(g: Genome) -> List[str]:
    p: List[str] = []
    ids = [x.id for x in g.components] + [d.id for d in g.detectors] + [ph.id for ph in g.phases]
    low = [i.lower() for i in ids]   # LTspice ignores case: S1 and s1 would be one element
    for dup in sorted({i for i in ids if low.count(i.lower()) > 1}):
        p.append(f"{dup}: duplicate id (ids are compared ignoring case)")
    for i in ids:
        if not circuit._ID_RE.match(i):
            p.append(f"{i}: id must be a letter followed by up to 7 letters/digits/_")
    by_id = {x.id: x for x in g.components}
    for x in g.components:
        if x.type not in TYPES:
            p.append(f"{x.id}: type {x.type!r} is not allowed (use {', '.join(TYPES)})")
            continue
        if len(x.nodes) != 2:
            p.append(f"{x.id}: needs exactly 2 nodes, got {len(x.nodes)}")
        elif x.nodes[0] == x.nodes[1]:
            p.append(f"{x.id}: both terminals on node {x.nodes[0]}")
        for n in x.nodes:
            p += _node_problems(x.id, n)
        if x.type in VALUED:
            lo, hi = LIMITS[x.type]
            if x.value is None or not lo <= x.value <= hi:
                p.append(f"{x.id}: value {x.value} outside [{lo:g}, {hi:g}]")
        if x.type == "D" and x.model not in DIODE_MODELS:
            p.append(f"{x.id}: diode model must be one of {', '.join(DIODE_MODELS)}")
    if len(g.components) > MAX_COMPONENTS:
        p.append(f"{len(g.components)} components; at most {MAX_COMPONENTS} allowed")
    # connectivity, as in the main pipeline
    count: Dict[str, int] = dict(circuit.HARNESS_CONNECTIONS)
    for x in g.components:
        if x.type in TYPES and len(x.nodes) == 2:
            for n in x.nodes:
                count[n] = count.get(n, 0) + 1
    for r in ("pzp", "pzn", "out"):
        if count.get(r, 0) <= circuit.HARNESS_CONNECTIONS[r]:
            p.append(f"node {r} is not connected to any component")
    for n, k in sorted(count.items()):
        if n not in circuit.RESERVED_NODES and k < 2:
            p.append(f"node {n} has only one connection (dangling)")
    two = [x for x in g.components if x.type in TYPES and len(x.nodes) == 2]
    if not circuit._connected(circuit.Circuit(name=g.name, components=two), "out", "pzp"):
        p.append("node out is not connected to the piezo (pzp) through the circuit")
    # detectors
    nodes = set(circuit.RESERVED_NODES) | {n for x in g.components for n in x.nodes}
    det_ids = {d.id for d in g.detectors}
    for d in g.detectors:
        for n in (d.plus, d.minus):
            if hidden_node(n):
                p.append(f"{d.id}: node {n!r} is inside the piezo model or harness and cannot be sensed")
            elif n not in nodes:
                p.append(f"{d.id}: node {n!r} is not a node of the circuit")
        if d.plus == d.minus:
            p.append(f"{d.id}: plus and minus are the same node")
        if d.edge not in EDGES:
            p.append(f"{d.id}: edge must be one of {', '.join(EDGES)}")
    if len(g.detectors) > MAX_DETECTORS:
        p.append(f"{len(g.detectors)} detectors; at most {MAX_DETECTORS} allowed")
    # phases
    phase_ids = {ph.id for ph in g.phases}
    switches = {x.id for x in g.components if x.type == "S"}
    used_sw, used_det = set(), set()
    for ph in g.phases:
        t = ph.trigger
        if t in det_ids:
            used_det.add(t)
        elif t.startswith("end:") and t[4:] in phase_ids and t[4:] != ph.id:
            pass
        else:
            p.append(f"{ph.id}: trigger {t!r} must be a detector id or \"end:<another phase id>\"")
        for s in ph.switches:
            if s not in switches:
                p.append(f"{ph.id}: {s} is not a switch (type S) of the circuit")
            used_sw.add(s)
        if ph.dur_kind not in DUR_KINDS:
            p.append(f"{ph.id}: dur_kind must be one of {', '.join(DUR_KINDS)}")
        else:
            lo, hi = DUR_LIMITS[ph.dur_kind]
            if not lo <= ph.dur <= hi:
                unit = "s" if ph.dur_kind == "abs" else "x pi*sqrt(LC)"
                p.append(f"{ph.id}: dur {ph.dur} outside [{lo:g}, {hi:g}] {unit}")
            if ph.dur_kind == "lc":
                if ph.lc is None:
                    p.append(f"{ph.id}: dur_kind lc needs 'lc': [inductor id, capacitor id or \"Cp\"]")
                else:
                    li, ci = ph.lc
                    if getattr(by_id.get(li), "type", None) != "L":
                        p.append(f"{ph.id}: lc[0]={li!r} is not an inductor of the circuit")
                    if ci != CP_REF and getattr(by_id.get(ci), "type", None) != "C":
                        p.append(f"{ph.id}: lc[1]={ci!r} is not a capacitor of the circuit or \"Cp\"")
    for s in sorted(switches - used_sw):
        p.append(f"{s}: switch is not closed by any phase")
    for d in sorted(det_ids - used_det):
        p.append(f"{d}: detector triggers no phase")
    if len(g.phases) > MAX_PHASES:
        p.append(f"{len(g.phases)} phases; at most {MAX_PHASES} allowed")
    by_phase = {ph.id: ph for ph in g.phases}
    for ph in g.phases:
        seen, t = {ph.id}, ph.trigger
        while t.startswith("end:") and t[4:] in by_phase and t[4:] not in seen:
            seen.add(t[4:])
            t = by_phase[t[4:]].trigger
        if t.startswith("end:") and t[4:] in seen:
            p.append(f"{ph.id}: trigger chain loops back without reaching a detector")
    return p


def _node_problems(cid: str, n: str) -> List[str]:
    if hidden_node(n):
        return [f"{cid}: node {n!r} is inside the piezo model or harness and cannot be used"]
    if n != "0" and not circuit._NODE_RE.match(n):
        return [f"{cid}: node name {n!r} must be lower-case, start with a letter, max 12 chars, or '0'"]
    return []


def hardware(g: Genome) -> dict:
    ls = [x.value or 0.0 for x in g.components if x.type == "L"]
    cs = [x.value or 0.0 for x in g.components if x.type == "C"]
    return {"n_switch": sum(x.type == "S" for x in g.components), "n_cap": len(cs),
            "c_flying_f": sum(cs), "l_total_h": sum(ls), "n_ind": len(ls),
            "n_phase": len(g.phases), "n_det": len(g.detectors),
            "n_act": sum(x.type == "D" and x.model == "DACT" for x in g.components),
            "n_pass_diode": sum(x.type == "D" and x.model != "DACT" for x in g.components)}


def validate_genome(g: Genome, limits: Optional[ClassLimits]) -> List[str]:
    """Structural problems plus, when limits are given, every class-limit violation."""
    p = structure_problems(g)
    if limits is None:
        return p
    hw = hardware(g)
    tol = 1 + 1e-9
    if hw["n_switch"] > limits.n_switch:
        p.append(f"{hw['n_switch']} switches; the class allows {limits.n_switch}")
    if hw["n_cap"] > limits.n_cap:
        p.append(f"{hw['n_cap']} capacitors; the class allows {limits.n_cap}")
    if hw["c_flying_f"] > limits.c_flying_f * tol:
        p.append(f"total capacitance {hw['c_flying_f']:.3g} F; the class allows {limits.c_flying_f:.3g} F")
    if hw["l_total_h"] > limits.l_total_h * tol:
        p.append(f"total inductance {hw['l_total_h'] * 1e6:.4g} uH; the class allows "
                 f"{limits.l_total_h * 1e6:.4g} uH")
    if hw["n_ind"] > limits.n_ind:
        p.append(f"{hw['n_ind']} inductors; the class allows {limits.n_ind}")
    if hw["n_phase"] > limits.n_phase:
        p.append(f"{hw['n_phase']} phases; the class allows {limits.n_phase}")
    if hw["n_act"] > limits.n_act:
        p.append(f"{hw['n_act']} active diodes (DACT); the class allows {limits.n_act}")
    if hw["n_pass_diode"] > limits.n_pass_diode:
        p.append(f"{hw['n_pass_diode']} passive diodes (DSCH, DSI, DZ33); the class allows {limits.n_pass_diode}")
    return p


# ---------------------------------------------------------------- identity

def genome_hash(g: Genome) -> str:
    """Topology plus program structure; values, durations, node names and ids do not count."""
    comps = []
    for x in g.components:
        y = copy.copy(x)
        if x.type == "S":   # a switch has a body diode, so which node is its source is structure
            y.type, y.model = "D", "NMOS"
        y._orig = x.id
        comps.append(y)
    for d in g.detectors:   # a detector as a polar pseudo-component, so node roles enter the hash
        y = Component(id=d.id, type="D", nodes=(d.plus, d.minus), model=f"DET{d.edge}{'H' if d.hyst > 0 else ''}")
        y._orig = d.id
        comps.append(y)
    cc = circuit.canonical(circuit.Circuit(name=g.name, components=comps))
    cid = {x._orig: x.id for x in cc.components}
    lines = [circuit._struct_line(x) for x in cc.components]

    def local(ph: Phase) -> str:
        lc = "-" if ph.lc is None else f"{cid.get(ph.lc[0], ph.lc[0])}*{cid.get(ph.lc[1], ph.lc[1])}"
        return f"{'+'.join(sorted(cid.get(s, s) for s in ph.switches))}/{ph.dur_kind}/{lc}"

    names: Dict[str, str] = {}

    def visit(trigger: str, label: str) -> None:
        for ph in sorted((q for q in g.phases if q.trigger == trigger), key=local):
            if ph.id in names:
                continue
            names[ph.id] = f"P{len(names) + 1}"
            lines.append(f"{names[ph.id]} <- {label} : {local(ph)}")
            visit("end:" + ph.id, "end:" + names[ph.id])

    for d in sorted(g.detectors, key=lambda d: cid[d.id]):
        visit(d.id, cid[d.id])
    return hashlib.sha256("\n".join(lines).encode()).hexdigest()[:12]


# ---------------------------------------------------------------- serialisation and sizing

def to_dict(g: Genome) -> dict:
    comps = []
    for x in g.components:
        d = {"id": x.id, "type": x.type, "nodes": list(x.nodes)}
        if x.value is not None:
            d["value"] = x.value
        if x.model is not None:
            d["model"] = x.model
        comps.append(d)
    phases = []
    for ph in g.phases:
        d = {"id": ph.id, "trigger": ph.trigger, "switches": list(ph.switches), "dur_kind": ph.dur_kind,
             "dur": ph.dur}
        if ph.lc is not None:
            d["lc"] = list(ph.lc)
        phases.append(d)
    return {"name": g.name, "components": comps,
            "detectors": [dict({"id": d.id, "plus": d.plus, "minus": d.minus, "edge": d.edge},
                               **({"hyst": d.hyst} if d.hyst > 0 else {})) for d in g.detectors],
            "phases": phases, "notes": g.notes}


def params(g: Genome) -> List[Tuple[str, str, str]]:
    """The sizable numbers, in a fixed order: component values (R, C, L), phase durations, then the
    hysteresis of detectors that have one."""
    return ([("comp", x.id, "value") for x in g.components if x.type in VALUED]
            + [("phase", ph.id, "dur") for ph in g.phases]
            + [("det", d.id, "hyst") for d in g.detectors if d.hyst > 0])


def _param_target(g: Genome, kind: str, i: str):
    pool = g.components if kind == "comp" else g.phases if kind == "phase" else g.detectors
    return next(x for x in pool if x.id == i)


def param_values(g: Genome) -> List[float]:
    return [getattr(_param_target(g, kind, i), f) for kind, i, f in params(g)]


def param_bounds(g: Genome) -> List[Tuple[float, float]]:
    out = []
    for kind, i, _f in params(g):
        x = _param_target(g, kind, i)
        out.append(LIMITS[x.type] if kind == "comp" else DUR_LIMITS[x.dur_kind] if kind == "phase"
                   else HYST_LIMITS)
    return out


def with_params(g: Genome, values: List[float]) -> Genome:
    ps = params(g)
    if len(values) != len(ps):
        raise ValueError(f"{len(values)} values for {len(ps)} parameters")
    out = copy.deepcopy(g)
    for (kind, i, f), v, (lo, hi) in zip(ps, values, param_bounds(g)):
        v = min(max(float(v), lo), hi)   # log-space optimisers land a round-off outside the limits
        setattr(_param_target(out, kind, i), f, float(v))
    return out
