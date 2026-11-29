"""Reproducibility dump for the paper's supplement: the prompts exactly as sent, the device models and
every setting.

    python3 tools/dump_repro.py [--roots runs/bench2,runs/bench3] [--out paper/supplement]

Writes <out>/prompts/<spec>-<prompt>.txt (first system message of llm/iter-01-1.json of a run with that
spec and prompt version), models.lib, settings.json and README.md. Runs without llm/ (baselines) are
skipped; a run whose run_meta.json has no "prompt" is labelled from config.json (hinted_prompt
true or absent: "hinted"; false: "neutral-1"). Distinct texts under one key get a -<sha8> suffix.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import List

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from piezo_synth import llm, spec  # noqa: E402
from piezo_synth.experiments import CAMPAIGN_BASE  # noqa: E402
from piezo_synth.netlist import MODELS_TEXT  # noqa: E402


def _system_prompt(run: Path):
    try:
        msgs = json.loads((run / "llm" / "iter-01-1.json").read_text(encoding="utf-8"))["messages"]
    except (OSError, ValueError, KeyError):
        return None
    for m in msgs:
        if m.get("role") == "system":
            return m.get("content")
    return None


def _label(meta: dict, run: Path) -> str:
    """Prompt version of a run; runs without "prompt" are labelled from config.json's hinted_prompt."""
    if meta.get("prompt"):
        return str(meta["prompt"])
    try:
        cfg = json.loads((run / "config.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        cfg = {}
    # code that wrote hinted_prompt=false but no "prompt" had the first neutral prompt; code before
    # the neutral prompt (key absent) always used the original, hinted one
    return "neutral-1" if cfg.get("hinted_prompt") is False else "hinted"


def dump(roots: List[Path], out: Path) -> List[Path]:
    out = Path(out)
    (out / "prompts").mkdir(parents=True, exist_ok=True)
    written = []
    found: dict = {}  # (spec, label) -> {text: first run}
    for root in map(Path, roots):
        for meta_path in sorted(root.glob("**/run_meta.json")):
            run = meta_path.parent
            try:
                meta = json.loads(meta_path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            text = _system_prompt(run)
            if text is None:
                continue
            found.setdefault((meta.get("spec", "unknown"), _label(meta, run)), {}).setdefault(text, run)
    for (sp, label), texts in found.items():
        if len(texts) > 1:
            print(f"warning: {sp}-{label}: {len(texts)} different system prompts: "
                  + ", ".join(str(r) for r in texts.values()), file=sys.stderr)
        for text in texts:
            suffix = f"-{hashlib.sha256(text.encode('utf-8')).hexdigest()[:8]}" if len(texts) > 1 else ""
            p = out / "prompts" / f"{sp}-{label}{suffix}.txt"
            p.write_text(text, encoding="utf-8")
            written.append(p)
    p = out / "models.lib"
    p.write_text(MODELS_TEXT, encoding="utf-8")
    written.append(p)
    settings = {
        "SIM": spec.SIM, "SCREEN": spec.SCREEN, "TOLERANCES": spec.TOLERANCES,
        "CONTROLLERS": spec.CONTROLLERS, "SIZE_CAP": spec.SIZE_CAP, "CAMPAIGN_BASE": CAMPAIGN_BASE,
        "llm": {"model": llm.MODEL, "think": llm.THINK_DEFAULTS, "no_think": llm.NO_THINK_DEFAULTS},
    }
    p = out / "settings.json"
    p.write_text(json.dumps(settings, indent=1), encoding="utf-8")
    written.append(p)
    lines = ["# Reproducibility supplement", "",
             "- `prompts/<spec>-<prompt>.txt`: system prompt exactly as sent (one per spec and prompt version)"]
    lines += [f"  - `{q.name}`" for q in written if q.parent.name == "prompts"]
    lines += ["- `models.lib`: the device models included in every netlist",
              "- `settings.json`: simulation, screen, tolerance, controller and campaign settings, the Gemma "
              "model id and its max_tokens and temperature with thinking on and off", ""]
    p = out / "README.md"
    p.write_text("\n".join(lines), encoding="utf-8")
    written.append(p)
    return written


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--roots", default="runs/bench2,runs/bench3")
    ap.add_argument("--out", default="paper/supplement")
    a = ap.parse_args(argv)
    for f in dump([Path(r) for r in a.roots.split(",")], Path(a.out)):
        print(f)
    return 0


if __name__ == "__main__":
    sys.exit(main())
