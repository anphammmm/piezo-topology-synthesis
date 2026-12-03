# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/uct/seed4`. Stop reason: **sim_budget**. Selected design: **c0046** (uct-191).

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
| 1 | 1 | uct-001 | new_topology | 66f19d207c3d | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | f8203a1aade9 | screen_failed | S2 -2 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 9b4a5d9bf5eb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | a3b9822786a3 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 8fc4d046407c | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 5791ae02a6a1 | screen_failed | S2 -6 % S4 -40 % S6 -14 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 3d69ee3dc74a | screen_failed | S2 -8 % S4 -52 % S6 -17 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 261b78e221bc | screen_failed | S2 -1 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | d66626be72e0 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | d94a55c0640b | screen_failed | S2 -6 % S4 -41 % S6 -13 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 07185d807083 | screen_failed | S2 -111280 % S4 -741867 % S6 -244816 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | f682ab2e11bc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 8f70dc0175fe | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | c0131258d355 | screen_failed | S2 -146751 % S4 -978337 % S6 -322851 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | a7ad64e7d387 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 87eadd466886 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | fcd64910548b | screen_failed | S2 -1 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | fcac09ad2be7 | screen_failed | S2 -143438 % S4 -956255 % S6 -315564 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | affd23e7ca36 | screen_failed | S2 -145442 % S4 -969614 % S6 -319973 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 3c857d48a47b | screen_failed | S2 -133635 % S4 -890901 % S6 -293997 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 911b51d425fe | screen_failed | S2 -98684 % S4 -657895 % S6 -217105 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | da7dc54b609c | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | f8c10db5c862 | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | ea86b6cf29c0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | afe1372950c4 | screen_failed | S2 -5 % S4 -36 % S6 -13 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 5e6fd9815de2 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | dd20a40c92eb | screen_failed | S2 -607 % S4 -4047 % S6 -1398 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 228ec864b27f | screen_failed | S2 -11 % S4 -76 % S6 -26 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | c87ff3b69499 | screen_failed | S2 -33 % S4 -213 % S6 -76 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 00dc6d851d2c | screen_failed | S2 -318 % S4 -2119 % S6 -721 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | a53211cad852 | screen_failed | S2 -25 % S4 -167 % S6 -56 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | c3728c0eeead | screen_failed | S2 -99668 % S4 -664452 % S6 -224829 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 4e7d7b39cfa2 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | c5b267f80c21 | screen_failed | S2 -28345 % S4 -188965 % S6 -76737 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 50632729a177 | screen_failed | S2 -145694 % S4 -971291 % S6 -320526 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | cf6b67e35870 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | c0a44f0c09b0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 2dfc1ef7b932 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 92a5f8aa50ee | screen_failed | S2 -30 % S4 -185 % S6 -67 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | bab67aac9434 | screen_failed | S2 -15055 % S4 -100369 % S6 -34830 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 0900d2486203 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 0f00ba77320e | screen_failed | S2 -57476 % S4 -383173 % S6 -141296 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 03f8ae83496b | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 52d631e9af09 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | bed3e15cbccc | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 7d25aaf94abd | screen_failed | S2 -89982 % S4 -599878 % S6 -207369 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 4da9c004ec61 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 7466bb9dc866 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | e89935e97794 | screen_failed | S2 -5 % S4 -31 % S6 -10 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | e1d492b8ab22 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | fb8b8b545a03 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 3c8253c7631b | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 62aeacb188ba | screen_failed | S2 -66752 % S4 -445013 % S6 -152030 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | fa7ee5947fb5 | screen_failed | S2 -71 % S4 -473 % S6 -156 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 28ab2b1be13e | screen_failed | S2 -21 % S4 -139 % S6 -46 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | e9a2bf2a8f10 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 7e0547f73d30 | screen_failed | S2 -25186 % S4 -167905 % S6 -69067 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 5ed91d728110 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 8ce745908d94 | screen_failed | S2 -0 % S4 4 % S6 1 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | bcafefaa6e1a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | e163982c498d | screen_failed | S2 -3 % S4 -25 % S6 -20 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 63d9c7db07ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 3fb80d0834ed | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 9b47fb6c12bb | screen_failed | S2 -7 % S4 -44 % S6 -15 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | d93a6fe2bd63 | screen_failed | S2 -146698 % S4 -977984 % S6 -322735 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 49dfe203f475 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 8bd54e987779 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | ca03633ff36c | screen_failed | S2 -24645 % S4 -164298 % S6 -67552 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 806b3cfe0718 | screen_failed | S2 -100454 % S4 -669692 % S6 -227638 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 93c59f383127 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 065c66ea77d5 | screen_failed | S2 -6 % S4 -35 % S6 -12 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | f9d11664a60c | screen_failed | S2 -110375 % S4 -735832 % S6 -242825 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | da099348abe4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | f94b8051f847 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 0109abfe989b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | f721c86d1b6b | screen_failed | S2 -73 % S4 -484 % S6 -160 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | d068098f5255 | screen_failed | S2 -99127 % S4 -660834 % S6 -224582 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | dd81f88f4ff8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | fa49a0b008ef | screen_failed | S2 0 % S4 -3 % S6 -0 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 0c1958c3f92b | screen_failed | S2 -145351 % S4 -969005 % S6 -319772 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | adc2e508f192 | screen_failed | S2 -1 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 76cd5c371586 | screen_failed | S2 -3063 % S4 -20423 % S6 -6740 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 3d071e969e25 | screen_failed |  | - | - | - | sim_failed |
| 28 | 3 | uct-084 | new_topology | 381282fadf1c | screen_failed | S2 -3 % S4 -26 % S6 -7 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 215435134e16 | screen_failed |  | - | - | - | sim_failed |
| 29 | 2 | uct-086 | new_topology | 85012618c860 | screen_failed | S2 -4 % S4 -30 % S6 -11 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 84e7eafb34c7 | screen_failed | S2 -146637 % S4 -977582 % S6 -322602 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 1ca0ece592fb | screen_failed |  | - | - | - | sim_failed |
| 30 | 2 | uct-089 | new_topology | cbc24fe37af2 | screen_failed | S2 -356 % S4 -2373 % S6 -772 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | b8ca450d69db | screen_failed | S2 -117114 % S4 -780757 % S6 -265331 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | f9b7e1fecc0f | screen_failed | S2 -15 % S4 -102 % S6 -37 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | bb785f8e88ea | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | ad363183ecfa | screen_failed | S2 -25 % S4 -168 % S6 -57 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | ac12060ce27e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | ca123cba8d77 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 9775dbe01c46 | screen_failed | S2 -84101 % S4 -560673 % S6 -193749 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | d7836de69b04 | screen_failed | S2 -125402 % S4 -836012 % S6 -275884 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 81e08959de50 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 22c2d8a264cf | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | b5f28819e93e | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | d0344d2e07a3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 51d4d9f8d6c4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 4a41a940430b | screen_failed | S2 -12 % S4 -83 % S6 -27 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 08077eeb26d0 | screen_failed | S2 -1 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | df7ee824e310 | screen_failed | S2 -11 % S4 -71 % S6 -24 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 78dbd8e3a38e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | cbc904ec4be0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | f1484d068ed1 | screen_failed | S2 -101340 % S4 -675602 % S6 -222949 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | c9ed33e9e9e4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 7e3ff17fe8e4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 62a537533c2f | screen_failed | S2 -23 % S4 -157 % S6 -53 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 76dc7c610a1f | screen_failed | S2 -28933 % S4 -192885 % S6 -63652 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | d2b18e0bbb1f | screen_failed | S2 -44104 % S4 -294029 % S6 -108740 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 6a4ee1d747ef | screen_failed | S2 -1242 % S4 -8278 % S6 -2762 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | abfab6e123a3 | screen_failed | S2 -9 % S4 -59 % S6 -19 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 62f3a3cf2137 | screen_failed | S2 -1 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 02f1a63df67e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | dd82d5759f31 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | d4219f97ea92 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | fcdf6f4a7c92 | screen_failed | S2 -101342 % S4 -675616 % S6 -229647 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | dbde80663a1c | screen_failed | S2 -6 % S4 -31 % S6 -27 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 61abafb3fd6c | screen_failed | S2 -1008 % S4 -6719 % S6 -2217 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 6553cb0e336a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 157b99475b13 | screen_failed | S2 -354 % S4 -2360 % S6 -827 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 0d332371fa1f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 2a9f2b24216c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 63023f7670c0 | screen_failed | S2 -16 % S4 -103 % S6 -34 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 03d2eeb428d5 | screen_failed | S2 -39353 % S4 -262355 % S6 -86577 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 91c476f5d4ef | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 248be4bcd6f8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | ade83bc3ad86 | screen_failed | S2 -5 % S4 -31 % S6 -11 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 06dbf0341980 | screen_failed | S2 -84936 % S4 -566242 % S6 -195763 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | d804f98c420c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 3cbc2f874f2b | screen_failed | S2 -72 % S4 -478 % S6 -158 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | a75fc521b6ae | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 5c9e840c3fbb | screen_failed | S2 -197 % S4 -1315 % S6 -446 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 36617461aa29 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | ca6c0f357f53 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 02c58f378a15 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | ce5659a19fe2 | screen_failed | S2 -142 % S4 -944 % S6 -327 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 6faf2b579888 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 11ce96f6dd18 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 21b00b8e2d27 | screen_failed | S2 -117921 % S4 -786129 % S6 -267158 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | a437afe07c25 | screen_failed | S2 -36 % S4 -242 % S6 -80 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 89d2d26daa5b | screen_failed | S2 -62 % S4 -410 % S6 -139 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 643e447fa88f | screen_failed | S2 -78100 % S4 -520668 % S6 -180042 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 1df1b3721518 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | e21753c36b93 | screen_failed | S2 -1 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | ac1dc7dab667 | screen_failed | S2 -2254 % S4 -15029 % S6 -4960 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 14d6846a5b9f | screen_failed | S2 -1 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 137b6bf4676c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 5e62d31b3c45 | screen_failed | S2 -99 % S4 -311 % S6 -213 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | e8d5c3ae8d06 | screen_failed | S2 0 % S4 -10 % S6 1 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | a66201120e66 | screen_failed | S2 -146 % S4 -975 % S6 -322 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | f26e7f1c5e6f | screen_failed | S2 -145923 % S4 -972822 % S6 -321031 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 54fc7d451910 | screen_failed | S2 -133306 % S4 -888710 % S6 -293274 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | beb659edc305 | screen_failed | S2 -122969 % S4 -819796 % S6 -273024 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 89a717404a83 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | b848f5abe72a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 109eaffe5490 | screen_failed | S2 -146893 % S4 -979291 % S6 -323164 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | e07777ec1b11 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | f5a3c1049a02 | screen_failed | S2 -1372 % S4 -9148 % S6 -3019 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | b66f61cd5e0f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | f9703759c2eb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 58d973c176c2 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 3d4270cf19a2 | screen_failed | S2 -4 % S4 -30 % S6 -9 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | a7ef6dbe7efc | screen_failed | S2 -68570 % S4 -457131 % S6 -158119 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | eceb1da81438 | screen_failed | S2 -12 % S4 -79 % S6 -32 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | ec59cdc8079f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 962ce7acafb5 | screen_failed | S2 -200 % S4 -1332 % S6 -446 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | ff8fb1989d7d | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | b709f6fedf67 | screen_failed | S2 -83791 % S4 -558609 % S6 -190715 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | ffc66765a109 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 6185b4d723ac | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | bb2ccfe925f8 | screen_failed | S2 -92134 % S4 -614225 % S6 -202694 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 4676e47dbdc1 | screen_failed | S2 -107491 % S4 -716605 % S6 -236480 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 91144fca04c1 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 3b267a9ef4cd | screen_failed | S2 -56755 % S4 -378369 % S6 -124862 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | f074700b621d | screen_failed | S2 -101932 % S4 -679544 % S6 -224250 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 10da67f6e91f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 3269d8de4d75 | screen_failed | S2 -1 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 99e9da6cf246 | screen_failed | S2 -4 % S4 -27 % S6 -8 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 967ec8ae5be2 | screen_failed | S2 -70670 % S4 -471131 % S6 -160926 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 90be0c053925 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 52405a6abb28 | screen_failed | S2 -684 % S4 -4558 % S6 -1518 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | e34730271556 | screen_failed | S2 -182 % S4 -1216 % S6 -413 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 8ca93eccda77 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | fb2e2ab6afb9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 3f9b92cd94c8 | screen_failed | S2 -33 % S4 -220 % S6 -80 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | c43e1a64f652 | screen_failed | S2 -57901 % S4 -386008 % S6 -127383 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | bf470903f147 | evaluated | S2 71 % S4 124 % S6 144 % | c0001 | 0/6 | 6.85 | underpower / overvoltage / ripple |
| 64 | 3 | uct-192 | new_topology | 17a7f61ae11b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 3ca646b71001 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | bc83696b1b74 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 490f6f5390f8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 6f3db8579db2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | e1bc019968b4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 6d834656597e | screen_failed | S2 -280 % S4 -1869 % S6 -617 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | a1bd3ba5c7e8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | eb3d1a567fc9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 9b43e1341b23 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 9bd3bcb693e5 | screen_failed | S2 -437 % S4 -2869 % S6 -1163 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 1d196874d92d | screen_failed | S2 -1282 % S4 -8550 % S6 -2821 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | 8342d865921e | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 2a88e3731b1f | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 382154d8e5bf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | ee7edc45869d | screen_failed | S2 -1 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 2a7abb0d68ef | screen_failed | S2 -126169 % S4 -841130 % S6 -277573 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 5b9cb9d1dccb | screen_failed | S2 -119175 % S4 -794501 % S6 -262188 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 151b19e0d3aa | screen_failed | S2 -48072 % S4 -320477 % S6 -118530 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 9b1fe8f42477 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 16d1f7d1310c | screen_failed | S2 52 % S4 -1 % S6 99 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 1505b78333c2 | screen_failed | S2 -19586 % S4 -130571 % S6 -45291 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | e72a55a719ed | screen_failed | S2 -6235 % S4 -41562 % S6 -22052 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | d06453b40dd8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | f9b52b61c093 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | c1b83625100b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 106372519502 | screen_failed | S2 -92301 % S4 -615344 % S6 -203063 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | ef8a5badbb6c | screen_failed | S2 -69096 % S4 -460641 % S6 -152011 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | f2812c5d63ef | screen_failed | S2 -135028 % S4 -900186 % S6 -297062 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 1501b38c0c08 | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 58477c17d504 | screen_failed | S2 -145614 % S4 -970758 % S6 -320350 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | d758e773c5e4 | screen_failed | S2 -7 % S4 -44 % S6 -15 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | ba07a4e6520a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 3feebf4c38ca | screen_failed | S2 -8432 % S4 -56216 % S6 -18552 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | be6962da3912 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 9defaaa908d5 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-191 | 48 | 6.85 | 9.61 | c0046 | 0/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0046**: uct-191 (origin size, topology bf470903f147)

```
S1 S n1 0 ctrl=G1
D1 D pzp out DSI
D2 D 0 pzp DSI
R1 R n1 out 78.7
R2 R 0 pzn 1.18e+07
L1 L out pzn 0.00722
C1 C n1 pzp 6.57e-09
D3 D 0 pzp DSI
R3 R n1 out 1.71e+05
G1 SYNC ton=2.28e-06s phase=-0.117 edges=pos
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.36 | 3.51 | 3.68e+03 | 0.00754 | 11.6 | 16.5 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.05 | 2.89 | 2.96e+03 | 0.00767 | 16 | 22.9 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 4.02 | 8.96 | 9.57e+03 | 0.00663 | 12.8 | 20.9 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 0.783 | 2.2 | 2.65e+03 | 0.00864 | 1.55 | 3.08 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.39 | 3.59 | 3.82e+03 | 0.0094 | 8.6 | 12.6 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.27 | 3.18 | 3.36e+03 | 0.00767 | 9.75 | 13.5 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.911 | 2.45 | 2.68e+03 | 0.00826 | 3.98 | 6.52 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.44 | 3.76 | 3.88e+03 | 0.00615 | 19.6 | 26.7 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 4.94 | 10.9 | 1.18e+04 | 0.00656 | 4.23 | 14.3 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.28 | 3.3 | 3.47e+03 | 0.00742 | 16.8 | 21.6 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0046: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.36 | >= 1.8 | -0.24 |
| search | S1 | ripple | 3.68 | <= 0.02 | -182.96 |
| search | S2 | vout_min | 1.05 | >= 1.8 | -0.42 |
| search | S2 | ripple | 2.96 | <= 0.02 | -147.08 |
| search | S3 | vout_max | 8.96 | <= 3.6 | -1.49 |
| search | S3 | ripple | 9.57 | <= 0.02 | -477.37 |
| search | S4 | vout_min | 0.783 | >= 1.8 | -0.56 |
| search | S4 | ripple | 2.65 | <= 0.02 | -131.30 |
| search | S5 | vout_min | 1.39 | >= 1.8 | -0.23 |
| search | S5 | ripple | 3.82 | <= 0.02 | -189.97 |
| search | S6 | vout_min | 1.27 | >= 1.8 | -0.30 |
| search | S6 | ripple | 3.36 | <= 0.02 | -166.91 |
| heldout | H1 | vout_min | 0.911 | >= 1.8 | -0.49 |
| heldout | H1 | ripple | 2.68 | <= 0.02 | -133.22 |
| heldout | H2 | vout_min | 1.44 | >= 1.8 | -0.20 |
| heldout | H2 | vout_max | 3.76 | <= 3.6 | -0.05 |
| heldout | H2 | ripple | 3.88 | <= 0.02 | -192.81 |
| heldout | H3 | vout_max | 10.9 | <= 3.6 | -2.04 |
| heldout | H3 | ripple | 11.8 | <= 0.02 | -590.86 |
| heldout | H4 | vout_min | 1.28 | >= 1.8 | -0.29 |
| heldout | H4 | ripple | 3.47 | <= 0.02 | -172.33 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2855 s |
| model calls | 76 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17946 s |
| simulation wall time | 2853 s |
| screening simulations | 2709 |
| screening wall time | 2358 s |
| value sizing wall time | 306 s |
| designs proposed / invalid / duplicate | 227 / 0 / 0 |
| structures / passed the screen | 227 / 1 |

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
