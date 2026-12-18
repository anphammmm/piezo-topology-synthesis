"""Fast piecewise-linear switched Modified Nodal Analysis (MNA) transient solver.

Evaluates, screens, warm-starts V_rect, and diagnoses arbitrary switching genomes in
milliseconds in pure Python + NumPy without Wine/LTspice.

Physics modelled identically to evo_netlist.py:
- Coupled electromechanical SDOF piezo transducer (x, v) initialized at oc_initial_state(a),
  integrated via energy-conserving implicit Trapezoidal rule and Schur-coupled monolithically
  into electrical nodes (pzp, pzn) alongside Cp and Rpz = 20 MOhm.
- Output sink: node 'out' through Rsense = 1.0 Ohm to ramping-then-held V_rect(t).
- Arbitrary circuit graph (R, C, L, D, S) integrated with L-stable variable-step BDF2
  (restarting with BDF1 on switching discontinuities) and cached matrix inverses:
  * 1 GOhm bleed resistors on internal nodes + pzp, pzn (and arena cshunt_f if set)
  * Inductors with series esr(a, L) and parallel core-loss Rp = l_rp_k * sqrt(L / coss_f)
  * PWL diodes (DACT, DSCH, DSI, DZ33 with 3.3 V reverse Zener breakdown)
  * NMOS switches with Ron / Roff and anti-parallel body diode DBODY (source nb -> drain na)
- Hardware switching controller: comparators with offset, hysteresis, rise/fall polarity,
  and single-pole inertial delay filter; non-retriggerable one-shot phases from expand_phases(g)
  supporting 'abs' and 'lc' durations plus early turn-off until='zcs:<Lid>' and until='det:<Zid>'.
- Adaptive two-rate time stepping: coarse steps (~160/period) during slow piezo charging and
  fine sub-steps (~0.2-0.35 us) during active phases and inductive diode freewheeling.
"""
from __future__ import annotations

import math
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np

from .evo_arena import Arena, ColdStartConfig, p_fbr_star, piezo_params
from .evo_eval import active_vrect_min, p_ctrl as calc_p_ctrl
from .evo_genome import Genome, expand_phases, structure_problems
from .evo_netlist import RATING_TAU, RBLEED, RPZ, RSENSE, esr, oc_initial_state, phase_seconds, ramp_cycles


def fast_default_cycles(a: Arena, avg_cycles: int = 4) -> int:
    """Auto-scale transient settling cycles with mechanical quality factor a.qm and coupling a.k2.

    The beam starts at oc_initial_state(a), so the initial mechanical amplitude mismatch is O(k2 * qm)
    and decays with time constant tau_m = qm / pi periods:
    - Weak coupling (k2*qm << 0.1, e.g. calibrated yue2024 k2=0.001, qm=15): fast (~13c).
    - Default yue2024 (k2=0.002, qm=30): ~35c (< 110 ms/point).
    - Moderate/strong coupling (k2*qm >= 0.5, high qm=50..100): up to 150 + avg_cycles."""
    avg = max(1, int(avg_cycles))
    damping_est = min(1.0, 4.0 * a.k2 * a.qm)
    n_tau = min(5.0, max(0.8, math.log(max(0.01, damping_est) / 0.01)))
    settle = min(150, max(8, math.ceil(n_tau * a.qm / math.pi)))
    return settle + avg


@dataclass
class FastPointResult:
    ok: bool
    feasible: bool
    vrect: float
    g_net: float
    p_out: float
    p_ctrl: float
    port_vs_fbr: float
    vmax_abs: float
    vring_est: float
    nflip_per_period: float
    body_diode_loss_frac: float
    elapsed_ms: float
    warnings: List[str] = field(default_factory=list)
    error: str = ""


@dataclass
class FastEvalResult:
    ok: bool
    feasible: bool
    g_net: float
    p_out: float
    p_ctrl: float
    vrect: float
    port_vs_fbr: float
    vmax_abs: float
    vring_est: float
    nflip_per_period: float
    tried: List[Tuple[float, float]]
    elapsed_ms: float
    warnings: List[str]
    diagnosis: str
    error: str = ""


@dataclass
class _DiodeSpec:
    ia: int
    ib: int
    vf: float
    gon: float
    goff: float
    has_zener: bool
    vz: float
    gz: float
    is_body: bool
    sw_bit: int


@dataclass
class _IndSpec:
    id: str
    ia: int
    imid: int
    ib: int
    l_val: float
    g_esr: float
    g_rp: float
    z_coss: float


@dataclass
class _DetState:
    id: str
    ip: int
    im: int
    rise: bool
    hyst: float
    hi: float
    lo: float
    f_val: float = 0.0
    out: bool = False


@dataclass
class _PhaseState:
    id: str
    trig_is_end: bool
    trig_idx: int
    sw_mask: int
    n_unique_sw: int
    dur_s: float
    until_kind: int      # 0=None, 1=zcs, 2=det
    until_idx: int
    active: bool = False
    armed: bool = False
    timer: float = 0.0
    zp: bool = False
    zn: bool = False
    zf_val: float = 0.0
    win_on_time: float = 0.0
    total_on_time: float = 0.0
    pulse_start_t: float = 0.0
    last_pulse_dur: float = 0.0
    win_pulses: float = 0.0
    n_pulses: int = 0
    n_starts: int = 0
    start_cyc: int = -1
    cyc_starts: int = 0


def _diode_params(model: str, a: Arena) -> Tuple[float, float, float, bool, float, float]:
    ron_act = max(a.tech.ron_ohm, 1e-3)
    roff = max(a.tech.roff_ohm, 1e6)
    goff = 1.0 / roff
    if model == "DACT":
        return 0.005, 1.0 / ron_act, goff, False, 0.0, 0.0
    if model == "DSCH":
        return 0.22, 1.0 / 2.0, goff, False, 0.0, 0.0
    if model == "DSI":
        return 0.62, 1.0 / 2.0, goff, False, 0.0, 0.0
    if model == "DZ33":
        return 0.65, 1.0 / 2.0, goff, True, 3.3, 1.0 / 2.0
    raise ValueError(f"unsupported diode model: {model!r}")


def _vertex_vrect(pts: List[Tuple[float, float]]) -> Optional[float]:
    if len(pts) != 3:
        return None
    (x1, f1), (x2, f2), (x3, f3) = sorted(pts)
    den = (x1 - x2) * (x1 - x3) * (x2 - x3)
    if abs(den) < 1e-18:
        return None
    qa = (x3 * (f2 - f1) + x2 * (f1 - f3) + x1 * (f3 - f2)) / den
    qb = (x3 * x3 * (f1 - f2) + x2 * x2 * (f3 - f1) + x1 * x1 * (f2 - f3)) / den
    if qa >= -1e-15:
        return None
    return -qb / (2.0 * qa)


def fast_point(
    g: Genome,
    a: Arena,
    vrect: float,
    n_cycles: Optional[int] = None,
    avg_cycles: int = 4,
    _inv_cache: Optional[Dict[tuple, np.ndarray]] = None,
    _dio_rhs_cache: Optional[Dict[Tuple[int, ...], np.ndarray]] = None,
) -> FastPointResult:
    """Run a fast switched MNA transient simulation at one rectified output voltage."""
    t_wall0 = time.perf_counter()
    vrect = float(vrect)

    probs = structure_problems(g)
    if probs:
        elapsed = (time.perf_counter() - t_wall0) * 1000.0
        return FastPointResult(
            ok=False, feasible=False, vrect=vrect, g_net=0.0, p_out=0.0, p_ctrl=0.0,
            port_vs_fbr=0.0, vmax_abs=0.0, vring_est=0.0, nflip_per_period=0.0,
            body_diode_loss_frac=0.0, elapsed_ms=elapsed, warnings=[],
            error="; ".join(probs[:3]),
        )

    if n_cycles is None:
        n_cycles = fast_default_cycles(a, avg_cycles)
    if n_cycles <= avg_cycles or avg_cycles < 1:
        n_cycles = max(avg_cycles + 2, 6)

    g_exp = expand_phases(g)
    tech = a.tech
    pz = piezo_params(a)
    pz_m, pz_c, pz_k, pz_alpha, pz_famp = pz.m, pz.c, pz.k, pz.alpha, pz.force_amp
    freq = a.freq_hz
    omega = 2.0 * math.pi * freq
    period = 1.0 / freq
    tstop = n_cycles * period
    t0 = (n_cycles - avg_cycles) * period
    t1 = tstop
    win_dur = t1 - t0
    has_ind = any(c.type == "L" for c in g_exp.components)
    n_user_caps = sum(c.type == "C" for c in g_exp.components)
    if (not has_ind) and n_user_caps >= 2:
        rc = max(ramp_cycles(n_cycles, avg_cycles), min(8, (n_cycles - avg_cycles) // 2))
    else:
        rc = ramp_cycles(n_cycles, avg_cycles)
    tramp = rc * period
    t_rt_start = max(0.0, t0 - 30.0 * RATING_TAU)

    # ---- Identify isolated back-to-back co-gated switch midpoints (transmission gates)
    # Restricted strictly to large inductorless switched-capacitor arrays (>=16 switches, 0 inductors)
    # so smaller circuits and all inductive topologies keep explicit MNA midpoints + Coss charge trapping.
    n_sw_orig = sum(c.type == "S" for c in g_exp.components)
    n_ind_orig = sum(c.type == "L" for c in g_exp.components)
    allow_tg_elim = (n_sw_orig >= 16) and (n_ind_orig == 0)
    add_explicit_coss = (n_sw_orig < 16) or (n_ind_orig > 0)

    tg_midpoints: set = set()
    tg_partner_skip: set = set()
    tg_merged_other: Dict[str, Tuple[str, str, str, str, bool]] = {}  # c1.id -> (c2.id, ob, oa, mid_nd, is_common_src)
    if allow_tg_elim:
        det_sensed = {d.plus for d in g_exp.detectors} | {d.minus for d in g_exp.detectors}
        node_incident: Dict[str, List] = {}
        for comp in g_exp.components:
            for nd in comp.nodes:
                node_incident.setdefault(nd, []).append(comp)
        phases_of_sw: Dict[str, List[str]] = {}
        for ph in g_exp.phases:
            for sid in set(ph.switches):
                phases_of_sw.setdefault(sid, []).append(ph.id)

        for nd, inc in node_incident.items():
            if nd in ("0", "pzp", "pzn", "out") or nd in det_sensed or len(inc) != 2:
                continue
            c1, c2 = inc[0], inc[1]
            if c1.type != "S" or c2.type != "S" or c1.id == c2.id:
                continue
            if phases_of_sw.get(c1.id) != phases_of_sw.get(c2.id) or not phases_of_sw.get(c1.id):
                continue
            if c1.nodes[1] == nd and c2.nodes[1] == nd:
                oa, ob, is_csrc = c1.nodes[0], c2.nodes[0], True
            elif c1.nodes[0] == nd and c2.nodes[0] == nd:
                oa, ob, is_csrc = c1.nodes[1], c2.nodes[1], False
            else:
                continue
            if oa == ob:
                continue
            tg_midpoints.add(nd)
            tg_merged_other[c1.id] = (c2.id, ob, oa, nd, is_csrc)
            tg_partner_skip.add(c2.id)

    # ---- Build node table (ground '0' sits at index n_nodes with fixed voltage 0.0)
    node_names: List[str] = ["pzp", "pzn", "out"]
    seen_nodes = {"0", "pzp", "pzn", "out"} | tg_midpoints
    for comp in g_exp.components:
        for nd in comp.nodes:
            if nd not in seen_nodes:
                seen_nodes.add(nd)
                node_names.append(nd)
    user_node_count = len(node_names)
    for comp in g_exp.components:
        if comp.type == "L":
            node_names.append(f"evo_l_{comp.id}")

    n_nodes = len(node_names)
    gnd = n_nodes
    node_idx: Dict[str, int] = {name: idx for idx, name in enumerate(node_names)}
    node_idx["0"] = gnd

    idx_pzp = node_idx["pzp"]
    idx_pzn = node_idx["pzn"]
    idx_out = node_idx["out"]

    # ---- Static linear conductance matrix G_base (size (n_nodes+1) x (n_nodes+1))
    G_base = np.zeros((n_nodes + 1, n_nodes + 1), dtype=np.float64)

    def stamp_g(M: np.ndarray, ia: int, ib: int, g_val: float) -> None:
        M[ia, ia] += g_val
        M[ib, ib] += g_val
        M[ia, ib] -= g_val
        M[ib, ia] -= g_val

    stamp_g(G_base, idx_pzp, idx_pzn, 1.0 / RPZ)
    g_sense = 1.0 / RSENSE
    stamp_g(G_base, idx_out, gnd, g_sense)

    g_bleed = 1.0 / RBLEED
    for idx in range(n_nodes):
        if idx != idx_out:
            stamp_g(G_base, idx, gnd, g_bleed)

    cap_tuples: List[Tuple[int, int, float]] = [(idx_pzp, idx_pzn, a.cp_f)]
    cshunt_val = float(a.cshunt_f) if a.cshunt_f > 0.0 else 0.0

    inductors: List[_IndSpec] = []
    diodes: List[_DiodeSpec] = []
    body_diodes: List[Tuple[int, int, int, float, float, int]] = []  # (d_idx, ia, ib, vf, gon, sw_bit)
    switches: List[Tuple[int, int, int, float]] = []  # (ia, ib, bit, dg_on)
    tg_virtual_specs: List[Tuple[int, int, int, int, bool]] = []  # (v_idx, ia, ib, bit, is_csrc)
    sw_bit_by_id: Dict[str, int] = {}
    rated_pairs: List[Tuple[int, int]] = [(idx, gnd) for idx in range(n_nodes)]
    next_virt_idx = n_nodes + 1

    g_sw_on = 1.0 / max(tech.ron_ohm, 1e-3)
    g_sw_off = 1.0 / max(tech.roff_ohm, 1e6)
    dg_sw_on = g_sw_on - g_sw_off
    g_body_on = 1.0 / 2.0
    coss_sw = max(float(tech.coss_f), 1e-12)

    for comp in g_exp.components:
        if comp.type == "S":
            if comp.id in tg_partner_skip:
                continue
            if comp.id in tg_merged_other:
                c2_id, ob_name, oa_name, _mid_name, is_csrc = tg_merged_other[comp.id]
                ia = node_idx[oa_name]
                ib = node_idx[ob_name]
                bit = 1 << len(switches)
                sw_bit_by_id[comp.id] = bit
                sw_bit_by_id[c2_id] = bit
                switches.append((ia, ib, bit, 0.5 * dg_sw_on))
                stamp_g(G_base, ia, ib, 0.5 * g_sw_off)
                v_idx = next_virt_idx
                next_virt_idx += 1
                tg_virtual_specs.append((v_idx, ia, ib, bit, is_csrc))
                rated_pairs.append((v_idx, gnd))
                if ia != gnd:
                    rated_pairs.append((ia, v_idx))
                if ib != gnd:
                    rated_pairs.append((ib, v_idx))
                continue
        ia = node_idx[comp.nodes[0]]
        ib = node_idx[comp.nodes[1]]
        if comp.type == "R":
            stamp_g(G_base, ia, ib, 1.0 / max(float(comp.value), 1e-6))
        elif comp.type == "C":
            cap_tuples.append((ia, ib, float(comp.value)))
            if ia != gnd and ib != gnd:
                rated_pairs.append((ia, ib))
        elif comp.type == "L":
            lv = float(comp.value)
            imid = node_idx[f"evo_l_{comp.id}"]
            r_esr = esr(a, lv)
            r_p = tech.l_rp_k * math.sqrt(lv / tech.coss_f)
            g_esr = 1.0 / r_esr
            g_rp = 1.0 / r_p
            stamp_g(G_base, imid, ib, g_esr)
            stamp_g(G_base, ia, imid, g_rp)
            inductors.append(_IndSpec(
                id=comp.id, ia=ia, imid=imid, ib=ib,
                l_val=lv, g_esr=g_esr, g_rp=g_rp,
                z_coss=math.sqrt(lv / tech.coss_f),
            ))
        elif comp.type == "D":
            vf, gon, goff, has_z, vz, gz = _diode_params(comp.model, a)
            stamp_g(G_base, ia, ib, goff)
            diodes.append(_DiodeSpec(
                ia=ia, ib=ib, vf=vf, gon=gon, goff=goff,
                has_zener=has_z, vz=vz, gz=gz, is_body=False, sw_bit=0,
            ))
            if ia != gnd and ib != gnd:
                rated_pairs.append((ia, ib))
        elif comp.type == "S":
            bit = 1 << len(switches)
            sw_bit_by_id[comp.id] = bit
            switches.append((ia, ib, bit, dg_sw_on))
            stamp_g(G_base, ia, ib, g_sw_off)
            if add_explicit_coss:
                cap_tuples.append((ia, ib, coss_sw))
            d_idx = len(diodes)
            diodes.append(_DiodeSpec(
                ia=ib, ib=ia, vf=0.65, gon=g_body_on, goff=0.0,
                has_zener=True, vz=30.0, gz=g_body_on, is_body=True, sw_bit=bit,
            ))
            body_diodes.append((d_idx, ib, ia, 0.65, g_body_on, bit))
            if ia != gnd and ib != gnd:
                rated_pairs.append((ia, ib))

    uniq_rated = tuple(sorted({(ia, ib) if ib == gnd or ia < ib else (ib, ia) for ia, ib in rated_pairs}))
    n_rated = len(uniq_rated)
    n_total_v = next_virt_idx
    tg_specs_t = tuple(tg_virtual_specs)
    n_tg = len(tg_specs_t)
    v_tg_mid = [0.0] * n_tg
    v_tg_mid_prev = [0.0] * n_tg
    g_tg_tot = max(2.0 * g_sw_off + g_bleed, 1e-18)
    tau_tg_mid = (2.0 * coss_sw + cshunt_val) / g_tg_tot
    k_tg_eq = g_sw_off / g_tg_tot
    u_rt = [0.0] * n_rated
    use_vec_rt = n_rated >= 24
    v_rt_buf = [0.0] * n_total_v
    if use_vec_rt:
        rt_ia_np = np.array([p[0] for p in uniq_rated], dtype=np.intp)
        rt_ib_np = np.array([p[1] for p in uniq_rated], dtype=np.intp)
        u_rt_np = np.zeros(n_rated, dtype=np.float64)
        v_ext_np = np.zeros(n_total_v, dtype=np.float64)
    rt_initialized = False

    def fill_rt_voltages(v_src: List[float], mid_src: List[float]) -> None:
        v_rt_buf[:n_nodes + 1] = v_src
        for k_tg, (v_idx, _tia, _tib, _tbit, _is_csrc) in enumerate(tg_specs_t):
            v_rt_buf[v_idx] = mid_src[k_tg]

    caps_t = tuple(cap_tuples)
    inds_t = tuple(inductors)
    diodes_t = tuple(diodes)
    switches_t = tuple(switches)
    body_diodes_t = tuple(body_diodes)
    n_inds = len(inds_t)
    n_diodes = len(diodes_t)
    has_any_zener = any(d.has_zener for d in diodes_t)
    dio_fast_no_z = tuple((kd, d.ia, d.ib, d.vf + 1e-9, d.vf - 1e-13) for kd, d in enumerate(diodes_t))
    dio_fast_z = tuple(
        (kd, d.ia, d.ib, d.vf, d.vf + 1e-9, d.vf - 1e-13, d.has_zener, -d.vz, -d.vz - 1e-9, -d.vz + 1e-13)
        for kd, d in enumerate(diodes_t)
    )
    dio_stamp_t = tuple((d.ia, d.ib, d.gon - d.goff, d.gz - d.goff) for d in diodes_t)
    dio_rhs_info_t = tuple(
        (d.ia, d.ib, d.gon * d.vf, d.gz * d.vz) for d in diodes_t
    )
    max_orig_repeat = max((max(1, getattr(ph, "repeat", 1)) for ph in g.phases), default=1)
    chatter_limit_per_cycle = 240.0 * max_orig_repeat
    ind_idx_by_id = {ind.id: idx for idx, ind in enumerate(inds_t)}

    # ---- Switching controller setup
    det_states: List[_DetState] = []
    det_idx_by_id: Dict[str, int] = {}
    det_offset = tech.det_offset_v
    for d in g_exp.detectors:
        det_idx_by_id[d.id] = len(det_states)
        det_states.append(_DetState(
            id=d.id,
            ip=node_idx[d.plus],
            im=node_idx[d.minus],
            rise=(d.edge == "rise"),
            hyst=d.hyst,
            hi=det_offset + 0.5 * d.hyst,
            lo=det_offset - 0.5 * d.hyst,
        ))
    dets_t = tuple(det_states)
    det_delay = max(tech.det_delay_s, 1e-9)
    tau_det = det_delay / math.log(1.0 / 0.4)

    secs = phase_seconds(g_exp, a)
    ph_idx_by_id = {ph.id: idx for idx, ph in enumerate(g_exp.phases)}
    phase_states: List[_PhaseState] = []
    for ph in g_exp.phases:
        if ph.trigger.startswith("end:"):
            t_is_end = True
            t_idx = ph_idx_by_id[ph.trigger[4:]]
            init_armed = False
        else:
            t_is_end = False
            t_idx = det_idx_by_id[ph.trigger]
            init_armed = True
        mask = 0
        uniq_sw = set()
        for sid in ph.switches:
            mask |= sw_bit_by_id[sid]
            uniq_sw.add(sid)
        u_kind = 0
        u_idx = -1
        if ph.until:
            if ph.until.startswith("zcs:"):
                u_kind = 1
                u_idx = ind_idx_by_id[ph.until[4:]]
            elif ph.until.startswith("det:"):
                u_kind = 2
                u_idx = det_idx_by_id[ph.until[4:]]
        phase_states.append(_PhaseState(
            id=ph.id,
            trig_is_end=t_is_end,
            trig_idx=t_idx,
            sw_mask=mask,
            n_unique_sw=len(uniq_sw),
            dur_s=max(secs[ph.id], 1e-8),
            until_kind=u_kind,
            until_idx=u_idx,
            armed=init_armed,
        ))
    phases_t = tuple(phase_states)
    n_phases = len(phases_t)

    # ---- Initial state (open-circuit steady state matching evo_netlist.py .tran uic)
    x_m, v_m = oc_initial_state(a)
    v_cp0 = pz_alpha * x_m / a.cp_f

    v_curr: List[float] = [0.0] * (n_nodes + 1)
    v_prev: List[float] = [0.0] * (n_nodes + 1)
    v_curr[idx_pzp] = v_cp0
    v_prev[idx_pzp] = v_cp0

    i_ind_curr = [0.0] * n_inds
    i_ind_prev = [0.0] * n_inds
    d_modes_tup: Tuple[int, ...] = (0,) * n_diodes

    inv_cache: Dict[tuple, np.ndarray] = {} if _inv_cache is None else _inv_cache
    dio_rhs_cache: Dict[Tuple[int, ...], np.ndarray] = {} if _dio_rhs_cache is None else _dio_rhs_cache
    m_sw_cache: Dict[tuple, np.ndarray] = inv_cache.setdefault("_m_sw", {})  # type: ignore[assignment]

    def get_dio_rhs(modes_tup: Tuple[int, ...]) -> np.ndarray:
        vec = dio_rhs_cache.get(modes_tup)
        if vec is not None:
            return vec
        arr = np.zeros(n_nodes, dtype=np.float64)
        for kd, md in enumerate(modes_tup):
            if md == 1:
                dia, dib, ioff_f, _ = dio_rhs_info_t[kd]
                if dia != gnd:
                    arr[dia] += ioff_f
                if dib != gnd:
                    arr[dib] -= ioff_f
            elif md == -1:
                dia, dib, _, ioff_z = dio_rhs_info_t[kd]
                if dia != gnd:
                    arr[dia] -= ioff_z
                if dib != gnd:
                    arr[dib] += ioff_z
        if len(dio_rhs_cache) >= 1024:
            del dio_rhs_cache[next(iter(dio_rhs_cache))]
        dio_rhs_cache[modes_tup] = arr
        return arr

    def get_m_sw(dt_key: int, a0_key: int, dt: float, alpha0: float, sw_mask: int) -> np.ndarray:
        sw_key = (dt_key, a0_key, sw_mask)
        cached_m = m_sw_cache.get(sw_key)
        if cached_m is not None:
            return cached_m

        M_sw = G_base.copy()
        h2 = 0.5 * dt
        dm = pz_m + h2 * pz_c + (h2 * h2) * pz_k
        g_mech = (h2 * pz_alpha * pz_alpha) / dm
        M_sw[idx_pzp, idx_pzp] += g_mech
        M_sw[idx_pzn, idx_pzn] += g_mech
        M_sw[idx_pzp, idx_pzn] -= g_mech
        M_sw[idx_pzn, idx_pzp] -= g_mech

        gc_scale = alpha0 / dt
        for c_ia, c_ib, c_v in caps_t:
            gc = gc_scale * c_v
            M_sw[c_ia, c_ia] += gc
            M_sw[c_ib, c_ib] += gc
            M_sw[c_ia, c_ib] -= gc
            M_sw[c_ib, c_ia] -= gc
        if cshunt_val > 0.0:
            g_sh = gc_scale * cshunt_val
            for idx_sh in range(user_node_count):
                M_sw[idx_sh, idx_sh] += g_sh

        gl_num = dt / alpha0
        for ind in inds_t:
            gl = gl_num / ind.l_val
            M_sw[ind.ia, ind.ia] += gl
            M_sw[ind.imid, ind.imid] += gl
            M_sw[ind.ia, ind.imid] -= gl
            M_sw[ind.imid, ind.ia] -= gl

        if sw_mask:
            for sia, sib, sbit, sdg in switches_t:
                if sw_mask & sbit:
                    M_sw[sia, sia] += sdg
                    M_sw[sib, sib] += sdg
                    M_sw[sia, sib] -= sdg
                    M_sw[sib, sia] -= sdg

        if len(m_sw_cache) >= 2048:
            del m_sw_cache[next(iter(m_sw_cache))]
        m_sw_cache[sw_key] = M_sw
        return M_sw

    def solve_linear(
        dt: float, alpha0: float, sw_mask: int, modes_tup: Tuple[int, ...], rhs_vec: np.ndarray
    ) -> np.ndarray:
        dt_key = round(dt * 1e15)
        a0_key = round(alpha0 * 1e12)
        key = (dt_key, a0_key, sw_mask, modes_tup)
        cached = inv_cache.get(key)
        if cached is not None:
            return cached @ rhs_vec

        M = get_m_sw(dt_key, a0_key, dt, alpha0, sw_mask).copy()
        for kd, md in enumerate(modes_tup):
            if md:
                dia, dib, dgon, dgz = dio_stamp_t[kd]
                dg = dgon if md == 1 else dgz
                M[dia, dia] += dg
                M[dib, dib] += dg
                M[dia, dib] -= dg
                M[dib, dia] -= dg

        A = M[:n_nodes, :n_nodes]
        try:
            A_inv = np.linalg.inv(A)
        except np.linalg.LinAlgError:
            A_inv = np.linalg.pinv(A + np.eye(n_nodes) * 1e-12)
        if len(inv_cache) >= 2048:
            for k_ev in inv_cache:
                if k_ev != "_m_sw":
                    del inv_cache[k_ev]
                    break
        inv_cache[key] = A_inv
        return A_inv @ rhs_vec

    rhs_fixed_np = np.zeros(n_nodes, dtype=np.float64)
    rhs_list_Scratch = [0.0] * (n_nodes + 1)
    sin_fn = math.sin
    exp_fn = math.exp

    def solve_step(
        t_now: float,
        dt: float,
        dt_prev: float,
        use_bdf2: bool,
        sw_mask: int,
        modes_tup: Tuple[int, ...],
    ) -> Tuple[List[float], float, float, List[float], Tuple[int, ...]]:
        t_next = t_now + dt
        if use_bdf2 and dt_prev > 0.0:
            r = dt / dt_prev
            if r <= 1.8:
                alpha2 = (r * r) / (1.0 + r)
                alpha1 = -(1.0 + r)
                alpha0 = (1.0 + 2.0 * r) / (1.0 + r)
            else:
                alpha0, alpha1, alpha2 = 1.0, -1.0, 0.0
        else:
            alpha0, alpha1, alpha2 = 1.0, -1.0, 0.0

        h2 = 0.5 * dt
        dm = pz_m + h2 * pz_c + (h2 * h2) * pz_k
        f_now = pz_famp * sin_fn(omega * t_now)
        f_next = pz_famp * sin_fn(omega * t_next)
        vpz_now = v_curr[idx_pzp] - v_curr[idx_pzn]
        x_tilde = x_m + h2 * v_m
        rm = (
            pz_m * v_m
            + h2 * (f_now - pz_c * v_m - pz_k * x_m - pz_alpha * vpz_now)
            + h2 * (f_next - pz_k * x_tilde)
        )
        v_free = rm / dm
        i_mech_eq = pz_alpha * v_free

        rf = rhs_list_Scratch
        for idx_z in range(n_nodes + 1):
            rf[idx_z] = 0.0

        v_vr = vrect if t_next >= tramp else (vrect * (t_next / tramp) if tramp > 0.0 else vrect)
        rf[idx_out] += g_sense * v_vr
        rf[idx_pzp] += i_mech_eq
        rf[idx_pzn] -= i_mech_eq

        inv_dt = 1.0 / dt
        if alpha2 == 0.0:
            for c_ia, c_ib, c_v in caps_t:
                ic_const = c_v * inv_dt * alpha1 * (v_curr[c_ia] - v_curr[c_ib])
                rf[c_ia] -= ic_const
                rf[c_ib] += ic_const
            if cshunt_val > 0.0:
                sh_k = cshunt_val * inv_dt * alpha1
                for idx_sh in range(user_node_count):
                    rf[idx_sh] -= sh_k * v_curr[idx_sh]
        else:
            for c_ia, c_ib, c_v in caps_t:
                vc_n = v_curr[c_ia] - v_curr[c_ib]
                vc_nm1 = v_prev[c_ia] - v_prev[c_ib]
                ic_const = c_v * inv_dt * (alpha1 * vc_n + alpha2 * vc_nm1)
                rf[c_ia] -= ic_const
                rf[c_ib] += ic_const
            if cshunt_val > 0.0:
                sh_k = cshunt_val * inv_dt
                for idx_sh in range(user_node_count):
                    rf[idx_sh] -= sh_k * (alpha1 * v_curr[idx_sh] + alpha2 * v_prev[idx_sh])

        inv_a0 = 1.0 / alpha0
        for kl in range(n_inds):
            ind = inds_t[kl]
            il_const = -(alpha1 * i_ind_curr[kl] + alpha2 * i_ind_prev[kl]) * inv_a0
            rf[ind.ia] -= il_const
            rf[ind.imid] += il_const

        rhs_fixed_np[:] = rf[:n_nodes]

        # Fast path: iteration 0 check without allocating sets/lists when diode states hold
        v_np = solve_linear(dt, alpha0, sw_mask, modes_tup, rhs_fixed_np + get_dio_rhs(modes_tup))
        v_list = v_np.tolist()
        v_list.append(0.0)

        changed = False
        if not has_any_zener:
            for kd, dia, dib, vf_hi, vf_lo in dio_fast_no_z:
                vd = v_list[dia] - v_list[dib]
                if modes_tup[kd] == 0:
                    if vd > vf_hi:
                        changed = True
                        break
                else:
                    if vd < vf_lo:
                        changed = True
                        break
        else:
            for kd, dia, dib, _vf_raw, vf_hi, vf_lo, has_z, _nvz_raw, vz_lo, vz_hi in dio_fast_z:
                vd = v_list[dia] - v_list[dib]
                md = modes_tup[kd]
                if md == 0:
                    if vd > vf_hi or (has_z and vd < vz_lo):
                        changed = True
                        break
                elif md == 1:
                    if vd < vf_lo or (has_z and vd < vz_lo):
                        changed = True
                        break
                else:
                    if vd > vz_hi or vd > vf_hi:
                        changed = True
                        break

        if changed:
            cur_modes = list(modes_tup)
            visited = {modes_tup}
            for it in range(1, 8):
                next_modes = list(cur_modes)
                worst_idx = -1
                worst_viol = 0.0
                worst_target = 0
                any_ch = False
                if not has_any_zener:
                    for kd, dia, dib, vf_hi, vf_lo in dio_fast_no_z:
                        vd = v_list[dia] - v_list[dib]
                        md = cur_modes[kd]
                        if md == 0:
                            if vd > vf_hi:
                                any_ch = True
                                next_modes[kd] = 1
                                viol = vd - vf_hi
                                if viol > worst_viol:
                                    worst_viol = viol
                                    worst_idx = kd
                                    worst_target = 1
                        else:
                            if vd < vf_lo:
                                any_ch = True
                                next_modes[kd] = 0
                                viol = vf_lo - vd
                                if viol > worst_viol:
                                    worst_viol = viol
                                    worst_idx = kd
                                    worst_target = 0
                else:
                    for kd, dia, dib, vf_raw, vf_hi, vf_lo, has_z, nvz_raw, vz_lo, vz_hi in dio_fast_z:
                        vd = v_list[dia] - v_list[dib]
                        md = cur_modes[kd]
                        target = md
                        viol = 0.0
                        if md == 0:
                            if vd > vf_hi:
                                target = 1
                                viol = vd - vf_raw
                            elif has_z and vd < vz_lo:
                                target = -1
                                viol = nvz_raw - vd
                        elif md == 1:
                            if has_z and vd < vz_lo:
                                target = -1
                                viol = nvz_raw - vd
                            elif vd < vf_lo:
                                target = 0
                                viol = vf_raw - vd
                        else:
                            if vd > vf_hi:
                                target = 1
                                viol = vd - vf_raw
                            elif vd > vz_hi:
                                target = 0
                                viol = vd - nvz_raw
                        if target != md:
                            any_ch = True
                            next_modes[kd] = target
                            if viol > worst_viol:
                                worst_viol = viol
                                worst_idx = kd
                                worst_target = target

                if not any_ch:
                    break

                cand_tup = tuple(next_modes)
                if cand_tup in visited or it >= 4:
                    if worst_idx < 0:
                        break
                    single = list(cur_modes)
                    single[worst_idx] = worst_target
                    cand_tup = tuple(single)
                    if cand_tup in visited:
                        break
                    cur_modes = single
                else:
                    cur_modes = next_modes

                visited.add(cand_tup)
                modes_tup = cand_tup
                v_np = solve_linear(dt, alpha0, sw_mask, modes_tup, rhs_fixed_np + get_dio_rhs(modes_tup))
                v_list = v_np.tolist()
                v_list.append(0.0)

        vpz_next = v_list[idx_pzp] - v_list[idx_pzn]
        v_m_next = v_free - (h2 * pz_alpha / dm) * vpz_next
        x_m_next = x_tilde + h2 * v_m_next

        if n_inds > 0:
            gl_num = dt / alpha0
            i_ind_next = [0.0] * n_inds
            for kl in range(n_inds):
                ind = inds_t[kl]
                vl_next = v_list[ind.ia] - v_list[ind.imid]
                il_const = -(alpha1 * i_ind_curr[kl] + alpha2 * i_ind_prev[kl]) * inv_a0
                i_ind_next[kl] = (gl_num / ind.l_val) * vl_next + il_const
        else:
            i_ind_next = []

        return v_list, x_m_next, v_m_next, i_ind_next, modes_tup

    # ---- 1 ns initial uic projection step at t = 0
    v_uic, _, _, i_uic, d_modes_tup = solve_step(0.0, 1e-9, 0.0, False, 0, d_modes_tup)
    v_curr = list(v_uic)
    v_prev = list(v_uic)
    i_ind_curr = list(i_uic)
    i_ind_prev = list(i_uic)
    if n_tg > 0:
        for k_tg, (_v_idx, tia, tib, _tbit, is_csrc) in enumerate(tg_specs_t):
            va0 = v_curr[tia]
            vb0 = v_curr[tib]
            if is_csrc:
                v_clamp = (va0 if va0 < vb0 else vb0) + 0.65
                vm0 = 0.0 if 0.0 < v_clamp else v_clamp
            else:
                v_clamp = (va0 if va0 > vb0 else vb0) - 0.65
                vm0 = 0.0 if 0.0 > v_clamp else v_clamp
            v_tg_mid[k_tg] = vm0
            v_tg_mid_prev[k_tg] = vm0

    # ---- Transient simulation loop
    t = 0.0
    dt_prev = 0.0
    force_bdf1 = True
    sw_mask = 0
    dt_coarse = period / 160.0
    post_sw_timer = 1.0
    ring_timer = 1.0
    if n_inds > 0:
        l_min = min(ind.l_val for ind in inds_t)
        l_max = max(ind.l_val for ind in inds_t)
        dt_ring_hi = round(min(max(18e-9, 0.35 * math.sqrt(l_min * coss_sw)), 40e-9) * 1e11) * 1e-11
        dt_ring_lo = 2.0 * dt_ring_hi
        tau_ring_max = 2.0 * tech.l_rp_k * math.sqrt(l_max * coss_sw)
        ring_win = min(max(4.0e-6, 2.2 * tau_ring_max), 8.0e-6)
    else:
        dt_ring_hi = 0.1e-6
        dt_ring_lo = 0.2e-6
        ring_win = 0.0
    t_ring_track = max(0.0, t_rt_start - 10e-6)

    e_out = 0.0
    e_port = 0.0
    e_dbody_open = 0.0
    vmax_abs = 0.0
    vmax_raw_win = 0.0
    vring_est = 0.0

    def inst_powers(t_eval: float, v_arr: List[float], vel: float, mask: int, modes: Tuple[int, ...]) -> Tuple[float, float, float]:
        v_vr = vrect if t_eval >= tramp else (vrect * (t_eval / tramp) if tramp > 0.0 else vrect)
        p_o = v_vr * (v_arr[idx_out] - v_vr) * g_sense
        p_p = pz_alpha * vel * (v_arr[idx_pzp] - v_arr[idx_pzn])
        p_bd = 0.0
        for d_idx, bia, bib, bvf, bgon, bbit in body_diodes_t:
            if modes[d_idx] == 1 and not (mask & bbit):
                vd = v_arr[bia] - v_arr[bib]
                if vd > bvf:
                    p_bd += vd * bgon * (vd - bvf)
        return p_o, p_p, p_bd

    p_out_prev, p_port_prev, p_bd_prev = inst_powers(0.0, v_curr, v_m, sw_mask, d_modes_tup)

    max_steps = max(80000, n_cycles * max(3500, 450 * max(1, n_phases)))
    step_count = 0
    active_phases: List[_PhaseState] = []
    bursting = False
    n_dets = len(dets_t)
    det_chatter_mult = max(1, min(n_dets, 2))
    burst_all_thresh = max(36, 2 * n_phases + 8)
    global_start_cyc = -1
    cyc_det_starts = 0
    cyc_all_starts = 0
    tot_det_starts = 0
    active_cyc_idx = -1
    cyc_active_time = 0.0
    duty_chatter_starts = 36 * max_orig_repeat

    while t < tstop - 1e-14:
        step_count += 1
        if step_count > max_steps:
            elapsed = (time.perf_counter() - t_wall0) * 1000.0
            return FastPointResult(
                ok=False, feasible=False, vrect=vrect, g_net=0.0, p_out=0.0, p_ctrl=0.0,
                port_vs_fbr=0.0, vmax_abs=vmax_abs, vring_est=vring_est, nflip_per_period=0.0,
                body_diode_loss_frac=0.0, elapsed_ms=elapsed, warnings=[],
                error="time step budget exceeded (chattering switching loop)",
            )

        if active_phases:
            min_rem = 1.0
            min_dur = 1.0
            min_elapsed = 1.0
            for ph in active_phases:
                rem = ph.dur_s - ph.timer
                if ph.until_kind == 1:
                    il_c = i_ind_curr[ph.until_idx]
                    if (ph.zp and il_c <= 1e-9) or (ph.zn and il_c >= -1e-9):
                        rem_zf = tau_det * math.log(max((1.0 - ph.zf_val) / 0.4, 1.0)) + 1e-11
                        if rem_zf < rem:
                            rem = max(2e-9, rem_zf)
                if rem < min_rem:
                    min_rem = rem
                if ph.dur_s < min_dur:
                    min_dur = ph.dur_s
                if ph.timer < min_elapsed:
                    min_elapsed = ph.timer
            if min_rem < 1e-9:
                min_rem = 1e-9
            if min_elapsed < 20e-6:
                cap = (0.6e-6 if bursting else 0.25e-6) if n_inds > 0 else 0.38e-6
                div = (7.0 if bursting else 28.0) if n_inds > 0 else (6.0 if bursting else 12.0)
            else:
                cap = 4.0e-6
                div = 24.0
            dt_target = round(min(min_dur / div, cap) * 1e11) * 1e-11
            if dt_target < 1e-8:
                dt_target = 1e-8
            if min_rem > 1.25 * dt_target:
                dt = dt_target
            else:
                dt = min_rem
            if n_inds > 0 and (not bursting) and ring_timer < ring_win:
                dt_r = (dt_ring_hi if ring_timer < 1.5e-6 else dt_ring_lo) if t >= t_ring_track else 0.25e-6
                if dt > dt_r:
                    dt = min_rem if min_rem <= 1.25 * dt_r else dt_r
        else:
            if n_inds > 0 and (not bursting) and t >= t_ring_track and ring_timer < ring_win:
                dt = dt_ring_hi if ring_timer < 1.5e-6 else dt_ring_lo
            elif n_inds > 0 and (not bursting) and ring_timer < 1.5e-6:
                dt = 0.25e-6
            elif n_inds > 0 and post_sw_timer < 60e-6 and max(abs(x) for x in i_ind_curr) > 50e-6:
                dt = 0.45e-6
            elif force_bdf1 and post_sw_timer < 1e-6:
                dt = 0.2e-6
            else:
                dt = dt_coarse

        if t < t0 - 1e-13 and t + dt > t0:
            dt = t0 - t
        if t + dt > tstop:
            dt = tstop - t
        if dt < 1e-12:
            dt = min(1e-12, tstop - t)
            if dt <= 0.0:
                break
        dt_q = round(dt * 1e15) * 1e-15
        if dt_q >= 1e-12 and t + dt_q <= tstop + 1e-15:
            dt = dt_q

        v_next, x_next, v_m_next, i_ind_next, modes_next = solve_step(
            t, dt, dt_prev, (not force_bdf1), sw_mask, d_modes_tup
        )

        # Zero-current turn-off sub-step interpolation: land right at zero-crossing so det_delay lag begins there
        if active_phases and n_inds > 0:
            zc_frac = 2.0
            for ph in active_phases:
                if ph.until_kind == 1 and ph.zf_val == 0.0:
                    il0 = i_ind_curr[ph.until_idx]
                    il1 = i_ind_next[ph.until_idx]
                    if ph.zp and il0 > 1e-6 and il1 < -1e-6:
                        f_zc = abs(il0) / (abs(il0) + abs(il1))
                        if f_zc < zc_frac:
                            zc_frac = f_zc
                    elif ph.zn and il0 < -1e-6 and il1 > 1e-6:
                        f_zc = abs(il0) / (abs(il0) + abs(il1))
                        if f_zc < zc_frac:
                            zc_frac = f_zc
            if zc_frac < 0.98:
                dt = max(2e-9, min(dt, dt * zc_frac + 0.5e-9))
                dt_q2 = round(dt * 1e15) * 1e-15
                if dt_q2 >= 1e-12 and t + dt_q2 <= tstop + 1e-15:
                    dt = dt_q2
                v_next, x_next, v_m_next, i_ind_next, modes_next = solve_step(
                    t, dt, dt_prev, False, sw_mask, d_modes_tup
                )

        t_next = t + dt
        in_win = (t >= t0 - 1e-13)

        if n_tg > 0:
            if not rt_initialized and t_next >= t_rt_start:
                v_tg_mid_prev[:] = v_tg_mid
            alpha_tg_bleed = 1.0 - exp_fn(-dt / tau_tg_mid)
            for k_tg, (_v_idx, tia, tib, tbit, is_csrc) in enumerate(tg_specs_t):
                va = v_next[tia]
                vb = v_next[tib]
                if sw_mask & tbit:
                    v_tg_mid[k_tg] = 0.5 * (va + vb)
                else:
                    dva = va - v_curr[tia]
                    dvb = vb - v_curr[tib]
                    vm = v_tg_mid[k_tg] + 0.5 * (dva + dvb)
                    v_eq = k_tg_eq * (va + vb)
                    vm += alpha_tg_bleed * (v_eq - vm)
                    if is_csrc:
                        v_clamp = (va if va < vb else vb) + 0.65
                        if vm > v_clamp:
                            vm = v_clamp
                    else:
                        v_clamp = (va if va > vb else vb) - 0.65
                        if vm < v_clamp:
                            vm = v_clamp
                    v_tg_mid[k_tg] = vm

        # Only track 1-us low-pass rated filters within 30*RATING_TAU of measurement window
        if t_next >= t_rt_start:
            alpha_rt = 1.0 - exp_fn(-dt / RATING_TAU)
            if use_vec_rt:
                if not rt_initialized:
                    fill_rt_voltages(v_curr, v_tg_mid_prev)
                    v_ext_np[:] = v_rt_buf
                    u_rt_np[:] = np.abs(v_ext_np[rt_ia_np] - v_ext_np[rt_ib_np])
                    rt_initialized = True
                fill_rt_voltages(v_next, v_tg_mid)
                v_ext_np[:] = v_rt_buf
                qv_arr = np.abs(v_ext_np[rt_ia_np] - v_ext_np[rt_ib_np])
                u_rt_np += alpha_rt * (qv_arr - u_rt_np)
                if in_win:
                    cur_u_max = float(u_rt_np.max())
                    cur_raw_max = float(qv_arr.max())
                    if cur_u_max > vmax_abs:
                        vmax_abs = cur_u_max
                    if cur_raw_max > vmax_raw_win:
                        vmax_raw_win = cur_raw_max
            else:
                if not rt_initialized:
                    fill_rt_voltages(v_curr, v_tg_mid_prev)
                    for kr in range(n_rated):
                        ria, rib = uniq_rated[kr]
                        u_rt[kr] = abs(v_rt_buf[ria] - v_rt_buf[rib])
                    rt_initialized = True
                fill_rt_voltages(v_next, v_tg_mid)
                cur_u_max = 0.0
                cur_raw_max = 0.0
                for kr in range(n_rated):
                    ria, rib = uniq_rated[kr]
                    qv = abs(v_rt_buf[ria] - v_rt_buf[rib])
                    if qv > cur_raw_max:
                        cur_raw_max = qv
                    uv = u_rt[kr] + alpha_rt * (qv - u_rt[kr])
                    u_rt[kr] = uv
                    if uv > cur_u_max:
                        cur_u_max = uv
                if in_win:
                    if cur_u_max > vmax_abs:
                        vmax_abs = cur_u_max
                    if cur_raw_max > vmax_raw_win:
                        vmax_raw_win = cur_raw_max

        if in_win or t_next >= t0 - dt_coarse:
            p_out_curr, p_port_curr, p_bd_curr = inst_powers(t_next, v_next, v_m_next, sw_mask, modes_next)
            if in_win:
                half_dt = 0.5 * dt
                e_out += (p_out_prev + p_out_curr) * half_dt
                e_port += (p_port_prev + p_port_curr) * half_dt
                e_dbody_open += (p_bd_prev + p_bd_curr) * half_dt
                for ph in active_phases:
                    ph.win_on_time += dt
            p_out_prev, p_port_prev, p_bd_prev = p_out_curr, p_port_curr, p_bd_curr

        for ph in active_phases:
            ph.total_on_time += dt
        if sw_mask != 0:
            step_cyc = int(t / period)
            if step_cyc != active_cyc_idx:
                active_cyc_idx = step_cyc
                cyc_active_time = dt
            else:
                cyc_active_time += dt

        v_prev = v_curr
        v_curr = v_next
        x_m = x_next
        v_m = v_m_next
        i_ind_prev = i_ind_curr
        i_ind_curr = i_ind_next
        modes_changed = (modes_next != d_modes_tup)
        d_modes_tup = modes_next

        if active_phases:
            post_sw_timer = 0.0
        else:
            post_sw_timer += dt
        ring_timer += dt

        # ---- Update comparators (detectors)
        if dets_t:
            alpha_det_exp = exp_fn(-dt / tau_det)
            for ds in dets_t:
                vin = v_curr[ds.ip] - v_curr[ds.im]
                if ds.hyst > 0.0:
                    if vin > ds.hi:
                        cmp_val = 1.0 if ds.rise else 0.0
                    elif vin < ds.lo:
                        cmp_val = 0.0 if ds.rise else 1.0
                    else:
                        cmp_val = 1.0 if ds.out else 0.0
                else:
                    above = vin > det_offset
                    cmp_val = (1.0 if above else 0.0) if ds.rise else (0.0 if above else 1.0)
                f_new = cmp_val + (ds.f_val - cmp_val) * alpha_det_exp
                ds.f_val = f_new
                if f_new > 0.6:
                    ds.out = True
                elif f_new < 0.4:
                    ds.out = False

        # ---- Update active phases & arm/start triggers
        if n_phases > 0:
            just_ended = [False] * n_phases
            for idx_p in range(n_phases):
                ph = phases_t[idx_p]
                if not ph.active:
                    continue
                ph.timer += dt
                stop = ph.timer >= ph.dur_s - 1e-13
                if not stop and ph.until_kind == 1:
                    il0 = i_ind_prev[ph.until_idx]
                    il1 = i_ind_curr[ph.until_idx]
                    zc0 = (ph.zp and il0 <= 1e-9) or (ph.zn and il0 >= -1e-9)
                    zc1 = (ph.zp and il1 <= 1e-9) or (ph.zn and il1 >= -1e-9)
                    if zc0 and zc1:
                        ph.zf_val = 1.0 - (1.0 - ph.zf_val) * exp_fn(-dt / tau_det)
                    elif (not zc0) and (not zc1):
                        if ph.zf_val > 0.0:
                            ph.zf_val *= exp_fn(-dt / tau_det)
                    elif (not zc0) and zc1:
                        denom = abs(il0) + abs(il1)
                        f_before = (abs(il0) / denom) if denom > 1e-18 else 0.0
                        zf_mid = ph.zf_val * exp_fn(-(f_before * dt) / tau_det) if ph.zf_val > 0.0 else 0.0
                        ph.zf_val = 1.0 - (1.0 - zf_mid) * exp_fn(-((1.0 - f_before) * dt) / tau_det)
                    else:
                        denom = abs(il0) + abs(il1)
                        f_in = (abs(il0) / denom) if denom > 1e-18 else 0.0
                        zf_mid = 1.0 - (1.0 - ph.zf_val) * exp_fn(-(f_in * dt) / tau_det)
                        ph.zf_val = zf_mid * exp_fn(-((1.0 - f_in) * dt) / tau_det)
                    if (not ph.zn) and il1 > 5e-6:
                        ph.zp = True
                    elif (not ph.zp) and il1 < -5e-6:
                        ph.zn = True
                    if ph.zf_val >= 0.6 - 1e-9:
                        stop = True
                elif not stop and ph.until_kind == 2:
                    if ph.timer > 2.0 * det_delay and dets_t[ph.until_idx].out:
                        stop = True

                if stop:
                    t_start = ph.pulse_start_t
                    actual_dur = max(t_next - t_start, 1e-12)
                    ph.last_pulse_dur = actual_dur
                    if t_next > t0 + 1e-13 and t_start < t1 - 1e-13:
                        if t_start >= t0 - 1e-13 and t_next <= t1 + 1e-13:
                            ph.win_pulses += 1.0
                        else:
                            ov = min(t_next, t1) - max(t_start, t0)
                            if ov > 0.0:
                                ph.win_pulses += min(1.0, ov / actual_dur)
                    ph.active = False
                    ph.armed = False
                    ph.timer = 0.0
                    ph.zp = False
                    ph.zn = False
                    ph.zf_val = 0.0
                    ph.n_pulses += 1
                    just_ended[idx_p] = True

            progressed = True
            while progressed:
                progressed = False
                for idx_p in range(n_phases):
                    ph = phases_t[idx_p]
                    if ph.active:
                        continue
                    if ph.trig_is_end:
                        parent = phases_t[ph.trig_idx]
                        if parent.active:
                            ph.armed = True
                        elif ph.armed and (not parent.active) and not just_ended[idx_p]:
                            ph.active = True
                            ph.armed = False
                            ph.timer = 0.0
                            ph.zf_val = 0.0
                            ph.pulse_start_t = t_next
                            cur_cyc = int(t_next / period)
                            if cur_cyc != global_start_cyc:
                                prev_cyc = global_start_cyc
                                was_bursting = (
                                    cyc_det_starts > 24
                                    or cyc_all_starts > burst_all_thresh
                                    or (prev_cyc >= 0 and any(p.start_cyc == prev_cyc and p.cyc_starts > 20 for p in phases_t))
                                )
                                global_start_cyc = cur_cyc
                                cyc_det_starts = 0
                                cyc_all_starts = 1
                                bursting = was_bursting
                            else:
                                cyc_all_starts += 1
                            if cyc_all_starts > burst_all_thresh:
                                bursting = True
                            if ph.until_kind == 1:
                                il_init = i_ind_curr[ph.until_idx]
                                ph.zp = il_init > 5e-6
                                ph.zn = (not ph.zp) and (il_init < -5e-6)
                            else:
                                ph.zp = False
                                ph.zn = False
                            progressed = True
                    else:
                        det_o = dets_t[ph.trig_idx].out
                        if not det_o:
                            ph.armed = True
                        elif ph.armed and det_o and not just_ended[idx_p]:
                            ph.active = True
                            ph.armed = False
                            ph.timer = 0.0
                            ph.zf_val = 0.0
                            ph.pulse_start_t = t_next
                            ph.n_starts += 1
                            tot_det_starts += 1
                            cur_cyc = int(t_next / period)
                            if cur_cyc != global_start_cyc:
                                prev_cyc = global_start_cyc
                                was_bursting = (
                                    cyc_det_starts > 24
                                    or cyc_all_starts > burst_all_thresh
                                    or (prev_cyc >= 0 and any(p.start_cyc == prev_cyc and p.cyc_starts > 20 for p in phases_t))
                                )
                                global_start_cyc = cur_cyc
                                cyc_det_starts = 1
                                cyc_all_starts = 1
                                bursting = was_bursting
                            else:
                                cyc_det_starts += 1
                                cyc_all_starts += 1
                            if cur_cyc != ph.start_cyc:
                                ph.start_cyc = cur_cyc
                                ph.cyc_starts = 1
                            else:
                                ph.cyc_starts += 1
                            if ph.cyc_starts > 20 or cyc_det_starts > 24 or cyc_all_starts > burst_all_thresh:
                                bursting = True
                            cyc_factor = max(1.0, t_next / period)
                            duty_chatter = (
                                cyc_det_starts > duty_chatter_starts
                                and active_cyc_idx == cur_cyc
                                and cyc_active_time > 0.65 * period
                            )
                            if (
                                duty_chatter
                                or ph.cyc_starts > chatter_limit_per_cycle
                                or ph.n_starts > chatter_limit_per_cycle * cyc_factor
                                or cyc_det_starts > chatter_limit_per_cycle * det_chatter_mult
                                or tot_det_starts > chatter_limit_per_cycle * det_chatter_mult * cyc_factor
                            ):
                                elapsed = (time.perf_counter() - t_wall0) * 1000.0
                                return FastPointResult(
                                    ok=False, feasible=False, vrect=vrect, g_net=0.0, p_out=0.0, p_ctrl=0.0,
                                    port_vs_fbr=0.0, vmax_abs=vmax_abs, vring_est=vring_est, nflip_per_period=0.0,
                                    body_diode_loss_frac=0.0, elapsed_ms=elapsed, warnings=[],
                                    error="chattering switching loop",
                                )
                            if ph.until_kind == 1:
                                il_init = i_ind_curr[ph.until_idx]
                                ph.zp = il_init > 5e-6
                                ph.zn = (not ph.zp) and (il_init < -5e-6)
                            else:
                                ph.zp = False
                                ph.zn = False
                            progressed = True

            new_sw_mask = 0
            active_phases = []
            for ph in phases_t:
                if ph.active:
                    new_sw_mask |= ph.sw_mask
                    active_phases.append(ph)

            turned_off = sw_mask & (~new_sw_mask)
            if turned_off and n_inds > 0:
                for kl in range(n_inds):
                    if abs(i_ind_curr[kl]) * inds_t[kl].z_coss > 0.25:
                        ring_timer = 0.0
                        break

            force_bdf1 = (new_sw_mask != sw_mask) or modes_changed
            sw_mask = new_sw_mask
        else:
            force_bdf1 = modes_changed

        dt_prev = dt
        t = t_next

    # ---- Post-process steady-state window metrics
    vring_est = max(vring_est, vmax_raw_win, vmax_abs)
    p_out = e_out / win_dur
    pfbr = p_fbr_star(a)
    port_ratio = (e_port / win_dur) / pfbr if pfbr > 0.0 else 0.0

    nflip_win = 0.0
    for ph in phases_t:
        if ph.n_unique_sw <= 0:
            continue
        wp = ph.win_pulses
        if ph.active and ph.pulse_start_t < t1 - 1e-13:
            ov = t1 - max(ph.pulse_start_t, t0)
            if ov > 0.0:
                est_dur = ph.dur_s if ph.until_kind == 0 else (
                    ph.last_pulse_dur if ph.last_pulse_dur > 0.0 else max(t1 - ph.pulse_start_t, ph.dur_s)
                )
                wp += min(1.0, ov / max(est_dur, 1e-12))
        nflip_win += ph.n_unique_sw * wp
    nflip_per_period = nflip_win / avg_cycles

    pc = calc_p_ctrl(g, a, nflip_per_period)
    g_net = (p_out - pc) / pfbr
    if p_out <= 0.0:
        g_net = min(0.0, g_net)

    denom_bd = max(e_port, e_dbody_open + max(e_out, 0.0), 1e-15)
    body_diode_loss_frac = min(1.0, max(0.0, e_dbody_open / denom_bd))

    feasible = bool(math.isfinite(vmax_abs) and math.isfinite(g_net) and vmax_abs <= a.v_rating)
    if a.coldstart is not None and float(vrect) < active_vrect_min(g, a) - 1e-9:
        feasible = False
    warnings: List[str] = []
    if vring_est > a.v_rating:
        warnings.append(
            f"inductive cut-off ringing peak vring_est={vring_est:.2f} V exceeds {a.v_rating:g} V rating "
            f"(1-us filtered vmax_abs={vmax_abs:.2f} V; add until='zcs:<Lid>', tune flip duration, or add clamp diode)"
        )
    if not feasible:
        warnings.append(
            f"sustained voltage rating violated: 1-us filtered vmax_abs={vmax_abs:.2f} V > {a.v_rating:g} V"
        )
    if body_diode_loss_frac > 0.08:
        warnings.append(
            f"NMOS body-diode conduction loss={body_diode_loss_frac:.1%} of port energy while switches are open "
            f"(use back-to-back common-source NMOS switch pair or series blocking diode)"
        )
    if port_ratio < 0.25:
        warnings.append(
            f"piezo port power severely depressed (port_vs_fbr={port_ratio:.2f}): source appears shorted, clamped, "
            f"or blocked from output"
        )

    elapsed_ms = (time.perf_counter() - t_wall0) * 1000.0
    if not (math.isfinite(p_out) and math.isfinite(vmax_abs)):
        return FastPointResult(
            ok=False, feasible=False, vrect=vrect, g_net=0.0, p_out=0.0, p_ctrl=0.0,
            port_vs_fbr=0.0, vmax_abs=0.0, vring_est=0.0, nflip_per_period=0.0,
            body_diode_loss_frac=0.0, elapsed_ms=elapsed_ms, warnings=warnings,
            error="non-finite transient voltages encountered",
        )

    return FastPointResult(
        ok=True,
        feasible=feasible,
        vrect=vrect,
        g_net=g_net,
        p_out=p_out,
        p_ctrl=pc,
        port_vs_fbr=port_ratio,
        vmax_abs=vmax_abs,
        vring_est=vring_est,
        nflip_per_period=nflip_per_period,
        body_diode_loss_frac=body_diode_loss_frac,
        elapsed_ms=elapsed_ms,
        warnings=warnings,
        error="",
    )


def _build_diagnosis(
    g: Genome,
    a: Arena,
    best: FastPointResult,
    feasible_any: bool,
    tried: List[Tuple[float, float]],
) -> str:
    lines: List[str] = []
    status = "FEASIBLE" if feasible_any else "INFEASIBLE (rating exceeded)"
    lines.append(
        f"[{g.name}] {status} | G_est={best.g_net:.3f} at V_rect={best.vrect:.2f} V "
        f"(P_out={best.p_out * 1e6:.1f} uW, P_ctrl={best.p_ctrl * 1e9:.0f} nW, "
        f"port_vs_fbr={best.port_vs_fbr:.2f}, flips/cycle={best.nflip_per_period:.1f}, "
        f"vmax_abs={best.vmax_abs:.2f} V, vring_est={best.vring_est:.2f} V, "
        f"body_diode_loss={best.body_diode_loss_frac:.1%})"
    )

    advice: List[str] = []
    if best.port_vs_fbr < 0.25 or best.g_net <= 0.0:
        advice.append(
            "SHORTED/CLAMPED SOURCE: Piezo port converts <25% of FBR power or net gain <= 0. "
            "Check bridge/rectifier diode polarities (anodes/cathodes reversed to ground short the piezo) "
            "and verify a forward path from (pzp, pzn) to 'out'."
        )
    if best.body_diode_loss_frac > 0.08:
        advice.append(
            f"BODY-DIODE LEAKAGE ({best.body_diode_loss_frac:.1%}): A single NMOS switch conducts in reverse "
            f"through its source->drain body diode (Vf~0.65 V) when open, clamping the opposite half-cycle. "
            f"Replace bidirectional AC switches across the piezo/flying-cap with a back-to-back common-source "
            f"pair (S1a: na->mid, S1b: nb->mid) or add a blocking diode."
        )
    if best.vring_est > a.v_rating:
        advice.append(
            f"HARD INDUCTIVE CUT-OFF RINGING (vring_est={best.vring_est:.1f} V > {a.v_rating:g} V): "
            f"Switch turns off while inductor still carries substantial current, ringing Coss. "
            f"Add until='zcs:<Lid>' for zero-current turn-off, tune LC duration near dur=1.0 (half LC period), "
            f"or provide a diode freewheeling path to 'out'."
        )
    if not feasible_any:
        advice.append(
            f"OVER-VOLTAGE: Sustained 1-us filtered voltage vmax_abs={best.vmax_abs:.2f} V exceeds "
            f"{a.v_rating:g} V across all swept V_rect points. Add clamping/charge extraction to 'out' "
            f"or reduce inductive energy investment."
        )
    if g.phases and best.nflip_per_period < 0.1:
        advice.append(
            "INACTIVE SWITCHING PROGRAM: Phases exist but nflip/cycle ~ 0 in steady state. "
            "Check detector plus/minus node polarity, edge ('rise' vs 'fall'), and hysteresis."
        )
    if not advice:
        if best.g_net >= 2.0:
            advice.append(
                f"Healthy synchronized harvesting ({best.g_net:.2f}x FBR*); "
                f"fine-tune component values (L/C/dur) and V_rect around {best.vrect:.2f} V."
            )
        else:
            advice.append(
                f"Valid passive/weak-flip operation (G_est={best.g_net:.2f}); to exceed FBR, ensure synchronized "
                f"inductive or capacitive bias-flip fires right at the end of each half-cycle conduction."
            )
    lines.extend(advice)
    return " ".join(lines)


def fast_evaluate_genome(
    g: Genome,
    a: Arena,
    vrects: Optional[Sequence[float]] = None,
    n_cycles: Optional[int] = None,
    avg_cycles: int = 4,
) -> FastEvalResult:
    """Sweep V_rect (up to 0.97 * v_rating + peak refinement up to 0.99 * v_rating) and return best feasible point."""
    t_wall0 = time.perf_counter()
    nc = fast_default_cycles(a, avg_cycles) if n_cycles is None else int(n_cycles)
    lo = active_vrect_min(g, a)
    hi = float(a.vrect_range[1])
    vr = a.v_rating

    if vrects is not None:
        grid = [float(v) for v in vrects]
        eval_grid = grid
        allow_refine = False
    else:
        raw_grid = [0.20 * vr, 0.45 * vr, 0.72 * vr, 0.88 * vr, 0.97 * vr]
        grid = []
        for v in sorted(raw_grid):
            vc = round(min(max(v, lo), hi), 6)
            if all(abs(vc - x) > 1e-4 for x in grid):
                grid.append(vc)
        if len(grid) == 5:
            eval_grid = [grid[1], grid[2], grid[0], grid[3], grid[4]]
        else:
            eval_grid = grid
        allow_refine = True

    pts: Dict[float, FastPointResult] = {}
    shared_inv_cache: Dict[tuple, np.ndarray] = {}
    shared_dio_cache: Dict[Tuple[int, ...], np.ndarray] = {}
    last_err_res: Optional[FastPointResult] = None
    last_err_v: float = eval_grid[0] if eval_grid else lo
    chatter_aborts = 0

    for v in eval_grid:
        r = fast_point(
            g, a, v, n_cycles=nc, avg_cycles=avg_cycles,
            _inv_cache=shared_inv_cache, _dio_rhs_cache=shared_dio_cache,
        )
        if r.ok:
            pts[v] = r
        else:
            last_err_res = r
            last_err_v = v
            if "chattering" not in r.error:
                elapsed = (time.perf_counter() - t_wall0) * 1000.0
                return FastEvalResult(
                    ok=False, feasible=False, g_net=0.0, p_out=0.0, p_ctrl=0.0, vrect=v,
                    port_vs_fbr=0.0, vmax_abs=0.0, vring_est=0.0, nflip_per_period=0.0,
                    tried=[], elapsed_ms=elapsed, warnings=list(r.warnings),
                    diagnosis=f"[{g.name}] SIMULATION ERROR: {r.error}", error=r.error,
                )
            chatter_aborts += 1
            if chatter_aborts >= 3 and not pts:
                break

    if not pts:
        elapsed = (time.perf_counter() - t_wall0) * 1000.0
        err_str = last_err_res.error if last_err_res is not None else "no V_rect points evaluated"
        warns = list(last_err_res.warnings) if last_err_res is not None else []
        return FastEvalResult(
            ok=False, feasible=False, g_net=0.0, p_out=0.0, p_ctrl=0.0, vrect=last_err_v,
            port_vs_fbr=0.0, vmax_abs=0.0, vring_est=0.0, nflip_per_period=0.0,
            tried=[], elapsed_ms=elapsed, warnings=warns,
            diagnosis=f"[{g.name}] SIMULATION ERROR: {err_str}", error=err_str,
        )

    if allow_refine:
        hi_ref = min(hi, 0.99 * vr)
        feas = sorted((p.vrect, p.g_net) for p in pts.values() if p.feasible)
        cand: Optional[float] = None
        cliff_anchor: Optional[float] = None
        if feas:
            best_x, _ = max(feas, key=lambda t: t[1])
            xs = sorted(pts.keys())
            idx = xs.index(best_x)
            xl = xs[idx - 1] if idx > 0 else lo
            xr = xs[idx + 1] if idx + 1 < len(xs) else max(best_x, hi_ref)
            if xr in pts and not pts[xr].feasible:
                cliff_anchor = best_x
                v_lo_m = pts[best_x].vmax_abs
                v_hi_m = pts[xr].vmax_abs
                if v_hi_m > v_lo_m + 1e-6 and v_lo_m < 0.99 * vr:
                    frac = min(0.85, max(0.15, (0.99 * vr - v_lo_m) / (v_hi_m - v_lo_m)))
                    cand = best_x + frac * (xr - best_x)
                else:
                    cand = 0.5 * (best_x + xr)
            elif xl in pts and not pts[xl].feasible:
                cliff_anchor = best_x
                v_lo_m = pts[best_x].vmax_abs
                v_hi_m = pts[xl].vmax_abs
                if v_hi_m > v_lo_m + 1e-6 and v_lo_m < 0.99 * vr:
                    frac = min(0.85, max(0.15, (0.99 * vr - v_lo_m) / (v_hi_m - v_lo_m)))
                    cand = best_x + frac * (xl - best_x)
                else:
                    cand = 0.5 * (best_x + xl)
            elif len(feas) >= 3:
                near = sorted(feas, key=lambda t: abs(t[0] - best_x))[:3]
                v_vert = _vertex_vrect(near)
                if v_vert is not None:
                    cand = min(max(v_vert, xl), xr)
                elif idx == len(xs) - 1 and best_x < hi_ref - 0.03:
                    cand = hi_ref
        else:
            if all(abs(lo - x) > 0.05 for x in pts):
                cand = lo

        if cand is not None:
            vc = round(min(max(cand, lo), max(lo, hi_ref)), 6)
            if all(abs(vc - x) > 0.03 for x in pts):
                r_ref = fast_point(
                    g, a, vc, n_cycles=nc, avg_cycles=avg_cycles,
                    _inv_cache=shared_inv_cache, _dio_rhs_cache=shared_dio_cache,
                )
                if r_ref.ok:
                    pts[vc] = r_ref
                # 1-step midpoint cliff bisection if linear extrapolation overshot a sharp 5 V rating cliff
                if cliff_anchor is not None and ((not r_ref.ok) or (not r_ref.feasible)):
                    vc2 = round(min(max(0.5 * (cliff_anchor + vc), lo), max(lo, hi_ref)), 6)
                    if all(abs(vc2 - x) > 0.03 for x in pts):
                        r_ref2 = fast_point(
                            g, a, vc2, n_cycles=nc, avg_cycles=avg_cycles,
                            _inv_cache=shared_inv_cache, _dio_rhs_cache=shared_dio_cache,
                        )
                        if r_ref2.ok:
                            pts[vc2] = r_ref2

        # If every feasible point so far has g_net <= 0 (e.g. cut-off above Voc or control overhead near lo)
        # while an adjacent evaluated point is infeasible with p_out > 0, bisect the active/feasible transition
        # bracket up to 2 times to locate narrow feasible harvesting corridors.
        for _ in range(2):
            cur_feas = [p for p in pts.values() if p.feasible]
            if not cur_feas or max(p.g_net for p in cur_feas) > 0.0:
                break
            if not any((not p.feasible) and p.p_out > 0.0 for p in pts.values()):
                break
            xs_sorted = sorted(pts.keys())
            cand_pairs: List[Tuple[float, float, float, float]] = []
            for i in range(len(xs_sorted) - 1):
                xa, xb = xs_sorted[i], xs_sorted[i + 1]
                pa, pb = pts[xa], pts[xb]
                if pa.feasible != pb.feasible and (pa.p_out > 0.0 or pb.p_out > 0.0):
                    vmid_cand = round(0.5 * (xa + xb), 6)
                    if all(abs(vmid_cand - x) > 0.03 for x in pts):
                        p_inf = pb if not pb.feasible else pa
                        over_v = max(0.0, p_inf.vmax_abs - vr)
                        max_po = max(pa.p_out, pb.p_out)
                        cand_pairs.append((over_v, -max_po, xa, xb))
            if not cand_pairs:
                break
            _, _, ba, bb = min(cand_pairs)
            vmid = round(0.5 * (ba + bb), 6)
            r_mid = fast_point(
                g, a, vmid, n_cycles=nc, avg_cycles=avg_cycles,
                _inv_cache=shared_inv_cache, _dio_rhs_cache=shared_dio_cache,
            )
            if not r_mid.ok:
                break
            pts[vmid] = r_mid

    feas_pts = [p for p in pts.values() if p.feasible]
    elapsed = (time.perf_counter() - t_wall0) * 1000.0

    if feas_pts:
        best = max(feas_pts, key=lambda p: p.g_net)
        tried = sorted((p.vrect, p.g_net) for p in feas_pts)
        diag = _build_diagnosis(g, a, best, True, tried)
        return FastEvalResult(
            ok=True,
            feasible=True,
            g_net=best.g_net,
            p_out=best.p_out,
            p_ctrl=best.p_ctrl,
            vrect=best.vrect,
            port_vs_fbr=best.port_vs_fbr,
            vmax_abs=best.vmax_abs,
            vring_est=best.vring_est,
            nflip_per_period=best.nflip_per_period,
            tried=tried,
            elapsed_ms=elapsed,
            warnings=list(best.warnings),
            diagnosis=diag,
            error="",
        )

    ok_pts = list(pts.values())
    pos_pts = [p for p in ok_pts if p.p_out > 0.0]
    least_bad = min(pos_pts or ok_pts, key=lambda p: p.vmax_abs)
    tried_all = sorted((p.vrect, p.g_net) for p in pts.values())
    if least_bad.vmax_abs <= a.v_rating and a.coldstart is not None and all(v < lo - 1e-9 for v in pts):
        err_msg = f"below UVLO drop-out: V_rect < {lo:g} V for active circuit"
    else:
        err_msg = f"voltage rating: max |V| {least_bad.vmax_abs:.3g} V exceeds {a.v_rating:g} V at every V_rect tried"
    diag = _build_diagnosis(g, a, least_bad, False, tried_all)
    return FastEvalResult(
        ok=True,
        feasible=False,
        g_net=0.0,
        p_out=least_bad.p_out,
        p_ctrl=least_bad.p_ctrl,
        vrect=least_bad.vrect,
        port_vs_fbr=least_bad.port_vs_fbr,
        vmax_abs=least_bad.vmax_abs,
        vring_est=least_bad.vring_est,
        nflip_per_period=least_bad.nflip_per_period,
        tried=tried_all,
        elapsed_ms=elapsed,
        warnings=list(least_bad.warnings),
        diagnosis=diag,
        error=err_msg,
    )


def fast_diagnose(g: Genome, a: Arena) -> str:
    """Return a concise quantitative physics summary and actionable advice for LLM/evolutionary screening."""
    ev = fast_evaluate_genome(g, a)
    return ev.diagnosis


def fast_coldstart_check(g: Genome, a: Arena, cfg: Optional[ColdStartConfig] = None) -> dict:
    """Instant structural + Shockley-drop cold-start pre-diagnosis under UVLO lockout (switches OFF,
    DACT reduced to parasitic DBODY).

    Returns dict with exact keys:
      plausible (bool), est_vout_passive_v (float), has_passive_rectifier (bool),
      has_voltage_multiplier (bool), mode (str), reason (str).
    Modes:
      - 'passive_multiplier_ok'
      - 'passive_fbr_ok'
      - 'fbr_sub_uvlo_low_voc'
      - 'dact_only_body_stall'
      - 'rectifierless_open_switches'
    """
    import heapq

    cfg = cfg or a.coldstart or ColdStartConfig()
    v_uvlo = float(cfg.v_uvlo_on)
    voc = float(a.voc_v)

    # Shockley diode forward drops at 27 C, I_startup = 10 uA (consistent with netlist.py / evo_netlist.py)
    vt = 0.025852
    i_st = 1e-5
    vf_map = {
        "DSCH": 1.05 * vt * math.log(i_st / 5e-8) + i_st * 1.0,       # ~0.144 V
        "DSI": 1.75 * vt * math.log(i_st / 2.5e-9) + i_st * 0.6,      # ~0.375 V
        "DZ33": 1.50 * vt * math.log(i_st / 1e-12) + i_st * 5.0,      # ~0.625 V
        "DACT": 1.00 * vt * math.log(i_st / 1e-14) + i_st * 1.0,      # ~0.536 V (DBODY during UVLO lockout)
    }
    vf_body = vf_map["DACT"]

    # Build directed passive UVLO-lockout graph: adj[u] -> list[(v, drop_v, is_passive_diode, is_diode)]
    adj: Dict[str, List[Tuple[str, float, bool, bool]]] = {}
    low_z_adj: Dict[str, List[str]] = {}
    pump_caps: List[Tuple[str, str, float]] = []

    def add_edge(u: str, v: str, cost: float, is_pass_d: bool, is_d: bool) -> None:
        adj.setdefault(u, []).append((v, cost, is_pass_d, is_d))

    for comp in g.components:
        na, nb = comp.nodes
        if comp.type == "L":
            add_edge(na, nb, 0.0, False, False)
            add_edge(nb, na, 0.0, False, False)
            low_z_adj.setdefault(na, []).append(nb)
            low_z_adj.setdefault(nb, []).append(na)
        elif comp.type == "R":
            rv = float(comp.value or 0.0)
            if rv <= 50e3:
                drop_r = i_st * rv
                add_edge(na, nb, drop_r, False, False)
                add_edge(nb, na, drop_r, False, False)
                if rv <= 10e3:
                    low_z_adj.setdefault(na, []).append(nb)
                    low_z_adj.setdefault(nb, []).append(na)
        elif comp.type == "D":
            mod = comp.model or "DACT"
            is_pass = mod != "DACT"
            add_edge(na, nb, vf_map.get(mod, vf_body), is_pass, True)
        elif comp.type == "S":
            # NMOS body diode conducts passively source(nb) -> drain(na) even while gate is OFF
            add_edge(nb, na, vf_body, False, True)
        elif comp.type == "C":
            cv = float(comp.value or 0.0)
            if cv >= 1e-9:
                pump_caps.append((na, nb, cv))

    def dijkstra(src: str) -> Dict[str, Tuple[float, bool]]:
        # Returns node -> (min_drop_v, used_any_passive_diode)
        best: Dict[str, Tuple[float, bool]] = {src: (0.0, False)}
        pq: List[Tuple[float, int, str, bool]] = [(0.0, 0, src, False)]
        seq = 0
        while pq:
            d, _s, u, used_p = heapq.heappop(pq)
            cur = best.get(u)
            if cur is not None and d > cur[0] + 1e-12:
                continue
            for v, w, is_p, _is_d in adj.get(u, ()):
                nd = d + w
                np_flag = used_p or is_p
                prev = best.get(v)
                if prev is None or nd < prev[0] - 1e-12 or (abs(nd - prev[0]) <= 1e-12 and np_flag and not prev[1]):
                    best[v] = (nd, np_flag)
                    seq += 1
                    heapq.heappush(pq, (nd, seq, v, np_flag))
        return best

    d_from_pzp = dijkstra("pzp")
    d_from_pzn = dijkstra("pzn")
    d_from_0 = dijkstra("0")

    def _get(tbl: Dict[str, Tuple[float, bool]], nd: str) -> Tuple[float, bool]:
        return tbl.get(nd, (math.inf, False))

    po_d, po_p = _get(d_from_pzp, "out")
    no_d, no_p = _get(d_from_pzn, "out")
    g0p_d, g0p_p = _get(d_from_0, "pzp")
    g0n_d, g0n_p = _get(d_from_0, "pzn")

    # Rectifier loop: one terminal forwards to out while the other returns from ground
    pos_drop = po_d + g0n_d
    neg_drop = no_d + g0p_d
    if pos_drop <= neg_drop:
        rect_drop = pos_drop
        rect_used_pass = po_p or g0n_p
    else:
        rect_drop = neg_drop
        rect_used_pass = no_p or g0p_p
    has_dc_rect_path = math.isfinite(rect_drop)
    est_vout_rect = max(0.0, voc - rect_drop) if has_dc_rect_path else 0.0

    # Nodes low-Z reachable from pzp or pzn (e.g. through L or small R)
    def low_z_cluster(roots: Sequence[str]) -> set:
        vis = set(roots)
        stk = list(roots)
        while stk:
            u = stk.pop()
            for v in low_z_adj.get(u, ()):
                if v not in vis:
                    vis.add(v)
                    stk.append(v)
        return vis

    pz_cluster = low_z_cluster(["pzp", "pzn"])
    pumped_nodes: set = set()
    for ca, cb, _cv in pump_caps:
        if ca in pz_cluster and cb not in ("0", "out") and cb not in pz_cluster:
            pumped_nodes.add(cb)
        if cb in pz_cluster and ca not in ("0", "out") and ca not in pz_cluster:
            pumped_nodes.add(ca)

    # Detect Karthaus / Villard split-capacitor doubler (one piezo terminal capacitively coupled to both out and 0)
    karthaus_mult = False
    for pz_nd, other_nd in (("pzn", "pzp"), ("pzp", "pzn")):
        c_to_out = any({ca, cb} == {pz_nd, "out"} for ca, cb, _ in pump_caps)
        c_to_0 = any({ca, cb} == {pz_nd, "0"} for ca, cb, _ in pump_caps)
        if c_to_out and c_to_0:
            od_out, op_out = _get(d_from_pzp if other_nd == "pzp" else d_from_pzn, "out")
            od_0, op_0 = _get(d_from_0, other_nd)
            if math.isfinite(od_out) and math.isfinite(od_0):
                karthaus_mult = True
                karthaus_drop = od_out + od_0
                karthaus_pass = op_out or op_0
                break

    # Detect passive/body-diode charge-pump chains from {0, pzp, pzn} -> ... -> out passing >=1 pumped node
    best_mult_vout = 0.0
    best_mult_pass = False
    has_voltage_multiplier = False

    if karthaus_mult:
        has_voltage_multiplier = True
        best_mult_vout = min(a.v_rating, max(0.0, 2.0 * voc - karthaus_drop))
        best_mult_pass = karthaus_pass

    if pumped_nodes:
        # Bounded DFS for diode chains starting at 0, pzp, or pzn to out (max 8 hops)
        chain_starts = ["0", "pzp", "pzn"]
        for start in chain_starts:
            stack: List[Tuple[str, float, int, int, bool, frozenset]] = [
                (start, 0.0, 0, 0, False, frozenset([start]))
            ]
            while stack:
                u, drop_acc, n_dio, k_pump, used_p, vis = stack.pop()
                if u == "out":
                    if k_pump >= 1 and n_dio >= 2:
                        has_voltage_multiplier = True
                        mult = min(4.0, 2.0 * k_pump)
                        est_v = min(a.v_rating, max(0.0, mult * voc - drop_acc))
                        if est_v > best_mult_vout + 1e-9 or (abs(est_v - best_mult_vout) <= 1e-9 and used_p and not best_mult_pass):
                            best_mult_vout = est_v
                            best_mult_pass = used_p
                    continue
                if len(vis) >= 9:
                    continue
                for v, w, is_p, is_d in adj.get(u, ()):
                    if v in vis:
                        continue
                    kp = k_pump + (1 if (v in pumped_nodes and v != "out") else 0)
                    ndio = n_dio + (1 if is_d else 0)
                    stack.append((v, drop_acc + w, ndio, kp, used_p or is_p, vis | {v}))

    # Classify into the exact 5 Paper-2 cold-start diagnosis modes
    has_passive_rectifier = bool((has_dc_rect_path and rect_used_pass) or (has_voltage_multiplier and best_mult_pass))
    est_vout = max(est_vout_rect, best_mult_vout)
    est_vout = round(min(float(a.v_rating), est_vout), 4)

    if has_voltage_multiplier and best_mult_vout >= v_uvlo:
        return {
            "plausible": True,
            "est_vout_passive_v": est_vout,
            "has_passive_rectifier": has_passive_rectifier,
            "has_voltage_multiplier": True,
            "mode": "passive_multiplier_ok",
            "reason": f"passive voltage multiplier charges C_stor to ~{best_mult_vout:.2f} V >= UVLO {v_uvlo:.2f} V",
        }
    if has_dc_rect_path and est_vout_rect >= v_uvlo:
        return {
            "plausible": True,
            "est_vout_passive_v": est_vout,
            "has_passive_rectifier": has_passive_rectifier,
            "has_voltage_multiplier": has_voltage_multiplier,
            "mode": "passive_fbr_ok",
            "reason": f"passive rectifier path charges C_stor to ~{est_vout_rect:.2f} V >= UVLO {v_uvlo:.2f} V",
        }
    if (not has_dc_rect_path) and (not has_voltage_multiplier):
        return {
            "plausible": False,
            "est_vout_passive_v": 0.0,
            "has_passive_rectifier": False,
            "has_voltage_multiplier": False,
            "mode": "rectifierless_open_switches",
            "reason": (f"no passive path from (pzp, pzn) to out while switches are locked out below "
                       f"UVLO {v_uvlo:.2f} V (back-to-back switches block both polarities; V(out)=0 V)"),
        }
    if has_passive_rectifier:
        return {
            "plausible": False,
            "est_vout_passive_v": est_vout,
            "has_passive_rectifier": True,
            "has_voltage_multiplier": has_voltage_multiplier,
            "mode": "fbr_sub_uvlo_low_voc",
            "reason": (f"passive rectifier stalls at ~{est_vout:.2f} V < UVLO {v_uvlo:.2f} V at Voc={voc:.2f} V; "
                       f"requires a passive voltage multiplier (Greinacher or CW2) to cold-start"),
        }
    return {
        "plausible": False,
        "est_vout_passive_v": est_vout,
        "has_passive_rectifier": False,
        "has_voltage_multiplier": has_voltage_multiplier,
        "mode": "dact_only_body_stall",
        "reason": (f"DACT active diodes are locked out below UVLO {v_uvlo:.2f} V and conduct only via parasitic "
                   f"DBODY (~0.54 V/diode), stalling at ~{est_vout:.2f} V < {v_uvlo:.2f} V; attach passive DSCH "
                   f"FBR/bypass or Greinacher/CW2 startup branch"),
    }
