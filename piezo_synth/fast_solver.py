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

from .evo_arena import Arena, p_fbr_star, piezo_params
from .evo_eval import p_ctrl as calc_p_ctrl
from .evo_genome import Genome, expand_phases, structure_problems
from .evo_netlist import RATING_TAU, RBLEED, RPZ, RSENSE, esr, oc_initial_state, phase_seconds, ramp_cycles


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
    win_on_time: float = 0.0
    total_on_time: float = 0.0
    n_pulses: int = 0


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
    n_cycles: int = 12,
    avg_cycles: int = 4,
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
    tramp = ramp_cycles(n_cycles, avg_cycles) * period
    t_rt_start = max(0.0, t0 - 30.0 * RATING_TAU)

    # ---- Build node table (ground '0' sits at index n_nodes with fixed voltage 0.0)
    node_names: List[str] = ["pzp", "pzn", "out"]
    seen_nodes = {"0", "pzp", "pzn", "out"}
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
    if a.cshunt_f > 0.0:
        for idx in range(user_node_count):
            cap_tuples.append((idx, gnd, a.cshunt_f))

    inductors: List[_IndSpec] = []
    diodes: List[_DiodeSpec] = []
    body_diodes: List[Tuple[int, int, int, float, float, int]] = []  # (d_idx, ia, ib, vf, gon, sw_bit)
    switches: List[Tuple[int, int, int]] = []  # (ia, ib, bit)
    sw_bit_by_id: Dict[str, int] = {}
    rated_pairs: List[Tuple[int, int]] = [(idx, gnd) for idx in range(user_node_count)]

    g_sw_on = 1.0 / max(tech.ron_ohm, 1e-3)
    g_sw_off = 1.0 / max(tech.roff_ohm, 1e6)
    g_body_on = 1.0 / 2.0

    for comp in g_exp.components:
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
            diodes.append(_DiodeSpec(
                ia=ia, ib=ib, vf=vf, gon=gon, goff=goff,
                has_zener=has_z, vz=vz, gz=gz, is_body=False, sw_bit=0,
            ))
            if ia != gnd and ib != gnd:
                rated_pairs.append((ia, ib))
        elif comp.type == "S":
            bit = 1 << len(switches)
            sw_bit_by_id[comp.id] = bit
            switches.append((ia, ib, bit))
            d_idx = len(diodes)
            diodes.append(_DiodeSpec(
                ia=ib, ib=ia, vf=0.65, gon=g_body_on, goff=g_sw_off,
                has_zener=False, vz=0.0, gz=0.0, is_body=True, sw_bit=bit,
            ))
            body_diodes.append((d_idx, ib, ia, 0.65, g_body_on, bit))
            if ia != gnd and ib != gnd:
                rated_pairs.append((ia, ib))

    uniq_rated = tuple(sorted({(ia, ib) if ib == gnd or ia < ib else (ib, ia) for ia, ib in rated_pairs}))
    n_rated = len(uniq_rated)
    u_rt = [0.0] * n_rated
    rt_initialized = False

    caps_t = tuple(cap_tuples)
    inds_t = tuple(inductors)
    diodes_t = tuple(diodes)
    switches_t = tuple(switches)
    body_diodes_t = tuple(body_diodes)
    n_inds = len(inds_t)
    n_diodes = len(diodes_t)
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

    inv_cache: Dict[tuple, np.ndarray] = {}
    dio_rhs_cache: Dict[Tuple[int, ...], np.ndarray] = {}

    def get_dio_rhs(modes_tup: Tuple[int, ...]) -> np.ndarray:
        vec = dio_rhs_cache.get(modes_tup)
        if vec is not None:
            return vec
        arr = np.zeros(n_nodes, dtype=np.float64)
        for kd in range(n_diodes):
            md = modes_tup[kd]
            if md == 1:
                d = diodes_t[kd]
                ioff = d.gon * d.vf
                if d.ia != gnd:
                    arr[d.ia] += ioff
                if d.ib != gnd:
                    arr[d.ib] -= ioff
            elif md == -1:
                d = diodes_t[kd]
                ioff = d.gz * d.vz
                if d.ia != gnd:
                    arr[d.ia] -= ioff
                if d.ib != gnd:
                    arr[d.ib] += ioff
        if len(dio_rhs_cache) > 96:
            dio_rhs_cache.clear()
        dio_rhs_cache[modes_tup] = arr
        return arr

    def get_a_inv(dt: float, alpha0: float, sw_mask: int, modes_tup: Tuple[int, ...]) -> np.ndarray:
        key = (round(dt * 1e13), round(alpha0 * 1e6), sw_mask, modes_tup)
        cached = inv_cache.get(key)
        if cached is not None:
            return cached

        M = G_base.copy()
        h2 = 0.5 * dt
        dm = pz_m + h2 * pz_c + (h2 * h2) * pz_k
        g_mech = (h2 * pz_alpha * pz_alpha) / dm
        stamp_g(M, idx_pzp, idx_pzn, g_mech)

        gc_scale = alpha0 / dt
        for c_ia, c_ib, c_v in caps_t:
            stamp_g(M, c_ia, c_ib, gc_scale * c_v)

        gl_num = dt / alpha0
        for ind in inds_t:
            stamp_g(M, ind.ia, ind.imid, gl_num / ind.l_val)

        for sia, sib, sbit in switches_t:
            stamp_g(M, sia, sib, g_sw_on if (sw_mask & sbit) else g_sw_off)

        for kd in range(n_diodes):
            d = diodes_t[kd]
            md = modes_tup[kd]
            gd = d.gon if md == 1 else (d.gz if md == -1 else d.goff)
            stamp_g(M, d.ia, d.ib, gd)

        A = M[:n_nodes, :n_nodes]
        try:
            A_inv = np.linalg.inv(A)
        except np.linalg.LinAlgError:
            A_inv = np.linalg.pinv(A + np.eye(n_nodes) * 1e-12)

        if len(inv_cache) > 96:
            inv_cache.clear()
        inv_cache[key] = A_inv
        return A_inv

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
        else:
            for c_ia, c_ib, c_v in caps_t:
                vc_n = v_curr[c_ia] - v_curr[c_ib]
                vc_nm1 = v_prev[c_ia] - v_prev[c_ib]
                ic_const = c_v * inv_dt * (alpha1 * vc_n + alpha2 * vc_nm1)
                rf[c_ia] -= ic_const
                rf[c_ib] += ic_const

        inv_a0 = 1.0 / alpha0
        for kl in range(n_inds):
            ind = inds_t[kl]
            il_const = -(alpha1 * i_ind_curr[kl] + alpha2 * i_ind_prev[kl]) * inv_a0
            rf[ind.ia] -= il_const
            rf[ind.imid] += il_const

        rhs_fixed_np[:] = rf[:n_nodes]

        # Fast path: iteration 0 check without allocating sets/lists when diode states hold
        A_inv = get_a_inv(dt, alpha0, sw_mask, modes_tup)
        v_np = A_inv @ (rhs_fixed_np + get_dio_rhs(modes_tup))
        v_list = v_np.tolist()
        v_list.append(0.0)

        changed = False
        for kd in range(n_diodes):
            d = diodes_t[kd]
            vd = v_list[d.ia] - v_list[d.ib]
            md = modes_tup[kd]
            if md == 0:
                if vd > d.vf + 1e-9 or (d.has_zener and vd < -d.vz - 1e-9):
                    changed = True
                    break
            elif md == 1:
                if vd < d.vf - 1e-13 or (d.has_zener and vd < -d.vz - 1e-9):
                    changed = True
                    break
            else:
                if vd > -d.vz + 1e-13 or vd > d.vf + 1e-9:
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
                for kd in range(n_diodes):
                    d = diodes_t[kd]
                    vd = v_list[d.ia] - v_list[d.ib]
                    md = cur_modes[kd]
                    target = md
                    viol = 0.0
                    if md == 0:
                        if vd > d.vf + 1e-9:
                            target = 1
                            viol = vd - d.vf
                        elif d.has_zener and vd < -d.vz - 1e-9:
                            target = -1
                            viol = (-d.vz) - vd
                    elif md == 1:
                        if d.has_zener and vd < -d.vz - 1e-9:
                            target = -1
                            viol = (-d.vz) - vd
                        elif vd < d.vf - 1e-13:
                            target = 0
                            viol = d.vf - vd
                    else:
                        if vd > d.vf + 1e-9:
                            target = 1
                            viol = vd - d.vf
                        elif vd > -d.vz + 1e-13:
                            target = 0
                            viol = vd - (-d.vz)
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
                A_inv = get_a_inv(dt, alpha0, sw_mask, modes_tup)
                v_np = A_inv @ (rhs_fixed_np + get_dio_rhs(modes_tup))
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

    # ---- Transient simulation loop
    t = 0.0
    dt_prev = 0.0
    force_bdf1 = True
    sw_mask = 0
    dt_coarse = period / 160.0
    post_sw_timer = 1.0

    pending_cutoff = False
    pending_cutoff_in_win = False
    i_ext_before_cut = [0.0] * n_inds
    v_node_before_cut = [0.0] * n_inds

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

    max_steps = max(40000, n_cycles * 2500)
    step_count = 0
    active_phases: List[_PhaseState] = []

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

        if pending_cutoff:
            dt = 0.1e-6
        elif active_phases:
            min_rem = 1.0
            min_dur = 1.0
            min_elapsed = 1.0
            for ph in active_phases:
                rem = ph.dur_s - ph.timer
                if rem < min_rem:
                    min_rem = rem
                if ph.dur_s < min_dur:
                    min_dur = ph.dur_s
                if ph.timer < min_elapsed:
                    min_elapsed = ph.timer
            if min_rem < 1e-9:
                min_rem = 1e-9
            if min_elapsed < 20e-6:
                cap = 0.25e-6 if n_inds > 0 else 0.38e-6
                div = 28.0 if n_inds > 0 else 12.0
            else:
                cap = 4.0e-6
                div = 24.0
            dt_target = min(min_dur / div, cap)
            if dt_target < 1e-8:
                dt_target = 1e-8
            k_rem = int(min_rem / dt_target + 0.5)
            if k_rem < 1:
                k_rem = 1
            dt = min_rem / k_rem
        else:
            if n_inds > 0 and post_sw_timer < 60e-6 and max(abs(x) for x in i_ind_curr) > 50e-6:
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

        v_next, x_next, v_m_next, i_ind_next, modes_next = solve_step(
            t, dt, dt_prev, (not force_bdf1), sw_mask, d_modes_tup
        )

        # Zero-current turn-off sub-step interpolation
        if active_phases and n_inds > 0:
            zc_frac = 2.0
            for ph in active_phases:
                if ph.until_kind == 1:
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
                dt = max(2e-9, dt * zc_frac)
                v_next, x_next, v_m_next, i_ind_next, modes_next = solve_step(
                    t, dt, dt_prev, False, sw_mask, d_modes_tup
                )

        t_next = t + dt
        in_win = (t >= t0 - 1e-13)

        open_blocked_ind = False
        if pending_cutoff:
            for kl in range(n_inds):
                ind = inds_t[kl]
                i_ext_after = (v_next[ind.imid] - v_next[ind.ib]) * ind.g_esr
                i_before = i_ext_before_cut[kl]
                if i_before * i_ext_after >= 0.0:
                    i_cut = max(0.0, abs(i_before) - abs(i_ext_after))
                else:
                    i_cut = abs(i_before)
                if i_cut > 25e-6:
                    v_ring = v_node_before_cut[kl] + i_cut * ind.z_coss
                    if pending_cutoff_in_win and v_ring > vring_est:
                        vring_est = v_ring
                if abs(i_before) > 1e-6 and abs(i_ext_after) < 0.05 * abs(i_before):
                    i_ind_next[kl] = 0.0
                    v_next[ind.imid] = v_next[ind.ia]
                    open_blocked_ind = True
            pending_cutoff = False
            pending_cutoff_in_win = False

        # Only track 1-us low-pass rated filters within 30*RATING_TAU of measurement window
        if t_next >= t_rt_start:
            if not rt_initialized:
                for kr in range(n_rated):
                    ria, rib = uniq_rated[kr]
                    u_rt[kr] = abs(v_curr[ria] - v_curr[rib])
                rt_initialized = True
            alpha_rt = 1.0 - exp_fn(-dt / RATING_TAU)
            cur_u_max = 0.0
            cur_raw_max = 0.0
            for kr in range(n_rated):
                ria, rib = uniq_rated[kr]
                qv = abs(v_next[ria] - v_next[rib])
                if open_blocked_ind and qv > 30.0:
                    qv = 30.0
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
                    il_now = i_ind_curr[ph.until_idx]
                    if (ph.zp and il_now <= 1e-9) or (ph.zn and il_now >= -1e-9):
                        stop = True
                    else:
                        if il_now > 5e-6:
                            ph.zp = True
                        if il_now < -5e-6:
                            ph.zn = True
                elif not stop and ph.until_kind == 2:
                    if ph.timer > 2.0 * det_delay and dets_t[ph.until_idx].out:
                        stop = True

                if stop:
                    ph.active = False
                    ph.armed = False
                    ph.timer = 0.0
                    ph.zp = False
                    ph.zn = False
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
                            if ph.until_kind == 1:
                                il_init = i_ind_curr[ph.until_idx]
                                ph.zp = il_init > 5e-6
                                ph.zn = il_init < -5e-6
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
                            if ph.until_kind == 1:
                                il_init = i_ind_curr[ph.until_idx]
                                ph.zp = il_init > 5e-6
                                ph.zn = il_init < -5e-6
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
                    ind = inds_t[kl]
                    i_ext_before_cut[kl] = (v_curr[ind.imid] - v_curr[ind.ib]) * ind.g_esr
                    v_node_before_cut[kl] = max(abs(v_curr[ind.ia]), abs(v_curr[ind.ib]))
                pending_cutoff = True
                pending_cutoff_in_win = (t_next >= t0 - 1e-12)

            force_bdf1 = (new_sw_mask != sw_mask) or modes_changed or open_blocked_ind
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
        if ph.n_unique_sw > 0 and ph.win_on_time > 0.0:
            if ph.until_kind == 0:
                eff_dur = ph.dur_s
            else:
                eff_dur = (ph.total_on_time / ph.n_pulses) if ph.n_pulses > 0 else ph.dur_s
                eff_dur = max(eff_dur, 1e-8)
            nflip_win += ph.n_unique_sw * (ph.win_on_time / eff_dur)
    nflip_per_period = nflip_win / avg_cycles

    pc = calc_p_ctrl(g, a, nflip_per_period)
    g_net = (p_out - pc) / pfbr
    if p_out <= 0.0:
        g_net = min(0.0, g_net)

    denom_bd = max(e_port, e_dbody_open + max(e_out, 0.0), 1e-15)
    body_diode_loss_frac = min(1.0, max(0.0, e_dbody_open / denom_bd))

    feasible = bool(math.isfinite(vmax_abs) and math.isfinite(g_net) and vmax_abs <= a.v_rating)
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
    n_cycles: int = 12,
    avg_cycles: int = 4,
) -> FastEvalResult:
    """Sweep V_rect (4 default points + peak refinement) and return the best feasible operating point."""
    t_wall0 = time.perf_counter()
    lo, hi = a.vrect_range
    vr = a.v_rating

    if vrects is not None:
        grid = [float(v) for v in vrects]
        allow_refine = False
    else:
        raw_grid = [0.2 * vr, 0.45 * vr, 0.7 * vr, 0.9 * vr]
        grid = []
        for v in raw_grid:
            vc = round(min(max(v, lo), hi), 6)
            if all(abs(vc - x) > 1e-4 for x in grid):
                grid.append(vc)
        allow_refine = True

    pts: Dict[float, FastPointResult] = {}
    for v in grid:
        r = fast_point(g, a, v, n_cycles=n_cycles, avg_cycles=avg_cycles)
        pts[v] = r
        if not r.ok:
            elapsed = (time.perf_counter() - t_wall0) * 1000.0
            return FastEvalResult(
                ok=False, feasible=False, g_net=0.0, p_out=0.0, p_ctrl=0.0, vrect=v,
                port_vs_fbr=0.0, vmax_abs=0.0, vring_est=0.0, nflip_per_period=0.0,
                tried=[], elapsed_ms=elapsed, warnings=list(r.warnings),
                diagnosis=f"[{g.name}] SIMULATION ERROR: {r.error}", error=r.error,
            )

    if allow_refine:
        feas = sorted((p.vrect, p.g_net) for p in pts.values() if p.feasible)
        cand: Optional[float] = None
        if feas:
            best_x, _ = max(feas, key=lambda t: t[1])
            xs = sorted(pts.keys())
            idx = xs.index(best_x)
            xl = xs[idx - 1] if idx > 0 else lo
            xr = xs[idx + 1] if idx + 1 < len(xs) else hi
            if xr in pts and not pts[xr].feasible:
                cand = 0.5 * (best_x + xr)
            elif xl in pts and not pts[xl].feasible:
                cand = 0.5 * (best_x + xl)
            elif len(feas) >= 3:
                near = sorted(feas, key=lambda t: abs(t[0] - best_x))[:3]
                v_vert = _vertex_vrect(near)
                if v_vert is not None:
                    cand = min(max(v_vert, xl), xr)
        else:
            if all(abs(lo - x) > 0.05 for x in pts):
                cand = lo

        if cand is not None:
            vc = round(min(max(cand, lo), hi), 6)
            if all(abs(vc - x) > 0.03 for x in pts):
                r_ref = fast_point(g, a, vc, n_cycles=n_cycles, avg_cycles=avg_cycles)
                if r_ref.ok:
                    pts[vc] = r_ref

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

    least_bad = min(pts.values(), key=lambda p: p.vmax_abs)
    tried_all = sorted((p.vrect, p.g_net) for p in pts.values())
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
