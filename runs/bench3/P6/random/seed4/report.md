# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/random/seed4`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 6a981fb6cee4 | screen_failed | S2 4 % S4 -49 % S6 -42 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 5f7b4158fd68 | screen_failed | S2 -309214 % S4 -1447384 % S6 -657902 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | c4f74146b6a9 | screen_failed | S2 -294939 % S4 -1380575 % S6 -627532 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | a433f213b3b5 | screen_failed | S2 -361597 % S4 -1692582 % S6 -784686 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 54d9f0280e6a | screen_failed | S2 -265311 % S4 -1241880 % S6 -575935 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 1a8340ab2800 | screen_failed | S2 -1938 % S4 -9070 % S6 -4123 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | f08de59953b6 | screen_failed | S2 -706 % S4 -3303 % S6 -1503 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 1c0d63bbdc95 | screen_failed | S2 -56 % S4 -264 % S6 -120 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | b138abbb4d19 | screen_failed | S2 -9 % S4 -43 % S6 -21 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 15f49d121b84 | screen_failed | S2 -318322 % S4 -1490019 % S6 -696723 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | adc1e8134d6e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 3767e3ba4e2e | screen_failed | S2 -9996 % S4 -46791 % S6 -21816 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 16fa85a5345d | screen_failed | S2 -130 % S4 -606 % S6 -317 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 97cdfb45c919 | screen_failed | S2 -44 % S4 -205 % S6 -93 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 6e97bf1e8728 | screen_failed | S2 -8729 % S4 -40860 % S6 -18574 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 662c88e26e19 | screen_failed | S2 -200 % S4 -934 % S6 -453 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 5873e55b3fb0 | screen_failed | S2 -1336 % S4 -5809 % S6 -3119 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 050659568321 | screen_failed | S2 -456338 % S4 -2136049 % S6 -970931 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 9ff0124c1381 | screen_failed | S2 -604 % S4 -2829 % S6 -1394 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 9902788a7ce8 | screen_failed | S2 4 % S4 10 % S6 9 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | c880d15c9de4 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 4f1dc45b7f31 | screen_failed | S2 -278558 % S4 -1303889 % S6 -603967 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | abc4adac162a | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | b495c658534a | screen_failed | S2 -7 % S4 -41 % S6 -16 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | e47f34e2758c | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | f00822f1d9e6 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 123af9821e72 | screen_failed | S2 -1 % S4 -5 % S6 -32 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | f1c4ff61655e | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | a95855201638 | screen_failed | S2 -426602 % S4 -1996861 % S6 -907665 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 0e33feaece2d | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 5e5e3e267bdf | screen_failed | S2 -9 % S4 -43 % S6 -11 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | cb6d562f5a4d | screen_failed | S2 -539 % S4 -2524 % S6 -1159 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | b6ca2e7b5d00 | screen_failed | S2 -237 % S4 -1104 % S6 -503 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 34b392a7fbc1 | screen_failed | S2 -439826 % S4 -2058760 % S6 -935800 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 9eb913977c85 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | d3a100e84a57 | screen_failed | S2 -40712 % S4 -190568 % S6 -88666 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 9a715120e56f | screen_failed | S2 -9 % S4 -45 % S6 -18 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | d5738bd061b9 | screen_failed | S2 21 % S4 -21 % S6 -11 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | b59327629cfc | screen_failed | S2 -303502 % S4 -1420647 % S6 -664354 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | d899f79b4235 | screen_failed | S2 -1496 % S4 -7002 % S6 -3183 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 5ccc1a74fa06 | screen_failed | S2 -329477 % S4 -1542235 % S6 -721081 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 33acc7b01c9d | screen_failed | S2 -13 % S4 -59 % S6 -28 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 049630979329 | screen_failed | S2 -438737 % S4 -2053660 % S6 -933482 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 0827e7a48e22 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 383f204aee29 | screen_failed | S2 -453541 % S4 -2122958 % S6 -964981 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 0a499b2d8076 | screen_failed | S2 -79859 % S4 -373807 % S6 -205501 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 1a9a7a209b41 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | f4fdb520bac4 | screen_failed | S2 -81 % S4 -380 % S6 -171 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 0b52195bd95e | screen_failed | S2 -291957 % S4 -1366604 % S6 -639139 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | db0253dd1c4c | screen_failed | S2 -332867 % S4 -1558102 % S6 -741419 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 606877f27b44 | screen_failed | S2 -332883 % S4 -1558166 % S6 -741445 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | be0425a7eb5a | screen_failed | S2 -434056 % S4 -2031753 % S6 -924363 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 72dcffd2704c | screen_failed | S2 -15 % S4 -73 % S6 -33 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 3a3ef5961dbd | screen_failed | S2 -46 % S4 -214 % S6 -100 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 6701e1ace581 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 6d21a6233026 | screen_failed | S2 -317539 % S4 -1486340 % S6 -695010 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | fa66ea2de9a7 | screen_failed | S2 -383595 % S4 -1795551 % S6 -832368 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 326e85dc8eb8 | screen_failed | S4 -200 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 03035db0f383 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 470e812e2698 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | beeca695ff29 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 1527ca8d4649 | screen_failed | S2 -33354 % S4 -156124 % S6 -83138 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 25082cda54eb | screen_failed | S2 -133472 % S4 -624785 % S6 -289835 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 4cb7e1f53ef6 | screen_failed | S2 -4 % S4 -20 % S6 -9 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | b4fcf7284f0e | screen_failed | S2 -22061 % S4 -103266 % S6 -49896 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 10bd29868786 | screen_failed | S2 -10 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | a87e57c05cdf | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | efbce356d9fe | screen_failed | S2 -329858 % S4 -1544015 % S6 -721923 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 8cfb7b0804d4 | screen_failed | S2 -23 % S4 -107 % S6 -50 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | f1322121e662 | screen_failed | S2 -1890 % S4 -8839 % S6 -4170 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 645fcfde08ba | screen_failed | S2 -326754 % S4 -1529489 % S6 -715142 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 2d1903250a10 | screen_failed | S2 -18 % S4 -83 % S6 -38 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | d9b9b1fa24f6 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 3b6da3f38dab | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | ac60f8525691 | screen_failed | S2 -35 % S4 -166 % S6 -85 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 53445722cdb6 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | c0d68660075b | screen_failed | S2 -373449 % S4 -1747962 % S6 -794575 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | aeffc229c577 | screen_failed | S2 -275613 % S4 -1290102 % S6 -597596 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | b56051137193 | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | f20d51ed911a | screen_failed | S2 -3318 % S4 -15522 % S6 -7101 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 13302d547ebb | screen_failed | S2 -444503 % S4 -2080652 % S6 -945750 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | d977bc44415e | screen_failed | S2 1 % S4 -2 % S6 0 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | f3443cb8a7fa | screen_failed | S6 -902130 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 59d07c82a959 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | ac7fce9373a5 | screen_failed | S2 -432006 % S4 -2022157 % S6 -919162 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 1b7cc4d0c893 | screen_failed | S2 -54188 % S4 -253576 % S6 -119010 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 56d885d35b0b | screen_failed | S2 -794 % S4 -3716 % S6 -1691 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 8041b19e45c8 | screen_failed | S2 -414182 % S4 -1938724 % S6 -881238 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 4741bebab787 | screen_failed | S2 -6256 % S4 -29285 % S6 -13311 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | cd08187d780c | screen_failed | S2 -1897 % S4 -8890 % S6 -4073 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 291ca8a901e4 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 48cd6b147f12 | screen_failed | S2 -409495 % S4 -1916785 % S6 -871266 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 45209a90a015 | screen_failed | S2 -517 % S4 -2419 % S6 -1100 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | ebfa191c85ad | screen_failed | S2 -457400 % S4 -2141017 % S6 -973192 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 1c23e4f7e9ef | screen_failed | S2 -179615 % S4 -840755 % S6 -382160 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | e3d837d34d05 | screen_failed | S2 -1 % S4 -6 % S6 -32 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | dc96144dd041 | screen_failed | S2 -326207 % S4 -1526905 % S6 -713888 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 15e862dbe8e6 | screen_failed | S2 -67 % S4 -312 % S6 -142 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 59d51cd33b25 | screen_failed |  | - | - | - | sim_failed |
| 34 | 1 | random-100 | new_topology | 5a3018aa17e9 | screen_failed | S2 -458519 % S4 -2146260 % S6 -975573 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 975f5e3d03f9 | screen_failed | S2 -327480 % S4 -1532886 % S6 -697297 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 56e0a961e17c | screen_failed | S2 -457971 % S4 -2143696 % S6 -974407 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | fcb781921dd8 | screen_failed | S2 -437953 % S4 -2049994 % S6 -931815 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 9c040f6af8a6 | screen_failed | S2 -78 % S4 -365 % S6 -168 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 545c50bd67e6 | screen_failed | S2 -448110 % S4 -2097538 % S6 -953427 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 785b77f5f672 | screen_failed | S2 -332867 % S4 -1558099 % S6 -741417 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 12e67a9ce6f1 | screen_failed | S2 -461715 % S4 -2161219 % S6 -982372 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | ca8cde57f130 | screen_failed | S2 -8936 % S4 -41831 % S6 -19698 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 2c28ea284ae1 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 942f80d96a71 | screen_failed | S2 -47 % S4 -561 % S6 -171 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 227b731a92bc | screen_failed | S2 -266348 % S4 -1246733 % S6 -583159 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | f22187abca01 | screen_failed | S2 -402730 % S4 -1885118 % S6 -856873 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 0d2f133885ac | screen_failed | S2 -439105 % S4 -2055385 % S6 -934266 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 1d23e4258320 | screen_failed | S2 -168205 % S4 -787341 % S6 -400070 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | beecb28814da | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | a6aec2a0f4ee | screen_failed | S2 -911 % S4 -4264 % S6 -1939 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 48a22d367dd5 | screen_failed | S2 -9 % S4 -43 % S6 -19 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | ed2058439150 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | be9d53f865b3 | screen_failed | S2 -12 % S4 -56 % S6 -25 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 6bdc30f6ee26 | screen_failed | S2 -10 % S4 -49 % S6 -39 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 446b4258ce40 | screen_failed | S2 -322949 % S4 -1511677 % S6 -706838 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 8704116d528d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 4971abbd68b2 | screen_failed | S2 -17 % S4 -78 % S6 -36 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 89de1664cfdb | screen_failed | S2 -11 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 050edb9decfd | screen_failed | S2 -2 % S4 -6 % S6 -5 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | d0b0c54b2c84 | screen_failed | S2 -459548 % S4 -2151071 % S6 -977762 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 64bbb2fa603f | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 21d19a4d597c | screen_failed | S2 -445248 % S4 -2084126 % S6 -947335 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 12b885d1d6b6 | screen_failed | S2 -2111 % S4 -9877 % S6 -4536 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | f836bfdb9bf3 | screen_failed | S2 -30911 % S4 -144690 % S6 -65768 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | b3a6ad884f0c | screen_failed | S2 -446642 % S4 -2090662 % S6 -950301 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | d63cd4c4bf2c | screen_failed | S2 -45 % S4 -212 % S6 -96 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | cdfb01b11754 | screen_failed | S2 -3262 % S4 -15265 % S6 -6944 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 2b8c5ce611e7 | screen_failed | S2 -320280 % S4 -1499184 % S6 -700990 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | c570aa432393 | screen_failed | S6 -20 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | c5e8b7dacc4f | screen_failed | S2 -213 % S4 -554 % S6 -394 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 3813810faae9 | screen_failed | S2 -21 % S4 -99 % S6 -46 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 4740038edad4 | screen_failed | S2 -10 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | a8e7ced49423 | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | a9bc6fc6ed6f | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 4dc35b23f51b | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | c71cf41c9391 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 70fe3708c081 | screen_failed |  | - | - | - | sim_failed |
| 48 | 3 | random-144 | new_topology | c3f40db7b852 | screen_failed | S2 -72 % S4 -335 % S6 -153 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 2825e1363fa6 | screen_failed | S2 -310 % S4 -1451 % S6 -661 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 26f1278a4570 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 19e79bb3c86d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | d4ccaf2258f5 | screen_failed | S2 -460339 % S4 -2154778 % S6 -979445 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | f01fdab24bc4 | screen_failed | S2 -1346 % S4 -6299 % S6 -2937 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 1c22d5928e7b | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 540087ebcb96 | screen_failed | S2 -320 % S4 -1498 % S6 -681 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | aa9d9885249f | screen_failed | S2 -34 % S4 -161 % S6 -73 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | d38c9ea2c8da | screen_failed | S2 -31996 % S4 -149770 % S6 -68373 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 4517f6635ab2 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 014a958347ba | screen_failed | S2 -859 % S4 -4008 % S6 -1984 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 484441155370 | screen_failed | S2 -18 % S4 -75 % S6 -37 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 2c7e6fb8b339 | screen_failed | S2 -465620 % S4 -2179499 % S6 -990682 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 1e0b25e0abc6 | screen_failed | S2 -0 % S4 -0 % S6 -3 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 912e3eb4ccff | screen_failed | S2 -426191 % S4 -1994939 % S6 -906790 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 49a79e00b536 | screen_failed |  | - | - | - | sim_failed |
| 54 | 2 | random-161 | new_topology | fd5990e3ff97 | screen_failed | S2 -269137 % S4 -1259789 % S6 -609254 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | d366992c3713 | screen_failed | S2 -2210 % S4 -10344 % S6 -4702 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 93000a579616 | screen_failed | S2 -260766 % S4 -1220607 % S6 -590531 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | bdda9d741cd1 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | c9fee3276605 | screen_failed | S2 -380419 % S4 -1780657 % S6 -825477 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 03af16f5c028 | screen_failed | S2 -131 % S4 -614 % S6 -284 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 3478911f1596 | screen_failed | S2 -168358 % S4 -788059 % S6 -388581 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | bad6da2896fa | screen_failed | S2 18 % S4 -11 % S6 -2 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 1537174215fe | screen_failed | S2 -1236 % S4 -5784 % S6 -2629 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 4d53742be5b2 | screen_failed | S2 -263042 % S4 -1231259 % S6 -594563 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 71e0a5772ffd | screen_failed | S2 -11 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 9512202aa11a | screen_failed | S2 -7 % S4 -39 % S6 -15 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 116405fb8905 | screen_failed | S2 -44 % S4 -204 % S6 -93 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 9c1e3ce25e15 | screen_failed | S2 -144 % S4 -697 % S6 -311 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | af3731a9af90 | screen_failed | S2 -4 % S4 -18 % S6 -63 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | e2c72c9a0a23 | screen_failed | S2 -1215 % S4 -5688 % S6 -2614 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 7c7f6eaf0660 | screen_failed | S2 -144523 % S4 -676493 % S6 -332710 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | a1112dbf68a6 | screen_failed | S2 -43373 % S4 -202902 % S6 -92312 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 11b289210002 | screen_failed | S2 -455368 % S4 -2131511 % S6 -968869 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | a557e8a56689 | screen_failed | S2 -326993 % S4 -1530596 % S6 -715663 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 3043809fe4ac | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | c596a0c2bae1 | screen_failed | S2 -36 % S4 -170 % S6 -79 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | a06b7fec170a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 809b13acf99a | screen_failed | S2 -339230 % S4 -1587885 % S6 -739544 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 5589054cf9c8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | d312cc2e3041 | screen_failed | S2 -4 % S4 -13 % S6 -8 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 787a84ef3a14 | screen_failed | S2 -224547 % S4 -1051060 % S6 -487531 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 1a3535e37124 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 378d2f8e3f44 | screen_failed | S2 -459086 % S4 -2148913 % S6 -976779 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 32e17f2b7334 | screen_failed |  | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 4885d53345a4 | screen_failed | S2 -433979 % S4 -2031389 % S6 -923359 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | a6f9ad77369d | screen_failed | S2 -51 % S4 -367 % S6 -123 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 0f17ac54db59 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 126addf90575 | screen_failed | S2 -435388 % S4 -2037988 % S6 -926358 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | bfa2ccfaaaad | screen_failed | S2 -447928 % S4 -2096685 % S6 -953040 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 8f858512fff4 | screen_failed | S2 -51 % S4 -239 % S6 -109 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | ea3cb71f9214 | screen_failed | S2 -457812 % S4 -2142948 % S6 -974067 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 3d7867cc72d4 | screen_failed | S2 -400546 % S4 -1874868 % S6 -852583 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 27c2d34cb397 | screen_failed | S2 -330867 % S4 -1548738 % S6 -723563 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | ed2411444c68 | screen_failed | S2 -312695 % S4 -1463681 % S6 -673133 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | ded79c2f2248 | screen_failed | S2 -108 % S4 -504 % S6 -286 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | af5879ec1a9a | screen_failed | S2 -37597 % S4 -175986 % S6 -79994 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | bc6a0baa1662 | screen_failed | S2 -440137 % S4 -2060217 % S6 -936462 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 718b48bc174b | screen_failed | S2 -444095 % S4 -2078744 % S6 -944884 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 019085f587f5 | screen_failed | S2 -416495 % S4 -1949550 % S6 -886159 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 6737fa7b5b32 | evaluated | S2 164 % S4 219 % S6 255 % | c0001 | 0/6 | -5.18 | sim_failed / underpower / overvoltage / ripple |
| 69 | 3 | random-207 | new_topology | 247604dcf47c | screen_failed | S2 -413092 % S4 -1933624 % S6 -878978 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 729c0eeb6533 | screen_failed | S2 -310439 % S4 -1453116 % S6 -673782 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | a8454575ba04 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 9074e3f543e8 | screen_failed | S2 -562 % S4 -2633 % S6 -1197 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 1990439ca90c | screen_failed | S2 -26 % S4 -127 % S6 -86 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 4d16424ce3a1 | screen_failed | S2 -436722 % S4 -2044232 % S6 -929196 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 3e854d761749 | screen_failed | S2 -327671 % S4 -1533777 % S6 -711355 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 51ca0930d3e9 | screen_failed | S2 -38 % S4 -169 % S6 -82 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 3c3504f6a4e4 | screen_failed | S2 -310762 % S4 -1454628 % S6 -661203 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | a0b560f5cf38 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 2b7eafc1b623 | screen_failed | S2 -459183 % S4 -2149368 % S6 -976985 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 7a59075ee78e | screen_failed | S2 -372863 % S4 -1745317 % S6 -793326 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 86cefe9de8f8 | screen_failed | S2 -333485 % S4 -1560988 % S6 -742560 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-206 | 32 | -5.18 | 1.22 | c0028 | 0/6 |

34 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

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
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 6 % |
| S2 | 12 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 6 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.0338 | <= 0.02 | -0.69 |
| search | S2 | startup | 0.474 | <= 0.4 | -0.18 |
| search | S2 | settled | 0.0236 | <= 0.02 | -0.18 |
| search | S3 | vout_max | 6.3 | <= 3.6 | -0.75 |
| search | S3 | ripple | 0.0714 | <= 0.05 | -0.43 |
| search | S3 | settled | 0.0901 | <= 0.02 | -3.50 |
| search | S4 | vout_min | 1.92 | >= 2.5 | -0.23 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0261 | <= 0.02 | -0.31 |
| search | S5 | ripple | 0.0585 | <= 0.05 | -0.17 |
| search | S5 | startup | 0.499 | <= 0.4 | -0.25 |
| search | S5 | settled | 0.0617 | <= 0.02 | -2.08 |
| search | S6 | vout_min | 2.41 | >= 2.5 | -0.03 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 2.4 | >= 2.5 | -0.04 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.031 | <= 0.02 | -0.55 |
| heldout | H2 | settled | 0.0351 | <= 0.02 | -0.76 |
| heldout | H3 | vout_max | 7.28 | <= 3.6 | -1.02 |
| heldout | H3 | ripple | 0.0821 | <= 0.05 | -0.64 |
| heldout | H3 | settled | 0.107 | <= 0.02 | -4.34 |
| heldout | H4 | vout_min | 2.29 | >= 2.5 | -0.08 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0242 | <= 0.02 | -0.21 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3771 s |
| model calls | 73 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2990 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 23050 s |
| simulation wall time | 3769 s |
| screening simulations | 2622 |
| screening wall time | 2944 s |
| value sizing wall time | 528 s |
| designs proposed / invalid / duplicate | 219 / 0 / 0 |
| structures / passed the screen | 219 / 1 |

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
