import json
import sys
import tempfile
import types
import unittest
from pathlib import Path

from tools import panda_llm_server as srv


class FakeGpu(types.ModuleType):
    def __init__(self):
        super().__init__("gpu")
        self.calls, self.venvs = [], []

    def run(self, cmd, **kw):
        self.calls.append((cmd, kw))
        return f"{kw.get('name', 'run')}-abc12"

    def venv(self, *packages, **kw):
        self.venvs.append((packages, kw))
        return "/work/.venvs/vllm"


class PandaLLMServerTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.work = Path(self.tmp.name) / "work"
        self.repo = self.work / "me" / "repo"
        self.repo.mkdir(parents=True)
        self.gpu = FakeGpu()
        sys.modules["gpu"] = self.gpu

    def tearDown(self):
        sys.modules.pop("gpu", None)
        self.tmp.cleanup()

    def main(self, *args):
        return srv.main(["--work-root", str(self.work), "--cwd", str(self.repo), *args])

    def test_server_job_takes_the_gpu_with_scratch_and_the_vllm_venv(self):
        self.assertEqual(self.main(), 0)
        cmd, kw = self.gpu.calls[0]
        self.assertEqual(cmd, "bash -o pipefail -c 'bash runs/llm/serve.sh 2>&1 | tee runs/logs/piezo-llm.log'")
        self.assertEqual((kw["gpus"], kw["scratch"], kw["venv"], kw["subdir"]), (1, "40Gi", "vllm", "me/repo"))
        self.assertNotIn("image", kw)                   # a venv runs on the image it was built on
        self.assertEqual(kw["name"], "piezo-llm")
        rec = json.loads((self.repo / "runs" / "jobs.jsonl").read_text().splitlines()[-1])
        self.assertEqual(rec["job"], "piezo-llm-abc12")

    def test_default_is_qwen38_fp8_with_its_reasoning_parser(self):
        self.main()
        s = (self.repo / "runs" / "llm" / "serve.sh").read_text()
        self.assertIn('repo_id="Qwen/Qwen3.8-27B-FP8"', s)
        self.assertIn('local_dir="/scratch/model"', s)
        self.assertIn("--served-model-name Qwen3.8-27B-FP8", s)
        self.assertIn("--reasoning-parser qwen3", s)     # thinking kept out of the answer text
        self.assertIn('"reasoning": "template"', s)      # enable_thinking switches it per request
        self.assertIn("--max-model-len 65536", s)
        self.assertIn("runs/llm/endpoint.json", s)
        self.assertIn("trap", s)                        # the endpoint file goes away when the server stops
        self.assertNotIn("@", s)                        # every placeholder filled

    def test_gpt_oss_gets_effort_more_scratch_and_no_parser(self):
        self.main("--model", "openai/gpt-oss-120b")
        s = (self.repo / "runs" / "llm" / "serve.sh").read_text()
        self.assertIn('"reasoning": "effort"', s)
        self.assertIn('"original/*"', s)               # gpt-oss also ships its weights in other formats
        self.assertNotIn("--reasoning-parser", s)
        self.assertEqual(self.gpu.calls[0][1]["scratch"], "72Gi")

    def test_image_instead_of_venv(self):
        self.main("--image", "vllm-cuda")
        _, kw = self.gpu.calls[0]
        self.assertEqual(kw["image"], "vllm-cuda")
        self.assertNotIn("venv", kw)

    def test_build_venv_only_builds(self):
        self.assertEqual(self.main("--build-venv"), 0)
        self.assertEqual(self.gpu.calls, [])
        packages, kw = self.gpu.venvs[0]
        self.assertEqual((packages, kw["name"]), (("vllm",), "vllm"))

    def test_refuses_a_second_server_while_an_endpoint_file_exists(self):
        (self.repo / "runs" / "llm").mkdir(parents=True)
        (self.repo / "runs" / "llm" / "endpoint.json").write_text("{}")
        with self.assertRaises(SystemExit):
            self.main()
        self.assertEqual(self.gpu.calls, [])

    def test_probe_checks_job_to_job_connection_without_the_gpu(self):
        self.assertEqual(self.main("--probe", "--client-image", "registry/ns/ltspice-cpu:latest"), 0)
        (c1, k1), (c2, k2) = self.gpu.calls
        self.assertEqual((k1["gpus"], k2["gpus"]), (0, 0))
        self.assertIn("'bash runs/llm/probe.sh server 2>&1 | tee runs/logs/piezo-probe-server.log'", c1)
        self.assertIn("'bash runs/llm/probe.sh client 2>&1 | tee runs/logs/piezo-probe-client.log'", c2)
        self.assertEqual(k2["image"], "registry/ns/ltspice-cpu:latest")
        s = (self.repo / "runs" / "llm" / "probe.sh").read_text()
        self.assertIn("runs/llm/probe.json", s)
        self.assertIn("PROBE OK", s)


if __name__ == "__main__":
    unittest.main()
