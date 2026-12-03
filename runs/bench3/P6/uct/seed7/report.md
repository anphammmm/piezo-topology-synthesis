# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/uct/seed7`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 3d4c81488b8a | screen_failed | S2 -451151 % S4 -2111773 % S6 -959897 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 645b7630754e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 76b0ce88faf3 | screen_failed |  | - | - | - | sim_failed |
| 2 | 1 | uct-004 | new_topology | 00dcf27c30b0 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | fa27735522e5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 21ddaaa80f29 | screen_failed | S2 -880 % S4 -4108 % S6 -1999 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 67947527bf09 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | f54d60c1d0e3 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 18c832672d78 | screen_failed | S2 -32 % S4 -151 % S6 -209 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 68884f05d64e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 31ec330c894b | screen_failed | S2 -40 % S4 -186 % S6 -84 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 2b11f1ebed42 | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 2f8f5d7800e2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 5d990238fa11 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | c12428196065 | screen_failed | S2 -10 % S4 -51 % S6 -50 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 20a329731184 | screen_failed | S2 -10017 % S4 -46888 % S6 -21313 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 294d5e1a4908 | screen_failed | S2 -2 % S4 -11 % S6 -6 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 34ae0fb8fc47 | screen_failed | S2 -126 % S4 -588 % S6 -273 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 4fac345f159b | screen_failed | S2 -1 % S4 -5 % S6 12 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | a5437497f3af | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | e19da92d9ef7 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | d263b72ffd7d | screen_failed | S2 -54765 % S4 -256351 % S6 -116539 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | b1da49fb2f9f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 910db9703e61 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 433a1edf33d1 | screen_failed | S2 -138 % S4 -647 % S6 -319 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 5ae02c987bbb | screen_failed | S2 -6 % S4 -35 % S6 -15 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | c78e0a3dde50 | screen_failed | S2 -10 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 76cdb573582a | screen_failed | S2 -7 % S4 -37 % S6 -21 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | f79288cf4a77 | screen_failed | S2 -93 % S4 -436 % S6 -204 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 262d0a4f8a7e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 05a1cdeb39cc | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 7df5b35922a8 | screen_failed | S2 -119909 % S4 -561275 % S6 -260520 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | d9fa1b482cd5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | b795fb78bc5a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 905626e8b2b5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | f81e60165cb7 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | c9e69c9356a9 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 7616402b8ecd | screen_failed | S2 -10 % S4 -44 % S6 -22 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | b1aedb032030 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 23d42f3c188f | screen_failed | S2 -407463 % S4 -1907271 % S6 -866942 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | e6c1a0771ac1 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | c998c8a5e206 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | a0f7c9560f10 | screen_failed | S2 -10 % S4 -46 % S6 -23 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 131e1e7a6965 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | fd44e343094d | screen_failed | S2 -391950 % S4 -1834662 % S6 -850479 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 71054cddf39c | screen_failed | S2 -10 % S4 -47 % S6 -22 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 3a262d028946 | screen_failed | S2 -459446 % S4 -2150598 % S6 -977544 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 2eaa6ff0b967 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 6d70c17e45dd | screen_failed | S2 -6 % S4 -38 % S6 -15 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 70b85adb178f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 7600f0620485 | screen_failed | S2 -716 % S4 -3352 % S6 -1523 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 69e25107c65e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 2c1aca0ef795 | screen_failed | S2 -167 % S4 -781 % S6 -355 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | dd2b0c0fadcf | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 92dc2382f1f8 | screen_failed | S2 -391823 % S4 -1834065 % S6 -850203 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | c6605969c248 | screen_failed | S2 -224106 % S4 -1049005 % S6 -504304 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | f002474c494a | screen_failed | S2 -407 % S4 -1906 % S6 -865 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | dfd47766917b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | c51201e09f56 | screen_failed | S2 -336 % S4 -1572 % S6 -714 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 0e31950f3b7d | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 5f0cf2a71d39 | screen_failed | S2 -354 % S4 -1659 % S6 -754 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 8a7bd1de36d9 | screen_failed | S2 -49136 % S4 -229999 % S6 -106857 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 472d192558cd | screen_failed | S2 -500 % S4 -2086 % S6 -1153 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | d21a57af0b52 | screen_failed | S2 -2 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | f98b053d4ab5 | screen_failed | S2 -75 % S4 -349 % S6 -170 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 7aed37fef9a5 | screen_failed | S2 -113 % S4 -527 % S6 -241 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 589fbfb81e7d | screen_failed | S2 -383297 % S4 -1794158 % S6 -831723 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 298f27002183 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | e07e9f5e686e | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 55c7dcd1a8d3 | screen_failed | S2 -2 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 7bfaa11a1f75 | screen_failed | S2 -406344 % S4 -1902034 % S6 -864561 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | f4a0cad4db16 | screen_failed | S2 -385259 % S4 -1803339 % S6 -835975 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 535ce175a642 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 025e06b419d6 | screen_failed | S2 -9 % S4 -46 % S6 -20 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | f2786858a534 | screen_failed |  | - | - | - | sim_failed |
| 26 | 1 | uct-076 | new_topology | f6760056b1ba | screen_failed | S2 -51 % S4 -217 % S6 -102 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 1ac586dc7d8c | screen_failed | S2 -8 % S4 -40 % S6 -18 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 53c65b1dc13a | screen_failed | S2 -207142 % S4 -969603 % S6 -480673 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 37a16bad1a1f | screen_failed | S2 -390 % S4 -1829 % S6 -812 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | eff95cf9524c | screen_failed | S2 -16 % S4 -75 % S6 -63 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 4bd2fd118d11 | screen_failed | S2 -12 % S4 -68 % S6 -27 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | b8282f6ca758 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 31e6a1de5f3a | screen_failed | S2 -3 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 4213d7efdcaa | screen_failed | S2 -10 % S4 -47 % S6 -48 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 32f5d7c21da6 | screen_failed | S2 -279475 % S4 -1308181 % S6 -605690 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 2eed217bcd47 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | e9f75c68c36c | screen_failed | S2 -459176 % S4 -2149334 % S6 -976970 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | dbc220740951 | screen_failed | S2 1 % S4 3 % S6 6 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 97d3f04ea38e | screen_failed | S2 -23 % S4 -108 % S6 -50 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 1be8190fdd5e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 89b4c8e257be | screen_failed | S2 -339848 % S4 -1590780 % S6 -723082 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 1b8c2b51ef2c | screen_failed | S2 -298 % S4 -840 % S6 -620 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 58262a2c124c | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 943e1da7418a | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | b903abf1b78e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | cefbd8d9b14c | screen_failed | S2 -15678 % S4 -73381 % S6 -33356 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | a8ebecc3d30a | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 41683e4635bf | screen_failed | S2 -783 % S4 -3671 % S6 -1670 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | e719d61d7806 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 247c3872bec4 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 3edda6992d92 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 4ad615443604 | screen_failed | S2 -113466 % S4 -531115 % S6 -285998 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | f2881e64998d | screen_failed | S2 -460537 % S4 -2155703 % S6 -979865 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 9d0a9da53644 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | d3c65433c329 | screen_failed | S2 -279382 % S4 -1307747 % S6 -605748 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 107bd64de9a6 | screen_failed | S2 -307475 % S4 -1439243 % S6 -654202 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | af9694707f72 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 4997129b17fa | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 85599c5e5495 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | a1aeca93e9bd | screen_failed | S2 -321108 % S4 -1503061 % S6 -696912 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | fc62b6d250c9 | screen_failed | S2 -448050 % S4 -2097257 % S6 -953299 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 2f2a872f43c3 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 356307b4725f | screen_failed | S2 -14 % S4 -60 % S6 -27 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | ee9aab84c87c | screen_failed | S2 -443538 % S4 -2076134 % S6 -943699 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 93439d93517a | screen_failed | S2 -14 % S4 -65 % S6 -30 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 1ac706e50db3 | screen_failed | S2 -302242 % S4 -1414748 % S6 -643246 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | f2e7de0b75ba | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 7f43f66ba370 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 0a502a6ae762 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 0a20a746bac0 | screen_failed | S2 -146801 % S4 -687152 % S6 -339648 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | c60a5eadf4c8 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 552efbd55839 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | dfe964c908e8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | f027c28fef7e | screen_failed | S2 -158924 % S4 -743949 % S6 -378236 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 83e71228217d | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 98dc9084e3da | screen_failed | S2 -417350 % S4 -1953552 % S6 -887978 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 6564be770ed8 | screen_failed | S2 -32 % S4 -133 % S6 -69 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 696cc4c4d05e | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 41a5bf6ddc86 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | c14638b8a1d6 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 0a98b54fdfa5 | screen_failed | S2 -269128 % S4 -1259749 % S6 -609203 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 51777f512e15 | screen_failed | S2 -5 % S4 -21 % S6 -11 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 1c3c253f9ca4 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 34863e3aa845 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 396948b10820 | screen_failed | S2 -8 % S4 -34 % S6 -20 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 360cc8655e44 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | fd4112ae707f | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | d38ae9b1a916 | screen_failed | S2 -116 % S4 -530 % S6 -242 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 1b65d751a3cc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 08ab1058ee45 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | c5ed60c7b887 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 7972ef4fcba8 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 4ae6ae125dd9 | screen_failed | S2 -132 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 977d4c214fae | screen_failed | S2 -92536 % S4 -433147 % S6 -196885 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 902cc9bedb02 | screen_failed | S2 -11 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 10e7f58dc35c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | b68641f96286 | screen_failed | S2 -449273 % S4 -2102978 % S6 -955899 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 0b8d8d2f79f7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | cff70a478709 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 6d8181668589 | screen_failed | S2 -271001 % S4 -1268518 % S6 -593335 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | ab87da98e5a2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | b67229835006 | screen_failed | S2 -2079 % S4 -9730 % S6 -4423 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | f29988891bf0 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 2659e6a75235 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 183d6f5f4212 | screen_failed | S2 -195763 % S4 -916337 % S6 -428874 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | d7bf7140a3cb | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | fbc99cb85c89 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | a2dd0b29e810 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 7acb9109ff48 | screen_failed | S2 -9917 % S4 -46143 % S6 -22191 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | d3f0aa829b49 | screen_failed | S2 -1 % S4 -5 % S6 -32 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | eed45b36a8df | screen_failed | S2 -8 % S4 -43 % S6 -17 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | bd4826270a56 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 489b87c6201c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 12bc68046519 | screen_failed | S2 -430 % S4 -2016 % S6 -933 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 5ae3c7d641e7 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 2782d5414d47 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 75ffbd437fc4 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | db47b559542a | screen_failed | S2 -435 % S4 -1814 % S6 -953 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 8fcd44fb4e32 | screen_failed | S2 -11 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | a9a0494bec71 | screen_failed | S2 -2871 % S4 -13419 % S6 -6367 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 79226f95ed63 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | eed594c57998 | screen_failed | S2 -457667 % S4 -2142270 % S6 -973759 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 3fc8f700335b | screen_failed | S2 -408317 % S4 -1911271 % S6 -868759 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | c47bccd3a566 | screen_failed | S2 -349753 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 070d1bb19fbc | screen_failed | S2 -458360 % S4 -2145515 % S6 -975234 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 2ae3faf1daf9 | screen_failed | S2 -304417 % S4 -1424931 % S6 -647696 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 5db1cadcd3fe | screen_failed | S2 -448958 % S4 -2101506 % S6 -955230 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | eadf60abed4e | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 82d68a820b09 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 1256323211eb | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 4ca874c5e4fb | screen_failed | S2 -277365 % S4 -1298304 % S6 -601385 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 16d48d63dd00 | screen_failed | S2 -13 % S4 -59 % S6 -39 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 62f612f72acd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 173690d12c64 | screen_failed | S2 -428586 % S4 -2006147 % S6 -911888 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 96d8a07581eb | screen_failed | S2 -412820 % S4 -1932347 % S6 -878343 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | c7a32d71ba3a | screen_failed | S2 -262 % S4 -1224 % S6 -558 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | b5a5d925e94d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 6bf434ede415 | screen_failed | S2 -269442 % S4 -1261216 % S6 -622058 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | f033945149dc | screen_failed | S2 -20 % S4 -91 % S6 -42 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | c5618ffdda46 | screen_failed | S2 -463827 % S4 -2171106 % S6 -986867 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 54fe73c8aa24 | screen_failed | S2 -46 % S4 -214 % S6 -98 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 89835dc63432 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 0bdc0d2cede9 | screen_failed | S2 0 % S4 -24 % S6 -2 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 671ec55c7a92 | screen_failed | S2 -87443 % S4 -409305 % S6 -186048 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 83eaf2955e10 | screen_failed | S2 -19 % S4 -88 % S6 -40 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 06adeb95b4c8 | screen_failed | S2 -127104 % S4 -594957 % S6 -292996 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | ff9642bce7b6 | screen_failed | S2 -5 % S4 -20 % S6 -10 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 32a0ef6a2561 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 9983308b139e | screen_failed | S2 -391611 % S4 -1833074 % S6 -849744 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | e73839c5d535 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | af14d0d6d947 | screen_failed |  | - | - | - | sim_failed |
| 68 | 1 | uct-202 | new_topology | 63e165126ca6 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | bd17bea30efe | screen_failed | S2 -320535 % S4 -1500377 % S6 -701557 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | f9d29df397f9 | screen_failed | S2 -156 % S4 -727 % S6 -347 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | dc7bac4920e9 | screen_failed | S2 -10 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 00d56c4cfe05 | screen_failed | S2 -146530 % S4 -685886 % S6 -339359 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 8b7309688045 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 831cb1ccac9f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 1ce252d7543a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | c4cf666e15b8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | eb6a27ad6503 | screen_failed | S2 -21 % S4 -99 % S6 -44 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 956ce3031469 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | aa03aea38081 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 8e8ae4804026 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 42cd88a08baa | screen_failed | S2 -165447 % S4 -774432 % S6 -382898 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | d81bcd4810d8 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | d84c3e02dae5 | screen_failed | S2 -13850 % S4 -64828 % S6 -30158 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | d531bd39d28a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 149fcb19a235 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | ac85e513bbcb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | e487228f33dc | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 80b47b903f28 | screen_failed | S2 -6708 % S4 -31400 % S6 -14274 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 30f729e61207 | screen_failed | S2 -10 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 90c036fdd10e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 1c974ef79242 | screen_failed |  | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 82f129df0fb4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 2232340fa327 | screen_failed | S2 -214 % S4 -994 % S6 -477 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | 5250b1953479 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 762752f67bf0 | screen_failed | S2 -11 % S4 -48 % S6 -23 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 21e31079413d | screen_failed | S2 39 % S4 98 % S6 56 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | 4778f565fb46 | screen_failed | S2 -1 % S4 -6 % S6 -32 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 8812de145254 | screen_failed | S2 -43 % S4 -193 % S6 -93 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | 568ea84b8f8f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | dc277a40ad61 | screen_failed | S2 -338231 % S4 -1583221 % S6 -719641 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | 0382595c2f51 | screen_failed | S2 -301 % S4 -1408 % S6 -640 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | 50f2e2edcece | screen_failed |  | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | e59e52774b46 | screen_failed | S2 -6 % S4 -28 % S6 -13 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | 9d9c6d8eb239 | screen_failed | S2 -129 % S4 -604 % S6 -277 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 9fcc5ddf2fca | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | 0f103bfba6a0 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | 719aa848c2d9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | 6745e13da489 | screen_failed | S2 -903 % S4 -4228 % S6 -1922 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | cb5143f407b1 | screen_failed | S2 -6 % S4 -29 % S6 -13 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | 071faf81121a | screen_failed | S2 -5 % S4 -19 % S6 -10 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 22ddfbb34830 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | 983688246df8 | screen_failed | S2 -5 % S4 -20 % S6 -10 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | 6650e25d63c0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | a4ba3ad5e796 | screen_failed | S2 -1187 % S4 -5556 % S6 -2591 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | 6a1e3d4674b0 | screen_failed | S2 -239601 % S4 -1121533 % S6 -539524 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | c390e6e7354b | screen_failed | S2 -1 % S4 -3 % S6 0 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | 49303f82d691 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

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
| wall time | 3075 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17603 s |
| simulation wall time | 3073 s |
| screening simulations | 2997 |
| screening wall time | 2922 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 251 / 0 / 0 |
| structures / passed the screen | 251 / 0 |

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
