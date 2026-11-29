# Phase 1: code for the review's experiments (bench3) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add every piece of code that the review's experiments need (Phase 2 of `2026-11-29-review-response-roadmap.md`), so bench3 can run on Panda without further code changes.

**Architecture:** New proposers plug into the existing `ask()` interface: `baselines.py` already holds `RandomProposer`, and `run.py --baseline` selects one. Further pieces:
- Search options are `SearchConfig` fields, and their variants are `experiments.VARIANTS` entries.
- The controller model is module state in `spec.py`, switched like `spec.use()`, read by `netlist._bench`.
- Statistics live in a new pure-Python module `stats.py` (no scipy on Panda's terminal), used by `experiments.py`.
- Post-hoc jobs (screen audit, long transient, large Monte Carlo) are CLIs that run as Panda jobs.

**Tech Stack:** Python 3 stdlib only, LTspice netlists, unittest (`python3 -m unittest discover -s tests -t .`).

**Spec:** `docs/reviews/2026-11-29-tcad-review.md` (review); `docs/superpowers/plans/2026-11-29-review-response-roadmap.md` (mapping of review points to tasks).

## Global Constraints

- No new dependencies. Everything must run with the stdlib on Panda's image and laptop.
- Default behaviour is unchanged: with default flags, every existing test passes and the system prompt (neutral-2 and hinted) is byte-identical to the current one.
- Every new run records its new settings in `run_meta.json`: `"controller"`, and the `"baseline"` name.
- After any change in `piezo_synth/`, run `python3 tools/build_notebook.py`.
- Tests: `python3 -m unittest discover -s tests -t .` must be green at the end of every task.
- Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. No push without asking.
- Never type a number into the paper here. This phase only writes code and tests.

## Review Focus

1. **Variation fields on hashing:** a circuit with `variation` set (Monte Carlo) must hash and dedupe exactly like the same circuit without it. Test in Task 5.
2. **Template runs must use the same budget as random:** they must not stop after the last template round. Test in Task 1: the fake run ends with `stop_reason` in (`sim_budget`, `time_budget`, `model_done`) only after `drain_top` sizing has run.
3. **UVLO netlist when a circuit has no SYNC:** the netlist must contain no B-sources and no controller current. Test in Task 4.
4. **Stratified test with a stratum where all runs succeed or all fail:** that stratum contributes nothing and must not crash or divide by zero. Test in Task 6.
5. **Screen audit on a run folder whose proposals.csv has no `screen_failed` rows,** or whose events lack the circuit: the audit skips with a message and does not crash. Test in Task 7.

---

### Task 0: One sizing cap per structure, the same everywhere

Requested by the user on 2026-11-29: "một giới hạn sizing cho tất cả mạch". Every structure, in every arm
(full, hinted, oneshot, template, random, ablations), in `speccheck`, and in the screen audit, is sized by at
most the same number of full evaluations. No arm may spend more sizing on one structure than another arm can.
Today `SearchConfig.size_budget` is 48, while `speccheck` uses 96 and the `coord` sizer and the drain phase
are not checked against the cap.

**Files:**
- Modify: `piezo_synth/spec.py`: add `SIZE_CAP = 48`, the single definition.
- Modify: `piezo_synth/search.py`:
  - `SearchConfig.size_budget` defaults to `spec.SIZE_CAP`;
  - every path that sizes (ES generations, `_coord`, the drain phase, `screen_audit`) stops a structure at `size_budget` full evaluations.
- Modify: `piezo_synth/speccheck.py`: the `--budget` default is `spec.SIZE_CAP` (was 96).
- Modify: `piezo_synth/run.py`: `run_meta.json` records `"size_cap"`.
- Modify: `piezo_synth/experiments.py`: `CAMPAIGN_BASE` gains `"size_budget": SIZE_CAP`, so every variant config states it explicitly.
- Test: `tests/test_search.py`, `tests/test_speccheck.py`, `tests/test_experiments.py`

**Interfaces:**
- Produces: `spec.SIZE_CAP: int = 48`. Tasks 1, 2 and 7 use it as their sizing budget and never pass their own.

- [ ] **Step 1: Failing tests.**
  - `test_no_structure_exceeds_the_size_cap` (`test_search.py`):
    - run fake searches with `sizer="es"` and with `sizer="coord"`, `size_budget=4`, `drain_top=3`, and a budget large enough to drain;
    - from `candidates.csv` (or the `size` events), count full evaluations per topology hash;
    - assert every count ≤ 4.
  - `test_speccheck_default_budget_is_the_cap`: `speccheck`'s argparse default for `--budget` equals `spec.SIZE_CAP`.
  - `test_campaign_configs_state_the_cap`: every `runs/bench2/<variant>.json` written by `write_campaign_configs` has `size_budget == spec.SIZE_CAP`.
  - `test_run_meta_records_size_cap`: a fake run's `run_meta["size_cap"] == 48`.
- [ ] **Step 2: Run and confirm they fail.**
- [ ] **Step 3: Implement.** Count evaluations per topology in one place: `_Topo` holds `n_size_evals`. Refuse further sizing of a topology once the count reaches `cfg.size_budget`, whichever path asks.
- [ ] **Step 4: Tests pass; full suite; `python3 tools/build_notebook.py`.**
- [ ] **Step 5: Commit:** `feat: one sizing cap per structure (spec.SIZE_CAP), enforced on every sizing path`.

### Task 1: Template-library baseline (`--baseline template`)

The review's "single most valuable experiment" (M2b). Known interface families, each with and without a 3.3 V zener clamp on `out`, go through the same screen, ES sizing and budget as the model.

**Files:**
- Modify: `piezo_synth/baselines.py`
- Modify: `piezo_synth/run.py` (`--baseline` choices; proposer construction)
- Modify: `piezo_synth/experiments.py` (`VARIANTS["template"]`)
- Test: `tests/test_baselines.py` (create if missing) and `tests/test_experiments.py`

**Interfaces:**
- Produces:
  - `template_circuits() -> List[Circuit]`;
  - `class TemplateProposer(seed: int = 1, per_round: int = 3)` with the same `ask(...) -> LLMReply` as `RandomProposer`;
  - `VARIANTS["template"] = ({"stagnation": 10**6, "max_rounds": 10**4, "drain_top": 12}, "--baseline template")`.

- [ ] **Step 1: Write the failing tests**
  - `test_template_library_is_valid_and_distinct`:
    - `cs = template_circuits()`; `len(cs) == 12`;
    - every `validate(c) == []`;
    - the 12 `topology_hash` values are distinct;
    - the names include `"FBR"`, `"FBR+Z"`, `"doubler"`, `"doubler+Z"`, `"P-SSHI"`, `"P-SSHI+Z"`, `"S-SSHI"`, `"S-SSHI+Z"`, `"SECE"`, `"SECE+Z"`, `"SSHC"`, `"SSHC+Z"`.
  - `test_template_proposer_order_and_exhaustion`:
    - `TemplateProposer(seed=3, per_round=3)` returns 4 replies of 3 proposals covering all 12 names exactly once, in a seed-dependent order (seed 3 and seed 4 orders differ);
    - the 5th `ask()` returns `{"proposals": [...]}` whose items all have `"done": true` and repeat an earlier structure.
  - `test_fake_template_run` (in `test_experiments.py`):
    - `run_mod.main(["--fake", "--baseline", "template", "--config", cfg, "--out", d])`, with `cfg` = `{"max_rounds": 10000, "stagnation": 1000000, "drain_top": 12, "max_sims": 400, "mc_samples": 0, "size_budget": 4, "size_lambda": 2}`;
    - `run_meta.json["baseline"] == "template"`;
    - `outcome.json["stop_reason"] in ("sim_budget", "model_done", "time_budget")`.
- [ ] **Step 2: Run them and confirm they fail.** Run `python3 -m unittest tests.test_baselines tests.test_experiments`. Expected: ImportError for `template_circuits`.
- [ ] **Step 3: Implement.**
  - The wiring of each family:
    - **FBR:** 4 DSCH `pzp/pzn → out`, `0 → pzp/pzn`, C 2.2 uF `out-0`.
    - **doubler:** DSCH `0 → pzp`, DSCH `pzp → out`, C `pzn-0` 1 uF, C `out-0` 2.2 uF.
    - **P-SSHI:** FBR + L 4.7 mH `pzp-n1` + S `n1-pzn` + SYNC (ton 34 us, both edges).
    - **S-SSHI:** L 4.7 mH `pzp-n1` + S `n1-n2` (SYNC), bridge on `n2/pzn`.
    - **SECE (buck form):** bridge to node `nr`, C 10 nF `nr-0`, S `nr-n1` (SYNC, ton 50 us, both edges),
      L 4.7 mH `n1-out`, freewheel DSCH `["0", "n1"]`, C 2.2 uF `out-0`.
    - **SSHC:** FBR + S `pzp-n1` + C 25 nF `n1-pzn` (SYNC).
    - **"+Z":** adds DZ33 `["0", "out"]`.
  - Starting values are the textbook ones above; the ES sizes them.
  - `TemplateProposer` shuffles with `random.Random(seed)`. After the list is exhausted it re-sends the first template with `"done": true`, so the search ends on `model_done` and `drain_top` sizes the 12 structures with the remaining budget.
- [ ] **Step 4: Run the tests.** Same command, all pass, then the full suite.
- [ ] **Step 5: Commit:** `feat: template-library baseline (12 known interface families, same screen, sizing and budget)`.

### Task 2: One-shot LLM baseline (`--baseline oneshot`)

M1b and M2d: one model call, no simulator feedback to the model. The proposals of that call are screened and sized with the same budget.

**Files:**
- Modify: `piezo_synth/baselines.py`, `piezo_synth/run.py`, `piezo_synth/experiments.py`
- Test: `tests/test_baselines.py`

**Interfaces:**
- Produces:
  - `class OneShotLLM(inner)`: `ask()` forwards the first call to `inner`. Every later call returns the first reply's proposals with `"done": true`, so they are all duplicates and nothing new is simulated; it records no tokens.
  - `VARIANTS["oneshot"] = ({"drain_top": 3, "stagnation": 10**6}, "--baseline oneshot")`.

- [ ] **Step 1: Failing tests.**
  - `test_oneshot_forwards_once`:
    - with `inner = ScriptedLLM([r1, r2])`: after 3 `ask()` calls, `len(inner.received) == 1`;
    - the 2nd and 3rd answers parse to the proposals of `r1`, each with `done` true.
  - `test_fake_oneshot_run`: the fake run completes; `run_meta["baseline"] == "oneshot"`; `outcome["stop_reason"] == "model_done"` or a budget stop.
- [ ] **Step 2: Run and confirm they fail** (ImportError).
- [ ] **Step 3: Implement.** In `run.py`, `oneshot` wraps the client the run would otherwise use (`ScriptedLLM` with `--fake`, else `GemmaClient`).
- [ ] **Step 4: Tests pass; full suite.**
- [ ] **Step 5: Commit:** `feat: one-shot LLM baseline (one call, no feedback, same sizing budget)`.

### Task 3: Synchronous sizing variant (`async_sizing`)

M3(iv): the paper claims that sizing while the model thinks hides its latency. The control is sizing only after the reply.

**Files:**
- Modify: `piezo_synth/search.py` (`SearchConfig`, `_ask`, round loop)
- Modify: `piezo_synth/experiments.py` (`VARIANTS["sync_sizing"] = ({"async_sizing": False}, "")`)
- Test: `tests/test_search.py`

**Interfaces:**
- Produces: `SearchConfig.async_sizing: bool = True`.

- [ ] **Step 1: Failing test.** `test_sync_sizing_never_sizes_during_model_wait`:
  - run `run_search(self.cfg(async_sizing=False), FakeLLM([multi(SSHI_NO_CLAMP), multi(WITNESS)]), ...)`;
  - read `events.jsonl`;
  - for every model call there is a "model asking" event and a "model reply" event; assert no `size` event lies between them;
  - with `async_sizing=True`, the same scenario has at least one `size` event inside such a window. Use a `FakeLLM` whose `ask()` sleeps 0.3 s so the window exists.
- [ ] **Step 2: Run and confirm it fails** (`TypeError: unexpected keyword 'async_sizing'`).
- [ ] **Step 3: Implement.**
  - In `_ask`, call `_size_while` only when `cfg.async_sizing`.
  - When it is False, after the round's proposals are evaluated, call `self._size_while(lambda: True)`, so every live structure is sized to its sizer's end or the budget. This is the same sizing work, not overlapped with the model.
- [ ] **Step 4: Tests pass; full suite; `python3 tools/build_notebook.py`.**
- [ ] **Step 5: Commit:** `feat: sync_sizing variant (no sizing during model calls)`.

### Task 4: Controller with UVLO, Vout-dependent supply and detection delay (`--controller uvlo`)

M4a and question 1. Today the `SYNC` pulse runs from t = 0 whatever `V(out)` is. The `uvlo` model switches only while `V(out)` is above a threshold, draws a supply current that scales with `V(out)`, and fires late by a fixed fraction of a period.

**Files:**
- Modify: `piezo_synth/spec.py` (`CONTROLLERS`, `CONTROLLER`, `use_controller(name)`)
- Modify: `piezo_synth/netlist.py` (`_bench`)
- Modify: `piezo_synth/prompts.py`: one extra TEST BENCH line, only under `uvlo`.
- Modify: `piezo_synth/run.py`, `piezo_synth/reproduce.py`: `--controller {ideal,uvlo}`, recorded in `run_meta.json`.
- Test: `tests/test_netlist.py`, `tests/test_prompts.py`, `tests/test_cli.py`

**Interfaces:**
- Produces:
  - `spec.CONTROLLERS = {"ideal": {...}, "uvlo": {"uvlo_v": 1.0, "iq_a": 0.5e-6, "delay_frac": 0.02}}`;
  - `spec.CONTROLLER` (the active dict, with a `"name"` key);
  - `spec.use_controller(name: str) -> None`;
  - `spec.using_controller(name)`, a context manager.
- Values and their reasons:
  - UVLO at 1.0 V, typical of nano-power comparator and PMIC start thresholds;
  - supply current `iq_a * clamp(V(out)/vmin, 0, 1)`;
  - systematic delay of 2 % of a period. This is in addition to the random timing tolerance in Monte Carlo.

- [ ] **Step 1: Failing tests.**
  - `test_ideal_controller_netlist_unchanged`: `build_netlist(witness_circuit(), cond)` is identical to a golden string captured from the current code (store it in the test with the condition S1).
  - `test_uvlo_netlist`: under `spec.using_controller("uvlo")`, the witness netlist:
    - contains `VG1 G1_p 0 PULSE(`;
    - contains a B-source driving `G1_g` with `(V(out)>1)`;
    - contains `Bctl1 out 0 I=`;
    - the pulse's start time is later than in the ideal netlist by `0.02/freq`.
  - `test_uvlo_without_sync_adds_nothing`: the FBR reference netlist has no line starting with `B` and no `Ictl`.
  - `test_prompt_mentions_uvlo_only_when_active`: the system prompt contains `"switches only while V(out) > 1 V"` under uvlo, and is byte-identical to the default otherwise.
  - `test_run_meta_records_controller`: a fake run with `--controller uvlo` has `run_meta["controller"] == "uvlo"`.
- [ ] **Step 2: Run and confirm they fail.**
- [ ] **Step 3: Implement.** `_bench` reads `spec.CONTROLLER`. Under `uvlo`, the PULSE source goes to node `<id>_p`, and `B<id> <id>_g 0 V=V(<id>_p)*(V(out)>{uvlo_v})` gates it. The fixed `Ictl` is replaced by `Bctl<k> out 0 I={iq}*min(1,max(V(out),0)/{vmin})`.
- [ ] **Step 4: Tests pass; full suite; build notebook.**
- [ ] **Step 5: Commit:** `feat: uvlo controller model (UVLO, Vout-dependent supply, detection delay) behind --controller`.

### Task 5: Monte Carlo with device and temperature variation; long transient and timestep options

M6a, M6c, minor 5 and question 6.

**Files:**
- Modify: `piezo_synth/circuit.py`: `Circuit.variation: Optional[dict] = None`. It is excluded from `topology_hash`, `canonical` keys and `to_dict` when None.
- Modify: `piezo_synth/netlist.py`: `models_text(variation) -> str`; `_bench` uses it and adds `variation["dtemp"]` to `.temp`.
- Modify: `piezo_synth/spec.py`: `TOLERANCES` gains `"zener_bv": 0.03, "diode_is": 0.5, "temp": 5.0`.
- Modify: `piezo_synth/robust.py`:
  - `perturb` also draws `variation`: BV scale uniform within ±3 %; IS scale log-uniform within ×/÷(1+0.5); dtemp uniform within ±5 °C;
  - `monte_carlo` returns `"pass_all_ci"` using `stats.clopper_pearson` (Task 6).
- Modify: `piezo_synth/reproduce.py`:
  - `--mc N` runs Monte Carlo with N samples on the given circuit and conditions, and writes `robust.json`;
  - `--tstop T` sets `SIM["tstop"] = T`, `win = (T-0.1, T)`, `win_prev = (T-0.2, T-0.1)`;
  - `--maxstep S`.
- Test: `tests/test_robust.py` (or `test_robust_baseline.py`), `tests/test_netlist.py`, `tests/test_cli.py`

- [ ] **Step 1: Failing tests.**
  - `test_variation_does_not_change_hash`: `topology_hash(c) == topology_hash(replace(c, variation={...}))`.
  - `test_models_text_scales_bv_and_is`: `models_text({"zener_bv_scale": 1.03, "is_scale": 2.0})` contains `BV=3.399` for DZ33 and `Is=1e-07` for DSCH.
  - `test_models_text_none_is_default`: `models_text(None) == MODELS_TEXT`.
  - `test_perturb_sets_variation_within_tolerances`: 200 draws; all BV scales in [0.97, 1.03], all dtemp in [-5, 5].
  - `test_monte_carlo_reports_ci`: fake simulator, n = 16, `robust["pass_all_ci"]` is a 2-tuple with lo ≤ pass_all ≤ hi.
  - `test_reproduce_tstop_moves_windows`: the netlist from `reproduce --tstop 3` has `.tran 0 3` and measurement windows `2.9`–`3`.
- [ ] **Step 2: Run and confirm they fail.**
- [ ] **Step 3: Implement as described.**
- [ ] **Step 4: Tests pass; full suite; build notebook.**
- [ ] **Step 5: Commit:** `feat: Monte Carlo over zener BV, diode IS and temperature with CI; reproduce --mc/--tstop/--maxstep`.

### Task 6: Statistics module and the review's tables

M3 (CIs, survival analysis), M6a (held-out per criterion) and M7 (stratified test, Holm).

**Files:**
- Create: `piezo_synth/stats.py`
- Modify: `piezo_synth/experiments.py`:
  - `write_stats(gen_dir, root, comparisons)` writes `stats.json`, `tab_stats.tex` and `tab_heldout_criteria.tex`;
  - CLI `--stats "full:hinted,full:template,full:oneshot,full:random"`.
- Test: `tests/test_stats.py`, `tests/test_experiments.py`

**Interfaces:**
- Produces:
  - `clopper_pearson(k: int, n: int, conf: float = 0.95) -> Tuple[float, float]`;
  - `holm(pvals: Dict[str, float]) -> Dict[str, float]`;
  - `exact_stratified_test(strata: List[Tuple[int, int, int, int]]) -> float`. Each stratum is `(a_success, a_runs, b_success, b_runs)`; the test is the two-sided exact conditional test of a common odds ratio of 1 (Birch/Zelen): the convolution of the per-stratum hypergeometric distributions of `a_success`.
  - `kaplan_meier(times: List[float], events: List[bool]) -> List[Tuple[float, float]]`;
  - `logrank(t1, e1, t2, e2) -> float`. The time to success is `first_met_sims`; a run without success is censored at its `n_sims`.

- [ ] **Step 1: Failing tests** (values computed independently, or quoted by the review):
  - `clopper_pearson(4, 16)` ≈ `(0.0727, 0.5238)` (±1e-3);
  - `clopper_pearson(7, 25)` ≈ `(0.1207, 0.4939)`;
  - `clopper_pearson(0, 3)[1]` ≈ `0.7076`;
  - `holm({"a": 0.01, "b": 0.04, "c": 0.03})` == `{"a": 0.03, "b": 0.06, "c": 0.06}`;
  - `exact_stratified_test([(5, 5, 0, 5)])` equals `fisher_two_sided(5, 5, 0, 5)` (single stratum = Fisher), ≈ 0.0079;
  - a stratum of all successes, `(5, 5, 5, 5)`, added to any list leaves the p-value unchanged (Review Focus 4);
  - `kaplan_meier([1, 2, 3], [True, False, True])` == `[(1, 2/3), (3, 0.0)]`;
  - `logrank` of two identical groups is > 0.99.
  - `test_write_stats_tables` (`test_experiments.py`): on two fake bench roots with variants `full` and `hinted`:
    - `tab_stats.tex` contains a row per comparison with the stratified p and the Holm-adjusted p;
    - `tab_heldout_criteria.tex` lists failures by condition and criterion.
- [ ] **Step 2: Run and confirm they fail** (ModuleNotFoundError).
- [ ] **Step 3: Implement.**
  - Clopper–Pearson: bisection on the binomial CDF with `math.comb` (no scipy).
  - Log-rank: chi-square with 1 degree of freedom, `p = math.erfc(sqrt(chi2/2))`.
- [ ] **Step 4: Tests pass; full suite; build notebook.**
- [ ] **Step 5: Commit:** `feat: stats module (Clopper-Pearson, Holm, exact stratified test, Kaplan-Meier, log-rank) and review tables`.

### Task 7: Screen audit at scale, alpha sweep and monotonicity (`python3 -m piezo_synth.screenaudit`)

M5a-c and question 8.

**Files:**
- Modify: `piezo_synth/screen.py`: `screen(..., vstore: Optional[float] = None)`; `build_screen_netlist(c, cond, title="", vstore=None)`.
- Create: `piezo_synth/screenaudit.py`
- Test: `tests/test_screenaudit.py`

**Interfaces:**
- Consumes:
  - `speccheck._size(c, sim, budget, seed, label)` for full sizing;
  - `stats.clopper_pearson` (Task 6).
- Produces:
  - `rejected_structures(roots: List[Path]) -> List[dict]`: joins `proposals.csv` rows with `status == "screen_failed"` to the `proposal` events in `events.jsonl` (same round and k) and returns dicts with keys `run`, `spec`, `name`, `circuit` and `worst_ratio`;
  - `audit(items, sim, budget=96, seed=1) -> List[dict]`: for each item, the screen at 1.8 V and at 2.4 V (monotonicity), full sizing on the search conditions, and `met`;
  - `alpha_sweep(items, alphas=(0.25, 0.5, 0.75, 1.0)) -> List[dict]`: rejected count and false rejections among the audited items;
  - CLI `--roots runs/bench2,runs/bench3 --n 30 --seed 1 --out runs/audit3 [--fake]`, which writes `audit.json` and `audit.md`, with the false-rejection rate and its CI.

- [ ] **Step 1: Failing tests.**
  - `test_rejected_structures_join`: on a fake run made with `screen` on and a fake LLM that proposes a screen-failing bridge clamp (as in `test_search.py`), the function returns at least one item with a parseable `circuit` and `worst_ratio` < 0.5.
  - `test_no_rejections_is_not_an_error`: a run folder without `screen_failed` rows gives `[]`, and the CLI prints "no screen-rejected structures" (Review Focus 5).
  - `test_screen_vstore_override`: `build_screen_netlist(c, cond, vstore=2.4)` contains `Vst vsn 0 2.4`.
  - `test_alpha_sweep_counts`: synthetic items with ratios `[0.1, 0.3, 0.6, 0.9]` and `met = [False, True, False, False]`. At alpha 0.5: rejected 2, false rejections 1. At alpha 1.0: rejected 4, false rejections 1.
  - `test_fake_audit_cli`: `--fake --n 2` writes `audit.json` with 2 entries.
- [ ] **Step 2: Run and confirm they fail.**
- [ ] **Step 3: Implement.** Sample with `random.Random(seed).sample` over items deduplicated by `topology_hash`.
- [ ] **Step 4: Tests pass; full suite; build notebook.**
- [ ] **Step 5: Commit:** `feat: screen audit at scale with alpha sweep and 1.8/2.4 V monotonicity check`.

### Task 8: Reproducibility dump (`python3 tools/dump_repro.py`)

Minor 4 and question 10.

**Files:**
- Create: `tools/dump_repro.py`
- Test: `tests/test_dump_repro.py`

**Interfaces:**
- Produces: `dump(roots: List[Path], out: Path) -> List[Path]`. It writes:
  - `prompts/<spec>-<prompt>.txt`: the first system message found in `llm/iter-01-1.json` of a run with that spec and prompt version;
  - `models.lib` (`MODELS_TEXT`);
  - `settings.json`: SIM, SCREEN, TOLERANCES, CONTROLLERS, `CAMPAIGN_BASE`, the `GemmaClient` model id, and max_tokens and temperature for think on and off;
  - `README.md`, listing the files.

- [ ] **Step 1: Failing test.** `test_dump_from_fake_runs`: two fake runs (`--spec P1` and `--spec P2`) give `prompts/P1-neutral-2.txt` and `prompts/P2-neutral-2.txt`; each starts with "You are an expert"; `settings.json` has keys `SIM`, `SCREEN`, `TOLERANCES` and `llm`.
- [ ] **Step 2: Run and confirm it fails.**
- [ ] **Step 3: Implement.** The CLI defaults to `--roots runs/bench2,runs/bench3 --out paper/supplement`.
- [ ] **Step 4: Tests pass; full suite.**
- [ ] **Step 5: Commit:** `feat: reproducibility dump (prompts as sent, device models, settings)`.

### Task 9: Wire bench3 into the campaign tools and the sync notebook

**Files:**
- Modify: `piezo_synth/spec.py`: new spec `P6`, defined in Step 3.
- Modify: `piezo_synth/experiments.py`: `BENCH3_ARMS`, `BENCH3_ABLATION`, `bench3_jobs() -> List[Tuple[str, str]]` (job name, command).
- Modify: `tools/panda_campaign.py` (`--bench3`), `tools/build_sync_notebook.py` (tasks `"bench3"`, `"audit3"`, `"longH4"`, `"mc200"`).
- Test: `tests/test_experiments.py`, `tests/test_panda_submit.py`, `tests/test_notebook.py`, `tests/test_specs.py`

**Interfaces:**
- Produces:
  - `BENCH3_ARMS = {"full": 10, "hinted": 10, "oneshot": 10, "template": 10, "random": 10}`, over specs P1-P6, into `runs/bench3/<spec>/<arm>/seed<n>`;
  - `BENCH3_ABLATION = {"specs": ["P2", "P4", "P5"], "arms": ["full", "no_screen", "no_diag", "sync_sizing"], "seeds": range(11, 31)}`. Seeds 11-30 give 20 seeds; seeds 1-10 of `full` are shared with the main arms.
  - The controller arm is `full` with `--controller uvlo` on P1 and P4, 10 seeds, into `runs/bench3/<spec>/full_uvlo/`.

- [ ] **Step 1: Failing tests.**
  - `bench3_jobs()`: one job per spec for the main arms, and one per ablation spec; every command has no single quote; `full_uvlo` commands contain `--controller uvlo`; the total number of runs is 6×50 + 3×4×20 + 2×10 = 560.
  - Two specs with `--specs P6` validate (`test_specs.py`): conditions S1-S6 and H1-H4, a non-empty `hardness`.
  - The sync notebook's TASK contains `"bench3"`, `"audit3"`, `"longH4"` and `"mc200"`.
- [ ] **Step 2: Run and confirm they fail.**
- [ ] **Step 3: Implement.**
  - **P6** is a dev-independent spec, never used for prompt work: a 2.5-3.6 V supply at 60 Hz with Cp 47 nF and loads 470 kΩ-4.7 MΩ, built with the `_c` and `_criteria` helpers.
  - `"longH4"`: for every selected design in `runs/bench3`, run `reproduce --conditions H4 --tstop 3`.
  - `"mc200"`: the best design per spec, `reproduce --mc 200 --conditions S1..S6,H1..H4`.
- [ ] **Step 4: Tests pass; full suite; both notebooks rebuilt.**
- [ ] **Step 5: Commit:** `feat: bench3 (6 specs, 5 main arms, ablations on P2/P4/P5, uvlo arm) and post-hoc notebook tasks`.

---

## Self-review notes

- **Coverage.** Every Phase-1 row of the roadmap maps to a task:
  - M1b → Task 2;
  - M2b → Task 1;
  - M2d → Task 2;
  - M3 → Task 3 and Task 6;
  - M4a → Task 4;
  - M5a-c → Task 7;
  - M6a, M6c → Task 5 and Task 6;
  - M7 → Task 6 and Task 9 (P6, balanced seeds);
  - minor 4 → Task 8;
  - minor 5 → Task 5 (`--maxstep`);
  - questions 1, 3, 6, 8, 10 → Tasks 4, 1, 5, 7, 8.
- **Not in this phase:** M2a needs no code (random already uses the full budget in bench2). M2c, M4b-d and M6b are Phase 4-5. Writing fixes are Phase 3.
- **Open values the implementer must not change silently:**
  - UVLO 1.0 V, delay 2 %, supply scaling (Task 4);
  - tolerances BV ±3 %, IS ×/÷1.5, temperature ±5 °C (Task 5);
  - seeds and arms (Task 9).

  They are the experiment's definition. Change them only with a ledgered ruling.
