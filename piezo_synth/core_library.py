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


def dssh() -> Genome:
    """Double synchronized switch harvesting (Lallart et al., TUFFC 2008, 4638899, Figs. 1-2): a series SSHI
    front end (S1 and L1 in series with the piezo, into a bridge loading an intermediate capacitor Cint), then
    a buck-boost stage that empties Cint into an inductor L2 and releases it into the output through a diode.
    At each voltage extreme S1 closes for half of the L1-(Cp series Cint) period, then S2 for a quarter of the
    L2-Cint period."""
    half = {"dur_kind": "lc", "dur": 1.0, "lc": ["L1", "Cp"]}           # Cp in series with Cint ~ Cp when Cint ~ 2 Cp
    quarter = {"dur_kind": "lc", "dur": 0.5, "lc": ["L2", "C1"]}
    wait = 0.54e-3                                                       # two waits = a quarter period at 230 Hz
    comps = ([{"id": "S1a", "type": "S", "nodes": ["pzp", "m_s1"]}, {"id": "S1b", "type": "S", "nodes": ["x", "m_s1"]},
              {"id": "L1", "type": "L", "nodes": ["x", "r"], "value": 1e-3}]
             + _bridge(top="r", out="vint")
             + [{"id": "C1", "type": "C", "nodes": ["vint", "0"], "value": 80e-9},
                {"id": "L2", "type": "L", "nodes": ["vint", "y"], "value": 1e-3},
                {"id": "S2", "type": "S", "nodes": ["y", "0"]},
                {"id": "D5", "type": "D", "nodes": ["y", "out"], "model": "DACT"}])
    phases = []
    for tag, trig in (("P", "Z1"), ("N", "Z2")):
        phases += [{"id": f"{tag}W1", "trigger": trig, "switches": [], "dur_kind": "abs", "dur": wait},
                   {"id": f"{tag}W2", "trigger": f"end:{tag}W1", "switches": [], "dur_kind": "abs", "dur": wait},
                   dict(half, id=f"{tag}X", trigger=f"end:{tag}W2", switches=["S1a", "S1b"]),
                   dict(quarter, id=f"{tag}E", trigger=f"end:{tag}X", switches=["S2"])]
    return parse_genome({
        "name": "lit-dssh", "components": comps,
        "detectors": [{"id": "Z1", "plus": "pzp", "minus": "pzn", "edge": "rise"},
                      {"id": "Z2", "plus": "pzp", "minus": "pzn", "edge": "fall"}],
        "phases": phases,
        "notes": "DSSH (TUFFC 2008 4638899 Fig. 1). The paper's DSP switches at the voltage extremes; written as "
                 "the open-circuit voltage's zero crossing plus two delay phases (a quarter period at 230 Hz; one "
                 "delay is capped at 1 ms). The inverting buck-boost of Fig. 1 is written in the non-inverting "
                 "arrangement of the library's SECE so that the output is positive. S1 (an analog switch) is a "
                 "back-to-back pair. Cint = 2 Cp, near the paper's optimum x = 2/(1-gamma0) for low losses."})


# Read but not written, with the reason (inputs for widening the language).
NOT_WRITTEN = {
    "fcr-7phase (ISSCC 2017 7870416)": "21 switches and 7 phases per transition (14 in all): above 16 switches "
                                       "of one type and MAX_PHASES = 8",
    "multi-step bias-flip (ESSCIRC 2018 8494272)": "five steps of two phases each per transition (18 phases); "
                                                   "MAX_PHASES = 8",
}


def literature() -> Dict[str, Genome]:
    gs = [sshc_1cap(), dssh()]
    return {g.name: g for g in gs}
