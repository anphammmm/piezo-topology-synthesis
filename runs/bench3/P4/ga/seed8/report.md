# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/ga/seed8`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -636688 % S4 -936306 % S6 -187261 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 28f010b64735 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | c9654044ecba | screen_failed | S2 -534313 % S4 -785755 % S6 -165414 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | cc1cb042405f | screen_failed | S2 -11 % S4 -14 % S6 -50 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | a8bf84bd355a | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | 9002e77b3583 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 7e2e26488c7e | screen_failed | S2 -601962 % S4 -885238 % S6 -177368 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 25b79cbdd44c | screen_failed | S2 -4701 % S4 -6913 % S6 -1429 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 5f872fa62620 | screen_failed | S2 -467486 % S4 -687477 % S6 -144784 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 0970af61af98 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 2f89cd032a7f | screen_failed | S2 -32 % S4 -47 % S6 -14 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | f819f753dbeb | screen_failed | S2 -291557 % S4 -428760 % S6 -85752 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 7911262f531a | screen_failed | S2 -52 % S4 -85 % S6 -8 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 15ecf10c4043 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | e56b172126e6 | screen_failed | S2 -18 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 668cf7c25d0e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | c328e199823b | screen_failed | S2 -205756 % S4 -302593 % S6 -73019 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 4741f0845e43 | screen_failed | S2 -20 % S4 -30 % S6 -8 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 3b61d1d73d51 | screen_failed | S2 -2202 % S4 -3239 % S6 -648 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | dde0fb6e2901 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 8ae546c57eff | screen_failed | S2 -20 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 71a14c792367 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 4ac02aa8b3d4 | screen_failed | S2 -653774 % S4 -961432 % S6 -192287 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | ce7fe505aa92 | screen_failed | S2 -20 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | a5393c604a36 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | e09415c6a941 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 285b91dcf9dc | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 383d86418bd7 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | cb352dadfc6f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 63416f3ac6bb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 4389caf9b53d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | c09f6e6353f1 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | b22f38583fef | screen_failed | S2 -3762 % S4 -5532 % S6 -1106 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 954415d1e23d | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 76914039e6e1 | screen_failed | S2 -633959 % S4 -932293 % S6 -186459 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 5683c5b57ab9 | screen_failed | S2 -645750 % S4 -949633 % S6 -189927 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | d439a9f42e87 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 28757493a69f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 9f1145f22359 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 972ce22d86e0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | bb474f33eaf4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | a5e9163d4ffd | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 23a1590d83c9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 571be66401eb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | d7a2106d7fca | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 64629a6ced80 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | e9792e47d280 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | c1256fb4595b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 6314e1381041 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 15af47c203f4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 9d959d072cd0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 1776da0142f9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 19b1f931d000 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 4b282006c53f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | f4c04d9cb40e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 53731358c6f2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | af2849034e09 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 8e72f7a64c93 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | c515aeda9c46 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | d28210b4eed8 | screen_failed | S2 -1 % S4 -2 % S6 0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 5fe14239d17b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 740e1fc48e3f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | bd1aaa4fd2e0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 3df298cd22d8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 155d3750f907 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 4db56e7e609a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | b8e8e1fc4d11 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 39d56251d41d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | ea865d04e4a8 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | c497b9f61125 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 74a022bae9ea | screen_failed | S2 -76 % S4 -112 % S6 -39 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | a827ba4ad45c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 812b3e5b9abf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 66196a9f6de7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 48f181830724 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | bb4dbe6fbff8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 3dbfb89f41f0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 46b601413921 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 619dde0d5760 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 7656d30d84fb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 239d06ee400d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 1e8323e2d170 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | fd6a3bc63351 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 40f0345d5792 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 3a915cbfe494 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 0134d8ca7ca4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 2043ab3274e8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | e8e8f2b258d0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 3bbfed9ceb6c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 4a419a98893c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 8647ed52de49 | screen_failed | S2 -294208 % S4 -432658 % S6 -86532 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | d304b92b32fb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 5f51e914c0b5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 61e730f5cfc9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | c1450cfe729b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | e9a5870ac825 | screen_failed | S2 -33 % S4 -48 % S6 -14 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 6d11d0ff28a2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 3a97f8e54dca | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | d1f4002f6ab7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | e5b8c64b54a4 | screen_failed | S2 -294976 % S4 -433788 % S6 -92180 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | ca917c1d6eae | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | aea9f482da1c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 35027df08dfa | screen_failed | S2 -248590 % S4 -365574 % S6 -77168 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 75399c1d903f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | ddb4fa42f160 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 7f125597b1d4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | c43f98d3f0bc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | a057655ca165 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 0311aa1799e4 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | c5d42473fec3 | screen_failed | S2 -514537 % S4 -756672 % S6 -151335 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 8ab38982154f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | cf2ab92892cb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | a4703e0dbbbb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 8edfff78dfb2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | d0449be58c23 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 063ac883a14c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 546e68796f51 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | fbe8544f05e3 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | f639ae50d559 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | dec971d6d3d1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 38fd9bc5f3fe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 0ce484b75491 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 1f57f7af3e24 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 1c803640b4ed | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 030227bffa6f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 56baaa7a9fda | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 192cbb2a2281 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | f8ee13b1c68c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 7dad9da9ab55 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | e98bd36507ac | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 53bacbe6a88e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 1178ae92715b | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 920535769b84 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | f319f0c1ee31 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 52d8a9d8fff1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 0e72fc6f420e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | de44aff3e5e9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | f5e86a98755f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | df6330470296 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 3d55b424f2f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 79cb1d2c5c03 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | ceb4769e7be9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 1032d906d487 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | c52b0b2b5b06 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 140de0330b1d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 877188c1c072 | screen_failed | S2 -233 % S4 -343 % S6 -137 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | d089b98a0b26 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 66cd1746e830 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 586c313f50d8 | screen_failed | S2 -183138 % S4 -269321 % S6 -64810 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 982d2df2ad2b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | b1f45d6af013 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 6f30ab7d518a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | ea98f1d7d7c1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 398c4796cf20 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 77ee9b3ed1d4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | f33a89aab17c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 0994613f2ac2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 5d6b26aa5498 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | d8e6aba19c61 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | f9faa7293ddb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | e345a453b796 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 4e93596f6649 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | c03418c49d72 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 4bc8d803b20d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | ab3b78aebefb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | b08860984c30 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 566542cead22 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 68776938259d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | c5f8bbdc6fa5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | c8fb9933ab2b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | 61dcca103f02 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 3c4ddc0c6767 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | f99e0ec0d899 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 155b029d585e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | d045d79a4464 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 5fb24cecf6e7 | screen_failed | S2 -578532 % S4 -850782 % S6 -170167 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | 007f4d0dc7ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | c624488ae40b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | 2d1748907864 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | 626675ffe1a5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | a82b6884d0a3 | screen_failed | S2 -887 % S4 -1304 % S6 -261 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | 60ab75a1fcf6 | screen_failed | S2 -165 % S4 -243 % S6 -91 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | bc480554733a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | 497232a2d127 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | f3128a846bbc | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 6f1aa87963be | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | 39c97cf0d5c2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | 1e7719e78c52 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | 394e769486e4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | f734f51e7ab8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | e8ff1605e727 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | 866cea80c46c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 1dfff98c2e93 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | ffe1f7184303 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | 67d8e3ed6c93 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | 24588475f5d9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | 5e25708d872a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | 43489dd25fbb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | 588e3d2ac0a9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | c32378c00c63 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 6ee7ee402ab6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | c692c9b75fbe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | d04fae889ffb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | a2bdd31fbd7b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | 28683510bd5b | screen_failed | S2 -612818 % S4 -901202 % S6 -180267 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | b708be0711f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | e1cdb002ec9a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | bcbdcbe4fddb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | 755433b47667 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | 699e23eee495 | screen_failed | S2 -7 % S4 -10 % S6 -2 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 25e977a1633e | screen_failed | S2 -457340 % S4 -672558 % S6 -134512 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | 2a415ad0bf5c | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | ca102b4da264 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | fa10cce0b5c3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | 4a266513fc7b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | 747c04b64d2e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | f62e43bb837f | screen_failed | S2 -32732 % S4 -48135 % S6 -9627 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | 31b08f18b49b | screen_failed | S2 -379920 % S4 -558707 % S6 -117719 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | 0e1b5c37a61c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | 44348f2083ca | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | 65d84429509d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | d06b2fe9aa6c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | 583fb74a48fd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | b3f184ac42d0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | 03ce5ff8b79b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | f5945cf3d6e9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | 10038e788d9a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | 0c65a61a13a7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | d24578558b7a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | d6a552916320 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | a3310f89bb3d | screen_failed | S2 -425455 % S4 -625669 % S6 -125136 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | 59bf2d2cac2c | screen_failed | S2 -317872 % S4 -467460 % S6 -93492 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | c1c37bb7b455 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | 103eed2ee73f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | 05b25a7f803d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | de5e460b5e27 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 3161c91b5128 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | 21bb9752e395 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | 7c1cac67e6a3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | f458b5680d5e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | bbc81d0f6ed4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | ec6bdd9dfd43 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | c3ff01495fce | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | 6bf8f20d341d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | 178a96c94e89 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | 187694e59f21 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | b77b854907d5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | 8932bb39cd16 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | beb409b9a4d6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 84 | 1 | ga-250 | new_topology | 1f2bbc23f31a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 38 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 94 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.022 | <= 0.02 | -0.10 |
| search | S2 | ripple | 0.0831 | <= 0.05 | -0.66 |
| search | S2 | startup | 0.518 | <= 0.4 | -0.30 |
| search | S2 | settled | 0.0873 | <= 0.02 | -3.37 |
| search | S3 | vout_max | 4.21 | <= 3.6 | -0.17 |
| search | S3 | settled | 0.0314 | <= 0.02 | -0.57 |
| search | S4 | vout_min | 1.79 | >= 1.8 | -0.00 |
| search | S4 | ripple | 0.0571 | <= 0.05 | -0.14 |
| search | S4 | startup | 0.759 | <= 0.4 | -0.90 |
| search | S4 | settled | 0.0621 | <= 0.02 | -2.10 |
| search | S5 | vout_min | 1.74 | >= 1.8 | -0.04 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 1.55 | >= 1.8 | -0.14 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | startup | 0.412 | <= 0.4 | -0.03 |
| heldout | H1 | settled | 0.0361 | <= 0.02 | -0.80 |
| heldout | H3 | vout_max | 4.95 | <= 3.6 | -0.38 |
| heldout | H3 | settled | 0.0381 | <= 0.02 | -0.90 |
| heldout | H4 | vout_min | 1.63 | >= 1.8 | -0.10 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0378 | <= 0.02 | -0.89 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1936 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 12591 s |
| simulation wall time | 1933 s |
| screening simulations | 3003 |
| screening wall time | 1773 s |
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
