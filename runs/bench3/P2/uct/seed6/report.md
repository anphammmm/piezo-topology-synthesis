# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/uct/seed6`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | ca55a8a7917a | screen_failed | S2 -112 % S4 -525 % S6 -246 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 54e40d7caafa | screen_failed | S2 -189 % S4 -901 % S6 -434 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | e90f23fb1907 | screen_failed | S2 -3259 % S4 -15284 % S6 -7240 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | f7eed05d9a75 | screen_failed | S2 -13688 % S4 -64334 % S6 -30114 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 644453b122e2 | screen_failed | S2 -882 % S4 -4144 % S6 -1940 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | f38704ab17af | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | e15352050652 | screen_failed | S2 -203 % S4 -780 % S6 -425 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 1ac14a934750 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | f1a7c1b94ffd | screen_failed | S2 -204784 % S4 -962487 % S6 -438921 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 3e952f991d63 | screen_failed | S2 -36570 % S4 -171878 % S6 -80453 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 7283926ddb04 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | e912142fd816 | screen_failed | S2 -810754 % S4 -3810546 % S6 -1801457 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | dc5da546aef8 | screen_failed | S2 -888265 % S4 -4174844 % S6 -1973564 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 22814b09ee75 | screen_failed | S2 -783464 % S4 -3682283 % S6 -1723622 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 5ef7cc0b526c | screen_failed | S2 -182 % S4 -842 % S6 -417 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 3f7d45855910 | screen_failed | S2 -944547 % S4 -4439370 % S6 -2078003 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 9e3f4f4a384b | screen_failed | S2 -276 % S4 -1297 % S6 -607 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | bfac29155068 | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 2fad2f05f503 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | b77752fc6e1f | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 3000c8d7a281 | screen_failed | S2 -440 % S4 -1841 % S6 -938 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 17cf3ea4430a | screen_failed | S2 -820492 % S4 -3856315 % S6 -1844249 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 6d79f26b7ea4 | screen_failed | S2 -74046 % S4 -348014 % S6 -177294 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 7efd017f51cd | screen_failed | S2 -973608 % S4 -4575959 % S6 -2141938 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | ff3b95b2bf81 | screen_failed | S2 -1 % S4 -5 % S6 -18 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 36070e45b480 | screen_failed | S2 -8 % S4 -33 % S6 -17 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 810f5f5635f3 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 7cbec1885264 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 1009d4d32143 | screen_failed | S2 -12 % S4 -57 % S6 -27 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 5b8085c0e7e7 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 6132abd32a45 | screen_failed | S2 -510539 % S4 -2399531 % S6 -1123185 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 9a34d34363e9 | screen_failed | S2 -395 % S4 -1857 % S6 -980 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | a91e81ea71d6 | screen_failed | S2 -820507 % S4 -3856381 % S6 -1844303 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | bb2fd030ef08 | screen_failed | S2 -534391 % S4 -2511636 % S6 -1200685 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | a2944f181dfa | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 8886afd57140 | screen_failed | S2 -601519 % S4 -2827141 % S6 -1336804 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 6aa148d9f79d | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | ed93e2232152 | screen_failed | S2 -966481 % S4 -4542461 % S6 -2126259 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 997397f4f8f9 | screen_failed | S2 -14 % S4 -61 % S6 -31 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | c5d9341456ca | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | ad83530607d7 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | ec77e2121625 | screen_failed | S2 -798396 % S4 -3752463 % S6 -1779103 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | f9fb0a6a8195 | screen_failed | S2 -883265 % S4 -4151345 % S6 -1943183 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 0fa4ed1b6b13 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 9399954d11b2 | screen_failed | S2 -855697 % S4 -4021775 % S6 -1882533 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 844f6d12a780 | screen_failed |  | - | - | - | sim_failed |
| 16 | 2 | uct-047 | new_topology | ef28d2861ed9 | screen_failed | S2 -888915 % S4 -4177900 % S6 -1955613 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 635927a0ca13 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 746bc369e090 | screen_failed | S2 -31 % S4 -147 % S6 -69 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | e0004d8a9fda | screen_failed | S2 -820505 % S4 -3856371 % S6 -1844273 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 21b347d1a1c9 | screen_failed | S2 -74047 % S4 -348019 % S6 -177299 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 7f11b44d9ff9 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | dc4af8833679 | screen_failed | S2 -895627 % S4 -4209446 % S6 -1970379 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | d6c84fd0ca69 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 4634a6b6cff3 | screen_failed | S2 -198751 % S4 -934129 % S6 -425867 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 855cb84406c5 | screen_failed | S2 -1004 % S4 -4639 % S6 -2197 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | d15bdbaefd65 | screen_failed | S2 -284 % S4 -1337 % S6 -626 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | cea13e072daa | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | a381fae0b392 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 475232fe14d1 | screen_failed | S2 -273 % S4 -1037 % S6 -554 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 87ca174bd835 | screen_failed | S2 -43181 % S4 -202949 % S6 -96379 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 35c4ac7a09d5 | screen_failed | S2 -16 % S4 -68 % S6 -36 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | c11b64366cce | screen_failed | S2 8 % S4 -51 % S6 -13 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 212425a31549 | screen_failed |  | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 5b5961ff3cdf | screen_failed | S2 -276 % S4 -1297 % S6 -607 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 0330c882e9cc | screen_failed | S2 -11 % S4 -58 % S6 -38 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 83af77422f00 | screen_failed | S2 -982673 % S4 -4618562 % S6 -2161880 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 948abf0b844d | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 117a78dc50ee | screen_failed | S2 -962477 % S4 -4523618 % S6 -2117451 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 5d2a3ed6928e | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | ba3a430717b7 | screen_failed |  | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 8bcdbe6562bd | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 348425068417 | screen_failed | S2 -696 % S4 -2794 % S6 -1574 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 07d209aa320c | screen_failed | S2 -57 % S4 -270 % S6 -124 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | dd55f0f41954 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 7d653207aca2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 053df0199df1 | screen_failed |  | - | - | - | sim_failed |
| 26 | 3 | uct-078 | new_topology | 3052baaca1ce | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 31adecbd57c7 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | e36054dee7cd | screen_failed | S2 -564072 % S4 -2651140 % S6 -1268465 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 682f8f94b89a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | a8240deebb19 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 29762ada5404 | screen_failed | S2 -148 % S4 -694 % S6 -326 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | a57d1db4267a | screen_failed | S2 -539799 % S4 -2537057 % S6 -1197102 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 0545abd784ab | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | d407c33665ce | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 559eae03059e | screen_failed | S2 -745 % S4 -3502 % S6 -1664 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | edf8f38f7d06 | screen_failed | S2 -9467 % S4 -44491 % S6 -21092 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | a09fdcf3a758 | screen_failed | S2 -13053 % S4 -61346 % S6 -28227 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | d2b4480777fd | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 8dbfa2094b52 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 2be4d459172b | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 68f894e5332b | screen_failed | S2 -177 % S4 -834 % S6 -392 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 9543c813a1be | screen_failed | S2 -13 % S4 -63 % S6 -33 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | f3d01396fd2e | screen_failed | S2 -965452 % S4 -4537622 % S6 -2123994 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 03185e1fc43c | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | bc7f349a2423 | screen_failed | S2 -15 % S4 -69 % S6 -32 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | bc249cd117bd | screen_failed | S2 -9 % S4 -36 % S6 -19 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 36fed895fb9f | screen_failed | S2 -7036 % S4 -33069 % S6 -15479 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 997da36129ab | screen_failed | S2 -599711 % S4 -2818642 % S6 -1319364 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 9878385f583c | screen_failed | S2 -535 % S4 -2443 % S6 -1173 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 338466ee92dc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | ec861ab0a4db | screen_failed | S2 -129 % S4 -607 % S6 -284 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 8dbc586802e5 | screen_failed | S2 -3973 % S4 -18670 % S6 -8823 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | b76a4917eec0 | screen_failed | S2 -962601 % S4 -4524226 % S6 -2117723 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | eae164ee8314 | screen_failed | S2 -461102 % S4 -2167181 % S6 -1027028 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 2d529f32d434 | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 220749996271 | screen_failed | S2 -92 % S4 -430 % S6 -206 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 370327d0baad | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 56bd00c368cf | screen_failed | S2 -978642 % S4 -4599616 % S6 -2153012 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | dd5970dcf668 | screen_failed | S2 -2281 % S4 -10721 % S6 -5087 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 874fae4155ee | screen_failed |  | - | - | - | sim_failed |
| 38 | 2 | uct-113 | new_topology | 207a88995a92 | screen_failed | S2 -2220 % S4 -10434 % S6 -4911 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | a0b3465e8ca3 | screen_failed | S2 -5 % S4 -25 % S6 -12 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | e83e07931d3f | screen_failed | S2 -72268 % S4 -339658 % S6 -158989 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 6c946471c136 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 21069b419193 | screen_failed | S2 -10664 % S4 -50109 % S6 -23763 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 588bc64fbe26 | screen_failed |  | - | - | - | sim_failed |
| 40 | 2 | uct-119 | new_topology | e2fdb1088339 | screen_failed | S2 -5015 % S4 -23568 % S6 -11032 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | a58befc67c1a | screen_failed | S2 -610097 % S4 -2867458 % S6 -1360979 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 0f0eb4f574f4 | screen_failed | S2 -854552 % S4 -4016397 % S6 -1880023 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 7deccc804b5d | screen_failed | S2 -4 % S4 -20 % S6 -9 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | d70665aa1fbf | screen_failed | S2 -549143 % S4 -2580973 % S6 -1224211 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | e44fdefe8116 | screen_failed | S2 -955205 % S4 -4489461 % S6 -2101453 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 868187020a6b | screen_failed | S2 -122838 % S4 -577339 % S6 -270244 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | aeb5b821e24a | screen_failed | S2 -45 % S4 -205 % S6 -98 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | b682ccb2798e | screen_failed | S2 -549384 % S4 -2581764 % S6 -1224679 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | f6590c820ef6 | screen_failed | S2 -742145 % S4 -3488079 % S6 -1675587 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | c93b96670f91 | screen_failed | S2 -742143 % S4 -3488081 % S6 -1675598 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 312adf5e548c | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 85db2136c340 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | a9f1f720429a | screen_failed | S2 -2 % S4 -7 % S6 -47 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | e8b1f66f792b | screen_failed | S2 -927 % S4 -3821 % S6 -2023 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | e1389b222010 | screen_failed | S2 -917346 % S4 -4311526 % S6 -2018161 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | b70a90403f06 | screen_failed | S2 -342 % S4 -1607 % S6 -752 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 1f38b404d2b6 | screen_failed | S2 -74044 % S4 -348007 % S6 -177290 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 3df40ff87412 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 517abbd953bd | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | bd40637c3419 | screen_failed | S2 -906623 % S4 -4261123 % S6 -1994571 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | f7564c2b75d2 | screen_failed | S2 -978878 % S4 -4600725 % S6 -2153531 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 00699a9bfbb2 | screen_failed | S2 -448328 % S4 -2107142 % S6 -986322 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 1df9486fbca8 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | bdb535c9c4a5 | screen_failed | S2 -16 % S4 -76 % S6 -36 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | cc3e637b08c6 | screen_failed | S2 -767383 % S4 -3606709 % S6 -1699412 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | e3bb92c7315c | screen_failed | S2 -93 % S4 -434 % S6 -208 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | fd67a58ff2db | screen_failed | S2 -534389 % S4 -2511630 % S6 -1200682 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 5d2fe9079744 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 47834f4fcb4b | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | cec4e35ec281 | screen_failed | S2 -665573 % S4 -3128194 % S6 -1511377 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | dfe4d939b787 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | a4364cb49659 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 862cf161367a | screen_failed | S2 -267 % S4 -1253 % S6 -586 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | b87895c26779 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 5d908ba9ac58 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 97187cbd0513 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 55dac0c0dfa6 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | cb909c5f798d | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 41ab0faff91c | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | de2385b8ff31 | screen_failed | S2 -48 % S4 -227 % S6 -108 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | aa56846afeea | screen_failed | S2 -19 % S4 -89 % S6 -42 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 639d6ee89751 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 57795a44b7c9 | screen_failed | S2 -10 % S4 -47 % S6 -22 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | a9ba7466ff7c | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 2c7ff429deed | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 5da654fb103a | screen_failed | S2 -1 % S4 -5 % S6 10 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 2497390e8491 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 9de45c0b09b0 | screen_failed | S2 -152 % S4 -716 % S6 -335 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 20814d3b8b5e | screen_failed | S2 -824048 % S4 -3873023 % S6 -1852770 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | e959d368d597 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | a3b27399f917 | screen_failed | S2 -107 % S4 -509 % S6 -234 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | a6492cc9f6fa | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 8b7709f70f1b | screen_failed | S2 -3 % S4 -15 % S6 -7 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 7b5c5eca2ad0 | screen_failed | S2 -4 % S4 -13 % S6 -7 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 2d410b02d16b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 3c572a2900d9 | screen_failed | S2 -888424 % S4 -4175593 % S6 -1973918 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 020b32dd370d | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | cf6276561cf8 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | fe5b47f3551b | screen_failed | S2 -7 % S4 -25 % S6 -14 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 5791a687705c | screen_failed | S2 -791 % S4 -3717 % S6 -1804 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 386abce32da9 | screen_failed | S2 -590386 % S4 -2774810 % S6 -1298850 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 69863ac0b036 | screen_failed | S2 -12 % S4 -54 % S6 -26 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | f216b9dfa770 | screen_failed | S2 -70227 % S4 -330064 % S6 -168173 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 5364f7cad05f | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 6e26ae31fff6 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | ed3c4e4bcdf2 | screen_failed | S2 -1357 % S4 -6378 % S6 -2985 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 19affd1e14a9 | screen_failed | S2 -33779 % S4 -158759 % S6 -77160 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 6e6fad84ab11 | screen_failed | S2 -12 % S4 -56 % S6 -25 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 2063caa7ea79 | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | b6cb021d5133 | screen_failed | S2 -689 % S4 -3234 % S6 -1514 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 9aa7ecb0fabf | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 96d4a85aa1b1 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 3953a068a9e0 | screen_failed | S2 -4221 % S4 -19831 % S6 -9285 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 5030c6765ec2 | screen_failed | S2 -879745 % S4 -4134800 % S6 -1935438 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | b93eb3c19827 | screen_failed | S2 -811839 % S4 -3815642 % S6 -1809020 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 89f00e8463ba | screen_failed | S2 -1 % S4 -6 % S6 -26 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 97a0fb060aba | screen_failed | S2 -119 % S4 -559 % S6 -262 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 5fb67e99c1d8 | screen_failed | S2 -40 % S4 -186 % S6 -89 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | a2945b1354ad | screen_failed | S2 -5102 % S4 -23973 % S6 -11256 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 1e3ba5301cc1 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 6472db074bc1 | screen_failed |  | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 1a64d06d2a69 | screen_failed | S4 -95 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 8f63b4cd33a0 | screen_failed | S2 -19042 % S4 -89498 % S6 -41893 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | a97418a475aa | screen_failed | S2 -8 % S4 -39 % S6 -53 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | caaf1bc1b22f | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | a832742b5e3f | screen_failed | S2 -6 % S4 -26 % S6 -12 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | b4efe737f518 | screen_failed | S2 -28 % S4 -116 % S6 -95 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 67b22235d89e | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 41081346a47e | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 2b03f154a63d | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | dc4095d8df04 | screen_failed | S2 -11 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 2b3899e335eb | screen_failed | S2 -2482 % S4 -11664 % S6 -5463 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | d67c90f7c522 | screen_failed | S2 -37184 % S4 -174764 % S6 -88047 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | b5005922f7b2 | screen_failed | S2 -785861 % S4 -3693546 % S6 -1728935 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 451c67131e95 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 5fa926f0eff5 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | b49b216942d6 | screen_failed | S2 -807377 % S4 -3794672 % S6 -1799090 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | e2a296300065 | screen_failed | S6 -1736 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 08373e966e23 | screen_failed | S2 -147863 % S4 -694956 % S6 -333038 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 3237ddcf35b9 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 6db25bad1bbd | screen_failed | S2 -17 % S4 -79 % S6 -38 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 517afc953096 | screen_failed | S2 -656 % S4 -3083 % S6 -1550 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | c6a8ad574595 | screen_failed | S2 -3926 % S4 -18451 % S6 -8636 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | b3cace07f721 | screen_failed | S2 -1859 % S4 -8736 % S6 -4091 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | bdc26d086463 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | df29da1c70ce | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 8af4aa2652a2 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 3a6d454c2cee | screen_failed | S2 -92986 % S4 -437027 % S6 -204656 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | b4a07abcdddc | screen_failed | S2 -990087 % S4 -4653410 % S6 -2178192 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 04493bd5f7fa | screen_failed | S2 -811977 % S4 -3816292 % S6 -1786349 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 07ddfb59d8f8 | screen_failed | S2 -133831 % S4 -629007 % S6 -294429 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | 831e8e2f54fc | screen_failed | S2 -979734 % S4 -4604752 % S6 -2155416 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 6273db43239d | screen_failed | S2 -2272 % S4 -10683 % S6 -4999 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | 36484350fa07 | screen_failed | S2 -833681 % S4 -3918299 % S6 -1836928 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | e919a698e215 | screen_failed | S2 -1712 % S4 -8046 % S6 -3787 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | 6a3365051052 | screen_failed | S2 -910001 % S4 -4277005 % S6 -2002003 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | 9ac0134a5618 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | 34df6ad404ca | screen_failed | S2 -977317 % S4 -4593389 % S6 -2150097 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | b627b28361d0 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | d4fe6d1b8a2c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | 4ede9c7a790d | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | e1688ec6c5f9 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | ec961fd24116 | screen_failed | S2 -4 % S4 -13 % S6 -7 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | 189e09170b9e | screen_failed | S2 -734396 % S4 -3451661 % S6 -1615671 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | 60893c04e792 | screen_failed | S2 -9966 % S4 -46841 % S6 -22253 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | bae55580bf57 | screen_failed | S2 -198183 % S4 -931461 % S6 -424656 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | f56368d71f1b | screen_failed | S2 -9529 % S4 -44772 % S6 -33853 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | 0efd7aeab978 | screen_failed | S2 -24 % S4 -108 % S6 -40 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | 97944703f904 | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | 57ca2a4cb9e2 | screen_failed | S2 -863077 % S4 -4056460 % S6 -1917660 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | 3763e555113f | screen_failed | S2 -61 % S4 -286 % S6 -144 % | - | - | - | underpower |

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
| wall time | 3122 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18040 s |
| simulation wall time | 3121 s |
| screening simulations | 2994 |
| screening wall time | 2958 s |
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
