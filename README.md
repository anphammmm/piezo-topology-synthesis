# AI-assisted topology synthesis: piezoelectric energy-harvester interface

Gemma 4 31B proposes interface-circuit structures for a piezoelectric harvester, up to three per round.
Each new structure is **screened** cheaply (net power at a fixed 1.8 V output), then **evaluated** in
full with LTspice on six operating conditions, then **sized** by an evolution strategy while the model
thinks about the next round. The measurements, screen powers and plain-language diagnoses drive the
next round. The program runs as CPU jobs on Panda, started from a notebook. The paper describing it is
in `paper/`.

**Deliverable:** `piezo_synth.ipynb`. It contains the whole package (written to `piezo_synth/` by
`%%writefile` cells), the job submission, progress checks and the analysis. Upload that one file.

## How to run

1. In JupyterLab on Panda, make a folder of your own under `/work` and upload `piezo_synth.ipynb` into it
   (jobs run in the notebook's folder and write their files there).
2. Run **1. Setup** and the collapsed **2. Package files** cells. They write `piezo_synth/`.
3. Adjust **3. Settings** if you want, and run it.
4. First time only: run **4. Smoke test** (about 2 minutes) and check it as described in "First run" below.
5. Run **5. Single run**. It submits the job (`image=ltspice-cpu`, `gpus=0`, `cpus=8`, `16Gi`, 4 h
   limit) and follows its log. You can close the laptop; reopen the notebook and run the **Progress** cell
   to see where it is. Stopping `log()` only stops watching; `cancel(job)` stops the job.
6. When it finishes, run **Results**, **Figures** and **Waveforms**.
7. For the paper: run **7. Experiment campaign** (8 variants x 5 seeds, one job per variant, all with the
   same simulation budget), check it with the status cell, then run **Aggregate**. Download
   `paper_generated.zip`, unpack it into `paper/generated/` and compile `paper/main.tex`.

Expected run time with the default settings: 30-60 minutes, dominated by the model's thinking time.
LTspice runs under Wine with a shared prefix in `/work/.wine-ltspice`. If parallel jobs interfere (Wine
errors in `sims/*/*.log`), submit the campaign's variants one after another instead of all at once.

To run the code from GitHub on Panda and publish the results back (a `results` branch), use
`panda_sync.ipynb` and `docs/panda-sync.md` (in Vietnamese). To let Claude Code run the experiments itself from the notebook's terminal on Panda, see
`docs/panda-claude-setup.md` (setup, in Vietnamese) and `CLAUDE.md` (its instructions);
`tools/panda_submit.py` and `tools/panda_campaign.py` submit jobs from that terminal.

Without the cluster, `python -m piezo_synth.run --fake --out runs/dry` runs the whole pipeline with a
scripted model and an analytic stand-in for LTspice (numbers are not circuit simulations), and
`python -m unittest discover -s tests -t .` runs the tests.

## The specification

A piezo transducer is modelled as a sinusoidal current source `Ip sin(2 pi f t)` in parallel with
`Cp` (25 nF nominal) and 20 MOhm. It must supply a sensor-node load `RL` from a storage capacitor at node
`out`. Under **every** condition, in a 0.8 s cold-start transient from 0 V:

| criterion | requirement | why |
|---|---|---|
| vout_min | mean V(out) over 0.7-0.8 s >= 1.8 V | minimum supply of the load |
| vout_max | V(out) never above 3.6 V | absolute maximum of the load |
| ripple | peak-to-peak over 0.7-0.8 s <= 50 mV | supply quality |
| startup | first reaches 1.8 V within 0.4 s | cold start |
| settled | mean changes <= 20 mV between 0.6-0.7 s and 0.7-0.8 s | the measurement is steady state |

Conditions used during the search (S) and held out (H):

| id | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|
| S1 | nominal | 50 | 100 | 25 | 330 | 27 |
| S2 | heavy load | 50 | 100 | 25 | 150 | 27 |
| S3 | strong excitation, light load | 100 | 100 | 25 | 2200 | 27 |
| S4 | weak excitation | 30 | 100 | 25 | 1000 | 27 |
| S5 | low frequency | 40 | 80 | 25 | 470 | 27 |
| S6 | Cp +20 %, hot | 50 | 100 | 30 | 330 | 60 |
| H1 | weak excitation, mid load | 35 | 100 | 25 | 470 | 27 |
| H2 | high frequency, Cp -15 % | 60 | 120 | 21.25 | 220 | 27 |
| H3 | very strong excitation, open load, cold | 120 | 100 | 25 | 10000 | -20 |
| H4 | hot, heavy load | 50 | 100 | 25 | 200 | 85 |

Why it is challenging: the open-circuit piezo voltage is only about 3.2 V at nominal excitation, so the
full-bridge rectifier (the **reference**) loses much of it to diode drops and to charging `Cp` every half
cycle. It cannot reach 1.8 V under weak excitation or heavy load, and with strong excitation and a light
load it overshoots 3.6 V. Passing everything needs a different structure, for example synchronous
switched-inductor inversion (SSHI-type), a voltage multiplier, an overvoltage clamp, or combinations,
plus a storage capacitor that balances ripple against start-up time. These estimates are checked by the
smoke test; edit the tables in `piezo_synth/spec.py` to change the spec.

## The benchmark of specifications (P1-P5)

`spec.SPECS` holds five specifications; `--spec P2` selects one for `piezo_synth.run`, `reproduce` picks
it up from the run's `spec.json`. P1 is the specification above. The others are built to defeat the
circuit every model proposed on P1 (parallel SSHI + full bridge + 3.3 V zener clamp):

| spec | requirement | why it is hard |
|---|---|---|
| P2 | 4.5-5.5 V rail | open-circuit voltage below the window plus two diode drops on most conditions; the only zener breaks at 3.3 V, so the clamp must be composed |
| P3 | 1.8-3.6 V from very weak excitation | open-circuit voltage below 0.9 V; one synchronous controller's supply current costs more than the load needs |
| P4 | 1.8-3.6 V over 50-200 Hz, Cp +/-30 % | timing and resonance over a 4x frequency range; the hot, heavy-load corner is a search condition |
| P5 | P1 with ripple <= 20 mV, start <= 0.15 s, settled <= 10 mV | storage capacitance for low ripple versus a fast start |

`python3 -u -m piezo_synth.speccheck --out runs/speccheck` (a cluster job, about an hour) simulates on each
spec the reference, the textbook circuit as given and after sizing with the search's evolution strategy,
and the spec's own hand-made witness (`netlist.spec_witness`), and writes `runs/speccheck/speccheck.md` with
a verdict per spec: `textbook_solves`, `witness_solves` or `unproven`. Run it before the benchmark: a spec
the textbook solves only repeats P1, and an unproven spec may be infeasible.

The benchmark v2 (`python3 tools/panda_campaign.py --bench`, notebook task `"bench2"`) runs every spec with
the variants full, no_screen, no_diag and hinted (five seeds each) and random (three seeds) into
`runs/bench2/<spec>/<variant>/seed<n>`, one job per spec (`piezo-bench2-p1` ...): 115 runs. coord is not in it
(the P1 campaign compares the sizers). `python3 -m piezo_synth.experiments runs/bench2 --bench --paper
paper/generated` writes `tab_bench.tex`.

**Neutral prompt (default) and the `hinted` variant.** The original system prompt contained fragments of the
textbook answer: its JSON example was the parallel-SSHI branch (L 4.7 mH from pzp, a switch to pzn, a SYNC
with ton = 34 us, the witness's own values), it gave the L-Cp inversion timing ton = pi*sqrt(L*Cp), and it
showed the full-bridge and zener-clamp wiring as diode-orientation examples. The default prompt now has
none of them (a meaningless R-C example, a generic orientation rule) and keeps the spec, the vocabulary and
the reference. `hinted_prompt: true` (the `hinted` variant) restores the original prompt; comparing it with
`full` on each spec measures how much the results depend on the hints. The P1 campaign (`runs/exp`) and the
first benchmark (`runs/bench`) used the original prompt. The finished `full` runs of the first benchmark are
moved into `runs/bench2/<spec>/hinted/` by `tools/migrate_hinted.py --apply` (the `"bench2"` task does it
after stopping the old `piezo-bench-p*` jobs), so they are not run again.

The first neutral prompt (neutral-1) showed only an R-C network as JSON example and listed no field names:
the model wrote diodes as `"value": "DSCH"` and 75 % of its proposals in bench2 were rejected before
simulation, so bench2's neutral variants measured syntax, not design. neutral-2 (`prompts.PROMPT_VERSION`,
recorded as `"prompt"` in `run_meta.json`) shows every field of every type in an arbitrary, non-working
example and states the fields per type. `experiments.py` prints a WARNING for any spec/variant with more
than 20 % invalid proposals. Notebook task `"bench2_full_rerun"` moves the neutral-1 `full` runs to
`runs/bench2_superseded/` (`tools/set_aside.py`) and re-runs `full` on the five specs (25 runs).

## Benchmark v3 (bench3)

`runs/bench3` holds 560 runs in 14 jobs (`piezo-bench3-*`), submitted by the notebook task `"bench3"` or
`python3 tools/panda_campaign.py --bench3 [--bench3-part main|ablation|uvlo|classic]`.

- **Specs:** P1-P6 (P6 is new). Run the `"speccheck"` task on P6 first and relax it if it is unproven.
- **Arms** (10 seeds each, seeds 1-10, in the 6 main jobs): `full`, `hinted`, `oneshot`, `template`, `random`.
  Inside a job the arms are interleaved by seed (seed 1 of every arm, then seed 2, ...), so they see the same
  Gemma load over time.
- **Ablation** on P2, P4, P5, seeds 11-30: `full`, `no_screen`, `no_diag`, `sync_sizing`; each spec is two jobs
  (`-a` seeds 11-20, `-b` seeds 21-30) so one job fits the 36 h timeout. Seeds 1-10 of `full` are the main arm's.
- **uvlo arm** `full_uvlo` on P1 and P4 (10 seeds): `--controller uvlo` models a synchronous controller that
  switches only above an under-voltage threshold; `run_meta.json` records `"controller"` and the prompt as
  `neutral-2+uvlo`. Baseline runs (template, random) record `"uses_model": false`.
- **Classical optimisers** (wave `classic`, not part of `all`): `sa`, `ga`, `uct` on P1-P6, seeds 1-10, one job
  per spec (`piezo-bench3-classic-p<N>`, 30 runs). They replace the model by a structure optimiser that reads the
  search's scores, never text: simulated annealing and a steady-state genetic algorithm over structure edits
  (`piezo_synth/topo_ops.py`: add, remove, rewire, retype, diode model or switch edges, series split, diode flip,
  crossover), and UCT Monte Carlo tree search (`piezo_synth/uct.py`, our re-implementation after Fan et al.,
  ICCAD 2021). Their designs go through the same screen, ES sizing, held-out check and Monte Carlo as the model's,
  with the same budget; they start from random structures and record `"uses_model": false`.
- **One sizing cap** per structure for every arm: `spec.SIZE_CAP` (48), recorded as `"size_cap"`.
- **Waves:** many parallel jobs slow Gemma, so submit `main` first, then `ablation`, then `uvlo`. Re-running a
  task resumes: finished runs are skipped and a seed folder without `outcome.json` is moved aside to
  `seedN.incomplete-<time>` (never deleted; aggregation ignores it).
- **Post-hoc notebook tasks:** `"audit3"` (`piezo_synth.screenaudit`, false rejections of the power screen,
  resumable through `runs/audit3/audit.json`), `"longH4"` (3 s simulation at H4 of every selected design,
  skipped where `longH4/reproduce.json` exists), `"mc200"` (200-sample Monte Carlo of one design per spec).
- **Statistics:** `python3 -m piezo_synth.experiments runs/bench3 --paper paper/generated --stats full:hinted,full:oneshot
  --stats-seeds 1-10` (counts and p-values pooled over specs, Holm-adjusted over the table's comparisons;
  `--stats-seeds` keeps arms with unequal seed counts comparable). `python3 tools/dump_repro.py` writes the
  supplement of every run's prompt and design.

Recommended order: (1) `"speccheck"` on P6; (2) one `single` run with `--controller uvlo` to check that the
sizing converges; (3) `bench3` in waves (main, ablation, uvlo); (4) `audit3`, `longH4`, `mc200`; (5) statistics.

## Design choices

- **Circuits as structured data.** The model returns `{"proposals": [...]}`, each design a JSON list of
  components over a fixed vocabulary: R, C, L, diodes (`DSCH` Schottky, `DSI` silicon, `DZ33` 3.3 V zener),
  switches and `SYNC` controllers, connected through named nodes, with reserved nodes `pzp`, `pzn`
  (piezo), `out` and `0`. The program adds the piezo model, the load, the measurements and the device
  models, so the model can change connectivity freely but cannot alter the test. Every design is
  validated before simulation (including diode orientation: a diode from `out` to ground is rejected).
- **Structures, not values, are the model's job.** Two designs with the same connectivity (canonical graph
  hash, node names and values ignored) are the same structure; a repeat is not simulated again.
- **Stage 1, power screen** (`screen.py`). The storage node is fixed at 1.8 V by a source behind a 100 Ohm
  sense resistor and the net power into it is averaged over 4 cycles of a 10-cycle run, on S2, S4 and S6.
  If the net power is below the load's need `1.8^2/RL` the output cannot hold 1.8 V there whatever the
  storage capacitor, so this is a necessary condition for `vout_min`. Values are untuned at this point,
  so the screen tries a few presets (proposed values, `ton = pi sqrt(L Cp)` and half of it, random
  spreads) and passes a structure if the best preset reaches `screen_alpha` (0.5) of the need. This is
  the same idea as a relaxed DC-gain filter for unsized amplifiers (Zhao and Zhang, TCAD 2022). A screen
  run costs about 1/8 of a full simulation. The `audit` variant measures how often it rejects a structure
  that sizing could have made to work.
- **Stage 2, full evaluation** with the best preset's values: 0.8 s cold start on the six search conditions.
- **Stage 3, sizing** (`sizer.py`): an elitist (1+8) evolution strategy in log-value space with a
  success-based step size. Each generation is 8 designs x 6 conditions simulated in parallel. Sizing
  runs while the model is thinking; it is resumable, always works on the most promising unfinished
  structure, stops a structure when it meets the spec, uses up `size_budget` evaluations or converges,
  and after the last round finishes the best `drain_top` structures. Structures whose output never
  reaches 0.9 V are not sized (a wiring error, not a value problem).
- **Diagnoses in the feedback** (`diagnostics.py`): besides the tables, each result is explained in plain
  terms (no output at all and what usually causes it, too little power on which conditions, overvoltage,
  slow start, drift, ripple, simulation failure). They name the symptom, not a fix, so they do not steer
  the model toward a known topology. If the last three designs share a major problem, the prompt says so.
- **Controller abstraction.** `SYNC` is an ideal pulse generator locked to the zero crossings of the piezo
  current, where the piezo voltage peaks, as in SSHI/SECE studies. It tracks frequency automatically.
  Its cost is modelled as a 0.5 uA supply current drawn from `out` per controller. Inductors carry a
  series resistance of 2 Ohm + 5 Ohm/mH. The Monte Carlo check perturbs the switch timing to show how
  much the result depends on the ideal controller.
- **Stateless prompts.** Each prompt is rebuilt from a compact summary (best four structures with tables,
  screen powers, sizing status and diagnoses, every result of the last round, all structures explored)
  instead of a growing chat, which keeps prompt size, and with it the model's time, bounded.
- **Avoiding repeated work.** Successful simulations are cached by the exact netlist text; repeated
  structures are not re-simulated; screen presets, conditions and sizing generations run in parallel.
- **Held-out hygiene.** Held-out conditions never appear in prompts and are not used for scoring,
  selection or stopping. They are simulated once, for the selected design and the reference, after the
  search has stopped. The selected design is the best one on the search conditions.
- **Robustness** (`robust.py`): the selected design is simulated on all 10 conditions for `mc_samples`
  samples with R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 % and switch timing +/-2 % of a period.
- **Scoring.** Per check, margin = (measured - limit)/scale (sign so that positive passes; a missing
  measurement counts as -1). Score = 10 x conditions fully passed + checks passed + the sum of negative
  margins (each clipped at -1) + 0.05 x the sum of positive margins (each clipped at 0.5). Ties go to the
  design with fewer components.
- **Stop rules** (first that applies): `search_spec_met`, `model_done` (after `min_rounds`),
  `model_unavailable` (three failed model calls in a row), `stagnation` (no gain of 0.01 in the best
  proposed design for `stagnation` rounds, after `min_rounds`), `time_budget`, `sim_budget`,
  `round_budget`. A model call that hangs is abandoned `model_grace_s` after the wall-clock budget.
- **Comparisons for the paper.** `--baseline random` replaces the model by random valid circuits through
  the same screen and sizing; `--baseline sa|ga|uct` by a classical structure optimiser (see bench3 above); config switches turn off the screen, the diagnoses, multiple designs per
  round, the evolution strategy (back to coordinate search) or the model's reasoning. All variants share
  a simulation budget (`max_sims`) so they are compared by simulations used, which does not depend on the
  load on the shared model server. `python -m piezo_synth.experiments runs/exp --paper paper/generated`
  aggregates them.

## Interpreting the results

Everything is in `runs/<RUN_ID>/`:

| file | contents |
|---|---|
| `report.md` | specification, conditions, reference results, every proposal, the selected design per condition, the held-out check, unmet requirements, stop reason, time and tokens |
| `summary.json` | stop reason, whether the spec was met (search / all), selected design, every failed check, timing |
| `selected/circuit.json`, `selected/<cond>.net` | the selected design and its exact LTspice netlist for each of the 10 conditions |
| `proposals.csv` | one row per design the model proposed: invalid, duplicate, screen_failed or evaluated, with screen power ratios and gains over the ideal bridge |
| `candidates.csv` | one row per design evaluated: origin (`reference`, `llm`, `size`, `audit`), move, topology hash, score, conditions passed |
| `robust.json`, `reference_screen.json` | Monte Carlo pass rates; the reference's screen powers |
| `measurements.csv` | every measurement per design and condition (`vavg`, `vmax`, `vpp`, `tup`, `pload`, `pext`, `dv`) |
| `checks.csv` | every pass/fail decision with measured value, limit and margin |
| `llm/iter-NN-a.json` | each prompt, the model's answer, its reasoning text and token counts (NN = round) |
| `events.jsonl` | timeline of the run |
| `timing.json` | wall time, time in model calls, tokens (prompt, completion, reasoning if reported), simulations, cache hits, simulator time |
| `sims/<hash>/` | LTspice netlist and log of every simulation (the `.raw` waveform is deleted once measured, to save disk; `reproduce --waveforms` keeps it) |
| `sims.tar.gz`, `sims_index.txt` | In Panda jobs the simulation folders live on the node's local disk (`/scratch`, requested by `tools/panda_submit.py --scratch`, default 10Gi: the team shares 100Gi, so at most 10 jobs at once; one run needs at most about 0.2 GB) and are packed into this one archive when the run ends, because millions of small files on `/work` stop jobs from starting. `sims_index.txt` lists the archive. A run killed before the end loses its folders but not its results (`sim_cache.jsonl` stays on `/work`, so a resumed run does not re-simulate) |
| `figures/` | PNG and PDF figures produced by the notebook |

- **Unmet requirements** in `report.md` (and `failed_checks` in `summary.json`) list every condition and
  criterion the selected design fails, with measured value, requirement and margin. This is how a run
  that did not meet the full spec reports its best candidate.
- **Held-out check**: compare the selected design and the reference on H1-H4. Failures there and not on
  the search set show over-fitting to the search conditions.
- **Time**: model and simulation times overlap (sizing runs while the model thinks) and simulations run
  in parallel, so the sums can exceed the wall time.
- `pext` is the average power delivered by the piezo source; `pload` the power in `RL`. Their ratio is
  a rough end-to-end efficiency, useful for comparing topologies.

## Reproducing and inspecting

- Disk: each run prints the free space at start and warns below 2 GiB. Runs made before this change left
  their `.raw` files behind: `python3 tools/clean_raw.py runs` reports how much they take, `--delete` removes them.

- Re-simulate any design: `python3 -m piezo_synth.reproduce runs/<RUN_ID>/selected/circuit.json --out
  <dir> --conditions all --waveforms` (as a job with `image=LTSPICE, gpus=0`; the Waveforms cell does this).
  `--waveforms` keeps full, uncompressed `.raw` files; `piezo_synth.rawread.read_raw` loads them.
- Rebuild the report of any run, including one that was killed: `python3 -m piezo_synth.report runs/<RUN_ID>`.
- Open `selected/<cond>.net` in LTspice on your computer to look at it interactively.
- Screen presets and sizing are seeded (`seed`); the model is not deterministic, so repeated runs differ.

## First run (smoke test checklist)

1. The smoke job finishes 26 simulations (20 full, 6 screen), each in under about 15 s, and writes
   `runs/smoke/report.md`.
2. The reference's `P_ext` on S1 is positive. If the job printed a WARNING that it is not, flip the sign of
   the `pext` `.meas` line in `piezo_synth/netlist.py` (only the `P_ext` column is affected).
3. The reference fails at least S2, S3 and S4. If it passes everything, the spec is too easy: lower `rl`
   for S2 or `ip` for S4 in `spec.py` and repeat.
4. The witness's `t_up` values are crossing times (not all exactly 1.8); the job prints a WARNING otherwise,
   meaning ltspice_run reads the wrong number from the `tup` line.
5. The witness (a hand-made SSHI + bridge + zener clamp, never shown to the model) passes more conditions
   than the reference. If it passes none, look at `runs/smoke/sims/*/*.log` for convergence errors
   before starting the full run. The witness does not have to pass everything: it only shows that the
   building blocks work.
6. The `[screen]` lines give the net power of the reference and the witness at 1.8 V. The reference's
   powers must be positive (the job warns otherwise: then the sense-resistor measurement has the wrong
   sign). The witness should pass the screen; if it does not, lower `screen_alpha` in the settings.
7. Then run a single run and check for `[model] waiting ...` heartbeats, `[screen]`, `[size]` and `[sim]`
   lines, a final `search stopped:` line, and `report.md`, `summary.json` and `figures/` in the run folder.

## Observed performance

(Fill in after the first runs: Wine start-up per simulation, seconds per simulation, seconds per model call.)

## Known limitations

- The controller is ideal (perfect synchronisation, fixed supply current); real peak detectors add delay
  and consume more power at start-up. The Monte Carlo check perturbs its timing but does not model a
  real detector.
- The screen fixes the output at 1.8 V; a structure that only works at a higher storage voltage could
  be rejected. The `audit` variant measures this.
- Device models are generic (Schottky, silicon, zener, switch); there is no layout, no parasitic
  capacitance beyond the models, and no mechanical coupling (the piezo current does not depend on the
  electrical load).
- The 0.8 s window measures cold start and early steady state; designs with much longer time constants
  are judged as not settled.

## A second model (self-hosted on Panda's H100)

`tools/panda_llm_server.py` serves an open-weight model from Hugging Face with vLLM in a GPU job; the
search then uses it instead of the cluster's Gemma. Default: `Qwen/Qwen3.8-27B-FP8` (Apache 2.0, about
28 GB, fits one H100; its card reports GPQA Diamond 89.2, LiveCodeBench v6 90.3). `--model openai/gpt-oss-120b`
also works (about 65 GB). From the repository folder in the notebook's terminal:

1. `python3 tools/panda_llm_server.py --probe`, then `cat runs/logs/piezo-probe-client.log`: `PROBE OK`
   means a job can reach a port opened by another job. Without it the served model is unreachable.
2. `python3 tools/panda_llm_server.py --build-venv` once (vLLM in the venv `vllm`, a GPU-free job).
3. `python3 tools/panda_llm_server.py`: the server job downloads the model to its `/scratch` (40Gi of the
   team's 100Gi; 72Gi for gpt-oss), starts vLLM and writes `runs/llm/endpoint.json` when it answers (`[llm] ready` in
   `runs/logs/piezo-llm.log`). It holds the GPU until `--timeout` (3 days) or `cancel("piezo-llm-...")`.
4. Runs: `python3 -m piezo_synth.run ... --llm-endpoint runs/llm/endpoint.json`. `run_meta.json` records the
   model as `llm_model`. A missing endpoint file stops the run before any simulation.


## Beat-the-human search (evo)

A second search, separate from the benchmark above: can Gemma 4 31B (thinking, through the cluster's
LiteLLM gateway) design a circuit that beats the best published human circuit in a calibrated arena?
Design: `docs/superpowers/specs/2026-12-11-beat-human-evolution-design.md`; constants and their sources:
`docs/arenas/yue2024_sshi.md`.

- **Arena** `yue2024_sshi` (JSSC 2024, DOI 10.1109/JSSC.2023.3313733): PEH-S128 bender, 40 nF, 230 Hz,
  Voc 2 V, coupled electromechanical model, 5 V device rating. Metric G = (P_out - P_ctrl) / (f Cp Voc^2),
  each circuit at its own best V_rect. Losses (switch on-resistance and gate charge, inductor ESR, comparator
  power and delay) are fitted so the rebuilt FBR and the in-class SSHI (120 uH) and its flip efficiency land
  within 15 % of the paper; the 27/56 uH points are simulated and reported as context only (the model's
  flip loss scales as R/sqrt(L/Cp), the paper's about as 1/L, and the class's one inductor <= 120 uH
  flips at the 120 uH frequency).
- **Human bar**: the rebuilt SSHI re-sized with the same CMA-ES budget the AI circuits get. A **win** is
  G >= 1.10 x bar inside the same hardware class (2 switches, 120 uH, no capacitors, 2 phases), with the
  energy-balance audit passed (ledger, 10x finer step, shifted window, all within 2 %) and the Monte Carlo
  median (L, Ron, detector delay, diode Is, temperature) >= bar. The run continues after a win.
- **Search**: 8 islands; each generation an island asks the model for 4 children with one operator
  (mutate, crossover, invent, repair, refine_timing), screens them at their best V_rect, sizes the best two
  with CMA-ES (200 evaluations), audits and stress-tests would-be archive entries; an analyst diagnoses each
  island's best children from their energy ledgers; every 5 generations a lab head reads the archive and the
  notebook of lessons and sets each island's research direction. MAP-Elites archive by (inductance, switches,
  phases, in class); Pareto front of G against hardware cost. Sizing keeps an in-class circuit in class
  (the human bar is sized the same way). Stops: 48 h, 4 lab cycles without improvement, or the model
  unreachable for 5 generations in a row (with a cool-down of 5, 10, 20, 40 min between them).
  Parents are the island's working members (G > 0) and the archive's best; even islands may also breed from
  the re-sized human circuit, odd islands start from nothing. A child with G <= 0 is never a parent: it goes
  to the repair operator with its error. The model sees each circuit's `port_vs_fbr` (power the piezo port
  converts relative to P_FBR*; near 0 means a shorted or disconnected source) and a one-line cause for a
  failed simulation instead of the LTspice log.
- **Netlist conventions**: genome elements are written as `<type>_<id>` (an R named `V1` stays a resistor);
  a switch `S [a, b]` is an NMOS (drain a, source b) with a silicon body diode from b to a (`DBODY`, in the
  `e_diode` ledger), so a switch that must block both polarities is two `S` back-to-back sharing their
  source, as in the human SSHI (without it, two switches in parallel reached G 8.33 in run `yue2024-s0`,
  an artefact; that run and `runs/evo/cal` predate the body diode, `cal2`/`yue2024-s1` include it);
  each switch has 20 pF across it (`coss_f`) and each inductor a parallel resistance
  `l_rp_k*sqrt(L/coss_f)` (core loss; it damps the MHz ringing of a residual inductor current with the
  switch capacitance in a few cycles instead of ~100 us, which also keeps simulations fast);
  a phase of `dur` 1.0 lasts half an LC period (the flip);
  a phase is a non-retriggerable one-shot (two 1 ns latches and an `idt` timer: a chattering detector
  cannot cut it, and it re-arms only after its detector output went back to 0); V_rect ramps up from 0 V
  over the first cycles (a charging output capacitor), so a flip triggered by the end of conduction starts
  even above the open-circuit voltage; switch loss is `abs(V*I)` (LTspice's switch current sign differs);
  the 5 V rating is checked on every node and device voltage low-passed at 1 us (`RATING_TAU`): the
  few-hundred-ns overshoot of a switch capacitance charged through the inductor at switch-off (clamped by
  pad diodes in silicon) does not count, its energy stays in the ledger, and the raw peak is reported
  (`vpeak_abs`, an audit warning when above the rating);
  a detector is an inertial comparator (single pole + Schmitt latch: a clean step passes after its delay,
  shorter glitches such as switch-capacitance ringing do not); `reltol` is 1e-4 so that a flip's
  trapezoidal phase error stays well below 1 %, also in the audit's fine run, which only divides the
  maximum time step by 10 (at `reltol` 1e-5 LTspice stops at the first step with a singular matrix,
  the human SSHI included); every run saves waveforms only from one period before the window (every
  `.meas` is inside it): fine runs (10x a normal file) and children crawling to the timeout with tiny steps
  filled a job's 10 GiB scratch twice and the cluster evicted it;
  the rating (5 V) bounds every node and the voltage across every switch, diode and capacitor; the audit
  also requires steady state (stored energy change < 2 % of the port energy over the window).

Run (Panda jobs only; the key file stays on `/work` and is never printed):

```bash
python3 tools/panda_submit.py --name evo-itest -- "python3 -m unittest tests.test_evo_netlist tests.test_evo_humans -v"
python3 tools/panda_submit.py --name evo-cal --timeout 14400 -- \
  "python3 -u -m piezo_synth.evo_run --arena yue2024_sshi --out runs/evo/cal2 --calibrate-only"
python3 tools/panda_submit.py --name evo-smoke --timeout 3600 -- \
  "python3 -u -m piezo_synth.evo_run --arena yue2024_sshi --out runs/evo/smoke --islands 1 --hours 0.5 --size-budget 48 --mc 4 --calibration runs/evo/cal2/calibration.json"
python3 tools/panda_submit.py --name evo-yue --timeout 46800 -- \
  "python3 -u -m piezo_synth.evo_run --arena yue2024_sshi --out runs/evo/yue2024-s1 --resume --hours 48 --session-hours 12 --calibration runs/evo/cal2/calibration.json"
```

In that order, each after the previous one has worked (the `panda_sync` notebook tasks `evo_itest`,
`evo_cal`, `evo_smoke`, `evo` submit the same commands). `evo-cal` exits with code 2 if a calibration
target misses the 15 % gate: then the arena cannot be used. State is saved after every generation (one
generation can take an hour); `--session-hours` stops before a generation that would not finish in time.
Resubmit `evo-yue` until `outcome.json` shows a stop other than `session_time`. The smoke run sizes with a small
budget so that one whole generation (model, screen, sizing, audit, Monte Carlo, archive) fits in its half hour.
Each simulation stops after `--sim-timeout` seconds (150 by default; the calibration's p99 is 55 s): a
stiff candidate then fails instead of holding a whole CMA-ES batch, and a run that timed out is not retried. `--fake` is a wiring check without LTspice or the model.
Outputs in the run folder: `calibration.json` (fitted losses, errors, human bar), `state.json` (checkpoint),
`archive.json`, `events.jsonl` (`win`, `archive`, `audit_failed`, `labhead`, `generation`), `wins/<hash>.json`,
`llm/` (every prompt, reasoning and answer), `llm_calls.csv`, `report.md`, `pareto.csv`, `pareto.png`.
`python3 -m piezo_synth.evo_report runs/evo/yue2024-s1` rewrites the report at any time. The report screens
each archived circuit against five classic topologies (`known:`, `known-stage:` or `new`); novelty against
the literature is for the user to confirm before any paper claim.

### Inductor check and the wider class

In the narrow class no AI circuit beat the SSHI; the best out-of-class circuits used about 1 mH. Two Panda
jobs separate the inductor from the structure, on the fitted device models of `yue2024-s1`:

- `evo_lcheck` re-sizes the human SSHI from given inductances without the class limits, as the engine sizes
  out-of-class AI structures: `python3 -u -m piezo_synth.evo_lcheck --calibration
  runs/evo/yue2024-s1/calibration.json --out runs/evo/lcheck --l-uh 120 1000` (writes `lcheck.json`).
- `yue2024_wide` is a medium class on the same piezo and 5 V rating: 4 switches, one capacitor up to 200 nF,
  one inductor up to 2 mH, 6 phases, 4 active diodes. Its bar is rebuilt from every human circuit that fits
  (SSHI from 120 uH to 2 mH, parallel and series SSHI, the published hybrid SSHI and energy-investing circuits,
  FBR, doubler; SECE needs 5 active diodes and stays out), each sized inside the class:
  `python3 -u -m piezo_synth.evo_rebar --arena yue2024_wide --calibration runs/evo/yue2024-s1/calibration.json
  --out runs/evo/wide-bar`, then `python3 -u -m piezo_synth.evo_run --arena yue2024_wide --out runs/evo/wide-s1
  --hours 48 --session-hours 23 --llm-key <key file> --calibration runs/evo/wide-bar/calibration.json`.
- `yue2024_caps` is the inductorless class (the literature's SSHC/FCR tier): no inductor, up to 8 flying
  capacitors of 16 Cp in all, 66 switches and 34 phases (an 8-capacitor SSHC with transmission gates), 4 active
  diodes. Its bar comes from the FBR and the SSHC with 1, 2, 4 and 8 capacitors of Cp each (Du and Seshia, JSSC
  2017): `python3 -u -m piezo_synth.evo_rebar --arena yue2024_caps --calibration
  runs/evo/yue2024-s1/calibration.json --out runs/evo/caps-bar`. The genome language allows 80 components and 34
  phases for this; the trained core model keeps its 16-per-type and 8-phase vocabulary and refuses larger genomes.
  The arena sets LTspice's `cshunt` to 1 fF: without it every SSHC run stopped with a singular matrix at pzn
  (floating capacitor islands tied to the rest only through 1 GOhm), and the 8-capacitor SSHC also needed the
  rating maxima written as a balanced `max()` tree (a 129-deep chain overflowed LTspice's parser).
- Under the 5 V rating the series-type circuits do not work: the bridge-less hybrid SSHI (CICC 2023, JSSC 2025)
  and the series SSHI deliver 100-366 uW only with the piezo at 15-21 V, and at most G 0.18 within 5 V. The
  papers measured them in 0.18 um BCD at Voc = 1 V; here they stay in the medium class's bar with that G.

## Trained core model: data (Phase 1)

The plan in `docs/proposals/2026-12-14-trained-core-model.md` trains a small open model on circuits instead of
prompting Gemma. Phase 1 is the circuit language and the dataset; nothing here simulates or trains.

- `core_tokens`: a genome as `<bos> WALK <attr> attributes detectors phases <eos>`. The walk is an Eulerian
  circuit, from `VSS` back to `VSS`, of the pin/net graph with every edge doubled (AnalogGenie's
  representation). Pins are `R1.1`, `S2.2`, ...; nets are `VSS PZP PZN OUT N1..`; the harness edges
  `PZP-PZN` and `OUT-VSS` are part of the walk. Values are 128 log bins per quantity. The switching program
  has its own tokens (`<det> Z1 OUT PZP RISE`, `<ph> P1 Z1 S1 S2 LC V087 L1 CP`). The vocabulary is fixed at
  417 tokens. `augment` gives other walks and section orders of the same circuit.
- `core_grammar`: the tokens allowed after any prefix, for masking a model's sampler. Whatever it lets through
  to `<eos>` decodes into a genome that passes `parse_genome`.
- `core_data`: `python3 -m piezo_synth.core_data --runs runs/evo/yue2024-s1 --out runs/core/data` collects the
  human library and every genome of the run folders: archive, island members and failures, and the LLM
  replies' children. It writes:
  - `genomes.jsonl`: one record per structure and value bins, with G where known;
  - `sequences.jsonl`: `--augment` walks per record;
  - `vocab.json` and `stats.json`.

  `--holdout sece` (the default) keeps a human design out of training, to test whether the model rediscovers it.
  This is light work and runs in the notebook kernel. A run folder may also be a `core_synth` folder (below).
- `core_library`: published circuits hand-encoded from the papers (SSHC, DSSH, SAECE, biased SECE,
  energy-investing, hybrid SSHI in two modes), each citing its IEEE document number; `NOT_WRITTEN` lists the
  circuits read but outside the language, with the reason. `core_canon.core_hash` names a structure whatever its
  node and part names.
- `core_synth`: the synthetic corpus. Random but grammatical mutations (values, durations, detectors, triggers,
  switch sets, phases added or removed, parts added, removed, rewired or put in series) of the human and
  published circuits, minus the held-out ones, each labelled with its arena G at its own values (no sizing, no
  audit). It runs LTspice, so only as a Panda job, and only when no other LTspice job runs:
  `python3 -u -m piezo_synth.core_synth --calibration runs/evo/yue2024-s1/calibration.json --n 2000
  --out runs/core_synth/s0`. It writes `corpus.jsonl` (the mutants, fixed by `--seed`), `synth.jsonl` (one
  labelled row per mutant: parent, operators, in class or not, G, error), `progress.json` and the simulation
  cache. A rerun labels only what is missing; a larger `--n` extends the corpus.
- `core_model` (no torch): the dataset as token ids, a sampler that draws each token from the model's
  distribution restricted to what `core_grammar` allows next, and the sample metrics of the proposal: `valid`
  (decodes, no structure problem), `unique`, `novel` (structure not in training), `rediscovered` (held-out human
  circuits sampled) and `in_class`.
- `core_train` (torch, option B of the proposal): a pre-LayerNorm GPT decoder trained from scratch on
  `sequences.jsonl`. CPU is enough; on Panda run it as a job on an image with torch and no GPU:
  `python3 tools/panda_submit.py --name core-b0 --image datascience-gpu -- "python3 -u -m piezo_synth.core_train
  --data runs/core_data/v5 --out runs/core_model/b0"`. It writes `config.json`, `log.jsonl` (train and val loss
  per epoch), `model.pt` (lowest val loss), `samples.jsonl` and `metrics.json`.
