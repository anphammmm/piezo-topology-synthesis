# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/uct/seed10`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 04ebd2ea2b24 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 23cda637c4ed | screen_failed | S2 -2 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | ca332a32ec08 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | b886ea2e9d3b | screen_failed | S2 -3097 % S4 -10021 % S6 -4551 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | e82d4e393c52 | screen_failed | S2 -2728421 % S4 -8827243 % S6 -4155053 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 6acec68e99f5 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | ee1b21e0a9ed | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 5f00622a0c2e | screen_failed | S2 -3859852 % S4 -12487758 % S6 -5676417 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | ccb50c49db29 | screen_failed | S2 -190 % S4 -615 % S6 -278 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 5bf3b73d07a3 | screen_failed | S2 -27 % S4 -77 % S6 -39 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 3e712ac7cc0b | screen_failed | S2 -6641585 % S4 -21487480 % S6 -9767036 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 707fc04d0755 | screen_failed | S2 -6640976 % S4 -21485509 % S6 -9766141 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | a8ce61da4e4f | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 41c6805e26a9 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | a229a97dfdd2 | screen_failed |  | - | - | - | sim_failed |
| 6 | 1 | uct-016 | new_topology | 169436198188 | screen_failed | S2 -10 % S4 -43 % S6 -53 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 036c5d84ccbd | screen_failed | S2 -6645327 % S4 -21499587 % S6 -9772540 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | a614fdee7fb6 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 9405b196f4ae | screen_failed | S2 -5170377 % S4 -16727689 % S6 -7830457 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 78ed4d7811a7 | screen_failed | S2 -1030619 % S4 -3334356 % S6 -1515726 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 8d306c212258 | screen_failed | S2 -191 % S4 -618 % S6 -283 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 8bf6de99466b | screen_failed | S2 -5322271 % S4 -17219112 % S6 -8060168 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 0202c0ff541b | screen_failed | S2 -199 % S4 -654 % S6 -331 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 756f2a5421c7 | screen_failed | S2 -17270 % S4 -55859 % S6 -25511 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | fe31cc366b10 | screen_failed | S2 -44 % S4 -128 % S6 -64 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 8de02d15b3c9 | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | eb0b3ce488d8 | screen_failed | S2 -218 % S4 -713 % S6 -326 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | cfdf392be51c | screen_failed | S2 -198 % S4 -644 % S6 -315 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 6bcd88cc71d5 | screen_failed | S2 -1019 % S4 -3281 % S6 -1952 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 0312971121fd | screen_failed | S2 -224 % S4 -727 % S6 -332 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 2b8aba2c0276 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | e7941d6ed674 | screen_failed | S2 -3042604 % S4 -9843620 % S6 -4689780 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 7f848cb81cdd | screen_failed | S2 -20 % S4 -64 % S6 -421 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 5a570c6f8395 | screen_failed | S2 -5359931 % S4 -17340954 % S6 -7882252 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 976cf557f0e3 | screen_failed | S2 -6463354 % S4 -20910852 % S6 -9504933 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 96ce645d4401 | screen_failed | S2 -273 % S4 -869 % S6 -401 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | f8ca3654de7c | screen_failed | S2 -2406 % S4 -7768 % S6 -3534 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 020b7df5e03f | screen_failed | S2 -1 % S4 -4 % S6 -20 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | a76f52fe47f0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | e80a1494425b | screen_failed | S2 -11459 % S4 -37074 % S6 -17200 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 1ea73b172e24 | screen_failed | S2 -20310 % S4 -65708 % S6 -29867 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 6d7fa0a59daa | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 1f98696cbcfa | screen_failed | S2 -4017391 % S4 -12997441 % S6 -6086440 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 582af7d2be48 | screen_failed | S2 -72 % S4 -234 % S6 -890 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | ad4ed492612b | screen_failed | S2 -494277 % S4 -1599132 % S6 -750980 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 7ffd5687861d | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | ce323fa75ae8 | screen_failed | S2 -180 % S4 -590 % S6 -107 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | e6cd633ee7a0 | screen_failed | S2 -19 % S4 -63 % S6 -421 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 24b600f2afca | screen_failed | S2 -188 % S4 -622 % S6 -276 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | e8efe9079fc1 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 0457ab54e405 | screen_failed | S2 -6633553 % S4 -21461494 % S6 -9755225 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 1ddc1f4f2121 | screen_failed | S2 -21 % S4 -67 % S6 -423 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | f73b56a9ad4c | screen_failed | S2 -6351583 % S4 -20549238 % S6 -9340568 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 71108e31d9eb | screen_failed | S2 -3114712 % S4 -10077009 % S6 -4580459 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 9953f6aaa06d | screen_failed | S2 -1550049 % S4 -5014867 % S6 -2364752 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 1d23cfce0005 | screen_failed | S2 -284 % S4 -920 % S6 -423 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | fb9219cf108c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 77634ba7f95d | screen_failed | S2 -57 % S4 -175 % S6 -82 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 856dea0b5d5c | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 4ee53669558f | screen_failed | S2 -4566778 % S4 -14774870 % S6 -6715850 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 00e66370d049 | evaluated | S2 884 % S4 1378 % S6 1133 % | c0001 | 0/6 | -5.70 | pinned |
| 21 | 2 | uct-062 | new_topology | 422d5a668684 | screen_failed | S2 -5748196 % S4 -18597104 % S6 -8453229 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 2ee46c3eb531 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 3d496461dd92 | screen_failed | S2 -4473749 % S4 -14473893 % S6 -6579042 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 15db0ce11c51 | screen_failed | S2 -4692 % S4 -15174 % S6 -7017 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | f12147f585c1 | screen_failed | S2 -585 % S4 -1888 % S6 -886 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | a4c87e6f8b57 | screen_failed | S2 -1 % S4 -2 % S6 -16 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 26aeef252f22 | screen_failed | S2 -262667 % S4 -849804 % S6 -431210 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 01943040b844 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 70b94fa55a51 | screen_failed | S2 -191 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 6302d111c16f | screen_failed | S2 9 % S4 30 % S6 -19 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | e363aa552ea1 | screen_failed | S2 -1 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 0472575d3591 | screen_failed | S2 -6535047 % S4 -21142801 % S6 -9610364 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 4454a31e9053 | screen_failed | S2 -47 % S4 -135 % S6 -90 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 5b8149b9636d | screen_failed | S2 -3017 % S4 -9719 % S6 -4477 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | ee36b4bd2e25 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 55ef5fd86d7e | screen_failed | S2 -2967 % S4 -9591 % S6 -4360 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | eda5245c20a2 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 6e83a061cbc4 | screen_failed | S2 -2 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | da44a0c7b50f | screen_failed | S2 -191 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 91fd41d6a1da | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 502d1cc7d2bd | screen_failed | S2 -6500138 % S4 -21029860 % S6 -9559027 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 390539fb791d | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 367cd34ddc5f | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | fdabe0494f9e | screen_failed | S2 -3411980 % S4 -11038758 % S6 -5257782 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | c78f5d22d31a | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | a90483c45b25 | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 8d74d2c6d324 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | c4f9ce5b62bc | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 9c41239245c8 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | a245c5754756 | screen_failed | S2 -2988 % S4 -9675 % S6 -5248 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | b9f170b82e30 | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 091b0bf6fd84 | screen_failed | S2 -192 % S4 -617 % S6 -285 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | e6892b787230 | screen_failed | S2 -210 % S4 -679 % S6 -370 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 2f49f1f49869 | screen_failed | S2 -3276715 % S4 -10601137 % S6 -5050172 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 14ec6a75caeb | screen_failed | S2 -1101858 % S4 -3564837 % S6 -1620380 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 86fd8bafa08f | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | ab058d57c1ef | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 5dd0c8be5b39 | screen_failed | S2 -6649908 % S4 -21514408 % S6 -9779276 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | e7537139dea1 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | f88b1b2dffe5 | screen_failed | S2 -1173 % S4 -3794 % S6 -1765 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 344614c16a73 | screen_failed | S2 -276 % S4 -892 % S6 -801 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 69a5b605822c | screen_failed | S2 -22630 % S4 -73216 % S6 -34454 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 16a72ce8f254 | screen_failed | S2 -8 % S4 -21 % S6 -10 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | d979727f9679 | screen_failed | S2 -1526 % S4 -4938 % S6 -2366 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 8a8c1837afb4 | screen_failed | S2 -2143535 % S4 -6934965 % S6 -3533059 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 5a2937cad64b | screen_failed | S2 -2100420 % S4 -6795478 % S6 -3461637 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 329114a0d4af | screen_failed | S2 -6567693 % S4 -21248417 % S6 -9658372 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 5232b3d17f07 | screen_failed | S2 -1 % S4 -2 % S6 -12 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | fe4cc29f54d7 | screen_failed | S2 -31 % S4 -107 % S6 -80 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 0dad1e9689be | screen_failed | S2 -10 % S4 -45 % S6 -49 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 75ed83481428 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | e5af80140e56 | screen_failed | S2 -4740 % S4 -15337 % S6 -6971 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 26025c28ae4c | screen_failed | S2 -55 % S4 -163 % S6 -450 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | fdd21eefe02d | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | e03466f6d21f | screen_failed | S2 -4473684 % S4 -14473684 % S6 -6578947 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 32cba1dadb17 | screen_failed | S2 -6354962 % S4 -20560171 % S6 -9345532 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 5c774819168d | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | b0afbe382a54 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 0f0fa2e10305 | screen_failed | S2 -2561878 % S4 -8288430 % S6 -3902227 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 4b4f75c1e893 | screen_failed | S2 -234 % S4 -766 % S6 -735 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | a329feb5155b | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | bda5aada24c5 | screen_failed | S2 -3843 % S4 -12433 % S6 -6160 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 49a7dde10aea | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 8309fbe4634c | screen_failed | S2 -3702168 % S4 -11977601 % S6 -5444543 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | d90d23ad2e05 | screen_failed |  | - | - | - | sim_failed |
| 43 | 1 | uct-127 | new_topology | 47797b12679f | screen_failed | S2 -6518231 % S4 -21088394 % S6 -9585634 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 13c578231751 | screen_failed | S2 -6617484 % S4 -21409506 % S6 -9731594 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 885cb434ab32 | screen_failed | S2 -193 % S4 -623 % S6 -318 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 23e4e86824d7 | screen_failed | S2 -7458 % S4 -24127 % S6 -10968 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | de97e0d71c6a | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | f8686880a970 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 15abfb051da2 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | d122eeac2ae0 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 091ee705e470 | screen_failed | S2 -5904562 % S4 -19102993 % S6 -8683179 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 9e06d46f3a07 | screen_failed | S2 -190 % S4 -614 % S6 -280 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | ecc81dea9af7 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 019182c48364 | screen_failed | S2 -4 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | d7fe6eb31184 | screen_failed | S2 -192 % S4 -621 % S6 -300 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 4a89e666eb05 | screen_failed | S2 -1141949 % S4 -3694542 % S6 -2093156 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | cc0b08294175 | screen_failed | S2 -126632 % S4 -409691 % S6 -186229 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 3113b6f5db63 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | e93fa85b0fd4 | screen_failed |  | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 936b7d5ea118 | screen_failed | S2 -2359 % S4 -7632 % S6 -3476 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 382ded9fe5a3 | screen_failed | S2 -6557415 % S4 -21215166 % S6 -9643257 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 5e000b1281d5 | screen_failed | S2 -6426117 % S4 -20790441 % S6 -9450184 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 4e72043ce24a | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | c8dd70b28d64 | screen_failed | S2 -104367 % S4 -337657 % S6 -153480 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | b18d0dde917d | screen_failed | S2 -768 % S4 -2480 % S6 -1129 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | df79a8a38cea | screen_failed | S2 -215 % S4 -617 % S6 -306 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 211942f83bdb | screen_failed | S2 -2898 % S4 -9375 % S6 -4261 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 6ecaa72e4595 | screen_failed | S2 -44402 % S4 -143654 % S6 -68385 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 8544850c958d | screen_failed | S2 -200 % S4 -647 % S6 -294 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 1abf87e5aace | screen_failed | S2 -368 % S4 -1174 % S6 -542 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 653cf99d5f88 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 1eacc969038f | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 449cf6a7720b | screen_failed | S2 -2255 % S4 -7296 % S6 -3334 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 0d6e52390dfa | screen_failed | S2 -209 % S4 -675 % S6 -700 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 7a73c681d66a | screen_failed | S2 -9712 % S4 -31321 % S6 -15187 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 98caf37fd258 | screen_failed | S2 -6341131 % S4 -20515423 % S6 -9325192 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 573cf2a2a274 | screen_failed |  | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 55410963d957 | screen_failed | S2 -2905846 % S4 -9401210 % S6 -4424461 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 3b7a77f703d2 | screen_failed | S2 -5582920 % S4 -18062388 % S6 -8210176 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 494965b86ecb | screen_failed | S2 -4190299 % S4 -13556849 % S6 -6629424 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | b5897b5d8cb4 | screen_failed | S2 -6399159 % S4 -20703162 % S6 -9410528 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | e8649798535d | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 194ef06705dd | screen_failed | S2 -6658786 % S4 -21543132 % S6 -9792333 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | b5745f4e60a1 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 9588d14ace12 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | b1b5aab7841a | screen_failed | S2 -39 % S4 -125 % S6 -841 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 0fe0a06e0c8a | screen_failed | S2 -5229391 % S4 -16918617 % S6 -7690299 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 7f7347365f3a | screen_failed | S2 -5955696 % S4 -19268428 % S6 -8758420 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 79b3bd1f5f16 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 8e1e57cde5a6 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 43e1501f98de | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 65134cae3b0b | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 0f2b8aabe23c | screen_failed | S2 -3811471 % S4 -12331230 % S6 -6030846 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | a8a41edbf4e2 | screen_failed | S2 -2 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | ba07581c4f2d | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 4e154ee44657 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 412e9a7047c0 | screen_failed | S2 -2588 % S4 -8321 % S6 -4496 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 76df9b16382e | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 9e98a6c2ca18 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | df1f06296163 | screen_failed | S2 -208 % S4 -671 % S6 -316 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | d8134702d9a5 | screen_failed | S2 -29 % S4 -96 % S6 -45 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 046fe01d73a2 | screen_failed | S2 -221 % S4 -717 % S6 -345 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 945cea66388a | screen_failed | S2 -3 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | ddd7fd01a676 | screen_failed | S2 -37 % S4 -120 % S6 -54 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 1de1440018a5 | screen_failed | S2 -70221 % S4 -227187 % S6 -103267 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 75beaef1e532 | screen_failed | S2 -90351 % S4 -292324 % S6 -133653 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 30f8671c4418 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 6e723478e409 | screen_failed | S2 -190 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 1aa078798c17 | screen_failed | S2 -258 % S4 -835 % S6 -782 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | b18c470c394e | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | e0af3ee21745 | screen_failed | S2 -4464661 % S4 -14444493 % S6 -6565685 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 7eea191babb2 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | eda3d62eb1f7 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 8584a52ef347 | screen_failed | S2 -221 % S4 -719 % S6 -326 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 3891e8af2736 | screen_failed | S2 -4074013 % S4 -13180630 % S6 -6275830 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 44dd3caa7054 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 701080867abf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 7a99a2e1d8fa | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | bf27afce42a0 | screen_failed | S2 -243 % S4 -786 % S6 -375 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | 54014003870f | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 8388a988614e | screen_failed | S2 -2462579 % S4 -7967167 % S6 -3751320 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 993cc9563e2a | screen_failed | S2 -21784 % S4 -70484 % S6 -32035 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 3d4b34219bc1 | screen_failed | S2 -4498078 % S4 -14552606 % S6 -6614821 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | e746c8cd4da5 | screen_failed | S2 -199 % S4 -663 % S6 -297 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | c4c0e35fb8cb | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | ea90f9b59e6d | screen_failed | S2 -6430077 % S4 -20803187 % S6 -9456001 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 2639fa1e039a | screen_failed | S2 -227 % S4 -734 % S6 -691 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | a86adbf642e9 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 26321a918ec6 | screen_failed | S2 -304243 % S4 -983699 % S6 -459690 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 6275fe02aa07 | screen_failed | S2 -18595 % S4 -60181 % S6 -27803 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | cf5aeaf9e067 | screen_failed | S2 -496 % S4 -1590 % S6 -729 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 8c08f426f1d7 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | a6b543cc4f37 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 7ed16049db9f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | eb89d05b07b1 | screen_failed | S2 -45 % S4 -129 % S6 -82 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 2e039e124b5c | screen_failed | S2 -20 % S4 -63 % S6 -435 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | f042b8d9f7e6 | screen_failed | S2 -3 % S4 -7 % S6 -4 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 169e1e7b5f06 | screen_failed | S2 -5431027 % S4 -17570970 % S6 -7986884 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | db4730b4c24a | screen_failed | S2 -203 % S4 -657 % S6 -439 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 61ff1f249a34 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | c0ffb85925b9 | screen_failed | S2 -281 % S4 -898 % S6 -1187 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 09996dd5110c | screen_failed | S2 -198 % S4 -640 % S6 -291 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 5780e5156396 | screen_failed | S2 -1480 % S4 -4781 % S6 -2191 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | 96ffa6398fb2 | screen_failed | S2 -6365268 % S4 -20593515 % S6 -9360698 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | ba737b145c97 | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 538a3c8babfe | screen_failed | S2 -3083088 % S4 -9974688 % S6 -4752521 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | 36993bc8573d | screen_failed | S2 -6122539 % S4 -19808216 % S6 -9003739 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | bc3297c12120 | screen_failed | S2 -1267 % S4 -3892 % S6 -1909 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | 0463d7b148fb | screen_failed | S2 -2099 % S4 -6863 % S6 -3115 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | ab87da98e5a2 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | d99b284acf18 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | dfef2a1c6fc8 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | 357422865c3b | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | 1a372bb87a8c | screen_failed | S2 -311 % S4 -984 % S6 -441 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 5bdf2b91699f | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | 2f1468582253 | screen_failed | S2 -190 % S4 -613 % S6 -282 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | ceec2babb92e | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | 9adb61ab19d0 | screen_failed | S2 -6281502 % S4 -20322505 % S6 -9237502 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | e78f73d0e8d0 | screen_failed | S2 -1848 % S4 -5981 % S6 -2924 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | b62639ee8a0e | screen_failed | S2 -4499 % S4 -14543 % S6 -6627 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 43999cc65b80 | screen_failed | S2 -5861846 % S4 -18964797 % S6 -8620362 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | b0fdd8b5e730 | screen_failed | S2 -363804 % S4 -1177013 % S6 -535006 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | 545ce04ea424 | screen_failed | S2 -20 % S4 -64 % S6 -438 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | b59800d24c64 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | e865b965bc35 | screen_failed | S2 -6477212 % S4 -20955686 % S6 -9525312 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | 43f1f7e782b0 | screen_failed | S2 -48 % S4 -64 % S6 -70 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | c2b08706b816 | screen_failed | S2 -2799 % S4 -9057 % S6 -4117 % | - | - | - | underpower |
| 84 | 3 | uct-252 | new_topology | f736ec9d6694 | screen_failed | S2 -265 % S4 -857 % S6 -390 % | - | - | - | underpower |
| 85 | 1 | uct-253 | new_topology | f5c5255fbc83 | screen_failed | S2 -233 % S4 -740 % S6 -344 % | - | - | - | underpower |
| 85 | 2 | uct-254 | new_topology | a5fb70f90ac5 | screen_failed | S2 -188 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 85 | 3 | uct-255 | new_topology | 5777dd88dbf9 | screen_failed | S2 -233 % S4 -743 % S6 -340 % | - | - | - | underpower |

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
| 85 | 1 | 0 | - |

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
| wall time | 2397 s |
| model calls | 85 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15207 s |
| simulation wall time | 2395 s |
| screening simulations | 2991 |
| screening wall time | 2222 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 255 / 0 / 0 |
| structures / passed the screen | 255 / 1 |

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
