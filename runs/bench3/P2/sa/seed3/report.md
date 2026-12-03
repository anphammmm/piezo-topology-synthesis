# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/sa/seed3`. Stop reason: **sim_budget**. Selected design: **c0088** (sa-179).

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
| 1 | 1 | sa-001 | new_topology | b466296f34ac | screen_failed | S2 -861067 % S4 -4047014 % S6 -1913098 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -980714 % S4 -4609355 % S6 -2157571 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | a6b341814b25 | screen_failed | S2 -693923 % S4 -3261436 % S6 -1526630 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 20616d059327 | screen_failed | S2 -763980 % S4 -3590704 % S6 -1680755 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 7a7466b9a7fa | screen_failed | S2 -674527 % S4 -3170276 % S6 -1483959 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 0a661cd3a651 | screen_failed | S2 -763980 % S4 -3590704 % S6 -1680755 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | fee8917fac2c | screen_failed | S2 -763980 % S4 -3590704 % S6 -1680755 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 8428ccec5ec7 | screen_failed | S2 -762460 % S4 -3583616 % S6 -1677800 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | df33854fea89 | screen_failed | S2 -657899 % S4 -3092123 % S6 -1447377 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 844cfcec8b50 | screen_failed | S2 -693984 % S4 -3261724 % S6 -1526764 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 9979c9d9fc62 | screen_failed | S2 -737292 % S4 -3465273 % S6 -1622043 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | ee6ee0c283d2 | screen_failed | S2 -763980 % S4 -3590704 % S6 -1680755 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | ec9206a73c8b | screen_failed | S2 -657921 % S4 -3092196 % S6 -1447416 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 2e354c6cbde1 | screen_failed | S2 -657899 % S4 -3092123 % S6 -1447377 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 8f689364a3d0 | screen_failed | S2 -763980 % S4 -3590704 % S6 -1680755 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 7a23f3d5930c | screen_failed | S2 -763980 % S4 -3590705 % S6 -1680764 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 2a8a07fa1f4a | screen_failed | S2 -763980 % S4 -3590704 % S6 -1680755 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 192e5e4dfeee | screen_failed | S2 -763980 % S4 -3590704 % S6 -1680755 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | bc0a5816119e | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 8fc9f2413518 | screen_failed | S2 -17 % S4 -78 % S6 -37 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 1cdd3e17cdca | screen_failed | S2 -763980 % S4 -3590704 % S6 -1680755 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | e4212c0c2991 | screen_failed | S2 -13 % S4 -59 % S6 -62 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 5d42885bb242 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | f7350a855847 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 7c51fb287762 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 3d8977696519 | screen_failed | S2 -447 % S4 -2101 % S6 -1052 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 37c41d39a7c8 | screen_failed | S2 -137498 % S4 -646242 % S6 -311818 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 60f7c9e954a8 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | c193fff0dbb8 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 14943e8f68cf | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | d8c525534b52 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 83f8faf081b9 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 7ea45c63e545 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | a93b9f119cb5 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | f8f0d62430c0 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 99de10e65900 | screen_failed | S2 -1660 % S4 -7802 % S6 -3688 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | ad26668d6490 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 0144f05fb754 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 97ada0657eef | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 24ef91324fed | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 256b5a1f0719 | screen_failed | S2 -856688 % S4 -4026435 % S6 -1902608 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | ecb8c4fc05b4 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 0d8ed59bc054 | screen_failed | S2 -762 % S4 -3580 % S6 -1686 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 9b3604e958c3 | screen_failed | S2 -763980 % S4 -3590704 % S6 -1680755 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | a039b4ebbf3b | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 9ee5c951e41c | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 221b168b3e08 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 4614b12213a1 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | ef5f2c9d3213 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 0727e06618ce | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 751a8a1837de | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 5e00d23f28b9 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 7f49d2beb0b6 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | ac73f78fcd53 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 1215aeb0efdb | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 7722d364124c | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 4d147d2a3c93 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | ee72ae423dc4 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | d64b029bc640 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | e57f8dff0e7c | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 2b5207dfd04b | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | acbc5c33aced | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 6d492b8cdaf3 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 2ea3a387525b | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 253d127dd9f7 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 8b8427385d82 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 4c139b83e359 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 14371f2d05f0 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 457d9d0dc4df | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 1b77d41d1c7a | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 5cec63d4f43e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 5a06f5b5de21 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 69966948a4a5 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | f2e90adf6585 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | b31c2af93657 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | cd5a86f4952f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | e2e35f2d6c1c | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 81911f7520ec | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 7b0c7530ec99 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 05ba5e1eed07 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 5d0cab588a22 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 6716e0e38324 | screen_failed | S2 -978902 % S4 -4600839 % S6 -2153584 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | ce6e4be14545 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 0559a18aa4cb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 4039704aa592 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | a488bd20b0aa | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 87836157ddf8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 7482097e0e95 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 10e4f40db6f8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 7ae2b4c4cfb6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | ca85825a5fd6 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 4a7ea389e394 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 2c8a7d0d76fc | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | bd0a4589713f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | cadb57fb47fc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | a2f27030e13c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 6ad9cbdf946e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | f1532efaad22 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | f6a344e8f0c4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | cfa96683aa9d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | fa14a5c21325 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 369338e217ca | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 77db920bff3a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 6831371d2c5b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 55c0f5c062ee | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | a7b5f1dacb9a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | a43caeaf35aa | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | f08babca6954 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 33830612fb09 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | aad1b609224f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | b039e87b3e96 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 8e74c32daaa8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 29b4b2fed283 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 636e956d2a6a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | cd4d9614570d | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 08c44e103a15 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 313b426025a9 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 0595cbc347d8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | e671dea1e948 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 97d7ec5c347e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 5b4a5dc61aa6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 2cb33f20da6d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 01cae920a733 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | d8d36086237e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 8ecca8995157 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 052cc4748116 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | fd50cfdcdea9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | b456b2dfce64 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 5669a6b866f2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | a458f25fd514 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | afd941f00427 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 039726115698 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | f1c3dafdf130 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 617358ed09e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 81a750fbf49e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | c9fc65422060 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 067d0fbbb767 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | a39f8105d722 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | f27a9bef9c61 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 5557ca69e580 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 56a58de50472 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | a6d761591e69 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 891664de39b7 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 2b2b35a4c61e | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | ca9fa6fcb795 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 037fb78e4720 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | a87386071269 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 82e7393b7db7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 9272a5409391 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | f520392cb645 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 8cc088549468 | screen_failed | S2 -367884 % S4 -1729057 % S6 -827327 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 0bc5e1251b9f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | d3943b93a693 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 577a076342eb | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 56f9bc6c51ab | screen_failed | S2 10 % S4 31 % S6 19 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 6e9d2529fab7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 30ddefc363bc | screen_failed | S2 6 % S4 18 % S6 6 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 1b0d114e1f0f | screen_failed | S2 6 % S4 19 % S6 11 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 5cafcd5c1699 | screen_failed | S2 7 % S4 20 % S6 12 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | c3f9041bfa58 | screen_failed | S2 6 % S4 17 % S6 11 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 54c17bd38ab3 | screen_failed | S2 9 % S4 28 % S6 17 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | a6ea96d0459b | screen_failed | S2 -3 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 3d54872f5132 | screen_failed | S2 11 % S4 32 % S6 19 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 5cde130a6fe4 | screen_failed | S2 8 % S4 24 % S6 15 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 7c85e673838c | screen_failed | S2 9 % S4 29 % S6 17 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 89c712033613 | screen_failed | S2 7 % S4 22 % S6 13 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | c2b9f31cc035 | screen_failed | S2 7 % S4 22 % S6 12 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 3f4f578099c6 | screen_failed | S2 10 % S4 29 % S6 18 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | a88874e034a1 | screen_failed | S2 10 % S4 31 % S6 19 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | 661c0c4ef561 | screen_failed | S2 6 % S4 19 % S6 11 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 674e65fb5c41 | screen_failed | S2 9 % S4 28 % S6 17 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 76133e5ed487 | screen_failed | S2 11 % S4 34 % S6 21 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | df5a89492357 | screen_failed | S2 7 % S4 21 % S6 13 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 8f31e0d106f6 | screen_failed | S2 9 % S4 26 % S6 16 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 1285ca9a9844 | screen_failed | S2 9 % S4 28 % S6 17 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | b0623a687172 | screen_failed | S2 9 % S4 26 % S6 16 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | 691e53ed3b3a | evaluated | S2 303 % S4 881 % S6 645 % | c0001 | 0/6 | -8.08 | underpower / overvoltage / not_settled / ripple |
| 60 | 1 | sa-178 | new_topology | 62e8174e9048 | screen_failed | S2 5 % S4 18 % S6 10 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | ee4eb2833557 | evaluated | S2 309 % S4 899 % S6 662 % | c0010 | 0/6 | -6.97 | underpower / overvoltage / not_settled / ripple |
| 60 | 3 | sa-180 | new_topology | 48d2d154ea84 | screen_failed | S2 2 % S4 -5 % S6 5 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | bfa4ee32819b | screen_failed | S2 7 % S4 22 % S6 13 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | 6ab67480ba4c | screen_failed | S2 5 % S4 17 % S6 5 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 020e09e0bb04 | screen_failed | S2 -1 % S4 -6 % S6 -38 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | 89245575f2c1 | screen_failed | S2 9 % S4 27 % S6 16 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | d8a3c5e085ec | screen_failed | S2 -5 % S4 -33 % S6 -13 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | d54a92a132d9 | screen_failed | S2 9 % S4 29 % S6 17 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | 67c8be786cc5 | screen_failed | S2 10 % S4 30 % S6 18 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | b8bddc319dac | screen_failed | S2 11 % S4 33 % S6 20 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | 2591261876d8 | screen_failed | S2 11 % S4 32 % S6 19 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | b6a8248c2873 | screen_failed | S2 11 % S4 34 % S6 21 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | 8eae1102378e | screen_failed | S2 10 % S4 30 % S6 18 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 80ddb56caa7d | screen_failed | S2 8 % S4 23 % S6 14 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | 336a1dec173c | screen_failed | S2 8 % S4 23 % S6 14 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | 16c9f69567af | screen_failed | S2 6 % S4 19 % S6 12 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | b650e97dce2e | screen_failed | S2 10 % S4 30 % S6 18 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | f8f2826fbb3f | screen_failed | S2 9 % S4 27 % S6 17 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 0a27f0314d77 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | 3a57a55b0962 | screen_failed | S2 10 % S4 29 % S6 18 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | b496c5adea09 | screen_failed | S2 -3 % S4 -12 % S6 4 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | db057283fc2e | screen_failed | S2 10 % S4 29 % S6 18 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | f3d46dcefd48 | screen_failed | S2 8 % S4 23 % S6 14 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | 346bda2aeb48 | screen_failed | S2 11 % S4 33 % S6 20 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | eeb02b7b6ab6 | screen_failed | S2 7 % S4 22 % S6 13 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | 0c2aff4d8a57 | screen_failed | S2 6 % S4 19 % S6 12 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 2f1e7be414a1 | screen_failed | S2 8 % S4 24 % S6 15 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | 09dbc030b575 | screen_failed | S2 10 % S4 29 % S6 18 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | 30e5ebf145f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-177 | 48 | -8.08 | 3.59 | c0050 | 0/6 |
| c0010 | sa-179 | 40 | -6.97 | 3.59 | c0088 | 0/6 |

91 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0088**: sa-179 (origin size, topology ee4eb2833557)

```
C1 C out n3 4.7e-05
L1 L pzp n4 0.000543
D1 D pzp n2 DSCH
R1 R n1 pzn 254
D2 D n5 n1 DZ33
R2 R n4 pzn 4.49e+06
D3 D 0 n5 DSCH
L2 L n3 n6 1e-05
D4 D pzn n6 DSI
C2 C 0 n7 1.29e-08
C3 C pzp 0 3.64e-07
D5 D n7 n2 DSCH
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.71 | 6.24 | 6.26e+03 | 0.00828 | 5.9 | 10.7 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S2 | 2.48 | 5.9 | 5.91e+03 | 0.00836 | 11.2 | 17.3 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S3 | 6.48 | 13.9 | 1.4e+04 | 0.00704 | 6.86 | 22.3 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 1.7 | 4.01 | 4.04e+03 | - | 1.12 | 2.98 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S5 | 2.89 | 6.59 | 6.62e+03 | 0.0102 | 4.42 | 9.1 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S6 | 2.29 | 5.25 | 5.34e+03 | 0.00876 | 4.21 | 8.98 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.95 | 4.56 | 4.58e+03 | 0.00967 | 2.06 | 4.59 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 3.08 | 7.11 | 7.12e+03 | 0.00665 | 11.2 | 18 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 7.53 | 16.2 | 1.64e+04 | 0.00693 | 4.22 | 24.3 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 2.54 | 6.04 | 6.32e+03 | 0.00819 | 8.04 | 22.9 | **FAIL** | **FAIL** | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0088: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 2.71 | >= 4.5 | -0.40 |
| search | S1 | vout_max | 6.24 | <= 5.5 | -0.13 |
| search | S1 | ripple | 6.26 | <= 0.05 | -124.20 |
| search | S2 | vout_min | 2.48 | >= 4.5 | -0.45 |
| search | S2 | vout_max | 5.9 | <= 5.5 | -0.07 |
| search | S2 | ripple | 5.91 | <= 0.05 | -117.13 |
| search | S3 | vout_max | 13.9 | <= 5.5 | -1.53 |
| search | S3 | ripple | 14 | <= 0.05 | -279.55 |
| search | S4 | vout_min | 1.7 | >= 4.5 | -0.62 |
| search | S4 | ripple | 4.04 | <= 0.05 | -79.83 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 2.89 | >= 4.5 | -0.36 |
| search | S5 | vout_max | 6.59 | <= 5.5 | -0.20 |
| search | S5 | ripple | 6.62 | <= 0.05 | -131.39 |
| search | S6 | vout_min | 2.29 | >= 4.5 | -0.49 |
| search | S6 | ripple | 5.34 | <= 0.05 | -105.73 |
| heldout | H1 | vout_min | 1.95 | >= 4.5 | -0.57 |
| heldout | H1 | ripple | 4.58 | <= 0.05 | -90.60 |
| heldout | H2 | vout_min | 3.08 | >= 4.5 | -0.32 |
| heldout | H2 | vout_max | 7.11 | <= 5.5 | -0.29 |
| heldout | H2 | ripple | 7.12 | <= 0.05 | -141.48 |
| heldout | H3 | vout_max | 16.2 | <= 5.5 | -1.95 |
| heldout | H3 | ripple | 16.4 | <= 0.05 | -327.37 |
| heldout | H4 | vout_min | 2.54 | >= 4.5 | -0.44 |
| heldout | H4 | vout_max | 6.04 | <= 5.5 | -0.10 |
| heldout | H4 | ripple | 6.32 | <= 0.05 | -125.34 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2682 s |
| model calls | 70 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3201 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17154 s |
| simulation wall time | 2680 s |
| screening simulations | 2487 |
| screening wall time | 1913 s |
| value sizing wall time | 572 s |
| designs proposed / invalid / duplicate | 207 / 0 / 0 |
| structures / passed the screen | 207 / 2 |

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
