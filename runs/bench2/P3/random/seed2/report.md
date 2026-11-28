# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P3/random/seed2`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -3629047 % S4 -11741056 % S6 -5499092 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 547a697fdb7a | screen_failed | S2 -3 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -3225006 % S4 -10433860 % S6 -4970660 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | fce7e75218a6 | screen_failed | S2 -460 % S4 -1447 % S6 -691 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 714ba2f5010f | screen_failed | S2 -1215 % S4 -3931 % S6 -1824 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | cdeee3a3144d | screen_failed | S2 -3323 % S4 -10750 % S6 -6721 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 930307206cf8 | screen_failed | S2 -192 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 3c1893acad39 | screen_failed | S2 -6526796 % S4 -21116073 % S6 -9598245 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 57e9a5e798e8 | screen_failed | S2 -6173951 % S4 -19974548 % S6 -9080120 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 92aa7286aed1 | screen_failed | S2 -790 % S4 -2552 % S6 -1172 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 68062567e1a1 | screen_failed | S2 -2787386 % S4 -9018016 % S6 -4297781 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 1f6cd5b5aaa9 | screen_failed | S2 -3924 % S4 -12698 % S6 -5793 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 4f975407b3c8 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 425242cd12a9 | screen_failed | S2 -230 % S4 -744 % S6 -732 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | c22294ce8c38 | screen_failed | S2 -4766 % S4 -15406 % S6 -7022 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | efa6b8f84535 | screen_failed | S2 -5347213 % S4 -17299808 % S6 -8097796 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 84a5ca4a39d2 | screen_failed | S2 -209 % S4 -677 % S6 -491 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 43fab03bbc16 | screen_failed | S2 -19116 % S4 -61845 % S6 -28112 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | d1788829cbe6 | screen_failed | S2 -1141404 % S4 -3692779 % S6 -2092701 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 49e23b502ad0 | screen_failed | S2 -3344109 % S4 -10819172 % S6 -4917807 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | c09a28e79ff1 | screen_failed | S2 -10943 % S4 -35403 % S6 -18297 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 61ada920d30f | screen_failed | S2 -5319005 % S4 -17208545 % S6 -8055228 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | fe684d314d41 | screen_failed | S2 13 % S4 30 % S6 0 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 951b92f327f7 | screen_failed | S2 -224 % S4 -724 % S6 -330 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 97dd7d60aa57 | screen_failed | S2 -53 % S4 -173 % S6 -470 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | d2830b0c885e | screen_failed | S2 -1141798 % S4 -3694051 % S6 -2093010 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 094facc9b71d | screen_failed | S2 -178753 % S4 -578327 % S6 -274201 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | a6190eac3b5a | screen_failed | S2 -78892 % S4 -255238 % S6 -116017 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 687fcd0bbbb1 | screen_failed | S2 -19 % S4 -63 % S6 -421 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | d84cf25bfff1 | screen_failed | S2 -2231469 % S4 -7219459 % S6 -3400229 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 6b7ab583022f | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 1674d2b33a81 | screen_failed | S2 -22 % S4 -71 % S6 -425 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | a6c51e10fee4 | screen_failed | S2 -3279543 % S4 -10610287 % S6 -4931526 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 9f35838ce9db | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 3ac02f121f4e | screen_failed | S2 -2831 % S4 -9195 % S6 -4044 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | eba0ffbe0f9f | screen_failed | S2 -5053977 % S4 -16351103 % S6 -7432319 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 107d2a1e5441 | screen_failed | S2 -2190771 % S4 -7087791 % S6 -3221725 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 7b573ba7400c | screen_failed | S2 -241 % S4 -775 % S6 -388 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 33725e0db6ab | screen_failed | S2 -6139650 % S4 -19863575 % S6 -9028898 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | a395409362d7 | screen_failed | S2 -1142687 % S4 -3696910 % S6 -2094212 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | fc0008ed1ed1 | screen_failed | S2 -1495869 % S4 -4839576 % S6 -2199807 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | a958295dce82 | screen_failed | S2 -630 % S4 -2039 % S6 -324 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | a3173d5383bc | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 5a00b37a100d | screen_failed | S2 -6066 % S4 -19626 % S6 -8921 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 6f2e147de296 | screen_failed | S2 -4575736 % S4 -14803850 % S6 -6729024 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 2634af66f316 | screen_failed | S2 -4070599 % S4 -13168636 % S6 -6270509 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 126ed070916c | screen_failed | S2 -6414648 % S4 -20753274 % S6 -9433306 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 7cd66fd35d04 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 96bf5d02fb7a | screen_failed | S2 -58687 % S4 -189871 % S6 -89788 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 6764a10e7233 | screen_failed | S2 -995813 % S4 -3221753 % S6 -2110140 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | b22b27a9d060 | screen_failed | S2 -6627270 % S4 -21441167 % S6 -9745985 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | e3de987f2607 | screen_failed | S2 -190 % S4 -613 % S6 -281 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | a0b4f0344d3b | screen_failed | S2 -6611392 % S4 -21389796 % S6 -9722644 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 39582de6a6c4 | screen_failed | S2 -6660772 % S4 -21549555 % S6 -9795252 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | f10fb8d1752d | screen_failed | S2 -316463 % S4 -1023473 % S6 -467747 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | f960e05d05d1 | screen_failed | S2 -3894634 % S4 -12600286 % S6 -5998763 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | c19929fffeb2 | screen_failed | S2 -82 % S4 -380 % S6 -120 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 83ffd4bc7244 | screen_failed | S2 -29712 % S4 -95872 % S6 -48726 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 9b4744d1758c | screen_failed | S2 -222 % S4 -715 % S6 -327 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 51572b1c077f | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 4fc0d216dfe6 | screen_failed | S2 -2966873 % S4 -9598709 % S6 -4875769 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 9319f5165048 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 1d4456b6e3c3 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 87e9da98603b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 779cfded0f9b | screen_failed | S2 -294 % S4 -917 % S6 -431 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 70b95633f300 | screen_failed | S2 -4062485 % S4 -13143337 % S6 -6427365 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 4b1502dfc9a0 | screen_failed | S2 -2208556 % S4 -7145327 % S6 -3632089 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | f77c44eb2452 | screen_failed | S2 -2742418 % S4 -8872530 % S6 -4172007 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 3bdc17b9657d | screen_failed | S2 -447545 % S4 -1447940 % S6 -684888 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | f316ac8a44f0 | screen_failed | S2 -778498 % S4 -2518652 % S6 -1285000 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 453689af5b91 | screen_failed | S2 -6542620 % S4 -21167301 % S6 -9621500 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 9a95cbd27483 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | ccb37bcefce9 | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | e5d727b5b856 | screen_failed | S2 -6517 % S4 -21085 % S6 -10370 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 0003e83ac557 | screen_failed | S2 -321 % S4 -1037 % S6 -472 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 7886a0eec794 | screen_failed | S2 -6658207 % S4 -21541259 % S6 -9791482 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 3f5aa8a9a6b6 | screen_failed | S2 -13656 % S4 -44181 % S6 -20525 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 7f35de8d8acb | screen_failed | S2 -6656095 % S4 -21534426 % S6 -9788376 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | a1eae5c4dfb8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 0198994c3121 | screen_failed | S2 -1717 % S4 -5479 % S6 -3297 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | a35849c7bd60 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 9fea28f438f7 | screen_failed | S2 -1122897 % S4 -3632900 % S6 -2057582 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 135dc990a462 | screen_failed | S2 -384 % S4 -1251 % S6 -957 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 53d2781e545e | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 11c3dbac1073 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | becea8499125 | screen_failed | S2 -3323 % S4 -10391 % S6 -5086 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 1070a8d0df25 | screen_failed | S2 -3193092 % S4 -10330592 % S6 -4860460 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | a273ae8c3f45 | screen_failed | S2 -916 % S4 -2893 % S6 -1501 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 0b25194df1a3 | screen_failed | S2 -4774 % S4 -15323 % S6 -8480 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | d4b52a9ddf09 | screen_failed | S2 -61619 % S4 -199547 % S6 -91262 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 85c76cf0c08c | screen_failed | S2 -3983549 % S4 -12887953 % S6 -6136795 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 41d8a8ef5a3e | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 76efcdc4bb22 | screen_failed | S2 -5789459 % S4 -18730457 % S6 -8513926 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 4d4a096c4de9 | screen_failed | S2 -33 % S4 -106 % S6 -68 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 46e4efd6b613 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 2af200826911 | screen_failed | S2 -6706359 % S4 -21697043 % S6 -9862292 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 9edb27c09511 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | a4223351c151 | screen_failed | S2 -6477708 % S4 -20957290 % S6 -9526058 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | a1a50786a641 | screen_failed | S2 -6682567 % S4 -21620070 % S6 -9827305 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | cd8447fed3bf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | e953872eb3cb | screen_failed | S2 -2 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 4d0dac5a53c8 | screen_failed | S2 -2979221 % S4 -9638657 % S6 -4874237 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | c97451428606 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | ba5be3e5c008 | screen_failed | S2 -1126 % S4 -3629 % S6 -1673 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 8e19f9ba4cdc | screen_failed | S2 -37251 % S4 -120517 % S6 -54780 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 49cf16e07d99 | screen_failed | S2 -4190299 % S4 -13556850 % S6 -6629438 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 5f25b80876e1 | screen_failed | S2 -2299 % S4 -7433 % S6 -3945 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 54a05bd82856 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | eb9d539d9c65 | screen_failed | S2 -3852257 % S4 -12463183 % S6 -5934518 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 8a3d62764f03 | screen_failed | S2 -79531 % S4 -257304 % S6 -116956 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | e6c376528ef4 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 407e7941d591 | screen_failed | S2 -4100656 % S4 -13266828 % S6 -6316451 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 7a2185771fa2 | screen_failed | S2 -4772214 % S4 -15439516 % S6 -7080045 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 3825aecc7a29 | screen_failed | S2 -191 % S4 -616 % S6 -281 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | bc651ba55200 | screen_failed | S2 -6355711 % S4 -20562593 % S6 -9346633 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 91151f19b425 | screen_failed | S2 -4678139 % S4 -15135154 % S6 -6879615 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 4f66b56845e2 | screen_failed | S2 -6642607 % S4 -21490790 % S6 -9768541 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | 8f3d781fc5ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 85b3106fabf8 | screen_failed | S2 -4463 % S4 -14640 % S6 -6462 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 5400936b1364 | screen_failed | S2 -7667 % S4 -24815 % S6 -11280 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | d6379723941b | screen_failed | S2 -196 % S4 -633 % S6 -288 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | ff7f807b9944 | screen_failed | S2 -8247 % S4 -26735 % S6 -12399 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | d84805060ef8 | screen_failed | S2 -4963416 % S4 -16058152 % S6 -7517453 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | a11c33887e68 | screen_failed | S2 -3995005 % S4 -12925014 % S6 -6147685 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 7d5579a2f3e4 | screen_failed | S2 -6338970 % S4 -20508433 % S6 -9322015 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | da651247960c | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | e090a0c60e4f | screen_failed | S2 -927379 % S4 -3000344 % S6 -1988581 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | d82a35987514 | screen_failed | S2 -48526 % S4 -156997 % S6 -71363 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 5f6b14dbaf84 | screen_failed | S2 -12847 % S4 -41565 % S6 -18911 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 22e94c238e8a | screen_failed | S2 -6633735 % S4 -21462085 % S6 -9755493 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 8fb2e92f48d6 | screen_failed | S2 -445 % S4 -1440 % S6 -297 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 7fdc69c203f4 | screen_failed | S2 -6658478 % S4 -21542166 % S6 -9791881 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 0756924bf7c8 | screen_failed | S2 -5589284 % S4 -18082978 % S6 -8219536 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 38432c35f5d1 | screen_failed | S2 -5878783 % S4 -19019592 % S6 -8645269 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | c7a926564050 | screen_failed | S2 -201 % S4 -650 % S6 -295 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | e4008840c8fd | screen_failed | S2 -1644 % S4 -5320 % S6 -2418 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | e132bf8840a9 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 463aefb55a99 | screen_failed | S2 -6573659 % S4 -21267714 % S6 -9667142 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | b05d2b1bdf5f | screen_failed | S2 -1551 % S4 -5024 % S6 -2476 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | b2148d35f783 | screen_failed | S2 -2355 % S4 -7618 % S6 -3495 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 228815155226 | screen_failed | S2 -6677497 % S4 -21603668 % S6 -9819849 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 1b54258a8bed | screen_failed | S2 -6382669 % S4 -20649812 % S6 -9386283 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 455250562dde | screen_failed | S2 -3489 % S4 -11284 % S6 -5131 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | f7e22a9c5978 | screen_failed | S2 -100419 % S4 -324885 % S6 -153254 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 7a5511697f2a | screen_failed | S2 -2179192 % S4 -7050337 % S6 -3591740 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | d71afe378578 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | c5e2f8ccaa65 | screen_failed | S2 -2787389 % S4 -9018023 % S6 -4297795 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 7d7bd6c86a01 | screen_failed | S2 -5449396 % S4 -17630398 % S6 -8085227 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | a91429e3f127 | screen_failed | S2 -6663225 % S4 -21557491 % S6 -9798860 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | e8e6d359e694 | screen_failed | S2 -8561 % S4 -27710 % S6 -12981 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 8c889a6a5615 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 8532bd38ada2 | screen_failed | S2 -6486619 % S4 -20986120 % S6 -9539146 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | fa4cb3ef73d6 | screen_failed | S2 -5385093 % S4 -17422360 % S6 -7919263 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | fa318823a3ab | screen_failed | S2 -210 % S4 -680 % S6 -718 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | b2567634b4b0 | screen_failed | S2 -250162 % S4 -809348 % S6 -368280 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | d2dccc40fc1a | screen_failed | S2 -6559464 % S4 -21221795 % S6 -9646271 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | d8c0cc3eb0fa | screen_failed | S2 -3976927 % S4 -12866529 % S6 -6126617 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 7abde1537a37 | screen_failed | S2 -193 % S4 -622 % S6 -313 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 13c11830734d | screen_failed | S2 -18 % S4 -51 % S6 -25 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | aac71a20c80a | screen_failed | S2 -3127042 % S4 -10116901 % S6 -4760213 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | 36aa9a9fca86 | screen_failed | S2 -1830 % S4 -5586 % S6 -2960 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 0172c2544214 | screen_failed | S2 -6586491 % S4 -21309235 % S6 -9686026 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | c21f433279b9 | screen_failed | S2 -510987 % S4 -1653242 % S6 -790757 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | bb5cd3003d47 | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 34f0bde898d2 | screen_failed | S2 -3586080 % S4 -11602025 % S6 -5433081 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | ae59bd5b7fdf | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 8a6c23b7d821 | screen_failed | S2 -4815476 % S4 -15579650 % S6 -7081613 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | a24f223eddda | screen_failed | S2 -3223685 % S4 -10429568 % S6 -4906932 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 6c6264aa5825 | screen_failed | S2 -2639613 % S4 -8539924 % S6 -4020668 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | af772600dbb7 | screen_failed | S2 -5334877 % S4 -17259899 % S6 -8079225 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 91cab4d36c3e | screen_failed | S2 -1587 % S4 -5134 % S6 -2424 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 380ec8969dab | screen_failed | S2 -1209 % S4 -3928 % S6 -1788 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | d098d6604a88 | screen_failed | S2 -210 % S4 -679 % S6 -718 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 3b1a8d9bdaff | screen_failed | S2 -278 % S4 -885 % S6 -432 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | b43fd5980ab6 | screen_failed | S2 -1164516 % S4 -3767546 % S6 -1712523 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 9505aa236168 | screen_failed | S2 -5397160 % S4 -17461400 % S6 -7937046 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 9d6aaa39183f | screen_failed | S2 -5359201 % S4 -17338591 % S6 -7881182 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | e384d2978742 | screen_failed | S2 -13926 % S4 -45051 % S6 -20493 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 90d0bcaafbaa | screen_failed | S2 -399 % S4 -1290 % S6 -586 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 421440dca05b | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 0787587c172a | screen_failed | S2 -6 % S4 -19 % S6 -9 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | 81d2010d967d | screen_failed |  | - | - | - | sim_failed |
| 61 | 3 | random-183 | new_topology | 5d26f50806cc | screen_failed | S2 -556239 % S4 -1799593 % S6 -1102252 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 0c7036fd8cbe | screen_failed | S2 -2919271 % S4 -9444700 % S6 -4491469 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 74e53fe428ac | screen_failed | S2 -4386478 % S4 -14191548 % S6 -6646282 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | ade1e211b30a | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 32ed2f8cac70 | screen_failed | S2 -6175767 % S4 -19980423 % S6 -9082012 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 695c534cebed | screen_failed | S2 -5746842 % S4 -18592724 % S6 -8453009 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 589b23f388d9 | screen_failed | S2 -6656561 % S4 -21535933 % S6 -9789067 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 6185499398fc | screen_failed | S2 -161997 % S4 -524107 % S6 -246891 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | af6a74875b25 | screen_failed | S2 -6108 % S4 -18273 % S6 -9973 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 8699ab06973c | screen_failed | S2 -2101 % S4 -6763 % S6 -3098 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 5b1ce1e4c3ea | screen_failed | S2 -6651587 % S4 -21519839 % S6 -9781745 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 9a084e798a4e | evaluated | S2 297 % S4 437 % S6 417 % | c0001 | 0/6 | -5.70 | pinned |
| 65 | 3 | random-195 | new_topology | 95968ff4c4e7 | screen_failed | S2 -6669491 % S4 -21577764 % S6 -9808074 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | da14a6987240 | screen_failed | S2 -236 % S4 -748 % S6 -343 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 4380b2ff4cae | screen_failed | S2 -3187280 % S4 -10311793 % S6 -4851634 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 27b8758ecb7f | screen_failed | S2 -227 % S4 -733 % S6 -368 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 38069cba266b | screen_failed | S2 -2398 % S4 -7757 % S6 -3529 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 40e31c44ecf5 | screen_failed | S2 -218 % S4 -706 % S6 -729 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 68e6a4d394df | screen_failed | S2 -4671724 % S4 -15114401 % S6 -6870183 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 7e8d747d1474 | screen_failed | S2 -30505 % S4 -98691 % S6 -45266 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | e58be1df75b9 | screen_failed | S2 -280 % S4 -910 % S6 -412 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 0fdd2ff8988f | screen_failed | S2 -210 % S4 -678 % S6 -700 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | d29894b32c27 | screen_failed | S2 -6649694 % S4 -21513715 % S6 -9778961 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 8003d77a8be3 | screen_failed | S2 -5212781 % S4 -16864878 % S6 -7894625 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 93d9f574a009 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 77a9928d9e13 | screen_failed | S2 -200 % S4 -645 % S6 -293 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 0e35855d3d61 | screen_failed | S2 -26 % S4 -86 % S6 -19 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | a91ca0120eee | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 93d1d6905289 | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | ad3ef77605bb | screen_failed | S2 -6607775 % S4 -21378096 % S6 -9717325 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 276282ebe8a9 | screen_failed | S2 -189 % S4 -613 % S6 -278 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 1808c59877a5 | screen_failed | S2 -6689480 % S4 -21642435 % S6 -9837470 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 7bdaeb87f5ee | screen_failed | S2 -832 % S4 -2692 % S6 -1230 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 744ddf87b2d7 | screen_failed | S2 -22532 % S4 -72896 % S6 -33525 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | b76d7c860eff | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 45684f9eeedd | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 525dd8c13a94 | screen_failed | S2 -6549829 % S4 -21190624 % S6 -9632127 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 64fabbeee20e | screen_failed | S2 -6614065 % S4 -21398404 % S6 -9726568 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 3aca91ba32ee | screen_failed | S2 -3286197 % S4 -10631814 % S6 -5064752 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 885763348a7c | screen_failed | S2 -6656675 % S4 -21536300 % S6 -9789234 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | 2bff48ea9600 | screen_failed | S2 -2057782 % S4 -6657508 % S6 -3026203 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 8244a8f383dc | screen_failed | S2 -4386582 % S4 -14191881 % S6 -6450855 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 2c1a08df9404 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 9389ae31b17d | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 11f40b660cee | screen_failed | S2 -192 % S4 -622 % S6 -283 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 4895b8b897bf | screen_failed | S2 -14537 % S4 -47031 % S6 -21369 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | c2b89e40a827 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 4251fc310917 | screen_failed | S2 -7131 % S4 -23070 % S6 -10487 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 5f128f11c009 | screen_failed | S2 -28 % S4 -87 % S6 -58 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 5568649ffd72 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 05822f5bad15 | screen_failed | S2 -18654 % S4 -60348 % S6 -90118 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 4805764814be | screen_failed | S2 -198 % S4 -639 % S6 -291 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | 8e6b7f0a6a60 | screen_failed | S2 -1175 % S4 -2675 % S6 -1566 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | 29cfe443ae04 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | c8919d4b57ba | screen_failed | S2 -6590251 % S4 -21321401 % S6 -9691546 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 3562b645cb35 | screen_failed | S2 -400100 % S4 -1294442 % S6 -607968 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | f7b4139ecc67 | screen_failed | S2 -5594191 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | da9250943f5b | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | 5690636192bc | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 04d5131f362c | screen_failed | S2 -92895 % S4 -300545 % S6 -136607 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 70d63ea46d24 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | ead93c73c583 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 6ece1b77a6f5 | screen_failed | S2 -6653890 % S4 -21527290 % S6 -9785132 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | fc7c24db0a41 | screen_failed | S2 -5452432 % S4 -17640222 % S6 -8020265 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 369d9da71d32 | screen_failed |  | - | - | - | sim_failed |
| 83 | 2 | random-248 | new_topology | db8fb0f12d7b | screen_failed | S2 -5800615 % S4 -18766696 % S6 -8530319 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 3f1b19925b8d | screen_failed | S2 -5758 % S4 -18629 % S6 -9245 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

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
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |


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
| search | S1 | vout_min | 0.56 | >= 1.8 | -0.69 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.558 | >= 1.8 | -0.69 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | settled | 0.0449 | <= 0.02 | -1.24 |
| search | S4 | vout_min | 0.334 | >= 1.8 | -0.81 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 0.573 | >= 1.8 | -0.68 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 0.459 | >= 1.8 | -0.75 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.447 | >= 1.8 | -0.75 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 0.716 | >= 1.8 | -0.60 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | settled | 0.0539 | <= 0.02 | -1.69 |
| heldout | H4 | vout_min | 0.438 | >= 1.8 | -0.76 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2478 s |
| model calls | 83 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14671 s |
| simulation wall time | 2477 s |
| screening simulations | 2991 |
| screening wall time | 2313 s |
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
