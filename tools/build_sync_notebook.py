"""Generate panda_sync.ipynb: run the repository's code on Panda and publish the results to GitHub.

    python tools/build_sync_notebook.py
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

INTRO = """# Panda <-> GitHub: chạy code mới nhất, đẩy kết quả lên GitHub

Notebook này chỉ có 4 ô. Code nằm trên GitHub (`anphammmm/piezo-topology-synthesis`). Ô 1 lấy bản mới
nhất về, ô 2 chạy việc trên Panda (job LTspice, không dùng GPU), ô 3 xem tiến độ, ô 4 đẩy kết quả gọn
(báo cáo, CSV, log, không có waveform) lên nhánh `results`. Claude trên laptop đọc kết quả từ
nhánh đó, sửa code, push. Bạn chạy lại ô 1 là có bản sửa.

**Đặt notebook này ở ngoài thư mục repo**, ví dụ `/work/hpham/panda_sync.ipynb`. Jupyter lưu output vào
file notebook; nếu nó nằm trong repo thì `git pull` sẽ bị chặn vì file đã bị sửa.

Lần đầu: tạo file token theo `docs/panda-sync.md` (bước 1-2), rồi chạy ô 1.
"""

SETUP = '''import os, sys, json, glob, time, subprocess, importlib
from pathlib import Path

ME = "ltspice/claude"                        # <-- thư mục của bạn trong /work
GITHUB_USER = "anphammmm"
URL = "https://github.com/anphammmm/piezo-topology-synthesis.git"
BRANCH = "feat/v2-screen-size-paper"
REPO = Path(f"/work/{ME}/piezo-topology-synthesis-shallow")   # the working clone on Panda (the plain-named folder is a broken clone)
SECRETS = Path(f"/work/{ME}/.secrets")
TOKEN_FILE = SECRETS / "github_token"

ENV = dict(os.environ, GIT_TERMINAL_PROMPT="0")
if TOKEN_FILE.exists():                         # needed only to publish results (cell 4); the repo is public
    ASKPASS = SECRETS / "askpass.sh"            # git gets the token from here; it is never printed
    ASKPASS.write_text('#!/bin/sh\\ncase "$1" in Username*) echo "$GITHUB_USER" ;; *) cat "$PIEZO_TOKEN_FILE" ;; esac\\n')
    ASKPASS.chmod(0o700)
    ENV.update(GIT_ASKPASS=str(ASKPASS), GITHUB_USER=GITHUB_USER, PIEZO_TOKEN_FILE=str(TOKEN_FILE))
else:
    print(f"(chưa có token ở {TOKEN_FILE}: lấy code và chạy được, nhưng ô 4 sẽ không đẩy kết quả lên được)")

def sh(*cmd, cwd=REPO, check=True, timeout=300):
    print("$", " ".join(cmd[:3]), "...", flush=True)
    try:
        p = subprocess.run(cmd, cwd=cwd, env=ENV, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"'{' '.join(cmd[:3])}' took more than {timeout} s and was stopped "
                           "(network to GitHub, or a git lock left by an interrupted run: see docs/panda-sync.md)")
    out = (p.stdout + p.stderr).strip()
    if out:
        print(out[-3000:])
    if check and p.returncode != 0:
        raise RuntimeError(f"failed: {' '.join(cmd)}")
    return p

if not REPO.exists():
    sh("git", "clone", "--quiet", URL, str(REPO), cwd=REPO.parent)
sh("git", "config", "user.name", f"{GITHUB_USER} (Panda)")
sh("git", "config", "user.email", f"{GITHUB_USER}@users.noreply.github.com")
sh("git", "fetch", "--quiet", "origin")
sh("git", "checkout", "--quiet", BRANCH)
sh("git", "pull", "--ff-only", "--quiet", "origin", BRANCH)
sh("git", "log", "-1", "--format=code: %h %s (%cr)")

if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))               # the repository has no gpu.py, so nothing is shadowed
# drop every cached module of the repository, so the code just pulled is what runs (reloading a few
# modules kept stale ones such as piezo_synth.spec)
for m in [m for m in sys.modules if m in ("piezo_synth", "tools") or m.startswith(("piezo_synth.", "tools."))]:
    del sys.modules[m]
import piezo_synth.experiments, tools.panda_submit, tools.panda_campaign
from gpu import jobs, log, cancel

def submit(name, cmd, timeout=4 * 3600):
    tools.panda_submit.main(["--cwd", str(REPO), "--name", name, "--timeout", str(timeout), "--", cmd])
print("ready")'''

TASK_MD = """## 2. Chạy việc

Đặt `TASK` rồi chạy ô. Mỗi lần chỉ nên chạy một việc có LTspice (chúng dùng chung Wine).
- `"smoke"`: kiểm tra nhanh, khoảng 2 phút (chạy đầu tiên, và sau mỗi lần đổi mô hình linh kiện).
- `"single"`: một lần tìm kiếm đầy đủ, khoảng 30-60 phút.
- `"waves"`: waveform của thiết kế tốt nhất trong lần `single` gần nhất.
- `"campaign"`: toàn bộ thí nghiệm cho paper (8 biến thể x 5 seed, vài tiếng; chạy lại thì chạy tiếp).
- `"random_rerun"`: chạy lại baseline random với đủ ngân sách 3000 mô phỏng. Các run random cũ được chuyển
  (không xóa) sang `runs/exp_superseded/`.
- `"speccheck"`: kiểm tra 6 spec (P1-P6) không cần Gemma: FBR, mạch sách giáo khoa (có sizing) và witness
  trên từng spec, khoảng 1 tiếng. Chạy cái này TRƯỚC `"bench"`.
- `"bench2"`: benchmark cho paper (bản 2, prompt trung tính): dừng các job `piezo-bench-p1..p5` cũ, chuyển các
  run `full` đã xong của chúng (prompt cũ) thành biến thể `hinted` trong `runs/bench2`, rồi submit 5 job
  (mỗi spec một job): 5 spec x (full, no_screen, no_diag, hinted x 5 seed + random x 3 seed) = 115 run,
  khoảng 18 run đã có sẵn nhờ bước chuyển. Chạy NGAY sau khi ô 1 lấy code mới, để các job cũ không chạy tiếp
  với prompt mới. Chạy lại thì chạy tiếp.
- `"bench2_full_rerun"`: chạy lại riêng biến thể `full` (25 run) với prompt trung tính đã sửa (neutral-2). Các run
  `full` cũ (neutral-1: 75 % đề xuất sai cú pháp) được chuyển (không xóa) sang `runs/bench2_superseded/`.
  5 job `piezo-bench2-p*-full`, khoảng 6-10 tiếng.
- `"bench3"`: benchmark 3 cho paper: 6 spec (P1-P6) x 5 nhánh (full, hinted, oneshot, template, random) x 10 seed,
  ablation (full, no_screen, no_diag, sync_sizing) trên P2/P4/P5 với seed 11-30 (mỗi spec 2 job: seed 11-20 và 21-30),
  và nhánh bộ điều khiển `uvlo` (`full_uvlo`) trên P1 và P4 = 560 run trong 14 job (`piezo-bench3-*`), vào `runs/bench3`.
  Mất nhiều ngày. Chạy theo đợt (nhiều job song song làm Gemma chậm): đặt `BENCH3_PART` trong nhánh `bench3` của ô
  lệnh: `"main"` (6 job spec chính) trước, xong mới `"ablation"` (6 job), rồi `"uvlo"` (2 job); `"all"` = tất cả.
  Mỗi lần chạy `bench3` chỉ hủy các job của chính đợt đang chọn (`BENCH3_PART`) mà bạn đang chạy (các đợt khác giữ nguyên; nghỉ 30 giây), chuyển (không xóa)
  thư mục seed dở dang sang `seedN.incomplete-<thời gian>`, rồi chạy tiếp từ chỗ còn thiếu. Thứ tự khuyến nghị
  (chi tiết ở README, mục "Benchmark v3 (bench3)"): `"speccheck"` trên P6 trước, một lần chạy `single` với
  `--controller uvlo` để kiểm tra hội tụ, rồi `bench3` theo đợt.
- `"classic"`: so LLM với các phương pháp tối ưu cổ điển ở khâu chọn cấu trúc mạch: nhánh `sa` (simulated
  annealing), `ga` (genetic algorithm), `uct` (tìm kiếm cây Monte Carlo, kiểu reinforcement learning) thay Gemma,
  cùng bộ lọc, cùng ES chỉnh giá trị, cùng ngân sách. 6 spec x 3 nhánh x 10 seed = 180 run (60 mỗi nhánh) trong 6 job
  `piezo-bench3-classic-p*`, vào `runs/bench3`. Không dùng GPU, không gọi Gemma. Khoảng 30-33 tiếng (6 job song song,
  60 GiB scratch). Chạy sau khi một run thử `--baseline sa` đã xong; chạy lại thì hủy job cũ của đợt này rồi chạy tiếp.
- `"audit3"`: kiểm tra bộ lọc công suất (screen) trên `runs/bench2` và `runs/bench3`, 30 mẫu, khoảng 1-2 tiếng.
- `"longH4"`: sau khi `bench3` xong: mô phỏng dài 3 s ở điều kiện H4 cho mọi thiết kế được chọn trong `runs/bench3`
  (mỗi spec một job `piezo-longh4-p*`; các run `full_uvlo` được mô phỏng lại với bộ điều khiển uvlo), khoảng 2-6 tiếng.
- `"mc200"`: sau khi `bench3` xong: Monte Carlo 200 mẫu x 10 điều kiện cho một thiết kế của mỗi spec, chọn theo thứ tự:
  run `full` đầu tiên đạt met_all; nếu không có thì run `full` đầu tiên đạt met_search; nếu vẫn không có thì run đầu
  tiên đạt met_search ở các nhánh hinted, oneshot, template (đầu tiên = seed nhỏ nhất); không có thì bỏ qua spec đó.
  Mỗi spec một job `piezo-mc200-p*`, khoảng 6-12 tiếng.
- `"claude_probe"`: đo token và chi phí thật của Claude (API Anthropic) để lập ngân sách: nhánh `full` với
  `claude-opus-5-5` (effort medium) trên P1 rồi P3, seed 0, mỗi run dừng gọi model khi tốn 6 USD. Một job
  `piezo-claude-probe`, vào `runs/claude_probe`, khoảng 1-2 tiếng. Cần file key `/work/<ME>/.anthropic-key`
  (một dòng, `chmod 600`); key không bao giờ được in ra.
- Tìm mạch hơn con người (Gemma 4 31B thinking qua cổng LiteLLM, README mục "Beat-the-human search"), chạy theo
  thứ tự, mỗi bước sau khi bước trước đã ổn: `"evo_itest"` (kiểm tra cú pháp LTspice của netlist mới, vài phút),
  `"evo_cal"` (hiệu chuẩn sân JSSC 2024 và tính mức của con người, khoảng 1-3 tiếng, vào `runs/evo/cal2`),
  `"evo_smoke"` (1 đảo, 30 phút, vào `runs/evo/smoke`), rồi `"evo"` (lần chạy thật 48 tiếng, vào
  `runs/evo/yue2024-s1`; mỗi job tối đa 12 tiếng, tự lưu và dừng trước khi hết giờ, chạy lại `"evo"` để chạy tiếp cho tới khi
  `outcome.json` báo dừng khác `session_time`). Cần file key `/work/hpham/.litellm-key` (một dòng, `chmod 600`);
  key không bao giờ được in ra."""

# job names of the first benchmark, the only jobs the "bench2" task stops (all submitted from this notebook)
OLD_BENCH_JOB = r"piezo-bench-p[1-5]"

TASK = '''TASK = "smoke"
stamp = time.strftime("%Y%m%d-%H%M%S")
if TASK == "smoke":
    submit("piezo-smoke", "rm -rf runs/smoke && python3 -u -m piezo_synth.run --smoke --out runs/smoke", 3600)
elif TASK == "single":
    submit("piezo-single", f"python3 -u -m piezo_synth.run --out runs/single-{stamp}")
elif TASK == "waves":
    sel = sorted(REPO.glob("runs/single-*/selected/circuit.json"))
    assert sel, "chưa có lần chạy single nào hoàn tất"
    run_dir = sel[-1].parent.parent.relative_to(REPO).as_posix()
    submit("piezo-waves",
           f"python3 -u -m piezo_synth.reproduce {run_dir}/selected/circuit.json --out {run_dir}/waves-selected "
           f"--conditions S1,S4 --waveforms && python3 -u -m piezo_synth.reproduce "
           f"{run_dir}/candidates/c0000/circuit.json --out {run_dir}/waves-reference --conditions S1,S4 --waveforms",
           1800)
elif TASK == "campaign":
    tools.panda_campaign.main(["--cwd", str(REPO)])
elif TASK == "speccheck":
    submit("piezo-speccheck", "python3 -u -m piezo_synth.speccheck --out runs/speccheck", 4 * 3600)
elif TASK == "bench2" or TASK == "bench":   # "bench" kept as an alias
    import re
    stopped = set()
    jl = REPO / "runs/jobs.jsonl"
    for line in (jl.read_text().splitlines() if jl.exists() else []):
        j = json.loads(line)
        if re.fullmatch(r"@OLD_BENCH_JOB@", j.get("name", "")) and j["job"] not in stopped:
            stopped.add(j["job"])
            try:
                cancel(j["job"])
                print("stopped old benchmark job", j["job"])
            except Exception as e:
                print("could not stop", j["job"], "(probably finished already):", e)
    if stopped:
        time.sleep(30)                          # let the stopped pods exit before their runs are moved
    sh(sys.executable, "tools/migrate_hinted.py", "--apply")
    tools.panda_campaign.main(["--cwd", str(REPO), "--bench"])
elif TASK == "bench2_full_rerun":
    dest = f"runs/bench2_superseded/full-neutral1-{stamp}"
    sh(sys.executable, "tools/set_aside.py", "runs/bench2", "full", dest)
    tools.panda_campaign.main(["--cwd", str(REPO), "--bench", "--variants", "full"])
elif TASK == "bench3" or TASK == "classic":
    # wave: main | ablation | uvlo | all (many parallel jobs slow Gemma: main first); TASK "classic" = sa, ga, uct
    BENCH3_PART = "classic" if TASK == "classic" else "main"
    from piezo_synth.experiments import bench3_names_to_cancel
    stopped = set()
    jl = REPO / "runs/jobs.jsonl"
    jl_lines = jl.read_text().splitlines() if jl.exists() else []
    own = set(bench3_names_to_cancel(jl_lines, BENCH3_PART))     # only the jobs this wave resubmits
    for line in jl_lines:
        try:
            j = json.loads(line)
        except ValueError:
            continue
        if j.get("name", "") in own and j["job"] not in stopped:
            stopped.add(j["job"])
            try:
                cancel(j["job"])
                print("stopped bench3 job", j["job"])
            except Exception as e:
                print("could not stop", j["job"], "(probably finished already):", e)
    if stopped:
        time.sleep(30)                          # let the stopped pods exit; unfinished seed folders are moved aside
    tools.panda_campaign.main(["--cwd", str(REPO), "--bench3", "--bench3-part", BENCH3_PART])
elif TASK == "audit3":
    submit("piezo-audit3", "python3 -u -m piezo_synth.screenaudit --roots runs/bench2,runs/bench3 --n 30 --seed 1 "
                           "--out runs/audit3", 4 * 3600)
elif TASK == "longH4":
    from piezo_synth.experiments import longh4_commands
    for sp in [f"P{i}" for i in range(1, 7)]:
        cmds = longh4_commands(REPO / "runs/bench3", sp, REPO)
        if cmds:
            submit(f"piezo-longh4-{sp.lower()}", " ; ".join(cmds), 12 * 3600)
elif TASK == "mc200":
    from piezo_synth.experiments import pick_mc_design
    for sp in [f"P{i}" for i in range(1, 7)]:
        best = pick_mc_design(REPO / "runs/bench3", sp)
        if best is None:
            print(sp, ": chưa có thiết kế nào đạt met_search ở các nhánh full/hinted/oneshot/template, bỏ qua")
            continue
        rel = best.relative_to(REPO).as_posix()
        submit(f"piezo-mc200-{sp.lower()}",
               f"python3 -u -m piezo_synth.reproduce {rel}/selected/circuit.json --spec {sp} --mc 200 "
               f"--conditions S1,S2,S3,S4,S5,S6,H1,H2,H3,H4 --out {rel}/mc200", 12 * 3600)
elif TASK == "random_rerun":
    import shutil
    old = REPO / "runs/exp/random"
    if old.exists():
        dest = REPO / f"runs/exp_superseded/random-{stamp}"
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(old), str(dest))
        for f in REPO.glob("runs/exp/random-seed*.log"):
            shutil.move(str(f), str(dest / f.name))
        print(f"old random runs moved to {dest.relative_to(REPO)}")
    tools.panda_campaign.main(["--cwd", str(REPO), "--variants", "random"])
elif TASK == "claude_probe":
    KEY = REPO.parent / ".anthropic-key"        # outside the repository; read by the job, never printed
    assert KEY.exists(), f"chưa có file key {KEY}"
    KEY.chmod(0o600)
    runs = [f"python3 -u -m piezo_synth.run --spec {sp} --seed 0 --label full --claude claude-opus-5-5 "
            f"--claude-effort medium --cost-cap 6 --out runs/claude_probe/{sp}-opus55-seed0" for sp in ("P1", "P3")]
    submit("piezo-claude-probe", " ; ".join(runs), 3 * 3600)
elif TASK in ("evo_itest", "evo_cal", "evo_smoke", "evo"):
    EVO_KEY = Path("/work/hpham/.litellm-key")   # LiteLLM gateway key; read by the job, never printed
    CAL = "runs/evo/cal2/calibration.json"
    if TASK == "evo_itest":
        submit("evo-itest", "python3 -m unittest tests.test_evo_netlist tests.test_evo_humans -v", 3600)
    elif TASK == "evo_cal":
        submit("evo-cal", "python3 -u -m piezo_synth.evo_run --arena yue2024_sshi --out runs/evo/cal2 "
                          "--calibrate-only", 4 * 3600)
    else:
        assert EVO_KEY.exists(), f"chưa có file key {EVO_KEY}"
        assert (REPO / CAL).exists(), "chưa có hiệu chuẩn: chạy TASK = evo_cal trước"
        EVO_KEY.chmod(0o600)
        if TASK == "evo_smoke":
            submit("evo-smoke", "python3 -u -m piezo_synth.evo_run --arena yue2024_sshi --out runs/evo/smoke "
                                f"--islands 1 --hours 0.5 --size-budget 48 --mc 4 --llm-key {EVO_KEY} --calibration {CAL}", 3600)
        else:
            submit("evo-yue", "python3 -u -m piezo_synth.evo_run --arena yue2024_sshi --out runs/evo/yue2024-s1 "
                              f"--resume --hours 48 --session-hours 12 --llm-key {EVO_KEY} --calibration {CAL}",
                   13 * 3600)
else:
    raise ValueError(TASK)'''.replace("@OLD_BENCH_JOB@", OLD_BENCH_JOB)

STATUS_MD = """## 3. Tiến độ (chạy bất cứ lúc nào)"""

STATUS = '''jobs()
for f in sorted(REPO.glob("runs/logs/*.log"), key=lambda p: p.stat().st_mtime)[-2:]:
    print(f"\\n===== {f.relative_to(REPO)} (last lines) =====")
    print("\\n".join(f.read_text(errors="replace").splitlines()[-15:]))
done = len(glob.glob(str(REPO / "runs/exp/*/seed*/outcome.json")))
if (REPO / "runs/exp").exists():
    print(f"\\ncampaign: {done} of 40 runs finished")
bench = len(glob.glob(str(REPO / "runs/bench2/*/*/seed*/outcome.json")))
if (REPO / "runs/bench2").exists():
    print(f"benchmark v2: {bench} of 115 runs finished")
b3 = REPO / "runs/bench3"
if b3.exists():
    # finished runs per wave; folders moved aside as *.incomplete-* are not counted
    done3 = [p.parent for p in b3.glob("*/*/seed*/outcome.json") if ".incomplete-" not in p.parent.name]
    abl_arms = ("no_screen", "no_diag", "sync_sizing")
    def _seed(p):
        return int(p.name[4:]) if p.name[4:].isdigit() else 0
    main3 = sum(1 for p in done3 if p.parent.name in ("full", "hinted", "oneshot", "template", "random")
                and _seed(p) <= 10)
    abl3 = sum(1 for p in done3 if p.parent.name in abl_arms or (p.parent.name == "full" and _seed(p) > 10))
    uvlo3 = sum(1 for p in done3 if p.parent.name == "full_uvlo")
    classic3 = sum(1 for p in done3 if p.parent.name in ("sa", "ga", "uct"))
    print(f"benchmark v3: main {main3} of 300, ablation {abl3} of 240, uvlo {uvlo3} of 20, classic {classic3} of 180")
    print(f"  post-hoc: runs/audit3 {'done' if (REPO / 'runs/audit3/audit.md').exists() else '-'}; "
          f"longH4 {len(list(b3.glob('*/*/seed*/longH4/reproduce.json')))}; "
          f"mc200 {len(list(b3.glob('*/*/seed*/mc200/robust.json')))}")
for d in ("cal2", "smoke", "yue2024-s1"):            # beat-the-human search
    ev = REPO / "runs/evo" / d
    if ev.exists():
        pj = ev / "progress.json"
        pr = json.loads(pj.read_text()) if pj.exists() else {}
        oc = ev / "outcome.json"
        print(f"evo {d}: generation {pr.get('generation')}, best G {pr.get('best_g')}, bar {pr.get('bar')}, "
              f"wins {pr.get('wins')}, stop {json.loads(oc.read_text()).get('stop_reason') if oc.exists() else '-'}")
for md in sorted(REPO.glob("runs/speccheck*/speccheck.md")):
    print(f"\\n===== {md.relative_to(REPO)} =====")
    print(md.read_text())
# runs still in progress (single runs, tests and benchmark seeds): phase, round, best so far
recent = sorted([p for pat in ("runs/*/progress.json", "runs/*/*/*/seed*/progress.json")
                 for p in REPO.glob(pat)], key=lambda p: p.stat().st_mtime)[-5:]   # no walk through sims/
for pj in recent:
    try:
        pr = json.loads(pj.read_text())
    except (OSError, ValueError):
        continue
    if pr.get("phase") != "done":
        print(f"running: {pj.parent.relative_to(REPO)}: phase {pr.get('phase')}, round {pr.get('round')}, "
              f"best {pr.get('best_cond_pass')}/6 {pr.get('best_name', '')}")'''

PUBLISH_MD = """## 4. Đẩy kết quả lên GitHub

Chạy khi một việc đã xong (hoặc giữa chừng: kết quả dở dang cũng đẩy được). Nếu đã có campaign, ô này
tổng hợp các bảng cho paper trước. Viết vài chữ vào `MESSAGE` để Claude biết đây là kết quả gì."""

PUBLISH = '''MESSAGE = "smoke test"
if (REPO / "runs/exp").exists():
    sh(sys.executable, "-m", "piezo_synth.experiments", "runs/exp", "--paper", "runs/paper_generated",
       "--smoke", "runs/smoke", check=False)
    sh(sys.executable, "tools/paper_figures.py", "runs/exp", "runs/paper_generated", check=False)
if (REPO / "runs/bench2").exists():
    sh(sys.executable, "-m", "piezo_synth.experiments", "runs/bench2", "--bench", "--paper",
       "runs/paper_generated", check=False)
if (REPO / "runs/bench3").exists():
    # after bench2, so the benchmark tables in runs/paper_generated are bench3's (with the classic comparison)
    sh(sys.executable, "-m", "piezo_synth.experiments", "runs/bench3", "--bench", "--paper", "runs/paper_generated",
       "--stats", "full:hinted,full:oneshot,full:uct,full:sa,full:ga,full:random", "--stats-seeds", "1-10",
       check=False)
if TOKEN_FILE.exists():
    sh(sys.executable, "tools/publish_results.py", "--message", MESSAGE, check=False, timeout=1800)
else:
    print(f"Chưa có token ({TOKEN_FILE}), nên không đẩy lên GitHub được.")
    print("Cách khác: chạy ô 3 rồi dán output cho Claude. Hoặc tạo token theo docs/panda-sync.md (bước 1-2).")'''


def _lines(text: str):
    parts = text.split("\n")
    return [p + "\n" for p in parts[:-1]] + ([parts[-1]] if parts[-1] else [])


def _md(t):
    return {"cell_type": "markdown", "metadata": {}, "source": _lines(t)}


def _code(t):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": _lines(t)}


def build(out: Path = ROOT / "panda_sync.ipynb") -> None:
    cells = [_md(INTRO), _md("## 1. Lấy code mới nhất"), _code(SETUP), _md(TASK_MD), _code(TASK),
             _md(STATUS_MD), _code(STATUS), _md(PUBLISH_MD), _code(PUBLISH)]
    nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python",
                                                      "name": "python3"}, "language_info": {"name": "python"}},
          "nbformat": 4, "nbformat_minor": 5}
    Path(out).write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    build()
    print("wrote", ROOT / "panda_sync.ipynb")
