# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/uct/seed2`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 443bccbe503f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | e2ef884aef10 | screen_failed | S2 -217920 % S4 -320470 % S6 -77742 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | c56953845ed1 | screen_failed | S2 -216 % S4 -311 % S6 -102 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 116b469a6781 | screen_failed | S2 -358 % S4 -526 % S6 -116 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 48b0b7d2202c | screen_failed | S2 -2 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | be643e8a26a2 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 21ad173bb8b6 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 8da79a052752 | screen_failed |  | - | - | - | sim_failed |
| 3 | 3 | uct-009 | new_topology | c2a6a572f314 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 6b11487a9c2b | screen_failed | S2 -505383 % S4 -743210 % S6 -156476 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 30b87fa0a649 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 10dbe7c73555 | screen_failed | S2 -251 % S4 -370 % S6 -140 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | bb591a63385a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 0068623b14be | screen_failed |  | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | dc62598ab40c | screen_failed | S2 -649002 % S4 -954415 % S6 -190883 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 4a0895ec6ac2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 22f026de0b9d | screen_failed | S2 -37 % S4 -54 % S6 -11 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 590fddef9ced | screen_failed | S2 -40 % S4 -59 % S6 -18 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | ebf938e1aaf3 | screen_failed |  | - | - | - | sim_failed |
| 7 | 2 | uct-020 | new_topology | bd2f248a4756 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 4f3e826f6f81 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 112f4add0347 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | f80900425750 | screen_failed | S2 -4123 % S4 -6055 % S6 -2553 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | b84151e51fa8 | screen_failed | S2 -669808 % S6 -197003 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 7ba0bf19f3e3 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 8dbbcfb225eb | screen_failed | S2 -629898 % S4 -926321 % S6 -185264 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | c05333f9bc4c | screen_failed | S2 -9222 % S4 -13562 % S6 -2714 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | dc4fb3f25262 | screen_failed | S2 -51 % S4 -75 % S6 -26 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | e1517b9fe34e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 661269bfd136 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | a6cc2df0b91d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 2028620a7419 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 1b7c0dd919ff | screen_failed | S2 -38 % S4 -56 % S6 -17 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | e001a8eed4d4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 70495c67d9e7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 8872dde2664c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 4f19d2fc0cfd | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | df898cf1e200 | screen_failed | S2 -886 % S4 -1304 % S6 -261 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 6154532bcbd5 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 36d1fe4670c0 | screen_failed | S2 -18 % S4 -26 % S6 -5 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 95c950b44b77 | screen_failed |  | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | adf9308c3822 | screen_failed | S2 -662305 % S4 -973978 % S6 -194796 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | c2015bfb9233 | screen_failed | S2 -213 % S4 -312 % S6 -103 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | ca5626cd90c5 | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 16d23cdaf280 | screen_failed | S2 -74 % S4 -109 % S6 -38 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | e22dd1ae0228 | screen_failed | S2 -184811 % S4 -271781 % S6 -65915 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 7a3b7a5c81db | screen_failed | S2 -55713 % S4 -81931 % S6 -26531 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 65402c62bfe8 | screen_failed | S2 -988 % S4 -1453 % S6 -611 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 3125cad56c88 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | d1e9f45a099e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | eb7c64f54184 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 555300c73241 | screen_failed | S2 -321765 % S4 -473183 % S6 -100508 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | c5dbe0dc9a4e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | be2f7379828c | screen_failed | S2 -35 % S4 -52 % S6 -15 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 209833b9e3ea | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 28a670fa7cdb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 42968f0b4425 | screen_failed | S2 -299135 % S4 -439905 % S6 -87981 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | a13cb38a3bdf | screen_failed | S2 -226 % S4 -332 % S6 -127 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 47a8774cbd7f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 9d624bd3516f | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 1e8c9fbfb785 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | ee18a007e72f | screen_failed | S2 -654499 % S4 -962499 % S6 -192500 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | d45b22ca7a8a | evaluated | S2 74 % S4 65 % S6 75 % | c0001 | 0/6 | 2.33 | underpower / overvoltage / ripple |
| 22 | 1 | uct-064 | new_topology | 8e3267ece3e7 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 62ef614bd0e4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | f89b616f681d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | f6cae0ee55d2 | screen_failed | S2 -27 % S4 -38 % S6 -8 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 7c278823b623 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | b057c0814c29 | screen_failed | S2 -138 % S4 -224 % S6 -79 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 23267c5aebe4 | screen_failed | S2 -28 % S4 -41 % S6 -11 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 7bac4b9e1879 | screen_failed | S2 -8 % S4 -12 % S6 -1 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 01d937ad4b20 | screen_failed | S2 -125 % S4 -184 % S6 -68 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 70cf5754067c | screen_failed | S2 -80 % S4 -118 % S6 -46 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 457de48ddda6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 7c6d58c3565e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | cbbb6e527ace | evaluated | S2 81 % S4 114 % S6 67 % | c0042 | 0/6 | -13.58 | overvoltage / ripple / underpower |
| 26 | 2 | uct-077 | new_topology | 6cc2cdd67553 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 052d7a1eeb10 | screen_failed | S2 -168 % S4 -238 % S6 -113 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | f32bf386fa65 | screen_failed | S2 -411002 % S4 -604414 % S6 -120902 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | d3879bead1b5 | screen_failed | S2 -56480 % S4 -83060 % S6 -26729 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 46d57621c004 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | a5ef4512b7f9 | screen_failed |  | - | - | - | sim_failed |
| 28 | 2 | uct-083 | new_topology | 96d21454539a | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | cee79a1eb8ac | screen_failed | S2 -112 % S4 -165 % S6 -60 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 743ae2c3df0d | screen_failed | S2 -3 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 4578fef91957 | screen_failed | S2 -86 % S4 -134 % S6 -44 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | c605ced1a986 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 1699854ad4e0 | screen_failed | S2 -23 % S4 -34 % S6 -8 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | a8958cc31afe | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | c1280d8ee864 | screen_failed | S2 -137 % S4 -240 % S6 -75 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | fcb8eabb4f72 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 3e62b8c5c7c5 | screen_failed | S2 -167 % S6 -95 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 88190e91cba8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 315239a93748 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | d7ce62a21391 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | ba0c82252113 | screen_failed | S2 -56 % S4 -82 % S6 -29 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 21749e8c3cd2 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 05b697e53141 | screen_failed | S2 -663456 % S4 -975671 % S6 -195134 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | d7f33a5153a9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 07479613dce4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | cb4d87b76c28 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 3217325f49de | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 48b5a1b46588 | screen_failed | S2 -6 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | c8675e88d4c2 | screen_failed | S2 -158 % S4 -233 % S6 -89 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 195dcaba4b5f | screen_failed | S2 -166 % S4 -244 % S6 -49 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 6277f3c73944 | screen_failed | S2 -663936 % S4 -976376 % S6 -195275 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | f28571c16faf | screen_failed |  | - | - | - | sim_failed |
| 36 | 3 | uct-108 | new_topology | 92e51b02c745 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 80bc807b8c6a | screen_failed | S2 -610004 % S4 -897065 % S6 -179413 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 40d14c4871c4 | screen_failed | S2 -6270 % S4 -9221 % S6 -1844 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 51585bfd61b8 | screen_failed |  | - | - | - | sim_failed |
| 38 | 1 | uct-112 | new_topology | 145ff9c0aba8 | screen_failed | S2 -986 % S4 -1421 % S6 -355 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 585a9e593ee1 | screen_failed | S2 -290632 % S4 -427400 % S6 -92765 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 3d404affb9cc | screen_failed | S2 137 % S4 148 % S6 45 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 115f3778e83b | screen_failed | S2 -856 % S4 -1259 % S6 -252 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 81df25c6452f | screen_failed | S6 -6 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | dac683e342da | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 6323bc44275b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 00777a3f00b6 | screen_failed | S2 -18 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | e77be3676ef8 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 1793ea3abb17 | screen_failed | S2 -114180 % S4 -167911 % S6 -48232 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 370327d0baad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | fc6027e35aa5 | screen_failed | S2 -21 % S4 -30 % S6 -53 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 2b1ef06f7e39 | screen_failed | S2 -31 % S4 -46 % S6 -23 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 01e612f9d03e | screen_failed | S2 -440 % S4 -647 % S6 -253 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 2bee93fa3882 | screen_failed | S2 -6243 % S4 -9176 % S6 -2055 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | b53e45142a4d | screen_failed | S2 -582602 % S4 -856767 % S6 -171353 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 50fe90c237c7 | screen_failed | S2 -162 % S4 -239 % S6 -90 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 10a140317fbf | screen_failed | S2 -1818 % S4 -2674 % S6 -1064 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 2c5825f5987e | screen_failed | S2 -985 % S4 -1448 % S6 -574 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | e0c525002ce9 | screen_failed | S2 -19095 % S4 -28055 % S6 -11232 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 923369fedca7 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | f3c7aaa785db | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 2f870fb70b49 | screen_failed | S2 -336 % S4 -494 % S6 -192 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 8bb908dcad2e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 4860e2c7f7f3 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | f2072c5b6a89 | screen_failed | S2 -137 % S4 -201 % S6 -85 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | f8c999858aed | screen_failed | S2 -498388 % S4 -732930 % S6 -154321 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 258afbeadbc6 | screen_failed | S2 -24 % S4 -35 % S6 -9 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 425e00179edd | screen_failed | S2 -118 % S4 -174 % S6 -110 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | a43062874a3e | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 2cd0d8f4d686 | screen_failed | S2 -28 % S4 -39 % S6 -8 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 83760dbcb878 | screen_failed | S2 -5099 % S4 -7499 % S6 -1508 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 70fe7ad9c980 | screen_failed | S2 -20 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 5a8738301588 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | dde9cf718de7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 864177e19e0f | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 88f73e060e61 | screen_failed | S2 84 % S4 67 % S6 40 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 9c0475f0f4e5 | screen_failed | S2 -5650 % S4 -8309 % S6 -3303 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | d144e6eeca75 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 79e6cb4a11c9 | screen_failed | S2 -262261 % S4 -385678 % S6 -81276 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | a7f7d015b3f0 | screen_failed | S2 -9 % S4 -12 % S6 -2 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 25b735984625 | screen_failed | S2 -241 % S4 -355 % S6 -136 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | c8e62d40d2b5 | screen_failed | S2 -3630 % S4 -5339 % S6 -1068 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 9a1e303c573c | screen_failed | S2 -60770 % S4 -89368 % S6 -28412 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | f0a1ceb34249 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 78571b7b0b3c | evaluated | S2 74 % S4 65 % S6 50 % | c0051 | 0/6 | -1.69 | overvoltage / ripple / underpower |
| 53 | 2 | uct-158 | new_topology | 1d6c17a82941 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 432d84a763a3 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | eb97f51d100a | screen_failed | S2 -624144 % S4 -917858 % S6 -183578 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 456265ece67d | screen_failed | S2 -663148 % S4 -975218 % S6 -195044 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 7cbb893740fb | screen_failed | S2 -200 % S4 -294 % S6 -121 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | d184a87c4223 | screen_failed | S2 -37 % S4 -55 % S6 -17 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | bb6b51191f90 | screen_failed | S2 -1883 % S4 -2770 % S6 -1096 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | e51baa9becae | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 2b6b9b041f57 | screen_failed | S2 -605241 % S4 -890060 % S6 -178012 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | fb9d6dd770ed | screen_failed | S2 -114248 % S4 -168027 % S6 -48265 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 6ce8ce80e65b | screen_failed | S2 -145329 % S4 -213722 % S6 -57958 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 5bddac452c9e | screen_failed | S2 -646346 % S4 -950509 % S6 -190102 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | bd68183d7235 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 5b1435f21ba6 | screen_failed | S2 -578705 % S4 -851036 % S6 -174181 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 7d488f2fafaa | screen_failed | S2 -447375 % S4 -657904 % S6 -131581 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | e721afa81a60 | screen_failed | S2 -659015 % S4 -969140 % S6 -193828 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | f21807c5ce5f | screen_failed | S2 -665348 % S4 -978452 % S6 -195690 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 3ae772765509 | screen_failed | S2 -657957 % S4 -967583 % S6 -193517 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | fe5c29200f8e | screen_failed | S2 -655956 % S4 -964642 % S6 -192931 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 009009574346 | screen_failed | S2 -20 % S4 -30 % S6 -9 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 0d722d283e94 | screen_failed | S2 -496993 % S4 -730875 % S6 -146739 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 55aa635db20f | screen_failed | S2 -192 % S4 -283 % S6 -57 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | e74d946412cd | screen_failed | S2 -15 % S4 -22 % S6 -3 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 79e1fcf2103f | screen_failed | S2 -100016 % S4 -147081 % S6 -29456 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | cfa167f26769 | screen_failed | S2 -144 % S4 -226 % S6 -80 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 51bc61e1d3b4 | screen_failed | S2 -17 % S4 -26 % S6 -5 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 0831ecfeb620 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 1be2dbaa8a51 | screen_failed | S2 -340 % S4 -499 % S6 -194 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | f89e2b25aa7a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 513a2a5b667d | screen_failed | S2 -480602 % S4 -706766 % S6 -141379 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 9a664954e70b | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | da74651c74e4 | screen_failed | S2 -17 % S4 -26 % S6 -5 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 20bafdcad79a | screen_failed | S2 -24 % S4 -35 % S6 -8 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 7a51d51855e4 | screen_failed | S2 -96 % S4 -139 % S6 -52 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | b9810ce963fb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 1532ae0dcbcc | screen_failed | S2 -54 % S4 -80 % S6 -29 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 206fd7634879 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | ee0a57385b59 | screen_failed | S2 -115 % S4 -173 % S6 -65 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | afe4d965877c | screen_failed | S2 -658364 % S4 -968183 % S6 -193637 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 2e75c5892470 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 5bc0538206c0 | screen_failed | S2 -600709 % S4 -883396 % S6 -176679 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | ee91cae4ce94 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 26f9235bc20e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 876d40780428 | screen_failed | S2 5 % S4 0 % S6 1 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | aa2f159fc012 | screen_failed | S2 -19 % S4 -27 % S6 -6 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 9690a51b8ae1 | screen_failed | S2 -663204 % S4 -975300 % S6 -195060 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | 57999042bef0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 6ddb0f76f12f | screen_failed | S2 -5577 % S4 -8199 % S6 -1733 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 6b99c6c996c8 | screen_failed | S2 -9 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 9048089004bc | screen_failed | S2 -535512 % S4 -787527 % S6 -157504 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | f0fc4e15bd30 | screen_failed | S2 -520698 % S4 -765731 % S6 -161206 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 35514c68018b | screen_failed | S2 -0 % S4 -0 % S6 -4 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 33e34f1fda6c | screen_failed | S2 -649823 % S4 -955622 % S6 -191124 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 883e7b46c31c | screen_failed | S2 -609905 % S4 -896919 % S6 -179384 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 53162607b29b | screen_failed | S2 -9919 % S4 -14587 % S6 -5829 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | d3607b87539d | screen_failed |  | - | - | - | sim_failed |
| 72 | 1 | uct-214 | new_topology | da2408127412 | screen_failed | S2 -9 % S4 -13 % S6 -2 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 73727506eda1 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | fa3696e79511 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | fbd3c911eeca | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 5cb18d8b0d09 | screen_failed | S2 -4971 % S4 -7310 % S6 -1462 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | adb8eb591676 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | de1c47e6f6cb | screen_failed | S2 -547763 % S4 -805534 % S6 -161107 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 4e7d173ae371 | screen_failed | S2 -451 % S4 -663 % S6 -260 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | f47d2cee50e7 | screen_failed | S2 -119344 % S4 -175506 % S6 -50989 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | cd6111a1b663 | screen_failed | S2 -140 % S4 -206 % S6 -76 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 65d890ee7364 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 9fcdd6376b48 | screen_failed | S2 -534775 % S4 -786450 % S6 -165559 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | d9c9bde5ad15 | screen_failed | S2 -18 % S4 -28 % S6 -5 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-063 | 48 | 2.33 | 7.27 | c0034 | 0/6 |

52 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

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
| S1 | 50 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 94 % |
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
| wall time | 3361 s |
| model calls | 76 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20954 s |
| simulation wall time | 3359 s |
| screening simulations | 2688 |
| screening wall time | 2874 s |
| value sizing wall time | 294 s |
| designs proposed / invalid / duplicate | 226 / 0 / 0 |
| structures / passed the screen | 226 / 3 |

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
