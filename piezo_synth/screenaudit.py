"""Audit of the power screen on the structures it rejected (false rejections, alpha, monotonicity).

    python3 -u -m piezo_synth.screenaudit --roots runs/bench2,runs/bench3 --n 30 --seed 1 --out runs/audit3
    python3 -m piezo_synth.screenaudit --fake --roots runs/x --n 2 --out /tmp/audit     wiring check

Every structure with status "screen_failed" in the given run folders is collected (distinct topologies
only), a random sample is screened again at 1.8 V and at 2.4 V and sized in full on the search
conditions with the per-structure cap spec.SIZE_CAP. A false rejection is a rejected structure whose
sizing meets the spec. The alpha sweep shows how the rate depends on the screen's threshold; the two
screen voltages test the screen's assumption that the output current does not increase with the
storage voltage (the sensed current is p_net / vstore).
"""
from __future__ import annotations

import argparse
import csv
import json
import random
from pathlib import Path
from typing import List, Optional

from . import spec
from .circuit import parse_circuit, topology_hash
from .screen import screen
from .sim import Simulator, ltspice_backend
from .speccheck import _size
from .stats import clopper_pearson

V_LOW, V_HIGH = 1.8, 2.4
MONOTONE_TOL = 0.02          # relative slack on the current at 2.4 V versus 1.8 V (simulation noise)


def _read_json(p: Path, default):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def _run_folders(roots: List[Path]) -> List[Path]:
    runs = []
    for root in map(Path, roots):
        runs += sorted(p.parent for p in root.rglob("proposals.csv"))
    return list(dict.fromkeys(runs))


def rejected_structures(roots: List[Path]) -> List[dict]:
    """Screen-failed proposals of every run folder under roots (a root is a run folder or a folder of
    run folders at any depth), joined to their proposal events by (round, k)."""
    items = []
    for run in _run_folders(roots):
        try:
            with (run / "proposals.csv").open(newline="", encoding="utf-8") as f:
                rows = [r for r in csv.DictReader(f) if r.get("status") == "screen_failed"]
        except OSError:
            continue
        if not rows:
            continue
        events = {}
        try:
            for line in (run / "events.jsonl").read_text(encoding="utf-8").splitlines():
                e = json.loads(line)
                if e.get("kind") == "proposal":
                    events[(int(e["iteration"]), int(e["k"]))] = e
        except (OSError, ValueError):
            continue
        sp = (_read_json(run / "run_meta.json", {}) or {}).get("spec") or "P1"
        for r in rows:
            e = events.get((int(r["round"]), int(r["k"])))
            if e is None or not e.get("circuit"):
                continue
            try:
                wr = float(r["worst_ratio"])
            except (TypeError, ValueError):
                wr = float("nan")
            items.append({"run": str(run), "spec": sp, "name": r.get("name", ""), "circuit": e["circuit"],
                          "worst_ratio": wr})
    return items


def _current(res, vstore: float) -> dict:
    """Sensed output current into the storage node per screen condition (A)."""
    return {cid: (None if p is None else p / vstore) for cid, p in res.p_net.items()}


def _monotone(i_low: dict, i_high: dict, tol: float = MONOTONE_TOL) -> Optional[bool]:
    pairs = [(i_low[c], i_high[c]) for c in i_low if i_low.get(c) is not None and i_high.get(c) is not None]
    if not pairs:
        return None
    return all(hi <= lo + tol * abs(lo) for lo, hi in pairs)


def audit(items: List[dict], sim, budget: Optional[int] = None, seed: int = 1) -> List[dict]:
    """Screen at 1.8 V and 2.4 V, size in full (cap spec.SIZE_CAP unless budget is given), record `met`."""
    budget = spec.SIZE_CAP if budget is None else budget
    out = []
    for n, it in enumerate(items):
        with spec.using(it["spec"]):
            c = parse_circuit(it["circuit"])
            label = f"audit{n:03d}"
            lo = screen(c, sim, random.Random(seed), f"{label}-v18", vstore=V_LOW)
            hi = screen(c, sim, random.Random(seed), f"{label}-v24", vstore=V_HIGH)
            _, sz = _size(c, sim, budget, seed, label)
            i_lo, i_hi = _current(lo, V_LOW), _current(hi, V_HIGH)
            out.append({"run": it["run"], "spec": it["spec"], "name": it["name"],
                        "topo_hash": topology_hash(c), "worst_ratio": lo.worst_ratio,
                        "worst_ratio_2v4": hi.worst_ratio, "screen_passed_now": lo.passed,
                        "i_1v8": i_lo, "i_2v4": i_hi, "monotone": _monotone(i_lo, i_hi),
                        "met": bool(sz.best_ev.all_pass), "sized_search_pass": sz.best_ev.cond_pass,
                        "sized_evals": sz.n_evals, "recorded_worst_ratio": it["worst_ratio"]})
    return out


def alpha_sweep(items: List[dict], alphas=(0.25, 0.5, 0.75, 1.0)) -> List[dict]:
    """Per alpha: items with worst_ratio < alpha are rejected; those that met the spec are false rejections."""
    rows = []
    for a in alphas:
        rej = [i for i in items if i["worst_ratio"] < a]
        fr = sum(1 for i in rej if i["met"])
        rows.append({"alpha": a, "rejected": len(rej), "false_rejections": fr,
                     "rate": (fr / len(rej)) if rej else None,
                     "ci": list(clopper_pearson(fr, len(rej))) if rej else None})
    return rows


def sample_items(items: List[dict], n: int, seed: int) -> List[dict]:
    uniq = {}
    for it in items:
        uniq.setdefault((it["spec"], topology_hash(parse_circuit(it["circuit"]))), it)
    pool = list(uniq.values())
    return random.Random(seed).sample(pool, min(n, len(pool)))


def _pct(x) -> str:
    return "n/a" if x is None else f"{100 * x:.0f} %"


def report(entries: List[dict], sweep: List[dict]) -> str:
    n = len(entries)
    k = sum(1 for e in entries if e["met"])
    lo, hi = clopper_pearson(k, n)
    mono = [e["monotone"] for e in entries if e["monotone"] is not None]
    lines = ["# Screen audit", "",
             f"Audited {n} screen-rejected structures (sizing cap {spec.SIZE_CAP}). Sizing met the spec for {k}: "
             f"false-rejection rate {_pct(k / n if n else None)} (95 % CI {100 * lo:.0f}-{100 * hi:.0f} %).", "",
             f"Monotonicity (current at {V_HIGH} V not above current at {V_LOW} V, tolerance "
             f"{MONOTONE_TOL * 100:.0f} %): holds for {sum(mono)} of {len(mono)} structures.", "",
             "| alpha | rejected | false rejections | rate | 95 % CI |", "|---|---|---|---|---|"]
    for r in sweep:
        ci = "n/a" if r["ci"] is None else f"{100 * r['ci'][0]:.0f}-{100 * r['ci'][1]:.0f} %"
        lines.append(f"| {r['alpha']:g} | {r['rejected']} | {r['false_rejections']} | {_pct(r['rate'])} | {ci} |")
    lines += ["", "| run | spec | name | ratio 1.8 V | ratio 2.4 V | monotone | met |", "|---|---|---|---|---|---|---|"]
    for e in entries:
        lines.append(f"| {e['run']} | {e['spec']} | {e['name']} | {e['worst_ratio']:.2f} | "
                     f"{e['worst_ratio_2v4']:.2f} | {e['monotone']} | {e['met']} |")
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--roots", required=True, help="comma-separated run folders or folders of runs")
    ap.add_argument("--n", type=int, default=30, help="structures to audit (sampled, distinct topologies)")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--budget", type=int, default=spec.SIZE_CAP, help="sizing evaluations per structure")
    ap.add_argument("--out", default="runs/audit3")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--fake", action="store_true", help="analytic stand-in for LTspice (NOT a simulation)")
    return ap


def main(argv=None) -> int:
    a = build_parser().parse_args(argv)
    roots = [Path(r.strip()) for r in a.roots.split(",") if r.strip()]
    items = rejected_structures(roots)
    if not items:
        print("no screen-rejected structures in", ", ".join(map(str, roots)), flush=True)
        return 0
    chosen = sample_items(items, a.n, a.seed)
    if a.fake:
        from .run import analytic_backend
        backend = analytic_backend
    else:
        backend = ltspice_backend()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    sim = Simulator(backend, out, workers=a.workers)
    entries = audit(chosen, sim, a.budget, a.seed)
    sweep = alpha_sweep(entries)
    k = sum(1 for e in entries if e["met"])
    lo, hi = clopper_pearson(k, len(entries))
    (out / "audit.json").write_text(json.dumps(
        {"n_rejected_found": len(items), "n_audited": len(entries), "false_rejections": k,
         "rate": k / len(entries), "ci": [lo, hi], "alpha_sweep": sweep, "items": entries}, indent=1),
        encoding="utf-8")
    text = report(entries, sweep)
    (out / "audit.md").write_text(text, encoding="utf-8")
    print(text, flush=True)
    print("[done] screen audit written to", out / "audit.md", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
