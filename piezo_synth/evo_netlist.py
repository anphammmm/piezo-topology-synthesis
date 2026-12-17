"""LTspice netlist of one genome in one arena at one rectified voltage.

The harness owns: the coupled piezo (mechanical loop as an electrical analogue, started at its
open-circuit steady state), the output held at V_rect behind a 1 Ohm sense resistor, the losses
(switch Ron and model, inductor ESR as its own resistor, comparator delay and offset), the switching
program (comparators -> one-shot phases -> switch gates) and an energy ledger over a window of whole
excitation periods at the end of the run.

Ledger: e_port is the energy the transducer converts into electrical form over the window
(alpha * velocity * V_piezo). It equals e_out (into V_rect) + e_sw + e_lesr + e_diode + e_res
(every resistor, bleeds and the sense resistor included) + e_cap_delta (change of the energy stored
in Cp, the circuit's capacitors and inductors between the window ends). Control power (comparators,
timers, gate charge) is not in the netlist; evo_eval charges it from the counts and nflip.

Output: V_rect ramps up from 0 V over the first cycles (as a real output capacitor charges), so a flip
triggered by the end of the bridge's conduction can start even when V_rect is above the open-circuit
voltage; the window comes after the circuit has settled at the final V_rect.

Detectors: a comparator with an inertial delay (a single pole with the time constant that makes a clean
step cross 0.6 after det_delay, then a Schmitt latch at 0.4/0.6), so it ignores glitches shorter than
its delay, e.g. the ringing of an inductor with the switch capacitance after a switch opens.

Phases: a phase is a non-retriggerable one-shot. A detector-triggered phase is armed while its
detector's output is 0 and starts when the output becomes 1; a chained "end:<id>" phase is armed
while that phase runs and starts when it ends. Once started it runs for exactly its duration (a timer,
idt with reset), whatever its trigger does meanwhile, and is disarmed until re-armed. Each phase is two
fast latches (state evo_g_<id>, arm evo_a_<id>: 1 pF charged by a 1 mS behavioural source) and a timer."""
from __future__ import annotations

import math
from typing import Dict, List, Optional, Tuple

from .evo_arena import Arena, ColdStartConfig, piezo_params
from .evo_genome import CP_REF, Genome, expand_phases, hardware
from .netlist import fmt, models_text

LEDGER_NAMES = ("e_port", "e_out", "e_sw", "e_lesr", "e_diode", "e_res", "e_cap_delta")
STEPS_PER_PERIOD = 1000
RSENSE = 1.0
LATCH_G = 1e-3     # S: latch drive, with LATCH_C a 1 ns time constant
LATCH_C = 1e-12
RATING_TAU = 1e-6   # the voltage rating applies to each voltage's magnitude low-passed at this time constant    # F
RPZ = 20e6
RBLEED = 1e9


def ft(t: float) -> str:
    """Times keep 10 digits so the window spans whole periods."""
    return "%.10g" % t


def ename(x) -> str:
    """The netlist name of a genome component: type letter, underscore, id. SPICE reads the element kind
    from the first letter, so an R named "V1" stays a resistor; the harness's own elements (Lm, Cp, Rsense,
    Resr_*, Coss_*, Rbleed_*, B*) never have an underscore second, so they cannot collide."""
    return f"{x.type}_{x.id}"


def vd(a: str, b: str) -> str:
    """V(a,b), written without node 0 inside a pair."""
    if b == "0":
        return f"V({a})"
    if a == "0":
        return f"(-V({b}))"
    return f"V({a},{b})"


def oc_initial_state(a: Arena) -> Tuple[float, float]:
    """(x0, v0): displacement and velocity at t = 0 of the open-circuit steady state under the force
    F*sin(w t), so the run starts close to steady state instead of from rest."""
    p = piezo_params(a)
    w = 2 * math.pi * a.freq_hz
    z = complex(p.c, w * p.m - (p.k + p.alpha ** 2 / a.cp_f) / w)
    v = p.force_amp / z
    return (v / (1j * w)).imag, v.imag


def default_cycles(a: Arena, avg_cycles: int) -> int:
    """Five mechanical time constants (2*qm/w, i.e. qm/pi periods) to settle, bounded, plus the window."""
    settle = min(150, max(30, math.ceil(5 * a.qm / math.pi)))
    return settle + avg_cycles


def esr(a: Arena, l_h: float) -> float:
    """Series resistance of an inductor: its Q at the flip resonance with Cp, never below the
    repository's floor."""
    t = a.tech
    return max(math.sqrt(l_h / a.cp_f) / t.l_q, t.esr_base_ohm + t.esr_per_h * l_h)


def phase_seconds(g: Genome, a: Arena, l_scale: float = 1.0, cp_scale: float = 1.0) -> Dict[str, float]:
    comps = {x.id: x for x in g.components}
    out = {}
    for ph in g.phases:
        if ph.dur_kind == "abs":
            out[ph.id] = ph.dur
        else:
            li, ci = ph.lc
            c = a.cp_f * cp_scale if ci == CP_REF else comps[ci].value
            out[ph.id] = ph.dur * math.pi * math.sqrt(comps[li].value * l_scale * c)
    return out


def ramp_cycles(n_cycles: int, avg_cycles: int) -> int:
    """Cycles over which V_rect ramps up from 0: a fifth of the settling time, 2 to 10 cycles."""
    return max(2, min(10, (n_cycles - avg_cycles) // 5))


def _schedule(g: Genome, secs: Dict[str, float]) -> Dict[str, Tuple[str, float]]:
    """phase id -> (root detector id, start offset after the root trigger)."""
    by_id = {ph.id: ph for ph in g.phases}
    out: Dict[str, Tuple[str, float]] = {}

    def resolve(pid: str) -> Tuple[str, float]:
        if pid not in out:
            t = by_id[pid].trigger
            if t.startswith("end:"):
                prev_id = t[4:]
                prev = by_id[prev_id]
                root, off = resolve(prev_id)
                rep = max(1, getattr(prev, "repeat", 1))
                span = rep * secs[prev_id] + max(0, rep - 1) * getattr(prev, "gap", 0.0)
                out[pid] = (root, off + span)
            else:
                out[pid] = (t, 0.0)
        return out[pid]

    for ph in g.phases:
        resolve(ph.id)
    return out


def _max_tree(xs: List[str]) -> str:
    """max() of xs as a balanced tree: a chain as deep as xs is long overflowed LTspice's parser ("Stack
    overflow during parsing") at 128 rated voltages."""
    xs = list(xs)
    while len(xs) > 1:
        xs = [f"max({xs[i]},{xs[i + 1]})" if i + 1 < len(xs) else xs[i] for i in range(0, len(xs), 2)]
    return xs[0]


def build_arena_netlist(g: Genome, a: Arena, vrect: float, n_cycles: Optional[int] = None,
                        avg_cycles: int = 10, window_shift: int = 0, fine: bool = False,
                        variation: Optional[dict] = None, title: str = "") -> str:
    g = expand_phases(g)
    var = variation or {}
    t = a.tech
    p = piezo_params(a)
    f = a.freq_hz * var.get("f_scale", 1.0)   # excitation frequency; the beam keeps its resonance at a.freq_hz
    period = 1.0 / f
    n = default_cycles(a, avg_cycles) if n_cycles is None else n_cycles
    tstop = n * period
    t1 = tstop - window_shift * period
    t0 = t1 - avg_cycles * period
    win = f"FROM={ft(t0)} TO={ft(t1)}"
    ron = t.ron_ohm * var.get("ron_scale", 1.0)
    l_scale = var.get("l_scale", 1.0)
    cp = a.cp_f * var.get("cp_scale", 1.0)
    det_delay = t.det_delay_s * var.get("delay_scale", 1.0)
    x0, v0 = oc_initial_state(a)

    L: List[str] = [f"* evo arena {a.id} | {title or g.name} | vrect={fmt(vrect)}",
                    "* piezo: mechanical loop (force-voltage analogue) coupled by alpha",
                    f"Vf pzm1 0 SINE(0 {fmt(p.force_amp)} {fmt(f)})",
                    f"Lm pzm1 pzm2 {fmt(p.m)} Rser=0 ic={fmt(v0)}",
                    f"Rm pzm2 pzm3 {fmt(p.c)}",
                    f"Em pzm3 pzi pzp pzn {fmt(p.alpha)}",
                    f"Cm pzi 0 {fmt(1.0 / p.k)} ic={fmt(p.k * x0)}",
                    f"Bpz pzn pzp I={fmt(p.alpha)}*I(Lm)",
                    f"Cp pzp pzn {fmt(cp)} ic={fmt(p.alpha * x0 / cp)}",
                    f"Rpz pzp pzn {fmt(RPZ)}",
                    "* output: ramps from 0 V to V_rect (a charging output capacitor), then held",
                    f"Rsense out evo_vr {fmt(RSENSE)}",
                    f"Vrect evo_vr 0 PWL(0 0 {ft(ramp_cycles(n, avg_cycles) * period)} {fmt(vrect)})",
                    "* circuit"]
    e_res = [("out", "evo_vr", "Rsense"), ("pzp", "pzn", "Rpz")]
    e_sw, e_diode, e_lesr = [], [], []
    stored: List[Tuple[str, str, float]] = [("q_cp", "V(pzp,pzn)", cp)]
    gate_of: Dict[str, List[str]] = {}
    for ph in g.phases:
        for s in ph.switches:
            gate_of.setdefault(s, []).append(ph.id)
    rated: List[Tuple[str, str]] = []     # device terminals whose voltage the rating also bounds
    for x in g.components:
        na, nb = x.nodes
        n = ename(x)
        if x.type == "R":
            L.append(f"{n} {na} {nb} {fmt(x.value)}")
            e_res.append((na, nb, n))
        elif x.type == "C":
            L.append(f"{n} {na} {nb} {fmt(x.value)}")
            stored.append((f"q_{n}", vd(na, nb), x.value))
            rated.append((na, nb))
        elif x.type == "L":
            lv = x.value * l_scale
            mid = f"evo_l_{x.id}"
            L.append(f"{n} {na} {mid} {fmt(lv)} Rser=0")
            L.append(f"Resr_{x.id} {mid} {nb} {fmt(esr(a, lv))}")
            L.append(f"Rp_{x.id} {na} {mid} {fmt(t.l_rp_k * math.sqrt(lv / t.coss_f))}")
            e_lesr.append((mid, nb, f"Resr_{x.id}"))
            e_lesr.append((na, mid, f"Rp_{x.id}"))
            stored.append((f"q_{n}", f"I({n})", lv))
        elif x.type == "D":
            L.append(f"{n} {na} {nb} {x.model}")
            e_diode.append((na, nb, n))
            rated.append((na, nb))
        elif x.type == "S":
            L.append(f"{n} {na} {nb} evo_gs_{x.id} 0 SWA")
            L.append(f"Coss_{x.id} {na} {nb} {fmt(t.coss_f)}")
            L.append(f"Dbody_{x.id} {nb} {na} DBODY")   # NMOS: drain na, source nb, body diode source -> drain
            e_sw.append((na, nb, n))
            e_diode.append((nb, na, f"Dbody_{x.id}"))
            stored.append((f"q_Coss_{x.id}", vd(na, nb), t.coss_f))
            rated.append((na, nb))
        else:
            raise ValueError(f"{x.id}: type {x.type} has no arena netlist line")

    # The phase timers are fixed one-shots sized for the nominal L and Cp: in a Monte Carlo draw the physical L and
    # Cp move but the timers do not (a timer tracking them would be an oracle); they have their own spread instead
    secs = {k: v * var.get("timer_scale", 1.0) for k, v in phase_seconds(g, a).items()}
    if g.detectors:
        L.append("* switching program: comparators (offset, delay) -> one-shot phases -> gates")
    gl = fmt(LATCH_G)
    gf = fmt(LATCH_C * math.log(1 / 0.4) / det_delay)   # single pole: a clean step crosses 0.6 after det_delay
    for d in g.detectors:
        on, off = ("1", "0") if d.edge == "rise" else ("0", "1")
        f, o = f"V(evo_f_{d.id})", f"V(evo_t_{d.id})"
        if d.hyst > 0:   # fires above offset + h/2, releases below offset - h/2, holds its state in between
            hi, lo = fmt(t.det_offset_v + d.hyst / 2), fmt(t.det_offset_v - d.hyst / 2)
            hold = f"if({o}>0.5,1,0)"   # the latch output as it is (the edge already inverted on/off)
            cmp_ = f"if({vd(d.plus, d.minus)}>{hi},{on},if({vd(d.plus, d.minus)}<{lo},{off},{hold}))"
        else:
            cmp_ = f"if({vd(d.plus, d.minus)}>{fmt(t.det_offset_v)},{on},{off})"
        L.append(f"Bdf_{d.id} 0 evo_f_{d.id} I={gf}*({cmp_}-{f})")
        L.append(f"Cdf_{d.id} evo_f_{d.id} 0 {fmt(LATCH_C)}")
        L.append(f"Rdf_{d.id} evo_f_{d.id} 0 1G")
        L.append(f"Bdet_{d.id} 0 evo_t_{d.id} I=if({f}>0.6,{gl}*(1-{o}),if({f}<0.4,-{gl}*{o},"
                 f"if({o}>0.5,{gl}*(1-{o}),-{gl}*{o})))")
        L.append(f"Ct_{d.id} evo_t_{d.id} 0 {fmt(LATCH_C)}")
        L.append(f"Rt_{d.id} evo_t_{d.id} 0 1G")
    for ph in g.phases:
        if ph.trigger.startswith("end:"):          # armed while the phase it follows runs, starts when it ends
            src = f"V(evo_g_{ph.trigger[4:]})"
            pre, go = f"{src}>0.5", f"{src}<0.5"
        else:                                      # armed while the detector output is 0, starts when it is 1
            src = f"V(evo_t_{ph.trigger})"
            pre, go = f"{src}<0.5", f"{src}>0.5"
        s, arm, tm = f"V(evo_g_{ph.id})", f"V(evo_a_{ph.id})", f"V(evo_tm_{ph.id})"
        L.append(f"Btm_{ph.id} evo_tm_{ph.id} 0 V=idt(1,0,{s}<0.5)")
        L.append(f"Ba_{ph.id} 0 evo_a_{ph.id} I=if({s}>0.5,-{gl}*{arm},if(({pre})|({arm}>0.5),{gl}*(1-{arm}),"
                 f"-{gl}*{arm}))")
        L.append(f"Ca_{ph.id} evo_a_{ph.id} 0 {fmt(LATCH_C)}")
        L.append(f"Rla_{ph.id} evo_a_{ph.id} 0 1G")     # a DC path for the latch node (the drive holds it)
        stop_cond = f"{tm}>={fmt(secs[ph.id])}"
        if ph.until is not None:
            if ph.until.startswith("zcs:"):
                il = f"I(L_{ph.until[4:]})"
                zp, zn = f"V(evo_zp_{ph.id})", f"V(evo_zn_{ph.id})"
                zf = f"V(evo_zf_{ph.id})"
                L.append(f"Bzp_{ph.id} 0 evo_zp_{ph.id} I=if({s}<0.5,-{gl}*{zp},"
                         f"if((({il}>5e-6)&({zn}<0.5))|({zp}>0.5),{gl}*(1-{zp}),-{gl}*{zp}))")
                L.append(f"Czp_{ph.id} evo_zp_{ph.id} 0 {fmt(LATCH_C)}")
                L.append(f"Rzp_{ph.id} evo_zp_{ph.id} 0 1G")
                L.append(f"Bzn_{ph.id} 0 evo_zn_{ph.id} I=if({s}<0.5,-{gl}*{zn},"
                         f"if((({il}<-5e-6)&({zp}<0.5))|({zn}>0.5),{gl}*(1-{zn}),-{gl}*{zn}))")
                L.append(f"Czn_{ph.id} evo_zn_{ph.id} 0 {fmt(LATCH_C)}")
                L.append(f"Rzn_{ph.id} evo_zn_{ph.id} 0 1G")
                raw_zcs = f"if((({zp}>0.5)&({il}<=0))|(({zn}>0.5)&({il}>=0)),1,0)"
                L.append(f"Bzdf_{ph.id} 0 evo_zf_{ph.id} I=if({s}<0.5,-{gl}*{zf},{gf}*({raw_zcs}-{zf}))")
                L.append(f"Czdf_{ph.id} evo_zf_{ph.id} 0 {fmt(LATCH_C)}")
                L.append(f"Rzdf_{ph.id} evo_zf_{ph.id} 0 1G")
                stop_cond = f"({stop_cond})|({zf}>0.6)"
            elif ph.until.startswith("det:"):
                zid = ph.until[4:]
                stop_cond = f"({stop_cond})|(({tm}>{fmt(2 * det_delay)})&(V(evo_t_{zid})>0.5))"
        L.append(f"Bs_{ph.id} 0 evo_g_{ph.id} I=if({stop_cond},-{gl}*{s},"
                 f"if(({s}>0.5)|(({go})&({arm}>0.5)),{gl}*(1-{s}),-{gl}*{s}))")
        L.append(f"Cs_{ph.id} evo_g_{ph.id} 0 {fmt(LATCH_C)}")
        L.append(f"Rls_{ph.id} evo_g_{ph.id} 0 1G")
    for x in g.components:
        if x.type == "S":
            ors = "|".join(f"(V(evo_g_{pid})>0.5)" for pid in gate_of.get(x.id, []))
            L.append(f"Bgs_{x.id} evo_gs_{x.id} 0 V=if({ors or '0'},1,0)")

    nodes = sorted({nd for x in g.components for nd in x.nodes} - {"0", "out"})
    bleed = sorted(set(nodes) | {"pzp", "pzn"})
    for nd in bleed:
        L.append(f"Rbleed_{nd} {nd} 0 {fmt(RBLEED)}")
        e_res.append((nd, "0", f"Rbleed_{nd}"))

    L += [f".model SWA SW(Ron={fmt(ron)} Roff={fmt(t.roff_ohm)} Vt=0.5 Vh=-0.1)",
          f".model DACT D(Ron={fmt(ron)} Roff={fmt(t.roff_ohm)} Vfwd={fmt(t.det_offset_v)})",
          ".model DIDEAL D(Ron=1m Roff=1G Vfwd=0)",
          ".model DBODY D(Is=1e-14 N=1 Rs=1 BV=30)",   # a switch's body diode: about 0.66 V at 1 mA
          models_text(var or None),
          f".temp {fmt(27.0 + var.get('dtemp', 0.0))}",
          ".options plotwinsize=0"]
    maxstep = period / STEPS_PER_PERIOD / (10 if fine else 1)
    # trapezoidal steps inside a flip set its phase error (reltol 1e-3 gave ~1 %, a flip ending before the
    # current zero); 1e-4 costs little (the slow parts are bounded by maxstep). The fine run keeps it: at 1e-5
    # LTspice stops at the first step with a singular matrix at pzp, the human SSHI included
    L.append(".options reltol=1e-4" + (f" cshunt={fmt(a.cshunt_f)}" if a.cshunt_f > 0 else ""))
    # Every run saves data from one period before the window (every .meas is inside it). Waveform files filled a
    # job's 10 GiB scratch twice: fine runs (10x a normal file) and children crawling to the timeout with tiny steps
    tsave = t0 - period
    L.append(f".tran 0 {ft(tstop)} {ft(tsave) if tsave > 0 else 0} {fmt(maxstep)} uic")

    def vi(terms, dissipative=False):
        # LTspice's switch current runs the other way from a resistor's: a switch only dissipates, so abs()
        return "+".join(f"abs({vd(u, v)}*I({dev}))" if dissipative else f"{vd(u, v)}*I({dev})"
                        for u, v, dev in terms)

    L.append(f".meas TRAN e_port INTEG {fmt(p.alpha)}*I(Lm)*V(pzp,pzn) {win}")
    L.append(f".meas TRAN e_out INTEG V(evo_vr)*I(Vrect) {win}")
    for name, terms in (("e_sw", e_sw), ("e_lesr", e_lesr), ("e_diode", e_diode), ("e_res", e_res)):
        L.append(f".meas TRAN {name} INTEG {vi(terms, name == 'e_sw')} {win}" if terms
                 else f".meas TRAN {name} PARAM 0")
    parts = []
    for q, expr, val in stored:
        L.append(f".meas TRAN {q}0 FIND {expr} AT={ft(t0)}")
        L.append(f".meas TRAN {q}1 FIND {expr} AT={ft(t1)}")
        parts.append(f"0.5*{fmt(val)}*({q}1*{q}1-{q}0*{q}0)")
    L.append(f".meas TRAN e_cap_delta PARAM {'+'.join(parts)}")
    L.append(f".meas TRAN pout PARAM e_out/{ft(t1 - t0)}")
    counts = []
    for ph in g.phases:
        if ph.until is None:
            L.append(f".meas TRAN on_{ph.id} INTEG V(evo_g_{ph.id}) {win}")
            counts.append(f"{len(set(ph.switches))}*on_{ph.id}/{fmt(secs[ph.id])}")
        else:
            L.append(f".meas TRAN pls_{ph.id} INTEG max(0,I(Cs_{ph.id})) {win}")
            counts.append(f"{len(set(ph.switches))}*pls_{ph.id}/{fmt(LATCH_C)}")
    L.append(f".meas TRAN nflip PARAM {'+'.join(counts) if counts else '0'}")
    # Rated voltages: every node and the voltage across each switch, diode and capacitor. The rating applies
    # to sustained voltages: the magnitude of each one is low-passed at RATING_TAU, so the few-hundred-ns
    # overshoot of a switch capacitance charged through an inductor at switch-off (clamped by the pads' diodes in
    # silicon) does not count; its energy stays in the ledger and its raw peak is reported as vpeak_abs. The
    # filter takes |V|, not V: a symmetric MHz ringing (an inductor with the switch capacitance) averages to
    # about zero when signed and would pass the rating at any amplitude; rectified, it averages to 2/pi of its peak.
    rated_v = ["V(out)"] + [f"V({nd})" for nd in ["pzp", "pzn"] + [x for x in nodes if x not in ("pzp", "pzn")] +
                            [f"evo_l_{x.id}" for x in g.components if x.type == "L"]]
    rated_v += [vd(na, nb) for na, nb in sorted(set(rated)) if "0" not in (na, nb)]
    grt = fmt(LATCH_C / RATING_TAU)
    peaks, vmaxs = [], []
    for i, q in enumerate(rated_v):
        L.append(f"Brt{i} 0 evo_rt{i} I={grt}*(abs({q})-V(evo_rt{i}))")
        L.append(f"Crt{i} evo_rt{i} 0 {fmt(LATCH_C)}")
        L.append(f"Rrt{i} evo_rt{i} 0 1G")
        peaks.append(f"abs({q})")
        vmaxs.append(f"abs(V(evo_rt{i}))")
    L.append(f".meas TRAN vmax_abs MAX {_max_tree(vmaxs)} {win}")
    L.append(f".meas TRAN vpeak_abs MAX {_max_tree(peaks)} {win}")
    L.append(".end")
    return "\n".join(L) + "\n"


def build_coldstart_netlist(g: Genome, a: Arena, cfg: Optional[ColdStartConfig] = None,
                            variation: Optional[dict] = None, title: str = "") -> str:
    """Phase-1 cold-start verification netlist (isolated from Phase-2 build_arena_netlist).

    Starts with zero electrical pre-charge (Cp ic=0, harness-owned Cstor out 0 ic=0) under steady mechanical
    vibration, models realistic CMOS UVLO hysteresis lockout (evo_uvlo) + 3*det_delay POR release (evo_por),
    gates active diodes (DACT -> parallel parasitic DBODY when locked out, SWUV-gated DACT once V(out)>=v_uvlo_on),
    detectors, phases, and switches, applies standby/active quiescent control load Bctrl_q (omitted if p_q==0),
    and clamps V(out) at an upper PMIC handoff rail (reverse-biased Dreg_cs, open below v_clamp)."""
    cfg = cfg or a.coldstart or ColdStartConfig()
    g_orig = g
    g = expand_phases(g)
    var = variation or {}
    t = a.tech
    p = piezo_params(a)
    f = a.freq_hz * var.get("f_scale", 1.0)
    period = 1.0 / f
    tstop = max(float(cfg.tstop_s), 10.0 * period)
    ron = t.ron_ohm * var.get("ron_scale", 1.0)
    l_scale = var.get("l_scale", 1.0)
    cp = a.cp_f * var.get("cp_scale", 1.0)
    det_delay = t.det_delay_s * var.get("delay_scale", 1.0)
    x0, v0 = oc_initial_state(a)

    hw = hardware(g_orig)
    n_timers = len(g_orig.phases) + sum(1 for ph in g_orig.phases if getattr(ph, "repeat", 1) > 1)
    p_q = (hw["n_det"] + hw["n_act"]) * t.p_det_w + n_timers * t.p_timer_w
    v_clamp = min(float(cfg.v_clamp), max(float(cfg.v_uvlo_on) + 0.1, float(a.v_rating) - 0.1))

    L: List[str] = [
        f"* evo coldstart arena {a.id} | {title or g.name} | cstor={fmt(cfg.c_stor_f)} "
        f"uvlo={fmt(cfg.v_uvlo_on)}/{fmt(cfg.v_uvlo_off)}",
        "* piezo: mechanical steady vibration, zero electrical pre-charge (Cp ic=0)",
        f"Vf pzm1 0 SINE(0 {fmt(p.force_amp)} {fmt(f)})",
        f"Lm pzm1 pzm2 {fmt(p.m)} Rser=0 ic={fmt(v0)}",
        f"Rm pzm2 pzm3 {fmt(p.c)}",
        f"Em pzm3 pzi pzp pzn {fmt(p.alpha)}",
        f"Cm pzi 0 {fmt(1.0 / p.k)} ic={fmt(p.k * x0)}",
        f"Bpz pzn pzp I={fmt(p.alpha)}*I(Lm)",
        f"Cp pzp pzn {fmt(cp)} ic=0",
        f"Rpz pzp pzn {fmt(RPZ)}",
        "* cold-start storage, leakage, upper PMIC handoff clamp (open below v_clamp), and control supply",
        f"Cstor out 0 {fmt(cfg.c_stor_f)} ic=0",
        f"Rleak_out out 0 {fmt(cfg.r_leak_ohm)}",
        "Dreg_cs out evo_vclmp DIDEAL",
        "Rreg_cs evo_vclmp evo_vref 1",
        f"Vreg_cs evo_vref 0 {fmt(v_clamp)}",
    ]
    if p_q > 0.0:
        L.append(f"Bctrl_q out 0 I=if(V(evo_uvlo)>0.5,{fmt(p_q)}/max(V(out),{fmt(cfg.v_uvlo_off)}),"
                 f"{fmt(cfg.i_sleep_a)}*min(1,max(V(out),0)/{fmt(cfg.v_uvlo_on)}))")

    gl = fmt(LATCH_G)
    gf = fmt(LATCH_C * math.log(1 / 0.4) / det_delay)
    gpor = fmt(LATCH_C * math.log(1 / 0.4) / max(3.0 * det_delay, 1e-9))
    L += [
        "* UVLO hysteresis latch (evo_uvlo) + 3*det_delay POR release (evo_por)",
        f"Buvlo 0 evo_uvlo I=if(V(out)>{fmt(cfg.v_uvlo_on)},{gl}*(1-V(evo_uvlo)),"
        f"if(V(out)<{fmt(cfg.v_uvlo_off)},-{gl}*V(evo_uvlo),"
        f"if(V(evo_uvlo)>0.5,{gl}*(1-V(evo_uvlo)),-{gl}*V(evo_uvlo))))",
        f"Cuvlo evo_uvlo 0 {fmt(LATCH_C)}",
        "Ruvlo evo_uvlo 0 1G",
        f"Bporf 0 evo_porf I={gpor}*(if(V(evo_uvlo)>0.5,1,0)-V(evo_porf))",
        f"Cporf evo_porf 0 {fmt(LATCH_C)}",
        "Rporf evo_porf 0 1G",
        f"Bpor 0 evo_por I=if((V(evo_uvlo)>0.5)&(V(evo_porf)>0.6),{gl}*(1-V(evo_por)),-{gl}*V(evo_por))",
        f"Cpor evo_por 0 {fmt(LATCH_C)}",
        "Rpor evo_por 0 1G",
        "* circuit",
    ]

    gate_of: Dict[str, List[str]] = {}
    for ph in g.phases:
        for s in ph.switches:
            gate_of.setdefault(s, []).append(ph.id)
    rated: List[Tuple[str, str]] = []
    for x in g.components:
        na, nb = x.nodes
        n = ename(x)
        if x.type == "R":
            L.append(f"{n} {na} {nb} {fmt(x.value)}")
        elif x.type == "C":
            L.append(f"{n} {na} {nb} {fmt(x.value)}")
            rated.append((na, nb))
        elif x.type == "L":
            lv = x.value * l_scale
            mid = f"evo_l_{x.id}"
            L.append(f"{n} {na} {mid} {fmt(lv)} Rser=0")
            L.append(f"Resr_{x.id} {mid} {nb} {fmt(esr(a, lv))}")
            L.append(f"Rp_{x.id} {na} {mid} {fmt(t.l_rp_k * math.sqrt(lv / t.coss_f))}")
        elif x.type == "D":
            if x.model == "DACT":
                # Parasitic PN body diode always present; low-drop active channel enabled only when UVLO high
                da = f"evo_da_{x.id}"
                L.append(f"Dbody_{x.id} {na} {nb} DBODY")
                L.append(f"Sact_{x.id} {na} {da} evo_uvlo 0 SWUV")
                L.append(f"{n} {da} {nb} DACT")
                L.append(f"Rbleed_da_{x.id} {da} 0 1G")
            else:
                L.append(f"{n} {na} {nb} {x.model}")
            rated.append((na, nb))
        elif x.type == "S":
            L.append(f"{n} {na} {nb} evo_gs_{x.id} 0 SWA")
            L.append(f"Coss_{x.id} {na} {nb} {fmt(t.coss_f)}")
            L.append(f"Dbody_{x.id} {nb} {na} DBODY")
            rated.append((na, nb))
        else:
            raise ValueError(f"{x.id}: type {x.type} has no arena netlist line")

    secs = {k: v * var.get("timer_scale", 1.0) for k, v in phase_seconds(g, a).items()}
    if g.detectors:
        L.append("* switching program (gated by UVLO / POR)")
    for d in g.detectors:
        on, off = ("1", "0") if d.edge == "rise" else ("0", "1")
        fv, ov = f"V(evo_f_{d.id})", f"V(evo_t_{d.id})"
        if d.hyst > 0:
            hi, lo = fmt(t.det_offset_v + d.hyst / 2), fmt(t.det_offset_v - d.hyst / 2)
            hold = f"if({ov}>0.5,1,0)"
            cmp_ = f"if({vd(d.plus, d.minus)}>{hi},{on},if({vd(d.plus, d.minus)}<{lo},{off},{hold}))"
        else:
            cmp_ = f"if({vd(d.plus, d.minus)}>{fmt(t.det_offset_v)},{on},{off})"
        L.append(f"Bdf_{d.id} 0 evo_f_{d.id} I=if(V(evo_uvlo)<0.5,-{gl}*{fv},{gf}*({cmp_}-{fv}))")
        L.append(f"Cdf_{d.id} evo_f_{d.id} 0 {fmt(LATCH_C)}")
        L.append(f"Rdf_{d.id} evo_f_{d.id} 0 1G")
        L.append(f"Bdet_{d.id} 0 evo_t_{d.id} I=if(V(evo_uvlo)<0.5,-{gl}*{ov},"
                 f"if({fv}>0.6,{gl}*(1-{ov}),if({fv}<0.4,-{gl}*{ov},if({ov}>0.5,{gl}*(1-{ov}),-{gl}*{ov}))))")
        L.append(f"Ct_{d.id} evo_t_{d.id} 0 {fmt(LATCH_C)}")
        L.append(f"Rt_{d.id} evo_t_{d.id} 0 1G")
    for ph in g.phases:
        if ph.trigger.startswith("end:"):
            src = f"V(evo_g_{ph.trigger[4:]})"
            pre, go = f"{src}>0.5", f"{src}<0.5"
        else:
            src = f"V(evo_t_{ph.trigger})"
            pre, go = f"{src}<0.5", f"{src}>0.5"
        s, arm, tm = f"V(evo_g_{ph.id})", f"V(evo_a_{ph.id})", f"V(evo_tm_{ph.id})"
        L.append(f"Btm_{ph.id} evo_tm_{ph.id} 0 V=idt(1,0,{s}<0.5)")
        L.append(f"Ba_{ph.id} 0 evo_a_{ph.id} I=if((V(evo_por)<0.5)|({s}>0.5),-{gl}*{arm},"
                 f"if(({pre})|({arm}>0.5),{gl}*(1-{arm}),-{gl}*{arm}))")
        L.append(f"Ca_{ph.id} evo_a_{ph.id} 0 {fmt(LATCH_C)}")
        L.append(f"Rla_{ph.id} evo_a_{ph.id} 0 1G")
        stop_cond = f"{tm}>={fmt(secs[ph.id])}"
        if ph.until is not None:
            if ph.until.startswith("zcs:"):
                il = f"I(L_{ph.until[4:]})"
                zp, zn = f"V(evo_zp_{ph.id})", f"V(evo_zn_{ph.id})"
                zf = f"V(evo_zf_{ph.id})"
                L.append(f"Bzp_{ph.id} 0 evo_zp_{ph.id} I=if({s}<0.5,-{gl}*{zp},"
                         f"if((({il}>5e-6)&({zn}<0.5))|({zp}>0.5),{gl}*(1-{zp}),-{gl}*{zp}))")
                L.append(f"Czp_{ph.id} evo_zp_{ph.id} 0 {fmt(LATCH_C)}")
                L.append(f"Rzp_{ph.id} evo_zp_{ph.id} 0 1G")
                L.append(f"Bzn_{ph.id} 0 evo_zn_{ph.id} I=if({s}<0.5,-{gl}*{zn},"
                         f"if((({il}<-5e-6)&({zp}<0.5))|({zn}>0.5),{gl}*(1-{zn}),-{gl}*{zn}))")
                L.append(f"Czn_{ph.id} evo_zn_{ph.id} 0 {fmt(LATCH_C)}")
                L.append(f"Rzn_{ph.id} evo_zn_{ph.id} 0 1G")
                raw_zcs = f"if((({zp}>0.5)&({il}<=0))|(({zn}>0.5)&({il}>=0)),1,0)"
                L.append(f"Bzdf_{ph.id} 0 evo_zf_{ph.id} I=if({s}<0.5,-{gl}*{zf},{gf}*({raw_zcs}-{zf}))")
                L.append(f"Czdf_{ph.id} evo_zf_{ph.id} 0 {fmt(LATCH_C)}")
                L.append(f"Rzdf_{ph.id} evo_zf_{ph.id} 0 1G")
                stop_cond = f"({stop_cond})|({zf}>0.6)"
            elif ph.until.startswith("det:"):
                zid = ph.until[4:]
                stop_cond = f"({stop_cond})|(({tm}>{fmt(2 * det_delay)})&(V(evo_t_{zid})>0.5))"
        stop_cond = f"(V(evo_por)<0.5)|({stop_cond})"
        L.append(f"Bs_{ph.id} 0 evo_g_{ph.id} I=if({stop_cond},-{gl}*{s},"
                 f"if(({s}>0.5)|(({go})&({arm}>0.5)),{gl}*(1-{s}),-{gl}*{s}))")
        L.append(f"Cs_{ph.id} evo_g_{ph.id} 0 {fmt(LATCH_C)}")
        L.append(f"Rls_{ph.id} evo_g_{ph.id} 0 1G")
    for x in g.components:
        if x.type == "S":
            ors = "|".join(f"(V(evo_g_{pid})>0.5)" for pid in gate_of.get(x.id, []))
            L.append(f"Bgs_{x.id} evo_gs_{x.id} 0 V=if((V(evo_por)>0.5)&({ors or '0'}),1,0)")

    nodes = sorted({nd for x in g.components for nd in x.nodes} - {"0", "out"})
    bleed = sorted(set(nodes) | {"pzp", "pzn"})
    for nd in bleed:
        L.append(f"Rbleed_{nd} {nd} 0 {fmt(RBLEED)}")

    L += [f".model SWA SW(Ron={fmt(ron)} Roff={fmt(t.roff_ohm)} Vt=0.5 Vh=-0.1)",
          f".model SWUV SW(Ron=1m Roff={fmt(t.roff_ohm)} Vt=0.5 Vh=-0.1)",
          f".model DACT D(Ron={fmt(ron)} Roff={fmt(t.roff_ohm)} Vfwd={fmt(t.det_offset_v)})",
          ".model DIDEAL D(Ron=1m Roff=1G Vfwd=0)",
          ".model DBODY D(Is=1e-14 N=1 Rs=1 BV=30)",
          models_text(var or None),
          f".temp {fmt(27.0 + var.get('dtemp', 0.0))}"]
    maxstep = period / STEPS_PER_PERIOD
    L.append(".options reltol=1e-4" + (f" cshunt={fmt(a.cshunt_f)}" if a.cshunt_f > 0 else ""))

    rated_v = ["V(out)"] + [f"V({nd})" for nd in ["pzp", "pzn"] + [x for x in nodes if x not in ("pzp", "pzn")] +
                            [f"evo_l_{x.id}" for x in g.components if x.type == "L"]]
    rated_v += [vd(na, nb) for na, nb in sorted(set(rated)) if "0" not in (na, nb)]
    grt = fmt(LATCH_C / RATING_TAU)
    peaks, vmaxs = [], []
    for i, q in enumerate(rated_v):
        L.append(f"Brt{i} 0 evo_rt{i} I={grt}*(abs({q})-V(evo_rt{i}))")
        L.append(f"Crt{i} evo_rt{i} 0 {fmt(LATCH_C)}")
        L.append(f"Rrt{i} evo_rt{i} 0 1G")
        peaks.append(f"abs({q})")
        vmaxs.append(f"abs(V(evo_rt{i}))")

    # Failure-free monotone latches & time integrators for t_uvlo and t_target: LTspice 24 exits with returncode=1
    # whenever a `.meas ... WHEN` fails on a non-starter, preventing sim_cache.jsonl caching and hiding vout_max.
    # FIND V(...) AT=tstop always succeeds (returncode=0), caches non-starters, and yields sub-us exact crossing times.
    L += [
        f"Buvev 0 evo_uvev I=if((V(out)>={fmt(cfg.v_uvlo_on)})|(V(evo_uvev)>0.5),"
        f"{gl}*(1-V(evo_uvev)),-{gl}*V(evo_uvev))",
        f"Cuvev evo_uvev 0 {fmt(LATCH_C)}",
        "Ruvev evo_uvev 0 1G",
        "Btuv evo_tuv 0 V=idt(if(V(evo_uvev)>0.5,0,1),0)",
        f"Btgev 0 evo_tgev I=if((V(out)>={fmt(cfg.v_target)})|(V(evo_tgev)>0.5),"
        f"{gl}*(1-V(evo_tgev)),-{gl}*V(evo_tgev))",
        f"Ctgev evo_tgev 0 {fmt(LATCH_C)}",
        "Rtgev evo_tgev 0 1G",
        "Bttg evo_ttg 0 V=idt(if(V(evo_tgev)>0.5,0,1),0)",
    ]

    # Save only the node voltages referenced by Phase-1 .meas (cuts .raw 8.4x from ~288 MB to ~34 MB so 8 parallel
    # cold-start runs stay well inside a pod's 2-3 GiB /scratch budget while keeping .meas bit-identical).
    save_nodes = (
        ["out", "evo_uvlo", "evo_uvev", "evo_tuv", "evo_tgev", "evo_ttg", "pzp", "pzn"]
        + [x for x in nodes if x not in ("pzp", "pzn")]
        + [f"evo_l_{x.id}" for x in g.components if x.type == "L"]
        + [f"evo_rt{i}" for i in range(len(rated_v))]
    )
    L.append(".save " + " ".join(f"V({nd})" for nd in dict.fromkeys(save_nodes)))
    L.append(f".tran 0 {ft(tstop)} 0 {fmt(maxstep)} uic")

    t_tail = max(0.0, tstop - 4.0 * period)
    L += [
        f".meas TRAN uv_ever FIND V(evo_uvev) AT={ft(tstop)}",
        f".meas TRAN t_uvlo FIND V(evo_tuv) AT={ft(tstop)}",
        f".meas TRAN tg_ever FIND V(evo_tgev) AT={ft(tstop)}",
        f".meas TRAN t_target FIND V(evo_ttg) AT={ft(tstop)}",
        f".meas TRAN vout_max MAX V(out) FROM=0 TO={ft(tstop)}",
        f".meas TRAN vout_end AVG V(out) FROM={ft(t_tail)} TO={ft(tstop)}",
        f".meas TRAN uvlo_end FIND V(evo_uvlo) AT={ft(tstop)}",
        f".meas TRAN vmax_cs MAX {_max_tree(vmaxs)} FROM=0 TO={ft(tstop)}",
        f".meas TRAN vpeak_cs MAX {_max_tree(peaks)} FROM=0 TO={ft(tstop)}",
        ".end",
    ]
    return "\n".join(L) + "\n"
