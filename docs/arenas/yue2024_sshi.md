# Arena 1: `yue2024_sshi`

The human circuit to beat is the SSHI bias-flip rectifier of

> X. Yue, S. Javvaji, Z. Tang, K. A. A. Makinwa, S. Du, "A Bias-Flip Rectifier With Duty-Cycle-Based
> MPPT for Piezoelectric Energy Harvesting," IEEE JSSC, vol. 59, no. 6, pp. 1771-1781, 2024.
> DOI 10.1109/JSSC.2023.3313733.

and, as a second human circuit in the same arena, the single-stage BMRR of

> X. Yue, S. Du, "A Single-Stage Bias-Flip Regulating Rectifier With Fully Digital Duty-Cycle-Based
> MPPT for Piezoelectric Energy Harvesting," IEEE JSSC, vol. 60, no. 3, pp. 850-, March 2025.
> DOI 10.1109/JSSC.2024.3495232.

Every constant in `piezo_synth/evo_arena.py` (`ARENAS["yue2024_sshi"]`) and where it comes from.
"Default, fitted in Task 6" marks numbers the papers do not state; the calibration fits them within
the listed range against the measured targets below and records the fitted values in the run folder.

## Piezo and excitation

| Constant | Value | Source |
|---|---|---|
| Harvester | PEH-S128-H5FR-1107YB | JSSC 2024, Sec. V ("a commercial PT ... excited at its resonance frequency of 230 Hz") |
| `cp_f` | 40 nF | piezo.com product listing of S128-H5FR-1107YB |
| `freq_hz` | 230 Hz | JSSC 2024, Sec. V |
| `voc_v` | 2.0 V (zero-to-peak) | JSSC 2024, Sec. V and Fig. 17 ("fixed open circuit voltage amplitude V_OC = 2 V") |
| `mass_kg` | 2 g x (384/230)^2 | piezo.com listing: 2 g bender, 384 Hz unloaded; tuned to 230 Hz by the tip mass (equivalent modal mass) |
| `k2` | 0.002, range 0.001-0.20 | default, fitted in Task 6; weakly coupled by default (see "Coupling" below) |
| `qm` | 30, range 10-100 | default, fitted in Task 6 |
| `vrect_range` | 0.3-5.0 V | Fig. 17 sweeps V_REC; upper end = 5 V device rating |
| `v_rating` | 5.0 V | JSSC 2025, Sec. V ("CMOS transistors with a maximum rating of 5 V"), same 180-nm BCD process as JSSC 2024 |

### Coupling

The paper's measured FBR (36.9 µW = f·Cp·Voc²) and SSHI (272.5 µW = 7.38x, the closed form
2fCp·V(2Voc-(1-η)V) of an ideal current source at η = 0.82 near 5 V) are both weak-coupling results.
The matched mechanical source delivers at most `p_avail = F²/(8c)` (`evo_arena.p_avail`); with
k2 = 0.05 and Qm = 30 that is only 1.74 P_FBR*, so no circuit could reach the paper, and the first
Panda runs showed the human SSHI at 4.5 V losing nearly all of it in its flips. The default is
therefore k2 = 0.002 (p_avail = 13 P_FBR* at Qm = 30), and the calibration may fit anywhere in
0.001-0.20.

## Technology (loss models)

All default, fitted in Task 6 within the range in brackets, except where a source is given.

| Constant | Default | Range | Note |
|---|---|---|---|
| `ron_ohm` | 2 Ω | 0.5-10 | power switch on-resistance |
| `roff_ohm` | 1 GΩ | fixed | |
| `qg_c` | 20 pC | 5-100 pC | gate charge per transition, paid at `vdrive_v` |
| `vdrive_v` | 1.8 V | fixed | |
| `p_det_w` | 50 nW | 10-200 nW | per comparator; JSSC 2024 Sec. I: whole system 307 nW; Sec. IV: MPPT quiescent 0.17 µA |
| `p_timer_w` | 20 nW | 5-100 nW | per one-shot phase timer |
| `det_delay_s` | 200 ns | 50 ns-1 µs | comparator propagation delay |
| `det_offset_v` | 2 mV | fixed | comparator input offset |
| `l_q` | 20 | 5-60 | inductor Q at the flip resonance |
| `esr_base_ohm`, `esr_per_h` | 2 Ω, 5 kΩ/H | fixed | the repository's existing inductor ESR floor (`netlist.py`) |
| `l_rp_k` | 10 | fixed (assumed) | inductor parallel resistance `l_rp_k*sqrt(L/coss_f)` (core loss): damps the MHz ringing with `coss_f`; seen in series at the flip resonance it adds ~2 % to the flip loop's resistance (`evo_humans.flip_r`) |
| `coss_f` | 20 pF | fixed (assumed, not in the paper) | output capacitance across each switch: an inductor current cut at switch-off rings with it instead of spiking through 1 GΩ; its energy is in the ledger (`e_cap_delta`) |
| body diode | `DBODY` (Is 1e-14, N 1, Rs 1 Ω: about 0.66 V at 1 mA) | fixed (assumed) | every switch `S [a, b]` is an NMOS, drain a, source b, with its body diode from b to a; the human flip switch is two NMOS back-to-back (shared source), the usual way to block both polarities of the piezo voltage |

## Hardware budget (Tier A) = the human SSHI's hardware

| Limit | Value | Source |
|---|---|---|
| `n_switch` | 2 | SSHI flip switches (JSSC 2024, Fig. 4 / Sec. III) |
| `n_cap` | 0 | no flying capacitor |
| `l_total_h` | 120 µH | largest inductor in JSSC 2024 Fig. 17 |
| `n_ind` | 1 | one off-chip inductor |
| `n_phase` | 2 | one flip per half cycle, two half cycles |
| `n_act` | 4 | the human bridge's four active diodes (each one a switch plus a comparator) |

## Measured targets (calibration and the human bar)

| Target | Value | Source |
|---|---|---|
| `p_fbr_w` | 36.9 µW at V_MPP about 1 V | JSSC 2024, Sec. V, Fig. 17 |
| `p_sshi_w` | 124.9 / 192 / 272.5 µW at L = 27 / 56 / 120 µH | JSSC 2024, Sec. V, Fig. 17 |
| `flip_eff` | 0.82 | JSSC 2024, end of Sec. V |
| `p_system_w` | 307 nW | JSSC 2024, Sec. I |
| `g_paper` | 272.5 / 36.9 = 7.38 ("738 %") | JSSC 2024, Sec. V |
| `g_bmrr_paper` | 9.3 (5x-9.3x as flip efficiency goes 60 %-87.5 % by changing L) | JSSC 2025, Sec. V, Fig. 23; measured with other PTs (S129-H5FR-1803YB 23 nF 133 Hz, S128-J1FR-1808YB 116 nF 120 Hz) and an unstated Voc, so context only, not the bar |

The calibration gate (15 %) covers `p_fbr_w`, `p_sshi_w` at 120 µH and `flip_eff`: the class allows one
inductor up to 120 µH, so every circuit in it flips at the 120 µH frequency. The 27 and 56 µH points are
simulated and reported (`context_errors`) but neither fitted nor gated: the paper's flip loss grows about as
1/L (−ln η ≈ 0.89, 0.49, 0.20 at 27, 56, 120 µH, i.e. ≈ 24 µH/L), as a fixed timing error would cause,
while the model's RLC loss grows as R/sqrt(L/Cp); the best closed-form fit of all three points misses by
15.6 %.

## Reference power

`p_fbr_star = f * Cp * Voc^2 = 230 * 40 nF * 4 V^2 = 36.8 µW`, the ideal full-bridge rectifier at
its optimal output voltage. The paper's measured FBR (36.9 µW) matches it, so the paper's 738 % is
already a ratio to the ideal FBR, and the human G in our metric is 7.38 before re-sizing.
