# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/uct/seed8`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 15006812feee | screen_failed | S2 -21 % S4 -83 % S6 -43 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | ee5167cbf907 | screen_failed | S2 -1 % S4 -5 % S6 1 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 6c9b139c88fc | screen_failed | S2 -12 % S4 -55 % S6 -27 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 2097576bbca8 | screen_failed |  | - | - | - | sim_failed |
| 2 | 2 | uct-005 | new_topology | 0843d6de7dc1 | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | fe3508a58381 | screen_failed |  | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | c73c390d3392 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 66fb0ffb9b22 | screen_failed | S2 -132211 % S4 -618859 % S6 -287236 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 17e00e18ed82 | screen_failed | S2 -789 % S4 -3692 % S6 -1706 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 2a0c2ab17d89 | screen_failed |  | - | - | - | sim_failed |
| 4 | 2 | uct-011 | new_topology | 1929b364ad93 | screen_failed | S2 -427 % S4 -1997 % S6 -908 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 07567243c217 | screen_failed | S2 -1643 % S4 -7687 % S6 -3503 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | ff9a23afdd7d | screen_failed | S2 -267789 % S4 -1253486 % S6 -586318 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | ef82de3f62c9 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 847dab1519aa | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | ac801e4ea5f0 | screen_failed | S2 -459603 % S4 -2151331 % S6 -977878 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | fac3b3fa9801 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 5a4ff12f1e5b | screen_failed | S2 -6488 % S4 -30367 % S6 -14501 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 571ef6ce375b | screen_failed | S2 -309371 % S4 -1448120 % S6 -658236 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 6b75e75bb537 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | e992310ae594 | screen_failed | S2 -16 % S4 -75 % S6 -35 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | e489ca119d52 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 80cec639e431 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 9b46c8a3e116 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 64208d37f36c | screen_failed | S2 -59 % S4 -270 % S6 -371 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 5edbc0756393 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | e1b9f5e94c13 | evaluated | S2 365 % S4 718 % S6 670 % | c0001 | 0/6 | -15.42 | sim_failed / overvoltage / slow_start / not_settled / ripple |
| 10 | 1 | uct-028 | new_topology | 1104e1091825 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | f29446bf7314 | screen_failed | S2 -404649 % S4 -1894101 % S6 -860955 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | ca4d05727d7b | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 02cafe7e4c4b | screen_failed | S2 -41 % S4 -191 % S6 -87 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | dc24ff760e93 | screen_failed | S2 -2 % S4 -19 % S6 -10 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 79e466f7f378 | screen_failed | S2 -295 % S4 -1376 % S6 -651 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 2af99c1ab559 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | aea4b1f59bb3 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 3cad750466ef | screen_failed | S2 -289302 % S4 -1354180 % S6 -627955 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | b18ce0138ec0 | screen_failed | S2 -76015 % S4 -355816 % S6 -171487 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 073b731003f7 | screen_failed | S2 -105 % S4 -491 % S6 -230 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | d0e4516a80b2 | screen_failed | S2 -6794 % S4 -31802 % S6 -14456 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 6c3692b3d859 | screen_failed | S2 -481 % S4 -2251 % S6 -1023 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | ecd31ae9078d | screen_failed | S2 -453121 % S4 -2120994 % S6 -964088 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 6586874e066a | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 5bbc0d788644 | screen_failed | S2 -34 % S4 -158 % S6 -72 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 84b7143b00e9 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 205697b004c9 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 17da141bfed8 | screen_failed | S2 -460492 % S4 -2155493 % S6 -979770 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 6b72b4c4116c | screen_failed | S2 -8 % S4 -42 % S6 -17 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | dc249ab64786 | screen_failed | S2 -15 % S4 -69 % S6 -32 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 77116751cbc8 | screen_failed | S2 -4870 % S4 -22796 % S6 -10363 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | a9dfa22009a6 | screen_failed | S2 -131264 % S4 -614429 % S6 -279286 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 1f198ddec823 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 16d6f9bc867e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 2e7370eb0458 | screen_failed | S2 -393 % S4 -1284 % S6 -822 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 346e4c9264d3 | screen_failed | S2 -450619 % S4 -2109274 % S6 -958763 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 04d6d93d9029 | evaluated | S2 145 % S4 143 % S6 246 % | c0050 | 0/6 | 7.16 | underpower / ripple |
| 19 | 2 | uct-056 | new_topology | 2f01d3ad723b | screen_failed | S2 -394414 % S4 -1846195 % S6 -839180 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | f4b78008f6f9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | ffb818acda06 | screen_failed | S2 -18 % S4 -83 % S6 -38 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | f88d1f4fe721 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | c7f7b346d17a | screen_failed | S2 -859 % S4 -3477 % S6 -1851 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | f0d3fd0b4fba | screen_failed | S2 -262 % S4 -1225 % S6 -578 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 46747632154f | screen_failed | S2 -988 % S4 -4623 % S6 -2150 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 4997b700f018 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 4d4577c0934d | screen_failed | S2 -5 % S4 -20 % S6 -10 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 13efaf45d366 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 8cbc1c9304c3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 19539cfe71a4 | screen_failed | S2 -31 % S4 -145 % S6 -66 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 4dd4efc46265 | screen_failed | S2 -108 % S4 -507 % S6 -234 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 687dd17da8d6 | screen_failed | S2 -43591 % S4 -204092 % S6 -101091 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | de8c0f286e0b | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 618e6da2b36c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | ef78f2fd1a21 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 9b5628c9791d | screen_failed | S2 -18 % S4 -84 % S6 -38 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | d379b9859cf4 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | d4933b356f18 | screen_failed | S2 -16 % S4 -48 % S6 -30 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | ae1c594729df | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 018c5d3bf495 | screen_failed | S2 -72 % S4 -337 % S6 -153 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 961337691adf | screen_failed | S2 -10 % S4 -51 % S6 -22 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 9bac0446ead4 | screen_failed | S2 -305 % S4 -1428 % S6 -649 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 23afbe85f751 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | d6d91a9b4311 | screen_failed | S2 -204560 % S4 -957513 % S6 -448106 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | b8dfc866fb31 | screen_failed | S2 0 % S4 0 % S6 10 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 06af813750c5 | screen_failed |  | - | - | - | sim_failed |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-027 | 48 | -15.42 | -6.20 | c0045 | 0/6 |
| c0050 | uct-055 | 48 | 7.16 | 7.24 | c0075 | 0/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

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
| S2 | 6 % |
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

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3926 s |
| model calls | 28 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 1748 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 27745 s |
| simulation wall time | 3925 s |
| screening simulations | 990 |
| screening wall time | 1025 s |
| value sizing wall time | 2580 s |
| designs proposed / invalid / duplicate | 83 / 0 / 0 |
| structures / passed the screen | 83 / 2 |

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
