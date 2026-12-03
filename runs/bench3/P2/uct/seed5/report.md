# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/uct/seed5`. Stop reason: **time_budget**. Selected design: **c0026** (uct-048).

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
| 1 | 1 | uct-001 | new_topology | c28f8349fa9c | screen_failed | S2 -664296 % S4 -3122332 % S6 -1480596 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | b7c7a143a25a | screen_failed | S2 -624324 % S4 -2934324 % S6 -1387027 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | d4823ad36888 | screen_failed | S2 -202 % S4 -948 % S6 -444 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 4a7eb48c4011 | screen_failed | S2 -448 % S4 -1860 % S6 -954 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | b165770c52ff | screen_failed | S2 -97 % S4 -458 % S6 -216 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | fa0820dcca41 | screen_failed | S2 -36710 % S4 -172545 % S6 -86931 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 550f369c7e64 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | df9ea4ab296f | screen_failed | S2 -180 % S4 -847 % S6 -396 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | cbb37ea42a54 | screen_failed | S2 -820595 % S4 -3856797 % S6 -1844452 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 51d2c884838d | screen_failed | S2 -199196 % S4 -936220 % S6 -426817 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 929823aa602c | screen_failed | S2 -79 % S4 -371 % S6 -174 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 021013bf7d6f | screen_failed | S2 -12 % S4 -62 % S6 -28 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 3e4d355a9bde | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 03620cc458e9 | screen_failed | S2 -21 % S4 -93 % S6 -51 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | d3707e7af504 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | d9c58b8b873a | screen_failed | S2 -2461 % S4 -11533 % S6 -5506 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | b01f0b5b0b7f | screen_failed | S2 -11 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 2dfc1ef7b932 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 13fce55bc7ba | screen_failed | S2 -6 % S4 -30 % S6 -49 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | a5d406f8fafa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | f0a78958e704 | screen_failed | S2 -807818 % S4 -3796744 % S6 -1800071 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 0f6c3fbbe7d3 | screen_failed | S2 -573761 % S4 -2696676 % S6 -1272323 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | b314b21e3643 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | d7f9356043dc | screen_failed | S2 -20406 % S4 -95909 % S6 -45371 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | d116336d3e38 | screen_failed | S2 -14 % S4 -68 % S6 -31 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 08849c52bb6f | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | fcb78d730481 | screen_failed | S2 -9 % S4 -35 % S6 -18 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | cbde1b5de2f2 | screen_failed | S2 -38 % S4 -180 % S6 -84 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 1ff3f0a57771 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 494df16f32ce | screen_failed | S2 -961163 % S4 -4517467 % S6 -2114560 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | c7c743f99ed7 | screen_failed | S2 -17 % S4 -78 % S6 -37 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | f39f432a2707 | screen_failed | S2 -36148 % S4 -170658 % S6 -79596 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | ae9798fcf404 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 9154e394d673 | screen_failed | S2 -782520 % S4 -3677842 % S6 -1721543 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 7de1d991bc05 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | a80f44a256ae | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | e02546b6f4f3 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 1d6ec566a6c1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 1a793d5f6022 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 229adbbb0ddb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | cc8fde5e2367 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 1189ddae1732 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 2780eb6b1abf | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | c1272b389778 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | edb92e06d19d | screen_failed | S2 -265 % S4 -612 % S6 -528 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 3598262fec7f | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | c42229b571d5 | screen_failed | S2 -754249 % S4 -3544972 % S6 -1659349 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | b2a4a70091cc | evaluated | S2 294 % S4 795 % S6 638 % | c0001 | 0/6 | -13.02 | underpower / ripple |
| 17 | 1 | uct-049 | new_topology | 64298e3c245c | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 1c26a8e03924 | screen_failed | S2 -2 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | c642fe440fcf | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | bf3aab55180d | screen_failed | S2 -671330 % S4 -3155249 % S6 -1508582 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | f72d930e6c98 | screen_failed | S2 -22 % S4 -104 % S6 -59 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 10462e3b57b8 | screen_failed | S2 -92 % S4 -92 % S6 -136 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 4e3add2c38cc | screen_failed | S2 -63 % S4 -297 % S6 -139 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | ee6ae1713da1 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | fa02eeb2f0ee | screen_failed | S2 -47 % S4 -221 % S6 -136 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | bb4d6f95b2e3 | screen_failed | S2 -24643 % S4 -115889 % S6 -54268 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 486daf7ef535 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | a91f9fb3f010 | screen_failed | S2 -75 % S4 -353 % S6 -165 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 05d928dcdfe7 | evaluated | S2 319 % S4 893 % S6 685 % | c0042 | 0/6 | -5.52 | underpower / overvoltage / ripple |
| 21 | 2 | uct-062 | new_topology | f328cf8e4c13 | screen_failed | S2 -549 % S4 -2575 % S6 -1227 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | fde7aecbdbb2 | screen_failed | S2 -12 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 6ae8dbf5dec6 | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 53fdceee76d0 | screen_failed | S2 -11032 % S4 -51863 % S6 -24272 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 5b338e19528b | screen_failed | S2 -11 % S4 -52 % S6 -28 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | d300e96df8ee | screen_failed | S2 -190657 % S4 -896088 % S6 -408586 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 300d6f64e88b | screen_failed | S2 -202 % S4 -945 % S6 -458 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 328b4f11fade | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | d3ba6885281c | screen_failed | S2 -1056 % S4 -4959 % S6 -2323 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 412a10fbaaa9 | screen_failed | S2 -12 % S4 -58 % S6 -63 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 30ac55253a48 | screen_failed |  | - | - | - | sim_failed |
| 25 | 1 | uct-073 | new_topology | 1c967347d08c | screen_failed | S2 -62 % S4 -291 % S6 -171 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | dbdf0bbc931d | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 457bf3bde06c | screen_failed | S2 -199044 % S4 -935508 % S6 -426494 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 2acb20fc5d18 | screen_failed | S6 -162946 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 8724798a507a | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | d91511c595b3 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 5fb9dc380d0b | screen_failed | S2 -14 % S4 -61 % S6 -28 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 9e4d0b00d071 | screen_failed | S2 -20 % S4 -94 % S6 -45 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | f9c2132a1413 | screen_failed | S2 -975274 % S4 -4583787 % S6 -2145602 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | fffd9a8966d9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 8691766829f6 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 3d1a4b4d895e | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 44fd1712a001 | screen_failed |  | - | - | - | sim_failed |
| 29 | 2 | uct-086 | new_topology | d70cb3fca8d9 | screen_failed | S2 -5 % S4 -18 % S6 -10 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 2fdae9b756ce | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 74a934e9cc79 | screen_failed | S2 -645184 % S4 -3032363 % S6 -1419405 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | de8f87c5975b | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | b36ec051d404 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | be2d922549df | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | d0efdd14f683 | screen_failed | S2 -2927 % S4 -14025 % S6 -6573 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 2ee77eadcb8a | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 1a7ab77ceb90 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 176e549897ff | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 0218edbec434 | screen_failed | S2 -293 % S4 -1375 % S6 -628 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | d25dd91b43ab | screen_failed |  | - | - | - | sim_failed |
| 33 | 2 | uct-098 | new_topology | d7e8854956b4 | screen_failed | S2 -702 % S4 -2742 % S6 -1652 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 47aca5c6bed7 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | a857b6092286 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 3a464207e2c0 | screen_failed | S2 -6096 % S4 -28652 % S6 -13586 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | ff8e7e8e78c8 | screen_failed | S2 -12 % S4 -58 % S6 -27 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 9a11f8ccae79 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 9ac2369652f8 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 2cf625a57cb7 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 424e03df995d | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 6a4c28b4fb31 | screen_failed | S2 -1 % S4 -7 % S6 -18 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 60659885e546 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 67973c171204 | screen_failed | S2 -960263 % S4 -4513238 % S6 -2112580 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | b0d2e256eaf8 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 19371dc8baf0 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 23dfc6d452ab | screen_failed | S2 -905493 % S4 -4255817 % S6 -1992085 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 0a6b5d95831e | screen_failed | S2 -972116 % S4 -4568947 % S6 -2138656 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 2574aa0a0cdb | screen_failed | S2 -13 % S4 -59 % S6 -35 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 9cc93e96f171 | screen_failed | S2 -673996 % S4 -3167783 % S6 -1482792 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | d2bd71ff5a80 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | e4c98bbad6d5 | screen_failed | S2 -225070 % S4 -1057830 % S6 -495155 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | a03913bcec39 | screen_failed | S2 3 % S4 -14 % S6 2 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | b703498b04c4 | screen_failed | S2 -988 % S4 -3986 % S6 -2294 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 307a39d9bed9 | screen_failed | S2 -23 % S4 -107 % S6 -49 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 8703c6c24a32 | screen_failed | S2 -12 % S4 -55 % S6 -58 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 1091f5487775 | screen_failed |  | - | - | - | sim_failed |
| 41 | 3 | uct-123 | new_topology | 582fde3eaa9e | screen_failed | S2 -19 % S4 -87 % S6 -47 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | e5e4c4000119 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 0229f29850ff | screen_failed | S2 -976560 % S4 -4589833 % S6 -2148432 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 62d75023e705 | screen_failed | S2 -735 % S4 -3230 % S6 -1598 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | a9e5e06a416d | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 4c991fef4415 | screen_failed | S2 -34 % S4 -161 % S6 -109 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | af5584a90c27 | screen_failed | S2 -672083 % S4 -3158788 % S6 -1510122 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 6571ba62c2d7 | screen_failed | S2 -312 % S4 -1467 % S6 -687 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | c2151e75a2a0 | screen_failed | S2 -4654 % S4 -21873 % S6 -11213 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 07243651a06e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | d9bdc7688dc2 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 6dbf86dfb3d9 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | e9d2a0d0b7d8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | d6382a085e80 | screen_failed | S2 -12 % S4 -57 % S6 -50 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 79ea626673b0 | screen_failed | S2 -20 % S4 -95 % S6 -44 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | bb579384c8e8 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | e21bdcaac3ab | screen_failed | S2 -12729 % S4 -59843 % S6 -28007 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 77a56bfe545c | screen_failed |  | - | - | - | sim_failed |
| 47 | 3 | uct-141 | new_topology | 299e40e99275 | screen_failed | S2 -92 % S4 -432 % S6 -229 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 3042e16d73d8 | screen_failed | S2 -818050 % S4 -3844835 % S6 -1799710 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | de4be32fe111 | screen_failed | S2 -64307 % S4 -302243 % S6 -141475 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | cabed2c38465 | screen_failed | S2 -513363 % S4 -2412805 % S6 -1138525 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 5aca3a6ae5c4 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 9522b6f3be38 | screen_failed | S2 -688123 % S4 -3234256 % S6 -1526583 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | f09f06c79b6a | screen_failed | S2 -12 % S4 -58 % S6 -27 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 71a638948214 | screen_failed | S2 -26 % S4 -126 % S6 -63 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 24286bcd9d19 | screen_failed | S2 -937000 % S4 -4403902 % S6 -2061401 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | c3d4df0c9274 | screen_failed | S2 -464932 % S4 -2185180 % S6 -1022850 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 6441bf0355ef | screen_failed |  | - | - | - | sim_failed |
| 51 | 2 | uct-152 | new_topology | 7cb4f7b3c46a | screen_failed | S2 -836848 % S4 -3933186 % S6 -1841176 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | e5ddfd9d3d14 | screen_failed | S2 -4 % S4 -20 % S6 -44 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | c7bbb971c043 | screen_failed | S2 -913876 % S4 -4295216 % S6 -2010526 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | f7a6c0dc51dd | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | e75adfe5a646 | screen_failed | S2 -1 % S4 -5 % S6 -9 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 6bdae6362d74 | screen_failed | S2 -209535 % S4 -984816 % S6 -449865 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | c248fd24fa18 | screen_failed | S2 -65 % S4 -306 % S6 -143 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | eeef832a33bb | screen_failed | S2 -12 % S4 -55 % S6 -27 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | e32c1f137903 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 2743b9c8ad7b | screen_failed | S2 -21 % S4 -97 % S6 -45 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 4334cbd313ce | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | a8a65b36364b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 15a323b9cab2 | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 2e397a82cd14 | screen_failed |  | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | af0ee9edbb8e | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 63614d673654 | screen_failed | S2 -7 % S4 -31 % S6 -15 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 8abcaee99a38 | screen_failed | S2 -978158 % S4 -4597341 % S6 -2151947 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | fba042a1b41e | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 333e46767d61 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 14dbbd77659b | screen_failed | S2 -42817 % S4 -201233 % S6 -94198 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | fb2511ff262d | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 4407bfa8318b | screen_failed | S2 -973112 % S4 -4573627 % S6 -2140847 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 5280fad3b0d1 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 554820b4bd64 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | d759e4083406 | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 12d22499bbd1 | screen_failed | S2 -204022 % S4 -958901 % S6 -437121 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | dc431ce6ce1a | screen_failed | S2 -15 % S4 -62 % S6 -69 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | d4fe6d1b8a2c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 038f9f6cc309 | screen_failed | S2 -4567 % S4 -21467 % S6 -10083 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | c7081f256784 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 3c76c1fdd33e | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 5ebbaf7add23 | screen_failed | S2 -935405 % S4 -4396406 % S6 -2066062 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 092d98270986 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | c299fa5a5c37 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | ee0ec0b8ebb1 | screen_failed | S2 -6 % S4 -19 % S6 -17 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 6fd339e9cba6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | d9db74822404 | screen_failed | S2 -948 % S4 -3992 % S6 -2155 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 458fa4e183ca | screen_failed | S2 -102935 % S4 -483793 % S6 -228678 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | f2f59ea1cc7e | screen_failed | S2 -384435 % S4 -1806845 % S6 -885606 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 2fab032ab4bc | screen_failed | S2 -5442 % S4 -25577 % S6 -11973 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | d232e1c172ec | screen_failed | S2 -873030 % S4 -4103240 % S6 -1920665 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | a1431f96688a | screen_failed |  | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 0ea8380e95c2 | screen_failed | S2 -2300 % S4 -10812 % S6 -5091 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 06899e4afbc4 | screen_failed | S2 -86 % S4 -393 % S6 -185 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | c88f1e083c2a | screen_failed | S2 -53 % S4 -246 % S6 -133 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 644f1f556e81 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 746c598dc2ff | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 780d597207b5 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | b3be965cdafc | screen_failed | S2 -972950 % S4 -4572865 % S6 -2140490 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | c50a86fdffdc | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | efe7e2dc60c8 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 7b0fb1629a86 | screen_failed | S2 -199748 % S4 -938816 % S6 -427997 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | ddfc8a1fbcc6 | screen_failed | S2 -820856 % S4 -3858024 % S6 -1844996 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 5fd6a5c64a15 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-048 | 48 | -13.02 | 9.75 | c0026 | 0/6 |

51 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0026**: uct-048 (origin size, topology b2a4a70091cc)

```
S1 S pzn out ctrl=G1
C1 C 0 out 2.18e-07
C2 C 0 pzp 1.1e-05
S2 S n2 0 ctrl=G1
C3 C 0 n3 6.93e-08
D1 D pzn out DSCH
L1 L 0 n3 0.00957
D2 D pzp pzn DSI
R1 R n2 out 3.68e+04
G1 SYNC ton=5.76e-06s phase=-0.00241 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 4.77 | 4.88 | 129 | 0.2 | 10.4 | 19.2 | ok | ok | **FAIL** | ok | ok |
| S2 | 4.35 | 4.54 | 214 | 0.26 | 18.9 | 29.2 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| S3 | 9.07 | 9.12 | 77.6 | 0.0986 | 8.23 | 27.4 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 1.93 | 1.97 | 47.3 | - | 0.796 | 5.06 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 4.7 | 4.77 | 113 | 0.299 | 6.7 | 15.1 | ok | ok | **FAIL** | ok | ok |
| S6 | 3.84 | 3.95 | 135 | - | 6.71 | 15.5 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.99 | 3.04 | 70.8 | - | 2.7 | 8.26 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| H2 | 5.51 | 5.67 | 167 | 0.116 | 20.3 | 31.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H3 | 6.65 | 6.67 | 43.6 | 0.18 | 2.01 | 21.8 | ok | **FAIL** | ok | ok | ok |
| H4 | 4.12 | 4.31 | 289 | - | 11.3 | 30.1 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0026: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.129 | <= 0.05 | -1.57 |
| search | S2 | vout_min | 4.35 | >= 4.5 | -0.03 |
| search | S2 | ripple | 0.214 | <= 0.05 | -3.27 |
| search | S2 | settled | 0.031 | <= 0.02 | -0.55 |
| search | S3 | vout_max | 9.12 | <= 5.5 | -0.66 |
| search | S3 | ripple | 0.0776 | <= 0.05 | -0.55 |
| search | S4 | vout_min | 1.93 | >= 4.5 | -0.57 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | ripple | 0.113 | <= 0.05 | -1.25 |
| search | S6 | vout_min | 3.84 | >= 4.5 | -0.15 |
| search | S6 | ripple | 0.135 | <= 0.05 | -1.70 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 2.99 | >= 4.5 | -0.34 |
| heldout | H1 | ripple | 0.0708 | <= 0.05 | -0.42 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 5.67 | <= 5.5 | -0.03 |
| heldout | H2 | ripple | 0.167 | <= 0.05 | -2.34 |
| heldout | H2 | settled | 0.0296 | <= 0.02 | -0.48 |
| heldout | H3 | vout_max | 6.67 | <= 5.5 | -0.21 |
| heldout | H4 | vout_min | 4.12 | >= 4.5 | -0.08 |
| heldout | H4 | ripple | 0.289 | <= 0.05 | -4.78 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0228 | <= 0.02 | -0.14 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3782 s |
| model calls | 69 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2928 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22764 s |
| simulation wall time | 3780 s |
| screening simulations | 2454 |
| screening wall time | 3270 s |
| value sizing wall time | 308 s |
| designs proposed / invalid / duplicate | 205 / 0 / 0 |
| structures / passed the screen | 205 / 2 |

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
