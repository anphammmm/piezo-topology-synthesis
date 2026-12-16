# Handoff prompt: piezo-topology-synthesis (review, audit and take over)

Paste everything below the line into a new AI agent session that has file access to the folder
`D:\Research_Quantum-AI for AICD\MUN-Lihong\claude` (Windows laptop) and, if available, a browser that can
reach the user's Panda JupyterLab. Written 2026-12-16 by the previous agent (Claude Opus 5.5).

---

## 0. Your role and how to work

You are taking over a research-software project mid-flight from another AI agent. You have two jobs, in
this order:

1. **Independent audit.** Check, with your own reading of code, data, papers and run outputs, whether the
   current work is correct, honest and aligned with the paper it is supposed to feed. Assume the previous
   agent made mistakes; your value is in finding them. Do not trust any number in this prompt until you
   have found it in a file or log yourself (paths are given for each).
2. **Take over.** After the audit, continue the work: fix what is wrong, then carry on with the pending
   tasks in section 8, under the rules in section 2.

Working style the user expects:
- **Answer the user in Vietnamese.** Code, commit messages, docs and the paper stay in English.
- Be direct and concrete; give numbers with their source; say plainly what you did not verify.
- Read `piezo-topology-synthesis/README.md` and `piezo-topology-synthesis/CLAUDE.md` before your first change.
- Find root causes before fixing (no symptom patches). Every bug fix gets a test that fails first.

## 1. The project in one paragraph

Repository `piezo-topology-synthesis` (GitHub: `https://github.com/anphammmm/piezo-topology-synthesis`,
branch `feat/v2-screen-size-paper`, local clone at
`D:\Research_Quantum-AI for AICD\MUN-Lihong\claude\piezo-topology-synthesis`) synthesises
**piezoelectric energy-harvesting interface circuits** (rectifiers such as FBR, SSHI/bias-flip, SECE,
SSHC/flipping-capacitor). Circuits are simulated in **LTspice** (batch, under Wine) on the university
cluster **Panda** (CAIR, Memorial University of Newfoundland). There are three lines of work, and part of
your audit is whether they still fit together:

| Line | What | Status |
|---|---|---|
| **A. The paper (v2 pipeline)** | Gemma 4 31B proposes structures; a power screen; an evolution-strategy (CMA-ES) sizer; plain-language diagnoses; campaign on one spec (P1) + benchmark of five specs (P1-P5) with a neutral vs "hinted" prompt | `paper/main.tex` (IEEE style), tables generated into `paper/generated/` by `python -m piezo_synth.experiments`; 5 `\pending{}` left |
| **B. "Beat the human" evolution (`evo_*`)** | Island-model evolution where Gemma proposes topology + switching program (genome language) in a calibrated arena; goal: net gain G at least 1.10x the best human circuit **under the same hardware class** | Running on Panda; this is where most recent work went |
| **C. Trained core model** | Small GPT trained on circuits as pin-level Eulerian token sequences (AnalogGenie-style, ICLR 2025), data from human library + evo runs + labelled mutants | Phase 1 (data) and first trainings done; proposal `docs/proposals/2026-12-14-trained-core-model.md` |

**Key question for you:** the paper's abstract and results are about line A only. Lines B and C are new
directions that are not yet in the paper. Decide (and tell the user) whether B/C belong in this paper, a
second paper, or should be dropped, and what claims each can honestly support today.

## 2. Hard rules (from the user, the repo's CLAUDE.md and the cluster admins)

- **No simulations on the laptop.** LTspice, Gemma calls, searches and test benches run only as Panda jobs:
  `python3 tools/panda_submit.py --name <name> -- "<command>"` from the Panda checkout. The laptop is for
  editing, git, and the fake-backed unit tests.
- Unit tests: `python -m unittest discover -s tests -t .` (about 611 tests, ~100 s, must stay green;
  9 skipped need LTspice). After any change in `piezo_synth/`, run `python tools/build_notebook.py`
  (the notebook embeds the package; `tests/test_notebook.py` fails if stale).
- Commit with clear messages ending `Co-Authored-By: <your model> <noreply@anthropic.com>` if you are a
  Claude model.
- Panda: watch job logs for Wine errors (`wineserver`, `prefix`); all LTspice jobs share one Wine prefix.
- **Never install a coding agent (Claude Code etc.) on Panda** (CAIR admin policy, 2026-12-10). Driving the
  JupyterLab through the user's browser is allowed. Calling LLM APIs from the project's code is allowed.
- **Secrets:** never print, copy or log tokens or passwords. The LiteLLM key is at
  `/work/hpham/.litellm-key` on Panda: pass the path, never read it out. Never type the user's SSH or
  OAuth passwords; the user does that.
- Never put a number into the paper that is not in `paper/generated/` or a run folder. Claim differences
  between variants only where the seeds support them.
- Stay inside the user's own folders on Panda's shared `/work`.

## 3. Where everything is

Laptop (`D:\Research_Quantum-AI for AICD\MUN-Lihong\claude`):

| Path | What |
|---|---|
| `piezo-topology-synthesis/` | The git repo (the only source of truth for code). Its parent folder also has older copies of `piezo_synth/`, `paper/`, `tests/`; ignore them unless you check they are stale |
| `piezo-topology-synthesis/README.md` | Method, spec, every output file, the evo arenas, the core model |
| `piezo-topology-synthesis/CLAUDE.md` | Panda workflow rules (note: its "Panda blocks claude.ai" line is outdated, see section 2) |
| `piezo_synth/` | Package. v2 pipeline: `run.py`, `screen*.py`, `sizing*.py`, `experiments.py`, `llm.py`. Evo: `evo_arena.py` (arenas, class limits), `evo_genome.py` (genome language, validation, hardware counts), `evo_netlist.py` (LTspice netlist, energy ledger, rating check), `evo_eval.py` (G, audit), `evo_sizing.py` (CMA-ES), `evo_humans.py` (human circuits, `human_bar`), `evo_engine.py`/`evo_run.py` (islands, Gemma), `evo_report.py`, `evo_lcheck.py`, `evo_rebar.py`. Core model: `core_tokens.py`, `core_grammar.py`, `core_canon.py`, `core_data.py`, `core_library.py` (hand-encoded published circuits), `core_synth.py`, training code under `runs/core_model/src` on Panda |
| `paper/` | `main.tex`, `refs.bib`, `generated/` (tables, macros, figures) |
| `docs/arenas/yue2024_sshi.md` | Every arena constant and its source (Yue et al., JSSC 2024, DOI 10.1109/JSSC.2023.3313733) |
| `docs/superpowers/specs/`, `docs/superpowers/plans/` | Approved designs and implementation plans, incl. `2026-12-11-beat-human-evolution.md` (win rule, audit rules, stop rules) |
| `docs/proposals/2026-12-14-trained-core-model.md` | Core-model proposal |
| `docs/reviews/2026-11-29-tcad-review.md`, `docs/review-prompt.md` | An earlier mock TCAD review of the paper and the prompt that produced it |
| `docs/progress-report.md` | Older progress report |
| `../probe_runs/papers/ieee/` | 167 IEEE papers (PDF) on piezo interface circuits, index `ieee_piezo_index.json`; `../probe_runs/papers/` has Yue 2024 and related JSSC papers |

Also: a detailed Vietnamese project report in Claude Docs, "Báo cáo dự án piezo-topology-synthesis"
(https://claude.ai/artifact/6gbdUX3rtoTeAWjPkGRuUx), written 2026-12-15, so it predates the hardware tiers.

Panda (CAIR cluster):
- JupyterLab: `https://notebook-hpham.apps.panda.cair.cluster.local/lab`, reachable only through an SSH
  tunnel that the user opens on the laptop (`ssh -N -L 127.0.0.1:443:172.16.103.201:443 -L
  127.0.0.2:443:172.20.12.11:443 hpham@narrows.cair.mun.ca`, with keepalives; the user types the password).
  The tunnel drops often on the campus Wi-Fi; the notebook sometimes redirects to an OpenShift OAuth page
  that only the user may sign in to.
- Job checkout: `/work/ltspice/claude/piezo-topology-synthesis-shallow` (Jupyter contents API path
  `/api/contents/ltspice/claude/piezo-topology-synthesis-shallow/...`). **It lags the branch (at 0610fb8).**
  New code is uploaded as a snapshot into `runs/core_model/src/piezo_synth/` and run with
  `PYTHONSAFEPATH=1 PYTHONPATH=runs/core_model/src python3 -u -m piezo_synth.<module> ...`.
  Check that the snapshot matches local HEAD before trusting a job (the previous agent uploaded files one
  by one).
- How the previous agent drove it: the Jupyter contents API (GET/PUT with the `X-XSRFToken` header from
  the `_xsrf` cookie, used inside the page only), a terminal WebSocket (`/terminals/websocket/<name>`,
  send `["stdin", cmd + "\r"]`, write output to a file under `runs/logs/`, read it back). The notebook
  `hpham/panda_sync.ipynb` has cells that pull the branch and submit named tasks. Torch jobs use
  `--image datascience-gpu --scratch 0` (CPU only).
- Logs: `runs/logs/<job>.log`. Job list: `python3 -c "from gpu import jobs; jobs()"`. Your jobs are in
  `runs/jobs.jsonl`.
- LLM: LiteLLM gateway `http://litellm.litellm-relay.svc.cluster.local:4000/v1`, model `gemma-4-31b-think`.

### 3b. Getting into Panda, step by step

1. **Tunnel.** Panda is not on the public internet. Ask the user to open a terminal on the laptop (a
   terminal tab of the desktop app is fine) and run:
   ```
   ssh -N -o ServerAliveInterval=15 -o ServerAliveCountMax=4 -o TCPKeepAlive=yes -L 127.0.0.1:443:172.16.103.201:443 -L 127.0.0.2:443:172.20.12.11:443 hpham@narrows.cair.mun.ca
   ```
   The user types the password (you never do). The command prints nothing and keeps running while the
   tunnel is up. It drops often on the campus Wi-Fi ("client_loop: send disconnect: Connection reset");
   then the user runs it again.
2. **Hostnames.** The laptop's `C:\Windows\System32\drivers\etc\hosts` already maps
   `notebook-hpham.apps.panda.cair.cluster.local` and `oauth-openshift.apps.panda.cair.cluster.local` to
   `127.0.0.2` (the second forward). Do not change it.
3. **Browser.** Use **Claude in Chrome** (the user's own Chrome), as the previous agent did. The desktop app's
   built-in browser pane does not work here (tested 2026-12-16 with the tunnel up): it stops with
   `ERR_CERT_AUTHORITY_INVALID`, because AVG Antivirus on the laptop intercepts HTTPS and re-signs the
   cluster's certificate (not trusted by Windows) with its "AVG Web/Mail Shield Untrusted Root". Do not try to
   bypass certificate checks; the only real fix is the user installing the cluster's CA certificate from
   CAIR IT. Open `https://notebook-hpham.apps.panda.cair.cluster.local/lab`. If it
   redirects to `oauth-openshift...`, the user signs in there (you never do). Pages fail to load = the
   tunnel is down: ask the user to restart step 1.
4. **Work through JupyterLab, from the page's JavaScript** (same origin, so the session cookie applies):
   - read a file: `fetch('/api/contents/<path under /work>?content=1&type=file&format=text')`;
   - write a file: `PUT /api/contents/<path>` with JSON `{type:'file', format:'text', content}` and header
     `X-XSRFToken` = the `_xsrf` cookie value (read it inside the page; never print it);
   - upload a laptop file: create a temporary `<input type=file>` in the page, attach the file with the
     browser tool's file-upload action, read it with `file.text()`, then PUT it;
   - run a shell command: `GET /api/terminals` (or `POST` to create one), open
     `wss://<host>/terminals/websocket/<name>`, send `JSON.stringify(['stdin', cmd + '\r'])`, redirect the
     command's output to a file under `runs/logs/`, then read that file;
   - keep each JavaScript call under about 45 s (poll in separate calls); the browser tool may block
     results that look like cookies or query strings, so replace `=` and `&` in returned text.
5. **Submit jobs** from that terminal, in `/work/ltspice/claude/piezo-topology-synthesis-shallow`:
   `python3 tools/panda_submit.py --name <name> [--timeout s] [--image datascience-gpu --scratch 0] --
   "<command without single quotes>"`; output goes to `runs/logs/<name>.log`.
6. **No browser available?** Fallback (slower): the user runs the cells of `/work/hpham/panda_sync.ipynb`,
   which pulls the branch from GitHub, submits named tasks and pushes light results to the `results`
   branch; read them with `git fetch origin results` and `git show origin/results:<path>`
   (`docs/panda-sync.md`). This only sees code that has been pushed to GitHub.

## 4. History (condensed)

- **Nov 2026, line A.** v2 pipeline, smoke test, campaign (8 variants x 5 seeds) and benchmark (P1-P5,
  115 runs, neutral vs hinted prompt), a random baseline, a mock TCAD review, paper tables generated.
  Finding written into the abstract: on P1 every model-based variant succeeded (35/35); ablations do not
  separate the method's parts; the hinted prompt leaked the textbook answer (SSHI + bridge + zener).
- **Dec 10-11.** Admins allowed API calls from Panda but no coding agents. The user asked for an aggressive
  "beat the best human circuit" search with Gemma (line B). Design and plan approved 2026-12-11. Arena
  `yue2024_sshi` built from Yue JSSC 2024 (Cp 40 nF, 230 Hz, Voc 2 V, 5 V device rating checked on 1 us
  averages); device models fitted to the paper's measured targets (`runs/evo/yue2024-s1/calibration.json`);
  human bar = SSHI 120 uH, **G 7.192**; win line 1.10x = 7.911.
- **Dec 14-15, line C.** Tokenizer, grammar, augmentation, dataset builder, literature circuits encoded
  from papers, labelled mutants (core_synth), models core-b0 and core-b1 trained.
- **Dec 15.** Narrow evo (`yue2024-s1`): best **8.359**, but **out of class** (inductor about 1 mH, class
  allows 120 uH); best in class 6.928, i.e. **no AI circuit beat the human SSHI in its class**.
  SSHI inductor sweep (`evo_lcheck`, jobs sshi-lcheck/sshi-lcheck2): SSHI G = 7.48 (250 uH), 7.55
  (500 uH), 7.55 (1 mH), 7.53 (1.6 mH): capped by the 5 V rating.
- **Dec 16, hardware tiers.** The user asked how the field compares circuits with different hardware.
  The previous agent read the 167 papers (comparison tables are mostly images; numbers came from body
  text) and concluded papers report FOM next to inductor size and external-component count, never one
  weighted score; it proposed per-tier comparison (Pareto). Implemented:
  - `yue2024_wide` ("medium", tier M): 4 switches, 1 capacitor <= 200 nF, 1 inductor <= 2 mH, 6 phases,
    4 active diodes. Bar rebuilt by `evo_rebar` from 12 human circuits: **7.551 (SSHI 1 mH)**.
  - `yue2024_caps` (tier C, inductorless): 0 inductors, <= 8 capacitors (16 Cp total), 66 switches,
    34 phases. Humans: FBR, doubler, SSHC with 1, 2, 4, 8 capacitors (`core_library.sshc_multi`, after
    Du and Seshia, JSSC 2017). Genome caps raised to 80 components / 34 phases for evo; the core model
    keeps its vocabulary (417 tokens, 8 phases) and refuses larger genomes.
  - Debugging on Panda (`runs/diag/`, jobs diag-sshc..diag-sshc5): the 8-capacitor SSHC overflowed
    LTspice's parser (129-deep `max()` chain, now a balanced tree); every SSHC run hit a singular matrix
    at pzn (floating capacitor islands), fixed with `cshunt = 1 fF` for the caps arena only.
  - Hybrid SSHI (CICC 2023 / JSSC 2025) and series SSHI give G about 0.18 within 5 V (they need the piezo
    at 15-21 V; the paper used 0.18 um BCD at Voc = 1 V). Treated as a real consequence of the rating.
- Unpushed local commits (ahead of origin by 4): `63b9f0c` (lcheck), `f8d5389` (wide arena + rebar),
  `d7932c7` (caps arena, multi-cap SSHC), `bc3ab85` (SSHC netlist fixes).

## 5. Current state (2026-12-16, verify each)

| Item | Where to check | Last known |
|---|---|---|
| Narrow evo `evo-yue` | `runs/logs/evo-yue.log`, `runs/evo/yue2024-s1/` | generation 37, best 8.359 (out of class), bar 7.192; near the end of its budget |
| Tier M bar | `runs/evo/wide-bar/calibration.json`, `runs/logs/wide-bar.log` | 7.551 (SSHI 1 mH) |
| Tier C bar, first try | `runs/evo/caps-bar/` | 4.902 (SSHC 2 caps); 4- and 8-cap runs failed (bugs since fixed); superseded |
| Tier C bar, rerun | job `caps-bar2`, `runs/evo/caps-bar2/`, `runs/logs/caps-bar2.log` | submitted 2026-12-16, result pending |
| Core model b1 | `runs/logs/core-b1.log`, `runs/core_model/b1-d256-v6` | 12 epochs, val loss 0.523 (dataset v6, not comparable to b0); generation quality not yet evaluated |
| Evo best circuit `lowL-sym-single` | `runs/evo/yue2024-s1/report.md` and archive | G 8.359: bridge of 4 active diodes, two blocking diodes, L 1.01 mH, 2 switches, 2 phases; audit passed with a warning (raw peak 8.34 V vs 5 V rating on 1 us averages). **It does NOT fit tier M** (checked 2026-12-16 in the Panda archive: all six diodes, including the two blocking diodes, are DACT, so `n_act = 6` against the limit of 4; `in_class: false`). The 8.359 / 7.551 = 1.107 ratio is therefore not a win. Its in-class variants with passive blocking diodes reach only G 7.12-7.51, below the 7.551 bar. Note also that `hardware()` counts only DACT diodes; passive diodes are free (`evo_genome.py:281`). |

## 6. Known open concerns (the previous agent's own list; add yours)

1. **Is there any in-class win?** `lowL-sym-single` (1.107x) is out of tier M (6 active diodes > 4), so no AI circuit beats the bar in any class yet. For any future candidate, check: the audit (energy
   balance, 10x time step, window position), the raw 8.34 V peak against the 5 V rating (is "rating on
   1 us averages" defensible to a circuits reviewer?), Monte Carlo robustness, and whether the human bar
   was sized with the same budget and the same class. Check novelty: a diode-blocked SSHI may already be
   published (search the 167 papers).
2. **Hardware tiers were chosen after seeing results.** The tier-M ceiling (2 mH) came after the narrow
   class produced out-of-class winners near 1 mH. A reviewer may call this moving the goalposts. The
   literature-based justification is in section 4; judge whether it holds and how to present it
   (Pareto front over hardware is the honest framing).
3. **Fairness of human bars.** Humans that cannot be expressed in the genome language (multi-step
   bias-flip, N-step SSHI, 7-phase FCR, sense-and-set; see `core_library.NOT_WRITTEN`) are missing from
   the bars, and some of them are the strongest published circuits. The SSHC 8-capacitor human is sized
   by CMA-ES over 43 parameters with a 200-evaluation budget (bar takes the better of hand-set and sized).
4. **Calibration.** Device models were fitted to one paper's measured targets; check the 15 % rule from the
   plan and whether the fit is reused correctly in the new arenas (`with_tech(arena, **fitted)`).
5. **The 5 V rating** removes all series-type circuits. Decide whether that is the right arena or an
   artefact; it changes which humans count.
6. **Paper alignment.** The abstract is about line A; lines B/C are absent. An outside email draft in the
   linked session "ai-assisted-piezoelec-2" claimed "about 1.04x SSHI within the hardware limit", which is
   wrong (no in-class win existed then). Make sure nothing like that goes out.
7. **Panda snapshot drift.** Jobs run code uploaded file by file into `runs/core_model/src`; confirm it
   equals local HEAD (hash the files) before trusting any new result.
8. Paper hygiene: `\pending{}` items, author list, figure scripts in the notebook's Aggregate cell.

## 7. What to audit, concretely

Produce a written audit (Markdown, in Vietnamese for the user, with file:line references) covering:

1. **Goals vs paper.** Read `paper/main.tex` fully, `docs/reviews/2026-11-29-tcad-review.md`, and the
   evo spec and plan. Does the code do what the paper says? Are the paper's claims supported by
   `paper/generated/`? What is the cleanest publishable story given lines A, B and C?
2. **Correctness of the evo arena.** Netlist and energy ledger (`evo_netlist.py`), G and control power
   (`evo_eval.py`: G = (P_out - P_ctrl) / P_FBR*), rating check, audit, CMA-ES sizing, class limits and
   `hardware()` counting, human circuit encodings (`evo_humans.py`, `core_library.py`) against the papers
   they cite (PDFs are in `probe_runs/papers`). Spot-check a few published circuits' structure and phase
   timing by reading the PDFs.
3. **The win claim** (concern 1) end to end, from raw `sim_cache.jsonl` measurements to the reported G.
4. **Hardware tiers** (concerns 2-5): are the class limits defensible from the literature, are the
   human bars complete and fairly sized, what is missing?
5. **Core model**: data leakage between train/val/heldout, whether validity/novelty metrics are measured
   correctly, whether it can help the evo search at all.
6. **Engineering risks**: Panda snapshot drift, cache keys, concurrency on the shared Wine prefix,
   unpushed commits.

For each finding: severity (blocks the paper / weakens it / minor), evidence, and the fix you propose.

## 8. Pending work to take over (after the audit, and after the user agrees)

1. Read the `caps-bar2` result; if SSHC 4/8 capacitors now run, record the tier-C bar.
2. Re-verify the tier-M candidate (concern 1) before anyone calls it a win.
3. Start evo runs in tier M (`--arena yue2024_wide --calibration runs/evo/wide-bar/calibration.json`)
   and tier C (`--arena yue2024_caps --calibration runs/evo/caps-bar2/calibration.json`), e.g.
   `PYTHONSAFEPATH=1 PYTHONPATH=runs/core_model/src python3 -u -m piezo_synth.evo_run --arena <arena>
   --out runs/evo/<name> --hours 48 --session-hours 23 --llm-key /work/hpham/.litellm-key --calibration
   <file>` (check the exact flags in `evo_run.py`; jobs need `--timeout 86400`). The user asked to pause
   before this step: confirm first.
4. Evaluate core-b1 samples (validity, novelty, in-class rate, rediscovery of human circuits).
5. Bring the paper in line with whatever the audit concludes.

## 9. Your first steps

1. Read README.md, CLAUDE.md, `paper/main.tex`, the evo spec/plan, `docs/arenas/yue2024_sshi.md`.
2. `git log --oneline -40`, `git status`, run the unit tests.
3. If the user has the tunnel open, read the Panda logs listed in section 5 (read only).
4. Write the audit, send it to the user in Vietnamese with a short summary on top, and ask which fixes
   and next steps to do. Do not start long jobs before that answer.
