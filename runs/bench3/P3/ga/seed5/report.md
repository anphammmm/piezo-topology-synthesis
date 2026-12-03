# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/ga/seed5`. Stop reason: **sim_budget**. Selected design: **c0203** (ga-071).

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
| 1 | 1 | ga-001 | new_topology | 34fcd91db293 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | ga-003 | new_topology | 98d67c240a14 | screen_failed | S2 3 % S4 6 % S6 3 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 2c54a66aa7a1 | screen_failed | S2 -6635741 % S4 -21468573 % S6 -9758442 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 78e2ca178685 | screen_failed | S2 -232 % S4 -751 % S6 -343 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | 7148b414314b | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 824325c3b451 | screen_failed | S2 -4128222 % S4 -13356013 % S6 -6345789 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 7d27ea8a639e | screen_failed | S2 -798685 % S4 -2583927 % S6 -1307568 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e85a777185e8 | screen_failed | S2 -5592158 % S4 -18092136 % S6 -8223898 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 5e40adcc20e7 | screen_failed | S2 -27717 % S4 -87981 % S6 -40778 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 40c719b638d7 | screen_failed | S2 -6486538 % S4 -20985857 % S6 -9539043 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | b295e6407191 | screen_failed | S2 -22468 % S4 -72689 % S6 -34015 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 6db8b1e8698a | screen_failed | S2 -6178342 % S4 -19988753 % S6 -9085797 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 697b323ae6da | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 9a5cb7263ede | screen_failed | S2 -1311 % S4 -4225 % S6 -1920 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 79a5a7ed7b54 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 778079e07d9d | screen_failed | S2 -5455574 % S4 -17650388 % S6 -8022904 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 96db033f1890 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 7f44c5cda483 | screen_failed | S2 -193 % S4 -624 % S6 -301 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 32b37a0bbd0f | screen_failed | S2 -0 % S4 -2 % S6 -4 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | b0dee8cc6c54 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | b74a776cfcef | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 5d4f2fd78b0f | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 838c3c5edd1d | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | f9ddc9ed266a | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 04d8194d41dd | evaluated | S2 345 % S4 203 % S6 763 % | c0001 | 0/6 | 6.56 | pinned |
| 9 | 3 | ga-027 | new_topology | d72f1ab31eeb | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 89acf553e962 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 09221c40e7ce | screen_failed | S2 -4220311 % S4 -13653936 % S6 -6206349 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 02a748f68140 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 900a9e05ef23 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | efe9521040cd | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 710250a4114c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 420cd68c7414 | evaluated | S2 313 % S4 113 % S6 520 % | c0002 | 1/6 | 21.49 | underpower |
| 12 | 2 | ga-035 | new_topology | 6cbc6cb3c794 | screen_failed | S2 3 % S4 7 % S6 4 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | eba60f9d54d3 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 7158d622fb03 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 45d790d33f30 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 9d25100c9102 | screen_failed | S2 0 % S4 0 % S6 -3 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 10a4323c56c6 | evaluated | S2 548 % S4 618 % S6 991 % | c0019 | 0/6 | -5.12 | pinned |
| 14 | 2 | ga-041 | new_topology | 4e2beddad10b | screen_failed | S2 8 % S4 5 % S6 34 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 95c392771140 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 6676dcdad1be | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | c0128ac03a32 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | a5ce03eab04c | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | a1f619a8d6f0 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 92c9bd918cd4 | screen_failed | S2 8 % S4 25 % S6 7 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | aaa2bd3e0aa9 | screen_failed | S2 -6494936 % S4 -21013028 % S6 -9551377 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | b92a9fc6701d | evaluated | S2 387 % S4 224 % S6 587 % | c0044 | 0/6 | 9.19 | underpower / not_settled / ripple |
| 17 | 2 | ga-050 | new_topology | e66fe20b107f | evaluated | S2 308 % S4 119 % S6 476 % | c0045 | 0/6 | -2.34 | pinned |
| 17 | 3 | ga-051 | new_topology | 3659bd980107 | evaluated | S2 609 % S4 745 % S6 1078 % | c0046 | 0/6 | -5.50 | pinned |
| 18 | 1 | ga-052 | new_topology | 51d4b59a3439 | evaluated | S2 96 % S4 97 % S6 246 % | c0055 | 0/6 | 4.96 | pinned / underpower |
| 18 | 2 | ga-053 | new_topology | 3bee4d07d192 | screen_failed | S2 -1 % S4 -2 % S6 -15 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | c47be907ad09 | screen_failed | S2 4 % S4 7 % S6 5 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 63343cafed23 | screen_failed | S2 27 % S4 58 % S6 35 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | e0a04f3a83b0 | screen_failed | S2 16 % S4 21 % S6 58 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | d318775e3743 | evaluated | S2 476 % S4 453 % S6 874 % | c0064 | 0/6 | -5.15 | pinned |
| 20 | 1 | ga-058 | new_topology | 69fecf8e0966 | evaluated | S2 673 % S4 806 % S6 1188 % | c0073 | 0/6 | 4.07 | pinned |
| 20 | 2 | ga-059 | new_topology | 00daa88a6201 | screen_failed | S2 0 % S4 -1 % S6 3 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | ec298e3fa0c6 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 418684fd71f7 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 0bbeb6aeb324 | evaluated | S2 115 % S4 108 % S6 274 % | c0082 | 0/6 | -5.44 | pinned |
| 21 | 3 | ga-063 | new_topology | e3671dfa4f74 | screen_failed | S2 -6 % S4 -14 % S6 -10 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 2da94e99aa7c | screen_failed | S2 246 % S4 11 % S6 306 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | a3f0d50e3288 | evaluated | S2 505 % S4 578 % S6 881 % | c0091 | 0/6 | 8.24 | underpower |
| 22 | 3 | ga-066 | new_topology | 5d1a2921f23c | screen_failed | S2 -1 % S4 -2 % S6 -14 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 276d2c289d10 | screen_failed | S2 1 % S4 1 % S6 4 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 5337b8e22479 | screen_failed | S2 1 % S4 -1 % S6 11 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 37b49dd6efb7 | evaluated | S2 431 % S4 302 % S6 911 % | c0100 | 1/6 | 21.57 | underpower |
| 24 | 1 | ga-070 | new_topology | 8bfb18e9e5e3 | screen_failed | S2 -2 % S4 -7 % S6 -20 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | cb78a58f9216 | evaluated | S2 639 % S4 793 % S6 1106 % | c0109 | 0/6 | 10.71 | underpower / ripple |
| 24 | 3 | ga-072 | new_topology | 6a25cfd9e4bd | evaluated | S2 909 % S4 1607 % S6 1362 % | c0110 | 0/6 | -1.26 | pinned |
| 25 | 1 | ga-073 | new_topology | 5e3c546f2d26 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | cc771c018342 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | bd53fa668e34 | evaluated | S2 834 % S4 1344 % S6 1334 % | c0119 | 0/6 | -0.58 | underpower / ripple |
| 26 | 1 | ga-076 | new_topology | d787350de44f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | d0623e7474a1 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 110fe713609a | screen_failed | S2 -6 % S4 -6 % S6 -10 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | f38831e2b3e7 | screen_failed | S2 -1 % S4 -4 % S6 -19 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | eb42c707d8fd | evaluated | S2 863 % S4 1382 % S6 1386 % | c0136 | 0/6 | 0.64 | underpower / ripple |
| 27 | 3 | ga-081 | new_topology | 67dffa88d864 | evaluated | S2 219 % S4 102 % S6 695 % | c0137 | 0/6 | -4.18 | underpower / ripple |
| 28 | 1 | ga-082 | new_topology | 652e719d54fb | evaluated | S2 313 % S4 113 % S6 520 % | c0146 | 0/6 | 8.76 | underpower / overvoltage / ripple |
| 28 | 2 | ga-083 | new_topology | 065159520298 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | a5544a6df709 | screen_failed | S2 -1 % S4 -2 % S6 -6 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 6eaeeaa23895 | screen_failed | S2 -2 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 66caaf749196 | screen_failed | S2 -0 % S4 -1 % S6 -6 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 006d85cb5941 | screen_failed | S2 256 % S4 49 % S6 476 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 517138369267 | evaluated | S2 731 % S4 1238 % S6 1068 % | c0163 | 0/6 | 6.11 | pinned |
| 30 | 2 | ga-089 | new_topology | 1ecd91c9ecdf | screen_failed | S2 137 % S4 8 % S6 202 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 579e75dd6377 | evaluated | S2 397 % S4 258 % S6 835 % | c0164 | 0/6 | 7.68 | pinned |
| 31 | 1 | ga-091 | new_topology | 5cb5651b392e | evaluated | S2 678 % S4 830 % S6 1191 % | c0173 | 0/6 | 7.91 | pinned |
| 31 | 2 | ga-092 | new_topology | ae26c219fd44 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 9efc368df8c5 | screen_failed | S2 0 % S4 -1 % S6 3 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 3086e2a6d787 | screen_failed | S2 0 % S4 -1 % S6 2 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 28a243f15f08 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 80e57251e37b | evaluated | S2 851 % S4 1366 % S6 1365 % | c0182 | 0/6 | 8.39 | underpower |
| 33 | 1 | ga-097 | new_topology | f51712c0b19e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 9fc2accf2b67 | screen_failed | S2 150 % S4 13 % S6 232 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 0ff9f6ae635a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | bd9fc47100da | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | d54460e8b0e7 | screen_failed | S2 -12620 % S4 -41520 % S6 -18248 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 2adab430aa04 | screen_failed | S2 -3 % S4 -9 % S6 -21 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 6c73d498776f | evaluated | S2 168 % S4 105 % S6 475 % | c0207 | 0/6 | 10.25 | underpower / ripple |
| 35 | 2 | ga-104 | new_topology | 9f3e9ac57e3f | evaluated | S2 637 % S4 791 % S6 1101 % | c0208 | 0/6 | 6.67 | underpower / ripple |
| 35 | 3 | ga-105 | new_topology | a1409b69bd20 | screen_failed | S2 -0 % S4 -0 % S6 -5 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | e83d264f98ac | screen_failed | S2 5 % S4 10 % S6 12 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 835c739c8884 | evaluated | S2 260 % S4 231 % S6 504 % | c0217 | 0/6 | 8.61 | underpower / ripple |
| 36 | 3 | ga-108 | new_topology | 727c698979f7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 9738abe4f96b | evaluated | S2 93 % S4 55 % S6 209 % | c0226 | 0/6 | 5.47 | pinned / underpower |
| 37 | 2 | ga-110 | new_topology | 4a12f852eb0f | evaluated | S2 337 % S4 145 % S6 529 % | c0227 | 0/6 | 9.13 | underpower / not_settled / ripple |
| 37 | 3 | ga-111 | new_topology | cd8c68fd8529 | evaluated | S2 546 % S4 572 % S6 987 % | c0228 | 0/6 | 4.04 | underpower / ripple |
| 38 | 1 | ga-112 | new_topology | 3b40e3f4950d | evaluated | S2 695 % S4 1001 % S6 1135 % | c0237 | 0/6 | 6.16 | underpower / overvoltage / ripple |
| 38 | 2 | ga-113 | new_topology | d1df9b7eb80c | evaluated | S2 620 % S4 718 % S6 1125 % | c0238 | 0/6 | -4.97 | underpower / ripple |
| 38 | 3 | ga-114 | new_topology | 0e54a051189a | evaluated | S2 422 % S4 210 % S6 700 % | c0239 | 0/6 | 9.61 | underpower / ripple |
| 39 | 1 | ga-115 | new_topology | 4042db374020 | evaluated | S2 251 % S4 174 % S6 599 % | c0248 | 1/6 | 21.46 | underpower |
| 39 | 2 | ga-116 | new_topology | 1c04c697973b | evaluated | S2 375 % S4 459 % S6 570 % | c0249 | 0/6 | -4.63 | underpower / ripple |
| 39 | 3 | ga-117 | new_topology | 7092f9598c85 | screen_failed | S2 -1 % S4 -3 % S6 -4 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | b1a857459714 | evaluated | S2 692 % S4 962 % S6 1116 % | c0258 | 1/6 | 22.55 | underpower |
| 40 | 2 | ga-119 | new_topology | 38dfd5b2f28a | screen_failed | S2 -1 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 4edc65d2d782 | screen_failed | S2 -1 % S4 -1 % S6 -4 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | ga-034 | 48 | 21.49 | 21.81 | c0052 | 1/6 |
| c0044 | ga-049 | 48 | 9.19 | 22.23 | c0106 | 1/6 |
| c0100 | ga-069 | 48 | 21.57 | 22.36 | c0145 | 1/6 |
| c0109 | ga-071 | 48 | 10.71 | 22.91 | c0203 | 1/6 |
| c0207 | ga-103 | 40 | 10.25 | 22.74 | c0260 | 1/6 |

267 designs evaluated on the search conditions, 34 distinct structures (excluding the reference).

## Selected design

**c0203**: ga-071 (origin size, topology cb78a58f9216)

```
R1 R pzn n1 1.16e+05
C1 C pzn n1 1.08e-07
C2 C pzn n1 1.4e-07
D1 D pzn n1 DZ33
D2 D pzp n1 DZ33
C3 C pzn 0 5.33e-08
D3 D 0 pzp DSI
C4 C pzn out 3.98e-05
C5 C pzn pzp 1e-10
D4 D pzp pzn DSI
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.96 | 0.968 | 15.3 | - | 0.0921 | 0.18 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.927 | 0.939 | 21.4 | - | 0.126 | 0.238 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 3.34 | 3.35 | 24.6 | 0.018 | 0.506 | 12.1 | ok | ok | ok | ok | ok |
| S4 | 0.579 | 0.581 | 4.55 | - | 0.0152 | 0.0427 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 1.01 | 1.02 | 20.2 | - | 0.103 | 0.197 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.903 | 0.913 | 18.5 | - | 0.0815 | 0.177 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.769 | 0.773 | 8.29 | - | 0.0395 | 0.0895 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 1.23 | 1.24 | 24.1 | - | 0.222 | 0.384 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 3.33 | 3.33 | 6.26 | 0.0174 | 0.111 | 23.3 | ok | ok | ok | ok | ok |
| H4 | 1.13 | 1.15 | 35 | - | 0.187 | 0.376 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0203: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 100 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 100 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | vout_min | 0.96 | >= 1.8 | -0.47 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.927 | >= 1.8 | -0.48 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | vout_min | 0.579 | >= 1.8 | -0.68 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 1.01 | >= 1.8 | -0.44 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 0.903 | >= 1.8 | -0.50 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.769 | >= 1.8 | -0.57 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 1.23 | >= 1.8 | -0.32 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | vout_min | 1.13 | >= 1.8 | -0.37 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2864 s |
| model calls | 41 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3213 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19813 s |
| simulation wall time | 2862 s |
| screening simulations | 1443 |
| screening wall time | 835 s |
| value sizing wall time | 1546 s |
| designs proposed / invalid / duplicate | 120 / 0 / 0 |
| structures / passed the screen | 120 / 34 |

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
