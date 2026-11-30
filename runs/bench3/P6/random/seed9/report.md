# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/random/seed9`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 2.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 2.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 60 | 47 | 1e+03 | 27 |
| S2 | search | heavy load | 60 | 60 | 47 | 470 | 27 |
| S3 | search | strong excitation, light load | 120 | 60 | 47 | 4.7e+03 | 27 |
| S4 | search | weak excitation | 40 | 60 | 47 | 2.2e+03 | 27 |
| S5 | search | low frequency | 45 | 45 | 47 | 1e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 60 | 56.4 | 1e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 50 | 60 | 47 | 1.5e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 70 | 40 | 680 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 60 | 47 | 1e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 60 | 47 | 680 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | random-001 | new_topology | fb5f2c3638af | screen_failed | S2 -653 % S4 -2891 % S6 -1683 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -383593 % S4 -1795540 % S6 -828221 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -467 % S4 -1814 % S6 -1016 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 0833d9277817 | screen_failed | S2 -67402 % S4 -315498 % S6 -143408 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 10982d523eda | screen_failed | S2 -364928 % S4 -1708172 % S6 -791906 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | c14cc0229076 | screen_failed | S2 -390169 % S4 -1826322 % S6 -830147 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 3483780d3328 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 95ef9fa860e2 | screen_failed | S2 -10 % S4 -48 % S6 -24 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e5fbfac0916a | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | e1ce60aa16f5 | screen_failed | S2 -315 % S4 -927 % S6 -649 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | e7251e5d2c2b | screen_failed |  | - | - | - | sim_failed |
| 4 | 3 | random-012 | new_topology | 564be67efecb | screen_failed | S2 -433173 % S4 -2027617 % S6 -921644 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 824b2c396d88 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | e858381ab6a5 | screen_failed | S2 -3 % S4 -16 % S6 -37 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | a974bfa6bbd7 | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 652a7d5fa3d8 | screen_failed | S2 -269128 % S4 -1259750 % S6 -609204 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 717bfbfedb53 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 1517ee8aecc2 | screen_failed | S2 -12 % S4 -56 % S6 -25 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 6b682a3b59a5 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | c95fc415f27a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | d638e3e6ae0f | screen_failed | S2 -2 % S4 -10 % S6 -61 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 1e65214a4761 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 6ce55234995f | screen_failed | S2 -12 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 61d3dbec58c5 | screen_failed | S2 -454286 % S4 -2126443 % S6 -966565 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 21e9028870c6 | screen_failed | S2 -342498 % S4 -1603183 % S6 -728719 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | b82134135004 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 5391b09e1ba0 | screen_failed | S2 -384512 % S4 -1799844 % S6 -834341 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 4e7df0981849 | screen_failed | S2 -309211 % S4 -1447369 % S6 -657895 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | e788122eb1bc | screen_failed | S2 -422053 % S4 -1975568 % S6 -897985 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 4741dd3f5861 | screen_failed | S2 -427 % S4 -1985 % S6 -968 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 413cf6a5e629 | screen_failed | S2 -328847 % S4 -1539285 % S6 -699675 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | efd47d640ade | screen_failed | S2 -200615 % S4 -939049 % S6 -465546 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | ef70038a913c | screen_failed | S2 -25 % S4 -119 % S6 -55 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 657be0b18c14 | screen_failed | S2 -447291 % S4 -2093700 % S6 -951749 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 485c6d048da9 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 6afe49c143a4 | screen_failed | S2 -12 % S4 -50 % S6 -51 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | bc6091a811ba | screen_failed | S2 -337239 % S4 -1578565 % S6 -717531 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | b6f6e77246d0 | screen_failed | S2 -104 % S4 -485 % S6 -251 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 40cca69dae2a | screen_failed | S2 -54 % S4 -253 % S6 -115 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | bb70a18d49bc | screen_failed | S2 -454173 % S4 -2125914 % S6 -966325 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 8439bda77336 | screen_failed | S2 -3579 % S4 -16753 % S6 -7644 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 5032a98cf4c7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 37a08305bbbf | screen_failed |  | - | - | - | sim_failed |
| 15 | 2 | random-044 | new_topology | 08fd52ac351b | screen_failed | S2 -422660 % S4 -1978411 % S6 -899277 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 6c9faec52cab | screen_failed | S2 -323 % S4 -1511 % S6 -706 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 16c22ebbd210 | screen_failed | S2 -176 % S4 -488 % S6 -382 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | d3827692d185 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 21e2ff69ed56 | screen_failed | S2 -65 % S4 -308 % S6 -140 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 617435af2c40 | screen_failed | S2 -105 % S4 -492 % S6 -230 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 21e955b1f32f | screen_failed | S2 -455474 % S4 -2132008 % S6 -969095 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | c4c135c002a7 | screen_failed | S2 -219 % S4 -1032 % S6 -496 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | b888b3c5e4e2 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | dce0f7d3ed81 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 04f346d65e93 | evaluated | S2 185 % S4 326 % S6 325 % | c0001 | 0/6 | 7.67 | underpower / ripple |
| 19 | 1 | random-055 | new_topology | 7cea3a1b4f43 | screen_failed | S2 -283262 % S4 -1325908 % S6 -614464 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | eb15824903b0 | screen_failed | S2 -428689 % S4 -2006596 % S6 -912098 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 06936fa1435e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 1d55afe52258 | screen_failed | S2 -458433 % S4 -2145855 % S6 -975389 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 7820498b14ba | screen_failed | S2 -853 % S4 -3994 % S6 -1846 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 3c8901e815de | screen_failed | S2 -399353 % S4 -1869314 % S6 -849688 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 999ba480b13b | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 22d8087595d7 | screen_failed | S2 -47964 % S4 -224513 % S6 -102051 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | b64ddf63cd43 | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 116063db1c07 | screen_failed | S2 -460049 % S4 -2153419 % S6 -978827 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 2291860ab3d8 | screen_failed | S2 -490 % S4 -2292 % S6 -1042 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 037277c22657 | screen_failed | S2 -4949 % S4 -23164 % S6 -10815 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 62d542fc4a80 | screen_failed | S2 -219065 % S4 -1025411 % S6 -492939 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | aee512aa41aa | screen_failed | S2 -10 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 1e9fee987ca6 | screen_failed | S2 -5330 % S4 -24947 % S6 -11339 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 8da28b59fa2a | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 6cbd80438373 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | ec877980eebd | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | f11dbe05669f | screen_failed | S2 -325817 % S4 -1525102 % S6 -713096 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | aada1beaf5cb | screen_failed | S2 -465322 % S4 -2178101 % S6 -990046 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 033173f24c31 | screen_failed | S2 -435607 % S4 -2039010 % S6 -926823 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 6e35f410986e | screen_failed | S2 -2 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 7893228d0dc0 | screen_failed | S2 -77 % S4 -359 % S6 -196 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 0b5b6eb4e267 | screen_failed | S2 -276451 % S4 -1294026 % S6 -605244 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | a81c59611232 | screen_failed | S2 -279752 % S4 -1309475 % S6 -606534 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | bf0fa6b703c5 | screen_failed | S2 -455969 % S4 -2134322 % S6 -970146 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 3ba7feb28026 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 0ca2af78f15b | screen_failed | S2 -449101 % S4 -2102154 % S6 -955534 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | b14d293ee704 | screen_failed | S2 -456062 % S4 -2134740 % S6 -970344 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | a8e5c087af77 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | be2c694138a2 | screen_failed | S2 -226 % S4 -636 % S6 -458 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 2d12ef82461f | screen_failed | S2 -11 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | a4064a891ec1 | screen_failed | S2 -3255 % S4 -15256 % S6 -7293 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 6aac3a6c0146 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 2f8617c45dd0 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | f0737330dfef | screen_failed | S2 -451034 % S4 -2111223 % S6 -959647 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 7b0f9a9bcc79 | screen_failed | S2 -618 % S4 -2893 % S6 -1382 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | baa58d03fc64 | screen_failed | S2 -96 % S4 -393 % S6 -206 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 5648e97f4dd5 | screen_failed | S2 -38 % S4 -182 % S6 -110 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 6fece057c9cc | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | b349c620bdec | screen_failed | S2 -332959 % S4 -1558531 % S6 -722606 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f07610bc8494 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 538e58f308c1 | screen_failed | S2 -49 % S4 -231 % S6 -133 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | aa2655f2d875 | screen_failed | S2 -19 % S4 -88 % S6 -40 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 06ae8da32f1f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | fd57660d2727 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 829b593d3bcc | screen_failed | S2 -176431 % S4 -825844 % S6 -416079 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | cc8f91ba29dd | screen_failed | S2 -471 % S4 -2202 % S6 -1002 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 92cf258c58fb | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 30a834dc538c | screen_failed | S2 -209203 % S4 -979249 % S6 -453861 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 1ee7fd83ee19 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 740fd14102c0 | screen_failed | S2 -299 % S4 -1336 % S6 -684 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 036686b9609d | screen_failed | S2 -10 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 2e6acdfdac8a | screen_failed | S2 -32 % S4 -149 % S6 -68 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | bee9125c0e59 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 2c9a9db04d73 | screen_failed | S2 -86 % S4 -405 % S6 -185 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | f314adf8db73 | screen_failed | S2 -450837 % S4 -2110302 % S6 -959232 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 7b8cf79ce3b0 | screen_failed | S2 -425047 % S4 -1989582 % S6 -904355 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 35ccd48f3567 | screen_failed | S2 -444692 % S4 -2081539 % S6 -946155 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 7572d09ad23b | screen_failed | S2 -233825 % S4 -1094501 % S6 -512082 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 54f851546cd0 | screen_failed | S2 -344551 % S4 -1612790 % S6 -733086 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 1e0dcdc8d0f6 | screen_failed | S2 -5254 % S4 -24595 % S6 -11181 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | dd1163e9310e | screen_failed | S2 -50 % S4 -232 % S6 -107 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | b988dd3750c3 | screen_failed | S2 -464496 % S4 -2174238 % S6 -988290 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | c474b253ff87 | screen_failed | S2 -73611 % S4 -344563 % S6 -156629 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | a3dbf19e6300 | screen_failed | S2 -5749 % S4 -26906 % S6 -12674 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 88a7925c108e | screen_failed | S2 -380477 % S4 -1780956 % S6 -823295 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 4c8008a89bb1 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 0959f8cc7511 | screen_failed | S2 -19 % S4 -91 % S6 -41 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 889e8254a545 | screen_failed | S2 -1808 % S4 -8177 % S6 -3968 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 2847addcfe17 | screen_failed | S2 -281704 % S4 -1318613 % S6 -610774 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | e04baabf1262 | screen_failed | S2 -207322 % S4 -970446 % S6 -441112 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 30138eb15770 | screen_failed | S2 -215290 % S4 -1007742 % S6 -467393 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | aa4571ddbc30 | screen_failed | S2 -2936 % S4 -13744 % S6 -6247 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 931cc75eedbe | screen_failed | S2 -35 % S4 -165 % S6 -76 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | a7b2407b533c | screen_failed |  | - | - | - | sim_failed |
| 44 | 2 | random-131 | new_topology | 8a96f9dacb1a | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 274c97dd38dd | screen_failed | S2 -309211 % S4 -1447370 % S6 -657905 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | f1bdedd589e2 | screen_failed | S2 -5 % S4 -23 % S6 -11 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | fd8bb9883e70 | screen_failed | S2 -449538 % S4 -2104220 % S6 -956464 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 29299e5dec1c | screen_failed | S2 -443726 % S4 -2077014 % S6 -944097 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 3707d8785e12 | screen_failed |  | - | - | - | sim_failed |
| 46 | 2 | random-137 | new_topology | b6a8cc10586d | screen_failed | S2 -1 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 40d746aaa641 | screen_failed | S2 -15 % S4 -70 % S6 -32 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 444d7317f8f2 | screen_failed | S2 -425933 % S4 -1993730 % S6 -906241 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | d8dde5103fab | screen_failed | S2 -457828 % S4 -2143025 % S6 -974103 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 96141490877f | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 308d7e62379b | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | a72f4bb3a61b | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | bcbfc0789e6f | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | dac52f4c6b27 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 65aa31417b79 | screen_failed | S2 -278800 % S4 -1305023 % S6 -604493 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 58b840b34d49 | screen_failed | S2 -314459 % S4 -1471937 % S6 -688285 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | ce9bad68699f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 0ed50b682890 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 5a5781dd3b4b | screen_failed | S2 -5139 % S4 -24055 % S6 -10934 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 03fefd4f1158 | screen_failed | S2 -332867 % S4 -1558100 % S6 -741418 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | f5059dc19f8d | screen_failed | S2 -204705 % S4 -958194 % S6 -445256 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 35254dbe6815 | screen_failed | S2 -318350 % S4 -1490147 % S6 -696783 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 15792cd2fb03 | screen_failed | S2 -278406 % S4 -1303175 % S6 -603636 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 977fa9d41681 | screen_failed | S2 -168006 % S4 -786412 % S6 -389042 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | c09a44f0c69f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 023f4ac6f395 | screen_failed | S2 -272259 % S4 -1274402 % S6 -590337 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 045449df1a20 | screen_failed | S2 -391964 % S4 -1834727 % S6 -850510 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 167d1502c390 | screen_failed | S2 -22 % S4 -105 % S6 -48 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 2cd8f4421f72 | screen_failed | S2 -2297 % S4 -10741 % S6 -4916 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | b147aad3f753 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 3946fb023508 | screen_failed | S2 -535 % S4 -2008 % S6 -1147 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | ed0993df5d28 | screen_failed | S2 -438223 % S4 -2051262 % S6 -932389 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | a57806098dbb | screen_failed | S2 -449639 % S4 -2104693 % S6 -956679 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | bf67d4a9c137 | screen_failed | S2 -372521 % S4 -1743711 % S6 -797795 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 349bf5224ea4 | screen_failed | S2 -459550 % S4 -2151085 % S6 -977766 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | e19d8a81f2f8 | screen_failed | S2 -391768 % S4 -1833808 % S6 -850082 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | bd7b8eef85a2 | screen_failed | S2 -24833 % S4 -115960 % S6 -52908 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | e419f323fff0 | screen_failed | S2 -18 % S4 -83 % S6 -38 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | b744ab7ee499 | screen_failed | S2 -403821 % S4 -1890227 % S6 -873873 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | a5a648d47f8a | screen_failed | S2 -433774 % S4 -2030432 % S6 -922924 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 49eb5670ff4a | screen_failed | S2 -9 % S4 -44 % S6 -50 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 638e15a683da | screen_failed | S2 -10 % S4 -48 % S6 -20 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 4c7623d5c471 | screen_failed | S2 -954 % S4 -4467 % S6 -2031 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 5eb2a403b815 | screen_failed | S2 -285657 % S4 -1337120 % S6 -625360 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | f482251983d4 | screen_failed |  | - | - | - | sim_failed |
| 59 | 3 | random-177 | new_topology | 72061e3e4abf | screen_failed | S2 -2 % S4 -9 % S6 -32 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 28a41ea21974 | screen_failed | S2 -2657 % S4 -12439 % S6 -5775 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 2caa857a8e58 | screen_failed | S2 -10 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 887cf5e57f9f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 72682f5ac1f3 | screen_failed | S2 -300380 % S4 -1406032 % S6 -639116 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | 3b0849a90c70 | screen_failed | S2 -10 % S4 -47 % S6 -37 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | b32bf0d4c0f2 | screen_failed | S2 -381604 % S4 -1786230 % S6 -811923 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 4a16ee55403d | screen_failed | S2 -244109 % S4 -1142639 % S6 -529422 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 656039f00946 | screen_failed | S2 -371868 % S4 -1740659 % S6 -807258 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 30b728a7788a | screen_failed | S2 -400 % S4 -1872 % S6 -851 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 00c756f630c4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 843c341ef136 | screen_failed |  | - | - | - | sim_failed |
| 63 | 3 | random-189 | new_topology | f9d93709f1ab | screen_failed | S2 -119959 % S4 -561512 % S6 -276836 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 060e81d6af05 | screen_failed | S2 -450978 % S4 -2110962 % S6 -959528 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 377acfb197d5 | screen_failed | S2 -1 % S4 -5 % S6 -5 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 08dde91a43f6 | screen_failed | S2 -16 % S4 -74 % S6 -33 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 0e50ba0fec71 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | e987a8b25fbc | screen_failed | S2 -432649 % S4 -2025166 % S6 -920530 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | cac065f063f1 | screen_failed | S2 -71 % S4 -332 % S6 -179 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | b4d0762e7993 | screen_failed | S2 -104 % S4 -485 % S6 -220 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 079777c7c178 | screen_failed | S2 -10219 % S4 -47831 % S6 -21742 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 94ef6b4b1392 | screen_failed | S2 -451479 % S4 -2113307 % S6 -960600 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 03e93eaef3d0 | screen_failed | S2 -452940 % S4 -2120147 % S6 -963703 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 1376f8c3f59f | screen_failed |  | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 73524cb813f9 | screen_failed | S2 -2994 % S4 -14081 % S6 -6545 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 9ac812eefb49 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | 65c8a77fbef9 | screen_failed | S2 -375689 % S4 -1758546 % S6 -799361 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | fd93818b08ad | screen_failed | S2 -4983 % S4 -23321 % S6 -10602 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | a3e4fdf61058 | screen_failed | S2 -170331 % S4 -797294 % S6 -394375 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 740d4060008d | screen_failed | S2 -236715 % S4 -1108013 % S6 -532415 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 1edc228707d4 | screen_failed | S2 -458198 % S4 -2144756 % S6 -974889 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 0716cb489477 | screen_failed | S2 -329264 % S4 -1541233 % S6 -700569 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 3e353e8b3290 | screen_failed | S2 -4 % S4 -17 % S6 -37 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | a7ffa32e806e | screen_failed | S2 -2386 % S4 -11168 % S6 -5076 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 21c46d1bee63 | screen_failed | S2 -383197 % S4 -1793690 % S6 -815314 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 76ffeb8d3da0 | screen_failed | S2 -105142 % S4 -492154 % S6 -228470 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | af2e069c7e2a | screen_failed |  | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 0d9882597209 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | b90488414f22 | screen_failed | S2 -457925 % S4 -2143477 % S6 -974308 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 6e2a5d623b54 | screen_failed | S2 -219963 % S4 -1029638 % S6 -495006 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 20b2c557929f | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 9565c4d99b38 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | a1272ae75673 | screen_failed | S2 -17 % S4 -79 % S6 -36 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | e7f48b63bff7 | screen_failed | S2 -59 % S4 -271 % S6 -127 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | e4931db1e696 | screen_failed | S2 -18709 % S4 -87568 % S6 -39840 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 98c94626e305 | screen_failed | S2 -21 % S4 -97 % S6 -44 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | d086c61b2e8a | screen_failed | S2 -60 % S4 -281 % S6 -127 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 20a74ae9380a | screen_failed | S2 -157 % S4 -734 % S6 -374 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 7090a9486aef | screen_failed | S2 -446476 % S4 -2089889 % S6 -949950 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-054 | 48 | 7.67 | 7.68 | c0027 | 0/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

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
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 12 % |
| S2 | 12 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 12 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.0338 | <= 0.02 | -0.69 |
| search | S2 | startup | 0.474 | <= 0.4 | -0.18 |
| search | S2 | settled | 0.0236 | <= 0.02 | -0.18 |
| search | S3 | vout_max | 6.3 | <= 3.6 | -0.75 |
| search | S3 | ripple | 0.0714 | <= 0.05 | -0.43 |
| search | S3 | settled | 0.0901 | <= 0.02 | -3.50 |
| search | S4 | vout_min | 1.92 | >= 2.5 | -0.23 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0261 | <= 0.02 | -0.31 |
| search | S5 | ripple | 0.0585 | <= 0.05 | -0.17 |
| search | S5 | startup | 0.499 | <= 0.4 | -0.25 |
| search | S5 | settled | 0.0617 | <= 0.02 | -2.08 |
| search | S6 | vout_min | 2.41 | >= 2.5 | -0.03 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 2.4 | >= 2.5 | -0.04 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.031 | <= 0.02 | -0.55 |
| heldout | H2 | settled | 0.0351 | <= 0.02 | -0.76 |
| heldout | H3 | vout_max | 7.28 | <= 3.6 | -1.02 |
| heldout | H3 | ripple | 0.0821 | <= 0.05 | -0.64 |
| heldout | H3 | settled | 0.107 | <= 0.02 | -4.34 |
| heldout | H4 | vout_min | 2.29 | >= 2.5 | -0.08 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0242 | <= 0.02 | -0.21 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2584 s |
| model calls | 75 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16515 s |
| simulation wall time | 2582 s |
| screening simulations | 2703 |
| screening wall time | 2117 s |
| value sizing wall time | 280 s |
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
