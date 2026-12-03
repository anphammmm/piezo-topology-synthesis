# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/ga/seed4`. Stop reason: **sim_budget**. Selected design: **c0117** (ga-179).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 1.8 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.02 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.15 s | cold start: first time output reaches 1.8 V |
| settled | dv | <= 0.01 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 50 | 100 | 25 | 330 | 27 |
| S2 | search | heavy load | 50 | 100 | 25 | 150 | 27 |
| S3 | search | strong excitation, light load | 100 | 100 | 25 | 2.2e+03 | 27 |
| S4 | search | weak excitation | 30 | 100 | 25 | 1e+03 | 27 |
| S5 | search | low frequency | 40 | 80 | 25 | 470 | 27 |
| S6 | search | Cp +20 %, hot | 50 | 100 | 30 | 330 | 60 |
| H1 | held-out | weak excitation, mid load | 35 | 100 | 25 | 470 | 27 |
| H2 | held-out | high frequency, Cp −15 % | 60 | 120 | 21.2 | 220 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 120 | 100 | 25 | 1e+04 | -20 |
| H4 | held-out | hot, heavy load | 50 | 100 | 25 | 200 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | ga-001 | new_topology | 6a981fb6cee4 | screen_failed | S2 5 % S4 -31 % S6 -12 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 5f7b4158fd68 | screen_failed | S2 -98686 % S4 -657904 % S6 -217108 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | c4f74146b6a9 | screen_failed | S2 -94132 % S4 -627554 % S6 -207092 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | a433f213b3b5 | screen_failed | S2 -108898 % S4 -725986 % S6 -246743 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 54d9f0280e6a | screen_failed | S2 -80045 % S4 -533633 % S6 -181446 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | 1a8340ab2800 | screen_failed | S2 -1030 % S4 -6865 % S6 -2265 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | f08de59953b6 | screen_failed | S2 -302 % S4 -2016 % S6 -666 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 1c0d63bbdc95 | screen_failed | S2 -29 % S4 -193 % S6 -63 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | b138abbb4d19 | screen_failed | S2 -4 % S4 -26 % S6 -9 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 15f49d121b84 | screen_failed | S2 -87566 % S4 -583773 % S6 -201810 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | adc1e8134d6e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 3767e3ba4e2e | screen_failed | S2 -2680 % S4 -17867 % S6 -6155 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | b695fb9e0261 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 73b9d652b8fa | screen_failed | S2 -3 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 7c14a33b110a | screen_failed | S2 -5 % S4 -32 % S6 -24 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 2698f34396f0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | ab6eedaae9d6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 351e894c1300 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | e5db7776db27 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 7114d7dae38c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 5571f4f9a07a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 526d26332dd2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | a1cdd8ea0680 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | ba9c6127485b | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 151d679dee69 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 85ffd9068515 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 8b1a916b2b77 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 0ae178aed98c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 869c9588d3ec | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 50a428a022da | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 675140f094d3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | c0aefaefd4ef | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 86e88e5a3cb4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | ecebf226e4e8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | b7374f624c62 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | b11bb30c0e09 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 2b9a5801031c | screen_failed | S2 -84455 % S4 -563030 % S6 -191427 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 43c9ddad049e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | b0a722723c38 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 583d8c05b06c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 7d635628be2d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 00087e494219 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 616fa163662b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 5d7928acbb9f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 2b6c8d2c7384 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | cc1c36dbe866 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 616ccbeda262 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | c37d801460a8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 67d8c878a838 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 4d8dbba6657c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 40225261972a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 6ab277cbfc88 | evaluated | S2 53 % S4 161 % S6 111 % | c0001 | 0/6 | -3.85 | underpower / overvoltage / ripple |
| 18 | 2 | ga-053 | new_topology | 407c6eae85a4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 5a9eafd89e7b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | e34ddfc50924 | screen_failed | S2 -6 % S4 -33 % S6 -14 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | ba8834aba158 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | be687dbf1a62 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 1252dba867c0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 4f88ad69fa18 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | f7c4452e57a6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | c970bb1e41af | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 89e3708ea4bb | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | ab96f3899c9d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 101cbaf12c99 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | abd3d307a172 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 517ef75eacbb | screen_failed | S2 -3 % S4 -22 % S6 -20 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 68c7471c58c8 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 00e42634a316 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 4c5b6ebf921e | screen_failed | S2 -5 % S4 -34 % S6 -7 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | f3178f87c548 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 599b444d8265 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | fa14e696f3d4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 9404292295f2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 43322c7deccd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | c0610b6104c0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 85234e894afc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | e8560315cd6d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | dea9a248cff0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | c7b0b479fe10 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 4a9e1eba3f4b | screen_failed | S2 -30 % S4 -149 % S6 -66 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | b8abd81b9015 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 8fb80fbe7fab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | f4acb13527d6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | e6b56bbcd667 | screen_failed | S2 -1 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 6052524fc134 | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | eddecfb45c9a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | a859980134c3 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 8305aeeb63b5 | screen_failed | S2 -23 % S4 -105 % S6 -56 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 96fc84d313ce | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | ad4665a192c7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 87beab11b75c | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 4623dd9e92aa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 3d898a6c8491 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 081d9b03d317 | screen_failed | S2 21 % S4 44 % S6 44 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 04fc5c560fbb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | fe9f7d40c215 | evaluated | S2 53 % S4 159 % S6 108 % | c0002 | 0/6 | -4.10 | underpower / overvoltage / ripple |
| 33 | 1 | ga-097 | new_topology | c0e8737fc99d | screen_failed | S2 -8 % S4 -49 % S6 -8 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | f92414049a7a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 5117b2f9d836 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 771deb4be7c0 | screen_failed | S2 -5 % S4 -30 % S6 -9 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 4b15e8858e92 | screen_failed | S2 32 % S4 112 % S6 72 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 980c8b6dfdc7 | screen_failed | S2 -0 % S4 -2 % S6 -9 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 6ecd275bf5c3 | screen_failed | S2 29 % S4 122 % S6 66 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | ccc95d1ac954 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | fbbcf5a9347b | screen_failed | S2 -1 % S4 -7 % S6 -1 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 4e4e80b0635e | screen_failed | S2 8 % S4 -12 % S6 16 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 2a3d93376aa0 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | b66497b944b6 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 6803059e12a4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | df306bcb26f3 | screen_failed | S2 -5 % S4 -32 % S6 -2 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 10054fea3150 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 6a6c5cc31172 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | cbd7576e14ef | screen_failed | S2 -3 % S4 -24 % S6 -8 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | dfb7c8bedfcd | screen_failed | S2 -1 % S4 -5 % S6 7 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 8dd0d7b7676f | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 67b9af735f49 | screen_failed | S2 -2 % S4 -20 % S6 -10 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | fa96d0640912 | screen_failed | S2 -5 % S4 -32 % S6 -2 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 85ecbc88950a | screen_failed | S2 0 % S4 0 % S6 9 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 6cc6569630d6 | screen_failed | S2 50 % S4 156 % S6 104 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | bf87caa9bcf3 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 149771ca062d | screen_failed | S2 21 % S4 86 % S6 49 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | d6afe99ca610 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | e4fc7fc44d24 | screen_failed | S2 -13 % S4 -61 % S6 -23 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 098e90245cb3 | screen_failed | S2 34 % S4 142 % S6 74 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 9721d642f409 | screen_failed | S2 -164 % S4 -1046 % S6 -375 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | ec3515cb3b49 | screen_failed | S2 -6 % S4 -37 % S6 -12 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 5ffd9a334c5a | screen_failed | S2 -4 % S4 -31 % S6 -8 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 445909d45fbf | screen_failed | S2 -5 % S4 -33 % S6 -3 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | c9a368663d9a | screen_failed | S2 -0 % S4 -2 % S6 12 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | d7eeef38dae5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | bdaf8158eac7 | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | e645bc19d74e | screen_failed | S2 -5 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 63b6d7da8d83 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | b0d127d95fb8 | screen_failed | S2 -13 % S4 -82 % S6 -28 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 8b56a4f68046 | screen_failed | S2 -7 % S4 -46 % S6 -15 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | f0e813f8db3a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 06b09585dc7e | evaluated | S2 52 % S4 180 % S6 113 % | c0003 | 0/6 | -1.87 | underpower / ripple |
| 46 | 3 | ga-138 | new_topology | a20ae54038b7 | screen_failed | S2 -0 % S4 -1 % S6 -10 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 226b7d4edfa9 | screen_failed | S2 24 % S4 129 % S6 53 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 49015d663905 | screen_failed | S2 13 % S4 24 % S6 18 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 7a3e90b8561e | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | bb93239ee251 | screen_failed | S2 -5 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | c7bae20a7dfd | screen_failed | S2 17 % S4 79 % S6 29 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 91f2a044d073 | screen_failed | S2 -0 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 1799ffbc5c86 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 7a3d4f12a2ce | evaluated | S2 52 % S4 157 % S6 109 % | c0028 | 0/6 | -7.00 | underpower / overvoltage / ripple |
| 49 | 3 | ga-147 | new_topology | 87428a620ae5 | screen_failed | S2 21 % S4 28 % S6 32 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | fb985f3c4175 | screen_failed | S2 20 % S4 85 % S6 45 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | d6575ac2e739 | screen_failed | S2 -2 % S4 -27 % S6 -4 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 3a769cb95c00 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 87250bff3075 | screen_failed | S2 24 % S4 52 % S6 51 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | be98c2fd8015 | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 98d78bfe1f58 | screen_failed | S2 -4 % S4 -27 % S6 -2 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 5d66445be037 | screen_failed | S2 -5 % S4 -32 % S6 -9 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | cad29bba343c | evaluated | S2 58 % S4 199 % S6 118 % | c0053 | 0/6 | -2.88 | underpower / overvoltage / ripple |
| 52 | 3 | ga-156 | new_topology | 34a01803dac3 | screen_failed | S2 -25 % S4 -123 % S6 -54 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | d0e3064a255e | screen_failed | S2 -29 % S4 -139 % S6 -61 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | b4cbbd9f9ccc | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | ee2839cd1141 | screen_failed | S2 12 % S4 61 % S6 32 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 9fa9f6cceab4 | screen_failed | S2 32 % S4 85 % S6 65 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 7b88dcad5f21 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 7ba2bc4e88c2 | screen_failed | S2 -2 % S4 -9 % S6 9 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 229c17b83252 | screen_failed | S2 24 % S4 128 % S6 53 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | dcca335f9194 | screen_failed | S2 -21 % S4 -27 % S6 -21 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | c0918c2af19a | screen_failed | S2 27 % S4 120 % S6 60 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | f6451d8976a7 | screen_failed | S2 -0 % S4 -3 % S6 0 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 72eac6de7ef9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 6c004bf3a0a2 | screen_failed | S2 25 % S4 -12 % S6 33 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 1709e79f97f6 | screen_failed | S2 41 % S4 122 % S6 86 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 39b1bcc45dcc | screen_failed | S2 36 % S4 134 % S6 79 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | 0de84c739787 | screen_failed | S2 33 % S4 134 % S6 65 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | f7e40c407fa3 | screen_failed | S2 41 % S4 148 % S6 80 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 6b133c2f751e | screen_failed | S2 -1 % S4 -4 % S6 -7 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 0dccf4f82139 | evaluated | S2 56 % S4 177 % S6 113 % | c0102 | 0/6 | -7.75 | underpower / ripple |
| 59 | 1 | ga-175 | new_topology | 0e6a8d08cfd2 | screen_failed | S2 45 % S4 158 % S6 91 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 5bff559f9a6f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | 9f8c0622223b | screen_failed | S2 -1 % S4 -17 % S6 -1 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | b894ebc54672 | screen_failed | S2 -1 % S4 -16 % S6 -3 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | 04487e3a89d9 | evaluated | S2 59 % S4 194 % S6 117 % | c0103 | 0/6 | 4.74 | underpower / overvoltage / ripple |
| 60 | 3 | ga-180 | new_topology | 54f898aefa10 | evaluated | S2 54 % S4 155 % S6 104 % | c0104 | 0/6 | -2.89 | underpower / ripple |
| 61 | 1 | ga-181 | new_topology | 865b0d5be817 | screen_failed | S2 -336 % S4 -2229 % S6 -768 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | f2ac8033f733 | evaluated | S2 56 % S4 189 % S6 118 % | c0113 | 0/6 | -3.11 | underpower / overvoltage / ripple |
| 61 | 3 | ga-183 | new_topology | 633e831df651 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | 9711ff422799 | screen_failed | S2 47 % S4 146 % S6 99 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | eca50a4fdd9f | screen_failed | S2 -98671 % S4 -657840 % S6 -217077 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | b0c44612f949 | screen_failed | S2 3 % S4 -4 % S6 2 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0003 | ga-137 | 48 | -1.87 | 2.08 | c0049 | 0/6 |
| c0053 | ga-155 | 48 | -2.88 | 1.14 | c0067 | 0/6 |
| c0103 | ga-179 | 24 | 4.74 | 7.59 | c0117 | 0/6 |

130 designs evaluated on the search conditions, 9 distinct structures (excluding the reference).

## Selected design

**c0117**: ga-179 (origin size, topology 04487e3a89d9)

```
D1 D 0 pzn DZ33
C1 C n4 out 4.7e-05
D2 D 0 n4 DSI
R1 R pzn n4 7.55e+05
R2 R pzn n4 2.56e+07
C2 C n4 out 2.38e-05
R3 R pzn n4 2.96e+05
D3 D 0 n4 DSCH
C3 C n4 pzp 9.87e-07
R4 R pzn n4 4.5e+06
C4 C n1 out 4.68e-06
C5 C n1 out 1.11e-06
D4 D pzp n2 DZ33
R5 R n2 0 2.65e+07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.521 | 2.97 | 2.05e+03 | 0.00243 | 2.52 | 26.2 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 0.402 | 2.47 | 1.83e+03 | 0.00259 | 3.7 | 28.6 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 2.03 | 7.54 | 6.45e+03 | 0.00149 | 4.6 | 113 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 0.307 | 1.83 | 1.19e+03 | 0.0039 | 0.287 | 8.67 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 0.54 | 2.79 | 2.03e+03 | 0.0031 | 1.84 | 23.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 0.412 | 2.62 | 1.65e+03 | 0.0027 | 1.64 | 19.2 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.344 | 2.06 | 1.35e+03 | 0.00327 | 0.779 | 12.3 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 0.621 | 3.34 | 2.61e+03 | 0.00183 | 5.6 | 41.6 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 2.66 | 9.32 | 8.22e+03 | 0.00136 | 1.69 | 161 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 0.387 | 2.43 | 1.72e+03 | 0.00265 | 2.65 | 30.7 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0117: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 0.521 | >= 1.8 | -0.71 |
| search | S1 | ripple | 2.05 | <= 0.02 | -101.72 |
| search | S2 | vout_min | 0.402 | >= 1.8 | -0.78 |
| search | S2 | ripple | 1.83 | <= 0.02 | -90.32 |
| search | S3 | vout_max | 7.54 | <= 3.6 | -1.09 |
| search | S3 | ripple | 6.45 | <= 0.02 | -321.30 |
| search | S4 | vout_min | 0.307 | >= 1.8 | -0.83 |
| search | S4 | ripple | 1.19 | <= 0.02 | -58.40 |
| search | S5 | vout_min | 0.54 | >= 1.8 | -0.70 |
| search | S5 | ripple | 2.03 | <= 0.02 | -100.68 |
| search | S6 | vout_min | 0.412 | >= 1.8 | -0.77 |
| search | S6 | ripple | 1.65 | <= 0.02 | -81.39 |
| heldout | H1 | vout_min | 0.344 | >= 1.8 | -0.81 |
| heldout | H1 | ripple | 1.35 | <= 0.02 | -66.49 |
| heldout | H2 | vout_min | 0.621 | >= 1.8 | -0.66 |
| heldout | H2 | ripple | 2.61 | <= 0.02 | -129.31 |
| heldout | H3 | vout_max | 9.32 | <= 3.6 | -1.59 |
| heldout | H3 | ripple | 8.22 | <= 0.02 | -410.19 |
| heldout | H4 | vout_min | 0.387 | >= 1.8 | -0.78 |
| heldout | H4 | ripple | 1.72 | <= 0.02 | -85.21 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2808 s |
| model calls | 63 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3183 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17111 s |
| simulation wall time | 2805 s |
| screening simulations | 2235 |
| screening wall time | 1716 s |
| value sizing wall time | 819 s |
| designs proposed / invalid / duplicate | 186 / 0 / 0 |
| structures / passed the screen | 186 / 9 |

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
