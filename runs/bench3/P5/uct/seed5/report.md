# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/uct/seed5`. Stop reason: **sim_budget**. Selected design: **c0087** (uct-166).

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
| 1 | 1 | uct-001 | new_topology | c28f8349fa9c | screen_failed | S2 -73963 % S4 -493167 % S6 -170528 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | b7c7a143a25a | screen_failed | S2 -84481 % S4 -563204 % S6 -190841 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | d4823ad36888 | screen_failed | S2 -33 % S4 -218 % S6 -72 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 4a7eb48c4011 | screen_failed | S2 -95 % S4 -493 % S6 -194 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | b165770c52ff | screen_failed | S2 -16 % S4 -108 % S6 -36 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | fa0820dcca41 | screen_failed | S2 -15 % S4 -92 % S6 -33 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 550f369c7e64 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | df9ea4ab296f | screen_failed | S2 -27 % S4 -180 % S6 -59 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | cbb37ea42a54 | screen_failed | S2 -92471 % S4 -616470 % S6 -218837 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 14ed32f7745b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | c601a8a6351a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 3b504c2b4a7d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 918c23b150cf | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 9617aa3276b5 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 4f2382b97d1f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 7bc6bf767d3a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 1ba149283435 | screen_failed | S2 -47 % S4 -310 % S6 -115 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 6b8c15337a46 | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | fb54fd5b0964 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | d1dcc2deebaf | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 30c356aefdb5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 9aa48d48e624 | evaluated | S2 73 % S4 158 % S6 148 % | c0001 | 0/6 | 6.52 | underpower / overvoltage / ripple |
| 8 | 2 | uct-023 | new_topology | 95654ea20d47 | screen_failed | S2 -146348 % S4 -975656 % S6 -321966 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | cda9d8791363 | screen_failed | S2 -6 % S4 -43 % S6 -15 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 9ed35a6af04c | screen_failed | S2 -44 % S4 -280 % S6 -112 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 39da6ba06be7 | screen_failed | S2 -143226 % S4 -954839 % S6 -315097 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | b2a130b432d5 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 064f7ae98f79 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 48156cc8b6af | screen_failed | S2 -167 % S4 -1111 % S6 -379 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 5343e6bb534c | screen_failed | S2 -5552 % S4 -37006 % S6 -12511 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 9fee4b5ddd55 | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | ff0ed84f6269 | screen_failed | S2 -23 % S4 -151 % S6 -52 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 607469fa847f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | a6996335c193 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | c9ed6093912a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 92ec2662fd89 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | e0f6cc89a137 | screen_failed | S2 -12 % S6 -25 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | b94bb1c0de95 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 7841f1df05a7 | screen_failed |  | - | - | - | sim_failed |
| 14 | 1 | uct-040 | new_topology | 05c116f110b2 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 5aaa68972b6f | screen_failed | S2 -10632 % S4 -70878 % S6 -39087 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | a4a1e4dc35de | screen_failed | S2 -5 % S4 -31 % S6 -13 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 2fe6b466ffd8 | screen_failed | S2 -5 % S4 -31 % S6 -15 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 27e1da456f63 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 1ec8df37bb9f | screen_failed | S2 32 % S4 3 % S6 56 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 2f5bcb08b731 | screen_failed | S2 -24809 % S4 -165395 % S6 -67993 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 61993343c933 | screen_failed | S2 -361 % S4 -2405 % S6 -1002 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | d78a6ecf9aab | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 3438fad8b46b | screen_failed | S2 -34 % S4 -313 % S6 -93 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 3e031a2ebbd0 | screen_failed | S2 -47837 % S4 -318911 % S6 -105251 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 91a08f7ca073 | screen_failed | S2 -1394 % S4 -9165 % S6 -3203 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 9ebbe034d46f | screen_failed | S2 -5 % S4 -36 % S6 -23 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | df582ba1d076 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 980c948207a3 | screen_failed | S2 -4 % S4 -28 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 7ee21acbaf6b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 368905b3e9f6 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | a34b46d8785e | screen_failed | S2 -1652 % S4 -11014 % S6 -3635 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | dd5160946776 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 6093e237c509 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | a10006d3a2fa | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 657cf63e2878 | screen_failed | S2 -146842 % S4 -978944 % S6 -323052 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 8d335dd9ec33 | screen_failed | S2 -39622 % S4 -264149 % S6 -104822 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 78f68fc118e3 | screen_failed | S2 -82561 % S4 -550356 % S6 -190295 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | b1b4e806b5ed | screen_failed |  | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 8085d6f4c5e4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 5fcfafffb30d | screen_failed | S2 -144871 % S4 -965807 % S6 -318716 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | b22d6a837a1f | screen_failed | S2 -141112 % S4 -940749 % S6 -310447 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | f07066ff481b | screen_failed | S2 -136060 % S4 -907067 % S6 -299332 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | fdc3f70e32a3 | screen_failed | S2 -140307 % S4 -935380 % S6 -308676 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | f01f0fa4306b | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | e5239b1e6f3c | screen_failed | S2 -98684 % S4 -657895 % S6 -217105 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 3a6fc38beae9 | screen_failed | S2 -28 % S4 -143 % S6 -56 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 6939099ebed3 | screen_failed | S2 -5 % S4 -35 % S6 -12 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 3436cf9c5862 | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 9a2b08312a2b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | aca5ca35fa0c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 1b6f6cefc0fb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 4139a2adb105 | screen_failed | S2 -11 % S4 -69 % S6 -23 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 21b7efbd5dd2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | f73e60455a00 | screen_failed | S2 -182 % S4 -1215 % S6 -412 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 8fa01d2c863b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 650f0756c8f4 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | ee74431f6ec8 | screen_failed | S2 -10 % S4 -64 % S6 -21 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 111a1c745f9d | screen_failed | S2 -98684 % S4 -657895 % S6 -217105 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 9e3c163e1c87 | screen_failed | S2 -5 % S4 -31 % S6 -10 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | cfae762ef42d | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | b90794686acf | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 8805ab483716 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | fd7f3abe6875 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 83893bb93f31 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 75c87e3463db | screen_failed | S2 -16 % S4 -107 % S6 -37 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 464d4b152423 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 66f912130d3d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 754f577bf8e8 | screen_failed | S2 -58724 % S4 -391491 % S6 -129192 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 9a639afa9461 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 7693f8ca8891 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 2550c9e2bded | screen_failed | S2 -428 % S4 -2854 % S6 -942 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 9bd56769b115 | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | e1f1bc84d0e1 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | fd51c3aa9768 | screen_failed | S2 -71 % S4 -461 % S6 -180 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 811a5ab4cef6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | dc7226069a14 | screen_failed | S2 -29 % S4 -123 % S6 -51 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 313ea1e656a0 | screen_failed | S2 -123 % S4 -819 % S6 -270 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | b133862c77dc | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 045d0933e397 | screen_failed | S2 2 % S4 -28 % S6 -1 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 20e76c47b4e1 | screen_failed | S2 -10 % S4 -64 % S6 -21 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 013a022b003f | screen_failed | S2 -17 % S4 -113 % S6 -39 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | ed0f741764d2 | screen_failed | S2 -66 % S4 -438 % S6 -145 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 4618c7cb2a71 | screen_failed | S2 -3 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | de8be0a2032f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 4c3933a09b8c | screen_failed | S2 -240 % S4 -1599 % S6 -553 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | e228996b480c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 1d87b08f6c6c | screen_failed | S2 -36491 % S4 -243272 % S6 -80280 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | d15d62458c2c | screen_failed | S2 -146865 % S4 -979099 % S6 -323103 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | b4962fb6bd42 | screen_failed | S2 -146982 % S4 -979878 % S6 -323360 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 2ca9dc711438 | screen_failed | S2 -2 % S4 -26 % S6 -6 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 0d1ebdc350dc | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 1d41824391c9 | screen_failed | S2 -58 % S4 -387 % S6 -133 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | c32acbe5f91d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 5c61c9ac0ca3 | screen_failed | S2 -21995 % S4 -146635 % S6 -48389 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 6e8e3252883a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 96c1f4a62fdf | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 7bd9c6867e23 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 8cd694527878 | screen_failed | S2 -4 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 93976f4addaf | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 46e2d57753e3 | screen_failed | S2 -50 % S4 -332 % S6 -133 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 50f7ba758f17 | screen_failed | S2 -82861 % S4 -552409 % S6 -188683 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 4c79c94c5500 | screen_failed | S2 -1 % S4 -20 % S6 -3 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 02e5ad2ef103 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 5e0aa8df0183 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | d042e159c418 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 8c2f7cbb499d | screen_failed | S2 -10848 % S4 -72321 % S6 -23866 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | b2a77f4c89e1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 16a332ade35c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 3d5af0b23e73 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | e7b516306a6e | screen_failed | S2 -15 % S4 -158 % S6 -36 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | ce3790a9c335 | screen_failed | S2 -89 % S4 -594 % S6 -196 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 6247f4a43334 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | ac5059683d94 | screen_failed | S2 -5 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 4a1711acd793 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 8a1123ef7925 | screen_failed | S2 -106279 % S4 -708523 % S6 -240816 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 840f8e7161fb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 76a356fbe01f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | ba55bf7e9c76 | screen_failed | S2 -5 % S4 -35 % S6 -11 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 105adc9eff2a | screen_failed | S2 -21 % S4 -142 % S6 -46 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | ab494332a299 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | e575066da544 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 7eb34815d4a4 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 3dd8817ddf2d | screen_failed | S2 -4 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | d667c3194fce | screen_failed | S2 -26 % S4 -174 % S6 -57 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 05857ca9be44 | screen_failed | S2 -12272 % S4 -81811 % S6 -36376 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 6676704c50c7 | screen_failed | S2 -140164 % S4 -934430 % S6 -308362 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | d4fe6d1b8a2c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 677e560ca721 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 37825ab53a1b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 1238d4e243e1 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 50f4d579d4d6 | screen_failed | S2 -1 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 09859318c993 | screen_failed | S2 -7 % S4 -44 % S6 -14 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | f9900b075049 | screen_failed | S2 -119007 % S4 -793379 % S6 -269614 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | c9c827dc9f8d | screen_failed | S2 -129 % S4 -861 % S6 -284 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 80ead285a5d8 | screen_failed | S2 1 % S4 -1 % S6 -9 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 72da3d8581b0 | screen_failed | S2 -99 % S4 -662 % S6 -228 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | ed17557c144e | screen_failed |  | - | - | - | sim_failed |
| 55 | 2 | uct-164 | new_topology | 5083d117bb33 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 110e9c222149 | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 2a43a7aab069 | evaluated | S2 82 % S4 195 % S6 162 % | c0050 | 0/6 | 7.97 | underpower / overvoltage / ripple |
| 56 | 2 | uct-167 | new_topology | e59190b120d5 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 06a73ac6a5ed | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 198c9c4c1250 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 8efb2d76e92d | screen_failed | S2 -109697 % S4 -731253 % S6 -241341 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | f1e150342be0 | screen_failed | S2 -0 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | dad2175888bd | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | f1846186d8c4 | screen_failed | S2 -33 % S4 -222 % S6 -74 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | e2e423bcec18 | screen_failed | S2 -1 % S4 -9 % S6 -29 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 466bc58d8ae5 | screen_failed | S2 -6 % S4 -38 % S6 -14 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 2d4f522c7ff4 | screen_failed | S2 -103750 % S4 -691667 % S6 -228254 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | e2403750270d | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | c91cfe506550 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 36f1c96e0a70 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 87a70045111f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 35963e478c12 | screen_failed | S2 -144219 % S4 -961458 % S6 -317281 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 55f1ccce1b02 | screen_failed | S2 -60220 % S4 -401464 % S6 -137192 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 082e57c9566e | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | cb7347ce76e6 | screen_failed | S2 -126749 % S4 -844995 % S6 -278848 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 20e4182918e2 | screen_failed | S2 -319 % S4 -2126 % S6 -707 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 3b23ba080bb4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | d7173dd2fef0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 6da4df688523 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 4cd109fbae99 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | fa00f33d732d | screen_failed | S2 -5 % S4 -33 % S6 -12 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | e0504b953220 | screen_failed | S2 -34 % S4 -225 % S6 -74 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | c6ca990db89f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 562053a5deeb | screen_failed | S2 -71035 % S4 -473544 % S6 -161760 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 7f22f7cf97f2 | screen_failed | S2 -8 % S4 -54 % S6 -24 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | c4528bfe5f6b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 925982f110d4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 5917ca086873 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 6e4b2cd168af | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 98eb9b5d8790 | screen_failed | S2 -1 % S4 -7 % S6 -2 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | bd3ebb685578 | screen_failed | S2 -145627 % S4 -970846 % S6 -320379 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 8b111ff98d7e | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 277aa0e95fa1 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-022 | 48 | 6.52 | 7.96 | c0036 | 0/6 |
| c0050 | uct-166 | 48 | 7.97 | 7.97 | c0087 | 0/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0087**: uct-166 (origin size, topology 2a43a7aab069)

```
C1 C 0 pzp 4.16e-08
R1 R 0 n1 3.12e+03
D1 D n1 pzn DSI
D2 D pzn out DSCH
L1 L n1 pzp 0.01
S1 S 0 pzp ctrl=G1
G1 SYNC ton=0.000553s phase=0.188 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.78 | 4.47 | 4.66e+03 | 0.00711 | 19.1 | 24 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S2 | 1.29 | 3.5 | 3.58e+03 | 0.00723 | 23.8 | 30.6 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 5.34 | 11.6 | 1.21e+04 | 0.00638 | 21.7 | 28.6 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 1.2 | 3.01 | 3.44e+03 | 0.00785 | 3.01 | 4.66 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.83 | 4.6 | 4.86e+03 | 0.00887 | 14.3 | 18.2 | ok | **FAIL** | **FAIL** | ok | ok |
| S6 | 1.58 | 3.92 | 4.25e+03 | 0.00727 | 15.1 | 18.6 | **FAIL** | **FAIL** | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.28 | 3.26 | 3.52e+03 | 0.00762 | 7.21 | 9.84 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.86 | 4.8 | 4.92e+03 | 0.00579 | 31.9 | 39.2 | ok | **FAIL** | **FAIL** | ok | ok |
| H3 | 6.7 | 14.3 | 1.5e+04 | 0.00632 | 7.37 | 15.7 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.52 | 4 | 4.29e+03 | 0.00705 | 24.6 | 29.1 | **FAIL** | **FAIL** | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0087: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.78 | >= 1.8 | -0.01 |
| search | S1 | vout_max | 4.47 | <= 3.6 | -0.24 |
| search | S1 | ripple | 4.66 | <= 0.02 | -231.97 |
| search | S2 | vout_min | 1.29 | >= 1.8 | -0.28 |
| search | S2 | ripple | 3.58 | <= 0.02 | -178.25 |
| search | S3 | vout_max | 11.6 | <= 3.6 | -2.22 |
| search | S3 | ripple | 12.1 | <= 0.02 | -603.83 |
| search | S4 | vout_min | 1.2 | >= 1.8 | -0.33 |
| search | S4 | ripple | 3.44 | <= 0.02 | -171.20 |
| search | S5 | vout_max | 4.6 | <= 3.6 | -0.28 |
| search | S5 | ripple | 4.86 | <= 0.02 | -242.05 |
| search | S6 | vout_min | 1.58 | >= 1.8 | -0.12 |
| search | S6 | vout_max | 3.92 | <= 3.6 | -0.09 |
| search | S6 | ripple | 4.25 | <= 0.02 | -211.38 |
| heldout | H1 | vout_min | 1.28 | >= 1.8 | -0.29 |
| heldout | H1 | ripple | 3.52 | <= 0.02 | -174.89 |
| heldout | H2 | vout_max | 4.8 | <= 3.6 | -0.33 |
| heldout | H2 | ripple | 4.92 | <= 0.02 | -245.10 |
| heldout | H3 | vout_max | 14.3 | <= 3.6 | -2.97 |
| heldout | H3 | ripple | 15 | <= 0.02 | -750.22 |
| heldout | H4 | vout_min | 1.52 | >= 1.8 | -0.15 |
| heldout | H4 | vout_max | 4 | <= 3.6 | -0.11 |
| heldout | H4 | ripple | 4.29 | <= 0.02 | -213.57 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3516 s |
| model calls | 68 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22126 s |
| simulation wall time | 3514 s |
| screening simulations | 2409 |
| screening wall time | 2581 s |
| value sizing wall time | 740 s |
| designs proposed / invalid / duplicate | 202 / 0 / 0 |
| structures / passed the screen | 202 / 2 |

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
