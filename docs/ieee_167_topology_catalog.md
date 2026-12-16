# IEEE 167-Paper Piezoelectric Energy-Harvesting Topology Catalog

Quantitative PyMuPDF + schematic-level classification of **all 167 IEEE papers** (2002–2026) in the piezoelectric energy-harvesting interface corpus, mapping every paper to its underlying AC–DC power-stage family, primary contribution layer, and hand-encoded genome in `piezo_synth/core_library.py` or `piezo_synth/evo_humans.py`.

## 1. Executive Quantitative Findings

- **Corpus coverage:** **167 / 167 IEEE papers (100.0%)**, spanning **2002–2026** with **6,286 cumulative citations** across JSSC, ISSCC, TPEL, TIE, TCAS-I/II, TVLSI, TUFFC, CICC, ESSCIRC, A-SSCC, and VLSI Circuits.
- **Power-stage concentration vs. control/system innovation:** Out of 167 IEEE papers, **96 papers (57.5%)** reuse an established AC–DC power-stage topology (**84 papers / 50.3%** innovating in CMOS peak/ZCS control, MPPT, self-powered breakers, multi-input time-sharing, or cold start; **12 papers / 7.2%** on electromechanical/impedance modeling or reviews), while **71 papers (42.5%)** introduce or extend distinct power-stage topologies (including conference-to-journal pairs).
- **Top 4 classic families dominate >61% of the literature:** `P-SSHI` (**36** papers, 21.6%), `SECE` (**25** papers, 15.0%), `SSHC/FCR` (**23** papers, 13.8%), and `Rectifier-less-SSHI` (**12** papers, 7.2%) together account for **96 / 167 papers (57.5%)**.
- **Complete genome coverage across all 19 distinct topology families:** Every distinct power-stage family in the 167-paper corpus is now represented by **100% non-isomorphic, LTspice-netlistable genomes** — **28** 417-token Core-GPT-compatible genomes in `core_library.literature()`, **12** v2-DSL champion genomes in `core_library.extended_literature()` (including all 6 circuits formerly in `NOT_WRITTEN`), plus **5** distinct classic baseline structures in `core_tokens.library()`, totalling **45 unique canonical structures**.

## 2. Breakdown by Primary Contribution Layer

| Primary Contribution Layer | Papers | Share (%) | Description |
|---|---:|---:|---|
| `cmos_control_mppt_coldstart` | 84 | 50.3% | Adopts an established power stage (`P-SSHI`, `SECE`, `S-SSHI`, `SSHC`, `FBR`, etc.); contributes CMOS peak/ZCS detectors, FOCV/P&O/DCB MPPT, self-powered breakers, multi-PZT arrays, or cold-start circuits |
| `power_stage_topology` | 71 | 42.5% | Introduces or structurally modifies the AC–DC switched-inductor, switched-capacitor, hybrid LC, or rectifier-less power stage (including ISSCC/ESSCIRC/CICC -> JSSC/TPEL pairs) |
| `system_modeling_review` | 12 | 7.2% | Analytical impedance/delay/loss modeling, transducer electrode/bistable co-design, or tutorial/review papers |
| **Total** | **167** | **100.0%** | **Complete 167-paper IEEE corpus** |

## 3. Breakdown by Power-Stage Topology Family (All 19 Families)

| Power-Stage Family | Papers | Share (%) | Citations | Topo / Ctrl / Sys | Encoded Library Genomes |
|---|---:|---:|---:|---:|---|
| `P-SSHI` | 36 | 21.6% | 2,936 | 5 / 24 / 7 | `human-sshi-120u`, `lit-p-sshi-blocked`, `ext-zcs-p-sshi` |
| `SECE` | 25 | 15.0% | 474 | 1 / 24 / 0 | `sece`, `ext-zcs-sece` |
| `SSHC/FCR` | 23 | 13.8% | 642 | 12 / 8 / 3 | `lit-sshc-1cap`, `lit-sbfr-self-bias`, `lit-dualphase-sc`, `ext-fcr-7phase`, `ext-flying-sc-4cap`, `ext-sshc-4cap`, `ext-sshc-8cap` |
| `Rectifier-less-SSHI` | 12 | 7.2% | 146 | 6 / 6 / 0 | `lit-hybrid-sshi-heavy`, `lit-hybrid-sshi-light`, `lit-bipolar-recless-sshi`, `lit-piling-up-recless` |
| `S-SSHI` | 9 | 5.4% | 320 | 3 / 6 / 0 | `s-sshi`, `lit-split-s-sshi`, `lit-hybrid-sshi-sece` |
| `S3BI/Split-Phase` | 9 | 5.4% | 266 | 7 / 2 / 0 | `lit-s3bi-3step`, `ext-spfcr-split-phase` |
| `OSECE` | 7 | 4.2% | 87 | 3 / 4 / 0 | `lit-osece`, `lit-sice-complete`, `lit-iece-indirect` |
| `Hybrid-SSHI-SC` | 6 | 3.6% | 109 | 6 / 0 / 0 | `lit-sshci-cap-ind` |
| `MSCE/PSCE` | 5 | 3.0% | 360 | 4 / 1 / 0 | `lit-msce-2shot` |
| `Energy-Investing` | 5 | 3.0% | 240 | 3 / 2 / 0 | `lit-energy-investing`, `ext-zcs-energy-investing` |
| `Passive-FBR/Impedance-Match` | 4 | 2.4% | 62 | 0 / 3 / 1 | `human-fbr` |
| `Voltage-Doubler/Multiplier` | 4 | 2.4% | 78 | 4 / 0 / 0 | `doubler`, `lit-greinacher-doubler`, `lit-cockcroft-cw2`, `lit-karthaus-multiplier`, `lit-twomode-doubler-sshi`, `lit-resonant-doubler-sshi` |
| `Multi-step-SSHI` | 4 | 2.4% | 80 | 4 / 0 / 0 | `ext-multistep-bf-5step`, `ext-nstep-sshi-5step` |
| `Sense-and-Set/Track` | 4 | 2.4% | 91 | 3 / 0 / 1 | `ext-sense-and-set`, `ext-sense-and-track` |
| `Biased-SECE` | 4 | 2.4% | 58 | 4 / 0 / 0 | `lit-biased-sece` |
| `DSSH` | 3 | 1.8% | 206 | 2 / 1 / 0 | `lit-dssh` |
| `Active-FBR/NVC` | 3 | 1.8% | 92 | 1 / 2 / 0 | `lit-nvc-active-fbr`, `lit-cp-reset-sor` |
| `BMRR` | 3 | 1.8% | 39 | 2 / 1 / 0 | `lit-bmrr-single-stage` |
| `SAECE` | 1 | 0.6% | 0 | 1 / 0 / 0 | `lit-saece` |

## 4. Encoded Published Genomes (`core_library.py`)

### 4.1 Core 417-Token-Compatible Library (`literature()` — 28 Distinct Topologies)

| Genome Name | `core_hash` | Ind | Cap | Sw | Act D | Pass D | Phases | Primary IEEE Citation(s) |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `lit-sshc-1cap` | `3af8d5ed24ca` | 0 | 1 | 10 | 4 | 0 | 6 | SSHC / 3-phase FCR, one flying capacitor (ISSCC 2017 7870416 eq |
| `lit-dssh` | `98ccc70dd001` | 2 | 2 | 3 | 5 | 0 | 4 | DSSH (TUFFC 2008 4638899 Fig |
| `lit-saece` | `f108cc84215d` | 1 | 1 | 8 | 4 | 0 | 2 | SAECE, maximum-duty accumulation mode (A-SSCC 2025 11349577 Fig |
| `lit-biased-sece` | `5744a142f7f0` | 1 | 1 | 8 | 4 | 0 | 6 | Biased SECE (ISSCC 2025 10904519 Fig |
| `lit-energy-investing` | `2a3b8cce11b4` | 1 | 1 | 3 | 1 | 0 | 3 | Energy-investing harvester (ISSCC 2013 6487645 Fig |
| `lit-hybrid-sshi-heavy` | `b484e574ec94` | 1 | 1 | 4 | 0 | 0 | 2 | Hybrid SSHI (CICC 2023 10121268 Fig |
| `lit-hybrid-sshi-light` | `dff81fbdafd6` | 1 | 1 | 4 | 0 | 0 | 3 | Hybrid SSHI (CICC 2023 10121268 Fig |
| `lit-p-sshi-blocked` | `de40e79bcc4c` | 1 | 0 | 2 | 4 | 2 | 2 | Diode-blocked P-SSHI (TPEL 2015 7084647 Figs |
| `lit-osece` | `f03b633dd2ef` | 1 | 1 | 3 | 4 | 2 | 2 | Single-inductor OSECE (IECON 2015 7392530 Fig |
| `lit-msce-2shot` | `d2232140a4b7` | 1 | 1 | 1 | 5 | 0 | 6 | 2-shot MS-SECE / PSCE (ESSCIRC 2013 6649157 Fig |
| `lit-s3bi-3step` | `c5d8a7027ecb` | 1 | 1 | 10 | 4 | 0 | 6 | Parallel Synchronized Triple Bias-Flip P-S3BF / S3BI (TPEL 2019 8315509 Figs |
| `lit-greinacher-doubler` | `b0673ea5fab6` | 0 | 1 | 0 | 2 | 0 | 0 | Greinacher / Villard AC-coupled voltage-doubler rectifier (JSSC 2010 5357551 Fig |
| `lit-cockcroft-cw2` | `431842b12d4f` | 0 | 3 | 0 | 0 | 4 | 0 | 2-stage Cockcroft-Walton passive voltage-multiplier rectifier for low-Voc piezo cold-start (TCAS-I 2019 8667860; TPEL 2025 10852186 Sec |
| `lit-karthaus-multiplier` | `4e998111735a` | 0 | 2 | 0 | 2 | 0 | 0 | Symmetric full-wave voltage-doubler / charge-pump bridge (JSSC 2010 5357551; IECON 2017 8216241 Fig |
| `lit-nvc-active-fbr` | `d4a2fe9b3dc8` | 0 | 1 | 0 | 5 | 0 | 0 | Two-stage NVC + series active-diode rectifier (JSSC 2012 6227309 Fig |
| `lit-cp-reset-sor` | `250e01a553f5` | 0 | 0 | 2 | 4 | 0 | 2 | Switch-Only Rectifier / automatic Cp-resetting rectifier (JSSC 2010 5357551 Fig |
| `lit-split-s-sshi` | `e1c3653e0fae` | 1 | 1 | 10 | 2 | 0 | 6 | Load-independent Split-S-SSHI (TCAS-I 2026 11272442 Figs |
| `lit-bipolar-recless-sshi` | `941dccbe67f0` | 1 | 1 | 4 | 0 | 2 | 2 | Bipolar rectifier-less S-SSHI, BiReL-SSHI (TPEL 2025 11027470 Figs |
| `lit-piling-up-recless` | `c82a8726f8e2` | 1 | 1 | 3 | 0 | 3 | 3 | Adaptive piling-up rectifier-less SSHI, APReL-SSHI (TPEL 2026 11498470 Figs |
| `lit-sbfr-self-bias` | `4a18ee7a9b01` | 0 | 1 | 6 | 4 | 0 | 6 | Inductorless Self-Bias-Flip / SSHSC with grounded charge-recycle capacitor (JSSC 2023 10087320 Fig |
| `lit-sice-complete` | `4eaa2ac73965` | 1 | 1 | 5 | 1 | 0 | 3 | Single-inductor SICE (TPEL 2023 10238830 Figs |
| `lit-iece-indirect` | `b0bb6dd2c711` | 1 | 2 | 7 | 1 | 0 | 4 | Indirect Electric Charge Extraction, IECE (TPEL 2026 11477099 Figs |
| `lit-twomode-doubler-sshi` | `7b9bf3e83c7e` | 1 | 1 | 2 | 2 | 0 | 2 | Two-mode voltage-doubler + parallel bias-flip rectifier (TPEL 2025 10852186; IECON 2015 7392250) |
| `lit-resonant-doubler-sshi` | `0142448a87f6` | 1 | 3 | 2 | 2 | 0 | 2 | Full-wave voltage-doubling S-SSHI rectifier (IECON 2017 8216241 Fig |
| `lit-dualphase-sc` | `a136db908194` | 0 | 1 | 12 | 4 | 0 | 6 | Dual-Phase Switched-Capacitor rectifier, DPSC (TCAS-II 2026 11511793 Figs |
| `lit-hybrid-sshi-sece` | `161a76a715a8` | 1 | 1 | 5 | 1 | 0 | 3 | Asymmetric S-SSHI + SECE hybrid rectifier (TPEL 2021 9136753 Figs |
| `lit-sshci-cap-ind` | `32ee5b969df8` | 1 | 1 | 10 | 4 | 0 | 6 | Two-step Capacitor-Inductor SSHCI (CICC 2019 8780232 Figs |
| `lit-bmrr-single-stage` | `90518a7db8cc` | 1 | 1 | 9 | 4 | 0 | 4 | Single-stage Bias-Flip MPPT Regulating Rectifier, BMRR (CICC 2024 10528996 Fig |

### 4.2 Extended v2-DSL Champion Library (`extended_literature()` — 12 Distinct Topologies)

| Genome Name | `core_hash` | Ind | Cap | Sw | Phases | v2 DSL Features | Primary IEEE Citation(s) |
|---|---|---:|---:|---:|---:|---|---|
| `ext-fcr-7phase` | `deb5a1dc2005` | 0 | 2 | 20 | 14 | 14 phases, 20 switches | 7-phase Flipping-Capacitor Rectifier, FCR (ISSCC 2017 7870416 Fig |
| `ext-multistep-bf-5step` | `5c9630e3a738` | 1 | 0 | 13 | 18 | 18 phases, until=zcs | 5-step Multi-Step Bias-Flip Rectifier (ESSCIRC 2018 8494272 Fig |
| `ext-nstep-sshi-5step` | `23edfe32e8e0` | 1 | 0 | 14 | 6 | repeat=5 | N-Step Equal-Split SSHI, ES-SSHI with Nflip = 5 and L = 10 uH (ISSCC 2023 10067389 Fig |
| `ext-flying-sc-4cap` | `47a8fbecaa6f` | 0 | 4 | 18 | 18 | 18 phases, 18 switches | 4-cap Input-Output-Flying SC rectifier, IOF-SC (ISSCC 2026 11409317 Figs |
| `ext-sense-and-track` | `1b07be9bb114` | 1 | 0 | 8 | 4 | repeat=4, until=det+zcs | Sense & Track rectifier-less MPPT harvester (ISSCC 2025 10904749 Fig |
| `ext-sense-and-set` | `468482d83a5f` | 1 | 3 | 14 | 4 | repeat=5, until=zcs | Adiabatic Sense-and-Set rectifier, SaS (ISSCC 2019 8662341 Fig |
| `ext-zcs-p-sshi` | `d13e7f846a8c` | 1 | 0 | 2 | 2 | until=zcs | Zero-current-switched P-SSHI (TCAS-I 2017 7778136 Fig |
| `ext-zcs-sece` | `0272b7635dc5` | 1 | 1 | 10 | 4 | until=zcs | Synchronous ZCS SECE (ISSCC 2018 8310228; JSSC 2018 8469085 Fig |
| `ext-zcs-energy-investing` | `4c3fc8896f9d` | 1 | 1 | 4 | 4 | until=zcs | ZCS Energy-Investing harvester (ISSCC 2013 6487645 Figs |
| `ext-sshc-4cap` | `376f4ea708cc` | 0 | 4 | 34 | 18 | 18 phases, 34 switches | SSHC with 4 flying capacitors of Cp each (JSSC 2017 8002575; ISSCC 2018 8310229) |
| `ext-sshc-8cap` | `wl-1832b9f2ebbd` | 0 | 8 | 66 | 34 | 34 phases, 66 switches | SSHC with 8 flying capacitors of Cp each (JSSC 2017 8002575; ISSCC 2018 8310229) |
| `ext-spfcr-split-phase` | `828fd97e2d43` | 0 | 3 | 30 | 22 | 22 phases, 30 switches | Split-Phase Flipping-Capacitor Rectifier, SPFCR (ISSCC 2019 8662323 Fig |

## 5. Complete 167-Paper Classification Table

| # | Article ID | Year | Cites | Power-Stage Family | Contribution Layer | Mapped Genome | Title |
|---:|---|---:|---:|---|---|---|---|
| 1 | `1035141` | 2002 | 0 | `Passive-FBR/Impedance-Match` | `cmos_control_mppt_coldstart` | `human-fbr` | Adaptive piezoelectric energy harvesting circuit for wireless remote power supply |
| 2 | `1189621` | 2003 | 0 | `Passive-FBR/Impedance-Match` | `cmos_control_mppt_coldstart` | `human-fbr` | Optimized piezoelectric energy harvesting circuit using step-down converter in discontinuous conduction mode |
| 3 | `1428041` | 2005 | 947 | `P-SSHI` | `power_stage_topology` | `human-sshi-120u` | Toward energy harvesting using active materials and conversion improvement by nonlinear processing |
| 4 | `4638899` | 2008 | 203 | `DSSH` | `power_stage_topology` | `lit-dssh` | Double synchronized switch harvesting (DSSH): a new energy harvesting scheme for efficient energy extraction |
| 5 | `4776514` | 2009 | 135 | `S-SSHI` | `power_stage_topology` | `s-sshi` | Mechanical Energy Harvester With Ultralow Threshold Rectification Based on SSHI Nonlinear Technique |
| 6 | `4977425` | 2009 | 51 | `P-SSHI` | `power_stage_topology` | `human-sshi-120u` | An efficient piezoelectric energy-harvesting interface circuit using a bias-flip rectifier and shared inductor |
| 7 | `5345740` | 2010 | 79 | `P-SSHI` | `cmos_control_mppt_coldstart` | `human-sshi-120u` | Energy Harvesting From Vibration With Alternate Scavenging Circuitry and Tapered Cantilever Beam |
| 8 | `5357551` | 2010 | 524 | `P-SSHI` | `power_stage_topology` | `human-sshi-120u` | An Efficient Piezoelectric Energy Harvesting Interface Circuit Using a Bias-Flip Rectifier and Shared Inductor |
| 9 | `5417187` | 2010 | 13 | `Hybrid-SSHI-SC` | `power_stage_topology` | `lit-sshci-cap-ind` | Low-cost capacitor voltage inverter for outstanding performance in piezoelectric energy harvesting |
| 10 | `5464259` | 2011 | 61 | `P-SSHI` | `power_stage_topology` | `lit-p-sshi-blocked` | Self-Contained Resonant Rectifier for Piezoelectric Sources Under Variable Mechanical Excitation |
| 11 | `5733252` | 2011 | 3 | `DSSH` | `cmos_control_mppt_coldstart` | `lit-dssh` | Switching loss reduction in nonlinear piezoelectric conversion under pulsed loading |
| 12 | `5744630` | 2011 | 8 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | Design and optimization of an adaptive non-linear piezoelectric energy harvester |
| 13 | `6044984` | 2011 | 11 | `MSCE/PSCE` | `power_stage_topology` | `lit-msce-2shot` | A fully autonomous pulsed synchronous charge extractor for high-voltage piezoelectric harvesters |
| 14 | `5759079` | 2012 | 50 | `P-SSHI` | `system_modeling_review` | `human-sshi-120u` | Switching Delay Effects on Nonlinear Piezoelectric Energy Harvesting Techniques |
| 15 | `6227309` | 2012 | 172 | `MSCE/PSCE` | `power_stage_topology` | `lit-msce-2shot` | A Fully Autonomous Integrated Interface Circuit for Piezoelectric Harvesters |
| 16 | `6487645` | 2013 | 5 | `Energy-Investing` | `power_stage_topology` | `lit-energy-investing` | A single-inductor 0.35µm CMOS energy-investing piezoelectric harvester |
| 17 | `6649157` | 2013 | 8 | `MSCE/PSCE` | `power_stage_topology` | `lit-msce-2shot` | An autonomous piezoelectric energy harvesting IC based on a synchronous multi-shots technique |
| 18 | `6691034` | 2013 | 20 | `S-SSHI` | `cmos_control_mppt_coldstart` | `s-sshi` | A rectifier for piezoelectric energy harvesting system with series Synchronized Switch Harvesting Inductor |
| 19 | `6827231` | 2014 | 121 | `MSCE/PSCE` | `power_stage_topology` | `lit-msce-2shot` | An Autonomous Piezoelectric Energy Harvesting IC Based on a Synchronous Multi-Shot Technique |
| 20 | `6879459` | 2014 | 123 | `Energy-Investing` | `power_stage_topology` | `ext-zcs-energy-investing` | A Single-Inductor 0.35 µm CMOS Energy-Investing Piezoelectric Harvester |
| 21 | `6783749` | 2015 | 49 | `Active-FBR/NVC` | `power_stage_topology` | `lit-cp-reset-sor` | A Self-Powered High-Efficiency Rectifier With Automatic Resetting of Transducer Capacitance in Piezoelectric Energy Harvesting Systems |
| 22 | `7017555` | 2015 | 57 | `P-SSHI` | `system_modeling_review` | `human-sshi-120u` | A Broadband Bistable Piezoelectric Energy Harvester With Nonlinear High-Power Extraction |
| 23 | `7084647` | 2015 | 114 | `P-SSHI` | `power_stage_topology` | `lit-p-sshi-blocked` | A Highly Efficient P-SSHI Rectifier for Piezoelectric Energy Harvesting |
| 24 | `7231291` | 2015 | 17 | `Passive-FBR/Impedance-Match` | `cmos_control_mppt_coldstart` | `human-fbr` | A 2.5-V, 160-μJ-output piezoelectric energy harvester and power management IC for batteryless wireless switch (BWS) applications |
| 25 | `7392250` | 2015 | 30 | `Voltage-Doubler/Multiplier` | `power_stage_topology` | `lit-twomode-doubler-sshi` | MPPT controled piezoelectric energy harvesting circuit using synchronized switch harvesting on inductor |
| 26 | `7392530` | 2015 | 0 | `OSECE` | `cmos_control_mppt_coldstart` | `lit-osece` | Interfacing circuit for two galloping-based piezoelectric energy harveter |
| 27 | `7418059` | 2016 | 38 | `P-SSHI` | `cmos_control_mppt_coldstart` | `human-sshi-120u` | 21.2 A 4µW-to-1mW parallel-SSHI rectifier for piezoelectric energy harvesting of periodic and shock excitations with inductor sharing, cold start-up and up to 681% power extraction improvement |
| 28 | `7539650` | 2016 | 81 | `P-SSHI` | `cmos_control_mppt_coldstart` | `human-sshi-120u` | An Efficient SSHI Interface With Increased Input Range for Piezoelectric Energy Harvesting Under Variable Conditions |
| 29 | `7742379` | 2016 | 134 | `P-SSHI` | `cmos_control_mppt_coldstart` | `human-sshi-120u` | A Parallel-SSHI Rectifier for Piezoelectric Energy Harvesting of Periodic and Shock Excitations |
| 30 | `7844127` | 2016 | 16 | `S-SSHI` | `cmos_control_mppt_coldstart` | `s-sshi` | A series-SSHI-Phi interface circuit for piezoelectric energy harvesting with 163% improvement in extracted power at off-resonance |
| 31 | `7505594` | 2017 | 43 | `Active-FBR/NVC` | `cmos_control_mppt_coldstart` | `human-fbr` | An Efficient Inductorless Dynamically Configured Interface Circuit for Piezoelectric Vibration Energy Harvesting |
| 32 | `7776977` | 2017 | 110 | `P-SSHI` | `cmos_control_mppt_coldstart` | `lit-p-sshi-blocked` | A Novel Self-Power SSHI Circuit for Piezoelectric Energy Harvester |
| 33 | `7778136` | 2017 | 191 | `P-SSHI` | `cmos_control_mppt_coldstart` | `ext-zcs-p-sshi` | A Self-Powered and Optimal SSHI Circuit Integrated With an Active Rectifier for Piezoelectric Energy Harvesting |
| 34 | `7870416` | 2017 | 13 | `SSHC/FCR` | `power_stage_topology` | `ext-fcr-7phase` | 22.2 A 1.7mm2 inductorless fully integrated flipping-capacitor rectifier (FCR) for piezoelectric energy harvesting with 483% power-extraction enhancement |
| 35 | `8002575` | 2017 | 177 | `SSHC/FCR` | `power_stage_topology` | `ext-sshc-8cap` | An Inductorless Bias-Flip Rectifier for Piezoelectric Energy Harvesting |
| 36 | `8057981` | 2017 | 116 | `SSHC/FCR` | `power_stage_topology` | `ext-fcr-7phase` | Fully Integrated Inductor-Less Flipping-Capacitor Rectifier for Piezoelectric Energy Harvesting |
| 37 | `8094540` | 2017 | 14 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | A piezoelectric energy harvester interface circuit with adaptive conjugate impedance matching, self-startup and 71% broader bandwidth |
| 38 | `8094541` | 2017 | 0 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | A 2.4μW input power electronic interface circuit for piezoelectric MEMS harvesters |
| 39 | `8216241` | 2017 | 1 | `Voltage-Doubler/Multiplier` | `power_stage_topology` | `lit-resonant-doubler-sshi` | Piezoelectric energy harvesting circuit using full-wave voltage doubling rectifier type series-synchronized switch harvesting on inductor |
| 40 | `8216442` | 2017 | 8 | `S3BI/Split-Phase` | `power_stage_topology` | `lit-s3bi-3step` | Parallel synchronized septuple bias-flip circuit for piezoelectric energy harvesting enhancement |
| 41 | `8049291` | 2018 | 63 | `OSECE` | `cmos_control_mppt_coldstart` | `lit-osece` | An Efficient Self-Powered Piezoelectric Energy Harvesting CMOS Interface Circuit Based on Synchronous Charge Extraction Technique |
| 42 | `8270670` | 2018 | 45 | `Passive-FBR/Impedance-Match` | `system_modeling_review` | `human-fbr` | A Passive Design Scheme to Increase the Rectified Power of Piezoelectric Energy Harvesters |
| 43 | `8310227` | 2018 | 34 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | A piezoelectric energy-harvesting interface circuit with fully autonomous conjugate impedance matching, 156% extended bandwidth, and 0.38μW power consumption |
| 44 | `8310228` | 2018 | 38 | `SECE` | `cmos_control_mppt_coldstart` | `ext-zcs-sece` | A 30nA quiescent 80nW-to-14mW power-range shock-optimized SECE-based piezoelectric harvesting interface with 420% harvested-energy improvement |
| 45 | `8310229` | 2018 | 39 | `SSHC/FCR` | `cmos_control_mppt_coldstart` | `ext-sshc-8cap` | A fully integrated split-electrode synchronized-switch-harvesting-on-capacitors (SE-SSHC) rectifier for piezoelectric energy harvesting with between 358% and 821% power-extraction enhancement |
| 46 | `8469085` | 2018 | 66 | `SECE` | `cmos_control_mppt_coldstart` | `ext-zcs-sece` | A Shock-Optimized SECE Integrated Circuit |
| 47 | `8494272` | 2018 | 8 | `Multi-step-SSHI` | `power_stage_topology` | `ext-multistep-bf-5step` | Multi-Step Bias-Flip Rectification for Piezoelectric Energy Harvesting |
| 48 | `8707531` | 2018 | 3 | `SSHC/FCR` | `system_modeling_review` | `lit-sshc-1cap` | Optimization of Capacitor for Piezoelectric Energy Harvesting |
| 49 | `8315073` | 2019 | 50 | `P-SSHI` | `cmos_control_mppt_coldstart` | `human-sshi-120u` | A Cold-Startup SSHI Rectifier for Piezoelectric Energy Harvesters With Increased Open-Circuit Voltage |
| 50 | `8315509` | 2019 | 90 | `S3BI/Split-Phase` | `power_stage_topology` | `lit-s3bi-3step` | Synchronized Triple Bias-Flip Interface Circuit for Piezoelectric Energy Harvesting Enhancement |
| 51 | `8352794` | 2019 | 94 | `SECE` | `power_stage_topology` | `lit-saece` | A Rectifier-Less AC–DC Interface Circuit for Ambient Energy Harvesting From Low-Voltage Piezoelectric Transducer Array |
| 52 | `8375667` | 2019 | 86 | `P-SSHI` | `system_modeling_review` | `lit-p-sshi-blocked` | Switching Delay in Self-Powered Nonlinear Piezoelectric Vibration Energy Harvesting Circuit: Mechanisms, Effects, and Solutions |
| 53 | `8385111` | 2019 | 48 | `MSCE/PSCE` | `cmos_control_mppt_coldstart` | `lit-msce-2shot` | An Adaptable Interface Circuit With Multistage Energy Extraction for Low-Power Piezoelectric Energy Harvesting MEMS |
| 54 | `8642406` | 2019 | 104 | `SSHC/FCR` | `cmos_control_mppt_coldstart` | `ext-sshc-8cap` | A Fully Integrated Split-Electrode SSHC Rectifier for Piezoelectric Energy Harvesting |
| 55 | `8662323` | 2019 | 37 | `S3BI/Split-Phase` | `power_stage_topology` | `ext-spfcr-split-phase` | 27.3 A Piezoelectric Energy-Harvesting Interface Using Split-Phase Flipping-Capacitor Rectifier and Capacitor Reuse Multiple-VCR SC DC-DC Achieving 9.3× Energy-Extraction Improvement |
| 56 | `8662341` | 2019 | 23 | `Sense-and-Set/Track` | `power_stage_topology` | `ext-sense-and-set` | 27.2 An Adiabatic Sense and Set Rectifier for Improved Maximum-Power-Point Tracking in Piezoelectric Harvesting with 541% Energy Extraction Gain |
| 57 | `8667860` | 2019 | 53 | `Energy-Investing` | `cmos_control_mppt_coldstart` | `lit-energy-investing` | Power-Efficient Hybrid Energy Harvesting System for Harnessing Ambient Vibrations |
| 58 | `8741086` | 2019 | 52 | `Multi-step-SSHI` | `power_stage_topology` | `ext-multistep-bf-5step` | Analysis and Design of a Multi-Step Bias-Flip Rectifier for Piezoelectric Energy Harvesting |
| 59 | `8746660` | 2019 | 62 | `P-SSHI` | `cmos_control_mppt_coldstart` | `ext-zcs-p-sshi` | A Self-Powered Piezoelectric Energy Harvesting Circuit With an Optimal Flipping Time SSHI and Maximum Power Point Tracking |
| 60 | `8754252` | 2019 | 3 | `OSECE` | `cmos_control_mppt_coldstart` | `lit-osece` | Extensible piezoelectric energy harvesting circuit based on synchronous electric charge extraction with single inductor |
| 61 | `8754463` | 2019 | 3 | `SSHC/FCR` | `cmos_control_mppt_coldstart` | `lit-sshc-1cap` | A Miniature and High-efficiency Interface Circuit Based on SSHC for Piezoelectric Energy Harvesting |
| 62 | `8778144` | 2019 | 35 | `P-SSHI` | `cmos_control_mppt_coldstart` | `human-sshi-120u` | A Piezoelectric Energy-Harvesting System with Parallel-SSHI Rectifier and Integrated MPPT Achieving 417% Energy-Extraction Improvement and 97% Tracking Efficiency |
| 63 | `8780232` | 2019 | 18 | `Hybrid-SSHI-SC` | `power_stage_topology` | `lit-sshci-cap-ind` | Low-Cost Fully Autonomous Piezoelectric Energy Harvesting Interface Circuit with up to 6.14x Power Capacity Gain |
| 64 | `8870215` | 2019 | 58 | `Sense-and-Set/Track` | `power_stage_topology` | `ext-sense-and-set` | An Efficient Piezoelectric Energy Harvesting Interface Circuit Using a Sense-and-Set Rectifier |
| 65 | `8891681` | 2019 | 75 | `P-SSHI` | `cmos_control_mppt_coldstart` | `human-sshi-120u` | A Piezoelectric Energy-Harvesting System With Parallel-SSHI Rectifier and Integrated Maximum-Power-Point Tracking |
| 66 | `8705391` | 2020 | 38 | `Biased-SECE` | `power_stage_topology` | `lit-biased-sece` | A Self-Adapting Synchronized-Switch Interface Circuit for Piezoelectric Energy Harvesters |
| 67 | `8758463` | 2020 | 31 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | Self-Powered Piezoelectric and Thermoelectric Energy Simultaneous Extraction Interface Circuit Based on Double Stack Resonance |
| 68 | `9042218` | 2020 | 30 | `SSHC/FCR` | `power_stage_topology` | `lit-sbfr-self-bias` | A Fully Integrated Multilevel Synchronized-Switch-Harvesting-on-Capacitors Interface for Generic PEHs |
| 69 | `9089199` | 2020 | 70 | `S3BI/Split-Phase` | `power_stage_topology` | `ext-spfcr-split-phase` | Piezoelectric Energy-Harvesting Interface Using Split-Phase Flipping-Capacitor Rectifier With Capacitor Reuse for Input Power Adaptation |
| 70 | `9162847` | 2020 | 3 | `SSHC/FCR` | `power_stage_topology` | `ext-spfcr-split-phase` | An N-Path Switched-Capacitor Rectifier for Piezoelectric Energy Harvesting Achieving 13.9× Power Extraction Improvement |
| 71 | `9254826` | 2020 | 2 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | A Self-powered SECE IC for Micro-wind Piezoelectric Energy Harvester |
| 72 | `9336133` | 2020 | 0 | `SECE` | `cmos_control_mppt_coldstart` | `ext-zcs-sece` | A 8-channel Rectifier-Free SECE Circuit with 15nA/ch Quescient Current and 580% Efficiency Improvement for Ambient Vibration Energy Harvesting with Broadband MEMS PET Array |
| 73 | `9119850` | 2021 | 33 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | Extensible Multi-Input Synchronous Electronic Charge Extraction Circuit Based on Triple Stack Resonance for Piezoelectric and Thermoelectric Energy Harvesting |
| 74 | `9136753` | 2021 | 57 | `S-SSHI` | `power_stage_topology` | `lit-hybrid-sshi-sece` | A Self-Powered S-SSHI and SECE Hybrid Rectifier for PE Energy Harvesters: Analysis and Experiment |
| 75 | `9138753` | 2021 | 63 | `S-SSHI` | `cmos_control_mppt_coldstart` | `s-sshi` | An Efficient Piezoelectric Energy Harvesting Circuit With Series-SSHI Rectifier and FNOV-MPPT Control Technique |
| 76 | `9187708` | 2021 | 63 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | Multi-Input SECE Based on Buck Structure for Piezoelectric Energy Harvesting |
| 77 | `9264712` | 2021 | 39 | `S3BI/Split-Phase` | `power_stage_topology` | `lit-s3bi-3step` | Series Synchronized Triple Bias-Flip Circuit: Maximizing the Usage of a Single Storage Capacitor for Piezoelectric Energy Harvesting Enhancement |
| 78 | `9316953` | 2021 | 30 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | Self-Powered SSDCI Array Interface for Multiple Piezoelectric Energy Harvesters |
| 79 | `9328599` | 2021 | 41 | `Rectifier-less-SSHI` | `power_stage_topology` | `lit-hybrid-sshi-heavy` | A Self-Powered Rectifier-Less Synchronized Switch Harvesting on Inductor Interface Circuit for Piezoelectric Energy Harvesting |
| 80 | `9343283` | 2021 | 52 | `Hybrid-SSHI-SC` | `power_stage_topology` | `lit-sshci-cap-ind` | A Low-Profile Autonomous Interface Circuit for Piezoelectric Micro-Power Generators |
| 81 | `9422212` | 2021 | 35 | `Rectifier-less-SSHI` | `cmos_control_mppt_coldstart` | `lit-hybrid-sshi-heavy` | A Novel MPPT Technique Based on the Envelope Extraction Implemented With Passive Components for Piezoelectric Energy Harvesting |
| 82 | `9442328` | 2021 | 34 | `Energy-Investing` | `cmos_control_mppt_coldstart` | `lit-saece` | A Bidirectional Energy Conversion Circuit Toward Multifunctional Piezoelectric Energy Harvesting and Vibration Excitation Purposes |
| 83 | `9487209` | 2021 | 2 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | A Self-Sensing Synchronous Electric Charge Extraction (SECE) Solution for Piezoelectric Energy Harvesting Enhancement |
| 84 | `9516398` | 2021 | 1 | `S3BI/Split-Phase` | `cmos_control_mppt_coldstart` | `lit-s3bi-3step` | Charge-biased Synchronized Triple Bias Flip Circuit for Piezoelectric Energy Harvesting |
| 85 | `9546652` | 2022 | 31 | `P-SSHI` | `cmos_control_mppt_coldstart` | `lit-p-sshi-blocked` | A Self-Powered P-SSHI Array Interface for Piezoelectric Energy Harvesters With Arbitrary Phase Difference |
| 86 | `9601194` | 2022 | 39 | `Voltage-Doubler/Multiplier` | `power_stage_topology` | `lit-resonant-doubler-sshi` | Self-Powered Dual-Inductor MI-PSSHI-VDR Interface Circuit for Multi-PZTs Energy Harvesting |
| 87 | `9673118` | 2022 | 34 | `Rectifier-less-SSHI` | `cmos_control_mppt_coldstart` | `lit-hybrid-sshi-heavy` | Self-Powered Single-Inductor Rectifier-Less SSHI Array Interface With the MPPT Technique for Piezoelectric Energy Harvesting |
| 88 | `9733325` | 2022 | 25 | `Energy-Investing` | `power_stage_topology` | `lit-saece` | An Efficient Inductive Rectifier Based Piezo-Energy Harvesting Using Recursive Pre-Charge and Accumulation Operation |
| 89 | `9762748` | 2022 | 12 | `Biased-SECE` | `power_stage_topology` | `lit-biased-sece` | A Multistep Charge Extractions and Voltage Bias-Flip (MCEBF) Interface Circuit for Piezoelectric Energy Harvesting Enhancement |
| 90 | `9772069` | 2022 | 27 | `P-SSHI` | `system_modeling_review` | `human-sshi-120u` | Piezoelectric Energy Harvesters: An Overview on Design Strategies and Topologies |
| 91 | `9807178` | 2022 | 1 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | A Self-powered Extensible SECE Rectifier For Piezoelectric Energy Harvesting |
| 92 | `9829323` | 2022 | 12 | `S3BI/Split-Phase` | `cmos_control_mppt_coldstart` | `lit-s3bi-3step` | A Highly Adaptive and Flipping-Time Optimized Piezoelectric Energy Harvesting Interface IC With Synchronized Triple Bias-Flip |
| 93 | `10006079` | 2022 | 5 | `P-SSHI` | `cmos_control_mppt_coldstart` | `lit-p-sshi-blocked` | A Self-powered Multi-input P-SSHI Interface Circuit for Piezoelectric Energy Harvesting with Arbitrary Phase Difference |
| 94 | `9889030` | 2023 | 8 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | A Switched-Mode Self-Sensing Solution for Piezoelectric Synchronous Electric Charge Extraction |
| 95 | `9946390` | 2023 | 11 | `Hybrid-SSHI-SC` | `power_stage_topology` | `lit-sshci-cap-ind` | A Fully Autonomous SSHIC Interface Circuit With Configurable Multi-Step Bias-Flip for Piezoelectric Energy Harvesting |
| 96 | `9960740` | 2023 | 13 | `SSHC/FCR` | `cmos_control_mppt_coldstart` | `ext-sshc-4cap` | Performance Optimization of SSHC Rectifiers for Piezoelectric Energy Harvesting |
| 97 | `10024793` | 2023 | 17 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | Energy Harvesting and Acceleration Measuring Based on Time-Division Multiplexing Operation of a Single Piezoelectric Transducer |
| 98 | `10067284` | 2023 | 34 | `P-SSHI` | `cmos_control_mppt_coldstart` | `ext-zcs-p-sshi` | 30.3 A Bias-Flip Rectifier with a Duty-Cycle-Based MPPT Algorithm for Piezoelectric Energy Harvesting with 98% Peak MPPT Efficiency and 738% Energy-Extraction Enhancement |
| 99 | `10067389` | 2023 | 11 | `Multi-step-SSHI` | `power_stage_topology` | `ext-nstep-sshi-5step` | 30.1 A Scalable N-Step Equal Split SSHI Piezoelectric Energy Harvesting Circuit Achieving 1170% Power Extraction Improvement and 22nA Quiescent Current with a $\mathbf{1\mu{H}-{to}-10\mu H}$ Low Q Inductor |
| 100 | `10087320` | 2023 | 31 | `SSHC/FCR` | `power_stage_topology` | `lit-sbfr-self-bias` | A Synchronized Switch Harvesting Rectifier With Reusable Storage Capacitors for Piezoelectric Energy Harvesting |
| 101 | `10106422` | 2023 | 27 | `SSHC/FCR` | `power_stage_topology` | `ext-spfcr-split-phase` | Fully Integrated Frequency-Tuning Switched-Capacitor Rectifier for Piezoelectric Energy Harvesting |
| 102 | `10121219` | 2023 | 2 | `SSHC/FCR` | `power_stage_topology` | `lit-sbfr-self-bias` | A Self Bias-flip Piezoelectric Energy Harvester Array without External Energy Reservoirs achieving 488% Improvement with 4-Ratio Switched-PEH DC-DC Converter |
| 103 | `10121268` | 2023 | 7 | `Rectifier-less-SSHI` | `power_stage_topology` | `lit-hybrid-sshi-light` | A 0.24mm2 Bridge-less Hybrid SSHI Interface Circuit for Piezoelectric Energy Harvesting with a Wide Load Range and Up to 1620% Power-Extraction Improvement |
| 104 | `10122734` | 2023 | 13 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | A Self-Powered Interface Circuit for Simultaneous Piezoelectric and Electromagnetic Energy Extraction |
| 105 | `10143264` | 2023 | 1 | `P-SSHI` | `cmos_control_mppt_coldstart` | `lit-p-sshi-blocked` | Bias-Voltage-SSHI Interface Circuit for Strong Coupling Piezoelectric Energy Systems |
| 106 | `10147317` | 2023 | 9 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | A Low Phase-Lag Self-Powered SECE Interface Circuit for Pressure-Type Piezoelectric Energy-Harvesting Compatible With COTS Pressure Sensors |
| 107 | `10153668` | 2023 | 7 | `SSHC/FCR` | `power_stage_topology` | `lit-sbfr-self-bias` | A Self-Bias-Flip With Charge Recycle Interface Circuit With No External Energy Reservoir for Piezoelectric Energy Harvesting Array |
| 108 | `10167452` | 2023 | 10 | `SSHC/FCR` | `system_modeling_review` | `ext-spfcr-split-phase` | Analysis and Optimization of Switched-Capacitor Piezoelectric Energy Harvesting Interface Circuits |
| 109 | `10231073` | 2023 | 9 | `Multi-step-SSHI` | `power_stage_topology` | `ext-nstep-sshi-5step` | A Scalable N-Step Equally Split SSHI Rectifier for Piezoelectric Energy Harvesting With Low-Q Inductor |
| 110 | `10238830` | 2023 | 17 | `OSECE` | `power_stage_topology` | `lit-sice-complete` | A 0.25-μm HV-CMOS Synchronous Inversion and Charge Extraction Interface Circuit With a Single Inductor for Piezoelectric Energy Harvesting |
| 111 | `10394710` | 2023 | 2 | `S3BI/Split-Phase` | `power_stage_topology` | `ext-spfcr-split-phase` | A Synchronized Multiple Bias-Flip Interface Circuit for Piezoelectric Energy Harvesting Using Optimized Switched-Capacitor Arrays |
| 112 | `10394937` | 2023 | 6 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | A Self-Powered Multi-Input Interface Circuit for Piezoelectric Energy Harvesting Using SECE and One Shared Coupled Inductor |
| 113 | `10268425` | 2024 | 40 | `P-SSHI` | `cmos_control_mppt_coldstart` | `human-sshi-120u` | A Bias-Flip Rectifier With Duty-Cycle-Based MPPT for Piezoelectric Energy Harvesting |
| 114 | `10303735` | 2024 | 13 | `P-SSHI` | `system_modeling_review` | `human-sshi-120u` | Circuit Solutions Toward Broadband Piezoelectric Energy Harvesting: An Impedance Analysis |
| 115 | `10324498` | 2024 | 15 | `S-SSHI` | `cmos_control_mppt_coldstart` | `s-sshi` | A Multi-Input Noninterruptive MPPT Technique Based on FCPV Method for Piezoelectric Energy Harvesting |
| 116 | `10365390` | 2024 | 28 | `SSHC/FCR` | `power_stage_topology` | `lit-sbfr-self-bias` | Piezoelectric Energy Harvesting Interface Using Self-Bias-Flip Rectifier and Switched-PEH DC–DC for MPPT |
| 117 | `10368345` | 2024 | 22 | `P-SSHI` | `system_modeling_review` | `human-sshi-120u` | State of the Art on Power Conditioning for Piezoelectric Energy Harvesters |
| 118 | `10444906` | 2024 | 11 | `SSHC/FCR` | `cmos_control_mppt_coldstart` | `ext-sshc-8cap` | A Fully Integrated Sequential Synchronized Switch Harvesting on Capacitors Rectifier Based on Split- Electrode for Piezoelectric Energy Harvesting |
| 119 | `10470391` | 2024 | 11 | `Hybrid-SSHI-SC` | `power_stage_topology` | `lit-sshci-cap-ind` | An Ultra-Efficient and Compact Flipping-Input Synchronized Switch Harvesting on Inductor and Capacitors Interface Circuit for Piezoelectric Energy Harvesting |
| 120 | `10528989` | 2024 | 4 | `Hybrid-SSHI-SC` | `power_stage_topology` | `lit-sshci-cap-ind` | A Resonant Synchronized Switch Harvesting Rectifier with Bias-Flip Charge Recycling for Piezoelectric Energy Harvesting Achieving 13.9x Power Enhancement |
| 121 | `10528996` | 2024 | 10 | `BMRR` | `power_stage_topology` | `lit-bmrr-single-stage` | A Single-Stage Bias-Flip Regulating Rectifier with Fully-Digital Fast-MPPT for Piezoelectric Energy Harvesting Achieving 9.3X Power Enhancement and 92.5% End-to-End Efficiency |
| 122 | `10564145` | 2024 | 16 | `Rectifier-less-SSHI` | `cmos_control_mppt_coldstart` | `lit-hybrid-sshi-light` | A Self-Powered BF and S-SSHI Hybrid Rectifier for Multi-PZTs Energy Harvesting |
| 123 | `10566582` | 2024 | 0 | `Sense-and-Set/Track` | `system_modeling_review` | `ext-sense-and-set` | Analysis and Optimization of Sense-and-Set Piezoelectric Energy Harvesting Interface Circuits |
| 124 | `10664812` | 2024 | 0 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | Improved SECE with Revised Harvesting Cycle to Achieve Power Enhancement for Strongly-coupled Piezoelectric Energy Harvester |
| 125 | `10719584` | 2024 | 2 | `P-SSHI` | `cmos_control_mppt_coldstart` | `ext-zcs-p-sshi` | An MPPT-Integrated Bias-Flip Rectifier for Piezoelectric Energy Harvesting |
| 126 | `10659734` | 2025 | 7 | `S3BI/Split-Phase` | `power_stage_topology` | `ext-spfcr-split-phase` | A Recursive N-Path Switched-Capacitor Rectifier for Piezoelectric Energy Harvesting |
| 127 | `10685547` | 2025 | 13 | `SSHC/FCR` | `cmos_control_mppt_coldstart` | `lit-sbfr-self-bias` | Enhancing Efficiency in Piezoelectric Energy Harvesting: Collaborative-Flip Synchronized Switch Harvesting on Capacitors Rectifier and Multioutput DC-DC Converters Utilizing Shared Capacitors |
| 128 | `10713428` | 2025 | 4 | `S-SSHI` | `cmos_control_mppt_coldstart` | `lit-hybrid-sshi-sece` | Self-Powered S-SSHI and SECE Hybrid Rectifier for Multi-PZTs Energy Harvesting |
| 129 | `10752834` | 2025 | 9 | `S-SSHI` | `cmos_control_mppt_coldstart` | `lit-hybrid-sshi-sece` | Self-Powered Multiinput Hybrid Rectifier With Arbitrary Phase Difference and Low Start-Up Voltage for Piezoelectric Energy Harvesting |
| 130 | `10758432` | 2025 | 25 | `BMRR` | `power_stage_topology` | `lit-bmrr-single-stage` | A Single-Stage Bias-Flip Regulating Rectifier With Fully Digital Duty-Cycle-Based MPPT for Piezoelectric Energy Harvesting |
| 131 | `10816677` | 2025 | 9 | `Rectifier-less-SSHI` | `power_stage_topology` | `lit-hybrid-sshi-light` | A Bridge-Less Hybrid SSHI Rectifier With High Efficiency Over Wide Load Range for Piezoelectric Energy Harvesting |
| 132 | `10852186` | 2025 | 8 | `Voltage-Doubler/Multiplier` | `power_stage_topology` | `lit-twomode-doubler-sshi` | An Adaptive Two-Mode Bias-Flip Rectifier With Lowered Cold-Startup Voltage Requirement for Multiple Piezoelectric Energy Harvesting |
| 133 | `10856550` | 2025 | 5 | `P-SSHI` | `cmos_control_mppt_coldstart` | `lit-p-sshi-blocked` | An Efficient Autonomous Increased Input Range SSHI Interface for a Variable Amplitude Vibration |
| 134 | `10904519` | 2025 | 8 | `Biased-SECE` | `power_stage_topology` | `lit-biased-sece` | A Biased-SECE Interface for Piezoelectric Energy Harvesting with Geometric-Mean-Computational MPPT Achieving 99.9% MPPT Efficiency, $8.75\text{Cycles}/\Delta \mathrm{V}_{\text{OC}}$ Tracking, and 9.3x Energy Extraction |
| 135 | `10904749` | 2025 | 10 | `Sense-and-Set/Track` | `power_stage_topology` | `ext-sense-and-track` | A Rectifier-Less Piezoelectric Energy-Harvesting Interface with a Sense & Track MPPT Achieving Single-Cycle Convergence and 568% Shock Power Improvement |
| 136 | `10947531` | 2025 | 5 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | A SP-SECE None-Residual Charge PEH Interface Circuit With an Optimized Phase Delay |
| 137 | `10962553` | 2025 | 4 | `OSECE` | `power_stage_topology` | `lit-sice-complete` | A Self-Powered SICE Circuit for Piezoelectric Energy Harvesting With a Complete Charge Extraction Electronic Breaker |
| 138 | `10972022` | 2025 | 1 | `Rectifier-less-SSHI` | `cmos_control_mppt_coldstart` | `lit-hybrid-sshi-heavy` | A Continuous MPPT Technique Independent of Inversion Factor for Piezoelectric Energy Harvesting |
| 139 | `10983131` | 2025 | 2 | `SSHC/FCR` | `cmos_control_mppt_coldstart` | `lit-sbfr-self-bias` | A Fully Integrated Adaptive-MPP-Shifting Rectifier for Piezoelectric Energy Harvesting Outputting 580µW at 10V-VOC |
| 140 | `11027470` | 2025 | 2 | `Rectifier-less-SSHI` | `power_stage_topology` | `lit-bipolar-recless-sshi` | A Self-Powered Bipolar Rectifierless Series-SSHI Circuit With Dual-Polarity Energy Extraction for Piezoelectric Energy Harvesting |
| 141 | `11028637` | 2025 | 10 | `SSHC/FCR` | `cmos_control_mppt_coldstart` | `lit-sbfr-self-bias` | An Energy Harvesting Interface Based on Reconfigurable Piezoelectric Harvester Array |
| 142 | `11037573` | 2025 | 3 | `P-SSHI` | `cmos_control_mppt_coldstart` | `lit-p-sshi-blocked` | SSHI and Analog MPPT Integration-Based Self-Powered Interfacing Circuit for Piezoelectric Vibration Energy Harvester |
| 143 | `11201854` | 2025 | 0 | `OSECE` | `cmos_control_mppt_coldstart` | `lit-sice-complete` | A Self-powered Synchronous Electric Charge Complete Extraction Interface Circuit With Superior Load-Independency for Piezoelectric Energy Harvesting |
| 144 | `11213947` | 2025 | 1 | `Rectifier-less-SSHI` | `power_stage_topology` | `lit-hybrid-sshi-light` | A 7-Switch Hybrid Energy Harvesting and Power Management System with Cascade Conversion Rejection for Both AC and DC Sources |
| 145 | `11215675` | 2025 | 2 | `P-SSHI` | `cmos_control_mppt_coldstart` | `ext-zcs-p-sshi` | A Synchronous Piezoelectric–Electromagnetic Hybrid Energy Harvesting Platform With Coil-Sharing Scheme |
| 146 | `11349523` | 2025 | 0 | `Active-FBR/NVC` | `cmos_control_mppt_coldstart` | `human-fbr` | Multiparameter-Adaptive Hill-Climbing MPPT Based on Current Accumulation for Capacitor-Free Full Bridge Rectifier in Piezoelectric Energy Harvesting System |
| 147 | `11349577` | 2025 | 0 | `SAECE` | `power_stage_topology` | `lit-saece` | A Fast Start-Up Dual Energy Harvesting IC with BatteryIndependent Synchronous Accumulated Electric Charge Extraction (SAECE) Achieving 660% FoM avg for Piezoelectric Energy Harvesting |
| 148 | `11168121` | 2026 | 2 | `P-SSHI` | `cmos_control_mppt_coldstart` | `ext-zcs-p-sshi` | A Piezoelectric Energy Harvesting Interface With Type Detection and Variable-Duty-Cycle-Based MPPT for Periodic and Shock Vibrations |
| 149 | `11184385` | 2026 | 0 | `DSSH` | `power_stage_topology` | `lit-dssh` | An Optimized Double Synchronized Switch Harvesting Scheme and Self-Powered Topology Implementation |
| 150 | `11186141` | 2026 | 4 | `BMRR` | `cmos_control_mppt_coldstart` | `lit-bmrr-single-stage` | A Self-Regulating Bias-Flip Rectifier for Piezoelectric Energy Harvesting |
| 151 | `11219419` | 2026 | 3 | `P-SSHI` | `cmos_control_mppt_coldstart` | `ext-zcs-p-sshi` | A Piezoelectric Energy-Harvesting Sensor Interface IC With High-Efficient Power Management and Readout Circuitry for Structural Health Monitoring |
| 152 | `11272442` | 2026 | 1 | `S-SSHI` | `power_stage_topology` | `lit-split-s-sshi` | Load-Independent Split-S-SSHI With Envelope Tracking MPPT for Piezoelectric Energy Harvesting |
| 153 | `11304574` | 2026 | 0 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | High-Voltage Synchronous Electric Charge Extraction for Piezoelectric Energy Harvesting in Smart Tires |
| 154 | `11409317` | 2026 | 0 | `SSHC/FCR` | `power_stage_topology` | `ext-flying-sc-4cap` | A Fully Integrated Piezoelectric Energy-Harvesting Interface with Single-Stage Bias-Flip and MPPT Achieving $\mathbf{5. 6 3} \boldsymbol{\times}$ Maximum Output Power Improving Rate |
| 155 | `11477099` | 2026 | 0 | `OSECE` | `power_stage_topology` | `lit-iece-indirect` | A Load-Independent Rectifier With Indirect Electric Charge Extraction for Piezoelectric Energy Harvesting |
| 156 | `11482690` | 2026 | 0 | `SSHC/FCR` | `system_modeling_review` | `lit-sbfr-self-bias` | A Generalized Design Methodology for Multi-Input Collaborative-Flip Synchronized Switch Harvesting on Capacitors: From Theory to Optimization Strategy |
| 157 | `11498470` | 2026 | 0 | `Rectifier-less-SSHI` | `power_stage_topology` | `lit-piling-up-recless` | An Adaptive Piling-Up Rectifier-Less SSHI Circuit With Extended Operation Range and Adjustable Peak Power for Piezoelectric Energy Harvesting |
| 158 | `11509391` | 2026 | 0 | `Rectifier-less-SSHI` | `cmos_control_mppt_coldstart` | `lit-hybrid-sshi-light` | Design of a Multiple Piezoelectric Energy Management Circuit Based on MPPT and SSHI |
| 159 | `11510484` | 2026 | 0 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | A Self-Feeding-Priority SECE for Piezoelectric Energy Harvesting From Diverse Kinetic Energy |
| 160 | `11511793` | 2026 | 0 | `SSHC/FCR` | `power_stage_topology` | `lit-dualphase-sc` | A Fully Integrated Dual-Phase Switched-Capacitor Rectifier for Piezoelectric Energy Harvesting With High Power Extraction Enhancement |
| 161 | `11516484` | 2026 | 0 | `P-SSHI` | `system_modeling_review` | `human-sshi-120u` | Analysis and Validation of Duty-Cycle-Based MPPT for Piezoelectric Energy Harvesting: Impact of Nonideal Losses on Optimal Duty Cycle |
| 162 | `11517017` | 2026 | 0 | `SECE` | `cmos_control_mppt_coldstart` | `sece` | A Self-Sensing Synchronized-Switch Circuit for Multi-Input Piezoelectric Energy Harvesting |
| 163 | `11561818` | 2026 | 1 | `P-SSHI` | `cmos_control_mppt_coldstart` | `human-sshi-120u` | A Current-Driven SSHI for Piezoelectric Vibration Energy Harvesters |
| 164 | `11612921` | 2026 | 0 | `P-SSHI` | `cmos_control_mppt_coldstart` | `human-sshi-120u` | Sensorless Displacement-Information- Recovery-Based Control for Piezoelectric Energy Harvesting With Adjustable Interfaces |
| 165 | `11614681` | 2026 | 0 | `Rectifier-less-SSHI` | `cmos_control_mppt_coldstart` | `lit-hybrid-sshi-heavy` | A Compact Piezoelectric Energy Harvester With Multi-Input ReL-SSHI Interface and Extensible MPPT Technique |
| 166 | `11617196` | 2026 | 0 | `P-SSHI` | `cmos_control_mppt_coldstart` | `ext-zcs-p-sshi` | A Digital Track-and-Lock MPPT Technique for Bias-Flip-Based Piezoelectric Energy Harvesting Interface |
| 167 | `11631816` | 2026 | 0 | `Biased-SECE` | `power_stage_topology` | `lit-biased-sece` | A Self-Powered 21-Component Transient Piezoelectric Energy Harvester With Single-Stage MPPT and Near-Zero Standby Consumption |
