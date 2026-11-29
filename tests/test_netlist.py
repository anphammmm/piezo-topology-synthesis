import unittest

from piezo_synth import spec
from piezo_synth.circuit import parse_circuit, validate
from piezo_synth.netlist import (MEAS_NAMES, build_netlist, reference_circuit, sync_timing,
                                 witness_circuit)
from tests.test_circuit import EXAMPLE, rename


class NetlistTest(unittest.TestCase):
    def test_reference_and_witness_are_valid(self):
        self.assertEqual(validate(reference_circuit()), [])
        self.assertEqual(validate(witness_circuit()), [])

    def test_reference_netlist_has_bench_and_meas(self):
        n = build_netlist(reference_circuit(), spec.condition("S1"))
        for s in ["Ipz pzn pzp SINE(0 5e-05 100)", "Cpz pzp pzn 2.5e-08", "Rpz pzp pzn 2e+07",
                  "RL out 0 330000", ".temp 27", ".tran 0 0.8 0 2e-06",
                  ".meas TRAN tup FIND time WHEN V(out)=1.8 RISE=1", ".model DSCH", ".save V(out)",
                  ".meas TRAN pload AVG V(out)*V(out)/330000 FROM=0.7 TO=0.8", ".end"]:
            self.assertIn(s, n)
        for m in MEAS_NAMES:
            self.assertIn(f".meas TRAN {m} ", n)
        self.assertNotIn("Ictl", n)

    def test_inductor_gets_series_resistance(self):
        self.assertIn("Rser=25.5", build_netlist(witness_circuit(), spec.condition("S1")))

    def test_sync_source_and_sink(self):
        n = build_netlist(witness_circuit(), spec.condition("S5"))
        self.assertIn("Ictl1 out 0 5e-07", n)
        self.assertIn("VG1 G1_g 0 PULSE(0 1 0 100n 100n 3.4e-05 0.00625)", n)
        self.assertRegex(n, r"\nS1 \S+ \S+ G1_g 0 SWI\n")

    def test_sync_timing(self):
        t0, per = sync_timing(1e-5, 0.0, "pos", 100)
        self.assertAlmostEqual(t0, 0.005)
        self.assertAlmostEqual(per, 0.01)
        t0, per = sync_timing(1e-5, -0.1, "both", 100)
        self.assertAlmostEqual(per, 0.005)
        self.assertAlmostEqual(t0, 0.004)          # -1 ms wrapped into [0, 5 ms)
        self.assertAlmostEqual(sync_timing(1e-5, 0.1, "neg", 100)[0], 0.001)

    def test_bleed_on_internal_and_piezo_nodes(self):
        n = build_netlist(witness_circuit(), spec.condition("S1"))
        self.assertIn("Rbleed_n1 n1 0 1G", n)
        self.assertNotIn("Rbleed_out", n)
        self.assertIn("Rbleed_pzp pzp 0 1G", n)
        self.assertIn("Rbleed_pzn pzn 0 1G", n)

    def test_renamed_circuits_same_netlist(self):
        a = parse_circuit(EXAMPLE)
        b = parse_circuit(rename(EXAMPLE, {"n1": "mid", "D1": "Dx", "G1": "Gq"}))
        c = spec.condition("S2")
        self.assertEqual(build_netlist(a, c), build_netlist(b, c))

    def test_save_all_and_temperature(self):
        n = build_netlist(reference_circuit(), spec.condition("H3"), save_all=True)
        self.assertNotIn(".save", n)
        self.assertIn(".temp -20", n)


if __name__ == "__main__":
    unittest.main()


class DiodeTemperatureTest(unittest.TestCase):
    def test_schottky_has_schottky_temperature_parameters(self):
        from piezo_synth.netlist import MODELS_TEXT
        line = next(l for l in MODELS_TEXT.splitlines() if l.startswith(".model DSCH"))
        self.assertIn("EG=0.69", line)
        self.assertIn("XTI=2", line)


GOLDEN_IDEAL_S1 = '* witness: p-SSHI + bridge + zener clamp | condition S1\nIpz pzn pzp SINE(0 5e-05 100)\nCpz pzp pzn 2.5e-08\nRpz pzp pzn 2e+07\nRL out 0 330000\nIctl1 out 0 5e-07\nC1 0 out 2.2e-06\nD1 0 pzn DSCH\nD2 0 pzp DSCH\nD3 pzn out DSCH\nD4 pzp out DSCH\nD5 0 out DZ33\nL1 n1 pzp 0.0047 Rser=25.5\nS1 n1 pzn G1_g 0 SWI\nVG1 G1_g 0 PULSE(0 1 0 100n 100n 3.4e-05 0.005)\nRbleed_pzp pzp 0 1G\nRbleed_pzn pzn 0 1G\nRbleed_n1 n1 0 1G\n.model DSCH D(Is=5e-8 Rs=1 N=1.05 Cjo=10p BV=30 IBV=1u EG=0.69 XTI=2)\n.model DSI D(Is=2.5n Rs=0.6 N=1.75 Cjo=4p BV=75 IBV=1u)\n.model DZ33 D(Is=1e-12 Rs=5 N=1.5 BV=3.3 IBV=1u)\n.model SWI SW(Ron=2 Roff=1G Vt=0.5 Vh=0)\n.temp 27\n.tran 0 0.8 0 2e-06\n.save V(out) V(pzp) V(pzn) I(Ipz)\n.meas TRAN vavg AVG V(out) FROM=0.7 TO=0.8\n.meas TRAN vavg_prev AVG V(out) FROM=0.6 TO=0.7\n.meas TRAN vpp PP V(out) FROM=0.7 TO=0.8\n.meas TRAN vmax MAX V(out) FROM=0 TO=0.8\n.meas TRAN tup FIND time WHEN V(out)=1.8 RISE=1\n.meas TRAN pload AVG V(out)*V(out)/330000 FROM=0.7 TO=0.8\n.meas TRAN pext AVG V(pzp,pzn)*I(Ipz) FROM=0.7 TO=0.8\n.end\n'


class ControllerModelTest(unittest.TestCase):
    def test_ideal_controller_netlist_unchanged(self):
        self.assertEqual(build_netlist(witness_circuit(), spec.condition("S1")), GOLDEN_IDEAL_S1)

    def test_uvlo_netlist(self):
        cond = spec.condition("S1")
        ideal = build_netlist(witness_circuit(), cond)
        with spec.using_controller("uvlo"):
            n = build_netlist(witness_circuit(), cond)
        self.assertEqual(spec.CONTROLLER["name"], "ideal")
        self.assertIn("VG1 G1_p 0 PULSE(", n)
        self.assertIn("BG1 G1_g 0 V=V(G1_p)*(V(out)>1)", n)
        self.assertIn("Bctl1 out 0 I=", n)
        self.assertNotIn("Ictl", n)

        def t0(text):
            line = next(l for l in text.splitlines() if l.startswith("VG1 "))
            return float(line.split("PULSE(")[1].split()[2])
        self.assertAlmostEqual(t0(n) - t0(ideal), 0.02 / cond.freq, places=9)

    def test_uvlo_without_sync_adds_nothing(self):
        with spec.using_controller("uvlo"):
            n = build_netlist(reference_circuit(), spec.condition("S1"))
        self.assertFalse([l for l in n.splitlines() if l.startswith("B")])
        self.assertNotIn("Ictl", n)
        self.assertNotIn("Bctl", n)


class ModelsTextTest(unittest.TestCase):
    def test_models_text_scales_bv_and_is(self):
        from piezo_synth.netlist import models_text
        t = models_text({"zener_bv_scale": 1.03, "is_scale": 2.0})
        self.assertIn("BV=3.399", t)
        self.assertIn(".model DSCH D(Is=1e-07", t)

    def test_models_text_none_is_default(self):
        from piezo_synth.netlist import MODELS_TEXT, models_text
        self.assertEqual(models_text(None), MODELS_TEXT)
