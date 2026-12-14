"""Prefix grammar of the circuit language: it must accept everything the encoder writes, and every sequence it
lets a sampler finish must decode into a valid genome."""
import random
import unittest

from piezo_synth import core_tokens as T
from piezo_synth.core_grammar import Grammar, accepts
from tests.test_core_tokens import chain_genome, delay_genome


def guided_sample(rng, max_len=400):
    """Uniform over the allowed tokens, nudged towards finishing: <attr>, <eos> and hubs already in the sequence
    are taken half the time whenever allowed, and no new device starts once 8 exist. None on a dead end."""
    gr, s = Grammar(), []
    while not gr.done:
        a = sorted(gr.allowed())
        if not a or len(s) >= max_len:
            return None
        devs = {t.split(".")[0] for t in s if "." in t}
        if len(devs) >= 8:
            a = [t for t in a if "." not in t or t.split(".")[0] in devs] or a
        seen = set(s)
        good = [t for t in a if t in ("<attr>", "<eos>") or (t in T.HUBS and t in seen)]
        t = rng.choice(good) if good and rng.random() < 0.5 else rng.choice(a)
        gr.push(t)
        s.append(t)
    return s


class GrammarTest(unittest.TestCase):
    def test_accepts_everything_the_encoder_writes(self):
        for name, g in T.library().items():
            for s in T.augment(g, 24, seed=0):
                self.assertTrue(accepts(s), (name, " ".join(s)))
        for g in (chain_genome(), delay_genome()):
            for s in T.augment(g, 24, seed=0):
                self.assertTrue(accepts(s), (g.name, " ".join(s)))

    def test_rejects_an_unfinished_or_overlong_sequence(self):
        s = T.encode(T.library()["human-fbr"])
        self.assertFalse(accepts(s[:-1]))
        self.assertFalse(accepts(s + ["<eos>"]))

    def test_walk_rules(self):
        gr = Grammar()
        self.assertEqual(gr.allowed(), {"<bos>"})
        gr.push("<bos>")
        self.assertEqual(gr.allowed(), {"VSS"})
        gr.push("VSS")
        a = gr.allowed()
        self.assertIn("R1.1", a)
        self.assertIn("D1.2", a)
        self.assertNotIn("R2.1", a)
        self.assertIn("OUT", a)
        self.assertNotIn("<attr>", a)
        gr.push("D1.2")
        self.assertEqual(gr.allowed(), {"D1.1", "VSS"})
        gr.push("D1.1")
        a = gr.allowed()
        self.assertNotIn("VSS", a)                      # both terminals on one node
        self.assertIn("N1", a)
        self.assertNotIn("N2", a)
        self.assertIn("PZP", a)
        with self.assertRaises(T.TokenError):
            gr.push("VSS")

    def test_sections_need_their_prerequisites(self):
        s = T.encode(T.library()["human-sshi-120u"])
        gr = Grammar()
        for t in s[:s.index("<det>")]:
            gr.push(t)
        self.assertNotIn("<eos>", gr.allowed())       # switches still open
        with self.assertRaises(T.TokenError):
            gr.push("<ph>")                            # no detector yet

    def test_attributes_fit_their_device(self):
        s = T.encode(T.library()["human-sshi-120u"])
        gr = Grammar()
        for t in s[:s.index("<attr>") + 1]:
            gr.push(t)
        self.assertFalse(gr.allowed() & {"S1", "S2"})  # switches have no attribute
        gr.push("L1")
        self.assertEqual(gr.allowed(), set(T.VALUES))
        gr.push("V046")
        gr.push("D1")
        self.assertEqual(gr.allowed(), set(T.MODELS))

    def test_end_trigger_only_names_an_earlier_phase(self):
        s = T.encode(chain_genome())
        i = s.index("<ph>")
        gr = Grammar()
        for t in s[:i + 2]:          # ... <ph> P1
            gr.push(t)
        self.assertNotIn("END", gr.allowed())         # no earlier phase
        for t in s[i + 2:]:
            if t == "<ph>":
                break
            gr.push(t)
        gr.push("<ph>")
        gr.push("P2")
        gr.push("END")
        self.assertEqual(gr.allowed(), {"P1"})

    def test_random_guided_sequences_always_decode(self):
        rng = random.Random(0)
        finished = 0
        for _ in range(300):
            s = guided_sample(rng)
            if s is not None:
                finished += 1
                T.decode(s)                             # must not raise
        self.assertGreaterEqual(finished, 30)


if __name__ == "__main__":
    unittest.main()
