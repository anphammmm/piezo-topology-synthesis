"""Published piezo interface circuits hand-encoded as genomes, for the trained core model's data (Phase 2a).

Each entry cites the paper and figure it was read from, and its notes say what the genome language could not
write as drawn. Values are the papers' where they fit the arena (Cp = 40 nF, 230 Hz), otherwise starting points:
sizing (CMA-ES) sets them before a circuit gets its arena G. Nothing here is simulated.

Conventions shared with evo_humans: the bridge is four DACT active diodes; a bidirectional switch (a transmission
gate or an analog switch in the papers) is a back-to-back pair of switches with a common source, because a single
switch has a body diode (source to drain) and blocks one polarity only; the end of a half cycle's conduction (the
piezo terminal falling below the output) marks the voltage peak in parallel circuits.

Circuits read but not written (the language cannot express them yet; see their notes in NOT_WRITTEN)."""
from __future__ import annotations

from typing import Dict, List

from .evo_genome import Genome, parse_genome

# A switch pair with a common source: conducts both ways when both switches are closed.
def _tg(sid: str, a: str, b: str) -> List[dict]:
    m = f"m_{sid.lower()}"
    return [{"id": f"{sid}a", "type": "S", "nodes": [a, m]}, {"id": f"{sid}b", "type": "S", "nodes": [b, m]}]


def _sw(*sids: str) -> List[str]:
    return [f"{s}{k}" for s in sids for k in ("a", "b")]


def _bridge(top: str = "pzp", bot: str = "pzn", out: str = "out") -> List[dict]:
    return [{"id": "D1", "type": "D", "nodes": [top, out], "model": "DACT"},
            {"id": "D2", "type": "D", "nodes": [bot, out], "model": "DACT"},
            {"id": "D3", "type": "D", "nodes": ["0", top], "model": "DACT"},
            {"id": "D4", "type": "D", "nodes": ["0", bot], "model": "DACT"}]


# Peak of each half cycle in a parallel circuit: the bridge stops conducting.
_PEAK = [{"id": "Z1", "plus": "out", "minus": "pzp", "edge": "rise"},
         {"id": "Z2", "plus": "out", "minus": "pzn", "edge": "rise"}]


def sshc_1cap() -> Genome:
    """Synchronized switch harvesting on a capacitor with one flying capacitor: the N = 3 case of the
    flipping-capacitor rectifier (Chen et al., ISSCC 2017, 7870416, eq. (1) and Fig. 22.2.2) and the SSHC of
    Du and Seshia (JSSC 2017, 8002575). After each peak the piezo shares its charge with Cf, is shorted, then
    takes Cf back in the other polarity; the next half cycle uses the opposite order."""
    t = 3e-6   # a few RC constants of the switches with Cf (the paper's tflip is about 1 us for 3 steps at 110 kHz)
    comps = (_bridge() + [{"id": "C1", "type": "C", "nodes": ["cf1", "cf2"], "value": 160e-9}]
             + _tg("SA", "pzp", "cf1") + _tg("SB", "pzn", "cf2")      # straight: Vab = +Vcf
             + _tg("SC", "pzp", "cf2") + _tg("SD", "pzn", "cf1")      # crossed:  Vab = -Vcf
             + _tg("SE", "pzp", "pzn"))                               # short
    straight, crossed, short = _sw("SA", "SB"), _sw("SC", "SD"), _sw("SE")
    ph = lambda pid, trig, sw: {"id": pid, "trigger": trig, "switches": sw, "dur_kind": "abs", "dur": t}
    return parse_genome({
        "name": "lit-sshc-1cap", "components": comps, "detectors": _PEAK,
        "phases": [ph("P1", "Z1", straight), ph("P2", "end:P1", short), ph("P3", "end:P2", crossed),
                   ph("N1", "Z2", crossed), ph("N2", "end:N1", short), ph("N3", "end:N2", straight)],
        "notes": "SSHC / 3-phase FCR, one flying capacitor (ISSCC 2017 7870416 eq. 1 with N=3; JSSC 2017 "
                 "8002575). Transmission gates written as back-to-back switch pairs; Cf = 4 Cp as a start "
                 "(the 7-phase FCR uses Ctotal = 18 Cp)."})


def sshc_multi(k: int, cp_f: float) -> Genome:
    """SSHC with k flying capacitors (Du and Seshia, JSSC 2017, 8002575, Section III: "the SCs have the same
    capacitance of the PT internal capacitor"; ISSCC 2018 8310229 and JSSC 2019 use up to 8). After each peak
    the piezo shares charge with C1, C2, ... Ck in turn, is shorted, then takes Ck ... C1 back crossed, so the
    capacitor charged at the highest voltage is returned last; the next half cycle mirrors it. 2k + 1 phases per
    half cycle, four transmission gates per capacitor and one for the short. Not in literature() (the core model's
    data); evo_rebar uses it for the inductorless class."""
    t = 3e-6
    comps = list(_bridge())
    straight, crossed = [], []
    for i in range(1, k + 1):
        a, b = f"c{i}a", f"c{i}b"
        comps += ([{"id": f"C{i}", "type": "C", "nodes": [a, b], "value": cp_f}]
                  + _tg(f"S{i}A", "pzp", a) + _tg(f"S{i}B", "pzn", b)
                  + _tg(f"S{i}C", "pzp", b) + _tg(f"S{i}D", "pzn", a))
        straight.append(_sw(f"S{i}A", f"S{i}B"))
        crossed.append(_sw(f"S{i}C", f"S{i}D"))
    comps += _tg("SE", "pzp", "pzn")

    def half(tag: str, trig: str, first: List[List[str]], back: List[List[str]]) -> List[dict]:
        seq = first + [_sw("SE")] + back[::-1]
        return [{"id": f"{tag}{j + 1}", "trigger": trig if j == 0 else f"end:{tag}{j}", "switches": sw,
                 "dur_kind": "abs", "dur": t} for j, sw in enumerate(seq)]

    return parse_genome({
        "name": f"human-sshc-{k}cap", "components": comps, "detectors": _PEAK,
        "phases": half("P", "Z1", straight, crossed) + half("N", "Z2", crossed, straight),
        "notes": f"SSHC with {k} flying capacitors of Cp each (JSSC 2017 8002575; ISSCC 2018 8310229). "
                 "Transmission gates written as back-to-back switch pairs."})


# Voltage extremes of a piezo that no rectifier loads: comparators on the piezo voltage and its RC-lagged copy, the
# peak detector of the papers (an RC and a comparator). Across the piezo, so it draws no DC current; tau = 200 us.
def _lag(rid: str, cid: str, q: str = "q") -> List[dict]:
    return [{"id": rid, "type": "R", "nodes": ["pzp", q], "value": 2e6},
            {"id": cid, "type": "C", "nodes": [q, "pzn"], "value": 100e-12}]


def _extremes(q: str = "q") -> List[dict]:
    return [{"id": "Z1", "plus": q, "minus": "pzp", "edge": "rise"},     # positive extreme: v(pzp) falls below its lag
            {"id": "Z2", "plus": "pzp", "minus": q, "edge": "rise"}]     # negative extreme


def dssh() -> Genome:
    """Double synchronized switch harvesting (Lallart et al., TUFFC 2008, 4638899, Figs. 1-2): a series SSHI
    front end (S1 and L1 in series with the piezo, into a bridge loading an intermediate capacitor Cint), then
    a buck-boost stage that empties Cint into an inductor L2 and releases it into the output through a diode.
    At each voltage extreme S1 closes for half of the L1-(Cp series Cint) period, then S2 for a quarter of the
    L2-Cint period."""
    half = {"dur_kind": "lc", "dur": 0.82, "lc": ["L1", "Cp"]}    # Cp in series with Cint = 2 Cp: sqrt(2/3) of the Cp period
    quarter = {"dur_kind": "lc", "dur": 0.5, "lc": ["L2", "C1"]}
    comps = ([{"id": "S1a", "type": "S", "nodes": ["pzp", "m_s1"]}, {"id": "S1b", "type": "S", "nodes": ["x", "m_s1"]},
              {"id": "L1", "type": "L", "nodes": ["x", "r"], "value": 1e-3}]
             + _bridge(top="r", out="vint")
             + [{"id": "C1", "type": "C", "nodes": ["vint", "0"], "value": 80e-9},
                {"id": "L2", "type": "L", "nodes": ["vint", "y"], "value": 1e-3},
                {"id": "S2", "type": "S", "nodes": ["y", "0"]},
                {"id": "D5", "type": "D", "nodes": ["y", "out"], "model": "DACT"}]
             + _lag("R1", "C2"))
    phases = []
    for tag, trig in (("P", "Z1"), ("N", "Z2")):
        phases += [dict(half, id=f"{tag}X", trigger=trig, switches=["S1a", "S1b"]),
                   dict(quarter, id=f"{tag}E", trigger=f"end:{tag}X", switches=["S2"])]
    return parse_genome({
        "name": "lit-dssh", "components": comps, "detectors": _extremes(), "phases": phases,
        "notes": "DSSH (TUFFC 2008 4638899 Fig. 1). The paper's DSP switches at the voltage extremes; written as "
                 "an RC peak detector across the piezo (2 MOhm, 100 pF). The inverting buck-boost of Fig. 1 is "
                 "written in the non-inverting arrangement of the library's SECE so that the output is positive. "
                 "S1 (an analog switch) is a back-to-back pair. Cint = 2 Cp, near the paper's optimum "
                 "x = 2/(1-gamma0) for low losses."})


def _hbridge(l_value: float) -> List[dict]:
    """An inductor a-b that an H-bridge puts across the piezo either way round (current a to b both times) and
    two active diodes that release its current into the output when the bridge opens; clamps keep both piezo
    terminals above ground. Bridge switches are back-to-back pairs."""
    return ([{"id": "L1", "type": "L", "nodes": ["a", "b"], "value": l_value},
             {"id": "D1", "type": "D", "nodes": ["b", "out"], "model": "DACT"},
             {"id": "D2", "type": "D", "nodes": ["0", "a"], "model": "DACT"},
             {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
             {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"}]
            + _tg("SA", "pzp", "a") + _tg("SC", "pzn", "b")      # positive: pzp - L - pzn
            + _tg("SB", "pzn", "a") + _tg("SD", "pzp", "b")      # negative: pzn - L - pzp
            + _lag("R1", "C1"))


def saece() -> Genome:
    """Battery-independent synchronous accumulated electric charge extraction (Jeong et al., A-SSCC 2025,
    11349577, Figs. 2-3), maximum-duty accumulation mode: at each voltage extreme an H-bridge (S1-S4) puts the
    inductor across the piezo for 0.9 of the L-Cp half period, so most of the charge comes back inverted
    (the piezo voltage grows over the cycles, independently of the battery) and the inductor's remaining
    current goes to the output (S7, S8, written as active diodes). No rectifier."""
    res = {"dur_kind": "lc", "dur": 0.9, "lc": ["L1", "Cp"]}
    return parse_genome({
        "name": "lit-saece", "components": _hbridge(600e-6), "detectors": _extremes(),
        "phases": [dict(res, id="RP", trigger="Z1", switches=_sw("SA", "SC")),
                   dict(res, id="RN", trigger="Z2", switches=_sw("SB", "SD"))],
        "notes": "SAECE, maximum-duty accumulation mode (A-SSCC 2025 11349577 Fig. 2, DR = 0.9; L = 600 uH). Not "
                 "written: the SECE mode (DR = 0.5) and the adaptive clamp at VLIM, which change DR at run time, "
                 "the PV input and the start-up path. H-bridge switches as back-to-back pairs; the paper's RC peak "
                 "detector as 2 MOhm and 100 pF across the piezo."})


def biased_sece() -> Genome:
    """Biased SECE (Lee and Kim, ISSCC 2025, 10904519, Fig. 31.2.2): at each voltage extreme the inductor takes
    part of the piezo's energy (Cp from V_ACC down to V_EXT), delivers it to the output, then flips the residual
    V_EXT to -V_B in a whole L-Cp half period, so the next half cycle starts biased. The geometric-mean MPPT
    sets V_EXT = sqrt(V_ACC V_B) at run time; here the extraction is fixed at its measured steady state."""
    path = {"P": ("Z1", _sw("SA", "SC")), "N": ("Z2", _sw("SB", "SD"))}
    phases = []
    for tag, (z, sw) in path.items():
        phases += [{"id": f"{tag}E", "trigger": z, "switches": sw, "dur_kind": "lc", "dur": 0.16, "lc": ["L1", "Cp"]},
                   {"id": f"{tag}D", "trigger": f"end:{tag}E", "switches": [], "dur_kind": "abs", "dur": 6e-6},
                   {"id": f"{tag}B", "trigger": f"end:{tag}D", "switches": sw, "dur_kind": "lc", "dur": 1.0,
                    "lc": ["L1", "Cp"]}]
    return parse_genome({
        "name": "lit-biased-sece", "components": _hbridge(1.5e-3), "detectors": _extremes(), "phases": phases,
        "notes": "Biased SECE (ISSCC 2025 10904519 Fig. 31.2.2; Cp = 40 nF and L = 1.5 mH as measured). Phases "
                 "E (extract: arccos(V_EXT/V_ACC)/pi = 0.16 of the half period for 4.87 V of 5.52 V, Fig. 31.2.5), "
                 "D (deliver through the active diodes that stand for SW_BL and SW_LR,L; a fixed 6 us for the "
                 "paper's zero-current detector) and B (bias flip). Not written: the GMC-MPPT, which changes "
                 "the extraction every cycle, and the regulated buck output."})


def energy_investing() -> Genome:
    """Energy-investing harvester (Kwon and Rincon-Mora, ISSCC 2013, 6487645, Figs. 4.8.1-4.8.2): one inductor
    from a switching node to ground. At the positive peak MP lets the battery invest energy into the inductor,
    then MN connects the piezo, whose charge and the investment ring back into Cp as a larger negative voltage
    (until the inductor current nears zero). At the negative peak MN empties Cp into the inductor for a quarter
    period, and the inductor's current charges the battery through MP (an active diode, CP_CHG)."""
    comps = ([{"id": "L1", "type": "L", "nodes": ["sw", "0"], "value": 330e-6},
              {"id": "SP", "type": "S", "nodes": ["out", "sw"]},                     # MP: invest out -> sw
              {"id": "D1", "type": "D", "nodes": ["sw", "out"], "model": "DACT"},    # MP while charging
              {"id": "R2", "type": "R", "nodes": ["pzn", "0"], "value": 1.0}]        # piezo low side to ground
             + _tg("SN", "pzp", "sw")                                                # MN, both polarities
             + _lag("R1", "C1"))
    lc = lambda dur: {"dur_kind": "lc", "dur": dur, "lc": ["L1", "Cp"]}
    return parse_genome({
        "name": "lit-energy-investing", "components": comps, "detectors": _extremes(),
        "phases": [{"id": "PI", "trigger": "Z1", "switches": ["SP"], "dur_kind": "abs", "dur": 1.9e-6},
                   dict(lc(0.9), id="PH", trigger="end:PI", switches=_sw("SN")),
                   dict(lc(0.5), id="NH", trigger="Z2", switches=_sw("SN"))],
        "notes": "Energy-investing harvester (ISSCC 2013 6487645 Fig. 4.8.1; L = 330 uH, tau_I = 1.9 us of Fig. "
                 "4.8.5). The drain sensor that ends MN's pre-charge at zero inductor current is written as 0.9 of "
                 "the L-Cp half period (the invested current shortens it); MN, a 15 V device whose substrate "
                 "follows the negative peak, as a back-to-back pair; the piezo's low side tied to ground through "
                 "1 Ohm; the RC peak detector across the piezo."})


def hybrid_sshi(light: bool) -> Genome:
    """Bridge-less hybrid SSHI (Wang, Zhang and Guo, CICC 2023, 10121268, Figs. 2-3): one inductor from the
    piezo to a node that S1 connects to the output and S2 to ground. At the positive peak S1 flips the piezo
    through the output (series SSHI, the only moment energy reaches the output); under a light load the
    voltage is still positive after it, so S2 then flips it to ground (parallel SSHI); at the negative peak S2
    flips it back. The chip picks the mode each cycle (a reverse-current detector at the end of the series
    flip); each mode is written as its own program."""
    half = {"dur_kind": "lc", "dur": 1.0, "lc": ["L1", "Cp"]}      # Cs >> Cp: the series flip is also ~ the Cp half period
    comps = ([{"id": "L1", "type": "L", "nodes": ["pzp", "vpl"], "value": 1e-3},
              {"id": "R2", "type": "R", "nodes": ["pzn", "0"], "value": 1.0}]        # piezo low side to ground
             + _tg("S1", "vpl", "out") + _tg("S2", "vpl", "0") + _lag("R1", "C1"))
    phases = [dict(half, id="PS", trigger="Z1", switches=_sw("S1"))]
    if light:
        phases.append(dict(half, id="PP", trigger="end:PS", switches=_sw("S2")))
    phases.append(dict(half, id="NP", trigger="Z2", switches=_sw("S2")))
    mode = "S1P2, light load: series then parallel flip" if light else "S1P1, heavy load: series flip only"
    return parse_genome({
        "name": f"lit-hybrid-sshi-{'light' if light else 'heavy'}", "components": comps,
        "detectors": _extremes(), "phases": phases,
        "notes": f"Hybrid SSHI (CICC 2023 10121268 Fig. 3; L = 1 mH), mode {mode} at the positive peak. Not "
                 "written: the per-cycle choice between the modes. MP and MN (bulk switched to the extreme "
                 "potential) as back-to-back pairs; the flips end at the current reversal, written as the L-Cp "
                 "half period; the piezo's low side tied to ground through 1 Ohm."})


def p_sshi_blocked() -> Genome:
    """Parallel SSHI with diode-blocked switch branches (Lu and Boussaid, IEEE TPEL 2015, 7084647, Figs. 3(d) and
    5(a), L = 940 uH; from Krihely and Ben-Yaakov, TPEL 2011; reviewed in Wu et al., TCAS-I 2017, 7778136): the
    bridge, one inductor x-y, and two unidirectional branches across the piezo, each a switch in series with a
    blocking diode. At the positive peak S1 closes: pzp -> D5 -> L -> S1 -> pzn; at the negative peak S2 closes:
    pzn -> D6 -> L -> S2 -> pzp. The diode stops the flip at the inductor current's zero, so the switch may stay
    closed past the half period without the charge ringing back."""
    flip = {"dur_kind": "lc", "dur": 1.2, "lc": ["L1", "Cp"]}
    comps = (_bridge()
             + [{"id": "D5", "type": "D", "nodes": ["pzp", "x"], "model": "DSCH"},
                {"id": "D6", "type": "D", "nodes": ["pzn", "y"], "model": "DSCH"},
                {"id": "L1", "type": "L", "nodes": ["x", "y"], "value": 940e-6},
                {"id": "S1", "type": "S", "nodes": ["y", "pzn"]},       # drain y: blocks the positive flip's path
                {"id": "S2", "type": "S", "nodes": ["x", "pzp"]}])
    return parse_genome({
        "name": "lit-p-sshi-blocked", "components": comps, "detectors": _PEAK,
        "phases": [dict(flip, id="F1", trigger="Z1", switches=["S1"]),
                   dict(flip, id="F2", trigger="Z2", switches=["S2"])],
        "notes": "Diode-blocked P-SSHI (TPEL 2015 7084647 Figs. 3(d), 5(a); L = 940 uH as measured). Passive "
                 "(Schottky) blocking diodes in series with single switches; the flip ends at the current zero, "
                 "so the phase is a little longer than the L-Cp half period. The paper's peak detection is "
                 "written as the bridge's end of conduction."})


# Read but not written, with the reason (inputs for widening the language).
NOT_WRITTEN = {
    "fcr-7phase (ISSCC 2017 7870416)": "21 switches and 7 phases per transition (14 in all): above 16 switches "
                                       "of one type and MAX_PHASES = 8",
    "multi-step bias-flip (ESSCIRC 2018 8494272)": "five steps of two phases each per transition (18 phases); "
                                                   "MAX_PHASES = 8",
    "N-step equal-split SSHI (ISSCC 2023 10067389)": "2 x Nflip steps of two phases each per transition (Nflip = 5: "
                                                     "20 phases, 40 a cycle) and a Cp reset; MAX_PHASES = 8",
    "input-output-flying SC (ISSCC 2026 11409317)": "nine configurations of up to five sub-phases each per flip "
                                                    "(about 40 phases) on four capacitors, the self-flip or "
                                                    "charge-flip mode chosen every cycle; MAX_PHASES = 8",
    "sense-and-track rectifier-less (ISSCC 2025 10904749)": "holds the piezo voltage at a V_MPP computed every half "
                                                            "cycle with repeated transfer pulses: a comparator "
                                                            "against a computed reference and a phase repeated "
                                                            "a variable number of times are not in the language",
    "sense-and-set (ISSCC 2019 8662341)": "sets the piezo voltage every 400 us to V_MPP computed from a replica "
                                          "capacitor and a charge amplifier: comparators against computed "
                                          "references and phase lengths set at run time are not in the language",
}


def literature() -> Dict[str, Genome]:
    gs = [sshc_1cap(), dssh(), saece(), biased_sece(), energy_investing(), hybrid_sshi(False),
          hybrid_sshi(True), p_sshi_blocked()]
    return {g.name: g for g in gs}
