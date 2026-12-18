"""Comprehensive unit tests for Paper-2 Slice 1:
- ColdStartConfig and 5 Paper-2 cold-start arenas in evo_arena.py
- Phase-1 build_coldstart_netlist and evaluate_coldstart in evo_netlist.py / evo_eval.py
- fast_default_cycles, midpoint cliff bisection, fast_coldstart_check in fast_solver.py
- fast_warmstart_evals in evo_sizing.py
- Pareto-A/B, uniform V_rect grid, off-resonance sweep, HV, and 25-circuit validator in evo_pareto.py
"""
import copy
import math
import re
import tempfile
import time
import unittest
from pathlib import Path

from piezo_synth import core_library, evo_arena, evo_eval, evo_humans, evo_netlist, evo_pareto
from piezo_synth.evo_arena import ColdStartConfig, arena, with_tech
from piezo_synth.evo_genome import hardware, parse_genome, to_dict, validate_genome
from piezo_synth.evo_sizing import fast_micro_size, size_genome
from piezo_synth.fast_solver import (
    fast_coldstart_check,
    fast_default_cycles,
    fast_evaluate_genome,
    fast_point,
)
from piezo_synth.sim import Simulator
from tests.fakes import FakeBackend
from tests.test_evo_eval import meas, vrect_of

A_SSHI = arena("yue2024_sshi")
A_WIDE = arena("yue2024_wide")
A_CAPS = arena("yue2024_caps")
A_SSHI_CS = arena("yue2024_sshi_cs")
A_WIDE_CS = arena("yue2024_wide_cs")
A_CAPS_CS = arena("yue2024_caps_cs")
A_LOWV_CS = arena("yue2024_lowv_cs")
A_STRONG_CS = arena("yue2024_strong_k2_cs")


def _fbr_dsch():
    d = to_dict(evo_humans.fbr(A_SSHI))
    d["name"] = "fbr-dsch"
    for c in d["components"]:
        if c["type"] == "D":
            c["model"] = "DSCH"
    return parse_genome(d)


def _greinacher_dsch():
    d = to_dict(core_library.all_published_circuits()["lit-greinacher-doubler"])
    d["name"] = "greinacher-dsch"
    for c in d["components"]:
        if c["type"] == "D":
            c["model"] = "DSCH"
    return parse_genome(d)


def _sshi_with_dsch_bypass():
    d = to_dict(evo_humans.sshi(A_SSHI, 120e-6))
    d["name"] = "sshi-2dsch-bypass"
    d["components"] += [
        {"id": "Ds1", "type": "D", "nodes": ["pzp", "out"], "model": "DSCH"},
        {"id": "Ds2", "type": "D", "nodes": ["pzn", "out"], "model": "DSCH"},
    ]
    return parse_genome(d)


class Paper2ArenasTest(unittest.TestCase):
    def test_legacy_arenas_unchanged_and_have_no_coldstart(self):
        for name in ("yue2024_sshi", "yue2024_wide", "yue2024_caps"):
            self.assertIsNone(arena(name).coldstart, name)
        self.assertEqual(A_SSHI.limits.n_cap, 0)
        self.assertEqual(A_WIDE.limits.n_cap, 1)
        self.assertEqual(A_WIDE.limits.n_pass_diode, 4)
        self.assertEqual(A_CAPS.limits.n_cap, 8)

    def test_coldstart_config_defaults_and_five_p2_arenas(self):
        cfg = ColdStartConfig()
        self.assertEqual((cfg.c_stor_f, cfg.v_uvlo_on, cfg.v_uvlo_off, cfg.v_target, cfg.v_clamp),
                         (1.0e-6, 1.2, 1.0, 1.5, 3.3))
        self.assertEqual((cfg.r_leak_ohm, cfg.i_sleep_a, cfg.tstop_s, cfg.t_uvlo_max_s),
                         (10.0e6, 20.0e-9, 0.5, 0.4))

        self.assertEqual((A_SSHI_CS.limits.n_switch, A_SSHI_CS.limits.n_ind, A_SSHI_CS.limits.l_total_h,
                          A_SSHI_CS.limits.n_phase, A_SSHI_CS.limits.n_act, A_SSHI_CS.limits.n_pass_diode,
                          A_SSHI_CS.limits.n_cap, A_SSHI_CS.limits.c_flying_f),
                         (2, 1, 120e-6, 2, 4, 4, 1, 50e-9))
        self.assertEqual((A_WIDE_CS.limits.n_switch, A_WIDE_CS.limits.n_ind, A_WIDE_CS.limits.l_total_h,
                          A_WIDE_CS.limits.n_phase, A_WIDE_CS.limits.n_act, A_WIDE_CS.limits.n_pass_diode,
                          A_WIDE_CS.limits.n_cap, A_WIDE_CS.limits.c_flying_f),
                         (4, 1, 2e-3, 6, 4, 6, 4, 400e-9))
        self.assertEqual((A_CAPS_CS.limits.n_switch, A_CAPS_CS.limits.n_ind, A_CAPS_CS.limits.l_total_h,
                          A_CAPS_CS.limits.n_phase, A_CAPS_CS.limits.n_act, A_CAPS_CS.limits.n_pass_diode,
                          A_CAPS_CS.limits.n_cap, A_CAPS_CS.limits.c_flying_f),
                         (66, 0, 0.0, 34, 4, 4, 11, 800e-9))
        self.assertEqual(A_CAPS_CS.cshunt_f, 1e-15)

        self.assertEqual(A_LOWV_CS.limits, A_WIDE_CS.limits)
        self.assertEqual(A_LOWV_CS.voc_v, 1.0)
        self.assertEqual((A_LOWV_CS.coldstart.v_uvlo_on, A_LOWV_CS.coldstart.v_uvlo_off, A_LOWV_CS.coldstart.v_target),
                         (1.2, 1.0, 1.4))

        self.assertEqual(A_STRONG_CS.limits, A_WIDE_CS.limits)
        self.assertEqual((A_STRONG_CS.k2, A_STRONG_CS.qm), (0.05, 30.0))
        self.assertIsNotNone(A_STRONG_CS.coldstart)

    def test_cs_limits_admit_valid_self_starters_without_sshi_to_sshc_loophole(self):
        pub = core_library.all_published_circuits()
        # lit-p-sshi-blocked (2 DSCH) + 4x DSCH FBR = 6 DSCH fits yue2024_wide_cs (failed yue2024_wide)
        d_blk = to_dict(pub["lit-p-sshi-blocked"])
        d_blk["components"] += [
            {"id": "Ds1", "type": "D", "nodes": ["pzp", "out"], "model": "DSCH"},
            {"id": "Ds2", "type": "D", "nodes": ["pzn", "out"], "model": "DSCH"},
            {"id": "Ds3", "type": "D", "nodes": ["0", "pzp"], "model": "DSCH"},
            {"id": "Ds4", "type": "D", "nodes": ["0", "pzn"], "model": "DSCH"},
        ]
        g_blk = parse_genome(d_blk)
        self.assertEqual(validate_genome(g_blk, A_WIDE_CS.limits), [])
        self.assertTrue(validate_genome(g_blk, A_WIDE.limits))
        # 1-cap SSHC (10 switches) is still strictly rejected by wide_cs (n_switch=4)
        self.assertTrue(validate_genome(pub["lit-sshc-1cap"], A_WIDE_CS.limits))

    def test_future_open_ic_arenas_parser_caps_and_human_champion_admission(self):
        from piezo_synth import evo_genome, evo_rebar, evo_specialists
        self.assertEqual((evo_genome.MAX_COMPONENTS, evo_genome.MAX_PHASES, evo_genome.MAX_DETECTORS), (200, 128, 16))
        a_open = arena("yue2024_open_ic_cs")
        a_copen = arena("yue2024_caps_open_cs")
        self.assertEqual(
            (a_open.limits.n_switch, a_open.limits.n_cap, a_open.limits.c_flying_f,
             a_open.limits.l_total_h, a_open.limits.n_ind, a_open.limits.n_phase,
             a_open.limits.n_act, a_open.limits.n_pass_diode, a_open.v_rating),
            (64, 8, 400e-9, 2e-3, 1, 96, 16, 12, 5.0),
        )
        self.assertIsNotNone(a_open.coldstart)
        self.assertEqual(
            (a_copen.limits.n_switch, a_copen.limits.n_cap, a_copen.limits.c_flying_f,
             a_copen.limits.l_total_h, a_copen.limits.n_ind, a_copen.limits.n_phase,
             a_copen.limits.n_act, a_copen.limits.n_pass_diode, a_copen.cshunt_f),
            (160, 16, 800e-9, 0.0, 0, 128, 16, 12, 1e-15),
        )
        self.assertIsNotNone(a_copen.coldstart)
        humans_open = evo_rebar.class_humans(a_open)
        self.assertGreaterEqual(len(humans_open), 35)
        for champ in ("lit-bmrr-single-stage", "lit-sshci-cap-ind", "lit-s3bi-3step",
                      "lit-iece-indirect", "lit-saece", "ext-multistep-bf-5step",
                      "ext-nstep-sshi-5step", "ext-sense-and-set", "lit-msce-2shot"):
            self.assertIn(champ, humans_open, champ)
        msgs = evo_specialists.specialist_messages(
            "power_stage", "invent", a_open, [], "", 2, [], {"bar": 7.5}, require_coldstart=True
        )
        self.assertIn("PHYSICS-BOUNDED ON-CHIP SILICON REGIME", msgs[0]["content"])
        # Narrow arena omits open-IC regime prompt
        msgs_wide = evo_specialists.specialist_messages(
            "power_stage", "invent", A_WIDE_CS, [], "", 2, [], {"bar": 7.5}, require_coldstart=True
        )
        self.assertNotIn("PHYSICS-BOUNDED ON-CHIP SILICON REGIME", msgs_wide[0]["content"])


class ColdStartNetlistAndEvalTest(unittest.TestCase):
    def test_coldstart_netlist_structure_uvlo_dact_and_cache_isolation(self):
        g = evo_humans.sshi(A_WIDE_CS, 120e-6)
        p2_net = evo_netlist.build_arena_netlist(g, A_WIDE_CS, vrect=2.0, title="same")
        cs_net = evo_netlist.build_coldstart_netlist(g, A_WIDE_CS, title="same")

        # Distinct SHA-256 keys (zero sim_cache.jsonl collision with Phase-2)
        self.assertNotEqual(Simulator.key(p2_net), Simulator.key(cs_net))
        self.assertTrue(cs_net.startswith("* evo coldstart arena yue2024_wide_cs | same |"))

        # Zero electrical pre-charge & harness Cstor / leakage / upper clamp / quiescent load
        self.assertIn("Cp pzp pzn 4e-08 ic=0", cs_net)
        self.assertIn("Cstor out 0 1e-06 ic=0", cs_net)
        self.assertIn("Rleak_out out 0 1e+07", cs_net)
        self.assertIn("Dreg_cs out evo_vclmp DIDEAL", cs_net)
        self.assertIn("Vreg_cs evo_vref 0 3.3", cs_net)
        self.assertIn("Bctrl_q out 0 I=if(V(evo_uvlo)>0.5,", cs_net)
        self.assertNotIn("Vrect ", cs_net)

        # UVLO hysteresis latch + 3*det_delay POR release
        self.assertIn("Buvlo 0 evo_uvlo I=if(V(out)>1.2,", cs_net)
        self.assertIn("V(out)<1,", cs_net)
        self.assertIn("Bporf 0 evo_porf ", cs_net)
        self.assertIn("Bpor 0 evo_por ", cs_net)

        # DACT split into DBODY || (Sact(evo_uvlo) + DACT)
        self.assertIn(".model SWUV SW(Ron=1m ", cs_net)
        for did in ("D1", "D2", "D3", "D4"):
            self.assertIn(f"Dbody_{did} ", cs_net)
            self.assertIn(f"Sact_{did} ", cs_net)
            self.assertIn(f"evo_da_{did}", cs_net)
        # Internal DACT helper nodes and clamp/latch nodes must NOT pollute Brt rating filters
        brt_lines = [ln for ln in cs_net.splitlines() if ln.startswith("Brt")]
        self.assertFalse(any("evo_da_" in ln or "evo_vclmp" in ln or "evo_vref" in ln
                             or "evo_uvev" in ln or "evo_tuv" in ln for ln in brt_lines))
        self.assertTrue(any("abs(V(pzp,out))" in ln for ln in brt_lines))

        # Detectors gated by evo_uvlo, phases & switch gates gated by evo_por
        self.assertIn("Bdf_Z1 0 evo_f_Z1 I=if(V(evo_uvlo)<0.5,", cs_net)
        self.assertIn("Ba_F1 0 evo_a_F1 I=if((V(evo_por)<0.5)|", cs_net)
        self.assertIn("Bs_F1 0 evo_g_F1 I=if((V(evo_por)<0.5)|", cs_net)
        self.assertIn("Bgs_S1 evo_gs_S1 0 V=if((V(evo_por)>0.5)&", cs_net)

        # All Phase-1 measurements and .save trace filter present
        self.assertIn("\n.save V(out) V(evo_uvlo) V(evo_uvev) V(evo_tuv) V(evo_tgev) V(evo_ttg) V(pzp) V(pzn) ", cs_net)
        self.assertNotIn("plotwinsize=0", cs_net)
        for mname in ("uv_ever", "t_uvlo", "tg_ever", "t_target", "vout_max", "vout_end", "uvlo_end", "vmax_cs", "vpeak_cs"):
            self.assertIn(f".meas TRAN {mname} ", cs_net)

    def test_purely_passive_circuit_omits_bctrl_q_and_keeps_direct_dsch(self):
        g = _fbr_dsch()
        cs_net = evo_netlist.build_coldstart_netlist(g, A_WIDE_CS)
        self.assertNotIn("Bctrl_q", cs_net)
        self.assertNotIn("Sact_", cs_net)
        self.assertIn("D_D1 pzp out DSCH", cs_net)
        self.assertIn("Buvlo 0 evo_uvlo ", cs_net)

    def test_evaluate_coldstart_pass_stall_cache_brownout_and_overvoltage(self):
        g = _fbr_dsch()
        # 1. Clean self-start
        be_ok = FakeBackend(lambda t: {
            "t_uvlo": 0.035, "t_target": 0.06, "vout_max": 2.4, "vout_end": 2.35, "uvlo_end": 1.0, "vmax_cs": 4.2,
        })
        sim_ok = Simulator(be_ok, Path(tempfile.mkdtemp()), workers=2)
        ev = evo_eval.evaluate_coldstart(g, A_WIDE_CS, sim_ok, label="ok")
        self.assertTrue((ev.ok, ev.started, ev.feasible) == (True, True, True), ev)
        self.assertAlmostEqual(ev.t_uvlo_s, 0.035)
        self.assertAlmostEqual(ev.t_target_s, 0.06)

        # 2. Stalled non-starter (LTspice .meas t_uvlo FAIL'ed -> omitted/None): ok=True, started=False AND cached!
        be_stall = FakeBackend(lambda t: {
            "t_uvlo": None, "vout_max": 1.04, "vout_end": 1.01, "uvlo_end": 0.0, "vmax_cs": 2.1,
        })
        sim_stall = Simulator(be_stall, Path(tempfile.mkdtemp()), workers=2)
        ev1 = evo_eval.evaluate_coldstart(g, A_WIDE_CS, sim_stall, label="stall")
        ev2 = evo_eval.evaluate_coldstart(g, A_WIDE_CS, sim_stall, label="stall")
        # 2b. LTspice 24 failure-free FIND latch mode (uv_ever=0.0, t_uvlo=0.5): ok=True, started=False, t_uvlo_s=None
        be_lt24 = FakeBackend(lambda t: {
            "uv_ever": 0.0, "t_uvlo": 0.5, "tg_ever": 0.0, "t_target": 0.5,
            "vout_max": 0.99, "vout_end": 0.99, "uvlo_end": 0.0, "vmax_cs": 1.65,
        })
        ev_lt24 = evo_eval.evaluate_coldstart(g, A_WIDE_CS, Simulator(be_lt24, Path(tempfile.mkdtemp()), workers=2))
        self.assertEqual((ev_lt24.ok, ev_lt24.started, ev_lt24.t_uvlo_s, ev_lt24.t_target_s),
                         (True, False, None, None))
        self.assertAlmostEqual(ev_lt24.vout_max, 0.99)
        self.assertTrue(ev1.feasible)
        self.assertIsNone(ev1.t_uvlo_s)
        self.assertEqual(len(be_stall.calls), 1)  # cached cleanly!
        self.assertEqual(ev2.started, False)

        # 3. Brown-out after crossing UVLO (uvlo_end drops back to 0) -> started=False
        sim_bo = Simulator(FakeBackend(lambda t: {
            "t_uvlo": 0.04, "vout_max": 1.25, "vout_end": 0.95, "uvlo_end": 0.0, "vmax_cs": 2.5,
        }), Path(tempfile.mkdtemp()), workers=2)
        self.assertFalse(evo_eval.evaluate_coldstart(g, A_WIDE_CS, sim_bo).started)

        # 4. Over-voltage during startup -> feasible=False
        sim_ov = Simulator(FakeBackend(lambda t: {
            "t_uvlo": 0.04, "vout_max": 3.0, "vout_end": 2.9, "uvlo_end": 1.0, "vmax_cs": 5.7,
        }), Path(tempfile.mkdtemp()), workers=2)
        ev_ov = evo_eval.evaluate_coldstart(g, A_WIDE_CS, sim_ov)
        self.assertTrue(ev_ov.ok and ev_ov.started)
        self.assertFalse(ev_ov.feasible)

    def test_port_vs_fbr_respects_f_scale_and_avg_cycles(self):
        tw = evo_eval.AVG_CYCLES / (A_SSHI.freq_hz * 1.05)
        led = {"e_port": 2.0 * evo_arena.p_fbr_star(A_SSHI) * tw}
        self.assertAlmostEqual(evo_eval.port_vs_fbr(led, A_SSHI, f_scale=1.05), 2.0, places=9)
        self.assertAlmostEqual(evo_eval.port_vs_fbr(led, A_SSHI), 2.0 / 1.05, places=9)


class FastSolverAndWarmstartTest(unittest.TestCase):
    def test_fast_default_cycles_scales_with_qm_and_k2(self):
        c_cal = fast_default_cycles(with_tech(A_SSHI, k2=0.001, qm=15.0))
        c_def = fast_default_cycles(A_SSHI)  # k2=0.002, qm=30
        c_str = fast_default_cycles(A_STRONG_CS)  # k2=0.05, qm=30
        c_hiq = fast_default_cycles(with_tech(A_STRONG_CS, qm=50.0))
        c_max = fast_default_cycles(with_tech(A_STRONG_CS, qm=100.0))
        self.assertLess(c_cal, c_def)
        self.assertLess(c_def, c_str)
        self.assertLess(c_str, c_hiq)
        self.assertLess(c_hiq, c_max)
        self.assertLessEqual(c_max, 154)

    def test_cliff_bisection_rescues_sshi_1000u_at_long_settling_cycles(self):
        a_wide_cal = with_tech(A_WIDE, k2=0.001, qm=15.0, ron_ohm=1.5, det_delay_s=64.6e-9)
        g1000 = evo_humans.sshi(a_wide_cal, 1000e-6)
        ev = fast_evaluate_genome(g1000, a_wide_cal, n_cycles=34, avg_cycles=4)
        self.assertTrue(ev.ok and ev.feasible, ev.diagnosis)
        self.assertGreaterEqual(ev.g_net, 7.40)
        self.assertLessEqual(ev.vrect, 4.75)

    def test_fast_coldstart_check_classifies_all_five_modes(self):
        pub = core_library.all_published_circuits()
        # 1. DACT-only bridge stalls below 1.2 V on Voc=2.0 V
        r_dact = fast_coldstart_check(evo_humans.sshi(A_WIDE_CS, 120e-6), A_WIDE_CS)
        self.assertFalse(r_dact["plausible"])
        self.assertEqual(r_dact["mode"], "dact_only_body_stall")
        self.assertLess(r_dact["est_vout_passive_v"], 1.2)
        self.assertFalse(r_dact["has_passive_rectifier"])

        # 2. Rectifier-less back-to-back switches block both polarities (0 V)
        r_recless = fast_coldstart_check(pub["lit-hybrid-sshi-heavy"], A_WIDE_CS)
        self.assertFalse(r_recless["plausible"])
        self.assertEqual(r_recless["mode"], "rectifierless_open_switches")
        self.assertEqual(r_recless["est_vout_passive_v"], 0.0)

        # 3. 4x DSCH FBR passes on Voc=2.0 V
        r_fbr = fast_coldstart_check(_fbr_dsch(), A_WIDE_CS)
        self.assertTrue(r_fbr["plausible"])
        self.assertEqual(r_fbr["mode"], "passive_fbr_ok")
        self.assertTrue(r_fbr["has_passive_rectifier"])
        self.assertGreater(r_fbr["est_vout_passive_v"], 1.6)

        # 4. 2x DSCH bypass across top DACTs passes on Voc=2.0 V (~1.32 V >= 1.2 V)
        r_byp = fast_coldstart_check(_sshi_with_dsch_bypass(), A_WIDE_CS)
        self.assertTrue(r_byp["plausible"])
        self.assertEqual(r_byp["mode"], "passive_fbr_ok")

        # 5. 4x DSCH FBR stalls below 1.2 V on Voc=1.0 V (yue2024_lowv_cs)
        r_lowv = fast_coldstart_check(_fbr_dsch(), A_LOWV_CS)
        self.assertFalse(r_lowv["plausible"])
        self.assertEqual(r_lowv["mode"], "fbr_sub_uvlo_low_voc")
        self.assertTrue(r_lowv["has_passive_rectifier"])
        self.assertLess(r_lowv["est_vout_passive_v"], 0.8)

        # 6. Passive multipliers (DSCH Greinacher & CW2) pass on Voc=1.0 V
        for g_mult in (_greinacher_dsch(), pub["lit-cockcroft-cw2"]):
            r_m = fast_coldstart_check(g_mult, A_LOWV_CS)
            self.assertTrue(r_m["plausible"], (g_mult.name, r_m))
            self.assertEqual(r_m["mode"], "passive_multiplier_ok", (g_mult.name, r_m))
            self.assertTrue(r_m["has_voltage_multiplier"])
            self.assertGreater(r_m["est_vout_passive_v"], 1.4)

    def test_size_genome_fast_warmstart_is_elitist_and_improves_mistimed_start(self):
        # Start from a mistimed SSHI (dur=0.72, L=60u); fast_warmstart optimizes L & dur in Python before LTspice
        g_bad = copy.deepcopy(evo_humans.sshi(A_SSHI, 60e-6))
        for ph in g_bad.phases:
            ph.dur = 0.72

        # Fake LTspice backend that agrees with physics: peaks at L=120u, dur=1.0, V_rect=4.2
        def lt_agree(text):
            lv = float(re.search(r"^L_L1 \S+ \S+ (\S+)", text, re.M).group(1))
            d1 = float(re.search(r"^Bs_F1 .*V\(evo_tm_F1\)>=([^,)]+)", text, re.M).group(1))
            dur = d1 / (math.pi * math.sqrt(lv * A_SSHI.cp_f))
            v = vrect_of(text)
            loss = math.log(lv / 120e-6) ** 2 + 8.0 * math.log(dur / 1.0) ** 2 + 0.05 * (v - 4.2) ** 2
            return meas(evo_arena.p_fbr_star(A_SSHI) * max(0.1, 6.5 - 3.0 * loss), vmax=min(4.8, v + 0.3))

        sim = Simulator(FakeBackend(lt_agree), Path(tempfile.mkdtemp()), workers=4)
        g_ws, ev_ws, used = size_genome(
            g_bad, A_SSHI, sim, budget=12, seed=0, label="ws", limits=A_SSHI.limits, fast_warmstart_evals=20,
        )
        self.assertTrue(ev_ws.ok, ev_ws.error)
        self.assertLessEqual(used, 12)
        self.assertGreater(ev_ws.g_net, 4.0)

        # Elitism: even when LTspice favors original x0 (disagreeing with fast_solver), warmstart never hurts x0
        def lt_prefer_x0(text):
            lv = float(re.search(r"^L_L1 \S+ \S+ (\S+)", text, re.M).group(1))
            v = vrect_of(text)
            g_val = 5.0 - 4.0 * math.log(lv / 60e-6) ** 2 - 0.1 * (v - 2.65) ** 2
            return meas(evo_arena.p_fbr_star(A_SSHI) * max(0.2, g_val), vmax=3.0)

        sim2 = Simulator(FakeBackend(lt_prefer_x0), Path(tempfile.mkdtemp()), workers=4)
        _g2, ev2, used2 = size_genome(
            g_bad, A_SSHI, sim2, budget=4, seed=0, label="el", limits=A_SSHI.limits, fast_warmstart_evals=16,
        )
        self.assertTrue(ev2.ok)
        self.assertGreater(ev2.g_net, 4.8)  # x0 preserved in LTspice Gen 0!
        self.assertLessEqual(used2, 4)

    def test_fast_micro_size_rescues_off_resonance_dur_under_1p5s(self):
        g_bad = copy.deepcopy(evo_humans.sshi(A_SSHI, 120e-6))
        for ph in g_bad.phases:
            if ph.dur_kind == "lc":
                ph.dur = 0.72
        fev0 = fast_evaluate_genome(g_bad, A_SSHI, n_cycles=12, avg_cycles=4)
        self.assertLessEqual(fev0.g_net, 0.0)

        t0 = time.perf_counter()
        g2, fev2 = fast_micro_size(g_bad, A_SSHI, evals=24, seed=0, limits=A_SSHI.limits, n_cycles=12, avg_cycles=4)
        dt = time.perf_counter() - t0

        self.assertLess(dt, 1.5, f"fast_micro_size took {dt:.3f}s (>= 1.5s)")
        self.assertTrue(fev2.ok and fev2.feasible, fev2.diagnosis)
        self.assertGreater(fev2.g_net, 4.5)
        self.assertGreater(fev2.p_out, 0.0)
        self.assertGreater(fev2.vrect, 0.0)
        self.assertGreater(fev2.port_vs_fbr, 0.0)
        self.assertEqual(validate_genome(g2, A_SSHI.limits), [])

    def test_fast_micro_size_is_strictly_elitist_and_handles_zero_params(self):
        # Already-tuned SSHI: never returns worse than initial fast_evaluate_genome
        g_ok = copy.deepcopy(evo_humans.sshi(A_SSHI, 120e-6))
        fev0 = fast_evaluate_genome(g_ok, A_SSHI, n_cycles=12, avg_cycles=4)
        t0 = time.perf_counter()
        g2, fev2 = fast_micro_size(g_ok, A_SSHI, evals=24, seed=0, limits=A_SSHI.limits, n_cycles=12, avg_cycles=4)
        dt = time.perf_counter() - t0
        self.assertLess(dt, 1.5, f"fast_micro_size on tuned SSHI took {dt:.3f}s")
        self.assertTrue(fev2.ok and fev2.feasible)
        self.assertGreaterEqual(fev2.g_net, fev0.g_net)
        self.assertEqual(validate_genome(g2, A_SSHI.limits), [])

        # Zero-parameter FBR returns populated fast_evaluate_genome immediately
        g_fbr = evo_humans.fbr(A_SSHI)
        fev_f0 = fast_evaluate_genome(g_fbr, A_SSHI, n_cycles=12, avg_cycles=4)
        g_f2, fev_f2 = fast_micro_size(g_fbr, A_SSHI, evals=24, seed=0, limits=A_SSHI.limits, n_cycles=12, avg_cycles=4)
        self.assertTrue(fev_f2.ok and fev_f2.feasible)
        self.assertAlmostEqual(fev_f2.g_net, fev_f0.g_net, places=6)
        self.assertGreater(fev_f2.p_out, 0.0)
        self.assertGreater(fev_f2.vrect, 0.0)
        self.assertEqual(validate_genome(g_f2, A_SSHI.limits), [])

    def test_fast_micro_size_respects_class_limits(self):
        # Start near the 120 uH class ceiling with mistimed dur so CMA-ES pushes both L and dur
        g_edge = copy.deepcopy(evo_humans.sshi(A_SSHI, 119e-6))
        for ph in g_edge.phases:
            if ph.dur_kind == "lc":
                ph.dur = 1.45
        t0 = time.perf_counter()
        g2, fev2 = fast_micro_size(g_edge, A_SSHI, evals=24, seed=0, limits=A_SSHI.limits, n_cycles=12, avg_cycles=4)
        dt = time.perf_counter() - t0
        self.assertLess(dt, 1.5, f"fast_micro_size took {dt:.3f}s")
        self.assertTrue(fev2.ok and fev2.feasible, fev2.diagnosis)
        self.assertGreater(fev2.g_net, 4.5)
        self.assertLessEqual(hardware(g2)["l_total_h"], A_SSHI.limits.l_total_h + 1e-12)
        self.assertEqual(validate_genome(g2, A_SSHI.limits), [])


class ParetoAndValidationTest(unittest.TestCase):
    def test_pareto_a_cost_prices_passive_diodes(self):
        hw0 = hardware(evo_humans.sshi(A_SSHI, 120e-6))
        hw2 = hardware(_sshi_with_dsch_bypass())
        self.assertAlmostEqual(evo_pareto.pareto_a_cost(hw2) - evo_pareto.pareto_a_cost(hw0), 1.0, places=9)
        self.assertGreater(evo_pareto.pareto_a_cost(hw0), 0.0)

    def test_evaluate_vrect_grid_handles_infeasible_failures_and_cache_reuse(self):
        g = evo_humans.sshi(A_WIDE_CS, 120e-6)

        def fn(text):
            v = vrect_of(text)
            if v < 0.5:
                return None  # simulator failure at 0.45 V -> must score 0.0 without aborting!
            if v > 4.0:
                return meas(evo_arena.p_fbr_star(A_WIDE_CS) * 8.0, vmax=5.4)  # >5 V rating -> 0.0!
            return meas(evo_arena.p_fbr_star(A_WIDE_CS) * (1.5 * v), vmax=v + 0.3)

        be = FakeBackend(fn)
        sim = Simulator(be, Path(tempfile.mkdtemp()), workers=6)
        r1 = evo_pareto.evaluate_vrect_grid(g, A_WIDE_CS, sim)
        self.assertEqual(r1["grid"], list(evo_pareto.VRECT_UNIFORM_GRID))
        self.assertEqual(len(be.calls), 6)
        self.assertEqual(r1["gains"][0], 0.0)   # 0.45 V failed
        self.assertEqual(r1["gains"][1], 0.0)   # 0.90 V < V_uvlo_off (1.0 V) for active circuit
        self.assertEqual(r1["gains"][-1], 0.0)  # 4.50 V over-voltage
        self.assertEqual(r1["n_feasible"], 3)   # 1.80, 2.80, 3.80 V
        self.assertGreater(r1["g_peak"], 5.0)
        self.assertGreater(r1["g_wide_v"], 2.0)

        # Second call with canonical title="" hits sim_cache.jsonl 100% (0 new calls!)
        r2 = evo_pareto.evaluate_vrect_grid(g, A_WIDE_CS, sim)
        self.assertEqual(len(be.calls), 6)
        self.assertEqual(r2["gains"], r1["gains"])

    def test_evaluate_freq_sweep_scales_vf_and_computes_bw(self):
        g = evo_humans.sshi(A_WIDE_CS, 120e-6)
        seen_freqs = []

        def fn(text):
            m = re.search(r"^Vf pzm1 0 SINE\(0 \S+ ([^)]+)\)", text, re.M)
            f = float(m.group(1))
            seen_freqs.append(f)
            detune = abs(f / A_WIDE_CS.freq_hz - 1.0)
            g_val = 6.0 / (1.0 + (detune / 0.06) ** 2)
            return meas(evo_arena.p_fbr_star(A_WIDE_CS) * g_val, vmax=3.0)

        sim = Simulator(FakeBackend(fn), Path(tempfile.mkdtemp()), workers=6)
        sw = evo_pareto.evaluate_freq_sweep(g, A_WIDE_CS, sim, vrect=2.5)
        self.assertEqual(len(seen_freqs), 5)
        self.assertAlmostEqual(min(seen_freqs), A_WIDE_CS.freq_hz * 0.90, places=2)
        self.assertAlmostEqual(max(seen_freqs), A_WIDE_CS.freq_hz * 1.10, places=2)
        self.assertGreater(sw["g_nom"], 5.5)
        self.assertAlmostEqual(sw["bw_3db_frac"], 3.0 / 5.0, places=6)  # 0.95, 1.00, 1.05 >= 0.5*g_nom

    def test_pareto_front_2d_hypervolume_2d_and_envelope_auc(self):
        # Maximize both: (2, 5) and (6, 3) dominate (1, 2) and (3, 3)
        pts = [(2.0, 5.0), (6.0, 3.0), (1.0, 2.0), (3.0, 3.0), (2.0, 5.0)]
        self.assertEqual(evo_pareto.pareto_front_2d(pts, maximize=(True, True)), [(2.0, 5.0), (6.0, 3.0)])
        self.assertAlmostEqual(evo_pareto.hypervolume_2d(pts, ref=(0.0, 0.0), maximize=(True, True)), 22.0, places=9)

        # Pareto-A: minimize cost, maximize gain: (10, 6) and (20, 8) dominate (15, 5) and (25, 7)
        pa = [(10.0, 6.0), (20.0, 8.0), (15.0, 5.0), (25.0, 7.0)]
        self.assertEqual(evo_pareto.pareto_front_2d(pa, maximize=(False, True)), [(10.0, 6.0), (20.0, 8.0)])
        self.assertAlmostEqual(evo_pareto.hypervolume_2d(pa, ref=(50.0, 0.0), maximize=(False, True)), 300.0, places=9)

        # Shifted ref (-0.1, -0.1) preserves positive HV for partial-range specialists like FBR
        hv_shift = evo_pareto.hypervolume_2d([(1.0, 0.0)], ref=(-0.1, -0.1), maximize=(True, True))
        self.assertAlmostEqual(hv_shift, 1.1 * 0.1, places=9)
        self.assertEqual(evo_pareto.hypervolume_2d([], ref=(0.0, 0.0)), 0.0)

        # Envelope AUC rewards combining low-V and high-V specialists
        low_spec = [2.0, 3.0, 4.0, 0.0, 0.0, 0.0]
        high_spec = [0.0, 0.0, 0.0, 6.0, 7.5, 8.5]
        auc_low = evo_pareto.envelope_auc([low_spec])
        auc_high = evo_pareto.envelope_auc([high_spec])
        auc_both = evo_pareto.envelope_auc([low_spec, high_spec])
        self.assertGreater(auc_both, max(auc_low, auc_high))

    def test_default_validation_circuits_and_validate_fast_vs_ltspice(self):
        suite = evo_pareto.default_validation_circuits(A_WIDE)
        self.assertEqual(len(suite), 25)
        for name, (g, _ar) in suite.items():
            self.assertEqual(validate_genome(g, None), [], name)

        # Run validate_fast_vs_ltspice on a fast 3-circuit subset with a fake backend matching fast_point
        subset = {
            "fbr": evo_humans.fbr(A_SSHI),
            "sshi-120u": evo_humans.sshi(A_SSHI, 120e-6),
            "sshi-mistimed": suite["ctrl-mistimed-dur0.5"][0],
        }
        cache_g = {k: g for k, g in subset.items()}

        def fake_lt(text):
            v = vrect_of(text)
            m = re.search(r"fastval-(\S+)", text.splitlines()[0])
            key = m.group(1)
            fp = fast_point(cache_g[key], A_SSHI, v, n_cycles=12, avg_cycles=4)
            return meas(fp.p_out, nflip=fp.nflip_per_period * 10.0, vmax=fp.vmax_abs)

        sim = Simulator(FakeBackend(fake_lt), Path(tempfile.mkdtemp()), workers=4)
        rep = evo_pareto.validate_fast_vs_ltspice(A_SSHI, sim, circuits=subset)
        self.assertEqual(rep["n_circuits"], 3)
        self.assertEqual(len(rep["rows"]), 3)
        self.assertGreaterEqual(rep["spearman_rho_matched"], 0.99)
        self.assertLess(rep["median_rel_err_matched"], 0.05)
        self.assertEqual(rep["feasibility_agreement"], 1.0)
        self.assertTrue(rep["passed"])


if __name__ == "__main__":
    unittest.main()
