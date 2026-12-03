# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/ga/seed2`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -362890 % S4 -533662 % S6 -112456 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 547a697fdb7a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -322502 % S4 -474268 % S6 -102896 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | fce7e75218a6 | screen_failed | S2 -33 % S4 -48 % S6 -14 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 714ba2f5010f | screen_failed | S2 -81 % S4 -119 % S6 -40 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | cdeee3a3144d | screen_failed | S2 -176 % S4 -259 % S6 -135 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 930307206cf8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 3c1893acad39 | screen_failed | S2 -652682 % S4 -959827 % S6 -191969 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 57e9a5e798e8 | screen_failed | S2 -617329 % S4 -907836 % S6 -181659 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 92aa7286aed1 | screen_failed | S2 -51 % S4 -76 % S6 -24 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 68062567e1a1 | screen_failed | S2 -278738 % S4 -409909 % S6 -89000 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 1f6cd5b5aaa9 | screen_failed | S2 -206 % S4 -303 % S6 -117 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 7737b63c9d81 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | af67039689d4 | screen_failed | S2 -496091 % S4 -729545 % S6 -153606 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | b8f69fd8f41b | screen_failed | S2 -28 % S4 -67 % S6 -8 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | ca4bbca73840 | screen_failed | S6 -8 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 7a655cf4a62d | screen_failed | S2 -33 % S4 -49 % S6 -15 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 573d0c98f8f4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | d4b8d0efe6bf | screen_failed | S2 -145 % S4 -213 % S6 -100 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | d2b9cb43054f | screen_failed | S2 -34 % S4 -50 % S6 -15 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 38c89d295bb8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 8a70b41f7113 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | ef679d5cdb86 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 959b49ec96fa | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 21bc98e024f7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 2dfde7313321 | screen_failed | S2 -32 % S4 -48 % S6 -14 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | aa077a04b9b8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | ff2acd99ab0f | screen_failed | S2 -217917 % S4 -320466 % S6 -77741 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 2fe07aa4b663 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | ff1713f3e52a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 97c571c24e5f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | fa33f296623b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | c6233c50807e | screen_failed | S2 -4518 % S4 -6645 % S6 -1329 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 4b160858262f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | b4cc20964d60 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 3526c3b100c1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | efdb8ad58c51 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | c9eee6b5338d | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | d5a1c42d0bc8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 78dcfa3de2b3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 49a8ee9db930 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 5ed660450c4c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 00bb7c87e295 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | d4b676106fe2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 97d96d144d7b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 8ef616246fc9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | bd6dbb6f7ba4 | screen_failed | S2 -516992 % S4 -760282 % S6 -160254 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 48b70bf492d7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 246f97cdfc94 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 66c20984abe0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | cbe26eb643c0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | ad862a36c517 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | c4527a044640 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | ea1da7600d4d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | a2f6e29d41a7 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 5d8279618cc0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 4ba16a5bc4af | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 85b894f123c1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 2f6a42d0f204 | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 2c489e2b5396 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 2739ccf81300 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 0990f3285bc6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 27229d9b598d | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 7101b375bca2 | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | a90aa69ca25e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 14a97ffffd2c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 184b1824058e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 434adca2e602 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | c74880120330 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 1598542c8d37 | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 685ba8bb3f8a | screen_failed | S2 1 % S4 1 % S6 -1 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 0a7bb1aa0f87 | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 2a1db495ff2f | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | d85610508c3a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 94d80e98440f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 30ec2d572124 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | a74452004ed9 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | c52afe85c3f6 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 28b82a92acab | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 7f562e3d348d | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 655b362a1b04 | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 4ca9eaa6ca48 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 4e4746e11a3d | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 8091a5c219c4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | ffad970a9638 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 136f12059ddc | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 3af84ebc71d6 | screen_failed | S2 -269029 % S4 -395630 % S6 -79126 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | c1527b3d3f52 | screen_failed | S2 -19 % S4 -27 % S6 -6 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 04725bfc3a72 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | a30c5336db84 | screen_failed | S2 2 % S4 3 % S6 1 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | bb5d67c98a40 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | c4b12c20f095 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 25325c90236e | screen_failed | S2 -18 % S4 -26 % S6 -5 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | f741c43a66cb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | c88550cc4992 | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 3082464bf9cf | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | bef4de3c3d5f | screen_failed | S2 -18 % S4 -26 % S6 -6 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 18072bb77558 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 74de10147fc2 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | c402f0be2f75 | screen_failed | S2 -4 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 20fc2a543ba8 | screen_failed | S2 -1 % S4 -1 % S6 -47 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | fcf033ca1c18 | screen_failed | S2 -1 % S4 -1 % S6 -44 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | d2151a887730 | screen_failed | S2 -1 % S4 -2 % S6 -47 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | a53e2e8f4091 | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 472c496b9bb5 | screen_failed | S2 4 % S4 4 % S6 0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | c2953804c21e | screen_failed | S2 -2 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 830481d89db1 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 2a7f2d06c325 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | e3d30b839037 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 09eb4f2c4fde | screen_failed | S2 -4 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 6b63b27aceb8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 5e1cf3e955cf | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | c71eded83cd9 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | e3d3f49dd832 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 7b2e87b8d980 | screen_failed | S2 2 % S4 2 % S6 3 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | b666b6cdf0b2 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 7fdfd9f78663 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | fc74a0bcb239 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | b9e8e60efec7 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 2ca8747700ae | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | daa8fe26ccbe | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 4b2c014c9185 | screen_failed | S2 -260931 % S4 -383722 % S6 -76745 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 3de9645148d3 | screen_failed | S2 -1 % S4 -1 % S6 -48 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | d9a65f75e471 | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 533119952d3a | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 1230bc2d9712 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | ac51eb2eb4c0 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | ac04da7599bd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 91f12f87c7f0 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 00ae534d6472 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 6db640765039 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | a1b53d9c350c | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | ed25b0e21dd8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 6f5205cc53f2 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | d2698e2fa2c0 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | f5e81608ba13 | screen_failed | S2 2 % S4 3 % S6 1 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | b476fb73481b | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | a226f8b110f4 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | ca02fb3f02b0 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 8ad1439f9367 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 5e468b26d984 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 043aa7f3e7c5 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 9f3d050990d7 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 64951e03acaf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | c9600eaf6cd1 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 6ded0f7c2a9d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 9ef3dc58b0a5 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 5c80c1abe6a2 | screen_failed | S2 -377533 % S4 -555196 % S6 -111039 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | a90c09faabdc | screen_failed | S2 1 % S4 1 % S6 -4 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | df2aba86106b | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 5648f16ab0ad | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 6786f62021c5 | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | ebe4d01a5747 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 62ac87c60942 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 7f515c1548c9 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 13e28efa68cd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | d4981ca253e2 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | ebce54408e9c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 754c0a4d4211 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 349865f93542 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 53a5a0b4aba0 | screen_failed | S2 -180256 % S4 -265082 % S6 -57639 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | cd7a03b06f35 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | ddbfb96ac99e | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 78b2790a3979 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | c54b9e46bd48 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | caab053f745c | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 7eebb616e48c | screen_failed | S2 1 % S4 1 % S6 -2 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | f64fa8d89896 | screen_failed | S2 4 % S4 6 % S6 1 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 93f005f2a77d | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 9ece1e661b05 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | f8da27688cbb | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | ff81c0698d43 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 525eb5dcb8c8 | screen_failed | S2 -4 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 4c8eccf0fffa | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | f4c8b1b2139d | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 0fb5934eaa8a | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | fb9effa0749f | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | 45c9e076fb19 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | 22e85f5a0335 | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | 763106832f36 | screen_failed | S2 -7 % S4 -11 % S6 -96 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | 24cb44193353 | screen_failed | S2 2 % S4 3 % S6 1 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | bc7ede34eec6 | screen_failed | S2 1 % S4 1 % S6 -2 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 60c0ef4eaeab | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | d65de83cbe61 | screen_failed | S2 2 % S4 3 % S6 -0 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | ac183113d9f8 | screen_failed | S2 1 % S4 1 % S6 3 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 7691743e9116 | screen_failed | S2 0 % S4 0 % S6 -46 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | 72a02a49b6a9 | screen_failed | S2 2 % S4 3 % S6 1 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | 6aee0e16f02c | screen_failed | S2 2 % S4 3 % S6 1 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | 664cd7da569e | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | b34e26cc9c96 | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | 2dce3283bf07 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | 608cebf47414 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 3984ac31b859 | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | b5e2f07baffb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | a2a2c10551c5 | screen_failed | S2 1 % S4 1 % S6 3 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | b32512c8cc98 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | e0c0f601f6ab | screen_failed | S2 3 % S4 4 % S6 1 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | be404539402f | screen_failed | S2 -343153 % S4 -504637 % S6 -100949 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | ae1212e85d95 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | e19af2d55528 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | f6f661e65a9b | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | 0aa0b1394c9b | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | 87099ea649c5 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | 8654f09a8a6e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | 25f776899cd1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | 33d68617b273 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | ea00dbc63125 | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | d555ba65ac29 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | 70e70c8b4966 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | 14b6a1c91806 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 75578dfd1c3d | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | 33d497b692d5 | screen_failed | S2 2 % S4 2 % S6 2 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | 3de2fb90cede | screen_failed | S2 -253485 % S4 -372771 % S6 -74554 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | 017314901e4c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | 52522db634ec | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | ae4b898e42bd | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 62be06897a40 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | 2e9c49268f70 | screen_failed | S2 -243799 % S4 -358527 % S6 -71705 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | 7616964e96cb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | ebb300fbd185 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | 1f9d42618ceb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | 0a4ca8a10e60 | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | dd9fd9c31520 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | dc9ffaf5dbac | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | e9088193f6e0 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | 2126ffdfb8f8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | e73f18edf1b9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | 81a3a515e1d5 | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | f221d3cb66a4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | c81a56d248d5 | screen_failed | S2 -69 % S4 -101 % S6 -31 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | 790073e36754 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | bbd31286d255 | screen_failed | S2 2 % S4 3 % S6 1 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | 582f42be6d7c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | e93c550ae7c5 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | 3cdbe5660dab | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | 55db4c40bc9c | screen_failed | S2 1 % S4 1 % S6 -0 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 1b6f2975a331 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | d4108b204ecf | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | 5b557b8bae63 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | a76ffb82bdd6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | f73d5c90c40b | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | 9b4d1df16bd1 | screen_failed | S2 2 % S4 3 % S6 1 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | bb1123465343 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | c30f73300162 | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | c5ba2ac7623b | screen_failed | S2 -378438 % S4 -556526 % S6 -111305 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | 40c04da91c97 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | 99be8e30ea2a | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | 7626a7f7f5c4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | b6aa983b2c48 | screen_failed | S2 0 % S4 0 % S6 2 % | - | - | - | underpower |
| 84 | 1 | ga-250 | new_topology | 186f057b2c56 | screen_failed | S2 -7 % S4 -11 % S6 -96 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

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
| S1 | 50 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 94 % |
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
| wall time | 2298 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14308 s |
| simulation wall time | 2291 s |
| screening simulations | 3003 |
| screening wall time | 2118 s |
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
