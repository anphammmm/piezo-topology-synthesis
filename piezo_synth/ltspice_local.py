"""LTspice installed on this machine (Windows), as a simulation backend with the same interface as the
ltspice-cpu image's ltspice_run.simulate: backend(netlist_text, folder, timeout) -> .ok, .meas, .error.
Used when the image's helper is not importable, e.g. on a laptop."""
from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path
from typing import Callable, Dict, Optional, Union

DEFAULT_EXE = Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "ADI" / "LTspice" / "LTspice.exe"
_MEAS = re.compile(r"^\s*([A-Za-z_]\w*):\s.*?=\s*([-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)")
_FAILED = re.compile(r'Measurement\s+"([A-Za-z_]\w*)"\s+FAILED', re.I)


def parse_log(log: Union[str, bytes]) -> Dict[str, Optional[float]]:
    """.meas results from an LTspice log: the first number after '=' on each 'name: ...' line (for
    FIND time WHEN, 'tup: time=0.12 AT 0.12' gives 0.12); a FAILED measurement is None."""
    if isinstance(log, bytes):
        log = log.decode("utf-16-le" if log[1:2] == b"\x00" else "utf-8", errors="replace")
    out: Dict[str, Optional[float]] = {}
    for line in log.splitlines():
        f = _FAILED.search(line)
        if f:
            out[f.group(1).lower()] = None
            continue
        m = _MEAS.match(line)
        if m:
            out[m.group(1).lower()] = float(m.group(2))
    return out


class LocalResult:
    def __init__(self, ok: bool, meas: dict, error: str = ""):
        self.ok, self.meas, self.error = ok, meas, error


def _run(args, timeout, cwd) -> int:
    return subprocess.run(args, cwd=cwd, timeout=timeout, capture_output=True,
                          creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)).returncode


def local_backend(exe: Union[str, Path, None] = None, run: Callable = _run) -> Callable:
    exe = str(exe or os.environ.get("PIEZO_LTSPICE") or DEFAULT_EXE)

    def backend(text: str, folder: str, timeout: float) -> LocalResult:
        d = Path(folder)
        d.mkdir(parents=True, exist_ok=True)
        net = d / "circuit.net"
        net.write_text(text, encoding="utf-8")
        try:
            run([exe, "-b", net.name], timeout, str(d))
        except (subprocess.TimeoutExpired, TimeoutError):
            return LocalResult(False, {}, f"timeout after {timeout:.0f} s")
        except OSError as e:
            return LocalResult(False, {}, f"could not start LTspice: {e}")
        log = d / "circuit.log"
        if not log.exists():
            return LocalResult(False, {}, "no log written by LTspice")
        meas = parse_log(log.read_bytes())
        if not meas:
            return LocalResult(False, {}, "no .meas results in the log (simulation failed?)")
        return LocalResult(True, meas)
    return backend
