# Proposal: a trained open-source core model for piezo interface synthesis

*Draft for discussion, 14 December 2026. It answers the suggestion to follow AnalogGenie: base the work on an
open-source model that we train ourselves, not on an API.*

## 1. Why change course

The current pipeline asks Gemma 4 31B (a general model, served on Panda, never trained on circuits) to propose
circuits inside an evolutionary loop. LTspice, a CMA-ES sizer and a strict audit check every proposal.
Each LTspice evaluation is an arena simulation of a piezoelectric harvester.

- **The pipeline works.** About 5 of the 48 budgeted hours have been used: 91 circuits evaluated, 43 sized,
  27 audited and 9 kept in the archive. Gemma was called 72 times with no errors.
- **The audit catches fakes.** It rejected a false "better than human" result: a single-switch circuit
  scored G = 8.01 only because the switch model lacked its body diode.
- **The circuits are weak.** The best audited circuit reaches G = 2.01. The human SSHI (Yue 2024)
  calibrates to G = 7.19 in the same arena, so the best AI circuit is at about 28% of the human design.
- **Gemma does not learn.** Its weights never change. What it learns from hundreds of simulations survives
  only as a few lines in its prompt, and its proposals stay close to SSHI and boost variants.

The strongest work in the field takes a different approach. It trains or fine-tunes a model on circuit data and
uses the simulator as feedback. The trained model is the contribution, and the results can be reproduced
without any API.

## 2. What AnalogGenie does (Gao, Cao, Yang, Zhang, ICLR 2025, arXiv:2503.00205)

- **Dataset.** 3,350 distinct analog topologies, drawn by hand from textbooks (Razavi, Johns & Martin,
  Gray et al., Allen & Holberg) in 11 classes: op-amps, LDOs, bandgaps, comparators, PLLs, LNAs, PAs, mixers,
  VCOs, power converters and SC samplers. The largest has 54 devices.
- **Representation.** A circuit is a graph whose nodes are **device pins**. The graph is written out as an
  **Eulerian circuit**: one walk that uses every edge once, starting at `VSS`.
  - The vocabulary has 1,029 tokens, one per pin of each numbered device (NM1..25, PM1..25, R, C, L, ...).
  - Walking the graph in different orders gives about 70x more training sequences (3,015 → 227,766), and
    lowers validation loss about 8.5x.
- **Model.** A GPT-style decoder: 6 layers, 6 heads, **11.8M parameters**, maximum length 1,024 tokens.
  The paper names no base checkpoint, so it reads as trained **from scratch** (the paper does not say so in
  those words).
- **Fine-tuning.** RLHF-style fine-tuning (PPO, per later papers) towards a high figure of merit. A genetic
  algorithm sizes each topology, and ngspice simulates it.
- **Results.**
  - Validity: 73.5% after pretraining, 93.2% after fine-tuning.
  - Novelty: about 99%.
  - Op-amp FoM: 36.5, against 10.9 for CktGNN and 1.7 for AnalogCoder.
  - Size: generated circuits reach about 64 devices.
- **Limits.** The sizing loop is sample-inefficient. Validity is judged at default sizing. The paper gives no
  training cost.

## 3. What later work adds

| Work | Core model | Feedback | Lesson for us |
|---|---|---|---|
| AnalogToBi (arXiv:2603.08720, 2026) | 11.3M GPT from scratch, AnalogGenie's data | none in training | **Grammar-guided decoding** gives 97.8% validity without RL; AnalogGenie without its RL step gets 75.6% |
| ARCS (arXiv:2603.29068, 2026) | 6.5M GPT from scratch, topology **and value** tokens (500 log bins) | ngspice reward with **GRPO** | GRPO beats REINFORCE (53.1% vs 43.5% simulation validity); values can be generated, not only topologies |
| EXPLORE (arXiv:2607.13416, MLCAD 2026) | Flan-T5-base (248M), **fine-tuned open LM** | ngspice-guided MCTS at test time | Search at decode time triples success (65% vs 33% sample-and-filter) |
| LaMAGIC2 (arXiv:2506.10235, ICML 2025) | Flan-T5-base fine-tuned | ngspice for evaluation | A compact circuit format makes a small open LM work |
| AnalogFed (arXiv:2507.15104) | AnalogGenie backbone | none | The AnalogGenie model is reusable as a backbone |

Every one of these uses a model with at most a few hundred million parameters, trained on its own data, with
the simulator inside the loop. None treats **piezoelectric energy-harvesting interfaces**. Those circuits are
switched, time-domain designs whose performance depends on *when* switches fire, not only on how the devices are
connected.

## 4. Proposed method

**Keep:** the arena, LTspice, the energy-ledger audit, the human bar (G = 7.19) and the Gemma evolution runs.
The Gemma runs become the **API baseline** in the paper.

**Add: a trained core model.**

1. **Representation.** Use AnalogGenie's pin-level Eulerian sequence, extended for our genomes:
   - Device tokens: switch (with its body diode), diode, inductor, capacitor, resistor, the piezo port
     (`PZP`, `PZN`), the rectifier/storage output.
   - **Control tokens:** each switching phase names its trigger (current zero-crossing, voltage peak, delay),
     its duration, its hysteresis and the switches it closes. Timing decides how well SSHI-class circuits work.
   - **Value tokens:** log-spaced bins, as in ARCS. CMA-ES then refines the values.
   - **Grammar-constrained decoding,** as in AnalogToBi, so that every generated genome passes our parser.
2. **Data.** This is the main risk, because the field has far fewer piezo interfaces than op-amps.
   - (a) Hand-encode the published piezo interfaces: FBR, SSHI, SSHC/flipping-capacitor, SECE, S³BI, SSHI-MR and
     others. Each is labelled with its arena G.
   - (b) Add every genome our runs have already simulated, labelled with G and the audit result.
   - (c) Generate a synthetic corpus: random but grammatical mutations of (a), each simulated in LTspice as
     CPU jobs on Panda, keeping both good and bad circuits.
   - Augment by walking each graph in different orders (about 70x in AnalogGenie).
3. **Core model.** Two options, run side by side:
   - **A.** A small open LM fine-tuned with LoRA. Candidates are Flan-T5-base (248M, as in LaMAGIC2/EXPLORE) and
     a 0.5–1.5B Qwen or Llama model. This is the "old open-source LLM" option.
   - **B.** An AnalogGenie-size decoder (about 12M parameters) trained from scratch. It is a cheap check of
     whether a large pretrained model helps at all.
4. **Training.**
   - Supervised next-token training first.
   - Then **GRPO with the audited arena G as reward**: invalid circuits or circuits that fail the audit get a
     penalty; circuits above the human bar get a bonus. Sizing stays inside the reward through a short CMA-ES run.
5. **Inference.** Sample, then search with the simulator in the loop (MCTS as in EXPLORE, or the existing
   evolution with the trained model replacing Gemma as the operator).
6. **Evaluation.** In the same arena under the same audit, report:
   - validity, novelty and the distribution of G;
   - the best G against the human bar and against the Gemma API baseline;
   - the number of simulations needed to reach a given G.

## 5. Resources and schedule

- **Compute.** One GPU for a few hours per training run: option B fits on any GPU, and option A with LoRA fits
  on a single 24–80 GB card. Using a team GPU needs approval first. LTspice data generation runs as CPU jobs, as
  today.
- **Disk.** Models stay under 5 GB, well within the 42 GB free on `/work`.
- **Schedule (about 5 weeks).**
  - Week 1: tokenizer, grammar and encoder/decoder for our genomes, with unit tests.
  - Week 2: hand-encoded library and synthetic corpus (LTspice jobs).
  - Week 3: supervised training of A and B.
  - Week 4: GRPO with the LTspice reward.
  - Week 5: evaluation against the human bar and the Gemma baseline; write-up.

## 6. Risks

- **Small data.** There may be only tens of real piezo interfaces. The synthetic corpus is grammatical but may
  teach the model our own biases. Mitigation: hold out human designs (for example SECE or S³BI) and test whether
  the model rediscovers them.
- **Expensive reward.** Each reward is one or more LTspice runs (tens of seconds each). GRPO in ARCS used about
  6,000 simulations for 500 steps, which is feasible here as a batch of CPU jobs.
- **The human bar may not be beaten.** SSHI is close to the limit of its family. A reproducible open model that
  reaches it, or rediscovers held-out human designs, is still a publishable result.

## 7. Questions for the meeting

1. Base model: Flan-T5-base (as in LaMAGIC2/EXPLORE), a small Qwen/Llama, or AnalogGenie's own checkpoint?
2. Is a hand-encoded library of published piezo interfaces plus a synthetic LTspice corpus an acceptable
   dataset, or should we collect more designs from the literature first?
3. Does the paper keep the Gemma API runs as the baseline, or drop them?
4. Can we get one GPU on Panda for the training runs?

## References

- Gao et al., AnalogGenie, ICLR 2025 — https://arxiv.org/abs/2503.00205 (code: github.com/xz-group/AnalogGenie)
- Kim et al., AnalogToBi, 2026 — https://arxiv.org/abs/2603.08720
- Pathak, ARCS, 2026 — https://arxiv.org/abs/2603.29068
- Zhou et al., EXPLORE, MLCAD 2026 — https://arxiv.org/abs/2607.13416
- Chang et al., LaMAGIC2, ICML 2025 — https://arxiv.org/abs/2506.10235
- Li et al., AnalogFed — https://arxiv.org/abs/2507.15104
