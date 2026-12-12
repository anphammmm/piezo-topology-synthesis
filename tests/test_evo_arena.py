import math
import unittest

from piezo_synth import evo_arena


class ArenaTest(unittest.TestCase):
    def test_yue2024_numbers(self):
        a = evo_arena.arena("yue2024_sshi")
        self.assertEqual((a.cp_f, a.freq_hz, a.voc_v), (40e-9, 230.0, 2.0))
        self.assertEqual(a.limits.l_total_h, 120e-6)
        self.assertEqual(a.targets["p_sshi_w"], {27e-6: 124.9e-6, 56e-6: 192e-6, 120e-6: 272.5e-6})
        self.assertAlmostEqual(a.targets["p_fbr_w"], 36.9e-6)
        self.assertAlmostEqual(a.targets["flip_eff"], 0.82)
        self.assertAlmostEqual(a.targets["p_system_w"], 307e-9)
        self.assertEqual(a.vrect_range, (0.3, 5.0))
        self.assertEqual(a.v_rating, 5.0)

    def test_fbr_star_matches_paper_fbr(self):
        a = evo_arena.arena("yue2024_sshi")
        self.assertAlmostEqual(evo_arena.p_fbr_star(a), 36.8e-6, delta=0.1e-6)

    def test_piezo_open_circuit_amplitude_is_voc(self):
        a = evo_arena.arena("yue2024_sshi")
        p = evo_arena.piezo_params(a)
        w = 2 * math.pi * a.freq_hz
        z = complex(p.c, w * p.m - (p.k + p.alpha ** 2 / a.cp_f) / w)
        self.assertAlmostEqual(p.alpha * abs(p.force_amp / z) / (w * a.cp_f), a.voc_v, places=6)

    def test_coupling_definition(self):
        a = evo_arena.arena("yue2024_sshi")
        p = evo_arena.piezo_params(a)
        self.assertAlmostEqual(p.alpha ** 2 / (p.k * a.cp_f + p.alpha ** 2), a.k2, places=9)
        self.assertAlmostEqual(math.sqrt(p.k * p.m) / p.c, a.qm, places=6)

    def test_with_tech_changes_only_named_fields(self):
        a = evo_arena.arena("yue2024_sshi")
        b = evo_arena.with_tech(a, ron_ohm=3.0, k2=0.08)
        self.assertEqual((b.tech.ron_ohm, b.k2), (3.0, 0.08))
        self.assertEqual(b.tech.l_q, a.tech.l_q)
        self.assertEqual(a.tech.ron_ohm, 2.0)

    def test_human_limits(self):
        a = evo_arena.arena("yue2024_sshi")
        self.assertIs(a.limits, a.human_limits["sshi"])
        self.assertEqual(a.limits.n_switch, 2)


if __name__ == "__main__":
    unittest.main()
