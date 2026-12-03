# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/ga/seed2`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -3629047 % S4 -11741056 % S6 -5499092 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 547a697fdb7a | screen_failed | S2 -3 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -3225006 % S4 -10433860 % S6 -4970660 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | fce7e75218a6 | screen_failed | S2 -460 % S4 -1447 % S6 -691 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 714ba2f5010f | screen_failed | S2 -1215 % S4 -3931 % S6 -1824 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | cdeee3a3144d | screen_failed | S2 -3323 % S4 -10750 % S6 -6721 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 930307206cf8 | screen_failed | S2 -192 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 3c1893acad39 | screen_failed | S2 -6526796 % S4 -21116073 % S6 -9598245 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 57e9a5e798e8 | screen_failed | S2 -6173951 % S4 -19974548 % S6 -9080120 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 92aa7286aed1 | screen_failed | S2 -790 % S4 -2552 % S6 -1172 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 68062567e1a1 | screen_failed | S2 -2787386 % S4 -9018016 % S6 -4297781 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 1f6cd5b5aaa9 | screen_failed | S2 -3924 % S4 -12698 % S6 -5793 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 7737b63c9d81 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | af67039689d4 | screen_failed | S2 -4960909 % S4 -16049998 % S6 -7513660 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | b8f69fd8f41b | screen_failed | S2 -227 % S4 -730 % S6 -333 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | ca4bbca73840 | screen_failed | S2 -192 % S4 -622 % S6 -300 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | e435900232c4 | screen_failed | S2 -228 % S4 -733 % S6 -352 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 573d0c98f8f4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 6ce45620b5cc | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 13a53fb379e4 | screen_failed | S2 -192 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 11c2b218f35d | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 07335b6d11d6 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | fea4e79ae6b0 | screen_failed | S2 -193 % S4 -623 % S6 -283 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 59eea549af0e | screen_failed | S2 -185 % S4 -603 % S6 -275 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 6ea251ead863 | screen_failed | S2 -2966874 % S4 -9598709 % S6 -4875768 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | bfecc00f4136 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 0d5df73c8b05 | screen_failed | S2 -3 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 510d4e070522 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 1124a578d081 | screen_failed | S2 -47 % S4 -136 % S6 -65 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 96f10a7d5ce8 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 56f4a915740b | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 39896ccc55dc | screen_failed | S2 -306 % S4 -630 % S6 -318 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | f214c950cbad | screen_failed |  | - | - | - | sim_failed |
| 12 | 1 | ga-034 | new_topology | 2ea72599433e | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 63b45d99a415 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 68e247995e91 | screen_failed | S2 -3 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | f76be44e2002 | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 2e7a7c6e805c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | cdeeec2b0ef6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | e06344ec115f | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 2d434b824d12 | screen_failed | S2 -3057114 % S4 -9890662 % S6 -4654071 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | f1e80b5779e6 | screen_failed | S2 -34 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | e6b235509569 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 8ac8ae0d11f5 | screen_failed | S2 -2 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 5f262610c382 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 43da66d9347c | screen_failed | S2 -6 % S4 -18 % S6 -2 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | b5a9a7546120 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 6587d41599fd | screen_failed | S2 0 % S4 -0 % S6 -17 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 132072db2811 | screen_failed | S2 -2179169 % S4 -7050253 % S6 -3591707 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 52ad6897a5ee | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 193633f9d221 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 9486cb45a310 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | b213b55622bf | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 3fbe46608b1e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 4acae7959a09 | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 60c3a9aa2f05 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 19318da93c77 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | aa6ddcb59abe | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | e520854d4069 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | d1f0cf34df08 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 07b57f5bf4b2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 4728d6113098 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 62ce878c3f30 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 8cd1afebca17 | screen_failed | S2 3 % S4 7 % S6 4 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | ad9930cf653d | screen_failed | S2 -6121720 % S4 -19805564 % S6 -9002529 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | bcaddfb0ad2a | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 171bdf3b2fbb | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 51dcc84e6945 | screen_failed | S2 12 % S4 26 % S6 20 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 69260ba9a5fb | screen_failed | S2 3 % S4 7 % S6 4 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 54fe030a09ac | screen_failed | S2 3 % S4 6 % S6 3 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 47c19b193af0 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | d09219ffa769 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 9bcc001f161e | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | fa37bea57ca7 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 58b1951ab037 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 153b3f2f112d | screen_failed | S2 4 % S4 8 % S6 5 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 8ded00fa69d3 | screen_failed | S2 -43282 % S4 -140031 % S6 -63651 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 696bbb971edf | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 0af3c4f65b08 | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | ec0549ecb02f | screen_failed | S2 -16 % S4 -54 % S6 -416 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 2012c1370082 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 76069bb5a66d | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 4ba048cfa2b5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 6134a934e5e7 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | f0682f9d6fe4 | screen_failed | S2 3 % S4 8 % S6 4 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | d3f92c608537 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | b9f2d7059e42 | screen_failed | S2 -3769873 % S4 -12196648 % S6 -5808364 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | fd9ae04951c7 | screen_failed | S2 -7 % S4 -16 % S6 -11 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | d47507b960f7 | screen_failed | S2 -5 % S4 -11 % S6 -6 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 6dba1198a6ee | screen_failed | S2 -1 % S4 -1 % S6 1 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 1280233c6759 | screen_failed | S2 3 % S4 5 % S6 -14 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | abcfb145c18d | screen_failed | S2 4 % S4 8 % S6 5 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 3112525b9fb1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | b183c0282fb1 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 34524375e3d5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | cde73dcf3f76 | screen_failed | S2 -7 % S4 -36 % S6 -400 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | f209c1514d2b | screen_failed | S2 3 % S4 6 % S6 3 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 35f3f215ad71 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | a3b7895b3ccb | screen_failed | S2 2 % S4 6 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 728a39867577 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 1c3769c967ff | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 7f0534ac4d39 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 761f59036ffe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 696d95ca4df3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 57b3701d1918 | screen_failed | S2 4 % S4 8 % S6 5 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 3b4e45b79e2e | screen_failed | S2 4 % S4 8 % S6 5 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 40132a7a5df2 | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 29e74e3ab707 | screen_failed | S2 3 % S4 6 % S6 3 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | eeba492d75a0 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 25bf5cf9be49 | screen_failed | S2 4 % S4 9 % S6 5 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | c1532f67dab3 | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 8ed5b17444f1 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 7bfac01f8fcc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 9a713aafdec4 | screen_failed | S2 4 % S4 9 % S6 5 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 65bb5e9559eb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 12176fd4773b | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 572d864ef9a7 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | c8f7c51ab5a9 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | cd5eb82d64cd | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 98c1e64b3b54 | screen_failed | S2 4 % S4 9 % S6 -16 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 676d8bcc0835 | screen_failed | S2 3 % S4 7 % S6 4 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | b23c0c4851a5 | screen_failed | S2 8 % S4 20 % S6 37 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 5a7b76726a7e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 54c9f91b19c5 | screen_failed | S2 -208 % S4 -669 % S6 -306 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | cf337392c2f0 | screen_failed | S2 4 % S4 8 % S6 5 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 198986658877 | screen_failed | S2 4 % S4 8 % S6 5 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 153c127821ae | screen_failed | S2 -467 % S4 -1494 % S6 -683 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 767a5309a35f | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 75d8f2354c7c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | f71fef97ef97 | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 214d816d81c0 | screen_failed | S2 -1 % S4 -4 % S6 -19 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 3fd22cfb9ded | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 09e4a42b595b | screen_failed | S2 4 % S4 8 % S6 5 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 8d89c8ac5892 | screen_failed | S2 0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 991f80b7e03a | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | e6b434074a06 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | aae10ec13286 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | a0a1c08e6002 | screen_failed | S2 4 % S4 9 % S6 5 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 4c7a852dc532 | screen_failed | S2 2 % S4 8 % S6 3 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 63c3b774da65 | screen_failed | S2 3 % S4 7 % S6 4 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 117033318cd4 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 499b877c67f5 | screen_failed | S2 9 % S4 17 % S6 11 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | ea2a36661e0e | screen_failed | S2 -185 % S4 -602 % S6 -273 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 8b3e0ddc814a | screen_failed | S2 4 % S4 9 % S6 5 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | b44acf473f10 | screen_failed | S2 17 % S4 35 % S6 21 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 96e1f100e617 | screen_failed | S2 4 % S4 8 % S6 5 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | eeec8de59a23 | screen_failed | S2 -1 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 7a64b84c909b | screen_failed | S2 4 % S4 9 % S6 5 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 721366a78aea | screen_failed | S2 -1 % S4 0 % S6 -2 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 28170aa4cc58 | screen_failed | S2 4 % S4 9 % S6 5 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | f41ed908a15e | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 19e4f6bbd7c8 | screen_failed | S2 4 % S4 8 % S6 5 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | e7a60b87d2f9 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 5cdc5ac6637d | screen_failed | S2 6 % S4 15 % S6 45 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | d4ee8bd9b067 | screen_failed | S2 11 % S4 22 % S6 46 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 7bb66f853dcc | screen_failed | S2 13 % S4 27 % S6 20 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 497fc5cb537e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 68753e6fc9aa | screen_failed | S2 13 % S4 27 % S6 14 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 5287eeb2bbeb | screen_failed | S2 3 % S4 6 % S6 3 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 035f5749d225 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 35245982c7d8 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | cec56cb1f9f0 | screen_failed | S2 11 % S4 23 % S6 44 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 62c0e5c33f3f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | d2fc7fa5eb2d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | 0521cbd63370 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | fa12f15b3e16 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 71cd0dc5dfe3 | screen_failed | S2 8 % S4 16 % S6 50 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | bc7aced47509 | screen_failed | S2 -3879 % S4 -12552 % S6 -5705 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 2fb87d627e9a | screen_failed | S2 7 % S4 16 % S6 44 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 0875c50ad15f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | b81110b10542 | screen_failed | S2 4 % S4 9 % S6 8 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 9bfed2cc99f8 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 7074f86c42ae | screen_failed | S2 4 % S4 8 % S6 6 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 22e0b3fce434 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | fb55c1b3eb2d | screen_failed | S2 -23 % S4 -82 % S6 -32 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 1ae967377e31 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | 54a07571cd02 | screen_failed | S2 13 % S4 26 % S6 42 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | 11fec3715e4b | screen_failed | S2 -12 % S4 -35 % S6 -246 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | 7f890821ebf0 | screen_failed | S2 3 % S4 6 % S6 3 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | 04367028938a | screen_failed | S2 -18 % S4 -64 % S6 -38 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | 748f4f3061a2 | screen_failed | S2 11 % S4 24 % S6 39 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | bb5324e6b04f | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 47d8308907b3 | screen_failed | S2 -1 % S4 -4 % S6 -20 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | 6800f25bfae0 | screen_failed | S2 12 % S4 26 % S6 19 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | 2fdecd2f855d | screen_failed | S2 -6510 % S4 -21061 % S6 -9965 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | f1a067682306 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | 6d188d7d3f04 | screen_failed | S2 16 % S4 30 % S6 37 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | f836b2ac8bab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | 518296e66763 | screen_failed | S2 4 % S4 8 % S6 35 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 95240b20e7ae | screen_failed | S2 26 % S4 51 % S6 37 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | d501cca7bceb | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | 8c51cd18a8af | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 1da2ce465c4c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | 7c5988fbe6f4 | screen_failed | S2 14 % S4 26 % S6 41 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | 6e602ea0690b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | 2ae7ab902092 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | 818551bbe383 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | 26ce5769cc62 | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | 51b3470d786b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | 2c7f6a96fd29 | screen_failed | S2 0 % S4 2 % S6 0 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 394b5f82d169 | screen_failed | S2 9 % S4 16 % S6 9 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | 6d9d8e7324ce | screen_failed | S2 27 % S4 56 % S6 40 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | 142b8b43076a | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | 4c7fba0f9d5f | screen_failed | S2 6 % S4 15 % S6 46 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | 4d03b846b35d | screen_failed | S2 -4573 % S4 -14794 % S6 -7134 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | 40d6fbe1efb8 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | 44b3ac3cf280 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | 7bb412368efa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | cc80a9f01fee | screen_failed | S2 -19 % S4 -62 % S6 -420 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | 4158a4fd8a7e | screen_failed | S2 14 % S4 27 % S6 18 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 93397cd9fa58 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | ba4d93dfccc0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | 2eedd516a341 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | b5ed3b36902e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | dff9b294f4e4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | c2dbf56abc21 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 6afc285aa416 | screen_failed | S2 1 % S4 3 % S6 10 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | 9fcbacf5060d | screen_failed | S2 3 % S4 6 % S6 3 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | 385d0fb9e00f | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | 086d43642a18 | screen_failed | S2 -4205235 % S4 -13605172 % S6 -6184169 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | 5245f3f5ec3d | screen_failed | S2 7 % S4 15 % S6 50 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | ca7f42032463 | screen_failed | S2 11 % S4 23 % S6 41 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | 23fe123909f4 | screen_failed | S2 16 % S4 33 % S6 24 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | f6a0371a9fc2 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | a689551381e5 | screen_failed | S2 30 % S4 59 % S6 8 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | 97dba8549faf | screen_failed | S2 -201 % S4 -626 % S6 -280 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | da3fd9075eb5 | screen_failed | S2 16 % S4 30 % S6 21 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | 4f01ac0e6a7d | screen_failed | S2 17 % S4 36 % S6 19 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | c1c2a48590b5 | screen_failed | S2 17 % S4 32 % S6 35 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | 36f3166f6947 | screen_failed | S2 8 % S4 14 % S6 9 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | cbe5092f0b6e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | 76848f111692 | screen_failed | S2 7 % S4 13 % S6 29 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | a50f1136e071 | screen_failed | S2 10 % S4 22 % S6 41 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | ac5838ee9ad2 | screen_failed | S2 -181 % S4 -594 % S6 -237 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | 6d196af1dc23 | screen_failed | S2 -178 % S4 -584 % S6 -269 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | 09c59bd77910 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | f8ec3ff5a254 | screen_failed | S2 -4 % S4 -13 % S6 -6 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | 0afcdbd2140a | screen_failed | S2 16 % S4 33 % S6 24 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | 368f2c3ab761 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | b4228c23bcc7 | screen_failed | S2 -189 % S4 -613 % S6 -278 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | 9d6a02e13ca4 | screen_failed | S2 17 % S4 32 % S6 35 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | c731758172a6 | screen_failed | S2 -183 % S4 -600 % S6 -230 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | be292b33da97 | screen_failed | S2 -183 % S4 -600 % S6 -229 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | 00821d9d72ef | screen_failed | S2 -20 % S4 -65 % S6 -422 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | 4a075aae687c | evaluated | S2 703 % S4 860 % S6 950 % | c0001 | 0/6 | -1.75 | underpower / overvoltage / ripple |
| 82 | 3 | ga-246 | new_topology | eb104cac95d8 | screen_failed | S2 1 % S4 3 % S6 19 % | - | - | - | underpower |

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

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-245 | 8 | -1.75 | -1.34 | c0003 | 0/6 |

10 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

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
| wall time | 2878 s |
| model calls | 83 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3179 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18210 s |
| simulation wall time | 2874 s |
| screening simulations | 2955 |
| screening wall time | 2637 s |
| value sizing wall time | 52 s |
| designs proposed / invalid / duplicate | 246 / 0 / 0 |
| structures / passed the screen | 246 / 1 |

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
