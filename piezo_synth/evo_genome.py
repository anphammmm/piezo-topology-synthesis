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
GAP_LIMITS = (1e-8, 2e-3)
DEFAULT_REPEAT_GAP = 1e-6
MAX_REPEAT = 20
MAX_DETECTORS = 8
# Genome size caps, above the main pipeline's LIMITS["max_components"] so that multi-step bias-flip, N-step SSHI,
# 7-phase FCR and 8-capacitor SSHC circuits can be written; the class limits of an arena are the real bound.
# The trained core model keeps its own smaller caps (core_tokens.CORE_MAX_PHASES, CORE_MAX_DETECTORS, MAX_DEV).
MAX_COMPONENTS = 80
MAX_PHASES = 48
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
    until: Optional[str] = None   # None, "zcs:<Lid>" (zero-current turn-off) or "det:<Zid>" (detector turn-off)
    repeat: int = 1               # pulses per trigger firing (1 = single pulse)
    gap: float = 0.0              # inter-pulse pause (s) when repeat > 1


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
        until_raw = raw.get("until")
        until = None if until_raw in (None, "") else str(until_raw).strip()
        rep_raw = raw.get("repeat", 1)
        if rep_raw is None:
            rep = 1
        elif isinstance(rep_raw, bool) or not isinstance(rep_raw, int):
            problems.append(f"{pid}: repeat={rep_raw!r} must be an integer in 1-{MAX_REPEAT}")
            rep = 1
        else:
            rep = rep_raw
        gap_raw = raw.get("gap")
        if gap_raw is None:
            gap = DEFAULT_REPEAT_GAP if rep > 1 else 0.0
        else:
            parsed_gap = parse_value(gap_raw)
            if parsed_gap is None:
                problems.append(f"{pid}: gap={gap_raw!r} is not a number")
                gap = float("nan")
            else:
                gap = parsed_gap
        phases.append(Phase(id=pid, trigger=str(raw.get("trigger", "")), switches=[str(s) for s in sw],
                            dur_kind=str(raw.get("dur_kind", "")).lower(), dur=dur, lc=lc,
                            until=until, repeat=rep, gap=gap))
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
        if ph.until is not None:
            if ph.until.startswith("zcs:"):
                lid = ph.until[4:]
                if getattr(by_id.get(lid), "type", None) != "L":
                    p.append(f"{ph.id}: until={ph.until!r} must name an inductor (type L) of the circuit")
            elif ph.until.startswith("det:"):
                zid = ph.until[4:]
                if zid not in det_ids:
                    p.append(f"{ph.id}: until={ph.until!r} must name a detector of the circuit")
                else:
                    used_det.add(zid)
            else:
                p.append(f"{ph.id}: until={ph.until!r} must be \"zcs:<inductor id>\" or \"det:<detector id>\"")
        if not (1 <= ph.repeat <= MAX_REPEAT):
            p.append(f"{ph.id}: repeat {ph.repeat} outside [1, {MAX_REPEAT}]")
        elif ph.repeat > 1:
            glo, ghi = GAP_LIMITS
            if not math.isfinite(ph.gap) or not glo <= ph.gap <= ghi:
                p.append(f"{ph.id}: gap {ph.gap} outside [{glo:g}, {ghi:g}] s")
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


def zcs_inductors(g: Genome) -> List[str]:
    """Sorted distinct inductor ids monitored by zero-current turn-off phases."""
    return sorted({ph.until[4:] for ph in g.phases if ph.until and ph.until.startswith("zcs:")})


def expand_phases(g: Genome) -> Genome:
    """Unroll any phase with repeat > 1 into repeat chained pulses separated by repeat - 1 inter-pulse gap phases.
    Returns g unchanged when every phase has repeat == 1 (preserving exact netlists and cache keys)."""
    if all(ph.repeat <= 1 for ph in g.phases):
        return g
    taken = ({x.id.lower() for x in g.components} | {d.id.lower() for d in g.detectors}
             | {ph.id.lower() for ph in g.phases})

    def fresh(base: str) -> str:
        cand = base[:8]
        if cand.lower() not in taken and circuit._ID_RE.match(cand):
            taken.add(cand.lower())
            return cand
        k = 1
        while True:
            s = f"{base[:max(1, 7 - len(str(k)))]}{k}"
            if not s[0].isalpha():
                s = "P" + s
            if s.lower() not in taken:
                taken.add(s.lower())
                return s
            k += 1

    last_of: Dict[str, str] = {}
    expanded: List[Phase] = []
    for ph in g.phases:
        if ph.repeat <= 1:
            last_of[ph.id] = ph.id
            expanded.append(copy.copy(ph))
            continue
        first = Phase(id=ph.id, trigger=ph.trigger, switches=list(ph.switches), dur_kind=ph.dur_kind,
                      dur=ph.dur, lc=ph.lc, until=ph.until, repeat=1, gap=0.0)
        expanded.append(first)
        prev_id = ph.id
        for step in range(2, ph.repeat + 1):
            gid = fresh(f"{ph.id}g{step - 1}")
            expanded.append(Phase(id=gid, trigger=f"end:{prev_id}", switches=[], dur_kind="abs",
                                  dur=ph.gap, lc=None, until=None, repeat=1, gap=0.0))
            rid = fresh(f"{ph.id}r{step}")
            expanded.append(Phase(id=rid, trigger=f"end:{gid}", switches=list(ph.switches), dur_kind=ph.dur_kind,
                                  dur=ph.dur, lc=ph.lc, until=ph.until, repeat=1, gap=0.0))
            prev_id = rid
        last_of[ph.id] = prev_id

    for ph in expanded:
        if ph.trigger.startswith("end:"):
            orig = ph.trigger[4:]
            # Do not rewrite internal gap triggers added for the first pulse of orig itself
            if orig in last_of and last_of[orig] != orig and ph.id != orig:
                # Only rewrite external phases, not the first internal gap whose id was freshly minted for orig
                pass
    # Clean external trigger rewrite: track which phases were originally external
    orig_ids = {ph.id for ph in g.phases}
    for ph in expanded:
        if ph.id in orig_ids and ph.trigger.startswith("end:"):
            target = ph.trigger[4:]
            if target in last_of:
                ph.trigger = f"end:{last_of[target]}"
    return Genome(name=g.name, components=copy.deepcopy(g.components), detectors=copy.deepcopy(g.detectors),
                  phases=expanded, notes=g.notes)


def hardware(g: Genome) -> dict:
    ls = [x.value or 0.0 for x in g.components if x.type == "L"]
    cs = [x.value or 0.0 for x in g.components if x.type == "C"]
    return {"n_switch": sum(x.type == "S" for x in g.components), "n_cap": len(cs),
            "c_flying_f": sum(cs), "l_total_h": sum(ls), "n_ind": len(ls),
            "n_phase": len(g.phases), "n_det": len(g.detectors) + len(zcs_inductors(g)),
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
        extra = ""
        if ph.until is not None:
            kind, ref = ph.until.split(":", 1)
            extra += f"/u:{kind}:{cid.get(ref, ref)}"
        if ph.repeat > 1:
            extra += f"/r:{ph.repeat}"
        return f"{'+'.join(sorted(cid.get(s, s) for s in ph.switches))}/{ph.dur_kind}/{lc}{extra}"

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
        if ph.until is not None:
            d["until"] = ph.until
        if ph.repeat > 1:
            d["repeat"] = ph.repeat
            d["gap"] = ph.gap
        phases.append(d)
    return {"name": g.name, "components": comps,
            "detectors": [dict({"id": d.id, "plus": d.plus, "minus": d.minus, "edge": d.edge},
                               **({"hyst": d.hyst} if d.hyst > 0 else {})) for d in g.detectors],
            "phases": phases, "notes": g.notes}


def params(g: Genome) -> List[Tuple[str, str, str]]:
    """The sizable numbers, in a fixed order: component values (R, C, L), phase durations (and inter-pulse gaps
    of repeated phases), then the hysteresis of detectors that have one."""
    return ([("comp", x.id, "value") for x in g.components if x.type in VALUED]
            + [("phase", ph.id, "dur") for ph in g.phases]
            + [("phase", ph.id, "gap") for ph in g.phases if ph.repeat > 1]
            + [("det", d.id, "hyst") for d in g.detectors if d.hyst > 0])


def _param_target(g: Genome, kind: str, i: str):
    pool = g.components if kind == "comp" else g.phases if kind == "phase" else g.detectors
    return next(x for x in pool if x.id == i)


def param_values(g: Genome) -> List[float]:
    return [getattr(_param_target(g, kind, i), f) for kind, i, f in params(g)]


def param_bounds(g: Genome) -> List[Tuple[float, float]]:
    out = []
    for kind, i, f in params(g):
        x = _param_target(g, kind, i)
        if kind == "comp":
            out.append(LIMITS[x.type])
        elif kind == "phase":
            out.append(GAP_LIMITS if f == "gap" else DUR_LIMITS[x.dur_kind])
        else:
            out.append(HYST_LIMITS)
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
