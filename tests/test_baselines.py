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


if __name__ == "__main__":
    unittest.main()
