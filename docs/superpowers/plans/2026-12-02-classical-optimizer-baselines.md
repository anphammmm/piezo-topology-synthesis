# Classical-Optimizer Baselines (SA, GA) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Answer the advisor's request: show how good the topologies proposed by the LLM are, compared with
topologies found by conventional optimisers (simulated annealing, genetic algorithm), and compare the runtime of
every method.

**Architecture:** SA and GA become two more model-free proposers, next to `random` and `template` in
`piezo_synth/baselines.py`. They search over circuit *structure* with graph edit operators (new module
`piezo_synth/topo_ops.py`). Their designs go through the same pipeline as the model's: screen, full evaluation,
ES sizing, held-out check, Monte Carlo. So the only difference between arms is who proposes the structure. The
search loop gets one hook: after each round it calls `llm.tell(results)` when the proposer has that method. The
aggregation gains performance columns (worst-case output voltage and power of the selected design) and a paper
table that sets LLM, SA, GA, random and template side by side, with runtime. A second, smaller experiment (Task 5)
compares sizing optimisers (ES against SA and GA) on fixed topologies found by the LLM. It needs no model calls.

**Tech Stack:** Python 3 stdlib only (no numpy in the package), unittest, LTspice in Panda jobs.

**Spec:** the advisor's request (Dec 2026): "show results; the performance of the topologies the LLM generates;
compare with the performance of topologies from conventional optimisation, e.g. simulated annealing and a genetic
algorithm; then compare runtime between the methods". The existing method and outputs are in `README.md`.
The bench3 design and numbers are in `piezo_synth/experiments.py` (`BENCH3_*`).

## Global Constraints

- Same budget for every arm: the bench3 configs (`CAMPAIGN_BASE`: `max_sims` 3000, `wall_clock_s` 3600,
  `size_budget` SIZE_CAP, `mc_samples` 16). Seeds 1-10, specs P1-P6, as for the bench3 main arms.
- SA and GA never call a model: `uses_model` is False, `llm_model` is None in `run_meta.json`, and token counts are 0.
- The SA/GA arms use the neutral setup: no hints from `diagnostics.py` reach them, because they read numbers, not text.
- Jobs: `gpus=0`, image `ltspice-cpu`, scratch 10Gi each, at most one job per spec (6 jobs, 60Gi scratch).
- Never type a number into the paper that is not in `paper/generated/` or a run folder.
- After any change in `piezo_synth/`: `python3 tools/build_notebook.py`. Tests: `python3 -m unittest discover -s tests -t .`.
- English in code, commits and docs. Branch `feat/v2-screen-size-paper`. Push only when the user asks.

## Review Focus

- A mutation that only changes values gives the same `topology_hash`. The search then marks the proposal as a
  duplicate and never simulates it. Every operator must change the structure, and the proposer must never send
  the same topology twice (test in Task 1 and Task 2).
- `tell()` can get fewer results than proposals: `_process` stops early when the budget runs out or the spec is
  met. The proposer must match results to proposals by position and must not crash on a short list (Task 2).
- An operator must never return an invalid circuit: an orphan SYNC, a switch without SYNC, a dangling node, or
  `D(out,0)`. After a bounded number of retries it falls back to `random_circuit` (Task 1).
- Runs of old arms have no `perf` fields. The aggregation must leave those cells empty, not fail (Task 4).
- Wall-clock comparisons mix model latency with simulation time. The runtime table must show model seconds and
  simulation counts separately, so SA/GA are not called "faster" only because they skip the model (Task 4).

---

## Fitness used by SA and GA (decided here, used in Tasks 2 and 5)

`fitness(result) -> float`, from one entry of the search's per-round results list:

- `kind == "evaluated"`: `result["scalar"]` (the same score the search ranks designs by; 30 + checks when all three
  search conditions pass).
- `kind == "screen_failed"`: `-10 + 5 * min(1, max(0, worst_ratio))`. `worst_ratio` must be added to that entry
  (Task 2): it is `scr.worst_ratio`. This ranks every screen failure below every evaluated design and above
  invalid ones.
- `kind in ("invalid", "duplicate")` or a missing entry: `-inf` (never accepted, never selected).

### Task 1: Topology edit operators

**Files:**
- Create: `piezo_synth/topo_ops.py`
- Test: `tests/test_topo_ops.py`

**Interfaces:**
- Consumes: `Circuit`, `Component`, `validate`, `topology_hash`, `DIODE_MODELS`, `EDGES` from `circuit.py`;
  `random_circuit`, `_logu`, `TYPE_WEIGHTS` from `baselines.py`; `LIMITS` from `spec.py`.
- Produces:
  - `mutate_topology(c: Circuit, rng: random.Random, max_tries: int = 200) -> Circuit`: valid, and a
    `topology_hash` different from `c`'s.
  - `crossover(a: Circuit, b: Circuit, rng: random.Random, max_tries: int = 200) -> Circuit`: valid. Its
    components come from both parents when that is possible.
  - `OPERATORS: tuple[str, ...] = ("add", "remove", "rewire", "retype", "diode_model", "series_split")`.

Operators (one is chosen uniformly, retried until the result is valid and structurally new):
- `add`: a new R, C, L, D or S, drawn with the `TYPE_WEIGHTS` of `baselines.py`. Its two nodes come from the
  existing nodes plus at most one new internal `nK`. A new S adds the SYNC `G1` if it is missing, and respects
  `LIMITS["max_switches"]`.
- `remove`: drop one non-SYNC component. If no switch is left, drop SYNC too.
- `rewire`: move one terminal of one component to another existing node.
- `retype`: swap a passive element for another passive type (R, C or L), with a log-uniform value inside `LIMITS`.
- `diode_model`: change one diode's model (`_struct_line` includes `m=`, so this changes `topology_hash`);
  also `edges` of the SYNC, which is in the hash too.
- `series_split`: insert a new internal node in series with one component, and a new component (as in `add`)
  between the old terminal and the new node.

Crossover: take a random subset of A's components that touches `pzp`, `pzn` and `out`, plus B's components whose
nodes are all in that subset's node set (after renaming B's internal nodes `nK` to fresh names). Renumber ids
per type, and rebuild one SYNC from A (or else from B) if any switch remains. If 200 tries give no valid circuit,
return `mutate_topology(a, rng)`.

- [ ] **Step 1: Write the failing tests** in `tests/test_topo_ops.py`:
  - `test_mutation_is_valid_and_structurally_new`: for seeds 0-49, start from `random_circuit(Random(s))`, apply
    `mutate_topology` 20 times in a chain, and assert `validate(x) == []` and `topology_hash(x) != topology_hash(prev)`
    at every step.
  - `test_mutation_keeps_switch_rules`: start from the P-SSHI template (`template_circuits()`). After 200 mutations,
    every circuit with an S has exactly one SYNC used by every switch, and none has a SYNC without a switch.
  - `test_crossover_is_valid_and_mixes_parents`: over 50 pairs of templates, every child is valid, and in at least
    25 % of them the child has component (type, nodes) tuples from both parents.
  - `test_operators_are_reproducible`: the same seed gives the same sequence of `to_dict` results.
- [ ] **Step 2:** Run `python3 -m unittest tests.test_topo_ops -v`. Expected: ImportError (no module).
- [ ] **Step 3:** Implement `piezo_synth/topo_ops.py` as above.
- [ ] **Step 4:** Run `python3 -m unittest tests.test_topo_ops -v`. Expected: 4 tests OK.
- [ ] **Step 5:** Commit `Topology edit operators (mutation, crossover) for model-free search baselines`.

### Task 2: SA and GA proposers, and the search's `tell` hook

**Files:**
- Modify: `piezo_synth/baselines.py` (two classes at the end of the model-free section)
- Modify: `piezo_synth/search.py:365-422` (`_process`: add `"worst_ratio"` to the screen_failed entry),
  `piezo_synth/search.py:~493` (after the `for k, ...` loop over proposals: call tell)
- Test: `tests/test_baselines.py`, `tests/test_search.py`

**Interfaces:**
- Consumes: `mutate_topology`, `crossover` (Task 1); `random_circuit`, `to_dict`.
- Produces:
  - `fitness(result: dict) -> float`, in `baselines.py`, as defined above.
  - `class AnnealingProposer(seed=1, per_round=3, t0=5.0, cooling=0.9, restart_after=10)`, with
    `ask(messages, think, ...) -> LLMReply` and `tell(results: List[dict]) -> None`.
  - `class GeneticProposer(seed=1, per_round=3, pop_size=12, tournament=2, p_cross=0.7)`, with the same `ask` and
    `tell`.
  - The search calls `tell(last)` after each round, only if `hasattr(self.llm, "tell")`, with `last` being the
    list of `_process` results in proposal order.

SA (batch, one chain): the first `ask` sends `per_round` random circuits. After each `tell`, take the best of the
round. Accept it if it is better than the current state, or else with probability `exp((f_new - f_cur) / T)`.
Then multiply T by `cooling`. If nothing has been accepted for `restart_after` rounds, go back to the best state
ever seen and reset T to `t0`. Each later `ask` sends `per_round` distinct `mutate_topology(current)` results,
none of which was sent before (keep a set of sent topology hashes).

GA (steady state, elitist): until the population holds `pop_size` scored individuals, `ask` sends random circuits.
After that, each child is made from parents picked by a size-2 tournament, by `crossover` with probability
`p_cross`, then always by one `mutate_topology`. A child whose topology was already sent is redrawn. `tell` adds
the scored children, and the population keeps the best `pop_size` by fitness (`-inf` entries are never kept).

- [ ] **Step 1: Write the failing tests.**
  - `tests/test_baselines.py::test_fitness_orders_kinds`: `fitness({"kind":"evaluated","scalar":0.5}) >
    fitness({"kind":"screen_failed","worst_ratio":0.9}) > fitness({"kind":"screen_failed","worst_ratio":0.1}) >
    fitness({"kind":"invalid"})`, and `fitness({"kind":"duplicate"}) == float("-inf")`.
  - `test_annealing_never_repeats_a_topology`: 30 ask/tell rounds with scores from a fake (the scalar is the
    number of diodes). All sent `topology_hash`es are distinct, and every proposal is valid.
  - `test_annealing_moves_uphill_on_a_toy_score`: same fake score, seed 1. The best score after 30 rounds is
    above the best of the first round.
  - `test_genetic_fills_population_then_breeds`: the first `ceil(12/3)` asks have `rationale` "random
    initialisation", later asks have "ga offspring". Never a repeated topology.
  - `test_tell_accepts_short_result_lists`: `tell([])` and `tell([one])` after an ask of 3 proposals raise nothing.
  - `tests/test_search.py::test_search_calls_tell_with_round_results`: the fake proposer records `tell` calls. Run
    `run_search` with `analytic_backend`, `max_rounds=2`. There are 2 calls, and each list's `kind` values match
    the `status` column of `proposals.csv` for that round, and every `screen_failed` entry has `worst_ratio`.
- [ ] **Step 2:** Run `python3 -m unittest tests.test_baselines tests.test_search -v`. Expected: the new tests fail
  (ImportError / AttributeError). The old tests still pass.
- [ ] **Step 3:** Implement the two classes, `fitness`, the `worst_ratio` key and the `tell` hook.
- [ ] **Step 4:** Run the full suite. Expected: all OK.
- [ ] **Step 5:** Commit `Simulated-annealing and genetic-algorithm structure proposers with score feedback`.

### Task 2b: UCT (Monte Carlo tree search) structure proposer (added 2026-12-02 at the user's request)

The reinforcement-learning representative: our re-implementation of UCT topology search as in Fan et al.,
"From Specification to Topology", ICCAD 2021, and the parallel MCTS journal version (TODAES 2022, DOI
10.1145/3549538). No code from the authors is public, so the paper must say "our re-implementation".

**Files:**
- Create: `piezo_synth/uct.py`
- Modify: `piezo_synth/baselines.py`: nothing. `UCTProposer` lives in `uct.py` and reuses `_StructureSearch`,
  `fitness` and `_reply` from `baselines.py`.
- Test: `tests/test_uct.py`

**Interfaces:**
- Consumes: `_StructureSearch`, `fitness`, `_reply` (Task 2); `_finish`, `_prune` (Task 1).
- Produces: `class UCTProposer(seed=1, per_round=3, c=1.0, max_parts=10, widen_k=4.0, widen_alpha=0.5)`, with
  `ask` and `tell` as in Task 2.

Design:
- A tree state is a multiset of parts. An action is `(type, model, a, b)`: type is R, C, L, D or S, model only
  for D, and nodes are drawn from `0, pzp, pzn, out, n1, n2, n3`, ordered for D and S. "stop" is also an action.
  Values are not part of the state: they are drawn log-uniform when a circuit is built, and sizing is the ES's job.
- Selection uses UCB1, `W/N + c*sqrt(ln N_parent / N)`, with progressive widening: a node may have at most
  `ceil(widen_k * N**widen_alpha)` children, and new actions are sampled at random.
- Rollout: add random actions until "stop" or `max_parts`, prune dangling parts (`_prune`), then `_finish`.
  Retry up to 200 times until the circuit is valid and its topology was never sent; after that, a random circuit
  (rationale "random initialisation (no new structure nearby)").
- `ask` runs `per_round` select/expand/rollout passes, with a virtual loss of 1 visit on each path, so the
  proposals of one round differ. `tell` backs up `reward = clip((fitness + 10) / 45, 0, 1)` along each path
  (`-inf` gives 0) and removes the virtual loss.
- [ ] **Step 1: Write the failing tests** in `tests/test_uct.py`:
  - `test_uct_proposals_valid_and_never_repeated`: 30 rounds with the toy score of Task 2 (the number of diodes).
    Every proposal is valid, and no topology is repeated.
  - `test_uct_moves_uphill_on_a_toy_score`: seed 1. The mean toy score of rounds 21-30 is above that of rounds 1-10.
  - `test_uct_tree_grows_and_visits_add_up`: after 10 rounds, the root's visit count is 30 and equals the sum of
    its children's visits plus the rollouts that stopped at the root.
  - `test_short_tell_is_safe`: `tell([])` after an ask raises nothing, and the next ask still works.
- [ ] **Step 2:** Run `python -m unittest tests.test_uct -v`. Expected: ImportError.
- [ ] **Step 3:** Implement `piezo_synth/uct.py`.
- [ ] **Step 4:** Run the full suite and `build_notebook.py`. Expected: all OK.
- [ ] **Step 5:** Commit `UCT (Monte Carlo tree search) structure proposer, re-implemented after Fan et al. 2021`.

### Task 3: CLI, variants and the benchmark wave

**Files:**
- Modify: `piezo_synth/run.py` (`--baseline` choices add `sa`, `ga`, `uct`; `uses_model` excludes them; build the
  proposers with `seed=cfg.seed, per_round=cfg.proposals_per_round`)
- Modify: `piezo_synth/experiments.py` (`VARIANTS`, `BENCH_ONLY_VARIANTS`, new `BENCH3_CLASSIC_ARMS`, new `bench3_jobs` part)
- Modify: `tools/panda_campaign.py` (`--bench3-part classic`)
- Modify: `README.md` (the arms table, and one paragraph on SA/GA)
- Test: `tests/test_cli.py`, `tests/test_panda_submit.py`

**Interfaces:**
- Produces:
  - `VARIANTS["sa"] = ({"stagnation": 10**6, "max_rounds": 10**4}, "--baseline sa")`, and the same for `"ga"`
    with `--baseline ga`. Like `random`, they stop only at the simulation or time budget, or when the spec is met.
  - `VARIANTS["uct"]` likewise with `--baseline uct`.
  - `BENCH3_CLASSIC_ARMS = {"sa": 10, "ga": 10, "uct": 10}`.
  - `BENCH3_PARTS` gains `"classic"`. `bench3_jobs("classic")` returns 6 jobs named `piezo-bench3-classic-p1` …
    `-p6`. Each one is `_bench3_seed_major(spec, ["sa", "ga", "uct"], range(1, 11))` (30 runs per job; a job
    stopped by its 36 h timeout resumes when the same wave is submitted again, finished runs are skipped), so the runs land in
    `runs/bench3/<spec>/{sa,ga}/seed<N>` next to the existing arms. `"all"` keeps its old 14 jobs.
- [ ] **Step 1: Write the failing tests.**
  - `test_cli.py::test_sa_and_ga_run_without_model`: `run.main(["--fake", "--baseline", b, "--out", tmp,
    "--config", cfg])` for `b` in `sa` and `ga`, with a small config (`max_sims` 60). `run_meta.json` has
    `uses_model` False and `llm_model` None, `outcome.json` exists, and `timing.json` has `model_calls` 0.
  - `test_panda_submit.py::test_bench3_classic_wave`: `--bench3 --bench3-part classic` submits 6 jobs with the
    names above and a 36 h timeout. The first command contains `runs/bench3/P1/sa/seed1` and
    `runs/bench3/P1/ga/seed1`, and `runs/bench3/sa.json` exists. `test_bench3_submits_all_jobs` still counts 14.
- [ ] **Step 2:** Run them. Expected: FAIL (argparse rejects `sa`; KeyError on `classic`).
- [ ] **Step 3:** Implement.
- [ ] **Step 4:** Run the full suite, then `python3 tools/build_notebook.py`, then the suite again. Expected: all OK.
- [ ] **Step 5:** Dry run `python3 -m piezo_synth.run --fake --baseline ga --out <scratchpad>/dry-ga`. Expected:
  `report.md` exists, and `proposals.csv` has more than 3 rows with distinct `topo_hash`.
- [ ] **Step 6:** Commit `SA and GA arms for benchmark 3 (bench3 part classic)`.

### Task 4: Performance and runtime in the aggregation, and the comparison table

**Files:**
- Modify: `piezo_synth/experiments.py` (`_run_row`, `RUN_FIELDS`, `aggregate` summary, new `_classic_table`,
  `write_bench_tables` writes it)
- Test: `tests/test_experiments.py`

**Interfaces:**
- Produces, per run (from `measurements.csv` rows of `selected_id` with `split == "search"`, and `spec.json`
  conditions for `rl`):
  - `sel_scalar`: the selected design's search scalar (`candidates.csv`).
  - `worst_vout`: the minimum over search conditions of `vavg`, in V.
  - `worst_pout_uw`: `vavg**2 / rl * 1e6` at the condition with the lowest delivered power, in µW.
  - `sims_per_success`: computed per arm as total `n_sims` / successes, or None when there are no successes.
- Summary per (spec, variant): `median_worst_vout`, `median_worst_pout_uw` (over all runs, the failed ones too),
  `median_wall_min`, `median_model_min`, `median_sims`, `sims_per_success`.
- `paper/generated/tab_classic.tex` has one row per arm in the order full, hinted, oneshot, uct, sa, ga, random,
  template. Its columns are: specs met (x/60), all conditions incl. held-out (x/60), median worst-case P_out
  [µW] (range), median sims to first success, sims per success, median wall [min], median model [min]. Macros in
  `bench_macros` are named `\classicSuccess<Arm>` etc. A two-sided Fisher test, full against each of uct, sa, ga and
  random, goes in the table note.
- [ ] **Step 1: Write the failing tests** in `test_experiments.py`, using a tmp run tree built by the existing
  fixture helpers:
  - `test_run_row_reads_selected_performance`: a run whose selected candidate has `vavg` 2.0 and 1.9 on two search
    conditions, with `rl` 100e3 and 50e3. Assert `worst_vout == 1.9` and `worst_pout_uw` ≈ 40.0
    (`2.0**2/100e3*1e6`; the lowest power is on the first condition, not on the one with the lowest voltage),
    with `assertAlmostEqual(..., places=1)`.
  - `test_old_runs_without_measurements_leave_cells_empty`: no `measurements.csv` gives `worst_vout is None`, and
    `aggregate` does not raise.
  - `test_classic_table_lists_arms_in_order`: a tree with arms full, sa, ga, random. The table text has the arms in
    that order, `---` for an arm with no success in "sims to success", and a Fisher p-value line.
- [ ] **Step 2:** Run `python3 -m unittest tests.test_experiments -v`. Expected: the new tests fail.
- [ ] **Step 3:** Implement.
- [ ] **Step 4:** Run the full suite and `build_notebook.py`. Expected: all OK.
- [ ] **Step 5:** Commit `Selected-design performance and runtime columns; SA/GA comparison table`.

### Task 5: Sizing comparison on fixed LLM topologies (ES against SA and GA) — DROPPED 2026-12-02

Removed at the user's request (implemented, then deleted in the commit that drops experiment 2): the comparison is about structure search only. Kept below for the record.

This answers the narrower reading of the advisor's question: given a structure the LLM found, how do classical
optimisers do at sizing it? It runs no model calls, so it can run while the model server is busy.

**Files:**
- Create: `piezo_synth/classic_sizers.py`: `AnnealingSizer` and `GeneticSizer`, with the public surface of `Sizer`
  (`ask() -> List[Circuit]`, `tell(circuits, evs) -> Optional[Circuit]`, `best`, `best_ev`, `n_evals`,
  `generations`, `budget`, `done`, `reason`, `params`). Both stop at `spec_met`, `budget` or `converged`.
- Create: `piezo_synth/sizebench.py`: CLI `python3 -m piezo_synth.sizebench runs/bench3 --out runs/sizebench
  --sizers es,sa,ga --seeds 1-5`.
- Modify: `piezo_synth/search.py:417,428`: build the sizer through `make_sizer(cfg.sizer, start, ev, budget, rng,
  lam)`, which accepts `"es"`, `"sa"`, `"ga"`, so `--config` with `"sizer": "sa"` also works in a full run.
- Test: `tests/test_classic_sizers.py`, `tests/test_sizebench.py`

**Interfaces:**
- `make_sizer(kind: str, circuit: Circuit, start_ev: Evaluation, budget: int, rng: random.Random, lam: int = 8)`,
  in `classic_sizers.py`. Unknown kinds raise ValueError.
- SA sizer: one log-space Gaussian perturbation per proposal (same step rules as `Sizer._mutate`, with sigma 0.6),
  a batch of `lam`, Metropolis acceptance on `scalar` with T0 2.0 and cooling 0.85 per generation.
- GA sizer: population `lam`, genes = log-values (phase additive), blend crossover, mutation sigma 0.3,
  elitism 1.
- sizebench: for each spec and each `full` run in seeds 1-10, it takes the **unsized root** of the selected
  topology. That is the candidate with the same `topo_hash` as `selected_id` and the lowest iteration, with an
  origin in `llm` (its `candidates/<id>/circuit.json`). Each sizer then sizes it from that root, with `size_budget`
  SIZE_CAP, for each of `--seeds`, on the search conditions and then the held-out ones. It writes
  `runs/sizebench/sizebench.csv` (spec, run, sizer, seed, met_search, met_all, evals_to_met, best_scalar,
  worst_pout_uw, wall_s) and `paper/generated/tab_sizers.tex` (success rate, median evals to success, median
  wall per sizer).
- [ ] **Step 1: Write the failing tests.**
  - `test_classic_sizers.py`: with the `analytic_backend` evaluation from `tests/fakes.py`, both sizers on the
    witness circuit with its values scaled by 0.3 reach `spec_met` within SIZE_CAP. `ask()` never returns a design
    seen before, and `make_sizer("xx", ...)` raises ValueError.
  - `test_sizebench.py`: on a tmp bench3 tree with one fake `full` run, `--fake` writes one csv row per
    (sizer, seed), with sizer values `es`, `sa`, `ga`.
- [ ] **Step 2:** Run them. Expected: ImportError.
- [ ] **Step 3:** Implement. sizebench uses `Simulator(..., scratch=scratch_from_env())` and `sim.close()` in a
  `finally`, as `run.py` does.
- [ ] **Step 4:** Run the full suite and `build_notebook.py`. Expected: all OK.
- [ ] **Step 5:** Commit `ES vs SA vs GA sizing benchmark on the LLM's topologies`.

### Task 6: Run on Panda and report (the user runs these, in order)

No code. Each step names the check that has to pass before the next one.

- [ ] **Step 1:** In the notebook, cell 1 (`git pull`). Then in the terminal:
  `python3 tools/panda_submit.py --name piezo-sa-one -- "python3 -u -m piezo_synth.run --spec P1 --config runs/bench3/sa.json --label sa --seed 1 --baseline sa --out runs/bench3/P1/sa/seed1"`.
  Check: `runs/logs/piezo-sa-one.log` ends with `[done]`, `proposals.csv` shows evaluated rows with rising
  scalars, and `timing.json` has `model_calls` 0. About 1 h.
- [ ] **Step 2:** `python3 tools/panda_campaign.py --bench3 --bench3-part classic` (6 jobs, 180 runs, each ≤ 1 h;
  about 30 h). Progress: `ls runs/bench3/*/{sa,ga,uct}/seed*/outcome.json | wc -l` (180 when done).
- [ ] **Step 3 (can run at the same time, CPU only):** `python3 tools/panda_submit.py --name piezo-sizebench --timeout 129600 -- "python3 -u -m piezo_synth.sizebench runs/bench3 --out runs/sizebench --sizers es,sa,ga --seeds 1-5"`.
- [ ] **Step 4:** `python3 -m piezo_synth.experiments runs/bench3 --bench --paper paper/generated --stats full:uct,full:sa,full:ga,full:random`.
  Check: `tab_classic.tex` has 60 runs per arm.
- [ ] **Step 5:** Publish the results with the notebook's publish cell. Then fill in the advisor summary (LLM against
  SA/GA: specs met, worst-case power, runtime) from `tab_classic.tex` and `tab_sizers.tex` only.
