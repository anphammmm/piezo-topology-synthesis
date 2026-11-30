# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/random/seed9`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 4.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 5.5 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 4.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 100 | 25 | 2.2e+03 | 27 |
| S2 | search | heavy load | 60 | 100 | 25 | 1e+03 | 27 |
| S3 | search | strong excitation, light load | 120 | 100 | 25 | 1e+04 | 27 |
| S4 | search | weak excitation | 40 | 100 | 25 | 4.7e+03 | 27 |
| S5 | search | low frequency | 50 | 80 | 25 | 3.3e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 100 | 30 | 2.2e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 45 | 100 | 25 | 3.3e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 120 | 21.2 | 1.5e+03 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 100 | 25 | 2.2e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 100 | 25 | 1.5e+03 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | random-001 | new_topology | fb5f2c3638af | screen_failed | S2 -1108 % S4 -4988 % S6 -2994 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -854268 % S4 -4015061 % S6 -1893808 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -936 % S4 -4187 % S6 -2116 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 0833d9277817 | screen_failed | S2 -143400 % S4 -673982 % S6 -315481 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 10982d523eda | screen_failed | S2 -828968 % S4 -3896151 % S6 -1841902 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | c14cc0229076 | screen_failed | S2 -830146 % S4 -3901686 % S6 -1826321 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 3483780d3328 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 95ef9fa860e2 | screen_failed | S2 -204019 % S4 -958889 % S6 -437116 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e5fbfac0916a | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | e1ce60aa16f5 | screen_failed | S2 -2145 % S4 -10024 % S6 -5091 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | e7251e5d2c2b | screen_failed |  | - | - | - | sim_failed |
| 4 | 3 | random-012 | new_topology | 564be67efecb | screen_failed | S2 -921643 % S4 -4331724 % S6 -2027616 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 824b2c396d88 | screen_failed | S2 -1 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | e858381ab6a5 | screen_failed | S2 -6 % S4 -29 % S6 -50 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | a974bfa6bbd7 | screen_failed | S2 -7 % S4 -32 % S6 -51 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 652a7d5fa3d8 | screen_failed | S2 -742145 % S4 -3488082 % S6 -1675588 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 717bfbfedb53 | screen_failed | S2 -5 % S4 -23 % S6 -11 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 1517ee8aecc2 | screen_failed | S2 -20 % S4 -94 % S6 -44 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 6b682a3b59a5 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | c95fc415f27a | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | d638e3e6ae0f | screen_failed | S2 -3 % S4 -12 % S6 -75 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 1e65214a4761 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 6ce55234995f | screen_failed | S2 -17 % S4 -72 % S6 -35 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 61d3dbec58c5 | screen_failed | S2 -966564 % S4 -4542851 % S6 -2126441 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 21e9028870c6 | screen_failed | S2 -728719 % S4 -3424981 % S6 -1603183 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | b82134135004 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 5391b09e1ba0 | screen_failed | S2 -873700 % S4 -4106385 % S6 -1941196 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 4e7df0981849 | screen_failed | S2 -657895 % S4 -3092105 % S6 -1447369 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | e788122eb1bc | screen_failed | S2 -897995 % S4 -4220579 % S6 -1975590 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 4741dd3f5861 | screen_failed | S2 -1277 % S4 -5982 % S6 -2925 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 413cf6a5e629 | screen_failed | S2 -700498 % S4 -3292340 % S6 -1541097 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | efd47d640ade | screen_failed | S2 -642232 % S4 -3018491 % S6 -1458181 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | ef70038a913c | screen_failed | S2 -51387 % S4 -241518 % S6 -122611 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 657be0b18c14 | screen_failed | S2 -951809 % S4 -4473503 % S6 -2094960 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 485c6d048da9 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 6afe49c143a4 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | bc6091a811ba | screen_failed | S2 -717660 % S4 -3373004 % S6 -1579430 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | b6f6e77246d0 | screen_failed | S2 -401 % S4 -1884 % S6 -994 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 40cca69dae2a | screen_failed | S2 -166597 % S4 -783006 % S6 -357222 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | bb70a18d49bc | screen_failed | S2 -966325 % S4 -4541728 % S6 -2125917 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 8439bda77336 | screen_failed | S2 -12667 % S4 -59537 % S6 -27904 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 5032a98cf4c7 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 37a08305bbbf | screen_failed | S2 -178978 % S4 -840396 % S6 -383561 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 08fd52ac351b | screen_failed | S2 -899277 % S4 -4226601 % S6 -1978409 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 6c9faec52cab | screen_failed | S2 -705 % S4 -3313 % S6 -1573 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 16c22ebbd210 | screen_failed | S2 -854 % S4 -3832 % S6 -4772 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | d3827692d185 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 21e2ff69ed56 | screen_failed | S2 -141 % S4 -666 % S6 -312 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 617435af2c40 | screen_failed | S2 -336 % S4 -1583 % S6 -751 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 21e955b1f32f | screen_failed | S2 -969094 % S4 -4554743 % S6 -2132008 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | c4c135c002a7 | screen_failed | S2 -468 % S4 -2200 % S6 -1057 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | b888b3c5e4e2 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | dce0f7d3ed81 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 04f346d65e93 | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 7cea3a1b4f43 | screen_failed | S2 -739089 % S4 -3473717 % S6 -1638734 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | eb15824903b0 | screen_failed | S2 -941067 % S4 -4423014 % S6 -2070347 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 06936fa1435e | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 1d55afe52258 | screen_failed | S2 -975388 % S4 -4584326 % S6 -2145855 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 7820498b14ba | screen_failed | S2 -148223 % S4 -696652 % S6 -318044 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 3c8901e815de | screen_failed | S2 -860720 % S4 -4045385 % S6 -1893585 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 999ba480b13b | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 22d8087595d7 | screen_failed | S2 -105008 % S4 -493539 % S6 -231018 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | b64ddf63cd43 | screen_failed | S2 -204030 % S4 -958931 % S6 -437143 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 116063db1c07 | screen_failed | S2 -979551 % S4 -4603890 % S6 -2155013 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 2291860ab3d8 | screen_failed | S2 -204943 % S4 -963232 % S6 -439161 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 037277c22657 | screen_failed | S2 -8146 % S4 -38287 % S6 -18187 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 62d542fc4a80 | screen_failed | S2 -655537 % S4 -3081026 % S6 -1473120 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | aee512aa41aa | screen_failed | S2 -13 % S4 -59 % S6 -28 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 1e9fee987ca6 | screen_failed | S2 -9777 % S4 -45950 % S6 -21509 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 8da28b59fa2a | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 6cbd80438373 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | ec877980eebd | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | f11dbe05669f | screen_failed | S2 -809107 % S4 -3802805 % S6 -1802941 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | aada1beaf5cb | screen_failed | S2 -988469 % S4 -4645803 % S6 -2174633 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 033173f24c31 | screen_failed | S2 -957521 % S4 -4500350 % S6 -2106547 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 6e35f410986e | screen_failed | S2 -4 % S4 -20 % S6 -10 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 7893228d0dc0 | screen_failed | S2 -215 % S4 -1009 % S6 -513 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 0b5b6eb4e267 | screen_failed | S2 -562505 % S4 -2643776 % S6 -1253953 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | a81c59611232 | screen_failed | S2 -739082 % S4 -3473683 % S6 -1638467 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | bf0fa6b703c5 | screen_failed | S2 -962493 % S4 -4523715 % S6 -2117484 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 3ba7feb28026 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 0ca2af78f15b | screen_failed | S2 -956460 % S4 -4495333 % S6 -2104210 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | b14d293ee704 | screen_failed | S2 -970334 % S4 -4560552 % S6 -2134736 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | a8e5c087af77 | screen_failed | S2 -84464 % S4 -396979 % S6 -197545 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | be2c694138a2 | screen_failed | S2 -37184 % S4 -174766 % S6 -88053 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 2d12ef82461f | screen_failed | S2 -13 % S4 -60 % S6 -62 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | a4064a891ec1 | screen_failed | S2 -10950 % S4 -51472 % S6 -24677 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 6aac3a6c0146 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 2f8617c45dd0 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | f0737330dfef | screen_failed | S2 -960613 % S4 -4514880 % S6 -2113348 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 7b0f9a9bcc79 | screen_failed | S2 -1719 % S4 -8080 % S6 -3869 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | baa58d03fc64 | screen_failed | S2 -363 % S4 -1656 % S6 -808 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 5648e97f4dd5 | screen_failed | S2 -122 % S4 -592 % S6 -305 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 6fece057c9cc | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | b349c620bdec | screen_failed | S2 -784055 % S4 -3685058 % S6 -1742170 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f07610bc8494 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 538e58f308c1 | screen_failed | S2 -129 % S4 -607 % S6 -318 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | aa2655f2d875 | screen_failed | S2 -41 % S4 -195 % S6 -91 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 06ae8da32f1f | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | fd57660d2727 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 829b593d3bcc | screen_failed | S2 -604975 % S4 -2843385 % S6 -1379564 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | cc8f91ba29dd | screen_failed | S2 -1365 % S4 -6416 % S6 -3004 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 92cf258c58fb | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 30a834dc538c | screen_failed | S2 -551074 % S4 -2590047 % S6 -1222067 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 1ee7fd83ee19 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 740fd14102c0 | screen_failed | S2 -559 % S4 -2602 % S6 -1270 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 036686b9609d | screen_failed | S2 -13 % S4 -59 % S6 -62 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 2e6acdfdac8a | screen_failed | S2 -185 % S4 -869 % S6 -407 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | bee9125c0e59 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 2c9a9db04d73 | screen_failed | S2 -157 % S4 -736 % S6 -347 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | f314adf8db73 | screen_failed | S2 -959228 % S4 -4508373 % S6 -2110316 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 7b8cf79ce3b0 | screen_failed | S2 -932332 % S4 -4381962 % S6 -2051131 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 35ccd48f3567 | screen_failed | S2 -938249 % S4 -4409769 % S6 -2064155 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 7572d09ad23b | screen_failed | S2 -625698 % S4 -2940779 % S6 -1394653 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 54f851546cd0 | screen_failed | S2 -826596 % S4 -3885000 % S6 -1818511 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 1e0dcdc8d0f6 | screen_failed | S2 -11171 % S4 -52502 % S6 -24577 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | dd1163e9310e | screen_failed | S2 -128 % S4 -602 % S6 -285 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | b988dd3750c3 | screen_failed | S2 -989300 % S4 -4649710 % S6 -2176460 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | c474b253ff87 | screen_failed | S2 -172329 % S4 -809946 % S6 -379152 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | a3dbf19e6300 | screen_failed | S2 -6079 % S4 -28567 % S6 -13617 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 88a7925c108e | screen_failed | S2 -850212 % S4 -3995996 % S6 -1886181 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 4c8008a89bb1 | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 0959f8cc7511 | screen_failed | S2 -35 % S4 -165 % S6 -77 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 889e8254a545 | screen_failed | S2 -15800 % S4 -74253 % S6 -36748 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 2847addcfe17 | screen_failed | S2 -745267 % S4 -3502754 % S6 -1652170 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | e04baabf1262 | screen_failed | S2 -668185 % S4 -3140471 % S6 -1470008 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 30138eb15770 | screen_failed | S2 -580749 % S4 -2729522 % S6 -1290544 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | aa4571ddbc30 | screen_failed | S2 -5948 % S4 -27975 % S6 -13576 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 931cc75eedbe | screen_failed | S2 -60 % S4 -281 % S6 -133 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | a7b2407b533c | screen_failed |  | - | - | - | sim_failed |
| 44 | 2 | random-131 | new_topology | 8a96f9dacb1a | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 274c97dd38dd | screen_failed | S2 -657895 % S4 -3092107 % S6 -1447381 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | f1bdedd589e2 | screen_failed | S2 -12 % S4 -57 % S6 -27 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | fd8bb9883e70 | screen_failed | S2 -894464 % S4 -4203980 % S6 -1967821 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 29299e5dec1c | screen_failed | S2 -963044 % S4 -4526308 % S6 -2118698 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 3707d8785e12 | screen_failed |  | - | - | - | sim_failed |
| 46 | 2 | random-137 | new_topology | b6a8cc10586d | screen_failed | S2 -3597 % S4 -16886 % S6 -13909 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 40d746aaa641 | screen_failed | S2 -16 % S4 -75 % S6 -35 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 444d7317f8f2 | screen_failed | S2 -823601 % S4 -3870925 % S6 -1811923 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | d8dde5103fab | screen_failed | S2 -977122 % S4 -4592475 % S6 -2149670 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 96141490877f | screen_failed | S2 -2 % S4 -9 % S6 -5 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 308d7e62379b | screen_failed | S2 -191152 % S4 -898413 % S6 -409657 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | a72f4bb3a61b | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | bcbfc0789e6f | screen_failed | S2 -16 % S4 -75 % S6 -36 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | dac52f4c6b27 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 65aa31417b79 | screen_failed | S2 -737822 % S4 -3467764 % S6 -1635684 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 58b840b34d49 | screen_failed | S2 -798778 % S4 -3754257 % S6 -1779951 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | ce9bad68699f | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 0ed50b682890 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 5a5781dd3b4b | screen_failed | S2 -27905 % S4 -131153 % S6 -61391 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 03fefd4f1158 | screen_failed | S2 -820493 % S4 -3856315 % S6 -1844250 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | f5059dc19f8d | screen_failed | S2 -515275 % S4 -2421793 % S6 -1144009 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 35254dbe6815 | screen_failed | S2 -787364 % S4 -3700609 % S6 -1754544 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 15792cd2fb03 | screen_failed | S2 -734393 % S4 -3451648 % S6 -1628088 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 977fa9d41681 | screen_failed | S2 -593523 % S4 -2789559 % S6 -1342172 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | c09a44f0c69f | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 023f4ac6f395 | screen_failed | S2 -718887 % S4 -3378768 % S6 -1593749 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 045449df1a20 | screen_failed | S2 -890687 % S4 -4186231 % S6 -1978891 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 167d1502c390 | screen_failed | S2 -64 % S4 -303 % S6 -141 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 2cd8f4421f72 | screen_failed | S2 -8827 % S4 -41481 % S6 -19457 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | b147aad3f753 | screen_failed | S2 -11 % S4 -54 % S6 -26 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 3946fb023508 | screen_failed | S2 -204086 % S4 -959161 % S6 -437274 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | ed0993df5d28 | screen_failed | S2 -955496 % S4 -4490829 % S6 -2102090 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | a57806098dbb | screen_failed | S2 -956679 % S4 -4496390 % S6 -2104693 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | bf67d4a9c137 | screen_failed | S2 -827576 % S4 -3889611 % S6 -1842456 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 349bf5224ea4 | screen_failed | S2 -977766 % S4 -4595499 % S6 -2151084 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | e19d8a81f2f8 | screen_failed | S2 -890315 % S4 -4184480 % S6 -1978116 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | bd7b8eef85a2 | screen_failed | S2 -227282 % S4 -1068206 % S6 -489062 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | e419f323fff0 | screen_failed | S2 -32 % S4 -149 % S6 -71 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | b744ab7ee499 | screen_failed | S2 -903628 % S4 -4247050 % S6 -2005907 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | a5a648d47f8a | screen_failed | S2 -925856 % S4 -4351525 % S6 -2036884 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 49eb5670ff4a | screen_failed | S2 -51 % S4 -240 % S6 -148 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 638e15a683da | screen_failed | S2 -14 % S4 -64 % S6 -25 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 4c7623d5c471 | screen_failed | S2 -2051 % S4 -9638 % S6 -4515 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 5eb2a403b815 | screen_failed | S2 -698956 % S4 -3285091 % S6 -1557749 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | f482251983d4 | screen_failed |  | - | - | - | sim_failed |
| 59 | 3 | random-177 | new_topology | 72061e3e4abf | screen_failed | S2 -3 % S4 -14 % S6 -41 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 28a41ea21974 | screen_failed | S2 -12137 % S4 -57044 % S6 -26888 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 2caa857a8e58 | screen_failed | S2 -12 % S4 -58 % S6 -27 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 887cf5e57f9f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 72682f5ac1f3 | screen_failed | S2 -641191 % S4 -3013599 % S6 -1410633 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | 3b0849a90c70 | screen_failed | S2 -3047 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | b32bf0d4c0f2 | screen_failed | S2 -840643 % S4 -3951022 % S6 -1849426 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 4a16ee55403d | screen_failed | S2 -629933 % S4 -2960685 % S6 -1396742 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 656039f00946 | screen_failed | S2 -841442 % S4 -3954779 % S6 -1883111 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 30b728a7788a | screen_failed | S2 -854 % S4 -4014 % S6 -1879 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 00c756f630c4 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 843c341ef136 | screen_failed |  | - | - | - | sim_failed |
| 63 | 3 | random-189 | new_topology | f9d93709f1ab | screen_failed | S2 -464720 % S4 -2184184 % S6 -1076667 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 060e81d6af05 | screen_failed | S2 -950742 % S4 -4468487 % S6 -2091632 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 377acfb197d5 | screen_failed | S2 -3 % S4 -13 % S6 -11 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 08dde91a43f6 | screen_failed | S2 -81 % S4 -379 % S6 -179 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 0e50ba0fec71 | screen_failed | S2 -1515 % S4 -7120 % S6 -3297 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | e987a8b25fbc | screen_failed | S2 -904200 % S4 -4249742 % S6 -1989241 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | cac065f063f1 | screen_failed | S2 -206 % S4 -969 % S6 -488 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | b4d0762e7993 | screen_failed | S2 -567 % S4 -2665 % S6 -1247 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 079777c7c178 | screen_failed | S2 -28338 % S4 -133190 % S6 -62344 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 94ef6b4b1392 | screen_failed | S2 -960856 % S4 -4516023 % S6 -2113936 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 03e93eaef3d0 | screen_failed | S2 -956852 % S4 -4497205 % S6 -2105075 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 1376f8c3f59f | screen_failed |  | - | - | - | sim_failed |
| 67 | 3 | random-201 | new_topology | 73524cb813f9 | screen_failed | S2 -7725 % S4 -36353 % S6 -17228 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 9ac812eefb49 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | 65c8a77fbef9 | screen_failed | S2 -809891 % S4 -3806488 % S6 -1790196 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | fd93818b08ad | screen_failed | S2 -16392 % S4 -77038 % S6 -36063 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | a3e4fdf61058 | screen_failed | S2 -602537 % S4 -2831925 % S6 -1362370 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 740d4060008d | screen_failed | S2 -695926 % S4 -3270840 % S6 -1564359 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 1edc228707d4 | screen_failed | S2 -975016 % S4 -4582577 % S6 -2145036 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 0716cb489477 | screen_failed | S2 -765899 % S4 -3599726 % S6 -1684986 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 3e353e8b3290 | screen_failed | S2 -4 % S4 -20 % S6 -44 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | a7ffa32e806e | screen_failed | S2 -199949 % S4 -939762 % S6 -428502 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 21c46d1bee63 | screen_failed | S2 -815314 % S4 -3831978 % S6 -1793692 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 76ffeb8d3da0 | screen_failed | S2 -234936 % S4 -1104199 % S6 -522431 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | af2e069c7e2a | screen_failed |  | - | - | - | sim_failed |
| 72 | 1 | random-214 | new_topology | 0d9882597209 | screen_failed | S2 -37231 % S4 -174858 % S6 -88145 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | b90488414f22 | screen_failed | S2 -970559 % S4 -4561629 % S6 -2135230 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 6e2a5d623b54 | screen_failed | S2 -657514 % S4 -3090290 % S6 -1477590 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 20b2c557929f | screen_failed | S2 -12 % S4 -57 % S6 -27 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 9565c4d99b38 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | a1272ae75673 | screen_failed | S2 -34 % S4 -158 % S6 -74 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | e7f48b63bff7 | screen_failed | S2 -108 % S4 -496 % S6 -239 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | e4931db1e696 | screen_failed | S2 -17680 % S4 -83095 % S6 -39104 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 98c94626e305 | screen_failed | S2 -35 % S4 -166 % S6 -78 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | d086c61b2e8a | screen_failed | S2 -189 % S4 -892 % S6 -416 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 20a74ae9380a | screen_failed | S2 -1593 % S4 -7487 % S6 -3553 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 7090a9486aef | screen_failed | S2 -949949 % S4 -4464762 % S6 -2089889 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 6e92a5fde3db | screen_failed | S2 -558738 % S4 -2626053 % S6 -1262603 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | ad410e790b14 | screen_failed | S2 -184943 % S4 -869233 % S6 -396391 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 3fb845c61c91 | screen_failed | S2 -971820 % S4 -4567556 % S6 -2138005 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | 6f4cbd69464d | screen_failed | S2 -141 % S4 -662 % S6 -313 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | f1551dbcf77b | screen_failed | S2 -580 % S4 -2727 % S6 -1277 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 270e4b0a47d4 | screen_failed | S2 -822100 % S4 -3863872 % S6 -1808626 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 448e367ab216 | screen_failed | S2 -979479 % S4 -4603553 % S6 -2154855 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | a99182e3d40b | screen_failed | S2 -676498 % S4 -3179543 % S6 -1503322 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 7d0782c98dda | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | 778a8533d727 | screen_failed | S2 -1283 % S4 -5576 % S6 -2853 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | 9b9ea3681ce8 | screen_failed | S2 -816212 % S4 -3836194 % S6 -1795666 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | c0531a21e129 | screen_failed | S2 -1758 % S4 -8262 % S6 -3899 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 5fd1f4f57965 | screen_failed | S2 -35361 % S4 -165612 % S6 -77835 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 6a4f667d97bd | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | 851fd80a14e0 | screen_failed | S2 -943087 % S4 -4432511 % S6 -2074792 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | e75aef689233 | screen_failed | S2 -972517 % S4 -4570832 % S6 -2139538 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | ab50b7f7e27f | screen_failed | S2 -206030 % S4 -968339 % S6 -441880 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 2be5b14b10c3 | screen_failed | S2 -3108 % S4 -14606 % S6 -6932 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | 6bd3fab466dc | screen_failed | S2 -974585 % S4 -4580551 % S6 -2144088 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 2361035b7a70 | screen_failed | S2 -811514 % S4 -3814115 % S6 -1808297 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | 624e39d10558 | screen_failed | S2 -979640 % S4 -4604308 % S6 -2155208 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 780d661f2949 | screen_failed | S2 -865204 % S4 -4066459 % S6 -1922364 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | 471d6edb72f5 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 3ea03f563b02 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | b185a8cf4ed8 | screen_failed | S2 -1085 % S4 -5068 % S6 -2612 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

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
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |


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
| search | S1 | vout_min | 3.33 | >= 4.5 | -0.26 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S1 | settled | 0.0603 | <= 0.02 | -2.02 |
| search | S2 | vout_min | 3.18 | >= 4.5 | -0.29 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | settled | 0.0507 | <= 0.02 | -1.54 |
| search | S3 | vout_max | 7.13 | <= 5.5 | -0.30 |
| search | S3 | ripple | 0.11 | <= 0.05 | -1.20 |
| search | S3 | settled | 0.139 | <= 0.02 | -5.96 |
| search | S4 | vout_min | 2.21 | >= 4.5 | -0.51 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0424 | <= 0.02 | -1.12 |
| search | S5 | vout_min | 3.4 | >= 4.5 | -0.24 |
| search | S5 | ripple | 0.0833 | <= 0.05 | -0.67 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | settled | 0.0993 | <= 0.02 | -3.97 |
| search | S6 | vout_min | 2.81 | >= 4.5 | -0.37 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | settled | 0.032 | <= 0.02 | -0.60 |
| heldout | H1 | vout_min | 2.49 | >= 4.5 | -0.45 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.0467 | <= 0.02 | -1.33 |
| heldout | H2 | vout_min | 3.78 | >= 4.5 | -0.16 |
| heldout | H2 | ripple | 0.0514 | <= 0.05 | -0.03 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | settled | 0.0622 | <= 0.02 | -2.11 |
| heldout | H3 | vout_max | 8.22 | <= 5.5 | -0.49 |
| heldout | H3 | ripple | 0.128 | <= 0.05 | -1.55 |
| heldout | H3 | settled | 0.162 | <= 0.02 | -7.12 |
| heldout | H4 | vout_min | 2.71 | >= 4.5 | -0.40 |
| heldout | H4 | ripple | 0.0506 | <= 0.05 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0465 | <= 0.02 | -1.33 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2723 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15865 s |
| simulation wall time | 2721 s |
| screening simulations | 3003 |
| screening wall time | 2568 s |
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
