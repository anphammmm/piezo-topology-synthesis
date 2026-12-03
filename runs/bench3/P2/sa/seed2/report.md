# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/sa/seed2`. Stop reason: **sim_budget**. Selected design: **c0264** (sa-107).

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
| 1 | 1 | sa-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -601604 % S4 -2827537 % S6 -1336995 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 547a697fdb7a | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -638103 % S4 -2999080 % S6 -1422274 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | b52ca5d47734 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 0748e9051e39 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | f9841f2d0f32 | screen_failed | S2 -45505 % S4 -213910 % S6 -101179 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 8022dc6a7fba | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 7b54f11d859b | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 51c89fce891d | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 6fa57da7ad26 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 447be04f41d9 | screen_failed | S2 -949 % S4 -4462 % S6 -2089 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | ee4517e5fc9e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | eb737bfcc309 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 32a1f3e8253c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 57438f78836b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 0a828b162bc5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 25dabe5b604a | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 87f102ceb3d1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 260e4ef8d43c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | e78cc8b168c2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 1bfc8281a1dc | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | cccb85808d65 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | b7f8744ff3ae | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 82110062041a | evaluated | S2 103 % S4 56 % S6 216 % | c0001 | 0/6 | -10.04 | underpower / overvoltage / ripple |
| 9 | 1 | sa-025 | new_topology | 1bdec55d6bb9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 41d1c107ddb1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 3917da8827a0 | screen_failed | S2 0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 229ff1927060 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 5234281e3100 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | aa5d6e962b77 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 8dc7c44023cd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 253dcfe6387a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | aaea5d6e4766 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 502abf97fd6c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 278a0962adc5 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | a69d98bb3c00 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | a536beb56a32 | screen_failed | S2 3 % S4 6 % S6 27 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 0a5e31e1b665 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | dd3cb94ce93d | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 64645b998a21 | screen_failed | S2 3 % S4 7 % S6 20 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | d5f5a97de3a8 | screen_failed | S2 -2 % S4 -8 % S6 23 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 93c8ed539b43 | screen_failed | S2 -10 % S4 -53 % S6 2 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 7a5b3c9f99a8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 588a29bb9847 | screen_failed | S2 3 % S4 6 % S6 15 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 06fe52f23137 | screen_failed | S2 2 % S4 3 % S6 27 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 7d8b90cce7d2 | screen_failed | S2 45 % S4 2 % S6 81 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 084581eb947a | evaluated | S2 83 % S4 62 % S6 183 % | c0050 | 0/6 | -3.94 | underpower / overvoltage / ripple |
| 16 | 3 | sa-048 | new_topology | 41664d684810 | screen_failed | S2 4 % S4 5 % S6 41 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 8fa56f9eb518 | screen_failed | S2 45 % S4 44 % S6 95 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 7c8246a34f62 | evaluated | S2 86 % S4 71 % S6 177 % | c0059 | 0/6 | -6.73 | underpower / overvoltage / ripple |
| 17 | 3 | sa-051 | new_topology | aac02f9bd220 | evaluated | S2 57 % S4 57 % S6 119 % | c0060 | 0/6 | -12.14 | underpower / ripple |
| 18 | 1 | sa-052 | new_topology | c47a83d65874 | screen_failed | S2 54 % S4 49 % S6 119 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 25c8536a04d3 | evaluated | S2 69 % S4 62 % S6 148 % | c0069 | 0/6 | -10.92 | underpower / ripple |
| 18 | 3 | sa-054 | new_topology | 30f1f35a886e | screen_failed | S2 2 % S4 6 % S6 0 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 6a3eafa5235b | evaluated | S2 71 % S4 54 % S6 159 % | c0078 | 0/6 | -6.66 | underpower / overvoltage / ripple |
| 19 | 2 | sa-056 | new_topology | 41491ceb29cc | screen_failed | S2 49 % S4 29 % S6 134 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 58e8b94ff407 | screen_failed | S2 80 % S4 14 % S6 136 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | b681aecfd62e | screen_failed | S2 -0 % S4 -1 % S6 -4 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 5715458288d3 | screen_failed | S2 0 % S4 -1 % S6 15 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 8ea2163501ef | evaluated | S2 78 % S4 69 % S6 161 % | c0087 | 0/6 | -11.19 | underpower / overvoltage / not_settled / ripple |
| 21 | 1 | sa-061 | new_topology | e5d64cf03873 | screen_failed | S2 44 % S4 43 % S6 96 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 864bd8195016 | screen_failed | S2 -9 % S4 -47 % S6 -24 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | cd33a2ab3d6d | screen_failed | S2 -2 % S4 -7 % S6 115 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | ab1b2b8f01a0 | screen_failed | S2 32 % S4 15 % S6 97 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | f690ec607d23 | screen_failed | S2 69 % S4 41 % S6 162 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | b17dddc285da | screen_failed | S2 36 % S4 24 % S6 102 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 597daa82abbd | screen_failed | S2 30 % S4 15 % S6 96 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | d0b09113d455 | screen_failed | S2 32 % S4 10 % S6 106 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 4d057f427a1f | evaluated | S2 195 % S4 427 % S6 572 % | c0112 | 0/6 | -14.59 | underpower / ripple |
| 24 | 1 | sa-070 | new_topology | 70dc06f93606 | evaluated | S2 83 % S4 66 % S6 179 % | c0121 | 0/6 | -4.78 | underpower / ripple |
| 24 | 2 | sa-071 | new_topology | c3937aa7aef3 | screen_failed | S2 29 % S4 22 % S6 75 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 24e3c15367e7 | screen_failed | S2 60 % S4 48 % S6 152 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | ba20b2af1749 | screen_failed | S2 -9 % S4 -49 % S6 -24 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | cdfbfcd09b3f | screen_failed | S2 76 % S4 41 % S6 189 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 65cd80e8b446 | screen_failed | S2 20 % S4 -38 % S6 72 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 90dfbba4ed86 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 52c4735eaf1e | screen_failed | S2 75 % S4 37 % S6 190 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 7ac616464d2a | screen_failed | S2 44 % S4 34 % S6 108 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | b4aa375a037e | screen_failed | S2 43 % S4 -0 % S6 79 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 207983692ac4 | screen_failed | S2 80 % S4 45 % S6 168 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 4681ec728554 | evaluated | S2 121 % S4 168 % S6 242 % | c0146 | 0/6 | -12.29 | underpower / overvoltage / ripple |
| 28 | 1 | sa-082 | new_topology | 05a7117e327e | screen_failed | S2 112 % S4 9 % S6 214 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | b14240710493 | screen_failed | S2 -322 % S4 -927 % S6 -686 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 91ef5d305e29 | evaluated | S2 103 % S4 82 % S6 199 % | c0155 | 0/6 | -13.40 | underpower / overvoltage / ripple |
| 29 | 1 | sa-085 | new_topology | af18b705cc0a | evaluated | S2 359 % S4 1084 % S6 776 % | c0164 | 0/6 | -3.14 | underpower / overvoltage / not_settled / ripple |
| 29 | 2 | sa-086 | new_topology | ecdc80ef8a58 | screen_failed | S2 -706816 % S4 -3322067 % S6 -1567017 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 82328ac635cd | evaluated | S2 259 % S4 584 % S6 812 % | c0165 | 0/6 | 0.71 | underpower / overvoltage / not_settled / ripple |
| 30 | 1 | sa-088 | new_topology | 0d180f3bccc7 | screen_failed | S2 -251 % S4 -1685 % S6 -305 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 03153182685d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | de20c76a084e | screen_failed | S2 2 % S4 7 % S6 7 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | cc62fa804802 | evaluated | S2 240 % S4 541 % S6 742 % | c0182 | 0/6 | -2.42 | underpower / overvoltage / not_settled / ripple |
| 31 | 2 | sa-092 | new_topology | 6d50f158e2de | screen_failed | S2 2 % S4 3 % S6 -1 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 683739657ef0 | screen_failed | S2 2 % S4 5 % S6 7 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 3ad6089eaafb | screen_failed | S2 84 % S4 6 % S6 343 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 4b7d7a122161 | screen_failed | S2 3 % S4 7 % S6 7 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 8e1a4615c52b | evaluated | S2 209 % S4 471 % S6 631 % | c0191 | 0/6 | -4.92 | underpower / overvoltage / not_settled / ripple |
| 33 | 1 | sa-097 | new_topology | db1ac719262f | screen_failed | S2 -11 % S4 -52 % S6 -20 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | d8c20e58fd69 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 8cb3088808fc | screen_failed | S2 126 % S4 7 % S6 220 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 13e626ff54bd | screen_failed | S2 2 % S4 8 % S6 7 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 89e48f4d774b | evaluated | S2 164 % S4 172 % S6 731 % | c0208 | 0/6 | -1.87 | underpower / overvoltage / not_settled / ripple |
| 34 | 3 | sa-102 | new_topology | 4b3203166fd4 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | e3fa6814ed2e | screen_failed | S2 76 % S4 9 % S6 292 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 0701fa708386 | evaluated | S2 251 % S4 566 % S6 783 % | c0217 | 0/6 | -2.73 | underpower / overvoltage / not_settled / ripple |
| 35 | 3 | sa-105 | new_topology | 0e3d5330efe8 | evaluated | S2 251 % S4 567 % S6 781 % | c0218 | 0/6 | -3.03 | underpower / overvoltage / not_settled / ripple |
| 36 | 1 | sa-106 | new_topology | eca4f0800346 | evaluated | S2 227 % S4 449 % S6 707 % | c0227 | 0/6 | -23.03 | sim_failed / underpower / overvoltage / ripple |
| 36 | 2 | sa-107 | new_topology | fca89e26876e | evaluated | S2 250 % S4 563 % S6 783 % | c0228 | 0/6 | 4.05 | underpower / overvoltage / not_settled / ripple |
| 36 | 3 | sa-108 | new_topology | 3f0a7e6d267d | screen_failed | S2 -1 % S4 -4 % S6 -4 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 9ffccf8c8d3a | evaluated | S2 241 % S4 515 % S6 761 % | c0237 | 0/6 | -27.23 | sim_failed / underpower / ripple |
| 37 | 2 | sa-110 | new_topology | 8fda6d5c0fa6 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 6b648b4a0319 | screen_failed | S2 -0 % S4 -0 % S6 35 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | e1372e590c35 | evaluated | S2 232 % S4 461 % S6 740 % | c0246 | 0/6 | 0.54 | underpower / overvoltage / not_settled / ripple |
| 38 | 2 | sa-113 | new_topology | 5bb3e5b83d09 | evaluated | S2 263 % S4 592 % S6 829 % | c0247 | 0/6 | 11.07 | underpower / overvoltage / not_settled / ripple |
| 38 | 3 | sa-114 | new_topology | 44335a9a2351 | screen_failed | S2 -0 % S4 -0 % S6 413 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | ad3d9a9185ea | evaluated | S2 240 % S4 540 % S6 740 % | c0256 | 0/6 | -7.06 | underpower / overvoltage / not_settled / ripple |
| 39 | 2 | sa-116 | new_topology | 11599ed22d53 | evaluated | S2 258 % S4 584 % S6 810 % | c0257 | 0/6 | 0.56 | underpower / overvoltage / not_settled / ripple |
| 39 | 3 | sa-117 | new_topology | ca896646e556 | screen_failed | S2 0 % S4 0 % S6 16 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-024 | 48 | -10.04 | 6.50 | c0046 | 0/6 |
| c0050 | sa-047 | 48 | -3.94 | 3.30 | c0070 | 0/6 |
| c0078 | sa-055 | 48 | -6.66 | 4.17 | c0135 | 0/6 |
| c0121 | sa-070 | 8 | -4.78 | -5.60 | c0160 | 0/6 |
| c0165 | sa-087 | 48 | 0.71 | 16.99 | c0202 | 1/6 |
| c0208 | sa-101 | 8 | -1.87 | -1.06 | c0224 | 0/6 |
| c0228 | sa-107 | 32 | 4.05 | 23.02 | c0264 | 1/6 |

266 designs evaluated on the search conditions, 25 distinct structures (excluding the reference).

## Selected design

**c0264**: sa-107 (origin size, topology fca89e26876e)

```
D1 D n4 n1 DZ33
D2 D n2 out DSI
D3 D n1 pzp DSI
C1 C pzn out 4.98e-07
C2 C n3 pzn 7.72e-07
C3 C out n3 6.25e-08
C4 C pzp n2 1.73e-05
C5 C n1 pzn 8.94e-07
D4 D n4 pzn DSCH
L1 L n4 0 0.00154
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.24 | 5.26 | 35.7 | 0.229 | 12.5 | 16.8 | ok | ok | ok | ok | ok |
| S2 | 4.36 | 4.41 | 68.9 | - | 19 | 26.6 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 13.1 | 13.2 | 48.6 | 0.059 | 17.3 | 23.1 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 3.52 | 3.53 | 15.5 | - | 2.64 | 4.04 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.66 | 5.69 | 49.2 | 0.242 | 9.72 | 13.5 | ok | **FAIL** | ok | ok | **FAIL** |
| S6 | 4.42 | 4.44 | 38.7 | - | 8.89 | 13.5 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.93 | 3.94 | 19.1 | - | 4.68 | 6.79 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 5.71 | 5.74 | 52.9 | 0.17 | 21.7 | 28.6 | ok | **FAIL** | **FAIL** | ok | ok |
| H3 | 15.6 | 15.6 | 53.8 | 0.0521 | 11 | 17.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 4.95 | 5.01 | 123 | 0.364 | 16.4 | 25.1 | ok | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0264: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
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
| search | S2 | vout_min | 4.36 | >= 4.5 | -0.03 |
| search | S2 | ripple | 0.0689 | <= 0.05 | -0.38 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_max | 13.2 | <= 5.5 | -1.39 |
| search | S3 | settled | 0.0479 | <= 0.02 | -1.39 |
| search | S4 | vout_min | 3.52 | >= 4.5 | -0.22 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_max | 5.69 | <= 5.5 | -0.03 |
| search | S5 | settled | 0.0319 | <= 0.02 | -0.60 |
| search | S6 | vout_min | 4.42 | >= 4.5 | -0.02 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 3.93 | >= 4.5 | -0.13 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 5.74 | <= 5.5 | -0.04 |
| heldout | H2 | ripple | 0.0529 | <= 0.05 | -0.06 |
| heldout | H3 | vout_max | 15.6 | <= 5.5 | -1.83 |
| heldout | H3 | ripple | 0.0538 | <= 0.05 | -0.08 |
| heldout | H3 | settled | 0.0672 | <= 0.02 | -2.36 |
| heldout | H4 | ripple | 0.123 | <= 0.05 | -1.47 |
| heldout | H4 | settled | 0.103 | <= 0.02 | -4.13 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2925 s |
| model calls | 40 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20494 s |
| simulation wall time | 2921 s |
| screening simulations | 1407 |
| screening wall time | 847 s |
| value sizing wall time | 1658 s |
| designs proposed / invalid / duplicate | 117 / 0 / 0 |
| structures / passed the screen | 117 / 25 |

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
