"""Four-specialist agentic synthesis team for Paper-2 piezoelectric energy-harvesting circuits.

Specialists:
  1. power_stage       (PowerStageArchitect): resonant LC, switched-capacitor, multi-shot extraction &
                       inversion stages, body-diode blocking, 5 V BCD rating, and k^2*Qm damping.
  2. timing_control    (TimingControlArchitect): behavioral IC comparators, hysteresis anti-chatter,
                       ZCS turn-off (until="zcs:<Lid>"), detector turn-off, phase chaining & bursts.
  3. coldstart_startup (ColdStartArchitect): self-powered 0 V cold-start, UVLO handoff, and passive
                       rectifier / charge-pump branches (4x DSCH FBR, 2x DSCH bypass, Greinacher, CW2),
                       plus deterministic programmatic grafting (`attach_coldstart_candidates`).
  4. ledger_critic     (LedgerPhysicsCritic): Phase-1 cold-start + Phase-2 energy-ledger bottleneck
                       classifier, per-child physics critic, and dynamic island-to-specialist router.
"""
from __future__ import annotations

import copy
import json
from typing import Dict, List, Optional, Tuple

from .circuit import Component
from .evo_arena import Arena
from .evo_genome import Genome, genome_hash, hardware, parse_genome, validate_genome
from .evo_prompts import OPERATORS, _OP_TEXT, _arena_text, _entry_text, _schema_text, _values, direction_text
from .spec import LIMITS

SPECIALISTS = ("power_stage", "timing_control", "coldstart_startup", "ledger_critic")
GENERATOR_SPECIALISTS = ("power_stage", "timing_control", "coldstart_startup")
PARETO_TARGETS = ("peak_gain", "low_hw_cost", "wide_vrect", "coldstart_rescue")
BOTTLENECKS = (
    "coldstart_lockout",
    "dact_body_stall",
    "low_voc_sub_uvlo",
    "rating_5v_cliff",
    "coss_ringing_no_zcs",
    "lesr_i2r_dominant",
    "detector_chatter",
    "narrow_vrect_window",
)

_PARETO_TARGET_TEXT = {
    "peak_gain": "PARETO TARGET: PEAK NET GAIN (G_net). Maximize steady-state G = (P_out - P_ctrl) / P_FBR* "
                 "inside the arena's hardware class while satisfying cold-start and the 5 V rating.",
    "low_hw_cost": "PARETO TARGET: LOW HARDWARE COST (Pareto-A). Achieve the highest G_net with minimal switches, "
                   "inductance, flying capacitance, active/passive diodes, comparators, and phases.",
    "wide_vrect": "PARETO TARGET: WIDE V_rect OPERATING ENVELOPE (Pareto-B). Maximize harvested gain across the "
                  "entire V_rect range [0.45 V .. 4.50 V] (both low-V and high-V bands) without hitting 5 V.",
    "coldstart_rescue": "PARETO TARGET: COLD-START RESCUE. Convert high-G non-starting parents into self-starting "
                        "designs that reliably cross UVLO from V(out)=0 V within t_uvlo_max while preserving G_net.",
}


def _coldstart_brief(a: Arena, require_coldstart: bool) -> str:
    cs = getattr(a, "coldstart", None)
    if not require_coldstart and cs is None:
        return ""
    v_on = cs.v_uvlo_on if cs is not None else 1.2
    v_off = cs.v_uvlo_off if cs is not None else 1.0
    v_tgt = cs.v_target if cs is not None else 1.5
    c_st = cs.c_stor_f if cs is not None else 1.0e-6
    t_max = cs.t_uvlo_max_s if cs is not None else 0.4
    sub_uvlo = (
        f" SUB-UVLO WARNING: Voc = {a.voc_v:g} V <= {v_on:g} V UVLO, so a plain 4x DSCH bridge stalls below "
        f"UVLO; a passive voltage multiplier (Greinacher doubler or push-pull CW2 charge pump with a passive "
        f"DSCH ground clamp D(0->pzn) rather than a high-value bleed resistor) is required."
        if a.voc_v <= v_on + 0.2
        else ""
    )
    return (
        f"\nTWO-PHASE COLD-START REQUIREMENT (ACTIVE): Before steady-state evaluation, every circuit is tested "
        f"from V(out)=0 V with harness C_stor = {c_st * 1e6:g} uF, UVLO release at {v_on:g} V (lockout {v_off:g} V), "
        f"and post-UVLO takeover target {v_tgt:g} V within {t_max:g} s. Below {v_on:g} V, all switches are open, "
        f"all comparators/phases are in POR reset, and every DACT active diode falls back to its parasitic PN body "
        f"diode (~0.54 V drop -> 2*VF ~ 1.07 V, stalling below {v_on:g} V at Voc={a.voc_v:g} V). Passive DSCH/DSI "
        f"diodes and passive capacitors operate from 0 V.{sub_uvlo}"
    )


def _fresh_id(used_lower: set, prefix: str) -> str:
    k = 1
    while True:
        cand = f"{prefix}{k}"
        if len(cand) <= 8 and cand.lower() not in used_lower:
            used_lower.add(cand.lower())
            return cand
        k += 1


def _fresh_node(used_lower: set, prefix: str = "cs") -> str:
    k = 1
    while True:
        cand = f"{prefix}{k}"
        if len(cand) <= 12 and cand.lower() not in used_lower:
            used_lower.add(cand.lower())
            return cand
        k += 1


def _has_passive_diode(g: Genome, a: str, b: str, model: str = "DSCH") -> bool:
    return any(x.type == "D" and x.model == model and x.nodes == (a, b) for x in g.components)


def _has_resistive_pzn_ground(g: Genome) -> bool:
    for x in g.components:
        if x.type == "R" and set(x.nodes) == {"pzn", "0"} and (x.value or 0.0) <= 1.0e6:
            return True
    return False


def _has_pzn_ground_return(g: Genome) -> bool:
    if _has_resistive_pzn_ground(g):
        return True
    return any(x.type == "D" and x.model != "DACT" and x.nodes == ("0", "pzn") for x in g.components)


def _append_pzn_return(extra: List[Component], ids: set, g: Genome, hw: dict, lim, added_pass_diodes: int) -> None:
    """Attach a zero-bleed passive Schottky ground clamp D(0->pzn, DSCH) when pzn lacks a passive ground return.

    Falls back to R(pzn, 0, 10 kOhm) only when adding D(0->pzn, DSCH) would exceed `lim.n_pass_diode`.
    """
    if _has_pzn_ground_return(g):
        return
    can_add_diode = lim is None or (hw["n_pass_diode"] + added_pass_diodes + 1 <= lim.n_pass_diode)
    if can_add_diode:
        extra.append(Component(_fresh_id(ids, "D"), "D", ("0", "pzn"), model="DSCH"))
    else:
        extra.append(Component(_fresh_id(ids, "R"), "R", ("pzn", "0"), value=10e3))


def _used_sets(g: Genome) -> Tuple[set, set]:
    ids = {x.id.lower() for x in g.components} | {d.id.lower() for d in g.detectors} | {ph.id.lower() for ph in g.phases}
    nodes = {"0", "pzp", "pzn", "out"} | {n.lower() for x in g.components for n in x.nodes}
    return ids, nodes


def _clone_with(g: Genome, tag: str, extra: List[Component], note: str) -> Genome:
    g2 = copy.deepcopy(g)
    g2.name = f"{g.name[:60]}+{tag}"
    g2.components.extend(extra)
    g2.notes = (f"{g.notes} | {note}").strip(" |")
    return g2


def attach_coldstart_candidates(g: Genome, a: Arena) -> List[Tuple[str, Genome]]:
    """Build deterministic in-class passive cold-start graft variants of `g`.

    Generates up to six standard startup motifs (`cs_fbr_dsch`, `cs_bypass_2d`, `cs_grein_30n`,
    `cs_greinacher_1c`, `cs_cw2_30n`, `cs_cw2_3c`), filters strictly by `not validate_genome(g_cs, a.limits)`,
    and drops any variant isomorphic to `g` or duplicate in `(structure, c_flying_f)`. Floating-bridge topologies
    receive a zero-bleed passive `D("0", "pzn", "DSCH")` return clamp (not a 100 kOhm resistor) and push-pull
    `("pzp", "pzn")` CW2 coupling so sub-UVLO cold-start succeeds without choking AC piezo swing.
    """
    hw = hardware(g)
    lim = a.limits
    rem_c = max(0.0, lim.c_flying_f - hw["c_flying_f"]) if lim is not None else 400e-9
    c_min, c_max = LIMITS["C"]
    base_h = genome_hash(g)
    grounded_pzn = _has_resistive_pzn_ground(g)

    builders: Dict[str, Optional[Genome]] = {}

    # 1. cs_fbr_dsch: passive 4x DSCH full-bridge across (pzp, pzn, 0, out)
    ids, _ = _used_sets(g)
    fbr_edges = [("pzp", "out"), ("pzn", "out"), ("0", "pzp"), ("0", "pzn")]
    extra_fbr = [Component(_fresh_id(ids, "D"), "D", e, model="DSCH")
                 for e in fbr_edges if not _has_passive_diode(g, e[0], e[1], "DSCH")]
    builders["cs_fbr_dsch"] = (
        _clone_with(g, "cs_fbr", extra_fbr, "attached passive 4x DSCH cold-start FBR")
        if extra_fbr else None
    )

    # 2. cs_bypass_2d: 2x DSCH parallel bypass on high-side (or low-side if high-side already has DSCH)
    ids, _ = _used_sets(g)
    hi_edges = [("pzp", "out"), ("pzn", "out")]
    lo_edges = [("0", "pzp"), ("0", "pzn")]
    hi_missing = [e for e in hi_edges if not _has_passive_diode(g, e[0], e[1], "DSCH")]
    lo_missing = [e for e in lo_edges if not _has_passive_diode(g, e[0], e[1], "DSCH")]
    chosen_bypass = hi_missing if hi_missing else lo_missing
    extra_byp = [Component(_fresh_id(ids, "D"), "D", e, model="DSCH") for e in chosen_bypass]
    builders["cs_bypass_2d"] = (
        _clone_with(g, "cs_byp2", extra_byp, "attached 2x DSCH cold-start bypass across active bridge")
        if extra_byp else None
    )

    # 3. 1-cap Greinacher passive voltage doublers: low-loading 30 nF (`cs_grein_30n`) and 100 nF (`cs_greinacher_1c`)
    for tag, short_tag, cap_target in (
        ("cs_grein_30n", "cs_gr30n", 30e-9),
        ("cs_greinacher_1c", "cs_grein", 100e-9),
    ):
        c_g = min(cap_target, c_max, 0.9 * rem_c)
        if c_g >= c_min:
            ids, nodes = _used_sets(g)
            n1 = _fresh_node(nodes, "cs")
            extra_gr = [
                Component(_fresh_id(ids, "C"), "C", ("pzp", n1), value=c_g),
                Component(_fresh_id(ids, "D"), "D", ("0", n1), model="DSCH"),
                Component(_fresh_id(ids, "D"), "D", (n1, "out"), model="DSCH"),
            ]
            _append_pzn_return(extra_gr, ids, g, hw, lim, added_pass_diodes=2)
            builders[tag] = _clone_with(
                g, short_tag, extra_gr, f"attached 1-cap ({c_g * 1e9:.3g} nF) Greinacher passive cold-start doubler"
            )
        else:
            builders[tag] = None

    # 4. 3-cap 2-stage Cockcroft-Walton multipliers: 30 nF (`cs_cw2_30n`) and 100 nF (`cs_cw2_3c`)
    # Real LTspice on Voc=1.0 V shows 30 nF crosses 1.2 V UVLO at t=0.389 s <= 0.40 s while preserving 3x higher G
    # than 100 nF (e.g. ext-zcs-p-sshi G=4.358 unsized vs 1.454 at 100 nF, whereas 15 nF stalls at 1.135 V).
    cw_ref = "0" if grounded_pzn else "pzn"
    for tag, short_tag, cap_target in (
        ("cs_cw2_30n", "cs_cw30n", 30e-9),
        ("cs_cw2_3c", "cs_cw2", 100e-9),
    ):
        c_cw = min(cap_target, c_max, 0.9 * rem_c / 3.0)
        if c_cw >= c_min:
            ids, nodes = _used_sets(g)
            n1 = _fresh_node(nodes, "cs")
            n2 = _fresh_node(nodes, "cs")
            n3 = _fresh_node(nodes, "cs")
            extra_cw = [
                Component(_fresh_id(ids, "C"), "C", ("pzp", n1), value=c_cw),
                Component(_fresh_id(ids, "C"), "C", (n2, cw_ref), value=c_cw),
                Component(_fresh_id(ids, "C"), "C", ("pzp", n3), value=c_cw),
                Component(_fresh_id(ids, "D"), "D", ("0", n1), model="DSCH"),
                Component(_fresh_id(ids, "D"), "D", (n1, n2), model="DSCH"),
                Component(_fresh_id(ids, "D"), "D", (n2, n3), model="DSCH"),
                Component(_fresh_id(ids, "D"), "D", (n3, "out"), model="DSCH"),
            ]
            _append_pzn_return(extra_cw, ids, g, hw, lim, added_pass_diodes=4)
            builders[tag] = _clone_with(
                g, short_tag, extra_cw,
                f"attached 3-cap ({c_cw * 1e9:.3g} nF) 2-stage Cockcroft-Walton passive cold-start multiplier",
            )
        else:
            builders[tag] = None

    cs_cfg = getattr(a, "coldstart", None)
    v_uvlo = cs_cfg.v_uvlo_on if cs_cfg is not None else 1.2
    low_voc = a.voc_v <= v_uvlo + 0.2
    order = (
        ("cs_grein_30n", "cs_greinacher_1c", "cs_cw2_30n", "cs_cw2_3c", "cs_fbr_dsch", "cs_bypass_2d")
        if low_voc
        else ("cs_bypass_2d", "cs_fbr_dsch", "cs_grein_30n", "cs_greinacher_1c", "cs_cw2_30n", "cs_cw2_3c")
    )

    out: List[Tuple[str, Genome]] = []
    seen = set()
    for tag in order:
        cand = builders.get(tag)
        if cand is None:
            continue
        if validate_genome(cand, lim):
            continue
        h = genome_hash(cand)
        if h == base_h:
            continue
        dedup_key = (h, round(hardware(cand)["c_flying_f"], 12))
        if dedup_key in seen:
            continue
        seen.add(dedup_key)
        out.append((tag, cand))
    return out


# ---------------------------------------------------------------- bottleneck classifier

def classify_bottlenecks(entry: dict, a: Arena) -> List[str]:
    """Deterministically classify physics, cold-start, rating, and Pareto bottlenecks for one entry."""
    tags: List[str] = []
    hw = entry.get("hardware") or {}
    if not hw and isinstance(entry.get("genome"), dict):
        try:
            hw = hardware(parse_genome(entry["genome"]))
        except Exception:
            hw = {}
    losses = entry.get("losses") or {}
    err = str(entry.get("error") or "").lower()
    diag = str(entry.get("diagnosis") or "").lower()
    cs = entry.get("coldstart")
    au = entry.get("audit") or {}
    pb = entry.get("pareto_b") or {}
    g_net = entry.get("g_net")
    vrect = entry.get("vrect")
    cs_cfg = getattr(a, "coldstart", None)
    v_uvlo = cs_cfg.v_uvlo_on if cs_cfg is not None else 1.2

    if isinstance(cs, dict) and not cs.get("passed", True):
        tags.append("coldstart_lockout")
        fmode = str(cs.get("fast_mode") or "")
        vout_max = cs.get("vout_max")
        if vout_max is None:
            vout_max = cs.get("vout_end")
        n_act = hw.get("n_act", 0)
        n_pass = hw.get("n_pass_diode", 0)
        n_cap = hw.get("n_cap", 0)
        if fmode == "dact_only_body_stall" or (
            n_act > 0 and n_pass == 0 and isinstance(vout_max, (int, float)) and 0.2 < vout_max < v_uvlo
        ):
            tags.append("dact_body_stall")
        if fmode == "fbr_sub_uvlo_low_voc" or (
            a.voc_v <= v_uvlo + 0.25 and not (n_cap >= 1 and n_pass >= 2)
        ):
            tags.append("low_voc_sub_uvlo")

    vmax_au = au.get("vmax_abs")
    if (
        "rating" in err or "vmax" in err or "5 v" in err
        or (isinstance(vmax_au, (int, float)) and vmax_au > a.v_rating)
        or (isinstance(vrect, (int, float)) and vrect >= a.v_rating - 0.65
            and isinstance(g_net, (int, float)) and g_net > 3.0)
    ):
        tags.append("rating_5v_cliff")

    genome = entry.get("genome") or {}
    phases = genome.get("phases") or [] if isinstance(genome, dict) else []
    has_zcs = any(isinstance(p, dict) and str(p.get("until") or "").startswith("zcs:") for p in phases)
    if hw.get("n_ind", 0) > 0 and hw.get("n_switch", 0) > 0 and not has_zcs:
        e_sw = losses.get("e_sw", 0.0) or 0.0
        if "rating_5v_cliff" in tags or "ring" in err or "ring" in diag or e_sw > 0.12:
            tags.append("coss_ringing_no_zcs")

    if (losses.get("e_lesr", 0.0) or 0.0) >= 0.15:
        tags.append("lesr_i2r_dominant")

    sw_cyc = entry.get("switch_ons_per_cycle")
    n_sw = max(1, hw.get("n_switch", 0))
    n_ph = max(1, hw.get("n_phase", 0))
    if "chatter" in err or "chatter" in diag or (
        isinstance(sw_cyc, (int, float)) and sw_cyc > max(8.0, 2.5 * n_sw * max(1.0, n_ph / 2.0))
    ):
        tags.append("detector_chatter")

    if isinstance(pb, dict) and pb:
        n_feas = pb.get("n_feasible")
        g_pk = pb.get("g_peak") or 0.0
        g_wv = pb.get("g_wide_v") or 0.0
        if (isinstance(n_feas, int) and n_feas <= 2) or (g_pk > 0 and g_wv / g_pk < 0.35):
            tags.append("narrow_vrect_window")

    return list(dict.fromkeys(tags))


# ---------------------------------------------------------------- specialist personas & prompts

def _open_ic_note(a: Arena) -> str:
    if a.limits is None or a.limits.n_switch < 32:
        return ""
    return (
        f"\n- PHYSICS-BOUNDED ON-CHIP SILICON REGIME (up to {a.limits.n_switch} MOSFET switches, "
        f"{a.limits.n_phase} phases, {a.limits.n_act} DACT): grow silicon complexity INCREMENTALLY via hill-climbing "
        f"(e.g. 4 -> 8 -> 16 -> 32+ switches) only when added stages out-earn their real SPICE Qg + Coss + Ron + "
        f"P_det + P_timer losses. Parameterize multi-step/multi-shot switching via \"repeat\" + \"gap\" pulse trains "
        f"and \"until\": \"zcs:<Lid>\" zero-current turn-off rather than dozens of independent free-running \"abs\" "
        f"timers so 200-eval CMA-ES sizing converges sharply."
    )


def _power_stage_persona(a: Arena) -> str:
    ind_note = (
        "This arena is INDUCTORLESS (l_total_h = 0): focus exclusively on switched-capacitor charge-flipping "
        "architectures (SSHC, multi-phase FCR, split-capacitor / hybrid charge-pump bridges)."
        if a.limits.l_total_h <= 0
        else f"Inductor budget is {a.limits.l_total_h * 1e6:g} uH ({a.limits.n_ind} inductor(s)); "
             f"explore P-SSHI, S-SSHI, SECE/OSECE/SICE, Hybrid-SSHI-SC, Energy-Investing, and BMRR mechanisms."
    )
    k2_note = (
        f"STRONG ELECTROMECHANICAL COUPLING (k2*Qm = {a.k2 * a.qm:.2f}): excessive flip voltage over-damps the "
        f"beam; balance electrical damping against available mechanical power F^2/(8c)."
        if a.k2 * a.qm >= 0.5
        else f"Weak coupling (k2*Qm = {a.k2 * a.qm:.3g}): current-source-like excitation; maximize flip efficiency "
             f"and stay inside the {a.v_rating:g} V BCD rating."
    )
    return (
        "You are PowerStageArchitect (Specialist 1 of 4 in an analog power-harvesting design team): a principal "
        "power-electronics circuit architect specializing in resonant LC, switched-capacitor, and multi-shot "
        "charge-extraction & voltage-inversion power stages.\n"
        f"- {ind_note}\n"
        f"- {k2_note}\n"
        "- Respect NMOS body-diode physics: use back-to-back switches S1[x, m], S2[y, m] sharing source node m "
        "whenever bidirectional blocking is needed, or passive blocking diodes where appropriate.\n"
        "- Stay strictly inside the arena's hardware class and 5 V BCD rating."
        + _open_ic_note(a)
    )


def _timing_control_persona(a: Arena) -> str:
    return (
        "You are TimingControlArchitect (Specialist 2 of 4 in an analog power-harvesting design team): a principal "
        "mixed-signal IC control architect specializing in behavioral switching programs, comparator sensing, and "
        "zero-current / multi-phase timing.\n"
        "- Use \"until\": \"zcs:<Lid>\" on inductive flip/extraction phases to open switches at zero inductor "
        "current, eliminating C_oss cut-off voltage ringing above 5 V without hand-tuned narrow timing corridors.\n"
        "- Use \"until\": \"det:<Zid>\" for voltage-threshold termination (e.g. MPP tracking / partial extraction), "
        "\"end:<Fid>\" phase chaining for multi-step bias-flip / pre-charge / SSHC sequences, and \"repeat\" + \"gap\" "
        "pulse bursts when n_phase allows.\n"
        "- Tune comparator sensing nodes and \"hyst\" to eliminate detector chatter (excess switch_ons_per_cycle) "
        "without latching across low-drop conducting active diodes.\n"
        f"- Minimize P_ctrl: every detector and ZCS costs {a.tech.p_det_w * 1e9:.3g} nW, every timer costs "
        f"{a.tech.p_timer_w * 1e9:.3g} nW, and each switch-on burns gate charge."
        + _open_ic_note(a)
    )


def _coldstart_persona(a: Arena) -> str:
    cs = getattr(a, "coldstart", None)
    v_on = cs.v_uvlo_on if cs is not None else 1.2
    low_v_hint = (
        f"CRITICAL LOW-Voc REGIME (Voc = {a.voc_v:g} V < {v_on:g} V UVLO): a plain 4x DSCH full bridge stalls "
        f"near {max(0.0, a.voc_v - 0.29):.2f} V < {v_on:g} V. You MUST co-synthesize a passive voltage-multiplying "
        f"cold-start branch (1-cap Greinacher doubler on single-ended stages, or push-pull 3-cap 2-stage "
        f"Cockcroft-Walton C1(pzp,cs1)-C2(pzn,cs2)-C3(pzp,cs3) with a passive DSCH ground clamp D(0->pzn) on "
        f"floating bridges — never a 100 kOhm pzn->0 bleed resistor!) that boosts V(out) above {v_on:g} V from 0 V!"
        if a.voc_v <= v_on + 0.2
        else f"At Voc = {a.voc_v:g} V vs UVLO = {v_on:g} V, a 4x DACT bridge stalls near ~1.0 V on its parasitic "
             f"DBODY diodes, and rectifier-less switches stall at 0.0 V. Co-synthesize a passive startup/handoff "
             f"branch (4x DSCH FBR, 2x DSCH parallel bypass across DACT, low-loading 15 nF Greinacher, or push-pull "
             f"CW2 with passive D(0->pzn, DSCH) clamp) inside a.limits while minimizing steady-state loading."
    )
    return (
        "You are ColdStartArchitect (Specialist 3 of 4 in an analog power-harvesting design team): a principal "
        "self-powered PMIC startup architect specializing in 0 V cold-start, UVLO handoff, and passive charge pumps.\n"
        f"- {low_v_hint}\n"
        "- Preserve the parent's high-gain active power stage and timing program after UVLO release while ensuring "
        "passive diodes/capacitors automatically yield to active low-drop paths once V(out) >= v_uvlo_on.\n"
        "- Never add dummy >= 5 MOhm resistors (use R <= 1 MOhm for any charge-pump ground return) and never "
        "exceed the arena's n_cap, c_flying_f, or n_pass_diode class limits."
    )


def _ledger_critic_persona(a: Arena) -> str:
    return (
        "You are LedgerPhysicsCritic (Specialist 4 of 4 in an analog power-harvesting design team): a quantitative "
        "circuit-physics critic, energy-ledger diagnostician, and dynamic island router.\n"
        "- Diagnose EVERY evaluated circuit quantitatively from its Phase-1 cold-start status (t_uvlo, vout_max, "
        "vmax_cs), Phase-2 energy ledger (e_out, e_sw, e_lesr, e_diode, e_res, e_cap_delta), port_vs_fbr, "
        "switch_ons_per_cycle, P_ctrl, and Pareto-A/B metrics.\n"
        "- Classify exact failure/loss bottlenecks from: " + ", ".join(BOTTLENECKS) + ".\n"
        "- Route islands dynamically across the three generator specialists (power_stage, timing_control, "
        "coldstart_startup) and Pareto targets (peak_gain, low_hw_cost, wide_vrect, coldstart_rescue) so high-G "
        "non-starters are rescued by coldstart_startup while other islands push peak G, low cost, and wide V_rect."
    )


def specialist_messages(
    specialist: str,
    op: str,
    a: Arena,
    parents: List[dict],
    directive: str,
    n_children: int,
    history: List[dict],
    human: dict,
    pareto_target: str = "peak_gain",
    tabu_motifs: Optional[List[str]] = None,
    require_coldstart: bool = False,
) -> List[dict]:
    """Build specialist-tailored operator messages for one of the 3 generator specialists."""
    if specialist not in GENERATOR_SPECIALISTS:
        raise ValueError(f"unknown generator specialist {specialist!r}; known: {', '.join(GENERATOR_SPECIALISTS)}")
    if op not in _OP_TEXT:
        raise ValueError(f"unknown operator {op!r}; known: {', '.join(OPERATORS)}")
    persona = {
        "power_stage": _power_stage_persona,
        "timing_control": _timing_control_persona,
        "coldstart_startup": _coldstart_persona,
    }[specialist](a)
    system = (
        f"{persona}\n\n"
        + _arena_text(a, human)
        + _coldstart_brief(a, require_coldstart)
        + "\n\n"
        + _schema_text(a, human)
    )
    hist = "\n".join(
        f"- {h.get('name')} ({h.get('op', '?')})"
        + (f" [{h['motif']}]" if h.get("motif") else "")
        + f": G = {h.get('g_net')}"
        + (f", {h['note']}" if h.get("note") else "")
        for h in history[-40:]
    ) or "- (none yet)"
    tabu_txt = ""
    if tabu_motifs:
        lines = "\n".join(f"- {m}" for m in tabu_motifs)
        tabu_txt = (
            "TABU STRUCTURAL MOTIFS (already evaluated — proposing any isomorphic or "
            "series/parallel-bloated version of these is automatically rejected):\n"
            f"{lines}\n\n"
        )
    pt_txt = _PARETO_TARGET_TEXT.get(pareto_target, _PARETO_TARGET_TEXT["peak_gain"])
    user = (
        f"SPECIALIST ROLE: {specialist}\n"
        f"{pt_txt}\n"
        f"OPERATOR: {_OP_TEXT[op]}\n\n"
        f"RESEARCH DIRECTION for this island (from LedgerPhysicsCritic):\n{directive or '(none: use your judgment)'}\n\n"
        f"PARENTS ({len(parents)}), with scores, cold-start status, energy losses, and bottleneck diagnoses:\n"
        + ("\n".join(_entry_text(p) for p in parents) or "(none)")
        + "\n\n"
        f"RECENTLY TRIED in this run (avoid repeating what failed):\n{hist}\n\n"
        f"{tabu_txt}"
        f"Return exactly {n_children} children as one JSON object {{\"children\": [genome, ...]}} in a ```json "
        f"block. In each child's \"notes\", state the specialist mechanism, cold-start path (if applicable), and "
        f"energy argument. Children must differ from each other and from the parents in structure or program."
    )
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


def critic_analyse_messages(
    a: Arena,
    entries: List[dict],
    human: dict,
    require_coldstart: bool = False,
) -> List[dict]:
    """Build LedgerPhysicsCritic per-batch energy-ledger + cold-start diagnosis prompt."""
    enriched = []
    for e in entries:
        item = dict(e)
        if not item.get("bottlenecks"):
            item["bottlenecks"] = classify_bottlenecks(item, a)
        enriched.append(item)
    system = (
        _ledger_critic_persona(a)
        + "\n\n"
        + _arena_text(a, human)
        + _coldstart_brief(a, require_coldstart)
    )
    user = (
        "EVALUATED CIRCUITS (with pre-classified physics bottlenecks):\n"
        + "\n".join(_entry_text(e) for e in enriched)
        + "\n\nReply with one JSON object in a ```json block:\n"
        "{\"diagnoses\": [{\"name\": str, \"bottlenecks\": [str], \"diagnosis\": str, \"lever\": str, "
        "\"recommended_specialist\": \"power_stage\"|\"timing_control\"|\"coldstart_startup\"}], "
        "\"lessons\": [short general physics lessons learned from this batch]}."
    )
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


def critic_route_messages(
    a: Arena,
    archive_top: List[dict],
    coldstart_pending: List[dict],
    human: dict,
    notebook: List[str],
    n_islands: int,
    require_coldstart: bool = False,
) -> List[dict]:
    """Build LedgerPhysicsCritic dynamic island-routing & research-direction prompt."""
    system = (
        _ledger_critic_persona(a)
        + "\nDo not name a published circuit as the thing to build (no 'copy paper X'); describe physical "
        "mechanisms instead.\n\n"
        + _arena_text(a, human)
        + _coldstart_brief(a, require_coldstart)
    )
    notes = "\n".join(f"- {n}" for n in notebook) or "- (empty)"
    cs_block = ""
    if require_coldstart or coldstart_pending:
        cs_block = (
            f"\nHIGH-GAIN CIRCUITS PENDING COLD-START RESCUE ({len(coldstart_pending)}):\n"
            + ("\n".join(_entry_text(e) for e in coldstart_pending) or "(none yet)")
            + "\n"
        )
    user = (
        f"LAB NOTEBOOK (lessons so far):\n{notes}\n\n"
        f"BEST AUDITED CIRCUITS IN THE ARCHIVE:\n"
        + ("\n".join(_entry_text(e) for e in archive_top) or "(none yet)")
        + cs_block
        + f"\nWrite {n_islands} island directions, one per island, as one JSON object in a ```json block:\n"
        f"{{\"directions\": [{{\"specialist\": \"power_stage\"|\"timing_control\"|\"coldstart_startup\", "
        f"\"pareto_target\": \"peak_gain\"|\"low_hw_cost\"|\"wide_vrect\"|\"coldstart_rescue\", "
        f"\"hypothesis\": ..., \"mechanism\": ..., \"try\": ..., \"falsify\": ...}}], "
        f"\"notebook\": [new physics lessons]}}. Exactly {n_islands} directions."
    )
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


def deterministic_island_routing(
    n_islands: int,
    has_coldstart_pending: bool = False,
    require_coldstart: bool = False,
    generation: int = 0,
) -> List[Tuple[str, str]]:
    """Deterministic specialist + Pareto-target portfolio assignment (fallback and diversity guarantee)."""
    if n_islands <= 0:
        return []
    if require_coldstart:
        if has_coldstart_pending:
            portfolio = [
                ("power_stage", "peak_gain"),
                ("timing_control", "peak_gain"),
                ("coldstart_startup", "coldstart_rescue"),
                ("power_stage", "wide_vrect"),
                ("timing_control", "low_hw_cost"),
                ("coldstart_startup", "coldstart_rescue"),
                ("power_stage", "low_hw_cost"),
                ("timing_control", "wide_vrect"),
            ]
        else:
            portfolio = [
                ("power_stage", "peak_gain"),
                ("timing_control", "peak_gain"),
                ("coldstart_startup", "coldstart_rescue"),
                ("power_stage", "wide_vrect"),
                ("timing_control", "low_hw_cost"),
                ("power_stage", "low_hw_cost"),
                ("timing_control", "wide_vrect"),
                ("coldstart_startup", "low_hw_cost"),
            ]
    else:
        portfolio = [
            ("power_stage", "peak_gain"),
            ("timing_control", "peak_gain"),
            ("power_stage", "wide_vrect"),
            ("timing_control", "low_hw_cost"),
            ("power_stage", "low_hw_cost"),
            ("timing_control", "wide_vrect"),
        ]
    rot = (generation // 5) % len(portfolio) if generation > 0 else 0
    return [portfolio[(i + rot) % len(portfolio)] for i in range(n_islands)]


def parse_critic_routes(
    text: str,
    n_islands: int,
    has_coldstart_pending: bool = False,
    require_coldstart: bool = False,
    generation: int = 0,
) -> List[dict]:
    """Parse LedgerPhysicsCritic island routing JSON with deterministic fallback for missing fields/routes."""
    fallback = deterministic_island_routing(n_islands, has_coldstart_pending, require_coldstart, generation)
    raw_dirs: List[dict] = []
    for v in _values(text):
        if isinstance(v, dict) and isinstance(v.get("directions"), list):
            raw_dirs = [d for d in v["directions"] if isinstance(d, dict)]
            break
    routes: List[dict] = []
    for i in range(n_islands):
        fb_spec, fb_target = fallback[i]
        d = raw_dirs[i % len(raw_dirs)] if raw_dirs else {}
        spec_role = str(d.get("specialist") or "").strip().lower()
        if spec_role not in GENERATOR_SPECIALISTS:
            spec_role = fb_spec
        ptarget = str(d.get("pareto_target") or "").strip().lower()
        if ptarget not in PARETO_TARGETS:
            ptarget = fb_target
        if all(k in d for k in ("hypothesis", "mechanism", "try", "falsify")):
            directive = direction_text(d)
        else:
            directive = (
                f"Hypothesis: Specialist {spec_role} targeting {ptarget}\n"
                f"Mechanism: {d.get('mechanism') or 'physics-guided topology and control optimization'}\n"
                f"Try: {d.get('try') or 'propose novel in-class structures addressing active bottlenecks'}\n"
                f"Falsified if: {d.get('falsify') or 'no gain or cold-start improvement over 2 generations'}"
            )
        routes.append({
            "specialist": spec_role,
            "pareto_target": ptarget,
            "directive": directive,
            "raw": d,
        })
    # Guarantee at least one coldstart_startup island when high-G non-starters are waiting for rescue
    if require_coldstart and has_coldstart_pending and n_islands > 0:
        if not any(r["specialist"] == "coldstart_startup" for r in routes):
            routes[-1]["specialist"] = "coldstart_startup"
            routes[-1]["pareto_target"] = "coldstart_rescue"
    return routes


def parse_critic_diagnoses(text: str) -> Dict[str, dict]:
    """Parse LedgerPhysicsCritic per-circuit diagnoses including bottlenecks and recommended_specialist."""
    for v in _values(text):
        if isinstance(v, dict) and isinstance(v.get("diagnoses"), list):
            out = {}
            for d in v["diagnoses"]:
                if isinstance(d, dict) and d.get("name"):
                    rec = str(d.get("recommended_specialist") or "").strip().lower()
                    if rec not in GENERATOR_SPECIALISTS:
                        rec = None
                    bns = [str(b) for b in (d.get("bottlenecks") or []) if str(b).strip()]
                    out[str(d["name"])] = {
                        "name": str(d["name"]),
                        "diagnosis": str(d.get("diagnosis") or ""),
                        "lever": str(d.get("lever") or ""),
                        "bottlenecks": bns,
                        "recommended_specialist": rec,
                    }
            return out
    return {}


class PowerStageArchitect:
    role = "power_stage"
    title = "Power-Stage & Topology Architect"

    @staticmethod
    def build_messages(op: str, a: Arena, parents: List[dict], directive: str, n_children: int,
                       history: List[dict], human: dict, **kw) -> List[dict]:
        return specialist_messages("power_stage", op, a, parents, directive, n_children, history, human, **kw)


class TimingControlArchitect:
    role = "timing_control"
    title = "Behavioral IC Timing & Control Architect"

    @staticmethod
    def build_messages(op: str, a: Arena, parents: List[dict], directive: str, n_children: int,
                       history: List[dict], human: dict, **kw) -> List[dict]:
        return specialist_messages("timing_control", op, a, parents, directive, n_children, history, human, **kw)


class ColdStartArchitect:
    role = "coldstart_startup"
    title = "Self-Powered Cold-Start & UVLO Architect"

    @staticmethod
    def build_messages(op: str, a: Arena, parents: List[dict], directive: str, n_children: int,
                       history: List[dict], human: dict, **kw) -> List[dict]:
        return specialist_messages("coldstart_startup", op, a, parents, directive, n_children, history, human, **kw)

    @staticmethod
    def attach_candidates(g: Genome, a: Arena) -> List[Tuple[str, Genome]]:
        return attach_coldstart_candidates(g, a)


class LedgerPhysicsCritic:
    role = "ledger_critic"
    title = "Energy-Ledger, Cold-Start & Pareto Critic"

    @staticmethod
    def classify(entry: dict, a: Arena) -> List[str]:
        return classify_bottlenecks(entry, a)

    @staticmethod
    def analyse_messages(a: Arena, entries: List[dict], human: dict, require_coldstart: bool = False) -> List[dict]:
        return critic_analyse_messages(a, entries, human, require_coldstart=require_coldstart)

    @staticmethod
    def route_messages(a: Arena, archive_top: List[dict], coldstart_pending: List[dict], human: dict,
                       notebook: List[str], n_islands: int, require_coldstart: bool = False) -> List[dict]:
        return critic_route_messages(a, archive_top, coldstart_pending, human, notebook, n_islands,
                                     require_coldstart=require_coldstart)
