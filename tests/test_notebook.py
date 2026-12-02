import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))


class NotebookTest(unittest.TestCase):
    def test_notebook_embeds_sources_exactly(self):
        from build_notebook import build
        with tempfile.TemporaryDirectory() as d:
            build(Path(d) / "nb.ipynb")
            nb = json.loads((Path(d) / "nb.ipynb").read_text(encoding="utf-8"))
        self.assertEqual(nb["nbformat"], 4)
        cells = ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"]
        sources = sorted((ROOT / "piezo_synth").glob("*.py"))
        self.assertGreater(len(sources), 10)
        for f in sources:
            self.assertIn(f"%%writefile piezo_synth/{f.name}\n" + f.read_text(encoding="utf-8"), cells, f.name)
        joined = "\n".join(cells)
        for s in ["--smoke", "progress.json", "run_config.json", "gpus=0", "ltspice-cpu", "read_raw", "report.md", "rm -rf runs/smoke"]:
            self.assertIn(s, joined)
        for c in nb["cells"]:
            if c["cell_type"] == "code":
                self.assertEqual(c["outputs"], [])
                self.assertIsNone(c["execution_count"])

    def test_committed_notebook_is_current(self):
        from build_notebook import build
        with tempfile.TemporaryDirectory() as d:
            build(Path(d) / "nb.ipynb")
            fresh = (Path(d) / "nb.ipynb").read_text(encoding="utf-8")
        self.assertEqual((ROOT / "piezo_synth.ipynb").read_text(encoding="utf-8"), fresh,
                         "run: python tools/build_notebook.py")



class SyncClassicTaskTest(unittest.TestCase):
    def test_classic_task_submits_the_classic_wave_after_stopping_its_own_jobs(self):
        from build_sync_notebook import TASK, TASK_MD
        self.assertIn('TASK == "classic"', TASK)
        self.assertIn('"classic"', TASK_MD)
        for s in ("sa", "ga", "uct", "180", "60"):
            self.assertIn(s, TASK_MD)
        seg = TASK[TASK.index('TASK == "bench3"'):TASK.index('TASK == "audit3"')]
        self.assertIn('"classic" if TASK == "classic"', seg)
        self.assertLess(seg.index("cancel("), seg.index("--bench3-part"))
        compile(TASK, "task", "exec")

    def test_status_counts_the_classic_wave(self):
        from build_sync_notebook import STATUS
        for s in ("classic", "180", '"sa", "ga", "uct"'):
            self.assertIn(s, STATUS)
        compile(STATUS, "status", "exec")

    def test_publish_aggregates_bench3_with_the_classic_comparison(self):
        from build_sync_notebook import PUBLISH
        self.assertIn("runs/bench3", PUBLISH)
        self.assertIn("full:uct,full:sa,full:ga,full:random", PUBLISH)
        self.assertLess(PUBLISH.index("runs/bench2"), PUBLISH.index("runs/bench3"))   # bench3 tables written last
        compile(PUBLISH, "publish", "exec")


if __name__ == "__main__":
    unittest.main()


class SyncNotebookTest(unittest.TestCase):
    def test_sync_notebook_current_and_valid(self):
        from build_sync_notebook import build
        with tempfile.TemporaryDirectory() as d:
            build(Path(d) / "s.ipynb")
            fresh = (Path(d) / "s.ipynb").read_text(encoding="utf-8")
        self.assertEqual((ROOT / "panda_sync.ipynb").read_text(encoding="utf-8"), fresh,
                         "run: python tools/build_sync_notebook.py")
        nb = json.loads(fresh)
        code = ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"]
        for src in code:
            compile(src, "cell", "exec")
        joined = "\n".join(code)
        for s in ("GIT_ASKPASS", "pull", "--ff-only", "panda_submit", "panda_campaign", "publish_results.py",
                  "runs/paper_generated", 'TASK = "smoke"'):
            self.assertIn(s, joined)
        self.assertNotIn("print(TOKEN", joined)


class SyncReloadTest(unittest.TestCase):
    """Cell 1 must drop every cached piezo_synth/tools module: reloading only a few kept an old
    piezo_synth.spec in the kernel, and the new panda_campaign failed on spec.SPECS."""

    def test_setup_cell_purges_all_package_modules(self):
        import sys
        import types
        from build_sync_notebook import SETUP
        start = SETUP.index("# drop every cached module")
        end = SETUP.index("from gpu import")
        snippet = SETUP[start:end]
        stale = types.ModuleType("piezo_synth.spec")
        sys.modules["piezo_synth.zz_stale"] = stale
        sys.modules["tools.zz_stale"] = stale
        saved = dict(sys.modules)
        try:
            exec(snippet.split("import piezo_synth")[0], {"sys": sys})
            self.assertNotIn("piezo_synth.zz_stale", sys.modules)
            self.assertNotIn("tools.zz_stale", sys.modules)
        finally:
            sys.modules.update({k: v for k, v in saved.items() if "zz_stale" not in k})
            sys.modules.pop("piezo_synth.zz_stale", None)
            sys.modules.pop("tools.zz_stale", None)


class SyncSetupTest(unittest.TestCase):
    def test_git_commands_cannot_hang_and_folder_is_current(self):
        from build_sync_notebook import SETUP
        self.assertIn('ME = "ltspice/claude"', SETUP)
        self.assertIn("timeout=", SETUP)
        self.assertIn("TimeoutExpired", SETUP)



class SyncBench2TaskTest(unittest.TestCase):
    def test_bench3_post_hoc_tasks(self):
        from build_sync_notebook import TASK, TASK_MD
        for t in ("bench3", "audit3", "longH4", "mc200"):
            self.assertIn(f'TASK == "{t}"', TASK)
            self.assertIn(f'"{t}"', TASK_MD)
        self.assertIn('"--bench3"', TASK)
        self.assertIn("longh4_commands", TASK)      # command text is tested in test_experiments
        self.assertIn("pick_mc_design", TASK)
        self.assertIn("--mc 200", TASK)

    def test_bench3_task_cancels_own_bench3_jobs_then_submits_in_waves(self):
        from build_sync_notebook import TASK, TASK_MD
        seg = TASK[TASK.index('TASK == "bench3"'):TASK.index('TASK == "audit3"')]
        self.assertIn("jobs.jsonl", seg)
        self.assertIn("bench3_names_to_cancel", seg)
        self.assertNotIn('startswith("piezo-bench3-")', seg)
        self.assertIn("cancel(", seg)
        self.assertIn("except", seg)
        self.assertIn("time.sleep(30)", seg)
        self.assertLess(seg.index("cancel("), seg.index("--bench3"))
        self.assertIn("--bench3-part", seg)
        for s in ("main", "ablation", "P6", "uvlo", "README"):
            self.assertIn(s, TASK_MD)

    def test_bench2_task_stops_old_jobs_migrates_and_submits(self):
        from build_sync_notebook import PUBLISH, STATUS, TASK, TASK_MD
        for s in ('TASK == "bench2"', "migrate_hinted.py", "jobs.jsonl", "piezo-bench-p", '"--bench"'):
            self.assertIn(s, TASK)
        self.assertNotIn('TASK == "neutral"', TASK)
        self.assertIn('"bench2"', TASK_MD)
        self.assertIn("runs/bench2", STATUS)
        self.assertIn("115", STATUS)
        self.assertIn("runs/bench2", PUBLISH)
        self.assertNotIn('"runs/bench",', PUBLISH)

    def test_bench2_cancels_only_old_bench_jobs(self):
        """The cancel filter must accept exactly piezo-bench-p1..p5 (CLAUDE.md: only our own old jobs)."""
        from build_sync_notebook import OLD_BENCH_JOB
        import re
        pat = re.compile(OLD_BENCH_JOB)
        for ok in ("piezo-bench-p1", "piezo-bench-p5"):
            self.assertTrue(pat.fullmatch(ok), ok)
        for no in ("piezo-bench2-p1", "piezo-bench-p6", "piezo-bench-p1-hinted", "piezo-full", "piezo-speccheck"):
            self.assertFalse(pat.fullmatch(no), no)


class SyncFullRerunTaskTest(unittest.TestCase):
    def test_full_rerun_sets_old_full_aside_and_submits_full_only(self):
        from build_sync_notebook import TASK, TASK_MD
        self.assertIn('TASK == "bench2_full_rerun"', TASK)
        self.assertIn("set_aside.py", TASK)
        self.assertIn("runs/bench2_superseded", TASK)
        self.assertIn('"--bench", "--variants", "full"', TASK)
        self.assertIn('"bench2_full_rerun"', TASK_MD)


class SyncStatusCellTest(unittest.TestCase):
    def test_status_reports_bench3_waves_spechecks_and_recent_runs(self):
        from build_sync_notebook import STATUS
        for s in ("runs/bench3", ".incomplete-", "main", "ablation", "uvlo", "300", "240", "20",
                  "speccheck*/speccheck.md", "progress.json", "runs/audit3", "longH4", "mc200"):
            self.assertIn(s, STATUS, s)
        compile(STATUS, "status", "exec")
