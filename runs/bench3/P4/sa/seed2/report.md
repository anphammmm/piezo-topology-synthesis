# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/sa/seed2`. Stop reason: **sim_budget**. Selected design: **c0176** (sa-125).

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
| 1 | 1 | sa-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -362890 % S4 -533662 % S6 -112456 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 547a697fdb7a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -322502 % S4 -474268 % S6 -102896 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | b52ca5d47734 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 0748e9051e39 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | f9841f2d0f32 | screen_failed | S2 -21463 % S4 -31564 % S6 -6782 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 8022dc6a7fba | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 7b54f11d859b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 51c89fce891d | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 6fa57da7ad26 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 447be04f41d9 | screen_failed | S2 -645 % S4 -949 % S6 -190 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | ee4517e5fc9e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 9ec3c1e1c3ba | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 64245ff3ce53 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 657a070d9321 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 3338810887d4 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 32bfc38bf308 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 91a6012f64b6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 59599ffc9a8f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 624510967dd4 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | eef197777e9c | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 176ddfe1c79f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 0545500cc296 | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | d37d345a0e93 | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | ec41ec5af395 | screen_failed | S2 -2 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | f77f1f3e2cd4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | c7adec4c1276 | screen_failed | S2 3 % S4 4 % S6 2 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 5e866fe1fd7f | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | f941a7684695 | screen_failed | S2 3 % S4 4 % S6 1 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | f13815b3cc5c | screen_failed | S2 4 % S4 5 % S6 3 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 8832ce26b566 | screen_failed | S2 -1 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | e265c0fb50c2 | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | ffd2ed64396d | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 99b807d6a0b3 | screen_failed | S2 5 % S4 6 % S6 3 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 4e14f91c441a | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 62300b8b0d0f | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 04e63a4540d7 | screen_failed | S2 21 % S4 20 % S6 5 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 3ca084ffc217 | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 511c803d47fc | screen_failed | S2 7 % S4 9 % S6 4 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 55aafe3e6e77 | screen_failed | S2 19 % S4 18 % S6 5 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 8070b5d2696c | screen_failed | S2 -4 % S4 -6 % S6 -1 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | e7cbee476284 | screen_failed | S2 4 % S4 4 % S6 2 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | e94958e5cca8 | screen_failed | S2 19 % S4 19 % S6 5 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | e4486c78ee99 | screen_failed | S2 -2 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | e67ac32c8e5d | screen_failed | S2 10 % S4 10 % S6 2 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 432770125b72 | screen_failed | S2 5 % S4 6 % S6 1 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 7630a4fac56b | screen_failed | S2 10 % S4 9 % S6 3 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 9d3ee89f2f6a | screen_failed | S2 15 % S4 15 % S6 3 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 4b6820a6bda7 | screen_failed | S2 -5 % S4 -7 % S6 -1 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | d3bbad6f627e | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 676ae26a4daf | screen_failed | S2 6 % S4 8 % S6 0 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 80c630b67f63 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 739e46482552 | screen_failed | S2 9 % S4 10 % S6 3 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 322402e29d77 | screen_failed | S2 7 % S4 8 % S6 3 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | ce940f1ba3c2 | screen_failed | S2 4 % S4 4 % S6 2 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | f4514e997bf2 | screen_failed | S2 -2 % S4 -3 % S6 -0 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | b35efa186793 | screen_failed | S2 4 % S4 4 % S6 2 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 147822e67377 | screen_failed | S2 7 % S4 8 % S6 4 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | efd516557281 | screen_failed | S2 5 % S4 6 % S6 3 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | b310bf95de02 | screen_failed | S2 15 % S4 15 % S6 4 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 32474b24f420 | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | b76f31059b23 | screen_failed | S2 6 % S4 8 % S6 3 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 3154c321a8e3 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | c48d50ee4761 | screen_failed | S2 -2 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 82d5cf4a0352 | screen_failed | S2 5 % S4 7 % S6 3 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 9d8eca19b5ab | screen_failed | S2 4 % S4 4 % S6 23 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 59ed9fecd885 | screen_failed | S2 4 % S4 4 % S6 18 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | c8a912ceed79 | screen_failed | S2 2 % S4 2 % S6 11 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 59e811d80865 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | b5588e29e699 | screen_failed | S2 20 % S4 15 % S6 36 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | a99d186a1c45 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 6cdb4a427602 | screen_failed | S2 5 % S4 5 % S6 23 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 9b5c4a6dc97f | screen_failed | S2 37 % S4 32 % S6 41 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | be590aa65c8a | screen_failed | S2 17 % S4 12 % S6 40 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 9677178ea9de | screen_failed | S2 3 % S4 2 % S6 1 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 0a3f86f1ba3a | screen_failed | S2 10 % S4 7 % S6 28 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | b104da656da4 | screen_failed | S2 -2 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 5a7f58a6a1da | screen_failed | S2 19 % S4 14 % S6 24 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | ce6f2f7b7ea6 | screen_failed | S2 37 % S4 31 % S6 36 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 9290450181e6 | screen_failed | S2 4 % S4 4 % S6 9 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | ff4d311d3198 | screen_failed | S2 32 % S4 7 % S6 38 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 8be150bdc927 | screen_failed | S2 3 % S4 3 % S6 29 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 8c09439c89db | screen_failed | S2 26 % S4 27 % S6 19 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 46310818a049 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | d81a8187bf15 | screen_failed | S2 25 % S4 20 % S6 22 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 382d854ae5d1 | screen_failed | S2 42 % S4 40 % S6 38 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 1e672881d60e | screen_failed | S2 19 % S4 18 % S6 17 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 0161b9eae834 | screen_failed | S2 17 % S4 19 % S6 22 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 47034d797390 | screen_failed | S2 51 % S4 29 % S6 46 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | c95eab85760a | screen_failed | S2 13 % S4 10 % S6 25 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 4053a8ac1bb7 | screen_failed | S2 6 % S4 7 % S6 43 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 4b134c60921e | screen_failed | S2 57 % S4 42 % S6 31 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | e819917d3066 | evaluated | S2 195 % S4 241 % S6 98 % | c0001 | 0/6 | 11.63 | underpower / overvoltage / ripple |
| 32 | 1 | sa-094 | new_topology | c23922b221db | evaluated | S2 196 % S4 243 % S6 99 % | c0010 | 0/6 | 11.76 | underpower / overvoltage / ripple |
| 32 | 2 | sa-095 | new_topology | d3bb696667de | evaluated | S2 195 % S4 241 % S6 98 % | c0011 | 0/6 | 11.83 | underpower / overvoltage / ripple |
| 32 | 3 | sa-096 | new_topology | 5eedd2fe70be | evaluated | S2 195 % S4 241 % S6 98 % | c0012 | 0/6 | 13.98 | underpower / overvoltage / ripple |
| 33 | 1 | sa-097 | new_topology | 5b88ce577333 | evaluated | S2 193 % S4 237 % S6 97 % | c0021 | 0/6 | 14.02 | underpower / overvoltage / ripple |
| 33 | 2 | sa-098 | new_topology | 428ba18fd6c7 | evaluated | S2 166 % S4 188 % S6 79 % | c0022 | 0/6 | 9.26 | underpower / overvoltage / ripple |
| 33 | 3 | sa-099 | new_topology | 43c3b7a85ae0 | evaluated | S2 195 % S4 241 % S6 98 % | c0023 | 0/6 | 11.85 | underpower / overvoltage / ripple |
| 34 | 1 | sa-100 | new_topology | f937e49ec469 | screen_failed | S2 41 % S4 8 % S6 56 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | e54e41571a21 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | fbc5578fbcf3 | evaluated | S2 191 % S4 232 % S6 96 % | c0032 | 0/6 | 6.19 | underpower / overvoltage / ripple |
| 35 | 1 | sa-103 | new_topology | 30f8bffbcd1d | screen_failed | S2 -1 % S4 -1 % S6 -48 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | d1e66d453e88 | evaluated | S2 190 % S4 232 % S6 97 % | c0041 | 0/6 | 1.70 | overvoltage / ripple / underpower |
| 35 | 3 | sa-105 | new_topology | 0f10a3d2e4b3 | evaluated | S2 194 % S4 239 % S6 98 % | c0042 | 0/6 | 14.11 | underpower / overvoltage / ripple |
| 36 | 1 | sa-106 | new_topology | 156c824c791a | screen_failed | S2 41 % S4 8 % S6 64 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 04961ed62a2f | evaluated | S2 147 % S4 158 % S6 52 % | c0051 | 0/6 | 9.13 | underpower / overvoltage / ripple |
| 36 | 3 | sa-108 | new_topology | b7c181331889 | screen_failed | S2 4 % S4 3 % S6 23 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | d8311df41c5a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 7e5120587566 | screen_failed | S2 -2610 % S4 -3878 % S6 -783 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 5f8a350ea8d3 | screen_failed | S2 42 % S4 5 % S6 44 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 688dd1377c9e | evaluated | S2 194 % S4 238 % S6 98 % | c0068 | 0/6 | 7.30 | underpower / overvoltage / ripple |
| 38 | 2 | sa-113 | new_topology | 47c955ccd131 | evaluated | S2 191 % S4 232 % S6 96 % | c0069 | 0/6 | 11.72 | underpower / overvoltage / ripple |
| 38 | 3 | sa-114 | new_topology | c3a6a04e9803 | evaluated | S2 193 % S4 237 % S6 97 % | c0070 | 0/6 | 12.80 | underpower / overvoltage / ripple |
| 39 | 1 | sa-115 | new_topology | d7f7548901c9 | evaluated | S2 191 % S4 233 % S6 95 % | c0079 | 0/6 | 8.34 | underpower / overvoltage / ripple |
| 39 | 2 | sa-116 | new_topology | a11d02e6da66 | screen_failed | S2 -9 % S4 -12 % S6 -4 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 4be6424d9c98 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 20f74642af79 | evaluated | S2 194 % S4 239 % S6 98 % | c0088 | 0/6 | 13.95 | underpower / overvoltage / ripple |
| 40 | 2 | sa-119 | new_topology | e6c0f3338b36 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 38fceb7819c2 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | ba8bd1a9213a | evaluated | S2 194 % S4 239 % S6 98 % | c0097 | 0/6 | 8.49 | underpower / overvoltage / ripple |
| 41 | 2 | sa-122 | new_topology | c5ebefddb9c8 | evaluated | S2 194 % S4 238 % S6 97 % | c0098 | 0/6 | 14.03 | underpower / overvoltage / ripple |
| 41 | 3 | sa-123 | new_topology | f83df9577fc8 | evaluated | S2 194 % S4 239 % S6 98 % | c0099 | 0/6 | 14.03 | underpower / overvoltage / ripple |
| 42 | 1 | sa-124 | new_topology | 868b6d4d79d9 | evaluated | S2 193 % S4 237 % S6 98 % | c0108 | 0/6 | 7.21 | underpower / overvoltage / ripple |
| 42 | 2 | sa-125 | new_topology | bebd950538b8 | evaluated | S2 193 % S4 237 % S6 97 % | c0109 | 0/6 | 14.09 | underpower / overvoltage / ripple |
| 42 | 3 | sa-126 | new_topology | b12a3e33862b | evaluated | S2 160 % S4 187 % S6 95 % | c0110 | 0/6 | 1.54 | underpower / overvoltage / not_settled / ripple |
| 43 | 1 | sa-127 | new_topology | e2c5760ac5f8 | evaluated | S2 173 % S4 198 % S6 108 % | c0119 | 0/6 | 8.25 | underpower / overvoltage / ripple |
| 43 | 2 | sa-128 | new_topology | 8e0a2b0f916d | screen_failed | S2 4 % S4 3 % S6 23 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | f0fb7e388009 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 136f51bef22b | evaluated | S2 192 % S4 235 % S6 97 % | c0128 | 0/6 | 13.82 | underpower / overvoltage / ripple |
| 44 | 2 | sa-131 | new_topology | 096f4fab0ed4 | evaluated | S2 194 % S4 239 % S6 98 % | c0129 | 0/6 | 7.31 | underpower / overvoltage / ripple |
| 44 | 3 | sa-132 | new_topology | 9e735cb4a69e | evaluated | S2 194 % S4 239 % S6 98 % | c0130 | 0/6 | 5.74 | overvoltage / ripple / underpower |
| 45 | 1 | sa-133 | new_topology | 795b216d1450 | evaluated | S2 193 % S4 237 % S6 98 % | c0139 | 0/6 | 10.62 | underpower / overvoltage / ripple |
| 45 | 2 | sa-134 | new_topology | df303a35248e | evaluated | S2 193 % S4 237 % S6 98 % | c0140 | 0/6 | 6.18 | underpower / overvoltage / ripple |
| 45 | 3 | sa-135 | new_topology | 63a652b583af | evaluated | S2 191 % S4 232 % S6 96 % | c0141 | 0/6 | 11.72 | underpower / overvoltage / ripple |
| 46 | 1 | sa-136 | new_topology | ce72209be237 | evaluated | S2 191 % S4 232 % S6 94 % | c0150 | 0/6 | 11.70 | underpower / overvoltage / ripple |
| 46 | 2 | sa-137 | new_topology | 4b326bb9250a | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 146bba181fa5 | screen_failed | S2 -2228 % S4 -3317 % S6 -662 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | ef0d83fca5b6 | screen_failed | S2 -1207 % S4 -1815 % S6 -347 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 8fa6aff7d624 | evaluated | S2 194 % S4 238 % S6 98 % | c0159 | 0/6 | 7.16 | underpower / overvoltage / ripple |
| 47 | 3 | sa-141 | new_topology | 60ed6f6ce768 | screen_failed | S2 2 % S4 1 % S6 0 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 13b6a0e49a8e | evaluated | S2 191 % S4 235 % S6 97 % | c0168 | 0/6 | 10.92 | underpower / overvoltage / not_settled / ripple |
| 48 | 2 | sa-143 | new_topology | b512f96684a7 | evaluated | S2 195 % S4 241 % S6 98 % | c0169 | 0/6 | 14.18 | underpower / overvoltage / ripple |
| 48 | 3 | sa-144 | new_topology | d3d3d2c5fb88 | screen_failed | S2 43 % S4 6 % S6 60 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | fb009e20fab4 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 883c2f661077 | evaluated | S2 192 % S4 235 % S6 97 % | c0178 | 0/6 | 5.96 | underpower / overvoltage / ripple |
| 49 | 3 | sa-147 | new_topology | d204dbf1270b | screen_failed | S2 5 % S4 5 % S6 43 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | b3e396aa129f | evaluated | S2 194 % S4 238 % S6 98 % | c0187 | 0/6 | 10.64 | underpower / overvoltage / ripple |
| 50 | 2 | sa-149 | new_topology | b2f1dc6ba2c8 | evaluated | S2 191 % S4 232 % S6 96 % | c0188 | 0/6 | 11.72 | underpower / overvoltage / ripple |
| 50 | 3 | sa-150 | new_topology | 298f5e144066 | screen_failed | S2 189 % S4 229 % S6 47 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 5d9c12e31eeb | evaluated | S2 182 % S4 215 % S6 91 % | c0197 | 0/6 | 16.02 | underpower / ripple |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-093 | 48 | 11.63 | 17.42 | c0050 | 0/6 |
| c0042 | sa-105 | 48 | 14.11 | 17.45 | c0077 | 0/6 |
| c0109 | sa-125 | 48 | 14.09 | 17.46 | c0176 | 0/6 |
| c0169 | sa-143 | 16 | 14.18 | 15.36 | c0194 | 0/6 |

198 designs evaluated on the search conditions, 37 distinct structures (excluding the reference).

## Selected design

**c0176**: sa-125 (origin size, topology bebd950538b8)

```
D1 D n1 n4 DSCH
D2 D n7 pzn DZ33
D3 D pzp out DSCH
D4 D out n2 DZ33
D5 D n1 pzp DSI
R1 R n3 n7 2.57e+03
C1 C n3 pzn 4.7e-05
C2 C out n3 3.58e-07
R2 R out n2 40.5
L1 L pzn 0 3.54e-05
L2 L n1 n6 0.000975
D6 D pzn n4 DSCH
D7 D n5 n3 DSI
D8 D n6 pzn DSCH
D9 D n7 n5 DSI
R3 R n6 n7 250
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.58 | 2.68 | 172 | 0.0731 | 20.2 | 27 | ok | ok | **FAIL** | ok | ok |
| S2 | 2.65 | 2.73 | 170 | 0.146 | 10.4 | 13.4 | ok | ok | **FAIL** | ok | ok |
| S3 | 8.05 | 8.06 | 23.4 | 0.0221 | 13.8 | 16.7 | ok | **FAIL** | ok | ok | ok |
| S4 | 2.7 | 2.76 | 128 | 0.146 | 7.28 | 9.4 | ok | ok | **FAIL** | ok | ok |
| S5 | 2.02 | 2.17 | 158 | 0.047 | 27.2 | 41.6 | ok | ok | **FAIL** | ok | ok |
| S6 | 1.73 | 1.85 | 241 | 0.174 | 15 | 23.8 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.53 | 2.61 | 158 | 0.098 | 13.6 | 16.1 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.85 | 2.98 | 189 | 0.0423 | 37.1 | 50.6 | ok | ok | **FAIL** | ok | ok |
| H3 | 9.85 | 9.86 | 17 | 0.0209 | 9.71 | 12.9 | ok | **FAIL** | ok | ok | ok |
| H4 | 2.08 | 2.17 | 199 | 0.157 | 9.2 | 13.4 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0176: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.172 | <= 0.05 | -2.43 |
| search | S2 | ripple | 0.17 | <= 0.05 | -2.40 |
| search | S3 | vout_max | 8.06 | <= 3.6 | -1.24 |
| search | S4 | ripple | 0.128 | <= 0.05 | -1.55 |
| search | S5 | ripple | 0.158 | <= 0.05 | -2.15 |
| search | S6 | vout_min | 1.73 | >= 1.8 | -0.04 |
| search | S6 | ripple | 0.241 | <= 0.05 | -3.82 |
| heldout | H1 | ripple | 0.158 | <= 0.05 | -2.15 |
| heldout | H2 | ripple | 0.189 | <= 0.05 | -2.79 |
| heldout | H3 | vout_max | 9.86 | <= 3.6 | -1.74 |
| heldout | H4 | ripple | 0.199 | <= 0.05 | -2.98 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3124 s |
| model calls | 51 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21241 s |
| simulation wall time | 3120 s |
| screening simulations | 1815 |
| screening wall time | 1320 s |
| value sizing wall time | 1208 s |
| designs proposed / invalid / duplicate | 151 / 0 / 0 |
| structures / passed the screen | 151 / 37 |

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
