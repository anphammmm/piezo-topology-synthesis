# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/uct/seed6`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | ca55a8a7917a | screen_failed | S2 -47 % S4 -220 % S6 -100 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 54e40d7caafa | screen_failed | S2 -61 % S4 -301 % S6 -133 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | e90f23fb1907 | screen_failed | S2 -883 % S4 -4101 % S6 -1915 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | f7eed05d9a75 | screen_failed | S2 -3866 % S4 -18098 % S6 -8227 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 644453b122e2 | screen_failed | S2 -255 % S4 -1195 % S6 -543 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | f38704ab17af | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | e15352050652 | screen_failed | S2 -109 % S4 -398 % S6 -215 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 1ac14a934750 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | f1a7c1b94ffd | screen_failed | S2 -5430 % S4 -25416 % S6 -11862 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 3e952f991d63 | screen_failed | S2 -10318 % S4 -48299 % S6 -21954 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 7283926ddb04 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | e912142fd816 | screen_failed | S2 -356944 % S4 -1670800 % S6 -774599 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | dc5da546aef8 | screen_failed | S2 -390870 % S4 -1829602 % S6 -848136 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 22814b09ee75 | screen_failed | S2 -368229 % S4 -1723626 % S6 -783466 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 5ef7cc0b526c | screen_failed | S2 -105 % S4 -490 % S6 -224 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 3f7d45855910 | screen_failed | S2 -443937 % S4 -2078004 % S6 -944547 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 9e3f4f4a384b | screen_failed | S2 -84 % S4 -394 % S6 -179 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | bfac29155068 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 2fad2f05f503 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | b77752fc6e1f | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 3000c8d7a281 | screen_failed | S2 -188 % S4 -732 % S6 -375 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 17cf3ea4430a | screen_failed | S2 -332867 % S4 -1558099 % S6 -741417 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | de3b9875cfd2 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | e5cd551ebb13 | screen_failed | S2 -12 % S4 -57 % S6 -30 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | d1f5d63331fa | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 8c9c7955c958 | screen_failed | S2 -2730 % S4 -12779 % S6 -5829 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 092e30325d0e | screen_failed | S2 -425838 % S4 -1993285 % S6 -906040 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 4930c7c6cae1 | screen_failed | S2 -115 % S4 -538 % S6 -245 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | e69ad779521f | screen_failed | S2 -19 % S4 -87 % S6 -40 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 9793f6a36bc5 | screen_failed | S2 -332870 % S4 -1558116 % S6 -741438 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | d26952c1840a | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 258a0df44dcd | screen_failed | S2 -12 % S4 -56 % S6 -28 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | a743190e0f3f | screen_failed | S2 -5 % S4 -21 % S6 -10 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | d006d9797c04 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 0152b81303d3 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 0dbcc72943d5 | screen_failed | S2 -167675 % S4 -784861 % S6 -399072 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | d87e7c3b00c3 | screen_failed | S2 -665 % S4 -2805 % S6 -1416 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | bdd6488a1fa2 | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | df46b30fd0e6 | screen_failed | S2 -15 % S4 -64 % S6 -30 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | dd4e90e26ede | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 14b3e4e3d3e4 | screen_failed | S2 -77 % S4 -359 % S6 -163 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 69c504422e2b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | bb88d949ed43 | screen_failed | S2 -32 % S4 -150 % S6 -68 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | c16f30ea62ad | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 65f6445bb499 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | bc030ea33820 | screen_failed |  | - | - | - | sim_failed |
| 16 | 2 | uct-047 | new_topology | a102b035f0ea | screen_failed | S2 -202 % S4 -944 % S6 -430 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | e7281fd9f663 | screen_failed |  | - | - | - | sim_failed |
| 17 | 1 | uct-049 | new_topology | 86e65f01a83e | screen_failed | S2 -180 % S4 -845 % S6 -384 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | e092c9bc7a20 | screen_failed | S2 -206 % S4 -962 % S6 -437 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 65d270daa869 | screen_failed | S2 -82673 % S4 -387026 % S6 -175884 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 3d641ee8820c | screen_failed | S2 -4 % S4 -17 % S6 -36 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | a4c87e6f8b57 | screen_failed | S2 1 % S4 0 % S6 1 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 7bebb6f51e03 | screen_failed | S2 -10 % S4 -48 % S6 -19 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | d189b95c0c44 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 47ba8235d219 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 1dc2d0aea5fa | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 86e1b5c40457 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | c49be70eee06 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | e24bcebba1e2 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | d67b4e622aa9 | screen_failed | S2 -51 % S4 -237 % S6 -108 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | d2e7dfcf6fd9 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 8f7bf3c19fa8 | screen_failed | S2 -121 % S4 -566 % S6 -258 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 33516b6583ee | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 97ba5f4293f5 | screen_failed | S2 -2938 % S4 -13754 % S6 -6252 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | b42fa94ffef7 | screen_failed | S2 -517 % S4 -2412 % S6 -1152 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | ade07693966d | screen_failed | S2 -9 % S4 -43 % S6 -19 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 9e9479b1a638 | screen_failed | S2 -15819 % S4 -74047 % S6 -33658 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | b188e6255021 | screen_failed | S2 -11 % S4 -49 % S6 -25 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 2976e37acceb | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 15e2fe9f56c0 | screen_failed | S2 -23 % S4 -108 % S6 -50 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | ea26f3115a80 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | da46163ca5b9 | screen_failed |  | - | - | - | sim_failed |
| 25 | 2 | uct-074 | new_topology | 9ac3f765832d | evaluated | S2 202 % S4 395 % S6 360 % | c0001 | 0/6 | 7.87 | underpower / ripple |
| 25 | 3 | uct-075 | new_topology | ebd293667f8a | screen_failed | S2 -68978 % S4 -322874 % S6 -149952 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | e76a1702c262 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 05fb2336c3eb | screen_failed | S2 -10 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 7f7d8759155e | screen_failed | S2 -42 % S4 -196 % S6 -89 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 43d261a0b3dd | screen_failed | S2 -207163 % S4 -969687 % S6 -480719 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | f9db854fae81 | evaluated | S2 80 % S4 190 % S6 152 % | c0018 | 0/6 | -12.92 | underpower / overvoltage / not_settled / ripple |
| 27 | 3 | uct-081 | new_topology | 4881fa0b030c | screen_failed | S2 -25 % S4 -115 % S6 -53 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | a4e7770aba48 | screen_failed | S2 -1797 % S4 -8412 % S6 -3824 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 91de84acde6e | screen_failed | S2 -202598 % S4 -948328 % S6 -431071 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | a1b56f57590a | screen_failed | S2 -38 % S4 -179 % S6 -82 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | e3ab10c36f6a | screen_failed | S2 -401713 % S4 -1880358 % S6 -854712 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 9d06af2129f1 | screen_failed | S2 -21106 % S4 -98795 % S6 -44908 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 7fff2b0f5917 | screen_failed | S2 -112 % S4 -525 % S6 -238 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | a1f0474f7706 | screen_failed | S2 -22 % S4 -103 % S6 -46 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 36f263783b8d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | eb4cc90cf897 | screen_failed | S2 -19 % S4 -76 % S6 -44 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 22112cf25b98 | screen_failed | S2 -825 % S4 -3860 % S6 -1755 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 029c21f2c636 | screen_failed | S2 -10 % S4 -45 % S6 -23 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 52a5c81b3f20 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 86c0a4d8a6e7 | screen_failed | S2 -301841 % S4 -1412875 % S6 -655142 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 0fb25ece8599 | screen_failed | S2 -297748 % S4 -1393719 % S6 -646278 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 4549394a36dc | screen_failed | S2 5 % S4 13 % S6 11 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | a14ff2524410 | screen_failed | S2 -22 % S4 -105 % S6 -48 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | f9e211ecb48a | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 660a279347a7 | screen_failed | S2 -326885 % S4 -1530101 % S6 -715429 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 5fd8509e010b | screen_failed | S2 -336315 % S4 -1574241 % S6 -729881 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 68c35e5bf125 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 9c24e3163f79 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-074 | 48 | 7.87 | 8.34 | c0047 | 0/6 |
| c0018 | uct-080 | 32 | -12.92 | -8.15 | c0075 | 0/6 |

83 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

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
| S1 | 12 % |
| S2 | 12 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 12 % |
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
| wall time | 4221 s |
| model calls | 35 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 1880 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 29176 s |
| simulation wall time | 4214 s |
| screening simulations | 1218 |
| screening wall time | 1470 s |
| value sizing wall time | 2472 s |
| designs proposed / invalid / duplicate | 102 / 0 / 0 |
| structures / passed the screen | 102 / 2 |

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
