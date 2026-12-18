"""Prefix grammar of the circuit language: it must accept everything the encoder writes, and every sequence it
lets a sampler finish must decode into a valid genome."""
import random
import unittest

from piezo_synth import core_model, core_tokens as T
from piezo_synth.core_grammar import Grammar, accepts
from piezo_synth.evo_arena import ClassLimits, arena
from piezo_synth.evo_genome import MAX_COMPONENTS, genome_hash, parse_genome, structure_problems, validate_genome
from piezo_synth.evo_rebar import class_humans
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

    def test_accepts_over_16_total_components_within_per_type_limit(self):
        # 18 components total: 4 D + 5 R + 5 C + 4 L (each type <= MAX_DEV=16, total <= MAX_COMPONENTS=80)
        comps = [
            {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
            {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DACT"},
            {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
            {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"},
        ]
        for k in range(1, 6):
            comps.append({"id": f"R{k}", "type": "R", "nodes": ["out", "0"], "value": 1e3 * k})
            comps.append({"id": f"C{k}", "type": "C", "nodes": ["pzp", "pzn"], "value": 1e-9 * k})
        for k in range(1, 5):
            comps.append({"id": f"L{k}", "type": "L", "nodes": ["pzp", "n1"], "value": 1e-4 * k})
        comps.append({"id": "R6", "type": "R", "nodes": ["n1", "pzn"], "value": 5e3})
        g = parse_genome({"name": "many-parts", "components": comps})
        self.assertEqual(len(g.components), 19)
        toks = T.encode(g)
        self.assertEqual(genome_hash(T.decode(toks)), genome_hash(g))
        self.assertTrue(accepts(toks), "Grammar must accept valid >16-component genomes that encode() writes")
        for s in T.augment(g, 8, seed=0):
            self.assertTrue(accepts(s))

    def test_enforces_per_type_and_total_component_limits(self):
        # 16 resistors (hitting per-type MAX_DEV) + 2 diodes = 18 components total
        comps = [
            {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DSCH"},
            {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DSCH"},
        ] + [{"id": f"R{k}", "type": "R", "nodes": ["out", "0"], "value": 1e3 * k} for k in range(1, T.MAX_DEV + 1)]
        g = parse_genome({"name": "max-r-plus-d", "components": comps})
        toks = T.encode(g)
        self.assertTrue(accepts(toks))
        gr = Grammar()
        for t in toks[:toks.index("<attr>")]:
            gr.push(t)
        a = gr.allowed()
        self.assertEqual(gr.count["R"], T.MAX_DEV)
        self.assertNotIn(f"R{T.MAX_DEV + 1}.1", a)
        self.assertNotIn(f"R{T.MAX_DEV + 1}.2", a)
        self.assertIn("C1.1", a)
        self.assertIn("D3.1", a)
        self.assertIn("<attr>", a)
        # When total devices reach MAX_COMPONENTS, no new device of any type may start
        gr.devs = {f"{t}{k}" for t in T.DEV_TYPES for k in range(1, T.MAX_DEV + 1)}
        gr.count = {t: T.MAX_DEV for t in T.DEV_TYPES}
        self.assertEqual(len(gr.devs), T.CORE_MAX_COMPONENTS)
        new_pins = {tok for tok in gr.allowed() if "." in tok and tok.split(".")[0] not in gr.devs}
        self.assertEqual(new_pins, set())

    def test_can_close_uses_internal_piezo_edge_pzp_pzn(self):
        # out reaches pzp ONLY via pzn and the transducer's internal pzp--pzn edge
        g = parse_genome({
            "name": "piezo-bridge-edge",
            "components": [
                {"id": "R1", "type": "R", "nodes": ["pzp", "0"], "value": 1e3},
                {"id": "D1", "type": "D", "nodes": ["pzn", "out"], "model": "DSCH"},
            ],
        })
        toks = T.encode(g)
        self.assertEqual(genome_hash(T.decode(toks)), genome_hash(g))
        self.assertTrue(accepts(toks), "Grammar._can_close must include internal PZP-PZN edge")
        for s in T.augment(g, 8, seed=1):
            self.assertTrue(accepts(s))

    def test_can_close_still_rejects_disconnected_out(self):
        # PZP and PZN both tie to VSS, while OUT only connects to an isolated loop (OUT-R1-N1-C1-OUT):
        # OUT does not reach PZP even with internal PZP-PZN edge, so <attr> must NOT be allowed.
        gr = Grammar()
        walk = ["<bos>", "VSS", "R1.1", "R1.2", "PZP", "PZN", "R2.1", "R2.2", "VSS",
                "OUT", "C1.1", "C1.2", "N1", "C2.1", "C2.2", "OUT", "VSS"]
        for t in walk:
            gr.push(t)
        self.assertNotIn("<attr>", gr.allowed())


class ClassLimitsAndDeadlockTest(unittest.TestCase):
    def test_class_limits_accepts_quantized_in_class_and_rejects_violations(self):
        for aid in ("yue2024_sshi", "yue2024_wide", "yue2024_caps"):
            a = arena(aid)
            for name, g in class_humans(a).items():
                try:
                    toks = T.encode(g)
                except T.TokenError:
                    continue
                decoded_ok = not validate_genome(T.decode(toks), a.limits)
                self.assertEqual(accepts(toks, limits=a.limits), decoded_ok, (aid, name))
                self.assertEqual(Grammar(limits=a.limits).accepts(toks), decoded_ok, (aid, name))
        # Out-of-class circuits rejected under narrow yue2024_sshi
        sshi_lim = arena("yue2024_sshi").limits
        self.assertFalse(accepts(T.encode(T.library()["sece"]), limits=sshi_lim))       # 5 DACT > 4
        # 5 passive diodes > n_pass_diode=4 rejected
        g5 = parse_genome({
            "name": "five-pass",
            "components": [
                {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DSCH"},
                {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DSCH"},
                {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DSCH"},
                {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DSCH"},
                {"id": "D5", "type": "D", "nodes": ["pzp", "pzn"], "model": "DSI"},
            ],
        })
        self.assertTrue(accepts(T.encode(g5)))
        self.assertFalse(accepts(T.encode(g5), limits=sshi_lim))

    def test_class_limits_diode_and_cap_value_budgets_prevent_attr_deadlock(self):
        # 1 active + 1 passive diode max => at most 2 D devices total
        lim = ClassLimits(n_switch=0, n_cap=2, c_flying_f=20e-9, l_total_h=0.0, n_ind=0,
                          n_phase=0, n_act=1, n_pass_diode=1)
        gr = Grammar(limits=lim)
        walk = ["<bos>", "VSS", "D1.1", "D1.2", "PZP", "PZN", "D2.1", "D2.2", "OUT",
                "C1.1", "C1.2", "VSS", "C2.1", "C2.2", "OUT", "VSS"]
        for t in walk:
            gr.push(t)
        a = gr.allowed()
        self.assertNotIn("D3.1", a)        # diode budget 1+1=2 exhausted
        self.assertNotIn("C3.1", a)        # n_cap=2 exhausted
        self.assertNotIn("L1.1", a)        # n_ind=0
        self.assertNotIn("S1.1", a)        # n_switch=0
        gr.push("<attr>")
        # First diode may be DACT or passive; once DACT is chosen, second diode must be passive only
        gr.push("D1")
        self.assertIn("DACT", gr.allowed())
        self.assertIn("DSCH", gr.allowed())
        gr.push("DACT")
        gr.push("D2")
        self.assertNotIn("DACT", gr.allowed())
        self.assertEqual(gr.allowed(), {"DSCH", "DSI", "DZ33"})
        gr.push("DSCH")
        # Assign max legal bin to C1; C2 must still have at least V000 and total <= c_flying_f
        gr.push("C1")
        c1_bins = sorted(gr.allowed())
        self.assertTrue(c1_bins)
        c1_tok = c1_bins[-1]
        gr.push(c1_tok)
        gr.push("C2")
        c2_bins = sorted(gr.allowed())
        self.assertTrue(c2_bins, "C1 must reserve at least MIN_BIN_C for C2")
        c2_tok = c2_bins[-1]
        gr.push(c2_tok)
        gr.push("<eos>")
        self.assertTrue(gr.done)
        total_c = T.bin_value("C", int(c1_tok[1:])) + T.bin_value("C", int(c2_tok[1:]))
        self.assertLessEqual(total_c, lim.c_flying_f * (1 + 1e-9))

    def test_deadlock_a_forces_unused_detectors_and_switches_before_phase_cap(self):
        lim = arena("yue2024_sshi").limits   # n_switch=2, n_phase=2 => max_detectors=2, max_phases=2
        gr = Grammar(limits=lim)
        walk = ["<bos>", "VSS", "D1.1", "D1.2", "PZP", "S1.1", "S1.2", "N1", "S2.1", "S2.2",
                "PZN", "D2.1", "D2.2", "OUT", "VSS", "<attr>", "D1", "DACT", "D2", "DACT"]
        for t in walk:
            gr.push(t)
        # Declare 2 detectors Z1 and Z2; a 3rd detector must be forbidden since max_phases=2
        for t in ["<det>", "Z1", "OUT", "PZP", "RISE", "<det>", "Z2", "OUT", "PZN", "RISE"]:
            gr.push(t)
        self.assertNotIn("<det>", gr.allowed())
        # Phase P1 uses Z1 and only S1
        for t in ["<ph>", "P1", "Z1", "S1", "ABS", "V010"]:
            gr.push(t)
        self.assertNotIn("<eos>", gr.allowed())
        gr.push("<ph>")
        gr.push("P2")
        # Final phase MUST trigger the last unused detector Z2 (no Z1, no END)
        self.assertEqual(gr.allowed(), {"Z2"})
        gr.push("Z2")
        # Final phase MUST NOT allow ABS/LC until unused switch S2 is closed (S1 still allowed before S2)
        a_sw = gr.allowed()
        self.assertIn("S2", a_sw)
        self.assertNotIn("ABS", a_sw)
        self.assertNotIn("LC", a_sw)
        gr.push("S2")
        self.assertIn("ABS", gr.allowed())
        for t in ["ABS", "V010", "<eos>"]:
            gr.push(t)
        self.assertTrue(gr.done)

    def test_200_adversarial_random_walks_complete_valid_and_in_class(self):
        for label, lim in (("unconstrained", None),
                           ("yue2024_sshi", arena("yue2024_sshi").limits),
                           ("yue2024_wide", arena("yue2024_wide").limits),
                           ("yue2024_caps", arena("yue2024_caps").limits)):
            rng = random.Random(123)
            completed = 0
            for _ in range(200):
                gr = Grammar(limits=lim, max_len=256)
                seq = []
                while not gr.done and len(seq) < 256:
                    a = sorted(gr.allowed())
                    self.assertTrue(a, f"deadlock in {label} at len {len(seq)} sec={gr.sec}")
                    t = rng.choice(a)
                    gr.push(t)
                    seq.append(t)
                if gr.done:
                    completed += 1
                    g = T.decode(seq)
                    self.assertEqual(structure_problems(g), [], (label, seq))
                    if lim is not None:
                        self.assertEqual(validate_genome(g, lim), [], (label, seq))
            self.assertEqual(completed, 200, f"{label}: only {completed}/200 completed within max_len=256")

    def test_device_slot_exhaustion_never_deadlocks(self):
        # Verifier repro A: zero_all limits (only 16 R devices total) with adversarial logits disfavoring <eos>/<attr>
        zero_all = ClassLimits(n_switch=0, n_cap=0, c_flying_f=0.0, l_total_h=0.0, n_ind=0,
                               n_phase=0, n_act=0, n_pass_diode=0)
        rng_l = random.Random(11)

        def adv_exhaust(prefixes):
            rows = []
            for _ in prefixes:
                row = [rng_l.uniform(-0.5, 0.5) for _ in range(len(T.VOCAB))]
                row[T.TOKEN_ID[T.EOS]] = -20.0
                row[T.TOKEN_ID[T.ATTR]] = -20.0
                row[T.TOKEN_ID["Z1"]] = 15.0
                row[T.TOKEN_ID["S1.1"]] = 15.0
                for k in range(1, T.MAX_NETS + 1):
                    row[T.TOKEN_ID[f"N{k}"]] = 4.0
                for d in T.DEVICES:
                    row[T.TOKEN_ID[f"{d}.1"]] = 4.0
                rows.append(row)
            return rows

        for label, lim in (("zero_all", zero_all), ("yue2024_sshi", arena("yue2024_sshi").limits)):
            got = core_model.sample_batch(adv_exhaust, n=40, rng=random.Random(7), max_len=256, limits=lim)
            m = core_model.sample_metrics(got, set(), {}, limits=lim)
            self.assertEqual(m["valid"], 1.0, (label, m))
            self.assertEqual(m["in_class"], 1.0, (label, m))

        # Exact-boundary valid 16-R circuit hitting rem_dev==0 under zero_all must still be 100% accepted
        comps16 = [
            {"id": "R1", "type": "R", "nodes": ["pzp", "n1"], "value": 1e3},
            {"id": "R2", "type": "R", "nodes": ["n1", "out"], "value": 2e3},
            {"id": "R3", "type": "R", "nodes": ["pzn", "n2"], "value": 3e3},
            {"id": "R4", "type": "R", "nodes": ["n2", "0"], "value": 4e3},
        ] + [{"id": f"R{k}", "type": "R", "nodes": ["n1" if k % 2 else "n2", "out" if k % 3 else "0"],
              "value": 1e3 * k} for k in range(5, 17)]
        g16 = parse_genome({"name": "full-16r", "components": comps16})
        self.assertEqual(validate_genome(g16, zero_all), [])
        for s in T.augment(g16, 20, seed=0):
            self.assertTrue(Grammar(limits=zero_all).accepts(s))

    def test_default_grammar_accepts_29_component_and_over_256_token_encodings(self):
        self.assertIsNone(Grammar().max_len)
        # 29-component valid circuit (~251 tokens): all 20 augmented encodings must be accepted by Grammar()
        comps29 = [
            {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DACT"},
            {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DACT"},
            {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DACT"},
            {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DACT"},
        ]
        for k in range(1, 10):
            comps29.append({"id": f"R{k}", "type": "R", "nodes": ["out", "0"], "value": 1e3 * k})
        for k in range(1, 9):
            comps29.append({"id": f"C{k}", "type": "C", "nodes": ["pzp", "pzn"], "value": 1e-9 * k})
        for k in range(1, 9):
            comps29.append({"id": f"L{k}", "type": "L", "nodes": ["pzp", "n1"], "value": 1e-4 * k})
        comps29[4]["nodes"] = ["n1", "0"]
        g29 = parse_genome({"name": "parts-29", "components": comps29})
        self.assertEqual(len(g29.components), 29)
        for s in T.augment(g29, 20, seed=0):
            self.assertTrue(accepts(s), f"accepts() rejected 29-comp len={len(s)}")
            self.assertTrue(Grammar().accepts(s), f"Grammar().accepts() rejected 29-comp len={len(s)}")

        # 36-component valid circuit (>256 tokens): Grammar() must also accept it
        comps36 = list(comps29) + [
            {"id": f"R{k}", "type": "R", "nodes": ["out", "0"], "value": 1e3 * k} for k in range(10, 17)
        ]
        g36 = parse_genome({"name": "parts-36", "components": comps36})
        toks36 = T.encode(g36)
        self.assertGreater(len(toks36), 256)
        self.assertTrue(accepts(toks36))
        self.assertTrue(Grammar().accepts(toks36))


if __name__ == "__main__":
    unittest.main()
