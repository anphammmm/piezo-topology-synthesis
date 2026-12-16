"""Arena netlist: text-level tests (always) and LTspice integration tests (only inside a Panda job,
or on a machine where PIEZO_EVO_ITEST=1 is set; never by default on a laptop)."""
import math
import re
import statistics
import tempfile
import unittest
from pathlib import Path

from piezo_synth import evo_arena, evo_netlist, evo_testing
from piezo_synth.circuit import Component
from piezo_synth.evo_genome import Genome, parse_genome

A = evo_arena.arena("yue2024_sshi")


def bridge(model):
    return [{"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": model},
            {"id": "D2", "type": "D", "nodes": ["pzn", "out"], "model": model},
            {"id": "D3", "type": "D", "nodes": ["0", "pzp"], "model": model},
            {"id": "D4", "type": "D", "nodes": ["0", "pzn"], "model": model}]


def sshi(l="120u", dur=1.0, model="DACT"):
    return parse_genome({"name": "sshi", "components": bridge(model) + [
        {"id": "L1", "type": "L", "nodes": ["pzp", "x"], "value": l},
        {"id": "S1", "type": "S", "nodes": ["x", "y"]},
        {"id": "S2", "type": "S", "nodes": ["y", "pzn"]}],
        "detectors": [{"id": "Z1", "plus": "out", "minus": "pzp", "edge": "rise"},
                      {"id": "Z2", "plus": "out", "minus": "pzn", "edge": "rise"}],
        "phases": [{"id": "F1", "trigger": "Z1", "switches": ["S1", "S2"], "dur_kind": "lc", "dur": dur,
                    "lc": ["L1", "Cp"]},
                   {"id": "F2", "trigger": "Z2", "switches": ["S1", "S2"], "dur_kind": "lc", "dur": dur,
                    "lc": ["L1", "Cp"]}]})


def lines_starting(text, prefix):
    return [ln for ln in text.splitlines() if ln.lower().startswith(prefix.lower())]


class NetlistTextTest(unittest.TestCase):
    def test_no_ideal_elements(self):
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        self.assertNotIn("SYNC", net)
        sw = [ln for ln in net.splitlines() if re.match(r"^S\w*\s", ln)]
        self.assertEqual(len(sw), 2)
        for ln in sw:
            self.assertTrue(ln.rstrip().endswith(" SWA"), ln)
        self.assertIn(f".model SWA SW(Ron={evo_netlist.fmt(A.tech.ron_ohm)} ", net)

    def test_a_phase_may_be_a_pure_delay(self):
        # Gemma proposed "wait, then flip" four times in smoke3; a phase that closes nothing is a timer whose
        # end starts the next phase, and it costs a timer's power like any phase
        g = parse_genome({"name": "delayed", "components": bridge("DACT") + [
            {"id": "L1", "type": "L", "nodes": ["pzp", "x"], "value": "120u"},
            {"id": "S1", "type": "S", "nodes": ["x", "y"]},
            {"id": "S2", "type": "S", "nodes": ["y", "pzn"]}],
            "detectors": [{"id": "Z1", "plus": "out", "minus": "pzp", "edge": "rise"},
                          {"id": "Z2", "plus": "out", "minus": "pzn", "edge": "rise"}],
            "phases": [{"id": "W1", "trigger": "Z1", "switches": [], "dur_kind": "abs", "dur": 1e-4},
                       {"id": "F1", "trigger": "end:W1", "switches": ["S1", "S2"], "dur_kind": "lc", "dur": 1.0,
                        "lc": ["L1", "Cp"]},
                       {"id": "F2", "trigger": "Z2", "switches": ["S1", "S2"], "dur_kind": "lc", "dur": 1.0,
                        "lc": ["L1", "Cp"]}]})
        t = evo_netlist.build_arena_netlist(g, A, 2.0)
        self.assertIn("evo_g_W1", t)
        self.assertRegex(t, r"(?m)^\.meas TRAN nflip PARAM .*0\*on_W1")

    def test_detector_hysteresis_in_the_netlist(self):
        plain = evo_netlist.build_arena_netlist(sshi(), A, 2.0)
        line = re.search(r"(?m)^Bdf_Z1 .*$", plain).group(0)
        self.assertNotIn("evo_t_Z1", line)                       # without hysteresis: the old comparator
        g = sshi()
        g.detectors[0].hyst = 0.1
        t = evo_netlist.build_arena_netlist(g, A, 2.0)
        line = re.search(r"(?m)^Bdf_Z1 .*$", t).group(0)
        off = A.tech.det_offset_v
        self.assertIn(evo_netlist.fmt(off + 0.05), line)
        self.assertIn(evo_netlist.fmt(off - 0.05), line)
        self.assertIn("V(evo_t_Z1)", line)                       # inside the band it holds its state
        # the hold term keeps the latch output as it is, for either edge (the output, not the comparison,
        # is what the edge inverts)
        for edge in ("rise", "fall"):
            g.detectors[0].edge = edge
            line = re.search(r"(?m)^Bdf_Z1 .*$", evo_netlist.build_arena_netlist(g, A, 2.0)).group(0)
            self.assertIn("if(V(evo_t_Z1)>0.5,1,0)", line, edge)

    def test_a_switch_has_a_body_diode(self):
        # S [a, b] is an NMOS, drain a, source b: off, it blocks only V(a) > V(b). Without the body diode a
        # single S blocked both polarities, so two S in parallel beat the human's back-to-back pair for free
        # (run yue2024-s0: G 8.33 from that alone)
        t = evo_netlist.build_arena_netlist(sshi(), A, 2.0)
        self.assertRegex(t, r"(?m)^Dbody_S1 y x DBODY$")
        self.assertRegex(t, r"(?m)^Dbody_S2 pzn y DBODY$")
        self.assertRegex(t, r"(?m)^\.model DBODY D\(")
        e_diode = re.search(r"(?m)^\.meas TRAN e_diode .*$", t).group(0)
        self.assertIn("I(Dbody_S1)", e_diode)                   # its losses are in the ledger

    def test_inductor_esr_resistor(self):
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        lq = math.sqrt(120e-6 / A.cp_f) / A.tech.l_q
        esr = max(lq, 2 + 5e3 * 120e-6)
        (lline,) = lines_starting(net, "L_L1 ")
        self.assertIn("Rser=0", lline)
        (rline,) = lines_starting(net, "Resr_L1 ")
        self.assertAlmostEqual(float(rline.split()[3]), esr, places=4)
        self.assertEqual(lline.split()[2], rline.split()[1])   # in series through a hidden node

    def test_inductor_has_parallel_damping_resistance(self):
        # core loss / self-resonance damping: kills the MHz ringing of the inductor with the switch
        # capacitance in a few cycles; at the flip frequency it adds ~2 % to the series loss
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        (rp,) = lines_starting(net, "Rp_L1 ")
        self.assertEqual(rp.split()[1:3], ["pzp", "evo_l_L1"])
        self.assertAlmostEqual(float(rp.split()[3]), A.tech.l_rp_k * math.sqrt(120e-6 / A.tech.coss_f), delta=1)
        (m,) = [ln for ln in net.splitlines() if ln.startswith(".meas TRAN e_lesr ")]
        self.assertIn("V(pzp,evo_l_L1)*I(Rp_L1)", m)

    def test_ledger_meas_lines(self):
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0, n_cycles=60, avg_cycles=10,
                                              window_shift=2)
        for name in evo_netlist.LEDGER_NAMES + ("pout", "nflip", "vmax_abs"):
            self.assertTrue(lines_starting(net, f".meas tran {name} "), name)
        t1, t0 = 58 / A.freq_hz, 48 / A.freq_hz
        (eport,) = lines_starting(net, ".meas tran e_port ")
        self.assertIn(f"FROM={evo_netlist.ft(t0)} TO={evo_netlist.ft(t1)}", eport)
        (tran,) = lines_starting(net, ".tran ")
        self.assertAlmostEqual(float(tran.split()[2]), 60 / A.freq_hz, places=9)

    def test_ledger_terms_cover_every_device(self):
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        meas = {ln.split()[2].lower(): ln for ln in lines_starting(net, ".meas tran ")}
        for d in ("D1", "D2", "D3", "D4"):
            self.assertIn(f"I(D_{d})", meas["e_diode"])
        for s in ("S1", "S2"):
            self.assertIn(f"I(S_{s})", meas["e_sw"])
        self.assertIn("I(Resr_L1)", meas["e_lesr"])
        self.assertIn("I(Rsense)", meas["e_res"])
        self.assertIn("I(Rpz)", meas["e_res"])

    def test_element_names_follow_the_declared_type(self):
        # an R-typed component named V1 must not become a voltage source, an L named I1 not a current source,
        # and genome names must not collide with the harness's Lm/Cp
        d = {"name": "evil", "components": bridge("DACT") + [
            {"id": "V1", "type": "R", "nodes": ["out", "x"], "value": 3},
            {"id": "Lm", "type": "L", "nodes": ["x", "pzn"], "value": 1e-4}]}
        net = evo_netlist.build_arena_netlist(parse_genome(d), A, vrect=2.0)
        self.assertEqual(lines_starting(net, "V1 "), [])
        self.assertEqual(len(lines_starting(net, "R_V1 out x ")), 1)
        self.assertEqual(len(lines_starting(net, "L_Lm ")), 1)
        self.assertEqual(len(lines_starting(net, "Lm ")), 1)   # the harness's own mass element only

    def test_switch_output_capacitance_clamps_and_is_in_the_ledger(self):
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        (c1,) = lines_starting(net, "Coss_S1 ")
        self.assertEqual(c1.split()[1:4], ["x", "y", evo_netlist.fmt(A.tech.coss_f)])
        self.assertTrue(lines_starting(net, ".meas tran q_coss_s10 "))
        (cap,) = lines_starting(net, ".meas tran e_cap_delta ")
        self.assertIn("q_Coss_S11", cap)

    def test_mass_has_no_default_series_resistance(self):
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        self.assertIn("Rser=0", lines_starting(net, "Lm ")[0])

    def test_rating_check_covers_device_voltages(self):
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        (vp,) = lines_starting(net, ".meas tran vpeak_abs ")
        self.assertIn("abs(V(x,y))", vp)        # across S1
        self.assertIn("abs(V(pzp,out))", vp)    # across D1

    def test_rating_is_checked_on_sustained_voltages(self):
        # the switch capacitance's step response through an inductor overshoots ~2x for a few hundred ns after
        # every switch-off (pads are clamped in silicon); the rating applies to each voltage low-passed at
        # RATING_TAU, the raw peak is reported as vpeak_abs
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        (vm,) = lines_starting(net, ".meas tran vmax_abs ")
        self.assertNotIn("V(x", vm)
        filt = {ln.split()[0]: ln for ln in net.splitlines() if ln.startswith("Brt")}
        gf = evo_netlist.fmt(evo_netlist.LATCH_C / evo_netlist.RATING_TAU)
        xy = [ln for ln in filt.values() if f"I={gf}*(abs(V(x,y))-V(evo_rt" in ln]
        self.assertEqual(len(xy), 1)
        node = xy[0].split()[2]
        self.assertIn(f"abs(V({node}))", vm)
        self.assertEqual(len(filt), vm.count("abs(V(evo_rt"))
        self.assertEqual(evo_netlist.RATING_TAU, 1e-6)

    def test_rating_filter_takes_the_magnitude_so_ringing_cannot_cancel(self):
        # diag on Panda: an 8.34 V, 1.13 MHz ringing (1 mH with the switch capacitance) at a switch node averaged
        # to ~1 V through a filter of the signed voltage and passed the 5 V rating. Every filter takes |V|.
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        filt = [ln for ln in net.splitlines() if ln.startswith("Brt")]
        self.assertTrue(filt)
        for ln in filt:
            self.assertRegex(ln, r"^Brt\d+ 0 (evo_rt\d+) I=\S+\*\(abs\(V\([^)]*\)\)-V\(\1\)\)$")
        # integrate the netlist's own filter expression for the V(x,y) rating over that ringing
        ln = next(x for x in filt if "V(x,y)" in x)
        node = ln.split()[2]
        expr = ln.split("I=", 1)[1].replace(f"V({node})", "vf").replace("V(x,y)", "q")
        c = evo_netlist.LATCH_C
        f, amp, dt, vf, peak = 1.13e6, 8.34, 1e-9, 0.0, 0.0
        for k in range(int(8e-6 / dt)):
            q = amp * math.sin(2 * math.pi * f * k * dt)
            vf += dt * eval(expr, {"abs": abs}, {"q": q, "vf": vf}) / c
            peak = max(peak, abs(vf))
        self.assertGreater(peak, A.v_rating)              # 2/pi * 8.34 V = 5.3 V: flagged
        self.assertLess(peak, amp)                        # still a low-pass: brief overshoot alone is tolerated

    def test_monte_carlo_timers_do_not_track_the_perturbed_inductor(self):
        # an lc phase is a fixed on-chip one-shot sized for the nominal L and Cp; in a Monte Carlo draw the
        # physical L and Cp move, the timer does not (it only has its own tolerance, timer_scale)
        def secs(net, pid):
            return float(re.search(rf"^Bs_{pid} .*V\(evo_tm_{pid}\)>=([^,)]+)", net, re.M).group(1))
        nominal = evo_netlist.phase_seconds(sshi(), A)
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0, variation={"l_scale": 1.1, "cp_scale": 0.9})
        for pid in ("F1", "F2"):
            self.assertAlmostEqual(secs(net, pid) / nominal[pid], 1.0, places=3)
        self.assertIn(f"L_L1 pzp evo_l_L1 {evo_netlist.fmt(120e-6 * 1.1)}", net)    # the part itself moves
        self.assertIn(f"Cp pzp pzn {evo_netlist.fmt(A.cp_f * 0.9)}", net)
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0, variation={"l_scale": 1.1, "timer_scale": 1.03})
        self.assertAlmostEqual(secs(net, "F1") / nominal["F1"], 1.03, places=3)

    def test_cp_initial_charge_follows_cp_variation(self):
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0, variation={"cp_scale": 1.2})
        cp_line = lines_starting(net, "Cp ")[0]
        x0, _v0 = evo_netlist.oc_initial_state(A)
        v_ic = float(cp_line.split("ic=")[1])
        self.assertAlmostEqual(v_ic / (evo_arena.piezo_params(A).alpha * x0 / (A.cp_f * 1.2)), 1.0, places=5)

    def test_fine_mode_tightens(self):
        a = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        b = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0, fine=True)
        step = lambda net: float(lines_starting(net, ".tran ")[0].split()[4])
        self.assertAlmostEqual(step(b), step(a) / 10)
        # the default already resolves a flip (trapezoidal phase error < 0.3 %); fine keeps that reltol: at 1e-5
        # LTspice stops at the first step with a singular matrix at pzp, the human SSHI included (diag8)
        for net in (a, b):
            self.assertTrue(any("reltol=1e-4" in ln for ln in lines_starting(net, ".options")))
            self.assertFalse(any("reltol=1e-5" in ln for ln in lines_starting(net, ".options")))

    def test_every_run_saves_only_the_window(self):
        # Waveform files filled a job's 10 GiB scratch twice and the cluster evicted it: fine runs (10x a normal
        # file, 290 MB for the human SSHI) and children that crawl to the timeout with tiny steps. Only the window
        # is measured, so every run saves data from one period before it.
        f = A.freq_hz
        tstart = lambda net: float(lines_starting(net, ".tran ")[0].split()[3])
        for kw, t0 in (({}, 50 / f), ({"fine": True}, 50 / f), ({"window_shift": 3}, 47 / f)):
            net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0, n_cycles=60, avg_cycles=10, **kw)
            self.assertAlmostEqual(tstart(net), t0 - 1 / f, places=9, msg=str(kw))
            times = [float(x) for ln in lines_starting(net, ".meas tran ")
                     for x in re.findall(r"(?:FROM|AT)=(\S+)", ln)]
            self.assertTrue(times)
            self.assertGreaterEqual(min(times), tstart(net) + 0.5 / f, msg=str(kw))

    def test_detector_has_delay_and_offset(self):
        # a comparator with a 200 ns delay is inertial: a single-pole response (it ignores glitches shorter
        # than its delay, e.g. switch-capacitance ringing) and a Schmitt output; a clean step passes in det_delay
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        (raw,) = lines_starting(net, "Bdf_Z1 ")
        self.assertIn(f"if(V(out,pzp)>{evo_netlist.fmt(A.tech.det_offset_v)},1,0)", raw)
        gf = evo_netlist.LATCH_C * math.log(1 / 0.4) / A.tech.det_delay_s
        self.assertIn(evo_netlist.fmt(gf) + "*(", raw)
        (det,) = lines_starting(net, "Bdet_Z1 ")
        self.assertIn("V(evo_f_Z1)>0.6", det)
        self.assertIn("V(evo_f_Z1)<0.4", det)
        for n in ("Cdf_Z1", "Ct_Z1"):
            self.assertEqual(len(lines_starting(net, n + " ")), 1, n)
        self.assertNotIn("delay(", net)
        slow = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0, variation={"delay_scale": 2.0})
        self.assertIn(evo_netlist.fmt(gf / 2) + "*(", lines_starting(slow, "Bdf_Z1 ")[0])

    def test_phases_are_one_shots(self):
        # a started phase runs its whole duration (a chattering detector cannot cut it), and starts again
        # only after its trigger went back to 0 (a chained phase: after the phase it follows ran again)
        g = sshi()
        g.phases[1].trigger = "end:F1"   # F2 starts when F1 ends
        net = evo_netlist.build_arena_netlist(g, A, vrect=2.0)
        d = evo_netlist.fmt(math.pi * math.sqrt(120e-6 * A.cp_f))   # dur 1.0 = half an LC period
        (tm1,) = lines_starting(net, "Btm_F1 ")
        self.assertIn("idt(1,0,V(evo_g_F1)<0.5)", tm1)
        (s1,) = lines_starting(net, "Bs_F1 ")
        (a1,) = lines_starting(net, "Ba_F1 ")
        self.assertIn(f"V(evo_tm_F1)>={d}", s1)
        self.assertIn("(V(evo_t_Z1)>0.5)&(V(evo_a_F1)>0.5)", s1)
        self.assertIn("V(evo_g_F1)>0.5", s1)            # holds itself on while it runs
        self.assertIn("V(evo_t_Z1)<0.5", a1)            # re-armed by the trigger going back to 0
        (s2,) = lines_starting(net, "Bs_F2 ")
        (a2,) = lines_starting(net, "Ba_F2 ")
        self.assertIn(f"V(evo_tm_F2)>={d}", s2)
        self.assertIn("(V(evo_g_F1)<0.5)&(V(evo_a_F2)>0.5)", s2)
        self.assertIn("V(evo_g_F1)>0.5", a2)
        for n in ("Cs_F1", "Ca_F1", "Cs_F2", "Ca_F2"):
            self.assertEqual(len(lines_starting(net, n + " ")), 1, n)
        self.assertFalse(lines_starting(net, "Bph_"))

    def test_output_ramps_up_from_zero(self):
        # a real output capacitor charges from 0 V: a flip triggered by the end of conduction must be able
        # to start even when V_rect is above the open-circuit voltage
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=4.5)
        (v,) = lines_starting(net, "Vrect ")
        m = re.match(r"Vrect evo_vr 0 PWL\(0 0 (\S+) (\S+)\)$", v)
        self.assertIsNotNone(m, v)
        t_ramp, v_end = float(m.group(1)), float(m.group(2))
        self.assertEqual(v_end, 4.5)
        t0 = float(re.search(r"e_out INTEG .* FROM=(\S+)", net).group(1))
        self.assertGreater(t_ramp, 2 / A.freq_hz)
        self.assertLess(t_ramp, t0 - 20 / A.freq_hz)   # the circuit settles at the final V_rect before the window

    def test_switch_loss_does_not_depend_on_the_current_sign(self):
        # LTspice's switch current runs the other way from a resistor's; a switch only dissipates
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        (m,) = [ln for ln in net.splitlines() if ln.startswith(".meas TRAN e_sw ")]
        self.assertIn("abs(V(x,y)*I(S_S1))", m)

    def test_mechanical_start_at_open_circuit_steady_state(self):
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        self.assertIn(" uic", lines_starting(net, ".tran ")[0])
        self.assertIn("ic=", lines_starting(net, "Lm ")[0])
        self.assertIn("ic=", lines_starting(net, "Cm ")[0])
        self.assertIn("ic=", lines_starting(net, "Cp ")[0])

    def test_open_circuit_initial_state_is_consistent(self):
        p = evo_arena.piezo_params(A)
        x0, v0 = evo_netlist.oc_initial_state(A)
        w = 2 * math.pi * A.freq_hz
        # amplitude of the open-circuit displacement gives Voc on Cp
        amp = math.hypot(x0, v0 / w)
        self.assertAlmostEqual(p.alpha * amp / A.cp_f, A.voc_v, places=6)

    def test_default_cycles_follow_qm(self):
        lo = evo_netlist.default_cycles(evo_arena.with_tech(A, qm=10.0), 10)
        hi = evo_netlist.default_cycles(evo_arena.with_tech(A, qm=100.0), 10)
        self.assertLess(lo, hi)
        self.assertGreaterEqual(lo, 30)

    def test_hidden_piezo_nodes(self):
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        for n in ("pzm1", "pzm2", "pzm3", "pzi"):
            self.assertIn(f" {n} ", net)

    def test_frequency_detuning_keeps_mechanics(self):
        a = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        b = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0, n_cycles=50, variation={"f_scale": 1.05})
        self.assertIn(f"SINE(0 ", lines_starting(b, "Vf ")[0])
        self.assertTrue(lines_starting(b, "Vf ")[0].rstrip().endswith(f"{evo_netlist.fmt(A.freq_hz * 1.05)})"))
        self.assertEqual(lines_starting(a, "Lm ")[0].split()[3], lines_starting(b, "Lm ")[0].split()[3])
        self.assertEqual(lines_starting(a, "Cm ")[0].split()[3], lines_starting(b, "Cm ")[0].split()[3])
        tran = lines_starting(b, ".tran ")[0]
        self.assertAlmostEqual(float(tran.split()[2]), 50 / (A.freq_hz * 1.05), places=9)

    def test_dact_counts_and_model(self):
        net = evo_netlist.build_arena_netlist(sshi(), A, vrect=2.0)
        self.assertIn(".model DACT D(Ron=", net)


@unittest.skipUnless(evo_testing.ltspice_available(), "LTspice runs only inside Panda jobs (or PIEZO_EVO_ITEST=1)")
class NetlistLTspiceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from piezo_synth.sim import Simulator, ltspice_backend
        cls.tmp = tempfile.mkdtemp(prefix="evo-itest-")
        cls.sim = Simulator(ltspice_backend(), Path(cls.tmp), workers=3, timeout=600, keep_raw=True)

    def run1(self, net):
        (r,) = self.sim.run([("t", net)])
        self.assertTrue(r.ok, r.error)
        return r

    def test_fbr_ideal_matches_closed_form(self):
        a = evo_arena.with_tech(A, k2=0.001)
        g = parse_genome({"name": "fbr", "components": bridge("DSCH")})
        for x in g.components:
            x.model = "DIDEAL"
        r = self.run1(evo_netlist.build_arena_netlist(g, a, vrect=a.voc_v / 2))
        print("[itest] fbr pout", r.meas.get("pout"), "closed form", evo_arena.p_fbr_star(a))
        self.assertLess(abs(r.meas["pout"] / evo_arena.p_fbr_star(a) - 1), 0.03)

    def test_ledger_closes_for_sshi(self):
        r = self.run1(evo_netlist.build_arena_netlist(sshi(), A, vrect=3.0))
        m = r.meas
        rest = sum(m[k] for k in evo_netlist.LEDGER_NAMES if k != "e_port")
        print("[itest] sshi ledger", {k: m.get(k) for k in evo_netlist.LEDGER_NAMES + ("pout", "nflip")})
        self.assertLess(abs(m["e_port"] - rest) / abs(m["e_port"]), 0.02)

    def test_rebuilt_sshi_is_feasible_and_far_above_the_fbr(self):
        # unsized, the flip ends ~0.5 % off the simulated current zero and the residue rings with the switch
        # capacitance above 5 V at 4.5 V; the evaluation takes the best V_rect inside the rating
        from piezo_synth.evo_eval import evaluate_genome
        from piezo_synth.evo_humans import sshi as human_sshi
        r = self.run1(evo_netlist.build_arena_netlist(human_sshi(A, 120e-6), A, vrect=4.5))
        g45 = r.meas["pout"] / evo_arena.p_fbr_star(A)
        ev = evaluate_genome(human_sshi(A, 120e-6), A, self.sim, "itest-human")
        print("[itest] human sshi: G at 4.5 V", g45, "vmax", r.meas["vmax_abs"], "vpeak", r.meas.get("vpeak_abs"),
              "| evaluated ok", ev.ok, "G",
              ev.g_net, "at", ev.vrect, ev.error, "tried", ev.tried)
        self.assertGreater(g45, 5.0)
        self.assertTrue(ev.ok, ev.error)
        self.assertGreater(ev.g_net, 2.0)

    def test_a_flip_ending_at_the_current_zero_stays_in_the_rating(self):
        # what the sizing of dur can reach: the overshoot is set by the current left at switch-off
        from piezo_synth.evo_humans import sshi as human_sshi
        scales = (0.99, 0.995, 1.0, 1.005, 1.01)
        nets = []
        for k in scales:
            g = human_sshi(A, 120e-6)
            for ph in g.phases:
                ph.dur *= k
            nets.append((f"dur{k}", evo_netlist.build_arena_netlist(g, A, vrect=4.5)))
        rs = self.sim.run(nets)
        vm = [r.meas.get("vmax_abs") if r.ok else None for r in rs]
        print("[itest] flip end scan at 4.5 V: dur x", scales, "vmax", vm,
              "vpeak", [r.meas.get("vpeak_abs") if r.ok else None for r in rs],
              "G", [r.meas.get("pout", 0) / evo_arena.p_fbr_star(A) if r.ok else None for r in rs])
        self.assertTrue(all(r.ok for r in rs), [r.error for r in rs])
        self.assertLessEqual(min(vm), A.v_rating)

    def test_phase_duration(self):
        from piezo_synth.rawread import read_raw
        r = self.run1(evo_netlist.build_arena_netlist(sshi(), A, vrect=3.0))
        (raw,) = list(Path(r.folder).rglob("*.raw"))
        w = read_raw(raw)
        key = next(k for k in w if k.lower() == "v(evo_g_f1)")
        t, v = w["time"] if "time" in w else w[next(iter(w))], w[key]
        widths, start = [], None
        for i in range(1, len(v)):
            if v[i - 1] < 0.5 <= v[i]:
                start = t[i - 1] + (0.5 - v[i - 1]) / (v[i] - v[i - 1]) * (t[i] - t[i - 1])
            elif v[i - 1] >= 0.5 > v[i] and start is not None:
                widths.append(t[i - 1] + (v[i - 1] - 0.5) / (v[i - 1] - v[i]) * (t[i] - t[i - 1]) - start)
        want = math.pi * math.sqrt(120e-6 * A.cp_f)
        print("[itest] flip widths", len(widths), statistics.median(widths) if widths else None, "want", want)
        self.assertGreater(len(widths), 10)
        self.assertLess(abs(statistics.median(widths) / want - 1), 0.02)


if __name__ == "__main__":
    unittest.main()


class ExpressionDepthTest(unittest.TestCase):
    """LTspice's parser overflows its stack on deeply nested expressions ("Stack overflow during parsing"):
    an 8-capacitor SSHC (128 rated voltages) failed with a 129-deep max() chain, a 4-capacitor one (69) did not."""

    @staticmethod
    def depth(line: str) -> int:
        d = m = 0
        for ch in line:
            d += ch == "("
            d -= ch == ")"
            m = max(m, d)
        return m

    def test_rating_maxima_of_a_large_circuit_stay_shallow(self):
        from piezo_synth.core_library import sshc_multi
        a = evo_arena.arena("yue2024_caps")
        txt = evo_netlist.build_arena_netlist(sshc_multi(8, a.cp_f), a, 3.0)
        lines = [ln for ln in txt.splitlines() if ln.startswith((".meas TRAN vmax_abs", ".meas TRAN vpeak_abs"))]
        self.assertEqual(len(lines), 2)
        for ln in lines:
            self.assertLessEqual(self.depth(ln), 20, ln[:60])
        n_rated = sum(ln.startswith("Brt") for ln in txt.splitlines())
        self.assertEqual(lines[0].count("abs(V(evo_rt"), n_rated)    # every rated voltage is still in the maximum
        self.assertEqual(lines[1].count("abs("), n_rated)


class CshuntTest(unittest.TestCase):
    """Floating capacitor islands (a flying capacitor and the middle nodes of its transmission gates, tied to the
    rest only through 1 GOhm off-switches and bleeds) left LTspice with a singular matrix at pzn in every SSHC run
    of the inductorless class; 1 fF from every node to ground (cshunt) fixed it on Panda (diag-sshc5)."""

    def test_inductorless_arena_adds_cshunt(self):
        from piezo_synth.core_library import sshc_multi
        a = evo_arena.arena("yue2024_caps")
        txt = evo_netlist.build_arena_netlist(sshc_multi(4, a.cp_f), a, 3.0)
        self.assertIn(".options reltol=1e-4 cshunt=1e-15", txt.splitlines())

    def test_other_arenas_keep_their_netlists(self):
        from piezo_synth.evo_humans import sshi
        for name in ("yue2024_sshi", "yue2024_wide"):
            a = evo_arena.arena(name)
            txt = evo_netlist.build_arena_netlist(sshi(a, 120e-6), a, 3.0)
            self.assertNotIn("cshunt", txt)
            self.assertIn(".options reltol=1e-4", txt.splitlines())
