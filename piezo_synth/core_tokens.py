"""The circuit language of the trained core model: a genome as a token sequence and back.

Format (AnalogGenie's pin-level Eulerian walk, extended with values and the switching program):

    <bos> WALK <attr> (DEV ATTR)* (<det> Zk NET NET (RISE|FALL) [HYST Vnnn])*
          (<ph> Pk (Zj | END Pj) Sx* (ABS Vnnn | LC Vnnn Ly (Cz|CP)))* <eos>

- Graph: vertices are device pins `T<i>.1`, `T<i>.2` (T in R, C, L, D, S; pin 1 is nodes[0]: the diode's anode,
  the switch's drain) and net hubs `VSS` (node 0), `PZP`, `PZN`, `OUT`, `N1..N16` (internal nodes, decoded as
  n1..n16). Edges: one device edge `T<i>.1-T<i>.2` per component, one edge from each pin to its hub, and the
  harness edges `PZP-PZN` (the piezo) and `OUT-VSS` (the load).
- WALK: every edge becomes two opposite arcs, so an Eulerian circuit always exists; it runs from VSS back to VSS.
  Devices are numbered per type, internal nets N1.., in order of first appearance in the walk.
- Attributes: one pair per R/C/L/D device: a value bin (R/C/L) or a diode model (D). Switches have none.
- Detectors Z1.. and phases P1.. are numbered in emission order; `END Pj` names an earlier phase only. A phase
  may close no switch: it is then a pure delay that other phases can start from with `END Pj`.
- Values: N_BINS log-spaced bins per quantity over the genome's limits; a decoded value is the bin's log-centre.

The decoder is lenient (the walk is read as a set of undirected edges, so order, repeats and numbering gaps do
not matter) and hands a dict to parse_genome. Generation is constrained by core_grammar.Grammar, which is strict
and constrains the 417-token v1 VOCAB only (opt-in VOCAB_V2 sequences use encode_v2/decode_v2)."""
from __future__ import annotations

import math
import random
from typing import Dict, List, Optional, Sequence, Tuple

from .circuit import CircuitError
from .evo_arena import ClassLimits
from .evo_genome import (CP_REF, DIODE_MODELS, DUR_LIMITS, GAP_LIMITS, HYST_LIMITS,
                         MAX_COMPONENTS, Genome, Phase, parse_genome)
from .spec import LIMITS

N_BINS = 128
MAX_DEV = LIMITS["max_components"]
CORE_MAX_DETECTORS = 4   # fixed by the trained models' 417-token vocabulary
CORE_MAX_PHASES = 8      # fixed by the trained models' vocabulary, below the genome language's evo_genome.MAX_PHASES
DEV_TYPES = ("R", "C", "L", "D", "S")
CORE_MAX_COMPONENTS = len(DEV_TYPES) * MAX_DEV   # 80 device slots in the 417-token v1 vocabulary
MAX_NETS = 16
VALUED = ("R", "C", "L")

PAD, BOS, EOS, ATTR, DET, PH = "<pad>", "<bos>", "<eos>", "<attr>", "<det>", "<ph>"
RISE, FALL, HYST, END, ABS, LC, CP = "RISE", "FALL", "HYST", "END", "ABS", "LC", "CP"
HUB_OF = {"0": "VSS", "pzp": "PZP", "pzn": "PZN", "out": "OUT"}
NODE_OF = {v: k for k, v in HUB_OF.items()}
HARNESS = (("PZP", "PZN"), ("OUT", "VSS"))
VALUE_RANGE = {"R": LIMITS["R"], "C": LIMITS["C"], "L": LIMITS["L"], "abs": DUR_LIMITS["abs"],
               "lc": DUR_LIMITS["lc"], "hyst": HYST_LIMITS}

HUBS = list(HUB_OF.values()) + [f"N{k}" for k in range(1, MAX_NETS + 1)]
DEVICES = [f"{t}{i}" for t in DEV_TYPES for i in range(1, MAX_DEV + 1)]
PINS = [f"{d}.{p}" for d in DEVICES for p in (1, 2)]
VALUES = [f"V{k:03d}" for k in range(N_BINS)]
MODELS = list(DIODE_MODELS)
DET_IDS = [f"Z{k}" for k in range(1, CORE_MAX_DETECTORS + 1)]
PH_IDS = [f"P{k}" for k in range(1, CORE_MAX_PHASES + 1)]
VOCAB: List[str] = ([PAD, BOS, EOS, ATTR, DET, PH, RISE, FALL, HYST, END, ABS, LC, CP] + HUBS + DEVICES + PINS
                    + VALUES + MODELS + DET_IDS + PH_IDS)
TOKEN_ID: Dict[str, int] = {t: i for i, t in enumerate(VOCAB)}
_HUB_SET, _DEV_SET, _PIN_SET = set(HUBS), set(DEVICES), set(PINS)
_VAL_SET, _MODEL_SET, _DET_SET, _PH_SET = set(VALUES), set(MODELS), set(DET_IDS), set(PH_IDS)
_HARNESS_SET = {frozenset(h) for h in HARNESS}
_TYPE_RANK = {t: k for k, t in enumerate(DEV_TYPES)}


class TokenError(ValueError):
    """A genome that cannot be written as tokens, or tokens that do not make a valid genome."""

    def __init__(self, problems: Sequence[str]):
        self.problems = list(problems)
        super().__init__("; ".join(self.problems))


# ---------------------------------------------------------------- values

def value_bin(kind: str, v: float) -> int:
    lo, hi = VALUE_RANGE[kind]
    if not math.isfinite(v):
        raise TokenError([f"{kind} value {v} is not a finite number"])
    v = min(max(v, lo), hi)
    k = math.floor((math.log(v) - math.log(lo)) / (math.log(hi) - math.log(lo)) * N_BINS)
    return min(max(k, 0), N_BINS - 1)


def bin_value(kind: str, k: int) -> float:
    lo, hi = VALUE_RANGE[kind]
    return lo * (hi / lo) ** ((k + 0.5) / N_BINS)


def _vtok(kind: str, v: float) -> str:
    return VALUES[value_bin(kind, v)]


def quantize_in_class(kind: str, values: Sequence[float], budget: float,
                      tol: float = 1.0 + 1e-9, v2: bool = False) -> List[int]:
    """Quantize component values of `kind` ('C' or 'L') into bin indices whose decoded log-centers
    satisfy sum(bin_value(kind, k)) <= budget * tol whenever feasible.

    Prevents exact class-boundary values (e.g. 120 uH, 200 nF, 2.0 mH) from rounding up across
    ClassLimits due to upper-half log-center decoding, while minimizing relative log distortion.
    """
    if not values:
        return []
    vb = value_bin_v2 if v2 else value_bin
    bv = bin_value_v2 if v2 else bin_value
    bins = [vb(kind, float(v)) for v in values]
    cap = budget * tol
    if cap <= 0.0:
        return bins
    for i, k in enumerate(bins):
        while k > 0 and bv(kind, k) > cap:
            k -= 1
        bins[i] = k
    while sum(bv(kind, k) for k in bins) > cap:
        cands = [i for i, k in enumerate(bins) if k > 0]
        if not cands:
            break
        # Prefer decrementing a bin that rounded UP above its continuous value, breaking ties by
        # smallest log-ratio distortion after stepping down by 1 bin.
        def _cost(i: int) -> Tuple[int, float, int]:
            v = max(float(values[i]), 1e-30)
            rounded_up = 0 if bv(kind, bins[i]) > v else 1
            dist = abs(math.log(bv(kind, bins[i] - 1) / v))
            return (rounded_up, dist, -bins[i])
        best_i = min(cands, key=_cost)
        bins[best_i] -= 1
    return bins


def _attr_bin_overrides(comps, limits: Optional[ClassLimits], v2: bool = False) -> Dict[int, str]:
    """Compute per-component value token overrides for continuously in-class C/L budgets."""
    if limits is None:
        return {}
    tol = 1.0 + 1e-9
    out: Dict[int, str] = {}
    for kind, budget in (("C", limits.c_flying_f), ("L", limits.l_total_h)):
        idxs = [i for i, x in enumerate(comps) if x.type == kind]
        if not idxs or budget <= 0.0:
            continue
        vals = [float(comps[i].value) for i in idxs]
        if sum(vals) <= budget * tol:
            bins = quantize_in_class(kind, vals, budget, tol=tol, v2=v2)
            for i, k in zip(idxs, bins):
                out[i] = VALUES[k]
    return out


def _dev_key(name: str) -> Tuple[int, int]:
    return _TYPE_RANK[name[0]], int(name[1:])


# ---------------------------------------------------------------- encoder

def encode(g: Genome, rng: Optional[random.Random] = None,
           limits: Optional[ClassLimits] = None) -> List[str]:
    """The genome as tokens. rng=None gives one fixed sequence; an rng gives a random walk and section order.
    When `limits` is given, continuously in-class C/L totals are quantized with a downward boundary clamp so
    decoded bin centers never overshoot ClassLimits (preserving Grammar(limits) & PrefixTrieBan acceptance)."""
    comps = g.components
    problems = []
    for x in comps:
        if x.type not in DEV_TYPES or len(x.nodes) != 2:
            problems.append(f"{x.id}: only two-terminal {', '.join(DEV_TYPES)} components can be written")
        elif x.type == "D" and x.model not in _MODEL_SET:
            problems.append(f"{x.id}: diode model {x.model!r} has no token")
    for ph in g.phases:
        if len(set(ph.switches)) != len(ph.switches):
            problems.append(f"{ph.id}: a phase may not close the same switch twice")
        if getattr(ph, "until", None) is not None:
            problems.append(f"{ph.id}: phase 'until'={ph.until!r} has no token in the 417-token core vocabulary")
        if getattr(ph, "repeat", 1) > 1:
            problems.append(f"{ph.id}: phase 'repeat'={ph.repeat} has no token in the 417-token core vocabulary")
    if len(g.detectors) > CORE_MAX_DETECTORS:
        problems.append(f"{len(g.detectors)} detectors; at most {CORE_MAX_DETECTORS} can be written")
    if len(g.phases) > CORE_MAX_PHASES:
        problems.append(f"{len(g.phases)} phases; at most {CORE_MAX_PHASES} can be written")
    for t in DEV_TYPES:
        n = sum(x.type == t for x in comps)
        if n > MAX_DEV:
            problems.append(f"{n} components of type {t}; at most {MAX_DEV} can be written")
    if problems:
        raise TokenError(problems)

    def hub(node: str) -> tuple:
        return ("hub", node)

    edges = [(hub("pzp"), hub("pzn")), (hub("out"), hub("0"))]
    for i, x in enumerate(comps):
        a, b = ("pin", i, 1), ("pin", i, 2)
        edges += [(a, b), (a, hub(x.nodes[0])), (b, hub(x.nodes[1]))]
    out: Dict[tuple, List[tuple]] = {}
    for u, v in edges:
        out.setdefault(u, []).append(v)
        out.setdefault(v, []).append(u)
    start = hub("0")
    seen, todo = {start}, [start]
    while todo:
        for w in out[todo.pop()]:
            if w not in seen:
                seen.add(w)
                todo.append(w)
    lost = [x.id for i, x in enumerate(comps) if ("pin", i, 1) not in seen]
    if lost:
        raise TokenError([f"components {', '.join(lost)} are connected to neither the piezo nor the output"])

    for v, ws in out.items():   # pop() takes from the end: sorted descending gives ascending visits
        ws.sort(reverse=True)
        if rng is not None:
            rng.shuffle(ws)
    stack, walk = [start], []
    while stack:
        v = stack[-1]
        if out[v]:
            stack.append(out[v].pop())
        else:
            walk.append(stack.pop())
    walk.reverse()

    dev_name: Dict[int, str] = {}
    net_name: Dict[str, str] = dict(HUB_OF)
    count = {t: 0 for t in DEV_TYPES}
    toks = [BOS]
    for v in walk:
        if v[0] == "pin":
            i = v[1]
            if i not in dev_name:
                t = comps[i].type
                count[t] += 1
                dev_name[i] = f"{t}{count[t]}"
            toks.append(f"{dev_name[i]}.{v[2]}")
        else:
            node = v[1]
            if node not in net_name:
                k = sum(1 for n in net_name if n not in HUB_OF) + 1
                if k > MAX_NETS:
                    raise TokenError([f"more than {MAX_NETS} internal nodes"])
                net_name[node] = f"N{k}"
            toks.append(net_name[node])
    by_id = {x.id: dev_name[i] for i, x in enumerate(comps)}

    toks.append(ATTR)
    bin_ov = _attr_bin_overrides(comps, limits, v2=False)
    pairs = []
    for i, x in sorted(enumerate(comps), key=lambda ix: _dev_key(dev_name[ix[0]])):
        if x.type in VALUED:
            pairs.append([dev_name[i], bin_ov.get(i) or _vtok(x.type, x.value)])
        elif x.type == "D":
            pairs.append([dev_name[i], x.model])
    if rng is not None:
        rng.shuffle(pairs)
    toks += [t for p in pairs for t in p]

    dets = list(g.detectors)
    if rng is not None:
        rng.shuffle(dets)
    det_name = {}
    for k, d in enumerate(dets, 1):
        det_name[d.id] = f"Z{k}"
        toks += [DET, f"Z{k}", net_name[d.plus], net_name[d.minus], RISE if d.edge == "rise" else FALL]
        if d.hyst > 0:
            toks += [HYST, _vtok("hyst", d.hyst)]

    ph_name = {}
    for k, ph in enumerate(_phase_order(g.phases, rng), 1):
        ph_name[ph.id] = f"P{k}"
        trig = [END, ph_name[ph.trigger[4:]]] if ph.trigger.startswith("end:") else [det_name[ph.trigger]]
        sw = sorted((by_id[s] for s in ph.switches), key=_dev_key)
        if rng is not None:
            rng.shuffle(sw)
        toks += [PH, f"P{k}"] + trig + sw
        if ph.dur_kind == "lc":
            li, ci = ph.lc
            toks += [LC, _vtok("lc", ph.dur), by_id[li], CP if ci == CP_REF else by_id[ci]]
        else:
            toks += [ABS, _vtok("abs", ph.dur)]
    toks.append(EOS)
    return toks


def augment(g: Genome, n: int, seed: int,
            limits: Optional[ClassLimits] = None) -> List[List[str]]:
    """The fixed sequence first, then distinct random ones (other walks, other section orders): at most n in all,
    fewer for a circuit with few distinct walks (it stops after 20 * n draws)."""
    rng = random.Random(seed)
    seqs = [encode(g, limits=limits)]
    seen = {tuple(seqs[0])}
    for _ in range(20 * n):
        if len(seqs) >= n:
            break
        s = encode(g, rng, limits=limits)
        if tuple(s) not in seen:
            seen.add(tuple(s))
            seqs.append(s)
    return seqs


def _phase_order(phases: Sequence[Phase], rng: Optional[random.Random]) -> List[Phase]:
    """A phase started by the end of another comes after it (genome order, or random, among the ready ones)."""
    done, order, left = set(), [], list(phases)
    while left:
        ready = [ph for ph in left if not ph.trigger.startswith("end:") or ph.trigger[4:] in done]
        if not ready:
            raise TokenError(["the phases' end: triggers form a loop"])
        ph = ready[0] if rng is None else rng.choice(ready)
        order.append(ph)
        done.add(ph.id)
        left.remove(ph)
    return order


# ---------------------------------------------------------------- decoder

def _node(hub_tok: str) -> str:
    return NODE_OF.get(hub_tok) or f"n{hub_tok[1:]}"


def decode(tokens: Sequence[str], name: str = "decoded") -> Genome:
    """The genome a token sequence describes; TokenError lists every problem found."""
    problems: List[str] = []
    toks = []
    for t in tokens:
        if t in TOKEN_ID:
            toks.append(t)
        else:
            problems.append(f"unknown token {t!r}")
    if not toks or toks[0] != BOS:
        problems.append("the sequence must start with <bos>")
    else:
        toks = toks[1:]
    if not toks or toks[-1] != EOS:
        problems.append("the sequence must end with <eos>")
    else:
        toks = toks[:-1]
    if toks.count(ATTR) != 1:
        raise TokenError(problems + [f"the sequence needs exactly one <attr>, found {toks.count(ATTR)}"])
    cut = toks.index(ATTR)
    walk, rest = toks[:cut], toks[cut + 1:]

    pin_net: Dict[str, set] = {}
    devices: Dict[str, None] = {}
    for t in walk:
        if t in _PIN_SET:
            devices.setdefault(t.split(".")[0])
        elif t not in _HUB_SET:
            problems.append(f"{t} cannot appear in the walk")
    for a, b in zip(walk, walk[1:]):
        if a == b:
            problems.append(f"{a} follows itself in the walk")
        elif a in _PIN_SET and b in _PIN_SET:
            if a.split(".")[0] != b.split(".")[0]:
                problems.append(f"{a} and {b} belong to different devices")
        elif a in _PIN_SET and b in _HUB_SET:
            pin_net.setdefault(a, set()).add(b)
        elif a in _HUB_SET and b in _PIN_SET:
            pin_net.setdefault(b, set()).add(a)
        elif a in _HUB_SET and b in _HUB_SET and frozenset((a, b)) not in _HARNESS_SET:
            problems.append(f"hubs {a} and {b} cannot be joined directly")
    nodes: Dict[str, List[str]] = {}
    for d in devices:
        nodes[d] = []
        for p in (1, 2):
            nets = pin_net.get(f"{d}.{p}", set())
            if not nets:
                problems.append(f"{d}.{p} has no net")
            elif len(nets) > 1:
                problems.append(f"{d}.{p} is on two nets or more: {', '.join(sorted(nets))}")
            else:
                nodes[d].append(_node(next(iter(nets))))

    attrs: Dict[str, object] = {}
    dets: List[dict] = []
    phases: List[dict] = []
    i = 0
    while i < len(rest) and rest[i] not in (DET, PH):
        d = rest[i]
        a = rest[i + 1] if i + 1 < len(rest) else None
        if d not in _DEV_SET:
            problems.append(f"expected a device in the attribute section, got {d}")
            i += 1
            continue
        i += 2
        if d not in devices:
            problems.append(f"{d} has an attribute but is not in the walk")
        elif d in attrs:
            problems.append(f"{d} has two attributes")
        elif d[0] in VALUED and a in _VAL_SET:
            attrs[d] = bin_value(d[0], int(a[1:]))
        elif d[0] == "D" and a in _MODEL_SET:
            attrs[d] = a
        else:
            need = "a value token" if d[0] in VALUED else "a diode model" if d[0] == "D" else "no attribute"
            problems.append(f"{d}: attribute {a} does not fit a {d[0]} (needs {need})")
    for d in devices:
        if d[0] != "S" and d not in attrs:
            problems.append(f"{d} has no attribute")

    while i < len(rest):
        j = i + 1
        while j < len(rest) and rest[j] not in (DET, PH):
            j += 1
        rec, i = rest[i:j], j
        if rec[0] == DET:
            p = _detector(rec)
            if isinstance(p, str):
                problems.append(p)
            else:
                dets.append(p)
        else:
            p = _phase(rec)
            if isinstance(p, str):
                problems.append(p)
            else:
                phases.append(p)
    if problems:
        raise TokenError(problems)

    comps = []
    for d in sorted(devices, key=_dev_key):
        c = {"id": d, "type": d[0], "nodes": nodes[d]}
        if d[0] in VALUED:
            c["value"] = attrs[d]
        elif d[0] == "D":
            c["model"] = attrs[d]
        comps.append(c)
    try:
        return parse_genome({"name": name, "components": comps, "detectors": dets, "phases": phases})
    except CircuitError as e:
        raise TokenError(e.problems) from None


def _detector(rec: List[str]):
    bad = f"malformed detector record: {' '.join(rec)}"
    if len(rec) not in (5, 7) or rec[1] not in _DET_SET or rec[2] not in _HUB_SET or rec[3] not in _HUB_SET \
            or rec[4] not in (RISE, FALL):
        return bad
    d = {"id": rec[1], "plus": _node(rec[2]), "minus": _node(rec[3]), "edge": rec[4].lower()}
    if len(rec) == 7:
        if rec[5] != HYST or rec[6] not in _VAL_SET:
            return bad
        d["hyst"] = bin_value("hyst", int(rec[6][1:]))
    return d


def _phase(rec: List[str]):
    bad = f"malformed phase record: {' '.join(rec)}"
    if len(rec) < 5 or rec[1] not in _PH_SET:
        return bad
    if rec[2] in _DET_SET:
        trig, k = rec[2], 3
    elif rec[2] == END and rec[3] in _PH_SET:
        trig, k = "end:" + rec[3], 4
    else:
        return bad
    sw = []
    while k < len(rec) and rec[k] in _DEV_SET and rec[k][0] == "S":
        sw.append(rec[k])
        k += 1
    tail = rec[k:]
    if len(tail) < 2 or tail[1] not in _VAL_SET:
        return bad
    ph = {"id": rec[1], "trigger": trig, "switches": sw}
    if tail[0] == ABS and len(tail) == 2:
        ph.update(dur_kind="abs", dur=bin_value("abs", int(tail[1][1:])))
    elif tail[0] == LC and len(tail) == 4 and tail[2] in _DEV_SET and tail[2][0] == "L" \
            and (tail[3] == CP or (tail[3] in _DEV_SET and tail[3][0] == "C")):
        ph.update(dur_kind="lc", dur=bin_value("lc", int(tail[1][1:])),
                  lc=[tail[2], CP_REF if tail[3] == CP else tail[3]])
    else:
        return bad
    return ph


# ---------------------------------------------------------------- the human library

def library() -> Dict[str, Genome]:
    """The human circuits already rebuilt as genomes (no simulation): FBR, parallel SSHI at three inductors,
    series SSHI, SECE and the voltage doubler."""
    from . import evo_humans as H
    from .evo_arena import arena
    a = arena("yue2024_sshi")
    gs = [H.fbr(a)] + [H.sshi(a, l) for l in H.TARGET_L] + [H._series_sshi(), H._sece(), H._doubler()]
    return {g.name: g for g in gs}


# ---------------------------------------------------------------- opt-in extended v2 tokenizer

V2_MAX_DETECTORS = 8
V2_MAX_PHASES = 48
V2_MAX_REPEAT = 20
V2_MAX_NETS = 80
V2_MAX_SWITCHES = 68

UZCS, UDET, GAP = "UZCS", "UDET", "GAP"
GAP_RANGE = GAP_LIMITS
VALUE_RANGE_V2 = dict(VALUE_RANGE, gap=GAP_RANGE)

DET_IDS_V2_EXTRA = [f"Z{k}" for k in range(CORE_MAX_DETECTORS + 1, V2_MAX_DETECTORS + 1)]
PH_IDS_V2_EXTRA = [f"P{k}" for k in range(CORE_MAX_PHASES + 1, V2_MAX_PHASES + 1)]
REPEAT_TOKS = [f"REP{k}" for k in range(2, V2_MAX_REPEAT + 1)]
HUBS_V2_EXTRA = [f"N{k}" for k in range(MAX_NETS + 1, V2_MAX_NETS + 1)]
SW_DEVS_V2_EXTRA = [f"S{i}" for i in range(MAX_DEV + 1, V2_MAX_SWITCHES + 1)]
SW_PINS_V2_EXTRA = [f"{d}.{p}" for d in SW_DEVS_V2_EXTRA for p in (1, 2)]

VOCAB_V2: List[str] = (VOCAB + [UZCS, UDET, GAP] + DET_IDS_V2_EXTRA + PH_IDS_V2_EXTRA + REPEAT_TOKS
                       + HUBS_V2_EXTRA + SW_DEVS_V2_EXTRA + SW_PINS_V2_EXTRA)
TOKEN_ID_V2: Dict[str, int] = {t: i for i, t in enumerate(VOCAB_V2)}

_HUB_SET_V2 = _HUB_SET | set(HUBS_V2_EXTRA)
_DEV_SET_V2 = _DEV_SET | set(SW_DEVS_V2_EXTRA)
_PIN_SET_V2 = _PIN_SET | set(SW_PINS_V2_EXTRA)
_DET_SET_V2 = _DET_SET | set(DET_IDS_V2_EXTRA)
_PH_SET_V2 = _PH_SET | set(PH_IDS_V2_EXTRA)
_REP_SET_V2 = set(REPEAT_TOKS)
_V2_MAX_DEV = {"R": MAX_DEV, "C": MAX_DEV, "L": MAX_DEV, "D": MAX_DEV, "S": V2_MAX_SWITCHES}


def value_bin_v2(kind: str, v: float) -> int:
    lo, hi = VALUE_RANGE_V2[kind]
    if not math.isfinite(v):
        raise TokenError([f"{kind} value {v} is not a finite number"])
    v = min(max(v, lo), hi)
    k = math.floor((math.log(v) - math.log(lo)) / (math.log(hi) - math.log(lo)) * N_BINS)
    return min(max(k, 0), N_BINS - 1)


def bin_value_v2(kind: str, k: int) -> float:
    lo, hi = VALUE_RANGE_V2[kind]
    return lo * (hi / lo) ** ((k + 0.5) / N_BINS)


def _vtok_v2(kind: str, v: float) -> str:
    return VALUES[value_bin_v2(kind, v)]


def encode_v2(g: Genome, rng: Optional[random.Random] = None,
              limits: Optional[ClassLimits] = None) -> List[str]:
    """Extended v2 tokenizer supporting until (zcs/det), repeat/gap, 48 phases, 8 detectors, 80 nets, 68 switches.
    Every v1-compatible genome produces the exact same token sequence as encode(g, limits=limits). Note:
    core_grammar.Grammar constrains the 417-token v1 VOCAB only and explicitly rejects VOCAB_V2-only tokens."""
    comps = g.components
    problems = []
    for x in comps:
        if x.type not in DEV_TYPES or len(x.nodes) != 2:
            problems.append(f"{x.id}: only two-terminal {', '.join(DEV_TYPES)} components can be written")
        elif x.type == "D" and x.model not in _MODEL_SET:
            problems.append(f"{x.id}: diode model {x.model!r} has no token")
    if len(comps) > MAX_COMPONENTS:
        problems.append(f"{len(comps)} components; at most {MAX_COMPONENTS} can be written")
    ind_ids = {x.id for x in comps if x.type == "L"}
    det_ids = {d.id for d in g.detectors}
    for ph in g.phases:
        if len(set(ph.switches)) != len(ph.switches):
            problems.append(f"{ph.id}: a phase may not close the same switch twice")
        until = getattr(ph, "until", None)
        if until is not None:
            if until.startswith("zcs:") and until[4:] in ind_ids:
                pass
            elif until.startswith("det:") and until[4:] in det_ids:
                pass
            else:
                problems.append(f"{ph.id}: invalid phase 'until'={until!r}")
        rep = getattr(ph, "repeat", 1)
        if isinstance(rep, bool) or not isinstance(rep, int) or not (1 <= rep <= V2_MAX_REPEAT):
            problems.append(f"{ph.id}: phase 'repeat'={rep!r} must be an integer in 1..{V2_MAX_REPEAT}")
    if len(g.detectors) > V2_MAX_DETECTORS:
        problems.append(f"{len(g.detectors)} detectors; at most {V2_MAX_DETECTORS} can be written")
    if len(g.phases) > V2_MAX_PHASES:
        problems.append(f"{len(g.phases)} phases; at most {V2_MAX_PHASES} can be written")
    for t in DEV_TYPES:
        n = sum(x.type == t for x in comps)
        cap = _V2_MAX_DEV[t]
        if n > cap:
            problems.append(f"{n} components of type {t}; at most {cap} can be written")
    if problems:
        raise TokenError(problems)

    def hub(node: str) -> tuple:
        return ("hub", node)

    edges = [(hub("pzp"), hub("pzn")), (hub("out"), hub("0"))]
    for i, x in enumerate(comps):
        a, b = ("pin", i, 1), ("pin", i, 2)
        edges += [(a, b), (a, hub(x.nodes[0])), (b, hub(x.nodes[1]))]
    out: Dict[tuple, List[tuple]] = {}
    for u, v in edges:
        out.setdefault(u, []).append(v)
        out.setdefault(v, []).append(u)
    start = hub("0")
    seen, todo = {start}, [start]
    while todo:
        for w in out[todo.pop()]:
            if w not in seen:
                seen.add(w)
                todo.append(w)
    lost = [x.id for i, x in enumerate(comps) if ("pin", i, 1) not in seen]
    if lost:
        raise TokenError([f"components {', '.join(lost)} are connected to neither the piezo nor the output"])

    for v, ws in out.items():
        ws.sort(reverse=True)
        if rng is not None:
            rng.shuffle(ws)
    stack, walk = [start], []
    while stack:
        v = stack[-1]
        if out[v]:
            stack.append(out[v].pop())
        else:
            walk.append(stack.pop())
    walk.reverse()

    dev_name: Dict[int, str] = {}
    net_name: Dict[str, str] = dict(HUB_OF)
    count = {t: 0 for t in DEV_TYPES}
    toks = [BOS]
    for v in walk:
        if v[0] == "pin":
            i = v[1]
            if i not in dev_name:
                t = comps[i].type
                count[t] += 1
                dev_name[i] = f"{t}{count[t]}"
            toks.append(f"{dev_name[i]}.{v[2]}")
        else:
            node = v[1]
            if node not in net_name:
                k = sum(1 for n in net_name if n not in HUB_OF) + 1
                if k > V2_MAX_NETS:
                    raise TokenError([f"more than {V2_MAX_NETS} internal nodes"])
                net_name[node] = f"N{k}"
            toks.append(net_name[node])
    by_id = {x.id: dev_name[i] for i, x in enumerate(comps)}

    toks.append(ATTR)
    bin_ov = _attr_bin_overrides(comps, limits, v2=True)
    pairs = []
    for i, x in sorted(enumerate(comps), key=lambda ix: _dev_key(dev_name[ix[0]])):
        if x.type in VALUED:
            pairs.append([dev_name[i], bin_ov.get(i) or _vtok_v2(x.type, x.value)])
        elif x.type == "D":
            pairs.append([dev_name[i], x.model])
    if rng is not None:
        rng.shuffle(pairs)
    toks += [t for p in pairs for t in p]

    dets = list(g.detectors)
    if rng is not None:
        rng.shuffle(dets)
    det_name = {}
    for k, d in enumerate(dets, 1):
        det_name[d.id] = f"Z{k}"
        toks += [DET, f"Z{k}", net_name[d.plus], net_name[d.minus], RISE if d.edge == "rise" else FALL]
        if d.hyst > 0:
            toks += [HYST, _vtok_v2("hyst", d.hyst)]

    ph_name = {}
    for k, ph in enumerate(_phase_order(g.phases, rng), 1):
        ph_name[ph.id] = f"P{k}"
        trig = [END, ph_name[ph.trigger[4:]]] if ph.trigger.startswith("end:") else [det_name[ph.trigger]]
        sw = sorted((by_id[s] for s in ph.switches), key=_dev_key)
        if rng is not None:
            rng.shuffle(sw)
        toks += [PH, f"P{k}"] + trig + sw
        if ph.dur_kind == "lc":
            li, ci = ph.lc
            toks += [LC, _vtok_v2("lc", ph.dur), by_id[li], CP if ci == CP_REF else by_id[ci]]
        else:
            toks += [ABS, _vtok_v2("abs", ph.dur)]
        until = getattr(ph, "until", None)
        if until is not None:
            if until.startswith("zcs:"):
                toks += [UZCS, by_id[until[4:]]]
            elif until.startswith("det:"):
                toks += [UDET, det_name[until[4:]]]
        rep = getattr(ph, "repeat", 1)
        if rep > 1:
            toks += [f"REP{rep}", GAP, _vtok_v2("gap", ph.gap)]
    toks.append(EOS)
    return toks


def augment_v2(g: Genome, n: int, seed: int,
               limits: Optional[ClassLimits] = None) -> List[List[str]]:
    """v2 counterpart of augment(): the fixed sequence first, then distinct randomized walks and section orders."""
    rng = random.Random(seed)
    seqs = [encode_v2(g, limits=limits)]
    seen = {tuple(seqs[0])}
    for _ in range(20 * n):
        if len(seqs) >= n:
            break
        s = encode_v2(g, rng, limits=limits)
        if tuple(s) not in seen:
            seen.add(tuple(s))
            seqs.append(s)
    return seqs


def decode_v2(tokens: Sequence[str], name: str = "decoded") -> Genome:
    """Decode a VOCAB_V2 token sequence into a Genome; raises TokenError listing all problems found."""
    problems: List[str] = []
    toks = []
    for t in tokens:
        if t in TOKEN_ID_V2:
            toks.append(t)
        else:
            problems.append(f"unknown token {t!r}")
    if not toks or toks[0] != BOS:
        problems.append("the sequence must start with <bos>")
    else:
        toks = toks[1:]
    if not toks or toks[-1] != EOS:
        problems.append("the sequence must end with <eos>")
    else:
        toks = toks[:-1]
    if toks.count(ATTR) != 1:
        raise TokenError(problems + [f"the sequence needs exactly one <attr>, found {toks.count(ATTR)}"])
    cut = toks.index(ATTR)
    walk, rest = toks[:cut], toks[cut + 1:]

    pin_net: Dict[str, set] = {}
    devices: Dict[str, None] = {}
    for t in walk:
        if t in _PIN_SET_V2:
            devices.setdefault(t.split(".")[0])
        elif t not in _HUB_SET_V2:
            problems.append(f"{t} cannot appear in the walk")
    for a, b in zip(walk, walk[1:]):
        if a == b:
            problems.append(f"{a} follows itself in the walk")
        elif a in _PIN_SET_V2 and b in _PIN_SET_V2:
            if a.split(".")[0] != b.split(".")[0]:
                problems.append(f"{a} and {b} belong to different devices")
        elif a in _PIN_SET_V2 and b in _HUB_SET_V2:
            pin_net.setdefault(a, set()).add(b)
        elif a in _HUB_SET_V2 and b in _PIN_SET_V2:
            pin_net.setdefault(b, set()).add(a)
        elif a in _HUB_SET_V2 and b in _HUB_SET_V2 and frozenset((a, b)) not in _HARNESS_SET:
            problems.append(f"hubs {a} and {b} cannot be joined directly")
    nodes: Dict[str, List[str]] = {}
    for d in devices:
        nodes[d] = []
        for p in (1, 2):
            nets = pin_net.get(f"{d}.{p}", set())
            if not nets:
                problems.append(f"{d}.{p} has no net")
            elif len(nets) > 1:
                problems.append(f"{d}.{p} is on two nets or more: {', '.join(sorted(nets))}")
            else:
                nodes[d].append(_node(next(iter(nets))))

    attrs: Dict[str, object] = {}
    dets: List[dict] = []
    phases: List[dict] = []
    i = 0
    while i < len(rest) and rest[i] not in (DET, PH):
        d = rest[i]
        a = rest[i + 1] if i + 1 < len(rest) else None
        if d not in _DEV_SET_V2:
            problems.append(f"expected a device in the attribute section, got {d}")
            i += 1
            continue
        i += 2
        if d not in devices:
            problems.append(f"{d} has an attribute but is not in the walk")
        elif d in attrs:
            problems.append(f"{d} has two attributes")
        elif d[0] in VALUED and a in _VAL_SET:
            attrs[d] = bin_value_v2(d[0], int(a[1:]))
        elif d[0] == "D" and a in _MODEL_SET:
            attrs[d] = a
        else:
            need = "a value token" if d[0] in VALUED else "a diode model" if d[0] == "D" else "no attribute"
            problems.append(f"{d}: attribute {a} does not fit a {d[0]} (needs {need})")
    for d in devices:
        if d[0] != "S" and d not in attrs:
            problems.append(f"{d} has no attribute")

    while i < len(rest):
        j = i + 1
        while j < len(rest) and rest[j] not in (DET, PH):
            j += 1
        rec, i = rest[i:j], j
        if rec[0] == DET:
            p = _detector_v2(rec)
            if isinstance(p, str):
                problems.append(p)
            else:
                dets.append(p)
        else:
            p = _phase_v2(rec)
            if isinstance(p, str):
                problems.append(p)
            else:
                phases.append(p)
    if problems:
        raise TokenError(problems)

    comps = []
    for d in sorted(devices, key=_dev_key):
        c = {"id": d, "type": d[0], "nodes": nodes[d]}
        if d[0] in VALUED:
            c["value"] = attrs[d]
        elif d[0] == "D":
            c["model"] = attrs[d]
        comps.append(c)
    try:
        return parse_genome({"name": name, "components": comps, "detectors": dets, "phases": phases})
    except CircuitError as e:
        raise TokenError(e.problems) from None


def _detector_v2(rec: List[str]):
    bad = f"malformed detector record: {' '.join(rec)}"
    if (len(rec) not in (5, 7) or rec[1] not in _DET_SET_V2 or rec[2] not in _HUB_SET_V2
            or rec[3] not in _HUB_SET_V2 or rec[4] not in (RISE, FALL)):
        return bad
    d = {"id": rec[1], "plus": _node(rec[2]), "minus": _node(rec[3]), "edge": rec[4].lower()}
    if len(rec) == 7:
        if rec[5] != HYST or rec[6] not in _VAL_SET:
            return bad
        d["hyst"] = bin_value_v2("hyst", int(rec[6][1:]))
    return d


def _phase_v2(rec: List[str]):
    bad = f"malformed phase record: {' '.join(rec)}"
    if len(rec) < 5 or rec[1] not in _PH_SET_V2:
        return bad
    if rec[2] in _DET_SET_V2:
        trig, k = rec[2], 3
    elif rec[2] == END and len(rec) > 3 and rec[3] in _PH_SET_V2:
        trig, k = "end:" + rec[3], 4
    else:
        return bad
    sw = []
    while k < len(rec) and rec[k] in _DEV_SET_V2 and rec[k][0] == "S":
        sw.append(rec[k])
        k += 1
    ph = {"id": rec[1], "trigger": trig, "switches": sw}
    if k + 2 <= len(rec) and rec[k] == ABS and rec[k + 1] in _VAL_SET:
        ph.update(dur_kind="abs", dur=bin_value_v2("abs", int(rec[k + 1][1:])))
        k += 2
    elif (k + 4 <= len(rec) and rec[k] == LC and rec[k + 1] in _VAL_SET
          and rec[k + 2] in _DEV_SET_V2 and rec[k + 2][0] == "L"
          and (rec[k + 3] == CP or (rec[k + 3] in _DEV_SET_V2 and rec[k + 3][0] == "C"))):
        ph.update(dur_kind="lc", dur=bin_value_v2("lc", int(rec[k + 1][1:])),
                  lc=[rec[k + 2], CP_REF if rec[k + 3] == CP else rec[k + 3]])
        k += 4
    else:
        return bad

    if k < len(rec) and rec[k] == UZCS:
        if k + 2 > len(rec) or rec[k + 1] not in _DEV_SET_V2 or rec[k + 1][0] != "L":
            return bad
        ph["until"] = f"zcs:{rec[k + 1]}"
        k += 2
    elif k < len(rec) and rec[k] == UDET:
        if k + 2 > len(rec) or rec[k + 1] not in _DET_SET_V2:
            return bad
        ph["until"] = f"det:{rec[k + 1]}"
        k += 2

    if k < len(rec) and rec[k] in _REP_SET_V2:
        if k + 3 > len(rec) or rec[k + 1] != GAP or rec[k + 2] not in _VAL_SET:
            return bad
        ph["repeat"] = int(rec[k][3:])
        ph["gap"] = bin_value_v2("gap", int(rec[k + 2][1:]))
        k += 3

    if k != len(rec):
        return bad
    return ph
