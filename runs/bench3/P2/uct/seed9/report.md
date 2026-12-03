# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/uct/seed9`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | d531aa90eb42 | screen_failed | S2 -926 % S4 -4355 % S6 -2038 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | a0f8554f5028 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | be983c2e3187 | screen_failed | S2 -678231 % S4 -3187687 % S6 -1492109 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | fe3ee5cab36a | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | d407946bdbda | screen_failed | S2 -2 % S4 -9 % S6 -5 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 3a62e4c09672 | screen_failed | S2 -1363 % S4 -6406 % S6 -2999 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | cd9369e28b1a | screen_failed | S2 -672254 % S4 -3159593 % S6 -1478958 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 2b75450fcf7e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 6ef575f3e53d | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | dccc1e262ee9 | screen_failed | S2 -85799 % S4 -403257 % S6 -188759 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 371fac750c2b | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 41ba93dadb55 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 9a0cd540d6cc | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | aa230bd225d2 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | d615e852c204 | screen_failed | S2 -875756 % S4 -4116051 % S6 -1926662 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 955fcb3b2d5a | screen_failed | S2 -103 % S4 -485 % S6 -227 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 1f1ae07d6bba | screen_failed | S2 1 % S4 3 % S6 18 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 0ee165dc4cff | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | d82a513c3cb0 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 46d8c5395105 | screen_failed | S2 -409 % S4 -1911 % S6 -918 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | c7d37c39d5fa | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | cfd5f7746153 | screen_failed | S2 -3621 % S4 -17020 % S6 -8070 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 97776406d183 | screen_failed | S2 -949161 % S4 -4461055 % S6 -2088154 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 9bf28f5f8e79 | screen_failed | S2 -44 % S4 -208 % S6 -98 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | b51758417c14 | screen_failed | S2 -633032 % S4 -2975252 % S6 -1410987 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 3f561fb10dd7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | e81881aa4273 | screen_failed | S2 -1421 % S4 -6116 % S6 -3388 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | c66cbe9414f2 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 74a5c42560cf | screen_failed | S2 -302 % S4 -1420 % S6 -686 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | a121b8ae2880 | screen_failed | S2 -144 % S4 -440 % S6 -260 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 82c2a537b493 | screen_failed | S2 -955675 % S4 -4491674 % S6 -2102486 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 3381a4c32a8d | screen_failed |  | - | - | - | sim_failed |
| 11 | 3 | uct-033 | new_topology | 8a32e60d7fa1 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 94873a4c0960 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 561c6a26bae6 | screen_failed | S2 -434 % S4 -2041 % S6 -989 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | ea82214f6ad9 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | dd825a674cbc | screen_failed | S2 -113 % S4 -531 % S6 -249 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | f5c31161eee9 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 7dc5b4af8ae8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 000767c3016c | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | ef43e4a71b3c | screen_failed | S2 -295413 % S4 -1388441 % S6 -710047 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | c1e603f18c8f | screen_failed | S2 -729861 % S4 -3430345 % S6 -1605693 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 5dba666d91f1 | screen_failed | S2 -84 % S4 -394 % S6 -184 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 047fed60ee6d | screen_failed | S2 -1911 % S4 -9009 % S6 -4593 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 7dd580dda1c9 | screen_failed | S2 -13 % S4 -63 % S6 -24 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | c04aa62b30cc | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | eccfe4b9e8b4 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 9202117d5766 | screen_failed | S2 1 % S4 2 % S6 -0 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | dcfa22e46b7f | screen_failed | S2 -495 % S4 -2273 % S6 -1098 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | e7f48b63bff7 | screen_failed | S2 -97 % S4 -447 % S6 -215 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 79f0937dac23 | screen_failed | S2 -1 % S4 -5 % S6 -5 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 166ea37bab9b | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 0a03d8fc77d1 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 0a516ff6b20b | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | fe2a1e78606b | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 75045d5bda7a | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 1479060ce55f | screen_failed | S2 -870593 % S4 -4091785 % S6 -1915304 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | c6656f9233d4 | screen_failed | S2 -812267 % S4 -3817653 % S6 -1809973 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 5d3b99f6bb4e | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 51debd6a42cd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 5aeed37a3840 | screen_failed | S2 -401701 % S4 -1887996 % S6 -908214 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 3e85f6d19ab5 | screen_failed | S2 -137474 % S4 -646126 % S6 -311769 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 0e37463a1b22 | screen_failed | S2 -806433 % S4 -3790236 % S6 -1796980 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 7e6c2280d13b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 2b1bded6d1a3 | screen_failed | S2 -1771 % S4 -8325 % S6 -4088 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 210e6c9094d7 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 85f1d00ba3de | screen_failed | S2 -943660 % S4 -4435203 % S6 -2076053 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 21f444d5d180 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | dbbab99aae48 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | bd8839336c58 | screen_failed | S2 -10 % S4 -47 % S6 -22 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 27d9ed4c1667 | screen_failed | S2 -11 % S4 -54 % S6 -26 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 4e7981cd234f | screen_failed | S2 1 % S4 -4 % S6 1 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 7e3ff17fe8e4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | d353401c9fc4 | screen_failed | S2 -12 % S4 -52 % S6 -28 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | d7fa366cf5db | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 9f3c8bad2a73 | screen_failed | S2 -750 % S4 -3523 % S6 -1649 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 42817108091b | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | bc1b607b5ecb | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 228c35972065 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 037df2b4129b | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 743cbd196c26 | screen_failed | S2 -956083 % S4 -4493590 % S6 -2103383 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | dedbd987d095 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 0f5e6cd95a2f | screen_failed | S2 -235 % S4 -1106 % S6 -552 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | de834965b134 | screen_failed | S2 -12 % S4 -55 % S6 -29 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 01be5d659213 | screen_failed | S2 -65434 % S4 -307542 % S6 -146215 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | a53284a21326 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 5d8017e0d8d1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 3f92fdd74856 | screen_failed | S2 -39 % S4 -195 % S6 -88 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | b66f6c30498f | screen_failed | S4 -53 % S6 -25 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 094a78a53e4f | screen_failed |  | - | - | - | sim_failed |
| 31 | 1 | uct-091 | new_topology | 3a31904fd7b3 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 83ba380f8946 | screen_failed | S2 -194178 % S4 -912638 % S6 -416108 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | c7b9aafb2db5 | evaluated | S2 127 % S4 341 % S6 238 % | c0001 | 0/6 | -30.00 | sim_failed |
| 32 | 1 | uct-094 | new_topology | 3df10487463b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 342a069875cd | screen_failed |  | - | - | - | sim_failed |
| 32 | 3 | uct-096 | new_topology | 63b40505cacc | screen_failed | S2 -700 % S4 -3292 % S6 -1543 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 0e89931efd0b | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 6d87a7eb17c7 | screen_failed | S2 -973233 % S4 -4574194 % S6 -2141112 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 507fde1174da | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 98a4553cb406 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 83c136d2495c | screen_failed | S2 -204235 % S4 -959904 % S6 -459941 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 356dad474824 | screen_failed | S2 -64326 % S4 -302725 % S6 -146539 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 1cd25fb028ad | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 035bfd351288 | screen_failed | S2 -3257 % S4 -15308 % S6 -7262 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 2a9432370d93 | screen_failed | S2 -953862 % S4 -4483152 % S6 -2098496 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | bbd401e53713 | screen_failed | S2 -46 % S4 -218 % S6 -137 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 7b0525dff8ab | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | e3c0226a9f7b | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 09b10305ce7c | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 586f0b9f95ab | screen_failed | S2 -964888 % S4 -4534975 % S6 -2122754 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 699b01af1f00 | screen_failed | S2 -1025 % S4 -4816 % S6 -2256 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | d24175425258 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | c473b6e3cc00 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 5b580aecbff5 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 2d94737b77dc | screen_failed | S2 -812287 % S4 -3817751 % S6 -1810019 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 6619bf12db73 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 035e85b2336a | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 4bd3237e7151 | screen_failed | S2 -647340 % S4 -3042499 % S6 -1469753 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | d55649c4e0a4 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 58a6be38fc56 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | ddd8bf30c5a5 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | f980a08756c6 | screen_failed | S2 -15 % S4 -68 % S6 -32 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | b408b9b5ca8f | screen_failed | S2 -648773 % S4 -3049235 % S6 -1427301 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 353ff79fe94c | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 399f75571454 | screen_failed | S2 -864115 % S4 -4061343 % S6 -1901055 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 344729f4bc93 | screen_failed | S2 -916752 % S4 -4308732 % S6 -2016853 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | baaaaf3e4977 | screen_failed | S2 -365 % S4 -1721 % S6 -804 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | c5e0b539c839 | screen_failed | S2 -14 % S4 -64 % S6 -32 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 1c70006d701f | screen_failed | S2 -90 % S4 -428 % S6 -217 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | f09731ac5152 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | e88138a1f162 | screen_failed | S2 -201266 % S4 -945948 % S6 -431236 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 4f37284498eb | screen_failed | S2 104 % S4 11 % S6 159 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | c118b1d56b61 | screen_failed | S2 -878651 % S4 -4129660 % S6 -1952218 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | d621d9b071ec | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 96ff91cac6a2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 72a81d7d7a09 | screen_failed | S2 -596704 % S4 -2804507 % S6 -1348193 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | c83631f9b286 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | be70a941d917 | screen_failed | S2 -196750 % S4 -924726 % S6 -421596 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | f956a22690e0 | screen_failed | S2 -11 % S4 -84 % S6 -33 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | e3b0790f23d1 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 5fedbdc16ceb | screen_failed | S2 -589 % S4 -2614 % S6 -1361 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 433dde220599 | screen_failed | S2 -43 % S4 -170 % S6 -87 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 787e6079219f | screen_failed | S2 -10 % S4 -49 % S6 -23 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 683d779d9c5d | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 6009aae4b1ce | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 9dbc272c5138 | screen_failed | S2 -18 % S4 -82 % S6 -40 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 85c36ce50a29 | screen_failed | S2 -979478 % S4 -4603548 % S6 -2154852 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 05cb57335a00 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | c7a7e9bd18d0 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 08162f353a9c | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 69270dec0750 | screen_failed | S2 -925211 % S4 -4348489 % S6 -2035465 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 321919ec6bac | screen_failed | S2 -888293 % S4 -4174978 % S6 -1954245 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 72141e2e6a5d | screen_failed | S2 -5318 % S4 -24991 % S6 -11696 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 72b5533d54aa | screen_failed | S2 -3205 % S4 -15062 % S6 -7131 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | c9687b76b535 | screen_failed | S2 4 % S4 -28 % S6 10 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 460e4897c649 | screen_failed | S2 -534 % S4 -2510 % S6 -1192 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 58bf56464c09 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 3cafe2629c75 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 48a0c08c0d86 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | f7fb4435925c | screen_failed | S2 -800 % S4 -3759 % S6 -1794 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 056bf987cc89 | screen_failed | S2 -509 % S4 -2390 % S6 -1329 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 400c6a587ba4 | screen_failed | S2 -13 % S4 -61 % S6 -64 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 5fadda9b72b0 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | b2c6f8e49b38 | screen_failed | S2 -571209 % S4 -2684684 % S6 -1296871 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 1074301ff27e | screen_failed | S2 -17 % S4 -78 % S6 -36 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | d6df5604c313 | screen_failed | S2 -141445 % S4 -664786 % S6 -314124 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 2f5dc1303d0e | screen_failed | S2 -179487 % S4 -843588 % S6 -384732 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 8290ee0d2a2b | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | cb4b828780dc | screen_failed | S2 -7 % S4 -42 % S6 -18 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 44a5bc3ba5d6 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | cdf07f47e851 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 99e3f052f040 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | a8588b9f6e34 | screen_failed | S2 -362 % S4 -1693 % S6 -894 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 7341b6b9fd74 | screen_failed | S2 -76 % S4 -357 % S6 -166 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 3052832ec5b8 | screen_failed |  | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 3372b95b6687 | screen_failed | S2 -5787 % S4 -27199 % S6 -12867 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | d0e284ffec85 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | c051776dafdd | screen_failed | S2 -326 % S4 -1532 % S6 -719 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | a605ebabb54e | screen_failed | S2 -988054 % S4 -4643854 % S6 -2173719 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 959e474f64da | screen_failed | S2 -58 % S4 -484 % S6 -613 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | e46a48383467 | screen_failed | S2 -672952 % S4 -3162875 % S6 -1512129 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | f4edd942111f | screen_failed |  | - | - | - | sim_failed |
| 61 | 3 | uct-183 | new_topology | d1f87efc3e45 | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 6996f8e1635a | screen_failed | S2 -810263 % S4 -3808234 % S6 -1805512 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 186454afacdb | screen_failed | S2 -162162 % S4 -762160 % S6 -347723 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | c3dba7e18602 | screen_failed | S2 -18 % S4 -82 % S6 -39 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | e84de9af71e7 | screen_failed | S2 -76831 % S4 -361107 % S6 -165136 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 46ee5398052b | screen_failed | S2 -2 % S4 -10 % S6 -74 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 3587d07a4828 | screen_failed | S2 -692414 % S4 -3254346 % S6 -1535122 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 1350911e0c1e | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 944648778931 | screen_failed | S2 -326 % S4 -1529 % S6 -718 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 80540535820c | screen_failed | S2 -83 % S4 -391 % S6 -179 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | adafbdee450c | screen_failed | S2 -13 % S4 -60 % S6 -50 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 79b92e010bd5 | screen_failed | S2 -525847 % S4 -2471482 % S6 -1209526 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 6380e93e6ac4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 2db1b42856a2 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 39f531bad436 | screen_failed | S2 -25 % S4 -104 % S6 -88 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 2352652343ae | screen_failed |  | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | bf86476cd7d4 | screen_failed | S2 -868794 % S4 -4083332 % S6 -1930331 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | abd9c7d2ddaa | screen_failed | S2 -32 % S4 -151 % S6 -71 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 5b223c3836b5 | screen_failed | S2 -547833 % S4 -2574816 % S6 -1205233 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 889b31e74b4b | screen_failed | S2 -344 % S4 -1619 % S6 -851 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 97233879d009 | screen_failed | S2 -6 % S4 -28 % S6 -13 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | 69b266242233 | screen_failed | S2 -967113 % S4 -4545433 % S6 -2127650 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | c6c635334410 | screen_failed | S2 -664187 % S4 -3121677 % S6 -1507917 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 12ed6bf4cdaa | screen_failed | S2 -16 % S4 -76 % S6 -70 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 0385d4bb253e | screen_failed |  | - | - | - | sim_failed |
| 70 | 1 | uct-208 | new_topology | ad59a91c392a | screen_failed | S2 -70 % S4 -329 % S6 -164 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 3057d5e1e870 | screen_failed | S2 -890532 % S4 -4185499 % S6 -1978597 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 03316b483da3 | screen_failed | S2 -72 % S4 -340 % S6 -229 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 02fe541928ba | screen_failed | S2 -395 % S4 -1849 % S6 -893 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 02a52b403d43 | screen_failed | S2 -15 % S4 -66 % S6 -35 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | a4a7a6f9b533 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | aa3c6d42124c | screen_failed | S2 -204018 % S4 -958887 % S6 -437112 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 36611427e18f | screen_failed | S2 -913173 % S4 -4291915 % S6 -2008981 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | d49be49a5589 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | c2f4e22785af | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | ce1b56a05f60 | screen_failed | S2 -1209 % S4 -5682 % S6 -2704 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 8ae41d2fe5f6 | screen_failed | S2 -149 % S4 -704 % S6 -377 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 920fe8343b04 | screen_failed | S2 -696796 % S4 -3274944 % S6 -1544828 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 1163984c6a82 | screen_failed | S2 -456 % S4 -2141 % S6 -1065 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 9d3be3409e30 | screen_failed | S2 -688 % S4 -3233 % S6 -1739 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 33168164e4ca | screen_failed | S2 -13 % S4 -59 % S6 -62 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 86e6351fa3ee | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | b0aac7a5b915 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 91732a71b5db | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 70901268ed08 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | f118723010d4 | screen_failed | S2 -810193 % S4 -3807908 % S6 -1805358 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | bcde91e91274 | screen_failed | S2 -212668 % S4 -999505 % S6 -456709 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 26c902cfbc83 | screen_failed | S2 0 % S4 1 % S6 -1 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | d804eb32a759 | screen_failed | S2 -197 % S4 -928 % S6 -427 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 9a9d7ba2e150 | screen_failed | S2 -5886 % S4 -27657 % S6 -12958 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | 11cd72a11bb6 | screen_failed | S2 -9589 % S4 -45070 % S6 -21097 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | 28868019bda6 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | 44afa4477fa1 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | 6cd4c932ef36 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | 8610186729ad | screen_failed | S2 -267 % S4 -1256 % S6 -588 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | 83bd41a7095a | screen_failed | S2 -728 % S4 -3423 % S6 -1602 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 680b8deac38f | screen_failed | S2 -657904 % S4 -3092151 % S6 -1447390 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | a9f23db033a9 | screen_failed | S2 -28137 % S4 -132236 % S6 -87238 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | 6f150c0e8b93 | screen_failed | S2 -32 % S4 -150 % S6 -70 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | 68b4d82db035 | screen_failed | S2 -17 % S4 -80 % S6 -40 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | 4929a94c1146 | screen_failed | S2 -707417 % S4 -3324859 % S6 -1556317 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | ab31c7ac87a7 | screen_failed | S2 -611 % S4 -2866 % S6 -1343 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 6d454c5f439c | screen_failed | S2 -13 % S4 -69 % S6 -29 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | aad67fb2f2ee | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | 3306db91e51a | screen_failed |  | - | - | - | sim_failed |
| 83 | 2 | uct-248 | new_topology | 3202d4e55ef7 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | 77720fdb3484 | screen_failed | S2 -16 % S4 -76 % S6 -36 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | eadec226db70 | screen_failed | S2 -56 % S4 -265 % S6 -124 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | aeb3869ecdd1 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |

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
| wall time | 3067 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17837 s |
| simulation wall time | 3065 s |
| screening simulations | 2988 |
| screening wall time | 2759 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 251 / 0 / 0 |
| structures / passed the screen | 251 / 1 |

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
