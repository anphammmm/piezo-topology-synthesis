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
from typing import Dict, List, Optional, Sequence

from .circuit import CircuitError
from .core_canon import core_hash
from .core_library import literature
from .core_tokens import VOCAB, TokenError, augment, encode, library, value_bin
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
    for d in g.detectors:
        if d.hyst > 0:
            groups.setdefault("hyst", []).append(value_bin("hyst", d.hyst))
    return ";".join(f"{k}={','.join(map(str, sorted(v)))}" for k, v in sorted(groups.items()))


def _finite(x) -> Optional[float]:
    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) else None


def _make(source: str, run: str, raw, g_net, audit_passed, stats: Counter,
          bar: Optional[float] = None) -> Optional[Record]:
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
    return Record(source, run, g.name, core_hash(g), record_key(g), _finite(g_net),
                  None if audit_passed is None else bool(audit_passed), raw if isinstance(raw, dict) else {}, bar)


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

    def add(source, raw, g_net=None, audit_passed=None):
        r = _make(source, run, raw, g_net, audit_passed, stats, bar)
        if r:
            out.append(r)

    if (run_dir / "archive.json").exists():
        a = _load(run_dir / "archive.json", stats)
        for e in (a.get("entries") if isinstance(a, dict) else None) or []:
            if isinstance(e, dict):
                add("archive", e.get("genome"), e.get("g_net"), (e.get("audit") or {}).get("passed"))
    if (run_dir / "state.json").exists():
        s = _load(run_dir / "state.json", stats)
        for isl in (s.get("islands") if isinstance(s, dict) else None) or []:
            if not isinstance(isl, dict):
                continue
            for e in isl.get("members") or []:
                if isinstance(e, dict):
                    add("island", e.get("genome"), e.get("g_net"), (e.get("audit") or {}).get("passed"))
            for e in isl.get("failures") or []:
                if isinstance(e, dict) and e.get("genome") is not None:
                    add("failure", e.get("genome"))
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
                add("synthetic", e.get("genome"), e.get("g_net") if e.get("ok") else None)
    for f in sorted(run_dir.glob("llm/*.json")):
        obj = _load(f, stats)
        reply = obj.get("reply") if isinstance(obj, dict) else None
        answer = reply.get("answer") if isinstance(reply, dict) else None
        for child in parse_children(answer if isinstance(answer, str) else ""):
            add("llm", child)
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


def build(run_dirs: Sequence[Path], out: Path, augment_n: int = 32, seed: int = 0,
          holdout: Sequence[str] = ("sece",), val_mod: int = 10) -> dict:
    lib = dict(library(), **literature())
    unknown = [h for h in holdout if h not in lib]
    if unknown:
        raise ValueError(f"unknown holdout circuit(s) {', '.join(unknown)}; choose from {', '.join(sorted(lib))}")
    held = {core_hash(lib[h]) for h in holdout}
    stats: Counter = Counter()
    merged: Dict[str, Record] = {}
    for r in human_records(stats) + [r for d in run_dirs for r in run_records(Path(d), stats)]:
        merged[r.key] = _better(merged[r.key], r) if r.key in merged else r

    def split(r: Record) -> str:
        return "heldout" if r.hash in held else "val" if int(r.hash, 16) % val_mod == 0 else "train"

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    recs = [merged[k] for k in sorted(merged)]
    n_rec, n_seq, longest = Counter(), Counter(), 0
    with (out / "genomes.jsonl").open("w", encoding="utf-8", newline="\n") as fg, \
            (out / "sequences.jsonl").open("w", encoding="utf-8", newline="\n") as fs:
        for r in recs:
            g = parse_genome(r.genome)
            sp = split(r)
            toks = encode(g)
            longest = max(longest, len(toks))
            n_rec[sp] += 1
            fg.write(json.dumps(dict(asdict(r), split=sp, tokens=" ".join(toks))) + "\n")
            if sp == "heldout":
                continue
            for s in augment(g, augment_n, _seed(seed, r.key)):
                longest = max(longest, len(s))
                n_seq[sp] += 1
                fs.write(json.dumps({"key": r.key, "split": sp, "tokens": " ".join(s)}) + "\n")
    st = {"invalid": stats["invalid"], "untokenizable": stats["untokenizable"], "unreadable": stats["unreadable"],
          "by_source": {k[7:]: v for k, v in sorted(stats.items()) if k.startswith("source:")},
          "records": {k: n_rec[k] for k in ("train", "val", "heldout")},
          "sequences": {k: n_seq[k] for k in ("train", "val")}, "longest": longest,
          "bars": {Path(d).name: run_bar(Path(d)) for d in run_dirs},
          "holdout": list(holdout), "augment": augment_n, "seed": seed, "runs": [str(d) for d in run_dirs]}
    (out / "vocab.json").write_text(json.dumps(VOCAB), encoding="utf-8")
    (out / "stats.json").write_text(json.dumps(st, indent=1) + "\n", encoding="utf-8")
    return st


def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Build the core model's training data from the human library and "
                                             "evolution run folders (no simulation).")
    ap.add_argument("--runs", nargs="*", default=[], help="evolution run folders (runs/evo/<name>)")
    ap.add_argument("--out", required=True, help="output folder")
    ap.add_argument("--augment", type=int, default=32, help="sequences per genome (random walks)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--holdout", nargs="*", default=["sece"], help="library circuits kept out of training")
    a = ap.parse_args(argv)
    st = build([Path(d) for d in a.runs], Path(a.out), a.augment, a.seed, a.holdout)
    print(json.dumps(st))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
