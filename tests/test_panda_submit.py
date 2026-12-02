import json
import sys
import tempfile
import types
import unittest
from pathlib import Path

from tools import panda_submit


class FakeGpu(types.ModuleType):
    def __init__(self):
        super().__init__("gpu")
        self.calls, self.logged = [], []

    def run(self, cmd, **kw):
        self.calls.append((cmd, kw))
        return "piezo-smoke-abc12"

    def log(self, name):
        self.logged.append(name)


class PandaSubmitTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.work = Path(self.tmp.name) / "work"
        self.repo = self.work / "hpham" / "piezo-topology-synthesis"
        self.repo.mkdir(parents=True)
        self.gpu = FakeGpu()
        sys.modules["gpu"] = self.gpu

    def tearDown(self):
        sys.modules.pop("gpu", None)
        self.tmp.cleanup()

    def submit(self, *args):
        return panda_submit.main(["--work-root", str(self.work), "--cwd", str(self.repo),
                                  "--image", "registry/ns/ltspice-cpu:latest", *args])

    def test_submits_cpu_job_in_repo_folder_with_tee(self):
        rc = self.submit("--name", "piezo-smoke", "--", "python3 -u -m piezo_synth.run --smoke --out runs/smoke")
        self.assertEqual(rc, 0)
        cmd, kw = self.gpu.calls[0]
        self.assertEqual(kw["gpus"], 0)
        self.assertEqual(kw["subdir"], "hpham/piezo-topology-synthesis")
        self.assertEqual(kw["image"], "registry/ns/ltspice-cpu:latest")
        self.assertEqual((kw["cpus"], kw["memory"], kw["name"]), (8, "16Gi", "piezo-smoke"))
        self.assertTrue(cmd.startswith("bash -o pipefail -c '"))
        self.assertIn("2>&1 | tee runs/logs/piezo-smoke.log", cmd)
        self.assertEqual(self.gpu.logged, [])
        rec = json.loads((self.repo / "runs" / "jobs.jsonl").read_text().splitlines()[-1])
        self.assertEqual(rec["job"], "piezo-smoke-abc12")
        self.assertTrue((self.repo / "runs" / "logs").is_dir())

    def test_jobs_get_scratch_disk_for_simulation_folders(self):
        """Millions of simulation files on /work stop every job from starting (the node walks the volume)."""
        self.submit("--name", "piezo-smoke", "--", "python3 -u -m piezo_synth.run --smoke --out runs/smoke")
        cmd, kw = self.gpu.calls[0]
        self.assertEqual(kw["scratch"], "10Gi")   # the team shares 100Gi of scratch: at most 10 such jobs at once
        self.assertTrue(cmd.startswith("bash -o pipefail -c 'export PIEZO_SIM_SCRATCH=/scratch; python3"))

    def test_scratch_can_be_switched_off(self):
        self.submit("--name", "x", "--scratch", "0", "--", "echo hi")
        cmd, kw = self.gpu.calls[0]
        self.assertNotIn("scratch", kw)
        self.assertNotIn("PIEZO_SIM_SCRATCH", cmd)

    def test_follow_calls_log(self):
        self.submit("--name", "x", "--follow", "--", "echo hi")
        self.assertEqual(self.gpu.logged, ["piezo-smoke-abc12"])

    def test_refuses_single_quotes_and_paths_outside_work(self):
        with self.assertRaises(SystemExit):
            self.submit("--name", "x", "--", "echo 'quoted'")
        with self.assertRaises(SystemExit):
            panda_submit.main(["--work-root", str(self.work), "--cwd", self.tmp.name, "--image", "i",
                               "--name", "x", "--", "echo hi"])
        self.assertEqual(self.gpu.calls, [])


if __name__ == "__main__":
    unittest.main()


class PandaCampaignTest(PandaSubmitTest):
    def test_campaign_default_excludes_hinted(self):
        """runs/exp used the original prompt for every variant, so hinted would duplicate runs/exp/full."""
        from tools import panda_campaign
        panda_campaign.main(["--work-root", str(self.work), "--cwd", str(self.repo), "--image", "img",
                             "--seeds", "1"])
        names = [kw["name"] for _, kw in self.gpu.calls]
        self.assertIn("piezo-full", names)
        self.assertNotIn("piezo-hinted", names)
        self.assertNotIn("piezo-template", names)
        self.assertEqual(len(names), 8)

    def test_campaign_submits_one_job_per_chosen_variant(self):
        from tools import panda_campaign
        rc = panda_campaign.main(["--work-root", str(self.work), "--cwd", str(self.repo), "--image", "img",
                                  "--seeds", "1,2", "--variants", "full,random"])
        self.assertEqual(rc, 0)
        names = [kw["name"] for _, kw in self.gpu.calls]
        self.assertEqual(names, ["piezo-full", "piezo-random"])
        self.assertIn("--baseline random", self.gpu.calls[1][0])
        self.assertTrue((self.repo / "runs" / "exp" / "full.json").exists())
        self.assertEqual(self.gpu.calls[0][1]["timeout"], 12 * 3600)

    def test_bench_extra_variant_gets_its_own_job_names(self):
        from tools import panda_campaign
        rc = panda_campaign.main(["--work-root", str(self.work), "--cwd", str(self.repo), "--image", "img",
                                  "--bench", "--variants", "hinted", "--specs", "P1,P3", "--seeds", "1"])
        self.assertEqual(rc, 0)
        self.assertEqual([kw["name"] for _, kw in self.gpu.calls],
                         ["piezo-bench2-p1-hinted", "piezo-bench2-p3-hinted"])
        cmd = self.gpu.calls[0][0]
        self.assertIn("runs/bench2/P1/hinted/seed1", cmd)
        self.assertNotIn("/full/", cmd)
        self.assertTrue((self.repo / "runs" / "bench2" / "hinted.json").exists())

    def test_bench3_submits_all_jobs(self):
        from tools import panda_campaign
        rc = panda_campaign.main(["--work-root", str(self.work), "--cwd", str(self.repo), "--image", "img", "--bench3"])
        self.assertEqual(rc, 0)
        names = [kw["name"] for _, kw in self.gpu.calls]
        self.assertEqual(len(names), 14)
        for n in ("piezo-bench3-p6", "piezo-bench3-abl-p4-a", "piezo-bench3-abl-p4-b", "piezo-bench3-uvlo-p1"):
            self.assertIn(n, names)
        self.assertTrue(all(kw["timeout"] == 36 * 3600 for _, kw in self.gpu.calls))
        self.assertTrue((self.repo / "runs" / "bench3" / "no_screen.json").exists())

    def test_bench3_classic_wave(self):
        from tools import panda_campaign
        rc = panda_campaign.main(["--work-root", str(self.work), "--cwd", str(self.repo), "--image", "img",
                                  "--bench3", "--bench3-part", "classic"])
        self.assertEqual(rc, 0)
        names = [kw["name"] for _, kw in self.gpu.calls]
        self.assertEqual(names, [f"piezo-bench3-classic-p{k}" for k in range(1, 7)])
        self.assertTrue(all(kw["timeout"] == 36 * 3600 for _, kw in self.gpu.calls))
        cmd = self.gpu.calls[0][0]
        for arm in ("sa", "ga", "uct"):
            self.assertIn(f"runs/bench3/P1/{arm}/seed1", cmd)
            self.assertIn(f"--baseline {arm}", cmd)
            self.assertTrue((self.repo / "runs" / "bench3" / f"{arm}.json").exists())
        self.assertIn("runs/bench3/P1/uct/seed10", cmd)

    def test_bench3_part_waves(self):
        from tools import panda_campaign
        for part, n in (("main", 6), ("ablation", 6), ("uvlo", 2)):
            self.gpu.calls.clear()
            rc = panda_campaign.main(["--work-root", str(self.work), "--cwd", str(self.repo), "--image", "img",
                                      "--bench3", "--bench3-part", part])
            self.assertEqual(rc, 0)
            names = [kw["name"] for _, kw in self.gpu.calls]
            self.assertEqual(len(names), n, part)
            self.assertTrue(all(kw["timeout"] == 36 * 3600 for _, kw in self.gpu.calls))

    def test_bench_submits_one_job_per_spec(self):
        from tools import panda_campaign
        rc = panda_campaign.main(["--work-root", str(self.work), "--cwd", str(self.repo), "--image", "img",
                                  "--bench", "--specs", "P2,P3", "--seeds", "1"])
        self.assertEqual(rc, 0)
        self.assertEqual([kw["name"] for _, kw in self.gpu.calls], ["piezo-bench2-p2", "piezo-bench2-p3"])
        cmd = self.gpu.calls[0][0]
        for v in ("full", "no_screen", "no_diag", "hinted", "random"):
            self.assertIn(f"runs/bench2/P2/{v}/seed1", cmd)
        self.assertNotIn("coord", cmd)
        self.assertNotIn("--spec P3", cmd)
        self.assertTrue((self.repo / "runs" / "bench2" / "random.json").exists())
        hinted = json.loads((self.repo / "runs" / "bench2" / "hinted.json").read_text())
        self.assertIs(hinted["hinted_prompt"], True)
