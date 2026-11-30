# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/random/seed2`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -601604 % S4 -2827537 % S6 -1336995 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 547a697fdb7a | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -638103 % S4 -2999080 % S6 -1422274 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | fce7e75218a6 | screen_failed | S2 -64 % S4 -303 % S6 -145 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 714ba2f5010f | screen_failed | S2 -161 % S4 -756 % S6 -359 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | cdeee3a3144d | screen_failed | S2 -220 % S4 -1032 % S6 -1441 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 930307206cf8 | screen_failed | S2 -32 % S4 -149 % S6 -69 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 3c1893acad39 | screen_failed | S2 -959828 % S4 -4511178 % S6 -2111634 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 57e9a5e798e8 | screen_failed | S2 -908966 % S4 -4272141 % S6 -2004971 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 92aa7286aed1 | screen_failed | S2 -204019 % S4 -958890 % S6 -437114 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 68062567e1a1 | screen_failed | S2 -549214 % S4 -2581307 % S6 -1224375 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 1f6cd5b5aaa9 | screen_failed | S2 -560 % S4 -2634 % S6 -1235 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 4f975407b3c8 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 425242cd12a9 | screen_failed | S2 -16 % S4 -77 % S6 -71 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | c22294ce8c38 | screen_failed | S2 -878 % S4 -4145 % S6 -1971 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | efa6b8f84535 | screen_failed | S2 -890485 % S4 -4185278 % S6 -1978492 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 84a5ca4a39d2 | screen_failed | S2 -13 % S4 -59 % S6 -61 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 43fab03bbc16 | screen_failed |  | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | d1788829cbe6 | screen_failed | S2 -596703 % S4 -2804502 % S6 -1348186 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 49e23b502ad0 | screen_failed | S2 -491773 % S4 -2311331 % S6 -1081900 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | c09a28e79ff1 | screen_failed | S2 -2360 % S4 -11090 % S6 -5382 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 61ada920d30f | screen_failed | S2 -885754 % S4 -4163042 % S6 -1967988 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | fe684d314d41 | screen_failed | S2 1 % S4 6 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 951b92f327f7 | screen_failed | S2 -204079 % S4 -959009 % S6 -437229 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 97dd7d60aa57 | screen_failed | S2 -6 % S4 -29 % S6 -48 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | d2830b0c885e | screen_failed | S2 -596705 % S4 -2804512 % S6 -1348195 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 094facc9b71d | screen_failed | S2 -202159 % S4 -950148 % S6 -433800 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | a6190eac3b5a | screen_failed | S2 -11585 % S4 -54451 % S6 -25488 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 687fcd0bbbb1 | screen_failed | S2 -136 % S4 -640 % S6 -333 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | d84cf25bfff1 | screen_failed | S2 -506036 % S4 -2378369 % S6 -1122295 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 6b7ab583022f | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 1674d2b33a81 | screen_failed | S2 -2 % S4 -8 % S6 -38 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | a6c51e10fee4 | screen_failed | S2 -536251 % S4 -2520380 % S6 -1186462 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 9f35838ce9db | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 3ac02f121f4e | screen_failed | S2 -204282 % S4 -960130 % S6 -437706 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | eba0ffbe0f9f | screen_failed | S2 -743228 % S4 -3493170 % S6 -1635101 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 107d2a1e5441 | screen_failed | S2 -322173 % S4 -1514213 % S6 -708780 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 7b573ba7400c | screen_failed | S2 -19 % S4 -86 % S6 -53 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 33725e0db6ab | screen_failed | S2 -902888 % S4 -4243574 % S6 -1986354 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | a395409362d7 | screen_failed | S2 -596750 % S4 -2804723 % S6 -1348286 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | fc0008ed1ed1 | screen_failed | S2 -219968 % S4 -1033848 % S6 -483929 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | a958295dce82 | screen_failed | S2 -168 % S4 -790 % S6 -34 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | a3173d5383bc | screen_failed | S2 -15 % S4 -65 % S6 -63 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 5a00b37a100d | screen_failed | S2 -875 % S4 -4115 % S6 -1926 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 6f2e147de296 | screen_failed | S2 -672897 % S4 -3162616 % S6 -1480373 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 2634af66f316 | screen_failed | S2 -810634 % S4 -3809991 % S6 -1806339 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 126ed070916c | screen_failed | S2 -943330 % S4 -4433650 % S6 -2075325 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 7cd66fd35d04 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 96bf5d02fb7a | screen_failed | S2 -11841 % S4 -55636 % S6 -26371 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 6764a10e7233 | screen_failed | S2 -584347 % S4 -2746430 % S6 -1350510 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | b22b27a9d060 | screen_failed | S2 -974598 % S4 -4580611 % S6 -2144116 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | e3de987f2607 | screen_failed | S2 -11 % S4 -52 % S6 -20 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | a0b4f0344d3b | screen_failed | S2 -972263 % S4 -4569636 % S6 -2138980 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 39582de6a6c4 | screen_failed | S2 -979525 % S4 -4603767 % S6 -2154955 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | f10fb8d1752d | screen_failed | S2 -49104 % S4 -230544 % S6 -108232 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | f960e05d05d1 | screen_failed | S2 -783512 % S4 -3682505 % S6 -1744568 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | c19929fffeb2 | screen_failed | S2 20 % S4 46 % S6 45 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 83ffd4bc7244 | screen_failed | S2 -208531 % S4 -980022 % S6 -447516 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 9b4744d1758c | screen_failed | S2 -16 % S4 -76 % S6 -36 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 51572b1c077f | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 4fc0d216dfe6 | screen_failed | S2 -742144 % S4 -3488079 % S6 -1675587 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 9319f5165048 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 1d4456b6e3c3 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 87e9da98603b | screen_failed | S2 -195277 % S4 -917799 % S6 -418449 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 779cfded0f9b | screen_failed | S2 -33 % S4 -138 % S6 -69 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 70b95633f300 | screen_failed | S2 -784201 % S4 -3685744 % S6 -1761078 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 4b1502dfc9a0 | screen_failed | S2 -672391 % S4 -3160236 % S6 -1510862 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | f77c44eb2452 | screen_failed | S2 -616840 % S4 -2899146 % S6 -1367561 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 3bdc17b9657d | screen_failed | S2 -96823 % S4 -455068 % S6 -215113 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | f316ac8a44f0 | screen_failed | S2 -271112 % S4 -1274198 % S6 -607855 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 453689af5b91 | screen_failed | S2 -962142 % S4 -4522099 % S6 -2116719 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 9a95cbd27483 | screen_failed | S2 -166481 % S4 -782463 % S6 -356962 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | ccb37bcefce9 | screen_failed | S2 -12 % S4 -59 % S6 -62 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | e5d727b5b856 | screen_failed | S2 -941 % S4 -4425 % S6 -2242 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 0003e83ac557 | screen_failed |  | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 7886a0eec794 | screen_failed | S2 -979148 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 3f5aa8a9a6b6 | screen_failed | S2 -1990 % S4 -9352 % S6 -4416 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 7f35de8d8acb | screen_failed | S2 -978837 % S4 -4600535 % S6 -2153442 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | a1eae5c4dfb8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 0198994c3121 | screen_failed | S2 -137574 % S4 -646602 % S6 -311994 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | a35849c7bd60 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 9fea28f438f7 | screen_failed | S2 -584600 % S4 -2747620 % S6 -1320909 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 135dc990a462 | screen_failed |  | - | - | - | sim_failed |
| 28 | 3 | random-084 | new_topology | 53d2781e545e | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 11c3dbac1073 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | becea8499125 | screen_failed | S2 -204053 % S4 -959035 % S6 -437191 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 1070a8d0df25 | screen_failed | S2 -732321 % S4 -3441906 % S6 -1623498 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | a273ae8c3f45 | screen_failed | S2 -149 % S4 -670 % S6 -334 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 0b25194df1a3 | screen_failed | S2 -1008 % S4 -4583 % S6 -2328 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | d4b52a9ddf09 | screen_failed | S2 -10689 % S4 -50240 % S6 -23586 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 85c76cf0c08c | screen_failed | S2 -792908 % S4 -3726669 % S6 -1766885 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 41d8a8ef5a3e | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 76efcdc4bb22 | screen_failed | S2 -851382 % S4 -4001493 % S6 -1873043 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 4d4a096c4de9 | screen_failed | S2 -3 % S4 -15 % S6 -14 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 46e4efd6b613 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 2af200826911 | screen_failed | S2 -986229 % S4 -4635276 % S6 -2169704 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 9edb27c09511 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | a4223351c151 | screen_failed | S2 -952603 % S4 -4477235 % S6 -2095729 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | a1a50786a641 | screen_failed | S2 -982730 % S4 -4618833 % S6 -2162007 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | cd8447fed3bf | screen_failed | S2 -78447 % S4 -368701 % S6 -187950 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | e953872eb3cb | screen_failed | S2 -2 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 4d0dac5a53c8 | screen_failed | S2 -729734 % S4 -3429750 % S6 -1647277 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | c97451428606 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | ba5be3e5c008 | screen_failed | S2 -232 % S4 -1093 % S6 -524 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 8e19f9ba4cdc | screen_failed | S2 -5478 % S4 -25747 % S6 -12052 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 49cf16e07d99 | screen_failed | S2 -820492 % S4 -3856315 % S6 -1844250 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 5f25b80876e1 | screen_failed | S2 -427 % S4 -2008 % S6 -996 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 54a05bd82856 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | eb9d539d9c65 | screen_failed | S2 -765665 % S4 -3598625 % S6 -1706217 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 8a3d62764f03 | screen_failed | S2 -11727 % S4 -55081 % S6 -25817 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | e6c376528ef4 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 407e7941d591 | screen_failed | S2 -816658 % S4 -3838294 % S6 -1819736 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 7a2185771fa2 | screen_failed | S2 -814164 % S4 -3826572 % S6 -1813506 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 3825aecc7a29 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | bc651ba55200 | screen_failed | S2 -934662 % S4 -4392913 % S6 -2056257 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 91151f19b425 | screen_failed | S2 -687956 % S4 -3233395 % S6 -1513504 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 4f66b56845e2 | screen_failed | S2 -976853 % S4 -4591212 % S6 -2149078 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | 8f3d781fc5ad | screen_failed | S2 -135014 % S4 -634566 % S6 -306222 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 85b3106fabf8 | screen_failed | S2 -448 % S4 -2504 % S6 -1021 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 5400936b1364 | screen_failed | S2 -1111 % S4 -5224 % S6 -2445 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | d6379723941b | screen_failed | S2 -12 % S4 -57 % S6 -27 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | ff7f807b9944 | screen_failed | S2 -1198 % S4 -5625 % S6 -2690 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | d84805060ef8 | screen_failed | S2 -825853 % S4 -3881520 % S6 -1834983 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | a11c33887e68 | screen_failed | S2 -786005 % S4 -3694207 % S6 -1751474 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 7d5579a2f3e4 | screen_failed | S2 -932200 % S4 -4381342 % S6 -2050841 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | da651247960c | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | e090a0c60e4f | screen_failed | S2 -534391 % S4 -2511757 % S6 -1229998 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | d82a35987514 | screen_failed | S2 -7120 % S4 -33463 % S6 -15622 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 5f6b14dbaf84 | screen_failed | S2 -1889 % S4 -8880 % S6 -4158 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 22e94c238e8a | screen_failed | S2 -975549 % S4 -4585080 % S6 -2146208 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 8fb2e92f48d6 | screen_failed | S2 -57 % S4 -266 % S6 -85 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 7fdc69c203f4 | screen_failed | S2 -979189 % S4 -4602190 % S6 -2154216 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 0756924bf7c8 | screen_failed | S2 -821966 % S4 -3863209 % S6 -1808328 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 38432c35f5d1 | screen_failed | S2 -864525 % S4 -4063266 % S6 -1901954 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | c7a926564050 | screen_failed | S2 -17 % S4 -81 % S6 -39 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | e4008840c8fd | screen_failed | S2 -2317 % S4 -10876 % S6 -5047 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | e132bf8840a9 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 463aefb55a99 | screen_failed | S2 -966715 % S4 -4543557 % S6 -2126773 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | b05d2b1bdf5f | screen_failed | S2 -244 % S4 -1147 % S6 -570 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | b2148d35f783 | screen_failed | S2 -330 % S4 -1549 % S6 -730 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 228815155226 | screen_failed | S2 -981985 % S4 -4615329 % S6 -2160367 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 1b54258a8bed | screen_failed | S2 -938627 % S4 -4411548 % S6 -2064987 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 455250562dde | screen_failed | S2 -496 % S4 -2332 % S6 -1092 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | f7e22a9c5978 | screen_failed | S2 -15981 % S4 -75110 % S6 -35630 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 7a5511697f2a | screen_failed | S2 -671330 % S4 -3155253 % S6 -1508584 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | d71afe378578 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | c5e2f8ccaa65 | screen_failed | S2 -549215 % S4 -2581310 % S6 -1224378 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 7d7bd6c86a01 | screen_failed | S2 -849795 % S4 -3994038 % S6 -1886368 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | a91429e3f127 | screen_failed | S2 -979886 % S4 -4605463 % S6 -2155748 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | e8e6d359e694 | screen_failed | S2 -1239 % S4 -5823 % S6 -2760 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 8c889a6a5615 | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 8532bd38ada2 | screen_failed | S2 -953905 % S4 -4483384 % S6 -2098596 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | fa4cb3ef73d6 | screen_failed | S2 -791922 % S4 -3722033 % S6 -1742229 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | fa318823a3ab | screen_failed | S2 -13 % S4 -59 % S6 -64 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | b2567634b4b0 | screen_failed | S2 -206258 % S4 -969465 % S6 -442329 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | d2dccc40fc1a | screen_failed | S2 -964626 % S4 -4533744 % S6 -2122178 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | d8c0cc3eb0fa | screen_failed | S2 -791550 % S4 -3720284 % S6 -1763861 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 7abde1537a37 | screen_failed | S2 -172367 % S4 -810125 % S6 -369525 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 13c11830734d | screen_failed | S2 -3 % S4 -14 % S6 -7 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | aac71a20c80a | screen_failed | S2 -716704 % S4 -3368507 % S6 -1588914 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | 36aa9a9fca86 | screen_failed | S2 -314 % S4 -1332 % S6 -750 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 0172c2544214 | screen_failed | S2 -968601 % S4 -4552425 % S6 -2130923 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | c21f433279b9 | screen_failed | S2 -96189 % S4 -452104 % S6 -214874 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | bb5cd3003d47 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 34f0bde898d2 | screen_failed | S2 -593752 % S4 -2790634 % S6 -1319526 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | ae59bd5b7fdf | screen_failed | S2 -1884 % S4 -8857 % S6 -4036 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 8a6c23b7d821 | screen_failed | S2 -708083 % S4 -3328160 % S6 -1557789 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | a24f223eddda | screen_failed | S2 -739557 % S4 -3475918 % S6 -1639526 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 6c6264aa5825 | screen_failed | S2 -604156 % S4 -2839535 % S6 -1348291 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | af772600dbb7 | screen_failed | S2 -888432 % S4 -4175628 % S6 -1973934 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 91cab4d36c3e | screen_failed | S2 -331 % S4 -1557 % S6 -737 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 380ec8969dab | screen_failed | S2 -161 % S4 -757 % S6 -355 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | d098d6604a88 | screen_failed | S2 -12 % S4 -59 % S6 -63 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 3b1a8d9bdaff | screen_failed | S2 -25 % S4 -120 % S6 -61 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | b43fd5980ab6 | screen_failed | S2 -171240 % S4 -804824 % S6 -376728 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 9505aa236168 | screen_failed | S2 -793691 % S4 -3730349 % S6 -1746125 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 9d6aaa39183f | screen_failed | S2 -788114 % S4 -3704137 % S6 -1733852 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | e384d2978742 | screen_failed | S2 -2031 % S4 -9545 % S6 -4469 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 90d0bcaafbaa | screen_failed | S2 -42 % S4 -198 % S6 -92 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 421440dca05b | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 0787587c172a | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | 81d2010d967d | screen_failed | S2 -127932 % S4 -601278 % S6 -274568 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 5d26f50806cc | screen_failed | S2 -534390 % S4 -2511631 % S6 -1200685 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 0c7036fd8cbe | screen_failed | S2 -568276 % S4 -2670898 % S6 -1266307 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 74e53fe428ac | screen_failed | S2 -774618 % S4 -3640702 % S6 -1724670 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | ade1e211b30a | screen_failed | S2 -14 % S4 -65 % S6 -31 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 32ed2f8cac70 | screen_failed | S2 -908200 % S4 -4268538 % S6 -1998039 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 695c534cebed | screen_failed | S2 -861320 % S4 -4048206 % S6 -1912443 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 589b23f388d9 | screen_failed | S2 -978906 % S4 -4600859 % S6 -2153594 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 6185499398fc | screen_failed | S2 -26265 % S4 -123445 % S6 -58579 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | af6a74875b25 | screen_failed | S2 -137893 % S4 -648094 % S6 -312804 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 8699ab06973c | screen_failed | S2 -297 % S4 -1381 % S6 -652 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 5b1ce1e4c3ea | screen_failed | S2 -978174 % S4 -4597419 % S6 -2151983 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 9a084e798a4e | evaluated | S2 132 % S4 395 % S6 281 % | c0001 | 0/6 | -5.70 | underpower / ripple |
| 65 | 3 | random-195 | new_topology | 95968ff4c4e7 | screen_failed | S2 -980804 % S4 -4609790 % S6 -2157768 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | da14a6987240 | screen_failed | S2 -139045 % S4 -653510 % S6 -298315 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 4380b2ff4cae | screen_failed | S2 -730699 % S4 -3434287 % S6 -1619909 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 27b8758ecb7f | screen_failed | S2 -17 % S4 -78 % S6 -39 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 38069cba266b | screen_failed | S2 -337 % S4 -1582 % S6 -741 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 40e31c44ecf5 | screen_failed | S2 -16 % S4 -75 % S6 -71 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 68e6a4d394df | screen_failed | S2 -687013 % S4 -3228961 % S6 -1511429 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 7e8d747d1474 | screen_failed | S2 -4469 % S4 -21006 % S6 -9922 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | e58be1df75b9 | screen_failed | S2 -24 % S4 -115 % S6 -53 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 0fdd2ff8988f | screen_failed | S2 -13 % S4 -59 % S6 -62 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | d29894b32c27 | screen_failed | S2 -977896 % S4 -4596110 % S6 -2151371 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 8003d77a8be3 | screen_failed | S2 -867855 % S4 -4078919 % S6 -1928249 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 93d9f574a009 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 77a9928d9e13 | screen_failed | S2 -13 % S4 -60 % S6 -28 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 0e35855d3d61 | screen_failed | S2 -3 % S4 -15 % S6 9 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | a91ca0120eee | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 93d1d6905289 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | ad3ef77605bb | screen_failed | S2 -971731 % S4 -4567136 % S6 -2137810 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 276282ebe8a9 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 1808c59877a5 | screen_failed | S2 -983747 % S4 -4623611 % S6 -2164244 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 7bdaeb87f5ee | screen_failed | S2 -105 % S4 -498 % S6 -234 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 744ddf87b2d7 | screen_failed | S2 -3295 % S4 -15487 % S6 -7284 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | b76d7c860eff | screen_failed | S2 -12 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 45684f9eeedd | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 525dd8c13a94 | screen_failed | S2 -963211 % S4 -4527089 % S6 -2119066 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 64fabbeee20e | screen_failed | S2 -972663 % S4 -4571500 % S6 -2139860 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 3aca91ba32ee | screen_failed | S2 -650556 % S4 -3057615 % S6 -1450000 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 885763348a7c | screen_failed | S2 -978922 % S4 -4600935 % S6 -2153630 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | 2bff48ea9600 | screen_failed | S2 -302606 % S4 -1422240 % S6 -665740 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 8244a8f383dc | screen_failed | S2 -645080 % S4 -3031874 % S6 -1419175 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 2c1a08df9404 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 9389ae31b17d | screen_failed | S2 -195203 % S4 -917455 % S6 -418293 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 11f40b660cee | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 4895b8b897bf | screen_failed | S2 -2121 % S4 -9966 % S6 -4667 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | c2b89e40a827 | screen_failed | S2 -200153 % S4 -940719 % S6 -428861 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 4251fc310917 | screen_failed | S2 -188856 % S4 -887624 % S6 -404807 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 5f128f11c009 | screen_failed | S2 -204088 % S4 -959215 % S6 -437674 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 5568649ffd72 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 05822f5bad15 | screen_failed | S2 -393210 % S4 -1848089 % S6 -911933 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 4805764814be | screen_failed | S2 -12 % S4 -58 % S6 -27 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | 8e6b7f0a6a60 | screen_failed | S2 -11 % S4 -279 % S6 -25 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | 29cfe443ae04 | screen_failed | S2 -155301 % S4 -729916 % S6 -333064 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | c8919d4b57ba | screen_failed | S2 -969155 % S4 -4555027 % S6 -2132140 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 3562b645cb35 | screen_failed | S2 -92563 % S4 -435045 % S6 -229173 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | f7b4139ecc67 | screen_failed | S2 -822667 % S4 -3866545 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | da9250943f5b | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | 5690636192bc | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 04d5131f362c | screen_failed | S2 -13645 % S4 -64131 % S6 -30019 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 70d63ea46d24 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | ead93c73c583 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 6ece1b77a6f5 | screen_failed | S2 -978518 % S4 -4599022 % S6 -2152738 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | fc7c24db0a41 | screen_failed | S2 -806425 % S4 -3790174 % S6 -1784601 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 369d9da71d32 | screen_failed |  | - | - | - | sim_failed |
| 83 | 2 | random-248 | new_topology | db8fb0f12d7b | screen_failed | S2 -853032 % S4 -4009249 % S6 -1876670 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 3f1b19925b8d | screen_failed | S2 -829 % S4 -3894 % S6 -1998 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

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
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 3.33 | >= 4.5 | -0.26 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S1 | settled | 0.0603 | <= 0.02 | -2.02 |
| search | S2 | vout_min | 3.18 | >= 4.5 | -0.29 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | settled | 0.0507 | <= 0.02 | -1.54 |
| search | S3 | vout_max | 7.13 | <= 5.5 | -0.30 |
| search | S3 | ripple | 0.11 | <= 0.05 | -1.20 |
| search | S3 | settled | 0.139 | <= 0.02 | -5.96 |
| search | S4 | vout_min | 2.21 | >= 4.5 | -0.51 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0424 | <= 0.02 | -1.12 |
| search | S5 | vout_min | 3.4 | >= 4.5 | -0.24 |
| search | S5 | ripple | 0.0833 | <= 0.05 | -0.67 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | settled | 0.0993 | <= 0.02 | -3.97 |
| search | S6 | vout_min | 2.81 | >= 4.5 | -0.37 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | settled | 0.032 | <= 0.02 | -0.60 |
| heldout | H1 | vout_min | 2.49 | >= 4.5 | -0.45 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.0467 | <= 0.02 | -1.33 |
| heldout | H2 | vout_min | 3.78 | >= 4.5 | -0.16 |
| heldout | H2 | ripple | 0.0514 | <= 0.05 | -0.03 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | settled | 0.0622 | <= 0.02 | -2.11 |
| heldout | H3 | vout_max | 8.22 | <= 5.5 | -0.49 |
| heldout | H3 | ripple | 0.128 | <= 0.05 | -1.55 |
| heldout | H3 | settled | 0.162 | <= 0.02 | -7.12 |
| heldout | H4 | vout_min | 2.71 | >= 4.5 | -0.40 |
| heldout | H4 | ripple | 0.0506 | <= 0.05 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0465 | <= 0.02 | -1.33 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3553 s |
| model calls | 83 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20814 s |
| simulation wall time | 3551 s |
| screening simulations | 2991 |
| screening wall time | 3372 s |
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
