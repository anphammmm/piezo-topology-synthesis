# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/ga/seed6`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 835b235dec51 | screen_failed | S2 -6099 % S4 -19732 % S6 -8969 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | eb3c5094776e | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 977946b9a845 | screen_failed | S2 -3930 % S4 -12714 % S6 -5783 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | b9ddbcab0fc0 | screen_failed | S2 -206 % S4 -666 % S6 -303 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 8ce09a646ffa | screen_failed | S2 -1131898 % S4 -3662013 % S6 -1664753 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | eec1254b9e8d | screen_failed | S2 -7504 % S4 -23983 % S6 -12266 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | fa6c7b10f333 | screen_failed | S2 -2179170 % S4 -7050256 % S6 -3591708 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 2e1314fe97a6 | screen_failed | S2 -6634 % S4 -20172 % S6 -11207 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 19ef87fe298f | screen_failed | S2 -210 % S4 -678 % S6 -700 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | f5390652b735 | screen_failed | S2 -38 % S4 -124 % S6 -840 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 8990a4f265a9 | screen_failed | S2 -191 % S4 -642 % S6 -318 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | e64f6a68fe9a | screen_failed | S2 -3695007 % S4 -11954434 % S6 -5582537 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 99f74d8f3f65 | screen_failed | S2 -10326 % S4 -33403 % S6 -16196 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 14944a99b931 | screen_failed | S2 -210 % S4 -679 % S6 -701 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 558a263b586d | screen_failed | S2 -3686 % S4 -11924 % S6 -5455 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | c5e0fd69c712 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 280e5b678e29 | screen_failed | S2 -6264 % S4 -20109 % S6 -10620 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | d21065baa234 | screen_failed | S2 -1575 % S4 -5095 % S6 -2312 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 5c1f584244cd | screen_failed | S2 -209 % S4 -678 % S6 -700 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 9bc99f665900 | screen_failed | S2 -202 % S4 -652 % S6 -296 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 209d1958e12e | screen_failed | S2 -500 % S4 -1615 % S6 -743 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 2a45032d06c0 | screen_failed | S2 -202 % S4 -652 % S6 -296 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 5e862795afb3 | screen_failed | S2 -6637894 % S4 -21475540 % S6 -9761609 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | edb4a5e8f356 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 0390e633fbdd | screen_failed | S2 -1605 % S4 -5200 % S6 -2750 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | b20295875291 | screen_failed | S2 -207 % S4 -670 % S6 -304 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 769e50c26887 | screen_failed | S2 -435 % S4 -1403 % S6 -652 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | da59aef9d054 | screen_failed | S2 -1084 % S4 -3507 % S6 -1677 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | d18ce0bd274b | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | a8a2cc1cfd76 | screen_failed | S2 -225 % S4 -729 % S6 -331 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 098bc0cb4561 | screen_failed | S2 -201 % S4 -649 % S6 -295 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | f573284b8ab7 | screen_failed | S2 -490 % S4 -1587 % S6 -721 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 4b0ebe52251a | screen_failed | S2 -193 % S4 -626 % S6 -284 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | fcbae2cefb83 | screen_failed | S2 -198 % S4 -639 % S6 -291 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 073c28610248 | screen_failed | S2 -214 % S4 -692 % S6 -626 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 4d6dcf07915f | screen_failed | S2 -708 % S4 -2291 % S6 -1048 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 42076cb3ed6f | screen_failed | S2 -2966808 % S4 -9598526 % S6 -4875769 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | e18680f80c2f | screen_failed | S2 -339 % S4 -1087 % S6 -503 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 008c5e61ef75 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 393fe2721b3f | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | ec8bae07de07 | screen_failed | S2 -189 % S4 -613 % S6 -274 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | f96dd29cd80c | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 918faf906474 | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 4c77bf66f27e | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 3deb11f4d4c6 | screen_failed | S2 -500 % S4 -1625 % S6 -782 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | d4563ba21fa2 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | a9ff3404cc4e | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 917532802c68 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | aabf919bce09 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 8b0b6dd6479b | screen_failed | S2 -2966896 % S4 -9598781 % S6 -4875800 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 4afd305be067 | screen_failed | S2 -193 % S4 -626 % S6 -285 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | f65a13058623 | screen_failed | S2 -1004 % S4 -3247 % S6 -1525 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 9b7ec73cb6b4 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 549cf92bbdbd | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 6488296d0ab1 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 84ddb03a9c67 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 73037fb0dee2 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | dd65006820bb | screen_failed | S2 -190 % S4 -616 % S6 -315 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 2ac7c90962b9 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | dc8578f27e22 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 50192b953cf2 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 2dbace2d0bf9 | screen_failed | S2 -190 % S4 -613 % S6 -297 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | d3076df685f8 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 762a35a68111 | screen_failed | S2 -3168744 % S4 -10251809 % S6 -4823501 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | c1b5c368c67d | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | cfe9e83a663f | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 196dc605a1e7 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | f0a3fe4b82dd | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 60f797432430 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 99b183b66e10 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 30cb06be18c5 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | f87a7d0bf14b | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | b2aefbf20f7d | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 0b5af5ec33b9 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 54473f21f0dc | screen_failed | S2 -705 % S4 -2282 % S6 -1047 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 6a7c5a597831 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | f1d3f7fe0d2e | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | cf043f8f8dbf | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | f181255b9d1d | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | f6196269b0c1 | screen_failed | S2 -190 % S4 -613 % S6 -283 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 1cc5bc720582 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | c884f3f15a60 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 1615d015dde7 | screen_failed | S2 -333 % S4 -1074 % S6 -514 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 4827a8705f13 | screen_failed | S2 -1 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | d771c4ae5024 | screen_failed |  | - | - | - | sim_failed |
| 29 | 2 | ga-086 | new_topology | f7113efb64e9 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 470a5e319392 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 1df33de39df0 | screen_failed | S2 -3121 % S4 -10098 % S6 -4591 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | a85f66f3361c | screen_failed | S2 -1 % S4 -4 % S6 -20 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 8f451e337471 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 41f7a8ed6f3a | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | c33756118b2a | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | cea4a2d54939 | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 2684c1fff179 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | f7a215947362 | screen_failed | S2 -1 % S4 -2 % S6 -4 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 1ab2ef48428a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 9008b9e238ca | screen_failed | S2 -1 % S4 -4 % S6 -4 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 5d1e5eb14f7f | screen_failed | S2 -466 % S4 -1501 % S6 -702 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 2a341fbb8468 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 8ecf36098a8f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 70b5739cec17 | screen_failed | S2 -1 % S4 -3 % S6 -5 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | bad2fd34b86f | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 71cee2d428aa | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | b253e8c15a20 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 2d0d2ae86816 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | e879ba6ad454 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 002749ce6cfc | screen_failed | S2 -2231246 % S4 -7218262 % S6 -3400378 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 27bab75b9dac | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 39f89df6ecb4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 4d0fff37bec0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 75ff8dd00576 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 8f477594d54b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 0eb298460d07 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | f52745de5baa | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | e606d10cde29 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | cd6bc06b036c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 4d9822ea45fe | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 9279056fa1b4 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | b37248fe8461 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 9f7e563bd657 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 3dcbb40b59eb | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 47a40f1a22ff | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 97e2957a05a4 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | fd69e1ef6b88 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | cb1639317b40 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 9db0057ee224 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 7002c84bd19b | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 586e0c18846c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 28274ccbb428 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 062ab172539e | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 1fbe2eff9d2c | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 528b55ef324d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | ed2da54552e6 | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 4cb1484d8e14 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 6fd7c5ee1f44 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 67324c82706a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 451f5892de78 | screen_failed | S2 -4 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 3c9bfb934729 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 49d83a37553d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | e291c9a21cd0 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | a2b829747e01 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 820cb808821c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 6b13b9d5722c | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | c75cb5777519 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | e9ce771e3ec3 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 663cfac0a9c9 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 9598e56ae67a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | eda453ef75b9 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | c530417100a6 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 6c2df920e84a | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 47e8a016ffd2 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | dbc8e41c53cf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | b7eef3e6a3d2 | screen_failed | S2 -3 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 090ab37fef97 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 7b2a2ed4ed44 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | b513803ab0d6 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 8833989929bd | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | f76b13bcc31e | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 475abf88daa7 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | dff1593012a1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 30a3001bcbb7 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 11210be5607b | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | f93b49578f74 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 5b1167aa9ebe | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | 6397352cf416 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | 1dfe8e41f4f9 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 698a36c50670 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 7b23e202217f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | e5162f9b9e49 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 457d48b3a1b1 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | 30f3ab8e7833 | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 22536937d172 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | f4f56ec97808 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | c7f6a1bdba21 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | 11f3aaae0434 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 5521402b5ab3 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | f7306d09484c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | 1335e4e694d0 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | bb1f92b15a31 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | e5c927cdebeb | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | 6127c4471daf | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | bfebee476737 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 63d08d7e2b89 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | 8cff9855dc64 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | a82cf5a86c28 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 16f1e77f2399 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | 474373ca2a0b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | 6be64db4017e | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | d9ed43f5f44c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 698807ded3c7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | 549b25ca27aa | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | f19bbfdd83fe | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | e0e2e5b592b7 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | b551e14076ae | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | 6dc8ba114038 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | e102e0796338 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | fed687fe79b4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | af53fe730de4 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | 75165622f14f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | e16a454061bb | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 9807fffc35bb | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | 90ff6c160a62 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | 0491b041c0b4 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | fe0fd45bd5b7 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | 12c1e1c0b13d | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | 3c39343a1304 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | 1182ab8457bb | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | 4760fc492ae0 | screen_failed | S2 -189 % S4 -611 % S6 -277 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | f4842d5ee511 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | 135c69d55457 | screen_failed | S2 -5 % S4 -16 % S6 -7 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 96d4830fe124 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | 8a9b15039374 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | f2d6ee24726a | screen_failed | S2 -1 % S4 -4 % S6 -4 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | 62e440aba54e | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | 33bbdad09dad | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | 52ce9637e9d1 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 85ac7392053c | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | bb73b3f013c5 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | 5b16ac559e72 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | 39e629e1d5b0 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | ec654cb86655 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | bb747681da56 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | 283b8a09d556 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | 8f1e3ba0da9e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | 4e11dce4e14e | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | a2c9af017d88 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | 9328fe9f4436 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | 7c98f000df6d | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | d4dd00739fd6 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | 26750ae6d716 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | ca066995bf44 | screen_failed | S2 -1 % S4 -2 % S6 -4 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | 7fe958b6a734 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | b721ddffb07a | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | 2fd8f876965e | screen_failed | S2 -5 % S4 -14 % S6 -7 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | abf0f24b8af4 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | e8f2a7333340 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 5be83b8e038b | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | 038d1f5e0127 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | 35bb158996b6 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | 0b159904bb94 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | 8ebd000871fa | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | 8bc22bd5a86b | screen_failed | S2 -288 % S4 -931 % S6 -423 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | ce948f622706 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | d71e9fd3109d | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | 862c786c87c1 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | 075d83e9b523 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | 4aba3f06f86a | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | 3960214cd40c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | b4a400887d73 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 84 | 1 | ga-250 | new_topology | ecea9845ad63 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |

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
| wall time | 2070 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 13528 s |
| simulation wall time | 2068 s |
| screening simulations | 3003 |
| screening wall time | 1892 s |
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
