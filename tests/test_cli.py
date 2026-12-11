import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


def run(*args, env=None):
    return subprocess.run([sys.executable, "-m", *args], capture_output=True, text=True, timeout=120, env=env)


class CLITest(unittest.TestCase):
    def test_cli_fake_run(self):
        with tempfile.TemporaryDirectory() as d:
            p = run("piezo_synth.run", "--fake", "--out", str(Path(d) / "r"))
            self.assertEqual(p.returncode, 0, p.stderr[-2000:])
            self.assertTrue((Path(d) / "r" / "report.md").exists())
            self.assertIn("[model", p.stdout)
            self.assertIn("[sim", p.stdout)
            self.assertIn("free disk", p.stdout)

    def test_cli_run_with_scratch_leaves_one_archive_not_thousands_of_files(self):
        import os
        import tarfile
        with tempfile.TemporaryDirectory() as d:
            scratch = Path(d) / "scratch"
            scratch.mkdir()
            env = dict(os.environ, PIEZO_SIM_SCRATCH=str(scratch))
            p = run("piezo_synth.run", "--fake", "--out", str(Path(d) / "r"), env=env)
            self.assertEqual(p.returncode, 0, p.stderr[-2000:])
            self.assertFalse((Path(d) / "r" / "sims").exists())
            with tarfile.open(Path(d) / "r" / "sims.tar.gz") as t:
                self.assertTrue(any(n.endswith("circuit.net") for n in t.getnames()))
            self.assertTrue((Path(d) / "r" / "sims_index.txt").exists())
            self.assertEqual(list(scratch.iterdir()), [])

    def test_cli_fake_smoke_and_reproduce(self):
        with tempfile.TemporaryDirectory() as d:
            p = run("piezo_synth.run", "--fake", "--smoke", "--out", str(Path(d) / "s"))
            self.assertEqual(p.returncode, 0, p.stderr[-2000:])
            s = json.loads((Path(d) / "s" / "summary.json").read_text())
            self.assertEqual(s["stop_reason"], "smoke")
            self.assertIn("[screen", p.stdout)
            scr = json.loads((Path(d) / "s" / "smoke_screen.json").read_text())
            self.assertEqual(sorted(scr), ["reference", "witness"])
            circ = Path(d) / "s" / "candidates" / "c0001" / "circuit.json"
            p = run("piezo_synth.reproduce", str(circ), "--out", str(Path(d) / "rep"), "--conditions", "S1,H2",
                    "--fake", "--waveforms")
            self.assertEqual(p.returncode, 0, p.stderr[-2000:])
            self.assertIn("H2", p.stdout)
            rep = json.loads((Path(d) / "rep" / "reproduce.json").read_text())
            self.assertEqual(sorted(rep["conditions"]), ["H2", "S1"])

    def test_run_meta_records_controller(self):
        with tempfile.TemporaryDirectory() as d:
            p = run("piezo_synth.run", "--fake", "--smoke", "--controller", "uvlo", "--out", str(Path(d) / "u"))
            self.assertEqual(p.returncode, 0, p.stderr[-2000:])
            meta = json.loads((Path(d) / "u" / "run_meta.json").read_text())
            self.assertEqual(meta["controller"], "uvlo")
            p = run("piezo_synth.run", "--fake", "--smoke", "--out", str(Path(d) / "i"))
            meta = json.loads((Path(d) / "i" / "run_meta.json").read_text())
            self.assertEqual(meta["controller"], "ideal")

    def test_run_meta_prompt_and_uses_model(self):
        from piezo_synth.prompts import PROMPT_VERSION
        with tempfile.TemporaryDirectory() as d:
            m = lambda n: json.loads((Path(d) / n / "run_meta.json").read_text())
            run("piezo_synth.run", "--fake", "--smoke", "--out", str(Path(d) / "i"))
            run("piezo_synth.run", "--fake", "--smoke", "--controller", "uvlo", "--out", str(Path(d) / "u"))
            run("piezo_synth.run", "--fake", "--smoke", "--baseline", "template", "--out", str(Path(d) / "t"))
            self.assertEqual(m("i")["prompt"], PROMPT_VERSION)
            self.assertEqual(m("u")["prompt"], PROMPT_VERSION + "+uvlo")
            self.assertIs(m("i")["uses_model"], True)
            self.assertIs(m("u")["uses_model"], True)
            self.assertIs(m("t")["uses_model"], False)


class ReproduceOptionsTest(unittest.TestCase):
    def _circ(self, d):
        from piezo_synth.circuit import to_dict
        from piezo_synth.netlist import witness_circuit
        p = Path(d) / "c.json"
        p.write_text(json.dumps(to_dict(witness_circuit())))
        return p

    def test_reproduce_tstop_moves_windows(self):
        with tempfile.TemporaryDirectory() as d:
            p = run("piezo_synth.reproduce", str(self._circ(d)), "--out", str(Path(d) / "r"), "--conditions", "S1",
                    "--fake", "--tstop", "3", "--maxstep", "5e-6", "--spec", "P1")
            self.assertEqual(p.returncode, 0, p.stderr[-2000:])
            nets = list((Path(d) / "r").rglob("circuit.net"))
            self.assertTrue(nets)
            t = nets[0].read_text()
            self.assertIn(".tran 0 3 0 5e-06", t)
            self.assertIn("FROM=2.9 TO=3", t)
            self.assertIn("FROM=2.8 TO=2.9", t)

    def test_reproduce_mc_writes_robust_json(self):
        with tempfile.TemporaryDirectory() as d:
            p = run("piezo_synth.reproduce", str(self._circ(d)), "--out", str(Path(d) / "r"), "--conditions", "S1",
                    "--fake", "--mc", "4", "--spec", "P1")
            self.assertEqual(p.returncode, 0, p.stderr[-2000:])
            r = json.loads((Path(d) / "r" / "robust.json").read_text())
            self.assertEqual(r["n"], 4)
            self.assertEqual(len(r["pass_all_ci"]), 2)


if __name__ == "__main__":
    unittest.main()


class FindRawTest(unittest.TestCase):
    def test_finds_raw_in_subfolder_and_skips_op_raw(self):
        from piezo_synth.reproduce import find_raw
        with tempfile.TemporaryDirectory() as d:
            sub = Path(d) / "work" / "deep"
            sub.mkdir(parents=True)
            (Path(d) / "circuit.op.raw").write_bytes(b"x")
            (sub / "circuit.raw").write_bytes(b"x")
            self.assertEqual(Path(find_raw(d)).name, "circuit.raw")

    def test_none_when_missing(self):
        from piezo_synth.reproduce import find_raw
        with tempfile.TemporaryDirectory() as d:
            self.assertIsNone(find_raw(d))
            self.assertIsNone(find_raw(Path(d) / "absent"))


class ScreenSignWarningTest(unittest.TestCase):
    def test_leakage_on_one_condition_is_not_a_sign_error(self):
        from piezo_synth.run import screen_sign_suspect
        ok = {"reference": {"p_net": {"S2": 2.1e-5, "S4": -8.9e-8, "S6": 1.4e-5}},
              "witness": {"p_net": {"S2": 5.4e-5, "S4": 3.1e-5, "S6": 5.1e-5}}}
        self.assertFalse(screen_sign_suspect(ok))
        flipped = {"reference": {"p_net": {"S2": -2.1e-5, "S4": -1e-8, "S6": -1.4e-5}},
                   "witness": {"p_net": {"S2": -5.4e-5, "S4": -3.1e-5, "S6": -5.1e-5}}}
        self.assertTrue(screen_sign_suspect(flipped))
        witness_neg = {"reference": ok["reference"], "witness": {"p_net": {"S2": 5e-5, "S4": -1e-6, "S6": 5e-5}}}
        self.assertTrue(screen_sign_suspect(witness_neg))


class LLMEndpointCLITest(unittest.TestCase):
    def test_run_meta_records_the_model(self):
        with tempfile.TemporaryDirectory() as d:
            p = run("piezo_synth.run", "--fake", "--out", str(Path(d) / "r"))
            self.assertEqual(p.returncode, 0, p.stderr[-2000:])
            meta = json.loads((Path(d) / "r" / "run_meta.json").read_text())
            self.assertEqual(meta["llm_model"], "google/gemma-4-31b")

    def test_missing_endpoint_file_stops_before_any_simulation(self):
        with tempfile.TemporaryDirectory() as d:
            p = run("piezo_synth.run", "--out", str(Path(d) / "r"), "--llm-endpoint", str(Path(d) / "none.json"))
            self.assertNotEqual(p.returncode, 0)
            self.assertIn("panda_llm_server", p.stderr + p.stdout)
            self.assertFalse((Path(d) / "r" / "sim_cache.jsonl").exists())


class ClaudeCLITest(unittest.TestCase):
    def test_missing_key_file_stops_before_any_simulation(self):
        with tempfile.TemporaryDirectory() as d:
            p = run("piezo_synth.run", "--out", str(Path(d) / "r"), "--claude", "claude-opus-5-5",
                    "--claude-key", str(Path(d) / "none"))
            self.assertNotEqual(p.returncode, 0)
            self.assertIn("API key", p.stderr + p.stdout)
            self.assertFalse((Path(d) / "r" / "sim_cache.jsonl").exists())

    def test_fake_run_records_claude_model_and_cost(self):
        with tempfile.TemporaryDirectory() as d:
            key = Path(d) / "k"
            key.write_text("sk-ant-test\n")
            p = run("piezo_synth.run", "--fake", "--out", str(Path(d) / "r"), "--claude", "claude-opus-5-5",
                    "--claude-key", str(key), "--claude-effort", "high", "--cost-cap", "5")
            self.assertEqual(p.returncode, 0, p.stderr[-2000:])
            meta = json.loads((Path(d) / "r" / "run_meta.json").read_text())
            self.assertEqual(meta["llm_model"], "claude-opus-5-5")
            self.assertEqual(meta["llm_effort"], "high")
            cost = json.loads((Path(d) / "r" / "llm_cost.json").read_text())
            self.assertEqual(cost["model"], "claude-opus-5-5")
            self.assertEqual(cost["spent_usd"], 0.0)       # --fake never calls the API
            self.assertNotIn("sk-ant-test", (Path(d) / "r" / "run_meta.json").read_text())


class ClassicBaselineCLITest(unittest.TestCase):
    def test_sa_ga_uct_run_without_model(self):
        with tempfile.TemporaryDirectory() as d:
            cfg = Path(d) / "c.json"
            cfg.write_text(json.dumps({"max_sims": 60, "max_rounds": 4, "stagnation": 99, "mc_samples": 0,
                                       "size_budget": 8, "size_lambda": 4}))
            for b in ("sa", "ga", "uct"):
                out = Path(d) / b
                p = run("piezo_synth.run", "--fake", "--baseline", b, "--config", str(cfg), "--out", str(out))
                self.assertEqual(p.returncode, 0, p.stderr[-2000:])
                meta = json.loads((out / "run_meta.json").read_text())
                self.assertIs(meta["uses_model"], False)
                self.assertIsNone(meta["llm_model"])
                self.assertEqual(meta["baseline"], b)
                self.assertTrue((out / "outcome.json").exists())
                t = json.loads((out / "timing.json").read_text())
                self.assertEqual((t["prompt_tokens"], t["completion_tokens"]), (0, 0))   # asks are counted, no tokens
