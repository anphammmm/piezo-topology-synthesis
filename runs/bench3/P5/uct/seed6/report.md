# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/uct/seed6`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | ca55a8a7917a | screen_failed | S2 -19 % S4 -128 % S6 -42 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 54e40d7caafa | screen_failed | S2 -30 % S4 -203 % S6 -67 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | e90f23fb1907 | screen_failed | S2 -441 % S4 -2914 % S6 -998 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | f7eed05d9a75 | screen_failed | S2 -2056 % S4 -13704 % S6 -4522 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 644453b122e2 | screen_failed | S2 -135 % S4 -898 % S6 -296 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | f38704ab17af | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | e15352050652 | screen_failed | S2 -48 % S4 -227 % S6 -97 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 1ac14a934750 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | f1a7c1b94ffd | screen_failed | S2 -1469 % S4 -9795 % S6 -3378 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 3e952f991d63 | screen_failed | S2 -5488 % S4 -36586 % S6 -12073 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 7283926ddb04 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | e912142fd816 | screen_failed | S2 -107508 % S4 -716723 % S6 -243599 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | dc5da546aef8 | screen_failed | S2 -117660 % S4 -784398 % S6 -266566 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 22814b09ee75 | screen_failed | S2 -117520 % S4 -783468 % S6 -258544 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 5ef7cc0b526c | screen_failed | S2 -34 % S4 -227 % S6 -75 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 3f7d45855910 | screen_failed | S2 -141682 % S4 -944548 % S6 -311701 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 9e3f4f4a384b | screen_failed | S2 -44 % S4 -293 % S6 -97 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | bfac29155068 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 2fad2f05f503 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | b77752fc6e1f | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 3000c8d7a281 | screen_failed | S2 -92 % S4 -474 % S6 -195 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 17cf3ea4430a | screen_failed | S2 -92433 % S4 -616220 % S6 -218771 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | de3b9875cfd2 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | e5cd551ebb13 | screen_failed | S2 -4 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | d1f5d63331fa | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 8c9c7955c958 | screen_failed | S2 -1451 % S4 -9675 % S6 -3193 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 092e30325d0e | screen_failed | S2 -135906 % S4 -906040 % S6 -298994 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 4930c7c6cae1 | screen_failed | S2 -37 % S4 -249 % S6 -83 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | e69ad779521f | screen_failed | S2 -9 % S4 -59 % S6 -20 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 9793f6a36bc5 | screen_failed | S2 -92434 % S4 -616229 % S6 -218780 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | d26952c1840a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | d2fdb1d38bd4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 088e68b3e934 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 7af09fd13072 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | e88cc10c415e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 39a028781285 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 5b8f41bc88f3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 81e1196bc770 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 40ec56a8d0eb | screen_failed | S2 27 % S4 175 % S6 71 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | ee6c3ae4b36e | screen_failed | S2 -99387 % S4 -662583 % S6 -218652 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 6c0aeb88bd52 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 698c84358459 | screen_failed | S2 -144379 % S4 -962528 % S6 -317634 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | ca616eaba775 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | b2a215784bae | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 2e9bdd01aa6d | screen_failed | S2 -130973 % S4 -873152 % S6 -288140 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 40f90bcbcc10 | screen_failed | S2 -2 % S4 -12 % S6 -17 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 589f1ca751ff | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | f497ef544f24 | screen_failed | S2 -66130 % S4 -439842 % S6 -149835 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 0a086e7095b7 | screen_failed | S2 -141335 % S4 -942233 % S6 -310937 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | c0ea25525586 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | fc5056f011d1 | screen_failed | S2 -125918 % S4 -839455 % S6 -277020 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 93c04cf3e193 | screen_failed | S2 -146751 % S4 -978343 % S6 -322853 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 75f4ca0f91a4 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 72e7f8acf1be | screen_failed | S2 -10 % S4 -64 % S6 -21 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | f9eed7323902 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 9bb56d8e93e5 | screen_failed | S2 -42003 % S4 -280021 % S6 -115467 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | a7c4933d23d0 | screen_failed | S2 -65835 % S4 -438900 % S6 -160877 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | bc9f72fd1105 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | c053054f47a8 | screen_failed | S2 -69 % S4 -166 % S6 -163 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | ef9b536fb00b | screen_failed | S2 -20825 % S4 -138830 % S6 -48145 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 8f6815a3d5ef | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 8e83253040b9 | screen_failed | S2 -13 % S4 -87 % S6 -29 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 53963e32b49a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | adb3b66cf5d8 | screen_failed | S2 -4 % S4 -30 % S6 -22 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 98f81ace6569 | screen_failed | S2 -44 % S4 -295 % S6 -97 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | c84f69b4d734 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | cb79390ba202 | screen_failed | S2 -113045 % S4 -753630 % S6 -256125 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 8040e1999419 | screen_failed | S2 -1 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 588343b7f994 | screen_failed | S2 -1 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 7352593e396d | screen_failed | S2 -59 % S4 -396 % S6 -134 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | d6908060461f | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 9d5766e316c3 | screen_failed | S2 -34 % S4 -224 % S6 -74 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 0887f059af56 | screen_failed | S4 -28 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 3060f270d57a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 604b2df8032a | screen_failed | S2 -137 % S4 -867 % S6 -316 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 182dc03207cb | screen_failed | S2 -11 % S4 -73 % S6 -24 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | e5431b51454b | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 5e90d9879887 | screen_failed | S2 -185 % S4 -1233 % S6 -407 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 7ac06a904a12 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | b0003299e81a | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | fe8e513ce4fa | screen_failed | S2 -121 % S4 -583 % S6 -285 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | b03ebedcb786 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 86319dd14f02 | screen_failed | S2 -9 % S4 -49 % S6 -21 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 9f1f2ab48624 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | aef2719f161f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 3da5531c01f6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 04624b0e0aa5 | screen_failed | S2 -138 % S4 -810 % S6 -299 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 4b981fc776ea | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 9882bd2677a4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 05ff41de7785 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 508392de77dc | screen_failed | S2 -80779 % S4 -538525 % S6 -183107 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 9094d00175b0 | screen_failed | S2 -3690 % S4 -24342 % S6 -8393 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 1ab8ac921e9c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 758dc6b9c096 | screen_failed | S2 -147 % S4 -967 % S6 -325 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 9eaa055451f5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 6b2f9bab0bb9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 39d444243b30 | screen_failed | S2 -56066 % S4 -373772 % S6 -123345 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | e1279b93c4ed | screen_failed | S2 -66644 % S4 -444295 % S6 -168937 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | a1bb4e307196 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 73d589cacee4 | screen_failed | S2 -126 % S4 -825 % S6 -276 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | bb40006bf8e4 | screen_failed | S2 -4 % S4 -30 % S6 -9 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | b759651f4417 | screen_failed | S2 -24559 % S4 -163723 % S6 -67309 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 6db1d74943c6 | screen_failed | S2 -146735 % S4 -978235 % S6 -322818 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 78cd49c0fb58 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 1792050ce279 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | b0c21aee5a4f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 21c1c0757aee | screen_failed | S2 -22 % S4 -146 % S6 -51 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | ed79b05969cc | screen_failed | S2 -143342 % S4 -955613 % S6 -315352 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 92a576d817b7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | f6f4359f9e00 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | ffa25f2c7551 | screen_failed | S2 -52 % S4 -348 % S6 -115 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 7d0f3b57bf3c | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | fd260bdd5ddd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | d730cb53457a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | f06bebd38f2b | screen_failed |  | - | - | - | sim_failed |
| 39 | 2 | uct-116 | new_topology | d2abc4ed5f1b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 4041af578040 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 74143863accc | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | a6d9b9dd7d55 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 110aa81ed9cf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | ce67e61fcd44 | screen_failed | S2 -42 % S4 -282 % S6 -93 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | c14a84717479 | screen_failed | S2 -146651 % S4 -977671 % S6 -322631 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 3ccc47d51ca5 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 06ab5be2f680 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | e3419e3fcb69 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | e153233f5a6b | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | d8e492a2c541 | screen_failed | S2 -24821 % S4 -165476 % S6 -68015 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | fc24b9a2e082 | screen_failed | S2 -145568 % S4 -970454 % S6 -320252 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | f9e186b4e3f2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | d7ab4ed83db2 | screen_failed | S2 -82 % S4 -548 % S6 -181 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | e06dd0cd6914 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | cea34f862043 | screen_failed | S2 -19 % S4 -129 % S6 -42 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 87c2c6afefc2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | c536a19ec6fb | screen_failed | S2 -121 % S4 -804 % S6 -275 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | f73bc3860c03 | screen_failed | S2 -12 % S4 -79 % S6 -39 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 71995022d8d8 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 210b857bc492 | screen_failed | S2 -21 % S4 -138 % S6 -48 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | b1d3366a6843 | screen_failed | S2 -638 % S4 -4251 % S6 -1403 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 47e597b44399 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 50e5820fbc3b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 747bef061be8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | cba22422cd47 | screen_failed | S2 -42 % S4 -281 % S6 -97 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | a8a2eb4ae572 | screen_failed | S2 -87184 % S4 -581226 % S6 -200925 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | c4779285169f | screen_failed | S2 -2044 % S4 -13624 % S6 -4629 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 49358f8527c1 | screen_failed | S2 -10 % S4 -66 % S6 -22 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 89f47d3db0d0 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | ed4587769c30 | screen_failed | S2 -5 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 97402c2a02ae | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 98afdf511394 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | f53bea02b923 | screen_failed | S2 -6 % S4 -36 % S6 -12 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | a518350ba07c | screen_failed | S2 -10 % S4 -64 % S6 -21 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 77e55fdf555e | screen_failed | S2 -12 % S4 -64 % S6 -27 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 6c1e70bf5f42 | screen_failed | S2 -7 % S4 -42 % S6 -17 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | af8a3c78b07c | screen_failed | S2 -149 % S4 -995 % S6 -328 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 93bddfe8e685 | screen_failed | S2 -5 % S4 -35 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 4e4196b1d6ac | screen_failed | S2 -146982 % S4 -979882 % S6 -323362 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 9ae49201c6bf | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | a0a30699172e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | a77f867a6a90 | screen_failed | S2 -92433 % S4 -616220 % S6 -218771 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 0665d3e44a4a | screen_failed | S2 -64305 % S4 -428682 % S6 -146448 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 73bf674b6e86 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 27d8d8f35e0e | screen_failed | S2 -32325 % S4 -215502 % S6 -71116 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 1387e074cd5b | screen_failed | S2 -36001 % S4 -240056 % S6 -79202 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 9105925ee404 | screen_failed | S2 -89867 % S4 -599114 % S6 -206648 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 2f45df81bfdd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | ee5cee722364 | screen_failed | S2 -15 % S4 -101 % S6 -33 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | f3ec4f9f6782 | screen_failed | S2 -108 % S4 -706 % S6 -238 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | fc5b0ccc8ab3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 509cbc11fcc0 | screen_failed | S2 -42207 % S4 -281378 % S6 -97432 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | d603982418c8 | screen_failed | S2 -43487 % S4 -289912 % S6 -98659 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 14f4efb02fc9 | screen_failed | S2 -92 % S4 -610 % S6 -228 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | f29ebd94ada2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | afc188deaecd | screen_failed | S2 -5702 % S4 -38013 % S6 -12544 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 24ee7dc1f576 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | fd46c5066184 | screen_failed | S2 -139229 % S4 -928191 % S6 -306303 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 053305dc0e84 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 74fae0d479fa | screen_failed | S2 -5 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 40ca56c912db | screen_failed | S2 -5 % S4 -34 % S6 -24 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 9cb400097cb3 | screen_failed | S2 -5570 % S4 -37136 % S6 -12688 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 451c67131e95 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | c532983dc35b | screen_failed | S2 -67 % S4 -449 % S6 -148 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | b707108c521b | screen_failed | S4 -28 % S6 -9 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | cebc24900db7 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 89e4b8dc4744 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | db45f321889f | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | ed614e725e45 | screen_failed | S2 -54 % S4 -377 % S6 -119 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 2314d8ad82dd | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | c34e72651f39 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 93869ddef3d0 | screen_failed | S2 -392 % S4 -2613 % S6 -893 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | c7bf128ffca5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 50437165813b | screen_failed | S2 -5 % S4 -33 % S6 -10 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 52e8f9960ef4 | screen_failed |  | - | - | - | sim_failed |
| 65 | 1 | uct-193 | new_topology | 0ad53719ff2d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 282047628832 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | ab187dc6fc1f | screen_failed | S2 -125 % S4 -836 % S6 -302 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 0dfa37e8d1e1 | screen_failed | S2 -145195 % S4 -967966 % S6 -319429 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 185ff9de0b85 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 9aa14149f752 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 16d2a0c3fc91 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | b095217569bb | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 747c94163b09 | screen_failed | S2 -9217 % S4 -61444 % S6 -20276 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 84306523fd05 | screen_failed | S2 -8 % S4 -52 % S6 -17 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 21f04e6a3ac4 | screen_failed | S2 -0 % S4 -23 % S6 -3 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | c5c7ad286c71 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 540cfb387b63 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | cabf862d0581 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 5600bf1cbf2d | screen_failed | S2 -114875 % S4 -765611 % S6 -260250 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | eb5c27859fc8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | cf97f2203e2c | screen_failed | S2 -4 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 5a56bdf3770a | screen_failed |  | - | - | - | sim_failed |
| 71 | 1 | uct-211 | new_topology | fe70480c2c51 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 786ccf34b1b2 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 6ee1d8035aa3 | screen_failed | S2 -15 % S4 -103 % S6 -34 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 81eca38a5819 | screen_failed |  | - | - | - | sim_failed |
| 72 | 2 | uct-215 | new_topology | 58666b9c7d8d | screen_failed | S2 -121987 % S4 -813247 % S6 -268372 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 9cebe2c144b7 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 13d306bc1042 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 2b66cab2b78f | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | b167bb181bbb | screen_failed | S2 -53 % S4 -356 % S6 -130 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | b171b50d3e96 | screen_failed | S2 -266 % S4 -1776 % S6 -582 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | e36a54b3403d | screen_failed | S2 -43 % S4 -283 % S6 -94 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 83c5a13fcf43 | screen_failed | S2 -131 % S4 -866 % S6 -289 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 83bb47df00d7 | screen_failed | S2 -541 % S4 -3611 % S6 -1190 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 05dc6e7a57ab | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 774ef022234e | screen_failed | S2 -43515 % S4 -290101 % S6 -95733 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 566e3f812aea | screen_failed | S2 -1111 % S4 -7404 % S6 -2443 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | dd6e5ac52f8b | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | bd82cf1bac86 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 89f6c71158d0 | screen_failed | S2 -155 % S4 -1036 % S6 -342 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 8b4c84292942 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | d93664ff9d55 | screen_failed | S2 -30 % S4 -201 % S6 -66 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | b66c09b772a6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | a17d1f424fcb | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | dda5d2ae866d | screen_failed | S2 -88200 % S4 -587997 % S6 -194040 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | 6965e91ebd1a | screen_failed | S2 -5 % S4 -34 % S6 -11 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | d7830ba645e8 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | acd832b28c87 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | 01856c7325dc | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 8533289efe15 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | bdf13afe2ea8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | 00f9ffef69a3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | 89ce63516d56 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | a6e4268d9ee7 | screen_failed | S2 -69510 % S4 -463403 % S6 -158294 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | bcf599fe6f70 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 9a7c380fc979 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | f5108dbbf37b | screen_failed | S2 -4 % S4 -24 % S6 -8 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | 504b0a95f2e3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | e8681296d2e3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | 8e660c1b21e0 | screen_failed | S2 -436 % S4 -2909 % S6 -960 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | 6bfdc1ca1b97 | screen_failed | S2 -71 % S4 -263 % S6 -125 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | 0da4a917d530 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 84 | 3 | uct-252 | new_topology | 136ee0a96b9a | screen_failed | S2 -1829 % S4 -12194 % S6 -4024 % | - | - | - | underpower |
| 85 | 1 | uct-253 | new_topology | 35302061f8bf | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |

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
| 85 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |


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
| search | S1 | ripple | 0.0262 | <= 0.02 | -0.31 |
| search | S1 | startup | 0.269 | <= 0.15 | -0.79 |
| search | S1 | settled | 0.022 | <= 0.01 | -1.20 |
| search | S2 | vout_min | 1.76 | >= 1.8 | -0.02 |
| search | S2 | ripple | 0.0203 | <= 0.02 | -0.02 |
| search | S2 | startup | not reached | <= 0.15 | -1.00 |
| search | S3 | vout_max | 5.72 | <= 3.6 | -0.59 |
| search | S3 | ripple | 0.0844 | <= 0.02 | -3.22 |
| search | S3 | settled | 0.103 | <= 0.01 | -9.29 |
| search | S4 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S4 | ripple | 0.0208 | <= 0.02 | -0.04 |
| search | S4 | startup | not reached | <= 0.15 | -1.00 |
| search | S4 | settled | 0.024 | <= 0.01 | -1.40 |
| search | S5 | ripple | 0.0435 | <= 0.02 | -1.17 |
| search | S5 | startup | 0.318 | <= 0.15 | -1.12 |
| search | S5 | settled | 0.0439 | <= 0.01 | -3.39 |
| search | S6 | startup | 0.379 | <= 0.15 | -1.53 |
| search | S6 | settled | 0.0117 | <= 0.01 | -0.17 |
| heldout | H1 | vout_min | 1.63 | >= 1.8 | -0.09 |
| heldout | H1 | ripple | 0.0202 | <= 0.02 | -0.01 |
| heldout | H1 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H1 | settled | 0.0199 | <= 0.01 | -0.99 |
| heldout | H2 | ripple | 0.0239 | <= 0.02 | -0.20 |
| heldout | H2 | startup | 0.203 | <= 0.15 | -0.35 |
| heldout | H2 | settled | 0.0155 | <= 0.01 | -0.55 |
| heldout | H3 | vout_max | 6.95 | <= 3.6 | -0.93 |
| heldout | H3 | ripple | 0.107 | <= 0.02 | -4.36 |
| heldout | H3 | settled | 0.136 | <= 0.01 | -12.57 |
| heldout | H4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| heldout | H4 | ripple | 0.0254 | <= 0.02 | -0.27 |
| heldout | H4 | startup | not reached | <= 0.15 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3684 s |
| model calls | 85 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20434 s |
| simulation wall time | 3682 s |
| screening simulations | 3003 |
| screening wall time | 3517 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 253 / 0 / 0 |
| structures / passed the screen | 253 / 0 |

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
