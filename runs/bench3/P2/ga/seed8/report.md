# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/ga/seed8`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -936305 % S4 -4400634 % S6 -2059872 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 28f010b64735 | screen_failed | S2 -13 % S4 -60 % S6 -29 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | c9654044ecba | screen_failed | S2 -889793 % S4 -4182027 % S6 -1976968 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | cc1cb042405f | screen_failed | S2 -10 % S4 -40 % S6 -55 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | a8bf84bd355a | screen_failed | S2 -94986 % S4 -446432 % S6 -215855 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | 9002e77b3583 | screen_failed | S2 -16 % S4 -77 % S6 -36 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 7e2e26488c7e | screen_failed | S2 -886837 % S4 -4168134 % S6 -1951041 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 25b79cbdd44c | screen_failed | S2 -200558 % S4 -942622 % S6 -429802 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 5f872fa62620 | screen_failed | S2 -777284 % S4 -3653213 % S6 -1727145 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 0970af61af98 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 2f89cd032a7f | screen_failed | S2 -49 % S4 -229 % S6 -118 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | f819f753dbeb | screen_failed | S2 -428750 % S4 -2015125 % S6 -943252 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 7911262f531a | screen_failed | S2 -45 % S4 -223 % S6 -110 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 15ecf10c4043 | screen_failed | S2 -16 % S4 -77 % S6 -36 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | e56b172126e6 | screen_failed | S2 -14 % S4 -71 % S6 -36 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 668cf7c25d0e | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 8cfe9e78a29c | screen_failed | S2 -59 % S4 -278 % S6 -131 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | ffd9eb91cf52 | screen_failed | S2 -597356 % S4 -2807571 % S6 -1343212 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 3706482f6848 | screen_failed | S2 -22 % S4 -93 % S6 -51 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 679b807d3935 | screen_failed | S2 -5 % S4 -38 % S6 -13 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 856030585ba2 | screen_failed | S2 -16 % S4 -81 % S6 -43 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 9b5f7a5bc1e3 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 592d28cb6309 | screen_failed | S2 -133 % S4 -627 % S6 -298 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 62295aae840c | screen_failed | S2 -407 % S4 -1915 % S6 -899 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 8ed418d38328 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | f77edc080c7c | screen_failed | S2 -370 % S4 -1737 % S6 -825 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 0005a6a018a0 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 67b87b95eedf | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 1acd02d8f3d5 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 4e920ad6bd4b | screen_failed | S2 -12 % S4 -58 % S6 -27 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 94917004e271 | screen_failed | S2 -7 % S4 -31 % S6 -42 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 5ba40ab03995 | screen_failed | S2 -12 % S4 -56 % S6 -26 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | dda670b33d7f | screen_failed | S2 -67 % S4 -317 % S6 -152 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | aeff083d236a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | cd9680be3787 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | f0d15fdc5592 | screen_failed | S2 -41 % S4 -193 % S6 -91 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 8817b2508e26 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | b5859793adbb | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 7ce06b34872e | screen_failed | S2 -431 % S4 -2024 % S6 -995 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 3dc02bb067f9 | screen_failed | S2 -103 % S4 -486 % S6 -228 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 4b306bd41450 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 850f958449a7 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | c15e4124fded | screen_failed | S2 -4007 % S4 -18831 % S6 -8816 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 53d5fe6dd754 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 4180e783afce | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | a0d125c1e063 | screen_failed | S2 -8246 % S4 -38756 % S6 -18141 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | f78f56b07b06 | screen_failed | S2 -7914 % S4 -37194 % S6 -17411 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | e3f67a6bd4b2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 052bddbdda09 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | c35e2d56fc27 | screen_failed | S2 -814530 % S4 -3828291 % S6 -1815010 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | d13c082949b0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | a2ab83bcfc4e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 4fdd7aee8f48 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | bd4bcb0b823a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 050b58da57df | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | fe17f2902dfd | screen_failed | S2 -1202 % S4 -5650 % S6 -2645 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | f5078b2bfd5f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 7a340020acfd | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 73aee369670e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 737605b8ad3f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | c7829917df68 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 2cab90a1e809 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | b32de7a8199a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 6044ab38a295 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | dd6256ffb867 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 4d8b31ca245f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | f7466b011194 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 0653660e2fa0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | e3bee8a09cf4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 884e3f1fbaf8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 65d0e8517534 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | faa08ce04c1d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | c866109bd7c5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 0e32ba5fbee4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | aeab796df5ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 5817b8ce4fa8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 31d0a433e33e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 15fd88c783e7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 601e48c075ce | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 3cd4ad5204c9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | c07b7607e2ab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | d3a5d26a3915 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 51dba3f9ed43 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | df9055f3d3b2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | fde8de362590 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | e3d236a1ac30 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 2ac9c000776e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 40d88ea803b1 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | c7113113c75b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 191e521a53a3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 9f2958af1373 | screen_failed | S2 -122 % S4 -571 % S6 -267 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 1ae900880ad5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 679673b5a9f4 | screen_failed | S2 -924624 % S4 -4345733 % S6 -2034173 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 13904b54a7b9 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | fed224be6956 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | c7c5a563eac4 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 7e3f72f2d208 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 39458ac7b585 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | b5c0ec76ab26 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 4b6ab0b8f521 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | e1fa2df08b20 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | e461f954a8b5 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | a512e7d587eb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 941efdc46c16 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 84022a92a878 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | b33311ceabdb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 206ff422aabc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 77629829274a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | b77075a65d7f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | d748a2aceed0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | d8e27b8a2de1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 175e24c5c234 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | f5c08e51c247 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 2daa8c0a0a1e | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 1a9ee75dc137 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 2b9ad1d9d0b9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 409cea3429b1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 1a2e193c0620 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 48d2678e3233 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 171491c727f3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 46ebb3da78c5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 73f3a0b138a7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 0ae586152801 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | c08c074c5af1 | screen_failed | S2 -977848 % S4 -4595883 % S6 -2151265 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 2a7cb54c3a54 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 9b1ceb3c4d67 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 18a27b4e613b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | dc1c3f9c73ce | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | aa5baa762751 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | b036b94f1cce | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 02a48be8cc33 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 9fa2428b0c3f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 9fb99d4aaa70 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 9c3b6a885dc1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | cf97199ee64a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 3dbb992d88e6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 21ffc2d14f28 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | e1eed45c4797 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | a4d26bc6a3ef | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | c659d6cf388f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | b7e24c15058c | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | d417dd3a04c0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | df51a1f4c35e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 074d4bd4673d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | b357a5b350f1 | screen_failed | S2 -32 % S4 -149 % S6 -70 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 7110208f60f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 0ab946738d64 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | da5c4050d6f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 0f3a2a3c550d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 177b479089cc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | f13b40394638 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | f6f9fe6f818c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | b5032ba669dd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 428d6d156480 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | b515570a5636 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 7ffb3e5a83e6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 5624ce5d6f2f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 9434f7f61d25 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | e09f6f22acb1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 83b98ccc694f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | ee2588ec35e5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 87269159a82f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | bb764aa00178 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | d99029add9ec | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | efeb1d43f80a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | 2c372a769653 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 2e446bdbb5b2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 559fd11aa247 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 18b8c5f63a4b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 551a339499bd | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | af21e548af7d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | d81793ba2d8a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 45c4eca4724c | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | c48c3ea10fc7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | cd4ef5529966 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 7b78050970ac | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | 6d448646c0c4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | e531b41abd69 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | fa0aa21ccd9a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | 4544db4cce24 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | e5edf37bb321 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | 928939ec38c8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 75dd68992a77 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | f6a1f28237a3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | 034381e25541 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 57de880da1b0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | eb13c604c1fc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | b683f11a52b2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | 1ab2292fe384 | screen_failed | S2 -1906 % S4 -8957 % S6 -4193 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 83cf5ff6c03b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | 2138dea65efb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | 6f608d59a06c | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 30545dee58f3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | d43b038e5f29 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | 9071498e09ba | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | 84c2b9014ea3 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | 9e9cb4410fb7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | 3c78045c22d6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | 914d9ef333f5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | c11c6117335d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | a6d61d30cbb1 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | cd70e50fc044 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | 1458aa56c00f | screen_failed | S2 -486383 % S4 -2286000 % S6 -1081074 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | e9ee1465e931 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | 0099084b0746 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | 8007b70f2276 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | 49336e116c62 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | f8b1fcf78ab6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | 601a34da5c3a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | 34afc9fef727 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | cdd8276fdc16 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | 88f39e6eb341 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | 90568c209209 | screen_failed | S2 -2910 % S4 -13676 % S6 -6488 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | 2491a81cac5b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | 53503f10bf36 | screen_failed | S2 -671330 % S4 -3155249 % S6 -1508582 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | a939014153ab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 3203724109e2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | cf08fa39719b | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | 26e32136d0fa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | cd042b82acb8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | 0e3c5d461743 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | 5e4918cc3387 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | 062aa9b7ad42 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | 2e2d1888e488 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | 0d58343afc72 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | 9489f9b71bae | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | 8c5f5f6904b1 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | 002e8ec79e3b | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | b448d0edb82a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | cc1378fcfd4b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | e8e6f2ae2b04 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | 1059000d6699 | screen_failed | S2 -898569 % S4 -4223276 % S6 -1997334 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | 7ea7c8aad61d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | 7a7f170afa0a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | 3662db5f99de | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | 7454720e6132 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 957624f7052b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | 8469cabcc4aa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | 57435c82d8b4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | 0e3a3361ce3c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | ede9d1b8102a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | 44663708298b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | 78ceda2c51cc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | 34f6c4ac03e6 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | 0b4ef6c259bb | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | 429122bb48b5 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | ff90820ea80d | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | 209448704429 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | 1169011c2bcf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 84 | 1 | ga-250 | new_topology | 24ed534be89b | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

1 designs evaluated on the search conditions, 0 distinct structures (excluding the reference).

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
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |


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
| search | S1 | vout_min | 3.33 | >= 4.5 | -0.26 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S1 | settled | 0.0603 | <= 0.02 | -2.02 |
| search | S2 | vout_min | 3.18 | >= 4.5 | -0.29 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | settled | 0.0507 | <= 0.02 | -1.54 |
| search | S3 | vout_max | 7.13 | <= 5.5 | -0.30 |
| search | S3 | ripple | 0.11 | <= 0.05 | -1.20 |
| search | S3 | settled | 0.139 | <= 0.02 | -5.96 |
| search | S4 | vout_min | 2.21 | >= 4.5 | -0.51 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0424 | <= 0.02 | -1.12 |
| search | S5 | vout_min | 3.4 | >= 4.5 | -0.24 |
| search | S5 | ripple | 0.0833 | <= 0.05 | -0.67 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | settled | 0.0993 | <= 0.02 | -3.97 |
| search | S6 | vout_min | 2.81 | >= 4.5 | -0.37 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | settled | 0.032 | <= 0.02 | -0.60 |
| heldout | H1 | vout_min | 2.49 | >= 4.5 | -0.45 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.0467 | <= 0.02 | -1.33 |
| heldout | H2 | vout_min | 3.78 | >= 4.5 | -0.16 |
| heldout | H2 | ripple | 0.0514 | <= 0.05 | -0.03 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | settled | 0.0622 | <= 0.02 | -2.11 |
| heldout | H3 | vout_max | 8.22 | <= 5.5 | -0.49 |
| heldout | H3 | ripple | 0.128 | <= 0.05 | -1.55 |
| heldout | H3 | settled | 0.162 | <= 0.02 | -7.12 |
| heldout | H4 | vout_min | 2.71 | >= 4.5 | -0.40 |
| heldout | H4 | ripple | 0.0506 | <= 0.05 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0465 | <= 0.02 | -1.33 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1804 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 10991 s |
| simulation wall time | 1802 s |
| screening simulations | 3003 |
| screening wall time | 1649 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 250 / 0 / 0 |
| structures / passed the screen | 250 / 0 |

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
