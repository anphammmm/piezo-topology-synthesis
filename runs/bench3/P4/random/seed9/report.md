# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/random/seed9`. Stop reason: **sim_budget**. Selected design: **c0034** (random-054).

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
| S1 | search | nominal | 50 | 100 | 25 | 330 | 27 |
| S2 | search | low frequency, mid load | 25 | 50 | 25 | 680 | 27 |
| S3 | search | high frequency, small Cp, light load | 100 | 200 | 17.5 | 4.7e+03 | 27 |
| S4 | search | low frequency, large Cp | 25 | 50 | 32.5 | 1e+03 | 27 |
| S5 | search | high frequency, large Cp, heavy load | 100 | 200 | 32.5 | 150 | 27 |
| S6 | search | hot, heavy load | 50 | 100 | 25 | 200 | 85 |
| H1 | held-out | 75 Hz, Cp +12 % | 37.5 | 75 | 28 | 470 | 27 |
| H2 | held-out | 150 Hz, Cp -20 % | 75 | 150 | 20 | 220 | 27 |
| H3 | held-out | 200 Hz, strong, open load, cold | 120 | 200 | 17.5 | 1e+04 | -20 |
| H4 | held-out | 60 Hz, Cp +20 %, warm | 30 | 60 | 30 | 470 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | random-001 | new_topology | fb5f2c3638af | screen_failed | S2 -438 % S4 -885 % S6 -255 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -534534 % S4 -786079 % S6 -163083 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -478 % S4 -692 % S6 -217 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 0833d9277817 | screen_failed | S2 -97522 % S4 -143415 % S6 -28683 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 10982d523eda | screen_failed | S2 -498190 % S4 -732632 % S6 -154254 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | c14cc0229076 | screen_failed | S2 -564500 % S4 -830147 % S6 -166030 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 3483780d3328 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 95ef9fa860e2 | screen_failed | S2 -20 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e5fbfac0916a | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | e1ce60aa16f5 | screen_failed | S2 -237 % S4 -316 % S6 -133 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | e7251e5d2c2b | screen_failed |  | - | - | - | sim_failed |
| 4 | 3 | random-012 | new_topology | 564be67efecb | screen_failed | S2 -626718 % S4 -921645 % S6 -184329 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 824b2c396d88 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | e858381ab6a5 | screen_failed | S2 -5 % S4 -8 % S6 -51 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | a974bfa6bbd7 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 652a7d5fa3d8 | screen_failed | S2 -296690 % S4 -436309 % S6 -105326 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 717bfbfedb53 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 1517ee8aecc2 | screen_failed | S2 -22 % S4 -32 % S6 -7 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 6b682a3b59a5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | c95fc415f27a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | d638e3e6ae0f | screen_failed | S2 -4 % S4 -6 % S6 -95 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 1e65214a4761 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 6ce55234995f | screen_failed | S2 -22 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 61d3dbec58c5 | screen_failed | S2 -657265 % S4 -966565 % S6 -193313 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 21e9028870c6 | screen_failed | S2 -495529 % S4 -728719 % S6 -145744 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | b82134135004 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 5391b09e1ba0 | screen_failed | S2 -524766 % S4 -771715 % S6 -162478 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 4e7df0981849 | screen_failed | S2 -447368 % S4 -657895 % S6 -131579 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | e788122eb1bc | screen_failed | S2 -610628 % S4 -897983 % S6 -179599 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 4741dd3f5861 | screen_failed | S2 -447 % S4 -693 % S6 -257 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 413cf6a5e629 | screen_failed | S2 -475640 % S4 -699471 % S6 -140101 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | efd47d640ade | screen_failed | S2 -177490 % S4 -261014 % S6 -70864 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | ef70038a913c | screen_failed | S2 -41 % S4 -61 % S6 -13 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 657be0b18c14 | screen_failed | S2 -647141 % S4 -951677 % S6 -190364 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 485c6d048da9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 6afe49c143a4 | screen_failed | S2 -29 % S4 -41 % S6 -58 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | bc6091a811ba | screen_failed | S2 -487874 % S4 -717462 % S6 -143513 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | b6f6e77246d0 | screen_failed | S2 -44 % S4 -75 % S6 -17 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 40cca69dae2a | screen_failed | S2 -62 % S4 -91 % S6 -31 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | bb70a18d49bc | screen_failed | S2 -657101 % S4 -966324 % S6 -193265 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 8439bda77336 | screen_failed | S2 -4324 % S4 -6359 % S6 -2585 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 5032a98cf4c7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 37a08305bbbf | screen_failed |  | - | - | - | sim_failed |
| 15 | 2 | random-044 | new_topology | 08fd52ac351b | screen_failed | S2 -611509 % S4 -899278 % S6 -179856 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 6c9faec52cab | screen_failed | S2 -457 % S4 -673 % S6 -144 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 16c22ebbd210 | screen_failed | S2 -166 % S4 -196 % S6 -170 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | d3827692d185 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 21e2ff69ed56 | screen_failed | S2 -98 % S4 -144 % S6 -31 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 617435af2c40 | screen_failed | S2 -119 % S4 -185 % S6 -65 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 21e955b1f32f | screen_failed | S2 -658984 % S4 -969095 % S6 -193820 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | c4c135c002a7 | screen_failed | S2 -177 % S4 -260 % S6 -144 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | b888b3c5e4e2 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | dce0f7d3ed81 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 04f346d65e93 | evaluated | S2 183 % S4 218 % S6 90 % | c0001 | 0/6 | 10.74 | underpower / ripple |
| 19 | 1 | random-055 | new_topology | 7cea3a1b4f43 | screen_failed | S2 -331078 % S4 -486879 % S6 -103559 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | eb15824903b0 | screen_failed | S2 -620221 % S4 -912090 % S6 -182418 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 06936fa1435e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 1d55afe52258 | screen_failed | S2 -663264 % S4 -975389 % S6 -195078 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 7820498b14ba | screen_failed | S2 -763 % S4 -1122 % S6 -493 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 3c8901e815de | screen_failed | S2 -577665 % S4 -849508 % S6 -170083 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 999ba480b13b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 22d8087595d7 | screen_failed | S2 -69395 % S4 -102051 % S6 -20410 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | b64ddf63cd43 | screen_failed | S2 -2 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 116063db1c07 | screen_failed | S2 -665602 % S4 -978827 % S6 -195765 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 2291860ab3d8 | screen_failed | S2 -598 % S4 -880 % S6 -346 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 037277c22657 | screen_failed | S2 -6918 % S4 -10173 % S6 -2209 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 62d542fc4a80 | screen_failed | S2 -213298 % S4 -313667 % S6 -76116 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | aee512aa41aa | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 1e9fee987ca6 | screen_failed | S2 -7716 % S4 -11347 % S6 -2269 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 8da28b59fa2a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 6cbd80438373 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | ec877980eebd | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | f11dbe05669f | screen_failed | S2 -406174 % S4 -597315 % S6 -129474 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | aada1beaf5cb | screen_failed | S2 -673231 % S4 -990046 % S6 -198010 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 033173f24c31 | screen_failed | S2 -630239 % S4 -926822 % S6 -185364 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 6e35f410986e | screen_failed | S2 -3 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 7893228d0dc0 | screen_failed | S2 -72 % S4 -105 % S6 -86 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 0b5b6eb4e267 | screen_failed | S2 -345472 % S4 -508047 % S6 -110194 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | a81c59611232 | screen_failed | S2 -322820 % S4 -474735 % S6 -100822 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | bf0fa6b703c5 | screen_failed | S2 -659699 % S4 -970146 % S6 -194029 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 3ba7feb28026 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 0ca2af78f15b | screen_failed | S2 -649744 % S4 -955506 % S6 -191119 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | b14d293ee704 | screen_failed | S2 -659828 % S4 -970335 % S6 -194069 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | a8e5c087af77 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | be2c694138a2 | screen_failed | S2 -192 % S4 -237 % S6 -134 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 2d12ef82461f | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | a4064a891ec1 | screen_failed | S2 -2350 % S4 -3467 % S6 -1528 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 6aac3a6c0146 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 2f8617c45dd0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | f0737330dfef | screen_failed | S2 -652557 % S4 -959642 % S6 -191934 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 7b0f9a9bcc79 | screen_failed | S2 -793 % S4 -1166 % S6 -297 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | baa58d03fc64 | screen_failed | S2 -113 % S4 -164 % S6 -62 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 5648e97f4dd5 | screen_failed | S2 -55 % S4 -81 % S6 -73 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 6fece057c9cc | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | b349c620bdec | screen_failed | S2 -454792 % S4 -668812 % S6 -140849 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f07610bc8494 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 538e58f308c1 | screen_failed | S2 -73 % S4 -107 % S6 -75 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | aa2655f2d875 | screen_failed | S2 -27 % S4 -40 % S6 -8 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 06ae8da32f1f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | fd57660d2727 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 829b593d3bcc | screen_failed | S2 -154204 % S4 -226771 % S6 -62428 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | cc8f91ba29dd | screen_failed | S2 -522 % S4 -768 % S6 -296 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 92cf258c58fb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 30a834dc538c | screen_failed | S2 -242362 % S4 -356413 % S6 -75822 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 1ee7fd83ee19 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 740fd14102c0 | screen_failed | S2 -205 % S4 -327 % S6 -129 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 036686b9609d | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 2e6acdfdac8a | screen_failed | S2 -45 % S4 -67 % S6 -21 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | bee9125c0e59 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 2c9a9db04d73 | screen_failed | S2 -110 % S4 -164 % S6 -60 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | f314adf8db73 | screen_failed | S2 -652275 % S4 -959228 % S6 -191849 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 7b8cf79ce3b0 | screen_failed | S2 -614962 % S4 -904355 % S6 -180871 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 35ccd48f3567 | screen_failed | S2 -643385 % S4 -946154 % S6 -189231 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 7572d09ad23b | screen_failed | S2 -292930 % S4 -430780 % S6 -93507 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 54f851546cd0 | screen_failed | S2 -498500 % S4 -733088 % S6 -146618 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 1e0dcdc8d0f6 | screen_failed | S2 -7607 % S4 -11187 % S6 -2239 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | dd1163e9310e | screen_failed | S2 -54 % S4 -80 % S6 -27 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | b988dd3750c3 | screen_failed | S2 -672037 % S4 -988290 % S6 -197658 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | c474b253ff87 | screen_failed | S2 -106506 % S4 -156627 % S6 -31327 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | a3dbf19e6300 | screen_failed | S2 -7566 % S4 -11126 % S6 -2450 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 88a7925c108e | screen_failed | S2 -526176 % S4 -773788 % S6 -161509 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 4c8008a89bb1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 0959f8cc7511 | screen_failed | S2 -31 % S4 -45 % S6 -13 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 889e8254a545 | screen_failed | S2 -1801 % S4 -2643 % S6 -1135 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 2847addcfe17 | screen_failed | S2 -324684 % S4 -477477 % S6 -101421 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | e04baabf1262 | screen_failed | S2 -299959 % S4 -441116 % S6 -88223 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 30138eb15770 | screen_failed | S2 -294876 % S4 -433641 % S6 -91462 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | aa4571ddbc30 | screen_failed | S2 -4059 % S4 -5969 % S6 -1480 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 931cc75eedbe | screen_failed | S2 -48 % S4 -70 % S6 -23 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | a7b2407b533c | screen_failed |  | - | - | - | sim_failed |
| 44 | 2 | random-131 | new_topology | 8a96f9dacb1a | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 274c97dd38dd | screen_failed | S2 -447369 % S4 -657896 % S6 -131595 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | f1bdedd589e2 | screen_failed | S2 -7 % S4 -11 % S6 -2 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | fd8bb9883e70 | screen_failed | S2 -650396 % S4 -956464 % S6 -191293 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 29299e5dec1c | screen_failed | S2 -641986 % S4 -944097 % S6 -188819 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 3707d8785e12 | screen_failed |  | - | - | - | sim_failed |
| 46 | 2 | random-137 | new_topology | b6a8cc10586d | screen_failed | S2 -2 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 40d746aaa641 | screen_failed | S2 -27 % S4 -40 % S6 -8 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 444d7317f8f2 | screen_failed | S2 -616244 % S4 -906242 % S6 -181249 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | d8dde5103fab | screen_failed | S2 -662390 % S4 -974103 % S6 -194821 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 96141490877f | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 308d7e62379b | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | a72f4bb3a61b | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | bcbfc0789e6f | screen_failed | S2 -22 % S4 -32 % S6 -7 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | dac52f4c6b27 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 65aa31417b79 | screen_failed | S2 -321394 % S4 -472638 % S6 -100398 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 58b840b34d49 | screen_failed | S2 -392221 % S4 -576795 % S6 -125044 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | ce9bad68699f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 0ed50b682890 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 5a5781dd3b4b | screen_failed | S2 -6204 % S4 -9123 % S6 -3643 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 03fefd4f1158 | screen_failed | S2 -419030 % S4 -616221 % S6 -139708 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | f5059dc19f8d | screen_failed | S2 -266847 % S4 -392421 % S6 -83073 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 35254dbe6815 | screen_failed | S2 -397006 % S4 -583832 % S6 -126566 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 15792cd2fb03 | screen_failed | S2 -320948 % S4 -471982 % S6 -100254 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 977fa9d41681 | screen_failed | S2 -121510 % S4 -178691 % S6 -50782 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | c09a44f0c69f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 023f4ac6f395 | screen_failed | S2 -313982 % S4 -461738 % S6 -98089 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 045449df1a20 | screen_failed | S2 -534870 % S4 -786573 % S6 -165589 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 167d1502c390 | screen_failed | S2 -35 % S4 -51 % S6 -15 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 2cd8f4421f72 | screen_failed | S2 -2775 % S4 -4079 % S6 -1674 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | b147aad3f753 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 3946fb023508 | screen_failed | S2 -577 % S4 -833 % S6 -268 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | ed0993df5d28 | screen_failed | S2 -634027 % S4 -932392 % S6 -186479 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | a57806098dbb | screen_failed | S2 -650541 % S4 -956679 % S6 -191336 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | bf67d4a9c137 | screen_failed | S2 -536976 % S4 -789671 % S6 -158855 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 349bf5224ea4 | screen_failed | S2 -664881 % S4 -977766 % S6 -195553 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | e19d8a81f2f8 | screen_failed | S2 -534609 % S4 -786190 % S6 -165503 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | bd7b8eef85a2 | screen_failed | S2 -32842 % S4 -48329 % S6 -13971 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | e419f323fff0 | screen_failed | S2 -29 % S4 -42 % S6 -11 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | b744ab7ee499 | screen_failed | S2 -560041 % S4 -823590 % S6 -171842 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | a5a648d47f8a | screen_failed | S2 -627588 % S4 -922924 % S6 -184585 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 49eb5670ff4a | screen_failed | S2 -14 % S4 -21 % S6 -53 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 638e15a683da | screen_failed | S2 -20 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 4c7623d5c471 | screen_failed | S2 -1355 % S4 -1992 % S6 -411 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 5eb2a403b815 | screen_failed | S2 -356803 % S4 -524710 % S6 -113795 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | f482251983d4 | screen_failed |  | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 72061e3e4abf | screen_failed | S2 -3 % S4 -5 % S6 -48 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 28a41ea21974 | screen_failed | S2 -2816 % S4 -4157 % S6 -1769 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 2caa857a8e58 | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 887cf5e57f9f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 72682f5ac1f3 | screen_failed | S2 -434592 % S4 -639106 % S6 -127838 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | 3b0849a90c70 | screen_failed | S2 -20 % S4 -29 % S6 -28 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | b32bf0d4c0f2 | screen_failed | S2 -552108 % S4 -811923 % S6 -162386 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 4a16ee55403d | screen_failed | S2 -282051 % S4 -414780 % S6 -88161 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 656039f00946 | screen_failed | S2 -507601 % S4 -746472 % S6 -157246 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 30b728a7788a | screen_failed | S2 -584 % S4 -859 % S6 -172 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 00c756f630c4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 843c341ef136 | screen_failed |  | - | - | - | sim_failed |
| 63 | 3 | random-189 | new_topology | f9d93709f1ab | screen_failed | S2 -90474 % S4 -133059 % S6 -38113 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 060e81d6af05 | screen_failed | S2 -652479 % S4 -959528 % S6 -191906 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 377acfb197d5 | screen_failed | S2 -2 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 08dde91a43f6 | screen_failed | S2 -27 % S4 -39 % S6 -10 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 0e50ba0fec71 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | e987a8b25fbc | screen_failed | S2 -625961 % S4 -920530 % S6 -184106 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | cac065f063f1 | screen_failed | S2 -94 % S4 -138 % S6 -96 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | b4d0762e7993 | screen_failed | S2 -155 % S4 -228 % S6 -46 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 079777c7c178 | screen_failed | S2 -12328 % S4 -18129 % S6 -7246 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 94ef6b4b1392 | screen_failed | S2 -653203 % S4 -960593 % S6 -192124 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 03e93eaef3d0 | screen_failed | S2 -655318 % S4 -963703 % S6 -192741 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 1376f8c3f59f | screen_failed |  | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 73524cb813f9 | screen_failed | S2 -3424 % S4 -5056 % S6 -2107 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 9ac812eefb49 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | 65c8a77fbef9 | screen_failed | S2 -543453 % S4 -799194 % S6 -159869 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | fd93818b08ad | screen_failed | S2 -5590 % S4 -8221 % S6 -3283 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | a3e4fdf61058 | screen_failed | S2 -122991 % S4 -180870 % S6 -51437 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 740d4060008d | screen_failed | S2 -236419 % S4 -347674 % S6 -84871 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 1edc228707d4 | screen_failed | S2 -662925 % S4 -974889 % S6 -194978 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 0716cb489477 | screen_failed | S2 -476383 % S4 -700563 % S6 -140127 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 3e353e8b3290 | screen_failed | S2 -5 % S4 -8 % S6 -49 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | a7ffa32e806e | screen_failed | S2 -3452 % S4 -5076 % S6 -1015 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 21c46d1bee63 | screen_failed | S2 -554414 % S4 -815314 % S6 -163064 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 76ffeb8d3da0 | screen_failed | S2 -144566 % S4 -212598 % S6 -44894 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | af2e069c7e2a | screen_failed |  | - | - | - | sim_failed |
| 72 | 1 | random-214 | new_topology | 0d9882597209 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | b90488414f22 | screen_failed | S2 -662530 % S4 -974308 % S6 -194862 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 6e2a5d623b54 | screen_failed | S2 -214092 % S4 -314842 % S6 -76372 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 20b2c557929f | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 9565c4d99b38 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | a1272ae75673 | screen_failed | S2 -28 % S4 -42 % S6 -11 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | e7f48b63bff7 | screen_failed | S2 -83 % S4 -121 % S6 -29 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | e4931db1e696 | screen_failed | S2 -26977 % S4 -39674 % S6 -8088 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 98c94626e305 | screen_failed | S2 -35 % S4 -52 % S6 -10 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | d086c61b2e8a | screen_failed | S2 -80 % S4 -117 % S6 -41 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 20a74ae9380a | screen_failed | S2 -157 % S4 -231 % S6 -136 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 7090a9486aef | screen_failed | S2 -645966 % S4 -949950 % S6 -189990 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-054 | 48 | 10.74 | 10.75 | c0027 | 0/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0034**: random-054 (origin size, topology 04f346d65e93)

```
D1 D n2 pzn DSCH
C1 C out pzp 4.7e-05
R1 R n1 out 4.16e+06
R2 R out n1 1.17e+03
L1 L n2 0 1e-05
D2 D pzn out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.35 | 3.25 | 3.27e+03 | 0.00193 | 11 | 28.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.35 | 3.25 | 3.29e+03 | 0.00385 | 5.4 | 14.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.46 | 3.35 | 3.76e+03 | 0.000748 | 0.973 | 74.9 | **FAIL** | ok | **FAIL** | ok | ok |
| S4 | 1.35 | 3.26 | 3.31e+03 | 0.0044 | 3.53 | 8.26 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.27 | 3.24 | 3.23e+03 | 0.00113 | 21.4 | 34.1 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.19 | 3.35 | 3.9e+03 | 0.00194 | 18.7 | 31 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.31 | 3.25 | 3.28e+03 | 0.00273 | 7.36 | 16.1 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| H2 | 1.37 | 3.25 | 3.27e+03 | 0.00114 | 17.4 | 54.4 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 1.49 | 3.25 | 3.68e+03 | 0.000694 | 0.435 | 101 | **FAIL** | ok | **FAIL** | ok | ok |
| H4 | 1.23 | 3.33 | 3.87e+03 | 0.00351 | 7.88 | 13.6 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0034: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 3.27 | <= 0.05 | -64.43 |
| search | S2 | vout_min | 1.35 | >= 1.8 | -0.25 |
| search | S2 | ripple | 3.29 | <= 0.05 | -64.81 |
| search | S3 | vout_min | 1.46 | >= 1.8 | -0.19 |
| search | S3 | ripple | 3.76 | <= 0.05 | -74.20 |
| search | S4 | vout_min | 1.35 | >= 1.8 | -0.25 |
| search | S4 | ripple | 3.31 | <= 0.05 | -65.18 |
| search | S5 | vout_min | 1.27 | >= 1.8 | -0.29 |
| search | S5 | ripple | 3.23 | <= 0.05 | -63.63 |
| search | S6 | vout_min | 1.19 | >= 1.8 | -0.34 |
| search | S6 | ripple | 3.9 | <= 0.05 | -77.05 |
| heldout | H1 | vout_min | 1.31 | >= 1.8 | -0.27 |
| heldout | H1 | ripple | 3.28 | <= 0.05 | -64.54 |
| heldout | H1 | settled | 0.0593 | <= 0.02 | -1.96 |
| heldout | H2 | vout_min | 1.37 | >= 1.8 | -0.24 |
| heldout | H2 | ripple | 3.27 | <= 0.05 | -64.39 |
| heldout | H3 | vout_min | 1.49 | >= 1.8 | -0.17 |
| heldout | H3 | ripple | 3.68 | <= 0.05 | -72.56 |
| heldout | H4 | vout_min | 1.23 | >= 1.8 | -0.32 |
| heldout | H4 | ripple | 3.87 | <= 0.05 | -76.43 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2450 s |
| model calls | 75 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15146 s |
| simulation wall time | 2449 s |
| screening simulations | 2703 |
| screening wall time | 2008 s |
| value sizing wall time | 266 s |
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
