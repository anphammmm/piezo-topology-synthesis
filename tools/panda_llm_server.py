"""Serve an open-weight model from Hugging Face with vLLM in a Panda GPU job, for the search to use as its
proposer instead of the cluster's Gemma. Run from the repository folder in the notebook's terminal.

    python3 tools/panda_llm_server.py --probe         # once: can a job reach another job? (no GPU, 2 min)
    python3 tools/panda_llm_server.py --build-venv    # once: vLLM in the venv "vllm" (no GPU, 10-30 min)
    python3 tools/panda_llm_server.py                 # the server: takes the H100 until --timeout

The server job downloads the model to its /scratch (deleted when the job ends, so nothing large stays on
/work), starts vLLM and, once the model answers, writes runs/llm/endpoint.json with its address. Runs use it
with `python3 -m piezo_synth.run ... --llm-endpoint runs/llm/endpoint.json`. The file is removed when the
server stops, so a run started without a server stops at once instead of failing every model call.
Stop the server with cancel("piezo-llm-...") when the runs are done: it holds the team's only GPU.

The default model is Qwen/Qwen3.8-27B-FP8 (Apache 2.0, about 28 GB of FP8 weights; GPQA Diamond 89.2 and
LiveCodeBench v6 90.3 on its model card): it fits one 80 GB H100 with room for the KV cache, and its 40Gi of
scratch leaves 60Gi of the team's 100Gi for simulation jobs. --model openai/gpt-oss-120b (MXFP4, about
65 GB) takes 72Gi of scratch.
"""
from __future__ import annotations

import argparse
import json
import os
import time
from pathlib import Path

ENDPOINT = "runs/llm/endpoint.json"
PROBE_FILE = "runs/llm/probe.json"

SERVE = r"""#!/bin/bash
# Written by tools/panda_llm_server.py: download @MODEL@ to /scratch and serve it with vLLM.
set -uo pipefail
END=@ENDPOINT@
VLLM=
rm -f "$END"
trap 'rm -f "$END"; [ -n "$VLLM" ] && kill "$VLLM" 2>/dev/null' EXIT
export HF_HOME=/scratch/hf
echo "[llm] $(date) downloading @MODEL@ to /scratch/model"
python3 - <<'PY' || { echo "[llm] download failed"; exit 1; }
from huggingface_hub import snapshot_download
snapshot_download(repo_id="@MODEL@", local_dir="/scratch/model",
                  ignore_patterns=["original/*", "metal/*"])
PY
df -h /scratch
echo "[llm] $(date) starting vLLM"
python3 -m vllm.entrypoints.openai.api_server --model /scratch/model --served-model-name @NAME@ \
    --host 0.0.0.0 --port @PORT@ --max-model-len @MAXLEN@ --gpu-memory-utilization 0.92 @PARSER@&
VLLM=$!
python3 - "$VLLM" <<'PY' || { echo "[llm] vLLM did not come up"; exit 1; }
import os, sys, time, urllib.request
pid = int(sys.argv[1])
for _ in range(360):                       # loading can take a while; give up after an hour
    try:
        os.kill(pid, 0)
    except OSError:
        sys.exit(1)                        # vLLM exited: its error is above in the log
    try:
        urllib.request.urlopen("http://127.0.0.1:@PORT@/health", timeout=5)
        sys.exit(0)
    except Exception:
        time.sleep(10)
sys.exit(1)
PY
IP=$(hostname -i | awk '{print $1}')
python3 - "$IP" <<'PY'
import json, os, sys, time
d = {"url": f"http://{sys.argv[1]}:@PORT@/v1/chat/completions", "model": "@NAME@",
     "reasoning": "@REASONING@", "hf_model": "@MODEL@", "started": time.strftime("%Y-%m-%d %H:%M:%S")}
with open("@ENDPOINT@.part", "w") as f:
    json.dump(d, f)
os.replace("@ENDPOINT@.part", "@ENDPOINT@")
print("[llm] ready:", d["url"], flush=True)
PY
wait "$VLLM"
"""

PROBE = r"""#!/bin/bash
# Written by tools/panda_llm_server.py: can one Panda job reach a port opened by another?
set -uo pipefail
F=@PROBE@
if [ "$1" = server ]; then
  rm -f "$F"
  IP=$(hostname -i | awk '{print $1}')
  python3 -m http.server @PORT@ --bind 0.0.0.0 &
  P=$!
  sleep 3
  echo "{\"url\": \"http://$IP:@PORT@/\"}" > "$F"
  echo "[probe] serving at http://$IP:@PORT@/ for 15 minutes"
  sleep 900
  kill $P; rm -f "$F"
else
  python3 - <<'PY'
import json, os, sys, time, urllib.request
for _ in range(90):                        # wait up to 15 minutes for the server job to start
    if os.path.exists("@PROBE@"):
        break
    time.sleep(10)
else:
    print("PROBE FAILED: the server job never wrote @PROBE@"); sys.exit(1)
url = json.load(open("@PROBE@"))["url"]
try:
    urllib.request.urlopen(url, timeout=20)
    print("PROBE OK: this job reached", url)
except Exception as e:
    print("PROBE FAILED: could not reach", url, "-", type(e).__name__, e); sys.exit(1)
PY
fi
"""


def fill(template: str, **values) -> str:
    for k, v in values.items():
        template = template.replace(f"@{k}@", str(v))
    return template


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="Qwen/Qwen3.8-27B-FP8", help="Hugging Face repository of the model")
    ap.add_argument("--reasoning", choices=["effort", "template"], default=None,
                    help="how reasoning is switched (default: effort for gpt-oss, template otherwise)")
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--max-model-len", type=int, default=65536)
    ap.add_argument("--scratch", default=None,
                    help="local disk for the weights (the team shares 100Gi); default 72Gi for gpt-oss, else 40Gi")
    ap.add_argument("--reasoning-parser", default=None,
                    help="vLLM --reasoning-parser (default qwen3 for Qwen models, none otherwise; 'none' = off)")
    ap.add_argument("--memory", default="64Gi")
    ap.add_argument("--cpus", type=int, default=8)
    ap.add_argument("--timeout", type=int, default=3 * 24 * 3600, help="seconds; the GPU is held until then")
    ap.add_argument("--venv", default="vllm", help="venv with vLLM (made by --build-venv)")
    ap.add_argument("--image", default=None, help="an image that already has vLLM, instead of the venv")
    ap.add_argument("--name", default="piezo-llm")
    ap.add_argument("--build-venv", action="store_true", help="build the vLLM venv (no GPU) and stop")
    ap.add_argument("--probe", action="store_true", help="check that one job can reach another (no GPU)")
    ap.add_argument("--client-image", default=None, help="image of the probe's client job (default ltspice-cpu)")
    ap.add_argument("--work-root", default="/work", help=argparse.SUPPRESS)
    ap.add_argument("--cwd", default=None, help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    import gpu   # the platform's job API, available in the notebook and its terminal

    if a.build_venv:
        print("building the venv", a.venv, "with vllm (a GPU-free job; this takes a while)", flush=True)
        print(gpu.venv("vllm", name=a.venv), flush=True)
        return 0

    cwd = Path(a.cwd or os.getcwd()).resolve()
    try:
        subdir = cwd.relative_to(Path(a.work_root).resolve()).as_posix()
    except ValueError:
        ap.error(f"run this from the repository folder under {a.work_root}; now in {cwd}")
    (cwd / "runs" / "llm").mkdir(parents=True, exist_ok=True)
    (cwd / "runs" / "logs").mkdir(parents=True, exist_ok=True)

    def submit(cmd: str, name: str, **kw) -> str:
        job = gpu.run(f"bash -o pipefail -c '{cmd} 2>&1 | tee runs/logs/{name}.log'", name=name, subdir=subdir, **kw)
        with (cwd / "runs" / "jobs.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps({"time": time.strftime("%Y-%m-%d %H:%M:%S"), "job": job, "name": name,
                                "command": cmd, "log": f"runs/logs/{name}.log"}) + "\n")
        print(f"submitted {job}: output in runs/logs/{name}.log", flush=True)
        return job

    if a.probe:
        (cwd / "runs" / "llm" / "probe.sh").write_text(fill(PROBE, PROBE=PROBE_FILE, PORT=a.port),
                                                       encoding="utf-8", newline="\n")
        if a.client_image:
            client_image = a.client_image
        else:
            from tools.panda_submit import ltspice_image
            client_image = ltspice_image()
        submit("bash runs/llm/probe.sh server", "piezo-probe-server", gpus=0, cpus=1, memory="2Gi", timeout=1200)
        submit("bash runs/llm/probe.sh client", "piezo-probe-client", gpus=0, cpus=1, memory="2Gi", timeout=1200,
               image=client_image)
        print("then: cat runs/logs/piezo-probe-client.log  (PROBE OK or PROBE FAILED)", flush=True)
        return 0

    if (cwd / ENDPOINT).exists():
        raise SystemExit(f"{ENDPOINT} exists: a server is already running (see jobs()). Cancel it first, or "
                         f"delete the file if that job is gone.")
    name = a.model.rstrip("/").split("/")[-1]
    gpt_oss = "gpt-oss" in a.model
    reasoning = a.reasoning or ("effort" if gpt_oss else "template")
    parser = a.reasoning_parser or ("qwen3" if "qwen" in a.model.lower() else "none")
    scratch = a.scratch or ("72Gi" if gpt_oss else "40Gi")
    script = fill(SERVE, MODEL=a.model, NAME=name, PORT=a.port, MAXLEN=a.max_model_len, ENDPOINT=ENDPOINT,
                  REASONING=reasoning, PARSER="" if parser == "none" else f"--reasoning-parser {parser} ")
    (cwd / "runs" / "llm" / "serve.sh").write_text(script, encoding="utf-8", newline="\n")
    env = {"image": a.image} if a.image else {"venv": a.venv}
    submit("bash runs/llm/serve.sh", a.name, gpus=1, scratch=scratch, memory=a.memory, cpus=a.cpus,
           timeout=a.timeout, **env)
    print(f"when the log says '[llm] ready', runs can use --llm-endpoint {ENDPOINT}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
