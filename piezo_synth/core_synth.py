"""Synthetic corpus of the core model (proposal, data source (c)): random but grammatical mutations of the human
library and the published circuits, each labelled with its arena G by LTspice.

A mutant is 1..max_ops random operators applied to a seed or to an earlier mutant (so walks go several steps
from the seeds). Operators change the circuit (add, remove, rewire a part, put a part in series) and its program
(values, durations, detectors, triggers, which switches a phase closes, add or remove a phase). A mutant is kept
only if it passes structure_problems, encodes as tokens and is new (core_data.record_key: structure plus value
bins). Class limits are not enforced (most published circuits are outside the arena's class): each row says
whether the mutant is in class. G is measured at the mutant's own values (evaluate_genome, best V_rect), without
CMA-ES sizing and without the audit.

    python3 -u -m piezo_synth.core_synth --arena yue2024_sshi --calibration runs/evo/yue2024-s1/calibration.json \\
        --n 2000 --out runs/core_synth/s0

Runs LTspice: only as a Panda job, and only when no other LTspice job runs. Resumable: corpus.jsonl (fixed by
--seed and the seeds) is written once and extended by a larger --n; synth.jsonl gets one line per labelled
genome; a rerun labels only what is missing. --fake: analytic stand-in for LTspice (numbers are not simulations).
core_data reads synth.jsonl as source "synthetic", with the bar from progress.json."""
from __future__ import annotations

import argparse
import copy
import json
import math
import random
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Callable, Dict, List, Optional, Sequence, Tuple

from .circuit import CircuitError
from .core_canon import core_hash
from .core_data import record_key
from .core_library import literature
from .core_tokens import TokenError, decode, decode_v2, encode, library
from .evo_arena import arena
from .evo_eval import audit, evaluate_genome
from .evo_genome import (CP_REF, DIODE_MODELS, DUR_LIMITS, HYST_LIMITS, MAX_DETECTORS, Genome, hardware,
                         hidden_node, parse_genome, structure_problems, to_dict, validate_genome)
from .spec import LIMITS

OPS = ("value", "timing", "detector", "trigger", "switch_set", "add_phase", "remove_phase",
       "add_part", "remove_part", "rewire", "series")
RESERVED = ("0", "pzp", "pzn", "out")
NEW_VALUE = {"R": (10.0, 1e7), "C": (1e-10, 1e-6), "L": (1e-5, 1e-3)}   # log-uniform range of a new part
NEW_ABS = (1e-7, 1e-4)                                               # s, a new abs duration
PART_TYPES = ("R", "C", "L", "D", "S")


# ---------------------------------------------------------------- helpers on the genome dict
def _log_uniform(rng: random.Random, lo: float, hi: float) -> float:
    return math.exp(rng.uniform(math.log(lo), math.log(hi)))


def _clamp(v: float, lim: Tuple[float, float]) -> float:
    return min(max(v, lim[0]), lim[1])


def _nodes(d: dict) -> List[str]:
    return sorted(set(RESERVED) | {n for x in d["components"] for n in x["nodes"]})


def _ids(d: dict) -> set:
    return {i["id"].lower() for k in ("components", "detectors", "phases") for i in d[k]}


def _new_id(d: dict, prefix: str) -> str:
    used, k = _ids(d), 1
    while f"{prefix}{k}".lower() in used:
        k += 1
    return f"{prefix}{k}"


def _new_node(d: dict) -> str:
    used, k = set(_nodes(d)), 1
    while f"y{k}" in used:
        k += 1
    return f"y{k}"


def _of(d: dict, t: str) -> List[dict]:
    return [x for x in d["components"] if x["type"] == t]


def _part(d: dict, rng: random.Random, t: str, a: str, b: str) -> Optional[dict]:
    """A new part of type t from a to b; a switch also joins a random phase (None if there is no phase)."""
    x = {"id": _new_id(d, t), "type": t, "nodes": [a, b]}
    if t in NEW_VALUE:
        x["value"] = _log_uniform(rng, *NEW_VALUE[t])
    elif t == "D":
        x["model"] = rng.choice(DIODE_MODELS)
    elif t == "S":
        if not d["phases"]:
            return None
        rng.choice(d["phases"])["switches"].append(x["id"])
    return x


def _sensed(d: dict) -> List[str]:
    return [n for n in _nodes(d) if not hidden_node(n)]


# ---------------------------------------------------------------- operators (each edits d, False if not possible)
def _op_value(d, rng):
    xs = [x for x in d["components"] if x["type"] in NEW_VALUE]
    if not xs:
        return False
    x = rng.choice(xs)
    x["value"] = _clamp(x["value"] * 10 ** rng.gauss(0, 0.5), LIMITS[x["type"]])
    return True


def _op_timing(d, rng):
    if not d["phases"]:
        return False
    ph = rng.choice(d["phases"])
    ls = [x["id"] for x in _of(d, "L")]
    if rng.random() < 0.2:                       # switch between an absolute and an L-C duration
        if ph["dur_kind"] == "lc":
            ph.update(dur_kind="abs", dur=_log_uniform(rng, *NEW_ABS))
            ph.pop("lc", None)
        elif ls:
            cs = [x["id"] for x in _of(d, "C")] + [CP_REF]
            ph.update(dur_kind="lc", dur=rng.uniform(0.3, 1.5), lc=[rng.choice(ls), rng.choice(cs)])
        else:
            return False
        return True
    sigma = 0.4 if ph["dur_kind"] == "abs" else 0.2
    ph["dur"] = _clamp(ph["dur"] * 10 ** rng.gauss(0, sigma), DUR_LIMITS[ph["dur_kind"]])
    return True


def _op_detector(d, rng):
    if not d["detectors"]:
        return False
    z = rng.choice(d["detectors"])
    k = rng.randrange(4)
    if k == 0:
        z["edge"] = "fall" if z["edge"] == "rise" else "rise"
    elif k == 1:
        z["plus"], z["minus"] = z["minus"], z["plus"]
    elif k == 2:
        side = rng.choice(("plus", "minus"))
        other = z["minus"] if side == "plus" else z["plus"]
        choices = [n for n in _sensed(d) if n not in (z[side], other)]
        if not choices:
            return False
        z[side] = rng.choice(choices)
    elif z.get("hyst"):
        z.pop("hyst")
    else:
        z["hyst"] = _log_uniform(rng, *HYST_LIMITS)
    return True


def _op_trigger(d, rng):
    if not d["phases"]:
        return False
    ph = rng.choice(d["phases"])
    choices = [z["id"] for z in d["detectors"]] + [f"end:{p['id']}" for p in d["phases"] if p is not ph]
    choices = [c for c in choices if c != ph["trigger"]]
    if not choices:
        return False
    ph["trigger"] = rng.choice(choices)
    return True


def _op_switch_set(d, rng):
    sw = [x["id"] for x in _of(d, "S")]
    if not d["phases"] or not sw:
        return False
    ph, s = rng.choice(d["phases"]), rng.choice(sw)
    if s in ph["switches"]:
        ph["switches"].remove(s)
    else:
        ph["switches"].append(s)
    return True


def _op_add_phase(d, rng):
    triggers = [z["id"] for z in d["detectors"]] + [f"end:{p['id']}" for p in d["phases"]]
    if len(d["detectors"]) < MAX_DETECTORS and (not triggers or rng.random() < 0.3):
        nodes = _sensed(d)
        a, b = rng.sample(nodes, 2)
        z = {"id": _new_id(d, "Z"), "plus": a, "minus": b, "edge": rng.choice(("rise", "fall"))}
        d["detectors"].append(z)
        triggers = [z["id"]]
    if not triggers:
        return False
    sw = [x["id"] for x in _of(d, "S")]
    ph = {"id": _new_id(d, "P"), "trigger": rng.choice(triggers),
          "switches": rng.sample(sw, rng.randint(1, min(2, len(sw)))) if sw else [],
          "dur_kind": "abs", "dur": _log_uniform(rng, *NEW_ABS)}
    d["phases"].append(ph)
    return True


def _op_remove_phase(d, rng):
    if not d["phases"]:
        return False
    ph = rng.choice(d["phases"])
    d["phases"].remove(ph)
    for p in d["phases"]:                         # phases that followed it now follow its trigger
        if p["trigger"] == f"end:{ph['id']}":
            p["trigger"] = ph["trigger"]
    used = {p["trigger"] for p in d["phases"]}
    d["detectors"] = [z for z in d["detectors"] if z["id"] in used]
    return True


def _op_add_part(d, rng):
    a, b = rng.sample(_nodes(d), 2)
    x = _part(d, rng, rng.choice(PART_TYPES), a, b)
    if x is None:
        return False
    d["components"].append(x)
    return True


def _op_remove_part(d, rng):
    if len(d["components"]) < 2:
        return False
    x = rng.choice(d["components"])
    if any(p.get("lc") and x["id"] in p["lc"] for p in d["phases"]):
        return False
    d["components"].remove(x)
    for p in d["phases"]:
        if x["id"] in p["switches"]:
            p["switches"].remove(x["id"])
    return True


def _op_rewire(d, rng):
    x = rng.choice(d["components"])
    i = rng.randrange(2)
    choices = [n for n in _nodes(d) if n not in x["nodes"]]
    if not choices:
        return False
    x["nodes"][i] = rng.choice(choices)
    return True


def _op_series(d, rng):
    x = rng.choice(d["components"])
    i = rng.randrange(2)
    old, new = x["nodes"][i], _new_node(d)
    y = _part(d, rng, rng.choice(PART_TYPES), new, old)
    if y is None:
        return False
    x["nodes"][i] = new
    d["components"].append(y)
    return True


_OP: Dict[str, Callable[[dict, random.Random], bool]] = {
    "value": _op_value, "timing": _op_timing, "detector": _op_detector, "trigger": _op_trigger,
    "switch_set": _op_switch_set, "add_phase": _op_add_phase, "remove_phase": _op_remove_phase,
    "add_part": _op_add_part, "remove_part": _op_remove_part, "rewire": _op_rewire, "series": _op_series}


# ---------------------------------------------------------------- mutation and corpus
def _check(d: dict) -> Optional[Genome]:
    try:
        g = parse_genome(d)
    except (CircuitError, TypeError, ValueError, KeyError, AttributeError):
        return None
    if structure_problems(g):
        return None
    try:
        encode(g)
    except TokenError:
        return None
    return g


def mutate(g: Genome, rng: random.Random, n_ops: int = 1, max_tries: int = 80) -> Optional[Tuple[Genome, List[str]]]:
    """A valid, tokenizable genome n_ops random operators away from g, with a new record_key; None if max_tries
    attempts all fail. g itself is not changed."""
    base, key0 = to_dict(g), record_key(g)
    for _ in range(max_tries):
        d, ops = copy.deepcopy(base), []
        for _ in range(n_ops):
            op = rng.choice(OPS)
            if not _OP[op](d, rng):
                break
            ops.append(op)
        else:
            child = _check(d)
            if child is not None and record_key(child) != key0:
                return child, ops
    return None


def seeds(holdout: Sequence[str] = ("sece",)) -> Dict[str, Genome]:
    """The human and published circuits mutants start from, without the held-out ones (core_data holds them out
    to test whether the model rediscovers them: their mutants must not be in the training data either)."""
    return {k: g for k, g in dict(library(), **literature()).items() if k not in set(holdout)}


def corpus(seed_genomes: Dict[str, Genome], n: int, seed: int, max_ops: int = 3,
           p_seed: float = 0.5) -> List[dict]:
    """n distinct mutants, named syn-00001..; each entry {name, parent, ops, genome}. The parent is a seed with
    probability p_seed, else an earlier mutant. Deterministic in (seeds, seed); a larger n extends a smaller one."""
    rng = random.Random(seed)
    pool = sorted(seed_genomes.items())
    seen = {record_key(g) for g in seed_genomes.values()}
    out: List[dict] = []
    made: List[Tuple[str, Genome]] = []
    misses = 0
    while len(out) < n and misses < 100 * n + 1000:
        pname, pg = rng.choice(made) if made and rng.random() > p_seed else rng.choice(pool)
        r = mutate(pg, rng, n_ops=rng.randint(1, max_ops))
        if r is None:
            misses += 1
            continue
        child, ops = r
        key = record_key(child)
        if key in seen:
            misses += 1
            continue
        seen.add(key)
        child.name = f"syn-{len(out) + 1:05d}"
        out.append({"name": child.name, "parent": pname, "ops": ops, "genome": child})
        made.append((child.name, child))
    return out


# ---------------------------------------------------------------- labelling run
def _read_jsonl(f: Path) -> List[dict]:
    if not f.exists():
        return []
    rows = []
    for line in f.read_text(encoding="utf-8").splitlines():
        try:
            rows.append(json.loads(line))
        except ValueError:
            pass                                   # a line cut by a killed job
    return rows


def _corpus_file(out: Path, n: int, seed: int, max_ops: int, holdout: Sequence[str]) -> Optional[List[dict]]:
    """The corpus of this run folder, extended to n; None if it was made with other settings or seeds."""
    f, meta_f = out / "corpus.jsonl", out / "corpus_meta.json"
    meta = {"seed": seed, "max_ops": max_ops, "holdout": list(holdout)}
    if meta_f.exists() and json.loads(meta_f.read_text(encoding="utf-8")) != meta:
        return None
    meta_f.write_text(json.dumps(meta), encoding="utf-8")
    stored = _read_jsonl(f)
    if len(stored) >= n:
        return [dict(e, genome=parse_genome(e["genome"])) for e in stored[:n]]
    fresh = corpus(seeds(holdout), n, seed, max_ops)
    for old, new in zip(stored, fresh):
        if old["name"] != new["name"] or old["key"] != record_key(new["genome"]):
            return None
    f.write_text("".join(json.dumps({"name": e["name"], "parent": e["parent"], "ops": e["ops"],
                                     "key": record_key(e["genome"]), "genome": to_dict(e["genome"])}) + "\n"
                         for e in fresh), encoding="utf-8")
    return fresh


def _finite_or_none(v: Optional[float]) -> Optional[float]:
    if v is None:
        return None
    return float(v) if math.isfinite(v) else None


def _load_samples_jsonl(path: Path, n: int) -> List[dict]:
    """Load up to n unique valid genomes from a core_train samples.jsonl (token strings) or genomes.jsonl."""
    out: List[dict] = []
    seen: set = set()
    for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if len(out) >= n:
            break
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        if obj is None:
            continue
        g: Optional[Genome] = None
        parent = "core_sample"
        if isinstance(obj, str):
            toks = obj.split()
            for dec in (decode, decode_v2):
                try:
                    g = dec(toks, name=f"smp-{len(out) + 1:05d}")
                    break
                except (TokenError, CircuitError, ValueError):
                    g = None
        elif isinstance(obj, dict):
            gdict = obj.get("genome", obj)
            try:
                g = parse_genome(gdict)
                parent = str(obj.get("parent") or obj.get("source") or "core_sample")
            except (CircuitError, TypeError, ValueError, KeyError):
                g = None
        if g is None or structure_problems(g):
            continue
        key = record_key(g)
        if key in seen:
            continue
        seen.add(key)
        g.name = f"smp-{len(out) + 1:05d}"
        out.append({"name": g.name, "parent": parent, "ops": ["sample"], "genome": g})
    return out


def _fast_prescreen(g: Genome, a) -> Tuple[bool, str]:
    """Two-stage switched-MNA pre-screen matching evo_engine: drops shorted/non-harvesting circuits before LTspice."""
    from .fast_solver import fast_evaluate_genome

    pre = fast_evaluate_genome(g, a, n_cycles=6, avg_cycles=2)
    if pre.ok and (pre.p_out <= 0.0 or pre.port_vs_fbr < 0.08) and any(c.type == "C" for c in g.components):
        pre = fast_evaluate_genome(g, a, n_cycles=18, avg_cycles=4)
    if (not pre.ok) or pre.p_out <= 0.0 or pre.port_vs_fbr < 0.08:
        reason = pre.diagnosis or pre.error or f"p_out={pre.p_out:.3g}, port_vs_fbr={pre.port_vs_fbr:.3g}"
        return False, f"fast_prescreen: {reason}"
    return True, ""


def _fallback_coldstart_candidates(g: Genome, a) -> List[Tuple[str, Genome]]:
    """Fallback in-class passive cold-start grafts when evo_specialists is not yet present."""
    base = to_dict(g)
    out: List[Tuple[str, Genome]] = []
    for motif in ("cs_fbr_dsch", "cs_bypass_2d", "cs_greinacher_1c", "cs_cw2_3c"):
        d = copy.deepcopy(base)
        d["name"] = f"{g.name}+{motif}"
        used_ids = _ids(d)
        used_nodes = set(_nodes(d))

        def _nid(pref: str) -> str:
            k = 1
            while f"{pref}{k}".lower() in used_ids:
                k += 1
            used_ids.add(f"{pref}{k}".lower())
            return f"{pref}{k}"

        def _nnode(stem: str) -> str:
            k = 1
            while f"{stem}{k}" in used_nodes:
                k += 1
            used_nodes.add(f"{stem}{k}")
            return f"{stem}{k}"

        def _add(t: str, na: str, nb: str, val: Optional[float] = None, model: Optional[str] = None) -> None:
            item: dict = {"id": _nid(t), "type": t, "nodes": [na, nb]}
            if val is not None:
                item["value"] = val
            if model is not None:
                item["model"] = model
            d["components"].append(item)

        if motif == "cs_fbr_dsch":
            for na, nb in (("pzp", "out"), ("pzn", "out"), ("0", "pzp"), ("0", "pzn")):
                _add("D", na, nb, model="DSCH")
        elif motif == "cs_bypass_2d":
            for na, nb in (("pzp", "out"), ("pzn", "out")):
                _add("D", na, nb, model="DSCH")
        elif motif == "cs_greinacher_1c":
            vc = _nnode("vcs")
            _add("C", "pzp", vc, val=50e-9)
            _add("D", "0", vc, model="DSCH")
            _add("D", vc, "out", model="DSCH")
        elif motif == "cs_cw2_3c":
            v1, v2, v3 = _nnode("cw"), _nnode("cw"), _nnode("cw")
            _add("C", "pzp", v1, val=50e-9)
            _add("C", v2, "0", val=50e-9)
            _add("C", "pzp", v3, val=50e-9)
            for na, nb in (("0", v1), (v1, v2), (v2, v3), (v3, "out")):
                _add("D", na, nb, model="DSCH")
        try:
            cand = parse_genome(d)
        except (CircuitError, TypeError, ValueError, KeyError):
            continue
        if not validate_genome(cand, a.limits):
            out.append((motif, cand))
    return out


def _coldstart_repair_candidates(g: Genome, a) -> List[Tuple[str, Genome]]:
    try:
        from .evo_specialists import attach_coldstart_candidates
        return attach_coldstart_candidates(g, a)
    except ImportError:
        return _fallback_coldstart_candidates(g, a)


def _args(argv):
    ap = argparse.ArgumentParser(prog="piezo_synth.core_synth")
    ap.add_argument("--arena", default="yue2024_sshi")
    ap.add_argument("--out", required=True)
    ap.add_argument("--calibration", default=None, help="calibration.json of an evo run (fitted arena and human bar)")
    ap.add_argument("--n", type=int, default=2000, help="mutants in the corpus")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--max-ops", type=int, default=3, help="operators per mutation step")
    ap.add_argument("--holdout", nargs="*", default=["sece"],
                    help="circuits that seed no mutant (as core_data --holdout)")
    ap.add_argument("--samples-jsonl", default=None,
                    help="optional core_train samples.jsonl or genomes.jsonl to evaluate instead of generating mutants")
    ap.add_argument("--max-sims", type=int, default=4, help="simulations per genome (V_rect points)")
    ap.add_argument("--parallel", type=int, default=4, help="genomes evaluated at once")
    ap.add_argument("--workers", type=int, default=8, help="simulations at once")
    ap.add_argument("--sim-timeout", type=float, default=150.0)
    ap.add_argument("--fake", action="store_true", help="analytic stand-in for LTspice (numbers are not simulations)")
    ap.add_argument("--fast-prescreen", action="store_true",
                    help="run millisecond switched-MNA pre-screen before LTspice to skip dead/shorted topologies")
    ap.add_argument("--coldstart", action="store_true",
                    help="verify Phase-1 self-powered UVLO cold-start and Phase-2 closed-ledger audit()")
    ap.add_argument("--auto-coldstart-repair", action="store_true",
                    help="when Phase-2 passes but Phase-1 cold-start fails, test in-class passive startup grafts")
    ap.add_argument("--pareto-grid", action="store_true",
                    help="evaluate fixed uniform V_rect Pareto-B grid and Pareto-A hardware cost on verified circuits")
    return ap.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None, backend: Optional[Callable] = None) -> int:
    from .evo_humans import calibrated_arena
    from .evo_run import fake_backend
    from .sim import Simulator, ltspice_backend, scratch_from_env

    args = _args(argv)
    do_coldstart = bool(args.coldstart or args.auto_coldstart_repair)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    cal_file = out / "calibration.json"
    if args.calibration and not cal_file.exists():
        cal_file.write_text(Path(args.calibration).read_text(encoding="utf-8"), encoding="utf-8")
    cal = json.loads(cal_file.read_text(encoding="utf-8")) if cal_file.exists() else {}
    bar = (cal.get("human_bar") or {}).get("bar")
    if not bar:
        print("no human bar: pass --calibration with the calibration.json of an evo run", flush=True)
        return 2
    if args.samples_jsonl:
        entries = _load_samples_jsonl(Path(args.samples_jsonl), args.n)
    else:
        entries = _corpus_file(out, args.n, args.seed, args.max_ops, args.holdout)
        if entries is None:
            print(f"{out / 'corpus.jsonl'} was made with another --seed, --max-ops, --holdout or other seed circuits: "
                  f"use a new --out", flush=True)
            return 2
    base = arena(args.arena)
    a = base if args.fake else calibrated_arena(args.arena, out)
    rows_file, prog_file = out / "synth.jsonl", out / "progress.json"
    rows = _read_jsonl(rows_file)
    done = {r["name"] for r in rows}
    todo = [e for e in entries if e["name"] not in done]
    real = backend or (fake_backend(a) if args.fake else ltspice_backend())
    sim = Simulator(real, out, workers=args.workers, timeout=args.sim_timeout,
                    scratch=None if (backend or args.fake) else scratch_from_env(),
                    start_spacing=0.0 if (backend or args.fake) else 0.3)

    eval_cs_fn = None
    if do_coldstart:
        from .evo_eval import evaluate_coldstart as eval_cs_fn

    pareto_mod = None
    if args.pareto_grid:
        from . import evo_pareto as pareto_mod

    lock, t0 = threading.Lock(), time.time()
    state: dict = {
        "done": len(rows),
        "ok": sum(bool(r.get("ok")) for r in rows),
        "best_g": max([r["g_net"] for r in rows if r.get("g_net") is not None], default=None),
    }
    if args.fast_prescreen:
        state["fast_prescreened"] = sum(bool(r.get("fast_prescreened")) for r in rows)
    if do_coldstart:
        state["coldstart"] = True
        state["coldstart_ok"] = sum(bool(r.get("coldstart_passed")) for r in rows)
        state["verified_ok"] = sum(bool(r.get("verified_ok")) for r in rows)
        state["repaired"] = sum(bool(r.get("coldstart_repair")) for r in rows)
        state["best_g_verified"] = max(
            [r["g_net"] for r in rows if r.get("verified_ok") and r.get("g_net") is not None],
            default=None,
        )

    def progress(phase: str, extra: Optional[dict] = None) -> None:
        payload = dict(state, phase=phase, n=len(entries), bar=bar, holdout=args.holdout,
                       elapsed_s=round(time.time() - t0, 1), sim_stats=dict(sim.stats))
        if extra:
            payload.update(extra)
        prog_file.write_text(json.dumps(payload), encoding="utf-8")

    def label(e: dict) -> None:
        g = e["genome"]
        if args.fast_prescreen:
            ok_pre, err_pre = _fast_prescreen(g, a)
            if not ok_pre:
                row = {"name": e["name"], "parent": e["parent"], "ops": e["ops"], "hash": core_hash(g),
                       "in_class": not validate_genome(g, a.limits), "ok": False, "g_net": None,
                       "vrect": 0.0, "p_out_w": None, "error": err_pre, "n_sims": 0,
                       "fast_prescreened": True, "genome": to_dict(g)}
                if do_coldstart:
                    row.update({"coldstart_passed": False, "audit_passed": False, "verified_ok": False,
                                "coldstart_repair": None})
                if pareto_mod is not None:
                    row["pareto_a_cost"] = float(pareto_mod.pareto_a_cost(hardware(g)))
                with lock:
                    with rows_file.open("a", encoding="utf-8") as f:
                        f.write(json.dumps(row) + "\n")
                    state["done"] += 1
                    state["fast_prescreened"] = state.get("fast_prescreened", 0) + 1
                    progress("label")
                return

        ev = evaluate_genome(g, a, sim, e["name"], max_sims=args.max_sims)
        n_sims_total = ev.n_sims
        cs = None
        au = None
        repair_motif: Optional[str] = None

        if do_coldstart and ev.ok and ev.g_net > 0.0:
            cs = eval_cs_fn(g, a, sim, label=f"{e['name']}#cs")
            n_sims_total += 1
            cs_ok = bool(cs.ok and cs.started and cs.feasible)
            if (not cs_ok) and args.auto_coldstart_repair:
                best_rep = None
                for motif, g_cs in _coldstart_repair_candidates(g, a):
                    cs2 = eval_cs_fn(g_cs, a, sim, label=f"{e['name']}+{motif}#cs")
                    n_sims_total += 1
                    if not (cs2.ok and cs2.started and cs2.feasible):
                        continue
                    ev2 = evaluate_genome(g_cs, a, sim, f"{e['name']}+{motif}", max_sims=args.max_sims)
                    n_sims_total += ev2.n_sims
                    if ev2.ok and ev2.g_net > 0.0:
                        if best_rep is None or ev2.g_net > best_rep[1].g_net:
                            best_rep = (motif, ev2, cs2, g_cs)
                if best_rep is not None:
                    repair_motif, ev, cs, g = best_rep
                    cs_ok = True
            if cs_ok:
                au = audit(g, a, sim, ev, f"{e['name']}+{repair_motif}" if repair_motif else e["name"])
                n_sims_total += 2

        row = {"name": e["name"], "parent": e["parent"], "ops": e["ops"], "hash": core_hash(g),
               "in_class": not validate_genome(g, a.limits), "ok": ev.ok, "g_net": ev.g_net if ev.ok else None,
               "vrect": ev.vrect, "p_out_w": ev.p_out if ev.ok else None, "error": ev.error, "n_sims": n_sims_total,
               "genome": to_dict(g)}
        if args.fast_prescreen:
            row["fast_prescreened"] = False

        cs_passed = bool(cs is not None and cs.ok and cs.started and cs.feasible)
        au_passed = bool(au is not None and au.passed)
        verified_ok = bool(ev.ok and cs_passed and au_passed) if do_coldstart else bool(ev.ok)

        if do_coldstart:
            row["coldstart"] = (
                {"ok": cs.ok, "started": cs.started, "feasible": cs.feasible,
                 "t_uvlo_s": _finite_or_none(cs.t_uvlo_s), "t_target_s": _finite_or_none(cs.t_target_s),
                 "vout_max": _finite_or_none(cs.vout_max), "vout_end": _finite_or_none(cs.vout_end),
                 "vmax_cs": _finite_or_none(cs.vmax_cs), "error": cs.error}
                if cs is not None else None
            )
            row["coldstart_passed"] = cs_passed
            row["coldstart_repair"] = repair_motif
            row["audit"] = (
                {"passed": au.passed, "balance_err": _finite_or_none(au.balance_err),
                 "step_err": _finite_or_none(au.step_err), "window_err": _finite_or_none(au.window_err),
                 "warnings": list(au.warnings)}
                if au is not None else None
            )
            row["audit_passed"] = au_passed
            row["verified_ok"] = verified_ok

        if pareto_mod is not None:
            row["pareto_a_cost"] = float(pareto_mod.pareto_a_cost(hardware(g)))
            if ev.ok and ev.g_net > 0.0 and (not do_coldstart or cs_passed):
                grid_res = pareto_mod.evaluate_vrect_grid(g, a, sim)
                row["pareto_grid"] = grid_res
                row["g_peak"] = grid_res.get("g_peak")
                row["g_wide_v"] = grid_res.get("g_wide_v")

        with lock:
            with rows_file.open("a", encoding="utf-8") as f:
                f.write(json.dumps(row) + "\n")
            state["done"] += 1
            if ev.ok:
                state["ok"] += 1
                if state["best_g"] is None or ev.g_net > state["best_g"]:
                    state["best_g"] = ev.g_net
            if do_coldstart:
                if cs_passed:
                    state["coldstart_ok"] = state.get("coldstart_ok", 0) + 1
                if repair_motif is not None:
                    state["repaired"] = state.get("repaired", 0) + 1
                if verified_ok:
                    state["verified_ok"] = state.get("verified_ok", 0) + 1
                    if state["best_g_verified"] is None or ev.g_net > state["best_g_verified"]:
                        state["best_g_verified"] = ev.g_net
            progress("label")
            if state["done"] % 50 == 0:
                print(f"[synth] {state['done']}/{len(entries)} labelled, {state['ok']} ok, best G "
                      f"{state['best_g']}", flush=True)

    print(f"[synth] corpus {len(entries)}; {len(todo)} to label; bar {bar}; arena {a.id}", flush=True)
    try:
        progress("label")
        with ThreadPoolExecutor(max_workers=max(1, args.parallel)) as ex:
            list(ex.map(label, todo))
        extra_done: dict = {}
        if pareto_mod is not None:
            all_rows = _read_jsonl(rows_file)
            pa_pts = [
                (r["pareto_a_cost"], r["g_net"])
                for r in all_rows
                if r.get("pareto_a_cost") is not None and r.get("g_net") is not None
                and (not do_coldstart or r.get("verified_ok"))
            ]
            pb_pts = [
                (r["g_peak"], r["g_wide_v"])
                for r in all_rows
                if r.get("g_peak") is not None and r.get("g_wide_v") is not None
                and (not do_coldstart or r.get("verified_ok"))
            ]
            extra_done["pareto_a_front"] = []
            extra_done["pareto_a_hv"] = 0.0
            extra_done["pareto_b_front"] = []
            extra_done["pareto_b_hv"] = 0.0
            if pa_pts:
                pa_front = pareto_mod.pareto_front_2d(pa_pts, maximize=(False, True))
                max_cost = max(c for c, _ in pa_pts) + 1.0
                extra_done["pareto_a_front"] = pa_front
                extra_done["pareto_a_hv"] = pareto_mod.hypervolume_2d(
                    pa_front, ref=(max_cost, 0.0), maximize=(False, True)
                )
            if pb_pts:
                pb_front = pareto_mod.pareto_front_2d(pb_pts, maximize=(True, True))
                extra_done["pareto_b_front"] = pb_front
                extra_done["pareto_b_hv"] = pareto_mod.hypervolume_2d(
                    pb_front, ref=(0.0, 0.0), maximize=(True, True)
                )
        progress("done", extra=extra_done)
    finally:
        sim.close()
    print(f"[done] {state['done']}/{len(entries)} labelled, {state['ok']} ok, best G {state['best_g']} "
          f"(bar {bar})", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
