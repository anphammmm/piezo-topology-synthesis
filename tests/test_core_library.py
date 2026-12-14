"""Hand-encoded published circuits: each must parse, be writable in the circuit language, round-trip, be distinct
from the others and from the evolution library, and say where it was read from. No LTspice."""
import itertools
import re
import unittest
from collections import Counter

from piezo_synth import core_tokens as T
from piezo_synth.circuit import RESERVED_NODES
from piezo_synth.core_grammar import accepts
from piezo_synth.core_library import NOT_WRITTEN, literature
from piezo_synth.evo_genome import genome_hash


def _signature(g, m):
    """Everything but names, with internal nodes renamed by m: components, detectors and the phase tree."""
    node = lambda n: m.get(n, n)
    pin = {x.id: tuple(map(node, x.nodes)) for x in g.components}
    comps = Counter((x.type, x.model if x.type == "D" else "", pin[x.id] if x.type in "DS" else
                     tuple(sorted(pin[x.id]))) for x in g.components)
    dets = {d.id: (node(d.plus), node(d.minus), d.edge, d.hyst > 0) for d in g.detectors}
    by_id = {ph.id: ph for ph in g.phases}

    def ph_sig(ph):
        t = ph.trigger
        trig = ("end", ph_sig(by_id[t[4:]])) if t.startswith("end:") else ("det", dets[t])
        lc = None if ph.lc is None else (tuple(sorted(pin.get(ph.lc[0], ()))), tuple(sorted(pin.get(ph.lc[1], ("Cp",)))))
        return (trig, tuple(sorted(pin[s] for s in ph.switches)), ph.dur_kind, lc)

    return comps, Counter(dets.values()), Counter(ph_sig(ph) for ph in g.phases)


def same_circuit(g1, g2):
    """True when some renaming of g2's internal nodes makes it g1 (brute force; fine for a few internal nodes).
    genome_hash cannot decide this for symmetric circuits: its canonical form is a colour refinement and breaks
    ties between symmetric nodes by name."""
    inner = lambda g: sorted({n for x in g.components for n in x.nodes} - set(RESERVED_NODES))
    a, b = inner(g1), inner(g2)
    if len(a) != len(b):
        return False
    want = _signature(g1, {n: n for n in a})
    return any(_signature(g2, dict(zip(b, p))) == want for p in itertools.permutations(a))


class LiteratureTest(unittest.TestCase):
    def test_every_circuit_round_trips_and_is_grammatical(self):
        for name, g in literature().items():
            for s in T.augment(g, 4, seed=0):
                self.assertTrue(accepts(s), name)
                self.assertTrue(same_circuit(g, T.decode(s)), (name, " ".join(s)))

    def test_same_circuit_sees_a_changed_program(self):
        g = literature()["lit-sshc-1cap"]
        d = T.decode(T.encode(g))
        d.phases[0].switches = list(d.phases[2].switches)     # P1 now closes the crossed pairs
        self.assertFalse(same_circuit(g, d))

    def test_circuits_are_distinct_and_new_to_the_library(self):
        lit = literature()
        hashes = {genome_hash(g) for g in lit.values()}
        self.assertEqual(len(hashes), len(lit))
        self.assertFalse(hashes & {genome_hash(g) for g in T.library().values()})

    def test_each_circuit_cites_an_ieee_article_number(self):
        for name, g in literature().items():
            self.assertTrue(name.startswith("lit-"), name)
            self.assertRegex(g.notes, r"\b\d{7,8}\b", name)

    def test_sshc_flips_in_three_phases_each_way(self):
        g = literature()["lit-sshc-1cap"]
        self.assertEqual(len(g.phases), 6)
        first = {ph.trigger: ph for ph in g.phases if not ph.trigger.startswith("end:")}
        self.assertEqual(set(first), {"Z1", "Z2"})
        # the two half cycles mirror each other: the first step of one is the last step of the other
        by_id = {ph.id: ph for ph in g.phases}
        self.assertEqual(sorted(by_id["P1"].switches), sorted(by_id["N3"].switches))
        self.assertEqual(sorted(by_id["P3"].switches), sorted(by_id["N1"].switches))

    def assert_peak_detectors(self, g):
        """Two comparators on the piezo voltage and its RC-lagged copy (R from pzp to q, C from q to pzn): one
        fires at the positive extreme, the other, inputs swapped, at the negative one. (A zero crossing cannot
        time these circuits: after a flip the piezo voltage does not cross zero again before the next flip.)"""
        r = [x for x in g.components if x.type == "R" and "pzp" in x.nodes]
        self.assertEqual(len(r), 1)
        q = next(n for n in r[0].nodes if n != "pzp")
        c = [x for x in g.components if x.type == "C" and set(x.nodes) == {q, "pzn"}]
        self.assertEqual(len(c), 1)
        self.assertTrue(20e-6 < r[0].value * c[0].value < 1e-3)     # well under the 4.3 ms period at 230 Hz
        self.assertEqual({(d.plus, d.minus, d.edge) for d in g.detectors}, {(q, "pzp", "rise"), ("pzp", q, "rise")})

    def test_dssh_switches_at_the_voltage_extremes(self):
        g = literature()["lit-dssh"]
        self.assert_peak_detectors(g)
        self.assertEqual(len(g.phases), 4)
        self.assertTrue(all(ph.switches for ph in g.phases))

    def test_saece_accumulates_through_the_inductor(self):
        g = literature()["lit-saece"]
        self.assert_peak_detectors(g)
        res = [ph for ph in g.phases if not ph.trigger.startswith("end:")]
        self.assertEqual(len(res), 2)
        for ph in res:                       # maximum-duty accumulation mode: 0.9 of the L-Cp half period
            self.assertEqual((ph.dur_kind, ph.dur, ph.lc[1]), ("lc", 0.9, "Cp"))
        # no rectifier: the piezo reaches the output only through the inductor
        self.assertFalse([x for x in g.components if x.type == "D" and set(x.nodes) & {"pzp", "pzn"}
                          and "out" in x.nodes])

    def test_biased_sece_extracts_part_then_flips(self):
        g = literature()["lit-biased-sece"]
        self.assert_peak_detectors(g)
        by_id = {ph.id: ph for ph in g.phases}
        for tag, z in (("P", "Z1"), ("N", "Z2")):
            e, d, b = by_id[f"{tag}E"], by_id[f"{tag}D"], by_id[f"{tag}B"]
            self.assertEqual((e.trigger, d.trigger, b.trigger), (z, f"end:{tag}E", f"end:{tag}D"))
            self.assertTrue(e.dur_kind == "lc" and e.dur < 0.5)           # Cp down to V_EXT, not to zero
            self.assertEqual((d.switches, d.dur_kind), ([], "abs"))      # delivery through the active diodes
            self.assertEqual((b.dur_kind, b.dur), ("lc", 1.0))           # bias flip: a whole half period
            self.assertEqual(sorted(b.switches), sorted(e.switches))     # the same H-bridge path

    def test_energy_investing_borrows_from_the_output_first(self):
        g = literature()["lit-energy-investing"]
        self.assert_peak_detectors(g)
        comps = {x.id: x for x in g.components}
        by_id = {ph.id: ph for ph in g.phases}
        inv, flip, harv = by_id["PI"], by_id["PH"], by_id["NH"]
        self.assertEqual((inv.trigger, flip.trigger, harv.trigger), ("Z1", "end:PI", "Z2"))
        self.assertTrue(all("out" in comps[s].nodes for s in inv.switches))      # the battery invests into L
        self.assertEqual((inv.dur_kind, flip.dur_kind, harv.dur_kind), ("abs", "lc", "lc"))
        self.assertEqual(harv.dur, 0.5)                                           # empty Cp into L, a quarter period
        self.assertEqual(sorted(flip.switches), sorted(harv.switches))           # MN, both times

    def test_hybrid_sshi_light_load_adds_a_parallel_flip(self):
        lit = literature()
        heavy, light = lit["lit-hybrid-sshi-heavy"], lit["lit-hybrid-sshi-light"]
        for g in (heavy, light):
            self.assert_peak_detectors(g)
        self.assertEqual([(x.type, x.nodes) for x in heavy.components], [(x.type, x.nodes) for x in light.components])
        comps = {x.id: x for x in light.components}
        h, l = {ph.id: ph for ph in heavy.phases}, {ph.id: ph for ph in light.phases}
        self.assertEqual(set(h), {"PS", "NP"})
        self.assertEqual(set(l), {"PS", "PP", "NP"})
        self.assertTrue(any("out" in comps[s].nodes for s in l["PS"].switches))      # series flip through the output
        self.assertTrue(any("0" in comps[s].nodes for s in l["PP"].switches))        # parallel flip to ground
        self.assertEqual((l["PP"].trigger, sorted(l["NP"].switches)), ("end:PS", sorted(l["PP"].switches)))

    def test_unwritten_circuits_give_a_reason(self):
        for k, why in NOT_WRITTEN.items():
            self.assertRegex(k, r"\d{7,8}")
            self.assertTrue(re.search(r"switch|phase", why), k)


if __name__ == "__main__":
    unittest.main()
