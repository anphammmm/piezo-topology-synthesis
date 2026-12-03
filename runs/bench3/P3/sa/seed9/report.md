# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/sa/seed9`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | fb5f2c3638af | screen_failed | S2 -7032 % S4 -22270 % S6 -12394 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -5345355 % S4 -17293795 % S6 -8027212 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -3701 % S4 -11694 % S6 -6281 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 55b4446f4ca3 | screen_failed | S2 -448864 % S4 -1452082 % S6 -679691 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 03d2f817851c | screen_failed | S2 -2 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 9e3603964f45 | screen_failed | S2 -2207 % S4 -6508 % S6 -3593 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 1cbdeb518942 | screen_failed | S2 -2 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 727b59b91267 | screen_failed | S2 -1333360 % S4 -4313813 % S6 -1960824 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | a1c94d61aebd | screen_failed | S2 -2 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | a23bf90e1628 | screen_failed | S2 -6648435 % S4 -21509644 % S6 -9777111 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 66b15e871f8d | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 21c9d63d7d25 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 7053c600ae28 | screen_failed | S2 -2689 % S4 -8698 % S6 -4196 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | ff3dda90528d | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 434dafcbbc4d | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | e42047600a07 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 6bef63398862 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 8e5faf121fed | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 7c1a892f013b | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 3b15fa07fab2 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 14f6111dbda8 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | ef1da884a0d6 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | f574442f186d | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 8e95c210fde2 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 06286718a409 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 745bcd9b04dc | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 7bc42dc1b4bb | screen_failed | S2 -190 % S4 -613 % S6 -281 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | b84f0b47e3f8 | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 0a2143a54848 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 9a6401b6221a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 2ab3a78933bc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 8d3e4819e248 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 6002ed10df07 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | a406c79678b8 | screen_failed | S2 -171850 % S4 -555986 % S6 -261441 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 336619bafbe7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | d3d173b04d2f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 1a83745dc513 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | bdf6ad0c0fa6 | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 58269c747387 | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 680b95fb1f24 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | ef65b27505d9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | fa97bede0729 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 9afef9c55542 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 4394625ec580 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | bc4efb5e702f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 547e1bc24e3d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | eac8688f9e0e | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | f31f3911a335 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 6abc81babf09 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 01fa44de9437 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | e822a0587cc5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 65c0335029f4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 929b09a31209 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 4fdd79981b62 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 286a334d66bc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 284305db0971 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | c89ea1bba1b4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 7e31f7f2b499 | screen_failed | S2 -190 % S4 -613 % S6 -280 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 42ada4b6ead0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 3a4237c5eccc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 48bd13925595 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 50362113b0c4 | screen_failed | S2 6 % S4 18 % S6 38 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 40e45f320142 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 3e56a580df2f | screen_failed | S2 8 % S4 22 % S6 34 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | e96ac6a74440 | screen_failed | S2 6 % S4 17 % S6 36 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 622fb29d4501 | screen_failed | S2 4 % S4 13 % S6 28 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | f0c240079a52 | screen_failed | S2 7 % S4 20 % S6 37 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 242249b9ec4b | screen_failed | S2 8 % S4 22 % S6 39 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 535af4991374 | screen_failed | S2 8 % S4 22 % S6 34 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 899c74be0783 | screen_failed | S2 -11 % S4 -38 % S6 -276 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 1987a202c118 | screen_failed | S2 7 % S4 19 % S6 21 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 3bc948a2fd7e | screen_failed | S2 7 % S4 21 % S6 38 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | c88c00a5b120 | screen_failed | S2 8 % S4 22 % S6 38 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 22c44d3323c1 | screen_failed | S2 2 % S4 3 % S6 -2 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 585aaba24812 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 089a45c008fd | screen_failed | S2 -2 % S4 -7 % S6 7 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 4015cabf171f | screen_failed | S2 -3 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 5c3a12b548e5 | screen_failed | S2 -184 % S4 -594 % S6 -320 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 9255967ae28e | screen_failed | S2 -2 % S4 -7 % S6 7 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 086cb68ccfd5 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 789850254b4a | screen_failed | S2 -2 % S4 -8 % S6 7 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 136e96fcf3c1 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 1cf6a9454197 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | bee490f5e85b | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 094e52105dde | screen_failed | S2 -255 % S4 -830 % S6 -412 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 9a49a81b1267 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 07004b3f00d5 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 2f0d23855ace | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | eeb260d0798e | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 96559e3c26cd | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | ab8a1b77e278 | screen_failed | S2 -8 % S4 -26 % S6 -12 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 9d0687e9d073 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | e50b05a479b9 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | f792a07be821 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 637d68d778b2 | screen_failed | S2 -5 % S4 -17 % S6 -24 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 4286649ba967 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 2162d5c53981 | screen_failed | S2 -189 % S4 -613 % S6 -278 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 6f87336cc74d | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 2b69925e4471 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 0cd3262dd33d | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | a78c2e6aab6f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 37b91ab26978 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | cef312a18ee2 | screen_failed | S2 6 % S4 16 % S6 5 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 3fc968880e9c | screen_failed | S2 -2 % S4 -5 % S6 -20 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 93ccbe04b3cb | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 7f439242cbbc | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 5c2e057cad65 | screen_failed | S2 -22 % S4 -51 % S6 -48 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 2fe96a53bc92 | screen_failed | S2 -186 % S4 -608 % S6 -276 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | ef1a6e5ef452 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 05d60d718e4e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 09fee8ad9c76 | screen_failed | S2 -1 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | f27c5c3783f1 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 157ed753720b | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | af929b9411db | screen_failed | S2 2 % S4 6 % S6 12 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 5c56c03f1e7a | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | c4b8aa37246c | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 6039073b1f65 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | ed30cacdba9f | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | f4f16da84118 | screen_failed | S2 3 % S4 7 % S6 13 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 85a5ae7b76d6 | screen_failed | S2 2 % S4 6 % S6 5 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | fc5a54ce9797 | screen_failed | S2 -189 % S4 -613 % S6 -278 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 8a6b67d7b903 | screen_failed | S2 2 % S4 6 % S6 2 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 0411dfaab37b | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | f7bfd06710f8 | screen_failed | S2 13 % S4 22 % S6 7 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | fe491b51616a | screen_failed | S2 2 % S4 6 % S6 6 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 2cab63e850e0 | screen_failed | S2 -8 % S4 -27 % S6 -26 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 38c095fa4bee | screen_failed | S2 7 % S4 10 % S6 13 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 39a7e11bb7b5 | screen_failed | S2 13 % S4 21 % S6 1 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | ae676bf204ab | screen_failed | S2 7 % S4 13 % S6 5 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 396f91fface7 | screen_failed | S2 2 % S4 1 % S6 4 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | a357f9d94c89 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | f9b4601ecbd5 | screen_failed | S2 -0 % S4 -2 % S6 3 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 3f6ff924c118 | screen_failed | S2 9 % S4 12 % S6 11 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | a4aa0cae3aca | screen_failed | S2 6 % S4 7 % S6 7 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | f7993ee95bea | screen_failed | S2 5 % S4 7 % S6 7 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 38e0f0eeea4d | screen_failed | S2 10 % S4 11 % S6 15 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | f69f906c6c92 | screen_failed | S2 6 % S4 -19 % S6 -47 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | c7d78bb061bf | screen_failed | S2 8 % S4 9 % S6 5 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 24d2a58ff53a | screen_failed | S2 3 % S4 4 % S6 3 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | a1d4c55a4874 | screen_failed | S2 7 % S4 9 % S6 6 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | ed53897f99d4 | screen_failed | S2 -0 % S4 -2 % S6 3 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 1670c13f93aa | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | ea0a6b0b9c51 | screen_failed | S2 5 % S4 2 % S6 5 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 1275ee2562aa | screen_failed | S2 1 % S4 3 % S6 3 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 2c91e2775b25 | screen_failed | S2 4 % S4 7 % S6 4 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | dbdc96fdc85a | screen_failed | S2 -2 % S4 -23 % S6 -26 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 4012c761e876 | screen_failed | S2 9 % S4 9 % S6 15 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 96df9c4f0af8 | screen_failed | S2 2 % S4 2 % S6 4 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 8a44f998aef7 | screen_failed | S2 2 % S4 2 % S6 4 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | eb6e91f9e5fd | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | d9ad700e002b | screen_failed | S2 3 % S4 -1 % S6 2 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 5990364a2fc0 | screen_failed | S2 12 % S4 9 % S6 -12 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 0ba14e01b3ae | screen_failed | S2 2 % S4 1 % S6 3 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | b4f2ffc7cc08 | screen_failed | S2 13 % S4 17 % S6 12 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | d7794cb4e673 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |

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

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3875 s |
| model calls | 52 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2033 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 12794 s |
| simulation wall time | 3874 s |
| screening simulations | 1863 |
| screening wall time | 3705 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 155 / 0 / 0 |
| structures / passed the screen | 155 / 0 |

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
