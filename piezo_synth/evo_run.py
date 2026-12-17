"""Beat-the-human search: calibrate the arena, compute the human bar, then evolve circuits with
Gemma 4 31B (thinking) until one beats the bar or a stop rule fires.

    python3 -u -m piezo_synth.evo_run --arena yue2024_sshi --out runs/evo/cal --calibrate-only
    python3 -u -m piezo_synth.evo_run --arena yue2024_sshi --out runs/evo/yue2024-s0 --resume --hours 48 \\
        --session-hours 3.6 --calibration runs/evo/cal/calibration.json

Runs LTspice and the model: only as a Panda job. --session-hours ends this process cleanly before the
job's time limit; resubmitting the same command with --resume continues from state.json.
--fake: scripted model and an analytic stand-in for LTspice (wiring check; numbers are not simulations)."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, List, Optional

from .evo_arena import Arena, arena, p_fbr_star
from .evo_calibrate import run_calibration
from .evo_engine import Engine, EvoConfig
from .evo_genome import to_dict
from .evo_humans import calibrated_arena, human_bar, sshi
from .evo_report import write_report
from .llm import LITELLM_MODEL, LITELLM_URL, GemmaClient, LLMReply
from .records import RunRecorder
from .sim import Simulator, ltspice_backend, scratch_from_env

DEFAULT_KEY = "/work/hpham/.litellm-key"


# ---------------------------------------------------------------- fakes for --fake
@dataclass
class _FakeResult:
    ok: bool
    meas: dict
    error: str
    folder: str


def fake_backend(a: Arena) -> Callable:
    """Deterministic, plausible numbers for an arena netlist (NOT a circuit simulation): G grows with
    switches, a little with capacitors and with L near 120 uH, plus a per-structure offset; the output
    power is parabolic in V_rect around a G-dependent optimum. Also handles Phase-1 cold-start netlists
    (`* evo coldstart arena ...`) with physical diode-drop stall/multiplier rules."""
    nominal = None

    def _coldstart_fake(lines: List[str], folder: str) -> _FakeResult:
        m_uv = re.search(r"uvlo=(\S+)/(\S+)", lines[0])
        v_on = float(m_uv.group(1)) if m_uv else (a.coldstart.v_uvlo_on if a.coldstart else 1.2)
        v_tgt = a.coldstart.v_target if a.coldstart else 1.5
        v_clmp = min(a.coldstart.v_clamp if a.coldstart else 4.5, a.v_rating - 0.1)
        n_dsch = sum(bool(re.match(r"^D_\S+\s+\S+\s+\S+\s+DSCH\b", ln)) for ln in lines)
        n_dsi = sum(bool(re.match(r"^D_\S+\s+\S+\s+\S+\s+DSI\b", ln)) for ln in lines)
        n_dact = sum(bool(re.match(r"^D_\S+\s+\S+\s+\S+\s+DACT\b", ln)) for ln in lines)
        n_cap = sum(bool(re.match(r"^C_\S+\s+", ln)) for ln in lines)
        has_mult = n_cap >= 1 and n_dsch >= 2
        if has_mult:
            v_pass = max(0.0, (3.2 if (n_cap >= 3 and n_dsch >= 4) else 1.85) * a.voc_v - 0.28)
        elif n_dsch >= 4:
            v_pass = max(0.0, a.voc_v - 0.29)
        elif n_dsch >= 2 and n_dact >= 2:
            v_pass = max(0.0, a.voc_v - 0.68)
        elif n_dact >= 2:
            v_pass = max(0.0, a.voc_v - 1.07)
        elif n_dsi >= 2:
            v_pass = max(0.0, a.voc_v - 0.75)
        else:
            v_pass = 0.0
        if v_pass >= v_on:
            v_end = min(v_clmp, max(v_tgt + 0.3, v_pass + 0.4))
            vmax = min(a.v_rating - 0.25, v_end + 0.15)
            return _FakeResult(True, {"t_uvlo": 0.04, "t_target": 0.06, "vout_max": v_end, "vout_end": v_end,
                                      "uvlo_end": 1.0, "vmax_cs": vmax, "vpeak_cs": vmax}, "", folder)
        vmax = min(a.v_rating - 0.25, max(v_pass, a.voc_v))
        return _FakeResult(True, {"vout_max": v_pass, "vout_end": v_pass, "uvlo_end": 0.0,
                                  "vmax_cs": vmax, "vpeak_cs": vmax}, "", folder)

    def backend(text: str, folder: str, timeout: float):
        nonlocal nominal
        lines = text.splitlines()
        if lines and lines[0].startswith("* evo coldstart arena"):
            return _coldstart_fake(lines, folder)
        vrect = float(re.search(r"\| vrect=(\S+)", lines[0]).group(1))
        force = float(re.search(r"^Vf pzm1 0 SINE\(0 (\S+) ", text, re.M).group(1))
        nominal = nominal or force
        body = [ln for ln in lines if re.match(r"^[RCLDS]_", ln)]   # the genome's own elements
        n_sw = sum(ln.startswith("S") for ln in body)
        n_cap = sum(ln.startswith("C") for ln in body)
        l_sum = sum(float(ln.split()[3]) for ln in body if ln.startswith("L"))
        struct = sorted(" ".join(ln.split()[:3]) for ln in body)
        jitter = int(hashlib.md5("\n".join(struct).encode()).hexdigest()[:6], 16) / 0xFFFFFF * 0.6
        g = 1.0 + 2.6 * min(n_sw, 2) + 0.5 * max(0, n_sw - 2) + 0.4 * min(n_cap, 2) + jitter
        if l_sum > 0:
            g += 0.6 * math.exp(-math.log10(l_sum / 120e-6) ** 2)
        vopt = min(4.4, 1.2 + 0.35 * g)
        pout = p_fbr_star(a) * (force / nominal) ** 2 * g * (1 - 0.02 * (vrect - vopt) ** 2)
        e_out = pout * 10 / a.freq_hz
        parts = {"e_out": e_out, "e_sw": 0.1 * abs(e_out), "e_lesr": 0.05 * abs(e_out),
                 "e_diode": 0.02 * abs(e_out), "e_res": 0.01 * abs(e_out), "e_cap_delta": 0.0}
        m = dict(parts, e_port=sum(parts.values()), pout=pout, nflip=20.0 if n_sw else 0.0, vmax_abs=vrect + 0.4)
        return _FakeResult(True, m, "", folder)
    return backend


class FakeEvoLLM:
    """Role-aware scripted model: directions for the lab head, lessons for the analyst, and SSHI
    variants (other inductors, extra bleed resistors, sometimes a capacitor or a third switch) as children."""

    def __init__(self, a: Arena):
        self.a = a
        self.k = 0

    def _child(self, add_coldstart: bool = False) -> dict:
        k = self.k = self.k + 1
        if self.a.limits.l_total_h <= 0:
            from .core_library import sshc_multi
            g = to_dict(sshc_multi(2, self.a.cp_f))
        else:
            g = to_dict(sshi(self.a, (27, 56, 120, 82, 39)[k % 5] * 1e-6))
        g["name"] = f"fake-{k}"
        g["notes"] = "fake child (scripted)"
        g["components"] += [{"id": f"R{9 + i}", "type": "R", "nodes": ["pzp", "pzn"], "value": 1e8}
                            for i in range(k % 4)]
        if add_coldstart:
            # Make genuinely distinct canonical cold-start variants across calls
            if self.a.voc_v <= 1.2 and self.a.limits.n_cap >= 1 and self.a.limits.c_flying_f >= 50e-9:
                c_val = min(80e-9, 0.8 * self.a.limits.c_flying_f)
                g["components"] += [
                    {"id": "C9", "type": "C", "nodes": ["pzp", "cs1"], "value": c_val},
                    {"id": "D9", "type": "D", "nodes": ["0", "cs1"], "model": "DSCH"},
                    {"id": "D10", "type": "D", "nodes": ["cs1", "out"], "model": "DSCH"},
                    {"id": "R19", "type": "R", "nodes": ["pzn", "0"], "value": 100e3},
                ]
            elif self.a.limits.n_pass_diode >= 2:
                g["components"] += [
                    {"id": "D9", "type": "D", "nodes": ["pzp", "out"], "model": "DSCH"},
                    {"id": "D10", "type": "D", "nodes": ["pzn", "out"], "model": "DSCH"},
                ]
        elif k % 5 == 0 and self.a.limits.l_total_h > 0:
            g["components"].append({"id": "C1", "type": "C", "nodes": ["x", "pzn"], "value": 10e-9})
        return g

    def ask(self, messages, think, max_tokens=None, temperature=None, timeout=None) -> LLMReply:
        sysm, user = messages[0]["content"], messages[-1]["content"]
        if "LedgerPhysicsCritic" in sysm and "Write " in user and "directions" in user:
            n = int(re.search(r"Write (\d+) island directions", user).group(1))
            specs = ("power_stage", "timing_control", "coldstart_startup")
            tgts = ("peak_gain", "low_hw_cost", "wide_vrect", "coldstart_rescue")
            d = [{"specialist": specs[i % len(specs)], "pareto_target": tgts[i % len(tgts)],
                  "hypothesis": f"fake critic hypothesis {i}", "mechanism": "m", "try": "t", "falsify": "f"}
                 for i in range(n)]
            ans = json.dumps({"directions": d, "notebook": ["fake lesson from LedgerPhysicsCritic"]})
        elif "LedgerPhysicsCritic" in sysm:
            ans = json.dumps({"diagnoses": [], "lessons": ["fake ledger critic diagnosis"]})
        elif "head of a circuit-research lab" in sysm:
            n = int(re.search(r"Write (\d+) directions", user).group(1))
            d = [{"hypothesis": f"fake hypothesis {i}", "mechanism": "m", "try": "t", "falsify": "f"} for i in range(n)]
            ans = json.dumps({"directions": d, "notebook": ["fake lesson from the lab head"]})
        elif "the lab's analyst" in sysm:
            ans = json.dumps({"diagnoses": [], "lessons": ["fake lesson from the analyst"]})
        else:
            n = int(re.search(r"Return exactly (\d+) children", user).group(1))
            wants_cs = ("ColdStartArchitect" in sysm) or ("COLD-START REQUIREMENT" in sysm and (self.k % 2 == 1))
            ans = "```json\n" + json.dumps({"children": [self._child(add_coldstart=wants_cs) for _ in range(n)]}) + "\n```"
        return LLMReply(answer=ans, seconds=0.0, prompt_tokens=len(sysm) // 4, completion_tokens=len(ans) // 4,
                        finish="stop")


# ---------------------------------------------------------------- CLI
def _args(argv):
    ap = argparse.ArgumentParser(prog="piezo_synth.evo_run")
    ap.add_argument("--arena", default="yue2024_sshi")
    ap.add_argument("--out", required=True)
    ap.add_argument("--fake", action="store_true", help="scripted model + analytic stand-in for LTspice")
    ap.add_argument("--resume", action="store_true", help="continue from <out>/state.json")
    ap.add_argument("--calibrate-only", action="store_true")
    ap.add_argument("--calibration", default=None,
                    help="use this calibration.json (from an earlier --calibrate-only run) instead of calibrating")
    ap.add_argument("--hours", type=float, default=48.0, help="budget of the whole run, across resumes")
    ap.add_argument("--session-hours", type=float, default=None, help="end this process after so many hours")
    ap.add_argument("--max-generations", type=int, default=None)
    ap.add_argument("--islands", type=int, default=8)
    ap.add_argument("--children", type=int, default=4, help="children per operator call")
    ap.add_argument("--g-lab", type=int, default=5, help="generations between lab-head calls")
    ap.add_argument("--size-budget", type=int, default=200, help="CMA-ES evaluations per sized child")
    ap.add_argument("--mc", type=int, default=16, help="Monte Carlo samples per archive candidate")
    ap.add_argument("--cal-budget", type=int, default=240)
    ap.add_argument("--bar-budget", type=int, default=200)
    ap.add_argument("--llm-url", default=LITELLM_URL)
    ap.add_argument("--llm-model", default=LITELLM_MODEL)
    ap.add_argument("--llm-key", default=DEFAULT_KEY, help="file holding the gateway key ('' for none)")
    ap.add_argument("--llm-timeout", type=float, default=1800)
    ap.add_argument("--llm-concurrency", type=int, default=4)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--sim-timeout", type=float, default=150.0,
                    help="seconds per simulation (calibration p99 55 s; a stiff circuit holds a whole batch)")
    ap.add_argument("--fast-prescreen", action="store_true",
                    help="run millisecond switched-MNA Python pre-screen before LTspice to drop shorted/chattering children")
    ap.add_argument("--specialist-team", action="store_true",
                    help="enable the 4-specialist agentic synthesis team (power_stage, timing_control, coldstart_startup, ledger_critic)")
    ap.add_argument("--coldstart", action="store_true",
                    help="require Phase-1 0 V UVLO cold-start verification before archiving or counting a win")
    ap.add_argument("--auto-coldstart-repair", action="store_true",
                    help="deterministically graft in-class passive startup branches onto high-G non-starting circuits")
    ap.add_argument("--fast-warmstart", type=int, default=0,
                    help="fast_solver CMA-ES warm-start evaluations before LTspice sizing (0 = off)")
    ap.add_argument("--pareto-grid", action="store_true",
                    help="evaluate uniform 6-point V_rect grid and Pareto-A/B hypervolume on archived circuits")
    ap.add_argument("--no-stagnation", action="store_true",
                    help="relentless mode: never stop on stagnation; escalate reseeding to 2 islands when stagnant")
    ap.add_argument("--fast-ratchet", action="store_true",
                    help="micro-size children in fast_solver and gate LTspice on parent fast_G or lower hardware cost")
    ap.add_argument("--fast-ratchet-evals", type=int, default=24,
                    help="fast_micro_size CMA-ES evaluations per child when --fast-ratchet is enabled")
    ap.add_argument("--fast-ratchet-tol", type=float, default=0.98,
                    help="minimum fraction of parent fast_G required to pass --fast-ratchet into LTspice")
    ap.add_argument("--strict-hill-climb", action="store_true",
                    help="admit children into island parent pools only on strict LTspice gain/cost/wide-V improvement")
    ap.add_argument("--seed", type=int, default=0)
    return ap.parse_args(argv)


def main(argv: Optional[List[str]] = None, backend: Optional[Callable] = None, llm=None) -> int:
    args = _args(argv)
    out = Path(args.out)
    if (out / "state.json").exists() and not args.resume and not args.calibrate_only:
        print(f"{out} already holds a run (state.json): pass --resume to continue it, or choose another --out",
              flush=True)
        return 2
    base = arena(args.arena)
    if llm is None:   # before any simulation: a missing key file stops here
        llm = FakeEvoLLM(base) if args.fake else GemmaClient(
            url=args.llm_url, model=args.llm_model, timeout=args.llm_timeout, api_key_file=args.llm_key or None)
    out.mkdir(parents=True, exist_ok=True)
    rec = RunRecorder(out)
    rec.log("setup", f"arena {base.id}; out {out}; {'FAKE ' if args.fake else ''}model {args.llm_model} at "
                     f"{args.llm_url}; python {platform.python_version()}; workers {args.workers}")
    real_backend = backend or (fake_backend(base) if args.fake else ltspice_backend())
    sim = Simulator(real_backend, out, workers=args.workers, timeout=args.sim_timeout,
                    scratch=None if (backend or args.fake) else scratch_from_env(),
                    start_spacing=0.0 if (backend or args.fake) else 0.3)
    try:
        cal_file = out / "calibration.json"
        if args.calibration and not cal_file.exists():
            src = Path(args.calibration)
            if not src.exists():
                rec.log("cal", f"no calibration file {src}: run --calibrate-only first")
                return 2
            cal_file.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
        cal = json.loads(cal_file.read_text(encoding="utf-8")) if cal_file.exists() else {}
        if cal.get("human_bar"):
            rec.log("cal", f"reusing {cal_file}: passed={cal.get('passed')}, bar G={cal['human_bar'].get('bar')}")
        elif args.fake:
            cal = {"arena": base.id, "fake": True, "passed": True, "fitted": {}, "errors": {},
                   "note": "fake run: no calibration fit"}
            if base.limits.l_total_h <= 0:
                from .core_library import sshc_multi
                bar_circs = {"sshc2": sshc_multi(2, base.cp_f)}
            else:
                bar_circs = None
            cal["human_bar"] = human_bar(base, sim, budget=min(args.bar_budget, 16), seed=args.seed, circuits=bar_circs)
            cal_file.write_text(json.dumps(cal, indent=2), encoding="utf-8")
        else:
            cal = run_calibration(base, sim, args.cal_budget, args.bar_budget, args.seed, out)
        if not cal.get("passed"):
            rec.log("cal", "CALIBRATION FAILED: a target misses the 15 % gate; the arena cannot be used")
            return 2
        human = cal["human_bar"]
        if human.get("bar") is None:
            rec.log("cal", "the human circuit could not be evaluated: no bar, no search")
            return 2
        if args.calibrate_only:
            return 0
        a = base if args.fake else calibrated_arena(args.arena, out)
        cfg = EvoConfig(n_islands=args.islands, children_per_call=args.children, g_lab=args.g_lab,
                        size_budget=min(args.size_budget, 16) if args.fake else args.size_budget,
                        wall_s=args.hours * 3600, llm_concurrency=args.llm_concurrency,
                        mc_samples=min(args.mc, 2) if args.fake else args.mc, seed=args.seed,
                        max_generations=args.max_generations, fast_prescreen=args.fast_prescreen,
                        specialist_team=args.specialist_team, require_coldstart=args.coldstart,
                        auto_coldstart_repair=args.auto_coldstart_repair,
                        fast_warmstart_evals=args.fast_warmstart, eval_pareto_grid=args.pareto_grid,
                        no_stagnation=args.no_stagnation, fast_ratchet=args.fast_ratchet,
                        fast_ratchet_evals=args.fast_ratchet_evals, fast_ratchet_tol=args.fast_ratchet_tol,
                        strict_hill_climb=args.strict_hill_climb)
        engine = Engine(cfg, a, llm, sim, rec, human)
        if args.resume and not engine.resume():
            rec.log("evo", "no state.json yet: starting a new run")
        rec.log("evo", f"human bar G={human['bar']:.3f}; win line {cfg.win_margin:.2f}x; {cfg.n_islands} islands")
        res = engine.run(session_s=args.session_hours * 3600 if args.session_hours else None)
        best = res.get("best") or {}
        outcome = {"stop_reason": res["stop_reason"], "generations": res["generations"],
                   "wins": res.get("wins", []), "stats": res.get("stats", {}),
                   "best": {k: best.get(k) for k in ("name", "hash", "g_net", "in_class")},
                   "bar": human["bar"], "sim_stats": dict(sim.stats)}
        if "specialist_stats" in res:
            outcome["specialist_stats"] = res["specialist_stats"]
        if "pareto" in res:
            outcome["pareto"] = res["pareto"]
        rec.write_json("outcome.json", outcome)
    finally:
        sim.close()
    write_report(out)
    rec.log("done", f"stop {res['stop_reason']} after {res['generations']} generations; best G "
                    f"{best.get('g_net')}; wins {len(res.get('wins', []))}; report {out / 'report.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
