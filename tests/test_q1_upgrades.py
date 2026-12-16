"""Q1 upgrades of Line A: E1 (speccheck witness/seeds), E2 (template_v2, template_ms), E3 (seeded SA/GA),
E4 (SDOF piezo), and the bug fixes A-BUG-1, 3, 4, 5, 6."""
import cmath
import csv
import hashlib
import json
import math
import random
import re
import tempfile
import unittest
from pathlib import Path

from piezo_synth import spec
from piezo_synth.circuit import Circuit, Component, design_hash, get_param, parse_circuit, to_dict, topology_hash, \
    validate
from piezo_synth.evaluate import Evaluation
from piezo_synth.llm import LLMReply, ScriptedLLM, proposals_from
from piezo_synth.netlist import build_netlist, build_screen_netlist, reference_circuit, witness_circuit
from piezo_synth.records import RunRecorder
from piezo_synth.search import SearchConfig, run_search
from piezo_synth.sim import Simulator
from tests.fakes import FakeBackend
from tests.test_search import POOR, SSHI_NO_CLAMP, WITNESS, multi, physics, screen_meas


def _props(p, think=False):
    return json.loads(p.ask([], think=think).answer)["proposals"]


def never_met(text):
    """Every structure passes the screen; no design ever meets the spec (the search runs to its budget)."""
    if "Vst vsn" in text:
        return screen_meas(text, 2.0)
    return POOR


# ================================================================ A-BUG-1: OneShotLLM syntax repair

class OneShotRepairTest(unittest.TestCase):
    INVALID = json.dumps({"proposals": [{"name": "broken", "components": [{"id": "X1", "type": "Q"}]}]})

    def test_round1_repair_reaches_the_model_when_nothing_was_usable(self):
        from piezo_synth.baselines import OneShotLLM
        good = json.dumps({"proposals": [dict(WITNESS, name="fixed")]})
        inner = ScriptedLLM([self.INVALID, good, "never"])
        o = OneShotLLM(inner)
        o.ask([{"role": "user", "content": "x"}], think=True)
        rep = o.ask([{"role": "user", "content": "repair"}], think=False)      # search.py's attempt 2
        self.assertEqual(len(inner.received), 2)
        self.assertEqual(rep.answer, good)
        later = [o.ask([], think=True), o.ask([], think=False)]
        self.assertEqual(len(inner.received), 2)                             # frozen afterwards
        for r in later:
            props = proposals_from(r.answer)
            self.assertEqual([p["name"] for p in props], ["fixed"])
            self.assertTrue(all(p["done"] is True for p in props))
            self.assertEqual(r.completion_tokens, 0)

    def test_no_repair_call_when_the_first_reply_was_usable(self):
        from piezo_synth.baselines import OneShotLLM
        good = json.dumps({"proposals": [WITNESS]})
        inner = ScriptedLLM([good, "never"])
        o = OneShotLLM(inner)
        o.ask([], think=True)
        r = o.ask([], think=False)
        self.assertEqual(len(inner.received), 1)
        self.assertTrue(all(p["done"] is True for p in proposals_from(r.answer)))

    def test_failed_repair_is_replayed_without_new_calls(self):
        from piezo_synth.baselines import OneShotLLM
        inner = ScriptedLLM([self.INVALID, "still nothing", "never"])
        o = OneShotLLM(inner)
        o.ask([], think=True)
        rep = o.ask([], think=False)
        self.assertEqual(rep.answer, "still nothing")
        again = o.ask([], think=True)
        self.assertEqual(len(inner.received), 2)
        self.assertEqual(again.answer, "still nothing")

    def test_oneshot_search_simulates_the_repaired_design(self):
        from piezo_synth.baselines import OneShotLLM
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            sim = Simulator(FakeBackend(physics), out, workers=2)
            cfg = SearchConfig(max_rounds=4, min_rounds=1, size_budget=4, size_lambda=2, mc_samples=0,
                               heartbeat_s=0.01, drain_top=1, stagnation=10 ** 6)
            o = OneShotLLM(ScriptedLLM([self.INVALID, multi(WITNESS), "never"]))
            res = run_search(cfg, o, sim, RunRecorder(out, quiet=True))
            self.assertTrue(res.met_search)
            with (out / "proposals.csv").open() as f:
                self.assertIn("evaluated", [r["status"] for r in csv.DictReader(f)])


# ================================================================ A-BUG-6: refine / coord

def _circ():
    return Circuit("t", [Component("D1", "D", ("pzp", "out"), model="DSCH"),
                         Component("C1", "C", ("out", "0"), value=1e-7),
                         Component("R1", "R", ("pzn", "0"), value=1e3)])


def _peak_eval(c):
    s = -abs(math.log10(get_param(c, "C1", "value") / 4.7e-6))
    return Evaluation(scalar=s, all_pass=s > -0.5)


class RefineFixTest(unittest.TestCase):
    def test_refine_stops_once_the_spec_is_met(self):
        from piezo_synth.refine import refine
        c = _circ()
        best, ev, tried = refine(c, _peak_eval(c), _peak_eval, budget=200, rng=random.Random(1))
        self.assertTrue(ev.all_pass)
        self.assertTrue(tried[-1][1].all_pass)
        self.assertEqual(sum(1 for _, e in tried if e.all_pass), 1)

    def test_refine_is_resumable_through_its_state(self):
        from piezo_synth.refine import refine
        c = _circ()

        def ev(x):
            return Evaluation(scalar=-abs(math.log10(get_param(x, "C1", "value") / 4.7e-6)))
        n = {"k": 0}

        def stop():
            n["k"] += 1
            return n["k"] > 3
        st = {}
        _, ev1, t1 = refine(c, ev(c), ev, budget=200, rng=random.Random(2), should_stop=stop, state=st)
        self.assertEqual(len(t1), 3)
        self.assertFalse(st.get("finished"))
        best, ev2, t2 = refine(c, ev(c), ev, budget=200, rng=random.Random(2), state=st)
        self.assertTrue(st.get("finished"))
        self.assertGreaterEqual(ev2.scalar, ev1.scalar)
        self.assertAlmostEqual(get_param(best, "C1", "value") / 4.7e-6, 1.0, delta=0.06)
        # the resumed call starts from the best point so far, not from the start again
        self.assertNotEqual(design_hash(t2[0][0]), design_hash(t1[0][0]))


class CoordInterruptTest(unittest.TestCase):
    def test_interrupted_coord_is_not_marked_done(self):
        from piezo_synth.search import _Search, _Topo
        from piezo_synth.sizer import Sizer
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            sim = Simulator(FakeBackend(physics), out, workers=2)
            s = _Search(SearchConfig(sizer="coord", size_budget=8, mc_samples=0), None, sim,
                        RunRecorder(out, quiet=True))
            ref = reference_circuit()
            s.reference = s._new_candidate(ref, s._evaluate(ref, "reference"), "reference", None)
            c = parse_circuit(SSHI_NO_CLAMP)
            topo = _Topo(topology_hash(c), c.name)
            s.topos[topo.topo_hash] = topo
            ev = s._evaluate(c, "root")
            topo.root = s._new_candidate(c, ev, "llm", None, topo)
            topo.sizer = Sizer(c, ev, 8, random.Random(1))
            s._coord(topo, lambda: False)
            self.assertFalse(topo.sizer.done)
            self.assertEqual(topo.n_size_evals, 0)
            s._coord(topo, lambda: True)
            self.assertTrue(topo.sizer.done)
            self.assertGreater(topo.n_size_evals, 0)
            self.assertLessEqual(topo.n_size_evals, 8)


# ================================================================ A-BUG-5: screen audit on the same preset

class ScreenAuditPresetTest(unittest.TestCase):
    def test_high_screen_and_sizing_use_the_low_screens_best_preset(self):
        from piezo_synth import screenaudit
        ton_re = re.compile(r"PULSE\(0 1 \S+ 100n 100n (\S+) ")

        def by_ton(text):
            m = ton_re.search(text)
            return {"isn": float(m.group(1)) * 10.0 if m else 1e-6, "vout": 1.8}
        backend = FakeBackend(by_ton)
        item = {"run": "r", "spec": "P1", "name": "sshi", "circuit": WITNESS, "worst_ratio": 0.1}
        seen = {}

        class _Stub:
            class best_ev:
                all_pass = False
                cond_pass = 0
            n_evals = 0
        orig = screenaudit._size
        screenaudit._size = lambda c, *a, **k: (seen.setdefault("c", c), (None, _Stub()))[1]
        try:
            with tempfile.TemporaryDirectory() as d:
                sim = Simulator(backend, Path(d), workers=1)
                screenaudit.audit([item], sim, seed=1)
        finally:
            screenaudit._size = orig
        low = [t for t in backend.calls if "Vst vsn 0 1.8" in t]
        high = [t for t in backend.calls if "Vst vsn 0 2.4" in t]
        self.assertEqual(len(high), len(spec.SCREEN["conditions"]))          # one preset only
        best_ton = max(float(ton_re.search(t).group(1)) for t in low)
        self.assertTrue(all(float(ton_re.search(t).group(1)) == best_ton for t in high))
        sized = [x for x in seen["c"].components if x.type == "SYNC"][0].ton
        self.assertAlmostEqual(sized, best_ton, delta=best_ton * 1e-5)
        self.assertNotAlmostEqual(sized, 34e-6, delta=1e-9)


# ================================================================ E2: template_v2 (A-BUG-2)

V1_DESIGN_HASHES = {"FBR": "dbda384d399e", "FBR+Z": "7b7f058353c0", "doubler": "e71eaada9f31",
                    "doubler+Z": "c6c2595e1209", "P-SSHI": "6f8faf417edd", "P-SSHI+Z": "c78951d3cb72",
                    "S-SSHI": "f02c2fe193b1", "S-SSHI+Z": "9d95af081763", "SECE": "3e05cb28ffc2",
                    "SECE+Z": "08f6889942f2", "SSHC": "73e0eda20213", "SSHC+Z": "13538704f1e4"}


def _gauss(a, b):
    n = len(b)
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(a[r][i]))
        a[i], a[p], b[i], b[p] = a[p], a[i], b[p], b[i]
        for r in range(i + 1, n):
            f = a[r][i] / a[i][i]
            for k in range(i, n):
                a[r][k] -= f * a[i][k]
            b[r] -= f * b[i]
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (b[i] - sum(a[i][k] * x[k] for k in range(i + 1, n))) / a[i][i]
    return x


def _share(caps, closed, v):
    """Ideal-switch charge redistribution: switches in `closed` merge nodes; charge on every merged node is
    conserved. caps: [(id, a, b, C)], v: id -> voltage V(a) - V(b). Returns the new voltages."""
    parent = {}

    def find(n):
        parent.setdefault(n, n)
        while parent[n] != n:
            n = parent[n]
        return n
    for a, b in closed:
        parent[find(a)] = find(b)
    q, edges = {}, []
    for cid, a, b, c in caps:
        A, B = find(a), find(b)
        q[A] = q.get(A, 0.0) + c * v[cid]
        q[B] = q.get(B, 0.0) - c * v[cid]
        if A != B:
            edges.append((A, B, c))
    comp = {n: n for n in q}

    def cf(n):
        while comp[n] != n:
            n = comp[n]
        return n
    for A, B, _ in edges:
        comp[cf(A)] = cf(B)
    refs = {}
    for n in sorted(q):
        refs.setdefault(cf(n), n)
    unk = [n for n in sorted(q) if refs[cf(n)] != n]
    idx = {n: i for i, n in enumerate(unk)}
    m = [[0.0] * len(unk) for _ in unk]
    rhs = [q[n] for n in unk]
    for A, B, c in edges:
        for X, Y in ((A, B), (B, A)):
            if X in idx:
                m[idx[X]][idx[X]] += c
                if Y in idx:
                    m[idx[X]][idx[Y]] -= c
    sol = _gauss(m, rhs) if unk else []
    pot = {n: 0.0 for n in q}
    pot.update({n: sol[idx[n]] for n in unk})
    return {cid: pot[find(a)] - pot[find(b)] for cid, a, b, _ in caps}


def flip_ratio(circ: Circuit, cp: float = 25e-9, events: int = 400) -> float:
    """Steady-state voltage inversion of the switched-capacitor network at the peaks (bridge holds the piezo at
    +-1 V between events; flying capacitors keep their charge): -V_after / V_before. 1 = full inversion,
    0 = a short, < 0 = the piezo keeps part of its own polarity."""
    caps = [(x.id, x.nodes[0], x.nodes[1], x.value) for x in circ.components if x.type == "C"]
    caps.append(("Cpz", "pzp", "pzn", cp))
    syncs = sorted((x for x in circ.components if x.type == "SYNC"), key=lambda s: s.phase or 0.0)
    phases = [[x.nodes for x in circ.components if x.type == "S" and x.ctrl == s.id] for s in syncs]
    v = {cid: 0.0 for cid, *_ in caps}
    sign, after = 1.0, None
    for _ in range(events):
        v["Cpz"] = sign
        for closed in phases:
            v = _share(caps, closed, v)
        if sign > 0:
            after = v["Cpz"]
        sign = -sign
    return -after


class TemplateV2Test(unittest.TestCase):
    def test_v1_library_is_unchanged(self):
        from piezo_synth.baselines import template_circuits
        got = {c.name: design_hash(c) for c in template_circuits()}
        self.assertEqual(got, V1_DESIGN_HASHES)
        sece = next(c for c in template_circuits() if c.name == "SECE")
        self.assertEqual(next(x for x in sece.components if x.id == "D5").nodes, ("0", "n1"))

    def test_v2_library_valid_distinct_and_fixed(self):
        from piezo_synth.baselines import template_circuits
        cs = template_circuits(version=2)
        self.assertEqual(len(cs), 12)
        for c in cs:
            self.assertEqual(validate(c), [], c.name)
        self.assertEqual(len({topology_hash(c) for c in cs}), 12)
        names = {c.name for c in cs}
        for n in ("FBR", "doubler", "P-SSHI", "S-SSHI", "SECE-boost", "SSHC-flycap"):
            self.assertIn(n, names)
            self.assertIn(n + "+Z", names)
        self.assertNotIn("SECE", names)
        self.assertNotIn("SSHC", names)

    def test_boost_sece_wiring_and_quarter_period_timing(self):
        from piezo_synth.baselines import template_circuits
        c = next(x for x in template_circuits(version=2) if x.name == "SECE-boost")
        by = {x.id: x for x in c.components}
        at_n1 = sorted(x.id for x in c.components if "n1" in x.nodes)
        self.assertEqual(at_n1, ["D5", "L1", "S1"])
        self.assertEqual(set(by["L1"].nodes), {"nr", "n1"})
        self.assertEqual(set(by["S1"].nodes), {"n1", "0"})
        self.assertEqual(by["D5"].nodes, ("n1", "out"))                     # flyback into out, anode on n1
        self.assertFalse([x for x in c.components if x.type == "C" and "nr" in x.nodes])   # no buck input cap
        cp = spec.search_conditions()[0].cp
        quarter = math.pi / 2 * math.sqrt(by["L1"].value * cp)
        g = next(x for x in c.components if x.type == "SYNC")
        self.assertAlmostEqual(g.ton / quarter, 1.0, delta=0.05)

    def test_v1_sshc_never_inverts_and_v2_flying_cap_does(self):
        from piezo_synth.baselines import template_circuits
        old = next(x for x in template_circuits() if x.name == "SSHC")
        c2 = next(x for x in old.components if x.id == "C2").value
        cp = 25e-9
        self.assertAlmostEqual(flip_ratio(old, cp), -cp / (cp + 2 * c2), places=6)   # v+ = Vr Cp/(Cp+2 C2) > 0
        new = next(x for x in template_circuits(version=2) if x.name == "SSHC-flycap")
        self.assertEqual(sum(x.type == "S" for x in new.components), 4)
        self.assertEqual(sum(x.type == "C" and "out" not in x.nodes for x in new.components), 1)
        g = flip_ratio(new, cp)
        beta = next(x for x in new.components if x.type == "C" and "out" not in x.nodes).value / cp
        self.assertAlmostEqual(g, -(1 - beta) / (1 + beta + 2 * beta ** 2), places=6)
        self.assertGreater(g, 0.05)                                          # a genuine polarity inversion
        for cp_alt in (21.25e-9, 30e-9, 47e-9, 56.4e-9):                     # every spec's Cp range
            self.assertGreater(flip_ratio(new, cp_alt), 0.0)
        # the two phases never overlap at the highest excitation frequency of any spec (200 Hz)
        g1, g2 = sorted((x for x in new.components if x.type == "SYNC"), key=lambda s: s.phase)
        self.assertLess(g1.phase / 200 + g1.ton, g2.phase / 200)

    def test_template_proposer_v2(self):
        from piezo_synth.baselines import TemplateProposer, template_circuits
        p = TemplateProposer(seed=3, version=2)
        names = []
        for _ in range(4):
            names += [x["name"] for x in _props(p)]
        self.assertEqual(sorted(names), sorted(c.name for c in template_circuits(version=2)))


# ================================================================ E2: template_ms (multi-start)

class TemplateMultiStartTest(unittest.TestCase):
    def test_proposer_sends_library_then_value_restarts_forever(self):
        from piezo_synth.baselines import TemplateMultiStartProposer, TemplateProposer, template_circuits
        p = TemplateMultiStartProposer(seed=5, per_round=3)
        ref = TemplateProposer(seed=5, per_round=3)
        for _ in range(4):
            a, b = _props(p), _props(ref)
            self.assertEqual([x["name"] for x in a], [x["name"] for x in b])
            self.assertFalse(any(x.get("restart") or x.get("done") for x in a))
        lib = {topology_hash(c): design_hash(c) for c in template_circuits()}
        fams = set()
        for _ in range(8):
            props = _props(p)
            self.assertEqual(len(props), 3)
            for x in props:
                self.assertTrue(x["restart"])
                self.assertFalse(x.get("done"))
                c = parse_circuit(x)
                self.assertEqual(validate(c), [])
                th = topology_hash(c)
                self.assertIn(th, lib)
                self.assertNotEqual(design_hash(c), lib[th])
                fams.add(th)
        self.assertEqual(len(fams), 12)                                     # round robin over the library

    def test_restart_values_are_log_uniform_within_the_spread_and_limits(self):
        from piezo_synth.baselines import TemplateMultiStartProposer, template_circuits
        p = TemplateMultiStartProposer(seed=1, spread=10.0)
        nominal = {c.name: c for c in template_circuits()}
        for _ in range(60):
            c = p._restart_circuit()
            base = nominal[c.name.split(" ")[0]]
            for x, y in zip(c.components, base.components):
                if x.type in ("R", "C", "L"):
                    lo, hi = spec.LIMITS[x.type]
                    self.assertTrue(max(lo, y.value / 10) * 0.999 <= x.value <= min(hi, y.value * 10) * 1.001)
                if x.type == "SYNC":
                    self.assertEqual(x.phase, y.phase)

    def test_search_spends_the_whole_budget_with_es_restarts(self):
        from piezo_synth.baselines import TemplateMultiStartProposer
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            sim = Simulator(FakeBackend(never_met), out, workers=4)
            cfg = SearchConfig(max_rounds=10 ** 4, min_rounds=1, proposals_per_round=3, size_budget=4, size_lambda=2,
                               mc_samples=0, heartbeat_s=0.01, drain_top=12, stagnation=10 ** 6, async_sizing=False,
                               max_sims=900)
            res = run_search(cfg, TemplateMultiStartProposer(seed=2), sim, RunRecorder(out, quiet=True))
            self.assertEqual(res.stop_reason, "sim_budget")
            t = json.loads((out / "timing.json").read_text())
            self.assertGreaterEqual(t["n_sims"], 900)
            self.assertEqual(t["n_topologies"], 12)
            self.assertGreaterEqual(t["n_restarts"], 2)
            ev = [json.loads(l) for l in (out / "events.jsonl").read_text().splitlines()]
            sized = {e["topo"] for e in ev if e["kind"] == "size_generation"}
            self.assertGreater(len(sized), 12)                              # ES ran on restarts, past the library
            self.assertTrue(any(e["kind"] == "restart" for e in ev))
            with (out / "proposals.csv").open() as f:
                rows = list(csv.DictReader(f))
            self.assertFalse([r for r in rows if r["status"] == "duplicate"])
            self.assertTrue([r for r in rows if r["move"] == "value_restart"])

    def test_restart_of_unknown_structure_is_a_new_topology(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            sim = Simulator(FakeBackend(physics), out, workers=2)
            cfg = SearchConfig(max_rounds=2, min_rounds=1, size_budget=4, size_lambda=2, mc_samples=0,
                               heartbeat_s=0.01, drain_top=1)
            run_search(cfg, ScriptedLLM([multi(dict(WITNESS, restart=True))]), sim, RunRecorder(out, quiet=True))
            t = json.loads((out / "timing.json").read_text())
            self.assertEqual((t["n_topologies"], t["n_restarts"]), (1, 0))


# ================================================================ E3: template-seeded SA and GA

def _toy(d):
    return {"kind": "evaluated", "scalar": float(sum(c["type"] == "D" for c in d["components"]))}


class SeededClassicTest(unittest.TestCase):
    def _seeded_rounds(self, p):
        from piezo_synth.baselines import TemplateProposer
        ref = TemplateProposer(seed=3)
        lib_order = []
        for _ in range(4):
            lib_order += [topology_hash(parse_circuit(x)) for x in _props(ref)]
        sent = []
        for _ in range(4):
            props = _props(p)
            sent += [topology_hash(parse_circuit(x)) for x in props]
            for x in props:
                self.assertTrue(x["rationale"].startswith("template seed"), x["rationale"])
            p.tell([_toy(x) for x in props])
        self.assertEqual(sent, lib_order)                                    # same order as the template arm

    def test_seeded_sa_evaluates_the_library_then_anneals_from_the_best(self):
        from piezo_synth.baselines import SeededAnnealingProposer, template_circuits
        p = SeededAnnealingProposer(seed=3)
        self._seeded_rounds(p)
        best = max(template_circuits(), key=lambda c: sum(x.type == "D" for x in c.components))
        self.assertEqual(topology_hash(p.current), topology_hash(best))
        props = _props(p)
        self.assertTrue(all(x["rationale"].startswith("sa neighbour") for x in props))

    def test_seeded_ga_population_is_the_library(self):
        from piezo_synth.baselines import SeededGeneticProposer, template_circuits
        p = SeededGeneticProposer(seed=3)
        self._seeded_rounds(p)
        self.assertEqual({topology_hash(c) for _, c in p.pop}, {topology_hash(c) for c in template_circuits()})
        props = _props(p)
        self.assertTrue(all(x["rationale"].startswith("ga offspring") for x in props))

    def test_unseeded_classes_are_unchanged(self):
        from piezo_synth.baselines import AnnealingProposer, GeneticProposer
        for cls in (AnnealingProposer, GeneticProposer):
            self.assertTrue(all(x["rationale"].startswith("random initialisation") for x in _props(cls(seed=1))))


# ================================================================ run.py / experiments.py wiring

class Q1VariantWiringTest(unittest.TestCase):
    ARMS = ("template_v2", "template_ms", "template_v2_ms", "seeded_sa", "seeded_ga")

    def test_variants_registered(self):
        from piezo_synth.experiments import BENCH_ONLY_VARIANTS, CLASSIC_ORDER, VARIANTS
        for a in self.ARMS:
            self.assertIn(a, VARIANTS)
            self.assertEqual(VARIANTS[a][1], f"--baseline {a}")
            self.assertIn(a, BENCH_ONLY_VARIANTS)
            self.assertIn(a, CLASSIC_ORDER)
            self.assertGreaterEqual(VARIANTS[a][0]["stagnation"], 10 ** 6)
        for a in ("template_ms", "template_v2_ms"):
            self.assertIs(VARIANTS[a][0]["async_sizing"], False)
        self.assertEqual(VARIANTS["template"], ({"stagnation": 10 ** 6, "max_rounds": 10 ** 4, "drain_top": 12},
                                                "--baseline template"))

    def test_fake_runs_of_every_new_arm(self):
        from piezo_synth import run as run_mod
        with tempfile.TemporaryDirectory() as d:
            for a in self.ARMS:
                cfg = Path(d) / f"{a}.json"
                from piezo_synth.experiments import VARIANTS
                cfg.write_text(json.dumps(dict(VARIANTS[a][0], max_sims=700, mc_samples=0, size_budget=4,
                                               size_lambda=2, wall_clock_s=600)))
                out = Path(d) / a
                run_mod.main(["--fake", "--spec", "P2", "--baseline", a, "--config", str(cfg), "--out", str(out),
                              "--workers", "2"])
                meta = json.loads((out / "run_meta.json").read_text())
                self.assertEqual(meta["baseline"], a)
                self.assertFalse(meta["uses_model"])
                oc = json.loads((out / "outcome.json").read_text())
                if a.endswith("_ms") or a.startswith("seeded"):
                    self.assertEqual(oc["stop_reason"], "sim_budget", a)
                if a.endswith("_ms"):
                    self.assertGreater(json.loads((out / "timing.json").read_text())["n_restarts"], 0)


# ================================================================ A-BUG-3/4 + R6: experiments reporting

class ExperimentsReportingTest(unittest.TestCase):
    def _run(self, root, sp, arm, seed, met, vavg=(2.0, 1.9), n_sims=300, sim_seconds=1234.5, max_sims=3000):
        run = root / sp / arm / f"seed{seed}"
        run.mkdir(parents=True)
        (run / "outcome.json").write_text(json.dumps({
            "stop_reason": "search_spec_met" if met else "model_done", "met_search": met, "met_all": met,
            "selected_id": "c0007", "first_met": {"n_sims": n_sims // 2, "t": 1.0} if met else None,
            "failed_checks": []}))
        (run / "run_meta.json").write_text(json.dumps({"spec": sp, "label": arm, "seed": seed}))
        (run / "config.json").write_text(json.dumps({"max_sims": max_sims}))
        (run / "timing.json").write_text(json.dumps({"n_sims": n_sims, "wall_s": 600.0, "model_s": 0.0,
                                                     "sim_seconds": sim_seconds}))
        (run / "spec.json").write_text(json.dumps({
            "conditions": [{"id": "S1", "split": "search", "rl": 100e3}, {"id": "S2", "split": "search", "rl": 50e3}],
            "criteria": [{"id": "vout_min", "meas": "vavg", "op": ">=", "limit": 1.8}]}))
        with (run / "candidates.csv").open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "split", "scalar", "cond_pass"])
            w.writerow(["c0007", "search", "42.5", "2"])
        with (run / "measurements.csv").open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["candidate", "split", "condition", "vavg", "sim_ok"])
            for k, v in enumerate(vavg):
                w.writerow(["c0007", "search", f"S{k + 1}", v, "True"])
        return run

    def test_run_row_has_cpu_seconds_budget_and_power_ratio(self):
        from piezo_synth.experiments import _run_row
        with tempfile.TemporaryDirectory() as d:
            r = _run_row(self._run(Path(d), "P1", "full", 1, True))
            self.assertEqual(r["sim_seconds"], 1234.5)
            self.assertEqual(r["max_sims"], 3000)
            self.assertAlmostEqual(r["worst_power_ratio"], (1.9 / 1.8) ** 2)

    def test_classic_table_and_macros_report_cpu_and_power_ratio(self):
        from piezo_synth.experiments import aggregate, write_bench_tables
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "bench3"
            self._run(root, "P1", "full", 1, True, sim_seconds=100.0)
            self._run(root, "P1", "full", 2, True, sim_seconds=300.0)
            self._run(root, "P1", "sa", 1, False, sim_seconds=5000.0, vavg=(0.9, 0.9))
            self._run(root, "P1", "template_ms", 1, False, sim_seconds=7000.0)
            gen = Path(d) / "gen"
            write_bench_tables(gen, root)
            t = (gen / "tab_classic.tex").read_text()
            self.assertIn("Sim CPU", t)
            self.assertIn(r"P_{out}/P_{req}", t)
            self.assertIn(r"template\_ms", t)
            m = (gen / "macros_classic.tex").read_text()
            self.assertIn(r"\newcommand{\ClassicSimCpuFull}{200}", m)
            self.assertIn(r"\newcommand{\ClassicPowerRatioSa}{0.25}", m)
            self.assertIn(r"\ClassicSimCpuTemplateMs", m)
            s = {x["variant"]: x for x in aggregate(root)[1]}
            self.assertEqual(s["full"]["median_sim_cpu_s"], 200.0)

    def test_macro_names_have_no_digits(self):
        from piezo_synth.experiments import bench_macros, write_bench_tables
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "bench3"
            for arm in ("full", "sa", "template_v2", "template_v2_ms", "seeded_ga"):
                self._run(root, "P2", arm, 1, arm == "full")
            gen = Path(d) / "gen"
            write_bench_tables(gen, root, variants=["full", "template_v2", "template_v2_ms"])
            names = []
            for f in ("macros_classic.tex", "macros_bench.tex"):
                names += re.findall(r"\\newcommand\{\\([^}]*)\}", (gen / f).read_text())
            self.assertTrue(any("TemplateVTwo" in n for n in names), names)
            for n in names:
                self.assertRegex(n, r"^[A-Za-z]+$")
        summ = [{"spec": "P1", "variant": v, "runs": 2, "successes": 1, "successes_all": 0} for v in
                ("full", "template_v2")]
        self.assertIn(r"\newcommand{\BenchFullVsTemplateVTwoP}", bench_macros(summ, ["full", "template_v2"]))

    def test_fisher_against_full_uses_the_arms_specs_only(self):
        from piezo_synth.experiments import fisher_two_sided, write_bench_tables
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "bench3"
            for seed in (1, 2, 3):
                self._run(root, "P1", "full", seed, True)                 # full: 3/3 on P1, 0/3 on P2
                self._run(root, "P2", "full", seed, False)
                self._run(root, "P1", "sa", seed, False)
                self._run(root, "P2", "sa", seed, False)
                self._run(root, "P2", "seeded_sa", seed, False)          # Q1 arm on P2 only
            gen = Path(d) / "gen"
            write_bench_tables(gen, root)
            m = (gen / "macros_classic.tex").read_text()
            t = (gen / "tab_classic.tex").read_text()
        self.assertIn(r"\newcommand{\ClassicFullVsSeededSaP}{%.2g}" % fisher_two_sided(0, 3, 0, 3), m)
        self.assertIn(r"\newcommand{\ClassicFullVsSaP}{%.2g}" % fisher_two_sided(3, 6, 0, 6), m)
        self.assertIn(r"seeded\_sa p=1 (full 0/3 on P2)", t)

    def test_logrank_censors_unsolved_runs_at_the_budget_horizon(self):
        from piezo_synth import experiments
        seen = []
        orig = experiments._stats.logrank_stratified
        experiments._stats.logrank_stratified = lambda lr: (seen.extend(lr), 0.5)[1]
        try:
            with tempfile.TemporaryDirectory() as d:
                root = Path(d) / "r"
                self._run(root, "P1", "full", 1, True, n_sims=400)
                self._run(root, "P1", "oneshot", 1, False, n_sims=185)
                self._run(root, "P1", "oneshot", 2, False, n_sims=185, max_sims=0)
                experiments.write_stats(Path(d) / "gen", root, ["full:oneshot"])
        finally:
            experiments._stats.logrank_stratified = orig
        (t1, e1, t2, e2), = seen
        self.assertEqual((t1, e1), ([200.0], [True]))
        self.assertEqual(sorted(t2), [185.0, 3000.0])                         # no budget recorded: n_sims
        self.assertEqual(e2, [False, False])


# ================================================================ E1: speccheck witness json and seeds

class SpecCheckQ1Test(unittest.TestCase):
    def test_defaults(self):
        from piezo_synth import speccheck
        a = speccheck.build_parser().parse_args([])
        self.assertEqual(a.seeds, 1)
        self.assertIsNone(a.witness_json)

    def test_verdict_with_external_witness(self):
        from piezo_synth.speccheck import verdict
        self.assertEqual(verdict(False, False, True), "external_solves")
        self.assertEqual(verdict(False, True, True), "witness_solves")
        self.assertEqual(verdict(True, False, True), "textbook_solves")
        self.assertEqual(verdict(False, False), "unproven")

    def test_external_witness_and_multi_seed_sizing(self):
        from piezo_synth import speccheck
        with tempfile.TemporaryDirectory() as d:
            wj = Path(d) / "circuit.json"
            wj.write_text(json.dumps(dict(to_dict(witness_circuit()), name="c0236 two-stage RC SSHI")))
            out = Path(d) / "sc"
            speccheck.main(["--fake", "--specs", "P5", "--budget", "4", "--seeds", "3", "--witness-json", str(wj),
                            "--out", str(out)])
            s, = json.loads((out / "summary.json").read_text())
            ext = s["external"]
            self.assertEqual(ext["name"], "c0236 two-stage RC SSHI")
            self.assertEqual(ext["path"], str(wj))
            for key in ("textbook", "external"):
                runs = s[key]["sized_seeds"]
                self.assertEqual([r["seed"] for r in runs], [1, 2, 3])
                self.assertTrue(all(r["evals"] <= 4 for r in runs))
                self.assertEqual(s[key]["sized_met_seeds"], sum(r["met"] for r in runs))
            self.assertIn(s["verdict"], ("textbook_solves", "witness_solves", "external_solves", "unproven"))
            self.assertIn("external", (out / "speccheck.md").read_text())
        self.assertEqual(spec.ACTIVE, "P1")


# ================================================================ E4: SDOF electromechanical piezo

GOLDEN = {("P1", "tran"): "f67c2093c651f41757e4f01f35fd83c4db06e1d1d03c0ac9c2f293f414b16f35",
          ("P1", "screen"): "d033d3187f9f0c40116bd1d64f78948c47008611ecee4870ea5291da9a82923a",
          ("P3", "tran"): "34ef816fe56ec521540182b3893ada2841d09c79c4d5e125e3f69db1e95992b9",
          ("P3", "screen"): "670bc6852642000ca7581fede7f1b516b55fc6f663eb30e66f1de6899b90f353"}


def _hashes():
    out = {}
    for sp in ("P1", "P3"):
        with spec.using(sp):
            c = spec.search_conditions()[0]
            out[(sp, "tran")] = hashlib.sha256(build_netlist(witness_circuit(), c, title="t").encode()).hexdigest()
            out[(sp, "screen")] = hashlib.sha256(
                build_screen_netlist(witness_circuit(), c, title="t").encode()).hexdigest()
    return out


class SdofPiezoTest(unittest.TestCase):
    def test_ideal_netlists_and_cache_keys_are_unchanged(self):
        self.assertEqual(spec.PIEZO["name"], "ideal")
        self.assertEqual(_hashes(), GOLDEN)
        with spec.using_piezo("ideal"):
            self.assertEqual(_hashes(), GOLDEN)
        self.assertNotIn("piezo", spec.spec_dict())

    def test_sdof_netlist_stanza(self):
        with spec.using_piezo("sdof", k2=0.05, qm=30.0):
            self.assertEqual(spec.PIEZO, {"name": "sdof", "k2": 0.05, "qm": 30.0})
            c = spec.search_conditions()[0]
            text = build_netlist(witness_circuit(), c, title="t")
            scr = build_screen_netlist(witness_circuit(), c, title="t")
            self.assertEqual(spec.spec_dict()["piezo"], {"name": "sdof", "k2": 0.05, "qm": 30.0})
        self.assertEqual(spec.PIEZO["name"], "ideal")
        for t in (text, scr):
            self.assertNotIn("Ipz ", t)
            self.assertNotIn("PULSE(", t)
            for tok in ("Vf pzm1 0 SINE(", "Lm pzm1 pzm2", "Rm pzm2 pzm3", "Em pzm3 pzi pzp pzn",
                        "Cm pzi 0", "Bpz pzn pzp I=", "Cpz pzp pzn 2.5e-08", "Rpz pzp pzn 2e+07", "* piezo sdof:",
                        "BG1_s G1_s 0 V=", "idt(1,0,", "BG1_g 0 G1_g I="):
                self.assertIn(tok, t)
            self.assertNotRegex(t, r"(?m)^Cpz .* ic=")                   # cold-start 0 V on Cpz (no pre-charge)
        self.assertIn("I(Bpz)", text)
        self.assertIn(".meas TRAN pext AVG V(pzp,pzn)*I(Bpz)", text)
        self.assertNotIn("I(Ipz)", text)
        # the initial vibration state (ic= on Lm, Cm) is only used by LTspice with uic
        for t in (text, scr):
            self.assertRegex(t, r"(?m)^\.tran .* uic$")
        ideal = build_netlist(witness_circuit(), c, title="t") + build_screen_netlist(witness_circuit(), c, title="t")
        self.assertNotIn("uic", ideal)

    def test_sdof_open_circuit_voltage_matches_the_ideal_source(self):
        from piezo_synth.netlist import sdof_params
        for sp in spec.SPECS:
            with spec.using(sp):
                for cond in spec.CONDITIONS:
                    for k2 in (1e-6, 0.01, 0.05, 0.15):
                        p = sdof_params(cond, k2, 30.0)
                        w = 2 * math.pi * cond.freq
                        self.assertAlmostEqual(p["k"], p["m"] * w ** 2, delta=p["k"] * 1e-9)   # resonance at f
                        self.assertAlmostEqual(p["alpha"] ** 2 / (p["k"] * cond.cp + p["alpha"] ** 2), k2, places=9)
                        self.assertAlmostEqual(math.sqrt(p["k"] * p["m"]) / p["c"], 30.0, places=6)
                        zm = complex(p["c"], w * p["m"] - p["k"] / w)
                        ye = complex(1.0 / cond.rp, w * cond.cp)
                        fph = p["force"] * cmath.exp(1j * math.radians(p["phase_deg"]))
                        vph = p["alpha"] * fph / (zm * ye + p["alpha"] ** 2)          # open-circuit piezo voltage
                        voc = cond.ip / (w * cond.cp)
                        self.assertAlmostEqual(abs(vph) / voc, 1.0, places=6)
                        vel = ye * vph / p["alpha"]
                        # vel has phase 0 (I(Lm)(t) = |vel| sin(w t)), matching ideal Ipz = Ip sin(w t)
                        self.assertAlmostEqual(vel.imag / abs(vel), 0.0, places=6)
                        self.assertGreater(vel.real, 0.0)
                        self.assertEqual(p["v0"], 0.0)
                        x = vel / (1j * w)
                        self.assertAlmostEqual(p["x0"], -abs(vel) / w, delta=abs(x) * 1e-6)
                        self.assertEqual(p["vcp0"], 0.0)                              # cold start: Cpz at 0 V

    def test_sdof_sync_trigger_matches_sync_timing_and_uvlo(self):
        from piezo_synth.netlist import sdof_params, sdof_sync_coeffs, sync_timing
        cond = spec.search_conditions()[0]
        w = 2 * math.pi * cond.freq
        p = sdof_params(cond, 1e-6, 30.0)
        # In the weak-coupling sinusoidal limit I(Lm)(t) = A sin(w t), V(pzm1,pzm2)(t) = m w A cos(w t),
        # s_phi(t) = c_p * I(Lm) - s_p * V(pzm1,pzm2) must cross zero at exact sync_timing() instants
        for edges in ("pos", "neg", "both"):
            for phase in (-0.25, -0.05, -0.008, 0.0, 0.022, 0.05, 0.25):
                for uvlo in (False, True):
                    phi_p = phase + (spec.CONTROLLERS["uvlo"]["delay_frac"] if uvlo else 0.0)
                    c_p, s_p = sdof_sync_coeffs(cond.freq, p["m"], phi_p)

                    def s_phi(t):
                        return c_p * math.sin(w * t) - s_p * (w * p["m"] * math.cos(w * t))

                    t0, period = sync_timing(34e-6, phase, edges, cond.freq)
                    if uvlo:
                        t0 += spec.CONTROLLERS["uvlo"]["delay_frac"] / cond.freq
                    # Check t0 and t0 + period: s_phi(t) == 0 with the exact expected crossing direction
                    eps = 1e-6
                    for k in (0, 1):
                        tk = t0 + k * period
                        self.assertAlmostEqual(s_phi(tk), 0.0, places=9, msg=(edges, phase, uvlo, tk))
                        slope = (s_phi(tk + eps) - s_phi(tk - eps)) / (2 * eps)
                        if edges == "pos":
                            self.assertLess(slope, 0.0)          # positive -> negative zero crossing
                        elif edges == "neg":
                            self.assertGreater(slope, 0.0)       # negative -> positive zero crossing
                        else:
                            self.assertGreater(abs(slope), 1.0)  # alternating +/- crossings every T/2
        # Verify emitted netlist arms for pos, neg, both, non-zero phase, and uvlo gating
        base = witness_circuit()
        with spec.using_piezo("sdof", k2=0.05, qm=30.0):
            for edges, phase in (("pos", 0.022), ("neg", -0.05), ("both", -0.008)):
                circ = Circuit("s", [Component(c.id, c.type, c.nodes, c.value, c.model, c.ctrl, c.ton,
                                               phase if c.type == "SYNC" else c.phase,
                                               edges if c.type == "SYNC" else c.edges) for c in base.components])
                t = build_netlist(circ, cond, title="t")
                self.assertIn("V(pzm1,pzm2)", t)
                self.assertEqual("G1_bp" in t, edges in ("pos", "both"))
                self.assertEqual("G1_bn" in t, edges in ("neg", "both"))
                self.assertNotIn("V(out)>1", t)
                with spec.using_controller("uvlo"):
                    tu = build_netlist(circ, cond, title="t")
                    self.assertIn("(V(out)>1)", tu)
                    self.assertNotIn("PULSE(", tu)

    def test_sdof_sync_both_arms_cross_reset_and_inhibit_on_rebound(self):
        cond = spec.search_conditions()[0]
        with spec.using_piezo("sdof", k2=0.15, qm=30.0):
            text = build_netlist(witness_circuit(), cond, title="t")
        # Extract emitted B-source I= expressions for ap, bp, an, bn and check cross-reset & cross-inhibit
        exprs = dict(re.findall(r"^B(G1_(?:ap|bp|an|bn)) 0 \1 I=(.+)$", text, re.M))
        self.assertEqual(set(exprs), {"G1_ap", "G1_bp", "G1_an", "G1_bn"})
        self.assertIn("(V(G1_bp)>0.5)|(V(G1_bn)>0.5)", exprs["G1_ap"])
        self.assertIn("(V(G1_bn)>0.5)|(V(G1_bp)>0.5)", exprs["G1_an"])
        self.assertIn("(V(G1_bn)<0.5)", exprs["G1_bp"])
        self.assertIn("(V(G1_bp)<0.5)", exprs["G1_bn"])

        def eval_b(expr: str, nodes: dict) -> float:
            py_expr = re.sub(r"V\(([^)]+)\)", lambda m: f"n[{m.group(1)!r}]", expr)
            py_expr = py_expr.replace("&", " and ").replace("|", " or ").replace("if(", "_if(")
            return float(eval(py_expr, {"__builtins__": {}, "_if": lambda c, a, b: a if c else b}, {"n": nodes}))

        # Scenario: N just fired (bn=1.0, tmn=28e-6 < t_blank), stale ap=1.0 from earlier glitch, and
        # velocity rebounds negative (G1_s = -1e-6 < 0) during the SSHI flip!
        state = {"G1_s": -1e-6, "G1_ap": 1.0, "G1_bp": 0.0, "G1_tmp": 0.0,
                 "G1_an": 0.0, "G1_bn": 1.0, "G1_tmn": 28e-6}
        self.assertLess(eval_b(exprs["G1_ap"], state), 0.0)     # ap must discharge (cross-reset by bn)
        self.assertLessEqual(eval_b(exprs["G1_bp"], state), 0.0) # bp must NOT fire while bn > 0.5 (cross-inhibit)
        # Symmetric scenario: P just fired (bp=1.0, tmp=28e-6), stale an=1.0, velocity rebounds positive
        state2 = {"G1_s": +1e-6, "G1_ap": 0.0, "G1_bp": 1.0, "G1_tmp": 28e-6,
                  "G1_an": 1.0, "G1_bn": 0.0, "G1_tmn": 0.0}
        self.assertLess(eval_b(exprs["G1_an"], state2), 0.0)
        self.assertLessEqual(eval_b(exprs["G1_bn"], state2), 0.0)

    def test_analytic_backend_reads_the_sdof_source(self):
        from piezo_synth.run import analytic_backend
        c = spec.search_conditions()[0]
        with tempfile.TemporaryDirectory() as d:
            ideal = analytic_backend(build_netlist(witness_circuit(), c), d, 1).meas
            ideal_s = analytic_backend(build_screen_netlist(witness_circuit(), c), d, 1).meas
            with spec.using_piezo("sdof", k2=0.05, qm=30.0):
                sd = analytic_backend(build_netlist(witness_circuit(), c), d, 1).meas
                sd_s = analytic_backend(build_screen_netlist(witness_circuit(), c), d, 1).meas
        self.assertAlmostEqual(sd["vavg"], ideal["vavg"])
        self.assertAlmostEqual(sd_s["isn"], ideal_s["isn"])

    def test_reproduce_and_run_cli_with_sdof(self):
        from piezo_synth import reproduce
        from piezo_synth import run as run_mod
        with tempfile.TemporaryDirectory() as d:
            cj = Path(d) / "circuit.json"
            cj.write_text(json.dumps(to_dict(witness_circuit())))
            out = Path(d) / "rep"
            reproduce.main([str(cj), "--out", str(out), "--fake", "--conditions", "S1,S2", "--piezo", "sdof",
                            "--k2", "0.15", "--qm", "30"])
            js = json.loads((out / "reproduce.json").read_text())
            self.assertEqual(js["piezo"], {"name": "sdof", "k2": 0.15, "qm": 30.0})
            nets = [p.read_text() for p in out.rglob("circuit.net")]
            self.assertTrue(nets)
            self.assertTrue(all("Bpz pzn pzp" in t for t in nets))
            out2 = Path(d) / "rep2"
            reproduce.main([str(cj), "--out", str(out2), "--fake", "--conditions", "S1"])
            self.assertEqual(json.loads((out2 / "reproduce.json").read_text())["piezo"], {"name": "ideal"})
            self.assertTrue(all("Ipz pzn pzp" in p.read_text() for p in out2.rglob("circuit.net")))
            cfg = Path(d) / "c.json"
            cfg.write_text(json.dumps({"max_sims": 200, "mc_samples": 0, "size_budget": 4, "size_lambda": 2}))
            ro = Path(d) / "run"
            run_mod.main(["--fake", "--baseline", "template", "--config", str(cfg), "--out", str(ro), "--workers", "2",
                          "--piezo", "sdof", "--k2", "0.05", "--qm", "30"])
            meta = json.loads((ro / "run_meta.json").read_text())
            self.assertEqual(meta["piezo"], {"name": "sdof", "k2": 0.05, "qm": 30.0})
            self.assertEqual(json.loads((ro / "spec.json").read_text())["piezo"]["name"], "sdof")
        self.assertEqual(spec.PIEZO["name"], "ideal")


if __name__ == "__main__":
    unittest.main()
