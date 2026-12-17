import tempfile
import time
import unittest
from pathlib import Path

from piezo_synth.sim import SimResult, Simulator
from tests.fakes import FakeBackend


def index_of(text):
    return {"vavg": float(text.split()[-1])}


class SimTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_parallel_results_in_order(self):
        def slow(t):
            time.sleep(0.05)
            return index_of(t)
        s = Simulator(FakeBackend(slow), self.root, workers=4)
        t = time.time()
        res = s.run([(f"j{i}", f"netlist {i}") for i in range(6)])
        self.assertEqual([r.meas["vavg"] for r in res], [0, 1, 2, 3, 4, 5])
        self.assertTrue(all(isinstance(r, SimResult) and r.ok for r in res))
        self.assertLess(time.time() - t, 0.25)    # ran in parallel
        self.assertEqual(s.stats["n_sims"], 6)

    def test_concurrent_callers_never_exceed_workers(self):
        import threading
        from concurrent.futures import ThreadPoolExecutor
        lock = threading.Lock()
        state = {"now": 0, "peak": 0}

        def slow(text):
            with lock:
                state["now"] += 1
                state["peak"] = max(state["peak"], state["now"])
            time.sleep(0.02)
            with lock:
                state["now"] -= 1
            return {"v": 1.0}
        sim = Simulator(FakeBackend(slow), Path(tempfile.mkdtemp()), workers=3)
        with ThreadPoolExecutor(6) as ex:
            list(ex.map(lambda k: sim.run([(f"j{k}{i}", f"net {k} {i}") for i in range(3)]), range(6)))
        self.assertLessEqual(state["peak"], 3)

    def test_cache_hit_no_backend_call(self):
        be = FakeBackend(lambda t: {"vavg": 2.0})
        s = Simulator(be, self.root, workers=2)
        s.run([("a", "X 1")])
        r = s.run([("b", "X 1")])
        self.assertEqual(len(be.calls), 1)
        self.assertTrue(r[0].cached)
        self.assertEqual(r[0].meas, {"vavg": 2.0})
        self.assertEqual(s.stats["cache_hits"], 1)

    def test_duplicates_within_one_call_simulated_once(self):
        be = FakeBackend(lambda t: {"vavg": 1.0})
        res = Simulator(be, self.root).run([("a", "Y 1"), ("b", "Y 1")])
        self.assertEqual(len(be.calls), 1)
        self.assertEqual(len(res), 2)

    def test_cache_persists_across_instances(self):
        be = FakeBackend(lambda t: {"vavg": 3.0})
        Simulator(be, self.root).run([("a", "Z 1")])
        be2 = FakeBackend(lambda t: {"vavg": 9.0})
        r = Simulator(be2, self.root).run([("a", "Z 1")])[0]
        self.assertEqual(be2.calls, [])
        self.assertEqual(r.meas["vavg"], 3.0)

    def test_failures_not_persisted_across_instances(self):
        Simulator(FakeBackend(lambda t: None), self.root).run([("a", "F 1")])
        be2 = FakeBackend(lambda t: {"vavg": 2.0})
        r = Simulator(be2, self.root).run([("a", "F 1")])[0]
        self.assertEqual(len(be2.calls), 1)
        self.assertTrue(r.ok)

    def test_failures_cached_within_instance(self):
        be = FakeBackend(lambda t: None)
        s = Simulator(be, self.root)
        s.run([("a", "F 2")]); s.run([("a", "F 2")])
        self.assertEqual(len(be.calls), 1)

    def test_backend_exception_becomes_failed_result(self):
        r = Simulator(FakeBackend(lambda t: 1 / 0), self.root).run([("a", "X 1")])[0]
        self.assertFalse(r.ok)
        self.assertIn("ZeroDivisionError", r.error)

    def test_failed_sim_reported(self):
        r = Simulator(FakeBackend(lambda t: None), self.root).run([("a", "X 1")])[0]
        self.assertFalse(r.ok)
        self.assertIn("singular", r.error)


class InflightTest(unittest.TestCase):
    """Several threads asking for the same uncached netlist at once (the engine's islands) must share one
    simulation: two LTspice runs in one folder race, and the first to finish deletes the other's waveforms."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def _together(self, sim, n=4, text="net same"):
        import threading
        barrier = threading.Barrier(n)
        out, errs = [None] * n, []

        def call(i):
            barrier.wait()
            try:
                out[i] = sim.run([(f"t{i}", text)])[0]
            except Exception as e:      # the owner of a crashed simulation may see the exception
                errs.append(e)
        ts = [threading.Thread(target=call, args=(i,), daemon=True) for i in range(n)]
        for t in ts:
            t.start()
        for t in ts:
            t.join(timeout=10)
        self.assertFalse(any(t.is_alive() for t in ts), "a caller is stuck waiting")
        return out, errs

    def test_concurrent_callers_share_one_simulation(self):
        def slow(text):
            time.sleep(0.2)
            return {"vavg": 4.0}
        be = FakeBackend(slow)
        sim = Simulator(be, self.root, workers=8)
        out, errs = self._together(sim)
        self.assertEqual(errs, [])
        self.assertEqual(len(be.calls), 1)
        self.assertTrue(all(r.ok and r.meas == {"vavg": 4.0} for r in out), out)
        self.assertEqual(sum(not r.cached for r in out), 1)       # one owner, three shared copies
        self.assertEqual((sim.stats["n_sims"], sim.stats["cache_hits"]), (1, 3))
        out[1].meas["vavg"] = -1.0                                 # copies, not one shared dict
        self.assertEqual(out[2].meas["vavg"], 4.0)
        self.assertEqual(sim._inflight, {})

    def test_a_crashed_backend_is_shared_too(self):
        def boom(text):
            time.sleep(0.2)
            raise RuntimeError("backend died")
        be = FakeBackend(boom)
        sim = Simulator(be, self.root, workers=8)
        out, errs = self._together(sim)
        self.assertEqual(errs, [])
        self.assertEqual(len(be.calls), 1)
        self.assertTrue(all(not r.ok and "backend died" in r.error for r in out), out)

    def test_waiters_never_deadlock_when_the_owner_raises(self):
        be = FakeBackend(lambda t: (time.sleep(0.2), {"vavg": 1.0})[1])
        sim = Simulator(be, self.root, workers=8)

        def broken(folder):
            raise OSError("disk gone")
        sim._drop_raw = broken
        out, errs = self._together(sim)
        self.assertEqual(len(be.calls), 1)
        self.assertEqual(sim._inflight, {})
        waiters = [r for r in out if r is not None]
        self.assertEqual(len(waiters) + len(errs), 4)
        self.assertTrue(all(not r.ok for r in waiters), waiters)
        # nothing was cached: a later call simulates again
        sim._drop_raw = lambda folder: None
        self.assertTrue(sim.run([("again", "net same")])[0].ok)
        self.assertEqual(len(be.calls), 2)


if __name__ == "__main__":
    unittest.main()


def writes_raw(text, folder, timeout):
    """Backend that, like LTspice 24, leaves waveform files and SQLite .db index files in the folder."""
    Path(folder).mkdir(parents=True, exist_ok=True)
    (Path(folder) / "circuit.net").write_text(text)
    (Path(folder) / "circuit.log").write_text("vavg: 2.5")
    (Path(folder) / "circuit.raw").write_bytes(b"\0" * 4096)
    (Path(folder) / "circuit.op.raw").write_bytes(b"\0" * 64)
    (Path(folder) / "circuit.db").write_bytes(b"\0" * 32768)
    (Path(folder) / "circuit.db-journal").write_bytes(b"\0" * 512)

    class R:
        ok, meas, error = True, {"vavg": 2.5}, ""
    return R()


class RawCleanupTest(unittest.TestCase):
    def test_raw_files_deleted_after_measurements_are_read(self):
        with tempfile.TemporaryDirectory() as d:
            res = Simulator(writes_raw, Path(d)).run([("a", "net a")])[0]
            self.assertTrue(res.ok)
            self.assertEqual(res.meas, {"vavg": 2.5})
            folder = Path(res.folder)
            self.assertEqual(list(folder.glob("*.raw")), [])
            self.assertEqual(list(folder.glob("*.db*")), [])
            self.assertTrue((folder / "circuit.log").exists())
            self.assertTrue((folder / "circuit.net").exists())

    def test_keep_raw_for_waveforms(self):
        with tempfile.TemporaryDirectory() as d:
            res = Simulator(writes_raw, Path(d), keep_raw=True).run([("a", "net a")])[0]
            self.assertTrue((Path(res.folder) / "circuit.raw").exists())


class ScratchTest(unittest.TestCase):
    """Simulation folders on fast local disk (/scratch in Panda jobs), packed into one archive at the end, so
    the shared /work volume does not collect millions of small files."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.run_dir = Path(self.tmp.name) / "work" / "runs" / "r1"
        self.scratch = Path(self.tmp.name) / "scratch"
        self.scratch.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def test_sim_folders_go_to_scratch_not_the_run_folder(self):
        s = Simulator(writes_raw, self.run_dir, scratch=self.scratch)
        res = s.run([("a", "net a"), ("b", "net b")])
        self.assertTrue(all(Path(r.folder).is_relative_to(self.scratch) for r in res))
        self.assertFalse((self.run_dir / "sims").exists())
        self.assertTrue((self.run_dir / "sim_cache.jsonl").exists())   # resume still works from /work

    def test_close_packs_one_archive_and_index_then_clears_scratch(self):
        import tarfile
        s = Simulator(writes_raw, self.run_dir, scratch=self.scratch)
        s.run([("a", "net a"), ("b", "net b")])
        s.close()
        with tarfile.open(self.run_dir / "sims.tar.gz") as t:
            names = t.getnames()
        self.assertEqual(len([n for n in names if n.endswith("circuit.net")]), 2)
        self.assertFalse(any(n.endswith(".raw") for n in names))
        self.assertTrue(all(n.startswith("sims/") for n in names))
        index = (self.run_dir / "sims_index.txt").read_text(encoding="utf-8").splitlines()
        self.assertEqual(index[0], "file\tbytes")
        self.assertEqual(len(index) - 1, 4)                  # net + log in each of the two folders
        self.assertEqual(list(self.scratch.iterdir()), [])  # scratch space given back
        self.assertEqual([p.name for p in self.run_dir.iterdir() if p.is_dir()], [])
        s.close()                                            # a second close is harmless

    def test_resumed_run_keeps_the_earlier_archive(self):
        Simulator(writes_raw, self.run_dir, scratch=self.scratch).run([("a", "net a")])
        first = Simulator(writes_raw, self.run_dir, scratch=self.scratch)
        first.run([("b", "net b")])
        first.close()
        second = Simulator(writes_raw, self.run_dir, scratch=self.scratch)
        second.run([("c", "net c")])
        second.close()
        self.assertTrue((self.run_dir / "sims.tar.gz").exists())
        self.assertTrue((self.run_dir / "sims.1.tar.gz").exists())

    def test_two_runs_share_scratch_without_mixing(self):
        other = Path(self.tmp.name) / "work" / "runs" / "r2"
        a = Simulator(writes_raw, self.run_dir, scratch=self.scratch)
        b = Simulator(writes_raw, other, scratch=self.scratch)
        ra = a.run([("x", "net same")])[0]
        rb = b.run([("x", "net same")])[0]
        self.assertNotEqual(Path(ra.folder).parent, Path(rb.folder).parent)

    def test_missing_scratch_falls_back_to_the_run_folder(self):
        s = Simulator(writes_raw, self.run_dir, scratch=Path(self.tmp.name) / "no-such-disk")
        r = s.run([("a", "net a")])[0]
        self.assertTrue(Path(r.folder).is_relative_to(self.run_dir / "sims"))
        s.close()                                            # nothing to pack: the folders stay as before
        self.assertFalse((self.run_dir / "sims.tar.gz").exists())
        self.assertTrue((self.run_dir / "sims").exists())

    def test_scratch_from_environment(self):
        import os
        from unittest import mock
        from piezo_synth.sim import scratch_from_env
        with mock.patch.dict(os.environ, {"PIEZO_SIM_SCRATCH": str(self.scratch)}):
            self.assertEqual(scratch_from_env(), self.scratch)
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertIsNone(scratch_from_env())


class WineFlake:
    """Fails the first `n` calls the way Wine does when several LTspice processes start at once."""

    def __init__(self, n, error="no .log written (exit 1): wine: error removing wineserver tmpdir file"):
        self.n, self.error, self.calls, self.starts = n, error, 0, []

    def __call__(self, text, folder, timeout):
        from tests.fakes import _Res
        self.calls += 1
        self.starts.append(time.monotonic())
        if self.calls <= self.n:
            return _Res(False, {}, self.error, folder)
        return _Res(True, {"v": 1.0}, "", folder)


class WineRetryTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_transient_wine_failure_is_retried(self):
        be = WineFlake(2)
        s = Simulator(be, self.root)
        s.sleep = lambda sec: None
        (r,) = s.run([("a", "X 1")])
        self.assertTrue(r.ok)
        self.assertEqual(be.calls, 3)
        self.assertEqual(s.stats["retries"], 2)

    def test_retries_are_bounded(self):
        be = WineFlake(100)
        s = Simulator(be, self.root)
        s.sleep = lambda sec: None
        (r,) = s.run([("a", "X 1")])
        self.assertFalse(r.ok)
        self.assertEqual(be.calls, Simulator.WINE_ATTEMPTS)

    def test_circuit_failure_is_not_retried(self):
        be = WineFlake(1, error="time step too small")
        s = Simulator(be, self.root)
        s.sleep = lambda sec: None
        (r,) = s.run([("a", "X 1")])
        self.assertFalse(r.ok)
        self.assertEqual(be.calls, 1)

    def test_a_simulation_that_ran_out_of_time_is_not_retried(self):
        # LTspice killed at the timeout leaves no .log either; retrying would cost WINE_ATTEMPTS timeouts
        class Slow(WineFlake):
            def __call__(self, text, folder, timeout):
                time.sleep(timeout * 1.1)
                return super().__call__(text, folder, timeout)
        be = Slow(100)
        s = Simulator(be, self.root, timeout=0.05)
        s.sleep = lambda sec: None
        (r,) = s.run([("a", "X 1")])
        self.assertFalse(r.ok)
        self.assertEqual(be.calls, 1)

    def test_starts_are_spaced(self):
        be = WineFlake(0)
        s = Simulator(be, self.root, workers=4, start_spacing=0.05)
        s.run([(str(i), f"X {i}") for i in range(4)])
        st = sorted(be.starts)
        gaps = [b - a for a, b in zip(st, st[1:])]
        self.assertTrue(all(g >= 0.045 for g in gaps), gaps)
