import json
import math
import re
import shlex
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from piezo_synth import (
    core_synth,
    evo_arena,
    evo_eval,
    evo_humans,
    evo_prompts,
    evo_rebar,
    evo_run,
    evo_specialists,
)
from piezo_synth.core_canon import canonical_reduce
from piezo_synth.core_library import sshc_multi
from piezo_synth.evo_engine import Engine, EvoConfig
from piezo_synth.evo_genome import genome_hash, parse_genome, to_dict, validate_genome
from piezo_synth.records import RunRecorder
from piezo_synth.evo_run import FakeEvoLLM, fake_backend
from piezo_synth.llm import LLMReply
from piezo_synth.sim import Simulator
from tools import panda_paper2_120core as launcher

WIDE = evo_arena.arena("yue2024_wide")
WIDE_CS = evo_arena.arena("yue2024_wide_cs")
CAPS_CS = evo_arena.arena("yue2024_caps_cs")
LOWV_CS = evo_arena.arena("yue2024_lowv_cs")
SSHI_CS = evo_arena.arena("yue2024_sshi_cs")
STRONG_K2_CS = evo_arena.arena("yue2024_strong_k2_cs")


class SpecialistsAndCriticTest(unittest.TestCase):
    def test_four_specialists_and_eight_bottlenecks_registered(self):
        self.assertEqual(
            evo_specialists.SPECIALISTS,
            ("power_stage", "timing_control", "coldstart_startup", "ledger_critic"),
        )
        self.assertEqual(
            evo_specialists.GENERATOR_SPECIALISTS,
            ("power_stage", "timing_control", "coldstart_startup"),
        )
        self.assertEqual(len(evo_specialists.BOTTLENECKS), 8)
        for tag in (
            "coldstart_lockout",
            "dact_body_stall",
            "low_voc_sub_uvlo",
            "rating_5v_cliff",
            "coss_ringing_no_zcs",
            "lesr_i2r_dominant",
            "detector_chatter",
            "narrow_vrect_window",
        ):
            self.assertIn(tag, evo_specialists.BOTTLENECKS)
        # Role classes instantiate cleanly with distinct prompts
        roles = [
            evo_specialists.PowerStageArchitect(),
            evo_specialists.TimingControlArchitect(),
            evo_specialists.ColdStartArchitect(),
            evo_specialists.LedgerPhysicsCritic(),
        ]
        self.assertEqual([r.role for r in roles], list(evo_specialists.SPECIALISTS))

    def test_classify_bottlenecks_hits_all_eight_tags(self):
        g_sshi = evo_humans.sshi(WIDE_CS, 120e-6)
        # 1. Cold-start lockout + dact_body_stall + low_voc_sub_uvlo
        e_cs = {
            "genome": to_dict(g_sshi),
            "g_net": 5.0,
            "vrect": 2.0,
            "coldstart": {"passed": False, "started": False, "vout_end": 0.65},
            "losses": {},
        }
        tags_wide = evo_specialists.classify_bottlenecks(e_cs, WIDE_CS)
        self.assertIn("coldstart_lockout", tags_wide)
        self.assertIn("dact_body_stall", tags_wide)
        self.assertNotIn("low_voc_sub_uvlo", tags_wide)

        tags_lowv = evo_specialists.classify_bottlenecks(e_cs, LOWV_CS)
        self.assertIn("coldstart_lockout", tags_lowv)
        self.assertIn("low_voc_sub_uvlo", tags_lowv)

        # 2. rating_5v_cliff
        e_5v = {"error": "exceeds voltage rating 5.0 V", "vrect": 4.9, "g_net": 0.0}
        self.assertIn("rating_5v_cliff", evo_specialists.classify_bottlenecks(e_5v, WIDE_CS))

        # 3. coss_ringing_no_zcs + lesr_i2r_dominant + detector_chatter + narrow_vrect_window
        e_loss = {
            "genome": to_dict(g_sshi),
            "g_net": 8.0,
            "p_out_w": 100e-6,
            "switch_ons_per_cycle": 12.0,
            "losses": {"e_lesr": 0.25, "e_sw": 0.20},
            "pareto_b": {"g_peak": 8.0, "g_wide_v": 2.0},
        }
        tags_loss = evo_specialists.classify_bottlenecks(e_loss, WIDE_CS)
        self.assertIn("lesr_i2r_dominant", tags_loss)
        self.assertIn("coss_ringing_no_zcs", tags_loss)
        self.assertIn("detector_chatter", tags_loss)
        self.assertIn("narrow_vrect_window", tags_loss)

    def test_critic_route_parsing_and_coldstart_rescue_guarantee(self):
        # Malformed LLM reply falls back cleanly to deterministic routing
        fb = evo_specialists.parse_critic_routes(
            "not json", n_islands=4, has_coldstart_pending=True, require_coldstart=True, generation=0
        )
        self.assertEqual(len(fb), 4)
        self.assertTrue(any(r["specialist"] == "coldstart_startup" for r in fb))

        # Even when LLM returns routes omitting coldstart_startup while pending rescues exist,
        # parser guarantees a coldstart_startup island with pareto_target="coldstart_rescue".
        llm_json = json.dumps({
            "routes": [
                {"island": 0, "specialist": "power_stage", "pareto_target": "peak_gain", "directive": "dir 0"},
                {"island": 1, "specialist": "timing_control", "pareto_target": "wide_vrect", "directive": "dir 1"},
                {"island": 2, "specialist": "power_stage", "pareto_target": "low_hw_cost", "directive": "dir 2"},
            ],
            "notebook": ["test note"],
        })
        parsed = evo_specialists.parse_critic_routes(
            llm_json, n_islands=3, has_coldstart_pending=True, require_coldstart=True, generation=1
        )
        self.assertEqual(len(parsed), 3)
        self.assertTrue(any(r["specialist"] == "coldstart_startup" and r["pareto_target"] == "coldstart_rescue"
                            for r in parsed))

    def test_specialist_prompts_and_legacy_arena_text_isolation(self):
        human = {"bar": 7.0, "best": "human-sshi-120u"}
        # Legacy arena prompt MUST NOT contain UVLO cold-start section
        legacy_txt = evo_prompts._arena_text(WIDE, human)
        self.assertNotIn("Cold-start & UVLO", legacy_txt)

        # Cold-start arena prompt MUST contain UVLO cold-start section
        cs_txt = evo_prompts._arena_text(WIDE_CS, human)
        self.assertIn("Cold-start & UVLO", cs_txt)
        self.assertIn("body diodes", cs_txt)

        # Specialist messages build properly for all 3 generator specialists
        for sp in evo_specialists.GENERATOR_SPECIALISTS:
            msgs = evo_specialists.specialist_messages(
                sp, "mutate", LOWV_CS, parents=[], directive="improve gain",
                n_children=2, history=[], human=human, pareto_target="peak_gain",
                require_coldstart=True,
            )
            self.assertEqual(len(msgs), 2)
            self.assertIn("Return exactly 2 children", msgs[1]["content"])
            self.assertIn("COLD-START REQUIREMENT", msgs[0]["content"])
            self.assertIn("SUB-UVLO", msgs[0]["content"])


class ColdStartAttachmentTest(unittest.TestCase):
    def test_attach_coldstart_candidates_wide_lowv_sshi_and_caps(self):
        from piezo_synth.evo_genome import hardware
        from piezo_synth.fast_solver import fast_evaluate_genome

        # 1. yue2024_wide_cs: all 6 startup grafts valid, distinct (hash, c_flying_f), zero 100 kOhm bleed resistor
        g_sshi = evo_humans.sshi(WIDE_CS, 120e-6)
        base_fast_g = fast_evaluate_genome(g_sshi, WIDE_CS).g_net
        cands = evo_specialists.attach_coldstart_candidates(g_sshi, WIDE_CS)
        tags = [t for t, _ in cands]
        self.assertEqual(
            set(tags),
            {"cs_fbr_dsch", "cs_bypass_2d", "cs_grein_30n", "cs_greinacher_1c", "cs_cw2_30n", "cs_cw2_3c"},
        )
        dedup_keys = [(genome_hash(g), round(hardware(g)["c_flying_f"], 12)) for _, g in cands]
        self.assertEqual(len(dedup_keys), len(set(dedup_keys)))
        for tag, g_cs in cands:
            self.assertEqual(validate_genome(g_cs, WIDE_CS.limits), [], tag)
            if tag in ("cs_grein_30n", "cs_greinacher_1c", "cs_cw2_30n", "cs_cw2_3c"):
                # Floating-bridge topologies must receive passive D("0", "pzn", "DSCH"), NOT a voltage-choking 100k R
                rs = [c for c in g_cs.components if c.type == "R" and set(c.nodes) == {"pzn", "0"}]
                self.assertEqual(rs, [], f"{tag} must not attach bleed resistor when n_pass_diode allows D(0,pzn)")
                ds = [c for c in g_cs.components if c.type == "D" and c.model == "DSCH" and c.nodes == ("0", "pzn")]
                self.assertTrue(ds, f"{tag} missing passive D(0, pzn, DSCH) clamp")
                red = canonical_reduce(g_cs)
                ds_red = [c for c in red.components if c.type == "D" and c.model == "DSCH" and c.nodes == ("0", "pzn")]
                self.assertTrue(ds_red, f"canonical_reduce stripped D(0, pzn, DSCH) on {tag}")
            if tag in ("cs_cw2_30n", "cs_cw2_3c"):
                # Floating-bridge CW2 C2 must couple push-pull to pzn rather than single-ended 0
                pzn_caps = [c for c in g_cs.components if c.type == "C" and "pzn" in c.nodes]
                self.assertEqual(len(pzn_caps), 1, f"{tag} expected push-pull C2 on pzn")
        # Greinacher + D(0, pzn, DSCH) preserves >=99% of floating-bridge SSHI steady-state gain (no 100k choke!)
        cand_map = dict(cands)
        self.assertGreaterEqual(fast_evaluate_genome(cand_map["cs_grein_30n"], WIDE_CS).g_net, 0.99 * base_fast_g)
        self.assertGreaterEqual(fast_evaluate_genome(cand_map["cs_greinacher_1c"], WIDE_CS).g_net, 0.99 * base_fast_g)

        # 2. yue2024_lowv_cs (Voc=1.0 <= V_uvlo_on + 0.2): multipliers ordered FIRST
        cands_lowv = evo_specialists.attach_coldstart_candidates(g_sshi, LOWV_CS)
        tags_lowv = [t for t, _ in cands_lowv]
        mult_tags = {"cs_grein_30n", "cs_greinacher_1c", "cs_cw2_30n", "cs_cw2_3c"}
        self.assertTrue(set(tags_lowv[:4]) <= mult_tags)
        for tag, g_cs in cands_lowv:
            self.assertEqual(validate_genome(g_cs, LOWV_CS.limits), [], tag)

        # 3. yue2024_sshi_cs (tight limits: n_cap=1, c_flying_f=50 nF): still yields valid in-class grafts
        cands_narrow = evo_specialists.attach_coldstart_candidates(g_sshi, SSHI_CS)
        self.assertTrue(len(cands_narrow) >= 2)
        for tag, g_cs in cands_narrow:
            self.assertEqual(validate_genome(g_cs, SSHI_CS.limits), [], tag)

        # 4. yue2024_caps_cs (inductorless 4-cap SSHC): respects flying cap budget & n_cap <= 11
        g_sshc4 = sshc_multi(4, CAPS_CS.cp_f)
        cands_caps = evo_specialists.attach_coldstart_candidates(g_sshc4, CAPS_CS)
        self.assertTrue(len(cands_caps) >= 2)
        for tag, g_cs in cands_caps:
            self.assertEqual(validate_genome(g_cs, CAPS_CS.limits), [], tag)


class FakeBackendColdStartPhysicsTest(unittest.TestCase):
    def test_fake_backend_enforces_realistic_coldstart_physics(self):
        with tempfile.TemporaryDirectory() as tmp:
            sim_w = Simulator(fake_backend(WIDE_CS), Path(tmp) / "w", workers=2)
            sim_l = Simulator(fake_backend(LOWV_CS), Path(tmp) / "l", workers=2)
            try:
                g_dact = evo_humans.sshi(WIDE_CS, 120e-6)
                cs_dact = evo_eval.evaluate_coldstart(g_dact, WIDE_CS, sim_w, label="dact")
                self.assertTrue(cs_dact.ok)
                self.assertFalse(cs_dact.started)
                self.assertLess(cs_dact.vout_end, WIDE_CS.coldstart.v_uvlo_on)

                cands_w = dict(evo_specialists.attach_coldstart_candidates(g_dact, WIDE_CS))
                # 4x DSCH starts on Voc=2.0 V
                cs_dsch_w = evo_eval.evaluate_coldstart(cands_w["cs_fbr_dsch"], WIDE_CS, sim_w, label="dsch-w")
                self.assertTrue(cs_dsch_w.ok and cs_dsch_w.started and cs_dsch_w.feasible)

                # 4x DSCH stalls on Voc=1.0 V (sub-UVLO!)
                cs_dsch_l = evo_eval.evaluate_coldstart(cands_w["cs_fbr_dsch"], LOWV_CS, sim_l, label="dsch-l")
                self.assertTrue(cs_dsch_l.ok)
                self.assertFalse(cs_dsch_l.started)
                self.assertLess(cs_dsch_l.vout_end, LOWV_CS.coldstart.v_uvlo_on)

                # Greinacher & CW2 multipliers start on Voc=1.0 V
                for tag in ("cs_greinacher_1c", "cs_cw2_3c"):
                    cs_m = evo_eval.evaluate_coldstart(cands_w[tag], LOWV_CS, sim_l, label=f"{tag}-l")
                    self.assertTrue(cs_m.ok and cs_m.started and cs_m.feasible, f"{tag} failed on lowv_cs: {cs_m}")
            finally:
                sim_w.close()
                sim_l.close()


class _DactOnlyLLM:
    """Emits only DACT-only SSHI children (no passive startup) to test cold-start gating and repair."""

    def __init__(self, a: evo_arena.Arena):
        self.a = a
        self.k = 0

    def ask(self, messages, think=True, max_tokens=8192):
        sysm, user = messages[0]["content"], messages[1]["content"]
        if "LedgerPhysicsCritic" in sysm and "routing" in user.lower():
            ans = json.dumps({"routes": [], "notebook": ["dact-only route"]})
        elif "LedgerPhysicsCritic" in sysm or "the lab's analyst" in sysm:
            ans = json.dumps({"diagnoses": [], "lessons": ["dact-only diag"]})
        elif "head of a circuit-research lab" in sysm:
            n = int(re.search(r"Write (\d+) directions", user).group(1))
            ans = json.dumps({
                "directions": [{"hypothesis": f"h{i}", "mechanism": "m", "try": "t", "falsify": "f"} for i in range(n)],
                "notebook": ["n"],
            })
        else:
            n = int(re.search(r"Return exactly (\d+) children", user).group(1))
            children = []
            for _ in range(n):
                self.k += 1
                g = to_dict(evo_humans.sshi(self.a, 120e-6 + 50e-6 * self.k))
                g["name"] = f"dact-only-{self.k}"
                children.append(g)
            ans = json.dumps({"children": children})
        return LLMReply(answer=ans, seconds=0.0, prompt_tokens=10, completion_tokens=20, finish="stop")


class EnginePaper2IntegrationTest(unittest.TestCase):
    def test_coldstart_gating_blocks_dact_only_without_repair(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            sim = Simulator(fake_backend(WIDE_CS), out, workers=2)
            try:
                cfg = EvoConfig(
                    n_islands=2, children_per_call=1, g_lab=1, size_budget=4, mc_samples=2,
                    max_generations=1, llm_concurrency=1,
                    require_coldstart=True, auto_coldstart_repair=False,
                )
                eng = Engine(cfg, WIDE_CS, _DactOnlyLLM(WIDE_CS), sim, RunRecorder(out),
                             human={"bar": 2.0, "best": "fbr"})
                eng.run()
                self.assertGreater(eng.stats["coldstart_evals"], 0)
                self.assertEqual(eng.stats["coldstart_passed"], 0)
                self.assertGreater(eng.stats["coldstart_failed"], 0)
                self.assertEqual(len(eng.archive), 0)
                self.assertEqual(eng.wins, [])
                self.assertGreater(len(eng._all_coldstart_pending()), 0)
            finally:
                sim.close()

    def test_auto_coldstart_repair_rescues_dact_only_on_wide_and_lowv(self):
        for ar in (WIDE_CS, LOWV_CS):
            with self.subTest(arena=ar.id), tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp)
                sim = Simulator(fake_backend(ar), out, workers=2)
                try:
                    cfg = EvoConfig(
                        n_islands=1, children_per_call=1, g_lab=1, size_budget=4, mc_samples=2,
                        max_generations=1, llm_concurrency=1,
                        require_coldstart=True, auto_coldstart_repair=True,
                    )
                    eng = Engine(cfg, ar, _DactOnlyLLM(ar), sim, RunRecorder(out),
                                 human={"bar": 2.0, "best": "fbr"})
                    eng.run()
                    self.assertGreater(eng.stats["coldstart_repaired"], 0)
                    self.assertGreater(eng.stats["coldstart_passed"], 0)
                    self.assertGreater(len(eng.archive), 0)
                    top = eng.archive.best()
                    self.assertTrue(top["coldstart"]["passed"])
                    self.assertIsNotNone(top.get("coldstart_graft"))
                    self.assertEqual(validate_genome(parse_genome(top["genome"]), ar.limits), [])
                finally:
                    sim.close()

    def test_fast_warmstart_evals_forwarded_to_size_genome(self):
        seen_warmstart = []
        from piezo_synth import evo_engine as ee
        orig_size = ee.size_genome

        def spy_size(*args, **kwargs):
            seen_warmstart.append(kwargs.get("fast_warmstart_evals", 0))
            return orig_size(*args, **kwargs)

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            sim = Simulator(fake_backend(WIDE_CS), out, workers=2)
            try:
                cfg = EvoConfig(
                    n_islands=1, children_per_call=1, g_lab=2, size_budget=4, mc_samples=2,
                    max_generations=1, llm_concurrency=1,
                    require_coldstart=True, auto_coldstart_repair=True,
                    fast_warmstart_evals=16,
                )
                with mock.patch.object(ee, "size_genome", side_effect=spy_size):
                    eng = Engine(cfg, WIDE_CS, FakeEvoLLM(WIDE_CS), sim, RunRecorder(out),
                                 human={"bar": 2.0, "best": "fbr"})
                    eng.run()
                self.assertTrue(seen_warmstart)
                self.assertTrue(all(v == 16 for v in seen_warmstart), seen_warmstart)
            finally:
                sim.close()

    def test_evo_run_end_to_end_wide_cs_and_lowv_cs(self):
        for arena_id in ("yue2024_wide_cs", "yue2024_lowv_cs"):
            with self.subTest(arena=arena_id), tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / arena_id
                rc = evo_run.main([
                    "--arena", arena_id, "--out", str(out), "--fake",
                    "--specialist-team", "--coldstart", "--auto-coldstart-repair",
                    "--fast-prescreen", "--fast-warmstart", "8", "--pareto-grid",
                    "--islands", "3", "--children", "2", "--g-lab", "1",
                    "--size-budget", "6", "--mc", "2", "--max-generations", "2",
                    "--workers", "2", "--llm-concurrency", "2",
                ])
                self.assertEqual(rc, 0)
                state = json.loads((out / "state.json").read_text(encoding="utf-8"))
                arch = json.loads((out / "archive.json").read_text(encoding="utf-8"))
                outcome = json.loads((out / "outcome.json").read_text(encoding="utf-8"))

                self.assertTrue(state["config"]["specialist_team"])
                self.assertTrue(state["config"]["require_coldstart"])
                self.assertTrue(state["config"]["auto_coldstart_repair"])
                self.assertEqual(state["config"]["fast_warmstart_evals"], 8)
                self.assertTrue(state["config"]["eval_pareto_grid"])

                self.assertGreater(state["specialist_stats"]["ledger_critic"]["calls"], 0)
                gen_calls = sum(state["specialist_stats"][s]["calls"]
                                for s in evo_specialists.GENERATOR_SPECIALISTS)
                self.assertGreater(gen_calls, 0)

                self.assertGreater(len(arch["entries"]), 0)
                for e in arch["entries"]:
                    self.assertTrue(e["coldstart"]["passed"])
                self.assertIn("pareto_ab", arch)
                self.assertIn("pareto", outcome)
                self.assertIn("specialist_stats", outcome)
                self.assertGreater(arch["pareto_ab"]["pareto_a"]["n_points"], 0)
                self.assertGreater(arch["pareto_ab"]["pareto_b"]["n_points"], 0)
                self.assertGreaterEqual(arch["pareto_ab"]["pareto_b"]["envelope_auc"], 0.0)

    def test_legacy_state_resume_populates_specialist_and_coldstart_defaults(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            legacy_state = {
                "generation": 2,
                "archive": {"entries": []},
                "islands": [{"id": 0, "members": [], "failures": [], "directive": "",
                             "best_g": None, "since_improve": 0, "reseed": False}],
                "notebook": [],
                "op_stats": {},
                "history": [],
                "seen": [],
                "attempts": {},
                "session": 1,
                "wins": [],
                "stats": {"llm_calls": 3},
                "elapsed_s": 10.0,
            }
            (out / "state.json").write_text(json.dumps(legacy_state), encoding="utf-8")
            sim = Simulator(fake_backend(WIDE_CS), out, workers=2)
            try:
                cfg = EvoConfig(n_islands=1, specialist_team=True, require_coldstart=True)
                eng = Engine(cfg, WIDE_CS, FakeEvoLLM(WIDE_CS), sim, RunRecorder(out), human={"bar": 2.0})
                self.assertTrue(eng.resume())
                self.assertEqual(eng.islands[0]["specialist"], "power_stage")
                self.assertEqual(eng.islands[0]["coldstart_pending"], [])
                self.assertIn("coldstart_evals", eng.stats)
                self.assertIn("ledger_critic", eng.specialist_stats)
            finally:
                sim.close()


class RebarPaper2Test(unittest.TestCase):
    def test_rebar_coldstart_repair_pareto_and_fast_validate(self):
        from piezo_synth import evo_pareto
        subset = {"fbr": evo_humans.fbr(WIDE_CS), "human-sshi-120u": evo_humans.sshi(WIDE_CS, 120e-6)}
        val_subset = {
            "fbr-dact": (evo_humans.fbr(WIDE_CS), WIDE_CS),
            "human-sshi-120u": (evo_humans.sshi(WIDE_CS, 120e-6), WIDE_CS),
        }
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            src = d / "src_cal.json"
            src.write_text(json.dumps({"passed": True, "arena": "yue2024_sshi",
                                       "fitted": {"ron_ohm": 2.5}, "human_bar": {"bar": 7.19}}), encoding="utf-8")
            out = d / "rebar_wide_cs"
            with mock.patch.object(evo_rebar, "class_humans", return_value=subset), \
                    mock.patch.object(evo_pareto, "default_validation_circuits", return_value=val_subset):
                rc = evo_rebar.main(
                    ["--arena", "yue2024_wide_cs", "--calibration", str(src), "--out", str(out),
                     "--budget", "6", "--workers", "2",
                     "--coldstart", "--auto-coldstart-repair", "--pareto-grid", "--fast-validate"],
                    backend=fake_backend(WIDE_CS),
                )
            self.assertEqual(rc, 0)
            cal = json.loads((out / "calibration.json").read_text(encoding="utf-8"))
            hb = cal["human_bar"]
            self.assertIsNotNone(hb["bar_raw"])
            self.assertIsNotNone(hb["bar_coldstart"])
            self.assertEqual(hb["bar"], hb["bar_coldstart"])
            self.assertGreater(len(hb["coldstart_circuits"]), 0)
            # DACT-only SSHI must have failed raw cold-start and been repaired!
            self.assertFalse(hb["circuits"]["human-sshi-120u"]["coldstart"]["passed"])
            self.assertIn("coldstart_repaired", hb["circuits"]["human-sshi-120u"])
            self.assertGreater(hb["pareto_a"]["n_points"], 0)
            self.assertGreater(hb["pareto_b"]["n_points"], 0)
            self.assertIn("fast_vs_ltspice", hb)
            fv = json.loads((out / "fast_vs_ltspice.json").read_text(encoding="utf-8"))
            self.assertEqual(fv["n_circuits"], 2)

    def test_rebar_strong_k2_preserves_arena_k2_over_source_calibration(self):
        subset = {"fbr": evo_humans.fbr(STRONG_K2_CS)}
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            src = d / "src_cal.json"
            src.write_text(json.dumps({
                "passed": True,
                "arena": "yue2024_sshi",
                "fitted": {"k2": 0.002, "qm": 30.0, "ron_ohm": 2.5},
                "human_bar": {"bar": 7.19},
            }), encoding="utf-8")
            out = d / "rebar_k2"
            with mock.patch.object(evo_rebar, "class_humans", return_value=subset):
                rc = evo_rebar.main(
                    ["--arena", "yue2024_strong_k2_cs", "--calibration", str(src), "--out", str(out),
                     "--budget", "4", "--workers", "2"],
                    backend=fake_backend(STRONG_K2_CS),
                )
            self.assertEqual(rc, 0)
            cal = json.loads((out / "calibration.json").read_text(encoding="utf-8"))
            self.assertAlmostEqual(cal["fitted"]["k2"], 0.05)
            self.assertAlmostEqual(cal["fitted"]["ron_ohm"], 2.5)
            loaded = evo_humans.calibrated_arena("yue2024_strong_k2_cs", out)
            self.assertAlmostEqual(loaded.k2, 0.05)
            self.assertAlmostEqual(loaded.tech.ron_ohm, 2.5)


class PandaPaper2LauncherTest(unittest.TestCase):
    def test_wave0_jobs_all_four_arenas_and_fast_validate(self):
        w0 = launcher.build_wave0_jobs()
        self.assertEqual(len(w0), 4)
        self.assertEqual(
            [j.arena for j in w0],
            ["yue2024_wide_cs", "yue2024_caps_cs", "yue2024_lowv_cs", "yue2024_strong_k2_cs"],
        )
        self.assertIn("--fast-validate", w0[0].command)
        for j in w0[1:]:
            self.assertNotIn("--fast-validate", j.command)
        for j in w0:
            self.assertNotIn("'", j.command)
            for flag in ("--coldstart", "--auto-coldstart-repair", "--pareto-grid"):
                self.assertIn(flag, j.command)
            # Command flags must parse cleanly via evo_rebar._args
            tokens = shlex.split(j.command)
            self.assertEqual(tokens[:4], ["python3", "-u", "-m", "piezo_synth.evo_rebar"])
            parsed = evo_rebar._args(tokens[4:])
            self.assertEqual(parsed.arena, j.arena)
            self.assertTrue(parsed.coldstart and parsed.auto_coldstart_repair and parsed.pareto_grid)

    def test_wave1_exact_15_pods_120_cores_ablations_and_cli_parsing(self):
        w1 = launcher.build_wave1_jobs()
        self.assertEqual(len(w1), 15)
        self.assertEqual(sum(j.cpus for j in w1), 120)
        self.assertEqual(len({j.name for j in w1}), 15)
        self.assertEqual(len({j.out_dir for j in w1}), 15)

        for j in w1:
            self.assertEqual((j.cpus, j.memory, j.shm, j.scratch, j.timeout),
                             (8, "16Gi", "1Gi", "5Gi", 432000))
            self.assertRegex(j.name, r"^[a-z0-9-]+$")
            self.assertNotIn("'", j.command)

        # Pods 1-4: wide_cs seeds 0-3
        self.assertEqual([j.arena for j in w1[0:4]], ["yue2024_wide_cs"] * 4)
        # Pods 5-7: caps_cs seeds 0-2
        self.assertEqual([j.arena for j in w1[4:7]], ["yue2024_caps_cs"] * 3)
        # Pods 8-10: lowv_cs seeds 0-2
        self.assertEqual([j.arena for j in w1[7:10]], ["yue2024_lowv_cs"] * 3)
        # Pods 11-12: strong_k2_cs seeds 0-1
        self.assertEqual([j.arena for j in w1[10:12]], ["yue2024_strong_k2_cs"] * 2)

        # All 12 full pods parse via evo_run._args with full Paper-2 + ratchet stack enabled
        for j in w1[:12]:
            tokens = shlex.split(j.command)
            self.assertEqual(tokens[:4], ["python3", "-u", "-m", "piezo_synth.evo_run"])
            p = evo_run._args(tokens[4:])
            self.assertTrue(p.specialist_team and p.coldstart and p.auto_coldstart_repair
                            and p.fast_prescreen and p.fast_ratchet and p.pareto_grid
                            and p.no_stagnation and p.strict_hill_climb)
            self.assertEqual(p.fast_warmstart, 48)

        # Pod 13: no_specialists ablation
        p13 = evo_run._args(shlex.split(w1[12].command)[4:])
        self.assertFalse(p13.specialist_team)
        self.assertTrue(p13.coldstart and p13.auto_coldstart_repair and p13.fast_prescreen
                        and p13.fast_ratchet and p13.pareto_grid
                        and p13.no_stagnation and p13.strict_hill_climb)
        self.assertEqual(p13.fast_warmstart, 48)

        # Pod 14: no_fast_solver ablation (no fast_prescreen, no fast_warmstart, no fast_ratchet)
        p14 = evo_run._args(shlex.split(w1[13].command)[4:])
        self.assertTrue(p14.specialist_team and p14.coldstart and p14.auto_coldstart_repair
                        and p14.pareto_grid and p14.no_stagnation and p14.strict_hill_climb)
        self.assertFalse(p14.fast_prescreen)
        self.assertFalse(p14.fast_ratchet)
        self.assertEqual(p14.fast_warmstart, 0)

        # Pod 15: core_synth held-out SECE rediscovery
        tokens15 = shlex.split(w1[14].command)
        self.assertEqual(tokens15[:4], ["python3", "-u", "-m", "piezo_synth.core_synth"])
        p15 = core_synth._args(tokens15[4:])
        self.assertEqual(p15.arena, "yue2024_wide_cs")
        self.assertEqual(p15.holdout, ["sece"])
        self.assertTrue(p15.coldstart and p15.auto_coldstart_repair and p15.fast_prescreen and p15.pareto_grid)

    def test_dry_run_and_mocked_submission_records_jobs_jsonl(self):
        with tempfile.TemporaryDirectory() as tmp:
            work_root = Path(tmp)
            repo = work_root / "piezo"
            repo.mkdir()
            # Dry-run succeeds without touching gpu or runs/jobs.jsonl
            rc = launcher.main(["--wave", "wave1", "--dry-run", "--work-root", str(work_root), "--cwd", str(repo)])
            self.assertEqual(rc, 0)
            self.assertFalse((repo / "runs" / "jobs.jsonl").exists())

            # Mocked submission invokes runner with exact 120-core pod resource specs
            calls = []

            def fake_runner(wrapped, **kwargs):
                calls.append((wrapped, kwargs))
                return f"job-{len(calls)}"

            rc = launcher.main(
                ["--wave", "wave1", "--image", "img:latest", "--work-root", str(work_root), "--cwd", str(repo)],
                runner=fake_runner,
            )
            self.assertEqual(rc, 0)
            self.assertEqual(len(calls), 15)
            for wrapped, kw in calls:
                self.assertIn("export PIEZO_SIM_SCRATCH=/scratch;", wrapped)
                self.assertEqual(kw["gpus"], 0)
                self.assertEqual(kw["cpus"], 8)
                self.assertEqual(kw["memory"], "16Gi")
                self.assertEqual(kw["shm"], "1Gi")
                self.assertEqual(kw["scratch"], "5Gi")
                self.assertEqual(kw["timeout"], 432000)
                self.assertEqual(kw["image"], "img:latest")
                self.assertEqual(kw["subdir"], "piezo")
            lines = (repo / "runs" / "jobs.jsonl").read_text(encoding="utf-8").strip().splitlines()
            self.assertEqual(len(lines), 15)

    def test_immediate120_and_open_ic_self_heal_retry_and_dec23_margin(self):
        self.assertEqual(launcher.POD_TIMEOUT, 432000)
        imm = launcher.build_immediate120_jobs()
        oic = launcher.build_open_ic_jobs()
        for j in imm[:14] + oic:
            self.assertEqual(j.memory, "16Gi")
            self.assertEqual(j.timeout, 432000)
            self.assertNotIn("'", j.command)
            wrapped = launcher.wrap_command(j.command, f"runs/logs/{j.name}.log", j.scratch)
            self.assertIn("--hours 160 --session-hours 114", wrapped)
            self.assertIn("--resume", wrapped)
            self.assertIn("for _try in $(seq 1 8);", wrapped)
            self.assertIn(f"rm -f \"{j.out_dir}/outcome.json\"", wrapped)
            self.assertIn("session_time|wall_time|max_generations", wrapped)
            self.assertIn("sleep 120;", wrapped)



class RatchetAndHillClimbTest(unittest.TestCase):
    def test_no_stagnation_never_stops_and_escalates_reseeding_to_two_islands(self):
        # Verify both no_stagnation=True AND stagnation_cycles=0
        for label, extra in (("flag", {"no_stagnation": True, "stagnation_cycles": 1}),
                             ("zero_cycles", {"no_stagnation": False, "stagnation_cycles": 0})):
            with self.subTest(mode=label), tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp)
                sim = Simulator(fake_backend(WIDE_CS), out, workers=2)
                try:
                    cfg = EvoConfig(
                        n_islands=4, children_per_call=1, g_lab=1, size_budget=4, mc_samples=2,
                        max_generations=4, llm_concurrency=1, size_per_island=0, **extra,
                    )
                    eng = Engine(cfg, WIDE_CS, _DactOnlyLLM(WIDE_CS), sim, RunRecorder(out),
                                 human={"bar": 2.0, "best": "fbr"})
                    res = eng.run()
                    self.assertEqual(res["stop_reason"], "max_generations")
                    self.assertEqual(res["generations"], 4)

                    # At stagnant_cycles >= 2, _reseed_stagnant_islands must reseed up to 2 stagnant islands
                    eng.generation = 2
                    eng.stagnant_cycles = 2
                    for i, si in enumerate((5, 3, 1, 0)):
                        eng.islands[i].update(since_improve=si, reseed=False, members=[{"hash": f"m{i}"}])
                    eng._reseed_stagnant_islands()
                    reseeded = [s["id"] for s in eng.islands if s["reseed"]]
                    self.assertEqual(reseeded, [0, 1])
                    self.assertEqual(eng.islands[0]["members"], [])
                    self.assertEqual(eng.islands[1]["members"], [])
                    self.assertEqual(len(eng.islands[2]["members"]), 1)
                finally:
                    sim.close()

    def test_fast_ratchet_gates_inferior_allows_better_or_cheaper_and_coldstart_rescue(self):
        from types import SimpleNamespace
        from piezo_synth import evo_engine as ee, evo_sizing, fast_solver
        from piezo_synth.evo_genome import hardware

        g_parent = evo_humans.sshi(WIDE_CS, 1000e-6)
        g_parent_d = to_dict(g_parent)
        p_hash = genome_hash(g_parent)
        parent_entry = {
            "name": g_parent.name, "hash": p_hash, "g_net": 7.5,
            "hardware": hardware(g_parent), "genome": g_parent_d,
            "coldstart": {"passed": True},
        }
        # Distinct structure child 1 (more expensive / same class): SSHI + extra resistor on pzn->0
        g_child_exp = parse_genome(dict(
            g_parent_d, name="child-exp",
            components=g_parent_d["components"] + [{"id": "R9", "type": "R", "nodes": ["pzn", "0"], "value": 1e5}],
        ))
        # Micro-sized version with altered R9 value to verify g_warm is forwarded to LTspice
        g_child_warm = parse_genome(dict(
            g_parent_d, name="child-exp",
            components=g_parent_d["components"] + [{"id": "R9", "type": "R", "nodes": ["pzn", "0"], "value": 2.5e5}],
        ))
        # Cheaper child (FBR): strictly lower pareto_a_cost than SSHI
        g_cheap = evo_humans.fbr(WIDE_CS)
        g_cheap_d = to_dict(g_cheap)

        class _SingleChildLLM:
            def __init__(self, child_dict):
                self.child_dict = child_dict

            def ask(self, messages, think=True, max_tokens=8192):
                if "analyst" in messages[0]["content"] or "LedgerPhysicsCritic" in messages[0]["content"]:
                    return LLMReply(answer='{"diagnoses":[],"lessons":[]}', seconds=0.0, finish="stop")
                return LLMReply(answer=json.dumps({"children": [self.child_dict]}), seconds=0.0, finish="stop")

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            sim = Simulator(fake_backend(WIDE_CS), out, workers=2)
            try:
                cfg = EvoConfig(
                    n_islands=1, children_per_call=1, size_per_island=0, max_generations=1,
                    ban_reduced_duplicates=False, require_coldstart=True,
                    fast_ratchet=True, fast_ratchet_evals=6, fast_ratchet_tol=0.98,
                )
                # Case A: inferior child rejected before LTspice (0 LTspice evals)
                eng_a = Engine(cfg, WIDE_CS, _SingleChildLLM(to_dict(g_child_exp)), sim, RunRecorder(out / "a"),
                               human={"bar": 2.0})
                eng_a.islands[0]["members"] = [dict(parent_entry)]
                with mock.patch.object(fast_solver, "fast_evaluate_genome",
                                       return_value=SimpleNamespace(ok=True, g_net=8.0)), \
                        mock.patch.object(evo_sizing, "fast_micro_size",
                                          return_value=(g_child_warm, SimpleNamespace(ok=True, g_net=3.0))), \
                        mock.patch.object(ee, "evaluate_genome") as mock_lt:
                    eng_a._island_step(eng_a.islands[0])
                self.assertEqual(eng_a.stats["fast_ratchet_rejected"], 1)
                self.assertEqual(eng_a.stats["evaluated"], 0)
                self.assertEqual(mock_lt.call_count, 0)
                self.assertAlmostEqual(eng_a._fast_g_cache[p_hash], 8.0)
                self.assertTrue(any("fast_ratchet:" in f["error"] for f in eng_a.islands[0]["failures"]))

                # Case B: cheaper child with fast_G > 0 passes ratchet into LTspice
                eng_b = Engine(cfg, WIDE_CS, _SingleChildLLM(g_cheap_d), sim, RunRecorder(out / "b"),
                               human={"bar": 2.0})
                eng_b.islands[0]["members"] = [dict(parent_entry)]
                with mock.patch.object(fast_solver, "fast_evaluate_genome",
                                       return_value=SimpleNamespace(ok=True, g_net=8.0)), \
                        mock.patch.object(evo_sizing, "fast_micro_size",
                                          return_value=(g_cheap, SimpleNamespace(ok=True, g_net=1.2))), \
                        mock.patch.object(ee, "evaluate_genome",
                                          return_value=SimpleNamespace(ok=False, g_net=0.0, error="stub")) as mock_lt:
                    eng_b._island_step(eng_b.islands[0])
                self.assertEqual(eng_b.stats["fast_ratchet_rejected"], 0)
                self.assertEqual(mock_lt.call_count, 1)

                # Case C: child meeting tol*ref_fast_g forwards micro-sized g_warm to LTspice
                eng_c = Engine(cfg, WIDE_CS, _SingleChildLLM(to_dict(g_child_exp)), sim, RunRecorder(out / "c"),
                               human={"bar": 2.0})
                eng_c.islands[0]["members"] = [dict(parent_entry)]
                with mock.patch.object(fast_solver, "fast_evaluate_genome",
                                       return_value=SimpleNamespace(ok=True, g_net=8.0)), \
                        mock.patch.object(evo_sizing, "fast_micro_size",
                                          return_value=(g_child_warm, SimpleNamespace(ok=True, g_net=7.9))), \
                        mock.patch.object(ee, "evaluate_genome",
                                          return_value=SimpleNamespace(ok=False, g_net=0.0, error="stub")) as mock_lt:
                    eng_c._island_step(eng_c.islands[0])
                self.assertEqual(mock_lt.call_count, 1)
                forwarded_g = mock_lt.call_args[0][0]
                r9_vals = [c.value for c in forwarded_g.components if c.id == "R9"]
                self.assertEqual(r9_vals, [2.5e5])

                # Case D: ColdStartArchitect rescuing non-starting parent -> ref_fast_g=0.0 so child passes
                cfg_d = EvoConfig(
                    n_islands=1, children_per_call=1, size_per_island=0, max_generations=1,
                    ban_reduced_duplicates=False, require_coldstart=True, specialist_team=True,
                    fast_ratchet=True, fast_ratchet_evals=6, fast_ratchet_tol=0.98,
                )
                eng_d = Engine(cfg_d, WIDE_CS, _SingleChildLLM(to_dict(g_child_exp)), sim, RunRecorder(out / "d"),
                               human={"bar": 2.0})
                eng_d.islands[0]["specialist"] = "coldstart_startup"
                non_starter = dict(parent_entry, coldstart={"passed": False})
                eng_d.islands[0]["coldstart_pending"] = [non_starter]
                with mock.patch.object(evo_sizing, "fast_micro_size",
                                       return_value=(g_child_warm, SimpleNamespace(ok=True, g_net=1.5))), \
                        mock.patch.object(ee, "evaluate_genome",
                                          return_value=SimpleNamespace(ok=False, g_net=0.0, error="stub")) as mock_lt:
                    eng_d._island_step(eng_d.islands[0])
                self.assertEqual(eng_d.stats["fast_ratchet_rejected"], 0)
                self.assertEqual(mock_lt.call_count, 1)
            finally:
                sim.close()

    def test_strict_hill_climb_monotonically_admits_only_improvements_and_blocks_non_starters(self):
        from piezo_synth.evo_genome import hardware
        from piezo_synth.evo_pareto import pareto_a_cost

        g_parent = evo_humans.sshi(WIDE_CS, 1000e-6)
        hw_parent = hardware(g_parent)
        cost_parent = pareto_a_cost(hw_parent)
        hw_cheap = hardware(evo_humans.fbr(WIDE_CS))

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            sim = Simulator(fake_backend(WIDE_CS), out, workers=2)
            try:
                cfg = EvoConfig(n_islands=2, require_coldstart=True, strict_hill_climb=True)
                eng = Engine(cfg, WIDE_CS, FakeEvoLLM(WIDE_CS), sim, RunRecorder(out), human={"bar": 2.0})
                isl0 = eng.islands[0]
                isl0["members"] = [{"name": "p0", "hash": "hp", "g_net": 6.0, "hardware": hw_parent,
                                    "coldstart": {"passed": True}}]
                meta = {"parent_ltspice_g": 6.0, "min_parent_cost": cost_parent, "parent_wide_v": 3.0}
                fresh = [
                    # Non-starter (even with G=9.0): blocked by require_coldstart
                    {"name": "no-cs", "hash": "h1", "op": "mutate", "g_net": 9.0, "hardware": hw_parent,
                     "genome": to_dict(g_parent), "coldstart": {"passed": False}},
                    # Inferior starter: rejected by strict_hill_climb
                    {"name": "worse", "hash": "h2", "op": "mutate", "g_net": 5.5, "hardware": hw_parent,
                     "genome": to_dict(g_parent), "coldstart": {"passed": True}},
                    # Cheaper starter that opened a new archive cell: admitted
                    {"name": "cheaper", "hash": "h3", "op": "mutate", "g_net": 4.0, "hardware": hw_cheap,
                     "genome": to_dict(evo_humans.fbr(WIDE_CS)), "coldstart": {"passed": True},
                     "archived_new_cell": True},
                    # Strictly higher LTspice G: admitted
                    {"name": "better", "hash": "h4", "op": "mutate", "g_net": 6.5, "hardware": hw_parent,
                     "genome": to_dict(g_parent), "coldstart": {"passed": True}},
                ]
                eng._update_island(isl0, fresh, parent_meta=meta)
                hashes = {m["hash"] for m in isl0["members"]}
                self.assertNotIn("h1", hashes)
                self.assertNotIn("h2", hashes)
                self.assertIn("h3", hashes)
                self.assertIn("h4", hashes)
                self.assertEqual(eng.stats["hillclimb_rejected"], 1)
                self.assertTrue(any("strict_hill_climb:" in f["error"] for f in isl0["failures"]))

                # On a wide_vrect island, strictly higher g_wide_v is admitted even if peak G <= parent_G
                isl1 = eng.islands[1]
                isl1["pareto_target"] = "wide_vrect"
                eng._update_island(isl1, [
                    {"name": "wide-win", "hash": "h5", "op": "mutate", "g_net": 5.8, "g_wide_v": 4.2,
                     "hardware": hw_parent, "genome": to_dict(g_parent), "coldstart": {"passed": True}},
                ], parent_meta=meta)
                self.assertEqual([m["hash"] for m in isl1["members"]], ["h5"])
            finally:
                sim.close()

    def test_evo_run_cli_wires_all_three_ratchet_flags(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "ratchet_run"
            rc = evo_run.main([
                "--arena", "yue2024_wide_cs", "--out", str(out), "--fake",
                "--specialist-team", "--coldstart", "--auto-coldstart-repair",
                "--fast-prescreen", "--fast-ratchet", "--fast-ratchet-evals", "6",
                "--fast-ratchet-tol", "0.95", "--no-stagnation", "--strict-hill-climb",
                "--pareto-grid", "--islands", "2", "--children", "1",
                "--size-budget", "4", "--mc", "2", "--max-generations", "1",
                "--workers", "2", "--llm-concurrency", "1",
            ])
            self.assertEqual(rc, 0)
            state = json.loads((out / "state.json").read_text(encoding="utf-8"))
            cfg = state["config"]
            self.assertTrue(cfg["no_stagnation"])
            self.assertTrue(cfg["fast_ratchet"])
            self.assertEqual(cfg["fast_ratchet_evals"], 6)
            self.assertAlmostEqual(cfg["fast_ratchet_tol"], 0.95)
            self.assertTrue(cfg["strict_hill_climb"])
            self.assertIn("fast_ratchet_rejected", state["stats"])
            self.assertIn("hillclimb_rejected", state["stats"])


class HumanFairnessAndUVLOValidityTest(unittest.TestCase):
    def test_yue2024_open_ic_cs_sets_cshunt_for_switched_cap_stability(self):
        ARENAS = evo_arena.ARENAS
        self.assertAlmostEqual(ARENAS["yue2024_open_ic_cs"].cshunt_f, 1e-15)
        self.assertAlmostEqual(ARENAS["yue2024_caps_open_cs"].cshunt_f, 1e-15)
        self.assertEqual(ARENAS["yue2024_sshi"].cshunt_f, 0.0)
        self.assertEqual(ARENAS["yue2024_wide_cs"].cshunt_f, 0.0)
        self.assertEqual(ARENAS["yue2024_lowv_cs"].cshunt_f, 0.0)
        self.assertEqual(ARENAS["yue2024_strong_k2_cs"].cshunt_f, 0.0)

    def test_active_vrect_min_blocks_active_below_uvlo_off_allows_passive(self):
        from types import SimpleNamespace
        from piezo_synth import fast_solver

        lowv = LOWV_CS
        g_act = evo_humans.sshi(lowv, 1000e-6)
        g_passive = parse_genome({
            "name": "passive-dsch-fbr",
            "components": [
                {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DSCH"},
                {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": "DSCH"},
                {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": "DSCH"},
                {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": "DSCH"},
            ],
        })

        self.assertAlmostEqual(evo_eval.active_vrect_min(g_act, lowv), 1.0)
        self.assertAlmostEqual(evo_eval.active_vrect_min(g_passive, lowv), 0.3)

        meas_ok = {k: 1e-6 for k in evo_eval.NEEDED}
        meas_ok.update({"pout": 200e-6, "nflip": 20.0, "vmax_abs": 3.5})
        fake_res = SimpleNamespace(ok=True, meas=meas_ok, error="")
        self.assertFalse(evo_eval._point(g_act, lowv, 0.8875, fake_res).feasible)
        self.assertTrue(evo_eval._point(g_act, lowv, 1.05, fake_res).feasible)
        self.assertTrue(evo_eval._point(g_passive, lowv, 0.8875, fake_res).feasible)

        class _MockSim:
            def __init__(self):
                self.vrects = []

            def run(self, jobs):
                out = []
                for lbl, _net in jobs:
                    v = float(lbl.split("@")[-1])
                    self.vrects.append(v)
                    out.append(fake_res)
                return out

        sim = _MockSim()
        ev_bad = evo_eval.evaluate_genome(g_act, lowv, sim, "uvlo_bad", vrect=0.8875)
        self.assertFalse(ev_bad.ok)
        self.assertIn("UVLO", ev_bad.error)

        sim2 = _MockSim()
        ev_sweep = evo_eval.evaluate_genome(g_act, lowv, sim2, "uvlo_sweep")
        self.assertTrue(ev_sweep.ok)
        self.assertGreaterEqual(min(sim2.vrects), 1.0 - 1e-6)

        fp_below = fast_solver.fast_point(g_act, lowv, 0.8875, n_cycles=3, avg_cycles=1)
        self.assertFalse(fp_below.feasible)
        fe_below = fast_solver.fast_evaluate_genome(g_act, lowv, vrects=[0.8875], n_cycles=3, avg_cycles=1)
        self.assertFalse(fe_below.feasible)
        self.assertEqual(fe_below.g_net, 0.0)
        self.assertIn("UVLO", fe_below.error)

    def test_size_genome_min_param_bounds_and_rebar_coldstart_preserves_startup_caps(self):
        from piezo_synth import evo_sizing
        from piezo_synth.evo_genome import param_bounds, params

        lowv = LOWV_CS
        g_orig = evo_humans._series_sshi()
        orig_c_ids = {c.id for c in g_orig.components if c.type == "C"}
        cands = dict(evo_specialists.attach_coldstart_candidates(g_orig, lowv))
        g_repaired = cands["cs_cw2_30n"]
        grafted_caps = [c for c in g_repaired.components if c.type == "C" and c.id not in orig_c_ids]
        self.assertTrue(grafted_caps)
        cs_c = grafted_caps[0]
        ps = params(g_repaired)
        idx_c9 = ps.index(("comp", cs_c.id, "value"))
        self.assertLess(param_bounds(g_repaired)[idx_c9][0], 0.60 * cs_c.value)

        seen_min_c9 = []

        class _FakeCMAES:
            def __init__(self, x0, sigma, popsize, seed, bounds, **kw):
                self.bounds = bounds
                seen_min_c9.append(math.exp(bounds[idx_c9][0]))

            def stop(self):
                return "done"

        with tempfile.TemporaryDirectory() as tmp:
            sim = Simulator(fake_backend(lowv), Path(tmp), workers=1)
            try:
                with mock.patch.object(evo_sizing, "CMAES", _FakeCMAES):
                    evo_sizing.size_genome(
                        g_repaired, lowv, sim, budget=20, seed=0, label="minpb",
                        popsize=4, min_param_bounds={("comp", cs_c.id, "value"): 0.60 * cs_c.value},
                    )
                self.assertAlmostEqual(seen_min_c9[0], 0.60 * cs_c.value, places=15)
            finally:
                sim.close()

        # Verify _rebar_coldstart removes 80-eval ceiling, preserves 0.60*C_startup, and runs 0.95*C fallback on cs_post fail
        calls = []
        hb = {
            "bar": 3.0,
            "best": "orig",
            "genome": to_dict(g_orig),
            "circuits": {
                "orig": {
                    "g_resized": 3.0,
                    "vrect": 2.0,
                    "p_out_w": 1e-4,
                    "p_ctrl_w": 1e-6,
                    "genome": to_dict(g_orig),
                }
            },
        }
        cs_fail = evo_eval.ColdStartEval(False, False, False, None, None, 0.5, 0.5, 1.0, "fail")
        cs_ok = evo_eval.ColdStartEval(True, True, True, 0.2, 0.25, 1.5, 2.0, 2.5, "")
        ev_raw = evo_eval.ArenaEval(True, 3.0, 1e-4, 1e-6, 2.0, {"vmax_abs": 3.0}, "", 1)
        ev_sz = evo_eval.ArenaEval(True, 4.9, 1e-4, 1e-6, 2.5, {"vmax_abs": 3.0}, "", 10)
        cs_calls = []

        def fake_eval_cs(g_in, a_in, sim_in, label="", cfg=None):
            cs_calls.append(label)
            if label == "rebar-cs-orig":
                return cs_fail
            if label.endswith("-post"):
                return cs_fail  # triggers 0.95*C fallback
            return cs_ok

        def fake_size(g_in, a_in, sim_in, budget, seed, label, **kw):
            calls.append((budget, kw))
            return g_in, ev_sz, budget

        with tempfile.TemporaryDirectory() as tmp:
            sim = Simulator(fake_backend(lowv), Path(tmp), workers=1)
            try:
                with mock.patch("piezo_synth.evo_eval.evaluate_coldstart", side_effect=fake_eval_cs), \
                        mock.patch("piezo_synth.evo_eval.evaluate_genome", return_value=ev_raw), \
                        mock.patch("piezo_synth.evo_sizing.size_genome", side_effect=fake_size), \
                        mock.patch("piezo_synth.evo_specialists.attach_coldstart_candidates",
                                   return_value=[("cs_cw2_30n", g_repaired)]):
                    evo_rebar._rebar_coldstart(hb, lowv, sim, budget=200, seed=0, auto_repair=True)
            finally:
                sim.close()

        self.assertEqual(len(calls), 2)
        b_main, kw_main = calls[0]
        self.assertGreater(b_main, 200)  # adaptive_sizing_budget (> 80 old cap, <= 240 cap)
        self.assertLessEqual(b_main, 240)
        self.assertAlmostEqual(kw_main["min_param_bounds"][("comp", cs_c.id, "value")], 0.60 * cs_c.value, places=15)
        self.assertGreater(kw_main["fast_warmstart_evals"], 0)
        self.assertGreater(kw_main["v_margin"], 0.0)
        b_fb, kw_fb = calls[1]
        self.assertEqual(b_fb, 40)
        self.assertAlmostEqual(kw_fb["min_param_bounds"][("comp", cs_c.id, "value")], 0.95 * cs_c.value, places=15)
        self.assertIn("orig+cs_cw2_30n", hb["coldstart_circuits"])

    def test_human_bar_uses_adaptive_sizing_budget_when_budget_ge_100(self):
        lowv = LOWV_CS
        # Complex circuit (d_eff > 6) to trigger adaptive scaling above base budget
        base_d = to_dict(evo_humans._series_sshi())
        g_complex = parse_genome(dict(
            base_d,
            name="complex-8cap-like",
            components=base_d["components"] + [
                {"id": "C1", "type": "C", "nodes": ["pzp", "n1"], "value": 47e-9},
                {"id": "C2", "type": "C", "nodes": ["n1", "n2"], "value": 47e-9},
                {"id": "C3", "type": "C", "nodes": ["n2", "pzn"], "value": 47e-9},
                {"id": "C4", "type": "C", "nodes": ["n1", "out"], "value": 47e-9},
            ],
        ))
        recorded = []
        ev_stub = evo_eval.ArenaEval(True, 5.0, 1e-4, 1e-6, 2.5, {"vmax_abs": 3.5}, "", 1)

        def fake_size(g_in, a_in, sim_in, budget, seed, label, **kw):
            recorded.append((budget, kw))
            return g_in, ev_stub, int(budget)

        with tempfile.TemporaryDirectory() as tmp:
            sim = Simulator(fake_backend(lowv), Path(tmp), workers=1)
            try:
                with mock.patch.object(evo_humans, "evaluate_genome", return_value=ev_stub), \
                        mock.patch.object(evo_humans, "size_genome", side_effect=fake_size):
                    evo_humans.human_bar(lowv, sim, budget=200, seed=0, circuits={"cx": g_complex})
                    evo_humans.human_bar(lowv, sim, budget=20, seed=0, circuits={"cx": g_complex})
            finally:
                sim.close()

        self.assertGreater(recorded[0][0], 200)
        self.assertGreater(recorded[0][1]["fast_warmstart_evals"], 0)
        self.assertGreater(recorded[0][1]["popsize"], 8)
        self.assertGreater(recorded[0][1]["v_margin"], 0.0)
        self.assertEqual(recorded[1][0], 20)
        self.assertEqual(recorded[1][1]["fast_warmstart_evals"], 0)
        self.assertEqual(recorded[1][1]["popsize"], 8)
        self.assertEqual(recorded[1][1]["v_margin"], 0.0)


if __name__ == "__main__":
    unittest.main()
