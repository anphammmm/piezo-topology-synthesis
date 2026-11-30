# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/random/seed9`. Stop reason: **sim_budget**. Selected design: **c0042** (random-054).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 1.8 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.02 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.15 s | cold start: first time output reaches 1.8 V |
| settled | dv | <= 0.01 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 50 | 100 | 25 | 330 | 27 |
| S2 | search | heavy load | 50 | 100 | 25 | 150 | 27 |
| S3 | search | strong excitation, light load | 100 | 100 | 25 | 2.2e+03 | 27 |
| S4 | search | weak excitation | 30 | 100 | 25 | 1e+03 | 27 |
| S5 | search | low frequency | 40 | 80 | 25 | 470 | 27 |
| S6 | search | Cp +20 %, hot | 50 | 100 | 30 | 330 | 60 |
| H1 | held-out | weak excitation, mid load | 35 | 100 | 25 | 470 | 27 |
| H2 | held-out | high frequency, Cp −15 % | 60 | 120 | 21.2 | 220 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 120 | 100 | 25 | 1e+04 | -20 |
| H4 | held-out | hot, heavy load | 50 | 100 | 25 | 200 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | random-001 | new_topology | fb5f2c3638af | screen_failed | S2 -189 % S4 -1136 % S6 -522 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -117912 % S4 -786082 % S6 -264898 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -148 % S4 -731 % S6 -335 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 0833d9277817 | screen_failed | S2 -21512 % S4 -143415 % S6 -47327 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 10982d523eda | screen_failed | S2 -109895 % S4 -732632 % S6 -248998 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | c14cc0229076 | screen_failed | S2 -124522 % S4 -830149 % S6 -273949 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 3483780d3328 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 95ef9fa860e2 | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e5fbfac0916a | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | e1ce60aa16f5 | screen_failed | S2 -100 % S4 -319 % S6 -205 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | e7251e5d2c2b | screen_failed |  | - | - | - | sim_failed |
| 4 | 3 | random-012 | new_topology | 564be67efecb | screen_failed | S2 -138247 % S4 -921645 % S6 -304143 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 824b2c396d88 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | e858381ab6a5 | screen_failed | S2 -1 % S4 -8 % S6 -16 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | a974bfa6bbd7 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 652a7d5fa3d8 | screen_failed | S2 -65446 % S4 -436309 % S6 -160902 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 717bfbfedb53 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 1517ee8aecc2 | screen_failed | S2 -5 % S4 -36 % S6 -12 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 6b682a3b59a5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | c95fc415f27a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | d638e3e6ae0f | screen_failed | S2 -1 % S4 -6 % S6 -28 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 1e65214a4761 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 6ce55234995f | screen_failed | S2 -5 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 61d3dbec58c5 | screen_failed | S2 -144985 % S4 -966565 % S6 -318967 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 21e9028870c6 | screen_failed | S2 -109308 % S4 -728719 % S6 -240477 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | b82134135004 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 5391b09e1ba0 | screen_failed | S2 -115777 % S4 -771845 % S6 -262294 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 4e7df0981849 | screen_failed | S2 -98684 % S4 -657895 % S6 -217105 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | e788122eb1bc | screen_failed | S2 -134700 % S4 -897997 % S6 -296339 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 4741dd3f5861 | screen_failed | S2 -193 % S4 -1280 % S6 -445 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 413cf6a5e629 | screen_failed | S2 -105075 % S4 -700503 % S6 -231166 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | efd47d640ade | screen_failed | S2 -39151 % S4 -261009 % S6 -103584 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | ef70038a913c | screen_failed | S2 -9 % S4 -61 % S6 -21 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 657be0b18c14 | screen_failed | S2 -142752 % S4 -951677 % S6 -314064 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 485c6d048da9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 6afe49c143a4 | screen_failed | S2 -6 % S4 -38 % S6 -27 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | bc6091a811ba | screen_failed | S2 -107635 % S4 -717566 % S6 -236797 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | b6f6e77246d0 | screen_failed | S2 -15 % S4 -101 % S6 -35 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 40cca69dae2a | screen_failed | S2 -23 % S4 -153 % S6 -50 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | bb70a18d49bc | screen_failed | S2 -144949 % S4 -966326 % S6 -318888 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 8439bda77336 | screen_failed | S2 -1903 % S4 -12685 % S6 -4199 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 5032a98cf4c7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 37a08305bbbf | screen_failed |  | - | - | - | sim_failed |
| 15 | 2 | random-044 | new_topology | 08fd52ac351b | screen_failed | S2 -134892 % S4 -899278 % S6 -296762 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 6c9faec52cab | screen_failed | S2 -101 % S4 -673 % S6 -231 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 16c22ebbd210 | screen_failed | S2 -67 % S4 -188 % S6 -150 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | d3827692d185 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 21e2ff69ed56 | screen_failed | S2 -23 % S4 -153 % S6 -50 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 617435af2c40 | screen_failed | S2 -48 % S4 -323 % S6 -111 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 21e955b1f32f | screen_failed | S2 -145364 % S4 -969095 % S6 -319802 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | c4c135c002a7 | screen_failed | S2 -73 % S4 -484 % S6 -172 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | b888b3c5e4e2 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | dce0f7d3ed81 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 04f346d65e93 | evaluated | S2 80 % S4 187 % S6 153 % | c0001 | 0/6 | 10.71 | underpower / ripple |
| 19 | 1 | random-055 | new_topology | 7cea3a1b4f43 | screen_failed | S2 -73065 % S4 -487098 % S6 -166470 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | eb15824903b0 | screen_failed | S2 -136814 % S4 -912090 % S6 -300990 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 06936fa1435e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 1d55afe52258 | screen_failed | S2 -146308 % S4 -975389 % S6 -321878 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 7820498b14ba | screen_failed | S2 -332 % S4 -2213 % S6 -744 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 3c8901e815de | screen_failed | S2 -127562 % S4 -850415 % S6 -280637 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 999ba480b13b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 22d8087595d7 | screen_failed | S2 -15308 % S4 -102051 % S6 -33677 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | b64ddf63cd43 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 116063db1c07 | screen_failed | S2 -146824 % S4 -978827 % S6 -323013 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 2291860ab3d8 | screen_failed | S2 -260 % S4 -1732 % S6 -572 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 037277c22657 | screen_failed | S2 -1526 % S4 -10174 % S6 -3490 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 62d542fc4a80 | screen_failed | S2 -47086 % S4 -313905 % S6 -116060 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | aee512aa41aa | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 1e9fee987ca6 | screen_failed | S2 -1702 % S4 -11347 % S6 -3745 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 8da28b59fa2a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 6cbd80438373 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | ec877980eebd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | f11dbe05669f | screen_failed | S2 -89597 % S4 -597315 % S6 -206480 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | aada1beaf5cb | screen_failed | S2 -148507 % S4 -990046 % S6 -326715 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 033173f24c31 | screen_failed | S2 -139023 % S4 -926822 % S6 -305851 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 6e35f410986e | screen_failed | S2 -1 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 7893228d0dc0 | screen_failed | S2 -27 % S4 -180 % S6 -75 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 0b5b6eb4e267 | screen_failed | S2 -76207 % S4 -508047 % S6 -175688 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | a81c59611232 | screen_failed | S2 -71210 % S4 -474734 % S6 -162140 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | bf0fa6b703c5 | screen_failed | S2 -145522 % S4 -970146 % S6 -320148 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 3ba7feb28026 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 0ca2af78f15b | screen_failed | S2 -143341 % S4 -955591 % S6 -315349 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | b14d293ee704 | screen_failed | S2 -145552 % S4 -970337 % S6 -320215 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | a8e5c087af77 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | be2c694138a2 | screen_failed | S2 -80 % S4 -234 % S6 -165 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 2d12ef82461f | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | a4064a891ec1 | screen_failed | S2 -974 % S4 -6509 % S6 -2358 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 6aac3a6c0146 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 2f8617c45dd0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | f0737330dfef | screen_failed | S2 -143950 % S4 -959668 % S6 -316691 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 7b0f9a9bcc79 | screen_failed | S2 -175 % S4 -1166 % S6 -415 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | baa58d03fc64 | screen_failed | S2 -45 % S4 -262 % S6 -100 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 5648e97f4dd5 | screen_failed | S2 -19 % S4 -131 % S6 -56 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 6fece057c9cc | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | b349c620bdec | screen_failed | S2 -100322 % S4 -668812 % S6 -227337 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f07610bc8494 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 538e58f308c1 | screen_failed | S2 -21 % S4 -140 % S6 -59 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | aa2655f2d875 | screen_failed | S2 -6 % S4 -40 % S6 -13 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 06ae8da32f1f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | fd57660d2727 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 829b593d3bcc | screen_failed | S2 -34245 % S4 -228301 % S6 -90511 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | cc8f91ba29dd | screen_failed | S2 -222 % S4 -1477 % S6 -488 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 92cf258c58fb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 30a834dc538c | screen_failed | S2 -53472 % S4 -356478 % S6 -121859 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 1ee7fd83ee19 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 740fd14102c0 | screen_failed | S2 -86 % S4 -508 % S6 -212 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 036686b9609d | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 2e6acdfdac8a | screen_failed | S2 -16 % S4 -105 % S6 -35 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | bee9125c0e59 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 2c9a9db04d73 | screen_failed | S2 -45 % S4 -302 % S6 -99 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | f314adf8db73 | screen_failed | S2 -143884 % S4 -959229 % S6 -316546 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 7b8cf79ce3b0 | screen_failed | S2 -135653 % S4 -904355 % S6 -298437 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 35ccd48f3567 | screen_failed | S2 -141923 % S4 -946154 % S6 -312231 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 7572d09ad23b | screen_failed | S2 -64629 % S4 -430859 % S6 -149047 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 54f851546cd0 | screen_failed | S2 -109963 % S4 -733088 % S6 -241919 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 1e0dcdc8d0f6 | screen_failed | S2 -1678 % S4 -11187 % S6 -3692 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | dd1163e9310e | screen_failed | S2 -20 % S4 -131 % S6 -44 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | b988dd3750c3 | screen_failed | S2 -148244 % S4 -988290 % S6 -326136 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | c474b253ff87 | screen_failed | S2 -23494 % S4 -156627 % S6 -51690 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | a3dbf19e6300 | screen_failed | S2 -1670 % S4 -11129 % S6 -3880 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 88a7925c108e | screen_failed | S2 -116068 % S4 -773788 % S6 -261666 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 4c8008a89bb1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 0959f8cc7511 | screen_failed | S2 -9 % S4 -62 % S6 -21 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 889e8254a545 | screen_failed | S2 -771 % S4 -4995 % S6 -1779 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 2847addcfe17 | screen_failed | S2 -71622 % S4 -477482 % S6 -163090 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | e04baabf1262 | screen_failed | S2 -66167 % S4 -441116 % S6 -145568 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 30138eb15770 | screen_failed | S2 -65121 % S4 -434143 % S6 -147601 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | aa4571ddbc30 | screen_failed | S2 -1110 % S4 -7398 % S6 -2441 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 931cc75eedbe | screen_failed | S2 -17 % S4 -112 % S6 -37 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | a7b2407b533c | screen_failed |  | - | - | - | sim_failed |
| 44 | 2 | random-131 | new_topology | 8a96f9dacb1a | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 274c97dd38dd | screen_failed | S2 -98684 % S4 -657896 % S6 -217110 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | f1bdedd589e2 | screen_failed | S2 -2 % S4 -11 % S6 -3 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | fd8bb9883e70 | screen_failed | S2 -143470 % S4 -956464 % S6 -315633 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 29299e5dec1c | screen_failed | S2 -141615 % S4 -944097 % S6 -311552 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 3707d8785e12 | screen_failed |  | - | - | - | sim_failed |
| 46 | 2 | random-137 | new_topology | b6a8cc10586d | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 40d746aaa641 | screen_failed | S2 -6 % S4 -40 % S6 -13 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 444d7317f8f2 | screen_failed | S2 -135936 % S4 -906242 % S6 -299060 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | d8dde5103fab | screen_failed | S2 -146115 % S4 -974103 % S6 -321454 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 96141490877f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 308d7e62379b | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | a72f4bb3a61b | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | bcbfc0789e6f | screen_failed | S2 -5 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | dac52f4c6b27 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 65aa31417b79 | screen_failed | S2 -70896 % S4 -472638 % S6 -161441 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 58b840b34d49 | screen_failed | S2 -86519 % S4 -576795 % S6 -199403 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | ce9bad68699f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 0ed50b682890 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 5a5781dd3b4b | screen_failed | S2 -2733 % S4 -18217 % S6 -6012 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 03fefd4f1158 | screen_failed | S2 -92433 % S4 -616221 % S6 -218771 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | f5059dc19f8d | screen_failed | S2 -58863 % S4 -392422 % S6 -133775 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 35254dbe6815 | screen_failed | S2 -87576 % S4 -583838 % S6 -201832 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 15792cd2fb03 | screen_failed | S2 -70797 % S4 -471982 % S6 -161216 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 977fa9d41681 | screen_failed | S2 -26804 % S4 -178692 % S6 -73003 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | c09a44f0c69f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 023f4ac6f395 | screen_failed | S2 -69261 % S4 -461738 % S6 -157727 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 045449df1a20 | screen_failed | S2 -117986 % S4 -786575 % S6 -267315 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 167d1502c390 | screen_failed | S2 -11 % S4 -75 % S6 -25 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 2cd8f4421f72 | screen_failed | S2 -1219 % S4 -8128 % S6 -2696 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | b147aad3f753 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 3946fb023508 | screen_failed | S2 -162 % S4 -832 % S6 -355 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | ed0993df5d28 | screen_failed | S2 -139859 % S4 -932394 % S6 -307690 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | a57806098dbb | screen_failed | S2 -143502 % S4 -956679 % S6 -315704 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | bf67d4a9c137 | screen_failed | S2 -118780 % S4 -791866 % S6 -261573 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 349bf5224ea4 | screen_failed | S2 -146665 % S4 -977766 % S6 -322663 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | e19d8a81f2f8 | screen_failed | S2 -117929 % S4 -786195 % S6 -267175 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | bd7b8eef85a2 | screen_failed | S2 -10439 % S4 -69385 % S6 -22982 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | e419f323fff0 | screen_failed | S2 -9 % S4 -57 % S6 -18 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | b744ab7ee499 | screen_failed | S2 -123752 % S4 -825010 % S6 -278621 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | a5a648d47f8a | screen_failed | S2 -138439 % S4 -922924 % S6 -304565 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 49eb5670ff4a | screen_failed | S2 -3 % S4 -21 % S6 -20 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 638e15a683da | screen_failed | S2 -5 % S4 -32 % S6 -9 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 4c7623d5c471 | screen_failed | S2 -308 % S4 -2055 % S6 -678 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 5eb2a403b815 | screen_failed | S2 -78707 % S4 -524710 % S6 -181437 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | f482251983d4 | screen_failed |  | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 72061e3e4abf | screen_failed | S2 -1 % S4 -5 % S6 -15 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 28a41ea21974 | screen_failed | S2 -1239 % S4 -8233 % S6 -2799 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 2caa857a8e58 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 887cf5e57f9f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 72682f5ac1f3 | screen_failed | S2 -95866 % S4 -639106 % S6 -210910 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | 3b0849a90c70 | screen_failed | S2 -4 % S4 -29 % S6 -16 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | b32bf0d4c0f2 | screen_failed | S2 -121789 % S4 -811927 % S6 -267936 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 4a16ee55403d | screen_failed | S2 -62217 % S4 -414780 % S6 -141731 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 656039f00946 | screen_failed | S2 -111971 % S4 -746472 % S6 -253722 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 30b728a7788a | screen_failed | S2 -129 % S4 -859 % S6 -283 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 00c756f630c4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 843c341ef136 | screen_failed |  | - | - | - | sim_failed |
| 63 | 3 | random-189 | new_topology | f9d93709f1ab | screen_failed | S2 -21157 % S4 -141050 % S6 -55765 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 060e81d6af05 | screen_failed | S2 -143929 % S4 -959528 % S6 -316644 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 377acfb197d5 | screen_failed | S2 -0 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 08dde91a43f6 | screen_failed | S2 -7 % S4 -50 % S6 -16 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 0e50ba0fec71 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | e987a8b25fbc | screen_failed | S2 -138080 % S4 -920530 % S6 -303775 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | cac065f063f1 | screen_failed | S2 -37 % S4 -246 % S6 -94 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | b4d0762e7993 | screen_failed | S2 -34 % S4 -228 % S6 -75 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 079777c7c178 | screen_failed | S2 -5434 % S4 -36230 % S6 -11956 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 94ef6b4b1392 | screen_failed | S2 -144090 % S4 -960597 % S6 -316999 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 03e93eaef3d0 | screen_failed | S2 -144556 % S4 -963704 % S6 -318022 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 1376f8c3f59f | screen_failed |  | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 73524cb813f9 | screen_failed | S2 -1494 % S4 -10026 % S6 -3404 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 9ac812eefb49 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | 65c8a77fbef9 | screen_failed | S2 -119899 % S4 -799329 % S6 -263781 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | fd93818b08ad | screen_failed | S2 -2462 % S4 -16409 % S6 -5416 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | a3e4fdf61058 | screen_failed | S2 -27162 % S4 -181081 % S6 -73957 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 740d4060008d | screen_failed | S2 -53056 % S4 -353687 % S6 -129946 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 1edc228707d4 | screen_failed | S2 -146233 % S4 -974889 % S6 -321713 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 0716cb489477 | screen_failed | S2 -105085 % S4 -700565 % S6 -231190 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 3e353e8b3290 | screen_failed | S2 -1 % S4 -8 % S6 -16 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | a7ffa32e806e | screen_failed | S2 -761 % S4 -5076 % S6 -1675 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 21c46d1bee63 | screen_failed | S2 -122298 % S4 -815317 % S6 -269055 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 76ffeb8d3da0 | screen_failed | S2 -31890 % S4 -212598 % S6 -72379 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | af2e069c7e2a | screen_failed | S4 -93 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 0d9882597209 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | b90488414f22 | screen_failed | S2 -146146 % S4 -974308 % S6 -321522 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 6e2a5d623b54 | screen_failed | S2 -47225 % S4 -314847 % S6 -116441 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 20b2c557929f | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 9565c4d99b38 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | a1272ae75673 | screen_failed | S2 -8 % S4 -54 % S6 -18 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | e7f48b63bff7 | screen_failed | S2 -20 % S4 -128 % S6 -45 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | e4931db1e696 | screen_failed | S2 -6055 % S4 -40363 % S6 -13342 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 98c94626e305 | screen_failed | S2 -8 % S4 -52 % S6 -17 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | d086c61b2e8a | screen_failed | S2 -31 % S4 -206 % S6 -68 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 20a74ae9380a | screen_failed | S2 -64 % S4 -426 % S6 -157 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 7090a9486aef | screen_failed | S2 -142493 % S4 -949950 % S6 -313484 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-054 | 48 | 10.71 | 10.71 | c0027 | 0/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0042**: random-054 (origin size, topology 04f346d65e93)

```
D1 D n2 pzn DSCH
C1 C out pzp 4.7e-05
R1 R n1 out 5.36e+06
R2 R out n1 3.66e+04
L1 L n2 0 1e-05
D2 D pzn out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.35 | 3.25 | 3.27e+03 | 0.00193 | 11 | 28.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.2 | 3.22 | 3.22e+03 | 0.00205 | 20.4 | 31.1 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.51 | 3.33 | 3.51e+03 | 0.00126 | 2.12 | 91.3 | **FAIL** | ok | **FAIL** | ok | ok |
| S4 | 1.18 | 3.24 | 2.95e+03 | 0.00255 | 2.67 | 3.72 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.36 | 3.26 | 3.28e+03 | 0.0024 | 7.89 | 22.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.3 | 3.32 | 3.57e+03 | 0.00211 | 11.1 | 21.7 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.26 | 3.24 | 3.18e+03 | 0.00237 | 6.55 | 8.93 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.34 | 3.24 | 3.26e+03 | 0.00149 | 16.6 | 42 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 1.51 | 3.25 | 3.56e+03 | 0.00116 | 0.451 | 118 | **FAIL** | ok | **FAIL** | ok | ok |
| H4 | 1.19 | 3.35 | 3.9e+03 | 0.00194 | 18.7 | 31 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0042: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.35 | >= 1.8 | -0.25 |
| search | S1 | ripple | 3.27 | <= 0.02 | -162.56 |
| search | S2 | vout_min | 1.2 | >= 1.8 | -0.33 |
| search | S2 | ripple | 3.22 | <= 0.02 | -159.91 |
| search | S3 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S3 | ripple | 3.51 | <= 0.02 | -174.29 |
| search | S4 | vout_min | 1.18 | >= 1.8 | -0.34 |
| search | S4 | ripple | 2.95 | <= 0.02 | -146.42 |
| search | S5 | vout_min | 1.36 | >= 1.8 | -0.24 |
| search | S5 | ripple | 3.28 | <= 0.02 | -163.20 |
| search | S6 | vout_min | 1.3 | >= 1.8 | -0.28 |
| search | S6 | ripple | 3.57 | <= 0.02 | -177.38 |
| heldout | H1 | vout_min | 1.26 | >= 1.8 | -0.30 |
| heldout | H1 | ripple | 3.18 | <= 0.02 | -158.02 |
| heldout | H2 | vout_min | 1.34 | >= 1.8 | -0.26 |
| heldout | H2 | ripple | 3.26 | <= 0.02 | -161.98 |
| heldout | H3 | vout_min | 1.51 | >= 1.8 | -0.16 |
| heldout | H3 | ripple | 3.56 | <= 0.02 | -177.18 |
| heldout | H4 | vout_min | 1.19 | >= 1.8 | -0.34 |
| heldout | H4 | ripple | 3.9 | <= 0.02 | -194.14 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2275 s |
| model calls | 75 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 13244 s |
| simulation wall time | 2273 s |
| screening simulations | 2703 |
| screening wall time | 1886 s |
| value sizing wall time | 236 s |
| designs proposed / invalid / duplicate | 225 / 0 / 0 |
| structures / passed the screen | 225 / 1 |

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
