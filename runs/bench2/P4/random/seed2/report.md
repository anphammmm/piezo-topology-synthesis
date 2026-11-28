# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P4/random/seed2`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -362890 % S4 -533662 % S6 -112456 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 547a697fdb7a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -322502 % S4 -474268 % S6 -102896 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | fce7e75218a6 | screen_failed | S2 -33 % S4 -48 % S6 -14 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 714ba2f5010f | screen_failed | S2 -81 % S4 -119 % S6 -40 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | cdeee3a3144d | screen_failed | S2 -176 % S4 -259 % S6 -135 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 930307206cf8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 3c1893acad39 | screen_failed | S2 -652682 % S4 -959827 % S6 -191969 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 57e9a5e798e8 | screen_failed | S2 -617329 % S4 -907836 % S6 -181659 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 92aa7286aed1 | screen_failed | S2 -51 % S4 -76 % S6 -24 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 68062567e1a1 | screen_failed | S2 -278738 % S4 -409909 % S6 -89000 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 1f6cd5b5aaa9 | screen_failed | S2 -206 % S4 -303 % S6 -117 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 4f975407b3c8 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 425242cd12a9 | screen_failed | S2 -1 % S4 -31 % S6 -34 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | c22294ce8c38 | screen_failed | S2 -306 % S4 -460 % S6 -175 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | efa6b8f84535 | screen_failed | S2 -534714 % S4 -786344 % S6 -165534 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 84a5ca4a39d2 | screen_failed | S2 -21 % S4 -31 % S6 -10 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 43fab03bbc16 | screen_failed |  | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | d1788829cbe6 | screen_failed | S2 -114150 % S4 -167867 % S6 -48227 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 49e23b502ad0 | screen_failed | S2 -334362 % S4 -491710 % S6 -98356 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | c09a28e79ff1 | screen_failed | S2 -1094 % S4 -1609 % S6 -430 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 61ada920d30f | screen_failed | S2 -531900 % S4 -782207 % S6 -164666 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | fe684d314d41 | screen_failed | S2 1 % S4 1 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 951b92f327f7 | screen_failed | S2 -25 % S4 -33 % S6 -10 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 97dd7d60aa57 | screen_failed | S2 -5 % S4 -8 % S6 -49 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | d2830b0c885e | screen_failed | S2 -114180 % S4 -167912 % S6 -48232 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 094facc9b71d | screen_failed | S2 -17540 % S4 -25822 % S6 -5644 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | a6190eac3b5a | screen_failed | S2 -7889 % S4 -11602 % S6 -2320 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 687fcd0bbbb1 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | d84cf25bfff1 | screen_failed | S2 -223143 % S4 -328153 % S6 -69831 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 6b7ab583022f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 1674d2b33a81 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | a6c51e10fee4 | screen_failed | S2 -327954 % S4 -482286 % S6 -100302 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 9f35838ce9db | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 3ac02f121f4e | screen_failed | S2 -147 % S4 -216 % S6 -80 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | eba0ffbe0f9f | screen_failed | S2 -505398 % S4 -743232 % S6 -148646 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 107d2a1e5441 | screen_failed | S2 -219077 % S4 -322172 % S6 -64435 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 7b573ba7400c | screen_failed | S2 -25 % S4 -36 % S6 -7 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 33725e0db6ab | screen_failed | S2 -613961 % S4 -902884 % S6 -180578 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | a395409362d7 | screen_failed | S2 -114220 % S4 -167957 % S6 -48254 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | fc0008ed1ed1 | screen_failed | S2 -149587 % S4 -219981 % S6 -43996 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | a958295dce82 | screen_failed | S2 -42 % S4 -62 % S6 -5 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | a3173d5383bc | screen_failed | S2 -21 % S4 -31 % S6 -11 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 5a00b37a100d | screen_failed | S2 -313 % S4 -460 % S6 -178 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 6f2e147de296 | screen_failed | S2 -457486 % S4 -672773 % S6 -134578 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 2634af66f316 | screen_failed | S2 -407033 % S4 -598572 % S6 -129751 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 126ed070916c | screen_failed | S2 -641447 % S4 -943304 % S6 -188666 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 7cd66fd35d04 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 96bf5d02fb7a | screen_failed | S2 -3040 % S4 -4471 % S6 -1849 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 6764a10e7233 | screen_failed | S2 -97014 % S4 -142668 % S6 -52549 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | b22b27a9d060 | screen_failed | S2 -662727 % S4 -974599 % S6 -194920 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | e3de987f2607 | screen_failed | S2 -16 % S4 -24 % S6 12 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | a0b4f0344d3b | screen_failed | S2 -661139 % S4 -972263 % S6 -194454 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 39582de6a6c4 | screen_failed | S2 -666077 % S4 -979525 % S6 -195905 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | f10fb8d1752d | screen_failed | S2 -30217 % S4 -44447 % S6 -9465 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | f960e05d05d1 | screen_failed | S2 -389463 % S4 -572740 % S6 -124123 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | c19929fffeb2 | screen_failed | S2 -1 % S4 -2 % S6 8 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 83ffd4bc7244 | screen_failed | S2 -1589 % S4 -2337 % S6 -1084 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 9b4744d1758c | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 51572b1c077f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 4fc0d216dfe6 | screen_failed | S2 -296687 % S4 -436305 % S6 -105325 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 9319f5165048 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 1d4456b6e3c3 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 87e9da98603b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 779cfded0f9b | screen_failed | S2 -30 % S4 -41 % S6 -12 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 70b95633f300 | screen_failed | S2 -403117 % S4 -592820 % S6 -134816 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 4b1502dfc9a0 | screen_failed | S2 -220836 % S4 -324752 % S6 -78509 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | f77c44eb2452 | screen_failed | S2 -274242 % S4 -403297 % S6 -85579 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 3bdc17b9657d | screen_failed | S2 -44755 % S4 -65816 % S6 -14108 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | f316ac8a44f0 | screen_failed | S2 -43629 % S4 -64162 % S6 -27845 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 453689af5b91 | screen_failed | S2 -654256 % S4 -962147 % S6 -192428 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 9a95cbd27483 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | ccb37bcefce9 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | e5d727b5b856 | screen_failed | S2 -337 % S4 -553 % S6 -194 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 0003e83ac557 | screen_failed | S2 -26 % S4 -38 % S6 -9 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 7886a0eec794 | screen_failed |  | - | - | - | sim_failed |
| 26 | 2 | random-077 | new_topology | 3f5aa8a9a6b6 | screen_failed | S2 -1183 % S4 -1739 % S6 -503 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 7f35de8d8acb | screen_failed | S2 -665515 % S4 -978699 % S6 -195853 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | a1eae5c4dfb8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 0198994c3121 | screen_failed | S2 -118 % S4 -179 % S6 -110 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | a35849c7bd60 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 9fea28f438f7 | screen_failed | S2 -112289 % S4 -165131 % S6 -47405 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 135dc990a462 | screen_failed | S2 78 % S4 76 % S6 34 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 53d2781e545e | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 11c3dbac1073 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | becea8499125 | screen_failed | S2 -413 % S4 -582 % S6 -139 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 1070a8d0df25 | screen_failed | S2 -319309 % S4 -469572 % S6 -99745 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | a273ae8c3f45 | screen_failed | S2 -67 % S4 -96 % S6 -30 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 0b25194df1a3 | screen_failed | S2 -557 % S4 -812 % S6 -293 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | d4b52a9ddf09 | screen_failed | S2 -3113 % S4 -4556 % S6 -1837 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 85c76cf0c08c | screen_failed | S2 -398355 % S4 -585816 % S6 -126991 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 41d8a8ef5a3e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 76efcdc4bb22 | screen_failed | S2 -578939 % S4 -851384 % S6 -170278 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 4d4a096c4de9 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 46e4efd6b613 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 2af200826911 | screen_failed | S2 -670636 % S4 -986229 % S6 -197246 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 9edb27c09511 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | a4223351c151 | screen_failed | S2 -647595 % S4 -952346 % S6 -190523 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | a1a50786a641 | screen_failed | S2 -668257 % S4 -982730 % S6 -196546 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | cd8447fed3bf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | e953872eb3cb | screen_failed | S2 0 % S4 -8 % S6 0 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 4d0dac5a53c8 | screen_failed | S2 -297821 % S4 -437972 % S6 -105001 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | c97451428606 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | ba5be3e5c008 | screen_failed | S2 -66 % S4 -97 % S6 -35 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 8e19f9ba4cdc | screen_failed | S2 -3725 % S4 -5478 % S6 -1096 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 49cf16e07d99 | screen_failed | S2 -419030 % S4 -616220 % S6 -139708 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 5f25b80876e1 | screen_failed | S2 -128 % S4 -190 % S6 -120 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 54a05bd82856 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | eb9d539d9c65 | screen_failed | S2 -385094 % S4 -566315 % S6 -122805 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 8a3d62764f03 | screen_failed | S2 -3983 % S4 -5858 % S6 -2338 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | e6c376528ef4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 407e7941d591 | screen_failed | S2 -410002 % S4 -602944 % S6 -130698 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 7a2185771fa2 | screen_failed | S2 -477220 % S4 -701794 % S6 -143308 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 3825aecc7a29 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | bc651ba55200 | screen_failed | S2 -635571 % S4 -934663 % S6 -186933 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 91151f19b425 | screen_failed | S2 -467814 % S4 -687962 % S6 -137592 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 4f66b56845e2 | screen_failed | S2 -664260 % S4 -976854 % S6 -195371 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | 8f3d781fc5ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 85b3106fabf8 | screen_failed | S2 -89 % S4 -179 % S6 -42 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 5400936b1364 | screen_failed | S2 -393 % S4 -578 % S6 -226 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | d6379723941b | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | ff7f807b9944 | screen_failed | S2 -421 % S4 -638 % S6 -243 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | d84805060ef8 | screen_failed | S2 -496336 % S4 -729907 % S6 -153680 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | a11c33887e68 | screen_failed | S2 -399504 % S4 -587504 % S6 -127113 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 7d5579a2f3e4 | screen_failed | S2 -633897 % S4 -932201 % S6 -186440 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | da651247960c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | e090a0c60e4f | screen_failed | S2 -91550 % S4 -134651 % S6 -49664 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | d82a35987514 | screen_failed | S2 -2430 % S4 -3574 % S6 -1427 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 5f6b14dbaf84 | screen_failed | S2 -1285 % S4 -1889 % S6 -380 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 22e94c238e8a | screen_failed | S2 -663374 % S4 -975549 % S6 -195110 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 8fb2e92f48d6 | screen_failed | S2 -32 % S4 -47 % S6 -6 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 7fdc69c203f4 | screen_failed | S2 -665849 % S4 -979188 % S6 -195838 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 0756924bf7c8 | screen_failed | S2 -558929 % S4 -821954 % S6 -164395 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 38432c35f5d1 | screen_failed | S2 -587878 % S4 -864527 % S6 -172905 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | c7a926564050 | screen_failed | S2 -21 % S4 -32 % S6 -7 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | e4008840c8fd | screen_failed | S2 -164 % S4 -242 % S6 -48 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | e132bf8840a9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 463aefb55a99 | screen_failed | S2 -657366 % S4 -966715 % S6 -193343 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | b05d2b1bdf5f | screen_failed | S2 -87 % S4 -135 % S6 -49 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | b2148d35f783 | screen_failed | S2 -155 % S4 -232 % S6 -70 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 228815155226 | screen_failed | S2 -667750 % S4 -981985 % S6 -196397 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 1b54258a8bed | screen_failed | S2 -638267 % S4 -938628 % S6 -187726 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 455250562dde | screen_failed | S2 -184 % S4 -271 % S6 -103 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | f7e22a9c5978 | screen_failed | S2 -10042 % S4 -14768 % S6 -3182 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 7a5511697f2a | screen_failed | S2 -217915 % S4 -320462 % S6 -77742 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | d71afe378578 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | c5e2f8ccaa65 | screen_failed | S2 -278739 % S4 -409910 % S6 -89002 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 7d7bd6c86a01 | screen_failed | S2 -544927 % S4 -801363 % S6 -163468 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | a91429e3f127 | screen_failed | S2 -666322 % S4 -979886 % S6 -195977 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | e8e6d359e694 | screen_failed | S2 -436 % S4 -642 % S6 -298 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 8c889a6a5615 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 8532bd38ada2 | screen_failed | S2 -648657 % S4 -953911 % S6 -190781 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | fa4cb3ef73d6 | screen_failed | S2 -538507 % S4 -791923 % S6 -158385 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | fa318823a3ab | screen_failed | S2 -21 % S4 -31 % S6 -55 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | b2567634b4b0 | screen_failed | S2 -24854 % S4 -36607 % S6 -7316 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | d2dccc40fc1a | screen_failed | S2 -655874 % S4 -964521 % S6 -192925 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | d8c0cc3eb0fa | screen_failed | S2 -397693 % S4 -584842 % S6 -126781 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 7abde1537a37 | screen_failed | S2 -20 % S4 -29 % S6 -12 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 13c11830734d | screen_failed | S2 -3 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | aac71a20c80a | screen_failed | S2 -312704 % S4 -459859 % S6 -97692 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | 36aa9a9fca86 | screen_failed | S2 -119 % S4 -177 % S6 -69 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 0172c2544214 | screen_failed | S2 -658649 % S4 -968602 % S6 -193722 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | c21f433279b9 | screen_failed | S2 -50805 % S4 -74724 % S6 -16411 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | bb5cd3003d47 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 34f0bde898d2 | screen_failed | S2 -358608 % S4 -527365 % S6 -111096 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | ae59bd5b7fdf | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 8a6c23b7d821 | screen_failed | S2 -481153 % S4 -707586 % S6 -141596 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | a24f223eddda | screen_failed | S2 -322368 % S4 -474071 % S6 -100701 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 6c6264aa5825 | screen_failed | S2 -263955 % S4 -388169 % S6 -82585 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | af772600dbb7 | screen_failed | S2 -533488 % S4 -784540 % S6 -165156 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 91cab4d36c3e | screen_failed | S2 -89 % S4 -131 % S6 -51 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 380ec8969dab | screen_failed | S2 -110 % S4 -161 % S6 -36 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | d098d6604a88 | screen_failed | S2 -21 % S4 -31 % S6 -55 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 3b1a8d9bdaff | screen_failed | S2 -27 % S4 -41 % S6 -9 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | b43fd5980ab6 | screen_failed | S2 -115328 % S4 -169600 % S6 -34251 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 9505aa236168 | screen_failed | S2 -539711 % S4 -793693 % S6 -158737 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 9d6aaa39183f | screen_failed | S2 -535916 % S4 -788111 % S6 -157624 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | e384d2978742 | screen_failed | S2 -706 % S4 -1038 % S6 -411 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 90d0bcaafbaa | screen_failed | S2 -29 % S4 -43 % S6 -12 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 421440dca05b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 0787587c172a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | 81d2010d967d | screen_failed |  | - | - | - | sim_failed |
| 61 | 3 | random-183 | new_topology | 5d26f50806cc | screen_failed | S2 -55624 % S4 -81801 % S6 -26517 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 0c7036fd8cbe | screen_failed | S2 -291928 % S4 -429306 % S6 -92858 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 74e53fe428ac | screen_failed | S2 -438648 % S4 -645070 % S6 -135955 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | ade1e211b30a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 32ed2f8cac70 | screen_failed | S2 -617577 % S4 -908201 % S6 -181640 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 695c534cebed | screen_failed | S2 -574267 % S4 -844510 % S6 -169148 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 589b23f388d9 | screen_failed | S2 -665656 % S4 -978906 % S6 -195782 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 6185499398fc | screen_failed | S2 -8165 % S4 -12051 % S6 -5048 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | af6a74875b25 | screen_failed | S2 -545 % S4 -873 % S6 -297 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 8699ab06973c | screen_failed | S2 -147 % S4 -212 % S6 -66 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 5b1ce1e4c3ea | screen_failed | S2 -665159 % S4 -978175 % S6 -195635 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 9a084e798a4e | evaluated | S2 54 % S4 93 % S6 54 % | c0001 | 0/6 | 0.35 | underpower / ripple |
| 65 | 3 | random-195 | new_topology | 95968ff4c4e7 | screen_failed | S2 -666944 % S4 -980801 % S6 -196160 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | da14a6987240 | screen_failed | S2 -28 % S4 -39 % S6 -8 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 4380b2ff4cae | screen_failed | S2 -318663 % S4 -468634 % S6 -99559 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 27b8758ecb7f | screen_failed | S2 49 % S4 22 % S6 35 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 38069cba266b | screen_failed | S2 -130 % S4 -192 % S6 -71 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 40e31c44ecf5 | screen_failed | S2 -22 % S4 -32 % S6 -55 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 68e6a4d394df | screen_failed | S2 -467172 % S4 -687018 % S6 -137404 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 7e8d747d1474 | screen_failed | S2 -1534 % S4 -2286 % S6 -897 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | e58be1df75b9 | screen_failed | S2 -23 % S4 -33 % S6 -8 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 0fdd2ff8988f | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | d29894b32c27 | screen_failed | S2 -664969 % S4 -977896 % S6 -195579 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 8003d77a8be3 | screen_failed | S2 -521278 % S4 -766585 % S6 -161390 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 93d9f574a009 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 77a9928d9e13 | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 0e35855d3d61 | screen_failed | S2 -2 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | a91ca0120eee | screen_failed | S2 10 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 93d1d6905289 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | ad3ef77605bb | screen_failed | S2 -660778 % S4 -971732 % S6 -194347 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 276282ebe8a9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 1808c59877a5 | screen_failed | S2 -668948 % S4 -983747 % S6 -196749 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 7bdaeb87f5ee | screen_failed | S2 -51 % S4 -76 % S6 -25 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 744ddf87b2d7 | screen_failed | S2 -2253 % S4 -3313 % S6 -710 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | b76d7c860eff | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 45684f9eeedd | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 525dd8c13a94 | screen_failed | S2 -654981 % S4 -963208 % S6 -192643 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 64fabbeee20e | screen_failed | S2 -661400 % S4 -972647 % S6 -194535 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 3aca91ba32ee | screen_failed | S2 -328620 % S4 -483264 % S6 -104839 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 885763348a7c | screen_failed | S2 -665667 % S4 -978922 % S6 -195785 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | 2bff48ea9600 | screen_failed | S2 -200428 % S4 -294748 % S6 -60530 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 8244a8f383dc | screen_failed | S2 -438571 % S4 -644958 % S6 -129017 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 2c1a08df9404 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 9389ae31b17d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 11f40b660cee | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 4895b8b897bf | screen_failed | S2 -737 % S4 -1084 % S6 -427 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | c2b89e40a827 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 4251fc310917 | screen_failed | S2 -590 % S4 -867 % S6 -210 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 5f128f11c009 | screen_failed | S2 -4 % S4 -5 % S6 -6 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 5568649ffd72 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 05822f5bad15 | screen_failed | S2 -1694 % S4 -2490 % S6 -3842 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 4805764814be | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | 8e6b7f0a6a60 | screen_failed | S2 -21 % S4 -32 % S6 -9 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | 29cfe443ae04 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | c8919d4b57ba | screen_failed | S2 -659025 % S4 -969155 % S6 -193831 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 3562b645cb35 | screen_failed | S2 -40170 % S4 -59035 % S6 -12552 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | f7b4139ecc67 | screen_failed | S2 -559415 % S6 -164532 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | da9250943f5b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | 5690636192bc | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 04d5131f362c | screen_failed | S2 -4654 % S4 -6844 % S6 -2732 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 70d63ea46d24 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | ead93c73c583 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 6ece1b77a6f5 | screen_failed | S2 -665392 % S4 -978516 % S6 -195704 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | fc7c24db0a41 | screen_failed | S2 -545247 % S4 -801830 % S6 -160542 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 369d9da71d32 | screen_failed |  | - | - | - | sim_failed |
| 83 | 2 | random-248 | new_topology | db8fb0f12d7b | screen_failed | S2 -580062 % S4 -853032 % S6 -170607 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 3f1b19925b8d | screen_failed | S2 -298 % S4 -495 % S6 -170 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

2 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 38 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 88 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.022 | <= 0.02 | -0.10 |
| search | S2 | ripple | 0.0831 | <= 0.05 | -0.66 |
| search | S2 | startup | 0.518 | <= 0.4 | -0.30 |
| search | S2 | settled | 0.0873 | <= 0.02 | -3.37 |
| search | S3 | vout_max | 4.21 | <= 3.6 | -0.17 |
| search | S3 | settled | 0.0314 | <= 0.02 | -0.57 |
| search | S4 | vout_min | 1.79 | >= 1.8 | -0.00 |
| search | S4 | ripple | 0.0571 | <= 0.05 | -0.14 |
| search | S4 | startup | 0.759 | <= 0.4 | -0.90 |
| search | S4 | settled | 0.0621 | <= 0.02 | -2.10 |
| search | S5 | vout_min | 1.74 | >= 1.8 | -0.04 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 1.55 | >= 1.8 | -0.14 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | startup | 0.412 | <= 0.4 | -0.03 |
| heldout | H1 | settled | 0.0361 | <= 0.02 | -0.80 |
| heldout | H3 | vout_max | 4.95 | <= 3.6 | -0.38 |
| heldout | H3 | settled | 0.0381 | <= 0.02 | -0.90 |
| heldout | H4 | vout_min | 1.63 | >= 1.8 | -0.10 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0378 | <= 0.02 | -0.89 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3100 s |
| model calls | 83 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18162 s |
| simulation wall time | 3098 s |
| screening simulations | 2991 |
| screening wall time | 2943 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 249 / 0 / 0 |
| structures / passed the screen | 249 / 1 |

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
