# Beat-the-Human Evolutionary Search Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** An island-model evolutionary search, driven by Gemma 4 31B (thinking) with analyst and lab-head roles, that co-designs piezo interface topologies and switching programs in a lossy, coupled-piezo LTspice arena and stops only when it beats the calibrated JSSC bias-flip (SSHI) baseline by 10 % under the same hardware budget.

**Architecture:** A new set of flat modules `piezo_synth/evo_*.py` (flat, because `tools/build_notebook.py` embeds only top-level modules) beside the existing pipeline, reusing `sim.Simulator`, `circuit.Component`/`parse_value`, `llm.GemmaClient`, `llm.proposals_from` and `records.RunRecorder`. Arena data are Python constants, not JSON files, for the same reason. The existing P1–P6 pipeline is not changed except for one backwards-compatible argument on `GemmaClient`.

**Tech Stack:** Python 3.11+ standard library and numpy (present locally; checked in Task 5 for the Panda image), LTspice batch (`sim.ltspice_backend`), LiteLLM gateway (OpenAI-compatible).

**Spec:** `docs/superpowers/specs/2026-12-11-beat-human-evolution-design.md` (approved 2026-12-11; V_rect paragraph amended the same day after reading the JSSC 2024 full text: every circuit at its own optimal V_rect).

## Global Constraints

- Tests: `python -m unittest discover -s tests -t .` must stay green; new tests live in `tests/test_evo_*.py` and use fakes (`tests/fakes.py`, `llm.ScriptedLLM`); tests that need LTspice are decorated `@unittest.skipUnless(evo_testing.ltspice_available(), "needs LTspice")`.
- After any change in `piezo_synth/`: `python tools/build_notebook.py` (`tests/test_notebook.py` fails if stale).
- Branch `feat/v2-screen-size-paper`; commit per task; never push without the user asking.
- Panda: search runs only as jobs via `python3 tools/panda_submit.py`, `gpus=0`; one LTspice job at a time; the command may not contain single quotes.
- **No simulation on the user's laptop** (user, 2026-12-11). Every step that runs LTspice or the LLM (integration tests, calibration, dry runs with real simulations, smoke, the real run) runs as a Panda job after the branch is pushed and synced (each push needs the user's OK). On the laptop only: editing, `git`, and the fake-backed unit tests (seconds). LTspice integration tests run on Panda with `python3 tools/panda_submit.py --name evo-itest -- "python3 -m unittest tests.test_evo_netlist tests.test_evo_humans -v"`.
- LLM: base URL `http://litellm.litellm-relay.svc.cluster.local:4000/v1`, model `gemma-4-31b-think` (fallback `gemma-4-31b`), key read from `/work/hpham/.litellm-key`; never print, log or commit the key; scrub it from error text.
- No Claude or paid API in the loop; no fine-tuning; no ideal `SYNC` element in evo genomes.
- Metric: `G = (P_out - P_ctrl) / P_FBR*`; win: `G_AI >= 1.10 * G_human_best`, audit passed, Monte Carlo median above `G_human_best`, AI hardware ≤ baseline hardware (switches, capacitors and total flying capacitance, total inductance, phases).
- Calibration: a human baseline counts only if our rebuild reproduces each stated target within 15 %.
- Audit hard checks: energy balance within 2 %; 10x finer time step changes `G` by < 2 %; two window positions agree within 2 %. Family-bound excess is a warning only.
- Stop rules: 48 h wall clock for the arena, 4 lab-head cycles without archive improvement, or manual stop; state checkpointed every generation; one seed (0).
- Voltage rating: 180-nm BCD, CMOS max 5 V (JSSC 2025, Sec. V). `vrect_range = (0.3, 5.0)` and any circuit whose |V| on any node exceeds 5.0 V in the window is rejected (`ok=False`, error `voltage rating`), human and AI alike.
- Second human circuit (JSSC 2025, Yue and Du, BMRR, single-stage bias-flip with one shared inductor, no FBR): reports FOM 5x to 9.3x over an FBR with near-zero diode drop as flip efficiency goes 60 % to 87.5 % by changing L; PTs S129-H5FR-1803YB (23 nF, 133 Hz) and S128-J1FR-1808YB (116 nF, 120 Hz); the Voc of the 9.3x point is not in the text. It is rebuilt in arena 1 as a human genome (`bmrr`), and its reported 9.3 is shown as context (different operating point), not as the bar.
- Arena 1 numbers (JSSC 2024, Yue et al., full text read 2026-12-11): harvester PEH-S128-H5FR-1107YB, `Cp = 40 nF` (piezo.com listing), resonance used `230 Hz`, `Voc = 2 V` (and 1.5 V), FBR peak `36.9 uW` at `V_MPP ≈ 1 V`, SSHI peaks `124.9 / 192 / 272.5 uW` at `L = 27 / 56 / 120 uH`, flip efficiency `0.82`, system consumption `307 nW`, 180-nm BCD.

## Review Focus

1. The LLM answers with malformed JSON, prose only, a truncated reply (`finish == "length"`) or 40 children: the island records the failure, keeps at most `children_per_call` valid children, and continues; nothing crashes. (Task 8 test `test_engine_survives_bad_replies`.)
2. A child's simulation fails, times out or returns missing measurements: it is recorded as failed with the error, never archived, never counted as a win. (Task 4 test `test_evaluate_marks_failed_sim`.)
3. A circuit draws net energy from the V_rect source (P_out ≤ 0) or makes the ledger close only by counting source energy as harvest: `G <= 0` and not archived. (Task 4 test `test_negative_pout_is_not_harvest`.)
4. The job is killed mid-generation (4 h wall time): a resumed run continues from the last checkpoint without losing or duplicating archive entries, LLM-call logs or the generation counter. (Task 8 test `test_resume_after_kill`.)
5. The gateway returns 429/5xx or a thinking call exceeds the timeout: the client backs off, the island skips that generation, the other islands continue, and three consecutive failures on all islands stop the run with reason `model_unavailable`. (Task 7 test `test_gateway_backoff`, Task 8 test `test_model_unavailable_stops`.)

---

### Task 1: Arena constants and the coupled piezo

**Files:**
- Create: `piezo_synth/evo_arena.py`, `tests/test_evo_arena.py`, `docs/arenas/yue2024_sshi.md` (provenance: every number with its source location: paper section/figure, or piezo.com listing)

**Interfaces:**
- Produces:
  - `@dataclass(frozen=True) class Tech: ron_ohm: float, roff_ohm: float, qg_c: float, vdrive_v: float, p_det_w: float, p_timer_w: float, det_delay_s: float, det_offset_v: float, l_q: float, l_esr_floor: Callable[[float], float]`
  - `@dataclass(frozen=True) class ClassLimits: n_switch: int, n_cap: int, c_flying_f: float, l_total_h: float, n_ind: int, n_phase: int`
  - `@dataclass(frozen=True) class Arena: id: str, cp_f: float, freq_hz: float, voc_v: float, k2: float, qm: float, mass_kg: float, vrect_range: tuple[float, float], tech: Tech, limits: ClassLimits, targets: dict, fit_ranges: dict, family_bound_g: float`
  - `ARENAS: dict[str, Arena]` with key `"yue2024_sshi"`
  - `def arena(name: str) -> Arena`; `def with_tech(a: Arena, **changes) -> Arena` (used by calibration)
  - `@dataclass(frozen=True) class PiezoParams: m: float, k: float, c: float, alpha: float, force_amp: float`
  - `def piezo_params(a: Arena) -> PiezoParams`
  - `def p_fbr_star(a: Arena) -> float` (`f*Cp*Voc^2`, current-source limit; Task 3 checks it by simulation on the coupled model)

- [ ] **Step 1: Write the failing tests**

```python
class ArenaTest(unittest.TestCase):
    def test_yue2024_numbers(self):
        a = evo_arena.arena("yue2024_sshi")
        self.assertEqual((a.cp_f, a.freq_hz, a.voc_v), (40e-9, 230.0, 2.0))
        self.assertEqual(a.limits.l_total_h, 120e-6)
        self.assertEqual(a.targets["p_sshi_w"], {27e-6: 124.9e-6, 56e-6: 192e-6, 120e-6: 272.5e-6})
        self.assertAlmostEqual(a.targets["p_fbr_w"], 36.9e-6)
        self.assertAlmostEqual(a.targets["flip_eff"], 0.82)
        self.assertAlmostEqual(a.targets["p_system_w"], 307e-9)

    def test_fbr_star_matches_paper_fbr(self):
        a = evo_arena.arena("yue2024_sshi")
        self.assertAlmostEqual(evo_arena.p_fbr_star(a), 36.8e-6, delta=0.1e-6)

    def test_piezo_open_circuit_amplitude_is_voc(self):
        a = evo_arena.arena("yue2024_sshi"); p = evo_arena.piezo_params(a)
        w = 2 * math.pi * a.freq_hz
        z = complex(p.c, w * p.m - (p.k + p.alpha**2 / a.cp_f) / w)
        self.assertAlmostEqual(p.alpha * abs(p.force_amp / z) / (w * a.cp_f), a.voc_v, places=6)

    def test_coupling_definition(self):
        a = evo_arena.arena("yue2024_sshi"); p = evo_arena.piezo_params(a)
        self.assertAlmostEqual(p.alpha**2 / (p.k * a.cp_f + p.alpha**2), a.k2, places=9)
        self.assertAlmostEqual(math.sqrt(p.k * p.m) / p.c, a.qm, places=6)
```

- [ ] **Step 2: Run** `python -m unittest tests.test_evo_arena -v`. Expected: FAIL (`ModuleNotFoundError: piezo_synth.evo_arena`).
- [ ] **Step 3: Implement `evo_arena.py`.** Piezo formulas (short-circuit resonance at `freq_hz`, global coupling `k2`): `k = m*(2*pi*f)^2`, `alpha = sqrt(k2*k*Cp/(1-k2))`, `c = sqrt(k*m)/qm`, `force_amp = Voc*w*Cp*|Z_oc|/alpha` with `Z_oc = c + j(w*m - (k + alpha^2/Cp)/w)`. Starting values before calibration (Task 6 may fit them within `fit_ranges`): `mass_kg = 2.0e-3*(384/230)**2` (the listed 2 g bender, tuned from 384 Hz to 230 Hz by its tip mass), `k2 = 0.05` (range 0.01–0.20), `qm = 30` (range 10–100), `vrect_range = (0.3, 5.0)`. Tech defaults (ranges for fitting in brackets): `ron_ohm = 2` [0.5, 10], `roff_ohm = 1e9`, `qg_c = 20e-12` [5e-12, 100e-12], `vdrive_v = 1.8`, `p_det_w = 50e-9` [10e-9, 200e-9], `p_timer_w = 20e-9` [5e-9, 100e-9], `det_delay_s = 200e-9` [50e-9, 1e-6], `det_offset_v = 2e-3`, `l_q = 20` [5, 60], `l_esr_floor = lambda L: 2 + 5e3*L` (the repository's existing floor). Limits for arena 1 = the human SSHI's hardware: `n_switch = 2`, `n_cap = 0`, `c_flying_f = 0`, `l_total_h = 120e-6`, `n_ind = 1`, `n_phase = 2`. `family_bound_g`: lossless SSHI bound at the fitted flip efficiency, computed in Task 6 and stored by `with_tech`; initial `float("inf")`. Write `docs/arenas/yue2024_sshi.md` listing every constant and where it came from; numbers not from the paper are marked "default, fitted in Task 6".
- [ ] **Step 4: Run** the same command. Expected: 4 tests OK.
- [ ] **Step 5: Commit** `git add piezo_synth/evo_arena.py tests/test_evo_arena.py docs/arenas/yue2024_sshi.md && git commit -m "feat(evo): arena 1 constants and coupled piezo model"`

---

### Task 2: Genome with switching program, and validation

**Files:**
- Create: `piezo_synth/evo_genome.py`, `tests/test_evo_genome.py`

**Interfaces:**
- Consumes: `circuit.Component`, `circuit.parse_value`, `circuit.topology_hash`, `evo_arena.ClassLimits`.
- Produces:
  - `@dataclass class Detector: id: str, plus: str, minus: str, edge: str  # "rise" | "fall"; fires when V(plus)-V(minus) crosses 0 (plus the arena offset)`
  - `@dataclass class Phase: id: str, trigger: str  # detector id or "end:<phase id>"; switches: list[str]; dur_kind: str  # "abs" | "lc"; dur: float  # seconds, or a factor of pi*sqrt(L*C); lc: tuple[str, str] | None  # (L id, C id or "Cp")`
  - `@dataclass class Genome: name: str, components: list[Component], detectors: list[Detector], phases: list[Phase], notes: str = ""`
  - `def parse_genome(obj: dict) -> Genome` (raises `circuit.CircuitError` with all problems)
  - `def validate_genome(g: Genome, limits: ClassLimits) -> list[str]`
  - `def hardware(g: Genome) -> dict  # n_switch, n_cap, c_flying_f, l_total_h, n_ind, n_phase`
  - `def genome_hash(g: Genome) -> str  # topology hash + program structure (durations and values ignored)`
  - `def to_dict(g: Genome) -> dict`; `def params(g: Genome) -> list[tuple[str, str, str]]  # (kind, id, field) of sizable numbers`; `def with_params(g: Genome, values: list[float]) -> Genome`
  - JSON schema (what the LLM writes): `{"name", "components": [{"id","type","nodes","value"|"model"}], "detectors": [{"id","plus","minus","edge"}], "phases": [{"id","trigger","switches","dur_kind","dur","lc"}], "notes"}`; component types `R C L D S`; `S` has no `ctrl` field (phases name switches); reserved nodes `0 pzp pzn out`.

- [ ] **Step 1: Write the failing tests**

```python
SSHI = {"name": "p-sshi", "components": [
    {"id": "D1", "type": "D", "nodes": ["pzp", "out"], "model": "DSCH"}, ...full bridge...,
    {"id": "L1", "type": "L", "nodes": ["pzp", "x"], "value": "120u"},
    {"id": "S1", "type": "S", "nodes": ["x", "y"]}, {"id": "S2", "type": "S", "nodes": ["y", "pzn"]}],
  "detectors": [{"id": "Z1", "plus": "pzp", "minus": "pzn", "edge": "rise"}],
  "phases": [{"id": "F1", "trigger": "Z1", "switches": ["S1", "S2"], "dur_kind": "lc", "dur": 0.5, "lc": ["L1", "Cp"]}]}

class GenomeTest(unittest.TestCase):
    def test_parses_sshi(self): g = parse_genome(SSHI); self.assertEqual(hardware(g)["n_switch"], 2)
    def test_rejects_sync(self): ...  # a component of type "SYNC" -> CircuitError mentioning "SYNC"
    def test_rejects_unknown_switch_in_phase(self): ...  # "S9" -> problem names S9
    def test_rejects_hidden_node(self): ...  # detector plus="pzi" (internal piezo source node) -> problem
    def test_limits(self):   # 150 uH > 120 uH cap -> problem mentioning "inductance"
    def test_phase_trigger_cycle(self):  # F1 triggered by end:F2 and F2 by end:F1 with no detector -> problem
    def test_hash_ignores_values(self):  # same structure, L 56u vs 120u, dur 0.4 vs 0.5 -> same hash
    def test_params_round_trip(self):    # with_params(g, [v for v in current values]) == g
```
(The executor writes the full bridge with four `DSCH` diodes `pzp->out, pzn->out, 0->pzp, 0->pzn`; the test asserts on the named problems.)

- [ ] **Step 2: Run** `python -m unittest tests.test_evo_genome -v`. Expected: FAIL (module missing).
- [ ] **Step 3: Implement.** Reuse `circuit.parse_value` for values; reuse `circuit.topology_hash` on the components (switch `ctrl` is empty) and append a sorted signature of detectors and phases with ids canonicalised in first-use order. Allowed detector nodes: reserved nodes plus nodes used by components; never `pzi`, `pzm*` (piezo internals, Task 3 names). Each phase must use ≥ 1 switch; each switch must be used by ≥ 1 phase; triggers must form chains that start at a detector.
- [ ] **Step 4: Run** the same command. Expected: 8 tests OK.
- [ ] **Step 5: Commit** `git commit -m "feat(evo): genome with switching program and class limits"` (add both files).

---

### Task 3: Arena netlist: coupled piezo, losses, detectors, phases, energy ledger

**Files:**
- Create: `piezo_synth/evo_netlist.py`, `piezo_synth/evo_testing.py` (`ltspice_available() -> bool`: local LTspice exe exists or `/opt/ltspice/ltspice_run.py` importable), `tests/test_evo_netlist.py`

**Interfaces:**
- Consumes: `Genome`, `Arena`, `piezo_params`, `netlist.MODELS_TEXT`, `netlist.fmt`.
- Produces:
  - `def build_arena_netlist(g: Genome, a: Arena, vrect: float, n_cycles: int = 60, avg_cycles: int = 10, window_shift: int = 0, fine: bool = False, variation: dict | None = None) -> str`
  - measurement `vmax_abs`: max over the window of |V| at `pzp`, `pzn`, `out` and every internal node (for the 5 V rating)
  - `LEDGER_NAMES = ("e_port", "e_out", "e_sw", "e_lesr", "e_diode", "e_res", "e_cap_delta")`; measurement names `pout` (W), `e_*` (J over the averaging window), `nflip` (switch-on events in the window)
  - Fixed node names: piezo electrical port `pzp`/`pzn`; mechanical internals `pzm1`, `pzm2`, `pzi` (forbidden to genomes); output `out` held at `vrect` by `Vrect` behind `Rsense = 1 Ohm`.

- [ ] **Step 1: Write the failing tests (text-level, no LTspice)**

```python
def test_no_ideal_elements(self):  # netlist has no "SYNC", every S line references model SWA with Ron=tech.ron_ohm
def test_inductor_esr_resistor(self):  # L1 120u -> separate resistor R_L1_esr = max(w_lc*L/Q, 2+5e3*L), w_lc = 1/sqrt(L*Cp)
def test_ledger_meas_lines(self):  # one ".meas tran <name> ..." per LEDGER_NAMES and "pout"; window = last avg_cycles whole periods, shifted back by window_shift periods
def test_fine_mode_tightens(self):  # fine=True: maxstep /10, reltol 1e-4
def test_detector_has_delay_and_offset(self):  # comparator line contains tech.det_delay_s and tech.det_offset_v
```
and integration tests (skipped without LTspice):
```python
def test_fbr_ideal_matches_closed_form(self):  # ideal-diode FBR genome (diode model Ron=1m Vfwd=0) at vrect=Voc/2: pout within 3 % of p_fbr_star(a) with k2 = 0.001
def test_ledger_closes_for_sshi(self):  # SSHI genome at 120u: |e_port - (e_out+e_sw+e_lesr+e_diode+e_res+e_cap_delta)| / e_port < 0.02
def test_phase_duration(self):  # SSHI flip pulse width from the raw file within 2 % of 0.5*pi*sqrt(120u*40n)
```
- [ ] **Step 2: Run** `python -m unittest tests.test_evo_netlist -v`. Expected: FAIL (module missing).
- [ ] **Step 3: Implement.** Mechanical loop as an electrical analogue: `Vf pzm1 0 SINE(0 force_amp f)`, `Lm pzm1 pzm2 m`, `Cm pzm2 pzm3 1/k`, `Rm pzm3 pzi c`, back-EMF `E1 pzi 0 pzp pzn alpha`; electrical side `G1 pzn pzp ... alpha*I(Lm)` (current into `pzp`), `Cp pzp pzn`, bleed 20 MOhm. Switches: `.model SWA SW(Ron=.. Roff=.. Vt=0.5 Vh=-0.1)`. Detector: behavioural comparator `B_<id>` producing 0/1 with offset, passed through `delay(...)` of `det_delay_s`. Phases: one-shot pulses (rising edge of the trigger node starts a pulse of the phase duration, built from behavioural sources with `delay()`); a switch's gate is the OR of its phases. Energy measurements: `INTEG` over the window of `V*I` of the port, `Vrect`, each switch, each ESR resistor, each diode, each resistor; `e_cap_delta` = change of `0.5*C*V^2` summed over capacitors between window ends. The way one-shots are built is the executor's choice; `test_phase_duration` pins its behaviour.
- [ ] **Step 4: Run** `python -m unittest tests.test_evo_netlist -v` on the laptop (expected: 5 OK, 3 skipped), then push (with the user's OK) and run the `evo-itest` Panda job from Global Constraints. Expected in its log: 8 tests OK.
- [ ] **Step 5: Commit** `git commit -m "feat(evo): arena netlist with coupled piezo, losses and energy ledger"`.

---

### Task 4: Evaluation, control cost, V_rect optimum, audit

**Files:**
- Create: `piezo_synth/evo_eval.py`, `tests/test_evo_eval.py`

**Interfaces:**
- Consumes: `build_arena_netlist`, `LEDGER_NAMES`, `sim.Simulator.run(jobs) -> list[SimResult]`, `p_fbr_star`, `hardware`.
- Produces:
  - `def p_ctrl(g: Genome, a: Arena, nflip_per_period: float) -> float` = `len(detectors)*p_det_w + len(phases)*p_timer_w + nflip_per_period*2*qg_c*vdrive_v*freq_hz`
  - `@dataclass class ArenaEval: ok: bool, g_net: float, p_out: float, p_ctrl: float, vrect: float, ledger: dict, error: str = "", n_sims: int = 0`
  - `def evaluate_genome(g: Genome, a: Arena, sim, label: str, vrect: float | None = None, max_sims: int = 8) -> ArenaEval` (golden-section search of `vrect` over `a.vrect_range` unless given; `g_net = (p_out - p_ctrl)/p_fbr_star(a)`; `p_out <= 0` gives `g_net = min(0, ...)`, `ok` stays True)
  - `@dataclass class Audit: passed: bool, balance_err: float, step_err: float, window_err: float, warnings: list[str]`
  - `def audit(g: Genome, a: Arena, sim, ev: ArenaEval, label: str) -> Audit`

- [ ] **Step 1: Write the failing tests** (fake simulator from `tests/fakes.py` returning scripted `meas` dicts)

```python
def test_p_ctrl_formula(self):  # 1 detector, 2 phases, 2 flips/period, arena tech -> exact value
def test_golden_section_finds_peak(self):  # fake pout(v) = -(v-2.3)^2 + 1e-4 -> vrect within 0.05 of 2.3 using <= 8 sims
def test_evaluate_marks_failed_sim(self):  # SimResult(ok=False) -> ok False, error text kept, g_net 0
def test_negative_pout_is_not_harvest(self):  # pout = -5e-6 -> g_net <= 0
def test_voltage_rating(self):  # meas vmax_abs = 5.3 -> ok False, error contains "voltage rating"
def test_audit_balance(self):  # ledger off by 5 % -> passed False; off by 1 % -> True
def test_audit_step_and_window(self):  # fine run G differs 3 % -> fails; window shift differs 1 % -> passes
def test_family_bound_is_warning(self):  # g_net above a.family_bound_g -> passed True, warning text
```
- [ ] **Step 2: Run** `python -m unittest tests.test_evo_eval -v`. Expected: FAIL (module missing).
- [ ] **Step 3: Implement** as specified; `nflip_per_period` = `nflip / avg_cycles`.
- [ ] **Step 4: Run** the same command. Expected: 7 tests OK.
- [ ] **Step 5: Commit** `git commit -m "feat(evo): net gain, control cost, V_rect search and audit"`.

---

### Task 5: CMA-ES sizer

**Files:**
- Create: `piezo_synth/evo_cmaes.py`, `piezo_synth/evo_sizing.py`, `tests/test_evo_cmaes.py`

**Interfaces:**
- Consumes: `params`, `with_params`, `evaluate_genome`.
- Produces:
  - `class CMAES: __init__(self, x0: list[float], sigma0: float, popsize: int = 8, seed: int = 0, bounds: list[tuple[float, float]] | None = None); ask() -> list[list[float]]; tell(xs: list[list[float]], fs: list[float]) -> None  # minimise; stop() -> str | None  # "tolx" | "tolfun" | "maxiter"`
  - `def size_genome(g: Genome, a: Arena, sim, budget: int, seed: int, label: str) -> tuple[Genome, ArenaEval, int]` (IPOP: restart with doubled popsize when `stop()` fires and budget remains; warm start from the genome's values; log-space for R, C, L and durations, linear for nothing else; each ask is evaluated in one `sim.run` batch; returns best genome, its evaluation, evaluations used)

- [ ] **Step 1: Write the failing tests**

```python
def test_sphere(self):  # dim 5, x0=[3]*5, sigma 1 -> f < 1e-10 within 2000 evaluations
def test_rotated_ellipsoid(self):  # dim 6, condition 1e4, random rotation (seed 1) -> f < 1e-8 within 4000 evaluations
def test_bounds_respected(self):  # every asked point inside bounds
def test_size_genome_uses_budget(self):  # fake evaluate with optimum at L=80u, dur=0.45 -> found within 5 %, evaluations <= budget
```
- [ ] **Step 2: Run** `python -m unittest tests.test_evo_cmaes -v`. Expected: FAIL.
- [ ] **Step 3: Implement** standard (mu/mu_w, lambda)-CMA-ES (Hansen 2016 tutorial defaults) with numpy; check numpy exists in the Panda `ltspice-cpu` image by adding `python3 -c "import numpy"` to the Task 9 smoke job; if missing, the executor rules on a pure-Python fallback and records it in the ledger.
- [ ] **Step 4: Run** the same command. Expected: 4 tests OK.
- [ ] **Step 5: Commit** `git commit -m "feat(evo): CMA-ES sizer with IPOP restarts"`.

---

### Task 6: Human baselines and calibration (gate)

**Files:**
- Create: `piezo_synth/evo_humans.py`, `tests/test_evo_humans.py`; Modify: `docs/arenas/yue2024_sshi.md` (calibration result table)

**Interfaces:**
- Consumes: Tasks 1–5.
- Produces:
  - `def bmrr(a: Arena, l_h: float) -> Genome` (JSSC 2025 single-stage structure: the inductor both flips the piezo and transfers charge to `out`, no bridge; built from the paper's Sec. III description; its own hardware counts become a second `ClassLimits` entry `limits_bmrr`)
  - `def fbr(a: Arena) -> Genome` (passive FBR, `DSCH`), `def sshi(a: Arena, l_h: float) -> Genome` (parallel SSHI as in the paper's Fig. 5: bridge, inductor through two switches across the piezo, flip at each zero crossing of the rectifier current, detected at the bridge as a real circuit would)
  - `def calibration_errors(a: Arena, sim) -> dict  # target name -> relative error`, `def calibrate(a: Arena, sim, budget: int = 300) -> tuple[Arena, dict]` (CMA-ES over `a.fit_ranges` minimising the sum of squared relative errors of: FBR peak 36.9 uW, SSHI peaks at 27/56/120 uH, flip efficiency 0.82)
  - `def human_bar(a: Arena, sim, budget: int, seed: int) -> dict  # {"g_paper": 7.40, "g_rebuilt": .., "g_resized": .., "genome": ..}` — `g_resized` is `size_genome` on `sshi(a, 120e-6)` with the same budget AI structures get; the bar is `max` over calibrated human circuits of `g_resized`.
  - `def calibrated_arena(name: str, out_dir: Path) -> Arena` (loads `calibration.json` from the run folder if present)

- [ ] **Step 1: Write the failing tests** (fakes): genomes validate within arena limits; `calibration_errors` returns 5 keys with correct relative errors for scripted powers; `human_bar` takes the max over circuits; `g_paper == 272.5/36.8` within 0.5 %.
- [ ] **Step 2: Run** `python -m unittest tests.test_evo_humans -v`. Expected: FAIL.
- [ ] **Step 3: Implement.**
- [ ] **Step 4: Run** tests (expected OK), then the real calibration as a Panda job: `python3 tools/panda_submit.py --name evo-cal -- "python3 -u -m piezo_synth.evo_calibrate --arena yue2024_sshi --out runs/evo/cal"` (a 20-line `__main__` in `piezo_synth/evo_calibrate.py` that calls `calibrate` and `human_bar` and writes `calibration.json`). Expected: every target within 15 %. **If any target misses 15 % after the budget, stop and report to the user** (spec: a baseline that cannot be calibrated is dropped; with one arena this ends the run).
- [ ] **Step 5: Commit** code, tests and the calibration table: `git commit -m "feat(evo): human SSHI/FBR baselines and arena calibration"`.

---

### Task 7: Gateway client and the LLM roles

**Files:**
- Modify: `piezo_synth/llm.py` (`GemmaClient.__init__` gains `api_key_file: Optional[str] = None`; adds `LITELLM_URL`, `LITELLM_MODEL = "gemma-4-31b-think"`)
- Create: `piezo_synth/evo_prompts.py`, `tests/test_evo_prompts.py`; Modify: `tests/test_llm.py`

**Interfaces:**
- Produces:
  - `GemmaClient(url=LITELLM_URL, model=LITELLM_MODEL, api_key_file=...)` sends `Authorization: Bearer <key>`; existing calls without the argument behave as before.
  - `OPERATORS = ("mutate", "crossover", "invent", "repair", "refine_timing")`
  - `def operator_messages(op: str, a: Arena, parents: list[dict], directive: str, n_children: int, history: list[dict]) -> list[dict]`
  - `def analyst_messages(a: Arena, entries: list[dict], human: dict) -> list[dict]`
  - `def labhead_messages(a: Arena, archive_top: list[dict], human: dict, notebook: list[str], n_islands: int) -> list[dict]`
  - `def parse_children(text: str) -> list[dict]` (uses `llm.proposals_from`, accepts `{"children": [...]}`), `def parse_directions(text: str) -> list[dict]  # {"hypothesis","mechanism","try","falsify"}`

- [ ] **Step 1: Write the failing tests**
```python
def test_bearer_header_and_key_scrubbed(self):  # fake post captures headers; key from a temp file; a 401 error text containing the key is returned without it
def test_gateway_backoff(self):  # 429, 503, then 200 -> one reply, sleeps [b, 2b]
def test_operator_prompt_has_limits_and_schema(self):  # contains "120 uH", "2 switches", the JSON schema keys, the human G 7.40 and the target 1.10x
def test_prompts_forbid_named_baselines(self):  # labhead text instructs not to name published circuits as the thing to build
def test_labhead_includes_notebook(self):  # every notebook line appears
def test_parse_children_fenced(self):  # ```json {"children":[...]} ``` -> list of dicts
```
- [ ] **Step 2: Run** `python -m unittest tests.test_evo_prompts tests.test_llm -v`. Expected: new tests FAIL.
- [ ] **Step 3: Implement.** Prompts give: the arena (piezo, excitation, tech table, class limits), the genome JSON schema with the SSHI example structure **only as a format example labelled as the human baseline**, the parents with their ledgers and diagnoses, the directive, and "return exactly N children". Thinking on, `max_tokens` 32768, no token saving.
- [ ] **Step 4: Run** the same command. Expected: OK.
- [ ] **Step 5: Commit** `git commit -m "feat(evo): LiteLLM auth and operator/analyst/lab-head prompts"`.

---

### Task 8: Archive and island engine

**Files:**
- Create: `piezo_synth/evo_archive.py`, `piezo_synth/evo_engine.py`, `tests/test_evo_engine.py`

**Interfaces:**
- Consumes: everything above; `records.RunRecorder` (log, event, llm_exchange, write_json, progress).
- Produces:
  - `class Archive: add(entry: dict) -> bool; best() -> dict | None; top(k: int) -> list[dict]; pareto() -> list[dict]; to_json() -> dict; from_json(d) -> Archive` — cell key `(l_bin, sw_bin, phase_bin)` with `l_bin = floor(log2(l_total/1uH))`, entry = `{"genome", "g_net", "hardware", "audit", "mc", "island", "gen", "hash"}`; only audited entries with `g_net > 0` enter.
  - `@dataclass class EvoConfig: n_islands=8, children_per_call=4, g_lab=5, size_budget=200, wall_s=48*3600, stagnation_cycles=4, llm_concurrency=4, mc_samples=16, win_margin=1.10, seed=0`
  - `class Engine: __init__(self, cfg: EvoConfig, arena: Arena, llm, sim, rec, human: dict); run() -> dict  # {"stop_reason", "best", "win", "generations"}`
  - Checkpoint `state.json` (archive, islands, notebook, operator stats, generation, human bar) written atomically after every generation; `Engine.resume(out_dir)` restores it.
  - Win event `rec.event("win", ...)` when `g_net >= win_margin*human["bar"]`, audit passed, MC median ≥ bar, `hardware ≤ arena.limits`; the run continues after a win.

- [ ] **Step 1: Write the failing tests** (ScriptedLLM + fake sim)
```python
def test_one_generation_fills_archive(self)
def test_labhead_every_g_lab(self)          # with g_lab=2 and 4 generations: 2 lab-head calls, directions reach islands
def test_engine_survives_bad_replies(self)  # prose, broken JSON, finish=length, 40 children -> no crash, <= children_per_call kept
def test_resume_after_kill(self)            # stop after gen 2, new Engine.resume -> gen 3 next, archive size unchanged, no duplicate hashes
def test_stagnation_stop(self)              # no improvement for 4 lab cycles -> stop_reason "stagnation"
def test_model_unavailable_stops(self)      # all calls error 3 times in a row -> stop_reason "model_unavailable"
def test_win_recorded_and_run_continues(self)
def test_hardware_over_budget_not_a_win(self)  # higher G with 3 switches -> archived for Pareto, no win event
```
- [ ] **Step 2: Run** `python -m unittest tests.test_evo_engine -v`. Expected: FAIL.
- [ ] **Step 3: Implement.** Each generation: every island picks parents (tournament from island + archive), picks an operator (probability ∝ 1 + recent archive entries it produced), calls the LLM (thread pool of `llm_concurrency`), validates children, evaluates (`evaluate_genome` screen at a physics-preset V_rect), sizes survivors with `size_genome`, audits archive candidates, runs robustness only for would-be archive entries (MC of component tolerances as `spec.TOLERANCES` and detector delay ±50 %, plus a sweep: Voc 1.5 V and 2 V, frequency ±5 %; the MC median at Voc 2 V is what the win rule uses); analyst call per island on its best 3; lab head every `g_lab` generations rewrites directives, appends to the notebook, reseeds the most stagnant island.
- [ ] **Step 4: Run** the same command. Expected: 8 tests OK.
- [ ] **Step 5: Commit** `git commit -m "feat(evo): MAP-Elites archive and island engine with lab head"`.

---

### Task 9: CLI, report, notebook, smoke and the real run

**Files:**
- Create: `piezo_synth/evo_run.py`, `piezo_synth/evo_report.py`, `tests/test_evo_run.py`; Modify: `README.md` (section "Beat-the-human search"), regenerate notebooks.

**Interfaces:**
- Produces: `python -m piezo_synth.evo_run --arena yue2024_sshi --out DIR [--fake] [--resume] [--calibrate-only] [--hours 48] [--islands 8] [--llm-url URL] [--llm-model gemma-4-31b-think] [--llm-key /work/hpham/.litellm-key] [--workers 8]`; writes `report.md` (human bar, best G per cell, win table, Pareto CSV `pareto.csv`, `pareto.png` if matplotlib is present, novelty section), `llm_calls.csv` (tokens, seconds per role).
  - `KNOWN_TOPOLOGIES: dict[str, Genome]` in `evo_humans.py` (FBR, parallel SSHI, series SSHI, SECE, voltage doubler) and `def novelty(g: Genome) -> str  # "known:<name>" or "new"` by `genome_hash`; for every win the report shows the novelty verdict and the lab head's one-paragraph mechanism explanation, and states that the user confirms novelty before any paper claim (spec, Novelty check).
  - Pareto: computed from this arena's archive with the human points added (the neutral arena of the spec is deferred with the other arenas).

- [ ] **Step 1: Write the failing tests**: `--fake` run for 2 generations into a temp dir writes `state.json`, `report.md`, `pareto.csv`, `llm_calls.csv`; a missing key file stops before any simulation with a message naming the path (not its content); `--resume` continues; `novelty(sshi(a, 56e-6)) == "known:p-sshi"` and a genome with an extra flying capacitor is `"new"`.
- [ ] **Step 2: Run** `python -m unittest tests.test_evo_run -v`. Expected: FAIL.
- [ ] **Step 3: Implement**, then `python tools/build_notebook.py`.
- [ ] **Step 4: Run the whole suite** `python -m unittest discover -s tests -t .`. Expected: all OK.
- [ ] **Step 5: Commit** `git commit -m "feat(evo): CLI, report and notebook rebuild"`.
- [ ] **Step 6: Fake dry run** (no LTspice, no LLM: fake backends only, a few seconds, allowed on the laptop) `python -m piezo_synth.evo_run --fake --arena yue2024_sshi --out %TEMP%/evo-fake --hours 0.01`. Expected: report.md with a human bar and an archive.
- [ ] **Step 7: Panda smoke job** (after the user has synced the branch to Panda): `python3 tools/panda_submit.py --name evo-smoke --timeout 3600 -- "python3 -u -m piezo_synth.evo_run --arena yue2024_sshi --out runs/evo/smoke --islands 1 --hours 0.5"` (`evo_run` logs `numpy.__version__` at start and exits with a clear message if numpy is missing). Expected: calibration within 15 %, at least one LLM call answered, one generation evaluated, no Wine errors in `runs/evo/smoke/sims/*/*.log`.
- [ ] **Step 8: The real run** `python3 tools/panda_submit.py --name evo-yue --timeout 14400 -- "python3 -u -m piezo_synth.evo_run --arena yue2024_sshi --out runs/evo/yue2024-s0 --resume --hours 48"`, resubmitted with the same command after each 4 h job until a stop rule fires. Report progress from `runs/evo/yue2024-s0/report.md`.
