"""Report of a beat-the-human run: human bar, wins, archive per cell, Pareto front, novelty, LLM usage.

    python3 -m piezo_synth.evo_report runs/evo/yue2024-s0

Reads state.json, archive.json, calibration.json and llm_calls.csv in the run folder; writes
report.md, pareto.csv and (if matplotlib is installed) pareto.png. Light work: allowed in the terminal."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import List, Optional

from .evo_archive import hardware_cost
from .evo_genome import hardware, parse_genome
from .evo_humans import novelty

PARETO_FIELDS = ("source", "name", "hash", "g_net", "hardware_cost", "n_switch", "l_total_uh", "n_phase", "n_det",
                 "n_act", "n_cap", "in_class", "on_front", "novelty")
AI_COLOR, HUMAN_COLOR = "#257de0", "#f47230"   # categorical slots 1 and 2 of the reference palette
INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"


def _load(path: Path, default=None):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def _fmt(x, nd=3) -> str:
    return "-" if x is None else (f"{x:.{nd}f}" if isinstance(x, float) else str(x))


def _novelty(e: dict) -> str:
    try:
        return novelty(parse_genome(e["genome"]))
    except Exception as ex:   # a stored genome that no longer parses: say so, do not crash the report
        return f"unknown ({type(ex).__name__})"


def pareto_points(archive: List[dict], human: dict) -> List[dict]:
    pts = []
    for e in archive:
        hw = e.get("hardware") or {}
        pts.append({"source": "ai", "name": e.get("name"), "hash": e.get("hash"), "g_net": e.get("g_net"),
                    "hardware_cost": round(hardware_cost(hw), 3), "in_class": e.get("in_class"),
                    "l_total_uh": round((hw.get("l_total_h") or 0) * 1e6, 3), "novelty": _novelty(e),
                    **{k: hw.get(k) for k in ("n_switch", "n_phase", "n_det", "n_act", "n_cap")}})
    for name, c in ((human or {}).get("circuits") or {}).items():
        if c.get("g_resized") is None:
            continue
        hw = hardware(parse_genome(c["genome"]))
        pts.append({"source": "human", "name": f"human-{name}", "hash": "", "g_net": c["g_resized"],
                    "hardware_cost": round(hardware_cost(hw), 3), "in_class": True,
                    "l_total_uh": round(hw["l_total_h"] * 1e6, 3), "novelty": "human",
                    **{k: hw.get(k) for k in ("n_switch", "n_phase", "n_det", "n_act", "n_cap")}})
    for p in pts:
        p["on_front"] = int(not any(q["hardware_cost"] <= p["hardware_cost"] and q["g_net"] >= p["g_net"]
                                    and (q["hardware_cost"] < p["hardware_cost"] or q["g_net"] > p["g_net"])
                                    for q in pts))
    return sorted(pts, key=lambda p: (p["hardware_cost"], -p["g_net"]))


def _plot(pts: List[dict], bar: Optional[float], margin: float, path: Path) -> bool:
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return False
    fig, ax = plt.subplots(figsize=(7, 4.5), dpi=150)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color("#c2c2c2")
    ax.grid(True, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(colors=INK2, labelsize=8)
    ai = [p for p in pts if p["source"] == "ai"]
    hu = [p for p in pts if p["source"] == "human"]
    ax.scatter([p["hardware_cost"] for p in ai], [p["g_net"] for p in ai], s=36, marker="o", color=AI_COLOR,
               edgecolor="white", linewidth=1.0, label="AI circuits (archive)", zorder=3)
    ax.scatter([p["hardware_cost"] for p in hu], [p["g_net"] for p in hu], s=56, marker="s", color=HUMAN_COLOR,
               edgecolor="white", linewidth=1.0, label="Human circuits (re-sized)", zorder=4)
    for p in hu:
        ax.annotate(p["name"], (p["hardware_cost"], p["g_net"]), xytext=(6, -10), textcoords="offset points",
                    fontsize=7, color=INK)
    front = sorted((p for p in pts if p["on_front"]), key=lambda p: p["hardware_cost"])
    if len(front) > 1:
        ax.step([p["hardware_cost"] for p in front], [p["g_net"] for p in front], where="post", color=INK2,
                linewidth=1.0, zorder=2, label="Pareto front")
    if bar:
        x1 = ax.get_xlim()[1]
        for y, lab, ls in ((bar, f"human bar {bar:.2f}", ":"), (margin * bar, f"win line {margin:.2f}x", "--")):
            ax.axhline(y, color=INK2, linewidth=1.0, linestyle=ls, zorder=1)
            ax.text(x1, y, f" {lab}", va="bottom", ha="right", fontsize=7, color=INK2)
    ax.set_xlabel("hardware cost (switches + comparators + timers + capacitors + L/100 uH)", fontsize=8, color=INK2)
    ax.set_ylabel("G = (P_out - P_ctrl) / P_FBR*", fontsize=8, color=INK2)
    ax.legend(frameon=False, fontsize=7, labelcolor=INK2, loc="lower right")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return True


def _llm_table(path: Path) -> List[str]:
    if not path.exists():
        return ["(no LLM calls yet)"]
    by = {}
    with path.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            d = by.setdefault(r["role"], {"calls": 0, "errors": 0, "seconds": 0.0, "out_tokens": 0, "in_tokens": 0})
            d["calls"] += 1
            d["errors"] += bool(r.get("error"))
            d["seconds"] += float(r.get("seconds") or 0)
            d["out_tokens"] += int(float(r.get("completion_tokens") or 0))
            d["in_tokens"] += int(float(r.get("prompt_tokens") or 0))
    lines = ["| role | calls | errors | mean s | prompt tokens | completion tokens |", "|---|---|---|---|---|---|"]
    for role, d in sorted(by.items()):
        lines.append(f"| {role} | {d['calls']} | {d['errors']} | {d['seconds'] / max(1, d['calls']):.1f} | "
                     f"{d['in_tokens']} | {d['out_tokens']} |")
    return lines


def write_report(out_dir) -> Path:
    out = Path(out_dir)
    state = _load(out / "state.json", {}) or {}
    cal = _load(out / "calibration.json", {}) or {}
    outcome = _load(out / "outcome.json", {}) or {}
    human = state.get("human") or cal.get("human_bar") or {}
    archive = sorted((state.get("archive") or {}).get("entries", []), key=lambda e: -e.get("g_net", 0))
    margin = (state.get("config") or {}).get("win_margin", 1.10)
    bar = human.get("bar")
    pts = pareto_points(archive, human)
    with (out / "pareto.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=PARETO_FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(pts)
    png = _plot(pts, bar, margin, out / "pareto.png")

    L = [f"# Beat-the-human run: {state.get('arena', cal.get('arena', '?'))}", ""]
    if cal.get("fake"):
        L += ["**FAKE RUN**: scripted model and an analytic stand-in for LTspice. These numbers are not circuit "
              "simulations.", ""]
    L += ["## Human bar", "",
          f"- Paper (JSSC 2024 SSHI, measured): G = {_fmt(human.get('g_paper'))}; "
          f"JSSC 2025 BMRR reported FOM {_fmt(human.get('g_bmrr_paper'))} (context only, not rebuilt)",
          f"- Rebuilt and re-sized here with the same CMA-ES budget: G = {_fmt(bar)} ({human.get('best')})",
          f"- Win line: G >= {margin:.2f} x bar = {_fmt(margin * bar if bar else None)}, audit passed, "
          f"Monte Carlo median >= bar, hardware within the class",
          f"- Calibration: passed = {cal.get('passed')}; errors {json.dumps(cal.get('errors', {}))}; "
          f"smaller inductors, context only (not gated): {json.dumps(cal.get('context_errors', {}))}", ""]
    for name, c in (human.get("circuits") or {}).items():
        L.append(f"  - {name}: rebuilt G {_fmt(c.get('g_rebuilt'))}, re-sized G {_fmt(c.get('g_resized'))} at "
                 f"V_rect {_fmt(c.get('vrect'), 2)} V")
    stats = state.get("stats", {})
    L += ["", "## Progress", "",
          f"- generations: {state.get('generation')}, hours used: {_fmt((state.get('elapsed_s') or 0) / 3600, 2)}, "
          f"stop: {outcome.get('stop_reason', 'running')}",
          "- " + ", ".join(f"{k} {v}" for k, v in stats.items()), ""]
    wins = state.get("wins") or []
    L += ["## Wins", ""]
    if not wins:
        L += ["No circuit has beaten the bar yet.", ""]
    else:
        L += ["Novelty is screened against five classic circuits (FBR, parallel and series SSHI, SECE, doubler) "
              "by structure. **The user confirms novelty against the literature before any paper claim.**", "",
              "| name | G | x bar | MC median | novelty | generation |", "|---|---|---|---|---|---|"]
        by_hash = {e.get("hash"): e for e in archive}
        for w in wins:
            e = by_hash.get(w["hash"]) or {}
            L.append(f"| {w['name']} | {w['g_net']:.3f} | {w['ratio']:.3f} | {_fmt(w.get('mc_median'))} | "
                     f"{_novelty(e) if e else '-'} | {w.get('generation')} |")
        L.append("")
        for w in wins:
            e = by_hash.get(w["hash"]) or {}
            L += [f"### {w['name']}", "", f"Mechanism (the operator's notes): {(e.get('notes') or '-').strip()}", "",
                  f"Analyst: {(e.get('diagnosis') or '-').strip()}", ""]
    L += ["## Archive (best per cell)", "",
          "| name | G | in class | L uH | switches | phases | MC median | Voc 1.5 V | f -5 % | f +5 % | novelty |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for e in archive[:40]:
        hw, mc = e.get("hardware") or {}, e.get("mc") or {}
        sw = mc.get("sweep") or {}
        L.append(f"| {e.get('name')} | {_fmt(e.get('g_net'))} | {e.get('in_class')} | "
                 f"{_fmt((hw.get('l_total_h') or 0) * 1e6, 1)} | {hw.get('n_switch')} | {hw.get('n_phase')} | "
                 f"{_fmt(mc.get('median'))} | {_fmt(sw.get('voc1.5'))} | {_fmt(sw.get('f0.95'))} | "
                 f"{_fmt(sw.get('f1.05'))} | {_novelty(e)} |")
    L += ["", "## Pareto front", "",
          f"`pareto.csv` ({len(pts)} points, {sum(p['on_front'] for p in pts)} on the front)"
          + ("; plot `pareto.png`" if png else "; matplotlib not installed, no plot"), "",
          "| source | name | G | hardware cost |", "|---|---|---|---|"]
    for p in pts:
        if p["on_front"]:
            L.append(f"| {p['source']} | {p['name']} | {_fmt(p['g_net'])} | {p['hardware_cost']} |")
    nb = state.get("notebook") or []
    L += ["", "## Lab notebook (latest lessons)", ""] + [f"- {n}" for n in nb[-20:]] + [""]
    L += ["## LLM usage", ""] + _llm_table(out / "llm_calls.csv") + [""]
    (out / "report.md").write_text("\n".join(L), encoding="utf-8")
    return out / "report.md"


if __name__ == "__main__":
    print(write_report(sys.argv[1] if len(sys.argv) > 1 else "."))
