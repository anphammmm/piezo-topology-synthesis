# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/random/seed2`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -265329 % S4 -1241967 % S6 -575981 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 547a697fdb7a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -257805 % S4 -1206745 % S6 -564497 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | fce7e75218a6 | screen_failed | S2 -23 % S4 -106 % S6 -49 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 714ba2f5010f | screen_failed | S2 -71 % S4 -331 % S6 -154 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | cdeee3a3144d | screen_failed | S2 -108 % S4 -505 % S6 -412 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 930307206cf8 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 3c1893acad39 | screen_failed | S2 -451122 % S4 -2111622 % S6 -959836 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 57e9a5e798e8 | screen_failed | S2 -426702 % S4 -1997327 % S6 -908097 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 92aa7286aed1 | screen_failed | S2 -37 % S4 -173 % S6 -81 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 68062567e1a1 | screen_failed | S2 -222328 % S4 -1040685 % S6 -486968 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 1f6cd5b5aaa9 | screen_failed | S2 -216 % S4 -1010 % S6 -461 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 4f975407b3c8 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 425242cd12a9 | screen_failed | S2 -6 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | c22294ce8c38 | screen_failed | S2 -258 % S4 -1221 % S6 -555 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | efa6b8f84535 | screen_failed | S2 -391845 % S4 -1834168 % S6 -850246 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 84a5ca4a39d2 | screen_failed | S2 -10 % S4 -49 % S6 -41 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 43fab03bbc16 | screen_failed | S4 -16778 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | d1788829cbe6 | screen_failed | S2 -165432 % S4 -774364 % S6 -382874 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 49e23b502ad0 | screen_failed | S2 -231122 % S4 -1081849 % S6 -491750 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | c09a28e79ff1 | screen_failed | S2 -914 % S4 -4279 % S6 -2104 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 61ada920d30f | screen_failed | S2 -389771 % S4 -1824461 % S6 -845755 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | fe684d314d41 | screen_failed | S2 0 % S4 2 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 951b92f327f7 | screen_failed |  | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 97dd7d60aa57 | screen_failed | S2 -3 % S4 -16 % S6 -35 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | d2830b0c885e | screen_failed | S2 -165447 % S4 -774431 % S6 -382890 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 094facc9b71d | screen_failed | S2 -14665 % S4 -68640 % S6 -32007 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | a6190eac3b5a | screen_failed | S2 -5449 % S4 -25507 % S6 -11594 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 687fcd0bbbb1 | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | d84cf25bfff1 | screen_failed | S2 -192321 % S4 -900228 % S6 -417314 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 6b7ab583022f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 1674d2b33a81 | screen_failed | S2 -1 % S4 -6 % S6 -31 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | a6c51e10fee4 | screen_failed | S2 -239730 % S4 -1122140 % S6 -515781 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 9f35838ce9db | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 3ac02f121f4e | screen_failed | S2 -151 % S4 -717 % S6 -314 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | eba0ffbe0f9f | screen_failed | S2 -349318 % S4 -1635106 % S6 -743230 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 107d2a1e5441 | screen_failed | S2 -151421 % S4 -708779 % S6 -322172 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 7b573ba7400c | screen_failed | S2 -13 % S4 -60 % S6 -26 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 33725e0db6ab | screen_failed | S2 -424356 % S4 -1986346 % S6 -902885 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | a395409362d7 | screen_failed | S2 -165468 % S4 -774545 % S6 -382939 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | fc0008ed1ed1 | screen_failed | S2 -103388 % S4 -483944 % S6 -219975 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | a958295dce82 | screen_failed | S2 -57 % S4 -266 % S6 -23 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | a3173d5383bc | screen_failed | S2 -11 % S4 -49 % S6 -36 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 5a00b37a100d | screen_failed | S2 -253 % S4 -1185 % S6 -538 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 6f2e147de296 | screen_failed | S2 -316245 % S4 -1480294 % S6 -672861 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 2634af66f316 | screen_failed | S2 -326519 % S4 -1528366 % S6 -714619 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 126ed070916c | screen_failed | S2 -443360 % S4 -2075301 % S6 -943319 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 7cd66fd35d04 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 96bf5d02fb7a | screen_failed | S2 -2906 % S4 -13606 % S6 -6356 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 6764a10e7233 | screen_failed | S2 -151898 % S4 -711014 % S6 -376752 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | b22b27a9d060 | screen_failed | S2 -458061 % S4 -2144116 % S6 -974598 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | e3de987f2607 | screen_failed | S2 -5 % S4 -39 % S6 -5 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | a0b4f0344d3b | screen_failed | S2 -456963 % S4 -2138978 % S6 -972263 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 39582de6a6c4 | screen_failed | S2 -460377 % S4 -2154955 % S6 -979525 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | f10fb8d1752d | screen_failed | S2 -21484 % S4 -100333 % S6 -45831 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | f960e05d05d1 | screen_failed | S2 -313339 % S4 -1466693 % S6 -685395 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | c19929fffeb2 | screen_failed | S2 13 % S4 26 % S6 28 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 83ffd4bc7244 | screen_failed | S2 -1515 % S4 -6960 % S6 -3443 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 9b4744d1758c | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 51572b1c077f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 4fc0d216dfe6 | screen_failed | S2 -269128 % S4 -1259746 % S6 -609202 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 9319f5165048 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 1d4456b6e3c3 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 87e9da98603b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 779cfded0f9b | screen_failed | S2 -17 % S4 -73 % S6 -35 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 70b95633f300 | screen_failed | S2 -319108 % S4 -1493698 % S6 -709821 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 4b1502dfc9a0 | screen_failed | S2 -225178 % S4 -1054020 % S6 -506512 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | f77c44eb2452 | screen_failed | S2 -235204 % S4 -1100956 % S6 -509936 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 3bdc17b9657d | screen_failed | S2 -37572 % S4 -175871 % S6 -81794 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | f316ac8a44f0 | screen_failed | S2 -57440 % S4 -268815 % S6 -128761 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 453689af5b91 | screen_failed | S2 -452205 % S4 -2116728 % S6 -962143 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 9a95cbd27483 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | ccb37bcefce9 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | e5d727b5b856 | screen_failed | S2 -362 % S4 -1696 % S6 -845 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 0003e83ac557 | screen_failed | S2 -15 % S4 -70 % S6 -32 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 7886a0eec794 | screen_failed |  | - | - | - | sim_failed |
| 26 | 2 | random-077 | new_topology | 3f5aa8a9a6b6 | screen_failed | S2 -849 % S4 -3974 % S6 -1841 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 7f35de8d8acb | screen_failed | S2 -460042 % S4 -2153386 % S6 -978812 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | a1eae5c4dfb8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 0198994c3121 | screen_failed | S2 -85 % S4 -407 % S6 -226 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | a35849c7bd60 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 9fea28f438f7 | screen_failed | S2 -162276 % S4 -759590 % S6 -375565 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 135dc990a462 | screen_failed | S2 77 % S4 -4 % S6 95 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 53d2781e545e | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 11c3dbac1073 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | becea8499125 | screen_failed | S2 -295 % S4 -1249 % S6 -622 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 1070a8d0df25 | screen_failed | S2 -276959 % S4 -1296405 % S6 -600507 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | a273ae8c3f45 | screen_failed | S2 -52 % S4 -232 % S6 -107 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 0b25194df1a3 | screen_failed | S2 -511 % S4 -2035 % S6 -1152 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | d4b52a9ddf09 | screen_failed | S2 -3718 % S4 -17367 % S6 -7917 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 85c76cf0c08c | screen_failed | S2 -319453 % S4 -1495312 % S6 -699193 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 41d8a8ef5a3e | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 76efcdc4bb22 | screen_failed | S2 -400153 % S4 -1873055 % S6 -851391 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 4d4a096c4de9 | screen_failed | S2 -2 % S4 -9 % S6 -5 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 46e4efd6b613 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 2af200826911 | screen_failed | S2 -463528 % S4 -2169704 % S6 -986229 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 9edb27c09511 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | a4223351c151 | screen_failed | S2 -447627 % S4 -2095274 % S6 -952399 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | a1a50786a641 | screen_failed | S2 -461883 % S4 -2162007 % S6 -982731 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | cd8447fed3bf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | e953872eb3cb | screen_failed | S2 -4 % S4 -19 % S6 -9 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 4d0dac5a53c8 | screen_failed | S2 -266400 % S4 -1246978 % S6 -602383 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | c97451428606 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | ba5be3e5c008 | screen_failed | S2 -62 % S4 -290 % S6 -133 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 8e19f9ba4cdc | screen_failed | S2 -2575 % S4 -12052 % S6 -5478 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 49cf16e07d99 | screen_failed | S2 -332867 % S4 -1558100 % S6 -741418 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 5f25b80876e1 | screen_failed | S2 -157 % S4 -734 % S6 -375 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 54a05bd82856 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | eb9d539d9c65 | screen_failed | S2 -308634 % S4 -1444668 % S6 -675541 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 8a3d62764f03 | screen_failed | S2 -3298 % S4 -15440 % S6 -7018 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | e6c376528ef4 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 407e7941d591 | screen_failed | S2 -328911 % S4 -1539584 % S6 -719844 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 7a2185771fa2 | screen_failed | S2 -341922 % S4 -1600484 % S6 -742841 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 3825aecc7a29 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | bc651ba55200 | screen_failed | S2 -439292 % S4 -2056258 % S6 -934663 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 91151f19b425 | screen_failed | S2 -323341 % S4 -1513510 % S6 -687959 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 4f66b56845e2 | screen_failed | S2 -459121 % S4 -2149078 % S6 -976853 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | 8f3d781fc5ad | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 85b3106fabf8 | screen_failed | S2 -135 % S4 -960 % S6 -326 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 5400936b1364 | screen_failed | S2 -319 % S4 -1495 % S6 -679 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | d6379723941b | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | ff7f807b9944 | screen_failed | S2 -444 % S4 -2079 % S6 -975 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | d84805060ef8 | screen_failed | S2 -363560 % S4 -1701784 % S6 -788941 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | a11c33887e68 | screen_failed | S2 -317945 % S4 -1488242 % S6 -695729 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 7d5579a2f3e4 | screen_failed | S2 -438134 % S4 -2050842 % S6 -932201 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | da651247960c | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | e090a0c60e4f | screen_failed | S2 -143031 % S4 -669615 % S6 -355391 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | d82a35987514 | screen_failed | S2 -2026 % S4 -9482 % S6 -4310 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 5f6b14dbaf84 | screen_failed | S2 -888 % S4 -4156 % S6 -1891 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 22e94c238e8a | screen_failed | S2 -458508 % S4 -2146208 % S6 -975549 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 8fb2e92f48d6 | screen_failed | S2 -21 % S4 -99 % S6 -27 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 7fdc69c203f4 | screen_failed | S2 -460218 % S4 -2154211 % S6 -979186 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 0756924bf7c8 | screen_failed | S2 -386327 % S4 -1808312 % S6 -821973 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 38432c35f5d1 | screen_failed | S2 -406327 % S4 -1901957 % S6 -864526 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | c7a926564050 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | e4008840c8fd | screen_failed | S2 -114 % S4 -532 % S6 -242 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | e132bf8840a9 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 463aefb55a99 | screen_failed | S2 -454356 % S4 -2126772 % S6 -966715 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | b05d2b1bdf5f | screen_failed | S2 -79 % S4 -369 % S6 -176 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | b2148d35f783 | screen_failed | S2 -138 % S4 -652 % S6 -298 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 228815155226 | screen_failed | S2 -461533 % S4 -2160367 % S6 -981985 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 1b54258a8bed | screen_failed | S2 -441155 % S4 -2064980 % S6 -938628 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 455250562dde | screen_failed | S2 -146 % S4 -685 % S6 -311 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | f7e22a9c5978 | screen_failed | S2 -7198 % S4 -33691 % S6 -15711 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 7a5511697f2a | screen_failed | S2 -224105 % S4 -1049005 % S6 -504303 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | d71afe378578 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | c5e2f8ccaa65 | screen_failed | S2 -222329 % S4 -1040687 % S6 -486971 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 7d7bd6c86a01 | screen_failed | S2 -382440 % S4 -1790140 % S6 -824893 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | a91429e3f127 | screen_failed | S2 -460546 % S4 -2155749 % S6 -979886 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | e8e6d359e694 | screen_failed | S2 -356 % S4 -1665 % S6 -785 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 8c889a6a5615 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 8532bd38ada2 | screen_failed | S2 -448333 % S4 -2098607 % S6 -953905 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | fa4cb3ef73d6 | screen_failed | S2 -372203 % S4 -1742228 % S6 -791922 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | fa318823a3ab | screen_failed | S2 -11 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | b2567634b4b0 | screen_failed | S2 -17123 % S4 -80684 % S6 -36513 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | d2dccc40fc1a | screen_failed | S2 -453335 % S4 -2121991 % S6 -964542 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | d8c0cc3eb0fa | screen_failed | S2 -318913 % S4 -1492785 % S6 -698014 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 7abde1537a37 | screen_failed | S2 -10 % S4 -46 % S6 -31 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 13c11830734d | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | aac71a20c80a | screen_failed | S2 -271130 % S4 -1269118 % S6 -587894 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | 36aa9a9fca86 | screen_failed | S2 -103 % S4 -460 % S6 -226 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 0172c2544214 | screen_failed | S2 -455243 % S4 -2130923 % S6 -968602 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | c21f433279b9 | screen_failed | S2 -39618 % S4 -185421 % S6 -87053 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | bb5cd3003d47 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 34f0bde898d2 | screen_failed | S2 -262017 % S4 -1226464 % S6 -568756 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | ae59bd5b7fdf | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 8a6c23b7d821 | screen_failed | S2 -332651 % S4 -1557223 % S6 -707776 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | a24f223eddda | screen_failed | S2 -279660 % S4 -1309045 % S6 -606353 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 6c6264aa5825 | screen_failed | S2 -228189 % S4 -1068118 % S6 -495143 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | af772600dbb7 | screen_failed | S2 -390942 % S4 -1829943 % S6 -848294 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 91cab4d36c3e | screen_failed | S2 -107 % S4 -503 % S6 -234 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 380ec8969dab | screen_failed | S2 -74 % S4 -346 % S6 -157 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | d098d6604a88 | screen_failed | S2 -10 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 3b1a8d9bdaff | screen_failed | S2 -17 % S4 -80 % S6 -39 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | b43fd5980ab6 | screen_failed | S2 -79865 % S4 -373834 % S6 -169924 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 9505aa236168 | screen_failed | S2 -373035 % S4 -1746123 % S6 -793695 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 9d6aaa39183f | screen_failed | S2 -370412 % S4 -1733844 % S6 -788111 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | e384d2978742 | screen_failed | S2 -789 % S4 -3691 % S6 -1679 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 90d0bcaafbaa | screen_failed | S2 -18 % S4 -85 % S6 -39 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 421440dca05b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 0787587c172a | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | 81d2010d967d | screen_failed | S6 -40181 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 5d26f50806cc | screen_failed | S2 -127103 % S4 -594951 % S6 -292997 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 0c7036fd8cbe | screen_failed | S2 -231338 % S4 -1082858 % S6 -506131 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 74e53fe428ac | screen_failed | S2 -322027 % S4 -1507362 % S6 -699965 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | ade1e211b30a | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 32ed2f8cac70 | screen_failed | S2 -426854 % S4 -1998041 % S6 -908200 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 695c534cebed | screen_failed | S2 -397087 % S4 -1858705 % S6 -845687 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 589b23f388d9 | screen_failed | S2 -460086 % S4 -2153593 % S6 -978907 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 6185499398fc | screen_failed | S2 -7119 % S4 -33325 % S6 -15561 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | af6a74875b25 | screen_failed | S2 -674 % S4 -2603 % S6 -1547 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 8699ab06973c | screen_failed | S2 -106 % S4 -486 % S6 -224 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 5b1ce1e4c3ea | screen_failed | S2 -459742 % S4 -2151984 % S6 -978174 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 9a084e798a4e | evaluated | S2 92 % S4 273 % S6 180 % | c0001 | 0/6 | -1.69 | underpower / ripple |
| 65 | 3 | random-195 | new_topology | 95968ff4c4e7 | screen_failed | S2 -460974 % S4 -2157760 % S6 -980795 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | da14a6987240 | screen_failed | S2 -15 % S4 -65 % S6 -30 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 4380b2ff4cae | screen_failed | S2 -276384 % S4 -1293713 % S6 -599265 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 27b8758ecb7f | screen_failed | S2 0 % S4 -56 % S6 -17 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 38069cba266b | screen_failed | S2 -102 % S4 -476 % S6 -217 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 40e31c44ecf5 | screen_failed | S2 -11 % S4 -52 % S6 -53 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 68e6a4d394df | screen_failed | S2 -322897 % S4 -1511435 % S6 -687016 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 7e8d747d1474 | screen_failed | S2 -1314 % S4 -6151 % S6 -2835 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | e58be1df75b9 | screen_failed | S2 -11 % S4 -59 % S6 -24 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 0fdd2ff8988f | screen_failed | S2 -10 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | d29894b32c27 | screen_failed | S2 -459611 % S4 -2151371 % S6 -977896 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 8003d77a8be3 | screen_failed | S2 -381942 % S4 -1787812 % S6 -828788 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 93d9f574a009 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 77a9928d9e13 | screen_failed | S2 -10 % S4 -47 % S6 -22 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 0e35855d3d61 | screen_failed | S2 -1 % S4 -7 % S6 4 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | a91ca0120eee | screen_failed | S2 4 % S4 -48 % S6 -30 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 93d1d6905289 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | ad3ef77605bb | screen_failed | S2 -456714 % S4 -2137809 % S6 -971732 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 276282ebe8a9 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 1808c59877a5 | screen_failed | S2 -462361 % S4 -2164244 % S6 -983747 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 7bdaeb87f5ee | screen_failed | S2 -51 % S4 -238 % S6 -108 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 744ddf87b2d7 | screen_failed | S2 -1553 % S4 -7271 % S6 -3333 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | b76d7c860eff | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 45684f9eeedd | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 525dd8c13a94 | screen_failed | S2 -452708 % S4 -2119058 % S6 -963209 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 64fabbeee20e | screen_failed | S2 -457152 % S4 -2139847 % S6 -972665 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 3aca91ba32ee | screen_failed | S2 -262770 % S4 -1229989 % S6 -575348 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 885763348a7c | screen_failed | S2 -460093 % S4 -2153629 % S6 -978923 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | 2bff48ea9600 | screen_failed | S2 -139271 % S4 -651902 % S6 -296325 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 8244a8f383dc | screen_failed | S2 -303170 % S4 -1419095 % S6 -645043 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 2c1a08df9404 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 9389ae31b17d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 11f40b660cee | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 4895b8b897bf | screen_failed | S2 -823 % S4 -3853 % S6 -1752 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | c2b89e40a827 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 4251fc310917 | screen_failed | S2 -421 % S4 -1970 % S6 -895 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 5f128f11c009 | screen_failed | S2 -3 % S4 -13 % S6 -17 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 5568649ffd72 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 05822f5bad15 | screen_failed | S2 -37944 % S4 -177610 % S6 -114862 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 4805764814be | screen_failed | S2 -10 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | 8e6b7f0a6a60 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | 29cfe443ae04 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | c8919d4b57ba | screen_failed | S2 -455503 % S4 -2132140 % S6 -969155 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 3562b645cb35 | screen_failed | S2 -29131 % S4 -135843 % S6 -63341 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | f7b4139ecc67 | screen_failed | S2 -386650 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | da9250943f5b | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | 5690636192bc | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 04d5131f362c | screen_failed | S2 -3854 % S4 -18040 % S6 -8200 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 70d63ea46d24 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | ead93c73c583 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 6ece1b77a6f5 | screen_failed | S2 -459905 % S4 -2152735 % S6 -978520 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | fc7c24db0a41 | screen_failed | S2 -376906 % S4 -1764212 % S6 -802608 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 369d9da71d32 | screen_failed |  | - | - | - | sim_failed |
| 83 | 2 | random-248 | new_topology | db8fb0f12d7b | screen_failed | S2 -400925 % S4 -1876670 % S6 -853032 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 3f1b19925b8d | screen_failed | S2 -353 % S4 -1650 % S6 -826 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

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
| S2 | 19 % |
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

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3145 s |
| model calls | 83 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20181 s |
| simulation wall time | 3143 s |
| screening simulations | 2991 |
| screening wall time | 2963 s |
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
