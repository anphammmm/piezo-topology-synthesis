"""Helpers for the evo tests. LTspice integration tests run only where simulations are allowed:
inside a Panda job (the ltspice-cpu image has /opt/ltspice/ltspice_run.py), or on a machine whose
owner opted in with PIEZO_EVO_ITEST=1. A laptop with LTspice installed does not run them by default."""
import os
from pathlib import Path

IMAGE_HELPER = Path("/opt/ltspice/ltspice_run.py")


def ltspice_available() -> bool:
    if IMAGE_HELPER.exists():
        return True
    if os.environ.get("PIEZO_EVO_ITEST") == "1":
        from .ltspice_local import DEFAULT_EXE
        return Path(os.environ.get("PIEZO_LTSPICE") or DEFAULT_EXE).exists()
    return False
