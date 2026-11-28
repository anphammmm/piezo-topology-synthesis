"""Move one variant's runs (and their logs) out of a benchmark root, so the variant can be run again.
Nothing is deleted.

    python3 tools/set_aside.py runs/bench2 full runs/bench2_superseded/full-neutral1-20261128

moves runs/bench2/<spec>/full/ -> <dest>/<spec>/full/ and runs/bench2/<spec>-full-seed*.log -> <dest>/.
Refuses (and moves nothing) if any destination folder already exists.
"""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path
from typing import List


def set_aside(root: Path, variant: str, dest: Path) -> List[str]:
    root, dest = Path(root), Path(dest)
    specs = sorted(p.parent.name for p in root.glob(f"*/{variant}") if p.is_dir())
    clash = [s for s in specs if (dest / s / variant).exists()]
    if clash:
        raise FileExistsError(f"{dest} already holds {variant} runs for {', '.join(clash)}")
    for s in specs:
        (dest / s).mkdir(parents=True, exist_ok=True)
        shutil.move(str(root / s / variant), str(dest / s / variant))
        for log in sorted(root.glob(f"{s}-{variant}-seed*.log")):
            shutil.move(str(log), str(dest / log.name))
    return specs


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root")
    ap.add_argument("variant")
    ap.add_argument("dest")
    a = ap.parse_args(argv)
    specs = set_aside(Path(a.root), a.variant, Path(a.dest))
    print(f"moved {a.variant} runs of {', '.join(specs) or 'no spec'} to {a.dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
