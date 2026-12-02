import random
import unittest

from piezo_synth.baselines import random_circuit, template_circuits
from piezo_synth.circuit import to_dict, topology_hash, validate
from piezo_synth.topo_ops import OPERATORS, crossover, mutate_topology


def _sig(c):
    return {(x.type, tuple(x.nodes)) for x in c.components if x.type != "SYNC"}


class TopoOpsTest(unittest.TestCase):
    def test_mutation_is_valid_and_structurally_new(self):
        for s in range(50):
            rng = random.Random(s)
            prev = random_circuit(rng)
            for _ in range(20):
                x = mutate_topology(prev, rng)
                self.assertEqual(validate(x), [], (s, to_dict(x)))
                self.assertNotEqual(topology_hash(x), topology_hash(prev))
                prev = x

    def test_mutation_keeps_switch_rules(self):
        c = next(t for t in template_circuits() if t.name == "P-SSHI")
        rng = random.Random(3)
        for _ in range(200):
            c = mutate_topology(c, rng)
            syncs = [x for x in c.components if x.type == "SYNC"]
            switches = [x for x in c.components if x.type == "S"]
            if switches:
                self.assertEqual(len(syncs), 1)
                self.assertTrue(all(sw.ctrl == syncs[0].id for sw in switches))
            else:
                self.assertEqual(syncs, [])

    def test_crossover_is_valid_and_mixes_parents(self):
        ts = template_circuits()
        rng = random.Random(7)
        mixed = 0
        for _ in range(50):
            a, b = rng.sample(ts, 2)
            child = crossover(a, b, rng)
            self.assertEqual(validate(child), [], to_dict(child))
            sa, sb, sc = _sig(a), _sig(b), _sig(child)
            if (sc & (sa - sb)) and (sc & (sb - sa)):
                mixed += 1
        self.assertGreaterEqual(mixed, 13)

    def test_operators_are_reproducible(self):
        def chain(seed):
            rng = random.Random(seed)
            c = random_circuit(rng)
            out = []
            for _ in range(10):
                c = mutate_topology(c, rng)
                out.append(to_dict(c))
            ts = template_circuits()
            out.append(to_dict(crossover(ts[0], ts[4], rng)))
            return out
        self.assertEqual(chain(11), chain(11))
        self.assertIn("add", OPERATORS)


if __name__ == "__main__":
    unittest.main()
