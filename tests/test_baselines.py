import json
import unittest

from piezo_synth.baselines import TemplateProposer, template_circuits
from piezo_synth.circuit import topology_hash, validate

NAMES = ["FBR", "FBR+Z", "doubler", "doubler+Z", "P-SSHI", "P-SSHI+Z", "S-SSHI", "S-SSHI+Z",
         "SECE", "SECE+Z", "SSHC", "SSHC+Z"]


class TemplateTest(unittest.TestCase):
    def test_template_library_is_valid_and_distinct(self):
        cs = template_circuits()
        self.assertEqual(len(cs), 12)
        for c in cs:
            self.assertEqual(validate(c), [], c.name)
        self.assertEqual(len({topology_hash(c) for c in cs}), 12)
        names = [c.name for c in cs]
        for n in NAMES:
            self.assertIn(n, names)

    def _order(self, seed):
        p = TemplateProposer(seed=seed, per_round=3)
        out = []
        for _ in range(4):
            props = json.loads(p.ask([], think=False).answer)["proposals"]
            self.assertEqual(len(props), 3)
            out += [x["name"] for x in props]
        return p, out

    def test_template_proposer_order_and_exhaustion(self):
        p, o3 = self._order(3)
        self.assertEqual(sorted(o3), sorted(NAMES))
        _, o4 = self._order(4)
        self.assertNotEqual(o3, o4)
        props = json.loads(p.ask([], think=False).answer)["proposals"]
        self.assertTrue(props)
        self.assertTrue(all(x["done"] is True for x in props))
        self.assertTrue(all(x["name"] in o3 for x in props))


class OneShotTest(unittest.TestCase):
    def test_oneshot_forwards_once(self):
        from piezo_synth.baselines import OneShotLLM
        from piezo_synth.llm import ScriptedLLM, proposals_from
        names = ["FBR", "SECE"]
        circs = {c.name: c for c in template_circuits()}
        from piezo_synth.circuit import to_dict
        r1 = json.dumps({"proposals": [to_dict(circs[n]) for n in names]})
        inner = ScriptedLLM([r1, "second"])
        o = OneShotLLM(inner)
        first = o.ask([{"role": "user", "content": "x"}], think=True)
        again = [o.ask([], think=True), o.ask([], think=True)]
        self.assertEqual(len(inner.received), 1)
        self.assertEqual(first.answer, r1)
        for r in again:
            props = proposals_from(r.answer)
            self.assertEqual([p["name"] for p in props], names)
            self.assertTrue(all(p["done"] is True for p in props))
            self.assertEqual(r.prompt_tokens, 0)
            self.assertEqual(r.completion_tokens, 0)
        # the first reply is not mutated
        self.assertFalse(any(p.get("done") for p in proposals_from(first.answer)))

    def test_oneshot_unparseable_first_reply_is_returned_again(self):
        from piezo_synth.baselines import OneShotLLM
        from piezo_synth.llm import LLMReply, ScriptedLLM
        bad = LLMReply(answer="", error="boom")
        inner = ScriptedLLM([bad, "x"])
        o = OneShotLLM(inner)
        self.assertIs(o.ask([], think=True), bad)
        self.assertIs(o.ask([], think=True), bad)
        self.assertEqual(len(inner.received), 1)

    def test_fake_oneshot_run(self):
        import tempfile
        from pathlib import Path
        from piezo_synth import run as run_mod
        with tempfile.TemporaryDirectory() as d:
            cfg = Path(d) / "c.json"
            cfg.write_text(json.dumps({"drain_top": 3, "stagnation": 10 ** 6, "max_sims": 400,
                                       "mc_samples": 0, "size_budget": 4, "size_lambda": 2}))
            out = Path(d) / "o"
            run_mod.main(["--fake", "--baseline", "oneshot", "--config", str(cfg), "--out", str(out)])
            self.assertEqual(json.loads((out / "run_meta.json").read_text())["baseline"], "oneshot")
            oc = json.loads((out / "outcome.json").read_text())
            self.assertIn(oc["stop_reason"], ("model_done", "sim_budget", "time_budget"))


if __name__ == "__main__":
    unittest.main()
