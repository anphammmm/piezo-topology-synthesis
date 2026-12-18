"""Score one genome in one arena: net gain G = (P_out - P_ctrl) / P_FBR*, at the genome's own optimal
V_rect (as the papers measure: sweep V_REC, take the peak), plus the anti-cheating audit.

P_ctrl charges what the netlist cannot see: the quiescent power of every comparator (detectors and
active diodes), every phase timer, and the gate charge of every switch-on event."""
from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from .evo_arena import Arena, ColdStartConfig, p_fbr_star
from .evo_genome import Genome, hardware
from .evo_netlist import LEDGER_NAMES, build_arena_netlist, build_coldstart_netlist

AVG_CYCLES = 10
WINDOW_SHIFT = 3
AUDIT_TOL = 0.02
NEEDED = LEDGER_NAMES + ("pout", "nflip", "vmax_abs")


_SINGULAR = re.compile(r"singular matrix:?\s*check node\s+(\S+)", re.I)
_TSTEP = re.compile(r"time ?step too small", re.I)
_TIMEOUT = re.compile(r"time ?out|timed out|didn.t finish within", re.I)
_KEY_LINE = re.compile(r"error|unknown|can't|cannot|fail|invalid|not found|missing", re.I)


def explain_sim_error(err: str) -> str:
    """The cause of a failed simulation in one line the model can act on. An LTspice error is its whole
    log, whose header (version, file, options) says nothing and used to crowd the cause out."""
    txt = str(err or "").strip()
    if not txt:
        return "simulation failed"
    m = _SINGULAR.search(txt)
    if m:
        return (f"singular matrix at node {m.group(1)}: the solver broke down there; causes: switching that "
                f"chatters (a detector that re-fires during its own flip, e.g. one comparing the piezo with "
                f"V_rect while the bridge conducts), a node without a DC path, or a loop of ideal elements")
    if _TSTEP.search(txt):
        return "time step too small: the simulation stalled (a switch chattering or an undamped fast oscillation)"
    if _TIMEOUT.search(txt):
        return "the simulation ran out of time: a stiff circuit (fast ringing or a switch chattering)"
    lines = [ln.strip() for ln in txt.splitlines() if ln.strip()]
    key = [ln for ln in lines if _KEY_LINE.search(ln)]
    return " | ".join(key or lines[-3:])[:300]


def port_vs_fbr(ledger: dict, a: Arena, avg_cycles: int = AVG_CYCLES, f_scale: float = 1.0) -> Optional[float]:
    """Mean power the piezo port converts over the window, relative to P_FBR*. Far below 1 means the
    source is shorted, clamped or disconnected: the loss fractions of a near-zero e_port mean nothing."""
    e = ledger.get("e_port")
    if e is None or not math.isfinite(e):
        return None
    return e * (a.freq_hz * f_scale) / avg_cycles / p_fbr_star(a)


def p_ctrl(g: Genome, a: Arena, nflip_per_period: float, f_scale: float = 1.0) -> float:
    t = a.tech
    hw = hardware(g)
    n_timers = len(g.phases) + sum(1 for ph in g.phases if getattr(ph, "repeat", 1) > 1)
    return ((hw["n_det"] + hw["n_act"]) * t.p_det_w + n_timers * t.p_timer_w
            + nflip_per_period * 2 * t.qg_c * t.vdrive_v * (a.freq_hz * f_scale))


@dataclass
class ArenaEval:
    ok: bool
    g_net: float
    p_out: float
    p_ctrl: float
    vrect: float
    ledger: dict = field(default_factory=dict)
    error: str = ""
    n_sims: int = 0
    tried: List[Tuple[float, float]] = field(default_factory=list)   # (V_rect, G) of every feasible point

    @property
    def vmax_abs(self) -> float:
        v = (self.ledger or {}).get("vmax_abs")
        return float(v) if (v is not None and math.isfinite(float(v))) else 0.0


@dataclass
class Audit:
    passed: bool
    balance_err: float
    step_err: float
    window_err: float
    warnings: List[str] = field(default_factory=list)


@dataclass
class ColdStartEval:
    ok: bool
    started: bool
    feasible: bool
    t_uvlo_s: Optional[float]
    t_target_s: Optional[float]
    vout_max: float
    vout_end: float
    vmax_cs: float
    error: str = ""


@dataclass
class _Point:
    vrect: float
    ok: bool
    feasible: bool
    g_net: float
    p_out: float
    p_ctrl: float
    meas: dict
    error: str


def active_vrect_min(g: Genome, a: Arena) -> float:
    """Minimum legal steady-state operating rail V_rect for Phase 2 on cold-start arenas.

    Active switches/comparators cannot sustain oscillation or control below UVLO drop-out
    (a.coldstart.v_uvlo_off, e.g. 1.0 V); passive-only rectifiers retain a.vrect_range[0].
    """
    lo = float(a.vrect_range[0])
    if a.coldstart is None:
        return lo
    hw = hardware(g)
    if hw["n_switch"] > 0 or hw["n_act"] > 0 or hw["n_phase"] > 0:
        return min(float(a.vrect_range[1]), max(lo, float(a.coldstart.v_uvlo_off)))
    return lo


def _point(g: Genome, a: Arena, vrect: float, r, f_scale: float = 1.0) -> _Point:
    if not r.ok:
        return _Point(vrect, False, False, 0.0, 0.0, 0.0, {}, explain_sim_error(r.error))
    m = r.meas
    missing = [k for k in NEEDED if m.get(k) is None]
    if missing:
        return _Point(vrect, False, False, 0.0, 0.0, 0.0, dict(m), f"measurements missing: {', '.join(missing)}")
    bad = [k for k in NEEDED if not math.isfinite(m[k])]
    if bad:
        return _Point(vrect, False, False, 0.0, 0.0, 0.0, dict(m), f"measurements not finite: {', '.join(bad)}")
    pc = p_ctrl(g, a, m["nflip"] / AVG_CYCLES, f_scale=f_scale)
    gn = (m["pout"] - pc) / p_fbr_star(a)
    if m["pout"] <= 0:
        gn = min(0.0, gn)
    feasible = m["vmax_abs"] <= a.v_rating
    if a.coldstart is not None and float(vrect) < active_vrect_min(g, a) - 1e-9:
        feasible = False
    return _Point(vrect, True, feasible, gn, m["pout"], pc, dict(m), "")


def _vertex(p: List[Tuple[float, float]]) -> Optional[float]:
    (x1, f1), (x2, f2), (x3, f3) = sorted(p)
    den = (x1 - x2) * (x1 - x3) * (x2 - x3)
    if den == 0:
        return None
    qa = (x3 * (f2 - f1) + x2 * (f1 - f3) + x1 * (f3 - f2)) / den
    qb = (x3 * x3 * (f1 - f2) + x2 * x2 * (f3 - f1) + x1 * x1 * (f2 - f3)) / den
    if qa >= 0:
        return None
    return -qb / (2 * qa)


def _propose(pts: Dict[float, _Point], lo: float, hi: float, k: int) -> List[float]:
    feas = sorted((p.vrect, p.g_net) for p in pts.values() if p.feasible)
    if not feas:
        return []
    best_x, _ = max(feas, key=lambda t: t[1])
    xs = sorted(pts)
    i = xs.index(best_x)
    xl = xs[i - 1] if i > 0 else lo
    xr = xs[i + 1] if i + 1 < len(xs) else hi
    if xr in pts and not pts[xr].feasible:
        c = 0.5 * (best_x + xr)
    elif xl in pts and not pts[xl].feasible:
        c = 0.5 * (best_x + xl)
    else:
        near = sorted(feas, key=lambda t: abs(t[0] - best_x))[:3]
        v = _vertex(near) if len(near) == 3 else None
        c = 0.5 * (best_x + (xr if xr != best_x else xl)) if v is None else min(max(v, xl), xr)
    spread = (xr - xl) / 4
    cands = [c, c - spread, c + spread][:k]
    out = []
    for v in cands:
        v = round(min(max(v, lo), hi), 6)
        if all(abs(v - x) > 1e-4 for x in list(pts) + out):
            out.append(v)
    return out


def evaluate_genome(g: Genome, a: Arena, sim, label: str, vrect: Optional[float] = None,
                    max_sims: int = 8, variation: Optional[dict] = None) -> ArenaEval:
    pts: Dict[float, _Point] = {}

    f_scale = float((variation or {}).get("f_scale", 1.0))

    def run(vs: List[float]) -> Optional[_Point]:
        jobs = [(f"{label}@{v:.4g}", build_arena_netlist(g, a, v, avg_cycles=AVG_CYCLES, variation=variation,
                                                          title=label)) for v in vs]
        for v, r in zip(vs, sim.run(jobs)):
            pts[v] = _point(g, a, v, r, f_scale=f_scale)
            if not pts[v].ok:
                return pts[v]
        return None

    lo = active_vrect_min(g, a)
    hi = float(a.vrect_range[1])
    if vrect is not None:
        first = [float(vrect)]
    else:
        h = (hi - lo) / 4
        first = [round(lo + h * (i + 0.5), 6) for i in range(4)][:max_sims]
    bad = run(first)
    if bad is not None:
        return ArenaEval(False, 0.0, 0.0, 0.0, bad.vrect, bad.meas, bad.error, len(pts))
    if vrect is None:
        rounds = 0
        while len(pts) < max_sims:
            cands = _propose(pts, lo, hi, min(3 if rounds == 0 else 1, max_sims - len(pts)))
            if not cands:
                break
            rounds += 1
            bad = run(cands)
            if bad is not None:
                return ArenaEval(False, 0.0, 0.0, 0.0, bad.vrect, bad.meas, bad.error, len(pts))
    feas = [p for p in pts.values() if p.feasible]
    if not feas:
        worst = max(p.meas.get("vmax_abs", 0.0) for p in pts.values())
        if worst <= a.v_rating and a.coldstart is not None and all(v < lo - 1e-9 for v in pts):
            return ArenaEval(False, 0.0, 0.0, 0.0, min(pts), {},
                             f"below UVLO drop-out: V_rect < {lo:g} V for active circuit", len(pts))
        return ArenaEval(False, 0.0, 0.0, 0.0, min(pts), {}, f"voltage rating: max |V| {worst:.3g} V exceeds "
                         f"{a.v_rating:g} V at every V_rect tried", len(pts))
    b = max(feas, key=lambda p: p.g_net)
    return ArenaEval(True, b.g_net, b.p_out, b.p_ctrl, b.vrect, b.meas, "", len(pts),
                     sorted((p.vrect, p.g_net) for p in feas))


def _rel(x: float, ref: float) -> float:
    return abs(x - ref) / max(abs(ref), 1e-12)


def audit(g: Genome, a: Arena, sim, ev: ArenaEval, label: str) -> Audit:
    """Energy balance of the ledger, a 10x finer time step and a window shifted back by WINDOW_SHIFT
    periods must each agree within AUDIT_TOL, and both check runs must keep the voltage rating. A result above
    the arena's family bound is a warning for a human to check, not a failure."""
    nan = float("nan")
    if not ev.ok:
        return Audit(False, nan, nan, nan, [f"evaluation failed: {ev.error}"])
    led = ev.ledger
    rest = sum(led[k] for k in LEDGER_NAMES if k != "e_port")
    balance = abs(led["e_port"] - rest) / max(abs(led["e_port"]), 1e-30)
    jobs = [(f"{label}#fine", build_arena_netlist(g, a, ev.vrect, avg_cycles=AVG_CYCLES, fine=True, title=label)),
            (f"{label}#shift", build_arena_netlist(g, a, ev.vrect, avg_cycles=AVG_CYCLES,
                                                   window_shift=WINDOW_SHIFT, title=label))]
    rf, rs = (_point(g, a, ev.vrect, r) for r in sim.run(jobs))
    warnings = []
    for name, p in (("fine step", rf), ("shifted window", rs)):
        if not p.ok:
            warnings.append(f"{name} run failed: {p.error}")
        elif not p.feasible:   # the finer step resolves ringing the normal one smooths over
            warnings.append(f"{name} run breaks the voltage rating: max |V| {p.meas['vmax_abs']:.3g} V above "
                            f"the {a.v_rating:g} V rating")
    rated = rf.feasible and rs.feasible
    step = _rel(rf.g_net, ev.g_net) if rf.ok else math.inf
    window = _rel(rs.g_net, ev.g_net) if rs.ok else math.inf
    vpeak = led.get("vpeak_abs")
    if vpeak is not None and vpeak > a.v_rating:
        warnings.append(f"raw peak {vpeak:.3g} V above the {a.v_rating:g} V rating (a switch-off transient; the "
                        f"rating is checked on 1 us averages, max {led.get('vmax_abs', float('nan')):.3g} V)")
    if ev.g_net > a.family_bound_g:
        warnings.append(f"G {ev.g_net:.3f} is above the family bound {a.family_bound_g:.3f}: check the physics by hand")
    # steady state: energy taken out of (or put into) storage over the window is not harvest
    stored = abs(led["e_cap_delta"]) / max(abs(led["e_port"]), 1e-30)
    steady = stored < AUDIT_TOL
    if not steady:
        warnings.append(f"stored energy changed by {stored:.1%} of the port energy over the window: not in steady state")
    passed = balance < AUDIT_TOL and step < AUDIT_TOL and window < AUDIT_TOL and steady and rated
    return Audit(passed, balance, step, window, warnings)


_CS_REQUIRED = ("vout_max", "vout_end", "uvlo_end", "vmax_cs")


def evaluate_coldstart(g: Genome, a: Arena, sim, label: str = "cs",
                       cfg: Optional[ColdStartConfig] = None,
                       variation: Optional[dict] = None) -> ColdStartEval:
    """Phase-1 cold-start verification from V(out)=0 V under UVLO lockout.

    A circuit that never crosses v_uvlo_on (LTspice .meas t_uvlo FAIL'ed -> None) returns
    ok=True, started=False (not a simulator crash) so non-starters cache cleanly in sim_cache.jsonl."""
    cfg = cfg or a.coldstart or ColdStartConfig()
    net = build_coldstart_netlist(g, a, cfg=cfg, variation=variation, title=label)
    (r,) = sim.run([(f"{label}#cs", net)])
    m = r.meas or {}
    has_all_req = all(m.get(k) is not None and math.isfinite(m[k]) for k in _CS_REQUIRED)
    if not r.ok and not has_all_req:
        return ColdStartEval(False, False, False, None, None, 0.0, 0.0, 0.0, explain_sim_error(r.error))
    missing = [k for k in _CS_REQUIRED if m.get(k) is None]
    if missing:
        return ColdStartEval(False, False, False, None, None, 0.0, 0.0, 0.0,
                             f"cold-start measurements missing: {', '.join(missing)}")
    bad = [k for k in _CS_REQUIRED if not math.isfinite(m[k])]
    if bad:
        return ColdStartEval(False, False, False, None, None, 0.0, 0.0, 0.0,
                             f"cold-start measurements not finite: {', '.join(bad)}")
    t_uvlo_raw = m.get("t_uvlo")
    if "uv_ever" in m and m["uv_ever"] is not None:
        t_uvlo = float(t_uvlo_raw) if (m["uv_ever"] > 0.5 and t_uvlo_raw is not None and math.isfinite(t_uvlo_raw)) else None
    else:
        t_uvlo = float(t_uvlo_raw) if (t_uvlo_raw is not None and math.isfinite(t_uvlo_raw)) else None
    t_target_raw = m.get("t_target")
    if "tg_ever" in m and m["tg_ever"] is not None:
        t_target = float(t_target_raw) if (m["tg_ever"] > 0.5 and t_target_raw is not None and math.isfinite(t_target_raw)) else None
    else:
        t_target = float(t_target_raw) if (t_target_raw is not None and math.isfinite(t_target_raw)) else None
    vout_max = float(m["vout_max"])
    vout_end = float(m["vout_end"])
    uvlo_end = float(m["uvlo_end"])
    vmax_cs = float(m["vmax_cs"])
    feasible = bool(vmax_cs <= a.v_rating)
    started = bool(t_uvlo is not None and t_uvlo <= cfg.t_uvlo_max_s and uvlo_end > 0.5 and vout_end >= cfg.v_target)
    return ColdStartEval(True, started, feasible, t_uvlo, t_target, vout_max, vout_end, vmax_cs, "")
