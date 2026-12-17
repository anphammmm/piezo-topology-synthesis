"""Training data of the core model: every genome we have, as token sequences.

Sources: the human library (core_tokens.library), the hand-encoded published circuits (core_library) and, per
evolution run folder, archive.json entries,
state.json island members and failures, the children in every llm/*.json reply and the rows of a core_synth
labelling run (synth.jsonl, source "synthetic"). Each genome must pass
parse_genome and encode; the rest is counted (invalid, untokenizable, unreadable files), never fatal.
Records with the same structure and the same value bins merge, keeping the one with a G (the highest G/bar,
where bar is the human bar of the record's run from its progress.json: runs under different arena models
have different bars, so raw G of two runs do not compare).
Structure is core_canon.core_hash (one hash per circuit whatever its names, symmetric circuits included).
Split by structure hash: "heldout" (the --holdout library circuits, never trained on, to test rediscovery),
"val" (hash mod val_mod == 0), else "train".

Light work (no LTspice, no model):  python3 -m piezo_synth.core_data --runs runs/evo/yue2024-s1 --out runs/core/data
Writes genomes.jsonl, sequences.jsonl (augmented, train and val only), vocab.json and stats.json."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Set, Tuple

from .circuit import RESERVED_NODES, CircuitError
from .core_canon import core_hash
from .core_library import literature
from .core_tokens import VOCAB, TokenError, augment, encode, library, value_bin, value_bin_v2
from .evo_genome import Genome, parse_genome, to_dict
from .evo_prompts import parse_children


@dataclass
class Record:
    source: str
    run: str
    name: str
    hash: str
    key: str
    g_net: Optional[float]
    audit_passed: Optional[bool]
    genome: dict
    bar: Optional[float] = None   # the run's human bar; G/bar compares across runs
    ok: Optional[bool] = None     # True if simulated cleanly, False if sim/eval failed, None if unsimulated


_SEED_SOURCES = frozenset({"human", "literature"})
_STAGE_MAX_LEAVES = 256


def record_key(g: Genome) -> str:
    """Structure hash plus the value bins, grouped by quantity and sorted (names and order do not count)."""
    return core_hash(g) + ":" + value_key(g)


def value_key(g: Genome) -> str:
    """The value bins of record_key without the structure hash."""
    groups: Dict[str, List[int]] = {}
    for x in g.components:
        if x.type in ("R", "C", "L"):
            groups.setdefault(x.type, []).append(value_bin(x.type, x.value))
    for ph in g.phases:
        groups.setdefault(ph.dur_kind, []).append(value_bin(ph.dur_kind, ph.dur))
        if getattr(ph, "repeat", 1) > 1:
            groups.setdefault("gap", []).append(value_bin_v2("gap", ph.gap))
    for d in g.detectors:
        if d.hyst > 0:
            groups.setdefault("hyst", []).append(value_bin("hyst", d.hyst))
    return ";".join(f"{k}={','.join(map(str, sorted(v)))}" for k, v in sorted(groups.items()))


def _finite(x) -> Optional[float]:
    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) else None


def _make(source: str, run: str, raw, g_net, audit_passed, stats: Counter,
          bar: Optional[float] = None, ok: Optional[bool] = None) -> Optional[Record]:
    try:
        g = parse_genome(raw)
    except (CircuitError, TypeError, ValueError, AttributeError):
        stats["invalid"] += 1
        return None
    try:
        encode(g)
    except TokenError:
        stats["untokenizable"] += 1
        return None
    stats[f"source:{source}"] += 1
    fin_g = _finite(g_net)
    if ok is None and fin_g is not None:
        ok = True
    return Record(source, run, g.name, core_hash(g), record_key(g), fin_g,
                  None if audit_passed is None else bool(audit_passed), raw if isinstance(raw, dict) else {}, bar,
                  None if ok is None else bool(ok))


def _load(f: Path, stats: Counter):
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError, UnicodeDecodeError):
        stats["unreadable"] += 1
        return None


def human_records(stats: Optional[Counter] = None) -> List[Record]:
    stats = Counter() if stats is None else stats
    out = []
    for source, gs in (("human", library()), ("literature", literature())):
        for g in gs.values():
            r = _make(source, "", to_dict(g), None, None, stats)
            if r:
                out.append(r)
    return out


def run_records(run_dir: Path, stats: Counter) -> List[Record]:
    run_dir = Path(run_dir)
    run, out = run_dir.name, []
    bar = run_bar(run_dir)

    def add(source, raw, g_net=None, audit_passed=None, ok=None):
        r = _make(source, run, raw, g_net, audit_passed, stats, bar, ok=ok)
        if r:
            out.append(r)

    if (run_dir / "archive.json").exists():
        a = _load(run_dir / "archive.json", stats)
        for e in (a.get("entries") if isinstance(a, dict) else None) or []:
            if isinstance(e, dict):
                g_val = _finite(e.get("g_net"))
                add("archive", e.get("genome"), g_val, (e.get("audit") or {}).get("passed"), ok=(g_val is not None))
    if (run_dir / "state.json").exists():
        s = _load(run_dir / "state.json", stats)
        for isl in (s.get("islands") if isinstance(s, dict) else None) or []:
            if not isinstance(isl, dict):
                continue
            for e in isl.get("members") or []:
                if isinstance(e, dict):
                    g_val = _finite(e.get("g_net"))
                    add("island", e.get("genome"), g_val, (e.get("audit") or {}).get("passed"), ok=(g_val is not None))
            for e in isl.get("failures") or []:
                if isinstance(e, dict) and e.get("genome") is not None:
                    add("failure", e.get("genome"), ok=False)
    if (run_dir / "synth.jsonl").exists():         # a core_synth labelling run
        try:
            lines = (run_dir / "synth.jsonl").read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            stats["unreadable"] += 1
            lines = []
        for line in lines:
            try:
                e = json.loads(line)
            except ValueError:
                stats["unreadable"] += 1
                continue
            if isinstance(e, dict):
                g_val = _finite(e.get("g_net")) if e.get("ok") else None
                syn_ok = (bool(e.get("ok")) and g_val is not None) if "ok" in e else (g_val is not None)
                add("synthetic", e.get("genome"), g_val, ok=syn_ok)
    for f in sorted(run_dir.glob("llm/*.json")):
        obj = _load(f, stats)
        reply = obj.get("reply") if isinstance(obj, dict) else None
        answer = reply.get("answer") if isinstance(reply, dict) else None
        for child in parse_children(answer if isinstance(answer, str) else ""):
            add("llm", child, ok=None)
    return out


def run_bar(run_dir: Path) -> Optional[float]:
    """The human bar a run measured its G against (progress.json), or None."""
    f = Path(run_dir) / "progress.json"
    p = _load(f, Counter()) if f.exists() else None
    b = _finite(p.get("bar")) if isinstance(p, dict) else None
    return b if b and b > 0 else None


def _score(r: Record) -> float:
    return r.g_net / r.bar if r.bar else r.g_net


def _better(a: Record, b: Record) -> Record:
    """Of two records with the same key, the one with a G (the higher G/bar, raw G for a run without a bar)."""
    if b.g_net is not None and (a.g_net is None or _score(b) > _score(a)):
        return b
    return a


def _seed(seed: int, key: str) -> int:
    return int(hashlib.sha256(f"{seed}:{key}".encode()).hexdigest()[:8], 16)


def _stage_edges(g: Genome) -> List[Tuple[str, str, str]]:
    return [(x.type, x.nodes[0], x.nodes[1]) for x in g.components]


def _stage_hash(edges: Sequence[Tuple[str, str, str]]) -> str:
    """Canonical hash of a power stage's component graph (values, diode models, detectors, phases ignored)."""
    if not edges:
        return "empty"
    inc: Dict[str, List[Tuple[str, str]]] = {}
    nodes = sorted({u for _, u, v in edges} | {v for _, u, v in edges})
    for t, u, v in edges:
        polar = t in ("D", "S")
        inc.setdefault(u, []).append((f"{t}/{'0' if polar else '-'}", v))
        inc.setdefault(v, []).append((f"{t}/{'1' if polar else '-'}", u))

    def h16(s: str) -> str:
        return hashlib.sha256(s.encode()).hexdigest()[:16]

    def refine(colors: Dict[str, str]) -> Dict[str, str]:
        while True:
            nxt = {
                n: c if n in RESERVED_NODES else
                h16(c + "|" + ";".join(sorted(f"{r}:{colors[o]}" for r, o in inc.get(n, ()))))
                for n, c in colors.items()
            }
            if len(set(nxt.values())) == len(set(colors.values())):
                return nxt
            colors = nxt

    def render(colors: Dict[str, str]) -> str:
        rank = {c: k for k, c in enumerate(sorted({colors[n] for n in colors if n not in RESERVED_NODES}))}
        node = lambda n: n if n in RESERVED_NODES else f"n{rank[colors[n]]}"
        parts = []
        for t, u, v in edges:
            a, b = node(u), node(v)
            if t not in ("D", "S") and a > b:
                a, b = b, a
            parts.append(f"{t}({a},{b})")
        return ";".join(sorted(parts))

    start = refine({n: (n if n in RESERVED_NODES else "int") for n in nodes})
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
            r = render(colors)
            if best[0] is None or r < best[0]:
                best[0] = r
            return leaves[0] <= _STAGE_MAX_LEAVES
        for v in groups[tied[0]]:
            c2 = dict(colors)
            c2[v] = h16(c2[v] + "*")
            if not search(refine(c2)):
                return False
        return True

    if not search(start):
        return "wl-" + h16(render(start))
    return h16(best[0])


def _contract_variants(edges: Sequence[Tuple[str, str, str]]) -> List[List[Tuple[str, str, str]]]:
    """All component graphs obtained by contracting one component onto a non-reserved endpoint (inverse of series)."""
    out: List[List[Tuple[str, str, str]]] = []
    for i, (_t, u, v) in enumerate(edges):
        rest = [e for j, e in enumerate(edges) if j != i]
        for src, dst in ((u, v), (v, u)):
            if src in RESERVED_NODES or src == dst:
                continue
            merged = [(t, dst if a == src else a, dst if b == src else b) for t, a, b in rest]
            if all(a != b for _, a, b in merged):
                out.append(merged)
    return out


def _is_passive_diode(comp) -> bool:
    return comp.type == "D" and comp.model != "DACT"


def _is_active_device(comp) -> bool:
    return comp.type == "S" or (comp.type == "D" and comp.model == "DACT")


def strip_passive_coldstart(g: Genome) -> Genome:
    """Return a deep copy of g with auxiliary passive cold-start branches stripped (never mutating g).

    Applies only when g contains at least one active power device (switch S or active diode DACT),
    leaving purely passive circuits (e.g. passive FBR, Greinacher, Cockcroft-Walton) intact:
      1. Passive-only internal sub-branches: connected components of internal (non-reserved) nodes
         that touch zero Detector nodes, zero S/L/DACT components, zero phase `lc` references, and
         include at least one passive diode (DSCH/DSI/DZ33) — strips Greinacher, CW2, and clamped
         startup charge pumps while preserving RC peak detectors (`_lag`).
      2. Direct-to-hub passive diodes (DSCH/DSI/DZ33) connecting two reserved hubs {0, pzp, pzn, out}
         or parallel to an existing directed DACT edge — strips parallel passive FBRs, bypass diodes,
         and output Zener clamps.
      3. Output storage capacitors C across {out, 0} not referenced in any phase `lc`; plus, when at
         least one passive startup diode was stripped, non-`lc` reserved-hub-only capacitors (e.g.
         Delon/Karthaus doubler midpoint caps across {pzn, out} and {pzn, 0}).
    """
    if not any(_is_active_device(x) for x in g.components):
        return copy.deepcopy(g)

    det_nodes: Set[str] = {n for d in g.detectors for n in (d.plus, d.minus)}
    lc_ids: Set[str] = {cid for ph in g.phases if ph.lc for cid in ph.lc}
    dact_edges: Set[Tuple[str, str]] = {
        (x.nodes[0], x.nodes[1]) for x in g.components if x.type == "D" and x.model == "DACT"
    }

    # 1. Internal-node connected components (reserved hubs removed as boundary cuts)
    int_adj: Dict[str, Set[str]] = {}
    int_comps: Dict[str, List[int]] = {}
    for idx, x in enumerate(g.components):
        u, v = x.nodes
        if u not in RESERVED_NODES:
            int_adj.setdefault(u, set())
            int_comps.setdefault(u, []).append(idx)
        if v not in RESERVED_NODES:
            int_adj.setdefault(v, set())
            int_comps.setdefault(v, []).append(idx)
        if u not in RESERVED_NODES and v not in RESERVED_NODES and u != v:
            int_adj[u].add(v)
            int_adj[v].add(u)

    drop_idx: Set[int] = set()
    visited: Set[str] = set()
    for start in sorted(int_adj):
        if start in visited:
            continue
        comp_nodes: Set[str] = set()
        stack = [start]
        while stack:
            cur = stack.pop()
            if cur in visited:
                continue
            visited.add(cur)
            comp_nodes.add(cur)
            for nb in int_adj[cur]:
                if nb not in visited:
                    stack.append(nb)
        if comp_nodes & det_nodes:
            continue
        touched = {idx for n in comp_nodes for idx in int_comps.get(n, ())}
        if not touched:
            continue
        all_passive = all(
            (g.components[i].type in ("C", "R") or _is_passive_diode(g.components[i]))
            and g.components[i].id not in lc_ids
            for i in touched
        )
        has_pass_diode = any(_is_passive_diode(g.components[i]) for i in touched)
        if all_passive and has_pass_diode:
            drop_idx |= touched

    # 2. Direct-to-hub passive diodes and passive diodes parallel to DACT
    for idx, x in enumerate(g.components):
        if _is_passive_diode(x):
            u, v = x.nodes
            if (u in RESERVED_NODES and v in RESERVED_NODES) or (u, v) in dact_edges:
                drop_idx.add(idx)

    # 3. Direct storage cap across {out, 0} (and reserved-hub startup caps when passive diodes were stripped)
    stripped_pass_diode = any(_is_passive_diode(g.components[i]) for i in drop_idx)
    for idx, x in enumerate(g.components):
        if x.type == "C" and x.id not in lc_ids:
            u, v = x.nodes
            if {u, v} == {"out", "0"}:
                drop_idx.add(idx)
            elif stripped_pass_diode and u in RESERVED_NODES and v in RESERVED_NODES:
                drop_idx.add(idx)

    if not drop_idx or len(drop_idx) >= len(g.components):
        return copy.deepcopy(g)

    kept = [copy.deepcopy(x) for idx, x in enumerate(g.components) if idx not in drop_idx]
    return Genome(
        name=g.name,
        components=kept,
        detectors=copy.deepcopy(g.detectors),
        phases=copy.deepcopy(g.phases),
        notes=g.notes,
    )


def _stage_entry(edges: Sequence[Tuple[str, str, str]]) -> dict:
    return {
        "n": len(edges),
        "counts": Counter(t for t, _, _ in edges),
        "exact": _stage_hash(edges),
        "del1": {_stage_hash([e for j, e in enumerate(edges) if j != i]) for i in range(len(edges))},
        "contract1": {_stage_hash(m) for m in _contract_variants(edges)},
    }


def _edges_match_entries(edges: Sequence[Tuple[str, str, str]], entries: Sequence[dict]) -> bool:
    n = len(edges)
    counts = Counter(t for t, _, _ in edges)
    stage = None
    del1 = None
    for h in entries:
        if abs(n - h["n"]) > 1:
            continue
        l1 = sum(abs(counts[t] - h["counts"][t]) for t in set(counts) | set(h["counts"]))
        if l1 > 2:
            continue
        if stage is None:
            stage = _stage_hash(edges)
        if stage == h["exact"]:
            return True
        if n == h["n"] + 1:
            if del1 is None:
                del1 = {_stage_hash([e for j, e in enumerate(edges) if j != i]) for i in range(n)}
            if h["exact"] in del1:
                return True
            if any(_stage_hash(m) == h["exact"] for m in _contract_variants(edges)):
                return True
        elif n == h["n"] - 1:
            if stage in h["del1"] or stage in h["contract1"]:
                return True
        else:
            if del1 is None:
                del1 = {_stage_hash([e for j, e in enumerate(edges) if j != i]) for i in range(n)}
            if del1 & h["del1"]:
                return True
    return False


def _core_subgraph_contains(cand_edges: Sequence[Tuple[str, str, str]],
                            target_edges: Sequence[Tuple[str, str, str]]) -> bool:
    """True when target_edges embeds into cand_edges as a labeled edge subgraph (fixing RESERVED_NODES
    and mapping internal nodes injectively). Used only after cold-start stripping when extra passive
    edges remain (e.g. added return resistor + multi-part passive startup branch)."""
    if not target_edges or len(target_edges) > len(cand_edges):
        return False
    t_counts = Counter(t for t, _, _ in target_edges)
    c_counts = Counter(t for t, _, _ in cand_edges)
    if any(c_counts[t] < cnt for t, cnt in t_counts.items()):
        return False

    # Build normalized candidate edge multiset keyed by (type, u, v) with undirected passives sorted
    def norm(t: str, u: str, v: str) -> Tuple[str, str, str]:
        return (t, u, v) if t in ("D", "S") or u <= v else (t, v, u)

    cand_mult = Counter(norm(t, u, v) for t, u, v in cand_edges)
    cand_int = sorted({n for _, u, v in cand_edges for n in (u, v) if n not in RESERVED_NODES})
    targ_int = sorted({n for _, u, v in target_edges for n in (u, v) if n not in RESERVED_NODES})
    if len(targ_int) > len(cand_int):
        return False

    # Quick check on reserved-only target edges before backtracking
    res_req = Counter(norm(t, u, v) for t, u, v in target_edges if u in RESERVED_NODES and v in RESERVED_NODES)
    if any(cand_mult[e] < cnt for e, cnt in res_req.items()):
        return False

    # Degree / incident-type signature pruning on internal nodes
    def sig(edges_list: Sequence[Tuple[str, str, str]], node: str) -> Counter:
        s: Counter = Counter()
        for t, u, v in edges_list:
            if u == node:
                s[(t, 0 if t in ("D", "S") else -1)] += 1
            if v == node:
                s[(t, 1 if t in ("D", "S") else -1)] += 1
        return s

    c_sigs = {n: sig(cand_edges, n) for n in cand_int}
    t_sigs = {n: sig(target_edges, n) for n in targ_int}
    domains = {
        tn: [cn for cn in cand_int if all(c_sigs[cn][k] >= cnt for k, cnt in t_sigs[tn].items())]
        for tn in targ_int
    }
    if any(not dom for dom in domains.values()):
        return False

    order = sorted(targ_int, key=lambda n: len(domains[n]))
    # Pre-group target edges by the latest variable index they depend on
    idx_of = {n: i for i, n in enumerate(order)}
    edges_at: List[List[Tuple[str, str, str]]] = [[] for _ in range(len(order))]
    for t, u, v in target_edges:
        if u in RESERVED_NODES and v in RESERVED_NODES:
            continue
        mi = max(idx_of.get(u, -1), idx_of.get(v, -1))
        edges_at[mi].append((t, u, v))

    rem_mult = dict(cand_mult)
    for e, cnt in res_req.items():
        rem_mult[e] -= cnt

    mapping: Dict[str, str] = {}
    used_c: Set[str] = set()
    budget = [256]

    def backtrack(pos: int) -> bool:
        if pos == len(order):
            return True
        if budget[0] <= 0:
            return False
        tn = order[pos]
        for cn in domains[tn]:
            if cn in used_c:
                continue
            budget[0] -= 1
            mapping[tn] = cn
            used_c.add(cn)
            taken: List[Tuple[str, str, str]] = []
            ok = True
            for t, u, v in edges_at[pos]:
                mu = u if u in RESERVED_NODES else mapping[u]
                mv = v if v in RESERVED_NODES else mapping[v]
                ne = norm(t, mu, mv)
                if rem_mult.get(ne, 0) <= 0:
                    ok = False
                    break
                rem_mult[ne] -= 1
                taken.append(ne)
            if ok and backtrack(pos + 1):
                return True
            for ne in taken:
                rem_mult[ne] += 1
            used_c.remove(cn)
            del mapping[tn]
        return False

    return backtrack(0)


class HoldoutGuard:
    """Detects circuits in the exact 1-edit power-stage neighborhood of any held-out circuit,
    including cold-start-augmented variants (passive FBR, Greinacher, CW2, bypass diodes, C_stor)."""

    def __init__(self, genomes: Sequence[Genome]) -> None:
        self.entries: List[dict] = []
        self._core_targets: List[Tuple[List[Tuple[str, str, str]], bool]] = []
        seen_exact: Set[str] = set()
        for g in genomes:
            for variant in (g, strip_passive_coldstart(g)):
                edges = _stage_edges(variant)
                ent = _stage_entry(edges)
                if ent["exact"] not in seen_exact:
                    seen_exact.add(ent["exact"])
                    self.entries.append(ent)
            stripped = strip_passive_coldstart(g)
            has_active = any(_is_active_device(x) for x in stripped.components)
            self._core_targets.append((_stage_edges(stripped), has_active))

    def is_neighbor(self, g: Genome) -> bool:
        raw_edges = _stage_edges(g)
        if _edges_match_entries(raw_edges, self.entries):
            return True
        stripped = strip_passive_coldstart(g)
        stripped_edges = _stage_edges(stripped)
        if len(stripped_edges) != len(raw_edges) and _edges_match_entries(stripped_edges, self.entries):
            return True
        # Active-core subgraph check: if g has auxiliary passive cold-start parts stripped (or extra
        # non-detector passive-only parts), verify no held-out active core embeds verbatim inside it.
        if len(stripped_edges) != len(raw_edges):
            for t_edges, t_active in self._core_targets:
                if t_active and len(stripped_edges) > len(t_edges) and _core_subgraph_contains(stripped_edges, t_edges):
                    # Only treat extra remaining edges as cold-start leakage if ALL extra edges are
                    # non-detector passive components (never flag distinct active topologies!).
                    t_act_counts = Counter(t for t, _, _ in t_edges if t in ("S", "L"))
                    s_act_counts = Counter(t for t, _, _ in stripped_edges if t in ("S", "L"))
                    if s_act_counts == t_act_counts:
                        det_int = {n for d in stripped.detectors for n in (d.plus, d.minus) if n not in RESERVED_NODES}
                        if not det_int:
                            return True
        return False


def _passes_quality(r: Record, min_g: Optional[float], only_ok: bool, keep_seeds: bool) -> bool:
    if min_g is None and not only_ok:
        return True
    if r.ok is False:
        return False
    if keep_seeds and r.source in _SEED_SOURCES and (r.ok is True or (r.g_net is None and r.ok is None)):
        return True
    if only_ok and r.ok is not True:
        return False
    if min_g is not None and (r.g_net is None or r.g_net < min_g):
        return False
    return True


def _resolve_seed_calibration(seed_arena: str, seed_calibration: Optional[Path],
                              run_dirs: Sequence[Path], stats: Counter) -> Tuple[Optional[dict], Optional[float]]:
    if seed_calibration is not None:
        cal = _load(Path(seed_calibration), stats)
        if not isinstance(cal, dict):
            return None, None
        hb = cal.get("human_bar") if isinstance(cal.get("human_bar"), dict) else {}
        bar_ok = (hb.get("arena") == seed_arena
                  or (hb.get("arena") is None and cal.get("arena") in (None, seed_arena)))
        bar = _finite(hb.get("bar")) if bar_ok else None
        return cal, (bar if bar and bar > 0 else None)
    cals: List[dict] = []
    for d in run_dirs:
        cf = Path(d) / "calibration.json"
        if cf.exists():
            c = _load(cf, stats)
            if isinstance(c, dict):
                cals.append(c)

    def _matches(c: dict) -> bool:
        hb = c.get("human_bar") if isinstance(c.get("human_bar"), dict) else {}
        if hb.get("arena") == seed_arena:
            return True
        return c.get("arena") == seed_arena and hb.get("arena") in (None, seed_arena)

    def _has_fitted(c: dict) -> bool:
        return isinstance(c.get("fitted"), dict) and (bool(c.get("fitted")) or not c.get("fake"))

    for pred in (lambda c: _matches(c) and _has_fitted(c), _matches):
        for c in cals:
            if pred(c):
                hb = c.get("human_bar") if isinstance(c.get("human_bar"), dict) else {}
                bar = _finite(hb.get("bar"))
                return c, (bar if bar and bar > 0 else None)
    for c in cals:
        if _has_fitted(c):
            hb = c.get("human_bar") if isinstance(c.get("human_bar"), dict) else {}
            bar = _finite(hb.get("bar")) if (c.get("arena") is None and hb.get("arena") in (None, seed_arena)) else None
            return c, (bar if bar and bar > 0 else None)
    return None, None


def build(run_dirs: Sequence[Path], out: Path, augment_n: int = 32, seed: int = 0,
          holdout: Sequence[str] = ("sece",), val_mod: int = 10,
          min_g: Optional[float] = None, exclude_sources: Sequence[str] = (),
          keep_seeds: bool = True, only_ok: bool = False,
          holdout_protect: bool = False, seed_arena: Optional[str] = None,
          seed_calibration: Optional[Path] = None) -> dict:
    lib = dict(library(), **literature())
    unknown = [h for h in holdout if h not in lib]
    if unknown:
        raise ValueError(f"unknown holdout circuit(s) {', '.join(unknown)}; choose from {', '.join(sorted(lib))}")
    held = {core_hash(lib[h]) for h in holdout}
    guard = HoldoutGuard([lib[h] for h in holdout]) if holdout_protect and holdout else None
    excluded = set(exclude_sources)
    stats: Counter = Counter()
    merged: Dict[str, Record] = {}
    for r in human_records(stats) + [r for d in run_dirs for r in run_records(Path(d), stats)]:
        if r.source in excluded and r.hash not in held:
            stats["filtered_source"] += 1
            continue
        merged[r.key] = _better(merged[r.key], r) if r.key in merged else r

    def split(r: Record) -> str:
        if r.hash in held:
            return "heldout"
        hx = r.hash[3:] if r.hash.startswith("wl-") else r.hash
        return "val" if int(hx, 16) % val_mod == 0 else "train"

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    recs = [merged[k] for k in sorted(merged)]
    if seed_arena is not None:
        from .evo_arena import apply_calibration, arena
        from .fast_solver import fast_evaluate_genome
        a_seed = arena(seed_arena)
        cal, cal_bar = _resolve_seed_calibration(seed_arena, seed_calibration, run_dirs, stats)
        if cal is not None:
            a_seed = apply_calibration(a_seed, cal)
        for r in recs:
            if r.source in _SEED_SOURCES and r.ok is None:
                fev = fast_evaluate_genome(parse_genome(r.genome), a_seed, n_cycles=16, avg_cycles=4)
                r.ok = bool(fev.ok and fev.feasible and fev.g_net > 0)
                r.g_net = fev.g_net if (fev.ok and fev.feasible) else 0.0
                if r.bar is None and cal_bar is not None:
                    r.bar = cal_bar
    n_rec, n_seq, longest = Counter(), Counter(), 0
    with (out / "genomes.jsonl").open("w", encoding="utf-8", newline="\n") as fg, \
            (out / "sequences.jsonl").open("w", encoding="utf-8", newline="\n") as fs:
        for r in recs:
            g = parse_genome(r.genome)
            sp = split(r)
            if sp != "heldout":
                if not _passes_quality(r, min_g, only_ok, keep_seeds):
                    stats["filtered_quality"] += 1
                    continue
                if guard is not None and guard.is_neighbor(g):
                    stats["filtered_holdout_neighbor"] += 1
                    continue
            toks = encode(g)
            longest = max(longest, len(toks))
            n_rec[sp] += 1
            fg.write(json.dumps(dict(asdict(r), split=sp, tokens=" ".join(toks))) + "\n")
            if sp == "heldout":
                continue
            for s in augment(g, augment_n, _seed(seed, r.key)):
                longest = max(longest, len(s))
                n_seq[sp] += 1
                fs.write(json.dumps({
                    "key": r.key, "split": sp, "source": r.source,
                    "g_net": r.g_net, "bar": r.bar, "ok": r.ok, "tokens": " ".join(s),
                }) + "\n")
    st = {"invalid": stats["invalid"], "untokenizable": stats["untokenizable"], "unreadable": stats["unreadable"],
          "by_source": {k[7:]: v for k, v in sorted(stats.items()) if k.startswith("source:")},
          "filtered": {"source": stats["filtered_source"], "quality": stats["filtered_quality"],
                       "holdout_neighbor": stats["filtered_holdout_neighbor"]},
          "filters": {"min_g": min_g, "exclude_sources": list(exclude_sources), "keep_seeds": keep_seeds,
                      "only_ok": only_ok, "holdout_protect": holdout_protect, "seed_arena": seed_arena,
                      "seed_calibration": None if seed_calibration is None else str(seed_calibration)},
          "records": {k: n_rec[k] for k in ("train", "val", "heldout")},
          "sequences": {k: n_seq[k] for k in ("train", "val")}, "longest": longest,
          "bars": {Path(d).name: run_bar(Path(d)) for d in run_dirs},
          "holdout": list(holdout), "augment": augment_n, "seed": seed, "runs": [str(d) for d in run_dirs]}
    (out / "vocab.json").write_text(json.dumps(VOCAB), encoding="utf-8")
    (out / "stats.json").write_text(json.dumps(st, indent=1) + "\n", encoding="utf-8")
    return st


def _args() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="Build the core model's training data from the human library and "
                                             "evolution run folders (no simulation unless --seed-arena is set).")
    ap.add_argument("--runs", nargs="*", default=[], help="evolution run folders (runs/evo/<name>)")
    ap.add_argument("--out", required=True, help="output folder")
    ap.add_argument("--augment", type=int, default=32, help="sequences per genome (random walks)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--holdout", nargs="*", default=["sece"], help="library circuits kept out of training")
    ap.add_argument("--min-g", type=float, default=None,
                    help="drop records whose g_net is None or < MIN_G (keeping human/literature seeds unless "
                         "--no-keep-seeds or excluded)")
    ap.add_argument("--exclude-sources", nargs="*", default=[],
                    help="drop records from these sources (e.g. failure llm)")
    ap.add_argument("--no-keep-seeds", action="store_true",
                    help="when filtering with --min-g or --only-ok, also drop unsimulated human/literature seeds")
    ap.add_argument("--only-ok", action="store_true",
                    help="drop failed simulations (ok=False) and unsimulated non-seeds")
    ap.add_argument("--holdout-protect", action="store_true",
                    help="exclude training/val circuits within 1 structural edit of any held-out circuit")
    ap.add_argument("--seed-arena", default=None,
                    help="evaluate unsimulated human/literature seeds in this arena with fast_solver "
                         "(labeling ok and g_net, and dropping rating-violating seeds when --only-ok is set)")
    ap.add_argument("--seed-calibration", default=None,
                    help="calibration.json whose fitted arena parameters and human bar are applied to --seed-arena "
                         "(auto-discovered from --runs when omitted)")
    return ap


def main(argv: Optional[Sequence[str]] = None) -> int:
    a = _args().parse_args(argv)
    st = build([Path(d) for d in a.runs], Path(a.out), a.augment, a.seed, a.holdout,
               min_g=a.min_g, exclude_sources=a.exclude_sources, keep_seeds=not a.no_keep_seeds,
               only_ok=a.only_ok, holdout_protect=a.holdout_protect, seed_arena=a.seed_arena,
               seed_calibration=Path(a.seed_calibration) if a.seed_calibration else None)
    print(json.dumps(st))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
