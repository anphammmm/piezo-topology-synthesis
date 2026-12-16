import copy
import json
import random
import re
import tempfile
import unittest
from pathlib import Path

from piezo_synth import evo_arena, evo_humans
from piezo_synth.evo_archive import Archive
from piezo_synth.evo_engine import Engine, EvoConfig
from piezo_synth.evo_genome import to_dict
from piezo_synth.llm import LLMReply
from piezo_synth.records import RunRecorder
from piezo_synth.sim import Simulator
from tests.fakes import FakeBackend
from tests.test_evo_eval import meas

A = evo_arena.arena("yue2024_sshi")
PFBR = evo_arena.p_fbr_star(A)


def child(l_uh=56, n_sw=2, name=None, tag=0):
    """The SSHI rebuild with L = l_uh; tag k adds k bleed resistors so structures (hashes) differ."""
    g = to_dict(evo_humans.sshi(A, l_uh * 1e-6))
    g["name"] = name or f"kid-{l_uh}-{n_sw}-{tag}"
    g["components"] += [{"id": f"R{9 + i}", "type": "R", "nodes": ["pzp", "pzn"], "value": 1e8} for i in range(tag)]
    if n_sw == 3:
        comps = [c for c in g["components"] if c["id"] != "S2"]
        comps += [{"id": "S2", "type": "S", "nodes": ["y", "z"]}, {"id": "S3", "type": "S", "nodes": ["z", "pzn"]}]
        g["components"] = comps
        for p in g["phases"]:
            p["switches"] = ["S1", "S2", "S3"]
    return g


# the human circuit: its own structure (seven bleed resistors), so the children below are not its duplicates
HUMAN = {"g_paper": 7.40, "bar": 5.0, "best": "sshi", "genome": child(120, name="human-sshi", tag=7)}


def children_reply(kids):
    return "```json\n" + json.dumps({"children": kids}) + "\n```"


class RoleLLM:
    """Answers by role: lab head -> directions, analyst -> diagnoses, operators -> next scripted children."""

    def __init__(self, children_replies, fail=False):
        self.children_replies = list(children_replies)
        self.fail = fail
        self.calls = {"lab": 0, "analyst": 0, "op": 0}
        self.op_prompts = []
        self._i = 0

    def ask(self, messages, think, max_tokens=None, temperature=None, timeout=None):
        sysm = messages[0]["content"]
        if self.fail:
            return LLMReply(error="HTTP 503: gateway down")
        if "head of a circuit-research lab" in sysm:
            self.calls["lab"] += 1
            d = [{"hypothesis": f"H{self.calls['lab']}-{i}", "mechanism": "m", "try": "t", "falsify": "f"}
                 for i in range(8)]
            return LLMReply(answer=json.dumps({"directions": d, "notebook": [f"lesson {self.calls['lab']}"]}),
                            finish="stop")
        if "the lab's analyst" in sysm:
            self.calls["analyst"] += 1
            return LLMReply(answer=json.dumps({"diagnoses": [], "lessons": ["analyst lesson"]}), finish="stop")
        self.calls["op"] += 1
        self.op_prompts.append(messages[1]["content"])
        r = self.children_replies[min(self._i, len(self.children_replies) - 1)]
        self._i += 1
        return r if isinstance(r, LLMReply) else LLMReply(answer=r, finish="stop")


def fake_sim(gain_by_l=None):
    """pout from the inductance (the nearest key within 25 %, else G 3; a bonus for a third switch),
    parabolic in V_rect around 2 V."""
    gain_by_l = gain_by_l or {}

    def fn(text):
        m = re.search(r"^L_L1 \S+ \S+ (\S+)", text, re.M)
        lu = float(m.group(1)) * 1e6 if m else 0.0
        near = [k for k in gain_by_l if abs(lu / k - 1) < 0.25]
        g = gain_by_l[min(near, key=lambda k: abs(lu / k - 1))] if near else 3.0
        if re.search(r"^S_S3 ", text, re.M):
            g += 4.0
        v = float(re.search(r"vrect=(\S+)", text.splitlines()[0]).group(1))
        return meas(PFBR * g * (1 - 0.02 * (v - 2.0) ** 2), vmax=v + 0.5)
    return Simulator(FakeBackend(fn), Path(tempfile.mkdtemp()), workers=8)


def cfg(**kw):
    base = dict(n_islands=2, children_per_call=2, g_lab=2, size_budget=8, stagnation_cycles=4, llm_concurrency=2,
                mc_samples=2, seed=0, max_generations=1, ban_reduced_duplicates=False, max_novelty_retries=0)
    base.update(kw)
    return EvoConfig(**base)


def engine(llm, sim, c, out=None):
    out = out or Path(tempfile.mkdtemp())
    e = Engine(c, A, llm, sim, RunRecorder(out, quiet=True), HUMAN)
    e.sleep = lambda s: None          # gateway cool-down: no real waiting in tests
    return e, out


class ArchiveTest(unittest.TestCase):
    def entry(self, g, l_h=56e-6, sw=2, h="h1", passed=True):
        return {"genome": {}, "g_net": g, "hash": h, "audit": {"passed": passed}, "in_class": sw <= 2,
                "hardware": {"l_total_h": l_h, "n_switch": sw, "n_phase": 2, "n_det": 2, "n_act": 4, "n_cap": 0}}

    def test_cells_keep_the_best(self):
        ar = Archive()
        self.assertTrue(ar.add(self.entry(3.0)))
        self.assertTrue(ar.add(self.entry(4.0, h="h2")))
        self.assertFalse(ar.add(self.entry(2.0, h="h3")))
        self.assertEqual(len(ar), 1)
        self.assertTrue(ar.add(self.entry(1.0, l_h=8e-6, h="h4")))
        self.assertEqual(len(ar), 2)
        self.assertEqual(ar.best()["g_net"], 4.0)

    def test_out_of_class_does_not_evict_in_class(self):
        ar = Archive()
        self.assertTrue(ar.add(self.entry(3.0, h="in")))
        self.assertTrue(ar.add(self.entry(5.0, h="out") | {"in_class": False}))
        self.assertEqual(len(ar), 2)
        self.assertEqual(ar.best(in_class_only=True)["hash"], "in")
        self.assertEqual(ar.best()["hash"], "out")

    def test_only_audited_positive(self):
        ar = Archive()
        self.assertFalse(ar.add(self.entry(3.0, passed=False)))
        self.assertFalse(ar.add(self.entry(-1.0)))
        self.assertEqual(len(ar), 0)

    def test_pareto_and_round_trip(self):
        ar = Archive()
        ar.add(self.entry(3.0, l_h=8e-6, h="a"))
        ar.add(self.entry(5.0, l_h=100e-6, h="b"))
        ar.add(self.entry(2.0, l_h=100e-6, sw=3, h="c"))
        names = {e["hash"] for e in ar.pareto()}
        self.assertEqual(names, {"a", "b"})
        ar2 = Archive.from_json(json.loads(json.dumps(ar.to_json())))
        self.assertEqual(len(ar2), 3)
        self.assertEqual(ar2.best()["hash"], "b")


class EngineTest(unittest.TestCase):
    def test_one_generation_fills_archive(self):
        llm = RoleLLM([children_reply([child(56), child(27, tag=1)])])
        e, out = engine(llm, fake_sim({56: 4.0, 27: 3.5}), cfg())
        res = e.run()
        self.assertEqual(res["generations"], 1)
        self.assertGreaterEqual(len(e.archive), 1)
        self.assertTrue((out / "state.json").exists())
        self.assertGreater(res["best"]["g_net"], 3.0)

    def test_labhead_every_g_lab(self):
        llm = RoleLLM([children_reply([child(56)])])
        e, _ = engine(llm, fake_sim(), cfg(g_lab=2, max_generations=4))
        e.run()
        self.assertEqual(llm.calls["lab"], 2)
        self.assertTrue(any("H2-" in p for p in llm.op_prompts))
        self.assertIn("lesson 1", e.notebook)

    def test_engine_survives_bad_replies(self):
        many = children_reply([child(20 + i, tag=i) for i in range(40)])
        llm = RoleLLM(["just prose, no JSON", "```json\n{\"children\": [ {\"name\": \n```",
                       LLMReply(answer="```json\n{\"children\": [", finish="length"), many])
        e, _ = engine(llm, fake_sim(), cfg(n_islands=4, max_generations=1))
        res = e.run()
        self.assertEqual(res["stop_reason"], "max_generations")
        self.assertLessEqual(e.stats["evaluated"], 4 * 2)

    def test_resume_after_kill(self):
        llm = RoleLLM([children_reply([child(56), child(27, tag=1)]),
                       children_reply([child(80, tag=2), child(100, tag=3)])])
        sim = fake_sim({56: 4.0, 27: 3.5, 80: 4.5, 100: 4.2})
        e, out = engine(llm, sim, cfg(max_generations=2))
        e.run()
        size, hashes = len(e.archive), set(e.seen)
        e2, _ = engine(llm, sim, cfg(max_generations=3), out)
        self.assertTrue(e2.resume())
        self.assertEqual((e2.generation, len(e2.archive), set(e2.seen)), (2, size, hashes))
        res = e2.run()
        self.assertEqual(res["generations"], 3)
        all_hashes = [x["hash"] for x in e2.archive.entries()]
        self.assertEqual(len(all_hashes), len(set(all_hashes)))

    def test_stagnation_stop(self):
        llm = RoleLLM([children_reply([child(56)])])
        e, _ = engine(llm, fake_sim(), cfg(g_lab=1, stagnation_cycles=2, max_generations=20))
        res = e.run()
        self.assertEqual(res["stop_reason"], "stagnation")
        self.assertLess(res["generations"], 20)

    def test_model_unavailable_stops(self):
        e, _ = engine(RoleLLM([], fail=True), fake_sim(), cfg(max_generations=20, llm_fail_generations=3))
        res = e.run()
        self.assertEqual(res["stop_reason"], "model_unavailable")
        self.assertLessEqual(res["generations"], 3)

    def test_win_recorded_and_run_continues(self):
        llm = RoleLLM([children_reply([child(56)]), children_reply([child(27, tag=1)])])
        e, out = engine(llm, fake_sim({56: 9.0, 27: 3.0}), cfg(max_generations=2))
        res = e.run()
        self.assertIsNotNone(res["win"])
        self.assertEqual(res["generations"], 2)
        self.assertGreaterEqual(e.stats["evaluated"], 2)
        events = [json.loads(x) for x in (out / "events.jsonl").read_text().splitlines()]
        self.assertTrue(any(ev["kind"] == "win" for ev in events))

    def test_session_time_stops_resumably(self):
        llm = RoleLLM([children_reply([child(56)])])
        e, out = engine(llm, fake_sim(), cfg(max_generations=5))
        res = e.run(session_s=0)
        self.assertEqual(res["stop_reason"], "session_time")
        self.assertTrue((out / "state.json").exists())

    def test_llm_calls_logged(self):
        llm = RoleLLM([children_reply([child(56)])])
        e, out = engine(llm, fake_sim(), cfg(max_generations=1))
        e.run()
        import csv
        with (out / "llm_calls.csv").open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual({r["role"] for r in rows} >= {"labhead", "analyst"}, True)
        self.assertTrue(all(r["generation"] == "0" for r in rows))

    def test_mc_samples_same_in_every_process(self):
        # a resumed job is a new process: its Monte Carlo draws must not depend on Python's hash salt
        import os
        import subprocess
        import sys
        code = "from piezo_synth.evo_engine import mc_variations; print(mc_variations('abc123', 3))"
        outs = set()
        for seed in ("1", "2"):
            env = dict(os.environ, PYTHONHASHSEED=seed)
            outs.add(subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=env,
                                    check=True).stdout)
        self.assertEqual(len(outs), 1)

    def test_mc_varies_the_piezo_capacitance_and_the_timers(self):
        from piezo_synth.evo_engine import MC_TOL, mc_variations
        self.assertEqual(MC_TOL["cp_scale"], 0.10)
        self.assertEqual(MC_TOL["l_scale"], 0.10)
        self.assertLessEqual(MC_TOL["timer_scale"], 0.05)       # an on-chip timer's own spread, not L's
        vs = mc_variations("abc123", 50)
        self.assertTrue(all(0.9 <= v["cp_scale"] <= 1.1 for v in vs))
        self.assertGreater(max(v["cp_scale"] for v in vs) - min(v["cp_scale"] for v in vs), 0.1)

    def test_failed_structure_gets_more_tries(self):
        # the first proposal of a structure fails (e.g. bad starting values); a later child with the same
        # structure and other values must still be evaluated
        base = fake_sim()

        def fn(text):   # the 56 uH starting values make every simulation fail; 80 uH works
            return None if re.search(r"^L_L1 \S+ \S+ 5\.6e-05", text, re.M) else base.backend.fn(text)
        sim = Simulator(FakeBackend(fn), Path(tempfile.mkdtemp()), workers=8)
        llm = RoleLLM([children_reply([child(56)]), children_reply([child(80)])])
        e, _ = engine(llm, sim, cfg(n_islands=1, max_generations=2))
        e.run()
        self.assertEqual(e.stats["evaluated"], 2)
        self.assertGreaterEqual(len(e.archive), 1)

    def test_a_circuit_that_harvests_nothing_is_not_a_parent(self):
        # smoke2 on Panda: refine_timing and crossover kept breeding from bridges wired backwards (G < 0)
        sim = Simulator(FakeBackend(lambda text: meas(-1e-9)), Path(tempfile.mkdtemp()), workers=8)
        llm = RoleLLM([children_reply([child(56, tag=1), child(80, tag=2)])])
        e, _ = engine(llm, sim, cfg(n_islands=1, max_generations=1))
        e.run()
        isl = e.islands[0]
        self.assertEqual(isl["members"], [])
        self.assertTrue(isl["failures"])
        self.assertIn("harvests nothing", isl["failures"][-1]["error"])
        self.assertIn("switch_ons_per_cycle = 2", isl["failures"][-1]["error"])

    def test_entries_carry_port_power_and_switching_rate(self):
        e, _ = engine(RoleLLM([children_reply([child(56, tag=1)])]), fake_sim(), cfg(n_islands=1))
        e.run()
        m = e.islands[0]["members"][0]
        self.assertAlmostEqual(m["switch_ons_per_cycle"], 2.0)   # meas(): nflip 20 over the 10-cycle window
        self.assertGreater(m["port_vs_fbr"], 0)

    def test_even_islands_may_breed_from_the_human_circuit(self):
        from piezo_synth.evo_genome import genome_hash, parse_genome
        e, _ = engine(RoleLLM([]), fake_sim(), cfg(n_islands=2))
        p0, p1 = (e._pool(isl) for isl in e.islands)
        self.assertEqual([x["hash"] for x in p0], ["human"])
        self.assertEqual(p0[0]["g_net"], HUMAN["bar"])
        self.assertEqual(p1, [])
        ops0 = {e._pick_op(e.islands[0], random.Random(s)) for s in range(40)}
        self.assertIn("mutate", ops0)
        # resubmitting the human circuit unchanged is a duplicate, not a new structure
        self.assertIn(genome_hash(parse_genome(HUMAN["genome"])), e.seen)

    def test_a_duplicate_is_reported_back_to_the_model(self):
        # smoke3: 11 children were structural duplicates (values changed only) and the model never heard of it
        dup = copy.deepcopy(HUMAN["genome"])
        dup["name"] = "human-with-other-values"
        dup["phases"][0]["dur"] = 0.97
        e, _ = engine(RoleLLM([children_reply([dup])]), fake_sim(), cfg(n_islands=1))
        e.run()
        notes = [h for h in e.history if h["name"] == "human-with-other-values"]
        self.assertTrue(notes and "duplicate" in notes[0]["note"], e.history)
        self.assertIn("sizer", notes[0]["note"])

    def test_an_island_without_working_members_can_repair(self):
        e, _ = engine(RoleLLM([]), fake_sim(), cfg(n_islands=2))
        isl = e.islands[1]
        isl["failures"] = [{"name": "x", "op": "invent", "error": "harvests nothing", "genome": {}}]
        self.assertEqual({e._pick_op(isl, random.Random(s)) for s in range(40)}, {"invent", "repair"})

    def test_island_error_does_not_stop_the_run(self):
        # one distinct child per island: with a shared one, whichever island asks second gets a duplicate
        llm = RoleLLM([children_reply([child(56, tag=1)]), children_reply([child(80, tag=2)])])
        e, out = engine(llm, fake_sim(), cfg(n_islands=2, max_generations=2))
        orig = e._size_and_check

        def boom(entry, isl, op, label):
            if isl["id"] == 0:
                raise KeyError("e_port")
            return orig(entry, isl, op, label)
        e._size_and_check = boom
        res = e.run()
        self.assertEqual(res["generations"], 2)
        events = [json.loads(x) for x in (out / "events.jsonl").read_text().splitlines()]
        self.assertTrue(any(ev["kind"] == "island_error" and "KeyError" in ev["error"] for ev in events))

    def test_session_stop_predicts_the_next_generation(self):
        clock = {"t": 0.0}
        llm = RoleLLM([children_reply([child(56)])])
        orig_ask = llm.ask

        def ask(*a, **k):
            clock["t"] += 100.0
            return orig_ask(*a, **k)
        llm.ask = ask
        e, _ = engine(llm, fake_sim(), cfg(n_islands=1, max_generations=10))
        e.clock = lambda: clock["t"]
        res = e.run(session_s=450)
        # one generation takes about 300 s of model time: a second one would end past 450 s
        self.assertEqual(res["stop_reason"], "session_time")
        self.assertEqual(res["generations"], 1)

    def test_bad_reply_recorded_and_children_cut_after_validation(self):
        bad = [{"name": f"bad{i}", "components": []} for i in range(4)]
        llm = RoleLLM(["just prose", children_reply(bad + [child(56), child(80, tag=1)])])
        e, _ = engine(llm, fake_sim(), cfg(n_islands=1, children_per_call=2, max_generations=2))
        e.run()
        self.assertTrue(any("no children" in (h.get("note") or "") for h in e.history))
        self.assertEqual(e.stats["evaluated"], 2)

    def test_gateway_outage_cools_down_before_giving_up(self):
        slept = []
        e, _ = engine(RoleLLM([], fail=True), fake_sim(), cfg(max_generations=20, llm_fail_generations=3,
                                                               llm_cooldown_s=300))
        e.sleep = slept.append
        res = e.run()
        self.assertEqual(res["stop_reason"], "model_unavailable")
        self.assertEqual(slept, [300, 600])

    def test_llm_logs_not_overwritten_after_resume(self):
        llm = RoleLLM([children_reply([child(56)])])
        e, out = engine(llm, fake_sim(), cfg(n_islands=1, max_generations=1))
        e.run()
        n1 = len(list((out / "llm").glob("*.json")))
        e2, _ = engine(llm, fake_sim(), cfg(n_islands=1, max_generations=1), out)
        e2.resume()
        e2.generation = 0                      # as if the job had been killed inside generation 0
        e2.run()
        self.assertGreater(len(list((out / "llm").glob("*.json"))), n1)
        import csv
        with (out / "llm_calls.csv").open(encoding="utf-8") as f:
            self.assertEqual({r["session"] for r in csv.DictReader(f)}, {"1", "2"})

    def test_hardware_over_budget_not_a_win(self):
        llm = RoleLLM([children_reply([child(56, n_sw=3)])])
        e, out = engine(llm, fake_sim({56: 3.0}), cfg(max_generations=1))
        res = e.run()
        self.assertIsNone(res["win"])
        self.assertTrue(any(not x["in_class"] for x in e.archive.entries()))
        self.assertGreater(e.archive.best()["g_net"], 1.1 * HUMAN["bar"])


if __name__ == "__main__":
    unittest.main()
