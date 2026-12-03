# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/ga/seed4`. Stop reason: **sim_budget**. Selected design: **c0239** (ga-120).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 2.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 2.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 60 | 47 | 1e+03 | 27 |
| S2 | search | heavy load | 60 | 60 | 47 | 470 | 27 |
| S3 | search | strong excitation, light load | 120 | 60 | 47 | 4.7e+03 | 27 |
| S4 | search | weak excitation | 40 | 60 | 47 | 2.2e+03 | 27 |
| S5 | search | low frequency | 45 | 45 | 47 | 1e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 60 | 56.4 | 1e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 50 | 60 | 47 | 1.5e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 70 | 40 | 680 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 60 | 47 | 1e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 60 | 47 | 680 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | ga-001 | new_topology | 6a981fb6cee4 | screen_failed | S2 4 % S4 -49 % S6 -42 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 5f7b4158fd68 | screen_failed | S2 -309214 % S4 -1447384 % S6 -657902 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | c4f74146b6a9 | screen_failed | S2 -294939 % S4 -1380575 % S6 -627532 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | a433f213b3b5 | screen_failed | S2 -361597 % S4 -1692582 % S6 -784686 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 54d9f0280e6a | screen_failed | S2 -265311 % S4 -1241880 % S6 -575935 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | 1a8340ab2800 | screen_failed | S2 -1938 % S4 -9070 % S6 -4123 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | f08de59953b6 | screen_failed | S2 -706 % S4 -3303 % S6 -1503 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 1c0d63bbdc95 | screen_failed | S2 -56 % S4 -264 % S6 -120 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | b138abbb4d19 | screen_failed | S2 -9 % S4 -43 % S6 -21 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 15f49d121b84 | screen_failed | S2 -318322 % S4 -1490019 % S6 -696723 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | adc1e8134d6e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 3767e3ba4e2e | screen_failed | S2 -9996 % S4 -46791 % S6 -21816 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | b695fb9e0261 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 73b9d652b8fa | screen_failed | S2 -7 % S4 -36 % S6 -15 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 7c14a33b110a | screen_failed | S2 -10 % S4 -51 % S6 -52 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 2698f34396f0 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | ab6eedaae9d6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 351e894c1300 | screen_failed | S2 -7 % S4 -35 % S6 -15 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | e5db7776db27 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 7114d7dae38c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 5571f4f9a07a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 526d26332dd2 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | a1cdd8ea0680 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | ba9c6127485b | screen_failed | S2 -7 % S4 -36 % S6 -15 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 151d679dee69 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 85ffd9068515 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 8b1a916b2b77 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 0ae178aed98c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 869c9588d3ec | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 50a428a022da | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 675140f094d3 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | c0aefaefd4ef | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 86e88e5a3cb4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | ecebf226e4e8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | b7374f624c62 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | b11bb30c0e09 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 2b9a5801031c | screen_failed | S2 -280016 % S4 -1310711 % S6 -607820 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 43c9ddad049e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | b0a722723c38 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 583d8c05b06c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 7d635628be2d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 00087e494219 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 240f5498ac7d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 832e09249998 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | fada4b46eab7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | a6632aa933c3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 5c2c1ec8159e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 29e79f4b0336 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | c60f1302e469 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 64ce2142d4da | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | a7edaaac014a | screen_failed | S2 -562 % S4 -2633 % S6 -1200 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 0d184df3a9db | evaluated | S2 91 % S4 269 % S6 141 % | c0001 | 0/6 | 5.32 | underpower / overvoltage / ripple |
| 18 | 2 | ga-053 | new_topology | 500f95bc6f63 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 62eae3c9fc41 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 704f2d634240 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | dd41902d1cc9 | evaluated | S2 95 % S4 281 % S6 148 % | c0010 | 0/6 | 5.26 | underpower / overvoltage / ripple |
| 19 | 3 | ga-057 | new_topology | 61dbd3c2e2d2 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | e9d081f5e2c1 | screen_failed | S2 -8 % S4 -39 % S6 -18 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 8644abcc48de | evaluated | S2 91 % S4 265 % S6 140 % | c0019 | 0/6 | 5.31 | underpower / overvoltage / ripple |
| 20 | 3 | ga-060 | new_topology | ed35a86f1761 | evaluated | S2 98 % S4 292 % S6 161 % | c0020 | 0/6 | -5.87 | underpower / overvoltage / not_settled / ripple |
| 21 | 1 | ga-061 | new_topology | 70b6050e4607 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | c969b64a9d94 | screen_failed | S2 -68 % S4 -317 % S6 -145 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | f6eb54a572d1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | e93b2ac5c952 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 1cc604738634 | evaluated | S2 97 % S4 350 % S6 205 % | c0037 | 0/6 | 1.56 | overvoltage / ripple / underpower |
| 22 | 3 | ga-066 | new_topology | 33606c6a517c | evaluated | S2 106 % S4 295 % S6 165 % | c0038 | 0/6 | 7.45 | underpower / ripple |
| 23 | 1 | ga-067 | new_topology | 9d39dd11e5f7 | evaluated | S2 89 % S4 258 % S6 135 % | c0047 | 0/6 | 5.32 | underpower / overvoltage / ripple |
| 23 | 2 | ga-068 | new_topology | 39098d8082bd | evaluated | S2 99 % S4 354 % S6 209 % | c0048 | 0/6 | 2.57 | overvoltage / ripple / underpower |
| 23 | 3 | ga-069 | new_topology | 4c8fa2aa0580 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | e5ba174c78f2 | evaluated | S2 90 % S4 266 % S6 139 % | c0057 | 0/6 | 4.85 | underpower / overvoltage / ripple |
| 24 | 2 | ga-071 | new_topology | aee865892bfd | screen_failed | S2 -19 % S4 -30 % S6 -17 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | cbba83966ae1 | evaluated | S2 197 % S4 586 % S6 337 % | c0058 | 0/6 | 5.32 | underpower / overvoltage / ripple |
| 25 | 1 | ga-073 | new_topology | 155fcf588701 | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 9dbf68dfe573 | evaluated | S2 69 % S4 205 % S6 114 % | c0067 | 0/6 | -5.39 | underpower / overvoltage / not_settled / ripple |
| 25 | 3 | ga-075 | new_topology | 85412f4ffb04 | evaluated | S2 83 % S4 245 % S6 125 % | c0068 | 0/6 | 5.31 | underpower / overvoltage / ripple |
| 26 | 1 | ga-076 | new_topology | 28ae9f738105 | evaluated | S2 83 % S4 246 % S6 114 % | c0077 | 0/6 | -2.41 | underpower / ripple |
| 26 | 2 | ga-077 | new_topology | bf72b89a6ed0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 26dba0e3d899 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 2cfad33aae2a | evaluated | S2 174 % S4 528 % S6 290 % | c0086 | 0/6 | 6.98 | underpower / overvoltage / ripple |
| 27 | 2 | ga-080 | new_topology | 325bff37ce63 | screen_failed | S2 -331 % S4 -1031 % S6 -666 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 6d39d3b10a7a | screen_failed | S2 8 % S4 23 % S6 11 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 655869f0b4d9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 07a1bda6f1c3 | evaluated | S2 120 % S4 357 % S6 196 % | c0095 | 0/6 | 4.90 | underpower / overvoltage / ripple |
| 28 | 3 | ga-084 | new_topology | 79d3dec57ee6 | evaluated | S2 93 % S4 273 % S6 118 % | c0096 | 0/6 | 7.89 | underpower / ripple |
| 29 | 1 | ga-085 | new_topology | c69171abcdfb | evaluated | S2 130 % S4 384 % S6 226 % | c0105 | 0/6 | 4.86 | underpower / overvoltage / ripple |
| 29 | 2 | ga-086 | new_topology | ff88fde98dab | screen_failed | S2 6 % S4 16 % S6 -11 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | f478a6136e5b | evaluated | S2 127 % S4 376 % S6 222 % | c0106 | 0/6 | 3.94 | underpower / overvoltage / ripple |
| 30 | 1 | ga-088 | new_topology | 917fb331338b | evaluated | S2 93 % S4 269 % S6 143 % | c0115 | 0/6 | 5.40 | underpower / overvoltage / ripple |
| 30 | 2 | ga-089 | new_topology | 9eaefb1142e5 | evaluated | S2 103 % S4 305 % S6 174 % | c0116 | 0/6 | 7.88 | underpower / ripple |
| 30 | 3 | ga-090 | new_topology | 403b8f28c651 | screen_failed | S2 3 % S4 7 % S6 4 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 5ab8baee2108 | evaluated | S2 103 % S4 306 % S6 177 % | c0125 | 0/6 | 7.86 | underpower / ripple |
| 31 | 2 | ga-092 | new_topology | 763bcb280c9a | screen_failed | S2 -447137 % S4 -2092985 % S6 -951357 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 4a2406094e7e | evaluated | S2 166 % S4 491 % S6 285 % | c0126 | 0/6 | 2.82 | underpower / overvoltage / ripple |
| 32 | 1 | ga-094 | new_topology | 3ef310c06d5b | screen_failed | S2 -1 % S4 -5 % S6 -8 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 1922fd7975bb | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 62d95b5f6d17 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 08a2d0e1b7b9 | evaluated | S2 170 % S4 516 % S6 282 % | c0143 | 0/6 | 5.48 | underpower / overvoltage / ripple |
| 33 | 2 | ga-098 | new_topology | 4357b43a304e | evaluated | S2 153 % S4 453 % S6 260 % | c0144 | 0/6 | 2.91 | underpower / overvoltage / ripple |
| 33 | 3 | ga-099 | new_topology | c7739c3e339d | screen_failed | S2 36 % S4 90 % S6 7 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 3785f5541acf | evaluated | S2 215 % S4 641 % S6 403 % | c0153 | 0/6 | 2.81 | underpower / overvoltage / ripple |
| 34 | 2 | ga-101 | new_topology | a2756af93616 | screen_failed | S2 -2 % S4 -7 % S6 -11 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | b2ff1026c7f9 | evaluated | S2 68 % S4 186 % S6 96 % | c0154 | 0/6 | 2.15 | underpower / ripple |
| 35 | 1 | ga-103 | new_topology | 2cd5fc0c2b3c | evaluated | S2 174 % S4 515 % S6 315 % | c0163 | 0/6 | -10.85 | underpower / ripple |
| 35 | 2 | ga-104 | new_topology | 97f0af8ca153 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | dbddfacd30a8 | evaluated | S2 90 % S4 268 % S6 140 % | c0164 | 0/6 | 7.97 | underpower / ripple |
| 36 | 1 | ga-106 | new_topology | b528cdee762f | evaluated | S2 93 % S4 283 % S6 146 % | c0173 | 0/6 | -5.49 | pinned / underpower |
| 36 | 2 | ga-107 | new_topology | 5ead3d93ab90 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | a6966823b9ee | screen_failed | S2 2 % S4 7 % S6 1 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | dc4e4f9587ad | evaluated | S2 108 % S4 319 % S6 184 % | c0182 | 0/6 | 7.75 | underpower / ripple |
| 37 | 2 | ga-110 | new_topology | c0c80ba78e75 | evaluated | S2 104 % S4 294 % S6 161 % | c0183 | 0/6 | 7.64 | underpower / ripple |
| 37 | 3 | ga-111 | new_topology | 6c0cd8f23c7b | evaluated | S2 104 % S4 298 % S6 162 % | c0184 | 0/6 | 7.69 | underpower / ripple |
| 38 | 1 | ga-112 | new_topology | ff909b2499b4 | screen_failed | S2 47 % S4 140 % S6 71 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | c8b995771c8d | screen_failed | S2 -11 % S4 -54 % S6 -26 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 6ca3ba09c0eb | evaluated | S2 191 % S4 519 % S6 295 % | c0193 | 0/6 | 2.84 | underpower / overvoltage / ripple |
| 39 | 1 | ga-115 | new_topology | 60186ce606b3 | screen_failed | S2 -3 % S4 -12 % S6 -5 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 76dff823d915 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 2f3d6e2d3b41 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 229d792ae211 | evaluated | S2 123 % S4 353 % S6 212 % | c0210 | 0/6 | 7.36 | underpower / ripple |
| 40 | 2 | ga-119 | new_topology | 34aad955e5b1 | evaluated | S2 65 % S4 196 % S6 90 % | c0211 | 0/6 | 0.11 | underpower / ripple |
| 40 | 3 | ga-120 | new_topology | f3dcf2c516b5 | evaluated | S2 94 % S4 277 % S6 162 % | c0212 | 0/6 | 8.26 | underpower / ripple |
| 41 | 1 | ga-121 | new_topology | 40e9284715ca | evaluated | S2 183 % S4 529 % S6 320 % | c0221 | 0/6 | 7.56 | underpower / ripple |
| 41 | 2 | ga-122 | new_topology | 6d592135286e | evaluated | S2 79 % S4 217 % S6 130 % | c0222 | 0/6 | 5.44 | underpower / ripple |
| 41 | 3 | ga-123 | new_topology | 60d8f8c5cf40 | evaluated | S2 157 % S4 453 % S6 267 % | c0223 | 0/6 | -7.05 | underpower / ripple |
| 42 | 1 | ga-124 | new_topology | d179dc0ecb1f | screen_failed | S2 20 % S4 13 % S6 17 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 0a8fd2ec0ec2 | evaluated | S2 128 % S4 347 % S6 217 % | c0232 | 0/6 | 1.77 | underpower / ripple |
| 42 | 3 | ga-126 | new_topology | fe876b00a542 | evaluated | S2 115 % S4 336 % S6 202 % | c0233 | 0/6 | 7.77 | underpower / ripple |
| 43 | 1 | ga-127 | new_topology | 8daaf22d38ec | evaluated | S2 99 % S4 284 % S6 141 % | c0242 | 0/6 | 7.87 | underpower / ripple |
| 43 | 2 | ga-128 | new_topology | 9f4d0a1cf862 | screen_failed | S2 42 % S4 121 % S6 61 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 54e00217a625 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-052 | 48 | 5.32 | 7.54 | c0050 | 0/6 |
| c0038 | ga-066 | 48 | 7.45 | 8.95 | c0069 | 0/6 |
| c0096 | ga-084 | 48 | 7.89 | 8.18 | c0156 | 0/6 |
| c0164 | ga-105 | 48 | 7.97 | 8.44 | c0214 | 0/6 |
| c0212 | ga-120 | 8 | 8.26 | 9.56 | c0239 | 0/6 |

243 designs evaluated on the search conditions, 42 distinct structures (excluding the reference).

## Selected design

**c0239**: ga-120 (origin size, topology f3dcf2c516b5)

```
R1 R pzn n1 7.14e+04
D1 D pzp n1 DSI
D2 D 0 pzp DSCH
C1 C n3 out 5.79e-06
D3 D pzp n3 DZ33
C2 C n4 n3 4.7e-05
R2 R pzn n4 4.19e+05
R3 R 0 n4 1.95e+07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.39 | 3.19 | 3.1e+03 | 0.0141 | 3.58 | 10.6 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.03 | 2.7 | 2.62e+03 | 0.0319 | 4.4 | 12.8 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.87 | 3.29 | 3.52e+03 | 0.012 | 1.26 | 68 | **FAIL** | ok | **FAIL** | ok | ok |
| S4 | 1.25 | 3.04 | 3.1e+03 | 0.0156 | 1.33 | 2.63 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.4 | 3.19 | 3.1e+03 | 0.0184 | 3.59 | 17.1 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.19 | 3.17 | 3.62e+03 | 0.0152 | 3.18 | 6.77 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.38 | 3.19 | 3.18e+03 | 0.0145 | 2.35 | 5.67 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.36 | 3.19 | 3e+03 | 0.012 | 5.05 | 17.4 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 1.91 | 3.2 | 3.37e+03 | 0.0119 | 0.582 | 97.5 | **FAIL** | ok | **FAIL** | ok | ok |
| H4 | 1.19 | 3.24 | 3.68e+03 | 0.0145 | 4.86 | 12.4 | **FAIL** | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0239: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.39 | >= 2.5 | -0.44 |
| search | S1 | ripple | 3.1 | <= 0.05 | -61.00 |
| search | S2 | vout_min | 1.03 | >= 2.5 | -0.59 |
| search | S2 | ripple | 2.62 | <= 0.05 | -51.41 |
| search | S3 | vout_min | 1.87 | >= 2.5 | -0.25 |
| search | S3 | ripple | 3.52 | <= 0.05 | -69.39 |
| search | S4 | vout_min | 1.25 | >= 2.5 | -0.50 |
| search | S4 | ripple | 3.1 | <= 0.05 | -61.05 |
| search | S5 | vout_min | 1.4 | >= 2.5 | -0.44 |
| search | S5 | ripple | 3.1 | <= 0.05 | -60.92 |
| search | S6 | vout_min | 1.19 | >= 2.5 | -0.52 |
| search | S6 | ripple | 3.62 | <= 0.05 | -71.32 |
| heldout | H1 | vout_min | 1.38 | >= 2.5 | -0.45 |
| heldout | H1 | ripple | 3.18 | <= 0.05 | -62.51 |
| heldout | H2 | vout_min | 1.36 | >= 2.5 | -0.46 |
| heldout | H2 | ripple | 3 | <= 0.05 | -59.10 |
| heldout | H3 | vout_min | 1.91 | >= 2.5 | -0.24 |
| heldout | H3 | ripple | 3.37 | <= 0.05 | -66.36 |
| heldout | H4 | vout_min | 1.19 | >= 2.5 | -0.53 |
| heldout | H4 | ripple | 3.68 | <= 0.05 | -72.65 |
| heldout | H4 | settled | 0.0208 | <= 0.02 | -0.04 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3673 s |
| model calls | 43 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22622 s |
| simulation wall time | 3670 s |
| screening simulations | 1551 |
| screening wall time | 1805 s |
| value sizing wall time | 1326 s |
| designs proposed / invalid / duplicate | 129 / 0 / 0 |
| structures / passed the screen | 129 / 42 |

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
