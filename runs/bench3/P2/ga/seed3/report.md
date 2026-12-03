# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/ga/seed3`. Stop reason: **sim_budget**. Selected design: **c0036** (ga-201).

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
| 1 | 1 | ga-001 | new_topology | b466296f34ac | screen_failed | S2 -861067 % S4 -4047014 % S6 -1913098 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -980714 % S4 -4609355 % S6 -2157571 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | a6b341814b25 | screen_failed | S2 -693923 % S4 -3261436 % S6 -1526630 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 25be12f6cbcb | screen_failed | S2 -45 % S4 -211 % S6 -100 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | c641a232004f | screen_failed | S2 -932466 % S4 -4382588 % S6 -2051424 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | a47f4597007f | screen_failed | S2 -759592 % S4 -3570082 % S6 -1671102 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 413552cb3f88 | screen_failed | S2 -17917 % S4 -84208 % S6 -39416 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | be27ee7fb590 | screen_failed | S2 -657895 % S4 -3092105 % S6 -1447368 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 5204d2b556bf | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | ef7e75da4679 | screen_failed |  | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | fdb7513c29e8 | screen_failed | S2 -824 % S4 -3870 % S6 -1820 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | afe647364fb7 | screen_failed | S2 -671883 % S4 -3157852 % S6 -1509868 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 0084f79f30ca | screen_failed | S2 -114 % S4 -537 % S6 -296 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 29ace6d03bf1 | screen_failed | S2 -11122 % S4 -52274 % S6 -24469 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 1970c64f312a | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | d888e2eb56c0 | screen_failed | S2 -82 % S4 -387 % S6 -223 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | e00741820755 | screen_failed | S2 -79 % S4 -377 % S6 -187 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 53cac987dab0 | screen_failed | S2 -190 % S4 -892 % S6 -430 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 54bfca16d8fc | screen_failed | S2 -199991 % S4 -939960 % S6 -428518 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 9edde58d8e74 | screen_failed | S2 -13 % S4 -64 % S6 -29 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 6380d18bf29d | screen_failed | S2 -810250 % S4 -3808174 % S6 -1782580 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | ce453251cd00 | screen_failed | S2 -750203 % S4 -3525953 % S6 -1671905 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 44f4405e9bdd | screen_failed | S2 -811820 % S4 -3815551 % S6 -1809062 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 869619acac45 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 1b8f48550ef1 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | acdf9c74baaf | screen_failed | S2 -6 % S4 -31 % S6 -14 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | ed59a4c66203 | screen_failed | S2 -71 % S4 -336 % S6 -160 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 819eec7ae2f7 | screen_failed | S2 -640668 % S4 -3011234 % S6 -1427990 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | ba318b37ea81 | screen_failed | S2 -18 % S4 -84 % S6 -40 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 099bd9445430 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 69687ea59c72 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 4090fd80168e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 135146d14c77 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 0b542bbd31b9 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 844ce7a10954 | screen_failed | S2 -530 % S4 -2490 % S6 -1160 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 24a08ff1002c | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 353cf40aa61d | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | d9b10985be3d | screen_failed | S2 -1 % S4 -18 % S6 -5 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 295626995ed2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 831213de6899 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 8b791029aa5a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 4c66ce181171 | screen_failed | S2 1 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 16de287af67f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 04595bd522a5 | screen_failed | S2 -754991 % S4 -3548458 % S6 -1660980 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | cad8ffcd0e09 | screen_failed | S2 -3488 % S4 -16393 % S6 -7588 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | e3c8d48a8c2e | screen_failed | S2 -1 % S4 -6 % S6 -39 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 54d4ae153f53 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | b26955963104 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | f392be65769d | screen_failed | S2 -150054 % S4 -705252 % S6 -321849 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 24badbc76bc7 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 2b25d27b93a6 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | bd2eedf24e80 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 04bc1b14a382 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 5db83313165a | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 03cf37a2661e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | d4c959cc3756 | screen_failed | S2 -501 % S4 -2353 % S6 -1101 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | fb421245d731 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | b7f082642231 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 7a877163602b | screen_failed | S2 -204024 % S4 -958913 % S6 -437127 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | e21d99877a7b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | cd901f8d605a | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | c700bb05c0b1 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | d9030e105e3f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 5ca11eba1ead | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 80ab456cfb6b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | a23d93658bca | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 4745b664ef67 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 16bcdf3f7e34 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 053f83befc70 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | af7cbfe252be | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 1a5774d76452 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 1e77b9b897a2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 61566611bc41 | screen_failed | S2 -2 % S4 -0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 46eb84ffa8e5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 7668ba32b42e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | f06686146066 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 1c2918381740 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 8c728b0dc227 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | d9e4e7eeb033 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | cd82ff75a46a | screen_failed | S2 -11449 % S4 -53810 % S6 -24768 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 85752ef38d03 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 72c324f5482a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 06015fdaee5d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | d9e338cd22f8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | bb2e513bd320 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | d71817aa128a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | c177daa3a5a2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 29850c26f8bd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 295f598f125a | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 925e7ba7f9ac | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 662fbe0d82da | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 73434aeaa988 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 0b08715531cc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | c94545fbc7c3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 7de5d2092de8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 6e2495ea5d5d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 3fa7cd4ad8b4 | screen_failed | S2 -197143 % S4 -926571 % S6 -422434 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 167b75c171bf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | d9cbee56922a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 91408a667ae5 | screen_failed | S2 -186646 % S4 -877238 % S6 -400022 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 3998bb176e06 | screen_failed | S2 -237 % S4 -1121 % S6 -516 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 34f9a246d2d2 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 04358d7e013f | screen_failed | S2 -177875 % S4 -836012 % S6 -382217 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | a1b7bcec1bcf | screen_failed | S2 -3753 % S4 -17626 % S6 -8989 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 94c71669b819 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 38f9055d9381 | screen_failed | S2 -979564 % S4 -4603953 % S6 -2155042 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 25c6da0d14f3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | f7006967d31b | screen_failed | S2 -14 % S4 -64 % S6 -31 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 60ea19fdb47b | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 6eebbd97abff | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | bb2c9d58de9f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | d446dea33dc6 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | b68ab884b9df | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 676b365fa6bb | screen_failed | S2 -959907 % S4 -4511563 % S6 -2111795 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | f7cba699b510 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 864b79b723bc | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | eb6aa5776d2d | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 0edb6df9a45c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 359c0544a81e | screen_failed | S2 1 % S4 3 % S6 18 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 50b68494a9ed | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 82ebbbda3816 | screen_failed | S2 -1432 % S4 -6729 % S6 -3230 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 39d9dc852aea | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 07c49be712fc | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | a0cd18c9d568 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 31fdf9b48dc7 | screen_failed | S2 1 % S4 3 % S6 18 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 59040a979d77 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 7473b78798c5 | screen_failed | S2 1 % S4 2 % S6 14 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 06f0b43af039 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 7b9a0388253d | screen_failed | S2 4 % S4 8 % S6 22 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 24cb3e2a4d5e | screen_failed | S2 2 % S4 5 % S6 22 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | e7a440a5ab4a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 52a6da35bb06 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 43fb5646365a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 4e986071f326 | screen_failed | S2 -196623 % S4 -924126 % S6 -421326 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 93278473dc04 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 5c4e87509cc8 | screen_failed | S2 -715967 % S4 -3365045 % S6 -1587283 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | ae1f4012de97 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 58ecb8bdb36a | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | de6be8e5f401 | screen_failed | S2 1 % S4 3 % S6 19 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 5b772eac8584 | screen_failed | S2 -74044 % S4 -348007 % S6 -177293 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | a0786672a62e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 74df104cb952 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 702f4fb26843 | screen_failed | S2 1 % S4 4 % S6 20 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 8cc76036de00 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 03b80d6b3602 | screen_failed | S2 2 % S4 5 % S6 22 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 688e10760aa2 | screen_failed | S2 3 % S4 7 % S6 22 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 16864a804101 | screen_failed | S2 1 % S4 4 % S6 20 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 39028c861e72 | screen_failed | S2 4 % S4 17 % S6 8 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 421f9894c785 | screen_failed | S2 6 % S4 15 % S6 6 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 28944168d36e | screen_failed | S2 2 % S4 5 % S6 22 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 7be7fb5ad07c | screen_failed | S2 1 % S4 3 % S6 14 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | b20ce5d6aaeb | screen_failed | S2 2 % S4 5 % S6 22 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 05262a7e1194 | screen_failed | S2 -1847 % S4 -8661 % S6 -4154 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 6620af7db57f | screen_failed | S2 5 % S4 12 % S6 19 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | acc216b062bc | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 2256a36950e6 | screen_failed | S2 24 % S4 75 % S6 43 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | b2552346d220 | screen_failed | S2 2 % S4 6 % S6 22 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 6428876ac967 | screen_failed | S2 5 % S4 12 % S6 19 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | cab2b21d7f13 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 2e3384df9ad4 | screen_failed | S2 -7 % S4 -22 % S6 -14 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 4e204cdf3ced | screen_failed | S2 3 % S4 6 % S6 22 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 290c92f2761b | screen_failed | S2 1 % S4 2 % S6 13 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 78e076645a51 | screen_failed | S2 -6 % S4 -29 % S6 -48 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | f48f9b5ecd99 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | 0ac001cc1e9c | screen_failed | S2 -4 % S4 -35 % S6 -16 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | b9077900b447 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 961cc65c44b6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | ac5bafd06e2b | screen_failed | S2 5 % S4 12 % S6 12 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 5da59bb77d6d | screen_failed | S2 1 % S4 3 % S6 20 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 3b2962940ce6 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | 437bcbdb82b6 | screen_failed | S2 -654124 % S4 -3074382 % S6 -1452037 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 53c03409f5ce | screen_failed | S2 3 % S4 8 % S6 22 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | a104c318df9a | screen_failed | S2 1 % S4 3 % S6 18 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 886e1370942d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | ba44b2c837e0 | screen_failed | S2 5 % S4 12 % S6 19 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 55e2503b1cde | screen_failed | S2 4 % S4 8 % S6 21 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | 7634d139c11a | screen_failed | S2 38 % S4 75 % S6 129 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | dfba4d39ca23 | screen_failed | S2 0 % S4 0 % S6 3 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | 55396a76bc6a | screen_failed | S2 -7 % S4 -23 % S6 -18 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | 20c5897a8301 | screen_failed | S2 0 % S4 1 % S6 4 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | e6e644340716 | screen_failed | S2 1 % S4 4 % S6 20 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | a149546642a1 | screen_failed | S2 4 % S4 11 % S6 16 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 5db7c3a80e55 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | 686df6c1789e | screen_failed | S2 3 % S4 7 % S6 22 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | 934f2d5a1d0e | screen_failed | S2 4 % S4 8 % S6 22 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 30ad97e51626 | screen_failed | S2 3 % S4 8 % S6 22 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | 27959b3eba34 | screen_failed | S2 2 % S4 7 % S6 22 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | 5d02511bba34 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | 199a532dc2ab | screen_failed | S2 2 % S4 2 % S6 -14 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 5ba0f265aab1 | screen_failed | S2 5 % S4 14 % S6 13 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | ca8f2c8dda83 | screen_failed | S2 -167413 % S4 -786841 % S6 -358946 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | 84f76e488046 | screen_failed | S2 3 % S4 9 % S6 20 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 9c24063ece9a | evaluated | S2 98 % S4 176 % S6 335 % | c0001 | 0/6 | -3.65 | underpower / ripple |
| 65 | 2 | ga-194 | new_topology | 5f87b7931702 | screen_failed | S2 -306 % S4 -1388 % S6 -805 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | 2b884a3cd333 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | 87f4d6e1483f | screen_failed | S2 2 % S4 5 % S6 17 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | 37ec42a48c3c | screen_failed | S2 3 % S4 7 % S6 22 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | a90ca136cace | screen_failed | S2 3 % S4 10 % S6 18 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | e941c1d041b5 | evaluated | S2 172 % S4 437 % S6 442 % | c0002 | 0/6 | -3.69 | underpower / ripple |
| 67 | 2 | ga-200 | new_topology | d9487ee093da | screen_failed | S2 8 % S4 22 % S6 10 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 820f2198e7d6 | evaluated | S2 377 % S4 1126 % S6 795 % | c0003 | 0/6 | 3.58 | underpower / overvoltage / ripple |
| 68 | 1 | ga-202 | new_topology | f4cb336a239a | screen_failed | S2 3 % S4 8 % S6 22 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | 2237df90a6e5 | screen_failed | S2 -12856 % S4 -60424 % S6 -28778 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | a97329ff0fc8 | evaluated | S2 380 % S4 1135 % S6 786 % | c0012 | 0/6 | -3.98 | underpower / ripple |
| 69 | 1 | ga-205 | new_topology | 650d5004bba0 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | 371f59b557f3 | screen_failed | S2 30 % S4 141 % S6 67 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | 01d3483fe864 | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | 21ae59c3de0c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | c4c0670e25b3 | evaluated | S2 380 % S4 1134 % S6 786 % | c0029 | 0/6 | -3.98 | underpower / ripple |
| 70 | 3 | ga-210 | new_topology | a701f3e50609 | screen_failed | S2 -144106 % S4 -677300 % S6 -327345 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 6970e23d2f32 | evaluated | S2 276 % S4 666 % S6 812 % | c0038 | 0/6 | -3.86 | underpower / ripple |
| 71 | 2 | ga-212 | new_topology | f451137b1e84 | evaluated | S2 379 % S4 1132 % S6 768 % | c0039 | 0/6 | -3.98 | underpower / ripple |
| 71 | 3 | ga-213 | new_topology | dc0a4f038141 | screen_failed | S2 -4 % S4 -17 % S6 -378 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | f51755374f8a | evaluated | S2 181 % S4 425 % S6 489 % | c0048 | 0/6 | -14.07 | underpower / ripple |
| 72 | 2 | ga-215 | new_topology | 33849c0083fd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | 00d8c70f01c8 | screen_failed | S2 3 % S4 1 % S6 7 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 9855e292fb82 | evaluated | S2 377 % S4 1124 % S6 810 % | c0057 | 0/6 | 3.58 | underpower / overvoltage / ripple |
| 73 | 2 | ga-218 | new_topology | 1208cf2c23d5 | evaluated | S2 80 % S4 154 % S6 276 % | c0058 | 0/6 | -5.37 | pinned / underpower |
| 73 | 3 | ga-219 | new_topology | 14c04420df44 | screen_failed | S2 -8543 % S4 -40147 % S6 -18500 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0003 | ga-201 | 48 | 3.58 | 5.80 | c0036 | 0/6 |
| c0057 | ga-217 | 8 | 3.58 | 3.66 | c0060 | 0/6 |

67 designs evaluated on the search conditions, 10 distinct structures (excluding the reference).

## Selected design

**c0036**: ga-201 (origin size, topology 820f2198e7d6)

```
C1 C 0 pzp 4.7e-05
D1 D 0 pzn DSCH
D2 D 0 pzn DSI
C2 C pzn n1 4.7e-05
C3 C 0 pzp 9.9e-06
D3 D 0 pzn DSCH
R1 R n1 out 2.01e+05
D4 D n1 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.14 | 6.69 | 6.83e+03 | 0.00805 | 7.21 | 9.4 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S2 | 2.8 | 6.31 | 6.45e+03 | 0.00817 | 13.3 | 16.6 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S3 | 7.16 | 14.6 | 1.48e+04 | 0.00687 | 7.91 | 13.3 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.23 | 4.67 | 4.8e+03 | 0.00935 | 1.69 | 2.53 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 3.38 | 7.11 | 7.26e+03 | 0.00987 | 5.52 | 7.49 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S6 | 2.52 | 5.45 | 5.54e+03 | 0.00859 | 4.73 | 10.3 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.44 | 5.14 | 5.27e+03 | 0.00881 | 2.89 | 4.02 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 3.45 | 7.54 | 7.69e+03 | 0.00651 | 13.1 | 16.4 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 8.47 | 17.3 | 1.75e+04 | 0.00673 | 5.03 | 11.1 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 2.13 | 5.25 | 5.31e+03 | 0.00861 | 5.67 | 28 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0036: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 3.14 | >= 4.5 | -0.30 |
| search | S1 | vout_max | 6.69 | <= 5.5 | -0.22 |
| search | S1 | ripple | 6.83 | <= 0.05 | -135.67 |
| search | S2 | vout_min | 2.8 | >= 4.5 | -0.38 |
| search | S2 | vout_max | 6.31 | <= 5.5 | -0.15 |
| search | S2 | ripple | 6.45 | <= 0.05 | -127.97 |
| search | S3 | vout_max | 14.6 | <= 5.5 | -1.66 |
| search | S3 | ripple | 14.8 | <= 0.05 | -295.04 |
| search | S4 | vout_min | 2.23 | >= 4.5 | -0.50 |
| search | S4 | ripple | 4.8 | <= 0.05 | -95.00 |
| search | S5 | vout_min | 3.38 | >= 4.5 | -0.25 |
| search | S5 | vout_max | 7.11 | <= 5.5 | -0.29 |
| search | S5 | ripple | 7.26 | <= 0.05 | -144.15 |
| search | S6 | vout_min | 2.52 | >= 4.5 | -0.44 |
| search | S6 | ripple | 5.54 | <= 0.05 | -109.78 |
| heldout | H1 | vout_min | 2.44 | >= 4.5 | -0.46 |
| heldout | H1 | ripple | 5.27 | <= 0.05 | -104.40 |
| heldout | H2 | vout_min | 3.45 | >= 4.5 | -0.23 |
| heldout | H2 | vout_max | 7.54 | <= 5.5 | -0.37 |
| heldout | H2 | ripple | 7.69 | <= 0.05 | -152.82 |
| heldout | H3 | vout_max | 17.3 | <= 5.5 | -2.15 |
| heldout | H3 | ripple | 17.5 | <= 0.05 | -349.92 |
| heldout | H4 | vout_min | 2.13 | >= 4.5 | -0.53 |
| heldout | H4 | ripple | 5.31 | <= 0.05 | -105.15 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2205 s |
| model calls | 74 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3201 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14535 s |
| simulation wall time | 2203 s |
| screening simulations | 2631 |
| screening wall time | 1580 s |
| value sizing wall time | 353 s |
| designs proposed / invalid / duplicate | 219 / 0 / 0 |
| structures / passed the screen | 219 / 10 |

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
