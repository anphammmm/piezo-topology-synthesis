"""Paper-2 15-pod (120-core) Panda CPU launcher for self-starting piezoelectric topology synthesis.

Resource budget per pod (15 pods x 8 CPUs = 120 cores total in Wave 1):
    gpus=0, cpus=8, memory="16Gi", shm="1Gi", scratch="5Gi", timeout=432000 (5 days = 120 h)

Wave 0 (4 x 8-CPU rebar + fast-vs-LTspice validation pods, run once before Wave 1):
    1. yue2024_wide_cs       (--coldstart --auto-coldstart-repair --pareto-grid --fast-validate)
    2. yue2024_caps_cs       (--coldstart --auto-coldstart-repair --pareto-grid)
    3. yue2024_lowv_cs       (--coldstart --auto-coldstart-repair --pareto-grid)
    4. yue2024_strong_k2_cs  (--coldstart --auto-coldstart-repair --pareto-grid)

Wave 1 (15 concurrent 8-CPU pods = 120 cores):
    Pods  1-4 : yue2024_wide_cs       seeds 0-3 (full Paper-2 stack)
    Pods  5-7 : yue2024_caps_cs       seeds 0-2 (full Paper-2 stack)
    Pods  8-10: yue2024_lowv_cs       seeds 0-2 (full Paper-2 stack)
    Pods 11-12: yue2024_strong_k2_cs  seeds 0-1 (full Paper-2 stack)
    Pod  13   : yue2024_wide_cs       ablation no_specialists (no --specialist-team)
    Pod  14   : yue2024_wide_cs       ablation no_fast_solver (no --fast-prescreen / --fast-warmstart)
    Pod  15   : core_synth            held-out family rediscovery (--holdout sece)

Usage:
    python3 tools/panda_paper2_120core.py --wave wave0 --dry-run
    python3 tools/panda_paper2_120core.py --wave wave1 --dry-run
    python3 tools/panda_paper2_120core.py --wave wave0
    python3 tools/panda_paper2_120core.py --wave wave1
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable, Dict, List, Optional, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.panda_submit import SCRATCH_ENV, SCRATCH_MOUNT, ltspice_image

DEFAULT_BASE_CALIBRATION = "runs/evo/yue2024-s1/calibration.json"
DEFAULT_OUT_ROOT = "runs/paper2"

POD_CPUS = 8
POD_MEMORY = "16Gi"
POD_SHM = "1Gi"
POD_SCRATCH = "5Gi"
POD_TIMEOUT = 432000  # 5 days = 120 hours (exits cleanly at 114h before maintenance; Panda max is 604800)

WAVE1_TOTAL_PODS = 15
WAVE1_TOTAL_CORES = WAVE1_TOTAL_PODS * POD_CPUS  # 120 cores

REBAR_SUBDIRS: Dict[str, str] = {
    "yue2024_wide_cs": "rebar-wide-cs",
    "yue2024_caps_cs": "rebar-caps-cs",
    "yue2024_lowv_cs": "rebar-lowv-cs",
    "yue2024_strong_k2_cs": "rebar-strong-k2-cs",
    "yue2024_open_ic_cs": "rebar-open-ic-cs",
    "yue2024_caps_open_cs": "rebar-caps-open-cs",
}


@dataclass(frozen=True)
class PodJob:
    pod_id: int
    wave: str
    name: str
    arena: str
    role: str
    command: str
    out_dir: str
    cpus: int = POD_CPUS
    memory: str = POD_MEMORY
    shm: str = POD_SHM
    scratch: str = POD_SCRATCH
    timeout: int = POD_TIMEOUT


def _clean_root(root: str) -> str:
    return root.rstrip("/\\")


def rebar_calibration_path(out_root: str, arena_id: str) -> str:
    root = _clean_root(out_root)
    return f"{root}/{REBAR_SUBDIRS[arena_id]}/calibration.json"


def wrap_command(cmd: str, logfile: str, scratch: Optional[str] = POD_SCRATCH) -> str:
    """Wrap an inner command in bash -o pipefail -c '...' with /scratch and tee logging."""
    if "'" in cmd:
        raise ValueError(f"command may not contain single quotes: {cmd!r}")
    prefix = f"export {SCRATCH_ENV}={SCRATCH_MOUNT}; " if scratch else ""
    return f"bash -o pipefail -c '{prefix}{{ {cmd}; }} 2>&1 | tee -a {logfile}'"


def build_wave0_jobs(
    out_root: str = DEFAULT_OUT_ROOT,
    base_calibration: str = DEFAULT_BASE_CALIBRATION,
    budget: int = 200,
    workers: int = POD_CPUS,
    timeout: int = POD_TIMEOUT,
) -> List[PodJob]:
    """Wave-0: cold-start + Pareto rebar across all 4 Paper-2 arenas + 25-circuit fast_solver validation."""
    root = _clean_root(out_root)
    specs = [
        (1, "p2-w0-rebar-wide-cs", "yue2024_wide_cs", "rebar_fast_validate", True),
        (2, "p2-w0-rebar-caps-cs", "yue2024_caps_cs", "rebar", False),
        (3, "p2-w0-rebar-lowv-cs", "yue2024_lowv_cs", "rebar", False),
        (4, "p2-w0-rebar-strong-k2-cs", "yue2024_strong_k2_cs", "rebar", False),
    ]
    jobs: List[PodJob] = []
    for pod_id, name, arena_id, role, with_fast_val in specs:
        out_dir = f"{root}/{REBAR_SUBDIRS[arena_id]}"
        parts = [
            "python3 -u -m piezo_synth.evo_rebar",
            f"--arena {arena_id}",
            f"--calibration {base_calibration}",
            f"--out {out_dir}",
            f"--budget {int(budget)}",
            f"--workers {int(workers)}",
            "--coldstart",
            "--auto-coldstart-repair",
            "--pareto-grid",
        ]
        if with_fast_val:
            parts.append("--fast-validate")
        cmd = " ".join(parts)
        jobs.append(PodJob(
            pod_id=pod_id, wave="wave0", name=name, arena=arena_id, role=role,
            command=cmd, out_dir=out_dir, cpus=int(workers), timeout=int(timeout),
        ))
    return jobs


def _evo_cmd(
    arena_id: str,
    out_dir: str,
    calibration: str,
    seed: int,
    *,
    workers: int,
    hours: float,
    session_hours: float,
    specialist_team: bool,
    fast_prescreen: bool,
    fast_warmstart: int,
    fast_ratchet: bool,
    no_stagnation: bool,
    strict_hill_climb: bool,
    resume: bool,
    llm_concurrency: int = 2,
) -> str:
    parts = [
        "python3 -u -m piezo_synth.evo_run",
        f"--arena {arena_id}",
        f"--out {out_dir}",
        f"--calibration {calibration}",
        f"--seed {int(seed)}",
        f"--workers {int(workers)}",
        f"--llm-concurrency {int(llm_concurrency)}",
        f"--hours {hours:g}",
        f"--session-hours {session_hours:g}",
    ]
    if specialist_team:
        parts.append("--specialist-team")
    parts.extend(["--coldstart", "--auto-coldstart-repair"])
    if fast_prescreen:
        parts.append("--fast-prescreen")
    if fast_warmstart > 0:
        parts.append(f"--fast-warmstart {int(fast_warmstart)}")
    if fast_ratchet:
        parts.append("--fast-ratchet")
    parts.append("--pareto-grid")
    if no_stagnation:
        parts.append("--no-stagnation")
    if strict_hill_climb:
        parts.append("--strict-hill-climb")
    if resume:
        parts.append("--resume")
    return " ".join(parts)


def _with_self_heal_retry(
    cmd: str,
    out_dir: str,
    *,
    max_attempts: int = 8,
    sleep_s: int = 120,
) -> str:
    """Wrap an evo_run command in an in-pod retry loop against transient crashes or LLM outages.

    Exits cleanly once evo_run returns 0 and writes a scheduled time-limit stop_reason
    (session_time, wall_time, or max_generations) to <out_dir>/outcome.json. Kept free
    of single quotes so wrap_command() can embed it directly inside bash -c '...'.
    """
    clean_re = r"\"stop_reason\"[[:space:]]*:[[:space:]]*\"(session_time|wall_time|max_generations)\""
    return (
        f"for _try in $(seq 1 {int(max_attempts)}); do "
        f"rm -f \"{out_dir}/outcome.json\"; "
        f"{cmd}; _rc=$?; "
        f"if [ $_rc -eq 0 ] && grep -qE \"{clean_re}\" \"{out_dir}/outcome.json\" 2>/dev/null; then break; fi; "
        f"if [ $_try -lt {int(max_attempts)} ]; then "
        f"echo \"[self-heal] attempt $_try exited (rc=$_rc) before scheduled stop; sleeping {int(sleep_s)}s and resuming\" >&2; "
        f"sleep {int(sleep_s)}; "
        f"else exit $_rc; fi; "
        "done"
    )


def build_wave1_jobs(
    out_root: str = DEFAULT_OUT_ROOT,
    calibration_override: Optional[str] = None,
    hours: float = 160.0,
    session_hours: float = 114.0,
    workers: int = POD_CPUS,
    fast_warmstart: int = 48,
    core_synth_n: int = 2000,
    resume: bool = False,
    timeout: int = POD_TIMEOUT,
    scratch: str = POD_SCRATCH,
    llm_concurrency: int = 2,
) -> List[PodJob]:
    """Wave-1: exactly 15 concurrent 8-CPU pods (= 120 cores total)."""
    root = _clean_root(out_root)

    def cal_for(arena_id: str) -> str:
        return calibration_override or rebar_calibration_path(root, arena_id)

    jobs: List[PodJob] = []
    pod_id = 0

    # Pods 1-4: yue2024_wide_cs seeds 0-3 (full Paper-2 stack)
    for seed in range(4):
        pod_id += 1
        out_dir = f"{root}/wide_cs/seed{seed}"
        jobs.append(PodJob(
            pod_id=pod_id, wave="wave1", name=f"p2-w1-p{pod_id:02d}-wide-s{seed}",
            arena="yue2024_wide_cs", role="full",
            command=_evo_cmd("yue2024_wide_cs", out_dir, cal_for("yue2024_wide_cs"), seed,
                             workers=workers, hours=hours, session_hours=session_hours,
                             specialist_team=True, fast_prescreen=True,
                             fast_warmstart=fast_warmstart, fast_ratchet=True,
                             no_stagnation=True, strict_hill_climb=True, resume=resume),
            out_dir=out_dir, cpus=int(workers), timeout=int(timeout),
        ))

    # Pods 5-7: yue2024_caps_cs seeds 0-2 (full Paper-2 stack)
    for seed in range(3):
        pod_id += 1
        out_dir = f"{root}/caps_cs/seed{seed}"
        jobs.append(PodJob(
            pod_id=pod_id, wave="wave1", name=f"p2-w1-p{pod_id:02d}-caps-s{seed}",
            arena="yue2024_caps_cs", role="full",
            command=_evo_cmd("yue2024_caps_cs", out_dir, cal_for("yue2024_caps_cs"), seed,
                             workers=workers, hours=hours, session_hours=session_hours,
                             specialist_team=True, fast_prescreen=True,
                             fast_warmstart=fast_warmstart, fast_ratchet=True,
                             no_stagnation=True, strict_hill_climb=True, resume=resume),
            out_dir=out_dir, cpus=int(workers), timeout=int(timeout),
        ))

    # Pods 8-10: yue2024_lowv_cs seeds 0-2 (full Paper-2 stack)
    for seed in range(3):
        pod_id += 1
        out_dir = f"{root}/lowv_cs/seed{seed}"
        jobs.append(PodJob(
            pod_id=pod_id, wave="wave1", name=f"p2-w1-p{pod_id:02d}-lowv-s{seed}",
            arena="yue2024_lowv_cs", role="full",
            command=_evo_cmd("yue2024_lowv_cs", out_dir, cal_for("yue2024_lowv_cs"), seed,
                             workers=workers, hours=hours, session_hours=session_hours,
                             specialist_team=True, fast_prescreen=True,
                             fast_warmstart=fast_warmstart, fast_ratchet=True,
                             no_stagnation=True, strict_hill_climb=True, resume=resume),
            out_dir=out_dir, cpus=int(workers), timeout=int(timeout),
        ))

    # Pods 11-12: yue2024_strong_k2_cs seeds 0-1 (full Paper-2 stack)
    for seed in range(2):
        pod_id += 1
        out_dir = f"{root}/strong_k2_cs/seed{seed}"
        jobs.append(PodJob(
            pod_id=pod_id, wave="wave1", name=f"p2-w1-p{pod_id:02d}-k2-s{seed}",
            arena="yue2024_strong_k2_cs", role="full",
            command=_evo_cmd("yue2024_strong_k2_cs", out_dir, cal_for("yue2024_strong_k2_cs"), seed,
                             workers=workers, hours=hours, session_hours=session_hours,
                             specialist_team=True, fast_prescreen=True,
                             fast_warmstart=fast_warmstart, fast_ratchet=True,
                             no_stagnation=True, strict_hill_climb=True, resume=resume),
            out_dir=out_dir, cpus=int(workers), timeout=int(timeout),
        ))

    # Pod 13: yue2024_wide_cs ablation no_specialists (no --specialist-team)
    pod_id += 1
    out_dir = f"{root}/ablation_no_specialists/seed0"
    jobs.append(PodJob(
        pod_id=pod_id, wave="wave1", name=f"p2-w1-p{pod_id:02d}-abl-nospec",
        arena="yue2024_wide_cs", role="ablation_no_specialists",
        command=_evo_cmd("yue2024_wide_cs", out_dir, cal_for("yue2024_wide_cs"), 0,
                         workers=workers, hours=hours, session_hours=session_hours,
                         specialist_team=False, fast_prescreen=True,
                         fast_warmstart=fast_warmstart, fast_ratchet=True,
                         no_stagnation=True, strict_hill_climb=True, resume=resume),
        out_dir=out_dir, cpus=int(workers), timeout=int(timeout),
    ))

    # Pod 14: yue2024_wide_cs ablation no_fast_solver (no --fast-prescreen / --fast-warmstart / --fast-ratchet)
    pod_id += 1
    out_dir = f"{root}/ablation_no_fast_solver/seed0"
    jobs.append(PodJob(
        pod_id=pod_id, wave="wave1", name=f"p2-w1-p{pod_id:02d}-abl-nofast",
        arena="yue2024_wide_cs", role="ablation_no_fast_solver",
        command=_evo_cmd("yue2024_wide_cs", out_dir, cal_for("yue2024_wide_cs"), 0,
                         workers=workers, hours=hours, session_hours=session_hours,
                         specialist_team=True, fast_prescreen=False,
                         fast_warmstart=0, fast_ratchet=False,
                         no_stagnation=True, strict_hill_climb=True, resume=resume),
        out_dir=out_dir, cpus=int(workers), timeout=int(timeout),
    ))

    # Pod 15: core_synth held-out family rediscovery (--holdout sece)
    pod_id += 1
    out_dir = f"{root}/core_synth_holdout_sece"
    core_cmd = " ".join([
        "python3 -u -m piezo_synth.core_synth",
        "--arena yue2024_wide_cs",
        f"--out {out_dir}",
        f"--calibration {cal_for('yue2024_wide_cs')}",
        f"--n {int(core_synth_n)}",
        "--seed 0",
        "--holdout sece",
        f"--workers {int(workers)}",
        "--coldstart",
        "--auto-coldstart-repair",
        "--fast-prescreen",
        "--pareto-grid",
    ])
    jobs.append(PodJob(
        pod_id=pod_id, wave="wave1", name=f"p2-w1-p{pod_id:02d}-core-sece",
        arena="yue2024_wide_cs", role="core_synth_holdout_sece",
        command=core_cmd, out_dir=out_dir, cpus=int(workers), timeout=int(timeout),
    ))

    assert len(jobs) == WAVE1_TOTAL_PODS, f"expected {WAVE1_TOTAL_PODS} Wave-1 pods, got {len(jobs)}"
    return jobs


def build_immediate120_jobs(
    out_root: str = DEFAULT_OUT_ROOT,
    base_calibration: str = DEFAULT_BASE_CALIBRATION,
    wide_calibration: str = "runs/evo/wide-bar/calibration.json",
    caps_calibration: str = "runs/evo/caps-bar2/calibration.json",
    rebar_budget: int = 200,
    quick_rebar_budget: int = 32,
    hours: float = 160.0,
    session_hours: float = 114.0,
    workers: int = POD_CPUS,
    fast_warmstart: int = 48,
    core_synth_n: int = 2000,
    resume: bool = True,
    timeout: int = POD_TIMEOUT,
    scratch: str = POD_SCRATCH,
) -> List[PodJob]:
    """Immediate 15-pod (120-core) launch at t=0 with zero idle cores and zero missing-file races.

    - 4 leader pods (Pods 4, 7, 10, 12 = 32 cores) run full 200-eval Cold-Start + Pareto rebar
      (+ 25-circuit fast_solver vs LTspice validation on wide_cs) and chain straight into evo_run.
    - 8 immediate wide_cs / caps_cs pods (Pods 1-3, 5-6, 13-15 = 64 cores) start grinding immediately
      using existing calibrated wide-bar / caps-bar2 device & human-bar files.
    - 3 immediate lowv_cs / strong_k2_cs pods (Pods 8-9, 11 = 24 cores) bootstrap a fast 32-eval
      arena-specific rebar (~2 min) into their own folder and chain straight into evo_run.
    """
    root = _clean_root(out_root)
    jobs: List[PodJob] = []
    pod_id = 0

    def rebar_cmd(arena_id: str, out_dir: str, budget: int, fast_val: bool = False) -> str:
        parts = [
            "python3 -u -m piezo_synth.evo_rebar",
            f"--arena {arena_id}",
            f"--calibration {base_calibration}",
            f"--out {out_dir}",
            f"--budget {int(budget)}",
            f"--workers {int(workers)}",
            "--coldstart",
            "--auto-coldstart-repair",
            "--pareto-grid",
        ]
        if fast_val:
            parts.append("--fast-validate")
        return " ".join(parts)

    def chain(rebar_c: str, cal_path: str, evo_c: str) -> str:
        return f"if [ ! -s {cal_path} ]; then {rebar_c}; fi; {evo_c}"

    # Pods 1-4: yue2024_wide_cs seeds 0-3 (Pod 4 chains full 200-budget rebar + fast-validate -> seed3)
    for seed in range(4):
        pod_id += 1
        out_dir = f"{root}/wide_cs/seed{seed}"
        if seed < 3:
            ec = _evo_cmd("yue2024_wide_cs", out_dir, wide_calibration, seed,
                          workers=workers, hours=hours, session_hours=session_hours,
                          specialist_team=True, fast_prescreen=True,
                          fast_warmstart=fast_warmstart, fast_ratchet=True,
                          no_stagnation=True, strict_hill_climb=True, resume=resume)
            cmd = _with_self_heal_retry(ec, out_dir)
            role = "full_immediate"
        else:
            rb_dir = f"{root}/{REBAR_SUBDIRS['yue2024_wide_cs']}"
            rb_cal = f"{rb_dir}/calibration.json"
            ec = _evo_cmd("yue2024_wide_cs", out_dir, rb_cal, seed,
                          workers=workers, hours=hours, session_hours=session_hours,
                          specialist_team=True, fast_prescreen=True,
                          fast_warmstart=fast_warmstart, fast_ratchet=True,
                          no_stagnation=True, strict_hill_climb=True, resume=resume)
            cmd = chain(rebar_cmd("yue2024_wide_cs", rb_dir, rebar_budget, fast_val=True), rb_cal, _with_self_heal_retry(ec, out_dir))
            role = "rebar_fastval_then_full"
        jobs.append(PodJob(
            pod_id=pod_id, wave="immediate120", name=f"p2-c120-p{pod_id:02d}-wide-s{seed}",
            arena="yue2024_wide_cs", role=role, command=cmd, out_dir=out_dir,
            cpus=int(workers), timeout=int(timeout),
        ))

    # Pods 5-7: yue2024_caps_cs seeds 0-2 (Pod 7 chains full 200-budget rebar -> seed2)
    for seed in range(3):
        pod_id += 1
        out_dir = f"{root}/caps_cs/seed{seed}"
        if seed < 2:
            ec = _evo_cmd("yue2024_caps_cs", out_dir, caps_calibration, seed,
                          workers=workers, hours=hours, session_hours=session_hours,
                          specialist_team=True, fast_prescreen=True,
                          fast_warmstart=fast_warmstart, fast_ratchet=True,
                          no_stagnation=True, strict_hill_climb=True, resume=resume)
            cmd = _with_self_heal_retry(ec, out_dir)
            role = "full_immediate"
        else:
            rb_dir = f"{root}/{REBAR_SUBDIRS['yue2024_caps_cs']}"
            rb_cal = f"{rb_dir}/calibration.json"
            ec = _evo_cmd("yue2024_caps_cs", out_dir, rb_cal, seed,
                          workers=workers, hours=hours, session_hours=session_hours,
                          specialist_team=True, fast_prescreen=True,
                          fast_warmstart=fast_warmstart, fast_ratchet=True,
                          no_stagnation=True, strict_hill_climb=True, resume=resume)
            cmd = chain(rebar_cmd("yue2024_caps_cs", rb_dir, rebar_budget), rb_cal, _with_self_heal_retry(ec, out_dir))
            role = "rebar_then_full"
        jobs.append(PodJob(
            pod_id=pod_id, wave="immediate120", name=f"p2-c120-p{pod_id:02d}-caps-s{seed}",
            arena="yue2024_caps_cs", role=role, command=cmd, out_dir=out_dir,
            cpus=int(workers), timeout=int(timeout),
        ))

    # Pods 8-10: yue2024_lowv_cs seeds 0-2 (Pods 8-9 quick-bar -> evo; Pod 10 full 200-budget rebar -> seed2)
    for seed in range(3):
        pod_id += 1
        out_dir = f"{root}/lowv_cs/seed{seed}"
        if seed < 2:
            qb_dir = f"{out_dir}/quick_rebar"
            qb_cal = f"{qb_dir}/calibration.json"
            ec = _evo_cmd("yue2024_lowv_cs", out_dir, qb_cal, seed,
                          workers=workers, hours=hours, session_hours=session_hours,
                          specialist_team=True, fast_prescreen=True,
                          fast_warmstart=fast_warmstart, fast_ratchet=True,
                          no_stagnation=True, strict_hill_climb=True, resume=resume)
            cmd = chain(rebar_cmd("yue2024_lowv_cs", qb_dir, quick_rebar_budget), qb_cal, _with_self_heal_retry(ec, out_dir))
            role = "quickbar_then_full"
        else:
            rb_dir = f"{root}/{REBAR_SUBDIRS['yue2024_lowv_cs']}"
            rb_cal = f"{rb_dir}/calibration.json"
            ec = _evo_cmd("yue2024_lowv_cs", out_dir, rb_cal, seed,
                          workers=workers, hours=hours, session_hours=session_hours,
                          specialist_team=True, fast_prescreen=True,
                          fast_warmstart=fast_warmstart, fast_ratchet=True,
                          no_stagnation=True, strict_hill_climb=True, resume=resume)
            cmd = chain(rebar_cmd("yue2024_lowv_cs", rb_dir, rebar_budget), rb_cal, _with_self_heal_retry(ec, out_dir))
            role = "rebar_then_full"
        jobs.append(PodJob(
            pod_id=pod_id, wave="immediate120", name=f"p2-c120-p{pod_id:02d}-lowv-s{seed}",
            arena="yue2024_lowv_cs", role=role, command=cmd, out_dir=out_dir,
            cpus=int(workers), timeout=int(timeout),
        ))

    # Pods 11-12: yue2024_strong_k2_cs seeds 0-1 (Pod 11 quick-bar -> seed0; Pod 12 full 200-budget rebar -> seed1)
    for seed in range(2):
        pod_id += 1
        out_dir = f"{root}/strong_k2_cs/seed{seed}"
        if seed < 1:
            qb_dir = f"{out_dir}/quick_rebar"
            qb_cal = f"{qb_dir}/calibration.json"
            ec = _evo_cmd("yue2024_strong_k2_cs", out_dir, qb_cal, seed,
                          workers=workers, hours=hours, session_hours=session_hours,
                          specialist_team=True, fast_prescreen=True,
                          fast_warmstart=fast_warmstart, fast_ratchet=True,
                          no_stagnation=True, strict_hill_climb=True, resume=resume)
            cmd = chain(rebar_cmd("yue2024_strong_k2_cs", qb_dir, quick_rebar_budget), qb_cal, _with_self_heal_retry(ec, out_dir))
            role = "quickbar_then_full"
        else:
            rb_dir = f"{root}/{REBAR_SUBDIRS['yue2024_strong_k2_cs']}"
            rb_cal = f"{rb_dir}/calibration.json"
            ec = _evo_cmd("yue2024_strong_k2_cs", out_dir, rb_cal, seed,
                          workers=workers, hours=hours, session_hours=session_hours,
                          specialist_team=True, fast_prescreen=True,
                          fast_warmstart=fast_warmstart, fast_ratchet=True,
                          no_stagnation=True, strict_hill_climb=True, resume=resume)
            cmd = chain(rebar_cmd("yue2024_strong_k2_cs", rb_dir, rebar_budget), rb_cal, _with_self_heal_retry(ec, out_dir))
            role = "rebar_then_full"
        jobs.append(PodJob(
            pod_id=pod_id, wave="immediate120", name=f"p2-c120-p{pod_id:02d}-k2-s{seed}",
            arena="yue2024_strong_k2_cs", role=role, command=cmd, out_dir=out_dir,
            cpus=int(workers), timeout=int(timeout),
        ))

    # Pod 13: ablation no_specialists (immediate using wide_calibration)
    pod_id += 1
    out_dir = f"{root}/ablation_no_specialists/seed0"
    jobs.append(PodJob(
        pod_id=pod_id, wave="immediate120", name=f"p2-c120-p{pod_id:02d}-abl-nospec",
        arena="yue2024_wide_cs", role="ablation_no_specialists",
        command=_with_self_heal_retry(
            _evo_cmd("yue2024_wide_cs", out_dir, wide_calibration, 0,
                     workers=workers, hours=hours, session_hours=session_hours,
                     specialist_team=False, fast_prescreen=True,
                     fast_warmstart=fast_warmstart, fast_ratchet=True,
                     no_stagnation=True, strict_hill_climb=True, resume=resume),
            out_dir,
        ),
        out_dir=out_dir, cpus=int(workers), timeout=int(timeout),
    ))

    # Pod 14: ablation no_fast_solver (immediate using wide_calibration)
    pod_id += 1
    out_dir = f"{root}/ablation_no_fast_solver/seed0"
    jobs.append(PodJob(
        pod_id=pod_id, wave="immediate120", name=f"p2-c120-p{pod_id:02d}-abl-nofast",
        arena="yue2024_wide_cs", role="ablation_no_fast_solver",
        command=_with_self_heal_retry(
            _evo_cmd("yue2024_wide_cs", out_dir, wide_calibration, 0,
                     workers=workers, hours=hours, session_hours=session_hours,
                     specialist_team=True, fast_prescreen=False,
                     fast_warmstart=0, fast_ratchet=False,
                     no_stagnation=True, strict_hill_climb=True, resume=resume),
            out_dir,
        ),
        out_dir=out_dir, cpus=int(workers), timeout=int(timeout),
    ))

    # Pod 15: core_synth held-out family rediscovery (--holdout sece, immediate using wide_calibration)
    pod_id += 1
    out_dir = f"{root}/core_synth_holdout_sece"
    core_cmd = " ".join([
        "python3 -u -m piezo_synth.core_synth",
        "--arena yue2024_wide_cs",
        f"--out {out_dir}",
        f"--calibration {wide_calibration}",
        f"--n {int(core_synth_n)}",
        "--seed 0",
        "--holdout sece",
        f"--workers {int(workers)}",
        "--coldstart",
        "--auto-coldstart-repair",
        "--fast-prescreen",
        "--pareto-grid",
    ])
    jobs.append(PodJob(
        pod_id=pod_id, wave="immediate120", name=f"p2-c120-p{pod_id:02d}-core-sece",
        arena="yue2024_wide_cs", role="core_synth_holdout_sece",
        command=core_cmd, out_dir=out_dir, cpus=int(workers), timeout=int(timeout),
    ))

    assert len(jobs) == WAVE1_TOTAL_PODS, f"expected {WAVE1_TOTAL_PODS} pods, got {len(jobs)}"
    return jobs


def build_open_ic_jobs(
    out_root: str = DEFAULT_OUT_ROOT,
    base_calibration: str = DEFAULT_BASE_CALIBRATION,
    rebar_budget: int = 200,
    quick_rebar_budget: int = 32,
    hours: float = 160.0,
    session_hours: float = 114.0,
    workers: int = POD_CPUS,
    fast_warmstart: int = 48,
    resume: bool = True,
    timeout: int = POD_TIMEOUT,
    scratch: str = "6Gi",
) -> List[PodJob]:
    """3-pod (24-core) Future On-Chip (Physics-Bounded Silicon) self-chained jobs:
    - Pod 16: yue2024_open_ic_cs full 200-eval rebar across all ~38 1-inductor IEEE champions -> seed0
    - Pod 17: yue2024_open_ic_cs fast 32-eval quick rebar -> seed1
    - Pod 18: yue2024_caps_open_cs full 200-eval rebar across all inductorless IEEE circuits -> seed0
    """
    root = _clean_root(out_root)

    def rebar_cmd(arena_id: str, out_dir: str, budget: int) -> str:
        return " ".join([
            "python3 -u -m piezo_synth.evo_rebar",
            f"--arena {arena_id}",
            f"--calibration {base_calibration}",
            f"--out {out_dir}",
            f"--budget {int(budget)}",
            f"--workers {int(workers)}",
            "--coldstart",
            "--auto-coldstart-repair",
            "--pareto-grid",
        ])

    def chain(rebar_c: str, cal_path: str, evo_c: str) -> str:
        return f"if [ ! -s {cal_path} ]; then {rebar_c}; fi; {evo_c}"

    jobs: List[PodJob] = []

    # Pod 16: yue2024_open_ic_cs full 200-budget rebar -> seed0
    rb_open = f"{root}/{REBAR_SUBDIRS['yue2024_open_ic_cs']}"
    cal_open = f"{rb_open}/calibration.json"
    out16 = f"{root}/open_ic_cs/seed0"
    ec16 = _evo_cmd("yue2024_open_ic_cs", out16, cal_open, 0,
                    workers=workers, hours=hours, session_hours=session_hours,
                    specialist_team=True, fast_prescreen=True,
                    fast_warmstart=fast_warmstart, fast_ratchet=True,
                    no_stagnation=True, strict_hill_climb=True, resume=resume)
    jobs.append(PodJob(
        pod_id=16, wave="open_ic", name="p2-c120-p16-open-ic-s0",
        arena="yue2024_open_ic_cs", role="rebar_then_full_open_ic",
        command=chain(rebar_cmd("yue2024_open_ic_cs", rb_open, rebar_budget), cal_open, _with_self_heal_retry(ec16, out16)),
        out_dir=out16, cpus=int(workers), scratch=scratch, timeout=int(timeout),
    ))

    # Pod 17: yue2024_open_ic_cs quick 32-budget rebar -> seed1
    out17 = f"{root}/open_ic_cs/seed1"
    qb17 = f"{out17}/quick_rebar"
    cal17 = f"{qb17}/calibration.json"
    ec17 = _evo_cmd("yue2024_open_ic_cs", out17, cal17, 1,
                    workers=workers, hours=hours, session_hours=session_hours,
                    specialist_team=True, fast_prescreen=True,
                    fast_warmstart=fast_warmstart, fast_ratchet=True,
                    no_stagnation=True, strict_hill_climb=True, resume=resume)
    jobs.append(PodJob(
        pod_id=17, wave="open_ic", name="p2-c120-p17-open-ic-s1",
        arena="yue2024_open_ic_cs", role="quickbar_then_full_open_ic",
        command=chain(rebar_cmd("yue2024_open_ic_cs", qb17, quick_rebar_budget), cal17, _with_self_heal_retry(ec17, out17)),
        out_dir=out17, cpus=int(workers), scratch=scratch, timeout=int(timeout),
    ))

    # Pod 18: yue2024_caps_open_cs full 200-budget rebar -> seed0
    rb_copen = f"{root}/{REBAR_SUBDIRS['yue2024_caps_open_cs']}"
    cal_copen = f"{rb_copen}/calibration.json"
    out18 = f"{root}/caps_open_cs/seed0"
    ec18 = _evo_cmd("yue2024_caps_open_cs", out18, cal_copen, 0,
                    workers=workers, hours=hours, session_hours=session_hours,
                    specialist_team=True, fast_prescreen=True,
                    fast_warmstart=fast_warmstart, fast_ratchet=True,
                    no_stagnation=True, strict_hill_climb=True, resume=resume)
    jobs.append(PodJob(
        pod_id=18, wave="open_ic", name="p2-c120-p18-caps-open-s0",
        arena="yue2024_caps_open_cs", role="rebar_then_full_caps_open",
        command=chain(rebar_cmd("yue2024_caps_open_cs", rb_copen, rebar_budget), cal_copen, _with_self_heal_retry(ec18, out18)),
        out_dir=out18, cpus=int(workers), scratch=scratch, timeout=int(timeout),
    ))

    return jobs


def submit_jobs(
    jobs: Sequence[PodJob],
    cwd: Path,
    *,
    work_root: str = "/work",
    image: Optional[str] = None,
    dry_run: bool = False,
    runner: Optional[Callable] = None,
) -> List[dict]:
    """Submit a list of PodJob specs to Panda (or dry-run print without invoking gpu.run)."""
    cwd = Path(cwd).resolve()
    records: List[dict] = []

    if dry_run:
        total_cpus = sum(j.cpus for j in jobs)
        print(f"[dry-run] {len(jobs)} pod(s), {total_cpus} total CPU cores", flush=True)
        for j in jobs:
            logfile = f"runs/logs/{j.name}.log"
            wrapped = wrap_command(j.command, logfile, j.scratch)
            print(f"  [{j.wave} #{j.pod_id:02d}] {j.name} ({j.cpus}c/{j.memory}/shm={j.shm}/scratch={j.scratch}/t={j.timeout}s): {j.command}",
                  flush=True)
            records.append(asdict(j) | {"logfile": logfile, "wrapped": wrapped, "dry_run": True})
        return records

    try:
        subdir = cwd.relative_to(Path(work_root).resolve()).as_posix()
    except ValueError as exc:
        raise ValueError(f"run this from a folder under {work_root} (jobs only see {work_root}); now in {cwd}") from exc

    if runner is None:
        from gpu import run as runner  # pragma: no cover - cluster-only runtime API
    img = image or ltspice_image()
    (cwd / "runs" / "logs").mkdir(parents=True, exist_ok=True)
    jobs_log = cwd / "runs" / "jobs.jsonl"

    for j in jobs:
        logfile = f"runs/logs/{j.name}.log"
        wrapped = wrap_command(j.command, logfile, j.scratch)
        job_id = runner(
            wrapped,
            image=img,
            gpus=0,
            cpus=j.cpus,
            memory=j.memory,
            shm=j.shm,
            scratch=j.scratch,
            timeout=j.timeout,
            name=j.name,
            subdir=subdir,
        )
        rec = {
            "time": time.strftime("%Y-%m-%d %H:%M:%S"),
            "job": job_id,
            "wave": j.wave,
            "pod_id": j.pod_id,
            "name": j.name,
            "arena": j.arena,
            "role": j.role,
            "cpus": j.cpus,
            "memory": j.memory,
            "shm": j.shm,
            "scratch": j.scratch,
            "timeout": j.timeout,
            "command": j.command,
            "log": logfile,
        }
        with jobs_log.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec) + "\n")
        print(f"submitted [{j.wave} #{j.pod_id:02d}] {job_id} ({j.name}): log {logfile}", flush=True)
        records.append(rec)
    return records


def _parse_pod_filter(spec: Optional[str]) -> Optional[set]:
    if not spec:
        return None
    out = set()
    for part in spec.split(","):
        p = part.strip()
        if not p:
            continue
        if "-" in p:
            lo, hi = p.split("-", 1)
            out.update(range(int(lo), int(hi) + 1))
        else:
            out.add(int(p))
    return out


def main(argv: Optional[Sequence[str]] = None, runner: Optional[Callable] = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--wave", choices=("wave0", "wave1", "all", "immediate120", "open_ic"), default="immediate120",
                    help="which launch wave to submit: immediate120 (15 self-chained pods = 120 cores at t=0), open_ic (3 Future On-Chip pods), wave0, wave1, or all")
    ap.add_argument("--pods", default=None,
                    help="optional subset of 1-based pod IDs within the chosen wave, e.g. 1-4,13,15")
    ap.add_argument("--dry-run", action="store_true", help="print commands and resource specs without submitting")
    ap.add_argument("--out-root", default=DEFAULT_OUT_ROOT)
    ap.add_argument("--base-calibration", default=DEFAULT_BASE_CALIBRATION,
                    help="Wave-0 source calibration.json whose fitted device models are reused")
    ap.add_argument("--calibration", default=None,
                    help="optional single calibration.json override for all Wave-1 pods (default: Wave-0 rebar outputs)")
    ap.add_argument("--rebar-budget", type=int, default=200)
    ap.add_argument("--hours", type=float, default=160.0, help="total budget across resumes for Wave-1 evo_run pods")
    ap.add_argument("--session-hours", type=float, default=114.0,
                    help="per-pod session limit (keep < timeout/3600 so sims.tar.gz packs cleanly)")
    ap.add_argument("--fast-warmstart", type=int, default=48)
    ap.add_argument("--core-synth-n", type=int, default=2000)
    ap.add_argument("--resume", action="store_true", help="append --resume to Wave-1 evo_run commands")
    ap.add_argument("--scratch", default=POD_SCRATCH, help="per-pod /scratch local disk size (default 5Gi)")
    ap.add_argument("--llm-concurrency", type=int, default=2, help="concurrent LLM streams per evo_run pod")
    ap.add_argument("--timeout", type=int, default=POD_TIMEOUT)
    ap.add_argument("--image", default=None, help="default: this namespace's ltspice-cpu image")
    ap.add_argument("--work-root", default="/work", help=argparse.SUPPRESS)
    ap.add_argument("--cwd", default=None, help=argparse.SUPPRESS)
    args = ap.parse_args(argv)

    from dataclasses import replace as _dc_replace

    jobs: List[PodJob] = []
    if args.wave == "immediate120":
        jobs.extend(build_immediate120_jobs(
            out_root=args.out_root, base_calibration=args.base_calibration,
            rebar_budget=args.rebar_budget, hours=args.hours, session_hours=args.session_hours,
            workers=POD_CPUS, fast_warmstart=args.fast_warmstart,
            core_synth_n=args.core_synth_n, resume=True if args.resume else True, timeout=args.timeout,
        ))
    if args.wave == "open_ic":
        jobs.extend(build_open_ic_jobs(
            out_root=args.out_root, base_calibration=args.base_calibration,
            rebar_budget=args.rebar_budget, hours=args.hours, session_hours=args.session_hours,
            workers=POD_CPUS, fast_warmstart=args.fast_warmstart,
            resume=True, timeout=args.timeout, scratch=args.scratch if args.scratch != POD_SCRATCH else "6Gi",
        ))
    if args.wave in ("wave0", "all"):
        jobs.extend(build_wave0_jobs(
            out_root=args.out_root, base_calibration=args.base_calibration,
            budget=args.rebar_budget, workers=POD_CPUS, timeout=args.timeout,
        ))
    if args.wave in ("wave1", "all"):
        jobs.extend(build_wave1_jobs(
            out_root=args.out_root, calibration_override=args.calibration,
            hours=args.hours, session_hours=args.session_hours,
            workers=POD_CPUS, fast_warmstart=args.fast_warmstart,
            core_synth_n=args.core_synth_n, resume=args.resume, timeout=args.timeout,
        ))
    if args.scratch != POD_SCRATCH and args.wave != "open_ic":
        jobs = [_dc_replace(j, scratch=args.scratch) for j in jobs]

    want_pods = _parse_pod_filter(args.pods)
    if want_pods is not None:
        jobs = [j for j in jobs if j.pod_id in want_pods]
    if not jobs:
        print("no matching pods selected", flush=True)
        return 1

    submit_jobs(
        jobs,
        Path(args.cwd or os.getcwd()),
        work_root=args.work_root,
        image=args.image,
        dry_run=bool(args.dry_run),
        runner=runner,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
