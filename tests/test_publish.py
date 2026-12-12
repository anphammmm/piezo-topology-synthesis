import subprocess
import tempfile
import unittest
from pathlib import Path

from tools import publish_results


def git(cwd, *args):
    return subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True, check=True).stdout


class PublishTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.remote = root / "remote.git"
        subprocess.run(["git", "init", "-q", "--bare", str(self.remote)], check=True)
        self.repo = root / "work" / "me" / "repo"
        self.repo.mkdir(parents=True)
        git(self.repo, "init", "-q", "-b", "main")
        git(self.repo, "config", "user.email", "t@example.com")
        git(self.repo, "config", "user.name", "t")
        (self.repo / "README.md").write_text("x")
        (self.repo / ".gitignore").write_text("runs/\n")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "init")
        git(self.repo, "remote", "add", "origin", str(self.remote))
        git(self.repo, "push", "-q", "origin", "main")
        run = self.repo / "runs" / "smoke"
        (run / "sims" / "abc123").mkdir(parents=True)
        (run / "report.md").write_text("# report")
        (run / "measurements.csv").write_text("a,b\n1,2\n")
        (run / "sims" / "abc123" / "circuit.net").write_text("* net")
        (run / "sims" / "abc123" / "circuit.log").write_text("LTspice log")
        (run / "sims" / "abc123" / "circuit.raw").write_bytes(b"\0" * 1000)
        (run / "huge.json").write_bytes(b"{" + b" " * (6 * 2**20) + b"}")
        (self.repo / "runs" / "logs").mkdir()
        (self.repo / "runs" / "logs" / "piezo-smoke.log").write_text("[done] ok")

    def tearDown(self):
        self.tmp.cleanup()

    def published(self):
        return set(git(self.remote, "ls-tree", "-r", "--name-only", "results").split())

    def test_publishes_light_results_to_results_branch(self):
        rc = publish_results.main(["--repo", str(self.repo), "--message", "smoke done"])
        self.assertEqual(rc, 0)
        files = self.published()
        for f in ("runs/smoke/report.md", "runs/smoke/measurements.csv", "runs/smoke/sims_index.txt",
                  "runs/smoke/sims/abc123/circuit.log", "runs/smoke/sims/abc123/circuit.net",
                  "runs/logs/piezo-smoke.log", "PUBLISHED.md"):
            self.assertIn(f, files)
        self.assertNotIn("runs/smoke/sims/abc123/circuit.raw", files)
        self.assertNotIn("runs/smoke/huge.json", files)
        index = git(self.remote, "show", "results:runs/smoke/sims_index.txt")
        self.assertIn("circuit.raw", index)          # listed (with its size) but not copied
        self.assertIn("smoke done", git(self.remote, "log", "-1", "--format=%s", "results"))
        self.assertEqual(git(self.repo, "rev-parse", "--abbrev-ref", "HEAD").strip(), "main")

    def test_second_publish_adds_new_files_and_skips_empty_commit(self):
        publish_results.main(["--repo", str(self.repo)])
        n1 = int(git(self.remote, "rev-list", "--count", "results"))
        publish_results.main(["--repo", str(self.repo)])
        self.assertEqual(int(git(self.remote, "rev-list", "--count", "results")), n1)
        (self.repo / "runs" / "smoke" / "summary.json").write_text("{}")
        publish_results.main(["--repo", str(self.repo)])
        self.assertIn("runs/smoke/summary.json", self.published())
        self.assertEqual(int(git(self.remote, "rev-list", "--count", "results")), n1 + 1)

    def test_runs_published_from_another_folder_are_kept(self):
        """The P1 campaign was published from another Panda folder; a publish from a folder that never had
        runs/exp must not remove runs/exp from the branch (it did on 2026-11-28)."""
        publish_results.main(["--repo", str(self.repo)])
        wt = self.repo.parent / f"{self.repo.name}-results"
        (wt / "runs" / "exp" / "full").mkdir(parents=True)
        (wt / "runs" / "exp" / "full" / "outcome.json").write_text("{}")
        git(wt, "add", "-A")
        git(wt, "-c", "user.email=t@example.com", "-c", "user.name=t", "commit", "-q", "-m", "other folder")
        git(wt, "push", "-q", "origin", "results")
        (self.repo / "runs" / "smoke" / "summary.json").write_text("{}")
        publish_results.main(["--repo", str(self.repo)])
        files = self.published()
        self.assertIn("runs/exp/full/outcome.json", files)
        self.assertIn("runs/smoke/summary.json", files)

    def test_results_branch_mirrors_runs_after_a_move(self):
        """bench2: runs moved aside within runs/bench2 stayed on the results branch, so stale outcome.json
        files mixed with new runs. Inside a run folder that exists here, a publish removes what is gone.
        (A whole top-level folder missing here is kept: see test_runs_published_from_another_folder_are_kept.)"""
        import shutil
        seed = self.repo / "runs" / "bench2" / "P1" / "full" / "seed1"
        seed.mkdir(parents=True)
        (seed / "outcome.json").write_text("{}")
        (self.repo / "runs" / "bench2" / "P1" / "hinted").mkdir()
        (self.repo / "runs" / "bench2" / "P1" / "hinted" / "outcome.json").write_text("{}")
        publish_results.main(["--repo", str(self.repo)])
        self.assertIn("runs/bench2/P1/full/seed1/outcome.json", self.published())
        aside = self.repo / "runs" / "bench2_superseded" / "P1"
        aside.mkdir(parents=True)
        shutil.move(str(self.repo / "runs" / "bench2" / "P1" / "full"), str(aside / "full"))
        publish_results.main(["--repo", str(self.repo)])
        files = self.published()
        self.assertNotIn("runs/bench2/P1/full/seed1/outcome.json", files)
        self.assertIn("runs/bench2_superseded/P1/full/seed1/outcome.json", files)
        self.assertIn("runs/bench2/P1/hinted/outcome.json", files)
        self.assertIn("runs/smoke/report.md", files)
        self.assertIn("PUBLISHED.md", files)


if __name__ == "__main__":
    unittest.main()


class PublishRetryTest(PublishTest):
    def test_commit_left_by_a_failed_push_is_pushed_next_time(self):
        git(self.repo, "remote", "set-url", "origin", str(self.remote) + "-missing")
        self.assertEqual(publish_results.main(["--repo", str(self.repo)]), 1)      # push fails
        git(self.repo, "remote", "set-url", "origin", str(self.remote))
        self.assertEqual(publish_results.main(["--repo", str(self.repo)]), 0)      # nothing new, but pushes
        self.assertIn("runs/smoke/report.md", self.published())



class PublishSizeTest(PublishTest):
    """bench3 (300+ runs) made a push too large for GitHub over HTTPS (Panda, 2026-12-03): one
    candidates/<id>/circuit.json per evaluated design, tens of thousands of files."""

    def test_candidate_folders_are_not_published_but_candidates_csv_is(self):
        run = self.repo / "runs" / "smoke"
        (run / "candidates" / "c0001").mkdir(parents=True)
        (run / "candidates" / "c0001" / "circuit.json").write_text("{}")
        (run / "candidates.csv").write_text("id\nc0001\n")
        (run / "selected").mkdir()
        (run / "selected" / "circuit.json").write_text("{}")
        publish_results.main(["--repo", str(self.repo)])
        files = self.published()
        self.assertIn("runs/smoke/candidates.csv", files)
        self.assertIn("runs/smoke/selected/circuit.json", files)
        self.assertNotIn("runs/smoke/candidates/c0001/circuit.json", files)

    def test_llm_exchanges_capped_first_and_last(self):
        llm = self.repo / "runs" / "evo" / "smoke" / "llm"
        llm.mkdir(parents=True)
        for g in range(100):
            (llm / f"g{g:03d}-mutate-i0.json").write_text("{}")
        publish_results.main(["--repo", str(self.repo)])
        files = {f for f in self.published() if "/llm/" in f}
        self.assertEqual(len(files), 2 * publish_results.MAX_LLM_FILES_EACH_END)
        self.assertIn("runs/evo/smoke/llm/g000-mutate-i0.json", files)
        self.assertIn("runs/evo/smoke/llm/g099-mutate-i0.json", files)
        self.assertNotIn("runs/evo/smoke/llm/g050-mutate-i0.json", files)

    def test_candidate_folders_published_earlier_are_removed(self):
        publish_results.main(["--repo", str(self.repo)])
        wt = self.repo.parent / f"{self.repo.name}-results"
        (wt / "runs" / "smoke" / "candidates" / "c0001").mkdir(parents=True)
        (wt / "runs" / "smoke" / "candidates" / "c0001" / "circuit.json").write_text("{}")
        git(wt, "add", "-A")
        git(wt, "-c", "user.email=t@example.com", "-c", "user.name=t", "commit", "-q", "-m", "old publish")
        git(wt, "push", "-q", "origin", "results")
        (self.repo / "runs" / "smoke" / "candidates" / "c0001").mkdir(parents=True)
        (self.repo / "runs" / "smoke" / "candidates" / "c0001" / "circuit.json").write_text("{}")
        publish_results.main(["--repo", str(self.repo)])
        self.assertNotIn("runs/smoke/candidates/c0001/circuit.json", self.published())

    def test_commits_left_by_failed_pushes_are_folded_into_one(self):
        """A failed push leaves a large commit behind; the next publish must not send it as well."""
        publish_results.main(["--repo", str(self.repo)])
        n1 = int(git(self.remote, "rev-list", "--count", "results"))
        (self.repo / "runs" / "smoke" / "big.json").write_text("{}")
        git(self.repo, "remote", "set-url", "origin", str(self.remote) + "-missing")
        self.assertEqual(publish_results.main(["--repo", str(self.repo)]), 1)
        git(self.repo, "remote", "set-url", "origin", str(self.remote))
        (self.repo / "runs" / "smoke" / "new.json").write_text("{}")
        self.assertEqual(publish_results.main(["--repo", str(self.repo)]), 0)
        files = self.published()
        self.assertIn("runs/smoke/big.json", files)
        self.assertIn("runs/smoke/new.json", files)
        self.assertEqual(int(git(self.remote, "rev-list", "--count", "results")), n1 + 1)
