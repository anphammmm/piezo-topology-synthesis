# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/uct/seed1`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | dcc4f1229e9d | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 0adfaba9f9cd | screen_failed | S2 2 % S4 -45 % S6 -17 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 8ef0de9671e9 | screen_failed | S2 -98232 % S4 -317649 % S6 -148496 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 456aac09a141 | screen_failed | S2 -2547375 % S4 -8241506 % S6 -3746269 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | b61db75ba56c | screen_failed | S2 -259 % S4 -862 % S6 -415 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 9c7800a08902 | screen_failed | S2 -6643928 % S4 -21495060 % S6 -9770482 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | e1d4d569a3a1 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 28bee71a5f3c | screen_failed | S2 -16 % S4 -60 % S6 -39 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | c26590e38ded | screen_failed | S2 -177 % S4 -614 % S6 -281 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 72f1fe225ed6 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 6405dd8edc1f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 43add12aa2ce | screen_failed | S2 -51811 % S4 -167622 % S6 -76192 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 40dbc2f0b0fd | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 4ca53fd08f20 | screen_failed | S2 -210 % S4 -681 % S6 -719 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | de27500fe7e1 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | f862b6106910 | screen_failed | S2 -191 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 6efe834de2a4 | screen_failed | S2 -35675 % S4 -115420 % S6 -52464 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 4ab31d80521a | screen_failed | S2 -223 % S4 -723 % S6 -329 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | c184a571d641 | screen_failed | S2 -3590217 % S4 -11615324 % S6 -5279792 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | bcbf054c7f29 | screen_failed | S2 -6223647 % S4 -20135330 % S6 -9152426 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 580de0ef005d | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 0c50e0f2e7ba | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 2b135fc7b543 | screen_failed | S2 -3491 % S4 -11295 % S6 -5160 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 4bc589f0aa67 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 8d2ec8c7bdc8 | screen_failed | S2 -3097 % S4 -10066 % S6 -4872 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 4b76916a47cc | screen_failed | S2 -328 % S4 -1060 % S6 -482 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 9502b8be3869 | screen_failed | S2 -85 % S4 -274 % S6 -125 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 027c0018496b | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 073ed756e7cb | screen_failed | S2 -1134 % S4 -2485 % S6 -1886 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | bee2d6230988 | screen_failed | S2 -3884184 % S4 -12566479 % S6 -5984042 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 495209980ce5 | screen_failed | S2 -6635058 % S4 -21466364 % S6 -9757438 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 316dc95732bf | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 47616d0d6b14 | screen_failed | S2 -199 % S4 -642 % S6 -310 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 03185e1eb0dd | screen_failed | S2 -191 % S4 -620 % S6 -281 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 714d8d7d6aa9 | screen_failed | S2 -2833087 % S4 -9165868 % S6 -4313976 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 490da104dd00 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 5c802bdaba35 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | dc32c14877a1 | screen_failed | S2 -202 % S4 -653 % S6 -298 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | f27994d492e2 | screen_failed | S2 -430 % S4 -1399 % S6 -631 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 86f2bf544301 | screen_failed | S2 -3221127 % S4 -10421292 % S6 -4903008 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 4f54accb62c1 | screen_failed | S2 -5003 % S4 -16177 % S6 -7643 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | e192fca405df | screen_failed | S2 -190 % S4 -614 % S6 -280 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 5af715d1177f | screen_failed | S2 -6431141 % S4 -20806633 % S6 -9458069 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | e457700e2c49 | screen_failed | S2 -8843 % S4 -28574 % S6 -13093 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 7fcd1da8306c | screen_failed | S2 -8 % S4 -33 % S6 -25 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 5124646b6911 | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | a840e3f0f7aa | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 78c438dba4a7 | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 1babe0007eb6 | screen_failed | S2 -17840 % S4 -57721 % S6 -26628 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 1ca7306cf7c3 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | b1db02b8e72e | screen_failed | S2 -720 % S4 -2329 % S6 -1058 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 66ccc45b4644 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 54b434782196 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | c0a1bd1140a9 | screen_failed | S2 -2646 % S4 -8068 % S6 -4180 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 7a4a48712c7f | screen_failed | S2 -207 % S4 -669 % S6 -298 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | f540278eccd5 | screen_failed | S2 -207865 % S4 -672504 % S6 -305684 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 86d6275c0214 | screen_failed | S2 -1141993 % S4 -3694677 % S6 -2094819 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 5b77e4958455 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | ead033ff0da8 | screen_failed | S2 -197 % S4 -637 % S6 -289 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 160151aaf1fa | screen_failed | S2 -6064107 % S4 -19619170 % S6 -8917815 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | aa0459180241 | screen_failed | S2 -389 % S4 -1263 % S6 -575 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 7edee9d291d0 | screen_failed | S2 -1498409 % S4 -4847794 % S6 -2468818 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 092a85596158 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 7a9b81e764c7 | screen_failed | S2 -6459069 % S4 -20896989 % S6 -9498632 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | e32a2e3d7980 | screen_failed | S2 -254 % S4 -806 % S6 -782 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 8b0eff0cd25d | screen_failed | S2 -3057936 % S4 -9893321 % S6 -4996918 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | a3569b88a524 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 22955c67511b | screen_failed | S2 -202 % S4 -639 % S6 -327 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 8f2506875cd4 | screen_failed | S2 -2967067 % S4 -9599334 % S6 -4876032 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 23126d89eebd | screen_failed | S2 -192 % S4 -622 % S6 -300 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | f1c52f1a2188 | screen_failed | S2 -622 % S4 -2025 % S6 -933 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | ee4d5d258178 | screen_failed | S2 -22609 % S4 -73146 % S6 -33248 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | b3adb85d1e87 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | f54ff674cc5d | screen_failed | S2 -16182 % S4 -52354 % S6 -27682 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 75f9969cf9a7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | abbcfa109fe3 | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | a430c51a5a3c | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 246d6a21f2e4 | screen_failed | S2 -44 % S4 -126 % S6 -63 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | e361e5664473 | screen_failed | S2 -192 % S4 -624 % S6 -283 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | ac49ca13feef | screen_failed | S2 -182 % S4 -601 % S6 -268 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | a197f80b8069 | screen_failed | S2 -663352 % S4 -2144951 % S6 -976264 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 41a8e54704ea | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | b332ad20104b | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 584dafadc133 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | f7788a430375 | screen_failed | S2 -776 % S4 -2509 % S6 -1346 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 438c56799622 | screen_failed | S2 -2622281 % S4 -8483850 % S6 -3993879 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 220ed6e0f9b6 | screen_failed |  | - | - | - | sim_failed |
| 30 | 1 | uct-088 | new_topology | 4312322b747c | screen_failed | S2 -49810 % S4 -161149 % S6 -73254 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 9f95d981bcea | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | f7785c3ce466 | screen_failed | S2 -1376827 % S4 -4454439 % S6 -2024746 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 799d563bd121 | screen_failed | S2 -190 % S4 -616 % S6 -297 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | b7b658dd64d0 | screen_failed | S2 -4235 % S4 -13703 % S6 -7105 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | cf80858717ce | screen_failed | S2 -2786748 % S4 -9015951 % S6 -4296605 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 3cae18d2fdae | screen_failed | S2 -3216911 % S4 -10407652 % S6 -4896494 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 0381cb9b658f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 3507d79380e1 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | b8773c391fc8 | screen_failed |  | - | - | - | sim_failed |
| 33 | 2 | uct-098 | new_topology | b77433df3ea6 | screen_failed | S2 -7516 % S4 -24317 % S6 -11563 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | a2acb83ab1ea | screen_failed | S2 -616 % S4 -1990 % S6 -926 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | edf1c2afc87e | screen_failed | S2 -6692687 % S4 -21652810 % S6 -9842186 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 1a1cc1f36c34 | screen_failed | S2 -37 % S4 -118 % S6 -53 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 60bab4cc21fd | screen_failed | S2 -3163653 % S4 -10235347 % S6 -4652470 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 2a9ab8158a31 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 179d69ca0b45 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 5ce2d438bcc0 | screen_failed | S2 -10341 % S4 -33453 % S6 -15670 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | f3fa98e0c63c | screen_failed | S2 -177 % S4 -600 % S6 -164 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 5d724711f557 | screen_failed | S2 -844 % S4 -1492 % S6 -1197 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 7bff9002c3f3 | screen_failed | S2 -6632362 % S4 -21457674 % S6 -9753474 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 41e3d149dff4 | screen_failed | S2 -441 % S4 -1426 % S6 -661 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | e2c0c3b1d796 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 81cbd24e962f | screen_failed | S2 -180864 % S4 -585143 % S6 -320616 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | daf5808d4eee | screen_failed | S2 -367 % S4 -1189 % S6 -540 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 4dcc0e868106 | screen_failed | S2 -1070317 % S4 -3462791 % S6 -1573996 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 1b6fff0b2b4b | screen_failed | S2 -243 % S4 -777 % S6 -754 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | a10bbcb233d9 | screen_failed | S2 -373974 % S4 -1209916 % S6 -549962 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | e22bc8d4d52a | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | a6ae4aa18d78 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 1c24f27c0835 | screen_failed | S2 -190 % S4 -616 % S6 -297 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 5dbbda99b587 | screen_failed | S2 -6293670 % S4 -20361873 % S6 -9255397 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 4bc782119b9a | screen_failed | S2 -10437 % S4 -34500 % S6 -16360 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | b7f0130f2049 | screen_failed | S2 -10 % S4 -50 % S6 -41 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | dbd05c367bf4 | screen_failed | S2 -64 % S4 -185 % S6 -503 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 75d9d1093a1f | screen_failed | S2 -22 % S4 -82 % S6 -56 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | fd839ed59f6a | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 8b4d595f5bcc | screen_failed | S2 -6270036 % S4 -20285411 % S6 -9220641 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 819758704955 | screen_failed | S2 -3596 % S4 -11634 % S6 -5546 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 66e4d45b103f | screen_failed | S2 -18 % S4 -61 % S6 -38 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 414d97d858dd | screen_failed | S2 -192 % S4 -623 % S6 -283 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 40aff2e596a8 | screen_failed | S2 -5106619 % S4 -16521413 % S6 -7509733 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 23ab03d223d5 | screen_failed | S2 -5396132 % S4 -17458074 % S6 -7935488 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 592e9a6617da | screen_failed | S2 -17068 % S4 -53384 % S6 -24635 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 5ae397f8aa48 | screen_failed | S2 -1555977 % S4 -5034044 % S6 -2288220 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 15b43f5c8e07 | screen_failed | S2 -2477388 % S4 -8015078 % S6 -3773915 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | f46d1e82e717 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | eb6d4c96bf49 | screen_failed | S2 -1107498 % S4 -3583083 % S6 -2001287 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 15e3e9e8c4a8 | screen_failed | S2 -210 % S4 -680 % S6 -701 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 2f1e1c02b203 | screen_failed | S2 -2012 % S4 -6439 % S6 -3460 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | c16483987668 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 02a1bc62ab46 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 648baa6def16 | screen_failed | S2 8 % S4 -341 % S6 60 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 4d1a3ec04f98 | screen_failed | S2 -21 % S4 -66 % S6 -422 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 824bbd72427f | screen_failed | S2 -2183 % S4 -7063 % S6 -3210 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 3a694aa9a660 | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 164ce139b5ba | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 7cd34a2f03a7 | screen_failed | S2 -6661824 % S4 -21552959 % S6 -9796799 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 43a0ec84e665 | screen_failed | S2 -6654820 % S4 -21530299 % S6 -9786500 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 36781ddb5dab | screen_failed | S2 -5253980 % S4 -16998169 % S6 -7726441 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | e323b4d4f396 | screen_failed | S2 -4646379 % S4 -15032403 % S6 -6832911 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | f0e0011514eb | screen_failed | S2 -6386493 % S4 -20662183 % S6 -9391901 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | d518b7b00640 | screen_failed | S2 -5241947 % S4 -16959435 % S6 -7708763 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | d26c5a430891 | screen_failed | S2 -6598290 % S4 -21347409 % S6 -9703368 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 6d1de53bc309 | screen_failed | S2 -34 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | db2a5acc69bb | screen_failed | S2 -4473685 % S4 -14473688 % S6 -6578949 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 26171839f4ac | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 17d80457faae | screen_failed | S2 -224 % S4 -776 % S6 -364 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 522e338b806f | screen_failed | S2 -222 % S4 -718 % S6 -326 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 870325a203bd | screen_failed | S2 -1046 % S4 -3385 % S6 -1538 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | d185acbd6945 | screen_failed | S2 -190 % S4 -613 % S6 -280 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 43a212357bf5 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | adc80d399544 | screen_failed | S2 -190 % S4 -616 % S6 -281 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | c4dac1818c2f | screen_failed | S2 -1634 % S4 -5286 % S6 -2403 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 0e450032369b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 462eb334dc1b | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 43e0be7aed45 | screen_failed | S2 -4719492 % S4 -15268945 % S6 -6940429 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 209b001b7059 | screen_failed | S2 -4473688 % S4 -14473697 % S6 -6578953 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 52bc1bfadc94 | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 0a36ae093690 | screen_failed | S2 -3196725 % S4 -10342344 % S6 -4701075 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 6f8bbac78577 | screen_failed | S2 -1 % S4 -3 % S6 -12 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 97cb12a3322d | screen_failed | S2 -15563 % S4 -49899 % S6 -25512 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 735561e37adb | screen_failed |  | - | - | - | sim_failed |
| 57 | 3 | uct-171 | new_topology | de358caf4ce2 | screen_failed | S2 -2 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | be7e7bdfc7cc | screen_failed | S2 -26 % S4 -83 % S6 -38 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 3f2412f721bf | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 3dc458c25368 | screen_failed | S2 -5365631 % S4 -17359397 % S6 -7890635 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 0bb85f7d340a | screen_failed | S2 -1188889 % S4 -3846401 % S6 -1748366 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | e1a90548e8c1 | screen_failed | S2 -5191656 % S4 -16796534 % S6 -7634788 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | fd9ac5542f37 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | eb801b8a454c | screen_failed | S2 -4423321 % S4 -14310743 % S6 -6504883 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 875d17f1e98d | screen_failed | S2 -33 % S4 -108 % S6 -47 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 8bfaa6bd8abd | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 2549429d8a56 | screen_failed | S2 -32 % S4 -103 % S6 -49 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | d08b18fbe7ba | screen_failed |  | - | - | - | sim_failed |
| 61 | 3 | uct-183 | new_topology | 9197b6c41f87 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | c7f012233522 | screen_failed | S2 -6428387 % S4 -20797723 % S6 -9453511 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 40d73dd687f9 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 7efb2fbe43c6 | screen_failed |  | - | - | - | sim_failed |
| 63 | 1 | uct-187 | new_topology | da7a003b17d5 | screen_failed | S2 -551 % S4 -1783 % S6 -826 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 383e391866e4 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | ad7b0cce4997 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 3bfe13a05b80 | screen_failed | S2 -699118 % S4 -2261852 % S6 -1028115 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 560450356ac2 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | d2c762b12e43 | screen_failed | S2 -5202903 % S4 -16832921 % S6 -7651328 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 3a3b145936aa | screen_failed | S2 -193 % S4 -624 % S6 -301 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 7520c47444a9 | screen_failed | S2 -3723 % S4 -12045 % S6 -5475 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 883fd3635fa2 | screen_failed | S2 -209 % S4 -676 % S6 -702 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 6af21d86f8c5 | screen_failed |  | - | - | - | sim_failed |
| 66 | 2 | uct-197 | new_topology | 4f3626cedd98 | screen_failed |  | - | - | - | sim_failed |
| 66 | 3 | uct-198 | new_topology | cd7637325b10 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | c810821de862 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | ca64f867d2c4 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 8398ea98f078 | screen_failed | S2 -193 % S4 -623 % S6 -294 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 177cb0841999 | screen_failed | S2 -4057951 % S4 -13128664 % S6 -6251145 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 9a0628cc021b | screen_failed | S2 -191 % S4 -618 % S6 -298 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | 0a25e2d70a12 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | ab1cd291b7ff | screen_failed | S2 -850769 % S4 -2752487 % S6 -1251131 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 630464f9d9e5 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | bb40ef32a446 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 1dd927214cfe | screen_failed | S2 -190 % S4 -613 % S6 -280 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 2039c1ecace3 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 4e7c79d94856 | screen_failed | S2 -208 % S4 -673 % S6 -698 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 77cfae6fd20b | screen_failed | S2 -4948 % S4 -16010 % S6 -7278 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | b682edd1905d | screen_failed | S2 -39 % S4 -111 % S6 -56 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 12e76d9080af | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 02f48175fd1c | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 4cda0d39267f | screen_failed | S2 -6623044 % S4 -21427496 % S6 -9739771 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | cfb74c237bec | screen_failed | S2 -4290239 % S4 -13880185 % S6 -6309175 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 093cb6887d74 | screen_failed | S2 -3865 % S4 -12503 % S6 -5695 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 4b8b9ec39c10 | screen_failed | S2 -919 % S4 -2971 % S6 -1396 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 0618ee48b02d | screen_failed | S2 -6624004 % S4 -21430602 % S6 -9741183 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 7527e9a87c19 | screen_failed | S2 -2245807 % S4 -7265845 % S6 -3705381 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | b73b18240166 | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | d5abb8730bfc | screen_failed | S2 -4071125 % S4 -13171255 % S6 -6271386 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | ac95ed8e5cde | screen_failed | S2 -369714 % S4 -1196132 % S6 -543696 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 4ff5eb007bed | screen_failed | S2 -283 % S4 -923 % S6 -416 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 339c1460ea6b | screen_failed | S2 -209 % S4 -677 % S6 -699 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 73dd8696d846 | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 4747ab6e407c | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | cbbf74ce20d3 | screen_failed | S2 -5312 % S4 -17175 % S6 -8312 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 01aacf7e751c | screen_failed | S2 -501 % S4 -1619 % S6 -741 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 53bc4e175ddc | screen_failed | S2 -190 % S4 -613 % S6 -293 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | 4e652f9a97dc | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | ba302388d738 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | 3ebcfb27c6fb | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | 6652b0ddfedd | screen_failed | S2 -189 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | 0bc859418a6e | screen_failed | S2 -3460 % S4 -10140 % S6 -5703 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | d3433ad9f3a4 | screen_failed | S2 -9373 % S4 -28910 % S6 -14788 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | 6f5d4aeb91fa | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | be5dc7858d10 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | b3d17fdcffe5 | screen_failed |  | - | - | - | sim_failed |
| 80 | 3 | uct-240 | new_topology | 623500e65141 | screen_failed | S2 -416 % S4 -1345 % S6 -611 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | 7d0f0b24818a | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | 912a976d61c1 | screen_failed | S2 -328 % S4 -1059 % S6 -499 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | 97eabd713261 | screen_failed | S2 -6504890 % S4 -21045232 % S6 -9566014 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | 66c8f0860484 | screen_failed | S2 -179 % S4 -597 % S6 -235 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 0ad654be7f0a | screen_failed | S2 -4473684 % S4 -14473684 % S6 -6578947 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | 4375431f3256 | screen_failed | S2 -310 % S4 -1004 % S6 -865 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | 984d56828253 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | e94253b45f42 | screen_failed | S2 -1044 % S4 -3378 % S6 -1928 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | 1f8c1008940b | screen_failed | S2 -3152 % S4 -10195 % S6 -4635 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | 751001350cd9 | screen_failed | S2 -165986 % S4 -537015 % S6 -244114 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | 00a7e1b77126 | screen_failed | S2 -1336 % S4 -4314 % S6 -1975 % | - | - | - | underpower |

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
| wall time | 3504 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21559 s |
| simulation wall time | 3502 s |
| screening simulations | 2997 |
| screening wall time | 3334 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 251 / 0 / 0 |
| structures / passed the screen | 251 / 0 |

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
