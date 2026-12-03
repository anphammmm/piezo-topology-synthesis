# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/ga/seed1`. Stop reason: **time_budget**. Selected design: **c0205** (ga-069).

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
| 1 | 1 | ga-001 | new_topology | 36d6b731633b | screen_failed | S2 -459582 % S4 -2151234 % S6 -977834 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -12 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 4567f2867b9e | screen_failed | S2 -450557 % S4 -2108990 % S6 -958632 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | aa9f35c45f32 | screen_failed | S2 -585 % S4 -2734 % S6 -1289 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 8fc2e9b5522e | screen_failed | S2 -336312 % S4 -1574225 % S6 -749414 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | bd86e4d36df0 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | ec83d0f815c5 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 98974729c58a | screen_failed | S2 -46 % S4 -214 % S6 -97 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 628c13f000d7 | screen_failed | S2 -320078 % S4 -1498242 % S6 -700558 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 7936cf66bc14 | screen_failed | S2 -73540 % S4 -344228 % S6 -161392 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | f26ff7d62e5d | evaluated | S2 142 % S4 178 % S6 250 % | c0001 | 0/6 | 5.09 | overvoltage / slow_start / not_settled / ripple |
| 4 | 3 | ga-012 | new_topology | a4140c47eb99 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 0e5cb6980898 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 1ec01c6727dd | screen_failed | S2 -279347 % S4 -1307581 % S6 -605673 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | a2a746ce23a4 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 66e3d9bf4d4e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 8547507643cd | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | b1ab0df4641c | screen_failed | S2 -2380 % S4 -11140 % S6 -5064 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 0eade1ed4324 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 9c6acb0c7477 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | df8ca5096828 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | e111642945c4 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | c949f2635972 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 265b8743a0ef | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 888891430028 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 68c226e06fe9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | d66f3b0a89c4 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | b2610cd6f8fd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | f977c4285ea0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | e182eec70669 | screen_failed | S2 -435557 % S4 -2038775 % S6 -926716 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 70e7def93b6b | screen_failed | S2 1 % S4 3 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | e86670739128 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | b4ce5e9b2e29 | screen_failed | S2 -424949 % S4 -1989121 % S6 -904146 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 2e8c7ba0cf2e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 5c659b44d906 | screen_failed | S2 -263187 % S4 -1231940 % S6 -570708 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | a67d188c6bb8 | screen_failed | S2 -326919 % S4 -1530258 % S6 -715502 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 5b016f3b088a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 3f715fb1c49f | evaluated | S2 134 % S4 183 % S6 234 % | c0050 | 0/6 | 14.38 | overvoltage / not_settled / ripple |
| 13 | 3 | ga-039 | new_topology | d87027638495 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | ed405c8f0325 | screen_failed | S2 -10 % S4 -48 % S6 -21 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 88a871cc615d | screen_failed | S2 -460356 % S4 -2154867 % S6 -979481 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 8fb1627904a4 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 417baaf27982 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | ea79329b8c6e | evaluated | S2 138 % S4 200 % S6 241 % | c0067 | 0/6 | 14.27 | overvoltage / ripple |
| 15 | 3 | ga-045 | new_topology | 134449b198ea | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 2787fce0782b | screen_failed | S2 4 % S4 13 % S6 8 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | a745476aa334 | screen_failed | S2 -329690 % S4 -1543235 % S6 -721554 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 61099d101913 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 5aa7ec81101d | evaluated | S2 173 % S4 300 % S6 315 % | c0084 | 0/6 | 1.66 | overvoltage / not_settled / ripple |
| 17 | 2 | ga-050 | new_topology | 6474b983a028 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | b1f248cb1b71 | screen_failed | S2 -9 % S4 -47 % S6 -22 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 7cca46507041 | evaluated | S2 112 % S4 127 % S6 186 % | c0093 | 0/6 | 13.77 | overvoltage / not_settled / ripple |
| 18 | 2 | ga-053 | new_topology | ec9476fa9bc4 | screen_failed | S2 -10 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | d5ea92674792 | screen_failed | S2 -263517 % S4 -1233483 % S6 -571422 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | ba80fd43988a | screen_failed | S2 -701 % S4 -3281 % S6 -1487 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 1035c0004aa0 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 84e6be958949 | evaluated | S2 128 % S4 190 % S6 220 % | c0102 | 0/6 | 14.25 | overvoltage / ripple |
| 20 | 1 | ga-058 | new_topology | a429ace27cb2 | screen_failed | S2 -117 % S4 -549 % S6 -250 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 7385357414a2 | screen_failed | S2 61 % S4 -44 % S6 85 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | f63f11599888 | evaluated | S2 127 % S4 147 % S6 220 % | c0111 | 0/6 | 2.74 | overvoltage / slow_start / not_settled / ripple |
| 21 | 1 | ga-061 | new_topology | 985057e378be | evaluated | S2 142 % S4 194 % S6 251 % | c0120 | 0/6 | 5.03 | overvoltage / slow_start / not_settled / ripple |
| 21 | 2 | ga-062 | new_topology | 76a8bcbfba7d | screen_failed | S2 -280571 % S4 -1313341 % S6 -608322 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | a19f03c988f6 | screen_failed | S2 -454784 % S4 -2128775 % S6 -967625 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | f222f8339c77 | screen_failed | S2 94 % S4 27 % S6 153 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | abd369c094d8 | evaluated | S2 180 % S4 327 % S6 328 % | c0129 | 0/6 | 0.98 | overvoltage / not_settled / ripple |
| 22 | 3 | ga-066 | new_topology | 3d478eaa7a80 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 86a4864bf369 | screen_failed | S2 -78032 % S4 -365258 % S6 -166027 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | dcccd43bef19 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 502e20c92cef | evaluated | S2 153 % S4 264 % S6 279 % | c0138 | 0/6 | 16.34 | overvoltage / ripple |
| 24 | 1 | ga-070 | new_topology | 7a1c3eed1196 | screen_failed | S2 -10 % S4 -49 % S6 -22 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | bb3886ba9c71 | evaluated | S2 125 % S4 178 % S6 215 % | c0147 | 0/6 | -0.80 | sim_failed / overvoltage / ripple |
| 24 | 3 | ga-072 | new_topology | 1ee94c3c5f44 | screen_failed | S2 -278 % S4 -1526 % S6 -633 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 976ed9ca76fe | screen_failed | S2 -444 % S4 -2230 % S6 -952 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 10c47f9718c1 | screen_failed | S2 -61 % S4 -284 % S6 -134 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | e5f9f1f18f26 | evaluated | S2 72 % S4 71 % S6 105 % | c0156 | 0/6 | -5.20 | overvoltage / ripple / underpower |
| 26 | 1 | ga-076 | new_topology | d930a011f1ed | evaluated | S2 118 % S4 136 % S6 200 % | c0165 | 0/6 | 2.13 | underpower / overvoltage / not_settled / ripple |
| 26 | 2 | ga-077 | new_topology | 51a019153278 | screen_failed | S2 86 % S4 -44 % S6 128 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 2246a05126d8 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | c9dba1d25032 | screen_failed | S2 -10 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | ea40a019f8d9 | screen_failed | S2 -13 % S4 -59 % S6 -30 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 851ec70cfb4e | evaluated | S2 120 % S4 143 % S6 204 % | c0174 | 0/6 | 3.22 | overvoltage / slow_start / not_settled / ripple |
| 28 | 1 | ga-082 | new_topology | ea77a8050413 | screen_failed | S2 -282394 % S4 -1321842 % S6 -612265 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | d27990fd1d6b | evaluated | S2 158 % S4 236 % S6 257 % | c0183 | 0/6 | 3.77 | overvoltage / slow_start / not_settled / ripple |
| 28 | 3 | ga-084 | new_topology | 2956046f2a5c | evaluated | S2 163 % S4 264 % S6 294 % | c0184 | 0/6 | 4.57 | overvoltage / not_settled / ripple |
| 29 | 1 | ga-085 | new_topology | 4aec82fbd742 | screen_failed | S2 -810 % S4 -3759 % S6 -1762 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 4fa2c4191b96 | evaluated | S2 93 % S4 86 % S6 141 % | c0193 | 0/6 | -1.71 | underpower / overvoltage / ripple |
| 29 | 3 | ga-087 | new_topology | 7135c4ebc997 | evaluated | S2 100 % S4 75 % S6 163 % | c0194 | 0/6 | 12.39 | underpower / overvoltage / not_settled / ripple |
| 30 | 1 | ga-088 | new_topology | 83736339a223 | evaluated | S2 118 % S4 136 % S6 199 % | c0203 | 0/6 | 3.67 | overvoltage / slow_start / not_settled / ripple |
| 30 | 2 | ga-089 | new_topology | bc7426d272ec | evaluated | S2 121 % S4 125 % S6 209 % | c0204 | 0/6 | 13.92 | overvoltage / not_settled / ripple |
| 30 | 3 | ga-090 | new_topology | fb15b6ae91d0 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 89698fe14093 | screen_failed | S2 -625 % S4 -2920 % S6 -1358 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | f5087bc0e301 | screen_failed | S2 -10 % S4 -49 % S6 -23 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | f43b38c95507 | evaluated | S2 139 % S4 217 % S6 242 % | c0213 | 0/6 | 11.54 | overvoltage / ripple |
| 32 | 1 | ga-094 | new_topology | 8d0cd1c7451e | screen_failed | S2 89 % S4 24 % S6 141 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 1c2dce0e271c | evaluated | S2 172 % S4 312 % S6 313 % | c0222 | 0/6 | 11.04 | overvoltage / not_settled / ripple |
| 32 | 3 | ga-096 | new_topology | a60814e2b393 | evaluated | S2 73 % S4 72 % S6 106 % | c0223 | 0/6 | -1.22 | underpower / overvoltage / ripple |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-011 | 48 | 5.09 | 15.40 | c0046 | 0/6 |
| c0050 | ga-038 | 48 | 14.38 | 16.62 | c0089 | 0/6 |
| c0067 | ga-044 | 48 | 14.27 | 16.39 | c0124 | 0/6 |
| c0138 | ga-069 | 48 | 16.34 | 17.63 | c0205 | 0/6 |
| c0102 | ga-057 | 16 | 14.25 | 3.37 | c0231 | 0/6 |

232 designs evaluated on the search conditions, 23 distinct structures (excluding the reference).

## Selected design

**c0205**: ga-069 (origin size, topology 502e20c92cef)

```
D1 D 0 n1 DZ33
C1 C out pzp 3.95e-07
R1 R pzp 0 6.99
D2 D pzp out DSI
C2 C pzp pzn 7.06e-10
S1 S pzn out ctrl=G1
C3 C pzp n1 1.38e-08
D3 D pzp pzn DSI
S2 S pzn out ctrl=G1
R2 R pzp 0 1.54
D4 D 0 pzp DZ33
S3 S n1 pzn ctrl=G1
G1 SYNC ton=9.79e-06s phase=-0.134 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.39 | 3.5 | 185 | 0.131 | 11.5 | 24.5 | ok | ok | **FAIL** | ok | ok |
| S2 | 2.8 | 2.94 | 273 | 0.164 | 16.7 | 30 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.59 | 4.12 | 749 | 0.0478 | 2.73 | 158 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.73 | 2.77 | 80.8 | 0.314 | 3.39 | 6.45 | ok | ok | **FAIL** | ok | ok |
| S5 | 3.24 | 3.35 | 215 | 0.197 | 10.5 | 26 | ok | ok | **FAIL** | ok | ok |
| S6 | 3.2 | 3.28 | 158 | 0.148 | 10.2 | 16.6 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.26 | 3.32 | 115 | 0.181 | 7.09 | 12.4 | ok | ok | **FAIL** | ok | ok |
| H2 | 3.39 | 3.53 | 259 | 0.112 | 17 | 40.9 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.58 | 4.25 | 934 | 0.0478 | 1.28 | 220 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 3.23 | 3.35 | 230 | 0.131 | 15.4 | 27.7 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0205: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.185 | <= 0.05 | -2.69 |
| search | S2 | ripple | 0.273 | <= 0.05 | -4.45 |
| search | S3 | vout_max | 4.12 | <= 3.6 | -0.14 |
| search | S3 | ripple | 0.749 | <= 0.05 | -13.98 |
| search | S4 | ripple | 0.0808 | <= 0.05 | -0.62 |
| search | S5 | ripple | 0.215 | <= 0.05 | -3.30 |
| search | S6 | ripple | 0.158 | <= 0.05 | -2.16 |
| heldout | H1 | ripple | 0.115 | <= 0.05 | -1.31 |
| heldout | H2 | ripple | 0.259 | <= 0.05 | -4.17 |
| heldout | H3 | vout_max | 4.25 | <= 3.6 | -0.18 |
| heldout | H3 | ripple | 0.934 | <= 0.05 | -17.68 |
| heldout | H4 | ripple | 0.23 | <= 0.05 | -3.59 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4015 s |
| model calls | 33 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2715 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 27689 s |
| simulation wall time | 4012 s |
| screening simulations | 1155 |
| screening wall time | 957 s |
| value sizing wall time | 2464 s |
| designs proposed / invalid / duplicate | 96 / 0 / 0 |
| structures / passed the screen | 96 / 23 |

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
