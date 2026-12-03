# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/uct/seed6`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | ca55a8a7917a | screen_failed | S2 -53 % S4 -77 % S6 -26 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 54e40d7caafa | screen_failed | S2 -76 % S4 -117 % S6 -39 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | e90f23fb1907 | screen_failed | S2 -1009 % S4 -1485 % S6 -615 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | f7eed05d9a75 | screen_failed | S2 -4669 % S4 -6866 % S6 -2741 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 644453b122e2 | screen_failed | S2 -315 % S4 -464 % S6 -180 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | f38704ab17af | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | e15352050652 | screen_failed | S2 -118 % S4 -154 % S6 -66 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 1ac14a934750 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 71f661486601 | screen_failed | S2 -659973 % S4 -970548 % S6 -194112 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 00ded159da5a | screen_failed | S2 -217917 % S4 -320466 % S6 -77741 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 33636692fad6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | ce0e39fd5cf3 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | c80cc34122bb | screen_failed | S2 -655489 % S4 -963954 % S6 -192791 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | ac4800e153e6 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 54a0cf4139eb | screen_failed | S2 -532660 % S4 -783324 % S6 -164901 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 0b121a63004a | screen_failed | S2 -566632 % S4 -833282 % S6 -166656 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 82db6c3da2b0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 5f1dccdea373 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 80aad092a2be | screen_failed | S2 -87 % S4 -128 % S6 -26 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | d95e6d8bf637 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | df8468604d1f | screen_failed | S2 -1581 % S4 -2325 % S6 -925 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 2f1faaa4ae1b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 7cc87b91f50e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | b049fcbd6fa2 | screen_failed | S2 -665817 % S4 -979143 % S6 -195829 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 6b1c7a5eddd9 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 0f358ba852e6 | screen_failed | S2 -4 % S4 -6 % S6 -95 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | e0545325bb1a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | f80a2635e563 | screen_failed | S2 -95 % S4 -141 % S6 -49 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 263181d14345 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 340c46bc71ee | screen_failed | S2 -20 % S4 -29 % S6 -7 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | eda9a0160234 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | a60be858d40b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 632c1d951f07 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 675c86f17ce0 | screen_failed | S4 -37780 % S6 -15107 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 67f77f1a4fe9 | screen_failed | S2 -48 % S4 -71 % S6 -69 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | dc338d332b8f | screen_failed | S2 -9 % S4 -13 % S6 -4 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | ed8af5fd4295 | screen_failed | S2 18 % S4 24 % S6 2 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 56cdadfc92c9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 35c3ea1638ca | screen_failed | S2 -604109 % S4 -888395 % S6 -177679 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 2856fb1619c0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | c9a299fd039e | screen_failed | S2 -22 % S4 -33 % S6 -9 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 0aff91230689 | screen_failed | S2 -217920 % S4 -320470 % S6 -77742 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | ea547e085e39 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 15274a0ef76b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 405cc535b9b4 | screen_failed | S2 -124345 % S4 -182860 % S6 -53672 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | be2d1ca56c48 | screen_failed | S2 -258 % S4 -379 % S6 -146 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 3019acf61232 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | ba79e176b426 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 12be10ea3a43 | screen_failed | S2 -11070 % S4 -16279 % S6 -6910 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 2e1d732abe2b | screen_failed | S2 -2826 % S4 -4156 % S6 -872 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 976067e7909e | screen_failed | S2 -569975 % S4 -838198 % S6 -167640 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | a8417ffc0db8 | screen_failed | S2 -649204 % S4 -954712 % S6 -190942 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 08fe0d5d1f9c | screen_failed | S2 -447376 % S4 -657907 % S6 -131581 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | dd54d838a57d | screen_failed | S2 -661652 % S4 -973018 % S6 -194604 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | f3a492b40f4a | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | b067aadb4e11 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | e31a85f4f6aa | screen_failed |  | - | - | - | sim_failed |
| 20 | 1 | uct-058 | new_topology | 77213429c7f9 | screen_failed | S2 -88 % S4 -130 % S6 -46 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 7cfa8f626b0c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 983aa05c5a5e | screen_failed | S2 -199 % S4 -314 % S6 -110 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | a592f0cc33b5 | screen_failed | S2 -653935 % S4 -961669 % S6 -192335 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 626313d6c300 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 4551bfc7a784 | screen_failed | S2 2 % S4 1 % S6 1 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 4150e99b8328 | screen_failed | S2 -30 % S4 -44 % S6 -13 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 8505787073c0 | screen_failed | S2 -44 % S4 -65 % S6 -20 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 62e75483aa9d | screen_failed | S2 -226 % S4 -332 % S6 -153 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 0d018ef9f101 | screen_failed | S2 -688 % S4 -1041 % S6 -401 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | cce2adb2f91c | screen_failed | S2 -2 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 8d6e77d120ab | screen_failed | S2 -1596 % S4 -2345 % S6 -1002 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 2b99e26c1f00 | screen_failed | S2 -225 % S4 -362 % S6 -127 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | a7c78041ce38 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | b2c0bf9b51df | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | bca5f1b6b287 | screen_failed | S2 -29 % S4 -40 % S6 -10 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 827543416ce5 | screen_failed | S2 -33 % S4 -50 % S6 -16 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | f9bdd03ffbb2 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 78deb1127f23 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 845672065f1b | screen_failed | S2 -30 % S4 -43 % S6 -13 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 71df45d28a06 | screen_failed |  | - | - | - | sim_failed |
| 27 | 1 | uct-079 | new_topology | 1fb11d5e2242 | screen_failed | S2 -19 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 55fd290a7ecf | screen_failed | S2 -21 % S4 -31 % S6 -57 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 3f98817df87d | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | f1551dbcf77b | screen_failed | S2 -455 % S4 -675 % S6 -262 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | abb121811715 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | efe6e82c462e | screen_failed | S2 -14 % S4 -21 % S6 -2 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 9e752e9665db | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 0f9dabb6bc16 | screen_failed | S2 -647471 % S4 -952163 % S6 -190433 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 9ecbb01c4ab9 | screen_failed | S2 -28 % S4 -42 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 9a9e03e0c8e3 | screen_failed | S2 -24 % S4 -34 % S6 -7 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | de94f892f250 | screen_failed | S2 -45620 % S4 -67088 % S6 -30901 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | f664336d3c1c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | c8a75cb1a0e3 | screen_failed | S2 -67 % S4 -98 % S6 -34 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | a8d5a3c4a621 | screen_failed | S2 3 % S4 4 % S6 1 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 6f5d4aeb91fa | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 6eecf5ed19b4 | screen_failed | S2 -18 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 0f769f0e8df5 | screen_failed | S2 -2 % S4 -3 % S6 -46 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 13a4c9353830 | screen_failed | S2 -107 % S4 -157 % S6 -57 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 0a70d1d0a5ef | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 5d94990ec752 | screen_failed | S2 -102 % S4 -150 % S6 -54 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 99aa5c72741d | screen_failed |  | - | - | - | sim_failed |
| 34 | 1 | uct-100 | new_topology | d150572f14ff | screen_failed | S2 -656900 % S4 -966029 % S6 -193206 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 0d048dcddd29 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | c7eb55094e9e | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 98e85d70efbd | screen_failed | S2 -9 % S4 -11 % S6 -2 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 5eb118f858ad | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | ffb3cca425e8 | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 76b73b1075d0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 0208ab6d77e7 | screen_failed | S2 -50 % S4 -74 % S6 -71 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | e5b9a77c2b2f | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 0de42799ee7e | screen_failed | S2 -808 % S4 -1185 % S6 -467 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | cda0a8ca2cd3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 7f5c1f9274da | screen_failed | S2 -108830 % S4 -160044 % S6 -45903 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 1a6f7184ab00 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | f995c284eee9 | evaluated | S2 93 % S4 86 % S6 64 % | c0001 | 0/6 | -3.27 | overvoltage / ripple / underpower |
| 38 | 3 | uct-114 | new_topology | 7d1592633850 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 4d26cc444203 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | bdc26d086463 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | adf9e7a383f0 | screen_failed | S2 3 % S4 3 % S6 1 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 4ffd3f4b7ec1 | screen_failed | S2 -1102 % S4 -1654 % S6 -689 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 445009611d3d | screen_failed | S2 -657373 % S4 -966725 % S6 -193345 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 41ffb62174a1 | screen_failed | S2 -12841 % S4 -18882 % S6 -3816 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | f0332cb12eb6 | screen_failed | S2 -11962 % S4 -17592 % S6 -7031 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 330b950a2401 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 3032a85463f4 | screen_failed | S2 -419030 % S4 -616221 % S6 -139707 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 32b95c5f1d99 | screen_failed | S2 -46678 % S4 -68661 % S6 -26663 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | dfaf28d087ce | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 6f17ea6b7894 | screen_failed | S2 -89152 % S4 -131106 % S6 -37344 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | b3a0f4fd710b | screen_failed | S2 -93 % S4 -137 % S6 -48 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | ecc6d7a02404 | screen_failed | S2 -142 % S4 -209 % S6 -84 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | e1fd0cc7cea9 | screen_failed | S2 -322041 % S4 -473590 % S6 -100606 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | f7e925bd3856 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 6ff852fc1a3e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 84252d79f136 | screen_failed | S2 -51 % S4 -75 % S6 -14 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 34c955fd9f59 | screen_failed | S2 -121579 % S4 -178793 % S6 -50902 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | acc40205906a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 7e6151ee7d73 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 84e9b562f3c5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 3b856e38211c | screen_failed |  | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 570e52d4d177 | screen_failed | S2 -43 % S4 -63 % S6 -31 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 64e8e4dbcbd9 | screen_failed | S2 -26 % S4 -38 % S6 -10 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | f9d97d85ca77 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 4b19229dcdf8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 83f57bcbecd5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 085a79c14fa2 | screen_failed | S2 -25 % S4 -38 % S6 -13 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | ae89fb95d114 | screen_failed | S2 -21 % S4 -32 % S6 -7 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 5745b5b75920 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | c0f5feb5631f | screen_failed | S2 -23 % S4 -34 % S6 -8 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 0ce48c945bc5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 1d703e8e81dc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | bf961056ec05 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | bf33c3e2fdf5 | screen_failed | S2 -1825 % S4 -2719 % S6 -1027 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 4d15e914ad66 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 2bee0a7d51e0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 8eb45fed638e | screen_failed | S2 -22 % S4 -32 % S6 -7 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | a90ae33ccfca | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | f655ae2af422 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | c2daddbc5482 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 088e68b3e934 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | f3c44d9fbc0f | screen_failed | S2 -2334 % S4 -3433 % S6 -799 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 6eed03653f1e | screen_failed | S2 -430 % S4 -633 % S6 -247 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | ade389452399 | screen_failed | S2 -112 % S4 -166 % S6 -62 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 61debc9ea8b1 | screen_failed | S2 -5391 % S4 -7928 % S6 -1586 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 18b09e38be96 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 8f5ff3472317 | screen_failed | S2 -48125 % S4 -70771 % S6 -15165 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 5b2eccd1f8ff | screen_failed | S2 -8346 % S4 -12273 % S6 -12416 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 15b213ff1571 | screen_failed | S2 2 % S4 1 % S6 0 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 7ade4ea06ea7 | screen_failed | S2 -664482 % S4 -977180 % S6 -195436 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | c01f7a9373e4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 9a18771ec7b3 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | d6f85563955a | screen_failed | S2 -290027 % S4 -426510 % S6 -102963 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | be7d42bd4ce9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | d9641af1c9bc | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 54ece324952e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 503929bf145b | screen_failed |  | - | - | - | sim_failed |
| 58 | 3 | uct-174 | new_topology | ca202030d449 | screen_failed | S2 -9421 % S4 -13793 % S6 -5871 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 3b5d8a6069e0 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 2cd32e48eba8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | ce4322fed592 | screen_failed | S2 -641974 % S4 -944080 % S6 -188816 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 5c064f50a8ae | screen_failed | S2 -6 % S4 -8 % S6 4 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 7eec955f5d30 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 23013a1cb6d8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 9aae0ccb7fb9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 963c458e50f1 | screen_failed | S2 -38 % S4 -55 % S6 -12 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 02843987eba9 | screen_failed | S2 -522 % S4 -767 % S6 -301 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | ad630b282738 | screen_failed | S2 -473 % S4 -721 % S6 -242 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 561afefab5f3 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | d2fd60d05e2b | screen_failed | S2 -1691 % S4 -2490 % S6 -970 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | eb6e17cce3e1 | screen_failed | S2 12 % S4 -23 % S6 -60 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | dcc7ad07e96f | screen_failed | S2 -146 % S4 -215 % S6 -80 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 2f2fca72a336 | screen_failed | S2 -210331 % S4 -309310 % S6 -75032 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | d0a2e3e9c7d5 | screen_failed | S2 -23 % S4 -36 % S6 -6 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | bbfd7d3bace5 | screen_failed | S2 -587486 % S4 -863949 % S6 -172790 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | b441de0150e4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 8ab791d93b44 | screen_failed |  | - | - | - | sim_failed |
| 65 | 2 | uct-194 | new_topology | eb1d2e339e37 | screen_failed | S2 -641251 % S4 -943016 % S6 -188603 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | b1f7dfd2ecc0 | screen_failed | S2 -22 % S4 -32 % S6 -7 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 4a38a80a0af6 | screen_failed | S2 -447368 % S4 -657895 % S6 -131580 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 02d940f2d339 | screen_failed | S2 -387031 % S4 -569164 % S6 -123399 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 8dfe7834905c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | f223c83b6438 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 52589515b0d7 | screen_failed | S2 -76 % S4 -112 % S6 -22 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 54487674dd45 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 5093d6398192 | screen_failed | S2 -117 % S4 -128 % S6 -86 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | df6a40ef55e7 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | ee4ead29d09a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 56150c3f6a4a | screen_failed | S2 -438 % S4 -628 % S6 -179 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 190e7d92a35e | screen_failed | S2 -9 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 485c79362cfe | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | b02e014bb350 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | af1e4708dad5 | screen_failed | S2 -8019 % S4 -11818 % S6 -4973 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 1ac057f720c2 | screen_failed | S2 -324410 % S4 -477073 % S6 -101330 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 5c350f5a1406 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 990aeeca7d2d | screen_failed | S2 -665170 % S4 -978191 % S6 -195638 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | cb6550f639fe | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 993d6ea47b23 | screen_failed | S2 -67 % S4 -97 % S6 -31 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 382e02f3860c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 4e653b0ad5e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 285f8fcc12e7 | screen_failed | S2 -162 % S4 -239 % S6 -48 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 9d57467b186f | screen_failed | S2 -22 % S4 -32 % S6 -6 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 57fba9217ad5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 48d2e3fb416c | screen_failed | S2 -17874 % S4 -26290 % S6 -5282 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 8be98a0a58b7 | screen_failed | S2 -625345 % S4 -919625 % S6 -183925 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | ee9a101c7624 | screen_failed | S2 -252529 % S4 -371362 % S6 -78980 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | c58b14375861 | screen_failed | S2 -91 % S4 -133 % S6 -48 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 68bfabc10a49 | screen_failed | S2 -182 % S4 -268 % S6 -54 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | c295df08b7cd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | af060d4905fc | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 9392067844fd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | dfbdefb5b42d | screen_failed | S2 -3252 % S4 -4782 % S6 -956 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 62e936cd97b9 | screen_failed | S2 -534524 % S4 -786065 % S6 -165476 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 3f63356cd11a | screen_failed | S2 -91 % S4 -137 % S6 -29 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | b49c9ced580d | screen_failed | S2 -258334 % S4 -379903 % S6 -86190 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | db5867ae77a1 | screen_failed | S2 -18 % S4 -27 % S6 -6 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | 82979b04bad6 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | 1286a63efb57 | screen_failed | S2 -409535 % S4 -602258 % S6 -130541 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | 0b27b9286882 | screen_failed |  | - | - | - | sim_failed |
| 79 | 2 | uct-236 | new_topology | e5157e2ad67d | screen_failed | S2 -528423 % S4 -777093 % S6 -163592 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | 7a9019c1d438 | screen_failed | S2 -4 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | dcd850326987 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 5a01b812f310 | screen_failed | S2 -658758 % S4 -968761 % S6 -193752 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | 280694e14e53 | screen_failed | S2 -28 % S4 -39 % S6 -8 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | e5840a6a19c6 | screen_failed | S2 -648625 % S4 -953860 % S6 -190772 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | fffc3b6c6b79 | screen_failed |  | - | - | - | sim_failed |
| 81 | 3 | uct-243 | new_topology | 5bfbb158fb32 | screen_failed | S2 -239244 % S4 -351830 % S6 -75418 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | 659422e80d47 | screen_failed | S2 -595275 % S4 -875405 % S6 -175081 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 5515c4cafdb9 | screen_failed | S2 -340511 % S4 -500759 % S6 -108638 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | 4c89b877e4c0 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | 2073fde21da4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | 06ad74e779ff | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | 32f712847843 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | 0b209ece720b | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |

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
| S1 | 44 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 88 % |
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
| wall time | 2996 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3170 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18752 s |
| simulation wall time | 2994 s |
| screening simulations | 2994 |
| screening wall time | 2762 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 250 / 0 / 0 |
| structures / passed the screen | 250 / 1 |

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
