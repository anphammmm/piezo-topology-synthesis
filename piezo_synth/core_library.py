"""Published piezo interface circuits hand-encoded as genomes, for the trained core model's data (Phase 2a)
and the v2 extended-DSL benchmark catalog.

Each entry cites the IEEE paper and figure it was read from, and its notes say what the genome language
approximates. Values are the papers' where they fit the arena (Cp = 40 nF, 230 Hz), otherwise scaled starting
points: sizing (CMA-ES) sets them before a circuit gets its arena G. Nothing here is simulated.

Conventions shared with evo_humans: the bridge is four DACT active diodes; a bidirectional switch (a transmission
gate or an analog switch in the papers) is a back-to-back pair of switches with a common source, because a single
switch has a body diode (source to drain) and blocks one polarity only; the end of a half cycle's conduction (the
piezo terminal falling below the output) marks the voltage peak in parallel circuits.

Backward-compatibility split:
- literature(): 417-token Core GPT compatible published topologies (<= 8 phases, <= 4 detectors, until=None,
  repeat=1, <= 16 components per type, <= 16 internal nodes).
- extended_literature(): v2-DSL champion topologies (using > 8 phases, > 16 switches, repeat > 1,
  until="zcs:<Lid>", or until="det:<Zid>"), including all 6 circuits formerly in NOT_WRITTEN.
- all_published_circuits(): union of literature() and extended_literature()."""
from __future__ import annotations

from typing import Dict, List

from .evo_genome import Genome, parse_genome, to_dict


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


# ---------------------------------------------------------------- original 8 core-compatible circuits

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
    dets = ([{"id": d["id"], "plus": d["plus"], "minus": d["minus"], "edge": d["edge"], "hyst": 0.3}
             for d in _extremes()] if light else _extremes())
    mode = "S1P2, light load: series then parallel flip" if light else "S1P1, heavy load: series flip only"
    return parse_genome({
        "name": f"lit-hybrid-sshi-{'light' if light else 'heavy'}", "components": comps,
        "detectors": dets, "phases": phases,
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


# ---------------------------------------------------------------- new 417-token core-compatible IEEE circuits

def osece() -> Genome:
    """Optimized Synchronous Electric Charge Extraction (Chen and Vasic, IECON 2015, 7392530, Fig. 2; Shi et al.,
    IEEE TCAS-I 2018, 8049291, Fig. 3; reviewed in Qiu et al., IEEE TPEL 2025, 10962553): phase-shared inductor
    and half-bridge steering diodes without a full-bridge + 5th-switch cascade drop. At each peak a diode-blocked
    switch branch connects the active piezo terminal to L1(a, b) with b switched to ground for a quarter L-Cp
    period; when the switches open, L1 demagnetizes directly into the output through D2(0->a) and D1(b->out)."""
    qtr = {"dur_kind": "lc", "dur": 0.5, "lc": ["L1", "Cp"]}
    comps = ([{"id": "L1", "type": "L", "nodes": ["a", "b"], "value": 1e-3},
              {"id": "D1", "type": "D", "nodes": ["b", "out"], "model": "DACT"},
              {"id": "D2", "type": "D", "nodes": ["0", "a"], "model": "DACT"},
              {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
              {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"},
              {"id": "D5", "type": "D", "nodes": ["pzp", "u"], "model": "DSCH"},
              {"id": "S1", "type": "S", "nodes": ["u", "a"]},
              {"id": "D6", "type": "D", "nodes": ["pzn", "v"], "model": "DSCH"},
              {"id": "S2", "type": "S", "nodes": ["v", "a"]},
              {"id": "S3", "type": "S", "nodes": ["b", "0"]}]
             + _lag("R1", "C1"))
    return parse_genome({
        "name": "lit-osece", "components": comps, "detectors": _extremes(),
        "phases": [dict(qtr, id="EP", trigger="Z1", switches=["S1", "S3"]),
                   dict(qtr, id="EN", trigger="Z2", switches=["S2", "S3"])],
        "notes": "Single-inductor OSECE (IECON 2015 7392530 Fig. 2; TCAS-I 2018 8049291 Fig. 3). Quarter-period "
                 "LC charge extraction through unidirectional branches (D5-S1 or D6-S2 with S3 grounding b), "
                 "freewheeling directly into out through D2 and D1 when S1-S3 open."})


def msce_2shot() -> Genome:
    """Two-shot Multi-Shot / Pulsed Synchronous Charge Extraction (Gasnier et al., ESSCIRC 2013, 6649157, Fig. 2(b)
    and JSSC 2014, 6827231, Fig. 3(c), eq. (3) with N = 2; Hehn et al., JSSC 2012, 6227309; Chamanian et al.,
    TPEL 2019, 8385111, Fig. 2): transfers Cp's energy in N = 2 equal-energy inductive packets at each voltage
    extreme to lower peak inductor current and conduction loss. By eq. (3), shot 1 lasts arccos(sqrt(1/2))/pi = 0.25
    of the L-Cp half period, pauses for demagnetization into out, and shot 2 empties the rest in 0.5 of the half period."""
    comps = (_bridge(out="r")
             + [{"id": "L1", "type": "L", "nodes": ["r", "x"], "value": 470e-6},
                {"id": "S1", "type": "S", "nodes": ["x", "0"]},
                {"id": "D5", "type": "D", "nodes": ["x", "out"], "model": "DACT"}]
             + _lag("R1", "C1"))
    phases = []
    for tag, z in (("P", "Z1"), ("N", "Z2")):
        phases += [{"id": f"{tag}1", "trigger": z, "switches": ["S1"], "dur_kind": "lc", "dur": 0.25, "lc": ["L1", "Cp"]},
                   {"id": f"{tag}W", "trigger": f"end:{tag}1", "switches": [], "dur_kind": "abs", "dur": 8e-6},
                   {"id": f"{tag}2", "trigger": f"end:{tag}W", "switches": ["S1"], "dur_kind": "lc", "dur": 0.5,
                    "lc": ["L1", "Cp"]}]
    return parse_genome({
        "name": "lit-msce-2shot", "components": comps, "detectors": _extremes(), "phases": phases,
        "notes": "2-shot MS-SECE / PSCE (ESSCIRC 2013 6649157 Fig. 2(b); JSSC 2014 6827231 Fig. 3(c), eq. 3 with "
                 "N = 2; JSSC 2012 6227309). Equal-energy shots of 0.25 and 0.5 x pi*sqrt(L1*Cp) separated by "
                 "an 8 us demagnetization interval into out."})


def s3bi_3step() -> Genome:
    """Parallel Synchronized Triple Bias-Flip (Liang, Zhao and Zhao, IEEE TPEL 2019, 8315509, Figs. 4-5;
    Chen, Wang and Guo, IEEE TPEL 2022, 9829323, Fig. 3): one shared inductor L1 in series with an auxiliary
    bias capacitor Cb (self-sustained at Vb, energy-neutral over a cycle by eq. (7)) flips the piezo voltage in
    three resonant steps per peak (+Vb, 0, -Vb downstairs at Z1; -Vb, 0, +Vb upstairs at Z2 = 6 phases total)."""
    step = {"dur_kind": "lc", "dur": 1.0, "lc": ["L1", "Cp"]}
    comps = (_bridge()
             + [{"id": "L1", "type": "L", "nodes": ["pzp", "lx"], "value": 330e-6},
                {"id": "C1", "type": "C", "nodes": ["ca", "cb"], "value": 200e-9}]
             + _tg("SA", "lx", "ca") + _tg("SB", "pzn", "cb")        # +Vb bias
             + _tg("SC", "lx", "cb") + _tg("SD", "pzn", "ca")        # -Vb bias
             + _tg("SE", "lx", "pzn"))                               # 0 V bias
    pos_b, neg_b, zero_b = _sw("SA", "SB"), _sw("SC", "SD"), _sw("SE")
    return parse_genome({
        "name": "lit-s3bi-3step", "components": comps, "detectors": _PEAK,
        "phases": [dict(step, id="P1", trigger="Z1", switches=pos_b),
                   dict(step, id="P2", trigger="end:P1", switches=zero_b),
                   dict(step, id="P3", trigger="end:P2", switches=neg_b),
                   dict(step, id="N1", trigger="Z2", switches=neg_b),
                   dict(step, id="N2", trigger="end:N1", switches=zero_b),
                   dict(step, id="N3", trigger="end:N2", switches=pos_b)],
        "notes": "Parallel Synchronized Triple Bias-Flip P-S3BF / S3BI (TPEL 2019 8315509 Figs. 4-5; TPEL 2022 "
                 "9829323 Fig. 3). Three chained L-Cp resonant sub-flips per transition (+Vb, 0, -Vb and mirror) "
                 "sharing L1 = 330 uH and energy-neutral auxiliary bias capacitor C1 = 5 Cp."})


def greinacher_doubler() -> Genome:
    """AC-coupled Greinacher / Villard voltage-doubler rectifier (Ramadass and Chandrakasan, JSSC 2010, 5357551,
    Fig. 2(b); Lu and Boussaid, TPEL 2015, 7084647, Fig. 2(b)): clamping capacitor C1 shifts the piezo waveform
    above ground via D1(0->vc) on the negative half cycle and delivers charge at 2x voltage swing through
    D2(vc->out) on the positive half cycle."""
    comps = [{"id": "C1", "type": "C", "nodes": ["pzp", "vc"], "value": 200e-9},
             {"id": "D1", "type": "D", "nodes": ["0", "vc"], "model": "DACT"},
             {"id": "D2", "type": "D", "nodes": ["vc", "out"], "model": "DACT"},
             {"id": "R1", "type": "R", "nodes": ["pzn", "0"], "value": 1.0}]
    return parse_genome({
        "name": "lit-greinacher-doubler", "components": comps,
        "notes": "Greinacher / Villard AC-coupled voltage-doubler rectifier (JSSC 2010 5357551 Fig. 2(b); "
                 "TPEL 2015 7084647 Fig. 2(b)). Series clamp capacitor C1 doubles the MPP output voltage to Voc."})


def cockcroft_cw2() -> Genome:
    """Two-stage Cockcroft-Walton voltage-multiplier rectifier (Chamanian et al., IEEE TCAS-I 2019, 8667860;
    Yue and Du, IEEE TPEL 2025, 10852186, Sec. I passive multiplier cold-start): two cascaded flying/DC capacitor
    stages boost sub-threshold piezo open-circuit voltages up to 4x swing without active control."""
    comps = [{"id": "C1", "type": "C", "nodes": ["pzp", "v1"], "value": 200e-9},
             {"id": "C2", "type": "C", "nodes": ["v2", "0"], "value": 200e-9},
             {"id": "C3", "type": "C", "nodes": ["pzp", "v3"], "value": 200e-9},
             {"id": "D1", "type": "D", "nodes": ["0", "v1"], "model": "DSCH"},
             {"id": "D2", "type": "D", "nodes": ["v1", "v2"], "model": "DSCH"},
             {"id": "D3", "type": "D", "nodes": ["v2", "v3"], "model": "DSCH"},
             {"id": "D4", "type": "D", "nodes": ["v3", "out"], "model": "DSCH"},
             {"id": "R1", "type": "R", "nodes": ["pzn", "0"], "value": 1.0}]
    return parse_genome({
        "name": "lit-cockcroft-cw2", "components": comps,
        "notes": "2-stage Cockcroft-Walton passive voltage-multiplier rectifier for low-Voc piezo cold-start "
                 "(TCAS-I 2019 8667860; TPEL 2025 10852186 Sec. I). Passive Schottky cascade ladder."})


def karthaus_multiplier() -> Genome:
    """Full-wave symmetric Delon / Karthaus dual-capacitor voltage-doubler bridge (Ochi and Koizumi, IECON 2017,
    8216241, Fig. 4; Yue and Du, TPEL 2025, 10852186, Sec. I; Ramadass and Chandrakasan, JSSC 2010, 5357551):
    C1(pzn, out) and C2(pzn, 0) hold pzn at Vout/2 while D1(pzp->out) and D2(0->pzp) pump charge on both half
    cycles to double the rectified output voltage symmetrically."""
    comps = [{"id": "C1", "type": "C", "nodes": ["pzn", "out"], "value": 200e-9},
             {"id": "C2", "type": "C", "nodes": ["pzn", "0"], "value": 200e-9},
             {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
             {"id": "D2", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"}]
    return parse_genome({
        "name": "lit-karthaus-multiplier", "components": comps,
        "notes": "Symmetric full-wave voltage-doubler / charge-pump bridge (JSSC 2010 5357551; IECON 2017 "
                 "8216241 Fig. 4; TPEL 2025 10852186). Capacitive midpoint divider on pzn with half-bridge D1-D2."})


def nvc_active_fbr() -> Genome:
    """Two-stage Negative Voltage Converter (NVC) plus series Active Diode rectifier (Hehn et al., JSSC 2012,
    6227309, Fig. 4; Ciftci et al., CICC 2019, 8780232, Fig. 4(a); Shang et al., EDSSC 2019, 8754463, Fig. 2):
    cross-coupled MOS NVC stage rectifies AC piezo voltage onto intermediate node vrec, followed by a single
    comparator-driven active diode D5(vrec->out) blocking reverse current from the storage capacitor."""
    comps = (_bridge(out="vrec")
             + [{"id": "C1", "type": "C", "nodes": ["vrec", "0"], "value": 500e-12},
                {"id": "D5", "type": "D", "nodes": ["vrec", "out"], "model": "DACT"}])
    return parse_genome({
        "name": "lit-nvc-active-fbr", "components": comps,
        "notes": "Two-stage NVC + series active-diode rectifier (JSSC 2012 6227309 Fig. 4; CICC 2019 8780232 "
                 "Fig. 4(a); EDSSC 2019 8754463 Fig. 2). Low-drop full-wave NVC onto vrec isolated from out by D5."})


def cp_reset_sor() -> Genome:
    """Switch-Only Rectifier (SOR) / automatic Cp-resetting rectifier (Ramadass and Chandrakasan, JSSC 2010,
    5357551, Fig. 4; Do et al., IEEE TVLSI 2015, 6783749, Figs. 2(b), 3-4; Chen et al., JSSC 2017, 8057981,
    Fig. 2(b)): inductorless, capacitor-less synchronized shorting switch across the piezo terminals resets Cp
    to 0 V at the end of each conduction half cycle, doubling ideal extracted power over an FBR."""
    rst = {"switches": _sw("S1"), "dur_kind": "abs", "dur": 3e-6}
    return parse_genome({
        "name": "lit-cp-reset-sor", "components": _bridge() + _tg("S1", "pzp", "pzn"),
        "detectors": _PEAK,
        "phases": [dict(rst, id="R1", trigger="Z1"), dict(rst, id="R2", trigger="Z2")],
        "notes": "Switch-Only Rectifier / automatic Cp-resetting rectifier (JSSC 2010 5357551 Fig. 4; TVLSI 2015 "
                 "6783749 Figs. 3-4; JSSC 2017 8057981 Fig. 2(b)). Resets Cp at current zero crossings."})


def split_s_sshi() -> Genome:
    """Load-independent Split-Series-SSHI (Wang et al., IEEE TCAS-I 2026, 11272442, Figs. 2(a), 6-7): decouples
    S-SSHI into a one-shot buck-boost energy extraction from Vmax down to V_MPP (phase E), freewheeling inductor
    discharge into out through D1-D2 (phase D), and bidirectional Cp-L1 half-period voltage inversion (phase I),
    achieving load-independent single-stage harvesting."""
    comps = ([{"id": "L1", "type": "L", "nodes": ["lx", "ly"], "value": 680e-6},
              {"id": "D1", "type": "D", "nodes": ["0", "lx"], "model": "DACT"},
              {"id": "D2", "type": "D", "nodes": ["ly", "out"], "model": "DACT"}]
             + _tg("SP", "pzp", "lx") + _tg("GN", "pzn", "0")
             + _tg("SN", "pzn", "lx") + _tg("GP", "pzp", "0")
             + _tg("SL", "ly", "0")
             + _lag("R1", "C1"))
    pos_sw, neg_sw = _sw("SP", "GN", "SL"), _sw("SN", "GP", "SL")
    phases = []
    for tag, z, sw in (("P", "Z1", pos_sw), ("N", "Z2", neg_sw)):
        phases += [{"id": f"{tag}E", "trigger": z, "switches": sw, "dur_kind": "lc", "dur": 0.25, "lc": ["L1", "Cp"]},
                   {"id": f"{tag}D", "trigger": f"end:{tag}E", "switches": [], "dur_kind": "abs", "dur": 6e-6},
                   {"id": f"{tag}I", "trigger": f"end:{tag}D", "switches": sw, "dur_kind": "lc", "dur": 1.0,
                    "lc": ["L1", "Cp"]}]
    return parse_genome({
        "name": "lit-split-s-sshi", "components": comps, "detectors": _extremes(), "phases": phases,
        "notes": "Load-independent Split-S-SSHI (TCAS-I 2026 11272442 Figs. 2(a), 7). Decouples one-shot "
                 "buck-boost extraction (E), freewheeling load delivery via D1-D2 (D), and L-Cp inversion (I)."})


def bipolar_recless_sshi() -> Genome:
    """Bipolar rectifier-less Series-SSHI (Qiu, Maniyil, Peng, van der Ham and Du, IEEE TPEL 2025, 11027470,
    Figs. 4, 6, 8): eliminates the 4-diode bridge by transferring energy directly into out on both positive and
    negative peaks with only one switch and one ground-return diode in each resonant loop (S1 + D1 at Z1;
    S2 + D2 at Z2)."""
    flip = {"dur_kind": "lc", "dur": 1.1, "lc": ["L1", "Cp"]}
    comps = ([{"id": "L1", "type": "L", "nodes": ["pzp", "lx"], "value": 1e-3},
              {"id": "D1", "type": "D", "nodes": ["0", "pzn"], "model": "DSCH"},
              {"id": "D2", "type": "D", "nodes": ["0", "lx"], "model": "DSCH"}]
             + _tg("S1", "lx", "out")
             + _tg("S2", "pzn", "out")
             + _lag("R1", "C1"))
    return parse_genome({
        "name": "lit-bipolar-recless-sshi", "components": comps, "detectors": _extremes(),
        "phases": [dict(flip, id="FP", trigger="Z1", switches=_sw("S1")),
                   dict(flip, id="FN", trigger="Z2", switches=_sw("S2"))],
        "notes": "Bipolar rectifier-less S-SSHI, BiReL-SSHI (TPEL 2025 11027470 Figs. 4, 8). Dual-polarity "
                 "direct AC-DC resonant transfer into out with one switch pair and one diode per half cycle."})


def piling_up_recless() -> Genome:
    """Adaptive Piling-Up Rectifier-Less SSHI (Qiu, Peng, Yue, Reverter and Du, IEEE TPEL 2026, 11498470,
    Figs. 4-5): three unidirectional diode-blocked resonant loops on one series inductor L1 — Loop 1 (D1-S1 to
    out) transfers energy at the positive peak without back-feed from high Vout, Loop 3 (D3-S3 to 0) completes
    positive voltage piling-up inversion, and Loop 2 (D2-S2 from 0) inverts the negative peak."""
    lc = lambda dur: {"dur_kind": "lc", "dur": dur, "lc": ["L1", "Cp"]}
    comps = ([{"id": "L1", "type": "L", "nodes": ["pzp", "vpl"], "value": 1e-3},
              {"id": "R2", "type": "R", "nodes": ["pzn", "0"], "value": 1.0},
              {"id": "D1", "type": "D", "nodes": ["vpl", "vd"], "model": "DSCH"},
              {"id": "S1", "type": "S", "nodes": ["vd", "out"]},
              {"id": "D2", "type": "D", "nodes": ["0", "vn"], "model": "DSCH"},
              {"id": "S2", "type": "S", "nodes": ["vn", "vpl"]},
              {"id": "D3", "type": "D", "nodes": ["vpl", "vp"], "model": "DSCH"},
              {"id": "S3", "type": "S", "nodes": ["vp", "0"]}]
             + _lag("R1", "C1"))
    return parse_genome({
        "name": "lit-piling-up-recless", "components": comps, "detectors": _extremes(),
        "phases": [dict(lc(0.7), id="PT", trigger="Z1", switches=["S1"]),
                   dict(lc(1.0), id="PP", trigger="end:PT", switches=["S3"]),
                   dict(lc(1.1), id="NP", trigger="Z2", switches=["S2"])],
        "notes": "Adaptive piling-up rectifier-less SSHI, APReL-SSHI (TPEL 2026 11498470 Figs. 4-5). Diode-blocked "
                 "unidirectional transfer loop (D1-S1), piling-up loop (D3-S3), and negative flip loop (D2-S2)."})


def sbfr_self_bias() -> Genome:
    """Self-Bias-Flip Rectifier with charge recycle and reuse on a grounded reservoir capacitor (Yue and Du,
    JSSC 2023, 10087320, Figs. 2-3; Li et al., TPEL 2023, 10153668 and JSSC 2024, 10365390, Fig. 4; Angelov and
    Nielsen-Lonn, JSSC 2020, 9042218): inductorless 6-phase flip that recycles half of Cp's charge onto grounded
    capacitor C1(cb, 0), clears Cp via S0, and re-injects C1's charge onto the opposite piezo terminal."""
    t = 3e-6
    comps = (_bridge()
             + [{"id": "C1", "type": "C", "nodes": ["cb", "0"], "value": 120e-9}]
             + _tg("SP", "pzp", "cb") + _tg("SN", "pzn", "cb") + _tg("S0", "pzp", "pzn"))
    ph = lambda pid, trig, sw: {"id": pid, "trigger": trig, "switches": sw, "dur_kind": "abs", "dur": t}
    return parse_genome({
        "name": "lit-sbfr-self-bias", "components": comps, "detectors": _PEAK,
        "phases": [ph("P1", "Z1", _sw("SP")), ph("P2", "end:P1", _sw("S0")), ph("P3", "end:P2", _sw("SN")),
                   ph("N1", "Z2", _sw("SN")), ph("N2", "end:N1", _sw("S0")), ph("N3", "end:N2", _sw("SP"))],
        "notes": "Inductorless Self-Bias-Flip / SSHSC with grounded charge-recycle capacitor (JSSC 2023 10087320 "
                 "Fig. 3; JSSC 2024 10365390 Fig. 4). Eliminates floating-cap bottom-plate loss with 3 TGs."})


def sice_complete() -> Genome:
    """Synchronous Inversion and Complete Charge Extraction (Chen, Pranoto, Chen and Wu, IEEE TPEL 2023, 10238830,
    Figs. 1(c), 2-3; Qiu, Wei, Sui and Shao, IEEE TPEL 2025, 10962553, Fig. 4 and IUS 2025, 11201854): combines
    half-period SSHI voltage inversion at the negative peak (Z2, dur = 1.0 lc) to double voltage swing with
    quarter-period complete SECE charge extraction at the positive peak (Z1, dur = 0.5 lc) followed by clamped
    inductor delivery into out."""
    comps = ([{"id": "L1", "type": "L", "nodes": ["pzp", "lx"], "value": 1e-3},
              {"id": "R2", "type": "R", "nodes": ["pzn", "0"], "value": 1.0},
              {"id": "S2", "type": "S", "nodes": ["lx", "u"]},
              {"id": "D1", "type": "D", "nodes": ["u", "out"], "model": "DACT"}]
             + _tg("S1", "lx", "0")
             + _tg("S3", "pzp", "0")
             + _lag("R1", "C1"))
    return parse_genome({
        "name": "lit-sice-complete", "components": comps, "detectors": _extremes(),
        "phases": [{"id": "BF", "trigger": "Z2", "switches": _sw("S1"), "dur_kind": "lc", "dur": 1.0,
                    "lc": ["L1", "Cp"]},
                   {"id": "HC", "trigger": "Z1", "switches": _sw("S1"), "dur_kind": "lc", "dur": 0.5,
                    "lc": ["L1", "Cp"]},
                   {"id": "HL", "trigger": "end:HC", "switches": ["S2"] + _sw("S3"), "dur_kind": "abs",
                    "dur": 12e-6}],
        "notes": "Single-inductor SICE (TPEL 2023 10238830 Figs. 2-3; TPEL 2025 10962553; IUS 2025 11201854). "
                 "Half-period bias-flip at Z2 (BF), quarter-period complete extraction at Z1 (HC), and clamped "
                 "freewheeling delivery into out (HL)."})


def iece_indirect() -> Genome:
    """Load-independent Indirect Electric Charge Extraction (Wang, Zhang, Guo and Leung, IEEE TPEL 2026, 11477099,
    Figs. 2-3, 6): removes the NVC bridge and introduces intermediate buffer/flipping capacitor C1(cm, 0) = 3 Cp.
    At Z1, Cp-L1-C1 series resonance (PF) inverts Cp while transferring charge onto C1; C1 then empties into L1
    in a quarter L1-C1 period (CE), L1 delivers to out (CD), and at Z2 Cp-L1 flips back to positive (NF)."""
    comps = ([{"id": "L1", "type": "L", "nodes": ["lx", "ly"], "value": 470e-6},
              {"id": "C1", "type": "C", "nodes": ["cm", "0"], "value": 120e-9},
              {"id": "R2", "type": "R", "nodes": ["pzn", "0"], "value": 1.0},
              {"id": "S3", "type": "S", "nodes": ["ly", "0"]},
              {"id": "S4", "type": "S", "nodes": ["cm", "ly"]},
              {"id": "S5", "type": "S", "nodes": ["lx", "u"]},
              {"id": "D1", "type": "D", "nodes": ["u", "out"], "model": "DACT"}]
             + _tg("S1", "pzp", "lx")
             + _tg("S2", "lx", "0")
             + _lag("R1", "C2"))
    return parse_genome({
        "name": "lit-iece-indirect", "components": comps, "detectors": _extremes(),
        "phases": [{"id": "PF", "trigger": "Z1", "switches": _sw("S1") + ["S4"], "dur_kind": "lc", "dur": 0.87,
                    "lc": ["L1", "Cp"]},
                   {"id": "CE", "trigger": "end:PF", "switches": _sw("S2") + ["S4"], "dur_kind": "lc", "dur": 0.5,
                    "lc": ["L1", "C1"]},
                   {"id": "CD", "trigger": "end:CE", "switches": ["S3", "S5"], "dur_kind": "abs", "dur": 12e-6},
                   {"id": "NF", "trigger": "Z2", "switches": _sw("S1") + ["S3"], "dur_kind": "lc", "dur": 1.0,
                    "lc": ["L1", "Cp"]}],
        "notes": "Indirect Electric Charge Extraction, IECE (TPEL 2026 11477099 Figs. 2-3, 6; L = 470 uH, "
                 "C1 = 120 nF = 3 Cp). Phases PF (Cp-L1-C1 SSHIC flip), CE (quarter L1-C1 extraction), CD "
                 "(freewheel to out), and NF (negative L1-Cp flip)."})


def twomode_doubler_sshi() -> Genome:
    """Two-mode voltage-doubler + parallel bias-flip hybrid rectifier for low-Voc cold startup (Yue and Du,
    IEEE TPEL 2025, 10852186, Sec. II; Kawai, Kushino and Koizumi, IECON 2015, 7392250, Fig. 3 VD-SSHI): pairs an
    AC-coupled Greinacher voltage-doubler rectifier (C1, D1, D2) for passive low-Voc startup with a parallel
    inductive bias-flip branch (L1, S1) across the piezo triggered at the end of each doubler conduction half cycle."""
    flip = {"switches": _sw("S1"), "dur_kind": "lc", "dur": 1.0, "lc": ["L1", "Cp"]}
    comps = ([{"id": "C1", "type": "C", "nodes": ["pzp", "vc"], "value": 200e-9},
              {"id": "D1", "type": "D", "nodes": ["0", "vc"], "model": "DACT"},
              {"id": "D2", "type": "D", "nodes": ["vc", "out"], "model": "DACT"},
              {"id": "R1", "type": "R", "nodes": ["pzn", "0"], "value": 1.0},
              {"id": "L1", "type": "L", "nodes": ["pzp", "lx"], "value": 680e-6}]
             + _tg("S1", "lx", "pzn"))
    dets = [{"id": "Z1", "plus": "out", "minus": "vc", "edge": "rise"},
            {"id": "Z2", "plus": "vc", "minus": "0", "edge": "rise"}]
    return parse_genome({
        "name": "lit-twomode-doubler-sshi", "components": comps, "detectors": dets,
        "phases": [dict(flip, id="F1", trigger="Z1"), dict(flip, id="F2", trigger="Z2")],
        "notes": "Two-mode voltage-doubler + parallel bias-flip rectifier (TPEL 2025 10852186; IECON 2015 "
                 "7392250). Passive voltage doubler lowers cold-start Voc threshold; L1-S1 bias-flips Cp."})


def resonant_doubler_sshi() -> Genome:
    """Full-wave voltage-doubling Series-SSHI rectifier (Ochi and Koizumi, IECON 2017, 8216241, Fig. 5; Xia et al.,
    IEEE TPEL 2022, 9601194, Fig. 2): series resonant branch (L1, S1) feeds a Delon full-wave voltage-doubler
    output stage (C1(pzn, out), C2(pzn, 0), D1, D2), halving the rectifier diode drops in the LC flip loop."""
    flip = {"switches": _sw("S1"), "dur_kind": "lc", "dur": 1.0, "lc": ["L1", "Cp"]}
    comps = ([{"id": "L1", "type": "L", "nodes": ["pzp", "lx"], "value": 680e-6},
              {"id": "C1", "type": "C", "nodes": ["pzn", "out"], "value": 200e-9},
              {"id": "C2", "type": "C", "nodes": ["pzn", "0"], "value": 200e-9},
              {"id": "D1", "type": "D", "nodes": ["rx", "out"], "model": "DACT"},
              {"id": "D2", "type": "D", "nodes": ["0", "rx"], "model": "DACT"}]
             + _tg("S1", "lx", "rx")
             + _lag("R1", "C3"))
    return parse_genome({
        "name": "lit-resonant-doubler-sshi", "components": comps, "detectors": _extremes(),
        "phases": [dict(flip, id="F1", trigger="Z1"), dict(flip, id="F2", trigger="Z2")],
        "notes": "Full-wave voltage-doubling S-SSHI rectifier (IECON 2017 8216241 Fig. 5; TPEL 2022 9601194 "
                 "Fig. 2). Series L1-S1 branch into Delon capacitive-midpoint voltage doubler."})


def dualphase_sc() -> Genome:
    """Dual-Phase Switched-Capacitor rectifier with Cp reuse (Xu, Mao, Sun and Ma, IEEE TCAS-II 2026, 11511793,
    Figs. 2(b), 3): reuses Cp as an active flying capacitor in series with C1 to pump charge directly into out
    during the extracting sub-phase (P1/N1), clears residual Cp charge (P2/N2), and invests C1 back across Cp
    in opposite polarity (P3/N3)."""
    t = 3e-6
    comps = (_bridge()
             + [{"id": "C1", "type": "C", "nodes": ["cf1", "cf2"], "value": 40e-9}]
             + _tg("SA", "pzp", "cf1") + _tg("SB", "cf2", "out")
             + _tg("SC", "pzn", "cf1") + _tg("SD", "pzp", "cf2")
             + _tg("SE", "pzp", "pzn") + _tg("SF", "pzn", "cf2"))
    ph = lambda pid, trig, sw: {"id": pid, "trigger": trig, "switches": sw, "dur_kind": "abs", "dur": t}
    dets = [{"id": "Z1", "plus": "out", "minus": "pzp", "edge": "rise", "hyst": 0.05},
            {"id": "Z2", "plus": "out", "minus": "pzn", "edge": "rise", "hyst": 0.05}]
    return parse_genome({
        "name": "lit-dualphase-sc", "components": comps, "detectors": dets,
        "phases": [ph("P1", "Z1", _sw("SA", "SB")), ph("P2", "end:P1", _sw("SE")),
                   ph("P3", "end:P2", _sw("SC", "SD")),
                   ph("N1", "Z2", _sw("SC", "SB")), ph("N2", "end:N1", _sw("SE")),
                   ph("N3", "end:N2", _sw("SA", "SF"))],
        "notes": "Dual-Phase Switched-Capacitor rectifier, DPSC (TCAS-II 2026 11511793 Figs. 2(b), 3). Stacks Cp "
                 "and C1 into out during extracting sub-phase, resets Cp, and invests C1 in reverse polarity."})


def hybrid_sshi_sece() -> Genome:
    """Self-powered Series-SSHI and SECE hybrid rectifier (Xia et al., IEEE TPEL 2021, 9136753, Figs. 2-3;
    Wang et al., IEEE TIE 2025, 10713428, Fig. 1): operates in S-SSHI resonant transfer mode on the positive
    peak (Z1, dur = 1.0 lc into out) for high peak power and in quarter-period SECE extraction + freewheeling
    mode on the negative peak (Z2, dur = 0.5 lc + delivery to out) to widen the optimal rectified voltage range."""
    comps = ([{"id": "L1", "type": "L", "nodes": ["pzp", "lx"], "value": 820e-6},
              {"id": "R2", "type": "R", "nodes": ["pzn", "0"], "value": 1.0},
              {"id": "S3", "type": "S", "nodes": ["pzp", "u"]},
              {"id": "D1", "type": "D", "nodes": ["u", "out"], "model": "DACT"}]
             + _tg("S1", "lx", "out")
             + _tg("S2", "lx", "0")
             + _lag("R1", "C1"))
    return parse_genome({
        "name": "lit-hybrid-sshi-sece", "components": comps, "detectors": _extremes(),
        "phases": [{"id": "PS", "trigger": "Z1", "switches": _sw("S1"), "dur_kind": "lc", "dur": 1.0,
                    "lc": ["L1", "Cp"]},
                   {"id": "NE", "trigger": "Z2", "switches": _sw("S2"), "dur_kind": "lc", "dur": 0.5,
                    "lc": ["L1", "Cp"]},
                   {"id": "ND", "trigger": "end:NE", "switches": _sw("S2") + ["S3"], "dur_kind": "abs",
                    "dur": 12e-6}],
        "notes": "Asymmetric S-SSHI + SECE hybrid rectifier (TPEL 2021 9136753 Figs. 2-3; TIE 2025 10713428). "
                 "Combines S-SSHI peak power on Z1 with SECE wide voltage range on Z2."})


def sshci_cap_ind() -> Genome:
    """Synchronized Switch Harvesting on Capacitor-Inductor two-step resonant flip (Ciftci et al., CICC 2019,
    8780232, Figs. 1-2 and IEEE TCAS-I 2021, 9343283, Figs. 2-3; Lallart et al., TUFFC 2010, 5417187, Figs. 1-2):
    transfers Cp's residual energy through a small 68 uH inductor L1 into C1 = Cp (P1), shorts Cp (P2), and
    resonantly restores C1's energy into Cp in reverse polarity (P3), downsizing L1 to tens of uH."""
    step = {"dur_kind": "lc", "dur": 0.71, "lc": ["L1", "C1"]}     # Cp in series with C1 = Cp: sqrt(1/2) half-period
    comps = (_bridge()
             + [{"id": "L1", "type": "L", "nodes": ["lx", "cf1"], "value": 68e-6},
                {"id": "C1", "type": "C", "nodes": ["cf1", "cf2"], "value": 40e-9}]
             + _tg("SA", "pzp", "lx") + _tg("SB", "pzn", "cf2")
             + _tg("SC", "pzp", "cf2") + _tg("SD", "pzn", "lx")
             + _tg("SE", "pzp", "pzn"))
    straight, crossed, short = _sw("SA", "SB"), _sw("SC", "SD"), _sw("SE")
    return parse_genome({
        "name": "lit-sshci-cap-ind", "components": comps, "detectors": _PEAK,
        "phases": [dict(step, id="P1", trigger="Z1", switches=straight),
                   {"id": "P2", "trigger": "end:P1", "switches": short, "dur_kind": "abs", "dur": 1.5e-6},
                   dict(step, id="P3", trigger="end:P2", switches=crossed),
                   dict(step, id="N1", trigger="Z2", switches=crossed),
                   {"id": "N2", "trigger": "end:N1", "switches": short, "dur_kind": "abs", "dur": 1.5e-6},
                   dict(step, id="N3", trigger="end:N2", switches=straight)],
        "notes": "Two-step Capacitor-Inductor SSHCI (CICC 2019 8780232 Figs. 1-2; TCAS-I 2021 9343283 Figs. 2-3; "
                 "TUFFC 2010 5417187; L1 = 68 uH, C1 = Cp = 40 nF)."})


def bmrr_single_stage() -> Genome:
    """Single-stage Bias-Flip MPPT Regulating Rectifier (Yue and Du, CICC 2024, 10528996, Fig. 2 and JSSC 2025,
    10758432, Fig. 3): removes the diode bridge and cascades no DC-DC stage; a single inductor L1 performs both
    bias-flip / partial energy capture across the piezo (P1/N1) and gated buck-boost regulated delivery to out
    through S5-D1 (P2/N2)."""
    comps = ([{"id": "L1", "type": "L", "nodes": ["a", "b"], "value": 220e-6},
              {"id": "S5", "type": "S", "nodes": ["b", "u"]},
              {"id": "D1", "type": "D", "nodes": ["u", "out"], "model": "DACT"},
              {"id": "D2", "type": "D", "nodes": ["0", "a"], "model": "DACT"},
              {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
              {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"}]
             + _tg("SA", "pzp", "a") + _tg("SC", "pzn", "b")
             + _tg("SB", "pzn", "a") + _tg("SD", "pzp", "b")
             + _lag("R1", "C1"))
    return parse_genome({
        "name": "lit-bmrr-single-stage", "components": comps, "detectors": _extremes(),
        "phases": [{"id": "P1", "trigger": "Z1", "switches": _sw("SA", "SC"), "dur_kind": "lc", "dur": 0.85,
                    "lc": ["L1", "Cp"]},
                   {"id": "P2", "trigger": "end:P1", "switches": ["S5"], "dur_kind": "abs", "dur": 8e-6},
                   {"id": "N1", "trigger": "Z2", "switches": _sw("SB", "SD"), "dur_kind": "lc", "dur": 0.85,
                    "lc": ["L1", "Cp"]},
                   {"id": "N2", "trigger": "end:N1", "switches": ["S5"], "dur_kind": "abs", "dur": 8e-6}],
        "notes": "Single-stage Bias-Flip MPPT Regulating Rectifier, BMRR (CICC 2024 10528996 Fig. 2; JSSC 2025 "
                 "10758432 Fig. 3). Bridge-less H-bridge bias-flip + gated single-stage regulated delivery S5-D1."})


# ---------------------------------------------------------------- extended v2-DSL champion IEEE circuits

def ext_fcr_7phase() -> Genome:
    """7-phase Flipping-Capacitor Rectifier (Chen, Law, Mak, Ki and Martins, ISSCC 2017, 7870416, Fig. 22.2.2;
    JSSC 2017, 8057981, Sec. III): two binary-weighted flying capacitor banks (C1 = 3 Cp, C2 = 6 Cp) reconfigured
    in 7 monotonic voltage steps per transition (C1+C2 series, C2, C1, short, -C1, -C2, -(C1+C2) series = 14
    phases total, 20 switches)."""
    t = 1.5e-6
    comps = (_bridge()
             + [{"id": "C1", "type": "C", "nodes": ["c1a", "c1b"], "value": 120e-9},
                {"id": "C2", "type": "C", "nodes": ["c2a", "c2b"], "value": 240e-9}]
             + _tg("S1A", "pzp", "c1a") + _tg("S1B", "c1b", "pzn")
             + _tg("S2A", "pzp", "c2a") + _tg("S2B", "c2b", "pzn")
             + _tg("S1C", "pzp", "c1b") + _tg("S1D", "c1a", "pzn")
             + _tg("S2C", "pzp", "c2b") + _tg("S2D", "c2a", "pzn")
             + _tg("SS", "c1b", "c2a")
             + _tg("SE", "pzp", "pzn"))
    ptc = [_sw("S1A", "SS", "S2B"), _sw("S2A", "S2B"), _sw("S1A", "S1B"), _sw("SE"),
           _sw("S1C", "S1D"), _sw("S2C", "S2D"), _sw("S2C", "SS", "S1D")]
    ntc = ptc[::-1]

    def chain(tag: str, trig: str, seq: List[List[str]]) -> List[dict]:
        return [{"id": f"{tag}{i + 1}", "trigger": trig if i == 0 else f"end:{tag}{i}", "switches": sw,
                 "dur_kind": "abs", "dur": t} for i, sw in enumerate(seq)]

    return parse_genome({
        "name": "ext-fcr-7phase", "components": comps, "detectors": _PEAK,
        "phases": chain("P", "Z1", ptc) + chain("N", "Z2", ntc),
        "notes": "7-phase Flipping-Capacitor Rectifier, FCR (ISSCC 2017 7870416 Fig. 22.2.2; JSSC 2017 8057981 "
                 "Fig. 6). 14 phases and 20 switches across series, single, short, and crossed states."})


def ext_multistep_bf_5step() -> Genome:
    """5-step Multi-Step Bias-Flip Rectifier (Javvaji, Singhal, Menezes, Chauhan and Pavan, ESSCIRC 2018, 8494272,
    Fig. 3; JSSC 2019, 8741086, Fig. 3; Lbf = 47 uH): uses storage rail out during bias-flipping in 5 steps per
    transition (two charge/ZCS-discharge extraction steps to out, one resonant zero-crossing flip, and two
    charge/ZCS-discharge investment steps from out = 9 phases per half cycle, 18 phases total)."""
    comps = (_bridge()
             + [{"id": "L1", "type": "L", "nodes": ["a", "b"], "value": 47e-6},
                {"id": "S1", "type": "S", "nodes": ["b", "u"]},
                {"id": "D5", "type": "D", "nodes": ["u", "out"], "model": "DACT"},
                {"id": "D6", "type": "D", "nodes": ["0", "a"], "model": "DACT"}]
             + _tg("SA", "pzp", "a") + _tg("SC", "pzn", "b")
             + _tg("SB", "pzn", "a") + _tg("SD", "pzp", "b")
             + _tg("SO", "out", "a") + _tg("SG", "0", "b"))

    def half(tag: str, trig: str, cp_sw: List[str]) -> List[dict]:
        inv_sw = _sw("SO", "SG")
        return [
            {"id": f"{tag}1C", "trigger": trig, "switches": cp_sw, "dur_kind": "lc", "dur": 0.18, "lc": ["L1", "Cp"]},
            {"id": f"{tag}1D", "trigger": f"end:{tag}1C", "switches": ["S1"], "dur_kind": "abs", "dur": 8e-6,
             "until": "zcs:L1"},
            {"id": f"{tag}2C", "trigger": f"end:{tag}1D", "switches": cp_sw, "dur_kind": "lc", "dur": 0.22,
             "lc": ["L1", "Cp"]},
            {"id": f"{tag}2D", "trigger": f"end:{tag}2C", "switches": ["S1"], "dur_kind": "abs", "dur": 8e-6,
             "until": "zcs:L1"},
            {"id": f"{tag}3F", "trigger": f"end:{tag}2D", "switches": cp_sw, "dur_kind": "lc", "dur": 1.0,
             "lc": ["L1", "Cp"]},
            {"id": f"{tag}4C", "trigger": f"end:{tag}3F", "switches": inv_sw, "dur_kind": "abs", "dur": 0.45e-6},
            {"id": f"{tag}4D", "trigger": f"end:{tag}4C", "switches": cp_sw, "dur_kind": "abs", "dur": 8e-6,
             "until": "zcs:L1"},
            {"id": f"{tag}5C", "trigger": f"end:{tag}4D", "switches": inv_sw, "dur_kind": "abs", "dur": 0.45e-6},
            {"id": f"{tag}5D", "trigger": f"end:{tag}5C", "switches": cp_sw, "dur_kind": "abs", "dur": 8e-6,
             "until": "zcs:L1"},
        ]

    dets = [{"id": "Z1", "plus": "out", "minus": "pzp", "edge": "rise", "hyst": 0.05},
            {"id": "Z2", "plus": "out", "minus": "pzn", "edge": "rise", "hyst": 0.05}]
    return parse_genome({
        "name": "ext-multistep-bf-5step", "components": comps, "detectors": dets,
        "phases": half("P", "Z1", _sw("SA", "SC")) + half("N", "Z2", _sw("SB", "SD")),
        "notes": "5-step Multi-Step Bias-Flip Rectifier (ESSCIRC 2018 8494272 Fig. 3; JSSC 2019 8741086 Fig. 3; "
                 "L = 47 uH). 18 phases total with ZCS inductor discharge sub-steps."})


def ext_nstep_sshi_5step() -> Genome:
    """Scalable N-Step Equal-Split SSHI with Nflip = 5 (Jeong et al., ISSCC 2023, 10067389, Fig. 30.1.2; JSSC 2023,
    10231073, Figs. 4-5; low-Q L = 10 uH): splits each bias-flip into Nflip = 5 repeated triangular-current
    extracting pulses to out (PE/NE, repeat=5), a brief Cp-reset short (PR/NR), and Nflip = 5 repeated investing
    pulses from out into the opposite piezo node (PI/NI, repeat=5)."""
    comps = (_bridge()
             + [{"id": "L1", "type": "L", "nodes": ["a", "b"], "value": 10e-6},
                {"id": "D5", "type": "D", "nodes": ["b", "out"], "model": "DACT"},
                {"id": "D6", "type": "D", "nodes": ["0", "a"], "model": "DACT"}]
             + _tg("SAP", "pzp", "a") + _tg("SAN", "pzn", "a")
             + _tg("SBP", "b", "pzp") + _tg("SBN", "b", "pzn")
             + _tg("SO", "out", "a") + _tg("SG", "b", "0")
             + _tg("SR", "pzp", "pzn"))
    phases = [
        {"id": "PE", "trigger": "Z1", "switches": _sw("SAP", "SG"), "dur_kind": "abs", "dur": 0.6e-6,
         "repeat": 5, "gap": 1.8e-6},
        {"id": "PR", "trigger": "end:PE", "switches": _sw("SR"), "dur_kind": "abs", "dur": 1.0e-6},
        {"id": "PI", "trigger": "end:PR", "switches": _sw("SO", "SBN"), "dur_kind": "abs", "dur": 0.35e-6,
         "repeat": 5, "gap": 1.8e-6},
        {"id": "NE", "trigger": "Z2", "switches": _sw("SAN", "SG"), "dur_kind": "abs", "dur": 0.6e-6,
         "repeat": 5, "gap": 1.8e-6},
        {"id": "NR", "trigger": "end:NE", "switches": _sw("SR"), "dur_kind": "abs", "dur": 1.0e-6},
        {"id": "NI", "trigger": "end:NR", "switches": _sw("SO", "SBP"), "dur_kind": "abs", "dur": 0.35e-6,
         "repeat": 5, "gap": 1.8e-6},
    ]
    dets = [{"id": "Z1", "plus": "out", "minus": "pzp", "edge": "rise", "hyst": 0.05},
            {"id": "Z2", "plus": "out", "minus": "pzn", "edge": "rise", "hyst": 0.05}]
    return parse_genome({
        "name": "ext-nstep-sshi-5step", "components": comps, "detectors": dets, "phases": phases,
        "notes": "N-Step Equal-Split SSHI, ES-SSHI with Nflip = 5 and L = 10 uH (ISSCC 2023 10067389 Fig. 30.1.2; "
                 "JSSC 2023 10231073 Figs. 4-5). Uses repeat=5 pulse trains separated by Cp reset."})


def ext_flying_sc_4cap() -> Genome:
    """4-capacitor Input-Output-Flying Switched-Capacitor rectifier (Cheng et al., ISSCC 2026, 11409317,
    Figs. 16.3.1-16.3.3): all four on-chip capacitors C1-C4 have grounded bottom plates (eliminating MOS
    bottom-plate parasitic redistribution loss) while Cp flies across 9 sequential configurations per half-cycle
    transition (18 phases, 18 switches)."""
    t = 2e-6
    comps = (_bridge()
             + [{"id": f"C{i}", "type": "C", "nodes": [f"c{i}", "0"], "value": 40e-9} for i in range(1, 5)]
             + [x for i in range(1, 5) for x in (_tg(f"SP{i}", "pzp", f"c{i}") + _tg(f"SN{i}", "pzn", f"c{i}"))]
             + _tg("S0", "pzp", "pzn"))
    p_seq = ([_sw(f"SP{i}") for i in (1, 2, 3, 4)] + [_sw("S0")] + [_sw(f"SN{i}") for i in (4, 3, 2, 1)])
    n_seq = ([_sw(f"SN{i}") for i in (1, 2, 3, 4)] + [_sw("S0")] + [_sw(f"SP{i}") for i in (4, 3, 2, 1)])

    def chain(tag: str, trig: str, seq: List[List[str]]) -> List[dict]:
        return [{"id": f"{tag}{i + 1}", "trigger": trig if i == 0 else f"end:{tag}{i}", "switches": sw,
                 "dur_kind": "abs", "dur": t} for i, sw in enumerate(seq)]

    return parse_genome({
        "name": "ext-flying-sc-4cap", "components": comps, "detectors": _PEAK,
        "phases": chain("P", "Z1", p_seq) + chain("N", "Z2", n_seq),
        "notes": "4-cap Input-Output-Flying SC rectifier, IOF-SC (ISSCC 2026 11409317 Figs. 16.3.1-16.3.3). "
                 "Grounded on-chip DC capacitors C1-C4 with 9 flip sub-phases per half cycle (18 phases total)."})


def ext_sense_and_track() -> Genome:
    """Sense & Track rectifier-less interface (Jiang, Yue, Ma, Wang and Du, ISSCC 2025, 10904749, Fig. 31.3.2):
    tracks V_MPP within a single cycle by firing repeated inductive transfer pulses (repeat=4) whenever the piezo
    voltage exceeds the MPP reference node vref, terminating pulses early via comparator turn-off (until='det:Z3'
    / 'det:Z4'), followed by a ZCS bias-flip (until='zcs:L1')."""
    comps = ([{"id": "L1", "type": "L", "nodes": ["a", "b"], "value": 470e-6},
              {"id": "D1", "type": "D", "nodes": ["b", "out"], "model": "DACT"},
              {"id": "D2", "type": "D", "nodes": ["0", "a"], "model": "DACT"},
              {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
              {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"},
              {"id": "R1", "type": "R", "nodes": ["out", "vref"], "value": 1e6},
              {"id": "R2", "type": "R", "nodes": ["vref", "0"], "value": 1e6}]
             + _tg("SA", "pzp", "a") + _tg("SC", "pzn", "b")
             + _tg("SB", "pzn", "a") + _tg("SD", "pzp", "b"))
    dets = [{"id": "Z1", "plus": "pzp", "minus": "vref", "edge": "rise", "hyst": 0.05},
            {"id": "Z2", "plus": "pzn", "minus": "vref", "edge": "rise", "hyst": 0.05},
            {"id": "Z3", "plus": "vref", "minus": "pzp", "edge": "rise"},
            {"id": "Z4", "plus": "vref", "minus": "pzn", "edge": "rise"}]
    phases = [
        {"id": "PT", "trigger": "Z1", "switches": _sw("SA", "SC"), "dur_kind": "lc", "dur": 0.25,
         "lc": ["L1", "Cp"], "until": "det:Z3", "repeat": 4, "gap": 80e-6},
        {"id": "PF", "trigger": "end:PT", "switches": _sw("SA", "SC"), "dur_kind": "lc", "dur": 1.0,
         "lc": ["L1", "Cp"], "until": "zcs:L1"},
        {"id": "NT", "trigger": "Z2", "switches": _sw("SB", "SD"), "dur_kind": "lc", "dur": 0.25,
         "lc": ["L1", "Cp"], "until": "det:Z4", "repeat": 4, "gap": 80e-6},
        {"id": "NF", "trigger": "end:NT", "switches": _sw("SB", "SD"), "dur_kind": "lc", "dur": 1.0,
         "lc": ["L1", "Cp"], "until": "zcs:L1"},
    ]
    return parse_genome({
        "name": "ext-sense-and-track", "components": comps, "detectors": dets, "phases": phases,
        "notes": "Sense & Track rectifier-less MPPT harvester (ISSCC 2025 10904749 Fig. 31.3.2). Combines "
                 "repeated tracking transfer pulses (repeat=4) with comparator turn-off (until='det:Z3'/'det:Z4') "
                 "and ZCS bias-flip (until='zcs:L1')."})


def ext_sense_and_set() -> Genome:
    """Adiabatic Sense-and-Set rectifier (Peng et al., ISSCC 2019, 8662341, Fig. 27.2.1; JSSC 2019, 8870215,
    Figs. 3-4): senses dVp/dt via replica capacitor C1(crep) and charge-amplification capacitor C2(ct) through
    shared inductor L1 (PS1, PS2 with ZCS), then executes periodic adiabatic down-conversion harvesting pulses
    every 300 us (repeat=5) across each half cycle to clamp Vp along the dynamic V_MPP trajectory."""
    comps = (_hbridge(470e-6)
             + [{"id": "C2", "type": "C", "nodes": ["crep", "0"], "value": 10e-9},
                {"id": "C3", "type": "C", "nodes": ["ct", "0"], "value": 1e-9}]
             + _tg("SR", "b", "crep")
             + _tg("SG", "a", "0")
             + _tg("ST", "b", "ct"))
    phases = [
        {"id": "PS1", "trigger": "Z1", "switches": _sw("SA", "SR"), "dur_kind": "lc", "dur": 0.5,
         "lc": ["L1", "C2"]},
        {"id": "PS2", "trigger": "end:PS1", "switches": _sw("SG", "ST"), "dur_kind": "lc", "dur": 0.5,
         "lc": ["L1", "C3"], "until": "zcs:L1"},
        {"id": "PH", "trigger": "end:PS2", "switches": _sw("SA", "SC"), "dur_kind": "lc", "dur": 0.2,
         "lc": ["L1", "Cp"], "repeat": 5, "gap": 300e-6},
        {"id": "NH", "trigger": "Z2", "switches": _sw("SB", "SD"), "dur_kind": "lc", "dur": 0.2,
         "lc": ["L1", "Cp"], "repeat": 5, "gap": 300e-6},
    ]
    return parse_genome({
        "name": "ext-sense-and-set", "components": comps, "detectors": _extremes(), "phases": phases,
        "notes": "Adiabatic Sense-and-Set rectifier, SaS (ISSCC 2019 8662341 Fig. 27.2.1; JSSC 2019 8870215 "
                 "Figs. 3-4). Replica capacitor C2 + amplification tank C3 + periodic 300 us harvesting train "
                 "(repeat=5) with ZCS."})


def ext_zcs_p_sshi() -> Genome:
    """Zero-current-switched Parallel SSHI (Wu, Do, Lee and Ha, IEEE TCAS-I 2017, 7778136, Fig. 3; Yue et al.,
    ISSCC 2023, 10067284 and JSSC 2024, 10268425, Fig. 5): parallel SSHI whose bidirectional flip switch opens at
    exact inductor current zero crossing (until='zcs:L1'), eliminating premature cutoff and Coss ring-back."""
    flip = {"switches": _sw("S1"), "dur_kind": "lc", "dur": 1.3, "lc": ["L1", "Cp"], "until": "zcs:L1"}
    comps = (_bridge()
             + [{"id": "L1", "type": "L", "nodes": ["pzp", "x"], "value": 120e-6}]
             + _tg("S1", "x", "pzn"))
    return parse_genome({
        "name": "ext-zcs-p-sshi", "components": comps, "detectors": _PEAK,
        "phases": [dict(flip, id="F1", trigger="Z1"), dict(flip, id="F2", trigger="Z2")],
        "notes": "Zero-current-switched P-SSHI (TCAS-I 2017 7778136 Fig. 3; ISSCC 2023 10067284; JSSC 2024 "
                 "10268425 Fig. 5). Hardware ZCS turn-off (until='zcs:L1') replaces fixed flip timer."})


def ext_zcs_sece() -> Genome:
    """Zero-current-switched Synchronous Electric Charge Extraction (Morel et al., ISSCC 2018, 8310228 and JSSC
    2018, 8469085, Fig. 7; Lee and Kim, ISSCC 2025, 10904519, Fig. 31.2.2): rectifier-less H-bridge SECE with
    synchronous ZCS output switch SDEL (until='zcs:L1') eliminating output diode conduction drop and reverse ring."""
    comps = ([{"id": "L1", "type": "L", "nodes": ["a", "b"], "value": 1e-3},
              {"id": "D2", "type": "D", "nodes": ["0", "a"], "model": "DACT"},
              {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
              {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"}]
             + _tg("SA", "pzp", "a") + _tg("SC", "pzn", "b")
             + _tg("SB", "pzn", "a") + _tg("SD", "pzp", "b")
             + _tg("SDEL", "b", "out")
             + _lag("R1", "C1"))
    phases = [
        {"id": "PE", "trigger": "Z1", "switches": _sw("SA", "SC"), "dur_kind": "lc", "dur": 0.5, "lc": ["L1", "Cp"]},
        {"id": "PD", "trigger": "end:PE", "switches": _sw("SDEL"), "dur_kind": "abs", "dur": 40e-6,
         "until": "zcs:L1"},
        {"id": "NE", "trigger": "Z2", "switches": _sw("SB", "SD"), "dur_kind": "lc", "dur": 0.5, "lc": ["L1", "Cp"]},
        {"id": "ND", "trigger": "end:NE", "switches": _sw("SDEL"), "dur_kind": "abs", "dur": 40e-6,
         "until": "zcs:L1"},
    ]
    return parse_genome({
        "name": "ext-zcs-sece", "components": comps, "detectors": _extremes(), "phases": phases,
        "notes": "Synchronous ZCS SECE (ISSCC 2018 8310228; JSSC 2018 8469085 Fig. 7; ISSCC 2025 10904519). "
                 "Synchronous output switch pair SDEL opened by zero-current detector (until='zcs:L1')."})


def ext_zcs_energy_investing() -> Genome:
    """Energy-investing harvester with hardware zero-current drain sensor (Kwon and Rincon-Mora, ISSCC 2013,
    6487645, Figs. 4.8.1-4.8.3; JSSC 2014, 6879459, Fig. 2): exact v2-DSL encoding of MN's zero-current turn-off
    after battery energy investment (PH with until='zcs:L1') and synchronous PMOS MP battery-charging turn-off
    at zero current (ND with until='zcs:L1')."""
    comps = ([{"id": "L1", "type": "L", "nodes": ["sw", "0"], "value": 330e-6},
              {"id": "R2", "type": "R", "nodes": ["pzn", "0"], "value": 1.0}]
             + _tg("SP", "out", "sw")
             + _tg("SN", "pzp", "sw")
             + _lag("R1", "C1"))
    phases = [
        {"id": "PI", "trigger": "Z1", "switches": _sw("SP"), "dur_kind": "abs", "dur": 1.9e-6},
        {"id": "PH", "trigger": "end:PI", "switches": _sw("SN"), "dur_kind": "lc", "dur": 1.2,
         "lc": ["L1", "Cp"], "until": "zcs:L1"},
        {"id": "NH", "trigger": "Z2", "switches": _sw("SN"), "dur_kind": "lc", "dur": 0.5, "lc": ["L1", "Cp"]},
        {"id": "ND", "trigger": "end:NH", "switches": _sw("SP"), "dur_kind": "abs", "dur": 30e-6,
         "until": "zcs:L1"},
    ]
    return parse_genome({
        "name": "ext-zcs-energy-investing", "components": comps, "detectors": _extremes(), "phases": phases,
        "notes": "ZCS Energy-Investing harvester (ISSCC 2013 6487645 Figs. 4.8.1-4.8.3; JSSC 2014 6879459 Fig. 2). "
                 "True zero-current drain sensor (until='zcs:L1') ends both MN invested flip and MP battery charge."})


def _ext_sshc(k: int) -> Genome:
    d = to_dict(sshc_multi(k, 40e-9))
    d["name"] = f"ext-sshc-{k}cap"
    return parse_genome(d)


def ext_spfcr_split_phase() -> Genome:
    """Split-Phase Flipping-Capacitor Rectifier with 3 flying capacitors in 11 phases per half-cycle = 22 phases
    (Chen, Jiang, Law, Mak, Zeng and Martins, ISSCC 2019, 8662323, Fig. 27.3.2; JSSC 2020, 9089199, Fig. 2):
    maximizes flipping step count per capacitor by interleaving series-stacked states (C1+C2+C3, C1+C2) with
    individual states (C3, C2, C1), short, and reverse-order crossed states."""
    t = 1.5e-6
    comps = (_bridge()
             + [{"id": f"C{i}", "type": "C", "nodes": [f"c{i}a", f"c{i}b"], "value": 40e-9} for i in (1, 2, 3)]
             + [x for i in (1, 2, 3) for x in (
                 _tg(f"S{i}A", "pzp", f"c{i}a") + _tg(f"S{i}B", f"c{i}b", "pzn")
                 + _tg(f"S{i}C", "pzp", f"c{i}b") + _tg(f"S{i}D", f"c{i}a", "pzn"))]
             + _tg("SS1", "c1b", "c2a") + _tg("SS2", "c2b", "c3a")
             + _tg("SE", "pzp", "pzn"))
    ptc = [
        _sw("S1A", "SS1", "SS2", "S3B"),   # +(C1 + C2 + C3)
        _sw("S1A", "SS1", "S2B"),          # +(C1 + C2)
        _sw("S3A", "S3B"),                 # +C3
        _sw("S2A", "S2B"),                 # +C2
        _sw("S1A", "S1B"),                 # +C1
        _sw("SE"),                         # 0
        _sw("S1C", "S1D"),                 # -C1
        _sw("S2C", "S2D"),                 # -C2
        _sw("S3C", "S3D"),                 # -C3
        _sw("S2C", "SS1", "S1D"),          # -(C2 + C1)
        _sw("S3C", "SS2", "SS1", "S1D"),   # -(C3 + C2 + C1)
    ]
    ntc = ptc[::-1]

    def chain(tag: str, trig: str, seq: List[List[str]]) -> List[dict]:
        return [{"id": f"{tag}{i + 1}", "trigger": trig if i == 0 else f"end:{tag}{i}", "switches": sw,
                 "dur_kind": "abs", "dur": t} for i, sw in enumerate(seq)]

    return parse_genome({
        "name": "ext-spfcr-split-phase", "components": comps, "detectors": _PEAK,
        "phases": chain("P", "Z1", ptc) + chain("N", "Z2", ntc),
        "notes": "Split-Phase Flipping-Capacitor Rectifier, SPFCR (ISSCC 2019 8662323 Fig. 27.3.2; JSSC 2020 "
                 "9089199 Fig. 2). 3 flying capacitors across 11 series/individual/crossed phases per half cycle."})


# All 6 circuits formerly in NOT_WRITTEN are now encoded in extended_literature().
FORMERLY_NOT_WRITTEN: Dict[str, str] = {
    "fcr-7phase (ISSCC 2017 7870416)": "ext-fcr-7phase",
    "multi-step bias-flip (ESSCIRC 2018 8494272)": "ext-multistep-bf-5step",
    "N-step equal-split SSHI (ISSCC 2023 10067389)": "ext-nstep-sshi-5step",
    "input-output-flying SC (ISSCC 2026 11409317)": "ext-flying-sc-4cap",
    "sense-and-track rectifier-less (ISSCC 2025 10904749)": "ext-sense-and-track",
    "sense-and-set (ISSCC 2019 8662341)": "ext-sense-and-set",
}

# Kept for backward compatibility with tests importing NOT_WRITTEN; all 6 former entries moved to extended_literature().
NOT_WRITTEN: Dict[str, str] = {}


def literature() -> Dict[str, Genome]:
    """417-token Core GPT compatible published IEEE topologies (100% encodable by core_tokens.encode)."""
    gs = [
        # Original 8 entries
        sshc_1cap(),
        dssh(),
        saece(),
        biased_sece(),
        energy_investing(),
        hybrid_sshi(False),
        hybrid_sshi(True),
        p_sshi_blocked(),
        # 20 new 417-token-compatible IEEE entries
        osece(),
        msce_2shot(),
        s3bi_3step(),
        greinacher_doubler(),
        cockcroft_cw2(),
        karthaus_multiplier(),
        nvc_active_fbr(),
        cp_reset_sor(),
        split_s_sshi(),
        bipolar_recless_sshi(),
        piling_up_recless(),
        sbfr_self_bias(),
        sice_complete(),
        iece_indirect(),
        twomode_doubler_sshi(),
        resonant_doubler_sshi(),
        dualphase_sc(),
        hybrid_sshi_sece(),
        sshci_cap_ind(),
        bmrr_single_stage(),
    ]
    return {g.name: g for g in gs}


def extended_literature() -> Dict[str, Genome]:
    """Champion ISSCC/JSSC/TPEL topologies requiring v2 DSL (> 8 phases, > 16 switches, repeat, or until)."""
    gs = [
        ext_fcr_7phase(),
        ext_multistep_bf_5step(),
        ext_nstep_sshi_5step(),
        ext_flying_sc_4cap(),
        ext_sense_and_track(),
        ext_sense_and_set(),
        ext_zcs_p_sshi(),
        ext_zcs_sece(),
        ext_zcs_energy_investing(),
        _ext_sshc(4),
        _ext_sshc(8),
        ext_spfcr_split_phase(),
    ]
    return {g.name: g for g in gs}


def all_published_circuits() -> Dict[str, Genome]:
    """All 40 hand-encoded published IEEE piezo interface circuits (28 core-compatible + 12 v2-DSL extended)."""
    return {**literature(), **extended_literature()}
