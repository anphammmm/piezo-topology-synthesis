# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/uct/seed7`. Stop reason: **sim_budget**. Selected design: **c0043** (uct-091).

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
| 1 | 1 | uct-001 | new_topology | 3d4c81488b8a | screen_failed | S2 -959896 % S4 -4511513 % S6 -2111772 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 645b7630754e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 76b0ce88faf3 | screen_failed |  | - | - | - | sim_failed |
| 2 | 1 | uct-004 | new_topology | 00dcf27c30b0 | screen_failed | S2 -107686 % S4 -506126 % S6 -231247 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | fa27735522e5 | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 21ddaaa80f29 | screen_failed | S2 -2278 % S4 -10703 % S6 -5165 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 67947527bf09 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | b8fca20bdb80 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 45f2d6c2d4e9 | screen_failed | S2 -2 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 22942656428a | screen_failed | S2 -537487 % S4 -2526189 % S6 -1235314 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 9705cd791852 | screen_failed | S2 -16149 % S4 -75830 % S6 -35898 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 760b823ce519 | screen_failed | S2 -7627 % S4 -35842 % S6 -17003 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 8e35d026cc63 | screen_failed | S2 -42 % S4 -198 % S6 -94 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 1e7c5a77bda7 | screen_failed | S2 -663524 % S4 -3118564 % S6 -1459753 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 3912a9a05070 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | e25581083886 | screen_failed | S2 -38 % S4 -177 % S6 -84 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 27693e5d4775 | screen_failed | S2 -976 % S4 -4589 % S6 -2148 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 1260262652cb | screen_failed | S2 -605932 % S4 -2847882 % S6 -1343582 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 7ce5c253b996 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | df43aa4702a2 | screen_failed |  | - | - | - | sim_failed |
| 7 | 3 | uct-021 | new_topology | 677d6dc1849c | screen_failed | S2 -62235 % S4 -292506 % S6 -138510 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 3b5f6fa153a9 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 7e10eb6f5713 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 0fcdd5a2920e | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | db464cd64395 | screen_failed |  | - | - | - | sim_failed |
| 9 | 2 | uct-026 | new_topology | 0fc4197bee6c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 61439d74419b | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 5c49528509da | screen_failed | S2 -108 % S4 -507 % S6 -237 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 12502a029e15 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | c25854c8f9b5 | screen_failed | S2 -671886 % S4 -3157865 % S6 -1489660 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 4c6d76085ebb | screen_failed |  | - | - | - | sim_failed |
| 11 | 2 | uct-032 | new_topology | 910db9703e61 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 241da7b880b9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 7bd7023a9a6c | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | e43466ad690c | screen_failed | S2 -9 % S4 -50 % S6 -19 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 1cc45afcbf5c | screen_failed | S2 -1 % S4 -7 % S6 -38 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | eb6ccf705a54 | screen_failed | S2 -6 % S4 -29 % S6 -50 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 0a85f6df0a25 | screen_failed | S2 -880710 % S4 -4139335 % S6 -1956789 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 101a2a4f8e04 | screen_failed | S2 -664188 % S4 -3121677 % S6 -1507917 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | d3ca828e1773 | screen_failed | S2 -169 % S4 -794 % S6 -406 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 5c6f8ad5b548 | screen_failed | S2 -924673 % S4 -4345962 % S6 -2034292 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 7825600c8096 | screen_failed | S2 -732 % S4 -3441 % S6 -1611 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | df49de8f8b57 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 7ba4958f159b | screen_failed | S2 -625495 % S4 -2939825 % S6 -1412629 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 5b0719f6c573 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 63334d46e6f5 | screen_failed | S2 -969911 % S4 -4558583 % S6 -2133805 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | dc7df3d4decc | screen_failed | S2 -671330 % S4 -3155253 % S6 -1508584 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | d28e14d93e72 | screen_failed |  | - | - | - | sim_failed |
| 17 | 1 | uct-049 | new_topology | f55debed48d2 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 9516dacd694a | screen_failed | S2 -200 % S4 -942 % S6 -439 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 1dfe6a062630 | screen_failed | S2 -947098 % S4 -4451362 % S6 -2083616 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 54669bd51872 | screen_failed | S2 -18 % S4 -84 % S6 -41 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | a03d7014cd10 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 1045e1fc5961 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 74a85fc34a1b | screen_failed | S2 -888491 % S4 -4175909 % S6 -1974067 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 46e1624e4b19 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | d5b8775c5a65 | screen_failed | S2 -581191 % S4 -2731598 % S6 -1278882 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 983a4699a16c | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 3ed1d3c2f82d | screen_failed | S2 -783 % S4 -3678 % S6 -1723 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 8fe91f2881dd | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | bc5957ca0f1e | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 6bbf75bc19f5 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 455fee1f3dfe | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | aaf66c6b3f05 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 4de7f519b671 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | f8a35c84666f | screen_failed | S2 -949659 % S4 -4463397 % S6 -2089249 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 38e19255b45b | screen_failed | S2 -2272 % S4 -10651 % S6 -5039 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 5e18f2d9bda2 | screen_failed | S2 -517691 % S4 -2433147 % S6 -1148114 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 8c098d6a262d | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 1d9cf7e16d90 | screen_failed | S2 -947725 % S4 -4454309 % S6 -2084996 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 4092a5063288 | screen_failed | S2 -193354 % S4 -908765 % S6 -414350 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 03e82382ca7d | screen_failed | S2 -1749 % S4 -8217 % S6 -4019 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 038269566d04 | screen_failed | S2 -643470 % S4 -3024310 % S6 -1415634 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 29451c0d77c5 | screen_failed | S2 -135 % S4 -630 % S6 -293 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 6c640ae1623b | screen_failed | S2 -15 % S4 -73 % S6 -34 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 14ed3f11264d | screen_failed | S6 -25 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | cdff6dd1a1db | screen_failed | S2 -13 % S4 -60 % S6 -28 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 96fe2f900ebd | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 9d0689cefe4d | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 4eede3e67748 | screen_failed | S2 103 % S4 -2 % S6 108 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 9e543004bbb7 | screen_failed | S2 -199446 % S4 -937395 % S6 -427351 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | e0fcd9ee316c | screen_failed | S2 -13 % S4 -60 % S6 -28 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | daacedfbdab0 | screen_failed | S2 -669681 % S4 -3147502 % S6 -1530719 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 6c493c1d0385 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | fbf003d84e0c | screen_failed | S2 -832774 % S4 -3914040 % S6 -1832104 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | f4d8c28b953f | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | d4ce9c94f314 | screen_failed | S2 -891298 % S4 -4189102 % S6 -1978746 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 9a49c21b43b7 | screen_failed | S2 -137473 % S4 -646122 % S6 -311767 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | c72a02a13ff3 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | b5002a88b446 | screen_failed | S2 -1 % S4 -6 % S6 -10 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | b3432e2ce886 | evaluated | S2 160 % S4 93 % S6 223 % | c0001 | 0/6 | 4.73 | underpower / overvoltage / ripple |
| 31 | 2 | uct-092 | new_topology | 9baac13615b3 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 1325aeaf2d13 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 1c754ae4730d | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 1abcf7268b37 | screen_failed | S2 -0 % S4 -3 % S6 -11 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 0ebcbd281868 | screen_failed | S2 -869 % S4 -4082 % S6 -1911 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | d6214e4264f4 | screen_failed | S2 -18 % S4 -83 % S6 -40 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 58e24973541b | screen_failed | S2 -14 % S4 -68 % S6 -32 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 3c9e17414abd | screen_failed | S2 -392969 % S4 -1846953 % S6 -911413 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 5ffecef0a327 | screen_failed | S2 -769998 % S4 -3618990 % S6 -1710954 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | f8da1d515bbd | screen_failed | S2 -1514 % S4 -7117 % S6 -3396 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 896a90fcb4dd | screen_failed | S2 -6 % S4 -29 % S6 -48 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 54c95cb9696a | screen_failed | S2 -158403 % S4 -744495 % S6 -351745 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | cdff1ee1281c | screen_failed | S2 -479 % S4 -2245 % S6 -1167 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 26ecf95894c7 | screen_failed | S2 -861298 % S4 -4048099 % S6 -1894856 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | e5c18ed5c0e9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 49617cf1c94d | screen_failed | S2 -890490 % S4 -4185301 % S6 -1978504 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 4e37f1fea7a6 | screen_failed | S2 -892519 % S4 -4194841 % S6 -1983011 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 976cd009adde | screen_failed | S2 -680196 % S4 -3196922 % S6 -1496432 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 0d8499b72f59 | screen_failed | S2 -17 % S4 -76 % S6 -38 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 0d5acf8e39b5 | screen_failed | S2 -137473 % S4 -646121 % S6 -311767 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 1f09d0b20359 | screen_failed | S2 -294 % S4 -1236 % S6 -620 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 5f216db8f7a7 | screen_failed | S2 -771561 % S4 -3626335 % S6 -1714424 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 925105aaeed3 | screen_failed | S2 -657935 % S4 -3092294 % S6 -1447457 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | acec50dae7d0 | screen_failed | S2 13 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 464923ae3115 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 7133a5b78dae | screen_failed | S2 -11 % S4 -56 % S6 -36 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 4e9db6a4440c | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | ead0d3f1a8e4 | screen_failed | S2 -824522 % S4 -3875256 % S6 -1832028 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 3f27f588d797 | screen_failed | S2 -975572 % S4 -4585190 % S6 -2146259 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 6f9a290155e6 | screen_failed | S2 -151656 % S4 -712778 % S6 -333642 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 734667300882 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 51249be10c94 | screen_failed | S2 -744268 % S4 -3498058 % S6 -1680465 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 9397124ea8b9 | screen_failed | S2 -8 % S4 -31 % S6 -16 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 5d4ece2aadaa | screen_failed | S2 -200657 % S4 -943089 % S6 -430101 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | baa5f10430af | screen_failed | S2 -966988 % S4 -4544845 % S6 -2127375 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | e42fa3c16cd9 | screen_failed | S2 -75083 % S4 -352845 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 834d65ad6758 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 885e4df40bdf | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 4f0b61e77955 | screen_failed | S2 -664186 % S4 -3121675 % S6 -1507916 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 9a1889b1ba03 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | d7f9b6929228 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | dec22de12b90 | screen_failed | S2 -8 % S4 -32 % S6 -17 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 1b9b56530943 | screen_failed | S2 -3825 % S4 -17979 % S6 -8416 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 2fbe2c0a8a4b | screen_failed | S2 -949786 % S4 -4463995 % S6 -2089529 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 22902bb5880d | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 7eaec6183485 | screen_failed | S2 -205323 % S4 -965069 % S6 -440150 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 7e4a525f5e3e | screen_failed | S2 -212 % S4 -994 % S6 -479 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 53959c80c924 | screen_failed | S2 -7 % S4 -31 % S6 -15 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | b697eb0aca43 | screen_failed | S2 -1 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 573e668fe3bc | screen_failed | S2 -186898 % S4 -878422 % S6 -400565 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 07fc490037e1 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 1fdf6a759d4f | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 4a46472464de | screen_failed | S2 -1 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 2bfe76b90030 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 80dc83c0fe71 | screen_failed | S2 -11 % S4 -60 % S6 -22 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | fdcf3aa4f798 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 2b11755ca83e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | aac38d489ec3 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 9b91b929adf0 | screen_failed | S2 16 % S4 7 % S6 23 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 2acca2ef3b40 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 4ecbffd6e815 | screen_failed | S2 -971854 % S4 -4567714 % S6 -2138079 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | e948e58ad3b3 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | bc405acda832 | screen_failed | S2 -7 % S4 -27 % S6 -29 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 995f2fa438ba | screen_failed | S2 -657895 % S4 -3092105 % S6 -1447368 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | cccc7684da8b | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 444d8de84315 | screen_failed | S2 -30274 % S4 -142284 % S6 -66602 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | d4ad24f6e990 | screen_failed | S2 -284 % S4 -1334 % S6 -670 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | d522367aa005 | screen_failed | S2 -890897 % S4 -4187217 % S6 -1959974 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 4a994a920381 | screen_failed | S2 -1308 % S4 -5756 % S6 -3112 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 9034ce30682d | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | f87b605b1bf4 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | d3260f747539 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 2657c473b540 | screen_failed | S2 -289 % S4 -1146 % S6 -599 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 6eef5a2324f2 | screen_failed | S2 -168 % S4 -791 % S6 -370 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | b0cd28a88fab | screen_failed | S2 -11 % S4 -52 % S6 -29 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | a01e3e2db8a1 | screen_failed | S2 -37 % S4 -86 % S6 -56 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 244f458d8a70 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | b76d530b0d93 | screen_failed | S2 -887050 % S4 -4169137 % S6 -1951512 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | df024ac825c1 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | eed1d0e32735 | screen_failed | S2 -5077 % S4 -23860 % S6 -11254 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | a70c6d18d560 | screen_failed | S2 -1132 % S4 -5320 % S6 -2490 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | f876bc2c995f | screen_failed | S2 -748457 % S4 -3517747 % S6 -1690968 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 29289499873a | screen_failed | S2 -12 % S4 -63 % S6 -28 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 2fee94e2d0e7 | screen_failed | S2 -191 % S4 -896 % S6 -422 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 35097237c7db | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 65d2b705197f | screen_failed |  | - | - | - | sim_failed |
| 60 | 1 | uct-178 | new_topology | e232b60821fa | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | ee0e4fafaeee | screen_failed | S2 -39 % S4 -186 % S6 -87 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 353180d72f28 | screen_failed | S2 -30 % S4 -143 % S6 -68 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 4ab365783ef3 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 0162af25413d | screen_failed | S2 -979208 % S4 -4602280 % S6 -2154259 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 64f848fa14f0 | screen_failed | S2 -18 % S4 -84 % S6 -41 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | ae8563b50c5c | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | a112233bf337 | screen_failed | S2 -181103 % S4 -851182 % S6 -388183 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | c41d32b6bc61 | screen_failed | S2 -4 % S4 -12 % S6 -7 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | a2886fed9ad9 | screen_failed | S2 -749625 % S4 -3523235 % S6 -1663215 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | ed5d5bd084b0 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | b26a5faca406 | screen_failed | S2 -648819 % S4 -3049449 % S6 -1427402 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 284589ae0cb6 | screen_failed | S2 -890710 % S4 -4186339 % S6 -1978994 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 25a3131ff82c | screen_failed | S2 -164745 % S4 -774299 % S6 -353250 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 74dd6d55a33c | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | f20f3f7b9352 | screen_failed | S2 -644557 % S4 -3029416 % S6 -1463445 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 84aef718a965 | screen_failed | S2 -6 % S4 -29 % S6 -48 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | f704a46023cd | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 3fe06ad0a123 | screen_failed | S2 -204032 % S4 -958951 % S6 -437145 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 5ee2c1ca3a59 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 159690952294 | screen_failed | S2 -809061 % S4 -3802586 % S6 -1779934 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 927dffe940fb | screen_failed | S2 -9 % S4 -43 % S6 -18 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 4bfc6655e2d4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 252b7ca412c9 | screen_failed | S2 -996 % S4 -4689 % S6 -2217 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 11ad57091f7b | screen_failed | S2 -18055 % S4 -84859 % S6 -40405 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | b1283a581a9e | screen_failed | S2 -1648 % S4 -7745 % S6 -3625 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | 8523bcf7a2ce | screen_failed | S2 0 % S4 1 % S6 -0 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | d03565d09945 | screen_failed | S2 -131 % S4 -615 % S6 -288 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 5b6ae21dfeef | screen_failed | S2 -14 % S4 -66 % S6 -31 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 8896e40a088f | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 52a88f298569 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | ff3e8ad002d4 | screen_failed | S2 -204018 % S4 -958886 % S6 -437112 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 0d289d762112 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 72d4c7df15c7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | b8cc102de201 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 5f01cbafc155 | screen_failed | S2 -37180 % S4 -174747 % S6 -88038 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | f98a93156e11 | screen_failed | S2 -12 % S4 -59 % S6 -38 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | fd153db46d43 | screen_failed | S2 -14043 % S4 -66003 % S6 -30409 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 7049c89fc1cd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 38c8b277236f | screen_failed | S2 -204019 % S4 -958891 % S6 -437115 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 6ba1afc9bd33 | screen_failed | S2 -1052 % S4 -4946 % S6 -2347 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | f5a8c4c9dba2 | screen_failed | S2 -809273 % S4 -3803584 % S6 -1803310 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 00d6f37b197b | screen_failed | S2 -855799 % S4 -4022258 % S6 -1901478 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 0c700b116751 | screen_failed | S2 -446572 % S4 -2098887 % S6 -982458 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 2842e919896c | screen_failed | S2 -6 % S4 -53 % S6 -19 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 6efae72755a2 | screen_failed | S2 -911358 % S4 -4283367 % S6 -2004994 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 30f1157a8ec6 | screen_failed | S2 -1 % S4 -7 % S6 -38 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | eb3a2aed4e48 | screen_failed | S2 -870927 % S4 -4093356 % S6 -1916039 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 65067e7418a9 | screen_failed | S2 -5796 % S4 -27241 % S6 -12751 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 78a81c13f9a2 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | d904b5ba475b | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 444d1873a0fd | screen_failed | S2 -974640 % S4 -4580810 % S6 -2144209 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | e22d5b7a01a8 | screen_failed | S2 -975726 % S4 -4585913 % S6 -2146627 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | 89526277d009 | screen_failed | S2 -71501 % S4 -336056 % S6 -157304 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 93dc69f29a4b | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | ab57150b851a | screen_failed | S2 -29 % S4 -138 % S6 -63 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-091 | 48 | 4.73 | 4.75 | c0043 | 0/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0043**: uct-091 (origin size, topology b3432e2ce886)

```
D1 D pzp 0 DSCH
D2 D pzn out DSCH
D3 D pzp pzn DSCH
R1 R 0 pzp 1.3e+04
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.31 | 7.02 | 7.13e+03 | 0.00793 | 8.04 | 9.64 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S2 | 3.03 | 6.63 | 6.69e+03 | 0.008 | 15.3 | 17.4 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S3 | 7.24 | 14.8 | 1.5e+04 | 0.00687 | 8.1 | 12.9 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.27 | 4.77 | 4.9e+03 | 0.00921 | 1.75 | 2.44 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 3.51 | 7.39 | 7.52e+03 | 0.00978 | 5.97 | 7.52 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S6 | 2.78 | 5.89 | 6e+03 | 0.00834 | 5.66 | 8.74 | **FAIL** | **FAIL** | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.52 | 5.32 | 5.44e+03 | 0.00868 | 3.09 | 3.99 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 3.68 | 7.88 | 7.97e+03 | 0.00641 | 14.7 | 17 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 8.42 | 17.3 | 1.74e+04 | 0.00675 | 4.98 | 11 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 2.81 | 6.34 | 6.42e+03 | 0.00808 | 9.07 | 22.4 | **FAIL** | **FAIL** | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0043: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 3.31 | >= 4.5 | -0.26 |
| search | S1 | vout_max | 7.02 | <= 5.5 | -0.28 |
| search | S1 | ripple | 7.13 | <= 0.05 | -141.60 |
| search | S2 | vout_min | 3.03 | >= 4.5 | -0.33 |
| search | S2 | vout_max | 6.63 | <= 5.5 | -0.20 |
| search | S2 | ripple | 6.69 | <= 0.05 | -132.73 |
| search | S3 | vout_max | 14.8 | <= 5.5 | -1.69 |
| search | S3 | ripple | 15 | <= 0.05 | -298.76 |
| search | S4 | vout_min | 2.27 | >= 4.5 | -0.50 |
| search | S4 | ripple | 4.9 | <= 0.05 | -96.93 |
| search | S5 | vout_min | 3.51 | >= 4.5 | -0.22 |
| search | S5 | vout_max | 7.39 | <= 5.5 | -0.34 |
| search | S5 | ripple | 7.52 | <= 0.05 | -149.42 |
| search | S6 | vout_min | 2.78 | >= 4.5 | -0.38 |
| search | S6 | vout_max | 5.89 | <= 5.5 | -0.07 |
| search | S6 | ripple | 6 | <= 0.05 | -118.96 |
| heldout | H1 | vout_min | 2.52 | >= 4.5 | -0.44 |
| heldout | H1 | ripple | 5.44 | <= 0.05 | -107.88 |
| heldout | H2 | vout_min | 3.68 | >= 4.5 | -0.18 |
| heldout | H2 | vout_max | 7.88 | <= 5.5 | -0.43 |
| heldout | H2 | ripple | 7.97 | <= 0.05 | -158.40 |
| heldout | H3 | vout_max | 17.3 | <= 5.5 | -2.14 |
| heldout | H3 | ripple | 17.4 | <= 0.05 | -347.95 |
| heldout | H4 | vout_min | 2.81 | >= 4.5 | -0.38 |
| heldout | H4 | vout_max | 6.34 | <= 5.5 | -0.15 |
| heldout | H4 | ripple | 6.42 | <= 0.05 | -127.43 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3630 s |
| model calls | 78 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3168 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19712 s |
| simulation wall time | 3628 s |
| screening simulations | 2700 |
| screening wall time | 3169 s |
| value sizing wall time | 296 s |
| designs proposed / invalid / duplicate | 233 / 0 / 0 |
| structures / passed the screen | 233 / 1 |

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
