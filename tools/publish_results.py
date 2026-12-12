"""Publish the light part of the run folders to the `results` branch on GitHub, so the results can be
read (and the code fixed) from another machine. Runs from Panda's notebook; needs git and network
access to github.com (GIT_ASKPASS supplies the token, see tools/git_askpass.sh).

    python3 tools/publish_results.py --message "smoke test after the diode fix"

Published: reports, JSON, CSV, logs, netlists and LTspice logs (each at most a few MB), plus a listing
of every simulation folder (sims_index.txt). Never published: .raw waveforms, anything larger, and the
per-design candidates/ folders (candidates.csv and selected/ carry what they hold).
The results branch is kept in a separate worktree beside the repository (<repo>-results), so the
repository's own checkout and branch are not touched.
Inside every top-level run folder that exists here (runs/bench2, runs/logs, ...), the branch mirrors the
repository: a file moved aside or deleted is removed from the branch too. Run folders that exist only on
the branch (published from another Panda folder, e.g. runs/exp) are kept. Older versions remain in the
branch's history.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import time
from collections import defaultdict
from pathlib import Path

BRANCH = "results"
KEEP_SUFFIXES = {".md", ".json", ".jsonl", ".csv", ".log", ".txt", ".net", ".tex", ".png", ".pdf"}
MAX_FILE = 5 * 2**20            # bytes, outside sims/
MAX_SIM_FILE = 200 * 2**10      # bytes, inside sims/ (netlists and LTspice logs only)
MAX_SIM_FILES = 60              # per run folder
MAX_LLM_FILES_EACH_END = 20     # per llm/ folder of a runs/evo run (one file per model call): first and last


def git(cwd, *args, check=True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True, check=check,
                          env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})


def _ensure_worktree(repo: Path, wt: Path) -> None:
    git(repo, "fetch", "--quiet", "origin", check=False)
    remote_has = bool(git(repo, "ls-remote", "--heads", "origin", BRANCH, check=False).stdout.strip())
    if wt.exists():
        if remote_has:
            git(wt, "pull", "--quiet", "--ff-only", "origin", BRANCH, check=False)
            # Commits left by failed pushes are folded into the next one: the branch moves back to what GitHub
            # has and the files stay, so one commit carries the current state and a large old commit is
            # never sent (the next publish writes the files again anyway).
            ahead = git(wt, "rev-list", "--count", f"origin/{BRANCH}..HEAD", check=False).stdout.strip()
            if ahead.isdigit() and int(ahead) > 0:
                git(wt, "reset", "--soft", "--quiet", f"origin/{BRANCH}", check=False)
                print(f"{ahead} unpushed results commit(s) folded into this publish")
        return
    git(repo, "worktree", "prune", check=False)
    if remote_has:
        git(repo, "worktree", "add", "--quiet", "-B", BRANCH, str(wt), f"origin/{BRANCH}")
    else:
        git(repo, "worktree", "add", "--quiet", "--detach", str(wt))
        git(wt, "checkout", "--quiet", "--orphan", BRANCH)
        git(wt, "rm", "-r", "-f", "--quiet", ".", check=False)
        for p in wt.iterdir():          # files git did not track (none expected) are removed too
            if p.name != ".git":
                shutil.rmtree(p) if p.is_dir() else p.unlink()


def _collect(repo: Path):
    """[(source, relative destination)] and {run folder: sims listing lines}."""
    picked, sim_counts = [], defaultdict(int)
    listings = defaultdict(list)
    runs = repo / "runs"
    llm_files = defaultdict(list)
    for f in sorted(runs.rglob("*")) if runs.exists() else []:
        if not f.is_file():
            continue
        rel = f.relative_to(repo)
        parts = rel.parts
        if len(parts) > 2 and parts[1] == "evo" and "llm" in parts[:-1]:
            # every prompt, reasoning and answer of a long run: thousands of files; the first and the last
            # ones show how the run started and where it is
            llm_files[Path(*parts[:parts.index("llm") + 1])].append((f, rel))
            continue
        if "candidates" in parts[:-1]:
            # one circuit.json per evaluated design: tens of thousands of files over a benchmark, which made
            # the push too large for GitHub over HTTPS. candidates.csv holds their numbers, selected/ the winner.
            continue
        size = f.stat().st_size
        if "sims" in parts:
            k = parts.index("sims")
            run_dir = Path(*parts[:k])
            listings[run_dir].append(f"{Path(*parts[k + 1:]).as_posix()}\t{size}")
            if f.suffix in (".log", ".net") and size <= MAX_SIM_FILE and sim_counts[run_dir] < MAX_SIM_FILES:
                sim_counts[run_dir] += 1
                picked.append((f, rel))
            continue
        if f.suffix.lower() in KEEP_SUFFIXES and size <= MAX_FILE:
            picked.append((f, rel))
    n = MAX_LLM_FILES_EACH_END
    for files in llm_files.values():
        keep = files if len(files) <= 2 * n else files[:n] + files[-n:]
        picked += [(f, rel) for f, rel in keep if f.stat().st_size <= MAX_FILE]
    gen = repo / "paper" / "generated"
    for f in sorted(gen.rglob("*")) if gen.exists() else []:
        if f.is_file() and f.stat().st_size <= MAX_FILE:
            picked.append((f, Path("paper_generated") / f.relative_to(gen)))
    return picked, listings


def _prune(repo: Path, wt: Path, keep: set) -> None:
    """Remove from the results worktree every published file that this publish would not write again (a
    run moved aside or removed on Panda), so stale files never mix with new runs. Only inside top-level
    run folders that exist in this repository: runs/exp published from another Panda folder stays.
    paper_generated/ is mirrored when paper/generated exists. Earlier versions stay in the history."""
    trees = [wt / "runs" / p.name for p in (repo / "runs").iterdir()] if (repo / "runs").exists() else []
    if (repo / "paper" / "generated").exists():
        trees.append(wt / "paper_generated")
    for base in trees:
        if base.is_file():
            if base.relative_to(wt).as_posix() not in keep:
                base.unlink()
            continue
        if not base.exists():
            continue
        for f in sorted(base.rglob("*"), reverse=True):
            rel = f.relative_to(wt).as_posix()
            if f.is_file() and rel not in keep:
                f.unlink()
            elif f.is_dir() and not any(f.iterdir()):
                f.rmdir()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", default=str(Path(__file__).resolve().parents[1]))
    ap.add_argument("--message", default="", help="what these results are (goes in the commit message)")
    a = ap.parse_args(argv)
    repo = Path(a.repo).resolve()
    wt = repo.parent / f"{repo.name}-results"
    _ensure_worktree(repo, wt)
    picked, listings = _collect(repo)
    keep = {rel.as_posix() for _, rel in picked} | {(run_dir / "sims_index.txt").as_posix() for run_dir in listings}
    _prune(repo, wt, keep)
    for src, rel in picked:
        dst = wt / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    for run_dir, lines in listings.items():
        out = wt / run_dir / "sims_index.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("file\tbytes\n" + "\n".join(lines[:5000]) + "\n", encoding="utf-8")
    git(wt, "add", "-A")
    if git(wt, "diff", "--cached", "--quiet", check=False).returncode == 0:
        head = git(wt, "rev-parse", "--verify", "--quiet", "HEAD", check=False).stdout.strip()
        remote = git(wt, "ls-remote", "origin", f"refs/heads/{BRANCH}", check=False)
        if not head or (remote.returncode == 0 and remote.stdout.split()[:1] == [head]):
            print("nothing new to publish")
            return 0
        print("no new files; pushing results committed earlier that never reached GitHub")
        return _push(wt, "earlier results")
    head = git(repo, "rev-parse", "--short", "HEAD", check=False).stdout.strip()
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    (wt / "PUBLISHED.md").write_text(
        f"# Results published from Panda\n\nLast publish: {stamp}, code at commit {head}.\n\n"
        f"{a.message}\n", encoding="utf-8")
    git(wt, "add", "-A")
    name = git(repo, "config", "user.name", check=False).stdout.strip() or "Panda results"
    email = git(repo, "config", "user.email", check=False).stdout.strip() or "panda-results@noreply.invalid"
    msg = f"results {stamp} (code {head})" + (f": {a.message}" if a.message else "")
    git(wt, "-c", f"user.name={name}", "-c", f"user.email={email}", "commit", "--quiet", "-m", msg)
    return _push(wt, f"{len(picked) + len(listings)} files: {msg}")


def _push(wt: Path, what: str) -> int:
    p = git(wt, "push", "--quiet", "-u", "origin", BRANCH, check=False)
    if p.returncode != 0:
        print("push failed:", p.stderr.strip()[-500:])
        print("(the results stay committed here and are pushed on the next successful run)")
        return 1
    print(f"published to branch '{BRANCH}': {what}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
