# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/uct/seed9`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| S1 | search | nominal (weak) | 12 | 100 | 25 | 1e+04 | 27 |
| S2 | search | heavy load | 12 | 100 | 25 | 6.8e+03 | 27 |
| S3 | search | strong excitation, light load | 40 | 100 | 25 | 2.2e+04 | 27 |
| S4 | search | weakest excitation | 8 | 100 | 25 | 2.2e+04 | 27 |
| S5 | search | low frequency | 10 | 80 | 25 | 1e+04 | 27 |
| S6 | search | Cp +20 %, hot | 12 | 100 | 30 | 1e+04 | 60 |
| H1 | held-out | weak, mid load | 10 | 100 | 25 | 1.5e+04 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 15 | 120 | 21.2 | 6.8e+03 | 27 |
| H3 | held-out | strong excitation, open load, cold | 50 | 100 | 25 | 1e+05 | -20 |
| H4 | held-out | warm, heavy load | 12 | 100 | 25 | 6.8e+03 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | uct-001 | new_topology | d531aa90eb42 | screen_failed | S2 -6414 % S4 -20750 % S6 -9432 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | a0f8554f5028 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | be983c2e3187 | screen_failed | S2 -4612009 % S4 -14921207 % S6 -6782368 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | fe3ee5cab36a | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | d407946bdbda | screen_failed | S2 -4 % S4 -9 % S6 -5 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 3a62e4c09672 | screen_failed | S2 -9268 % S4 -29986 % S6 -13630 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | cd9369e28b1a | screen_failed | S2 -4571326 % S4 -14789586 % S6 -6722539 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 2b75450fcf7e | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 6ef575f3e53d | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | dccc1e262ee9 | screen_failed | S2 -583432 % S4 -1887573 % S6 -857990 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 371fac750c2b | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 41ba93dadb55 | screen_failed | S2 9 % S4 21 % S6 -7 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 9a0cd540d6cc | screen_failed | S2 -189 % S4 -613 % S6 -278 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | aa230bd225d2 | screen_failed | S2 -34 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | d615e852c204 | screen_failed | S2 -5955151 % S4 -19266666 % S6 -8757576 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 955fcb3b2d5a | screen_failed | S2 -349 % S4 -1130 % S6 -514 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 1f1ae07d6bba | screen_failed | S2 11 % S4 32 % S6 -2 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 0ee165dc4cff | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | d82a513c3cb0 | screen_failed | S2 -214 % S4 -489 % S6 -279 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 46d8c5395105 | screen_failed | S2 -1849 % S4 -5969 % S6 -2870 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | c7d37c39d5fa | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | cfd5f7746153 | screen_failed | S2 -18316 % S4 -59257 % S6 -28202 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 416726478f41 | screen_failed | S2 -1638011 % S4 -5299437 % S6 -2409135 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 4635ff5137f3 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 4b2e37d1e479 | screen_failed | S2 -46 % S4 -135 % S6 -65 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 7bca0ae51749 | screen_failed | S2 -5330697 % S4 -17246372 % S6 -8073479 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 742de3766591 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | c968490e32d7 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 590619944ddc | screen_failed |  | - | - | - | sim_failed |
| 10 | 3 | uct-030 | new_topology | 0c85d44b26d1 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 511924f4214d | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 741a628dbdd7 | screen_failed | S2 -5136406 % S4 -16617783 % S6 -7553631 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | b65f3595eb98 | screen_failed | S2 -21 % S4 -69 % S6 -423 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 74a920b488fc | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 952aad4ab7f9 | screen_failed | S2 -16 % S4 -55 % S6 -24 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | bee6f4644503 | screen_failed | S2 -4756571 % S4 -15388912 % S6 -7204683 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 1681c8abe750 | screen_failed | S2 -317119 % S4 -1025983 % S6 -466352 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 96da317f1d21 | screen_failed | S2 -51 % S4 -165 % S6 -75 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 7b5155a4fb96 | screen_failed | S2 -192 % S4 -622 % S6 -283 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 949bd0910c01 | screen_failed | S2 -6655800 % S4 -21533470 % S6 -9787939 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 0172c9af6832 | screen_failed | S2 -7854 % S4 -25408 % S6 -11531 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | af2ba2295af1 | screen_failed | S2 -163 % S4 -514 % S6 -240 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | b25f63ed9325 | screen_failed | S2 -45 % S4 -131 % S6 -83 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 55d71f1e845c | screen_failed | S2 -247 % S4 -783 % S6 -754 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | f0753e23df2c | screen_failed | S2 -208 % S4 -674 % S6 -404 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 235186fb4363 | screen_failed | S2 -687 % S4 -2222 % S6 -1040 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 65f0697ba2bd | screen_failed | S2 -192 % S4 -648 % S6 -301 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 579fc3176344 | screen_failed | S2 -6353354 % S4 -20554969 % S6 -9343168 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 60229bb5c0e9 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | b808a9160341 | screen_failed | S2 -2970491 % S4 -9610420 % S6 -4880665 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | c71ab8cb721a | screen_failed | S2 -6287021 % S4 -20340361 % S6 -9245619 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 362f85c5da60 | screen_failed | S2 -5116131 % S4 -16552188 % S6 -7525007 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 0fdde24a6e6b | screen_failed | S2 -1081 % S4 -3110 % S6 -1604 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 6ad3047e1a98 | screen_failed | S2 -2 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 2d305e0fb829 | screen_failed | S2 -55 % S4 -179 % S6 -473 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | e1a5ee7cf9f2 | screen_failed | S2 27 % S4 58 % S6 37 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 0bd534a53afd | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | aa88437b435e | screen_failed | S2 -189 % S4 -613 % S6 -278 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 319912a9fc88 | screen_failed | S2 -3657 % S4 -10876 % S6 -5533 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 0f86615a4e69 | screen_failed | S2 -2299 % S4 -7437 % S6 -3381 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 75498bbfc748 | screen_failed | S2 13 % S4 25 % S6 17 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 08a470f0199e | screen_failed | S2 -23 % S4 -63 % S6 -32 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | d00a03321cd6 | screen_failed | S2 -194 % S4 -628 % S6 -285 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 6c97ca2468e6 | screen_failed | S2 -1799 % S4 -5821 % S6 -2646 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 31aa7d4765ee | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | e0b5f07c1d61 | screen_failed | S2 -202 % S4 -652 % S6 -296 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 49543ce2bde5 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | d178c2987976 | screen_failed | S2 -2608 % S4 -8439 % S6 -3853 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | e41adda9385c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 4a0782dc1bcd | screen_failed | S2 -311 % S4 -1005 % S6 -562 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 655f21ad66eb | screen_failed | S2 -2382 % S4 -7708 % S6 -3617 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 80ebb8ae4b46 | screen_failed | S2 -5225 % S4 -16905 % S6 -7965 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 7b5700525bcf | screen_failed | S2 -557418 % S4 -1803414 % S6 -1103641 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 78b088a0d9ad | screen_failed | S2 -332 % S4 -1089 % S6 -507 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | ec0c45ac9640 | screen_failed | S2 -6654549 % S4 -21529423 % S6 -9786101 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | df26198c86e7 | screen_failed | S2 -1827549 % S4 -5912660 % S6 -3233220 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 55afd15f53be | screen_failed | S2 -2 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 2753cf8f4ea8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 3e85b52298d6 | screen_failed | S2 -6623884 % S4 -21430214 % S6 -9741019 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | a6d80b46f2e3 | screen_failed | S2 -28 % S4 -82 % S6 -39 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | f805a19e90d5 | screen_failed | S2 -214 % S4 -690 % S6 -322 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | bf9055cedc78 | screen_failed | S2 -184 % S4 -603 % S6 -271 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 69e7fceb4968 | screen_failed | S2 -920 % S4 -2977 % S6 -1353 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 8ad18999cc98 | screen_failed | S2 -36872 % S4 -119292 % S6 -56185 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | b97bddbea3aa | screen_failed | S2 -411 % S4 -1330 % S6 -603 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 579b2ed6f5d0 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | b27b1d879f16 | screen_failed | S2 -12874 % S4 -41651 % S6 -19324 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 78bc86c8dc22 | screen_failed | S2 -191 % S4 -617 % S6 -298 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | f29a0f5dadcb | screen_failed | S2 -5497013 % S4 -17784455 % S6 -8083842 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 1f308e3e565a | screen_failed | S2 -4151 % S4 -13431 % S6 -6101 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 77dba791c811 | screen_failed | S2 -1142781 % S4 -3697294 % S6 -2094314 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 6c3c871756bd | screen_failed | S2 -245 % S4 -616 % S6 -267 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | d51144a71471 | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | b41cf6740644 | screen_failed | S2 -6440239 % S4 -20836068 % S6 -9470940 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 5081dca25d03 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | c2ce3b25d23a | screen_failed | S2 -22 % S4 -71 % S6 -442 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 01c3b9f3d79d | screen_failed | S2 -2 % S4 -6 % S6 -16 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 1b15ff717871 | screen_failed | S2 -194 % S4 -624 % S6 -300 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 734839fe5515 | screen_failed | S2 -212 % S4 -697 % S6 -314 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | dcc95e3b4e0a | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | ef90a86882dd | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 7ef096e3957b | screen_failed | S2 -274 % S4 -857 % S6 -407 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 7268c355a520 | screen_failed | S2 -228 % S4 -753 % S6 -727 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 6127572db6f3 | screen_failed | S2 -2 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | e4b5a99e6159 | screen_failed | S2 -209815 % S4 -678806 % S6 -318119 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 69f37b6162cf | screen_failed | S2 -236 % S4 -762 % S6 -383 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | e110afc8bd76 | screen_failed | S2 -363 % S4 -1173 % S6 -1319 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 309b3cd4079c | screen_failed | S2 -236 % S4 -750 % S6 -343 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | fc5aab1b67e6 | screen_failed | S2 -238 % S4 -769 % S6 -350 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 89b1d48e1a89 | screen_failed | S2 -6657417 % S4 -21538703 % S6 -9790320 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 0e37bd532f64 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | c57d77d2805a | screen_failed | S2 -1012 % S4 -3275 % S6 -1909 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | a48ccc04ae07 | screen_failed | S2 -19 % S4 -57 % S6 -29 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 510d05abe6e2 | screen_failed | S2 -8941 % S4 -28927 % S6 -14332 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | a40664c090f4 | screen_failed | S2 -196 % S4 -634 % S6 -288 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 5b6d6305e949 | screen_failed | S2 -6657198 % S4 -21537992 % S6 -9789997 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | b91c24577134 | screen_failed | S2 -4473684 % S4 -14473684 % S6 -6578953 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 53dddfb06103 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 0a47999738f8 | screen_failed | S2 -6635423 % S4 -21467546 % S6 -9757976 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 1bd13737998d | screen_failed | S2 -11573 % S4 -37442 % S6 -17019 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 9ddc9312ea68 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 363913c34ef1 | screen_failed | S2 -191 % S4 -619 % S6 -302 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 67f786ba2151 | screen_failed | S2 -20674 % S4 -66886 % S6 -30403 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | cb2d49539f2a | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 5a9f532e025a | screen_failed | S2 -6616153 % S4 -21405201 % S6 -9729637 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 857c8b5f2472 | screen_failed | S2 -135416 % S4 -438112 % S6 -199142 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 54a464d61585 | screen_failed | S2 -192 % S4 -623 % S6 -301 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | bc460f322940 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 5a135fbce927 | screen_failed |  | - | - | - | sim_failed |
| 44 | 1 | uct-130 | new_topology | 3c0dd7f55cd3 | screen_failed | S2 -853 % S4 -2768 % S6 -1650 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | db7e0344477b | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 4227971a0e0f | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 16488ae43d2a | screen_failed | S2 -1551 % S4 -5009 % S6 -2339 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 4b4e5b5c7c90 | screen_failed | S2 -1 % S4 -4 % S6 -19 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | e08ed727c38e | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | b2a61ac8297e | screen_failed | S2 -4619 % S4 -14943 % S6 -6792 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 0c367a48049b | screen_failed | S2 -192 % S4 -622 % S6 -283 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 6182294553fb | screen_failed | S2 -10 % S4 -16 % S6 -30 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | d309a9ff77a0 | screen_failed | S2 -227 % S4 -720 % S6 -332 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | c1b1eb54d273 | screen_failed | S2 -5928874 % S4 -19181650 % S6 -8718934 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | d7e96474101f | screen_failed | S2 -4013674 % S4 -12985417 % S6 -6183077 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 69b663b64032 | screen_failed | S2 -281 % S4 -911 % S6 -415 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | cdb55970815e | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | b5ca5301d86f | screen_failed | S2 -1828276 % S4 -5915010 % S6 -3234471 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 2a69691e8ba5 | screen_failed | S2 -3584041 % S4 -11595427 % S6 -5430773 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | fbcdea10d7b4 | screen_failed | S2 -5114911 % S4 -16548243 % S6 -7746580 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 8401287bbe45 | screen_failed | S2 -427407 % S4 -1382787 % S6 -1072327 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 2ff78832594c | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 35e3e94c1310 | screen_failed | S2 -3115512 % S4 -10079597 % S6 -4742712 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 32b56b3c7a5d | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | a0b6388442ba | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | c0698ef850c4 | screen_failed | S2 -2968446 % S4 -9603795 % S6 -4877885 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 69d2b0e45ed5 | screen_failed | S2 -6482178 % S4 -20971755 % S6 -9532614 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | bb7f450d3d42 | screen_failed | S2 -6654989 % S4 -21530862 % S6 -9786751 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 741170465f9c | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | cacad3b2e72b | screen_failed | S2 -1827521 % S4 -5912568 % S6 -3233215 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | afba142eba91 | screen_failed | S2 -7567 % S4 -24481 % S6 -11126 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 62646dafec9d | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 26b25053e2a7 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 67d900697104 | screen_failed | S2 -193 % S4 -625 % S6 -319 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | f4290f1e21f2 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | d35c6105778d | screen_failed | S2 -1294 % S4 -4186 % S6 -1903 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 87497ea55978 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 061706838be6 | screen_failed | S2 -214 % S4 -695 % S6 -321 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | f041d91a142f | screen_failed | S2 -3807272 % S4 -12317646 % S6 -5603287 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 2f0c6f0808dc | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 688ffeb970c2 | screen_failed | S2 -195 % S4 -631 % S6 -304 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 4c54a714b8b2 | screen_failed | S2 -224 % S4 -724 % S6 -329 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | a7670f7ab2eb | screen_failed | S2 -2262 % S4 -7317 % S6 -3327 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | be8fbdcdbe71 | screen_failed | S2 -1062 % S4 -3437 % S6 -1562 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 7512681f1aef | screen_failed | S2 -192 % S4 -621 % S6 -299 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 8d70ecd55f19 | screen_failed | S2 -190 % S4 -657 % S6 -316 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | f88a91341884 | screen_failed | S2 -5070483 % S4 -16404505 % S6 -7679403 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 690744bc1605 | screen_failed | S2 -223 % S4 -723 % S6 -328 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | fbfff6ed05d7 | screen_failed | S2 -31685 % S4 -102506 % S6 -48314 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | aa2bcd2f87c5 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 08d8269dbd0c | screen_failed | S2 -3 % S4 -9 % S6 -22 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | d9175ecb00c7 | screen_failed | S2 -19 % S4 -62 % S6 -419 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 5fc7a9b4432f | screen_failed | S2 -191 % S4 -619 % S6 -300 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 94920903fd1d | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 6a08d4c99e4c | screen_failed | S2 -192 % S4 -620 % S6 -300 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | ea6a700d3cc6 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | fd81bf515a61 | screen_failed | S2 -2916470 % S4 -9435635 % S6 -4440640 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 0cdda668b0b8 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | f44cfc62b3f8 | screen_failed |  | - | - | - | sim_failed |
| 62 | 3 | uct-186 | new_topology | 823fb774f77c | screen_failed | S2 -198 % S4 -641 % S6 -292 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | cacc187b9e9d | screen_failed | S2 -191 % S4 -617 % S6 -297 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | ebf14cb72bef | screen_failed | S2 -9 % S4 -21 % S6 -11 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 3560c9025b8d | screen_failed | S2 -2 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 46c84a44a4b6 | screen_failed | S2 -6264664 % S4 -20268031 % S6 -9212740 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | dcf03330e997 | screen_failed | S2 6 % S4 9 % S6 7 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 6e96294eefda | screen_failed | S2 -4473684 % S4 -14473684 % S6 -6578947 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 8ff74c3caaaf | screen_failed | S2 -305 % S4 -965 % S6 -445 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 08a1ca06e151 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 710edc339746 | screen_failed | S2 -49700 % S4 -160783 % S6 -73100 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 5115ec4a4967 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 943e60d372d2 | screen_failed |  | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 7abf5b92e7f7 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 8e4763bb077c | screen_failed | S2 -191 % S4 -619 % S6 -298 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 3372bcecf5e1 | screen_failed | S2 -193 % S4 -622 % S6 -283 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | bd4c8ae8e9df | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 451694fa73da | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 47c2ec3a1792 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | 9b817113add0 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 7c41506c9e63 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 24f356876022 | screen_failed | S2 -2 % S4 -7 % S6 -9 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 97cf8eed0dff | screen_failed | S2 -2 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 742788aa56aa | screen_failed | S2 -7341 % S4 -23751 % S6 -10796 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 076b55687a9d | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | a28849e74e36 | screen_failed | S2 -4224210 % S4 -13666561 % S6 -6212081 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 0f7e5af49846 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 9f2299afdffd | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | a8c938e0cc7f | screen_failed | S2 -8 % S4 -19 % S6 -5 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | a5ee1b3f4727 | screen_failed | S2 -209 % S4 -675 % S6 -648 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 3bd8ca04ea77 | screen_failed | S2 -224 % S4 -723 % S6 -333 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 0a193c0f4d7b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 9016d770c739 | screen_failed | S2 -209 % S4 -678 % S6 -700 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 30f739af1944 | screen_failed | S2 -189 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | fe9412cded78 | screen_failed | S2 -196 % S4 -638 % S6 -289 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 0080d4799cbf | screen_failed | S2 -208 % S4 -673 % S6 -697 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | af7f470a7862 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 82675d5c502d | screen_failed | S2 -202 % S4 -651 % S6 -297 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 845b79a466e3 | screen_failed | S2 -7717 % S4 -24966 % S6 -11348 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 1649983ab7d4 | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 7ee21acbaf6b | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 1ea528bff9fe | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | be3a462532eb | screen_failed | S2 -234 % S4 -796 % S6 -341 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | d7b56760ede1 | screen_failed | S2 -5536895 % S4 -17913482 % S6 -8142492 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 1a240709e0c0 | screen_failed | S2 -4837 % S4 -15642 % S6 -7497 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 9c056463bc03 | screen_failed | S2 -6633556 % S4 -21461505 % S6 -9755230 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | 3a8eadb7afbc | screen_failed | S2 -4082 % S4 -13208 % S6 -6004 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 1d5cb3664a06 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | 74d852f62d6c | screen_failed | S2 -1776 % S4 -5744 % S6 -3043 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | aa92b40feb4e | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | 0e85b314be49 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | 03585b764d0c | screen_failed |  | - | - | - | sim_failed |
| 79 | 3 | uct-237 | new_topology | e47c1c616a24 | screen_failed | S2 -223 % S4 -721 % S6 -345 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | a0ee499c7db3 | screen_failed | S2 -223788 % S4 -723647 % S6 -344788 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 92c87281e763 | screen_failed | S2 -191 % S4 -620 % S6 -299 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | 11b826754052 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | b147d2b389c1 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | ef64cdd64ad0 | screen_failed | S2 -6659412 % S4 -21545157 % S6 -9793253 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | d2769c9a2edf | screen_failed | S2 -191 % S4 -617 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | eb169de907e5 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | ef8a8e7ca69a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | d57de5a1b26c | screen_failed | S2 -3924742 % S4 -12697695 % S6 -6045440 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | 02be4f90daa2 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | a0dc30877e13 | screen_failed | S2 -1396 % S4 -4501 % S6 -1449 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | 2101979f8e9a | screen_failed | S2 -3084 % S4 -9978 % S6 -4536 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | 838c137d3aa5 | screen_failed | S2 -26 % S4 -98 % S6 -829 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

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
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |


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
| search | S1 | vout_min | 0.56 | >= 1.8 | -0.69 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.558 | >= 1.8 | -0.69 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | settled | 0.0449 | <= 0.02 | -1.24 |
| search | S4 | vout_min | 0.334 | >= 1.8 | -0.81 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 0.573 | >= 1.8 | -0.68 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 0.459 | >= 1.8 | -0.75 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.447 | >= 1.8 | -0.75 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 0.716 | >= 1.8 | -0.60 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | settled | 0.0539 | <= 0.02 | -1.69 |
| heldout | H4 | vout_min | 0.438 | >= 1.8 | -0.76 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3415 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20041 s |
| simulation wall time | 3413 s |
| screening simulations | 2994 |
| screening wall time | 3252 s |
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
