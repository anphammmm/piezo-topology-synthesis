"""Draw the six-specification benchmark figure (runs/bench3) for the paper (needs matplotlib, no pandas).

    py tools/paper_bench3_figures.py [experiments.csv | git:<rev>] [out_dir]

Defaults: ``runs/bench3/experiments.csv`` if it exists in the working tree, otherwise
``git show origin/results:runs/bench3/experiments.csv``; output goes to ``paper/generated``.

fig_bench3.pdf/.png (IEEE double-column width, 7.16 in):
  (a) runs meeting the search specification per specification P1-P6 (10 seeds per bar) for the
      unhinted LLM (full), the hinted LLM, the 12-circuit template library, one-shot prompting and the best
      classical structure optimiser per specification (max over SA/GA/UCT/random). The solid bar is the
      number of runs meeting the search specification; the hatched overlay is the subset that also passed
      all four held-out conditions.
  (b) empirical cumulative solve curve: fraction of the 60 runs per arm that met the search specification
      within x LTspice simulations (first_met_sims), with the median per-run simulation spend of full vs the
      pooled classical arms marked.

Every plotted count is cross-checked against paper/generated/tab_bench.tex and tab_classic.tex when those
files exist; a mismatch aborts with a non-zero exit code.
"""
from __future__ import annotations

import csv
import io
import re
import statistics
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SPECS = ["P1", "P2", "P3", "P4", "P5", "P6"]
CLASSICAL = ["sa", "ga", "uct", "random"]
SEEDS = set(range(1, 11))
X_MAX = 3250  # axis limit; just above the classical arms' median spend (~3170 simulations per run)

# Okabe-Ito colour-blind-safe palette
COL = {
    "full": "#D55E00",      # vermillion (our method, unhinted)
    "hinted": "#E69F00",    # orange (our method, hinted prompt)
    "template": "#009E73",  # bluish green
    "oneshot": "#CC79A7",   # reddish purple
    "classical": "#0072B2", # blue
    "sa": "#0072B2",
}
LABEL = {
    "full": "full (LLM, neutral prompt)",
    "hinted": "hinted (LLM, hinted prompt)",
    "template": "template (12 circuits, no LLM)",
    "oneshot": "oneshot (single LLM call)",
    "classical": "classical (best of SA/GA/UCT/random)",
}
BAR_ARMS = ["full", "hinted", "template", "oneshot", "classical"]


# ----------------------------------------------------------------------------------------------- data
def load_rows(src: str | None) -> tuple[list[dict], str]:
    if src and not src.startswith("git:"):
        p = Path(src)
        return list(csv.DictReader(p.open(encoding="utf-8-sig"))), str(p)
    local = REPO / "runs" / "bench3" / "experiments.csv"
    if src is None and local.exists():
        return list(csv.DictReader(local.open(encoding="utf-8-sig"))), str(local)
    rev = src[4:] if src else "origin/results"
    spec = f"{rev}:runs/bench3/experiments.csv"
    txt = subprocess.run(["git", "-C", str(REPO), "show", spec], check=True,
                         capture_output=True, text=True, encoding="utf-8").stdout
    return list(csv.DictReader(io.StringIO(txt.lstrip("\ufeff")))), f"git show {spec}"


def _met(r):
    return r["met_search"] == "True"


def _all(r):
    return r["met_search"] == "True" and r["met_all"] == "True"


def counts(rows):
    """{(spec, arm): (n_search, n_heldout, n_runs)} for seeds 1-10, incl. the classical best-of arm."""
    out = {}
    arms = sorted({r["variant"] for r in rows})
    for s in SPECS:
        for a in arms:
            rs = [r for r in rows if r["spec"] == s and r["variant"] == a and int(r["seed"]) in SEEDS]
            out[(s, a)] = (sum(map(_met, rs)), sum(map(_all, rs)), len(rs))
        best = max(CLASSICAL, key=lambda a: (out[(s, a)][0], out[(s, a)][1]))
        out[(s, "classical")] = out[(s, best)]
    return out


def first_sims(rows, arm):
    rs = [r for r in rows if r["variant"] == arm and int(r["seed"]) in SEEDS]
    return sorted(int(float(r["first_met_sims"])) for r in rs if _met(r)), len(rs)


def median_sims(rows, arms):
    return statistics.median(float(r["n_sims"]) for r in rows
                             if r["variant"] in arms and int(r["seed"]) in SEEDS)


# ------------------------------------------------------------------------------------- cross-check
def cross_check(rows, cnt) -> list[str]:
    errs = []
    tb = REPO / "paper" / "generated" / "tab_bench.tex"
    if tb.exists():
        lines = tb.read_text(encoding="utf-8").splitlines()
        hdr = next(l for l in lines if l.startswith("Spec &"))
        arms = [c.strip(" \\") for c in hdr.split("&")[2:]]
        for l in lines:
            m = re.match(r"(P\d) &", l)
            if not m:
                continue
            cells = [c.strip(" \\") for c in l.split("&")[2:]]
            for a, c in zip(arms, cells):
                mm = re.match(r"(\d+)/(\d+) \((\d+)\)(?:, (\d+))?", c)
                n, tot, ho, med = int(mm[1]), int(mm[2]), int(mm[3]), mm[4]
                got = cnt[(m[1], a)]
                if (n, ho, tot) != got:
                    errs.append(f"tab_bench {m[1]}/{a}: table {(n, ho, tot)} vs csv {got}")
                if med is not None:
                    fs = [float(r["first_met_sims"]) for r in rows if r["spec"] == m[1]
                          and r["variant"] == a and int(r["seed"]) in SEEDS and _met(r)]
                    if round(statistics.median(fs)) != int(med):
                        errs.append(f"tab_bench {m[1]}/{a}: median {med} vs csv {statistics.median(fs)}")
    tc = REPO / "paper" / "generated" / "tab_classic.tex"
    if tc.exists():
        for l in tc.read_text(encoding="utf-8").splitlines():
            m = re.match(r"(\w+) & (\d+)/(\d+) & (\d+)/(\d+) &", l)
            if not m or m[1] == "Arm":
                continue
            a = m[1]
            n = sum(cnt[(s, a)][0] for s in SPECS)
            ho = sum(cnt[(s, a)][1] for s in SPECS)
            tot = sum(cnt[(s, a)][2] for s in SPECS)
            if (n, ho, tot) != (int(m[2]), int(m[4]), int(m[3])):
                errs.append(f"tab_classic {a}: table {m[2]}/{m[3]} ({m[4]}) vs csv {n}/{tot} ({ho})")
    return errs


# -------------------------------------------------------------------------------------------- plot
def main(argv=None) -> int:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch

    argv = sys.argv[1:] if argv is None else argv
    rows, src = load_rows(argv[0] if argv else None)
    out = Path(argv[1]) if len(argv) > 1 else REPO / "paper" / "generated"
    out.mkdir(parents=True, exist_ok=True)
    cnt = counts(rows)
    errs = cross_check(rows, cnt)
    if errs:
        print("cross-check FAILED:\n  " + "\n  ".join(errs), file=sys.stderr)
        return 1
    print(f"read {len(rows)} runs from {src}; counts agree with tab_bench.tex / tab_classic.tex")

    plt.rcParams.update({
        "font.family": "serif", "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
        "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7.5,
        "ytick.labelsize": 7.5, "legend.fontsize": 7.5, "axes.linewidth": 0.6,
        "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.major.size": 2.5,
        "ytick.major.size": 2.5, "axes.spines.top": False, "axes.spines.right": False,
        "pdf.fonttype": 42, "ps.fonttype": 42, "hatch.linewidth": 0.6, "hatch.color": "white",
    })
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.16, 2.45),
                                 gridspec_kw={"width_ratios": [1.72, 1.0], "wspace": 0.33})

    # ---- (a) per-specification success
    n_arm = len(BAR_ARMS)
    w = 0.9 / n_arm
    for i, a in enumerate(BAR_ARMS):
        xs = [k + (i - (n_arm - 1) / 2) * w for k in range(len(SPECS))]
        ns = [cnt[(s, a)][0] for s in SPECS]
        hs = [cnt[(s, a)][1] for s in SPECS]
        ax.bar(xs, ns, w * 0.80, color=COL[a], edgecolor=COL[a], lw=0.4, zorder=2)
        ax.bar(xs, hs, w * 0.80, color="none", edgecolor="white", hatch="//////", lw=0, zorder=3)
        for x, n, s in zip(xs, ns, SPECS):
            if s == "P5":
                continue
            ax.text(x, n + 0.15, str(n), ha="center", va="bottom", fontsize=4.9,
                    color="#222222" if n else "#a0a0a0", zorder=4)
    ax.text(SPECS.index("P5"), 0.45, "unsolved by\nevery arm", ha="center", va="bottom",
            fontsize=6.3, color="#555555", style="italic", linespacing=1.0)
    ax.set_xticks(range(len(SPECS)))
    ax.set_xticklabels(SPECS)
    ax.tick_params(axis="x", length=0, pad=3)
    ax.set_xlim(-0.52, len(SPECS) - 0.48)
    ax.set_ylim(0, 11.3)
    ax.set_yticks(range(0, 11, 2))
    ax.set_ylabel("Runs meeting the spec (of 10 seeds)")
    ax.grid(axis="y", lw=0.3, color="#cccccc", zorder=0)
    ax.set_axisbelow(True)
    ax.set_title("(a) Success per specification", fontsize=8.5, pad=4, loc="left", x=-0.12)

    # ---- (b) cumulative solve curve
    order = ["hinted", "full", "template", "oneshot", "sa"]
    ends = {}
    for a in order:
        fs, n = first_sims(rows, a)
        xs = [0] + fs + [X_MAX]
        ys = [0] + [(k + 1) / n for k in range(len(fs))] + [len(fs) / n]
        bx.step(xs, ys, where="post", color=COL[a], lw=1.5 if a in ("full", "hinted") else 1.2,
                ls="--" if a == "sa" else "-", zorder=3, solid_joinstyle="miter")
        ends[a] = (len(fs), n)
    zero = [a for a in CLASSICAL if not first_sims(rows, a)[0]]
    # direct labels at the right end (y nudged apart where curves end close together)
    ytxt = {a: ends[a][0] / ends[a][1] for a in order}
    ytxt["full"] += 0.022
    ytxt["template"] -= 0.022
    ytxt["sa"] += 0.012
    names = {"hinted": "hinted", "full": "full", "template": "template", "oneshot": "oneshot",
             "sa": "SA"}
    for a in order:
        bx.annotate(f"{names[a]} {ends[a][0]}/{ends[a][1]}", xy=(X_MAX, ytxt[a]),
                    xytext=(3, 0), textcoords="offset points", va="center", ha="left",
                    fontsize=6.8, color=COL[a], annotation_clip=False)
    bx.annotate(", ".join(z.upper() if z != "random" else z for z in zero) + " 0/60",
                xy=(X_MAX, -0.012), xytext=(3, 0), textcoords="offset points", va="center",
                ha="left", fontsize=6.8, color="#666666", annotation_clip=False)
    # median simulation spend per run: full vs pooled classical arms
    m_full, m_cls = median_sims(rows, ["full"]), median_sims(rows, CLASSICAL)
    ya = 0.715
    for xv, c in ((m_full, COL["full"]), (m_cls, COL["classical"])):
        bx.plot([xv, xv], [0, ya], ls=":", lw=0.8, color=c, zorder=1)
    bx.annotate("", xy=(m_full, ya), xytext=(m_cls, ya),
                arrowprops=dict(arrowstyle="<->", lw=0.7, color="#333333", shrinkA=0, shrinkB=0))
    bx.text((m_full + m_cls) / 2, ya + 0.022,
            f"median simulations per run\nfull {m_full:.0f} vs classical {m_cls:.0f} "
            f"({m_cls / m_full:.1f}$\\times$ reduction)", ha="center", va="bottom", fontsize=5.85,
            color="#333333", linespacing=1.05, zorder=4,
            bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none"))
    bx.set_xlim(0, X_MAX)
    bx.set_ylim(-0.025, 0.83)
    bx.set_xticks(range(0, 3001, 500))
    bx.set_yticks([0, 0.2, 0.4, 0.6, 0.8])
    bx.set_xlabel("LTspice simulations to first success")
    bx.set_ylabel("Fraction of 60 runs solved")
    bx.grid(lw=0.3, color="#cccccc", zorder=0)
    bx.set_axisbelow(True)
    bx.set_title("(b) Cumulative solve curve (P1–P6 pooled)", fontsize=8.5, pad=4, loc="left", x=-0.2)

    # ---- shared legend
    handles = [Patch(facecolor=COL[a], edgecolor=COL[a], label=LABEL[a]) for a in BAR_ARMS]
    handles += [Patch(alpha=0, label=" "),  # keeps the two pattern keys together in column 4
                Patch(facecolor="#7f7f7f", edgecolor="#7f7f7f", label="(a) search spec met"),
                Patch(facecolor="#7f7f7f", edgecolor="white", hatch="//////",
                      label="(a) also all 4 held-out met")]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.985), ncol=4,
               frameon=False, handlelength=1.4, handleheight=0.9, columnspacing=1.2,
               handletextpad=0.45, borderaxespad=0.0)

    fig.savefig(out / "fig_bench3.pdf", bbox_inches="tight", pad_inches=0.02)
    fig.savefig(out / "fig_bench3.png", dpi=300, bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    for a in BAR_ARMS:
        print(f"  {a:9s} search " + " ".join(f"{s}:{cnt[(s, a)][0]}({cnt[(s, a)][1]})" for s in SPECS))
    for a in order:
        print(f"  {a:9s} solved {ends[a][0]}/{ends[a][1]}; first_met_sims {first_sims(rows, a)[0]}")
    print(f"  median sims/run full {m_full:.0f}, classical {m_cls:.0f} ({m_cls / m_full:.2f}x)")
    print(f"wrote {out / 'fig_bench3.pdf'} and .png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
