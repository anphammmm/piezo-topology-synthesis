# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/sa/seed4`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | 6a981fb6cee4 | screen_failed | S2 -210 % S4 -679 % S6 -718 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 5f7b4158fd68 | screen_failed | S2 -4473749 % S4 -14473893 % S6 -6579042 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | c4f74146b6a9 | screen_failed | S2 -4267404 % S4 -13806334 % S6 -6275607 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | c45df2061f1d | screen_failed | S2 -317 % S4 -1027 % S6 -876 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 9e30dc3e72d3 | screen_failed | S2 -210 % S4 -679 % S6 -718 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 41d4d6feebeb | screen_failed | S2 -5221868 % S4 -16894149 % S6 -7908296 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 486d0a640ba2 | screen_failed | S2 -210 % S4 -679 % S6 -718 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 51a68e659448 | screen_failed | S2 -210 % S4 -679 % S6 -718 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | e14a8716b329 | screen_failed | S2 -210 % S4 -679 % S6 -718 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | f769c4f15db9 | screen_failed | S2 -211 % S4 -682 % S6 -719 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 144bf1648af1 | screen_failed | S2 -210 % S4 -679 % S6 -718 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | c0e959476010 | screen_failed | S2 -210 % S4 -679 % S6 -718 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 862c273366f5 | screen_failed | S2 -210 % S4 -679 % S6 -718 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | c1106deb065a | screen_failed | S2 -21 % S4 -68 % S6 -440 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 4212374aea10 | screen_failed | S2 -3943631 % S4 -12758807 % S6 -6075463 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 2b86c0a24c3b | screen_failed | S2 -22 % S4 -71 % S6 -459 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 1018aafbd4f7 | screen_failed | S2 -22 % S4 -70 % S6 -441 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 5b948bf9631f | screen_failed | S2 -21 % S4 -68 % S6 -440 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 9c1eee5541fd | screen_failed | S2 -21 % S4 -68 % S6 -440 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 850fa5456454 | screen_failed | S2 -21 % S4 -68 % S6 -440 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 569acedd9059 | screen_failed | S2 -210 % S4 -679 % S6 -718 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 1b823a99de27 | screen_failed | S2 -438366 % S4 -1418241 % S6 -678866 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 540a5c5d7281 | screen_failed | S2 -22 % S4 -70 % S6 -441 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 359d7d61761e | screen_failed | S2 -22 % S4 -70 % S6 -441 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 45fcc0c6a5a7 | screen_failed | S2 -22 % S4 -70 % S6 -441 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 3e3649c45fb6 | screen_failed | S2 -22 % S4 -70 % S6 -441 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | f09be2b57de6 | screen_failed | S2 -298827 % S4 -966794 % S6 -463240 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | dfd8ccf76c71 | screen_failed | S2 -22 % S4 -70 % S6 -441 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | daea65c76acf | screen_failed | S2 -22 % S4 -70 % S6 -441 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | f7821ed1e6c1 | screen_failed | S2 -3 % S4 -9 % S6 -22 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 9f83f6889cf1 | screen_failed | S2 -3 % S4 -9 % S6 -22 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 5792bb05f07a | screen_failed | S2 -4 % S4 -12 % S6 -23 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 0fbbb896efe3 | screen_failed | S2 -4 % S4 -12 % S6 -23 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | c6102d8dc698 | screen_failed | S2 -199801 % S4 -646413 % S6 -309720 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | b90cb8981e4d | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | eb3768a547f5 | screen_failed | S2 -3 % S4 -9 % S6 -22 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 5b050c211ba4 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | cb368b38c42e | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | e38e02f4ecd0 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | aef9dc5fcdc9 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 3a54c974753d | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | ca4373112f8b | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | b76b2998c18a | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 2b0b5569311b | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 394ae160d13b | screen_failed | S2 -307486 % S4 -994807 % S6 -470989 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 3688a237b1e4 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | aa9540351898 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 8e2447249e3d | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | f180e31f6e1d | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | a66d7469be46 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 219c3b738efc | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 165acef23e0c | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 9233a8f2fa43 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | c167e9a98754 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 81f187e3a5d7 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | c3d745e89369 | screen_failed | S2 -2 % S4 -8 % S6 -19 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 448283662961 | screen_failed | S2 -28 % S4 -84 % S6 -38 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 0b30304eb5d0 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 8414713c8f32 | screen_failed | S2 -2786747 % S4 -9015949 % S6 -4296604 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 58a8b23ccb5f | screen_failed | S2 -229 % S4 -735 % S6 -336 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 1a689f9e1cf7 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 77a637c639dc | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 4eb6481c9807 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | d07d752e455d | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 1b803e2baba6 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 13abd58830bb | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 6750a813b981 | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 58a1cfde9bb4 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 2499e888b155 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 8949624fb9b1 | screen_failed | S2 -2 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 687d9544d5c5 | screen_failed | S2 -2 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 06de864f4fa2 | screen_failed | S2 -0 % S4 -1 % S6 -8 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 684e4ddf4666 | screen_failed | S2 -2 % S4 -6 % S6 -5 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 4a61668f06b0 | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | a3fba8c69ea8 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | d199cc32aa05 | screen_failed | S2 -6629785 % S4 -21449306 % S6 -9749684 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 78a5161e04d1 | screen_failed | S2 -2 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | aa6e90616b31 | screen_failed | S2 -5 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 034bb0bee07f | screen_failed | S2 -2 % S4 -6 % S6 -5 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | df77a621713e | screen_failed | S2 -2 % S4 -6 % S6 -5 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 4beb322ff009 | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 8297aac6db9b | screen_failed | S2 -2 % S4 -7 % S6 -5 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | f4c5617d2ad3 | screen_failed | S2 -1 % S4 -4 % S6 -20 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 457606ac2964 | screen_failed | S2 -6575646 % S4 -21274149 % S6 -9670068 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 8389a4d618d9 | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 6e87cdef8c92 | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | b24deb686bbb | screen_failed | S2 -2 % S4 -7 % S6 -5 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 581540f5cc01 | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 5d884e9cb7d7 | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | c40b7bb6ffc2 | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 4ddf35f076cf | screen_failed | S2 -223 % S4 -819 % S6 -314 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 70d982c1274b | screen_failed | S2 4 % S4 8 % S6 68 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 1102fa54aa37 | screen_failed | S2 -19 % S4 -64 % S6 -422 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 4ca80ab6b539 | screen_failed | S2 26 % S4 43 % S6 37 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | e2551a1fc53f | screen_failed | S2 -556229 % S4 -1799567 % S6 -1102135 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | c4f2036b4649 | screen_failed | S2 5 % S4 10 % S6 147 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 21a307d69bdd | screen_failed | S2 28 % S4 47 % S6 40 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | c3a30a750314 | screen_failed | S2 26 % S4 43 % S6 37 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | bd0491a0e696 | screen_failed | S2 20 % S4 42 % S6 18 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 5be9ede0e2dd | screen_failed | S2 -3 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 2d719a9951ba | screen_failed | S2 24 % S4 34 % S6 39 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | afb4f1374a3a | screen_failed | S2 12 % S4 1 % S6 -4 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 7e78f5caab18 | screen_failed | S2 -188 % S4 -615 % S6 -277 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 4a754c6b731d | screen_failed | S2 21 % S4 30 % S6 34 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 03b561dcdc6d | screen_failed | S2 22 % S4 28 % S6 37 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 2307da53bca7 | screen_failed | S2 21 % S4 28 % S6 33 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 48236033806c | screen_failed | S2 -1 % S4 -36 % S6 4 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | e34e029e2738 | screen_failed | S2 -3 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 3a93812cb8de | screen_failed | S2 23 % S4 34 % S6 37 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | ac3399069f82 | screen_failed | S2 21 % S4 28 % S6 33 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | cf1b14c088d5 | screen_failed | S2 23 % S4 32 % S6 34 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | eb1ca96dc7b1 | screen_failed | S2 -4 % S4 -13 % S6 -5 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 26b6232bb5f2 | screen_failed | S2 20 % S4 26 % S6 32 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 8993c73f1dc0 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 00746511dd89 | screen_failed | S2 18 % S4 21 % S6 22 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 972aa57f3dc1 | screen_failed | S2 22 % S4 26 % S6 36 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | a9916ed09615 | screen_failed | S2 23 % S4 34 % S6 37 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | ba92b7f1b0f3 | screen_failed | S2 4 % S4 6 % S6 6 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | b1b0c4940f39 | screen_failed | S2 10 % S4 10 % S6 15 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 41056778a0ea | screen_failed | S2 21 % S4 29 % S6 33 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 3416caed184f | screen_failed | S2 26 % S4 36 % S6 39 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 215919a22e98 | screen_failed | S2 20 % S4 26 % S6 33 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 07b6c337d85e | screen_failed | S2 19 % S4 22 % S6 31 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 1ec95a953f12 | screen_failed | S2 22 % S4 29 % S6 33 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 524b443de6a0 | screen_failed | S2 23 % S4 32 % S6 35 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | dd30caac0184 | screen_failed | S2 21 % S4 31 % S6 34 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 2ee0e38e2be0 | screen_failed | S2 23 % S4 33 % S6 38 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 57e740089c08 | screen_failed | S2 23 % S4 32 % S6 34 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | ee1056c47bac | screen_failed | S2 -191 % S4 -621 % S6 -281 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 9609532610e0 | screen_failed | S2 21 % S4 29 % S6 32 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | c2d96c3efb2e | screen_failed | S2 5 % S4 9 % S6 7 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | fdfd433c913e | screen_failed | S2 -169 % S4 -584 % S6 -245 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 9a3af0d1b9c6 | screen_failed | S2 26 % S4 37 % S6 39 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 2bda69da29cf | screen_failed | S2 21 % S4 29 % S6 32 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 549b4df32f77 | screen_failed | S2 21 % S4 27 % S6 32 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 5f9601f4f86e | screen_failed | S2 9 % S4 16 % S6 15 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 0c1965101576 | screen_failed | S2 -5 % S4 -15 % S6 -7 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | c1acf143da18 | screen_failed | S2 23 % S4 34 % S6 35 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 3a2a41978e2d | screen_failed | S2 24 % S4 36 % S6 37 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 4223ed6cd192 | screen_failed | S2 -3 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | b9b4b5cef1fe | screen_failed | S2 -2 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 53472b1c178f | screen_failed | S2 19 % S4 21 % S6 34 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 7e3138bd315c | screen_failed | S2 -5 % S4 -15 % S6 -6 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 55f8e1db160a | screen_failed | S2 5 % S4 9 % S6 7 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 0564ca334a84 | screen_failed | S2 17 % S4 19 % S6 33 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | f657560840a1 | screen_failed | S2 22 % S4 35 % S6 32 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 97c82f5ccb20 | screen_failed | S2 18 % S4 19 % S6 27 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 5150c685bc77 | screen_failed | S2 14 % S4 33 % S6 34 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 617d37869fa5 | screen_failed | S2 21 % S4 33 % S6 35 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | cdd52c88627d | screen_failed | S2 6 % S4 0 % S6 33 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 57447f25cee0 | screen_failed | S2 16 % S4 28 % S6 27 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | c0272625abbf | screen_failed | S2 -3 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | e09dd14cd4ac | screen_failed | S2 24 % S4 35 % S6 36 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | d2bf2298c2c0 | screen_failed | S2 23 % S4 35 % S6 36 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 0f7c28ffb0db | screen_failed | S2 -3 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 4f88f7612b9b | screen_failed | S2 2 % S4 2 % S6 37 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 8af86152c8bc | screen_failed | S2 24 % S4 38 % S6 35 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 82e8ca1a7d3a | screen_failed | S2 21 % S4 27 % S6 38 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 827dea25412b | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | dece4cdf4adf | screen_failed | S2 17 % S4 16 % S6 33 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 3ae317aebf36 | screen_failed | S2 -3 % S4 -12 % S6 -5 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | fc3205d9d751 | screen_failed | S2 14 % S4 25 % S6 29 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 60add67c9533 | screen_failed | S2 2 % S4 3 % S6 28 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 1cc8fb2568ae | screen_failed | S2 -3 % S4 -10 % S6 -3 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | db3dfdeb17b4 | screen_failed | S2 8 % S4 14 % S6 25 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 7b840d45c68a | screen_failed | S2 19 % S4 20 % S6 36 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | e73e78361472 | screen_failed | S2 16 % S4 16 % S6 28 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 3937505062c0 | screen_failed | S2 6 % S4 9 % S6 31 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 984168b10dd8 | screen_failed | S2 17 % S4 15 % S6 38 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | 81bf999b52dd | screen_failed | S2 4 % S4 7 % S6 39 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 943fd9e1c043 | screen_failed | S2 18 % S4 16 % S6 37 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 53d87916ea3a | screen_failed | S2 10 % S4 15 % S6 28 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | 899722bc35e4 | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | ca0aae4055e0 | screen_failed | S2 20 % S4 21 % S6 39 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 5991eafd7cbb | screen_failed | S2 17 % S4 13 % S6 38 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 7d5c3fd6be6e | screen_failed | S2 0 % S4 3 % S6 18 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | 4b9216291aac | screen_failed | S2 2 % S4 2 % S6 2 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | 35051df330aa | screen_failed | S2 18 % S4 17 % S6 37 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | c61bdc4883a6 | screen_failed | S2 13 % S4 22 % S6 30 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 8482453a311e | screen_failed | S2 -2 % S4 -2 % S6 37 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 30f6abc7ad9e | screen_failed | S2 20 % S4 21 % S6 40 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | cdb380e1e6f0 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | d22175663ecb | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | 228cca43a560 | screen_failed | S2 -82 % S4 -120 % S6 -101 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | e04e596bfd42 | screen_failed | S2 20 % S4 21 % S6 39 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | d9fe0e0cb53d | screen_failed | S2 3 % S4 1 % S6 22 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | 323182a9f096 | screen_failed | S2 20 % S4 21 % S6 39 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | b4cd0d837c28 | screen_failed | S2 -2 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | fb93fdd8d8db | screen_failed | S2 0 % S4 0 % S6 33 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | 65471a80927a | screen_failed | S2 22 % S4 27 % S6 40 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | 5dc380f5f856 | screen_failed | S2 1 % S4 3 % S6 19 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 01df4cda2114 | screen_failed | S2 24 % S4 30 % S6 45 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | 28385f80e249 | screen_failed | S2 22 % S4 27 % S6 39 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | b6abbda578e7 | screen_failed | S2 3 % S4 4 % S6 23 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | be70caab4547 | screen_failed | S2 -1 % S4 -3 % S6 40 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | 411a8e68167e | screen_failed | S2 3 % S4 -1 % S6 34 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 45483a0fefc3 | screen_failed | S2 22 % S4 28 % S6 40 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | 5ceb371df226 | screen_failed | S2 22 % S4 27 % S6 40 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | 2b008d76db4c | screen_failed | S2 -2 % S4 -6 % S6 39 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | f77c37e265b7 | screen_failed | S2 20 % S4 24 % S6 36 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | 922c066d4200 | screen_failed | S2 23 % S4 30 % S6 43 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | c46c0a2c0a65 | screen_failed | S2 22 % S4 25 % S6 33 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | b97ac4822e60 | screen_failed | S2 30 % S4 54 % S6 51 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | 599526e6d5c7 | screen_failed | S2 22 % S4 28 % S6 40 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | be105f8c595b | screen_failed | S2 31 % S4 54 % S6 53 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | b0705e0813da | screen_failed | S2 -2 % S4 -7 % S6 17 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | cd3ceaa6a4b0 | screen_failed | S2 27 % S4 50 % S6 52 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | 50511e772ee2 | screen_failed | S2 30 % S4 55 % S6 44 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | 3e597b6ddeb5 | screen_failed | S2 -4 % S4 -15 % S6 -13 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | 5716bff26b6d | screen_failed | S2 29 % S4 53 % S6 51 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | a8c31e73639b | screen_failed | S2 27 % S4 46 % S6 45 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 745df0758db0 | screen_failed | S2 19 % S4 15 % S6 39 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | a57f5115c745 | screen_failed | S2 27 % S4 46 % S6 45 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | 49cdfcbee02c | screen_failed | S2 27 % S4 46 % S6 44 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | 5149d8924652 | screen_failed | S2 18 % S4 18 % S6 29 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | bdd2bd51d0ae | screen_failed | S2 15 % S4 30 % S6 23 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | 95709028c10d | screen_failed | S2 -2 % S4 -8 % S6 3 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | 97bdf359bab8 | screen_failed | S2 26 % S4 40 % S6 43 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | 25e666c665dc | screen_failed | S2 0 % S4 0 % S6 19 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | c0e871fdbfff | screen_failed | S2 28 % S4 36 % S6 53 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | 8bced1b9be77 | screen_failed | S2 28 % S4 48 % S6 46 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | b1a966e16654 | screen_failed | S2 23 % S4 17 % S6 53 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | 82192ac6f5fb | screen_failed | S2 22 % S4 35 % S6 43 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | c8753f7c5fbd | screen_failed | S2 13 % S4 23 % S6 25 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | e660ab055b39 | screen_failed | S2 30 % S4 56 % S6 33 % | - | - | - | underpower |
| 76 | 1 | sa-226 | new_topology | 9427df4e2f1b | screen_failed | S2 56 % S4 97 % S6 20 % | - | - | - | underpower |
| 76 | 2 | sa-227 | new_topology | 8d61efd0219a | screen_failed | S2 23 % S4 44 % S6 13 % | - | - | - | underpower |
| 76 | 3 | sa-228 | new_topology | c27cd02d99dc | screen_failed | S2 30 % S4 58 % S6 44 % | - | - | - | underpower |
| 77 | 1 | sa-229 | new_topology | 73ffc439a659 | screen_failed | S2 32 % S4 61 % S6 46 % | - | - | - | underpower |
| 77 | 2 | sa-230 | new_topology | 1a63828047ca | screen_failed | S2 30 % S4 58 % S6 43 % | - | - | - | underpower |
| 77 | 3 | sa-231 | new_topology | ba8511b8bb3c | screen_failed | S2 31 % S4 61 % S6 46 % | - | - | - | underpower |
| 78 | 1 | sa-232 | new_topology | aee0ad6c6ee6 | screen_failed | S2 32 % S4 61 % S6 48 % | - | - | - | underpower |
| 78 | 2 | sa-233 | new_topology | cd06433b0ca5 | screen_failed | S2 36 % S4 69 % S6 54 % | - | - | - | underpower |
| 78 | 3 | sa-234 | new_topology | 10b2357213c0 | screen_failed | S2 11 % S4 14 % S6 17 % | - | - | - | underpower |
| 79 | 1 | sa-235 | new_topology | 161d616a7ba3 | screen_failed | S2 30 % S4 58 % S6 44 % | - | - | - | underpower |
| 79 | 2 | sa-236 | new_topology | 73e7aff38862 | screen_failed | S2 21 % S4 37 % S6 20 % | - | - | - | underpower |
| 79 | 3 | sa-237 | new_topology | 2d7f6b08d558 | screen_failed | S2 31 % S4 62 % S6 47 % | - | - | - | underpower |
| 80 | 1 | sa-238 | new_topology | 37625cf812e5 | screen_failed | S2 30 % S4 56 % S6 43 % | - | - | - | underpower |
| 80 | 2 | sa-239 | new_topology | 3744df442441 | screen_failed | S2 32 % S4 60 % S6 46 % | - | - | - | underpower |
| 80 | 3 | sa-240 | new_topology | 5b0cb2f1b9f2 | screen_failed | S2 30 % S4 59 % S6 44 % | - | - | - | underpower |
| 81 | 1 | sa-241 | new_topology | 86795c56a043 | screen_failed | S2 31 % S4 57 % S6 43 % | - | - | - | underpower |
| 81 | 2 | sa-242 | new_topology | 35499711c3e0 | screen_failed | S2 4 % S4 10 % S6 1 % | - | - | - | underpower |
| 81 | 3 | sa-243 | new_topology | 0f3e181e0484 | screen_failed | S2 33 % S4 62 % S6 47 % | - | - | - | underpower |
| 82 | 1 | sa-244 | new_topology | 4755300df61e | screen_failed | S2 17 % S4 30 % S6 29 % | - | - | - | underpower |
| 82 | 2 | sa-245 | new_topology | 25009590d2b9 | screen_failed | S2 33 % S4 65 % S6 50 % | - | - | - | underpower |
| 82 | 3 | sa-246 | new_topology | 16944e785bd4 | screen_failed | S2 35 % S4 66 % S6 18 % | - | - | - | underpower |
| 83 | 1 | sa-247 | new_topology | 0068ce744ff5 | screen_failed | S2 34 % S4 66 % S6 51 % | - | - | - | underpower |
| 83 | 2 | sa-248 | new_topology | 91e1ad602755 | screen_failed | S2 15 % S4 27 % S6 16 % | - | - | - | underpower |
| 83 | 3 | sa-249 | new_topology | 4bbf66fce8a2 | screen_failed | S2 33 % S4 63 % S6 49 % | - | - | - | underpower |
| 84 | 1 | sa-250 | new_topology | 17def6ea369e | screen_failed | S2 -3 % S4 -12 % S6 -5 % | - | - | - | underpower |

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
| wall time | 2190 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 13323 s |
| simulation wall time | 2187 s |
| screening simulations | 3003 |
| screening wall time | 2027 s |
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
