"""Arenas for the beat-the-human search: the piezo, its excitation, the technology (loss models) and
the hardware budget of the human circuits, with every number's source in docs/arenas/<id>.md.

The piezo is a coupled electromechanical model (mass-spring-damper with a force excitation and
coupling factor alpha), so a circuit that pulls more charge also damps the beam, unlike a pure
current source. Its short-circuit resonance is at the excitation frequency, as in the measurements."""
import dataclasses
import math
from dataclasses import replace, dataclass, field
from typing import Dict, Optional, Tuple


@dataclass(frozen=True)
class Tech:
    ron_ohm: float = 2.0            # power switch on-resistance
    roff_ohm: float = 1e9
    qg_c: float = 20e-12            # gate charge per switch transition
    vdrive_v: float = 1.8           # gate-drive voltage (control supply)
    p_det_w: float = 50e-9          # quiescent power of one comparator / zero-crossing detector
    p_timer_w: float = 20e-9        # quiescent power of one phase timer
    det_delay_s: float = 200e-9     # comparator propagation delay
    det_offset_v: float = 2e-3      # comparator input offset
    l_q: float = 20.0               # inductor quality factor at its flip resonance
    esr_base_ohm: float = 2.0       # repository's inductor ESR floor: base + per-henry slope
    esr_per_h: float = 5e3
    coss_f: float = 20e-12          # output capacitance across each power switch (assumed, not in the paper):
                                    # it takes an inductor's residual current at switch-off, as a real switch does
    l_rp_k: float = 10.0            # inductor parallel resistance = k*sqrt(L/coss_f) (core loss, self-resonance):
                                    # damps the MHz ringing with the switch capacitance in a few cycles


@dataclass(frozen=True)
class ClassLimits:
    n_switch: int
    n_cap: int
    c_flying_f: float
    l_total_h: float
    n_ind: int
    n_phase: int
    n_act: int = 1 << 30            # active diodes (each one a switch plus a comparator)
    n_pass_diode: int = 4           # passive diodes (DSCH, DSI, DZ33): no longer free; a bridge's worth by default


@dataclass(frozen=True)
class ColdStartConfig:
    """Phase-1 cold-start verification parameters: harness-owned C_stor starting at 0 V, UVLO hysteresis
    latch gating active diodes/detectors/phases, standby leakage, and upper PMIC handoff clamp."""
    c_stor_f: float = 1.0e-6
    v_uvlo_on: float = 1.2
    v_uvlo_off: float = 1.0
    v_target: float = 1.5
    v_clamp: float = 3.3
    r_leak_ohm: float = 10.0e6
    i_sleep_a: float = 20.0e-9
    tstop_s: float = 0.5
    t_uvlo_max_s: float = 0.4


@dataclass(frozen=True)
class Arena:
    id: str
    cp_f: float
    freq_hz: float
    voc_v: float
    k2: float
    qm: float
    mass_kg: float
    vrect_range: Tuple[float, float]
    v_rating: float
    tech: Tech
    limits: ClassLimits
    human_limits: Dict[str, ClassLimits]
    targets: dict
    fit_ranges: dict
    family_bound_g: float = float("inf")
    sources: str = ""
    cshunt_f: float = 0.0   # LTspice cshunt (a capacitance from every node to ground); 0 = not set
    coldstart: Optional[ColdStartConfig] = None   # Phase-1 cold-start config (None = legacy steady-state arena)


@dataclass(frozen=True)
class PiezoParams:
    m: float
    k: float
    c: float
    alpha: float
    force_amp: float


_TECH_FIELDS = {f.name for f in dataclasses.fields(Tech)}
_ARENA_FIELDS = {f.name for f in dataclasses.fields(Arena)}


def with_tech(a: Arena, **changes) -> Arena:
    """A copy with technology fields (Tech) and/or arena fields (e.g. k2, qm) replaced."""
    tech_ch = {k: v for k, v in changes.items() if k in _TECH_FIELDS}
    arena_ch = {k: v for k, v in changes.items() if k in _ARENA_FIELDS}
    unknown = set(changes) - set(tech_ch) - set(arena_ch)
    if unknown:
        raise KeyError(f"unknown arena/tech fields: {sorted(unknown)}")
    if tech_ch:
        arena_ch["tech"] = dataclasses.replace(a.tech, **tech_ch)
    return dataclasses.replace(a, **arena_ch)


# Fitted values that belong to the hardware class they were computed in, not to the piezo or the device models:
# the family bound is the SSHI bound at the class's largest inductance (120 uH in yue2024_sshi).
CLASS_FITTED = ("family_bound_g",)


def apply_calibration(a: Arena, cal: dict) -> Arena:
    """a with the fitted values of a calibration report (calibration.json). The piezo and the device models carry
    over to another arena on the same piezo (evo_rebar's wider classes); class-bound values (CLASS_FITTED) only
    apply in the arena the calibration names, so another class keeps its own."""
    fitted = dict(cal.get("fitted") or {})
    if cal.get("arena") != a.id:
        for k in CLASS_FITTED:
            fitted.pop(k, None)
    return with_tech(a, **fitted)


def piezo_params(a: Arena) -> PiezoParams:
    """Mechanical analogue with short-circuit resonance at freq_hz, global coupling k2 =
    alpha^2/(k*Cp + alpha^2), mechanical quality factor qm, and a force amplitude that gives the
    arena's open-circuit voltage amplitude voc_v at freq_hz."""
    w = 2 * math.pi * a.freq_hz
    m = a.mass_kg
    k = m * w ** 2
    alpha = math.sqrt(a.k2 * k * a.cp_f / (1.0 - a.k2))
    c = math.sqrt(k * m) / a.qm
    z_oc = complex(c, w * m - (k + alpha ** 2 / a.cp_f) / w)
    force = a.voc_v * w * a.cp_f * abs(z_oc) / alpha
    return PiezoParams(m=m, k=k, c=c, alpha=alpha, force_amp=force)


def p_avail(a: Arena) -> float:
    """The most power any circuit can draw from the mechanical source (matched load): F^2/(8c)."""
    p = piezo_params(a)
    return p.force_amp ** 2 / (8 * p.c)


def p_fbr_star(a: Arena) -> float:
    """Ideal full-bridge rectifier at its optimal output voltage (Voc/2), current-source limit:
    f*Cp*Voc^2. The papers' FBR reference ("near-zero diode drop") is this value."""
    return a.freq_hz * a.cp_f * a.voc_v ** 2


_SSHI_LIMITS = ClassLimits(n_switch=2, n_cap=0, c_flying_f=0.0, l_total_h=120e-6, n_ind=1, n_phase=2, n_act=4,
                           n_pass_diode=4)

ARENAS: Dict[str, Arena] = {
    "yue2024_sshi": Arena(
        id="yue2024_sshi",
        cp_f=40e-9,                      # PEH-S128-H5FR-1107YB, piezo.com listing
        freq_hz=230.0,                   # JSSC 2024 Sec. V: excited at its resonance of 230 Hz
        voc_v=2.0,                       # JSSC 2024 Fig. 17 headline condition
        k2=0.002, qm=30.0,               # defaults, fitted in calibration within fit_ranges; weakly coupled:
                                         # the paper's FBR (f*Cp*Voc^2) and SSHI (7.38x) are current-source results
        mass_kg=2.0e-3 * (384.0 / 230.0) ** 2,   # 2 g bender, 384 Hz unloaded, tuned to 230 Hz by its tip mass
        vrect_range=(0.3, 5.0),
        v_rating=5.0,                    # 180-nm BCD, CMOS max rating 5 V (JSSC 2025 Sec. V)
        tech=Tech(),
        limits=_SSHI_LIMITS,
        human_limits={"sshi": _SSHI_LIMITS},
        targets={
            "p_fbr_w": 36.9e-6,          # JSSC 2024 Sec. V, FBR peak at V_MPP about 1 V
            "p_sshi_w": {27e-6: 124.9e-6, 56e-6: 192e-6, 120e-6: 272.5e-6},
            "flip_eff": 0.82,            # JSSC 2024 Sec. V/VI
            "p_system_w": 307e-9,        # JSSC 2024 Sec. I, system power consumption
            "g_paper": 272.5 / 36.9,     # the paper's 738 %
            "g_bmrr_paper": 9.3,         # JSSC 2025 Fig. 23, different operating point (context only)
        },
        fit_ranges={
            "k2": (0.001, 0.20), "qm": (10.0, 100.0), "ron_ohm": (0.5, 10.0), "qg_c": (5e-12, 100e-12),
            "p_det_w": (10e-9, 200e-9), "p_timer_w": (5e-9, 100e-9), "det_delay_s": (50e-9, 1e-6),
            "l_q": (5.0, 60.0),
        },
        sources="docs/arenas/yue2024_sshi.md",
    ),
}


def arena(name: str) -> Arena:
    try:
        return ARENAS[name]
    except KeyError:
        raise KeyError(f"unknown arena {name!r}; known: {sorted(ARENAS)}") from None

# A wider ("medium") hardware class on the same calibrated piezo and 5 V rating: up to 4 switches, one capacitor
# up to 200 nF, one inductor up to 2 mH, 6 phases, 4 active diodes, 4 passive diodes. Its human bar is not the
# narrow one: it is rebuilt by evo_rebar from every human circuit that fits this class (SSHI at larger inductors,
# the diode-blocked P-SSHI, the published hybrid SSHI and energy-investing circuits), each sized inside the class
# with the AI's CMA-ES budget.
_WIDE_LIMITS = ClassLimits(n_switch=4, n_cap=1, c_flying_f=200e-9, l_total_h=2e-3, n_ind=1, n_phase=6, n_act=4,
                           n_pass_diode=4)
ARENAS["yue2024_wide"] = replace(ARENAS["yue2024_sshi"], id="yue2024_wide", limits=_WIDE_LIMITS,
                                 human_limits={"wide": _WIDE_LIMITS})

# The inductorless class (tier C of the literature's hardware tiers): no inductor, up to 8 flying capacitors of
# 16 Cp in all (Du and Seshia use up to 8 SCs of Cp; the 7-phase FCR uses 18 Cp on chip), the switches and phases
# of an 8-capacitor SSHC (4 transmission gates per capacitor plus the short, 17 phases per half cycle).
# Its bar is rebuilt by evo_rebar from the SSHC with 1, 2, 4 and 8 capacitors and the FBR.
_CAPS_LIMITS = ClassLimits(n_switch=66, n_cap=8, c_flying_f=16 * ARENAS["yue2024_sshi"].cp_f, l_total_h=0.0,
                           n_ind=0, n_phase=34, n_act=4, n_pass_diode=4)
# cshunt: floating capacitor islands (a flying capacitor and its transmission gates' middle nodes, tied to the
# rest only through 1 GOhm) gave LTspice a singular matrix at pzn in every SSHC run; 1 fF per node fixes it and
# stores a negligible energy (diag-sshc5 on Panda: 160 uW with it, 158 uW with 10 MOhm bleeds instead).
ARENAS["yue2024_caps"] = replace(ARENAS["yue2024_sshi"], id="yue2024_caps", limits=_CAPS_LIMITS,
                                 human_limits={"caps": _CAPS_LIMITS}, cshunt_f=1e-15)

# Paper-2 cold-start arenas: harness-owned C_stor (ic=0) + UVLO hysteresis lockout + realistic DBODY-only
# DACT conduction below v_uvlo_on. Legacy arenas above remain 100% untouched (coldstart=None).
_SSHI_CS_LIMITS = ClassLimits(n_switch=2, n_cap=1, c_flying_f=50e-9, l_total_h=120e-6, n_ind=1, n_phase=2, n_act=4,
                              n_pass_diode=4)
ARENAS["yue2024_sshi_cs"] = replace(ARENAS["yue2024_sshi"], id="yue2024_sshi_cs", limits=_SSHI_CS_LIMITS,
                                    human_limits={"sshi_cs": _SSHI_CS_LIMITS}, coldstart=ColdStartConfig())

_WIDE_CS_LIMITS = ClassLimits(n_switch=4, n_cap=4, c_flying_f=400e-9, l_total_h=2e-3, n_ind=1, n_phase=6, n_act=4,
                              n_pass_diode=6)
ARENAS["yue2024_wide_cs"] = replace(ARENAS["yue2024_sshi"], id="yue2024_wide_cs", limits=_WIDE_CS_LIMITS,
                                    human_limits={"wide_cs": _WIDE_CS_LIMITS}, coldstart=ColdStartConfig())

_CAPS_CS_LIMITS = ClassLimits(n_switch=66, n_cap=11, c_flying_f=800e-9, l_total_h=0.0, n_ind=0, n_phase=34, n_act=4,
                              n_pass_diode=4)
ARENAS["yue2024_caps_cs"] = replace(ARENAS["yue2024_caps"], id="yue2024_caps_cs", limits=_CAPS_CS_LIMITS,
                                    human_limits={"caps_cs": _CAPS_CS_LIMITS}, coldstart=ColdStartConfig())

# Sub-threshold low-Voc cold-start arena (Voc = 1.0 V): 4x DSCH FBR stalls near ~0.71 V < 1.2 V UVLO,
# requiring voltage-multiplying passive startup (Greinacher doubler or CW2 charge pump).
ARENAS["yue2024_lowv_cs"] = replace(
    ARENAS["yue2024_wide_cs"], id="yue2024_lowv_cs", voc_v=1.0,
    human_limits={"lowv_cs": _WIDE_CS_LIMITS},
    coldstart=ColdStartConfig(v_uvlo_on=1.2, v_uvlo_off=1.0, v_target=1.4),
)

# Strongly coupled electromechanical cold-start arena (k2 = 0.05, qm = 30 -> k2*qm = 1.50).
ARENAS["yue2024_strong_k2_cs"] = replace(
    ARENAS["yue2024_wide_cs"], id="yue2024_strong_k2_cs", k2=0.05, qm=30.0,
    human_limits={"strong_k2_cs": _WIDE_CS_LIMITS},
    coldstart=ColdStartConfig(),
)

# Future On-Chip (Physics-Bounded Silicon) cold-start arenas: strict off-chip volume & 5 V BCD breakdown bounds,
# while lifting artificial human-counting ceilings on silicon MOSFETs, active diodes, and switching phases so real
# SPICE parasitic losses (Qg*Vdrive, Coss, Ron, P_det, P_timer) determine the true physical optimum and all 5-14
# switch modern IEEE single-inductor champions (BMRR JSSC 2025, SSHCI, S3BI, IECE TPEL 2026, SAECE, 5-step BF/SSHI)
# enter evo_rebar.
_OPEN_IC_CS_LIMITS = ClassLimits(
    n_switch=64, n_cap=8, c_flying_f=400e-9, l_total_h=2e-3, n_ind=1,
    n_phase=96, n_act=16, n_pass_diode=12,
)
ARENAS["yue2024_open_ic_cs"] = replace(
    ARENAS["yue2024_sshi"], id="yue2024_open_ic_cs", limits=_OPEN_IC_CS_LIMITS,
    human_limits={"open_ic_cs": _OPEN_IC_CS_LIMITS}, coldstart=ColdStartConfig(),
    cshunt_f=1e-15,
)

_CAPS_OPEN_CS_LIMITS = ClassLimits(
    n_switch=160, n_cap=16, c_flying_f=800e-9, l_total_h=0.0, n_ind=0,
    n_phase=128, n_act=16, n_pass_diode=12,
)
ARENAS["yue2024_caps_open_cs"] = replace(
    ARENAS["yue2024_caps"], id="yue2024_caps_open_cs", limits=_CAPS_OPEN_CS_LIMITS,
    human_limits={"caps_open_cs": _CAPS_OPEN_CS_LIMITS}, coldstart=ColdStartConfig(),
)
