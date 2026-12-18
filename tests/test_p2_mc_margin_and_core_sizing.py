import json
import re
import tempfile
import unittest
from pathlib import Path

from piezo_synth import core_synth, evo_arena, evo_humans, evo_rescue_mc
from piezo_synth.core_library import sshc_multi
from piezo_synth.evo_archive import Archive, cell_key
from piezo_synth.evo_engine import Engine, EvoConfig
from piezo_synth.evo_genome import genome_hash, hardware, parse_genome, to_dict, validate_genome
from piezo_synth.evo_sizing import (adaptive_sizing_budget, default_v_margin,
                                    effective_sizing_dim, size_genome, widen_zcs_watchdogs)
from piezo_synth.records import RunRecorder
from piezo_synth.sim import Simulator
from tests.fakes import FakeBackend
from tests.test_evo_eval import meas


WIDE_CS = evo_arena.arena("yue2024_wide_cs")
CAPS_CS = evo_arena.arena("yue2024_caps_cs")
PFBR_W = evo_arena.p_fbr_star(WIDE_CS)


def _cliff_backend_fn(text: str):
    """Synthetic SPICE stand-in where G rises with V_rect right up to V_rating = 5.0 V (at V_rect = 4.60 V),
    and Monte Carlo variations (changed Cp or Lm or Ron) push vmax_abs +0.22 V higher at the cliff."""
    lines = text.splitlines()
    if lines and lines[0].startswith("* evo coldstart arena"):
        return {
            "t_uvlo": 0.032, "t_target": 0.048, "uv_ever": 1.0, "tg_ever": 1.0,
            "vout_max": 3.30, "vout_end": 3.30, "uvlo_end": 1.0, "vmax_cs": 3.45, "vpeak_cs": 3.50,
        }
    vrect = float(re.search(r"\| vrect=(\S+)", lines[0]).group(1))
    cp_line = next((ln for ln in lines if ln.startswith("Cp ")), "")
    cp_val = float(cp_line.split()[3]) if cp_line else WIDE_CS.cp_f
    is_mc = abs(cp_val - WIDE_CS.cp_f) > 1e-13
    # Nominal vmax_abs hits 5.00 V at vrect = 4.60 V; under MC draws, positive spread adds +0.25 V
    mc_bump = 0.25 if (is_mc and cp_val < WIDE_CS.cp_f) else (0.22 if is_mc else 0.0)
    vmax = vrect + 0.40 + mc_bump
    g = 3.2 + 0.96 * vrect
    return meas(PFBR_W * g, vmax=vmax)


class _DummyLLM:
    def ask(self, *args, **kwargs):
        raise AssertionError("LLM should not be called in direct unit test")


class McMarginAndAdaptiveSizingTest(unittest.TestCase):
    def test_adaptive_sizing_budget_scales_strongly_with_circuit_complexity(self):
        g_simple = evo_humans.sshi(WIDE_CS, 120e-6)
        g_4cap = sshc_multi(4, CAPS_CS.cp_f)
        g_8cap = sshc_multi(8, CAPS_CS.cp_f)

        # Small unit-test budgets (< 100) stay completely untouched
        self.assertEqual(adaptive_sizing_budget(g_8cap, 16, 8, 8), (16, 8, 8))

        # Simple SSHI (d_eff <= 6) keeps base 200 / 120 / 8
        self.assertLessEqual(effective_sizing_dim(g_simple), 6)
        self.assertEqual(adaptive_sizing_budget(g_simple, 200, 120, 8), (200, 120, 8))

        # 4-cap SSHC gets complex tier (>= 432 LTspice, >= 540 warmstart, popsize >= 12)
        b4, w4, p4 = adaptive_sizing_budget(g_4cap, 200, 120, 8)
        self.assertGreaterEqual(b4, 432)
        self.assertGreaterEqual(w4, 540)
        self.assertGreaterEqual(p4, 12)

        # 8-cap SSHC (66 switches, 8 caps, 34 phases -> d_eff >= 19) gets 800 LTspice / 1000 warmstart / pop 16
        b8, w8, p8 = adaptive_sizing_budget(g_8cap, 200, 120, 8)
        self.assertEqual((b8, w8, p8), (800, 1000, 16))

        # Ablation with base_warmstart=0 keeps warmstart=0 while scaling LTspice budget to 800
        self.assertEqual(adaptive_sizing_budget(g_8cap, 200, 0, 8), (800, 0, 16))

    def test_v_margin_steers_size_genome_away_from_5v_cliff(self):
        g0 = evo_humans.sshi(WIDE_CS, 250e-6)
        with tempfile.TemporaryDirectory() as tmp:
            sim0 = Simulator(FakeBackend(_cliff_backend_fn), Path(tmp) / "m0", workers=4)
            sim1 = Simulator(FakeBackend(_cliff_backend_fn), Path(tmp) / "m1", workers=4)
            _g_raw, ev_raw, _ = size_genome(g0, WIDE_CS, sim0, budget=32, seed=0, label="raw",
                                            limits=WIDE_CS.limits, v_margin=0.0)
            _g_safe, ev_safe, _ = size_genome(g0, WIDE_CS, sim1, budget=32, seed=0, label="safe",
                                              limits=WIDE_CS.limits, v_margin=default_v_margin(WIDE_CS))
            self.assertTrue(ev_raw.ok and ev_safe.ok)
            self.assertGreater(ev_raw.vmax_abs, 4.85)
            self.assertLessEqual(ev_safe.vmax_abs, WIDE_CS.v_rating - default_v_margin(WIDE_CS) + 0.04)

    def test_mc_vrect_backoff_and_live_archive_rescue_recover_zero_mc_median_into_win(self):
        g_dict = to_dict(evo_humans.sshi(WIDE_CS, 250e-6))
        # Add 2x DSCH cold-start bypass so circuit is in-class and self-starting
        g_dict["components"] += [
            {"id": "Dcs1", "type": "D", "nodes": ["pzp", "out"], "model": "DSCH"},
            {"id": "Dcs2", "type": "D", "nodes": ["pzn", "out"], "model": "DSCH"},
        ]
        g = parse_genome(g_dict)
        self.assertEqual(validate_genome(g, WIDE_CS.limits), [])

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            sim = Simulator(FakeBackend(_cliff_backend_fn), out, workers=4)
            cfg = EvoConfig(
                n_islands=2, size_budget=16, mc_samples=8, win_margin=1.05,
                require_coldstart=True, auto_coldstart_repair=True, sizing_v_margin=0.0,
            )
            human = {"bar": 6.5, "best": "fbr"}
            eng = Engine(cfg, WIDE_CS, _DummyLLM(), sim, RunRecorder(out, quiet=True), human)

            # Force pre-screened entry sitting right on the 4.58 V cliff (nominal G ~ 7.60, raw MC median = 0.0)
            from piezo_synth.evo_eval import evaluate_genome
            ev_cliff = evaluate_genome(g, WIDE_CS, sim, "cliff", vrect=4.58)
            e0 = eng._entry(g, genome_hash(g), ev_cliff, "refine_timing", eng.islands[0])
            e0["coldstart"] = {"passed": True}

            res = eng._size_and_check(e0, eng.islands[0], "refine_timing", "g0-i0")
            self.assertIn("cliff_raw", res)
            self.assertEqual(res["cliff_raw"]["mc_median"], 0.0)
            self.assertGreater(res["mc"]["median"], 6.8)
            self.assertLess(res["vrect"], res["cliff_raw"]["vrect"])
            self.assertEqual(len(eng.wins), 1)

            # Now test standalone evo_rescue_mc on a saved state.json whose archive entry has mc_median = 0.0
            out2 = Path(tmp) / "saved_run"
            out2.mkdir()
            cal_doc = {"arena": "yue2024_wide_cs", "passed": True, "human_bar": {"bar": 6.5, "best": "fbr"}}
            (out2 / "calibration.json").write_text(json.dumps(cal_doc), encoding="utf-8")
            sim2 = Simulator(FakeBackend(_cliff_backend_fn), out2, workers=4)
            eng2 = Engine(cfg, WIDE_CS, _DummyLLM(), sim2, RunRecorder(out2, quiet=True), human)
            cliff_arch = dict(e0)
            cliff_arch["vrect"] = 4.58
            cliff_arch["g_net"] = ev_cliff.g_net
            cliff_arch["audit"] = {"passed": True, "balance_err": 0.0, "step_err": 0.0, "window_err": 0.0, "warnings": []}
            cliff_arch["mc"] = {"n": 8, "median": 0.0, "p10": 0.0, "g": [0.0] * 8, "sweep": {}}
            self.assertTrue(eng2.archive.add(cliff_arch))
            eng2._checkpoint(12.0)

            rc = evo_rescue_mc.main(["--run-dir", str(out2)], backend=FakeBackend(_cliff_backend_fn))
            self.assertEqual(rc, 0)
            saved = json.loads((out2 / "state.json").read_text(encoding="utf-8"))
            self.assertEqual(len(saved["wins"]), 1)
            rescued_e = Archive.from_json(saved["archive"]).best()
            self.assertGreater(rescued_e["mc"]["median"], 6.8)
            self.assertTrue(rescued_e.get("mc_backoff_checked"))

    def test_post_sizing_coldstart_fallback_preserves_presized_self_starter(self):
        g_dict = to_dict(evo_humans.sshi(WIDE_CS, 120e-6))
        g_dict["components"] += [
            {"id": "Dcs1", "type": "D", "nodes": ["pzp", "out"], "model": "DSCH"},
            {"id": "Dcs2", "type": "D", "nodes": ["pzn", "out"], "model": "DSCH"},
        ]
        g = parse_genome(g_dict)

        def fn(text: str):
            lines = text.splitlines()
            if lines and lines[0].startswith("* evo coldstart arena"):
                # Pre-sized L=120u passes coldstart; any modified L fails coldstart
                has_120u = any(ln.startswith("L_L1 ") and "0.00012" in ln or "120u" in ln for ln in lines)
                if has_120u:
                    return {"t_uvlo": 0.03, "t_target": 0.05, "uv_ever": 1.0, "tg_ever": 1.0,
                            "vout_max": 3.3, "vout_end": 3.3, "uvlo_end": 1.0, "vmax_cs": 3.4, "vpeak_cs": 3.4}
                return {"t_uvlo": 0.0, "t_target": 0.0, "uv_ever": 0.0, "tg_ever": 0.0,
                        "vout_max": 0.8, "vout_end": 0.8, "uvlo_end": 0.0, "vmax_cs": 1.2, "vpeak_cs": 1.2}
            l_line = next(ln for ln in lines if ln.startswith("L_L1 "))
            l_val = float(l_line.split()[3])
            g_val = 5.5 if abs(l_val - 120e-6) < 1e-7 else 7.2
            return meas(PFBR_W * g_val, vmax=3.5)

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            sim = Simulator(FakeBackend(fn), out, workers=4)
            cfg = EvoConfig(n_islands=1, size_budget=16, mc_samples=4, require_coldstart=True)
            eng = Engine(cfg, WIDE_CS, _DummyLLM(), sim, RunRecorder(out, quiet=True), {"bar": 5.0, "best": "fbr"})
            from piezo_synth.evo_eval import evaluate_genome
            ev0 = evaluate_genome(g, WIDE_CS, sim, "init", vrect=2.5)
            e0 = eng._entry(g, genome_hash(g), ev0, "invent", eng.islands[0])
            e0["coldstart"] = {"passed": True}
            res = eng._size_and_check(e0, eng.islands[0], "invent", "g0-i0")
            self.assertTrue(res.get("sizing_cs_fallback"))
            self.assertEqual(len(eng.archive), 1)
            self.assertAlmostEqual(eng.archive.best()["g_net"], ev0.g_net, places=4)

    def test_caps_cs_seeds_coldstart_ready_8cap_and_stepping_stone_sshc_parents(self):
        g8 = sshc_multi(8, CAPS_CS.cp_f)
        g4 = sshc_multi(4, CAPS_CS.cp_f)
        g2 = sshc_multi(2, CAPS_CS.cp_f)
        human = {
            "bar": 7.241,
            "best": g8.name,
            "genome": to_dict(g8),  # Raw caps-bar2 genome without passive cold-start diodes
            "circuits": {
                g8.name: {"g_resized": 7.241, "genome": to_dict(g8)},
                g4.name: {"g_resized": 6.496, "genome": to_dict(g4)},
                g2.name: {"g_resized": 5.067, "genome": to_dict(g2)},
            },
        }
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            sim = Simulator(FakeBackend(lambda t: meas(1e-5)), out, workers=2)
            cfg = EvoConfig(n_islands=2, require_coldstart=True, auto_coldstart_repair=True)
            eng = Engine(cfg, CAPS_CS, _DummyLLM(), sim, RunRecorder(out, quiet=True), human)
            p_even = eng._pool(eng.islands[0])
            p_odd = eng._pool(eng.islands[1])
            self.assertEqual(len(p_even), 3)
            self.assertEqual(p_odd, [])
            for p in p_even:
                self.assertTrue(eng._coldstart_ok(p))
                pg = parse_genome(p["genome"])
                self.assertGreater(hardware(pg)["n_pass_diode"], 0)
                self.assertEqual(validate_genome(pg, CAPS_CS.limits), [])
                self.assertIn(genome_hash(pg), eng.seen)

    def test_core_synth_resumable_size_top_and_mc(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "cs_top"
            out.mkdir()
            cal_path = Path(tmp) / "cal.json"
            cal_path.write_text(json.dumps({
                "arena": "yue2024_wide_cs",
                "passed": True,
                "human_bar": {"bar": 6.5, "best": "fbr"},
            }), encoding="utf-8")
            rc = core_synth.main([
                "--arena", "yue2024_wide_cs",
                "--out", str(out),
                "--calibration", str(cal_path),
                "--n", "8",
                "--fake",
                "--coldstart",
                "--auto-coldstart-repair",
                "--pareto-grid",
                "--size-top", "3",
                "--size-budget", "8",
                "--fast-warmstart-evals", "0",
                "--mc-samples", "4",
                "--parallel", "2",
                "--workers", "2",
            ])
            self.assertEqual(rc, 0)
            sized_rows = [json.loads(ln) for ln in (out / "sized_top.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertGreaterEqual(len(sized_rows), 1)
            self.assertLessEqual(len(sized_rows), 3)
            for r in sized_rows:
                self.assertIsNotNone(r.get("mc"))
                self.assertEqual(r["mc"]["n"], 4)
            prog = json.loads((out / "progress.json").read_text(encoding="utf-8"))
            self.assertEqual(prog["phase"], "done")
            self.assertEqual(prog["sized_top_n"], len(sized_rows))
            self.assertIn("pareto_a_hv_with_sized", prog)

            # Second run with identical args resumes cleanly without appending duplicate rows
            rc2 = core_synth.main([
                "--arena", "yue2024_wide_cs",
                "--out", str(out),
                "--n", "8",
                "--fake",
                "--coldstart",
                "--auto-coldstart-repair",
                "--pareto-grid",
                "--size-top", "3",
                "--size-budget", "8",
                "--fast-warmstart-evals", "0",
                "--mc-samples", "4",
            ])
            self.assertEqual(rc2, 0)
            sized_rows2 = [json.loads(ln) for ln in (out / "sized_top.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(sized_rows2), len(sized_rows))

    def test_zcs_watchdog_widening_and_margin_aware_from_sizing(self):
        g_dict = to_dict(evo_humans.sshi(WIDE_CS, 250e-6))
        g_dict["components"] += [
            {"id": "Dcs1", "type": "D", "nodes": ["pzp", "out"], "model": "DSCH"},
            {"id": "Dcs2", "type": "D", "nodes": ["pzn", "out"], "model": "DSCH"},
        ]
        for ph in g_dict["phases"]:
            ph["dur"] = 1.0
            ph["until"] = "zcs:L1"
        g_zcs0 = parse_genome(g_dict)
        g_wide = widen_zcs_watchdogs(g_zcs0)
        self.assertIsNotNone(g_wide)
        self.assertTrue(all(ph.dur >= 1.20 for ph in g_wide.phases))

        def _parse_spice_num(s: str) -> float:
            suf = {"f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "m": 1e-3, "k": 1e3, "meg": 1e6, "g": 1e9}
            m = re.match(r"^([0-9.eE+-]+)([a-zA-Z]*)$", s.strip())
            if not m:
                return float(s)
            mult = suf.get(m.group(2).lower(), 1.0)
            return float(m.group(1)) * mult

        # Backend where dur < 1.15 * pi*sqrt(L_nom*Cp_nom) clips early under MC (vmax=5.6 V -> G=0),
        # while dur >= 1.18 passes all 16 MC draws!
        def zcs_mc_fn(text: str):
            import math
            lines = text.splitlines()
            if lines and lines[0].startswith("* evo coldstart arena"):
                return {"t_uvlo": 0.03, "t_target": 0.05, "uv_ever": 1.0, "tg_ever": 1.0,
                        "vout_max": 3.3, "vout_end": 3.3, "uvlo_end": 1.0, "vmax_cs": 3.4, "vpeak_cs": 3.4}
            vrect = float(re.search(r"\| vrect=(\S+)", lines[0]).group(1))
            cp_line = next((ln for ln in lines if ln.startswith("Cp ")), "")
            cp_val = _parse_spice_num(cp_line.split()[3]) if cp_line else WIDE_CS.cp_f
            l_line = next((ln for ln in lines if ln.startswith("L_L1 ")), "")
            l_val = _parse_spice_num(l_line.split()[3]) if l_line else 250e-6
            is_mc = abs(cp_val - WIDE_CS.cp_f) > 1e-13
            m_tm = re.search(r"V\(evo_tm_F1\)>=([0-9.eE+-]+[a-zA-Z]*)", text)
            t_watch = _parse_spice_num(m_tm.group(1)) if m_tm else 0.0
            t_half_mc = math.pi * math.sqrt(l_val * cp_val)
            if is_mc and t_watch < 1.02 * t_half_mc:
                return meas(PFBR_W * 7.4, vmax=5.60)
            return meas(PFBR_W * (3.3 + 0.95 * vrect), vmax=vrect + 0.42)

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            sim = Simulator(FakeBackend(zcs_mc_fn), out, workers=4)
            cfg = EvoConfig(n_islands=1, size_budget=12, mc_samples=16, win_margin=1.05,
                            require_coldstart=True, sizing_v_margin=0.18)
            eng = Engine(cfg, WIDE_CS, _DummyLLM(), sim, RunRecorder(out, quiet=True), {"bar": 6.5, "best": "fbr"})
            from piezo_synth.evo_eval import evaluate_genome
            # Pre-sized entry sits at cliff vrect=4.55 (vmax=4.97 V, G=7.62), whereas sized v_margin=0.18 picks <=4.82 V
            ev0 = evaluate_genome(g_zcs0, WIDE_CS, sim, "init", vrect=4.55)
            e0 = eng._entry(g_zcs0, genome_hash(g_zcs0), ev0, "refine_timing", eng.islands[0])
            e0["coldstart"] = {"passed": True}
            res = eng._size_and_check(e0, eng.islands[0], "refine_timing", "g0-i0")
            # Margin-aware from_sizing + ZCS watchdog widening yields clean MC median > 7.0 and WIN!
            self.assertGreater(res["mc"]["median"], 7.0)
            self.assertEqual(len(eng.wins), 1)


if __name__ == "__main__":
    unittest.main()
