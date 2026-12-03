# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/ga/seed7`. Stop reason: **sim_budget**. Selected design: **c0126** (ga-170).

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
| 1 | 1 | ga-001 | new_topology | 8462338318ec | screen_failed | S2 -2958116 % S4 -9570374 % S6 -4503793 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 047d56b7e0ab | screen_failed | S2 -60 % S4 -194 % S6 -89 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 8d85f3765471 | screen_failed | S2 -3739 % S4 -12091 % S6 -5490 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 214de4049344 | screen_failed | S2 -192 % S4 -621 % S6 -297 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | b339a502c4a1 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | bb5f2c1277c5 | screen_failed | S2 -120343 % S4 -389343 % S6 -183919 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 26bea3e0b612 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 03c46253b9ce | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 1b5a96f02230 | screen_failed | S2 -3158641 % S4 -10219131 % S6 -4808202 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 1e12d7c8d863 | screen_failed | S2 -6612980 % S4 -21394934 % S6 -9724970 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 786ba8af261f | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 420a6bef848a | screen_failed | S2 -2347653 % S4 -7595160 % S6 -3801394 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | b7bff2ee5db8 | screen_failed | S2 -131 % S4 -423 % S6 -209 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 3a50c7926ced | screen_failed | S2 -192 % S4 -622 % S6 -297 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 5f724d44e391 | screen_failed | S2 -2335118 % S4 -7554792 % S6 -3837059 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 1324c886f2a4 | screen_failed | S2 -119 % S4 -385 % S6 -176 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 1491e9f364ef | screen_failed | S2 -273 % S4 -884 % S6 -421 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 0e44348a7b5a | screen_failed | S2 -197 % S4 -637 % S6 -289 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 64b0f558a540 | screen_failed | S2 -2 % S4 -6 % S6 -38 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 467a52c837ad | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | f058d0f803d6 | screen_failed | S2 -54 % S4 -176 % S6 -83 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 5c802bdaba35 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | ffcd677d4b4c | screen_failed | S2 -48 % S4 -154 % S6 -79 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 4422b8b6b661 | screen_failed | S2 -67 % S4 -217 % S6 -101 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 2b55eba9f3b4 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 1a1364b25735 | screen_failed | S2 -54 % S4 -176 % S6 -115 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | c1b3e444444f | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 1aef352f7adc | screen_failed | S2 -68 % S4 -220 % S6 -101 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | b6e47ee6614d | screen_failed | S2 -2 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 38bde96a4186 | screen_failed | S2 -114 % S4 -369 % S6 -169 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | a5c8590dc50a | screen_failed | S2 -61 % S4 -193 % S6 -74 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 72744ce82728 | screen_failed | S2 -58 % S4 -186 % S6 -86 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 474d983b3233 | screen_failed | S2 -2 % S4 -6 % S6 -38 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | dc6fe6d4f644 | screen_failed | S2 -52 % S4 -168 % S6 -116 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 94c0fd7e8bd8 | screen_failed | S2 -3 % S4 -10 % S6 -31 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 5cdfc8c5d85b | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 747bbcf3111e | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | a4963c588064 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | a0946b04dc9d | screen_failed | S2 -3 % S4 -9 % S6 -56 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | e30c3f503e49 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | b07352d48098 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 4bc589f0aa67 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | a35de3f233a6 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | f940dc9a2ace | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 65d86513aa5e | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 14d4828c6e62 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | d634d3bd751a | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 739c47ec1cbd | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | eba2dc1891e3 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | d6547e26c2dd | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 616b4347dbf8 | screen_failed | S2 -1 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | d04392b909da | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 3d7b0a9594b3 | screen_failed | S2 -3260 % S4 -10546 % S6 -4794 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 56cdadfc92c9 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | e3e80fe198c3 | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 3340ccf009a3 | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 45b391d5d3d5 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 68eb036667e4 | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 97f313627449 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | d384bdb86232 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | a0dcf32f2424 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 3cd3b809bdbf | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | b9f170b82e30 | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | fabab85473c7 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | db077bde4958 | screen_failed | S2 -6573998 % S4 -21268816 % S6 -9667644 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 589738d6269a | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | de02d0fa0aa3 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | ceb1a100a16a | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 5d0313a8b9e8 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | cdd33263de13 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 9450c2b13821 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 846e85002ac1 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | de053a38654d | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | e745833785d3 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | dcff199020a9 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 72bc4fa9aa2d | screen_failed | S2 -1 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 42db4c0d650b | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | f0d60798c9b9 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 70563fafdf27 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 14918e4a9571 | screen_failed | S2 -1 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 52c5a20f76ee | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 088e68b3e934 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 3c4d4d5c85af | screen_failed | S2 -0 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | ab33f5117016 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 4dce3640a382 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 5cccc254e11d | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 0900d2486203 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | f89b616f681d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 84433aee3d63 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | e4d26b543d98 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | e7beff487ab9 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 90a53edd9fd4 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 9a9d527c0f2b | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 71c006e2c5b1 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | a094b57504bb | screen_failed | S2 -1 % S4 -2 % S6 -18 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 884ccf4fdc88 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 39d470293a08 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 7cf28093df16 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 7a763334eb80 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 7db35739bf1a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 091176fa0d36 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 8613ad4c89e1 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 83542da4f9d2 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | aeb4c4464e4f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | c4028984a2d3 | screen_failed | S2 8 % S4 17 % S6 12 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 20c0fd01d49a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 1cd3dbc8ebf9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | fb9ef9d19c6d | screen_failed | S2 -432 % S4 -1397 % S6 -670 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 98626b3375ea | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 19ec275c5b8b | screen_failed | S2 -839 % S4 -2714 % S6 -1234 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 94fdb4d9610f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 340776c4cf7e | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 1c0b5035a180 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 16ea4cd50eb1 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 2711d72ec0c0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 2d3260d3a4e0 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | c4e18db52427 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 4278a37435bd | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 9031214cda38 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | b24f484872ee | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 6c0fb30856a3 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 3def2a21fbca | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 27c309b17e21 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 8e8793d55754 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | ed90f87ad493 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | c2f2a4474b37 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 9318fe2888d7 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 4d3fc549d47b | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 152f9128e8c0 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 1832090d0812 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 81e8d1daaeb5 | screen_failed | S2 2 % S4 8 % S6 5 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 6dfc5f9aec1e | evaluated | S2 388 % S4 59 % S6 490 % | c0001 | 0/6 | -2.79 | underpower / ripple |
| 45 | 1 | ga-133 | new_topology | 2fc325ccd3cc | evaluated | S2 261 % S4 415 % S6 374 % | c0010 | 0/6 | -1.89 | underpower / overvoltage / ripple |
| 45 | 2 | ga-134 | new_topology | f9034de77f6c | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 5bd0f3fbc46d | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | a3d6b162e188 | evaluated | S2 127 % S4 94 % S6 269 % | c0019 | 0/6 | -2.16 | underpower / overvoltage / ripple |
| 46 | 2 | ga-137 | new_topology | 6af3d8c06413 | screen_failed | S2 -2 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | faeca325ba9d | evaluated | S2 235 % S4 312 % S6 394 % | c0020 | 0/6 | -1.89 | underpower / overvoltage / ripple |
| 47 | 1 | ga-139 | new_topology | 8eda0eb8def1 | screen_failed | S2 -3 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 3bf2e853708e | screen_failed | S2 5 % S4 13 % S6 9 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | e2c1a74c4e3a | evaluated | S2 245 % S4 404 % S6 357 % | c0029 | 0/6 | -1.90 | underpower / overvoltage / ripple |
| 48 | 1 | ga-142 | new_topology | 700a8be83722 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 2dde22e82e43 | screen_failed | S2 -797 % S4 -2577 % S6 -1235 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 23a0da1ebf88 | evaluated | S2 200 % S4 342 % S6 282 % | c0038 | 0/6 | -1.80 | underpower / overvoltage / ripple |
| 49 | 1 | ga-145 | new_topology | 8b521105efe5 | screen_failed | S2 8 % S4 17 % S6 12 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 5b9469483876 | evaluated | S2 258 % S4 437 % S6 369 % | c0047 | 0/6 | -1.90 | underpower / overvoltage / ripple |
| 49 | 3 | ga-147 | new_topology | 1dbb13ed8908 | evaluated | S2 287 % S4 354 % S6 510 % | c0048 | 0/6 | -1.89 | underpower / overvoltage / ripple |
| 50 | 1 | ga-148 | new_topology | ffc5d5f8f08e | screen_failed | S2 4 % S4 4 % S6 -1 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 7d916cd06746 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 8998f5cee7ed | evaluated | S2 332 % S4 532 % S6 495 % | c0057 | 0/6 | -1.76 | underpower / overvoltage / ripple |
| 51 | 1 | ga-151 | new_topology | 655a2dce6132 | screen_failed | S2 -188 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 01489dc996ba | screen_failed | S2 -35 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 48bd34aa7b1f | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 38a0e0cbe646 | screen_failed | S2 -517 % S4 -1674 % S6 -761 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 9ac6a1e62a7a | screen_failed | S2 -3 % S4 -7 % S6 -9 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 47007e7c67c7 | evaluated | S2 157 % S4 251 % S6 235 % | c0074 | 0/6 | -3.21 | underpower / overvoltage / ripple |
| 53 | 1 | ga-157 | new_topology | a4c519a981ed | screen_failed | S2 -13 % S4 -32 % S6 -10 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | fe8e6d998b2a | screen_failed | S2 -1 % S4 -2 % S6 -4 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | eeee3dd08363 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 64ba54176134 | screen_failed | S2 49 % S4 -225 % S6 73 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 7a1c6ec62dcb | evaluated | S2 226 % S4 302 % S6 377 % | c0091 | 0/6 | -1.89 | underpower / overvoltage / ripple |
| 54 | 3 | ga-162 | new_topology | 7ceb35489865 | evaluated | S2 87 % S4 122 % S6 149 % | c0092 | 0/6 | -8.43 | underpower / overvoltage / ripple |
| 55 | 1 | ga-163 | new_topology | 6ab99fbc8eaa | screen_failed | S2 -191 % S4 -616 % S6 -284 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 50142fa2a049 | screen_failed | S2 -35 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | c7da9238770b | evaluated | S2 312 % S4 489 % S6 454 % | c0101 | 0/6 | -1.81 | underpower / overvoltage / ripple |
| 56 | 1 | ga-166 | new_topology | 0132a861b57d | evaluated | S2 376 % S4 592 % S6 574 % | c0110 | 0/6 | -1.77 | underpower / overvoltage / ripple |
| 56 | 2 | ga-167 | new_topology | 1535ceddecfe | screen_failed | S2 -35 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 85333a635c2e | screen_failed | S2 -188 % S4 -609 % S6 -277 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 6a22b727785a | evaluated | S2 276 % S4 466 % S6 396 % | c0119 | 0/6 | -1.80 | underpower / overvoltage / ripple |
| 57 | 2 | ga-170 | new_topology | 05e65a9d4816 | evaluated | S2 118 % S4 190 % S6 168 % | c0120 | 0/6 | 7.32 | underpower / slow_start / not_settled / ripple |
| 57 | 3 | ga-171 | new_topology | f4f2395fdc5a | evaluated | S2 396 % S4 600 % S6 598 % | c0121 | 0/6 | -1.78 | underpower / overvoltage / ripple |
| 58 | 1 | ga-172 | new_topology | e0d108a7f02f | screen_failed | S2 -19 % S4 -60 % S6 -73 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | e96baadeb935 | screen_failed | S2 -251 % S4 -394 % S6 -360 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | ba2a0b430b21 | screen_failed | S2 -252 % S4 -394 % S6 -362 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | 783e145bc3fa | screen_failed | S2 6 % S4 17 % S6 7 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | a3eb718a0741 | evaluated | S2 591 % S4 1176 % S6 745 % | c0138 | 0/6 | -1.51 | underpower / overvoltage / ripple |
| 59 | 3 | ga-177 | new_topology | 62a368ce6e80 | evaluated | S2 216 % S4 336 % S6 319 % | c0139 | 0/6 | 4.56 | underpower / ripple |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-132 | 8 | -2.79 | -2.45 | c0008 | 0/6 |
| c0010 | ga-133 | 48 | -1.89 | -1.74 | c0059 | 0/6 |
| c0057 | ga-150 | 48 | -1.76 | -1.71 | c0111 | 0/6 |
| c0120 | ga-170 | 24 | 7.32 | 10.18 | c0126 | 0/6 |

148 designs evaluated on the search conditions, 19 distinct structures (excluding the reference).

## Selected design

**c0126**: ga-170 (origin size, topology 05e65a9d4816)

```
R1 R pzn n1 274
C1 C 0 n1 1.85e-07
R2 R pzn n5 101
R3 R 0 pzp 6.58e+05
D1 D pzp n5 DSI
C2 C out n5 8.36e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.429 | 0.439 | 20.2 | - | 0.0184 | 0.511 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.399 | 0.411 | 22.4 | - | 0.0234 | 0.52 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.03 | 2.07 | 67.2 | 0.291 | 0.188 | 5.59 | ok | ok | **FAIL** | ok | ok |
| S4 | 0.26 | 0.269 | 16.8 | - | 0.00308 | 0.221 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.45 | 0.463 | 26 | - | 0.0202 | 0.55 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.403 | 0.412 | 17.3 | - | 0.0163 | 0.379 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.35 | 0.359 | 18.7 | - | 0.00817 | 0.348 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.526 | 0.54 | 24.7 | - | 0.0406 | 0.788 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.62 | 2.67 | 93.7 | 0.18 | 0.0687 | 8.46 | ok | ok | **FAIL** | ok | ok |
| H4 | 0.482 | 0.496 | 24.1 | - | 0.0341 | 0.577 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0126: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 0.429 | >= 1.8 | -0.76 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.399 | >= 1.8 | -0.78 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | ripple | 0.0672 | <= 0.05 | -0.34 |
| search | S4 | vout_min | 0.26 | >= 1.8 | -0.86 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 0.45 | >= 1.8 | -0.75 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 0.403 | >= 1.8 | -0.78 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.35 | >= 1.8 | -0.81 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 0.526 | >= 1.8 | -0.71 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | ripple | 0.0937 | <= 0.05 | -0.87 |
| heldout | H4 | vout_min | 0.482 | >= 1.8 | -0.73 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2356 s |
| model calls | 60 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3183 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15752 s |
| simulation wall time | 2353 s |
| screening simulations | 2127 |
| screening wall time | 1309 s |
| value sizing wall time | 738 s |
| designs proposed / invalid / duplicate | 177 / 0 / 0 |
| structures / passed the screen | 177 / 19 |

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
