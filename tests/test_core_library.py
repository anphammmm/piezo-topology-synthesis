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
from piezo_synth.evo_genome import MAX_PHASES, genome_hash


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

    def test_dssh_uses_every_phase_the_language_allows(self):
        g = literature()["lit-dssh"]
        self.assertEqual(len(g.phases), MAX_PHASES)
        self.assertEqual(sum(1 for ph in g.phases if not ph.switches), 4)   # two delays per half cycle

    def test_unwritten_circuits_give_a_reason(self):
        for k, why in NOT_WRITTEN.items():
            self.assertRegex(k, r"\d{7,8}")
            self.assertTrue(re.search(r"switch|phase", why), k)


if __name__ == "__main__":
    unittest.main()
