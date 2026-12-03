# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/sa/seed4`. Stop reason: **sim_budget**. Selected design: **c0027** (sa-227).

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
| 1 | 1 | sa-001 | new_topology | 6a981fb6cee4 | screen_failed | S2 -12 % S4 -59 % S6 -63 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 5f7b4158fd68 | screen_failed | S2 -657899 % S4 -3092123 % S6 -1447377 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | c4f74146b6a9 | screen_failed | S2 -627549 % S4 -2949494 % S6 -1380612 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | c45df2061f1d | screen_failed | S2 -28 % S4 -133 % S6 -98 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 9e30dc3e72d3 | screen_failed | S2 -12 % S4 -59 % S6 -63 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 41d4d6feebeb | screen_failed | S2 -869389 % S4 -4086124 % S6 -1931647 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 486d0a640ba2 | screen_failed | S2 -12 % S4 -59 % S6 -63 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 51a68e659448 | screen_failed | S2 -12 % S4 -59 % S6 -63 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | e14a8716b329 | screen_failed | S2 -12 % S4 -59 % S6 -63 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | f769c4f15db9 | screen_failed | S2 -13 % S4 -59 % S6 -64 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 144bf1648af1 | screen_failed | S2 -13 % S4 -59 % S6 -63 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | c0e959476010 | screen_failed | S2 -12 % S4 -59 % S6 -63 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 862c273366f5 | screen_failed | S2 -12 % S4 -59 % S6 -63 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | c1106deb065a | screen_failed | S2 -1 % S4 -6 % S6 -39 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 4212374aea10 | screen_failed | S2 -784735 % S4 -3688256 % S6 -1748695 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 2b86c0a24c3b | screen_failed | S2 -1 % S4 -6 % S6 -41 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 1018aafbd4f7 | screen_failed | S2 -1 % S4 -7 % S6 -39 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 5b948bf9631f | screen_failed | S2 -1 % S4 -6 % S6 -39 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 9c1eee5541fd | screen_failed | S2 -1 % S4 -6 % S6 -39 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 850fa5456454 | screen_failed | S2 -1 % S4 -6 % S6 -39 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 569acedd9059 | screen_failed | S2 -12 % S4 -59 % S6 -63 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 1b823a99de27 | screen_failed | S2 -82233 % S4 -386493 % S6 -183736 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 540a5c5d7281 | screen_failed | S2 -1 % S4 -7 % S6 -39 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 359d7d61761e | screen_failed | S2 -1 % S4 -7 % S6 -39 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 45fcc0c6a5a7 | screen_failed | S2 -1 % S4 -7 % S6 -39 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 3e3649c45fb6 | screen_failed | S2 -1 % S4 -7 % S6 -39 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | f09be2b57de6 | screen_failed | S2 -55518 % S4 -260935 % S6 -124110 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | dfd8ccf76c71 | screen_failed | S2 -1 % S4 -7 % S6 -39 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | daea65c76acf | screen_failed | S2 -1 % S4 -7 % S6 -39 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | f7821ed1e6c1 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 9f83f6889cf1 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 5792bb05f07a | screen_failed | S2 -0 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 0fbbb896efe3 | screen_failed | S2 -0 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | c6102d8dc698 | screen_failed | S2 -36755 % S4 -172748 % S6 -82180 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | b90cb8981e4d | screen_failed | S2 -9842 % S4 -46253 % S6 -21302 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | eb3768a547f5 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 0e433a43cfae | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | dbb85431c392 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 7c246e80c834 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 9fdd084716d8 | screen_failed | S2 -0 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 7f4a02dbcd99 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 77310ea55444 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 6bf4bd8d8cd0 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 639a58c2a264 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 70ae7c61217a | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 6c867036d4dd | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 7f08dbd46877 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 8a723ea97f71 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | e7f630de8a69 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 5c9aef105d61 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | eec17c7e696a | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | d3aeaad3a8a2 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 5ebf6b0fa025 | screen_failed | S2 -0 % S4 -2 % S6 0 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 53b0475618f8 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | ade15c7decb0 | screen_failed | S2 -1 % S4 -7 % S6 -38 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 328d6c5c32ec | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 7522e1ae547d | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | bc5c4218494e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 656182548caf | screen_failed | S2 -12788 % S4 -60104 % S6 -27656 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 39d60012109b | screen_failed | S2 -1259 % S4 -5920 % S6 -2770 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | e80e9d651e32 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 190f2087cac6 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 10e671792252 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 9792237567d5 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 1cfb3c38c418 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | b4284f16975f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 42a58e7f3182 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 4508e8d27b1f | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 0d35f0833b8e | screen_failed | S2 -5 % S4 -25 % S6 -13 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 45188853af24 | screen_failed | S2 -534947 % S4 -2514251 % S6 -1186342 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 16edc2481bf2 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | c9339a3bcd5f | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 7ffed9b95e1f | screen_failed | S2 -636293 % S4 -2990577 % S6 -1410829 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | a88ddd438b2e | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 0403d0e5991c | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | d96e22fcdf2b | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | d6d31f5c4b84 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | de41c5acc934 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | dc43aeb36fb4 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | c347f2df20b5 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 46c9fa47cea4 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | dce387368b20 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 8cae0e4777bb | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 3c630b0fa8f6 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | d023bf82d2ce | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | c072a1f7e3ab | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 6731d2a9daae | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 69b4b22d4e99 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 64606d201a9e | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | f2aea0f55da7 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 45f2f720f0a5 | screen_failed | S2 -748978 % S4 -3520196 % S6 -1647751 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | f8fea19d80e3 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | f1627f3b7c12 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 3d98b15eaa9a | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 908ebc24fd5c | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | b2342d981144 | screen_failed | S2 -572156 % S4 -2689132 % S6 -1258743 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 6a332c04b502 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 9b570bb9ffbc | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 4ca16c04f31c | screen_failed | S2 -403226 % S4 -1895164 % S6 -906606 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 941b24284106 | screen_failed |  | - | - | - | sim_failed |
| 34 | 2 | sa-101 | new_topology | 7167b8150992 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | ae15bcaeeab6 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | d31465806db4 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | cc0c99ea78db | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 46860793ee75 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 93e8ab9947ec | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 9eed036bf86d | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | c48d062d60dd | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | d677d10728b9 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | f7a15eb0351b | screen_failed | S2 -30861 % S4 -145043 % S6 -74080 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 508e4525f5a0 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 4b50f8756c33 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | eb36258e6610 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | cd12b6ed3b33 | screen_failed | S2 -33567 % S4 -157763 % S6 -79546 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 9907121d7ebf | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 285f799db724 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | ed0a8e2c42f3 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 69c9e93ac6bf | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 18516f54767a | screen_failed | S2 -77 % S4 -361 % S6 -518 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | ba529aba0d8c | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 396f480d90b3 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 45444abc8aee | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 793e93cd01f4 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | daace77bfaaf | screen_failed | S2 -1 % S4 -7 % S6 -38 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 9fafd4db9e3a | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | b55390c51f1a | screen_failed | S2 -12 % S4 -54 % S6 -26 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 5a695087bf0e | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | dec5152288aa | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 103dbc36a5fa | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 71a788b53fb8 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 0edeb6f52e71 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 5aaeaa769ea3 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | fca22a66cea3 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 2041065c2b6d | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 3292d80248c0 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | f80e2dded8c0 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 6037eaa978ea | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 1814747dc396 | screen_failed | S2 -802631 % S4 -3772366 % S6 -1788526 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 69bf14535466 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 7a2c887e7425 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 9952d997aab7 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | d583a6cb95cd | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 46b65321715e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 94eff5f68315 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | c704fb81248e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 43bb8d5be0f6 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | b847c9bdb3ac | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | f73ac35a3bbc | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 462b9c4baf15 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 83d75fd7eabb | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | b17c62e71bd4 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 6db5d18416cf | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | f6f475fb8ea2 | screen_failed | S2 -211 % S4 -992 % S6 -464 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 8060f2d55be5 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | a5e4c7cbfe39 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | a625f2226e74 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | d078d8ba4b5a | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | ba6e04acaec2 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | cb485b9df165 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 961e0ea19e9a | screen_failed | S2 0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 72c2e3050dc5 | screen_failed | S2 -42 % S4 -199 % S6 -93 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 9add2ec3c1c5 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 94e78b67244f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | f945965cb9a1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 5890b3278232 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 3249fda79ddc | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | c5572141b364 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 3322ceaa4b20 | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 8b2757ddb5ac | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | 0995c3dcaf6a | screen_failed | S2 -74044 % S4 -348006 % S6 -177289 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 5cf24cd04957 | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 9920a067ce5d | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | c290cc852391 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 9d51752e80b2 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | aeb32f5bb019 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | db757e7d0a53 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | f11464a3328e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | 0cc420fd2292 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | ef81bf58b980 | screen_failed | S2 -971549 % S4 -4566282 % S6 -2137408 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 31ea702675dc | screen_failed | S2 1 % S4 4 % S6 3 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 9b664b6e650b | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | 9bc748d00506 | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 520e10bb7a88 | screen_failed | S2 -1 % S4 -3 % S6 -7 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | 667d63c0bd6a | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | 0ebdddad66df | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | 9d974c731482 | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | 2fa2f1389398 | screen_failed | S2 -9 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | 2672a03d01bb | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | 7f8d0aace23e | screen_failed | S2 -9 % S4 -48 % S6 -21 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | c8d1eefd9235 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | ef1d3ae085e9 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | e3538b1b41a0 | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | 5984a284aa54 | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | 6bc7e11a05c0 | screen_failed | S2 -217729 % S4 -1023329 % S6 -471229 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | 6f95f43fae29 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | 24d939e27f7b | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 3a4274d33d78 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | bee6432ece5f | screen_failed | S2 2 % S4 5 % S6 5 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | 590028b46810 | screen_failed | S2 2 % S4 5 % S6 5 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | 3f1a70351017 | screen_failed | S2 2 % S4 5 % S6 5 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | 72a6fc8cc709 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | b20ca30089cf | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | 7bb20895ed72 | screen_failed | S2 2 % S4 5 % S6 5 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | e00e3bd797b1 | screen_failed | S2 2 % S4 6 % S6 6 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 7b2eb4ea9f99 | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | c77726e70804 | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | fd854423f6e7 | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | ed4b0533cb39 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | 03e112a4dc0e | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | 023597caab71 | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | b0b1448ff3cf | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 764060ee5598 | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | 322bb7694642 | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | 970e359169a0 | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | eab6ee7391a1 | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | 297aff5583a3 | screen_failed | S2 2 % S4 9 % S6 -20 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | 2d60b76002b1 | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | 0b2922b93bab | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | 1cda763d3f6d | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | 0352a011b1e6 | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | 8c4483413ceb | screen_failed | S2 2 % S4 3 % S6 3 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | 73963dd08814 | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | 3d7d55881b44 | screen_failed | S2 3 % S4 8 % S6 6 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | bdb9cca61985 | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | df378eae9334 | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 76 | 1 | sa-226 | new_topology | 32f46b198ccf | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 76 | 2 | sa-227 | new_topology | e7177aa49587 | evaluated | S2 160 % S4 108 % S6 257 % | c0001 | 0/6 | -4.29 | underpower / ripple |
| 76 | 3 | sa-228 | new_topology | e887cd37727b | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 77 | 1 | sa-229 | new_topology | 81ebdf02164b | evaluated | S2 161 % S4 109 % S6 258 % | c0010 | 0/6 | -4.80 | underpower / ripple |
| 77 | 2 | sa-230 | new_topology | 7ca5b37942a5 | evaluated | S2 161 % S4 109 % S6 258 % | c0011 | 0/6 | -4.42 | underpower / ripple |
| 77 | 3 | sa-231 | new_topology | c15c6f5c524b | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 78 | 1 | sa-232 | new_topology | b71edb9ba8da | screen_failed | S2 128 % S4 11 % S6 187 % | - | - | - | underpower |
| 78 | 2 | sa-233 | new_topology | cbe0fe828703 | screen_failed | S2 126 % S4 26 % S6 179 % | - | - | - | underpower |
| 78 | 3 | sa-234 | new_topology | 2d6cd11bf9b0 | evaluated | S2 160 % S4 108 % S6 256 % | c0020 | 0/6 | -4.42 | underpower / ripple |
| 79 | 1 | sa-235 | new_topology | 91e533bdf5d7 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 79 | 2 | sa-236 | new_topology | b2043a8ea6c0 | screen_failed | S2 10 % S4 -2 % S6 -1 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-227 | 24 | -4.29 | -2.55 | c0027 | 0/6 |

29 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0027**: sa-227 (origin size, topology e7177aa49587)

```
C1 C n1 pzn 1.4e-07
D1 D n3 pzp DZ33
D2 D n4 n2 DZ33
D3 D pzp out DSI
R1 R n2 n6 461
D4 D n3 pzn DZ33
R2 R out pzp 88.8
D5 D n5 n4 DSCH
D6 D 0 n5 DZ33
C2 C pzp 0 1.74e-08
D7 D n4 n1 DZ33
R3 R n6 n8 5.76e+03
D8 D n7 n1 DSI
D9 D n8 n7 DSI
C3 C n2 pzn 1.91e-05
L1 L n4 n6 0.000462
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.33 | 3.37 | 538 | - | 2.48 | 8.12 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S2 | 1.82 | 3.33 | 864 | - | 3.38 | 12.7 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 3.43 | 3.53 | 184 | - | 1.17 | 153 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S4 | 0.566 | 2.58 | 77.4 | - | 0.0684 | 0.74 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S5 | 2.7 | 3.39 | 531 | - | 2.21 | 6.79 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S6 | 1.45 | 3.39 | 495 | - | 0.969 | 5.74 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.993 | 2.93 | 169 | - | 0.299 | 1.91 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| H2 | 2.8 | 3.37 | 768 | - | 5.28 | 19.1 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| H3 | 3.37 | 3.41 | 82.9 | - | 0.516 | 205 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| H4 | 1.78 | 3.48 | 1.45e+03 | - | 2.28 | 16.8 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0027: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 2.33 | >= 4.5 | -0.48 |
| search | S1 | ripple | 0.538 | <= 0.05 | -9.77 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 1.82 | >= 4.5 | -0.60 |
| search | S2 | ripple | 0.864 | <= 0.05 | -16.28 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_min | 3.43 | >= 4.5 | -0.24 |
| search | S3 | ripple | 0.184 | <= 0.05 | -2.68 |
| search | S3 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | vout_min | 0.566 | >= 4.5 | -0.87 |
| search | S4 | ripple | 0.0774 | <= 0.05 | -0.55 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 2.7 | >= 4.5 | -0.40 |
| search | S5 | ripple | 0.531 | <= 0.05 | -9.62 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 1.45 | >= 4.5 | -0.68 |
| search | S6 | ripple | 0.495 | <= 0.05 | -8.91 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.993 | >= 4.5 | -0.78 |
| heldout | H1 | ripple | 0.169 | <= 0.05 | -2.38 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 2.8 | >= 4.5 | -0.38 |
| heldout | H2 | ripple | 0.768 | <= 0.05 | -14.36 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_min | 3.37 | >= 4.5 | -0.25 |
| heldout | H3 | ripple | 0.0829 | <= 0.05 | -0.66 |
| heldout | H3 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | vout_min | 1.78 | >= 4.5 | -0.61 |
| heldout | H4 | ripple | 1.45 | <= 0.05 | -28.05 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3410 s |
| model calls | 79 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17016 s |
| simulation wall time | 3407 s |
| screening simulations | 2835 |
| screening wall time | 2961 s |
| value sizing wall time | 195 s |
| designs proposed / invalid / duplicate | 236 / 0 / 0 |
| structures / passed the screen | 236 / 4 |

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
