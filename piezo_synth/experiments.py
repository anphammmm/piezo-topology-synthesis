"""Aggregate many runs (variants x seeds) and write the paper's tables.

    python -m piezo_synth.experiments runs/exp --paper paper/generated --smoke runs/smoke

Every run folder below the root that has outcome.json counts; its variant is the --label it was run
with (run_meta.json), else the name of its parent folder. Tables for which no data exist say
"pending" instead of showing numbers.
"""
from __future__ import annotations

import argparse
import csv
import json
import statistics
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from . import spec
from .spec import SIZE_CAP
from . import stats as _stats

PENDING = r"\textit{pending: no runs yet}"

# The paper's comparison: config overrides and extra command-line arguments per variant. Every
# variant shares the base config (and with it the simulation budget max_sims).
VARIANTS: Dict[str, Tuple[dict, str]] = {
    "full": ({}, ""),
    "no_screen": ({"screen": False}, ""),
    "no_diag": ({"diagnostics": False}, ""),
    "single": ({"proposals_per_round": 1, "max_rounds": 24}, ""),
    "coord": ({"sizer": "coord"}, ""),
    "no_think": ({"think": False}, ""),
    # stopped only by the simulation budget or the wall clock, like a model run that never succeeds
    "random": ({"stagnation": 10 ** 6, "max_rounds": 10 ** 4}, "--baseline random"),
    # known interface families (with and without a zener clamp), same screen, sizing cap and budget
    "template": ({"stagnation": 10 ** 6, "max_rounds": 10 ** 4, "drain_top": 12}, "--baseline template"),
    # one model call, no feedback: its proposals get the same screen and sizing budget
    "oneshot": ({"drain_top": 3, "stagnation": 10 ** 6}, "--baseline oneshot"),
    # classical structure optimisers with score feedback (simulated annealing, genetic algorithm, UCT tree
    # search): stopped only by the simulation budget, the wall clock or the spec, like random
    "sa": ({"stagnation": 10 ** 6, "max_rounds": 10 ** 4}, "--baseline sa"),
    "ga": ({"stagnation": 10 ** 6, "max_rounds": 10 ** 4}, "--baseline ga"),
    "uct": ({"stagnation": 10 ** 6, "max_rounds": 10 ** 4}, "--baseline uct"),
    # Q1 controls (E2, E3). template_v2: the library with a true boost SECE and a flying-capacitor SSHC (the
    # template arm's SECE is a buck stage and its SSHC never inverts). *_ms: the library as a multi-start
    # evolution strategy that spends the whole budget (value restarts, each sized in full before the next round)
    # instead of stopping once every template was sized once. seeded_sa / seeded_ga: SA and GA that start from
    # the twelve templates instead of random structures.
    "template_v2": ({"stagnation": 10 ** 6, "max_rounds": 10 ** 4, "drain_top": 12}, "--baseline template_v2"),
    "template_ms": ({"stagnation": 10 ** 6, "max_rounds": 10 ** 4, "drain_top": 12, "async_sizing": False},
                    "--baseline template_ms"),
    "template_v2_ms": ({"stagnation": 10 ** 6, "max_rounds": 10 ** 4, "drain_top": 12, "async_sizing": False},
                       "--baseline template_v2_ms"),
    "seeded_sa": ({"stagnation": 10 ** 6, "max_rounds": 10 ** 4}, "--baseline seeded_sa"),
    "seeded_ga": ({"stagnation": 10 ** 6, "max_rounds": 10 ** 4}, "--baseline seeded_ga"),
    "audit": ({"screen_audit": True}, ""),
    # prompt-leakage control: the original prompt, whose JSON example is the SSHI branch and which gives
    # the switch-timing formula and the bridge and zener-clamp wiring (every other variant is neutral)
    "hinted": ({"hinted_prompt": True}, ""),
    # latency-hiding control: no sizing while the model thinks; every live structure is sized after the round
    "sync_sizing": ({"async_sizing": False}, ""),
}
# arms that exist only for the benchmark runs: the default P1 campaign (runs/exp) leaves them out
BENCH_ONLY_VARIANTS = {"hinted", "template", "oneshot", "sync_sizing", "sa", "ga", "uct", "template_v2", "template_ms",
                       "template_v2_ms", "seeded_sa", "seeded_ga"}
CAMPAIGN_BASE = {"max_sims": 3000, "wall_clock_s": 3600, "mc_samples": 16,
                 "size_budget": SIZE_CAP}


def write_campaign_configs(root, base: Optional[dict] = None) -> Dict[str, Path]:
    """runs/exp/<variant>.json for every variant; returns their paths."""
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    out = {}
    for name, (over, _extra) in VARIANTS.items():
        p = root / f"{name}.json"
        p.write_text(json.dumps(dict(CAMPAIGN_BASE if base is None else base, **over), indent=1), encoding="utf-8")
        out[name] = p
    return out


def campaign_loop(name: str, seeds, root: str = "runs/exp") -> str:
    """Shell command running one variant's seeds in turn, skipping seeds already finished.
    Contains no single quotes, so it can be wrapped in bash -c '...'."""
    extra = VARIANTS[name][1]
    return " ; ".join(
        f"( test -f {root}/{name}/seed{s}/outcome.json || python3 -u -m piezo_synth.run --config {root}/{name}.json "
        f"--label {name} --seed {s} {extra} --out {root}/{name}/seed{s} > {root}/{name}-seed{s}.log 2>&1 )"
        for s in seeds)

# The benchmark: every spec of spec.SPECS with these variants (one cluster job per spec).
# Benchmark v2: every variant uses the neutral prompt except hinted (the original prompt); coord was
# dropped (the P1 campaign compares the sizers) and random runs fewer seeds (0/5 on P1).
BENCH_VARIANTS = ["full", "no_screen", "no_diag", "hinted", "random"]
BENCH_ROOT = "runs/bench2"
BENCH_RANDOM_SEEDS = 3


def bench_loop(spec_name: str, variants, seeds, root: str = BENCH_ROOT) -> str:
    """Shell command running one spec's variants and seeds in turn, skipping runs already finished.
    The variant configs are root/<variant>.json (write_campaign_configs(root)). No single quotes."""
    parts = []
    for v in variants:
        extra = VARIANTS[v][1]
        for s in (list(seeds)[:BENCH_RANDOM_SEEDS] if v == "random" else seeds):
            d = f"{root}/{spec_name}/{v}/seed{s}"
            parts.append(f"( test -f {d}/outcome.json || python3 -u -m piezo_synth.run --spec {spec_name} "
                         f"--config {root}/{v}.json --label {v} --seed {s} {extra} --out {d} "
                         f"> {root}/{spec_name}-{v}-seed{s}.log 2>&1 )")
    return " ; ".join(parts)


# Benchmark 3: six specs, five main arms with 10 seeds each, ablations on three specs (seeds 11-30, which
# are new: seeds 1-10 of full are the main arm's), and the uvlo controller model on P1 and P4.
BENCH3_ROOT = "runs/bench3"
BENCH3_ARMS = {"full": 10, "hinted": 10, "oneshot": 10, "template": 10, "random": 10}
BENCH3_ABLATION = {"specs": ["P2", "P4", "P5"], "arms": ["full", "no_screen", "no_diag", "sync_sizing"],
                   "seeds": range(11, 31)}
BENCH3_UVLO_SPECS = ["P1", "P4"]
# each ablation spec is two jobs (seed blocks), so one job is 40 serial runs and fits the 36 h timeout
BENCH3_ABLATION_BLOCKS = {"a": range(11, 21), "b": range(21, 31)}
# classical optimisers on every spec (a separate wave; "all" keeps the original 14 jobs)
BENCH3_CLASSIC_ARMS = {"sa": 10, "ga": 10, "uct": 10}
# Q1 wave (W1-E2/E3): corrected templates on every spec; multi-start templates and template-seeded SA/GA on the
# specs where the model's edge is in question
BENCH3_Q1 = {"template_v2": list(spec.SPECS), "template_ms": ["P2", "P3", "P5"], "seeded_sa": ["P2", "P3", "P5"],
             "seeded_ga": ["P2", "P3", "P5"]}
BENCH3_Q1_SEEDS = range(1, 11)
BENCH3_PARTS = ("all", "main", "ablation", "uvlo", "classic", "q1")
INCOMPLETE = ".incomplete-"      # marker of a seed folder moved aside by the resume guard


def _bench3_run(spec_name: str, arm: str, variant: str, s: int, controller: Optional[str] = None) -> str:
    """One run. Skipped if it has outcome.json; a seed folder without one (a killed run) is moved aside, never
    deleted, before the rerun. No ' ; ' inside, so a job command splits cleanly into runs."""
    extra = VARIANTS[variant][1] + (f" --controller {controller}" if controller else "")
    d = f"{BENCH3_ROOT}/{spec_name}/{arm}/seed{s}"
    return (f"( test -f {d}/outcome.json || ( ( test ! -d {d} || mv {d} {d}{INCOMPLETE}$(date +%Y%m%d%H%M%S) ) && "
            f"python3 -u -m piezo_synth.run --spec {spec_name} "
            f"--config {BENCH3_ROOT}/{variant}.json --label {arm} --seed {s} {extra} --out {d} "
            f"> {BENCH3_ROOT}/{spec_name}-{arm}-seed{s}.log 2>&1 ) )")


def _bench3_loop(spec_name: str, arm: str, variant: str, seeds, controller: Optional[str] = None) -> str:
    """The runs of one arm of one spec; arm names the folder and --label, variant picks the config and flags."""
    return " ; ".join(_bench3_run(spec_name, arm, variant, s, controller) for s in seeds)


def _bench3_seed_major(spec_name: str, arms: List[str], seeds) -> str:
    """For each seed, every arm in turn, so the arms of a job see the same model load over time."""
    return " ; ".join(_bench3_run(spec_name, a, a, s) for s in seeds for a in arms)


def bench3_jobs(part: str = "all") -> List[Tuple[str, str]]:
    """(job name, shell command) of benchmark 3: 560 runs in 14 jobs (6 main, 6 ablation seed blocks, 2 uvlo).
    part selects a wave: all, main, ablation or uvlo. No single quotes. Needs write_campaign_configs first."""
    if part not in BENCH3_PARTS:
        raise ValueError(f"part must be one of {BENCH3_PARTS}")
    jobs = []
    if part in ("all", "main"):
        n = max(BENCH3_ARMS.values())
        assert all(v == n for v in BENCH3_ARMS.values())     # seed-major order needs equal seed counts
        for sp in spec.SPECS:
            jobs.append((f"piezo-bench3-{sp.lower()}", _bench3_seed_major(sp, list(BENCH3_ARMS), range(1, n + 1))))
    if part in ("all", "ablation"):
        for sp in BENCH3_ABLATION["specs"]:
            for blk, seeds in BENCH3_ABLATION_BLOCKS.items():
                jobs.append((f"piezo-bench3-abl-{sp.lower()}-{blk}",
                             _bench3_seed_major(sp, list(BENCH3_ABLATION["arms"]), seeds)))
    if part == "classic":
        n = max(BENCH3_CLASSIC_ARMS.values())
        for sp in spec.SPECS:
            jobs.append((f"piezo-bench3-classic-{sp.lower()}",
                         _bench3_seed_major(sp, list(BENCH3_CLASSIC_ARMS), range(1, n + 1))))
    if part == "q1":
        for sp in spec.SPECS:
            arms = [a for a, specs in BENCH3_Q1.items() if sp in specs]
            if arms:
                jobs.append((f"piezo-bench3-q1-{sp.lower()}", _bench3_seed_major(sp, arms, BENCH3_Q1_SEEDS)))
    if part in ("all", "uvlo"):
        for sp in BENCH3_UVLO_SPECS:
            jobs.append((f"piezo-bench3-uvlo-{sp.lower()}",
                         _bench3_loop(sp, "full_uvlo", "full", range(1, 11), controller="uvlo")))
    return jobs


def bench3_names_to_cancel(jobs_jsonl_lines, part: str = "all") -> List[str]:
    """Job names in runs/jobs.jsonl that the wave `part` will resubmit (and only those), without repeats.
    Other bench3 jobs, e.g. the main jobs while the ablation wave starts, are left running."""
    wanted = {n for n, _ in bench3_jobs(part)}
    found: List[str] = []
    for line in jobs_jsonl_lines:
        try:
            name = json.loads(line).get("name", "")
        except (ValueError, AttributeError):
            continue
        if name in wanted and name not in found:
            found.append(name)
    return found


def _seed_of(d: Path) -> int:
    try:
        return int(d.name[4:])
    except ValueError:
        return 1 << 30


def _runs_of(root, spec_name: str, arm: str) -> List[Path]:
    """Run folders of one arm that have outcome.json and a selected circuit, lowest seed first."""
    base = Path(root) / spec_name / arm
    runs = [d for d in base.glob("seed*") if INCOMPLETE not in d.name
            and (d / "outcome.json").exists() and (d / "selected" / "circuit.json").exists()]
    return sorted(runs, key=_seed_of)


def pick_mc_design(root, spec_name: str) -> Optional[Path]:
    """The run whose selected design gets the 200-sample Monte Carlo (first = lowest seed): the first full-arm run
    with met_all, else the first full-arm run with met_search, else the first run with met_search from the arms
    hinted, oneshot, template (in that order). None if there is none."""
    def first(arm, key):
        for d in _runs_of(root, spec_name, arm):
            if (_json(d / "outcome.json", {}) or {}).get(key):
                return d
        return None
    for arm, key in (("full", "met_all"), ("full", "met_search"), ("hinted", "met_search"),
                     ("oneshot", "met_search"), ("template", "met_search")):
        d = first(arm, key)
        if d:
            return d
    return None


def longh4_commands(root, spec_name: str, rel_to) -> List[str]:
    """One reproduce command (H4, 3 s) per selected design of a spec in root; paths relative to rel_to. Runs of the
    uvlo controller (arm full_uvlo, or run_meta.json controller uvlo) are re-simulated with --controller uvlo."""
    cmds = []
    for circ in sorted(Path(root).glob(f"{spec_name}/*/seed*/selected/circuit.json")):
        run = circ.parent.parent
        if INCOMPLETE in run.name:
            continue
        uvlo = run.parent.name == "full_uvlo" or (_json(run / "run_meta.json", {}) or {}).get("controller") == "uvlo"
        rel = run.relative_to(rel_to).as_posix()
        cmds.append(f"test -f {rel}/longH4/reproduce.json || python3 -u -m piezo_synth.reproduce "
                    f"{rel}/selected/circuit.json --spec {spec_name} --conditions H4 --tstop 3"
                    + (" --controller uvlo" if uvlo else "") + f" --out {rel}/longH4")
    return cmds


RUN_FIELDS = ["spec", "variant", "seed", "run", "stop_reason", "met_search", "met_all", "rounds", "n_proposals",
              "n_invalid", "n_duplicate", "n_topologies", "n_screen_pass", "n_sims", "n_screen_sims", "wall_s",
              "model_s", "model_calls", "prompt_tokens", "completion_tokens", "first_met_t", "first_met_sims",
              "heldout_pass", "mc_pass_all", "selected_name", "selected_origin", "sel_scalar", "worst_vout",
              "worst_pout_uw", "ref_selected", "worst_power_ratio", "sim_seconds", "max_sims"]


def _json(p: Path, default=None):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def _heldout_pass(run: Path, cid: str) -> Optional[int]:
    path = run / "candidates.csv"
    if not path.exists():
        return None
    with path.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r.get("id") == cid and r.get("split") == "heldout":
                return int(r["cond_pass"])
    return None


def _selected_perf(run: Path, cid: str, origin: Optional[str] = None) -> dict:
    """The arm's own best design on the search conditions: its scalar, its lowest mean output voltage and its
    lowest power into the load (vavg^2 / RL, in uW). That is the selected design, unless the run selected the
    reference circuit (nothing proposed beat it): then the best proposed design, so an arm is not credited with
    the reference's output. A failed simulation or a reversed output counts as no power. Runs written before
    measurements.csv existed leave the cells empty. worst_power_ratio is the dimensionless worst-condition
    min_c P_out / P_req = min_c (vavg / vout_min)^2, comparable across specs whose loads differ by 100x (None
    without the spec's vout_min in spec.json)."""
    perf = {"sel_scalar": None, "worst_vout": None, "worst_pout_uw": None, "ref_selected": origin == "reference",
            "worst_power_ratio": None}
    cand = run / "candidates.csv"
    if cand.exists():
        with cand.open(newline="", encoding="utf-8") as f:
            rows = [r for r in csv.DictReader(f) if r.get("split") == "search"]
        if origin == "reference":
            own = [r for r in rows if r.get("origin") not in ("reference", "audit")]
            best = max(own, key=lambda r: float(r.get("scalar") or "-inf"), default=None)
            cid = best["id"] if best else None
        row = next((r for r in rows if r.get("id") == cid), None)
        if row is not None:
            perf["sel_scalar"] = float(row["scalar"])
    if cid is None:
        return perf
    meas, sj = run / "measurements.csv", _json(run / "spec.json", {}) or {}
    rl = {c["id"]: c["rl"] for c in sj.get("conditions", []) if c.get("rl")}
    if not meas.exists() or not rl:
        return perf
    vs, ps = [], []
    with meas.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r.get("candidate") != cid or r.get("split") != "search" or r.get("condition") not in rl:
                continue
            try:
                v = float(r.get("vavg") or "nan") if str(r.get("sim_ok", "True")) == "True" else 0.0
            except ValueError:
                v = 0.0
            v = max(v, 0.0) if v == v else 0.0                         # NaN: not measured; reversed: no power
            vs.append(v)
            ps.append(v * v / rl[r["condition"]] * 1e6)
    if vs:
        perf["worst_vout"], perf["worst_pout_uw"] = min(vs), min(ps)
        vmin = next((c.get("limit") for c in sj.get("criteria") or [] if c.get("id") == "vout_min"), None)
        if vmin:
            perf["worst_power_ratio"] = min((v / vmin) ** 2 for v in vs)
    return perf


def _run_row(run: Path) -> Optional[dict]:
    outcome = _json(run / "outcome.json")
    if not outcome or outcome.get("stop_reason") == "smoke":
        return None
    meta = _json(run / "run_meta.json", {}) or {}
    cfg = _json(run / "config.json", {}) or {}
    t = _json(run / "timing.json", {}) or {}
    rob = _json(run / "robust.json")
    fm = outcome.get("first_met") or {}
    row = {"spec": meta.get("spec") or "P1", "variant": meta.get("label") or run.parent.name, "seed": meta.get("seed", cfg.get("seed")),
           "run": str(run), "stop_reason": outcome["stop_reason"], "met_search": bool(outcome["met_search"]),
           "met_all": bool(outcome["met_all"]), "first_met_t": fm.get("t"), "first_met_sims": fm.get("n_sims"),
           "heldout_pass": _heldout_pass(run, outcome["selected_id"]),
           "mc_pass_all": rob.get("pass_all") if rob else None,
           "selected_name": outcome.get("selected_name"), "selected_origin": outcome.get("selected_origin")}
    row.update(_selected_perf(run, outcome["selected_id"], outcome.get("selected_origin")))
    for k in ("rounds", "n_proposals", "n_invalid", "n_duplicate", "n_topologies", "n_screen_pass", "n_sims",
              "n_screen_sims", "wall_s", "model_s", "model_calls", "prompt_tokens", "completion_tokens",
              "sim_seconds"):
        row[k] = t.get(k)
    row["max_sims"] = cfg.get("max_sims")              # the run's simulation budget (0 or None: unlimited)
    return row


def _median(xs) -> Optional[float]:
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None


def _min(xs):
    xs = [x for x in xs if x is not None]
    return min(xs) if xs else None


def _max(xs):
    xs = [x for x in xs if x is not None]
    return max(xs) if xs else None


def fisher_two_sided(a: int, n_a: int, b: int, n_b: int) -> float:
    """Two-sided Fisher exact test for success counts a of n_a against b of n_b."""
    from math import comb
    k, n = a + b, n_a + n_b
    total = comb(n, k)
    def p(x):
        return comb(n_a, x) * comb(n_b, k - x) / total
    obs = p(a)
    lo, hi = max(0, k - n_b), min(k, n_a)
    return min(1.0, sum(p(x) for x in range(lo, hi + 1) if p(x) <= obs * (1 + 1e-9)))


def _min_of(seconds: Optional[float]) -> Optional[float]:
    return None if seconds is None else seconds / 60.0


def _mean(xs) -> Optional[float]:
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def _audits(runs: List[Path]) -> Tuple[int, int]:
    """(screen-rejected structures audited, of which sizing still met the spec)."""
    n = met = 0
    for run in runs:
        p = run / "events.jsonl"
        if not p.exists():
            continue
        for line in p.read_text(encoding="utf-8").splitlines():
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("kind") == "audit":
                n += 1
                met += bool(e.get("met"))
    return n, met


def aggregate(root) -> Tuple[List[dict], List[dict]]:
    root = Path(root)
    run_dirs = sorted(p.parent for p in root.rglob("outcome.json")
                      if INCOMPLETE not in str(p.relative_to(root))) if root.exists() else []
    runs = [r for r in (_run_row(d) for d in run_dirs) if r]
    by: Dict[str, List[dict]] = {}
    for r in runs:
        by.setdefault((r["spec"], r["variant"]), []).append(r)
    summary = []
    for (sp, v), rs in sorted(by.items()):
        props = sum(r["n_proposals"] or 0 for r in rs)
        summary.append({
            "spec": sp, "variant": v, "runs": len(rs),
            "success_rate": sum(r["met_search"] for r in rs) / len(rs),
            "met_all_rate": sum(r["met_all"] for r in rs) / len(rs),
            "median_sims_to_success": _median(r["first_met_sims"] for r in rs if r["met_search"]),
            "min_sims_to_success": _min(r["first_met_sims"] for r in rs if r["met_search"]),
            "max_sims_to_success": _max(r["first_met_sims"] for r in rs if r["met_search"]),
            "median_time_to_success_s": _median(r["first_met_t"] for r in rs if r["met_search"]),
            "median_sims": _median(r["n_sims"] for r in rs),
            "median_wall_s": _median(r["wall_s"] for r in rs),
            "median_model_s": _median(r["model_s"] for r in rs),
            "median_model_calls": _median(r["model_calls"] for r in rs),
            "successes": sum(r["met_search"] for r in rs),
            "successes_all": sum(r["met_all"] for r in rs),
            "mean_completion_tokens": _mean(r["completion_tokens"] for r in rs),
            "invalid_rate": (sum(r["n_invalid"] or 0 for r in rs) / props) if props else None,
            "screen_pass_rate": (sum(r["n_screen_pass"] or 0 for r in rs) /
                                 max(1, sum(r["n_topologies"] or 0 for r in rs))),
            "median_mc_pass": _median(r["mc_pass_all"] for r in rs),
            "mean_heldout_pass": _mean(r["heldout_pass"] for r in rs),
            "median_worst_vout": _median(r["worst_vout"] for r in rs),
            "median_worst_pout_uw": _median(r["worst_pout_uw"] for r in rs),
            "median_worst_power_ratio": _median(r.get("worst_power_ratio") for r in rs),
            "median_sim_cpu_s": _median(r.get("sim_seconds") for r in rs),
            "median_wall_min": _min_of(_median(r["wall_s"] for r in rs)),
            "median_model_min": _min_of(_median(r["model_s"] for r in rs)),
            "sims_per_success": (sum(r["n_sims"] or 0 for r in rs) / sum(r["met_search"] for r in rs)
                                 if any(r["met_search"] for r in rs) else None),
        })
    if root.exists():
        with (root / "experiments.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=RUN_FIELDS, extrasaction="ignore")
            w.writeheader()
            w.writerows(runs)
        if summary:
            with (root / "experiments_summary.csv").open("w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=list(summary[0]))
                w.writeheader()
                w.writerows(summary)
    return runs, summary


# ---------------------------------------------------------------- LaTeX

def tex(s) -> str:
    s = str(s)
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"),
                 ("_", r"\_"), ("{", r"\{"), ("}", r"\}"), ("~", r"\textasciitilde{}"), ("^", r"\^{}")):
        s = s.replace(a, b)
    s = s.replace("−", "$-$").replace("µ", r"$\mu$").replace("°", r"$^\circ$")
    return s.encode("ascii", "replace").decode("ascii")   # pdflatex-safe whatever else a label holds


def _num(v, fmt="{:.0f}", scale=1.0) -> str:
    return "--" if v is None else fmt.format(v * scale)


def _tabular(cols: str, head: List[str], rows: List[List[str]], ncols: int) -> str:
    lines = [r"\begin{tabular}{" + cols + "}", r"\toprule", " & ".join(head) + r" \\", r"\midrule"]
    if rows:
        lines += [" & ".join(r) + r" \\" for r in rows]
    else:
        lines.append(r"\multicolumn{" + str(ncols) + "}{c}{" + PENDING + r"} \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    return "\n".join(lines) + "\n"


def _conditions_table() -> str:
    rows = [[c.id, "search" if c.split == "search" else "held-out", tex(c.label), f"{c.ip * 1e6:g}", f"{c.freq:g}",
             f"{c.cp * 1e9:g}", f"{c.rl / 1e3:g}", f"{c.temp:g}"] for c in spec.CONDITIONS]
    return _tabular("llp{3.2cm}rrrrr", ["ID", "Set", "Description", r"$I_p$ ($\mu$A)", "$f$ (Hz)", "$C_p$ (nF)",
                                        r"$R_L$ (k$\Omega$)", r"$T$ ($^\circ$C)"], rows, 8)


def _criteria_table() -> str:
    sym = {">=": r"$\geq$", "<=": r"$\leq$"}
    rows = [[tex(c.id), tex(c.meas), f"{sym[c.op]} {c.limit:g} {tex(c.unit)}", tex(c.description)] for c in spec.CRITERIA]
    return _tabular("llrp{5.2cm}", ["Criterion", "Measure", "Requirement", "Meaning"], rows, 4)


VARIANT_ORDER = ["full", "no_screen", "no_diag", "single", "coord", "no_think", "hinted", "random"]


def _variants_table(summary: List[dict]) -> str:
    order = {v: k for k, v in enumerate(VARIANT_ORDER)}
    rows = []
    for s in sorted(summary, key=lambda s: order.get(s["variant"], 99)):
        rows.append([tex(s["variant"]), str(s["runs"]), _num(s["success_rate"], "{:.0f}\\%", 100),
                     _num(s["met_all_rate"], "{:.0f}\\%", 100), _range(s.get("median_sims_to_success"), s.get("min_sims_to_success"),
                                                          s.get("max_sims_to_success")),
                     _num(s["median_time_to_success_s"], "{:.0f}", 1 / 60), _num(s["median_sims"]),
                     _num(s["invalid_rate"], "{:.0f}\\%", 100), _num(s["median_mc_pass"], "{:.0f}\\%", 100)])
    return _tabular("lrrrrrrrr", ["Variant", "Runs", "Spec met", "+held-out", "Sims to success",
                                  "Min to success", "Sims", "Invalid", "MC pass"], rows, 9)


def _range(med, lo, hi) -> str:
    if med is None:
        return "--"
    if lo is None or hi is None or lo == hi:
        return _num(med)
    return f"{_num(med)} [{_num(lo)}--{_num(hi)}]"


def _audit_table(n: int, met: int) -> str:
    rows = [[str(n), str(met), _num((n - met) / n if n else None, "{:.0f}\\%", 100)]] if n else []
    return _tabular("rrr", ["Rejected and audited", "Met spec after sizing", "Correct rejections"], rows, 3)


def _cost_table(summary: List[dict]) -> str:
    order = {v: k for k, v in enumerate(VARIANT_ORDER)}
    rows = []
    for s in sorted(summary, key=lambda s: order.get(s["variant"], 99)):
        rows.append([tex(s["variant"]), _num(s.get("median_wall_s"), "{:.1f}", 1 / 60),
                     _num(s.get("median_model_s"), "{:.1f}", 1 / 60), _num(s.get("median_model_calls")),
                     _num(s.get("mean_completion_tokens"), "{:.1f}", 1e-3), _num(s.get("median_sims"))])
    return _tabular("lrrrrr", ["Variant", "Wall (min)", "Model (min)", "Model calls", "Completion tokens (k)",
                               "Sims"], rows, 6)


def _reference_table(smoke: Optional[Path]) -> str:
    """Reference (c0000) and witness (c0001) per condition, from a smoke-test run folder."""
    rows = []
    if smoke and (smoke / "measurements.csv").exists():
        with (smoke / "measurements.csv").open(newline="", encoding="utf-8") as f:
            meas = {(r["candidate"], r["condition"]): r for r in csv.DictReader(f)}
        passed: Dict[tuple, bool] = {}
        with (smoke / "checks.csv").open(newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                k = (r["candidate"], r["condition"])
                passed[k] = passed.get(k, True) and r["passed"].lower() == "true"
        for c in spec.CONDITIONS:
            cells = [c.id]
            for cid in ("c0000", "c0001"):
                m = meas.get((cid, c.id))
                if m is None or m.get("sim_ok", "").lower() != "true":
                    cells += ["--", "--", "--"]
                    continue
                v = float(m["vavg"]) if m.get("vavg") else None
                vmax = float(m["vmax"]) if m.get("vmax") else None
                cells += [_num(v, "{:.2f}"), _num(vmax, "{:.2f}"), "pass" if passed.get((cid, c.id)) else "fail"]
            rows.append(cells)
    return _tabular("l rrl rrl", ["Cond.", r"FBR $\bar V$", r"FBR $V_{max}$", "FBR", r"Witness $\bar V$",
                                   r"Witness $V_{max}$", "Witness"], rows, 7)


def _screen_validation_table(smoke: Optional[Path]) -> str:
    """Screen prediction (net power at 1.8 V vs the load's need) against the full 0.8 s simulation,
    for the reference (c0000) and the witness (c0001) on the screen conditions."""
    rows = []
    scr = _json(smoke / "smoke_screen.json") if smoke else None
    if scr and (smoke / "measurements.csv").exists():
        with (smoke / "measurements.csv").open(newline="", encoding="utf-8") as f:
            vavg = {(r["candidate"], r["condition"]): r.get("vavg") for r in csv.DictReader(f)
                    if r.get("split", "search") == "search"}
        vmin = next(c.limit for c in spec.CRITERIA if c.id == "vout_min")
        for cid, origin, label in (("c0000", "reference", "FBR"), ("c0001", "witness", "Witness")):
            for cond in sorted(scr[origin]["ratio"]):
                ratio = scr[origin]["ratio"][cond]
                pn = scr[origin]["p_net"].get(cond)
                gain = scr[origin]["gain"].get(cond)
                v = vavg.get((cid, cond))
                v = float(v) if v not in (None, "") else None
                rows.append([label, cond, _num(pn, "{:.1f}", 1e6), _num(scr[origin]["p_req"][cond], "{:.1f}", 1e6),
                             _num(ratio, "{:.0f}\\%", 100), _num(gain, "{:.2f}"),
                             r"$\geq$1.8 V" if ratio >= 1 else r"$<$1.8 V",
                             _num(v, "{:.2f} V"), "yes" if (v is not None and (v >= vmin) == (ratio >= 1)) else "no"])
    return _tabular("llrrrrlll", ["Circuit", "Cond.", r"$P_{net}$ ($\mu$W)", r"Need ($\mu$W)", "Ratio",
                                  r"$P_{net}/P^\star$", "Predicted", r"Simulated $\bar V$", "Agrees"], rows, 9)


def _macros(summary: List[dict], runs: List[dict], audit: Tuple[int, int]) -> str:
    def m(name, val):
        return "\\newcommand{\\" + name + "}{" + (val if val is not None else r"\textbf{[pending]}") + "}\n"
    full = next((s for s in summary if s["variant"] == "full"), None)
    rnd = next((s for s in summary if s["variant"] == "random"), None)
    out = m("NRuns", str(len(runs)) if runs else None)
    out += m("FullSuccess", _num(full["success_rate"], "{:.0f}\\%", 100) if full else None)
    out += m("RandomSuccess", _num(rnd["success_rate"], "{:.0f}\\%", 100) if rnd else None)
    out += m("FullSimsToSuccess", _num(full["median_sims_to_success"]) if full else None)
    out += m("RandomMedianSims", _num(rnd["median_sims"]) if rnd else None)
    if full and rnd:
        out += m("RandomVsFullP", "{:.3f}".format(fisher_two_sided(full["successes"], full["runs"],
                                                                    rnd["successes"], rnd["runs"])))
    else:
        out += m("RandomVsFullP", None)
    model = [s for s in summary if s["variant"] not in ("random",)]
    pairs = [fisher_two_sided(a[k], a["runs"], b[k], b["runs"])
             for i, a in enumerate(model) for b in model[i + 1:] for k in ("successes", "successes_all")]
    out += m("MinPairP", "{:.2f}".format(min(pairs)) if pairs else None)
    out += m("AuditN", str(audit[0]) if audit[0] else None)
    out += m("AuditMet", str(audit[1]) if audit[0] else None)
    return out


def write_paper_tables(gen_dir, root, smoke=None) -> None:
    gen = Path(gen_dir)
    gen.mkdir(parents=True, exist_ok=True)
    root = Path(root)
    runs, summary = aggregate(root)
    runs = [r for r in runs if r["spec"] == "P1"]
    summary = [s for s in summary if s["spec"] == "P1"]
    run_dirs = sorted(p.parent for p in root.rglob("outcome.json")
                      if INCOMPLETE not in str(p.relative_to(root))) if root.exists() else []
    audit = _audits(run_dirs)
    files = {"tab_conditions.tex": _conditions_table(), "tab_criteria.tex": _criteria_table(),
             "tab_variants.tex": _variants_table(summary), "tab_screen_audit.tex": _audit_table(*audit),
             "tab_cost.tex": _cost_table(summary),
             "tab_reference.tex": _reference_table(Path(smoke) if smoke else None),
             "tab_screen_validation.tex": _screen_validation_table(Path(smoke) if smoke else None),
             "macros.tex": _macros(summary, runs, audit)}
    for name, text in files.items():
        (gen / name).write_text(text, encoding="utf-8")


def invalid_warnings(summary: List[dict], threshold: float = 0.2) -> List[str]:
    """Spec/variant groups where more than `threshold` of the model's proposals were rejected before
    simulation: a prompt or syntax problem, not a design result (bench2 neutral-1: 75 %)."""
    return [f"WARNING: {s['spec']} {s['variant']}: {s['invalid_rate'] * 100:.0f} % of proposals invalid "
            f"(a prompt/syntax problem, not a design result)"
            for s in summary if s.get("invalid_rate") is not None and s["invalid_rate"] > threshold]


def _bench_table(summary: List[dict], variants=None) -> str:
    """Specs as rows, variants as columns: runs meeting the search spec / runs (and also held-out)."""
    specs = [sp for sp in spec.SPECS if any(s["spec"] == sp for s in summary)]
    variants = [v for v in (variants or BENCH_VARIANTS) if any(s["variant"] == v for s in summary)]
    cell = {(s["spec"], s["variant"]): s for s in summary}
    rows = []
    for sp in specs:
        row = [sp, tex(spec.SPECS[sp].title)]
        for v in variants:
            c = cell.get((sp, v))
            if c is None:
                row.append("--")
                continue
            med = c.get("median_sims_to_success")
            row.append(f"{c['successes']}/{c['runs']} ({c['successes_all']})"
                       + (f", {med:.0f}" if med is not None else ""))
        rows.append(row)
    return _tabular("ll" + "r" * len(variants), ["Spec", "Requirement"] + [tex(v) for v in variants], rows,
                    2 + max(1, len(variants)))


_DIGITS = ("Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine")


def _camel(v: str) -> str:
    """A variant name as part of a LaTeX macro name: CamelCase letters only (template_v2 -> TemplateVTwo; digits
    are not allowed in \\newcommand names)."""
    s = "".join(w.capitalize() for w in v.split("_"))
    return "".join(_DIGITS[int(ch)] if ch.isdigit() else ch for ch in s if ch.isalnum())


def bench_macros(summary: List[dict], variants=None) -> str:
    """Pooled counts over the specs per variant (Bench<Variant>Success: runs meeting the search spec,
    Bench<Variant>All: also held-out) and two-sided Fisher p-values between every pair of variants."""
    def m(name, val):
        return "\\newcommand{\\" + name + "}{" + (val if val is not None else r"\textbf{[pending]}") + "}\n"

    def camel(v):
        return _camel(v)

    variants = [v for v in (variants or BENCH_VARIANTS) if any(s["variant"] == v for s in summary)]
    tot = {}
    for v in variants:
        rs = [s for s in summary if s["variant"] == v]
        tot[v] = (sum(s["successes"] for s in rs), sum(s["successes_all"] for s in rs), sum(s["runs"] for s in rs))
    out = m("BenchRuns", str(sum(t[2] for t in tot.values())) if tot else None)
    for v, (k, a, n) in tot.items():
        out += m(f"Bench{camel(v)}Success", f"{k}/{n}") + m(f"Bench{camel(v)}All", f"{a}/{n}")
    for i, v in enumerate(variants):
        for w in variants[i + 1:]:
            p = fisher_two_sided(tot[v][0], tot[v][2], tot[w][0], tot[w][2])
            out += m(f"Bench{camel(v)}Vs{camel(w)}P", f"{p:.1g}")
    return out


CLASSIC_ORDER = ["full", "hinted", "oneshot", "uct", "sa", "ga", "random", "template", "template_v2", "template_ms",
                 "template_v2_ms", "seeded_sa", "seeded_ga"]
CLASSIC_VS_FULL = ["uct", "sa", "ga", "random", "template_ms", "template_v2_ms", "seeded_sa", "seeded_ga"]
# the seeds every compared arm has (bench3 main and classic waves); the ablation wave adds full runs with seeds
# 11-30 on P2/P4/P5 only, which would weight those specs twice in the full row
CLASSIC_SEEDS = range(1, 11)


def _classic_rows(runs: List[dict]) -> Dict[str, dict]:
    """Per arm, pooled over specs: successes, performance of the selected designs, runtime."""
    out = {}
    for arm in CLASSIC_ORDER:
        rs = [r for r in runs if r["variant"] == arm and (r.get("seed") or 0) in CLASSIC_SEEDS]
        if not rs:
            continue
        k = sum(r["met_search"] for r in rs)
        stops: Dict[str, int] = {}
        for r in rs:
            stops[r["stop_reason"]] = stops.get(r["stop_reason"], 0) + 1
        pout = [r["worst_pout_uw"] for r in rs if r["worst_pout_uw"] is not None]
        out[arm] = {"n": len(rs), "k": k, "all": sum(r["met_all"] for r in rs),
                    "pout": _median(pout), "pout_lo": _min(pout), "pout_hi": _max(pout),
                    "power_ratio": _median(r.get("worst_power_ratio") for r in rs),
                    "sim_cpu_s": _median(r.get("sim_seconds") for r in rs),
                    "sims_to_success": _median(r["first_met_sims"] for r in rs if r["met_search"]),
                    "sims_per_success": (sum(r["n_sims"] or 0 for r in rs) / k) if k else None,
                    "wall_min": _min_of(_median(r["wall_s"] for r in rs)),
                    "model_min": _min_of(_median(r["model_s"] for r in rs)),
                    "sims_used": _median(r["n_sims"] for r in rs),
                    "screen_sims": _median(r["n_screen_sims"] for r in rs), "stops": stops,
                    "ref_selected": sum(bool(r.get("ref_selected")) for r in rs),
                    "specs": sorted({r["spec"] for r in rs})}
    return out


def _full_vs(runs: List[dict], rows_by: Dict[str, dict], arm: str) -> Tuple[int, int, float, bool]:
    """(full's successes, full's runs, two-sided Fisher p, restricted): full is compared on the specs the arm ran
    only (the Q1 arms run on P2/P3/P5), so a 3-spec arm is not tested against full's 6-spec total; restricted is
    True when that subset differs from full's own specs."""
    specs = set(rows_by[arm]["specs"])
    fr = [r for r in runs if r["variant"] == "full" and (r.get("seed") or 0) in CLASSIC_SEEDS and r["spec"] in specs]
    kf, nf = sum(r["met_search"] for r in fr), len(fr)
    a = rows_by[arm]
    return kf, nf, fisher_two_sided(kf, nf, a["k"], a["n"]), specs != set(rows_by["full"]["specs"])


def _classic_table(runs: List[dict]) -> str:
    """LLM arms against the classical structure optimisers, the random search and the template library."""
    rows_by = _classic_rows(runs)
    if not rows_by:
        return "% pending: no runs of the compared arms\n\\textbf{[pending]}\n"
    rows = []
    for arm, c in rows_by.items():
        rng = "" if c["pout"] is None else f" ({c['pout_lo']:.1f}--{c['pout_hi']:.1f})"
        rows.append([tex(arm), f"{c['k']}/{c['n']}", f"{c['all']}/{c['n']}",
                     _num(c["pout"], "{:.1f}") + rng, _num(c["power_ratio"], "{:.2f}"), _num(c["sims_used"]),
                     _num(c["screen_sims"]), _num(c["sims_to_success"]), _num(c["sims_per_success"]),
                     _num(c["sim_cpu_s"]), _num(c["wall_min"], "{:.1f}"), _num(c["model_min"], "{:.1f}")])
    head = ["Arm", "Spec met", "Also held-out", r"Worst $P_{out}$ [$\mu$W]", r"Worst $P_{out}/P_{req}$", "Sims used",
            "Screen sims", "Sims to 1st success", "Sims per success", "Sim CPU [s]", "Wall [min]", "Model [min]"]
    text = _tabular("lrrrrrrrrrrr", head, rows, 12)
    text += (f"% seeds {CLASSIC_SEEDS.start}-{CLASSIC_SEEDS.stop - 1} of every arm, pooled over specs (the ablation "
             f"seeds of full are left out). Sims used, screen sims and simulator CPU seconds are medians per run; "
             f"P_out/P_req = min over the search conditions of (vavg / vout_min)^2, comparable across specs.\n")
    text += "% stop reasons: " + "; ".join(
        f"{tex(a)}: " + ", ".join(f"{tex(k)} {v}" for k, v in sorted(c["stops"].items()))
        for a, c in rows_by.items()) + "\n"
    text += ("% reference selected: " + ", ".join(f"{tex(a)} {c['ref_selected']}/{c['n']}" for a, c in rows_by.items())
             + " (nothing proposed beat the reference; P_out is then that of the arm's best proposed design)\n")
    if "full" in rows_by:
        ps = []
        for a in CLASSIC_VS_FULL:
            if a in rows_by:
                kf, nf, p, restricted = _full_vs(runs, rows_by, a)
                ps.append(f"{tex(a)} p={p:.2g}" + (f" (full {kf}/{nf} on {','.join(rows_by[a]['specs'])})"
                                                   if restricted else ""))
        if ps:
            text += ("% Two-sided Fisher exact test of spec met against full (on the specs the arm ran): "
                     + ", ".join(ps) + "\n")
    return text


def classic_macros(runs: List[dict]) -> str:
    def m(name, val):
        return "\\newcommand{\\" + name + "}{" + (val if val is not None else r"\textbf{[pending]}") + "}\n"

    def camel(v):
        return _camel(v)
    rows_by = _classic_rows(runs)
    out = ""
    for arm, c in rows_by.items():
        out += (m(f"ClassicSuccess{camel(arm)}", f"{c['k']}/{c['n']}") + m(f"ClassicAll{camel(arm)}", f"{c['all']}/{c['n']}")
                + m(f"ClassicPout{camel(arm)}", None if c["pout"] is None else f"{c['pout']:.1f}")
                + m(f"ClassicPowerRatio{camel(arm)}", None if c["power_ratio"] is None else f"{c['power_ratio']:.2f}")
                + m(f"ClassicSimCpu{camel(arm)}", None if c["sim_cpu_s"] is None else f"{c['sim_cpu_s']:.0f}")
                + m(f"ClassicWall{camel(arm)}", None if c["wall_min"] is None else f"{c['wall_min']:.1f}"))
    if "full" in rows_by:
        for a in CLASSIC_VS_FULL:
            if a in rows_by:
                out += m(f"ClassicFullVs{camel(a)}P", f"{_full_vs(runs, rows_by, a)[2]:.2g}")
    return out


def write_bench_tables(gen_dir, root, variants=None) -> None:
    gen = Path(gen_dir)
    gen.mkdir(parents=True, exist_ok=True)
    runs, summary = aggregate(Path(root))
    # only a benchmark with the classical arms (bench3) writes the comparison: aggregating runs/bench2 into the
    # same paper folder afterwards must not replace it
    if any(r["variant"] in CLASSIC_VS_FULL[:3] for r in runs):
        (gen / "tab_classic.tex").write_text(_classic_table(runs), encoding="utf-8")
        (gen / "macros_classic.tex").write_text(classic_macros(runs), encoding="utf-8")
    (gen / "tab_bench.tex").write_text(_bench_table(summary, variants), encoding="utf-8")
    (gen / "macros_bench.tex").write_text(bench_macros(summary, variants), encoding="utf-8")


def _roots(root) -> List[Path]:
    return [Path(r) for r in root] if isinstance(root, (list, tuple)) else [Path(root)]


def _failed_heldout(run: dict) -> List[dict]:
    oc = _json(Path(run["run"]) / "outcome.json", {}) or {}
    return [c for c in oc.get("failed_checks") or [] if c.get("split") == "heldout"]


def _stats_table(variants: Dict[str, dict], comps: List[dict], seeds_note: str = "all seeds") -> str:
    def _p(x):
        return "--" if x is None else ("$<0.001$" if x < 0.001 else "%.3f" % x)

    rows = [[tex(c["a"]), tex(c["b"]), f"{c['a_successes']}/{c['a_runs']}", f"{c['b_successes']}/{c['b_runs']}",
             _p(c["p_stratified"]), _p(c["p_holm"]), _p(c["p_logrank"])] for c in comps]
    head = ["A", "B", "A met", "B met", "stratified $p$", "Holm-adjusted $p$", "log-rank $p$ (stratified)"]
    note = ("\\noindent{\\small Counts and $p$-values are pooled over specs (strata = the specs both arms ran); "
            f"{tex(seeds_note)}; Holm adjustment over all comparisons of this table.}}\\par\\smallskip\n")
    order = [v for v in CLASSIC_ORDER if v in variants] + sorted(v for v in variants if v not in CLASSIC_ORDER)
    ci = [[tex(v), f"{variants[v]['successes']}/{variants[v]['runs']}", "[%.2f, %.2f]" % tuple(variants[v]["ci95"])]
          for v in order]
    left = "\\begin{minipage}[t]{0.66\\textwidth}\\centering\\setlength{\\tabcolsep}{3.5pt}\n" + _tabular("llrrrrr", head, rows, 7) + "\\end{minipage}\\hfill\n"
    right = "\\begin{minipage}[t]{0.32\\textwidth}\\centering\\setlength{\\tabcolsep}{3.5pt}\n" + _tabular("lrr", ["variant", "met", r"95\% Clopper--Pearson"], ci, 3) + "\\end{minipage}\n"
    return note + left + right + "% Holm: adjustment over all comparisons of this table\n"


def _heldout_criteria_table(fails: Dict[Tuple[str, str, str, str], int], met_runs: Dict[Tuple[str, str], int]) -> str:
    rows = []
    for (v, sp, cond, crit), n in sorted(fails.items()):
        rows.append([tex(v), tex(sp), tex(cond), tex(crit), f"{n}/{met_runs[(v, sp)]}"])
    return _tabular("lllll", ["variant", "spec", "condition", "criterion", "failing / runs that met search"], rows, 5)


def _seed_range_text(seeds: List[int]) -> str:
    if seeds and seeds == list(range(seeds[0], seeds[-1] + 1)):
        return f"{seeds[0]}-{seeds[-1]}" if len(seeds) > 1 else str(seeds[0])
    return ",".join(map(str, seeds))


def parse_seeds(text: str) -> List[int]:
    """"1-10" or "1,2,5-7" -> sorted list of seeds."""
    out = set()
    for part in text.split(","):
        part = part.strip()
        if "-" in part:
            lo, hi = part.split("-", 1)
            out.update(range(int(lo), int(hi) + 1))
        elif part:
            out.add(int(part))
    return sorted(out)


def write_stats(gen_dir, root, comparisons, seeds=None) -> dict:
    """Review statistics: Clopper-Pearson CIs, stratified exact tests and stratified log-rank (strata =
    specs both arms ran) with Holm adjustment, and held-out failures by spec, condition and criterion
    among runs that met the search spec. `comparisons` is a list of "A:B" strings (or pairs); `root`
    one folder or a list of folders. `seeds` (e.g. range(1, 11)) keeps only runs with those seeds, so arms with
    unbalanced seed counts compare on equal footing; None keeps all."""
    gen = Path(gen_dir)
    gen.mkdir(parents=True, exist_ok=True)
    runs: List[dict] = []
    for r in _roots(root):
        runs += aggregate(r)[0]
    if seeds is not None:
        keep = {int(s) for s in seeds}
        runs = [r for r in runs if r["seed"] in keep]
    pairs = list(dict.fromkeys(tuple(c.split(":", 1)) if isinstance(c, str) else tuple(c) for c in comparisons))
    names = sorted({v for p in pairs for v in p} | {r["variant"] for r in runs})

    def sel(v, sp=None):
        return [r for r in runs if r["variant"] == v and (sp is None or r["spec"] == sp)]

    variants = {}
    for v in names:
        rs = sel(v)
        k = sum(r["met_search"] for r in rs)
        variants[v] = {"runs": len(rs), "successes": k, "ci95": list(_stats.clopper_pearson(k, len(rs)))}
    specs = sorted({r["spec"] for r in runs})

    def surv(rs):
        """(times, events, skipped): success time = first_met_sims. A run that never met the spec is censored at
        its simulation budget (max_sims from config.json), the common horizon every arm was allowed: censoring it
        where it stopped (n_sims) would treat an early stop (one-shot, template, stagnation) as uninformative and
        count the post-search Monte Carlo sims. Runs without a budget fall back to n_sims; a run with no usable
        time is skipped."""
        t, e, skipped = [], [], 0
        for r in rs:
            if r["met_search"]:
                ok, time = bool(r["first_met_sims"]), r["first_met_sims"]
            else:
                time = r.get("max_sims") or r["n_sims"]
                ok = time is not None
            if ok:
                t.append(float(time))
                e.append(bool(r["met_search"]))
            else:
                skipped += 1
        return t, e, skipped

    comps = []
    for a, b in pairs:
        strata, lr, skipped = [], [], 0
        for sp in specs:
            ra, rb = sel(a, sp), sel(b, sp)
            if ra and rb:
                strata.append((sum(r["met_search"] for r in ra), len(ra), sum(r["met_search"] for r in rb), len(rb)))
                (t1, e1, s1), (t2, e2, s2) = surv(ra), surv(rb)
                skipped += s1 + s2
                if t1 and t2:
                    lr.append((t1, e1, t2, e2))
        comps.append({"a": a, "b": b, "a_successes": sum(x[0] for x in strata), "a_runs": sum(x[1] for x in strata),
                      "b_successes": sum(x[2] for x in strata), "b_runs": sum(x[3] for x in strata),
                      "strata": [list(x) for x in strata], "survival_skipped": skipped,
                      "p_stratified": _stats.exact_stratified_test(strata) if strata else 1.0,
                      "p_logrank": _stats.logrank_stratified(lr) if lr else None})
    adj = _stats.holm({f"{c['a']}:{c['b']}": c["p_stratified"] for c in comps})
    for c in comps:
        c["p_holm"] = adj[f"{c['a']}:{c['b']}"]
    fails: Dict[Tuple[str, str, str, str], int] = {}
    met_runs: Dict[Tuple[str, str], int] = {}
    for r in runs:
        if not r["met_search"]:
            continue
        met_runs[(r["variant"], r["spec"])] = met_runs.get((r["variant"], r["spec"]), 0) + 1
        for cond, crit in {(c.get("condition"), c.get("criterion")) for c in _failed_heldout(r)}:
            k = (r["variant"], r["spec"], cond, crit)
            fails[k] = fails.get(k, 0) + 1
    hm: Dict[str, Dict[str, int]] = {}
    for (v, sp), n in met_runs.items():
        hm.setdefault(v, {})[sp] = n
    hf: Dict[str, Dict[str, int]] = {}
    for (v, sp, cond, crit), n in fails.items():
        hf.setdefault(v, {})[f"{sp}/{cond}/{crit}"] = n
    result = {"variants": variants, "comparisons": comps, "heldout_failures": hf, "heldout_met_runs": hm}
    (gen / "stats.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    seeds_note = "all seeds" if seeds is None else f"seeds {_seed_range_text(sorted({int(s) for s in seeds}))}"
    (gen / "tab_stats.tex").write_text(_stats_table(variants, comps, seeds_note), encoding="utf-8")
    (gen / "tab_heldout_criteria.tex").write_text(_heldout_criteria_table(fails, met_runs), encoding="utf-8")
    return result


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root", help="folder holding the run folders (e.g. runs/exp)")
    ap.add_argument("--paper", help="write LaTeX tables into this folder (e.g. paper/generated)")
    ap.add_argument("--smoke", help="smoke-test run folder, for the reference/witness table")
    ap.add_argument("--bench", action="store_true", help="root is a benchmark (runs/bench): write tab_bench.tex")
    ap.add_argument("--bench-variants", help="with --bench: comma list of variants for the paper's table")
    ap.add_argument("--stats", help="with --paper: comma list of A:B variant pairs for the review's statistics")
    ap.add_argument("--stats-seeds", help="with --stats: only runs with these seeds (e.g. 1-10); default all")
    a = ap.parse_args(argv)
    runs, summary = aggregate(a.root)
    print(f"{len(runs)} runs, {len(summary)} variants")
    for s in summary:
        print(f"  {s['spec']:<3} {s['variant']:<10} runs {s['runs']:>2}  spec met {s['success_rate'] * 100:5.1f} %  "
              f"median sims to success {s['median_sims_to_success']}")
    for w in invalid_warnings(summary):
        print(w)
    if a.paper and a.bench:
        write_bench_tables(a.paper, a.root,
                           [v.strip() for v in a.bench_variants.split(",")] if a.bench_variants else None)
        print(f"benchmark tables written to {a.paper}")
    elif a.paper:
        write_paper_tables(a.paper, a.root, a.smoke)
        print(f"tables written to {a.paper}")
    if a.paper and a.stats:
        write_stats(a.paper, a.root, [c.strip() for c in a.stats.split(",") if c.strip()],
                    seeds=parse_seeds(a.stats_seeds) if a.stats_seeds else None)
        print(f"statistics written to {a.paper}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
