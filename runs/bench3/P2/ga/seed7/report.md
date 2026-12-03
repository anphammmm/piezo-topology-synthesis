# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/ga/seed7`. Stop reason: **sim_budget**. Selected design: **c0049** (ga-132).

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
| 1 | 1 | ga-001 | new_topology | 8462338318ec | screen_failed | S2 -676818 % S4 -3181046 % S6 -1500583 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 047d56b7e0ab | screen_failed | S2 -9 % S4 -41 % S6 -20 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 8d85f3765471 | screen_failed | S2 -533 % S4 -2506 % S6 -1172 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 214de4049344 | screen_failed | S2 -12 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | b339a502c4a1 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | bb5f2c1277c5 | screen_failed | S2 -19188 % S4 -90184 % S6 -42803 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 26bea3e0b612 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 03c46253b9ce | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 1b5a96f02230 | screen_failed | S2 -724181 % S4 -3403651 % S6 -1605475 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 1e12d7c8d863 | screen_failed | S2 -972497 % S4 -4570734 % S6 -2139492 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 786ba8af261f | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 420a6bef848a | screen_failed | S2 -610319 % S4 -2868501 % S6 -1408413 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | b7bff2ee5db8 | screen_failed | S2 -19 % S4 -90 % S6 -44 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 3a50c7926ced | screen_failed | S2 -12 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | f4347cfbfc6a | screen_failed | S2 -160578 % S4 -754718 % S6 -358467 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | bf256a45221f | screen_failed | S2 -703 % S4 -3305 % S6 -1758 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 8c18f60f3464 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 20e888522927 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 360ddb3b92ac | screen_failed | S2 -19 % S4 -91 % S6 -44 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 7eaec2b3a828 | screen_failed | S2 -24 % S4 -112 % S6 -52 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 71a71db78bcc | screen_failed | S2 -132909 % S4 -624672 % S6 -285198 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 125764f4af92 | screen_failed | S2 -35 % S4 -156 % S6 -81 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 41ac7352281e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | d841ae1fbeea | screen_failed | S2 -8 % S4 -38 % S6 -18 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | a352ebbfe1d7 | screen_failed | S2 -19 % S4 -91 % S6 -42 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 86741034f212 | screen_failed | S2 -45916 % S4 -215790 % S6 -101018 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 0af5bba842ac | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | e751efe03f66 | screen_failed | S2 -23 % S4 -110 % S6 -45 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 3c9bfc8c301d | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 3d171beff7d4 | screen_failed | S2 -30 % S4 -140 % S6 -67 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 1b92233c1588 | screen_failed | S2 -3996 % S4 -18782 % S6 -8792 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | df0bcbdda2c6 | screen_failed | S2 -8 % S4 -37 % S6 -17 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 768868229b21 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | c60ac61e5882 | screen_failed | S2 -19 % S4 -90 % S6 -44 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 60fc03fc9c10 | screen_failed | S2 -22 % S4 -107 % S6 -45 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 05be35d38b1d | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 47017f84b104 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | c58ced869578 | screen_failed | S2 -1 % S4 -5 % S6 -5 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | f963afdb469e | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 28aa26a65ddc | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 8e92f5dd0aa7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 2dfc1ef7b932 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 35bbfc33564c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | a5a513f52b44 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | ef45a643a9fb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 1cd3f5cc82d8 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 8d44501ef9e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 2feef75a14f0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | f87b926de5b0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | bff51ff597e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | cbb1f4416f36 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 6e4b92576d23 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | bbcca9f718a1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 61fa166caa95 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | e7a32c9c30c7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 8b88446e88e5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | fc23b1d49922 | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | d335abc53236 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 3d8991e3f257 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 8c720142007c | screen_failed | S2 -854327 % S4 -4015339 % S6 -1879520 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 15939b39aea9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 0c68ccb5873b | screen_failed | S2 -4 % S4 -11 % S6 -8 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | a19e1f9566f1 | screen_failed | S2 3 % S4 8 % S6 6 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 8c3c4e7c5413 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 35c24290c235 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 91da0b102968 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 739705a5add4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 5f741a3aaa97 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | b9d0bb04427d | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | f003afbba538 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | e70c5f4f2493 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | f33032e5798f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | d71d059d9638 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | c5cf07615c4f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | e835c3df11b5 | screen_failed | S2 -4 % S4 -17 % S6 -8 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | ce7e544147b7 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | cc76fb8deaab | screen_failed | S2 -2 % S4 -7 % S6 -5 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | b5b694293375 | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 2d7984f2905c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 0dff5a0f48f5 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 53598934d4ef | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 121f951f1be4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 656a57449fa0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 855f20d8181a | screen_failed | S2 -4 % S4 -17 % S6 -8 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 72cf61242a51 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 37cb376fee79 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 40001fd97495 | screen_failed | S2 -942266 % S4 -4428649 % S6 -2072985 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 4e452fd5dac1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | f924c23db855 | screen_failed | S2 -4 % S4 -12 % S6 -7 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 595f334853c9 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | ec38226c079d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | bd391bb6025d | screen_failed | S2 0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | dd2d7fc9c00f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 5710f1d5e65c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 150ea6fb529b | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | c74757154e2b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 8acc41da6ac9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | e7c64b83101b | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 69a8ae943256 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 15036c75dca9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 2e826bd7c2af | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 261d745094db | screen_failed | S2 -978529 % S4 -4599085 % S6 -2152763 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 6e285842c104 | screen_failed | S2 3 % S4 8 % S6 6 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | c2066f039353 | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 2b65e2dfad84 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | d02f4d6e1916 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 34564f7e1a1e | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 85650a8b0f29 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 3ea50f0b8f83 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | af9d97130648 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | cc9f5096358c | screen_failed | S2 -4 % S4 -12 % S6 -7 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 6cfe238244a2 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 4373af7d7192 | screen_failed | S2 2 % S4 4 % S6 5 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | b8a67b6d7deb | screen_failed | S2 3 % S4 7 % S6 6 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 5eede537b7fe | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | e151fa665094 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 55913788820f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 709210670f13 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | b561e8d00988 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 586f00f4aae6 | screen_failed | S2 -0 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | f94e5c762478 | screen_failed | S2 -1 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | b8bd7d6a9f51 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 3f877d78713e | screen_failed | S2 -2 % S4 -7 % S6 -38 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | b7cce83392a2 | screen_failed | S2 -1 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 7cd215ac453c | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 3935e5dae24e | screen_failed | S2 -4 % S4 -12 % S6 -7 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 64b5f6776d08 | screen_failed | S2 2 % S4 -1 % S6 4 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 4c80f94f6a6a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 953ff736d5c3 | screen_failed | S2 -4 % S4 -12 % S6 -7 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | a4ac15ccbdd7 | screen_failed | S2 -4 % S4 -17 % S6 -8 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | d4c787a7de64 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | cd78e9410b75 | evaluated | S2 362 % S4 1096 % S6 786 % | c0001 | 0/6 | 3.48 | underpower / overvoltage / ripple |
| 45 | 1 | ga-133 | new_topology | d65aca845352 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 9df01c8b6171 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | bf2747f82dea | screen_failed | S2 -1 % S4 -6 % S6 -38 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 40022869756f | screen_failed | S2 -13 % S4 -59 % S6 -28 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 66cdb66f9376 | screen_failed | S2 -1 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 197775f34114 | evaluated | S2 312 % S4 924 % S6 685 % | c0018 | 0/6 | 3.59 | underpower / overvoltage / ripple |
| 47 | 1 | ga-139 | new_topology | 90c192ae9a65 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | e78f3a052d6c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | bca560cf452f | screen_failed | S2 3 % S4 5 % S6 6 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 0a6896592208 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | e241a905b5c2 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 7cc8b48a6310 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | b430a8135449 | evaluated | S2 232 % S4 582 % S6 510 % | c0043 | 0/6 | -5.17 | underpower / ripple |
| 49 | 2 | ga-146 | new_topology | bde4125f512e | screen_failed | S2 -284 % S4 -869 % S6 -582 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 1bb2fdaedeab | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | c6f674ecca5c | screen_failed | S2 -4 % S4 -12 % S6 -7 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 61c11b9bde80 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 8e42556ceb7b | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | bc8e63fd0bfd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | eec37072c9b7 | evaluated | S2 255 % S4 715 % S6 560 % | c0060 | 0/6 | 0.06 | underpower / overvoltage / ripple |
| 51 | 3 | ga-153 | new_topology | b48d8d592e6f | evaluated | S2 300 % S4 882 % S6 654 % | c0061 | 0/6 | -3.15 | underpower / overvoltage / ripple |
| 52 | 1 | ga-154 | new_topology | 8b8e98c46f13 | evaluated | S2 329 % S4 979 % S6 699 % | c0070 | 0/6 | 2.65 | underpower / overvoltage / ripple |
| 52 | 2 | ga-155 | new_topology | cde95c65aa62 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | ea39e9168456 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 7c3f7b58a67a | evaluated | S2 59 % S4 61 % S6 149 % | c0079 | 0/6 | -4.38 | underpower / ripple |
| 53 | 2 | ga-158 | new_topology | ed7f05c2703e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | aa88dc44aa0a | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 33df711498b9 | evaluated | S2 314 % S4 947 % S6 675 % | c0088 | 0/6 | -0.06 | underpower / overvoltage / ripple |
| 54 | 2 | ga-161 | new_topology | c081ba2267e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 88aeb5054a94 | evaluated | S2 329 % S4 994 % S6 687 % | c0089 | 0/6 | 1.90 | underpower / overvoltage / ripple |
| 55 | 1 | ga-163 | new_topology | cadb88e7d3fc | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 32760acde9d4 | evaluated | S2 319 % S4 953 % S6 693 % | c0098 | 0/6 | -3.71 | underpower / ripple |
| 55 | 3 | ga-165 | new_topology | d8cbc67d078e | screen_failed | S2 0 % S4 0 % S6 3 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | b225c4fb3e07 | screen_failed | S2 -2 % S4 -8 % S6 -5 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | df35d4678dbe | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 2663ac9966a3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | cdbba43d2548 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 0c6f562a7c07 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | ef9bc2147ca7 | evaluated | S2 322 % S4 975 % S6 683 % | c0115 | 0/6 | -0.04 | underpower / overvoltage / ripple |
| 58 | 1 | ga-172 | new_topology | 68a95b6849d8 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 16533f6045c3 | screen_failed | S2 -4 % S4 -12 % S6 -7 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 70eb2e54630f | screen_failed | S2 -66 % S4 -228 % S6 -140 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | e6a4815717d8 | screen_failed | S2 -176 % S4 -510 % S6 -401 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | da7a5d8eae2f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | d2aae0e7cede | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | d467376dd27c | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | e77e31369c0a | evaluated | S2 325 % S4 966 % S6 679 % | c0140 | 0/6 | -6.76 | underpower / overvoltage / ripple |
| 60 | 3 | ga-180 | new_topology | cbe387981d78 | evaluated | S2 290 % S4 838 % S6 643 % | c0141 | 0/6 | -0.11 | underpower / overvoltage / ripple |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-132 | 48 | 3.48 | 11.14 | c0049 | 0/6 |
| c0018 | ga-138 | 48 | 3.59 | 6.91 | c0078 | 0/6 |
| c0070 | ga-154 | 32 | 2.65 | 4.78 | c0117 | 0/6 |

142 designs evaluated on the search conditions, 13 distinct structures (excluding the reference).

## Selected design

**c0049**: ga-132 (origin size, topology cd78e9410b75)

```
C1 C out 0 2.39e-07
L1 L 0 n2 1e-05
R1 R n1 pzp 6.01e+03
D1 D n2 n1 DSI
C2 C out pzn 4.7e-05
C3 C out pzn 3.66e-10
R2 R n2 pzp 7.52e+05
D2 D pzp pzn DSCH
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.25 | 5.35 | 216 | 0.149 | 12.5 | 31.7 | ok | ok | **FAIL** | ok | ok |
| S2 | 4.45 | 4.58 | 263 | 0.26 | 19.8 | 37.2 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 12.3 | 12.4 | 356 | 0.0391 | 15 | 99.3 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 3.71 | 3.77 | 121 | - | 2.93 | 12 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S5 | 5.47 | 5.58 | 241 | 0.162 | 9.08 | 28.5 | ok | **FAIL** | **FAIL** | ok | ok |
| S6 | 4.52 | 4.61 | 189 | 0.25 | 9.3 | 25.3 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 4.08 | 4.14 | 146 | - | 5.04 | 16.3 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| H2 | 5.69 | 5.81 | 231 | 0.107 | 21.6 | 45.8 | ok | **FAIL** | **FAIL** | ok | ok |
| H3 | 14.5 | 14.7 | 397 | 0.0375 | 9.55 | 126 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 4.43 | 4.54 | 227 | 0.32 | 13.1 | 38.9 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0049: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.216 | <= 0.05 | -3.33 |
| search | S2 | vout_min | 4.45 | >= 4.5 | -0.01 |
| search | S2 | ripple | 0.263 | <= 0.05 | -4.25 |
| search | S3 | vout_max | 12.4 | <= 5.5 | -1.26 |
| search | S3 | ripple | 0.356 | <= 0.05 | -6.12 |
| search | S4 | vout_min | 3.71 | >= 4.5 | -0.17 |
| search | S4 | ripple | 0.121 | <= 0.05 | -1.41 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_max | 5.58 | <= 5.5 | -0.01 |
| search | S5 | ripple | 0.241 | <= 0.05 | -3.83 |
| search | S6 | ripple | 0.189 | <= 0.05 | -2.79 |
| heldout | H1 | vout_min | 4.08 | >= 4.5 | -0.09 |
| heldout | H1 | ripple | 0.146 | <= 0.05 | -1.92 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 5.81 | <= 5.5 | -0.06 |
| heldout | H2 | ripple | 0.231 | <= 0.05 | -3.62 |
| heldout | H3 | vout_max | 14.7 | <= 5.5 | -1.67 |
| heldout | H3 | ripple | 0.397 | <= 0.05 | -6.93 |
| heldout | H4 | vout_min | 4.43 | >= 4.5 | -0.02 |
| heldout | H4 | ripple | 0.227 | <= 0.05 | -3.54 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2497 s |
| model calls | 60 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3183 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16209 s |
| simulation wall time | 2495 s |
| screening simulations | 2163 |
| screening wall time | 1391 s |
| value sizing wall time | 807 s |
| designs proposed / invalid / duplicate | 180 / 0 / 0 |
| structures / passed the screen | 180 / 13 |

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
