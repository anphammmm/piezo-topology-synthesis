import json
import unittest

from piezo_synth import evo_arena, evo_humans, evo_prompts
from piezo_synth.evo_genome import to_dict

A = evo_arena.arena("yue2024_sshi")
HUMAN = {"g_paper": 7.40, "bar": 6.9, "best": "sshi", "genome": to_dict(evo_humans.sshi(A, 120e-6))}


def text_of(msgs):
    return "\n".join(m["content"] for m in msgs)


def parent(name="p1", g=5.0):
    return {"name": name, "g_net": g, "p_out_w": 2e-4, "p_ctrl_w": 3e-7, "vrect": 4.2,
            "losses": {"e_sw": 0.1, "e_lesr": 0.05}, "diagnosis": "switch loss dominates",
            "genome": to_dict(evo_humans.sshi(A, 56e-6))}


class PromptTest(unittest.TestCase):
    def test_operators(self):
        self.assertEqual(evo_prompts.OPERATORS, ("mutate", "crossover", "invent", "repair", "refine_timing"))

    def test_operator_prompt_has_limits_and_schema(self):
        msgs = evo_prompts.operator_messages("mutate", A, [parent()], "try two flips per half cycle", 4,
                                             [{"name": "old", "g_net": 3.1, "op": "invent"}], HUMAN)
        self.assertEqual(msgs[0]["role"], "system")
        t = text_of(msgs)
        for s in ("120 uH", "2 switches", '"detectors"', '"phases"', '"dur_kind"', '"trigger"', "7.40",
                  "1.10", "exactly 4", "try two flips per half cycle", "switch loss dominates", "5 V"):
            self.assertIn(s, t)
        self.assertIn("HUMAN BASELINE", t)

    def test_prompt_states_duration_units_and_phase_end(self):
        t = text_of(evo_prompts.operator_messages("mutate", A, [parent()], "", 4, [], HUMAN))
        self.assertIn("dur 1.0 is half an LC period", t)
        self.assertIn("runs its whole duration", t)
        self.assertNotIn("ends early", t)
        self.assertIn("ramps up from 0 V", t)
        self.assertIn("ignores pulses shorter than its delay", t)
        self.assertIn("averaged over 1 us", t)
        self.assertIn("parallel resistance 10*sqrt(L/20 pF)", t)
        self.assertIn("active diodes", t)

    def test_prompt_states_the_passive_diode_cap(self):
        # passive diodes are budgeted (ClassLimits.n_pass_diode); the prompt must not call them free
        t = text_of(evo_prompts.operator_messages("mutate", A, [parent()], "", 4, [], HUMAN))
        self.assertIn(f"{A.limits.n_pass_diode} passive diodes (DSCH, DSI, DZ33)", t)
        self.assertNotIn("Passive diodes, resistors and\ndetectors are not capped", t)
        self.assertNotRegex(t, r"[Pp]assive diodes[^.]*not capped")
        self.assertIn("magnitude", t)                      # the rating filter takes |V|
        free = evo_arena.with_tech(A, limits=evo_arena.ClassLimits(
            n_switch=2, n_cap=0, c_flying_f=0.0, l_total_h=1e-4, n_ind=1, n_phase=2, n_pass_diode=1 << 30))
        t = text_of(evo_prompts.operator_messages("mutate", free, [parent()], "", 4, [], HUMAN))
        self.assertNotIn("passive diodes (DSCH", t)

    def test_every_operator_has_its_instruction(self):
        seen = set()
        for op in evo_prompts.OPERATORS:
            t = text_of(evo_prompts.operator_messages(op, A, [parent(), parent("p2")], "", 2, [], HUMAN))
            seen.add(t)
        self.assertEqual(len(seen), len(evo_prompts.OPERATORS))
        with self.assertRaises(ValueError):
            evo_prompts.operator_messages("teleport", A, [], "", 1, [], HUMAN)

    def test_prompts_forbid_named_baselines(self):
        t = text_of(evo_prompts.labhead_messages(A, [parent()], HUMAN, [], 8)).lower()
        self.assertIn("do not name a published circuit", t)

    def test_labhead_includes_notebook(self):
        notes = ["SSHI is rating-limited at 5 V", "DACT bridges cost 4 comparators"]
        t = text_of(evo_prompts.labhead_messages(A, [parent()], HUMAN, notes, 8))
        for n in notes:
            self.assertIn(n, t)
        self.assertIn("8 directions", t)

    def test_schema_shows_diode_direction_with_a_bridge(self):
        # Gemma wired a bridge's lower diodes from the piezo into ground (anode first was not enough)
        t = text_of(evo_prompts.operator_messages("invent", A, [], "", 4, [], HUMAN))
        self.assertIn('["0", "pzp"]', t)
        self.assertIn("conducts from its first node to its second", t)
        self.assertIn("pure delay", t)
        self.assertIn('"hyst"', t)
        # diag7: the human SSHI with 50 mV hysteresis never flips (its detector input stays within a few mV
        # while the active diode conducts, so the comparator never re-arms)
        self.assertIn("latched", t)
        self.assertIn("body diode", t)
        self.assertIn("back-to-back", t)

    def test_port_power_is_shown_and_explained(self):
        p = dict(parent(), port_vs_fbr=0.003, switch_ons_per_cycle=12.0)
        for msgs in (evo_prompts.operator_messages("mutate", A, [p], "", 4, [], HUMAN),
                     evo_prompts.analyst_messages(A, [p], HUMAN)):
            t = text_of(msgs)
            self.assertIn('"port_vs_fbr": 0.003', t)
            self.assertIn("shorted", t)
            self.assertIn('"switch_ons_per_cycle": 12.0', t)
            self.assertIn("chatter", t)

    def test_analyst_lists_entries(self):
        t = text_of(evo_prompts.analyst_messages(A, [parent("a1"), parent("a2", 2.0)], HUMAN))
        self.assertIn("a1", t)
        self.assertIn("a2", t)
        self.assertIn('"diagnoses"', t)

    def test_parse_children_fenced(self):
        g = to_dict(evo_humans.sshi(A, 56e-6))
        text = "thinking...\n```json\n" + json.dumps({"children": [g, g]}) + "\n```\n"
        kids = evo_prompts.parse_children(text)
        self.assertEqual(len(kids), 2)
        self.assertEqual(kids[0]["components"][0]["id"], "D1")
        self.assertEqual(evo_prompts.parse_children("no json here"), [])
        self.assertEqual(len(evo_prompts.parse_children(json.dumps(g))), 1)

    def test_parse_directions(self):
        d = {"hypothesis": "h", "mechanism": "m", "try": "t", "falsify": "f"}
        text = "```json\n" + json.dumps({"directions": [d, d, {"junk": 1}], "notebook": ["n1"]}) + "\n```"
        self.assertEqual(evo_prompts.parse_directions(text), [d, d])
        self.assertEqual(evo_prompts.parse_notebook(text), ["n1"])

    def test_parse_diagnoses(self):
        text = json.dumps({"diagnoses": [{"name": "a1", "diagnosis": "x", "lever": "y"}], "lessons": ["l1"]})
        self.assertEqual(evo_prompts.parse_diagnoses(text)["a1"]["diagnosis"], "x")
        self.assertEqual(evo_prompts.parse_notebook(text, key="lessons"), ["l1"])


if __name__ == "__main__":
    unittest.main()
