# Beat-the-human evolutionary search: design

Date: 2026-12-11. Status: draft for approval.

## Intent

Find, in simulation, a piezoelectric energy-harvesting interface circuit that extracts more power than
the best published human-designed circuit **in the same constraint class**, then show where the found
circuits sit on a power-versus-cost Pareto front against the human designs. The goal is not a high pass
rate over many specifications; it is one (or a few) clearly better circuits, obtained by pushing an
open-weights LLM as hard as needed.

Why: this is the "wow" result for a Q1 paper (decided 2026-12-09/10). The professor (2026-12-11) asked
that the core model be open-source and liked the agentic idea, so the core model is Gemma 4 31B (thinking),
served free on Panda; token use is not a constraint.

## Goals

1. Tier A: in each constraint class, a circuit whose net harvested power gain exceeds the best calibrated
   human baseline of that class by a clear margin, robust to component tolerances and timing jitter.
2. Tier B: a Pareto front (gain versus cost) over everything found, with the human baselines plotted on
   it; a found point that dominates a human point is a result.
3. Every claimed win survives an anti-cheating audit (below) and is reproducible from the run folder.
4. Keep running ("push to the limit") until a stop rule fires; runs are resumable over many Panda jobs.

## Non-goals

- No fine-tuning now (GPU is granted; fine-tuning is a later step that can reuse the archive).
- No Claude or other paid API in the loop. (A later upper-bound comparison may add one.)
- No IC layout or tape-out; discrete/behavioural simulation in LTspice only.
- Not optimising the P1-P6 sensor-rail pass rate; the existing pipeline and benchmark stay as they are.

## Anti-goals (a run that "works" but is a failure)

- A win that comes from a simulator artefact: ideal lossless elements, energy not conserved, timestep
  artefacts, a controller that costs nothing, or a measurement window the circuit games.
- A win against a baseline reproduced wrongly, or under different conditions/constraints than the
  baseline's own class.
- A win reported from one lucky seed without the spread across seeds.
- A "new" circuit that is a known human topology with re-tuned values, presented as an invention.
  (A better-sized known topology may be reported, but as such.)

## Constraints

- Panda rules (repo CLAUDE.md): simulations only inside jobs (`tools/panda_submit.py`), `gpus=0` for
  search jobs, one LTspice job at a time until a smoke run and one single run have worked, no secrets in
  logs.
- LLM: LiteLLM gateway, OpenAI-compatible, `http://litellm.litellm-relay.svc.cluster.local:4000/v1`,
  model `gemma-4-31b-think` (fallback `gemma-4-31b`); key read from `/work/hpham/.litellm-key`, never
  printed. Reachable from notebook and jobs. Concurrency limit of the shared server is unknown: make it a
  config value and back off on 429/5xx.
- LTspice runs on the `ltspice-cpu` image (Wine) in jobs, and locally on the laptop for development.
- Default job wall time is 4 h; search runs last days, so all state is checkpointed and a resubmitted
  job resumes.

## The arena (what "better" means)

**Metric.** Net power gain `G = (P_out - P_ctrl) / P_FBR*`, where
- `P_out` is the average power delivered into the output, held at a DC voltage `V_rect` by an ideal
  source behind a sense resistor (as the current screen does), averaged over whole excitation periods
  after settling;
- `P_ctrl` is the modelled cost of the control (see loss models), charged to the circuit;
- `P_FBR*` is the maximum power of a full-bridge rectifier with **ideal** diodes on the same piezo at
  the same excitation, maximised over `V_rect` (closed form, checked once by simulation).

This is the normalisation the JSSC/ISSCC literature uses ("x-times over FBR"); reporting it against the
ideal FBR avoids inflating gains by a lossy reference.

**Arenas.** Gains depend on the piezo (`Cp`, `f`, open-circuit amplitude `Voc`) and on `V_rect`, so a
comparison is only valid in the baseline's own conditions. For each selected human paper, an arena
reproduces its published operating point (Cp, f, Voc, V_rect, and the class limits it used, e.g.
inductor value and Q, number of flying capacitors). A neutral arena (the repository's piezo, 25 nF,
100 Hz, at three excitation levels) is added for the Pareto front and for regime maps later.

**V_rect** is not a sizing variable (nor is `Cp`, which belongs to the piezo). Every circuit, human and
AI alike, is evaluated at its own optimal `V_rect` within the arena's voltage range, because that is
how the baseline papers measure (JSSC 2024, Fig. 17: output power swept over V_REC, peaks compared).
*(Amended 2026-12-11 after reading the JSSC 2024 full text; earlier draft fixed V_rect.)*

**Piezo model.** Every arena uses a coupled electromechanical piezo (mass-spring-damper with coupling
`k^2` and mechanical quality factor `Qm`, as in the Lefeuvre/Guyomar analyses), with the parameters the
baseline paper states for its harvester or, if it states none, typical values recorded in the arena file.
The pure current-source model is allowed only for calibrating a paper that itself measured with a
current-source emulator. A win must hold on the coupled model, so circuits cannot gain by pushing the
piezo voltage beyond what a damped harvester delivers. `P_FBR*` is computed on the same coupled model.
*(Builder-check answer; Claude's call.)*

**Constraint classes** (wins only count within a class):
- C0 inductorless (switches + capacitors; the SSHC / flipping-capacitor family);
- C1 one inductor, value and Q capped at the arena's baseline values (SSHI / bias-flip / SECE family);
- C2 two or more inductors or transformers (only if a credible baseline exists; otherwise Pareto only).
Cost axes for the Pareto front: total inductance (or inductor volume proxy), number of switches,
number of capacitors, number of control phases.

**Hardware budget for Tier A.** Inside a class, a Tier A win must use no more hardware than the baseline
it beats: switches, capacitors (count and total flying capacitance), inductance and control phases each
at most the baseline's. A circuit that wins only by adding hardware is reported on the Pareto front
(Tier B), where it counts only if it dominates a human point. Per-arena limits replace the current
global `LIMITS` (4 switches, 2 SYNC, 16 components), which cannot express the SSHC or FCR baselines.
*(Builder-check answer; Claude's call.)*

## Loss models (mandatory, same for human and AI circuits)

- Switches: MOSFET-like switch with on-resistance `Ron` and off-resistance; gate-drive energy
  `E_g = Q_g * V_drive` per switching event charged to `P_ctrl`. Values from one fixed technology table
  per arena (taken from the baseline paper where it states them, otherwise a documented default).
- Inductors: series resistance from a quality factor `Q` at the resonance frequency used, plus the
  repository's existing `2 Ohm + 5 Ohm/mH` floor, whichever is larger.
- Capacitors: ESR floor; diodes: the existing Schottky/silicon models.
- Control: each comparator / zero-crossing detector / timer costs a fixed quiescent power; each phase
  of a switching program costs one timer. Defaults documented in the arena file.
- No ideal element exists in the vocabulary; the validator rejects any attempt to add one.
- Detection: switching events may only use quantities a real circuit can sense (node voltages, branch
  currents through a sense element), through a comparator model with delay, offset and quiescent power.
  The ideal `SYNC` locked to the hidden source current is not available in this search. Human baselines
  are rebuilt with the same detector models. *(Builder-check answer; Claude's call.)*

**Arena technology and calibration of unstated losses.** Loss parameters the paper states are used as
stated. Parameters it does not state (e.g. comparator power, detector delay, Qg) start from a documented
default table and may be fitted during calibration, each within a stated plausible range. The fitted
technology then belongs to the arena and applies identically to AI circuits in that arena. If a paper's
gain is normalised to its own lossy bridge, it is converted to the ideal-FBR* basis before calibration,
and the conversion is written in the arena file. *(Builder-check answer; Claude's call.)*

## Human baselines

**Selection rules.** Peer-reviewed in IEEE JSSC, TPEL, TCAS-I, ISSCC, or a primary-source journal for a
technique (e.g. Lefeuvre/Guyomar for SSHI/SECE theory); measured silicon or a closed-form result that
the community cites; the paper states enough (Cp, f, excitation, V_rect, L/Q or capacitor count) to
build its arena. At least the best-known measured result of each class, and its foundational ancestor.

**Calibration rule ("made no mistake").** A baseline is used only if, in its own arena with our loss
models set to its stated parameters, our re-implementation reproduces its reported gain within 15 %
(or reproduces the closed-form result within 5 % for theory papers). A baseline that cannot be
calibrated is dropped and the reason recorded; numbers are copied from the full text, never from a
secondary source.

**Scope now: one arena, one seed** (user, 2026-12-11: recent papers only, run little, one arena first,
no seed changes). More arenas and seeds come only after this one is won or abandoned.

**Arena 1: C1 bias-flip (one inductor), state of the art from the TU Delft group (Sijun Du).** The
human circuits, in order of priority:
- Yue, Du: single-stage bias-flip regulating rectifier, IEEE JSSC 60(3), 2025; reported 930 % power
  enhancement over the FBR and 92.5 % end-to-end efficiency (the primary bar).
- Yue, Javvaji, Tang, Makinwa, Du: bias-flip rectifier with duty-cycle-based MPPT, IEEE JSSC 59(6),
  2024, pp. 1771-1781; reported up to 738 % output power enhancement (second human circuit of the class).
Read from the JSSC 2024 full text (TU Delft open-access copy): harvester PEH-S128-H5FR-1107YB excited
at its resonance of 230 Hz; headline at Voc = 2 V; measured FBR peak 36.9 uW at V_MPP about 1 V; SSHI
peak 124.9 / 192 / 272.5 uW with L_M = 27 / 56 / 120 uH; "738 %" is 272.5 / 36.9; flipping efficiency
82 %; system consumption 307 nW; 180-nm BCD. The bender's listed capacitance is 40 nF (piezo.com), so
the ideal FBR at 230 Hz and 2 V is f*Cp*Voc^2 = 36.8 uW: the paper's FBR equals FBR* within 0.3 %, and
the human SSHI is G = 7.4 on our basis.
Why this arena: the most recent JSSC results of the leading group in piezo interfaces; the full texts are
open access in the TU Delft repository, so every number can be copied from the source; the inductor
class is the one the current pipeline already handles. All numbers above come from search snippets and
are re-read from the full texts (operating point, inductor and Q, V_rect, the FBR definition behind the
percentage) before the arena file is written; the arena file is then frozen.
Considered for later arenas: inductorless SSHC (Du, Seshia, JSSC 2017, 9.7x) and its successors; the
ISSCC 2025 SECE-type interfaces.

## Approaches considered

1. Island-model evolution with LLM operators (AlphaEvolve/FunSearch style): broad and parallel, but
   tends to produce variants of what is already in the archive.
2. A single "researcher" agent with simulation tools: deep reasoning, but sequential, prone to ruts,
   and limited by Gemma's context.
3. **Hybrid (chosen by the user, 2026-12-11):** approach 1 as the backbone, with a "lab head" agent that
   periodically reads the archive and loss ledgers and writes research directions that seed the islands;
   every candidate is sized numerically so the LLM works on structure and timing only.

## The system (chosen approach)

**Genome.** A circuit over the existing vocabulary (R, C, L, D, switches) **plus a switching program**:
a list of phases triggered by events (piezo-current zero crossing, a node crossing a threshold, end of
the previous phase), each phase naming the switches that are on and its duration (fixed, or a multiple
of a physics time constant such as `pi*sqrt(L*Cp)`). This generalises the current `SYNC` element and is
what lets the search co-design topology and timing (multi-step flips, SSHC-style capacitor sequences,
SECE extraction). Each phase and detector has a control cost (loss models).

**Islands.** `N_islands` (default 8) populations, each run by its own Gemma context and directive. A
generation per island: pick parents from the island and from the archive, ask Gemma for children with one
of these operators: mutate (local structural edit), crossover (combine two parents' mechanisms), invent
(new mechanism from a directive or a physics principle), repair (fix an invalid or failing child),
refine-timing (change only the switching program). Several children per call; operator mix adapts to
which operators produced archive entries recently.

**Analyst.** For each evaluated child, a compact loss ledger per period (energy from the piezo, into
the output, lost in switch Ron, inductor ESR, diodes, control, and charge sharing on Cp) and a waveform
summary go back to the island. Gemma (analyst role) turns the ledger of the island's best candidates
into a short diagnosis: where the energy goes and which loss dominates. Diagnoses name mechanisms, not
known topologies.

**Lab head.** Every `G_lab` generations (default 5) Gemma reads: the archive's best per class, their
ledgers, the human baselines' ledgers in the same arena, and the notebook of ideas already tried. It
writes `N_islands` research directions (hypothesis, mechanism, what to try, what would falsify it),
reassigns stagnant islands to new directions, and appends to the idea notebook so ideas are not
repeated. Directions may not name a published circuit as the thing to build.

**Archive.** MAP-Elites grid per arena: cells by constraint class x inductance bin x switch-count bin x
phase-count bin; each cell keeps the highest audited `G`. The Pareto front is computed from the archive.

**Evaluation cascade.** validate -> short screen (few cycles, physics presets for timing) -> sizing ->
full evaluation in the arena -> audit -> (archive entrants only) robustness: Monte Carlo of component
tolerances and timing jitter, and a sweep of excitation level and frequency.

**Sizing: CMA-ES** replaces the (1+8) ES. Parameters in log space; switching durations expressed
relative to their physics time constant (so `L` and on-time are not fighting each other); the
variables are the circuit's own component values and timings only (not `Cp` or `V_rect`); population
of 8 to match the parallel workers; warm start from the LLM's values and the physics presets; IPOP
restart when it stalls; fixed evaluation budget per structure. Reason: the sizing variables are
strongly coupled (L, flying capacitors, flip and extraction times), which a step-size-only ES handles poorly and CMA-ES learns.
The current ES stays available as an ablation. Bayesian optimisation is a possible later swap if
evaluation counts per structure must drop below about 100.

**Anti-cheating audit** (every archive entrant):
- energy balance closes within 2 % (piezo input = output + itemised losses + stored change);
- re-simulation at a 10x tighter time step and tolerance changes `G` by under 2 %;
- `G` is measured over whole periods after settling, checked at two window positions;
- `G` above the lossless limit of the best known family in its class raises a warning and a manual
  check of the waveforms (not an automatic rejection: a real invention may exceed a family limit); the
  hard checks are energy balance and time-step convergence;
- the netlist contains only vocabulary elements with their loss models.
A failed audit marks the candidate and the failure is fed back (the island learns it was not real).

**The human bar.** `G_human_best(class)` is the best of **all** calibrated human circuits of that class,
each rebuilt in this arena and re-sized by the same CMA-ES with the same evaluation budget an AI
structure gets (so re-tuning a known topology cannot win). The paper's own reported number is shown
alongside but is not the bar. *(Builder-check answer; Claude's call.)*

**What counts as a win.** In an arena, `G_AI >= 1.10 x G_human_best(class)`, audit passed, Monte Carlo
median still above the human value. For now one seed is run; if the result goes into the paper, the
run is repeated with more seeds and the spread reported. Then mark the arena as won and continue: the run keeps searching for larger margins
and fills the Pareto front until a stop rule.

**Stop rules.** Wall-clock budget per arena (default 48 h, user asked to run little), no archive improvement for `S` lab-head
cycles (default 4), or a manual stop. Runs resume from checkpoints across jobs.

**Novelty check.** For each winner: canonical graph hash compared to the human baselines' graphs and
to a list of known topologies (FBR, SSHI-P/S, SECE, SSHC-n, FCR, voltage doublers); the lab head writes
a one-paragraph mechanism explanation; a human (the user) confirms novelty before any paper claim.

## Outputs

Per run folder: archive (all cells, JSON), Pareto front (CSV), per-candidate netlist, switching program,
ledger, audit result, Monte Carlo summary; lab-head directions and idea notebook; LLM call log with
token counts; a report.md with the win table per arena and the Pareto plot.

## Left to the builder

- Code structure, file names, how islands share the job's worker pool.
- The switching-program syntax and how it compiles to LTspice (behavioural sources, PWL, or switches
  with comparator models), as long as each phase and detector carries its control cost.
- Exact default values of loss models where the baseline paper is silent (documented in the arena file).
- Prompt wording for the five operators, the analyst and the lab head.
- Whether CMA-ES is vendored (`cma` package) or written in-house, as long as it runs in the
  `ltspice-cpu` image without internet.
