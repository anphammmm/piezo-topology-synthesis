# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/random/seed10`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 526a96f97e82 | screen_failed | S2 -165039 % S4 -775682 % S6 -372783 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | a8ea649415ba | screen_failed | S2 -785797 % S4 -3693246 % S6 -1760575 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 0f96626eab80 | screen_failed | S2 -501348 % S4 -2356337 % S6 -1141404 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | b4c941d14ef0 | screen_failed | S2 -1072 % S4 -5038 % S6 -2359 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 78924b7e5f57 | screen_failed | S2 -1362 % S4 -6403 % S6 -3031 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | a93d2e70cbcf | screen_failed | S2 12 % S4 -68 % S6 -33 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 70b8bb7da8b9 | screen_failed | S2 -938499 % S4 -4410946 % S6 -2064698 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 5cf0f9c0290c | screen_failed | S2 -7 % S4 -31 % S6 -49 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e34acff509fa | screen_failed | S2 -55 % S4 -255 % S6 -120 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | b83984dceef8 | screen_failed | S2 -458962 % S4 -2157123 % S6 -1057595 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 5630656b8c77 | screen_failed | S2 -1263 % S4 -5922 % S6 -2777 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | af881071232c | screen_failed | S2 -167 % S4 -786 % S6 -373 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 113f4c25bc24 | screen_failed | S2 -10 % S4 -45 % S6 -25 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 8c917c1a12e4 | screen_failed | S2 -12 % S4 -58 % S6 -63 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 3b0ffa0f1bf9 | screen_failed | S2 -8890 % S4 -41781 % S6 -19810 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 88d74d96f0ce | screen_failed | S2 -534461 % S4 -2511967 % S6 -1200841 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 010c27263b19 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 08c372841201 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 6da74b1968b8 | screen_failed | S2 -726539 % S4 -3414735 % S6 -1610697 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | dfca5dcdb064 | screen_failed | S2 -912827 % S4 -4290286 % S6 -2008219 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | b83c5203804a | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 7d57218a4d31 | screen_failed | S2 -12 % S4 -59 % S6 -63 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 708ba1e728a5 | screen_failed | S2 -596704 % S4 -2804508 % S6 -1348193 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | c6b05d252c65 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | b1e23e5978bf | screen_failed | S2 -770617 % S4 -3621900 % S6 -1725083 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | b31ee5a9ab94 | screen_failed | S2 -853361 % S4 -4010799 % S6 -1877395 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 08fd89924a09 | screen_failed | S2 -1068 % S4 -5019 % S6 -2349 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 2e1fc71a0b2d | screen_failed | S2 -176759 % S4 -830767 % S6 -378906 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 272299303a96 | screen_failed | S2 -38 % S4 -181 % S6 -87 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 679d5544df65 | screen_failed | S2 -476148 % S4 -2237896 % S6 -1047526 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 6b239a287320 | screen_failed | S2 -39364 % S4 -185007 % S6 -86789 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | d4ae64d9e03e | screen_failed | S2 -513589 % S4 -2413866 % S6 -1173560 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | aef27037788d | screen_failed | S2 -622 % S4 -2925 % S6 -1369 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 8b411a6319c5 | screen_failed | S2 36 % S4 -54 % S6 -21 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | cb77748e8a0e | screen_failed | S2 -671330 % S4 -3155253 % S6 -1508584 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 5f9dfc452434 | screen_failed | S2 -1 % S4 -7 % S6 -38 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 3759102d7286 | screen_failed | S2 -700476 % S4 -3292237 % S6 -1552976 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 1aa80a22b171 | screen_failed | S2 -1292 % S4 -6033 % S6 -2945 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 81c8ad795116 | screen_failed | S2 -723337 % S4 -3399684 % S6 -1603603 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 7a31612e6080 | screen_failed | S2 -169401 % S4 -796163 % S6 -363491 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | c98ee39743d7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 23406c40a888 | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 08fca9db5072 | screen_failed | S2 -961892 % S4 -4520893 % S6 -2116163 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 8402ad3db3f4 | screen_failed | S2 -19788 % S4 -93004 % S6 -43534 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | ecbdf0311924 | screen_failed | S2 -201003 % S4 -944716 % S6 -430676 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | c7f696483d60 | screen_failed | S2 -85 % S4 -399 % S6 -189 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 776b6b498d05 | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 59b6dede0d53 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | b59ed7fe63ea | screen_failed | S2 -661157 % S4 -3107441 % S6 -1454546 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 7c2a93a5bfd7 | screen_failed | S2 -961525 % S4 -4519169 % S6 -2115356 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 6310dc5e7625 | screen_failed | S2 -13 % S4 -59 % S6 -64 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 343766d4b549 | screen_failed | S2 -883748 % S4 -4153614 % S6 -1963512 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | e932c43f2cea | screen_failed | S2 -1275 % S4 -5994 % S6 -2806 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 1d607eedd176 | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 4f67aa3e4e94 | screen_failed | S2 -526 % S4 -2465 % S6 -1178 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | a18419d8950f | screen_failed | S2 -2016 % S4 -9473 % S6 -4503 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 2f5fa4f5e465 | screen_failed | S2 -208 % S4 -978 % S6 -469 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | c0e0addb27c1 | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | c5fe07dee0df | screen_failed | S2 1 % S4 1 % S6 -10 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | c8bbde5b6896 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | a33b50815504 | screen_failed | S2 -750194 % S4 -3525909 % S6 -1666977 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 700c2f27f230 | screen_failed | S2 -424628 % S4 -1995754 % S6 -941922 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 43c7634c893c | screen_failed | S2 -771181 % S4 -3624552 % S6 -1733542 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 47777e05eaf7 | screen_failed | S2 -922577 % S4 -4336109 % S6 -2029669 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 247e1debccfe | screen_failed | S2 -77055 % S4 -361721 % S6 -168783 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 5593e98b8efb | screen_failed | S2 -935278 % S4 -4395805 % S6 -2057611 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | a28aa40b4698 | screen_failed | S2 -766544 % S4 -3602756 % S6 -1708201 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 399b4ea620d5 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | f562bfcd1795 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | d682a6677bbc | screen_failed | S2 5 % S4 13 % S6 -23 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | aec182384c28 | screen_failed | S2 -981272 % S4 -4611978 % S6 -2158799 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | ae3ebf8b7b1c | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 5b672b41481c | screen_failed | S2 -989051 % S4 -4648542 % S6 -2175913 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 6d5ec238fb83 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 7b54581c20e8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 4ee41216d4da | screen_failed | S2 -137 % S4 -646 % S6 -301 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | eb86e0ca2b26 | screen_failed | S2 -1261 % S4 -5926 % S6 -2868 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | b6ecb97af9ca | screen_failed | S2 41 % S4 -174 % S6 -1 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | b82b77643ddc | screen_failed | S2 -830299 % S4 -3902407 % S6 -1826660 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 60528e1e7754 | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | fe8e61254312 | screen_failed | S2 120 % S4 -46 % S6 140 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | d23fcb6a52d9 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | aeed27f29632 | screen_failed | S2 -12 % S4 -57 % S6 -27 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 80a87c9d82e9 | screen_failed | S2 -592430 % S4 -2784420 % S6 -1353467 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | a44284777c17 | screen_failed | S2 -1 % S4 -6 % S6 -36 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 5ada9a3adf1a | screen_failed | S2 -10500 % S4 -49347 % S6 -23383 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 036c5d84ccbd | screen_failed | S2 -976698 % S4 -4590481 % S6 -2148736 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | f4b0157280e2 | screen_failed |  | - | - | - | sim_failed |
| 30 | 2 | random-089 | new_topology | 3562eb3936c1 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 981f40b208d9 | screen_failed | S2 -230 % S4 -1080 % S6 -541 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | cb8d3736534b | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 0b3368b6622d | screen_failed | S2 -419 % S4 -1970 % S6 -900 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 008d8ebca2fa | screen_failed | S2 -12582 % S4 -59134 % S6 -27681 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 1cda010da6ff | screen_failed | S2 -887326 % S4 -4170430 % S6 -1970381 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 10e1130694a4 | screen_failed | S2 -15752 % S4 -74033 % S6 -34654 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f996d54d46c8 | screen_failed | S2 -821011 % S4 -3858786 % S6 -1846042 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 7e6959a02a74 | screen_failed | S2 -82727 % S4 -388818 % S6 -182001 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 76808accb150 | screen_failed | S2 -118 % S4 -554 % S6 -261 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 68474621ce45 | screen_failed | S2 -105241 % S4 -55 % S6 -1438 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | ef4de63bccea | screen_failed | S2 -268 % S4 -1258 % S6 -687 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 758c543f6622 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 1810d1f548a3 | screen_failed | S2 -61 % S4 -286 % S6 -169 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | e0328271ef9d | screen_failed | S2 -775877 % S4 -3646621 % S6 -1706937 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | b4d15572b260 | screen_failed | S2 -679254 % S4 -3192492 % S6 -1508144 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | b6b4753607e2 | screen_failed | S2 -120 % S4 -565 % S6 -264 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | e1404871194d | screen_failed | S2 -961033 % S4 -4516857 % S6 -2114274 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 317f2e0c1162 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | ba6a539889e6 | screen_failed | S2 -925375 % S4 -4349261 % S6 -2035824 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 07cf46784b8f | screen_failed | S2 -671346 % S4 -3155327 % S6 -1508615 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | dd562b9e2286 | screen_failed |  | - | - | - | sim_failed |
| 37 | 3 | random-111 | new_topology | d756dd895488 | screen_failed | S2 -7962 % S4 -37422 % S6 -17516 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 194b0781bbf7 | screen_failed | S2 -804954 % S4 -3783274 % S6 -1771016 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 8db95b7de83e | screen_failed | S2 -671330 % S4 -3155249 % S6 -1508582 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 2af9af1103a4 | screen_failed | S2 -14 % S4 -65 % S6 -30 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 486c5380f8fb | screen_failed | S2 -8293 % S4 -38684 % S6 -31220 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 7f281f5a1d0f | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 158280d478ec | screen_failed | S2 -496 % S4 -2332 % S6 -1095 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | a608d02d354e | screen_failed | S2 -664186 % S4 -3121676 % S6 -1507917 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 61ce5e53c243 | screen_failed | S2 -16028 % S4 -75331 % S6 -35575 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 7015b584fab8 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 878d8c75e6dd | screen_failed | S2 -707 % S4 -3325 % S6 -1564 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 60a2e555e559 | screen_failed | S2 -971636 % S4 -4566689 % S6 -2137599 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 46433f92812a | screen_failed | S2 -897777 % S4 -4219553 % S6 -1975110 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | b8a60b82c70a | screen_failed | S2 -200041 % S4 -940194 % S6 -428624 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 6d8889cc74b8 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 4565f5d27a11 | screen_failed | S2 -302 % S4 -1421 % S6 -703 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 28c82d7c05ff | screen_failed | S2 -837125 % S4 -3934489 % S6 -1841675 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 0afe5569846d | screen_failed | S2 -179084 % S4 -841695 % S6 -383872 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 45fd5f0d9ebb | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 8168ee48a436 | screen_failed | S2 -888984 % S4 -4178227 % S6 -1975176 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 1ac7e917f43a | screen_failed | S2 -936448 % S4 -4401307 % S6 -2060186 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | ed8c6b79e35e | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 534b57fac3bc | screen_failed | S2 -978086 % S4 -4597003 % S6 -2151807 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | e6dd1c3d7d60 | screen_failed | S2 -987330 % S4 -4640451 % S6 -2172126 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 576ebb97d963 | screen_failed | S2 -962506 % S4 -4523780 % S6 -2117514 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 03909715a369 | screen_failed | S2 -12 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 07e770aff914 | screen_failed | S2 -953513 % S4 -4481509 % S6 -2097728 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 16ea0c2f3ff0 | screen_failed | S2 -737461 % S4 -3466066 % S6 -1643464 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 6411f4f2dc1a | screen_failed | S2 -860486 % S4 -4044217 % S6 -1893072 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 380b42b99eb8 | screen_failed | S2 -979429 % S4 -4603319 % S6 -2154745 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 267b47d153ed | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 5a34c32938bd | screen_failed | S2 -41 % S4 -194 % S6 -127 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 4a2d174603bf | screen_failed | S2 -58836 % S4 -276531 % S6 -129505 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | f44b96a252ad | screen_failed | S2 -861393 % S4 -4048547 % S6 -1895079 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | e0eb619c3cbe | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 42ac0fab2e93 | screen_failed | S2 -657896 % S4 -3092109 % S6 -1447394 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | f1325031dfd5 | screen_failed | S2 -14 % S4 -67 % S6 -34 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 55c52b37e9d9 | screen_failed | S2 -597249 % S4 -2807078 % S6 -1349346 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 704d79fd5020 | screen_failed | S2 -983606 % S4 -4622948 % S6 -2163939 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | e022c0f65d97 | screen_failed | S2 -2751 % S4 -12932 % S6 -6220 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | bb756640434d | screen_failed | S2 -13 % S4 -60 % S6 -28 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 366230664b65 | screen_failed | S2 -742929 % S4 -3491764 % S6 -1645663 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | e1082b14af04 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | a2b6d2ebfc40 | screen_failed | S2 -182514 % S4 -857858 % S6 -391206 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | de663d73bda4 | screen_failed | S2 -34 % S4 -161 % S6 -77 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | dd625544c566 | screen_failed | S2 -722352 % S4 -3395058 % S6 -1589184 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | a042c5e4cfdd | screen_failed | S2 -137658 % S4 -646984 % S6 -312180 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | a1cc53ce499e | screen_failed | S2 -72046 % S4 -338618 % S6 -158503 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 2fb62e19dbad | screen_failed | S2 -465 % S4 -2156 % S6 -1070 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 7f5e351a31bb | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | 3c5e8f6b9ff3 | screen_failed | S2 -694625 % S4 -3264739 % S6 -1528176 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | e4e969a6a834 | screen_failed | S2 -440287 % S4 -2069315 % S6 -969207 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 27cfb1a81044 | screen_failed | S2 -975757 % S4 -4586057 % S6 -2146666 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 95652dff20b6 | screen_failed | S2 -116675 % S4 -548372 % S6 -265372 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 871684b4b4a5 | screen_failed | S2 -211632 % S4 -994673 % S6 -455171 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 9db62f0953b2 | screen_failed | S2 -137474 % S4 -646128 % S6 -311779 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 598fe79c260a | screen_failed | S2 -657895 % S4 -3092107 % S6 -1447381 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | b092756c045f | screen_failed | S2 -205343 % S4 -965073 % S6 -440233 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 688ecc8df486 | screen_failed | S2 -808245 % S4 -3798752 % S6 -1801022 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 31fc6bd0bd15 | screen_failed | S2 -6 % S4 -26 % S6 -12 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | b4dbe409eb99 | screen_failed | S2 -910269 % S4 -4278263 % S6 -2020649 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 952f623f5259 | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 9949623dc6d5 | screen_failed | S2 -715769 % S4 -3364113 % S6 -1612011 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 6f42e3eade44 | screen_failed | S2 -987737 % S4 -4642362 % S6 -2173020 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 83e1c4387656 | screen_failed | S2 -736497 % S4 -3461539 % S6 -1641155 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | afe0d08b88d4 | screen_failed | S2 -2041 % S4 -9584 % S6 -4646 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 8c311028950e | screen_failed | S2 -199817 % S4 -939139 % S6 -428147 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 5591713052aa | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 41a9dbcb07f1 | screen_failed | S2 -184 % S4 -876 % S6 -407 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 486429f0f1b6 | screen_failed | S2 -200277 % S4 -941301 % S6 -429525 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 93a631261f03 | screen_failed | S2 -65672 % S4 -308656 % S6 -144477 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | f9ffa8375c16 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 4df2d5e8f259 | screen_failed | S2 -971468 % S4 -4565899 % S6 -2137229 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 5b2d14d46598 | screen_failed | S2 -809114 % S4 -3802837 % S6 -1789421 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 66b2eeb28eeb | screen_failed | S2 -193 % S4 -905 % S6 -426 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 14c860ca16ff | screen_failed | S2 -978984 % S4 -4601223 % S6 -2153765 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 23e0171947d7 | screen_failed | S2 -976258 % S4 -4588410 % S6 -2147767 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 93b499e4bded | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 632e6b414e33 | screen_failed | S2 -597137 % S4 -2806533 % S6 -1349150 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 9daeac9ded64 | screen_failed | S2 -412 % S4 -1341 % S6 -904 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 57b7ff18c95a | screen_failed | S2 -724292 % S4 -3404171 % S6 -1616513 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 046afcc40886 | screen_failed | S2 -657921 % S4 -3092230 % S6 -1447439 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | f8ace13777d1 | screen_failed | S2 -1557 % S4 -7241 % S6 -3461 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 6ba7daa69756 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | 1990ec5249bb | screen_failed | S2 -1102 % S4 -4542 % S6 -2398 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 7db47b664b42 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | fc3e84ad10b6 | screen_failed | S2 -652 % S4 -3062 % S6 -1455 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | b17f41c725b0 | screen_failed | S2 -888455 % S4 -4175738 % S6 -1973986 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 79259863cf28 | screen_failed | S2 -205155 % S4 -964203 % S6 -439838 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | eb77042444c1 | screen_failed | S2 -616828 % S4 -2899093 % S6 -1394538 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 16ad0250dfb4 | screen_failed | S2 -864416 % S4 -4062753 % S6 -1901715 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | f4e30f8e8f71 | screen_failed | S2 -936162 % S4 -4399963 % S6 -2059557 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | aaa36a90f827 | screen_failed | S2 -13 % S4 -61 % S6 -29 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 949f7ccdf71b | screen_failed | S2 -154 % S4 -723 % S6 -342 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | a943903052a8 | screen_failed | S2 -116 % S4 -544 % S6 -317 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 69cc37e79bc4 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 43b45228012f | screen_failed | S2 -1391 % S4 -6538 % S6 -3060 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 61c04afd3d87 | screen_failed | S2 -22127 % S4 -103997 % S6 -48679 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 5d9c943129f7 | screen_failed | S2 -306 % S4 -1439 % S6 -708 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | fcca47fa7642 | screen_failed | S2 -968906 % S4 -4553857 % S6 -2131594 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | e54ad7dc2a2b | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 70a2123c2311 | screen_failed | S2 -539545 % S4 -2535862 % S6 -1211793 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | bbc07f345fd2 | screen_failed | S2 -775380 % S4 -3644138 % S6 -1705845 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 03cca0875697 | screen_failed | S2 -37 % S4 -174 % S6 -115 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 0dffea6219d0 | screen_failed | S2 -73111 % S4 -343619 % S6 -175013 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | d58f408269d4 | screen_failed | S2 -194712 % S4 -915149 % S6 -428367 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 1b626d32b868 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 308efbe5483b | screen_failed | S2 -919483 % S4 -4321570 % S6 -2022862 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 38b8cb93defd | screen_failed | S2 -809066 % S4 -3802613 % S6 -1802845 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 3a95462df09a | screen_failed | S2 -155076 % S4 -728859 % S6 -341171 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | dfcd01214b61 | screen_failed | S2 -368164 % S4 -1730373 % S6 -809962 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 21d3f3a6fc2a | screen_failed |  | - | - | - | sim_failed |
| 75 | 1 | random-223 | new_topology | fefc76db81ae | screen_failed | S2 -961455 % S4 -4518837 % S6 -2115200 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | f83d9221d5c6 | screen_failed | S2 -861181 % S4 -4047531 % S6 -1894647 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 78bc86d3d742 | screen_failed | S2 -766111 % S4 -3600721 % S6 -1724396 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 577a699b97e6 | screen_failed | S2 -934342 % S4 -4391409 % S6 -2055553 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 31ba98ab86e2 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 7855e2f9ce28 | screen_failed | S2 -5640 % S4 -26498 % S6 -14170 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | a184f7b86d07 | screen_failed | S2 -9693 % S4 -45558 % S6 -21325 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | b5242796031a | screen_failed | S2 -3114 % S4 -14635 % S6 -6851 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | d008ab6ae55c | screen_failed | S2 -58 % S4 -271 % S6 -129 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 2cfaa0133a54 | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 083239b2543a | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 10e5445fee2a | screen_failed | S2 -149249 % S4 -701469 % S6 -320132 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | ecb37839e5b7 | screen_failed | S2 -763706 % S4 -3589419 % S6 -1701882 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | a8ffe881cf1a | screen_failed | S2 -982290 % S4 -4616764 % S6 -2161039 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | 94d78330e1da | screen_failed | S2 -12 % S4 -54 % S6 -26 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 5f03a1a3f9a8 | screen_failed | S2 -334992 % S4 -1574463 % S6 -743299 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 96b3dd0cc0db | screen_failed | S2 -978968 % S4 -4601152 % S6 -2153731 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | 3ea4ce071b5d | screen_failed | S2 -890769 % S4 -4186613 % S6 -1979123 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | dcd499143ec8 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 5938deaa4581 | screen_failed | S2 -970995 % S4 -4563676 % S6 -2136189 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 52aef73012b0 | screen_failed | S2 -2239 % S4 -10524 % S6 -4926 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | cd38bf8fc03f | screen_failed | S2 -74045 % S4 -348009 % S6 -177291 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | dcb5d53fd8f1 | screen_failed | S2 -536520 % S4 -2521721 % S6 -1212516 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | 41039e3ea2a1 | screen_failed | S2 -950536 % S4 -4467521 % S6 -2091180 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 23226fe4cece | screen_failed | S2 -155 % S4 -674 % S6 -368 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | cf2dcacdf0cf | screen_failed | S2 -810836 % S4 -3810929 % S6 -1806789 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 5d9d1f4c0da1 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | a163a5129840 | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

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
| wall time | 2560 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14960 s |
| simulation wall time | 2558 s |
| screening simulations | 3003 |
| screening wall time | 2411 s |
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
