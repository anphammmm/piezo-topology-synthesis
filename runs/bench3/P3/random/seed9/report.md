# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/random/seed9`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 1.8 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 1.8 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal (weak) | 12 | 100 | 25 | 1e+04 | 27 |
| S2 | search | heavy load | 12 | 100 | 25 | 6.8e+03 | 27 |
| S3 | search | strong excitation, light load | 40 | 100 | 25 | 2.2e+04 | 27 |
| S4 | search | weakest excitation | 8 | 100 | 25 | 2.2e+04 | 27 |
| S5 | search | low frequency | 10 | 80 | 25 | 1e+04 | 27 |
| S6 | search | Cp +20 %, hot | 12 | 100 | 30 | 1e+04 | 60 |
| H1 | held-out | weak, mid load | 10 | 100 | 25 | 1.5e+04 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 15 | 120 | 21.2 | 6.8e+03 | 27 |
| H3 | held-out | strong excitation, open load, cold | 50 | 100 | 25 | 1e+05 | -20 |
| H4 | held-out | warm, heavy load | 12 | 100 | 25 | 6.8e+03 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | random-001 | new_topology | fb5f2c3638af | screen_failed | S2 -7032 % S4 -22270 % S6 -12394 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -5345355 % S4 -17293795 % S6 -8027212 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -3701 % S4 -11694 % S6 -6281 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 0833d9277817 | screen_failed | S2 -975220 % S4 -3155123 % S6 -1434147 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 10982d523eda | screen_failed | S2 -4981901 % S4 -16117917 % S6 -7545411 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | c14cc0229076 | screen_failed | S2 -5645012 % S4 -18263274 % S6 -8301489 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 3483780d3328 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 95ef9fa860e2 | screen_failed | S2 -206 % S4 -666 % S6 -318 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e5fbfac0916a | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | e1ce60aa16f5 | screen_failed | S2 -192 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | e7251e5d2c2b | screen_failed |  | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 564be67efecb | screen_failed | S2 -6267183 % S4 -20276181 % S6 -9216447 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 824b2c396d88 | screen_failed | S2 -9 % S4 -27 % S6 -13 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | e858381ab6a5 | screen_failed | S2 -54 % S4 -176 % S6 -489 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | a974bfa6bbd7 | screen_failed | S2 -21 % S4 -67 % S6 -422 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 652a7d5fa3d8 | screen_failed | S2 -2966898 % S4 -9598787 % S6 -4875804 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 717bfbfedb53 | screen_failed | S2 -34 % S4 -110 % S6 -51 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 1517ee8aecc2 | screen_failed | S2 -248 % S4 -802 % S6 -366 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 6b682a3b59a5 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | c95fc415f27a | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | d638e3e6ae0f | screen_failed | S2 -40 % S4 -128 % S6 -842 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 1e65214a4761 | screen_failed | S2 -4 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 6ce55234995f | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 61d3dbec58c5 | screen_failed | S2 -6572638 % S4 -21264413 % S6 -9665643 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 21e9028870c6 | screen_failed | S2 -4955292 % S4 -16031826 % S6 -7287194 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | b82134135004 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 5391b09e1ba0 | screen_failed | S2 -5248549 % S4 -16980599 % S6 -7948297 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 4e7df0981849 | screen_failed | S2 -4473684 % S4 -14473684 % S6 -6578947 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | e788122eb1bc | screen_failed | S2 -6106382 % S4 -19755942 % S6 -8979974 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 4741dd3f5861 | screen_failed | S2 -8689 % S4 -28103 % S6 -13306 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 413cf6a5e629 | screen_failed | S2 -4763418 % S4 -15411057 % S6 -7005028 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | efd47d640ade | screen_failed | S2 -1774860 % S4 -5742195 % S6 -3138901 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | ef70038a913c | screen_failed | S2 -415 % S4 -1342 % S6 -625 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 657be0b18c14 | screen_failed | S2 -6471406 % S4 -20936901 % S6 -9517078 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 485c6d048da9 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 6afe49c143a4 | screen_failed | S2 -219 % S4 -693 % S6 -720 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | bc6091a811ba | screen_failed | S2 -4879448 % S4 -15786450 % S6 -7175660 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | b6f6e77246d0 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 40cca69dae2a | screen_failed | S2 -1039 % S4 -3361 % S6 -1528 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | bb70a18d49bc | screen_failed | S2 -6571014 % S4 -21259164 % S6 -9663259 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 8439bda77336 | screen_failed | S2 -86257 % S4 -279064 % S6 -127252 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 5032a98cf4c7 | screen_failed | S2 -1 % S4 -3 % S6 -4 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 37a08305bbbf | screen_failed |  | - | - | - | sim_failed |
| 15 | 2 | random-044 | new_topology | 08fd52ac351b | screen_failed | S2 -6115093 % S4 -19784125 % S6 -8992784 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 6c9faec52cab | screen_failed | S2 -4574 % S4 -14797 % S6 -6988 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 16c22ebbd210 | screen_failed | S2 -287 % S4 -908 % S6 -1181 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | d3827692d185 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 21e2ff69ed56 | screen_failed | S2 -1052 % S4 -3413 % S6 -1560 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 617435af2c40 | screen_failed | S2 -2136 % S4 -6803 % S6 -3259 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 21e955b1f32f | screen_failed | S2 -6589845 % S4 -21320086 % S6 -9690956 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | c4c135c002a7 | screen_failed | S2 -3317 % S4 -10730 % S6 -5269 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | b888b3c5e4e2 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | dce0f7d3ed81 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 04f346d65e93 | screen_failed | S2 12 % S4 23 % S6 13 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 7cea3a1b4f43 | screen_failed | S2 -3268044 % S4 -10573085 % S6 -4975646 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | eb15824903b0 | screen_failed | S2 -6399261 % S4 -20703491 % S6 -9410678 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 06936fa1435e | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 1d55afe52258 | screen_failed | S2 -6632644 % S4 -21458555 % S6 -9753889 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 7820498b14ba | screen_failed | S2 -15047 % S4 -48673 % S6 -22554 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 3c8901e815de | screen_failed | S2 -5852914 % S4 -18935897 % S6 -8607226 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 999ba480b13b | screen_failed | S2 -193 % S4 -624 % S6 -284 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 22d8087595d7 | screen_failed | S2 -714057 % S4 -2310184 % S6 -1050084 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | b64ddf63cd43 | screen_failed | S2 -3 % S4 -6 % S6 -39 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 116063db1c07 | screen_failed | S2 -6660950 % S4 -21550132 % S6 -9795515 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 2291860ab3d8 | screen_failed | S2 -8121 % S4 -26273 % S6 -11942 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 037277c22657 | screen_failed | S2 -51562 % S4 -166817 % S6 -78942 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 62d542fc4a80 | screen_failed | S2 -2134530 % S4 -6905961 % S6 -3517107 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | aee512aa41aa | screen_failed | S2 -199 % S4 -643 % S6 -293 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 1e9fee987ca6 | screen_failed | S2 -66593 % S4 -215448 % S6 -97931 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 8da28b59fa2a | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 6cbd80438373 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | ec877980eebd | screen_failed | S2 -189 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | f11dbe05669f | screen_failed | S2 -4062678 % S4 -13143958 % S6 -6258408 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | aada1beaf5cb | screen_failed | S2 -6721586 % S4 -21746309 % S6 -9884692 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 033173f24c31 | screen_failed | S2 -6511145 % S4 -21065470 % S6 -9575214 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 6e35f410986e | screen_failed | S2 -28 % S4 -90 % S6 -44 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 7893228d0dc0 | screen_failed | S2 -1224 % S4 -3961 % S6 -2263 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 0b5b6eb4e267 | screen_failed | S2 -2852749 % S4 -9229482 % S6 -4398127 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | a81c59611232 | screen_failed | S2 -3223735 % S4 -10429725 % S6 -4906814 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | bf0fa6b703c5 | screen_failed | S2 -6544949 % S4 -21174835 % S6 -9624925 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 3ba7feb28026 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 0ca2af78f15b | screen_failed | S2 -6503854 % S4 -21041822 % S6 -9564480 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | b14d293ee704 | screen_failed | S2 -6598229 % S4 -21347166 % S6 -9703277 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | a8e5c087af77 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | be2c694138a2 | screen_failed | S2 -210 % S4 -680 % S6 -701 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 2d12ef82461f | screen_failed | S2 -211 % S4 -682 % S6 -702 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | a4064a891ec1 | screen_failed | S2 -44410 % S4 -143775 % S6 -71728 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 6aac3a6c0146 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 2f8617c45dd0 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | f0737330dfef | screen_failed | S2 -6532171 % S4 -21133495 % S6 -9606134 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 7b0f9a9bcc79 | screen_failed | S2 -8833 % S4 -28579 % S6 -14006 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | baa58d03fc64 | screen_failed | S2 -2444 % S4 -7797 % S6 -3662 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 5648e97f4dd5 | screen_failed | S2 -993 % S4 -3252 % S6 -1859 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 6fece057c9cc | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | b349c620bdec | screen_failed | S2 -4715099 % S4 -15254733 % S6 -7141885 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f07610bc8494 | screen_failed | S2 -190 % S4 -614 % S6 -281 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 538e58f308c1 | screen_failed | S2 -1003 % S4 -3244 % S6 -1866 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | aa2655f2d875 | screen_failed | S2 -281 % S4 -911 % S6 -414 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 06ae8da32f1f | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | fd57660d2727 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 829b593d3bcc | screen_failed | S2 -1833545 % S4 -5932068 % S6 -3045102 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | cc8f91ba29dd | screen_failed | S2 -9373 % S4 -30321 % S6 -13797 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 92cf258c58fb | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 30a834dc538c | screen_failed | S2 -2424052 % S4 -7842524 % S6 -3692690 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 1ee7fd83ee19 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 740fd14102c0 | screen_failed | S2 -1816 % S4 -5342 % S6 -2975 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 036686b9609d | screen_failed | S2 -210 % S4 -678 % S6 -700 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 2e6acdfdac8a | screen_failed | S2 -1370 % S4 -4432 % S6 -2014 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | bee9125c0e59 | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 2c9a9db04d73 | screen_failed | S2 -1182 % S4 -3816 % S6 -1746 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | f314adf8db73 | screen_failed | S2 -6522755 % S4 -21103030 % S6 -9592318 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 7b8cf79ce3b0 | screen_failed | S2 -6339859 % S4 -20511309 % S6 -9323322 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 35ccd48f3567 | screen_failed | S2 -6380088 % S4 -20641462 % S6 -9382488 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 7572d09ad23b | screen_failed | S2 -3164223 % S4 -10237192 % S6 -4877139 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 54f851546cd0 | screen_failed | S2 -5620870 % S4 -18185168 % S6 -8265986 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 1e0dcdc8d0f6 | screen_failed | S2 -76073 % S4 -246119 % S6 -111890 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | dd1163e9310e | screen_failed | S2 -891 % S4 -2883 % S6 -1341 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | b988dd3750c3 | screen_failed | S2 -6727239 % S4 -21764598 % S6 -9892999 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | c474b253ff87 | screen_failed | S2 -1171941 % S4 -3791573 % S6 -1723576 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | a3dbf19e6300 | screen_failed | S2 -34682 % S4 -112199 % S6 -53908 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 88a7925c108e | screen_failed | S2 -5324083 % S4 -17224974 % S6 -7993563 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 4c8008a89bb1 | screen_failed | S2 -191 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 0959f8cc7511 | screen_failed | S2 -352 % S4 -1138 % S6 -517 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 889e8254a545 | screen_failed | S2 -33432 % S4 -107970 % S6 -51865 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 2847addcfe17 | screen_failed | S2 -3247867 % S4 -10507804 % S6 -4943618 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | e04baabf1262 | screen_failed | S2 -4543697 % S4 -14700197 % S6 -6681908 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 30138eb15770 | screen_failed | S2 -3507988 % S4 -11349373 % S6 -5314247 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | aa4571ddbc30 | screen_failed | S2 -37090 % S4 -119996 % S6 -54543 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 931cc75eedbe | screen_failed | S2 -430 % S4 -1389 % S6 -631 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | a7b2407b533c | screen_failed |  | - | - | - | sim_failed |
| 44 | 2 | random-131 | new_topology | 8a96f9dacb1a | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 274c97dd38dd | screen_failed | S2 -4473691 % S4 -14473705 % S6 -6579091 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | f1bdedd589e2 | screen_failed | S2 -100 % S4 -323 % S6 -147 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | fd8bb9883e70 | screen_failed | S2 -6082367 % S4 -19678244 % S6 -8944658 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 29299e5dec1c | screen_failed | S2 -6548701 % S4 -21186975 % S6 -9630443 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 3707d8785e12 | screen_failed |  | - | - | - | sim_failed |
| 46 | 2 | random-137 | new_topology | b6a8cc10586d | screen_failed | S2 -15 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 40d746aaa641 | screen_failed | S2 -222 % S4 -718 % S6 -327 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 444d7317f8f2 | screen_failed | S2 -5600508 % S4 -18119289 % S6 -8236044 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | d8dde5103fab | screen_failed | S2 -6644434 % S4 -21496698 % S6 -9771233 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 96141490877f | screen_failed | S2 -13 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 308d7e62379b | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | a72f4bb3a61b | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | bcbfc0789e6f | screen_failed | S2 -216 % S4 -697 % S6 -319 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | dac52f4c6b27 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 65aa31417b79 | screen_failed | S2 -3216335 % S4 -10405789 % S6 -4895778 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 58b840b34d49 | screen_failed | S2 -4012233 % S4 -12980752 % S6 -6180881 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | ce9bad68699f | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 0ed50b682890 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 5a5781dd3b4b | screen_failed | S2 -189863 % S4 -614262 % S6 -279210 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 03fefd4f1158 | screen_failed | S2 -4190299 % S4 -13556851 % S6 -6629439 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | f5059dc19f8d | screen_failed | S2 -2694757 % S4 -8718332 % S6 -4092073 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 35254dbe6815 | screen_failed | S2 -3956503 % S4 -12800450 % S6 -6095236 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 15792cd2fb03 | screen_failed | S2 -3201855 % S4 -10358942 % S6 -4873760 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 977fa9d41681 | screen_failed | S2 -1215101 % S4 -3931208 % S6 -2212206 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | c09a44f0c69f | screen_failed | S2 -190 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 023f4ac6f395 | screen_failed | S2 -3136259 % S4 -10146721 % S6 -4774203 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 045449df1a20 | screen_failed | S2 -5348393 % S4 -17303628 % S6 -8099617 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 167d1502c390 | screen_failed | S2 -552 % S4 -1760 % S6 -807 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 2cd8f4421f72 | screen_failed | S2 -60122 % S4 -194503 % S6 -88808 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | b147aad3f753 | screen_failed | S2 -191 % S4 -619 % S6 -289 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 3946fb023508 | screen_failed | S2 -5226 % S4 -16642 % S6 -8196 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | ed0993df5d28 | screen_failed | S2 -6497375 % S4 -21020920 % S6 -9554963 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | a57806098dbb | screen_failed | S2 -6505420 % S4 -21046947 % S6 -9566795 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | bf67d4a9c137 | screen_failed | S2 -4612213 % S4 -14921870 % S6 -6954381 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 349bf5224ea4 | screen_failed | S2 -6648809 % S4 -21510852 % S6 -9777660 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | e19d8a81f2f8 | screen_failed | S2 -5346126 % S4 -17296292 % S6 -8096210 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | bd7b8eef85a2 | screen_failed | S2 -340814 % S4 -1102361 % S6 -501985 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | e419f323fff0 | screen_failed | S2 -327 % S4 -1059 % S6 -483 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | b744ab7ee499 | screen_failed | S2 -5554401 % S4 -17970121 % S6 -8372615 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | a5a648d47f8a | screen_failed | S2 -6295832 % S4 -20368869 % S6 -9258578 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 49eb5670ff4a | screen_failed | S2 -359 % S4 -1160 % S6 -937 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 638e15a683da | screen_failed | S2 -208 % S4 -650 % S6 -314 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 4c7623d5c471 | screen_failed | S2 -13969 % S4 -45202 % S6 -20550 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 5eb2a403b815 | screen_failed | S2 -3523745 % S4 -11400353 % S6 -5429998 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | f482251983d4 | screen_failed |  | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 72061e3e4abf | screen_failed | S2 -31 % S4 -100 % S6 -437 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 28a41ea21974 | screen_failed | S2 -62818 % S4 -203634 % S6 -95314 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 2caa857a8e58 | screen_failed | S2 -197 % S4 -638 % S6 -290 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 887cf5e57f9f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 72682f5ac1f3 | screen_failed | S2 -4360105 % S4 -14106222 % S6 -6412060 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | 3b0849a90c70 | screen_failed | S2 -208 % S4 -672 % S6 -559 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | b32bf0d4c0f2 | screen_failed | S2 -5716383 % S4 -18494181 % S6 -8406449 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 4a16ee55403d | screen_failed | S2 -2759159 % S4 -8926692 % S6 -4201729 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 656039f00946 | screen_failed | S2 -5016743 % S4 -16230638 % S6 -7599826 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 30b728a7788a | screen_failed | S2 -5920 % S4 -19154 % S6 -8706 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 00c756f630c4 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 843c341ef136 | screen_failed |  | - | - | - | sim_failed |
| 63 | 3 | random-189 | new_topology | f9d93709f1ab | screen_failed | S2 -959143 % S4 -3103116 % S6 -1689850 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 060e81d6af05 | screen_failed | S2 -6465045 % S4 -20916323 % S6 -9507419 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 377acfb197d5 | screen_failed | S2 -26 % S4 -75 % S6 -51 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 08dde91a43f6 | screen_failed | S2 -661 % S4 -2139 % S6 -979 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 0e50ba0fec71 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | e987a8b25fbc | screen_failed | S2 -6148573 % S4 -19892442 % S6 -9042020 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | cac065f063f1 | screen_failed | S2 -1531 % S4 -4955 % S6 -2644 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | b4d0762e7993 | screen_failed | S2 -3969 % S4 -12840 % S6 -5836 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 079777c7c178 | screen_failed | S2 -192805 % S4 -623800 % S6 -283546 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 94ef6b4b1392 | screen_failed | S2 -6533791 % S4 -21138736 % S6 -9608564 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 03e93eaef3d0 | screen_failed | S2 -6506599 % S4 -21050761 % S6 -9568528 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 1376f8c3f59f | screen_failed |  | - | - | - | sim_failed |
| 67 | 3 | random-201 | new_topology | 73524cb813f9 | screen_failed | S2 -47243 % S4 -152946 % S6 -71870 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 9ac812eefb49 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | 65c8a77fbef9 | screen_failed | S2 -5435437 % S4 -17585237 % S6 -7993352 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | fd93818b08ad | screen_failed | S2 -111572 % S4 -360962 % S6 -164089 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | a3e4fdf61058 | screen_failed | S2 -1231351 % S4 -3983784 % S6 -2241121 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 740d4060008d | screen_failed | S2 -2367396 % S4 -7659148 % S6 -3885982 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 1edc228707d4 | screen_failed | S2 -6630112 % S4 -21450361 % S6 -9750164 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 0716cb489477 | screen_failed | S2 -5208144 % S4 -16849877 % S6 -7659127 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 3e353e8b3290 | screen_failed | S2 -36 % S4 -118 % S6 -450 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | a7ffa32e806e | screen_failed | S2 -29476 % S4 -95362 % S6 -43346 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 21c46d1bee63 | screen_failed | S2 -5544158 % S4 -17936984 % S6 -8153175 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 76ffeb8d3da0 | screen_failed | S2 -1432746 % S4 -4635354 % S6 -2173738 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | af2e069c7e2a | screen_failed | S2 -419 % S4 -1361 % S6 -817 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 0d9882597209 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | b90488414f22 | screen_failed | S2 -6599806 % S4 -21352315 % S6 -9705598 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 6e2a5d623b54 | screen_failed | S2 -2137884 % S4 -6916530 % S6 -3523546 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 20b2c557929f | screen_failed | S2 -195 % S4 -632 % S6 -287 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 9565c4d99b38 | screen_failed | S2 -192 % S4 -618 % S6 -283 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | a1272ae75673 | screen_failed | S2 -342 % S4 -1107 % S6 -503 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | e7f48b63bff7 | screen_failed | S2 -709 % S4 -2263 % S6 -1059 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | e4931db1e696 | screen_failed | S2 -120284 % S4 -389143 % S6 -177702 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 98c94626e305 | screen_failed | S2 -354 % S4 -1144 % S6 -520 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | d086c61b2e8a | screen_failed | S2 -1398 % S4 -4541 % S6 -2060 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 20a74ae9380a | screen_failed | S2 -6537 % S4 -21148 % S6 -10221 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 7090a9486aef | screen_failed | S2 -6459662 % S4 -20898905 % S6 -9499502 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 6e92a5fde3db | screen_failed | S2 -1082677 % S4 -3502686 % S6 -1981951 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | ad410e790b14 | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 3fb845c61c91 | screen_failed | S2 -6608378 % S4 -21380047 % S6 -9718203 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | 6f4cbd69464d | screen_failed | S2 -991 % S4 -3208 % S6 -1494 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | f1551dbcf77b | screen_failed | S2 -4058 % S4 -13112 % S6 -5969 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 270e4b0a47d4 | screen_failed | S2 -5590303 % S4 -18086276 % S6 -8221058 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 448e367ab216 | screen_failed | S2 -6660462 % S4 -21548555 % S6 -9794798 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | a99182e3d40b | screen_failed | S2 -4075331 % S4 -13184893 % S6 -6174098 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 7d0782c98dda | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | 778a8533d727 | screen_failed | S2 -7144 % S4 -22062 % S6 -10860 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | 9b9ea3681ce8 | screen_failed | S2 -5550259 % S4 -17956720 % S6 -8162148 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | c0531a21e129 | screen_failed | S2 -8454 % S4 -27355 % S6 -12846 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 5fd1f4f57965 | screen_failed | S2 -237889 % S4 -769640 % S6 -349853 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 6a4f667d97bd | screen_failed | S2 -190 % S4 -615 % S6 -281 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | 851fd80a14e0 | screen_failed | S2 -6413001 % S4 -20747944 % S6 -9430884 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | e75aef689233 | screen_failed | S2 -6613118 % S4 -21395383 % S6 -9725174 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | ab50b7f7e27f | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 2be5b14b10c3 | screen_failed | S2 -11027 % S4 -35675 % S6 -16563 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | 6bd3fab466dc | screen_failed | S2 -6627182 % S4 -21440884 % S6 -9745857 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 2361035b7a70 | screen_failed | S2 -4074422 % S4 -13181953 % S6 -6276459 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | 624e39d10558 | screen_failed | S2 -6661554 % S4 -21552085 % S6 -9796402 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 780d661f2949 | screen_failed | S2 -5197057 % S4 -16814010 % S6 -7870841 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | 471d6edb72f5 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 3ea03f563b02 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | b185a8cf4ed8 | screen_failed | S2 -192 % S4 -619 % S6 -282 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 0 | - |
| 2 | 1 | 0 | - |
| 3 | 1 | 0 | - |
| 4 | 1 | 0 | - |
| 5 | 1 | 0 | - |
| 6 | 1 | 0 | - |
| 7 | 1 | 0 | - |
| 8 | 1 | 0 | - |
| 9 | 1 | 0 | - |
| 10 | 1 | 0 | - |
| 11 | 1 | 0 | - |
| 12 | 1 | 0 | - |
| 13 | 1 | 0 | - |
| 14 | 1 | 0 | - |
| 15 | 1 | 0 | - |
| 16 | 1 | 0 | - |
| 17 | 1 | 0 | - |
| 18 | 1 | 0 | - |
| 19 | 1 | 0 | - |
| 20 | 1 | 0 | - |
| 21 | 1 | 0 | - |
| 22 | 1 | 0 | - |
| 23 | 1 | 0 | - |
| 24 | 1 | 0 | - |
| 25 | 1 | 0 | - |
| 26 | 1 | 0 | - |
| 27 | 1 | 0 | - |
| 28 | 1 | 0 | - |
| 29 | 1 | 0 | - |
| 30 | 1 | 0 | - |
| 31 | 1 | 0 | - |
| 32 | 1 | 0 | - |
| 33 | 1 | 0 | - |
| 34 | 1 | 0 | - |
| 35 | 1 | 0 | - |
| 36 | 1 | 0 | - |
| 37 | 1 | 0 | - |
| 38 | 1 | 0 | - |
| 39 | 1 | 0 | - |
| 40 | 1 | 0 | - |
| 41 | 1 | 0 | - |
| 42 | 1 | 0 | - |
| 43 | 1 | 0 | - |
| 44 | 1 | 0 | - |
| 45 | 1 | 0 | - |
| 46 | 1 | 0 | - |
| 47 | 1 | 0 | - |
| 48 | 1 | 0 | - |
| 49 | 1 | 0 | - |
| 50 | 1 | 0 | - |
| 51 | 1 | 0 | - |
| 52 | 1 | 0 | - |
| 53 | 1 | 0 | - |
| 54 | 1 | 0 | - |
| 55 | 1 | 0 | - |
| 56 | 1 | 0 | - |
| 57 | 1 | 0 | - |
| 58 | 1 | 0 | - |
| 59 | 1 | 0 | - |
| 60 | 1 | 0 | - |
| 61 | 1 | 0 | - |
| 62 | 1 | 0 | - |
| 63 | 1 | 0 | - |
| 64 | 1 | 0 | - |
| 65 | 1 | 0 | - |
| 66 | 1 | 0 | - |
| 67 | 1 | 0 | - |
| 68 | 1 | 0 | - |
| 69 | 1 | 0 | - |
| 70 | 1 | 0 | - |
| 71 | 1 | 0 | - |
| 72 | 1 | 0 | - |
| 73 | 1 | 0 | - |
| 74 | 1 | 0 | - |
| 75 | 1 | 0 | - |
| 76 | 1 | 0 | - |
| 77 | 1 | 0 | - |
| 78 | 1 | 0 | - |
| 79 | 1 | 0 | - |
| 80 | 1 | 0 | - |
| 81 | 1 | 0 | - |
| 82 | 1 | 0 | - |
| 83 | 1 | 0 | - |
| 84 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

1 designs evaluated on the search conditions, 0 distinct structures (excluding the reference).

## Selected design

**c0000**: FBR reference (4x Schottky, 2.2 uF) (origin reference, topology 3b1b75bd21b9)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 2.2e-06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | vout_min | 0.56 | >= 1.8 | -0.69 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.558 | >= 1.8 | -0.69 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | settled | 0.0449 | <= 0.02 | -1.24 |
| search | S4 | vout_min | 0.334 | >= 1.8 | -0.81 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 0.573 | >= 1.8 | -0.68 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 0.459 | >= 1.8 | -0.75 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.447 | >= 1.8 | -0.75 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 0.716 | >= 1.8 | -0.60 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | settled | 0.0539 | <= 0.02 | -1.69 |
| heldout | H4 | vout_min | 0.438 | >= 1.8 | -0.76 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2132 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 12548 s |
| simulation wall time | 2131 s |
| screening simulations | 3003 |
| screening wall time | 1983 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 250 / 0 / 0 |
| structures / passed the screen | 250 / 0 |

Value sizing runs while the model is thinking, so model and simulation times overlap.

## Files

| file | contents |
|---|---|
| selected/circuit.json, selected/<cond>.net | selected design and its exact netlist for every condition |
| proposals.csv | every design the model proposed and what happened to it (screen powers) |
| candidates.csv | every design evaluated (one row per design and condition set) |
| robust.json, reference_screen.json | Monte Carlo result; the reference's screen powers |
| measurements.csv | every measurement, per design and condition |
| checks.csv | every pass/fail decision with margin |
| candidates/<id>/circuit.json | each design's circuit |
| llm/iter-NN-a.json | prompts, replies and model reasoning (NN = round) |
| events.jsonl | timeline of the run |
| sims/<hash>/ | LTspice netlists, logs and waveforms |
| timing.json, outcome.json, spec.json, config.json | timing, result, spec and settings |
