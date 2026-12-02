"""Sizing benchmark: the evolution strategy against simulated annealing and a genetic algorithm, on the structures
the model found. For every benchmark run of the `full` arm, its --top model-proposed structures with the best
unsized score (first full evaluation, origin llm; not the selected structure, which won through ES sizing) are
sized from scratch by each optimiser and seed, with the per-structure cap (spec.SIZE_CAP) and the same simulator. No model calls: run it in a CPU job while the model server is busy.

    python3 -u -m piezo_synth.sizebench runs/bench3 --out runs/sizebench --sizers es,sa,ga --seeds 1-5 \\
        --paper paper/generated

Writes out/sizebench.csv (one row per spec, run, sizer, seed; resumable: rows already there are skipped) and,
with --paper, tab_sizers.tex.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import time
from pathlib import Path
from typing import Dict, List, Optional

from . import spec
from .bench import evaluate_circuit, evaluate_many
from .circuit import Circuit, parse_circuit
from .classic_sizers import SIZERS, make_sizer
from .evaluate import Evaluation
from .experiments import INCOMPLETE, _median, _num, _tabular, parse_seeds, tex
from .sim import Simulator, ltspice_backend, scratch_from_env

FIELDS = ["spec", "run", "root_id", "sizer", "seed", "met_search", "met_all", "evals_to_met", "n_evals",
          "best_scalar", "worst_pout_uw", "wall_s", "reason"]


def roots_of(run: Path, k: int = 2) -> List[Circuit]:
    """The k model-proposed structures of a run with the best unsized score: for each structure its first full
    evaluation (origin llm, the screen's preset values), ranked by that scalar. Not the run's selected structure:
    that one won through ES sizing, so re-sizing it would favour the ES. Empty when files are missing."""
    try:
        with (run / "candidates.csv").open(newline="", encoding="utf-8") as f:
            rows = [r for r in csv.DictReader(f) if r.get("split") == "search" and r.get("origin") == "llm"]
        first: Dict[str, dict] = {}
        for r in sorted(rows, key=lambda r: int(r.get("iteration") or 0)):
            first.setdefault(r.get("topo_hash", ""), r)
        ranked = sorted(first.values(), key=lambda r: -float(r.get("scalar") or "-inf"))
        out = []
        for r in ranked:
            if len(out) >= k:
                break
            path = run / "candidates" / r["id"] / "circuit.json"
            if path.exists():
                c = parse_circuit(json.loads(path.read_text(encoding="utf-8")))
                c.name = r["id"]
                out.append(c)
        return out
    except (OSError, ValueError, KeyError, TypeError):
        return []


def worst_pout_uw(ev: Evaluation, conds) -> float:
    ps = []
    for cond in conds:
        v = (ev.meas.get(cond.id) or {}).get("vavg") if ev.sim_ok.get(cond.id) else None
        v = 0.0 if v is None else max(v, 0.0)          # failed simulation or reversed output: no power
        ps.append(v * v / cond.rl * 1e6)
    return min(ps) if ps else 0.0


def size_once(kind: str, root: Circuit, root_ev: Evaluation, conds, sim: Simulator, seed: int, tag: str) -> dict:
    t = time.time()
    sz = make_sizer(kind, root, root_ev, spec.SIZE_CAP, random.Random(seed), lam=8)
    met_at = 0 if root_ev.all_pass else None
    while not sz.done:
        batch = sz.ask()
        if not batch:
            break
        evs = evaluate_many(batch, conds, sim, [f"{tag}-{kind}{seed}-g{sz.generations:02d}-{k}"
                                                 for k in range(len(batch))])
        sz.tell(batch, evs)
        if met_at is None and sz.best_ev.all_pass:
            met_at = sz.n_evals
    held = evaluate_circuit(sz.best, spec.heldout_conditions(), sim, f"{tag}-{kind}{seed}-heldout")
    return {"sizer": kind, "seed": seed, "met_search": sz.best_ev.all_pass,
            "met_all": sz.best_ev.all_pass and held.all_pass, "evals_to_met": met_at, "n_evals": sz.n_evals,
            "best_scalar": round(sz.best_ev.scalar, 4), "worst_pout_uw": round(worst_pout_uw(sz.best_ev, conds), 3),
            "wall_s": round(time.time() - t, 1), "reason": sz.reason}


def _runs(root: Path, spec_name: str) -> List[Path]:
    base = root / spec_name / "full"
    if not base.exists():
        return []
    return sorted((d for d in base.iterdir() if d.is_dir() and d.name.startswith("seed") and INCOMPLETE not in d.name
                   and (d / "outcome.json").exists()), key=lambda d: int(d.name[4:]) if d.name[4:].isdigit() else 1 << 30)


def sizers_table(rows: List[dict]) -> str:
    by: Dict[str, List[dict]] = {}
    for r in rows:
        by.setdefault(r["sizer"], []).append(r)
    body = []
    for kind in [k for k in SIZERS if k in by]:
        rs = by[kind]
        ok = [r for r in rs if str(r["met_search"]) == "True"]
        allok = [r for r in rs if str(r["met_all"]) == "True"]
        body.append([tex(kind), f"{len(ok)}/{len(rs)}", f"{len(allok)}/{len(rs)}",
                     _num(_median(float(r["evals_to_met"]) for r in ok if r["evals_to_met"] not in ("", None))),
                     _num(_median(float(r["worst_pout_uw"]) for r in rs), "{:.1f}"),
                     _num(_median(float(r["wall_s"]) for r in rs), "{:.0f}")])
    return _tabular("lrrrrr", ["Sizer", "Spec met", "Also held-out", "Evaluations to success",
                               r"Worst $P_{out}$ [$\mu$W]", "Wall [s]"], body, 6)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root", help="benchmark folder with <spec>/full/seed<N> runs (e.g. runs/bench3)")
    ap.add_argument("--out", default="runs/sizebench")
    ap.add_argument("--sizers", default="es,sa,ga")
    ap.add_argument("--seeds", default="1-5", help="sizing seeds per structure (e.g. 1-5 or 1,2)")
    ap.add_argument("--runs", default="1-10", help="which full-arm seeds supply structures")
    ap.add_argument("--top", type=int, default=2, help="structures per run: the best by unsized score")
    ap.add_argument("--specs", default=",".join(spec.SPECS))
    ap.add_argument("--paper", help="also write tab_sizers.tex into this folder")
    ap.add_argument("--fake", action="store_true", help="analytic stand-in for LTspice (tests)")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--sim-timeout", type=float, default=120.0)
    a = ap.parse_args(argv)
    kinds = [k.strip() for k in a.sizers.split(",") if k.strip()]
    for k in kinds:
        if k not in SIZERS:
            ap.error(f"unknown sizer {k}")
    seeds, run_seeds = parse_seeds(a.seeds), set(parse_seeds(a.runs))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    csv_path = out / "sizebench.csv"
    done = set()
    if csv_path.exists():
        with csv_path.open(newline="", encoding="utf-8") as f:
            done = {(r["spec"], r["run"], r["root_id"], r["sizer"], r["seed"]) for r in csv.DictReader(f)}
    if a.fake:
        from .run import analytic_backend as backend
    else:
        backend = ltspice_backend()
    root = Path(a.root)
    for sp in [s.strip() for s in a.specs.split(",") if s.strip()]:
        with spec.using(sp):
            runs = [r for r in _runs(root, sp) if _seed_num(r) in run_seeds]
            if not runs:
                continue
            conds = spec.search_conditions()
            sim = Simulator(backend, out / sp, workers=a.workers, timeout=a.sim_timeout, scratch=scratch_from_env())
            try:
                for run in runs:
                    structures = roots_of(run, a.top)
                    if not structures:
                        print(f"[sizebench] {run}: no model-proposed structure; skipped", flush=True)
                        continue
                    for c in structures:
                        todo = [(k, s) for k in kinds for s in seeds
                                if (sp, str(run), c.name, k, str(s)) not in done]
                        if not todo:
                            continue
                        tag = f"{sp}-{run.name}-{c.name}"
                        ev0 = evaluate_circuit(c, conds, sim, f"{tag}-root")
                        _size_all(todo, sp, run, c, ev0, conds, sim, tag, csv_path)
            finally:
                sim.close()
    if a.paper and csv_path.exists():
        with csv_path.open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        gen = Path(a.paper)
        gen.mkdir(parents=True, exist_ok=True)
        (gen / "tab_sizers.tex").write_text(sizers_table(rows), encoding="utf-8")
    return 0


def _seed_num(run: Path) -> Optional[int]:
    tail = run.name[4:]
    return int(tail) if tail.isdigit() else None


def _size_all(todo, sp, run, c, ev0, conds, sim, tag, csv_path) -> None:
    """Size one structure with every (sizer, seed) still to do; one csv row each, written at once (resumable)."""
    for k, s in todo:
        row = {"spec": sp, "run": str(run), "root_id": c.name, **size_once(k, c, ev0, conds, sim, s, tag)}
        new = not csv_path.exists()
        with csv_path.open("a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            if new:
                w.writeheader()
            w.writerow(row)
        print(f"[sizebench] {sp} {run.name} {c.name} {k} seed {s}: met {row['met_search']} after "
              f"{row['evals_to_met']} evaluations; best {row['best_scalar']}", flush=True)


if __name__ == "__main__":
    raise SystemExit(main())
