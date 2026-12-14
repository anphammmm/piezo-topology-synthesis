"""Circuit language of the trained core model: vocabulary, value bins, encoder, decoder, augmentation.
No LTspice, no model: runs anywhere in seconds."""
import math
import random
import unittest

from piezo_synth import core_tokens as T
from piezo_synth.evo_genome import (DUR_LIMITS, HYST_LIMITS, genome_hash, parse_genome, to_dict)
from piezo_synth.spec import LIMITS


def sshi_dict_plus(extra):
    d = to_dict(T.library()["human-sshi-120u"])
    d["components"] += extra
    return d


def chain_genome():
    """SSHI with a hysteretic detector and a phase started by the end of another phase."""
    d = to_dict(T.library()["human-sshi-120u"])
    d["detectors"][0]["hyst"] = 0.02
    flip = d["phases"][0]
    d["phases"] = [dict(flip, id="F1", trigger="Z1"),
                   {"id": "F2", "trigger": "end:F1", "switches": ["S1"], "dur_kind": "abs", "dur": 2e-6},
                   dict(flip, id="F3", trigger="Z2")]
    d["name"] = "chain"
    return parse_genome(d)


def delay_genome():
    """SSHI whose first flip waits for a delay phase that closes no switch (a pattern Gemma uses often)."""
    d = to_dict(T.library()["human-sshi-120u"])
    flip = d["phases"][0]
    d["phases"] = [{"id": "W1", "trigger": flip["trigger"], "switches": [], "dur_kind": "abs", "dur": 3e-6},
                   dict(flip, id="F1", trigger="end:W1"), d["phases"][1]]
    d["name"] = "delayed"
    return parse_genome(d)


def _kinds(g):
    out = {}
    for x in g.components:
        if x.type in ("R", "C", "L"):
            out.setdefault(x.type, []).append(x.value)
    for ph in g.phases:
        out.setdefault(ph.dur_kind, []).append(ph.dur)
    for d in g.detectors:
        if d.hyst > 0:
            out.setdefault("hyst", []).append(d.hyst)
    return {k: sorted(v) for k, v in out.items()}


RANGES = {"R": LIMITS["R"], "C": LIMITS["C"], "L": LIMITS["L"], "abs": DUR_LIMITS["abs"],
          "lc": DUR_LIMITS["lc"], "hyst": HYST_LIMITS}


def assert_values_close(tc, g, g2):
    a, b = _kinds(g), _kinds(g2)
    tc.assertEqual(sorted(a), sorted(b))
    for k in a:
        lo, hi = RANGES[k]
        tol = (hi / lo) ** (1 / (2 * T.N_BINS)) * (1 + 1e-9)
        for v, w in zip(a[k], b[k]):
            v = min(max(v, lo), hi)
            tc.assertLessEqual(max(w / v, v / w), tol, (k, v, w))


class VocabTest(unittest.TestCase):
    def test_vocab_is_fixed(self):
        self.assertEqual(len(T.VOCAB), 417)
        self.assertEqual(T.VOCAB[0], "<pad>")
        self.assertEqual(len(set(T.VOCAB)), len(T.VOCAB))
        self.assertEqual(T.TOKEN_ID["VSS"], T.VOCAB.index("VSS"))


class BinTest(unittest.TestCase):
    def test_round_trip_within_half_a_bin(self):
        for kind, (lo, hi) in RANGES.items():
            tol = (hi / lo) ** (1 / (2 * T.N_BINS)) * (1 + 1e-9)
            for v in (lo, hi, math.sqrt(lo * hi), lo * 1.01):
                w = T.bin_value(kind, T.value_bin(kind, v))
                self.assertTrue(lo <= w <= hi and max(w / v, v / w) <= tol, (kind, v, w))

    def test_edges_and_out_of_range_clamp(self):
        self.assertEqual(T.value_bin("R", 0.5), 0)
        self.assertEqual(T.value_bin("R", 1e9), T.N_BINS - 1)
        self.assertEqual(T.value_bin("hyst", 0.001), 0)   # legal hysteresis below the sizing range


class RoundTripTest(unittest.TestCase):
    def test_library_round_trips(self):
        lib = T.library()
        self.assertEqual(sorted(lib), sorted(["human-fbr", "human-sshi-27u", "human-sshi-56u", "human-sshi-120u",
                                              "s-sshi", "sece", "doubler"]))
        for name, g in lib.items():
            toks = T.encode(g)
            self.assertEqual(toks[0], "<bos>")
            self.assertEqual(toks[-1], "<eos>")
            self.assertEqual(toks[1], "VSS")
            self.assertEqual(toks[toks.index("<attr>") - 1], "VSS")
            self.assertTrue(all(t in T.TOKEN_ID for t in toks), name)
            g2 = T.decode(toks)
            self.assertEqual(genome_hash(g2), genome_hash(g), name)
            assert_values_close(self, g, g2)

    def test_walk_is_an_eulerian_circuit_of_the_doubled_graph(self):
        toks = T.encode(T.library()["human-sshi-120u"])
        walk = toks[1:toks.index("<attr>")]
        arcs = list(zip(walk, walk[1:]))
        self.assertEqual(len(arcs), len(set(arcs)))                 # each arc once
        self.assertEqual({(b, a) for a, b in arcs}, set(arcs))      # each edge in both directions
        self.assertEqual(len(arcs), 2 * (3 * 7 + 2))                # 7 components: 3 edges each, plus 2 harness edges

    def test_hysteresis_and_end_trigger_survive(self):
        g = chain_genome()
        g2 = T.decode(T.encode(g))
        self.assertEqual(genome_hash(g2), genome_hash(g))
        assert_values_close(self, g, g2)
        by_id = {ph.id: ph for ph in g2.phases}
        ends = [ph for ph in g2.phases if ph.trigger.startswith("end:")]
        self.assertEqual(len(ends), 1)
        self.assertEqual(by_id[ends[0].trigger[4:]].dur_kind, "lc")

    def test_delay_phase_without_switches_survives(self):
        g = delay_genome()
        for s in T.augment(g, 8, seed=1):
            g2 = T.decode(s)
            self.assertEqual(genome_hash(g2), genome_hash(g), " ".join(s))
            self.assertEqual(sorted(len(ph.switches) for ph in g2.phases), [0, 2, 2])

    def test_values_on_the_range_edges(self):
        d = sshi_dict_plus([{"id": "R9", "type": "R", "nodes": ["out", "0"], "value": LIMITS["R"][1]},
                            {"id": "C9", "type": "C", "nodes": ["pzp", "pzn"], "value": LIMITS["C"][0]}])
        d["detectors"][1]["hyst"] = 0.001
        g = parse_genome(d)
        g2 = T.decode(T.encode(g))
        self.assertEqual(genome_hash(g2), genome_hash(g))
        assert_values_close(self, g, g2)


class EncodeErrorTest(unittest.TestCase):
    def test_isolated_loop_is_named(self):
        g = parse_genome(sshi_dict_plus([{"id": "La", "type": "L", "nodes": ["q", "r"], "value": 1e-4},
                                         {"id": "Ca", "type": "C", "nodes": ["q", "r"], "value": 1e-9}]))
        with self.assertRaises(T.TokenError) as cm:
            T.encode(g)
        self.assertIn("La", " ".join(cm.exception.problems))


    def test_a_switch_closed_twice_by_one_phase_cannot_be_written(self):
        # parse_genome accepts it; the language writes each phase's switches as a set
        d = to_dict(T.library()["human-sshi-120u"])
        d["phases"][0]["switches"] = ["S1", "S1", "S2"]
        with self.assertRaises(T.TokenError) as cm:
            T.encode(parse_genome(d))
        self.assertIn("F1", " ".join(cm.exception.problems))


class DecodeErrorTest(unittest.TestCase):
    def test_problems_are_listed_not_raised_one_by_one(self):
        with self.assertRaises(T.TokenError) as cm:
            T.decode(["<bos>", "VSS", "R1.1", "PZP", "R1.1", "OUT", "<attr>", "R1", "DACT", "XYZ", "<eos>"])
        p = " ".join(cm.exception.problems)
        for needle in ("XYZ", "R1.1", "two nets", "DACT"):
            self.assertIn(needle, p)

    def test_parse_problems_come_back_as_token_errors(self):
        toks = T.encode(T.library()["human-sshi-120u"])
        cut = toks[:toks.index("<ph>")] + ["<eos>"]          # switches no phase closes
        with self.assertRaises(T.TokenError) as cm:
            T.decode(cut)
        self.assertTrue(any("not closed by any phase" in p for p in cm.exception.problems))


class AugmentTest(unittest.TestCase):
    def test_variants_are_distinct_and_decode_to_the_same_structure(self):
        g = T.library()["human-sshi-120u"]
        seqs = T.augment(g, 32, seed=0)
        self.assertEqual(seqs[0], T.encode(g))
        self.assertGreaterEqual(len(seqs), 16)
        self.assertLessEqual(len(seqs), 32)
        self.assertEqual(len({tuple(s) for s in seqs}), len(seqs))
        for s in seqs:
            self.assertEqual(genome_hash(T.decode(s)), genome_hash(g))

    def test_same_seed_same_variants(self):
        g = T.library()["sece"]
        self.assertEqual(T.augment(g, 8, seed=3), T.augment(g, 8, seed=3))
        self.assertNotEqual(T.augment(g, 8, seed=3), T.augment(g, 8, seed=4))

    def test_end_triggers_always_follow_their_phase(self):
        for s in T.augment(chain_genome(), 24, seed=1):
            ph = [i for i, t in enumerate(s) if t == "<ph>"]
            pid = {s[i + 1]: i for i in ph}
            for i in ph:
                if s[i + 2] == "END":
                    self.assertLess(pid[s[i + 3]], i)
            self.assertEqual(genome_hash(T.decode(s)), genome_hash(chain_genome()))


if __name__ == "__main__":
    unittest.main()
