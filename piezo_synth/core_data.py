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
import hashlib
import json
import math
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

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


class HoldoutGuard:
    """Detects circuits in the exact 1-edit power-stage neighborhood of any held-out circuit."""

    def __init__(self, genomes: Sequence[Genome]) -> None:
        self.entries = []
        for g in genomes:
            edges = _stage_edges(g)
            self.entries.append({
                "n": len(edges),
                "counts": Counter(t for t, _, _ in edges),
                "exact": _stage_hash(edges),
                "del1": {_stage_hash([e for j, e in enumerate(edges) if j != i]) for i in range(len(edges))},
                "contract1": {_stage_hash(m) for m in _contract_variants(edges)},
            })

    def is_neighbor(self, g: Genome) -> bool:
        edges = _stage_edges(g)
        n = len(edges)
        counts = Counter(t for t, _, _ in edges)
        stage = None
        del1 = None
        for h in self.entries:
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
