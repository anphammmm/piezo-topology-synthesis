"""Calibrate an arena against the human paper's measurements and compute the human bar.

    python3 -u -m piezo_synth.evo_calibrate --arena yue2024_sshi --out runs/evo/cal

Runs LTspice: only as a Panda job. Writes <out>/calibration.json; exit code 2 when a target misses
the gate (15 %), in which case the arena cannot be used (spec: an uncalibrated baseline is dropped)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Callable, List, Optional

from .evo_arena import arena
from .evo_humans import calibrate, human_bar
from .sim import Simulator, ltspice_backend, scratch_from_env


def run_calibration(a0, sim, budget: int, bar_budget: int, seed: int, out: Path) -> dict:
    """Fit the arena's unstated losses, then the human bar; writes <out>/calibration.json after each step."""
    print(f"[cal] arena {a0.id}: calibrating {sorted(a0.fit_ranges)} with budget {budget}", flush=True)
    a, rep = calibrate(a0, sim, budget=budget, seed=seed)
    rep["arena"] = a0.id
    print(f"[cal] passed={rep['passed']} errors " + json.dumps(rep["errors"])
          + " context (not gated) " + json.dumps(rep.get("context_errors", {})), flush=True)
    (out / "calibration.json").write_text(json.dumps(rep, indent=2), encoding="utf-8")
    bar = human_bar(a, sim, budget=bar_budget, seed=seed)
    rep["human_bar"] = bar
    rep["sim_stats"] = dict(sim.stats)
    (out / "calibration.json").write_text(json.dumps(rep, indent=2), encoding="utf-8")
    print(f"[cal] human bar G={bar['bar']} ({bar['best']}); paper G={bar['g_paper']:.3f}", flush=True)
    return rep


def main(argv: Optional[List[str]] = None, backend: Optional[Callable] = None) -> int:
    ap = argparse.ArgumentParser(prog="piezo_synth.evo_calibrate")
    ap.add_argument("--arena", default="yue2024_sshi")
    ap.add_argument("--out", required=True)
    ap.add_argument("--budget", type=int, default=240, help="calibration CMA-ES evaluations (4 circuits each)")
    ap.add_argument("--bar-budget", type=int, default=200, help="CMA-ES evaluations to re-size the human circuit")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args(argv)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    sim = Simulator(backend or ltspice_backend(), out, workers=args.workers, timeout=600,
                    scratch=None if backend else scratch_from_env(), start_spacing=0.0 if backend else 0.3)
    try:
        rep = run_calibration(arena(args.arena), sim, args.budget, args.bar_budget, args.seed, out)
    finally:
        sim.close()
    if not rep["passed"]:
        print("[cal] CALIBRATION FAILED: a target misses the 15 % gate; the arena cannot be used", flush=True)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
