# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/uct/seed2`. Stop reason: **time_budget**. Selected design: **c0027** (uct-043).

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
| 13 | 3 | uct-039 | new_topology | ce0bd1436a1a | evaluated | S2 73 % S4 161 % S6 145 % | c0001 | 0/6 | -7.01 | underpower / overvoltage / ripple |
| 14 | 1 | uct-040 | new_topology | f8583a6b8dc4 | screen_failed | S2 -12264 % S4 -81799 % S6 -36360 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 66833f10b20b | screen_failed | S2 -137621 % S4 -917470 % S6 -302765 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | cc4653dc6739 | screen_failed | S2 -65446 % S4 -436305 % S6 -160899 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | d4be4a0017c7 | evaluated | S2 71 % S4 151 % S6 137 % | c0018 | 0/6 | 6.67 | underpower / overvoltage / ripple |
| 15 | 2 | uct-044 | new_topology | 0a8a192ed020 | screen_failed | S2 -32 % S4 -225 % S6 -77 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 1022f43891d7 | screen_failed | S2 -7 % S4 -44 % S6 -15 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | d271af67a4c4 | screen_failed | S2 -30 % S4 -334 % S6 -78 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | bfd6aee1aea6 | screen_failed | S2 -12118 % S4 -80784 % S6 -35863 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 75ea4c4b3374 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | a5e024d27347 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | b60b8b9eb403 | screen_failed | S2 -27 % S4 -135 % S6 -55 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 8455442b1654 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 60b2b49ee5be | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | d0e0541d9be9 | screen_failed | S2 -6356 % S4 -42376 % S6 -13984 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | c62ceb94160a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 74f57383bd1d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 91abd54897d6 | screen_failed | S2 -16 % S4 -108 % S6 -36 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 0478929281f9 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 1a6bca2ba8ad | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 775e4e5b0389 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 21b8430c17c9 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 1a75b5a572d0 | screen_failed | S2 -123 % S4 -717 % S6 -264 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 8a0d16c83db8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | e1fde1a6493f | screen_failed | S2 -27 % S4 -180 % S6 -61 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 0ed7b3428814 | screen_failed | S2 -287 % S4 -1916 % S6 -665 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | d1184506b59f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | cccc8808e648 | screen_failed | S2 -48070 % S4 -320466 % S6 -118526 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 30916bcc2437 | screen_failed | S2 -61472 % S4 -409814 % S6 -141787 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 8c18f86f9a73 | screen_failed |  | - | - | - | sim_failed |
| 23 | 3 | uct-069 | new_topology | 2c5d7f8554af | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | ac0064f1cc7e | screen_failed |  | - | - | - | sim_failed |
| 24 | 2 | uct-071 | new_topology | 2991e145a6c6 | screen_failed |  | - | - | - | sim_failed |
| 24 | 3 | uct-072 | new_topology | 47677c187df2 | screen_failed | S2 -146462 % S4 -976411 % S6 -322216 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 439ddaf70375 | screen_failed | S2 -15 % S4 -98 % S6 -32 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 6d5e994c97ac | screen_failed | S2 -8 % S4 -52 % S6 -51 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 6402ca4468ef | screen_failed | S2 -43952 % S4 -293017 % S6 -96694 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 4670593b9296 | screen_failed | S4 -1964 % S6 -648 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 29f05afb8583 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 4eda88304302 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 30444eaf15cd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | c7f0ce4d8a1c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 6422875ad4a4 | screen_failed | S2 -445 % S4 -2873 % S6 -3506 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 6209c17aa148 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 9b73576dd7c2 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | fe367f8e2554 | screen_failed | S2 -11985 % S4 -79898 % S6 -26366 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | af48544e6b08 | screen_failed | S2 -51961 % S4 -346408 % S6 -117864 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 03039029cc23 | screen_failed | S2 -62175 % S4 -414498 % S6 -136784 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 3e4a029ff973 | screen_failed | S2 -0 % S4 -2 % S6 -13 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 0346dec99e48 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | c2e334d79cc8 | screen_failed | S2 -142039 % S4 -946927 % S6 -312486 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 5bb501779993 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | f34b65e81d80 | screen_failed | S2 -25186 % S4 -167904 % S6 -69067 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | e5afd4f90e83 | screen_failed |  | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 0ebc1232cd4e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | c8135b4e280c | screen_failed | S2 -18 % S4 -122 % S6 -53 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 28a670fa7cdb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 82eb34192910 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 9578a03187f0 | screen_failed | S2 -19 % S4 -126 % S6 -41 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 61c7cb39be28 | screen_failed | S2 40 % S4 136 % S6 70 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 69b8ef230294 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 63ea5fa8d3d7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 23563064ea79 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | d511adc7eb8e | screen_failed | S2 -74 % S4 -495 % S6 -171 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 301f5ab5b2a2 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 54273bd1112a | screen_failed | S2 -16 % S4 -110 % S6 -36 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 725a769ab77b | screen_failed | S2 -65710 % S4 -438068 % S6 -151540 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | a30c2dbfd8c7 | screen_failed | S2 -2 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 1d96603a8624 | screen_failed | S2 -127560 % S4 -850398 % S6 -280631 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 9ed1b18a4093 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 84fdacfefa39 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | de7cc5cbd3f6 | screen_failed | S2 -27193 % S4 -181276 % S6 -59825 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 06374e41b271 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | b9dc405729db | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 292e50bf6bff | screen_failed | S2 -1 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | b43eb83785d2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 61596d566655 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | e5231f35f5c8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | fb0246ed0b4f | screen_failed | S2 -39 % S4 -260 % S6 -85 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 26e1de248c6c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 7e5b1d91a355 | screen_failed | S2 21 % S4 14 % S6 119 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | ce5c2456e15d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | f4e2917c0259 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 1bc959ba5d44 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | e69553b94eee | screen_failed | S2 -1 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 838bcd9bcdde | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | b5d9abca2bba | screen_failed |  | - | - | - | sim_failed |
| 42 | 3 | uct-126 | new_topology | 8ffd86d259d7 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 4ddf6344ca39 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 89c1eb89e9d8 | screen_failed | S2 -107638 % S4 -717586 % S6 -236809 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 0951ba4d2737 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | d13f6133ecb1 | screen_failed | S2 -125085 % S4 -833899 % S6 -275187 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | a38c49918d39 | screen_failed | S2 -45 % S4 -176 % S6 -91 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | e11917b70ee7 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | a351145ef65b | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 801f99cdaee5 | screen_failed | S2 -72 % S4 -148 % S6 -146 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 2ae73aa357a7 | screen_failed |  | - | - | - | sim_failed |
| 46 | 1 | uct-136 | new_topology | da8d441f9863 | screen_failed | S2 -115611 % S4 -770741 % S6 -254345 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | df7fe5a7d1da | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | d61de305e27e | screen_failed | S2 -146292 % S4 -975280 % S6 -321843 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 5f41701ccc6c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | c1cd6873aa96 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 20c84f412e77 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | b7bbfb3d7b95 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | f3a492b40f4a | screen_failed | S2 -0 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | de56ab21321e | screen_failed | S2 -89916 % S4 -599439 % S6 -207213 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 6c4c3cf42d39 | screen_failed | S2 -61 % S4 -406 % S6 -147 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 473360a20f73 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 031d0abad125 | screen_failed | S2 -139949 % S4 -932995 % S6 -307888 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | f004ff9b7ed7 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 8848acd0516e | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 35f04e841d79 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 2b155bc1eb97 | screen_failed | S2 -8 % S4 -56 % S6 -19 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 152c60184aec | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | a3a11599b490 | screen_failed | S2 -137430 % S4 -916199 % S6 -302347 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | c0fad204489e | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 3f5ab10107a4 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | f1985d45974f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 5b9cface1e24 | screen_failed | S2 -26 % S4 -176 % S6 -59 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 53bfe9b6c2c4 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 55de3606e887 | screen_failed | S2 -43186 % S4 -287906 % S6 -95009 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | d6c7bfb472f3 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 093fe2a7289d | screen_failed | S2 -12270 % S4 -81799 % S6 -36372 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 348e19a873ba | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 0f8191653d9e | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 5411181e3cb9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | c978443f871a | screen_failed | S2 -74 % S4 -494 % S6 -163 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 77fdeed083de | screen_failed | S2 -65446 % S4 -436305 % S6 -160900 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 8ce43c0e7075 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | dfc42e28580c | screen_failed | S2 -2 % S4 -12 % S6 -17 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | caa0e63b3461 | screen_failed | S2 -7 % S4 -43 % S6 -15 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 082c3d997bc4 | screen_failed | S4 -28 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 68f021eb6c05 | screen_failed | S2 -146508 % S4 -976722 % S6 -322318 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 3e1b7aa5a92b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 041b6415547a | screen_failed | S2 -94118 % S4 -627454 % S6 -213298 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 42161075e7e5 | screen_failed | S2 -319 % S4 -2128 % S6 -754 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 931be4d737b4 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | ff9632df101e | screen_failed | S2 -106 % S4 -709 % S6 -234 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | cb5b23c230e1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | e3b1b600c58f | screen_failed | S2 -10 % S4 -65 % S6 -21 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 91f3708e7e1d | screen_failed | S2 -67 % S4 -445 % S6 -147 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 58175ce7ec02 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | b1d51b4490c2 | screen_failed | S2 -123152 % S4 -821010 % S6 -270934 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 381e5cefe87d | screen_failed | S2 -4 % S4 -32 % S6 -9 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | f30005b3db8f | screen_failed | S2 -14 % S4 -94 % S6 -31 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | b29f51157985 | screen_failed | S2 -154 % S4 -873 % S6 -361 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 8a6465c63b8d | screen_failed | S2 -139 % S4 -928 % S6 -306 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 7f0aba2d8f9d | screen_failed | S2 -14945 % S4 -99634 % S6 -32879 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | b230565cdbc7 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 82ab96c8756c | screen_failed | S2 -206 % S4 -1365 % S6 -453 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 12ff12c6fd56 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 45ad6e679a1e | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 271e357cae2c | screen_failed | S2 -65310 % S4 -435400 % S6 -143825 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | bd0f68518548 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | c84da6b3ead4 | screen_failed | S2 -1589 % S4 -10596 % S6 -3621 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 9bfe88116ded | screen_failed | S2 -12236 % S4 -81570 % S6 -27936 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 2a0390e7555b | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 87d7ebd12076 | screen_failed | S2 -10 % S4 -68 % S6 -22 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | dea5f764bf71 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | ff724ee4eb60 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | b6a06c3545c8 | screen_failed | S2 -1 % S4 -25 % S6 -1 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-039 | 48 | -7.01 | 7.89 | c0096 | 0/6 |
| c0018 | uct-043 | 48 | 6.67 | 9.00 | c0027 | 0/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0027**: uct-043 (origin size, topology d4be4a0017c7)

```
D1 D pzp out DZ33
S1 S pzn pzp ctrl=G1
C1 C out pzp 4.03e-10
D2 D pzp out DSI
D3 D 0 pzn DSCH
G1 SYNC ton=2.42e-07s phase=0.16 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.13 | 3.47 | 3.65e+03 | 0.00286 | 9.83 | 15.9 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 0.855 | 2.81 | 2.89e+03 | 0.00298 | 13 | 25 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 3.07 | 8.88 | 1.01e+04 | 0.0022 | 11.1 | 15.8 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 0.618 | 2.26 | 2.81e+03 | 0.0037 | 1.52 | 2.69 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.14 | 3.55 | 3.81e+03 | 0.00356 | 7.33 | 11.9 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1 | 3.04 | 3.39e+03 | 0.00302 | 7.78 | 11.9 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.759 | 2.47 | 2.72e+03 | 0.00343 | 3.55 | 6.02 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.22 | 3.79 | 3.92e+03 | 0.00225 | 17.1 | 28.8 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 3.25 | 10.9 | 1.53e+04 | 0.00214 | 3.99 | 8.64 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 0.998 | 3.22 | 3.6e+03 | 0.00279 | 13.8 | 22.9 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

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
| search | S1 | vout_min | 1.13 | >= 1.8 | -0.37 |
| search | S1 | ripple | 3.65 | <= 0.02 | -181.34 |
| search | S2 | vout_min | 0.855 | >= 1.8 | -0.53 |
| search | S2 | ripple | 2.89 | <= 0.02 | -143.35 |
| search | S3 | vout_max | 8.88 | <= 3.6 | -1.47 |
| search | S3 | ripple | 10.1 | <= 0.02 | -505.82 |
| search | S4 | vout_min | 0.618 | >= 1.8 | -0.66 |
| search | S4 | ripple | 2.81 | <= 0.02 | -139.53 |
| search | S5 | vout_min | 1.14 | >= 1.8 | -0.37 |
| search | S5 | ripple | 3.81 | <= 0.02 | -189.30 |
| search | S6 | vout_min | 1 | >= 1.8 | -0.44 |
| search | S6 | ripple | 3.39 | <= 0.02 | -168.74 |
| heldout | H1 | vout_min | 0.759 | >= 1.8 | -0.58 |
| heldout | H1 | ripple | 2.72 | <= 0.02 | -135.17 |
| heldout | H2 | vout_min | 1.22 | >= 1.8 | -0.32 |
| heldout | H2 | vout_max | 3.79 | <= 3.6 | -0.05 |
| heldout | H2 | ripple | 3.92 | <= 0.02 | -194.76 |
| heldout | H3 | vout_max | 10.9 | <= 3.6 | -2.03 |
| heldout | H3 | ripple | 15.3 | <= 0.02 | -763.30 |
| heldout | H4 | vout_min | 0.998 | >= 1.8 | -0.45 |
| heldout | H4 | ripple | 3.6 | <= 0.02 | -178.76 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3760 s |
| model calls | 67 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3144 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21950 s |
| simulation wall time | 3757 s |
| screening simulations | 2382 |
| screening wall time | 2943 s |
| value sizing wall time | 630 s |
| designs proposed / invalid / duplicate | 199 / 0 / 0 |
| structures / passed the screen | 199 / 2 |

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
