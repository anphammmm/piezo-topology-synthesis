"""Standalone CLI to rescue cliff-hugged archive entries (mc_median == 0.0 / < 0.80 * g_net) in an evo_run directory.

    python3 -u -m piezo_synth.evo_rescue_mc --run-dir runs/paper2/wide_cs/seed1 --workers 8
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Callable, Optional, Sequence

from .evo_arena import arena
from .evo_engine import Engine, EvoConfig
from .evo_humans import calibrated_arena
from .evo_run import fake_backend
from .records import RunRecorder
from .sim import Simulator, ltspice_backend, scratch_from_env


class _NoopLLM:
    def ask(self, *args, **kwargs):
        raise RuntimeError("evo_rescue_mc does not invoke the LLM")


def _args(argv: Optional[Sequence[str]] = None):
    ap = argparse.ArgumentParser(prog="piezo_synth.evo_rescue_mc")
    ap.add_argument("--run-dir", required=True, help="existing evo_run output folder containing state.json")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--sim-timeout", type=float, default=150.0)
    ap.add_argument("--fake", action="store_true")
    return ap.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None, backend: Optional[Callable] = None) -> int:
    args = _args(argv)
    out = Path(args.run_dir)
    state_file = out / "state.json"
    if not state_file.exists():
        print(f"no state.json in {out}: nothing to rescue", flush=True)
        return 0
    s = json.loads(state_file.read_text(encoding="utf-8"))
    arena_id = s.get("arena") or "yue2024_wide_cs"
    cfg_dict = dict(s.get("config") or {})
    valid_fields = set(EvoConfig.__dataclass_fields__.keys())
    cfg = EvoConfig(**{k: v for k, v in cfg_dict.items() if k in valid_fields})
    a = arena(arena_id) if args.fake else calibrated_arena(arena_id, out)
    human = s.get("human") or {}
    if (out / "calibration.json").exists():
        cal = json.loads((out / "calibration.json").read_text(encoding="utf-8"))
        if cal.get("human_bar"):
            human = cal["human_bar"]
    real = backend or (fake_backend(a) if args.fake else ltspice_backend())
    sim = Simulator(
        real, out, workers=args.workers, timeout=args.sim_timeout,
        scratch=None if (backend or args.fake) else scratch_from_env(),
        start_spacing=0.0 if (backend or args.fake) else 0.3,
    )
    rec = RunRecorder(out)
    try:
        eng = Engine(cfg, a, _NoopLLM(), sim, rec, human)
        eng.resume()  # calls rescue_cliff_archive() and checkpoints state.json + archive.json
        best = eng.archive.best()
        print(
            f"[rescue_mc] {out}: archive={len(eng.archive)}, wins={len(eng.wins)}, "
            f"best_g={best['g_net'] if best else None}, best_mc={(best.get('mc') or {}).get('median') if best else None}",
            flush=True,
        )
    finally:
        sim.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
