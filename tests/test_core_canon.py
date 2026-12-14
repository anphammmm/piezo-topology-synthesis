"""Structure hash of the core model's data: the same circuit under any names and orders gets one hash, symmetric
circuits included (genome_hash breaks ties between symmetric nodes by name); a changed circuit gets another."""
import random
import unittest

from piezo_synth import core_tokens as T
from piezo_synth.core_canon import core_hash
from piezo_synth.core_library import literature
from piezo_synth.evo_genome import genome_hash, parse_genome, to_dict
from tests.test_core_tokens import chain_genome, delay_genome


def renamed(g, seed):
    """The same circuit with internal nodes, ids, and the order of components, detectors and phases shuffled."""
    rng = random.Random(seed)
    d = to_dict(g)
    reserved = {"0", "pzp", "pzn", "out"}
    nodes = sorted({n for c in d["components"] for n in c["nodes"]} - reserved)
    new = [f"q{k}" for k in range(len(nodes))]
    rng.shuffle(new)
    nm = dict(zip(nodes, new))
    ids = {c["id"]: f"{c['id'][0]}{k}" for k, c in enumerate(d["components"], start=70)}
    for c in d["components"]:
        c["id"], c["nodes"] = ids[c["id"]], [nm.get(n, n) for n in c["nodes"]]
    dids = {x["id"]: f"Z{k}" for k, x in enumerate(d["detectors"], start=50)}
    pids = {x["id"]: f"Q{k}" for k, x in enumerate(d["phases"], start=50)}
    for x in d["detectors"]:
        x["id"] = dids[x["id"]]
        x["plus"], x["minus"] = nm.get(x["plus"], x["plus"]), nm.get(x["minus"], x["minus"])
    for x in d["phases"]:
        t = x["trigger"]
        x["trigger"] = "end:" + pids[t[4:]] if t.startswith("end:") else dids[t]
        x["id"], x["switches"] = pids[x["id"]], [ids[s] for s in x["switches"]]
        if x.get("lc"):
            x["lc"] = [ids[x["lc"][0]], ids.get(x["lc"][1], x["lc"][1])]
    for k in ("components", "detectors", "phases"):
        rng.shuffle(d[k])
    return parse_genome(d)


def circuits():
    out = dict(T.library())
    out.update(literature())
    out["chain"], out["delayed"] = chain_genome(), delay_genome()
    return out


class CoreHashTest(unittest.TestCase):
    def test_names_and_orders_do_not_count(self):
        for name, g in circuits().items():
            h = core_hash(g)
            for seed in range(6):
                self.assertEqual(core_hash(renamed(g, seed)), h, (name, seed))

    def test_every_written_form_hashes_alike(self):
        for name, g in circuits().items():
            h = core_hash(g)
            for s in T.augment(g, 8, seed=3):
                self.assertEqual(core_hash(T.decode(s)), h, name)

    def test_distinct_circuits_stay_distinct(self):
        # the three library SSHIs differ only in their inductor's value: one structure
        cs = circuits()
        self.assertEqual(len({core_hash(g) for g in cs.values()}), len({genome_hash(g) for g in cs.values()}))
        self.assertEqual(len({core_hash(g) for g in cs.values()}), len(cs) - 2)

    def test_program_detector_and_orientation_count(self):
        g = literature()["lit-sshc-1cap"]
        d = to_dict(g)
        d["phases"][0]["switches"] = list(d["phases"][2]["switches"])      # P1 closes the crossed pairs
        self.assertNotEqual(core_hash(parse_genome(d)), core_hash(g))
        d = to_dict(g)
        d["detectors"][0]["edge"] = "fall"
        self.assertNotEqual(core_hash(parse_genome(d)), core_hash(g))
        d = to_dict(T.library()["human-sshi-120u"])
        s = next(c for c in d["components"] if c["id"] == "S1")
        s["nodes"] = s["nodes"][::-1]                                         # body diode the other way
        self.assertNotEqual(core_hash(parse_genome(d)), core_hash(T.library()["human-sshi-120u"]))

    def test_values_do_not_count(self):
        d = to_dict(T.library()["human-sshi-120u"])
        for c in d["components"]:
            if c["type"] == "L":
                c["value"] *= 3
        d["phases"][0]["dur"] *= 0.9
        self.assertEqual(core_hash(parse_genome(d)), core_hash(T.library()["human-sshi-120u"]))


if __name__ == "__main__":
    unittest.main()
