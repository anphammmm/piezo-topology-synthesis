# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/uct/seed4`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 66f19d207c3d | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | f8203a1aade9 | screen_failed | S2 -8 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 9b4a5d9bf5eb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | a3b9822786a3 | screen_failed | S2 -19 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 8fc4d046407c | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 5791ae02a6a1 | screen_failed | S2 -23 % S4 -34 % S6 -9 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 3d69ee3dc74a | screen_failed | S2 -33 % S4 -49 % S6 -10 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 261b78e221bc | screen_failed | S2 -3 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | d66626be72e0 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | d94a55c0640b | screen_failed | S2 -28 % S4 -41 % S6 -8 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 07185d807083 | screen_failed | S2 -504467 % S4 -741864 % S6 -148375 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | f682ab2e11bc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 8f70dc0175fe | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | c0131258d355 | screen_failed | S2 -665269 % S4 -978337 % S6 -195667 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | a7ad64e7d387 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 87eadd466886 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | fcd64910548b | screen_failed | S2 -6 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | fcac09ad2be7 | screen_failed | S2 -650253 % S4 -956255 % S6 -191251 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | affd23e7ca36 | screen_failed | S2 -659337 % S4 -969614 % S6 -193923 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 3c857d48a47b | screen_failed | S2 -605812 % S4 -890901 % S6 -178180 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 911b51d425fe | screen_failed | S2 -447368 % S4 -657895 % S6 -131579 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | da7dc54b609c | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | f8c10db5c862 | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | ea86b6cf29c0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | afe1372950c4 | screen_failed | S2 -22 % S4 -32 % S6 -10 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 5e6fd9815de2 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | dd20a40c92eb | screen_failed | S2 -1385 % S4 -2044 % S6 -873 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 228ec864b27f | screen_failed | S2 -35 % S4 -52 % S6 -16 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | c87ff3b69499 | screen_failed | S2 -147 % S4 -215 % S6 -48 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 00dc6d851d2c | screen_failed | S2 -734 % S4 -1077 % S6 -447 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | a53211cad852 | screen_failed | S2 -67 % S4 -98 % S6 -35 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | c3728c0eeead | screen_failed | S2 -451827 % S4 -664452 % S6 -139306 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 4e7d7b39cfa2 | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | c5b267f80c21 | screen_failed | S2 -126353 % S4 -185813 % S6 -53207 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 50632729a177 | screen_failed | S2 -660478 % S4 -971291 % S6 -194258 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | cf6b67e35870 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | c0a44f0c09b0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 2dfc1ef7b932 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 92a5f8aa50ee | screen_failed | S2 -123 % S4 -179 % S6 -42 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | bab67aac9434 | screen_failed | S2 -68250 % S4 -100369 % S6 -21898 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 0900d2486203 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 0f00ba77320e | screen_failed | S2 -260557 % S4 -383173 % S6 -92487 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 03f8ae83496b | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 52d631e9af09 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | bed3e15cbccc | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 7d25aaf94abd | screen_failed | S2 -407917 % S4 -599878 % S6 -130033 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 4da9c004ec61 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 7466bb9dc866 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | e89935e97794 | screen_failed | S2 -21 % S4 -31 % S6 -6 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | e1d492b8ab22 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | fb8b8b545a03 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 3c8253c7631b | screen_failed | S2 -23 % S4 -34 % S6 -7 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 62aeacb188ba | screen_failed | S2 -302609 % S4 -445013 % S6 -94554 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | fa7ee5947fb5 | screen_failed | S2 -170 % S4 -250 % S6 -95 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 28ab2b1be13e | screen_failed | S2 -57 % S4 -84 % S6 -28 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | e9a2bf2a8f10 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 7e0547f73d30 | screen_failed | S2 -114175 % S4 -167905 % S6 -48231 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 5ed91d728110 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 8ce745908d94 | screen_failed | S2 -1 % S4 -1 % S6 0 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | bcafefaa6e1a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | e163982c498d | screen_failed | S2 -13 % S4 -23 % S6 -51 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 63d9c7db07ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 3fb80d0834ed | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 9b47fb6c12bb | screen_failed | S2 -25 % S4 -37 % S6 -9 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | d93a6fe2bd63 | screen_failed | S2 -665029 % S4 -977984 % S6 -195597 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 49dfe203f475 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 8bd54e987779 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | ca03633ff36c | screen_failed | S2 -111723 % S4 -164298 % S6 -47168 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 806b3cfe0718 | screen_failed | S2 -455390 % S4 -669691 % S6 -141042 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 93c59f383127 | screen_failed | S2 -24 % S4 -33 % S6 -55 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 065c66ea77d5 | screen_failed | S2 -25 % S4 -36 % S6 -7 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | f9d11664a60c | screen_failed | S2 -500366 % S4 -735832 % S6 -147167 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | da099348abe4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | f94b8051f847 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 0109abfe989b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | f721c86d1b6b | screen_failed | S2 -174 % S4 -256 % S6 -99 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | d068098f5255 | screen_failed | S2 -449370 % S4 -660834 % S6 -139119 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | dd81f88f4ff8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | fa49a0b008ef | screen_failed | S2 -1 % S4 -2 % S6 0 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 0c1958c3f92b | screen_failed | S2 -658923 % S4 -969005 % S6 -193801 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | a9c4a87b6807 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 005b6a0eb61a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | b2f434299acc | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 2db943d0d9b2 | screen_failed | S2 -330196 % S4 -485583 % S6 -102680 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 522a38fd2d96 | screen_failed | S2 -598497 % S4 -880143 % S6 -176029 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 45182e203c90 | screen_failed | S2 -60 % S4 -89 % S6 -37 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 63ab06f6ef18 | screen_failed | S2 -15 % S4 -22 % S6 -4 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | fb62368a1889 | screen_failed | S2 1 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 1f970b118131 | screen_failed | S2 -4202 % S4 -6180 % S6 -1435 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | b425867d7901 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 4df46a462071 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | bb5f7b150207 | screen_failed | S2 -37 % S4 -54 % S6 -16 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | b1b19b101aa2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 7d1856e27487 | screen_failed | S2 -33 % S4 -49 % S6 -2 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 08b3dd909b2f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 2b43e741682d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | be8caa20c129 | screen_failed | S2 -329 % S4 -483 % S6 -188 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 9451556adaff | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 15048593d813 | screen_failed | S2 -0 % S4 -1 % S6 -4 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 89a5871c8757 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 46fa678d5384 | screen_failed | S2 -5049 % S4 -7424 % S6 -3121 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | ad12c888cd3f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 8c52a5fa15b0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 06529a16f3eb | screen_failed | S2 -403 % S4 -616 % S6 -175 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 882a4f088222 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 70e43c3693d9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 52c45ade89b4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | c0c5e859c64a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | e187882f7dc7 | screen_failed | S2 -33 % S4 -48 % S6 -14 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 4d88061d61ea | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | f6e102ec0d5d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | ab801da3126a | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | bc335eaf20e4 | screen_failed | S2 -16 % S4 -24 % S6 -4 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 357ceab6cd33 | screen_failed | S2 -611090 % S4 -898661 % S6 -179732 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 10fb2cc70f9c | screen_failed | S2 -529273 % S4 -778343 % S6 -163855 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 9c7a9514ddf0 | screen_failed | S2 -282214 % S4 -415020 % S6 -88212 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | d39340b9119c | screen_failed | S2 -60 % S4 -66 % S6 -56 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 2b4c35901b02 | screen_failed | S2 -4 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 78ec96494fb8 | screen_failed | S2 -643699 % S4 -946616 % S6 -189323 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 26fe2c721483 | evaluated | S2 69 % S4 140 % S6 51 % | c0001 | 0/6 | 6.36 | underpower / ripple |
| 41 | 1 | uct-121 | new_topology | f00390bb191f | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 8b351d75c0d8 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | df7de58fe168 | screen_failed | S2 -666258 % S4 -979791 % S6 -195958 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | d732751af784 | screen_failed |  | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | bf48e31b2791 | screen_failed | S2 31 % S4 21 % S6 25 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 8e0ff2c7eecd | screen_failed | S2 -483670 % S4 -711280 % S6 -142256 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 6ceddd7a5096 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | a48dcb788a2e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 7f9318e6f5f9 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | fb8c0f7cdd0d | screen_failed | S2 -531527 % S4 -781657 % S6 -156457 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 66bbaa830cf1 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 0f12856222d5 | screen_failed | S2 -666063 % S4 -979504 % S6 -195901 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 0584736b9be1 | screen_failed | S2 -22788 % S4 -33511 % S6 -13399 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | f96cf7e1fca3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | f019e9c5ea29 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 6533153e1419 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | c87c4b46feb9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | bdb1474cfd5b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 0c392f72c025 | screen_failed | S2 -818 % S4 -1203 % S6 -515 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | c759c011d42d | screen_failed | S2 -0 % S4 -0 % S6 -4 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 490a4b33aa21 | screen_failed | S2 -93530 % S4 -137545 % S6 -27509 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | d5e16a13651e | screen_failed | S2 -67 % S4 -87 % S6 -30 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 6ebad7c50ddc | screen_failed | S2 -35 % S4 -51 % S6 -13 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | add4ec56664e | screen_failed | S2 -21 % S4 -31 % S6 -6 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | b3e8e19567b5 | screen_failed | S2 -22 % S4 -32 % S6 -6 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 0d60a92aac61 | screen_failed | S2 -636822 % S4 -936502 % S6 -187300 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 24f3c8e0a7f3 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 40338de6835b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | ba7684a7442a | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 06637891c06a | screen_failed | S2 -21 % S4 -30 % S6 -53 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 44e9a0e7b515 | screen_failed | S2 -303180 % S4 -445852 % S6 -93985 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 85398b938959 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 058ec6214d56 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | c15b0a044980 | screen_failed | S2 -8 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | b0b5610fae46 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | ae1dc3fea8bc | screen_failed | S2 -20 % S4 -29 % S6 -8 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | cbd2d01ec4b9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 1fb653054102 | screen_failed | S2 -665015 % S4 -977963 % S6 -195593 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 7d1d9a95de49 | screen_failed |  | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | e509200596bb | screen_failed | S2 -666923 % S4 -980770 % S6 -196154 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | e405321f7574 | screen_failed | S2 -25 % S4 -37 % S6 -9 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 95184ae638c4 | screen_failed | S2 -7713 % S4 -11326 % S6 -4765 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 27448637feb3 | screen_failed | S2 -2641 % S4 -3884 % S6 -1597 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | cb4b26da275b | screen_failed | S2 -594264 % S4 -873918 % S6 -174784 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 9914bfad29ba | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 48f4778522ae | screen_failed | S2 -18 % S4 -27 % S6 5 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | cbb1ef165a89 | screen_failed | S2 -19 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | b02d9689265d | screen_failed | S2 -648036 % S4 -952994 % S6 -190599 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 0eaa77b6af53 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 84e4e51ff020 | screen_failed | S2 -6 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | dd9d43ba8cb0 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 8b092c26aecc | screen_failed | S2 -48543 % S4 -71387 % S6 -15111 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | c143c9bdbc38 | screen_failed | S2 -9 % S4 -12 % S6 -1 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | a6ead7f0f75a | screen_failed | S2 -1780 % S4 -2635 % S6 -1156 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 9ffefb347e6d | screen_failed | S4 -82454 % S6 -26688 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 8207bfd3f35b | screen_failed | S2 -7772 % S4 -11429 % S6 -4567 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 59d5fb56fb2b | screen_failed | S2 -189 % S4 -278 % S6 -104 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 7746c5f7ca16 | screen_failed | S2 -14535 % S4 -21374 % S6 -4275 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 5d793cd93a91 | screen_failed | S2 2 % S4 1 % S6 0 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | c8f03a71c828 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | a8f862f6d179 | screen_failed | S2 -213253 % S4 -313607 % S6 -76075 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | edfe89edab32 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | e985f922b4fb | screen_failed | S2 -397812 % S4 -585018 % S6 -126819 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | f5f0891d444a | screen_failed | S2 -664989 % S4 -977924 % S6 -195585 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 1a80cb1b45cd | screen_failed | S2 -626286 % S4 -921009 % S6 -184202 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 0c97efadcaef | screen_failed | S2 -280 % S4 -412 % S6 -228 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | e6cb095a9df5 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 5a32cfff1211 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 54de838b3b18 | screen_failed | S2 -22 % S4 -41 % S6 -8 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | ac361b0314d1 | screen_failed | S2 -51 % S4 -77 % S6 -18 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | e5bc3cdab9b3 | screen_failed | S2 -114175 % S4 -167905 % S6 -48231 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | cf152f64242b | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 61702ca5dc61 | screen_failed | S2 -6 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | d0333574057b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 3091caefb549 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | e72a65146966 | screen_failed | S2 -629983 % S4 -926446 % S6 -185289 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 69df816f016d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 6071cd866d9e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 7b33fac4945d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | a563cb623719 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | a7be2f8620cd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 78c458dca2e3 | screen_failed | S2 -132624 % S4 -195035 % S6 -39007 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | aef3820570b8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | b04248505dcd | screen_failed | S2 -2 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 87105aee43b2 | screen_failed | S2 -252 % S4 -351 % S6 -126 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 6765d172a9b8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 5a11472f2807 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | c5d0dab69a8c | screen_failed | S2 -7 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 677d244f36f6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | fb678184647f | screen_failed | S2 -66559 % S4 -97881 % S6 -23704 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 1ac339b44c07 | screen_failed | S2 -1553 % S4 -2281 % S6 -905 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | e5e339b14bb2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 699f90947938 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | db2864600c72 | screen_failed | S2 -314602 % S4 -462650 % S6 -98302 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 3a9376bb3ea8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 175a8c51b7a5 | screen_failed | S2 -234 % S4 -346 % S6 -133 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 9634a74c9ef8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | e0cfc1017cb2 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | bfc58a7ba3b5 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 0044d8de3d65 | screen_failed | S2 -78 % S4 -115 % S6 2 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 6aea24b18f7b | screen_failed | S2 -296689 % S4 -436308 % S6 -105325 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | a2cb92fae6c6 | screen_failed | S2 -652751 % S4 -959929 % S6 -191986 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 8c57b08f9670 | screen_failed | S2 -114175 % S4 -167904 % S6 -48230 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 98de71b437c8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | e1b994324762 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 505f2afa9bfc | screen_failed | S2 -42 % S4 -62 % S6 -20 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 105458544ead | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | 8c5b6ab75358 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 44824932889c | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | f48b1ee837f7 | screen_failed | S2 -665574 % S4 -978786 % S6 -195757 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | 46e6a93b5eb4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 8ff394dc3c84 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | d99138990f5b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | c918cbe493fd | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | 3d8991e3f257 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | 39640382f8b7 | screen_failed | S2 -373 % S4 -547 % S6 -308 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | 1ad67e0e6cc6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | e275881f5ad6 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 813605633615 | screen_failed | S2 -343 % S4 -504 % S6 -101 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | 8b73df864659 | screen_failed | S2 -322463 % S4 -474210 % S6 -94842 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | cbebac048948 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | 0d90f7d9be65 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | 86cd9bfedbc4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | 50088b280c4b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 4546af485940 | screen_failed | S2 -643406 % S4 -946186 % S6 -189237 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | c81da749b2fc | screen_failed | S2 -669 % S4 -978 % S6 -265 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | e2c32cf63b70 | screen_failed | S2 -54 % S4 -80 % S6 -51 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | 2da502fcee04 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | 73ac8537fcc7 | screen_failed | S2 -47886 % S4 -70422 % S6 -17050 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | bd2ed68756c0 | screen_failed | S2 -26 % S4 -38 % S6 -10 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | 57ebff99d25c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 84 | 3 | uct-252 | new_topology | bc2338a67546 | screen_failed | S2 -160025 % S4 -235331 % S6 -47066 % | - | - | - | underpower |
| 85 | 1 | uct-253 | new_topology | 1355cc4a49db | screen_failed | S2 -665391 % S4 -978516 % S6 -195706 % | - | - | - | underpower |
| 85 | 2 | uct-254 | new_topology | c70e7e6a3b9d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 85 | 3 | uct-255 | new_topology | 64aa23d01dec | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 86 | 1 | uct-256 | new_topology | 678a863daf3a | screen_failed | S2 -8 % S4 -10 % S6 -3 % | - | - | - | underpower |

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
| 86 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

2 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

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
| wall time | 3260 s |
| model calls | 86 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3170 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19122 s |
| simulation wall time | 3258 s |
| screening simulations | 2994 |
| screening wall time | 3072 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 256 / 0 / 0 |
| structures / passed the screen | 256 / 1 |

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
