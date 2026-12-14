# Trained core model, Phase 1: circuit language and dataset — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn every evolution genome into a token sequence and back (AnalogGenie-style pin-level Eulerian walk plus value and switching-program tokens), constrain generation with a grammar, and build a training dataset from the human circuits and the Gemma runs.

**Architecture:** Three new stdlib-only modules. `core_tokens` holds the fixed vocabulary, the encoder (genome → walk + attribute/detector/phase sections), the lenient decoder (sequence → `parse_genome`) and augmentation. `core_grammar` is an incremental prefix checker that a model's sampler will use to mask logits. `core_data` collects genomes from `evo_humans` and run folders, dedupes, splits and writes JSONL plus a CLI. No model, GPU or LTspice in this phase.

**Tech Stack:** Python 3.11 standard library, `unittest`.

**Spec:** `docs/proposals/2026-12-14-trained-core-model.md` (sections 4.1 Representation and 4.2 Data (a)(b); week 1 of section 5).

## Global Constraints

- Standard library only in `piezo_synth/core_*.py` (no numpy, no torch): the modules run in the notebook kernel and in CPU jobs.
- Nothing here calls LTspice or Gemma; tests run on the laptop in seconds (`python -m unittest discover -s tests -t .`).
- The sequence format follows the genome model of `evo_genome.py` (detectors compare two node voltages on an edge; phases close switches for an `abs` or `lc` duration). The proposal's looser wording ("current zero-crossing, voltage peak, delay") is not a second format.
- Value tokens: 128 log-spaced bins per quantity over `LIMITS["R"|"C"|"L"]`, `DUR_LIMITS["abs"|"lc"]`, `HYST_LIMITS`; a decoded value is the bin's log-centre.
- After any change in `piezo_synth/`, run `python tools/build_notebook.py`; `tests/test_notebook.py` must stay green.
- Code, docs and commit messages in English; commits end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`; no push without the user's OK.

## Review Focus

- A genome with components connected to neither the piezo nor the output (an isolated LC loop passes `structure_problems`): `encode` raises `TokenError` naming them; the dataset builder counts it, it does not crash. Test in Task 1 and Task 4.
- Values on or just outside a range edge (`with_params` clamps to the bound; hysteresis between 0 and 0.005 V is legal): bins 0/127, decoded values inside the range, `parse_genome` passes. Test in Task 1.
- Phase chains (`end:` triggers) under shuffled section order: phases are emitted in a topological order, so the grammar accepts them and the chain survives decoding. Test in Task 2.
- Run files as they really are: `Infinity`/`NaN` in `state.json`, error replies with an empty answer, a truncated JSON file, `g_net` of `-inf`. Loaded or skipped and counted, never fatal. Test in Task 4.
- A grammar that rejects something the encoder writes would silently block the model from ever producing it: every augmented sequence of the whole library must be accepted. Test in Task 3.

---

## The sequence format (binding for all tasks)

```
<bos> WALK <attr> (DEV ATTR)* (<det> Zk NET NET (RISE|FALL) [HYST Vnnn])* (<ph> Pk (Zj | END Pj) Sx+ (ABS Vnnn | LC Vnnn Ly (Cz|CP)))* <eos>
```

- **Graph.** Vertices: pin tokens `T<i>.1`, `T<i>.2` (T in R, C, L, D, S; pin 1 = `nodes[0]`: diode anode, switch drain) and net hubs `VSS` (node `0`), `PZP`, `PZN`, `OUT`, `N1..N16` (internal nodes, decoded as `n1..n16`). Edges: one device edge `T<i>.1–T<i>.2` per component, one pin–hub edge per pin, and the two harness edges `PZP–PZN`, `OUT–VSS`.
- **WALK.** Every edge becomes two opposite arcs, so an Eulerian circuit always exists; Hierholzer's algorithm from `VSS` back to `VSS`. Devices are numbered per type, internal nets `N1..`, in order of first appearance in the walk.
- **Attributes.** One pair per R/C/L/D device: `R3 V017` (value bin) or `D2 DACT` (diode model). Switches have none.
- **Detectors** `Z1..Z4` and **phases** `P1..P8` are numbered in emission order; `END Pj` may only name an earlier phase (the encoder emits phases in a topological order).
- **Decoder is lenient:** it reads the walk as a set of undirected edges (order, repeats and numbering gaps are fine) and hands a dict to `parse_genome`. **The grammar is strict** (next free device/net number, no edge that breaks a pin's single net).

Vocabulary, in this fixed order (index 0 is `<pad>`): `<pad> <bos> <eos> <attr> <det> <ph> RISE FALL HYST END ABS LC CP`, hubs `VSS PZP PZN OUT N1..N16`, devices `R1..R16 C1..C16 L1..L16 D1..D16 S1..S16`, pins `R1.1 R1.2 ... S16.2`, values `V000..V127`, models `DSCH DSI DZ33 DACT` (`evo_genome.DIODE_MODELS` order), `Z1..Z4`, `P1..P8`. That is 13 + 20 + 80 + 160 + 128 + 4 + 4 + 8 = 417 tokens.

---

### Task 1: Encoder and decoder

**Files:**
- Create: `piezo_synth/core_tokens.py`
- Test: `tests/test_core_tokens.py`

**Interfaces:**
- Consumes: `evo_genome.Genome, parse_genome, genome_hash, to_dict, param_values, DIODE_MODELS, DUR_LIMITS, HYST_LIMITS`; `spec.LIMITS`; `circuit.CircuitError`; `evo_humans.fbr, sshi, _series_sshi, _sece, _doubler`; `evo_arena.arena`.
- Produces: `VOCAB: List[str]`, `TOKEN_ID: Dict[str, int]`, `N_BINS = 128`, `MAX_DEV = 16`, `MAX_NETS = 16`, `class TokenError(ValueError)` with `.problems: List[str]`, `value_bin(kind: str, v: float) -> int`, `bin_value(kind: str, k: int) -> float` (kind in `R C L abs lc hyst`), `encode(g: Genome, rng: Optional[random.Random] = None) -> List[str]`, `decode(tokens: Sequence[str], name: str = "decoded") -> Genome`, `library() -> Dict[str, Genome]` (the seven human genomes: `human-fbr`, `human-sshi-27u`, `human-sshi-56u`, `human-sshi-120u`, `s-sshi`, `sece`, `doubler`, built with `arena("yue2024_sshi")`).

- [ ] **Step 1: Write the failing tests**

```python
class VocabTest(unittest.TestCase):
    def test_vocab_is_fixed(self):
        self.assertEqual(len(T.VOCAB), 417)
        self.assertEqual(T.VOCAB[0], "<pad>")
        self.assertEqual(len(set(T.VOCAB)), len(T.VOCAB))
        self.assertEqual(T.TOKEN_ID["VSS"], T.VOCAB.index("VSS"))

class BinTest(unittest.TestCase):
    def test_round_trip_within_half_a_bin(self):
        for kind, (lo, hi) in (("R", LIMITS["R"]), ("C", LIMITS["C"]), ("L", LIMITS["L"]),
                               ("abs", DUR_LIMITS["abs"]), ("lc", DUR_LIMITS["lc"]), ("hyst", HYST_LIMITS)):
            tol = (hi / lo) ** (1 / (2 * T.N_BINS)) * (1 + 1e-9)
            for v in (lo, hi, math.sqrt(lo * hi), lo * 1.01):
                w = T.bin_value(kind, T.value_bin(kind, v))
                self.assertTrue(lo <= w <= hi and max(w / v, v / w) <= tol, (kind, v, w))
    def test_edges_and_out_of_range_clamp(self):
        self.assertEqual(T.value_bin("R", 0.5), 0)
        self.assertEqual(T.value_bin("R", 1e9), T.N_BINS - 1)
        self.assertEqual(T.value_bin("hyst", 0.001), 0)   # legal hysteresis below the sizing range

class RoundTripTest(unittest.TestCase):
    def test_library_round_trips(self):
        for name, g in T.library().items():
            toks = T.encode(g)
            self.assertEqual(toks[0], "<bos>"); self.assertEqual(toks[-1], "<eos>")
            self.assertEqual(toks[1], "VSS"); self.assertEqual(toks[toks.index("<attr>") - 1], "VSS")
            self.assertTrue(all(t in T.TOKEN_ID for t in toks))
            g2 = T.decode(toks)
            self.assertEqual(genome_hash(g2), genome_hash(g), name)
            assert_values_close(self, g, g2)   # per type R/C/L and per dur_kind: sorted values within half a bin
    def test_walk_is_an_eulerian_circuit_of_the_doubled_graph(self):
        toks = T.encode(T.library()["human-sshi-120u"])
        walk = toks[1:toks.index("<attr>")]
        arcs = list(zip(walk, walk[1:]))
        self.assertEqual(len(arcs), len(set(arcs)))                 # each arc once
        self.assertEqual({(b, a) for a, b in arcs}, set(arcs))      # each edge in both directions
        self.assertEqual(len(arcs), 2 * (3 * 7 + 2))                # 7 components: 3 edges each, plus 2 harness edges
    def test_hysteresis_and_end_trigger_survive(self):
        g = chain_genome()   # SSHI with Z1 hyst 0.02 V, F1 <- Z1, F2 <- end:F1 (abs 2e-6 s)
        g2 = T.decode(T.encode(g))
        self.assertEqual(genome_hash(g2), genome_hash(g))
        self.assertEqual(g2.phases[1].trigger, "end:" + g2.phases[0].id)

class EncodeErrorTest(unittest.TestCase):
    def test_isolated_loop_is_named(self):
        g = parse_genome(sshi_dict_plus([{"id": "La", "type": "L", "nodes": ["q", "r"], "value": 1e-4},
                                         {"id": "Ca", "type": "C", "nodes": ["q", "r"], "value": 1e-9}]))
        with self.assertRaises(T.TokenError) as cm:
            T.encode(g)
        self.assertIn("La", " ".join(cm.exception.problems))

class DecodeErrorTest(unittest.TestCase):
    def test_problems_are_listed_not_raised_one_by_one(self):
        with self.assertRaises(T.TokenError) as cm:
            T.decode(["<bos>", "VSS", "R1.1", "PZP", "R1.1", "OUT", "<attr>", "R1", "DACT", "XYZ", "<eos>"])
        p = " ".join(cm.exception.problems)
        for needle in ("XYZ", "R1.1", "two nets", "DACT"):
            self.assertIn(needle, p)
    def test_parse_problems_come_back_as_token_errors(self):
        toks = T.encode(T.library()["human-sshi-120u"])
        cut = toks[:toks.index("<ph>")] + ["<eos>"]          # switches no phase closes
        with self.assertRaises(T.TokenError) as cm:
            T.decode(cut)
        self.assertTrue(any("not closed by any phase" in p for p in cm.exception.problems))
```

`chain_genome`, `sshi_dict_plus` and `assert_values_close` are small helpers in the test file.

- [ ] **Step 2: Run them and watch them fail**

Run: `python -m unittest tests.test_core_tokens -v`
Expected: ERROR, `ModuleNotFoundError: No module named 'piezo_synth.core_tokens'`

- [ ] **Step 3: Implement `core_tokens.py`**

The module docstring states the sequence format above. Implementation notes:
- `value_bin`: `k = floor((ln v − ln lo) / (ln hi − ln lo) · N_BINS)` clamped to `[0, N_BINS−1]` after clamping `v` into `[lo, hi]`; `bin_value(k) = lo · (hi/lo)^((k+0.5)/N_BINS)`.
- `encode`: build the graph with provisional keys (component index, node name), check reachability from `VSS` (unreached components → `TokenError` naming their ids), run iterative Hierholzer on the doubled arcs (neighbour order sorted when `rng is None`, shuffled by `rng` otherwise), then rename devices and internal nets by first appearance. Detectors keep genome order (shuffled with `rng`); phases go in a topological order of their `end:` dependencies (genome order as the tie-break; random tie-break with `rng`); attribute pairs in device-number order (shuffled with `rng`).
- `decode`: collect every problem before raising (unknown tokens, a pin on two nets, a pin with no net, a pin–pin edge between devices, a hub–hub edge other than the harness, an attribute of the wrong kind, missing attributes, malformed detector/phase records); then `parse_genome`, re-raising its `CircuitError.problems` as `TokenError`.
- `library()`: wraps the `evo_humans` builders; no simulation.

- [ ] **Step 4: Run the tests and see them pass**

Run: `python -m unittest tests.test_core_tokens -v`
Expected: all OK.

- [ ] **Step 5: Commit**

```bash
git add piezo_synth/core_tokens.py tests/test_core_tokens.py
git commit -m "feat(core): genome <-> pin-level Eulerian token sequence"
```

### Task 2: Augmentation

**Files:**
- Modify: `piezo_synth/core_tokens.py`
- Test: `tests/test_core_tokens.py`

**Interfaces:**
- Consumes: `encode(g, rng)` from Task 1.
- Produces: `augment(g: Genome, n: int, seed: int) -> List[List[str]]`: the canonical sequence first, then distinct random variants, at most `n` in all; stops after `20 * n` draws, so a tiny circuit may return fewer.

- [ ] **Step 1: Write the failing tests**

```python
class AugmentTest(unittest.TestCase):
    def test_variants_are_distinct_and_decode_to_the_same_structure(self):
        g = T.library()["human-sshi-120u"]
        seqs = T.augment(g, 32, seed=0)
        self.assertEqual(seqs[0], T.encode(g))
        self.assertGreaterEqual(len(seqs), 16)
        self.assertEqual(len({tuple(s) for s in seqs}), len(seqs))
        for s in seqs:
            self.assertEqual(genome_hash(T.decode(s)), genome_hash(g))
    def test_same_seed_same_variants(self):
        g = T.library()["sece"]
        self.assertEqual(T.augment(g, 8, seed=3), T.augment(g, 8, seed=3))
    def test_end_triggers_always_follow_their_phase(self):
        for s in T.augment(chain_genome(), 24, seed=1):
            ph = [i for i, t in enumerate(s) if t == "<ph>"]
            pid = {s[i + 1]: i for i in ph}
            for i in ph:
                if s[i + 2] == "END":
                    self.assertLess(pid[s[i + 3]], i)
```

- [ ] **Step 2: Run and watch them fail**

Run: `python -m unittest tests.test_core_tokens.AugmentTest -v`
Expected: ERROR, `AttributeError: module 'piezo_synth.core_tokens' has no attribute 'augment'`

- [ ] **Step 3: Implement `augment`** with `random.Random(seed)` passed to `encode`, deduplicating on `tuple(tokens)`.

- [ ] **Step 4: Run the whole token test file**

Run: `python -m unittest tests.test_core_tokens -v`
Expected: all OK.

- [ ] **Step 5: Commit**

```bash
git add piezo_synth/core_tokens.py tests/test_core_tokens.py
git commit -m "feat(core): augmentation by random Eulerian walks and section order"
```

### Task 3: Grammar for constrained decoding

**Files:**
- Create: `piezo_synth/core_grammar.py`
- Test: `tests/test_core_grammar.py`

**Interfaces:**
- Consumes: `VOCAB`, `MAX_DEV`, `MAX_NETS`, `TokenError`, `decode`, `augment`, `library` from `core_tokens`; `evo_genome.MAX_DETECTORS`, `MAX_PHASES`; `spec.LIMITS["max_components"]`.
- Produces: `class Grammar` with `allowed() -> Set[str]`, `push(tok: str) -> None` (raises `TokenError` if `tok` is not allowed), `done: bool`; `accepts(tokens: Sequence[str]) -> bool`.

Rules (local, prefix-checkable):
- Walk: after `<bos>` only `VSS`. From a pin: its partner pin, plus its net if it has one, else any hub present or the next free `N<k>` (never the partner's net). From a hub: pins on that hub, existing pins without a net (unless the partner sits on this hub), both pins of the next free number of each type while devices < `max_components`, and the harness partner hub.
- `<attr>` only at `VSS`, when every pin has a net, `PZP`, `PZN`, `OUT` each hold a pin, every internal net holds two or more pins, and `OUT` reaches `PZP` through the devices.
- Attributes: each R/C/L/D device exactly once, followed by a `V` token (R/C/L) or a model token (D). `<det>`, `<ph>`, `<eos>` only once all are given.
- `<det>` only if a switch exists and fewer than 4 detectors; the detector's two hubs differ and appeared in the walk; optional `HYST V`.
- `<ph>` only if a detector exists and fewer than 8 phases; trigger is an existing `Z` or `END` + an earlier `P`; switches distinct, at least one; `LC` only if an inductor exists, then an `L` and a `C` or `CP`.
- `<eos>` only when every switch is in a phase and every detector triggers one.

- [ ] **Step 1: Write the failing tests**

```python
class GrammarTest(unittest.TestCase):
    def test_accepts_everything_the_encoder_writes(self):
        for name, g in T.library().items():
            for s in T.augment(g, 24, seed=0):
                self.assertTrue(accepts(s), (name, s))
        for s in T.augment(chain_genome(), 24, seed=0):
            self.assertTrue(accepts(s))
    def test_walk_rules(self):
        gr = Grammar(); gr.push("<bos>")
        self.assertEqual(gr.allowed(), {"VSS"})
        gr.push("VSS")
        a = gr.allowed()
        self.assertIn("R1.1", a); self.assertIn("D1.2", a); self.assertNotIn("R2.1", a)
        self.assertIn("OUT", a); self.assertNotIn("<attr>", a)
        gr.push("D1.2")
        self.assertEqual(gr.allowed(), {"D1.1", "VSS"})
        gr.push("D1.1")
        self.assertNotIn("VSS", gr.allowed())        # both terminals on one node
        self.assertIn("N1", gr.allowed()); self.assertNotIn("N2", gr.allowed())
    def test_sections_need_their_prerequisites(self):
        s = T.encode(T.library()["human-sshi-120u"])
        gr = Grammar()
        for t in s[:s.index("<det>")]:
            gr.push(t)
        self.assertNotIn("<eos>", gr.allowed())       # switches still open
        with self.assertRaises(T.TokenError):
            gr.push("<ph>")                            # no detector yet
    def test_end_trigger_only_names_an_earlier_phase(self):
        s = T.encode(chain_genome())
        i = s.index("<ph>")
        gr = Grammar()
        for t in s[:i + 2]:          # ... <ph> P1
            gr.push(t)
        gr.push("END")
        self.assertEqual(gr.allowed() & {f"P{k}" for k in range(1, 9)}, set())
    def test_random_guided_sequences_always_decode(self):
        rng = random.Random(0)
        finished = 0
        for _ in range(300):
            s = guided_sample(rng, max_len=400)    # test helper, see Step 3 note
            if s and s[-1] == "<eos>":
                finished += 1
                T.decode(s)                         # must not raise
        self.assertGreaterEqual(finished, 30)
```

`guided_sample` (test helper): uniform over `allowed()`, except that `<attr>`, `<eos>`, an already-known net, and the harness partner are taken with probability 0.5 whenever allowed, and new-device pins are dropped once 8 devices exist; returns `None` on an empty `allowed()` or at `max_len`.

- [ ] **Step 2: Run and watch them fail**

Run: `python -m unittest tests.test_core_grammar -v`
Expected: ERROR, `ModuleNotFoundError: No module named 'piezo_synth.core_grammar'`

- [ ] **Step 3: Implement `Grammar`** as a small state machine (section, walk state: pin→net map, nets→pin counts, device counters per type, last token; attribute set; detector and phase tables). `allowed()` is computed from the state; `push` checks membership, then updates.

- [ ] **Step 4: Run and see them pass**

Run: `python -m unittest tests.test_core_grammar tests.test_core_tokens -v`
Expected: all OK. If `finished` is under 30, tune only `guided_sample` (test code), never the grammar rules.

- [ ] **Step 5: Commit**

```bash
git add piezo_synth/core_grammar.py tests/test_core_grammar.py
git commit -m "feat(core): prefix grammar for constrained decoding"
```

### Task 4: Dataset builder

**Files:**
- Create: `piezo_synth/core_data.py`
- Test: `tests/test_core_data.py`
- Modify: `README.md` (new short section "Trained core model: data"), `piezo_synth.ipynb` (rebuilt)

**Interfaces:**
- Consumes: `encode`, `augment`, `library`, `TokenError`, `value_bin`, `VOCAB` from `core_tokens`; `parse_genome`, `genome_hash`, `params`, `param_values`; `evo_prompts.parse_children`; `circuit.CircuitError`.
- Produces: `@dataclass Record(source: str, run: str, name: str, hash: str, key: str, g_net: Optional[float], audit_passed: Optional[bool], genome: dict)`; `human_records() -> List[Record]`; `run_records(run_dir: Path, stats: Counter) -> List[Record]`; `build(run_dirs: Sequence[Path], out: Path, augment_n: int = 32, seed: int = 0, holdout: Sequence[str] = ("sece",), val_mod: int = 10) -> dict`; CLI `python -m piezo_synth.core_data --runs DIR [DIR ...] --out DIR [--augment N] [--seed S] [--holdout NAME ...]`.

Data rules:
- Sources per run folder: `archive.json` entries (`source="archive"`, `g_net`, `audit_passed` from `audit.passed`), `state.json` island `members` (`"island"`) and `failures` (`"failure"`, `g_net=None`), and children parsed from every `llm/*.json` reply answer (`"llm"`, `g_net=None`). Missing files are skipped. Non-finite `g_net` becomes `None`.
- Every genome goes through `parse_genome` (failure → `stats["invalid"]`) and `encode` (failure → `stats["untokenizable"]`); a file that is not JSON → `stats["unreadable"]`.
- `key = hash + ":" + bins of param_values in params() order, sorted per kind`; records with the same key merge, keeping the one with a `g_net` (the highest if several).
- Split by structure hash: `heldout` if the hash belongs to a `--holdout` library name (unknown name → `ValueError` listing the valid ones), else `val` when `int(hash, 16) % val_mod == 0`, else `train`.
- Outputs in `out/`: `genomes.jsonl` (record fields + `split` + canonical `tokens` as one space-joined string), `sequences.jsonl` (`{"key", "split", "tokens"}`, `augment_n` variants per train/val record, none for heldout), `vocab.json`, `stats.json` (counts by source, invalid, untokenizable, unreadable, records and sequences per split, longest sequence).

- [ ] **Step 1: Write the failing tests** (a fake run folder in a `TemporaryDirectory`)

```python
class BuildTest(unittest.TestCase):
    def test_build_from_a_fake_run(self):
        run = fake_run(tmp)   # archive: SSHI-120u (g_net 7.19, audit passed) and an isolated-loop genome;
                              # state.json with Infinity and NaN, one island member (FBR, g_net -Infinity),
                              # one failure with an invalid genome; llm/: a reply with two children
                              # (SSHI-120u again, unlabelled, and an invalid one), an error reply with an
                              # empty answer, and a truncated file
        st = D.build([run], out, augment_n=8, seed=0)
        self.assertEqual(st["invalid"], 2); self.assertEqual(st["untokenizable"], 1); self.assertEqual(st["unreadable"], 1)
        recs = read_jsonl(out / "genomes.jsonl")
        sshi = [r for r in recs if r["hash"] == genome_hash(T.library()["human-sshi-120u"]) and r["g_net"]]
        self.assertEqual(len(sshi), 1); self.assertAlmostEqual(sshi[0]["g_net"], 7.19)
        self.assertTrue(all(r["g_net"] is None or math.isfinite(r["g_net"]) for r in recs))
        held = {r["key"] for r in recs if r["split"] == "heldout"}
        self.assertTrue(held)                                        # sece from the human library
        seqs = read_jsonl(out / "sequences.jsonl")
        self.assertFalse(held & {s["key"] for s in seqs})
        by_key = {r["key"]: r for r in recs}
        for s in seqs:
            self.assertEqual(genome_hash(T.decode(s["tokens"].split())), by_key[s["key"]]["hash"])
        self.assertEqual(json.loads((out / "vocab.json").read_text()), T.VOCAB)
    def test_same_inputs_same_bytes(self):
        ...build twice into two folders; genomes.jsonl and sequences.jsonl are byte-identical
    def test_unknown_holdout_name(self):
        with self.assertRaises(ValueError) as cm:
            D.build([], out, holdout=("s3bi",))
        self.assertIn("sece", str(cm.exception))
    def test_cli(self):
        rc = D.main(["--runs", str(run), "--out", str(out), "--augment", "4"])
        self.assertEqual(rc, 0); self.assertTrue((out / "stats.json").exists())
```

- [ ] **Step 2: Run and watch them fail**

Run: `python -m unittest tests.test_core_data -v`
Expected: ERROR, `ModuleNotFoundError: No module named 'piezo_synth.core_data'`

- [ ] **Step 3: Implement `core_data.py`** as specified above; `main(argv) -> int` prints the stats as one JSON line.

- [ ] **Step 4: Run and see them pass**

Run: `python -m unittest tests.test_core_data -v`
Expected: all OK.

- [ ] **Step 5: README, notebook, full suite**

Add the README section (format in five lines, the CLI, the outputs, the holdout rule). Then run `python tools/build_notebook.py` and `python -m unittest discover -s tests -t .`
Expected: `OK (skipped=5)` or the current skip count, no failures.

- [ ] **Step 6: Commit**

```bash
git add piezo_synth/core_data.py tests/test_core_data.py README.md piezo_synth.ipynb
git commit -m "feat(core): training dataset from the human library and evolution runs"
```

---

**Next plans (not this one):** the hand-encoded library of published interfaces (SSHC/flipping capacitors, S³BI, SSHI-MR, …; each source checked before it enters), the synthetic LTspice corpus as CPU jobs, then the two core models (option B from scratch first, option A with LoRA) once a GPU is approved.
