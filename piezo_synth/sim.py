"""Run LTspice netlists in parallel threads, with a persistent content-hash cache and timing."""
from __future__ import annotations

import hashlib
import json
import os
import random
import re
import shutil
import tarfile
import threading
import time
import traceback
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

SCRATCH_ENV = "PIEZO_SIM_SCRATCH"


def scratch_from_env() -> Optional[Path]:
    """Fast local disk for simulation folders, set by tools/panda_submit.py in Panda jobs (/scratch)."""
    v = os.environ.get(SCRATCH_ENV, "").strip()
    return Path(v) if v else None


@dataclass
class SimResult:
    ok: bool
    meas: dict
    error: str
    seconds: float
    folder: str
    cached: bool = False


class _Flight:
    """One simulation in progress, for the callers that asked for the same netlist meanwhile."""

    def __init__(self) -> None:
        self.done = threading.Event()
        self.result: Optional[SimResult] = None   # None after done: the run raised before producing a result


def ltspice_backend() -> Callable[[str, str, float], Any]:
    """The project's LTspice helper (in the ltspice-cpu image), imported on first use."""
    import sys
    if "/opt/ltspice" not in sys.path:
        sys.path.append("/opt/ltspice")
    try:
        from ltspice_run import simulate  # type: ignore
    except ImportError:                  # not in the image: LTspice installed on this machine (ltspice_local.py)
        from .ltspice_local import local_backend
        return local_backend()

    def backend(text: str, folder: str, timeout: float):
        return simulate(text, folder, timeout=timeout)
    return backend


class Simulator:
    """backend(netlist_text, folder, timeout) -> object with .ok, .meas, .error (ltspice_run.simulate)."""

    # Several LTspice processes starting together under one Wine prefix race on the wineserver's temporary
    # files ("wine: error removing wineserver tmpdir file", no log written): seen on Panda with 8 workers.
    # Such failures say nothing about the circuit, so they are retried with a growing, jittered back-off.
    WINE_ATTEMPTS = 5
    WINE_TRANSIENT = re.compile(r"wineserver|wine: |no \.log written", re.I)

    def __init__(self, backend: Callable[[str, str, float], Any], root: Path, workers: int = 8,
                 timeout: float = 120.0, keep_raw: bool = False, scratch: Optional[Path] = None,
                 start_spacing: float = 0.0):
        self.backend = backend
        self.sleep = time.sleep
        self.start_spacing = float(start_spacing)   # minimum seconds between two backend starts
        self._start_lock = threading.Lock()
        self._last_start = 0.0
        self.keep_raw = keep_raw     # waveform files are deleted once the measurements are read
        self.root = Path(root)
        self.workers = max(1, int(workers))
        # at most `workers` simulations at once, also when several threads call run() together
        self._slots = threading.BoundedSemaphore(self.workers)
        self.timeout = timeout
        self.root.mkdir(parents=True, exist_ok=True)
        # Simulation folders (netlist and log per simulation, thousands per run) go to fast local disk when a
        # scratch folder is given, and close() packs them into one archive in the run folder: millions of small
        # files on the shared /work volume stop jobs from starting. Without scratch they stay in root/sims.
        self._scratch = None
        if scratch is not None:
            scratch = Path(scratch)
            if scratch.is_dir() and os.access(scratch, os.W_OK):
                tag = hashlib.sha1(str(self.root.resolve()).encode()).hexdigest()[:12]
                self._scratch = scratch / "piezo-sims" / f"{self.root.name}-{tag}"
            else:
                print(f"WARNING: scratch folder {scratch} is missing or not writable; simulation folders go to "
                      f"{self.root / 'sims'} on /work instead", flush=True)
        self.sims_dir = (self._scratch / "sims") if self._scratch else (self.root / "sims")
        self._cache_file = self.root / "sim_cache.jsonl"
        self._cache: Dict[str, SimResult] = {}
        self._lock = threading.Lock()
        # Netlists being simulated right now, by key. Two run() calls (the engine's islands, each in its own
        # thread) asking for the same uncached netlist would both start LTspice in the same folder sims/<key>,
        # and the first to finish deletes the other's waveforms; the later caller waits for the first instead.
        self._inflight: Dict[str, _Flight] = {}
        self.stats = {"n_sims": 0, "cache_hits": 0, "sim_seconds": 0.0, "wall_seconds": 0.0, "failures": 0,
                      "retries": 0}
        if self._cache_file.exists():
            for line in self._cache_file.read_text(encoding="utf-8").splitlines():
                try:
                    d = json.loads(line)
                    self._cache[d["key"]] = SimResult(**d["result"])
                except (ValueError, KeyError, TypeError):
                    continue

    @staticmethod
    def key(text: str) -> str:
        return hashlib.sha256(text.encode()).hexdigest()

    def _one(self, key: str, text: str) -> SimResult:
        folder = self.sims_dir / key[:16]
        t = time.time()
        try:
            with self._slots:
                r = self._call(text, folder)
            res = SimResult(bool(getattr(r, "ok", False)), dict(getattr(r, "meas", {}) or {}),
                            str(getattr(r, "error", "") or ""), round(time.time() - t, 3), str(folder))
            cacheable = True
        except Exception as e:   # a crashed backend must not stop the search
            res = SimResult(False, {}, f"{type(e).__name__}: {e}\n{traceback.format_exc(limit=2)}",
                            round(time.time() - t, 3), str(folder))
            cacheable = False
        if not self.keep_raw:
            self._drop_raw(folder)
        with self._lock:
            self.stats["n_sims"] += 1
            self.stats["sim_seconds"] += res.seconds
            self.stats["failures"] += 0 if res.ok else 1
            if cacheable:
                self._cache[key] = res
            if cacheable and res.ok:   # failures (timeouts, Wine trouble) are retried by a later run here
                with self._cache_file.open("a", encoding="utf-8") as f:
                    f.write(json.dumps({"key": key, "result": asdict(res)}) + "\n")
        return res

    def _call(self, text: str, folder: Path):
        for attempt in range(1, self.WINE_ATTEMPTS + 1):
            if self.start_spacing > 0:
                with self._start_lock:
                    wait = self._last_start + self.start_spacing - time.monotonic()
                    if wait > 0:
                        time.sleep(wait)
                    self._last_start = time.monotonic()
            t0 = time.monotonic()
            r = self.backend(text, str(folder), self.timeout)
            err = str(getattr(r, "error", "") or "")
            # a Wine start-up race fails at once; a run that used up its time (killed, so no .log either) is
            # the circuit's own failure and would only time out again
            ran_out = time.monotonic() - t0 >= 0.9 * self.timeout
            if getattr(r, "ok", False) or not self.WINE_TRANSIENT.search(err) or ran_out \
                    or attempt == self.WINE_ATTEMPTS:
                return r
            with self._lock:
                self.stats["retries"] += 1
            self.sleep(random.uniform(0.5, 1.5) * 2 ** (attempt - 1))
        return r

    @staticmethod
    def _drop_raw(folder: Path) -> None:
        """The .raw waveforms (and LTspice 24's .db SQLite waveform indices) are the bulk of a simulation
        folder (MB each, tens of thousands per campaign) and are not needed once the .meas results are in hand;
        netlist and log stay."""
        if not folder.exists():
            return
        for pat in ("*.raw", "*.db", "*.db-*"):
            for f in folder.rglob(pat):
                try:
                    f.unlink()
                except OSError:
                    pass

    def close(self) -> None:
        """Pack the simulation folders kept on scratch into root/sims.tar.gz (sims.1.tar.gz, ... when a resumed
        run already has one), write root/sims_index.txt and give the scratch space back. Waveforms (.raw) and
        LTspice 24 SQLite indices (.db*) are left out. Nothing to do without scratch, or when called again."""
        if self._scratch is None or not self.sims_dir.exists():
            return
        files = sorted(
            f for f in self.sims_dir.rglob("*")
            if f.is_file() and f.suffix not in (".raw", ".db") and ".db-" not in f.name
        )
        if files:
            name, k = "sims.tar.gz", 0
            while (self.root / name).exists():
                k += 1
                name = f"sims.{k}.tar.gz"
            tmp = self.root / (name + ".part")
            with tarfile.open(tmp, "w:gz") as t:
                for f in files:
                    t.add(f, arcname=(Path("sims") / f.relative_to(self.sims_dir)).as_posix())
            tmp.replace(self.root / name)
            index = self.root / "sims_index.txt"
            old = index.read_text(encoding="utf-8").splitlines()[1:] if index.exists() else []
            lines = old + [f"{f.relative_to(self.sims_dir).as_posix()}\t{f.stat().st_size}" for f in files]
            index.write_text("file\tbytes\n" + "\n".join(lines) + "\n", encoding="utf-8")
        shutil.rmtree(self._scratch, ignore_errors=True)
        parent = self._scratch.parent
        if parent.exists() and not any(parent.iterdir()):
            parent.rmdir()

    def _own(self, key: str, text: str, flight: _Flight) -> SimResult:
        """Run a simulation this call registered as in flight; release its waiters whatever happens."""
        try:
            flight.result = self._one(key, text)
            return flight.result
        finally:
            with self._lock:
                if self._inflight.get(key) is flight:
                    del self._inflight[key]
            flight.done.set()

    def run(self, jobs: List[Tuple[str, str]]) -> List[SimResult]:
        """jobs: (label, netlist_text). Results come back in input order."""
        t = time.time()
        keys = [self.key(text) for _, text in jobs]
        todo: Dict[str, Tuple[str, _Flight]] = {}
        waiting: Dict[str, _Flight] = {}       # simulated right now by another caller
        with self._lock:
            for k, (_, text) in zip(keys, jobs):
                if k in self._cache or k in todo or k in waiting:
                    continue
                if k in self._inflight:
                    waiting[k] = self._inflight[k]
                else:
                    todo[k] = (text, _Flight())
                    self._inflight[k] = todo[k][1]
        fresh: Dict[str, SimResult] = {}
        if todo:
            try:
                with ThreadPoolExecutor(max_workers=min(self.workers, len(todo))) as ex:
                    futs = {k: ex.submit(self._own, k, text, fl) for k, (text, fl) in todo.items()}
                    for k, f in futs.items():
                        fresh[k] = f.result()
            finally:   # a submit that never ran (the pool broke) must not leave its waiters stuck
                with self._lock:
                    for k, (_, fl) in todo.items():
                        if self._inflight.get(k) is fl:
                            del self._inflight[k]
                for _, fl in todo.values():
                    fl.done.set()
        shared: Dict[str, SimResult] = {}
        for k, fl in waiting.items():
            fl.done.wait()
            shared[k] = fl.result or SimResult(False, {}, "the simulation of this netlist by a concurrent caller "
                                               "crashed", 0.0, str(self.sims_dir / k[:16]))
        out = []
        returned = set()
        with self._lock:
            for k in keys:
                if k in fresh and k not in returned:
                    returned.add(k)
                    out.append(fresh[k])
                else:
                    base = fresh.get(k) or shared.get(k) or self._cache[k]
                    if k not in fresh:
                        self.stats["cache_hits"] += 1
                    out.append(SimResult(base.ok, dict(base.meas), base.error, base.seconds, base.folder,
                                         cached=True))
            self.stats["wall_seconds"] += time.time() - t
        return out
