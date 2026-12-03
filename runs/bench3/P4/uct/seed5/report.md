# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/uct/seed5`. Stop reason: **sim_budget**. Selected design: **c0069** (uct-182).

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
| 1 | 1 | uct-001 | new_topology | c28f8349fa9c | screen_failed | S2 -335348 % S4 -493167 % S6 -106961 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | b7c7a143a25a | screen_failed | S2 -382979 % S4 -563204 % S6 -117978 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | d4823ad36888 | screen_failed | S2 -148 % S4 -218 % S6 -44 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 4a7eb48c4011 | screen_failed | S2 -226 % S4 -309 % S6 -99 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | b165770c52ff | screen_failed | S2 -46 % S4 -68 % S6 -22 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | fa0820dcca41 | screen_failed | S2 -53 % S4 -77 % S6 -21 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 550f369c7e64 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | df9ea4ab296f | screen_failed | S2 -122 % S4 -180 % S6 -36 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | cbb37ea42a54 | screen_failed | S2 -419115 % S4 -616346 % S6 -139742 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 14ed32f7745b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | c601a8a6351a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 3b504c2b4a7d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 918c23b150cf | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 9617aa3276b5 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 4f2382b97d1f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 7bc6bf767d3a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 1ba149283435 | screen_failed | S2 -116 % S4 -170 % S6 -109 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 6b8c15337a46 | screen_failed | S2 -9 % S4 -11 % S6 -2 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | fb54fd5b0964 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | d1dcc2deebaf | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 30c356aefdb5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 9aa48d48e624 | evaluated | S2 158 % S4 185 % S6 104 % | c0001 | 0/6 | 6.66 | underpower / overvoltage / ripple |
| 8 | 2 | uct-023 | new_topology | 95654ea20d47 | screen_failed | S2 -663446 % S4 -975656 % S6 -195131 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | cda9d8791363 | screen_failed | S2 -24 % S4 -36 % S6 -10 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 9ed35a6af04c | screen_failed | S2 -115 % S4 -192 % S6 -63 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 39da6ba06be7 | screen_failed | S2 -649290 % S4 -954839 % S6 -190968 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | b2a130b432d5 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 064f7ae98f79 | screen_failed | S2 -19 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 48156cc8b6af | screen_failed | S2 -387 % S4 -570 % S6 -238 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 5343e6bb534c | screen_failed | S2 -19386 % S4 -28509 % S6 -7719 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 9fee4b5ddd55 | screen_failed | S2 -9 % S4 -11 % S6 -2 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | ff0ed84f6269 | screen_failed | S2 -61 % S4 -90 % S6 -32 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 607469fa847f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | a6996335c193 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | c9ed6093912a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 92ec2662fd89 | screen_failed | S2 -21 % S4 -31 % S6 -35 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | e0f6cc89a137 | screen_failed | S2 -37 % S4 -53 % S6 -16 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | b94bb1c0de95 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 7841f1df05a7 | screen_failed |  | - | - | - | sim_failed |
| 14 | 1 | uct-040 | new_topology | 05c116f110b2 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 5aaa68972b6f | screen_failed | S2 -46295 % S4 -68081 % S6 -31673 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | a4a1e4dc35de | screen_failed | S2 -21 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 2fe6b466ffd8 | screen_failed | S2 -20 % S4 -31 % S6 -8 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 27e1da456f63 | screen_failed | S2 -7 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 1ec8df37bb9f | screen_failed | S2 39 % S4 17 % S6 40 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 2f5bcb08b731 | screen_failed | S2 -112364 % S4 -165241 % S6 -47448 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 6082ee72feb4 | screen_failed | S2 -185 % S4 -272 % S6 -174 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | b1a63801c612 | screen_failed | S2 -25 % S4 -37 % S6 -10 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | dcba10b51ce4 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 1b65549fe7d0 | screen_failed | S2 -1 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | e432238b6097 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 924f9c556975 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | c2388e83dac7 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 327cca03c7db | screen_failed | S2 -91 % S4 -134 % S6 -50 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | dce09e5b3365 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | a003011d3c96 | screen_failed | S2 -168 % S4 -247 % S6 -93 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | dfbf6aced714 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | dcb04e050dc6 | screen_failed | S2 -24 % S4 -36 % S6 -9 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 5abeb61d387e | screen_failed | S2 -190520 % S4 -280176 % S6 -80732 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | f000f928a28d | screen_failed | S2 -657348 % S4 -966688 % S6 -193338 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | a183d193507d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 55623316cbe1 | screen_failed | S2 -20 % S4 -30 % S6 -8 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | dca6c70ef1ac | screen_failed | S2 -114182 % S4 -167916 % S6 -48232 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | b57e3bb37a20 | screen_failed | S2 -217920 % S4 -320471 % S6 -77750 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 9947f33f70e8 | screen_failed | S2 -4147 % S4 -6098 % S6 -2434 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | f2941cb0489b | screen_failed | S2 -1 % S4 -2 % S6 -8 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 0cc842e76fc0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 435c74a37882 | screen_failed | S2 -122 % S4 -178 % S6 -66 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 39d895e540f1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 6f753e2aba06 | screen_failed | S2 -5469 % S4 -8043 % S6 -1609 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 03b2a33fa1ab | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 9f7689d6ad48 | screen_failed | S2 -406940 % S4 -598441 % S6 -129720 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 9b2dc07fafe2 | screen_failed | S2 -21 % S4 -31 % S6 -10 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 1851d3326b62 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | fb61d048976b | screen_failed | S2 -130 % S4 -192 % S6 -121 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 963fa5b412f5 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 55e6c10474c9 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 0c8925c42b36 | screen_failed | S2 -30 % S4 -44 % S6 -9 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 42afd6cebd59 | screen_failed | S2 -80 % S4 -117 % S6 -42 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | a00a4d4965b4 | screen_failed | S2 -13 % S4 -16 % S6 -6 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | d8fa93e75c23 | screen_failed |  | - | - | - | sim_failed |
| 28 | 1 | uct-082 | new_topology | 7bbad06ca0da | screen_failed | S2 -20 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 29d8a6d3b5bd | screen_failed | S2 -36 % S4 -54 % S6 -16 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 7c7f8754179b | screen_failed |  | - | - | - | sim_failed |
| 29 | 1 | uct-085 | new_topology | e36db888c795 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | b5256af82f39 | screen_failed | S2 -69700 % S4 -102501 % S6 -20500 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | dee63894e687 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 774598cd499e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 9af516ef64ba | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 43b458a4747f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | cc7bb0ad8a3c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 4cadedca46fb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 7f4c1bacc224 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 08e911a27c9b | screen_failed | S2 -56 % S4 -82 % S6 -27 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 4f08868bc4b9 | screen_failed | S2 -19 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | fb3c3269d487 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 578f9b7abe12 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | c8ae9ce8a074 | screen_failed | S2 -63 % S4 -94 % S6 -33 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | dc83518dc13d | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 79f2164758de | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 672d1e041cf0 | screen_failed |  | - | - | - | sim_failed |
| 34 | 3 | uct-102 | new_topology | bc7fec91b59b | screen_failed | S2 -21 % S4 -31 % S6 -10 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 90fcda4dc18a | screen_failed | S2 -146 % S4 -227 % S6 -81 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 03a05f104ad9 | screen_failed | S2 -505036 % S4 -742700 % S6 -148545 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 6a95aac6e08b | screen_failed | S2 -21 % S4 -31 % S6 -13 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 63987288d055 | screen_failed | S2 -125978 % S4 -185262 % S6 -37052 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 4171498fac4c | screen_failed | S4 -28 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | dd131514754e | screen_failed | S2 -21 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | a9d3fe4e160c | screen_failed | S2 -444 % S4 -652 % S6 -255 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 04c61d83cfec | screen_failed | S2 -71 % S4 -106 % S6 -36 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 2b6f3187a05c | screen_failed | S2 -28367 % S4 -41716 % S6 -9145 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 14459e79ed72 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 6ba163b73704 | screen_failed | S2 -24 % S4 -37 % S6 -14 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 082f244fad2c | screen_failed | S2 -1 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 375e312b68b8 | screen_failed | S2 -193 % S4 -359 % S6 -109 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | e7576275c792 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | aaa82c1bc6dc | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 1c0b467526c0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 9fd664f1c1ea | screen_failed | S2 -134995 % S4 -198522 % S6 -39704 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | becdddc6c0b5 | screen_failed |  | - | - | - | sim_failed |
| 41 | 1 | uct-121 | new_topology | 945ee9001340 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 61ffea41c87c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | ba66bb610f37 | screen_failed |  | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 4deb0c6df768 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | df41f97262f6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 6f568246e176 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 007862d69fe6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | f8f5e366376a | screen_failed | S2 -223080 % S4 -328059 % S6 -69809 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | b58727a5acbf | screen_failed | S2 -646307 % S4 -950452 % S6 -190124 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 8af8e6695936 | screen_failed | S2 -638929 % S4 -939600 % S6 -187923 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 2f9435969bcd | screen_failed | S2 -1276 % S4 -1877 % S6 -781 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 4685452fbd5a | screen_failed | S2 -292815 % S4 -430611 % S6 -93457 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | fd1bdf8ed168 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 4d68973b13b0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 57287b65aaa8 | screen_failed | S2 -328193 % S4 -482635 % S6 -104704 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 5ed3dcb30d90 | screen_failed | S2 -625222 % S4 -919444 % S6 -183889 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | d8a66d38fe97 | screen_failed | S2 -2310 % S4 -3396 % S6 -683 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 44d78845d70f | screen_failed | S2 -217989 % S4 -320572 % S6 -77764 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 073d28703256 | screen_failed | S2 -23 % S4 -34 % S6 -7 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 12016d06d730 | screen_failed | S2 -396678 % S4 -583350 % S6 -126459 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | e28507efe7b3 | screen_failed | S2 -151 % S4 -219 % S6 -46 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 65372c7217e1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 616ad4ec2a42 | screen_failed | S2 -156636 % S4 -230348 % S6 -46070 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | a8370202e285 | screen_failed | S2 -2333 % S4 -3431 % S6 -1275 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | e834c242891e | screen_failed | S2 -232473 % S4 -341873 % S6 -72745 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | b403f70c2832 | screen_failed | S2 -626258 % S4 -920968 % S6 -184194 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | f1a5742d58b3 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | f01c4895b242 | screen_failed | S2 -212737 % S4 -312856 % S6 -66631 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | af9981d45b0b | screen_failed | S2 -338172 % S4 -497311 % S6 -99462 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | c19b575d968e | screen_failed | S2 -307349 % S4 -451983 % S6 -90397 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | f37a18afc617 | screen_failed | S2 -23 % S4 -34 % S6 -7 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | cb58fdd93be3 | screen_failed | S2 -47274 % S4 -69521 % S6 -16756 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 94376c3e6be1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 1fa364a7a052 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | c91fddb78153 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 2f6cf930c980 | screen_failed | S2 -21 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | cf03ae2b662d | screen_failed | S2 -20 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 0adfd0b73b59 | screen_failed | S2 -7799 % S4 -11470 % S6 -4588 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | b1da9f61fa84 | screen_failed | S2 -17 % S4 -26 % S6 -5 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | d01d9db6be33 | screen_failed | S2 -21 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 858a31662bd8 | screen_failed | S2 -114180 % S4 -167911 % S6 -48232 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 0c6ecdfd6a16 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 87d612cf1b89 | screen_failed | S2 -15658 % S4 -23027 % S6 -9205 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 6d209e25d2f7 | screen_failed | S2 -646657 % S4 -950966 % S6 -190193 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 87f8888d66ea | screen_failed | S2 -658830 % S4 -968867 % S6 -193781 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 91a9b5311fc3 | screen_failed | S2 -666303 % S4 -979857 % S6 -195971 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | f4b6c23ae0ce | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | ff91735b8277 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | e266f11cf906 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | d4b91b149009 | screen_failed | S2 -408126 % S4 -600185 % S6 -130095 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | abbfe02acdb2 | screen_failed | S2 -23 % S4 -33 % S6 -10 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | ed116ee51eb9 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 612021f37027 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 7aff114ab3a4 | screen_failed | S2 -1 % S4 -3 % S6 0 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 4decf6640d15 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 526d46f99905 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 1db35bee5a99 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | c2277f0bf2c2 | screen_failed | S2 -85 % S4 -125 % S6 -91 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 52d65951437f | screen_failed | S2 -2 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 1d414409bdf9 | screen_failed | S2 -403195 % S4 -592935 % S6 -118587 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 2e2708ae6943 | screen_failed | S2 64 % S4 43 % S6 4 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 530f75dd9161 | evaluated | S2 97 % S4 100 % S6 67 % | c0050 | 0/6 | 9.35 | underpower / overvoltage / ripple |
| 61 | 3 | uct-183 | new_topology | b1c6231d5ef8 | screen_failed | S2 -11 % S4 -14 % S6 -52 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | ca3ea872410e | screen_failed | S2 -440820 % S4 -648272 % S6 -129658 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 487d4aaa89e5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | f430f9302e94 | screen_failed | S2 -645703 % S4 -949564 % S6 -189912 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 69afaf37d103 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 95f4afc029da | screen_failed | S2 -129 % S4 -167 % S6 -109 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 8adb3978459b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | e243935d15b1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | db884269da78 | screen_failed | S2 -55624 % S4 -81800 % S6 -26510 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 825c86a7c5ba | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 2589c4a5316d | screen_failed | S2 -53 % S4 -78 % S6 -22 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | b2b878c14ab8 | screen_failed | S2 -21 % S4 -31 % S6 -50 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 0bd30b62fdd2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 389100804a55 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 819167ea0386 | screen_failed | S2 -23665 % S4 -34802 % S6 -7620 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | bc25756e658d | screen_failed | S2 -184 % S4 -233 % S6 -75 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | cbd4f304aac8 | screen_failed | S2 -25 % S4 -36 % S6 -7 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 403e87f38baf | screen_failed | S2 -520219 % S4 -765028 % S6 -153006 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 42b7d75db814 | screen_failed | S2 -17 % S4 -28 % S6 -4 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-022 | 48 | 6.66 | 6.86 | c0045 | 0/6 |
| c0050 | uct-182 | 48 | 9.35 | 9.40 | c0069 | 0/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0069**: uct-182 (origin size, topology 530f75dd9161)

```
D1 D 0 pzp DSCH
C1 C 0 n1 4.68e-07
R1 R n2 pzn 4.29e+05
C2 C n1 out 1.07e-10
L1 L n2 pzp 0.00103
D2 D n2 pzn DSCH
L2 L n1 n2 0.000335
D3 D pzn out DZ33
D4 D n2 pzn DSI
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.29 | 3.57 | 3.51e+03 | 0.00733 | 10.6 | 28.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.04 | 3.04 | 2.99e+03 | 0.0148 | 3.56 | 15.2 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 3.08 | 7 | 6.87e+03 | 0.00339 | 3.36 | 52 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 0.931 | 2.65 | 2.6e+03 | 0.0156 | 1.87 | 11.1 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.11 | 3.04 | 2.97e+03 | 0.00386 | 17.1 | 36.2 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 0.993 | 2.87 | 2.87e+03 | 0.00752 | 11 | 28.6 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.15 | 3.13 | 3.08e+03 | 0.01 | 5.86 | 21.5 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| H2 | 1.64 | 4.49 | 4.43e+03 | 0.00469 | 25.7 | 54.4 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 4.1 | 8.44 | 7.69e+03 | 0.00333 | 2.39 | 72.4 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 0.919 | 2.6 | 2.6e+03 | 0.0129 | 3.92 | 14.6 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0069: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.29 | >= 1.8 | -0.28 |
| search | S1 | ripple | 3.51 | <= 0.05 | -69.27 |
| search | S2 | vout_min | 1.04 | >= 1.8 | -0.42 |
| search | S2 | ripple | 2.99 | <= 0.05 | -58.85 |
| search | S3 | vout_max | 7 | <= 3.6 | -0.94 |
| search | S3 | ripple | 6.87 | <= 0.05 | -136.36 |
| search | S4 | vout_min | 0.931 | >= 1.8 | -0.48 |
| search | S4 | ripple | 2.6 | <= 0.05 | -50.93 |
| search | S5 | vout_min | 1.11 | >= 1.8 | -0.38 |
| search | S5 | ripple | 2.97 | <= 0.05 | -58.39 |
| search | S6 | vout_min | 0.993 | >= 1.8 | -0.45 |
| search | S6 | ripple | 2.87 | <= 0.05 | -56.37 |
| heldout | H1 | vout_min | 1.15 | >= 1.8 | -0.36 |
| heldout | H1 | ripple | 3.08 | <= 0.05 | -60.57 |
| heldout | H1 | settled | 0.061 | <= 0.02 | -2.05 |
| heldout | H2 | vout_min | 1.64 | >= 1.8 | -0.09 |
| heldout | H2 | vout_max | 4.49 | <= 3.6 | -0.25 |
| heldout | H2 | ripple | 4.43 | <= 0.05 | -87.69 |
| heldout | H3 | vout_max | 8.44 | <= 3.6 | -1.34 |
| heldout | H3 | ripple | 7.69 | <= 0.05 | -152.90 |
| heldout | H4 | vout_min | 0.919 | >= 1.8 | -0.49 |
| heldout | H4 | ripple | 2.6 | <= 0.05 | -50.91 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3737 s |
| model calls | 67 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3168 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 24048 s |
| simulation wall time | 3735 s |
| screening simulations | 2406 |
| screening wall time | 2820 s |
| value sizing wall time | 705 s |
| designs proposed / invalid / duplicate | 201 / 0 / 0 |
| structures / passed the screen | 201 / 2 |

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
