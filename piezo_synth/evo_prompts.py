"""Prompts of the three LLM roles of the evolutionary search, and parsers for their replies.

- operators (one call = n children): mutate, crossover, invent, repair, refine_timing;
- analyst: reads the evaluated children's energy ledgers and writes a diagnosis per child;
- lab head: every few generations reads the archive and the notebook of lessons and writes one
  research direction per island.

Every prompt carries the arena, the loss models, the class limits, the metric and the human bar, so
each call stands alone. The human circuit appears once, labelled, as a format example."""
from __future__ import annotations

import json
from typing import Dict, List, Optional

from .evo_arena import Arena, p_fbr_star
from .evo_genome import DIODE_MODELS, DUR_LIMITS, GAP_LIMITS, MAX_DETECTORS, MAX_PHASES, MAX_REPEAT
from .llm import _top_level_json
from .spec import LIMITS

OPERATORS = ("mutate", "crossover", "invent", "repair", "refine_timing")
WIN_MARGIN = 1.10

_OP_TEXT = {
    "mutate": "MUTATE the parent's structure in one meaningful way: add, remove or rewire a switch, diode, "
              "inductor or capacitor, change what a detector senses, or change the phase sequence. A pure "
              "change of values is not a mutation (a CMA-ES sizer tunes every value afterwards).",
    "crossover": "CROSS OVER the parents: build children that combine the mechanism of one parent with the "
                 "mechanism of another (for example one parent's extraction path with another's flip "
                 "sequence). Say in notes which part comes from which parent.",
    "invent": "INVENT new structures from first principles. Do not start from the parents' topology; use a "
              "different physical mechanism for moving charge from the piezo to the output. The parents are "
              "shown only so you avoid repeating them.",
    "repair": "REPAIR the parent: it failed (see its error) or scored badly for a reason the diagnosis "
              "names. Keep its idea and fix what broke it: invalid structure, a voltage above the rating, "
              "a phase that never fires, a short circuit, a lossy path.",
    "refine_timing": "REFINE THE SWITCHING PROGRAM of the parent and keep its components and wiring: change "
                     "what the detectors sense and on which edge, the order and chaining of the phases, "
                     "which switches each phase closes, and whether durations are absolute or LC-relative.",
}


def _arena_text(a: Arena, human: dict) -> str:
    t, lim = a.tech, a.limits
    bar = human.get("bar")
    bar_txt = f"{bar:.2f}" if isinstance(bar, (int, float)) else "not computed yet"
    target = f"{WIN_MARGIN * bar:.2f}" if isinstance(bar, (int, float)) else f"{WIN_MARGIN:.2f}x the bar"
    cs = getattr(a, "coldstart", None)
    cs_text = ""
    if cs is not None:
        cs_text = (
            f"\n\nCold-start & UVLO (Phase 1): starting from V(out)=0 V with harness C_stor = "
            f"{cs.c_stor_f * 1e6:g} uF, the circuit must passively charge V(out) across v_uvlo_on = "
            f"{cs.v_uvlo_on:g} V (lockout {cs.v_uvlo_off:g} V) within {cs.t_uvlo_max_s:g} s and sustain "
            f"V(out) >= {cs.v_target:g} V without exceeding {a.v_rating:g} V. Below {cs.v_uvlo_on:g} V all "
            f"switches are open, comparators/phases are in POR reset, and DACT active diodes drop to their "
            f"parasitic PN body diodes (~0.54 V each); passive DSCH/DSI diodes and capacitors operate from 0 V."
        )
    return f"""ARENA {a.id}
Piezo: commercial bender, Cp = {a.cp_f * 1e9:.0f} nF, excited at {a.freq_hz:g} Hz (its short-circuit resonance)
with a force that gives an open-circuit voltage of {a.voc_v:g} V (zero to peak). It is a coupled
electromechanical model (global coupling k2 = {a.k2:.3g}, mechanical Q = {a.qm:.3g}): extracting charge damps
the beam, so the piezo is not an ideal current source; there is an optimum amount of electrical damping.
Output: node "out" ramps up from 0 V over the first cycles (a charging output capacitor), then is held at
a DC voltage V_rect that the harness chooses optimally between
{a.vrect_range[0]:g} and {a.vrect_range[1]:g} V for each circuit (as the papers sweep V_REC and report the peak).
Voltage rating: the magnitude of every node and every device voltage, averaged over 1 us, must stay within
+-{a.v_rating:g} V (180-nm BCD, 5 V devices; brief ringing right after a switch opens is tolerated, its energy still
counts, but a sustained ringing is not: its magnitude averages to 2/pi of its peak);
a circuit above it at every V_rect is rejected.

Loss models (fitted to the human paper's measurements):
- switch (type S, nodes [a, b]): an NMOS with drain a and source b. When off it blocks only V(a) > V(b): with
  V(b) > V(a) its body diode (silicon, about 0.7 V) conducts, on or off. A switch that must block both polarities
  (e.g. in a loop across the piezo) is two S in series back-to-back, sharing their source node: S1 [x, m],
  S2 [y, m], as in the human circuit; two S in parallel, or one alone, conduct through a body diode.
  On-resistance {t.ron_ohm:.3g} Ohm, off 1 GOhm, {t.coss_f * 1e12:.3g} pF across it; each switch-on event costs
  2 x {t.qg_c * 1e12:.3g} pC x {t.vdrive_v:g} V of gate-drive energy;
- inductor: series resistance max(sqrt(L/Cp)/{t.l_q:.3g}, {t.esr_base_ohm:g} + {t.esr_per_h:g}*L) Ohm and a
  parallel resistance {t.l_rp_k:g}*sqrt(L/{t.coss_f * 1e12:.3g} pF) (core loss; it damps ringing with switch capacitance);
- detector (comparator): {t.p_det_w * 1e9:.3g} nW quiescent, {t.det_delay_s * 1e9:.3g} ns delay,
  {t.det_offset_v * 1e3:.3g} mV offset (it ignores pulses shorter than its delay); each phase timer {t.p_timer_w * 1e9:.3g} nW;
- diodes: {', '.join(DIODE_MODELS)}. DSCH/DSI are passive (forward drop 0.2-0.7 V); DZ33 is a 3.3 V zener;
  DACT is an active diode (near-zero drop, {t.ron_ohm:.3g} Ohm) that costs one comparator ({t.p_det_w * 1e9:.3g} nW).

Metric: G = (P_out - P_ctrl) / P_FBR*, with P_FBR* = f*Cp*Voc^2 = {p_fbr_star(a) * 1e6:.1f} uW (ideal full bridge)
and P_ctrl = comparators + timers + gate drive. P_out is the net power into V_rect.

Hardware class (Tier A, the human circuit's budget): at most {lim.n_switch} switches, {lim.n_ind} inductor(s)
with {lim.l_total_h * 1e6:.0f} uH in total, {lim.n_cap} capacitors ({lim.c_flying_f * 1e9:.3g} nF in total),
{lim.n_phase} phases{f", {lim.n_act} active diodes (DACT)" if lim.n_act < 1000 else ""}\
{f", {lim.n_pass_diode} passive diodes (DSCH, DSI, DZ33)" if lim.n_pass_diode < 1000 else ""}. Resistors and
detectors are not capped, but every comparator costs power.

Human bar: the best published circuit for this arena (JSSC 2024 SSHI) reports G = {human.get('g_paper', 0):.2f};
rebuilt here and re-sized with the same optimiser your circuits get, it scores G = {bar_txt}.
To win, a circuit needs G >= {WIN_MARGIN:.2f} x bar = {target}, inside the same hardware class.
Fact: the human SSHI's ideal operating voltage is Voc/(1-flip efficiency), about 11 V here, so at
{a.v_rating:g} V it is rating-limited. Every extra comparator, phase and switch event costs power.{cs_text}"""


def _schema_text(a: Arena, human: dict) -> str:
    lo_abs, hi_abs = DUR_LIMITS["abs"]
    lo_lc, hi_lc = DUR_LIMITS["lc"]
    lo_gap, hi_gap = GAP_LIMITS
    example = json.dumps(human.get("genome") or {}, indent=1)
    return f"""CIRCUIT FORMAT (JSON genome)
{{"name": str, "notes": str,
 "components": [{{"id": str, "type": "R"|"C"|"L"|"D"|"S", "nodes": [n1, n2], "value": number or "120u", "model": diode model}}],
 "detectors": [{{"id": str, "plus": node, "minus": node, "edge": "rise"|"fall", "hyst": volts (optional)}}],
 "phases": [{{"id": str, "trigger": detector id or "end:<phase id>", "switches": [switch ids],
             "dur_kind": "abs"|"lc", "dur": number, "lc": [inductor id, capacitor id or "Cp"],
             "until": "zcs:<inductor id>"|"det:<detector id>" (optional),
             "repeat": int (1-{MAX_REPEAT}, optional), "gap": seconds (optional)}}]}}
Rules:
- Nodes: "0" (ground), "pzp" and "pzn" (the piezo terminals), "out" (held at V_rect); other names are
  internal (lower case, start with a letter, max 12 chars). Nodes starting with "pz" (other than pzp, pzn)
  or "evo" are reserved. Every internal node needs two connections; out must connect to the piezo.
- R, C, L need "value" (R {LIMITS['R'][0]:g}-{LIMITS['R'][1]:g} Ohm, C {LIMITS['C'][0]:g}-{LIMITS['C'][1]:g} F,
  L {LIMITS['L'][0]:g}-{LIMITS['L'][1]:g} H); D needs "model" (anode first, then cathode); S has no value.
- A diode conducts from its first node to its second. The full-bridge rectifier is
  D ["pzp", "out"], D ["pzn", "out"], D ["0", "pzp"], D ["0", "pzn"]: the lower pair points from ground
  INTO the piezo terminals; a diode from a piezo terminal into "0" shorts the source every half cycle.
- There is no ideal clock or SYNC element. A detector is a comparator whose output is 1 while
  V(plus) - V(minus) > offset; it fires its phases on the "rise" or the "fall" of that output.
  Optional "hyst" (0-0.5 V, default 0) gives it hysteresis: the output turns on above offset + hyst/2 and
  off below offset - hyst/2, and keeps its state in between. It stops chatter on a signal that crosses slowly,
  but between firings the signal must leave the band on the other side: a signal held near the threshold (e.g.
  across a conducting active diode, a few mV) keeps the detector latched, so it fires once and never again.
- A phase closes its switches for "dur" seconds ("abs", {lo_abs:g}-{hi_abs:g}) or for dur x pi*sqrt(L*C)
  ("lc", {lo_lc:g}-{hi_lc:g}; dur 1.0 is half an LC period, the classic flip that inverts a capacitor's voltage;
  dur 0.5 is a quarter period, when all the capacitor's energy is in the inductor). A phase starts when its
  detector fires, or when another phase ends ("end:F1"). A phase is a one-shot: without "until", once started it
  runs its whole duration whatever its detector does meanwhile, and it can start again only after its
  detector's output went back to 0 (a chained phase: after the phase it follows ran again).
  Optional "until" ("zcs:<inductor id>" | "det:<detector id>"): "zcs:L1" opens the phase's switches automatically
  when L1's current crosses zero (eliminating C_oss cut-off voltage ringing above {a.v_rating:g} V; experiences the same
  {a.tech.det_delay_s * 1e9:.3g} ns comparator delay and costs 1 comparator {a.tech.p_det_w * 1e9:.3g} nW); "det:Z3" stops
  the phase early when detector Z3 fires; "dur" acts as the maximum timeout.
  Optional "repeat" (int 1-{MAX_REPEAT}) and "gap" ({lo_gap:g}-{hi_gap:g} seconds): fires a burst of repeat identical
  pulses separated by gap seconds (repeat pulses count as repeat phases toward the hardware class cap {a.limits.n_phase},
  and add 1 counter timer to P_ctrl, so only use repeat > 1 when {a.limits.n_phase} has room).
  A phase may close no switch: it is then a pure delay (a timer, same cost as any phase) whose end can
  start another phase, e.g. wait after a detector fires, then flip.
  An inductor whose current is cut by an opening switch rings with the switch capacitance and can exceed
  the rating: time phases so the current is near zero when they end, or use "until": "zcs:<inductor id>".
  Every switch must be closed by some phase; every detector must trigger or stop some phase.
  At most {MAX_DETECTORS} detectors and {MAX_PHASES} phases (class: {a.limits.n_phase}).
- Values are starting points: a CMA-ES sizer tunes every R, C, L and duration (and V_rect) afterwards.

HUMAN BASELINE (format example only; do not resubmit it, it is the circuit to beat):
{example}"""


FIELDS_TEXT = ("port_vs_fbr is the mean power the piezo port converts, relative to P_FBR* (a working "
               "full bridge converts about 1, a good flipping circuit several); far below 1 (e.g. 0.01) means the "
               "source is shorted, clamped or disconnected (check each diode's direction and that both piezo "
               "terminals reach out and ground), and then the loss fractions, which divide by a near-zero "
               "converted energy, mean nothing. switch_ons_per_cycle counts switch-on events per mechanical cycle "
               "(the human SSHI: 4, two flips of two switches); far more than the design intends means a detector "
               "re-fires during its own flip (chatter), which costs gate drive and wastes the flip.")


def _entry_text(e: dict) -> str:
    keep = {k: e.get(k) for k in ("name", "op", "specialist", "g_net", "p_out_w", "p_ctrl_w", "vrect", "port_vs_fbr",
                                   "switch_ons_per_cycle", "losses", "coldstart", "bottlenecks", "pareto_a_cost",
                                   "g_wide_v", "error", "diagnosis", "notes")
            if e.get(k) is not None}
    if e.get("genome") is not None:
        keep["genome"] = e["genome"]
    return json.dumps(keep, indent=1, default=str)


def operator_messages(op: str, a: Arena, parents: List[dict], directive: str, n_children: int,
                      history: List[dict], human: dict,
                      tabu_motifs: Optional[List[str]] = None) -> List[dict]:
    if op not in _OP_TEXT:
        raise ValueError(f"unknown operator {op!r}; known: {', '.join(OPERATORS)}")
    system = ("You are a senior analog power-electronics researcher. Your job is to invent piezoelectric "
              "energy-harvesting interface circuits that beat the best published human circuit in a fixed, "
              "honest simulation arena (LTspice, real losses, an energy-balance audit). Think deeply and "
              "physically: where does each joule go in a cycle, what limits the human circuit, what "
              "mechanism could move more charge per cycle at a voltage the devices survive. Be bold: "
              "unusual switching sequences, multiple flips per half cycle, partial or staged transfers, "
              "inductor-based extraction, using the coupling of the beam, anything physical is allowed.\n\n"
              + _arena_text(a, human) + "\n\n" + _schema_text(a, human))
    hist = "\n".join(f"- {h.get('name')} ({h.get('op', '?')})"
                     + (f" [{h['motif']}]" if h.get("motif") else "")
                     + f": G = {h.get('g_net')}"
                     + (f", {h['note']}" if h.get("note") else "") for h in history[-40:]) or "- (none yet)"
    tabu_txt = ""
    if tabu_motifs:
        lines = "\n".join(f"- {m}" for m in tabu_motifs)
        tabu_txt = ("TABU STRUCTURAL MOTIFS (already evaluated — proposing any isomorphic or "
                    "series/parallel-bloated version of these is automatically rejected):\n"
                    f"{lines}\n\n")
    user = (f"OPERATOR: {_OP_TEXT[op]}\n\n"
            f"RESEARCH DIRECTION for this island (from the lab head):\n{directive or '(none: use your judgment)'}\n\n"
            f"PARENTS ({len(parents)}), with their scores, energy losses (fraction of the converted energy) and "
            f"the analyst's diagnosis ({FIELDS_TEXT}):\n" + ("\n".join(_entry_text(p) for p in parents) or "(none)")
            + "\n\n"
            f"RECENTLY TRIED in this run (avoid repeating what failed):\n{hist}\n\n"
            f"{tabu_txt}"
            f"Return exactly {n_children} children as one JSON object {{\"children\": [genome, ...]}} in a ```json "
            f"block. In each child's \"notes\", explain the mechanism and the energy argument for why it can "
            f"beat the bar. Children must differ from each other and from the parents in structure or program.")
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


def novelty_retry_messages(base_messages: List[dict], bad_reply: str, collisions: List[str],
                           tabu_motifs: List[str], n_needed: int) -> List[dict]:
    coll_txt = "\n".join(f"- {c}" for c in collisions) or "- (duplicate canonical structure)"
    tabu_txt = ""
    if tabu_motifs:
        lines = "\n".join(f"- {m}" for m in tabu_motifs)
        tabu_txt = ("\nTABU STRUCTURAL MOTIFS (already evaluated — proposing any isomorphic or "
                    "series/parallel-bloated version of these is automatically rejected):\n"
                    f"{lines}\n")
    user = ("NOVELTY REJECTION — DUPLICATE CANONICAL CIRCUIT TOPOLOGIES:\n"
            "Your previous reply proposed children that collided with already-evaluated canonical circuit motifs "
            "(including after stripping >= 5 MOhm dummy bleed resistors and merging series/parallel components):\n"
            f"{coll_txt}\n"
            f"{tabu_txt}\n"
            "Do NOT merely rename nodes or component IDs, change R/C/L/duration values (CMA-ES tunes those), "
            "add >= 5 MOhm bleed resistors, or split components in series or parallel.\n"
            "Propose genuinely new circuit graph topologies with different component connectivity "
            "(e.g. a different extraction path, blocking branch, flying capacitor, intermediate node, or "
            "bridge/switch arrangement) or a genuinely different detector/phase switching program.\n\n"
            f"Return exactly {n_needed} children as one JSON object {{\"children\": [genome, ...]}} in a ```json "
            f"block. Every child must have a canonical topology distinct from all tabu motifs above.")
    return list(base_messages) + [
        {"role": "assistant", "content": bad_reply or ""},
        {"role": "user", "content": user},
    ]


def analyst_messages(a: Arena, entries: List[dict], human: dict) -> List[dict]:
    system = ("You are the lab's analyst for a piezoelectric energy-harvesting circuit search. For each "
              "evaluated circuit you read its energy ledger (where the converted energy went: output, switch "
              "conduction, inductor resistance, diodes, resistors, change of stored energy), its control power, "
              "its optimal V_rect and its score, and you write a precise diagnosis: what limits G, and the one "
              "lever most likely to raise it. Be quantitative and physical. " + FIELDS_TEXT + "\n\n"
              + _arena_text(a, human))
    user = ("EVALUATED CIRCUITS:\n" + "\n".join(_entry_text(e) for e in entries) + "\n\n"
            "Reply with one JSON object in a ```json block: {\"diagnoses\": [{\"name\": ..., \"diagnosis\": ..., "
            "\"lever\": ...}], \"lessons\": [short general lessons learned from this batch]}.")
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


def labhead_messages(a: Arena, archive_top: List[dict], human: dict, notebook: List[str],
                     n_islands: int) -> List[dict]:
    system = ("You are the head of a circuit-research lab. Several islands of researchers evolve "
              "piezoelectric harvesting circuits in parallel; every few generations you set each island's "
              "research direction. Directions must be physical hypotheses, diverse across islands, and "
              "falsifiable by the next few generations. Do not name a published circuit as the thing to build "
              "(no 'build an SSHC' or 'copy paper X'); describe the mechanism in physical terms instead, so the "
              "islands explore rather than recall.\n\n" + _arena_text(a, human))
    notes = "\n".join(f"- {n}" for n in notebook) or "- (empty)"
    user = (f"LAB NOTEBOOK (lessons so far):\n{notes}\n\n"
            f"BEST CIRCUITS IN THE ARCHIVE:\n" + ("\n".join(_entry_text(e) for e in archive_top) or "(none yet)")
            + f"\n\nWrite {n_islands} directions, one per island, as one JSON object in a ```json block: "
            f"{{\"directions\": [{{\"hypothesis\": ..., \"mechanism\": ..., \"try\": ..., \"falsify\": ...}}], "
            f"\"notebook\": [new lessons to add to the notebook]}}. Exactly {n_islands} directions.")
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


def _values(text: str) -> list:
    return _top_level_json(text or "")


def parse_children(text: str) -> List[dict]:
    for v in _values(text):
        if isinstance(v, dict):
            for key in ("children", "proposals"):
                if isinstance(v.get(key), list):
                    return [x for x in v[key] if isinstance(x, dict)]
    for v in _values(text):
        if isinstance(v, list) and any(isinstance(x, dict) and "components" in x for x in v):
            return [x for x in v if isinstance(x, dict)]
        if isinstance(v, dict) and "components" in v:
            return [v]
    return []


def parse_directions(text: str) -> List[dict]:
    keys = ("hypothesis", "mechanism", "try", "falsify")
    for v in _values(text):
        if isinstance(v, dict) and isinstance(v.get("directions"), list):
            return [d for d in v["directions"] if isinstance(d, dict) and all(k in d for k in keys)]
    return []


def parse_notebook(text: str, key: str = "notebook") -> List[str]:
    for v in _values(text):
        if isinstance(v, dict) and isinstance(v.get(key), list):
            return [str(x) for x in v[key] if str(x).strip()]
    return []


def parse_diagnoses(text: str) -> Dict[str, dict]:
    for v in _values(text):
        if isinstance(v, dict) and isinstance(v.get("diagnoses"), list):
            return {str(d.get("name")): d for d in v["diagnoses"] if isinstance(d, dict) and d.get("name")}
    return {}


def direction_text(d: dict) -> str:
    return (f"Hypothesis: {d.get('hypothesis')}\nMechanism: {d.get('mechanism')}\nTry: {d.get('try')}\n"
            f"Falsified if: {d.get('falsify')}")
