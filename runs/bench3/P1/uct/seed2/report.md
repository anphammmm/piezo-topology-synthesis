# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P1/uct/seed2`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | ok | ok | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | ok | ok |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | uct-001 | new_topology | 443bccbe503f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | e2ef884aef10 | screen_failed | S2 -48070 % S4 -320470 % S6 -118528 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | c56953845ed1 | screen_failed | S2 -72 % S4 -370 % S6 -164 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 116b469a6781 | screen_failed | S2 -87 % S4 -579 % S6 -191 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 48b0b7d2202c | screen_failed | S2 -0 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | be643e8a26a2 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 21ad173bb8b6 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 8da79a052752 | screen_failed |  | - | - | - | sim_failed |
| 3 | 3 | uct-009 | new_topology | c2a6a572f314 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 6b11487a9c2b | screen_failed | S2 -111482 % S4 -743210 % S6 -252588 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 30b87fa0a649 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 10dbe7c73555 | screen_failed | S2 -106 % S4 -711 % S6 -232 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | bb591a63385a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 0068623b14be | screen_failed |  | - | - | - | sim_failed |
| 5 | 3 | uct-015 | new_topology | dc62598ab40c | screen_failed | S2 -143162 % S4 -954415 % S6 -314957 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 4a0895ec6ac2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 22f026de0b9d | screen_failed | S2 -8 % S4 -54 % S6 -18 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 590fddef9ced | screen_failed | S2 -14 % S4 -91 % S6 -30 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | ebf938e1aaf3 | screen_failed |  | - | - | - | sim_failed |
| 7 | 2 | uct-020 | new_topology | bd2f248a4756 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 4f3e826f6f81 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 112f4add0347 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | f80900425750 | screen_failed | S2 -1814 % S4 -12087 % S6 -4115 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | b84151e51fa8 | screen_failed | S2 -147752 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 7ba0bf19f3e3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 8dbbcfb225eb | screen_failed | S2 -138948 % S4 -926321 % S6 -305686 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | c05333f9bc4c | screen_failed | S2 -2034 % S4 -13562 % S6 -4476 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | dc4fb3f25262 | screen_failed | S2 -18 % S4 -121 % S6 -42 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | e1517b9fe34e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | f023178569a0 | screen_failed | S2 -141688 % S4 -944583 % S6 -311712 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 35863ebd3b64 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 936fa37f0268 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 16fb0530a4ed | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 7ba82de463cc | screen_failed | S2 -37 % S4 -165 % S6 -87 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 5be9541742f7 | screen_failed | S2 -144948 % S4 -966321 % S6 -318886 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | ae02a04ba661 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | cf9ff61a6917 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 7fe917e7a133 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | ce0bd1436a1a | evaluated | S2 73 % S4 161 % S6 145 % | c0001 | 0/6 | -2.64 | underpower / overvoltage / ripple |
| 14 | 1 | uct-040 | new_topology | f8583a6b8dc4 | screen_failed | S2 -12264 % S4 -81799 % S6 -36360 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 66833f10b20b | screen_failed | S2 -137621 % S4 -917470 % S6 -302765 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | d6470b1b35c3 | screen_failed | S2 -35 % S4 -201 % S6 -81 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 186c25e39508 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | dbc3bdf36556 | screen_failed | S2 -24 % S4 -163 % S6 -54 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 0f0929094b6e | screen_failed | S2 -82182 % S4 -547881 % S6 -180801 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 83b7bce45ae6 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 023d81e41369 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 28a670fa7cdb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | ab6e049aa121 | screen_failed | S2 -70 % S4 -478 % S6 -172 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 613116ff18fa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 836c396517bf | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | a2d570054b17 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 1c5667067adb | screen_failed | S2 -15 % S4 -99 % S6 -32 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 40e3e27472c0 | screen_failed |  | - | - | - | sim_failed |
| 19 | 1 | uct-055 | new_topology | b926e74a63f7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | e4699688a3e4 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 800514005899 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 0182ee50b4ce | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | bd6933db3b92 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 27c3a5de387f | screen_failed | S2 -113399 % S4 -755990 % S6 -256926 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 1d447008aca5 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 7691bcec4127 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 7fbad6d8dd5c | screen_failed | S2 -2633 % S4 -17544 % S6 -17007 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 5aebaac64c88 | screen_failed | S2 -19 % S4 -127 % S6 -44 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 849da982da39 | screen_failed | S2 -147116 % S4 -980776 % S6 -323656 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 918f13554da8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 1350911e0c1e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 1984595d5c0c | screen_failed | S2 -20 % S4 -128 % S6 -44 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 61a12f3e917f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | cc078b7e123d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 19b3c4c9ad3d | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 94523907fecd | screen_failed | S2 -95 % S4 -632 % S6 -213 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 5cbcee56aada | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 7e40226ed57d | screen_failed | S2 -45 % S4 -298 % S6 -98 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 3d67377861f3 | screen_failed | S2 -114767 % S4 -765114 % S6 -260022 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 5356442f34ae | screen_failed | S2 -190 % S4 -1270 % S6 -434 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 0941d173b88a | screen_failed | S2 -71 % S4 -474 % S6 -160 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 05e39351bf19 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 14ea32764c1c | screen_failed | S2 -2363 % S4 -15748 % S6 -5198 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 3bd702d48cfa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 569f374e8826 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | a1431f96688a | screen_failed | S2 -4 % S4 -28 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 5bc29fe9ee41 | screen_failed | S2 -101579 % S4 -677227 % S6 -223474 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 5467cf5eb08a | screen_failed | S2 -146490 % S4 -976598 % S6 -322277 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 862b8baeb7f0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 5cb00268c235 | screen_failed | S2 -88613 % S4 -590751 % S6 -204216 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | ea6484e729ab | screen_failed | S2 -9 % S4 -57 % S6 -19 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 1b6451286b8b | screen_failed | S2 -85379 % S4 -569192 % S6 -196780 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | e81d18f98d36 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 9377b38a04b0 | screen_failed | S2 -148 % S4 -990 % S6 -341 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 8a50197f99d9 | screen_failed | S2 -72251 % S4 -481677 % S6 -158953 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 713f3ba05110 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 8e9711b80a18 | screen_failed | S2 -235 % S4 -1564 % S6 -516 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 44b738956c81 | screen_failed | S2 -4 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 51ffca2b14f3 | screen_failed | S2 39 % S4 27 % S6 72 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | be06a0ab3a0b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 66adc780dfd2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 7c7b3bf7fc67 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 67933b921fc6 | screen_failed | S2 -226 % S4 -1505 % S6 -498 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 617f69210eee | screen_failed | S2 -90068 % S4 -600452 % S6 -198149 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 46c28f75bc6a | screen_failed | S2 -1726 % S4 -11504 % S6 -3796 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 1748a4c3737f | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 1fc849d80299 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 55cec8160ffb | evaluated | S2 65 % S4 149 % S6 119 % | c0050 | 0/6 | 7.88 | underpower / overvoltage / ripple |
| 35 | 3 | uct-105 | new_topology | 7d4402ddc65e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | c1737746f7e8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 7c1b5e01aba4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 11f316250aa4 | screen_failed | S2 -1206 % S4 -7731 % S6 -2723 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 10528cd88ccd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 82db49dcaf25 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | eaf496cf7681 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | c41f5100eab2 | screen_failed | S2 -4 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 69c4474706b7 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 5dbf8276f53a | screen_failed | S2 -58730 % S4 -391537 % S6 -129207 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 78825f8fc888 | screen_failed | S2 -6 % S4 -41 % S6 -13 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 8a77a8be21de | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 82e1f2185173 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 7f047511b5ab | screen_failed | S2 -25188 % S4 -167920 % S6 -69078 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | b81da19e39c7 | screen_failed | S2 -9 % S4 -60 % S6 -20 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | b57b9cf55e88 | screen_failed | S2 -12 % S4 -84 % S6 -28 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 87f220512f93 | screen_failed | S2 -25 % S4 -123 % S6 -51 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 346d2e0eed92 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 209894256f65 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 0350fe12cd90 | screen_failed | S2 -8 % S4 -55 % S6 -18 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | deb7e37563d1 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 9deab46eba16 | screen_failed | S2 -20 % S4 -136 % S6 -45 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 99ecc927febb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 908b9b29bae0 | screen_failed | S2 35 % S4 -15 % S6 64 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 734ae15b45e3 | screen_failed | S2 -444 % S4 -2960 % S6 -977 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 330522efbcee | screen_failed | S2 -992 % S4 -6616 % S6 -2183 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 28ac5c4b5d46 | screen_failed | S2 -146539 % S4 -976929 % S6 -322387 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | b7b4b38e9cfa | screen_failed | S2 -168 % S4 -1142 % S6 -371 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | c83d18b163b8 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 253dbf1f3ab7 | screen_failed | S2 -24790 % S4 -165266 % S6 -67956 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 34eacd71bab9 | screen_failed | S2 -108211 % S4 -721408 % S6 -238117 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | b5bedcd1dfd3 | screen_failed | S2 -146645 % S4 -977634 % S6 -322619 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | d3944d1da449 | screen_failed | S2 -48073 % S4 -320479 % S6 -118533 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | fe11d8a300b6 | screen_failed | S2 -146 % S4 -952 % S6 -329 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | c7cb398b1b85 | screen_failed | S2 -22 % S4 -144 % S6 -48 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | a74a369f5b1a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | cf32389614c1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 8ef33c2988cb | screen_failed | S2 -90063 % S4 -600417 % S6 -207550 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | ce631a7acea3 | screen_failed | S2 -146345 % S4 -975635 % S6 -321960 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | d819940739bf | screen_failed | S2 -31005 % S4 -206697 % S6 -71621 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 99f75b4f145b | screen_failed | S2 -102751 % S4 -685010 % S6 -226056 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | bfe70b8ef5a3 | screen_failed | S2 -146338 % S4 -975587 % S6 -321944 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | f4e6326013c3 | screen_failed |  | - | - | - | sim_failed |
| 50 | 1 | uct-148 | new_topology | b4a474a5c91f | screen_failed | S2 -5 % S4 -35 % S6 -11 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 27939211aa41 | screen_failed | S2 -97 % S4 -644 % S6 -213 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 4f08651ab9c6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 00d4ef101c8a | screen_failed | S2 -101 % S4 -670 % S6 -223 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 248fb4e40057 | screen_failed | S2 -25 % S4 -168 % S6 -55 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 7ae20d9d7509 | screen_failed | S2 -63 % S4 -421 % S6 -155 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 4d3845acd024 | screen_failed |  | - | - | - | sim_failed |
| 52 | 2 | uct-155 | new_topology | d7926721934c | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | eeb81e566a59 | screen_failed | S2 -7 % S4 -50 % S6 -17 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | c2b32415cef2 | screen_failed | S2 -5136 % S4 -34240 % S6 -11299 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | db58edcdd205 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 38f7ffaba546 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 910db9703e61 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | c662616b998b | screen_failed | S2 -4622 % S4 -30813 % S6 -10169 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | ecea85abecd9 | screen_failed | S2 -5 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | b704a33f37a5 | screen_failed | S2 -744 % S4 -4960 % S6 -1637 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | c16f03c00b12 | screen_failed | S2 -2 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 64079567ff3f | screen_failed | S2 -1 % S4 -7 % S6 -2 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | f8f903dadc4d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 704a85b00cab | screen_failed | S2 -117903 % S4 -786018 % S6 -267111 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 3bc8613b0a13 | screen_failed | S2 0 % S4 2 % S6 7 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | fdcc639f41bc | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 47ed8c016e96 | screen_failed | S2 -1953 % S4 -13021 % S6 -4488 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | f8b8d01dde18 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 5760603c0589 | screen_failed | S2 -34 % S4 -230 % S6 -89 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 03e8d3ec35aa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 0b22e4fc2e10 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 7f3576f9e094 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | abe1a1486e23 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | a49930100048 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | d846e54e4fd2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 45b5e4cf5373 | screen_failed | S2 -2 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 6ebd2180da38 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 38525f5a4959 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | fa53915cc6d8 | screen_failed | S2 -88407 % S4 -589381 % S6 -203681 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 12a9bbdb7ad6 | screen_failed | S2 -12612 % S4 -84078 % S6 -27746 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 50108499db17 | screen_failed | S2 -4176 % S4 -27841 % S6 -9188 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 2e448d737e03 | screen_failed | S2 -113142 % S4 -754280 % S6 -248912 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 09d59d5422e4 | screen_failed | S2 -1019 % S4 -6790 % S6 -2344 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 181dd3f1130b | screen_failed | S2 -12 % S4 -80 % S6 -27 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 3ef720f9b2e7 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 2d7127045705 | screen_failed | S2 -84 % S4 -561 % S6 -186 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | b8b475e5406a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 9775ddf063c2 | screen_failed | S2 -143 % S4 -951 % S6 -320 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 1151f954cf10 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | e51c8a8dd188 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | af2c8a65dae4 | screen_failed | S2 -64148 % S4 -427652 % S6 -157707 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | beffb0683cc7 | screen_failed | S2 -97 % S4 -298 % S6 -201 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 8d127e262798 | screen_failed | S2 -89793 % S4 -598602 % S6 -206928 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | b86ea1110ee3 | screen_failed | S2 -89976 % S4 -599859 % S6 -207353 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | c778e3f27064 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 4408b42e47a6 | screen_failed | S2 -135478 % S4 -903184 % S6 -298051 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | b3496077da06 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 8b62045e9786 | screen_failed | S2 -130105 % S4 -867366 % S6 -286231 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | ce639f66c6d5 | screen_failed | S2 -117446 % S4 -782950 % S6 -266059 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-039 | 48 | -2.64 | 6.68 | c0044 | 0/6 |
| c0050 | uct-104 | 48 | 7.88 | 9.06 | c0097 | 0/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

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
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | ok | ok | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 50 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 81 % |
| H1 | 0 % |
| H2 | 81 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.022 | <= 0.02 | -0.10 |
| search | S2 | vout_min | 1.76 | >= 1.8 | -0.02 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_max | 5.72 | <= 3.6 | -0.59 |
| search | S3 | ripple | 0.0844 | <= 0.05 | -0.69 |
| search | S3 | settled | 0.103 | <= 0.02 | -4.15 |
| search | S4 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.024 | <= 0.02 | -0.20 |
| search | S5 | settled | 0.0439 | <= 0.02 | -1.20 |
| heldout | H1 | vout_min | 1.63 | >= 1.8 | -0.09 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 6.95 | <= 3.6 | -0.93 |
| heldout | H3 | ripple | 0.107 | <= 0.05 | -1.14 |
| heldout | H3 | settled | 0.136 | <= 0.02 | -5.79 |
| heldout | H4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3532 s |
| model calls | 68 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22028 s |
| simulation wall time | 3528 s |
| screening simulations | 2409 |
| screening wall time | 2728 s |
| value sizing wall time | 605 s |
| designs proposed / invalid / duplicate | 202 / 0 / 0 |
| structures / passed the screen | 202 / 2 |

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
