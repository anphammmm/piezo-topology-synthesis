"""Is an out-of-class G only the inductor? The human SSHI, started at each inductance and re-sized without the
class limits (as the engine sizes out-of-class AI structures, same CMA-ES budget), against the run's human bar.

Runs LTspice: only as a Panda job, e.g.
    python3 -u -m piezo_synth.evo_lcheck --calibration runs/evo/yue2024-s1/calibration.json \\
        --out runs/evo/lcheck --l-uh 120 1000
Writes lcheck.json (one row per starting inductance) and the simulation cache in --out.
"""
import argparse
import json
from pathlib import Path
from typing import Callable, Optional, Sequence

from .evo_arena import arena
from .evo_genome import parse_genome


def _args(argv):
    ap = argparse.ArgumentParser(prog="piezo_synth.evo_lcheck")
    ap.add_argument("--arena", default="yue2024_sshi")
    ap.add_argument("--calibration", required=True, help="calibration.json of an evo run (fitted arena and bar)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--l-uh", type=float, nargs="+", default=[120.0, 1000.0], help="starting inductances, uH")
    ap.add_argument("--budget", type=int, default=200, help="CMA-ES evaluations (the engine's --size-budget)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--sim-timeout", type=float, default=150.0)
    return ap.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None, backend: Optional[Callable] = None) -> int:
    from .evo_humans import calibrated_arena, human_bar, sshi
    from .sim import Simulator, ltspice_backend, scratch_from_env

    args = _args(argv)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    cal_text = Path(args.calibration).read_text(encoding="utf-8")
    bar = (json.loads(cal_text).get("human_bar") or {}).get("bar")
    if not bar:
        print("no human bar in the calibration file", flush=True)
        return 2
    (out / "calibration.json").write_text(cal_text, encoding="utf-8")
    a = calibrated_arena(args.arena, out) if backend is None else arena(args.arena)
    sim = Simulator(backend or ltspice_backend(), out, workers=args.workers, timeout=args.sim_timeout,
                    scratch=None if backend else scratch_from_env(), start_spacing=0.0 if backend else 0.3)
    rows = []
    try:
        for l_uh in args.l_uh:
            name = f"sshi-{l_uh:g}u"
            res = human_bar(a, sim, args.budget, args.seed, circuits={name: sshi(a, l_uh * 1e-6)}, in_class=False)
            c = res["circuits"][name]
            g = parse_genome(c["genome"])
            l_sized = next(x.value for x in g.components if x.id == "L1")
            row = {"l_start_uh": l_uh, "l_sized_uh": round(l_sized * 1e6, 1), "g_rebuilt": c["g_rebuilt"],
                   "g_resized": c["g_resized"], "vrect": c["vrect"], "evaluations": c["evaluations"],
                   "ratio_to_bar": c["g_resized"] / bar if c["g_resized"] else None, "error": c["error"],
                   "genome": c["genome"]}
            rows.append(row)
            print(f"[lcheck] SSHI from {l_uh:g} uH: rebuilt G {c['g_rebuilt']}, re-sized G {c['g_resized']} "
                  f"at L {row['l_sized_uh']} uH ({row['ratio_to_bar']} x bar {bar})", flush=True)
            (out / "lcheck.json").write_text(json.dumps({"bar": bar, "budget": args.budget, "rows": rows}, indent=1),
                                             encoding="utf-8")
    finally:   # packs the scratch folders into sims.tar.gz and gives /scratch back, also after a crash
        sim.close()
    print(f"[done] {len(rows)} inductances; sim stats {dict(sim.stats)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
