# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/ga/seed5`. Stop reason: **sim_budget**. Selected design: **c0088** (ga-177).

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
| 1 | 1 | ga-001 | new_topology | 34fcd91db293 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | ga-003 | new_topology | 98d67c240a14 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 2c54a66aa7a1 | screen_failed | S2 -146377 % S4 -975844 % S6 -322029 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 78e2ca178685 | screen_failed | S2 -5 % S4 -34 % S6 -11 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | 7148b414314b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 824325c3b451 | screen_failed | S2 -91064 % S4 -607092 % S6 -209411 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 7d27ea8a639e | screen_failed | S2 -17629 % S4 -117476 % S6 -43156 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e85a777185e8 | screen_failed | S2 -123370 % S4 -822419 % S6 -271419 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 5e40adcc20e7 | screen_failed | S2 -611 % S4 -4076 % S6 -1346 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 40c719b638d7 | screen_failed | S2 -143085 % S4 -953903 % S6 -314788 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | b295e6407191 | screen_failed | S2 -496 % S4 -3305 % S6 -1123 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 6c3fe2695275 | screen_failed | S2 -44163 % S4 -294422 % S6 -97169 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 0167a5954e88 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 296d05e330ca | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 01aa434ca593 | screen_failed | S2 -269 % S4 -1793 % S6 -609 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | a0b80014277d | screen_failed | S2 -37377 % S4 -249181 % S6 -82230 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 8e56cf5f3d6b | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | acee4eed20df | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 0d6ba9117c3e | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | d1ad76a080c5 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 41621f1a32c0 | screen_failed | S2 -26 % S4 -175 % S6 -70 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | f7ce9a961e21 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 86e50fd74267 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | cc780d491d9e | screen_failed | S2 -0 % S4 -2 % S6 -13 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 3c542644df56 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | a61b8ab6ad22 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | f715bae67025 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | d3718083aa93 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | d41cea8de6e4 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | dfe081f44b7f | screen_failed | S2 2 % S4 4 % S6 6 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 5862ffec1c86 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 146916b85f3b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | b786734066c2 | screen_failed | S2 -71234 % S4 -474894 % S6 -156715 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 40a0faa2fbd5 | screen_failed | S2 3 % S4 11 % S6 6 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | affb6e2df0a8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | e10e2fe118ea | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 02c40c0e5711 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 46bf88b91bfc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | c3b795794b7b | screen_failed | S2 -1 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 3429f5eaa723 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | c429e0bdc56b | screen_failed | S2 0 % S4 1 % S6 2 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 5d16e050a551 | screen_failed | S2 -108124 % S4 -720829 % S6 -237874 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 417ab98de951 | screen_failed | S2 -146129 % S4 -974190 % S6 -321483 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 53de27eaeeae | screen_failed | S2 0 % S4 2 % S6 3 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 93f1cd8c6732 | screen_failed | S2 3 % S4 12 % S6 6 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | e64f4bb5eda1 | screen_failed | S2 3 % S4 12 % S6 6 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 5e347612e6b8 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 34ebcc998a8f | screen_failed |  | - | - | - | sim_failed |
| 17 | 2 | ga-050 | new_topology | 089b9b0d2793 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | fab1b7e063ae | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | a59299f7d91a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 7816fddc15bc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 05a9150379bf | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | c8036366f935 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | b1dbf1879d3a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 6fd1996a74ae | screen_failed | S2 4 % S4 27 % S6 10 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 9157f3810a84 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 29a8cc7901d2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 9bf706924af7 | screen_failed | S2 2 % S4 8 % S6 4 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | af7e3aa224cd | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 6505c3461ac0 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | af90c64f58d6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 3697c484e19e | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | db1ed3da2bcc | screen_failed | S2 3 % S4 16 % S6 6 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | cb1856994213 | screen_failed | S2 1 % S4 5 % S6 3 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | d379ab446e9f | screen_failed | S2 0 % S4 1 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 6e5d815b1f85 | screen_failed | S2 13 % S4 51 % S6 24 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | fbbb8294ce24 | screen_failed | S2 3 % S4 12 % S6 7 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 53857bdf51b4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 603449952ba1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | afb1070de457 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 1735c59a87e5 | screen_failed | S2 2 % S4 8 % S6 4 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 6a90a81c9191 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | aeb70c9e55c9 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 0ea9b7038bac | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 039ad3b2a106 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | a5db207a0486 | screen_failed | S2 -3 % S4 -24 % S6 -3 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | a0152e181160 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 0c07b207deea | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 04cc58354ba7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | cba00c113ec3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 987cbe2011ee | screen_failed |  | - | - | - | sim_failed |
| 28 | 3 | ga-084 | new_topology | aa1a1f972118 | screen_failed | S2 3 % S4 11 % S6 7 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 1507768fdf47 | screen_failed | S2 3 % S4 20 % S6 7 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 00691586115e | screen_failed | S2 3 % S4 12 % S6 6 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 72ad3c6b24d6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 500c9dfacd3f | screen_failed | S2 -1 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | ed36c119b9b4 | screen_failed | S2 1 % S4 3 % S6 7 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 557b472c2d39 | screen_failed | S2 8 % S4 29 % S6 14 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 490c1745869c | screen_failed | S2 3 % S4 12 % S6 7 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 52902179b859 | screen_failed | S2 3 % S4 11 % S6 6 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | b4aa65493e57 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | cdaa9121351c | screen_failed | S2 6 % S4 24 % S6 11 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 1ca3979f1693 | screen_failed | S2 1 % S4 3 % S6 6 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | d09ec5d9be5c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | ab65af5ed826 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | f762df796649 | screen_failed | S2 3 % S4 0 % S6 4 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | bf808fe806a7 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | f4c1811f7a63 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | faac77a5102c | screen_failed | S2 -15 % S4 -108 % S6 -33 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 0fa3cedecb88 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 3f90a43a9e09 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | f3676adf7115 | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 1c23c3961b94 | screen_failed | S2 3 % S4 12 % S6 6 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 744598423f29 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 2b6d05416b67 | screen_failed | S2 -7 % S4 -41 % S6 -17 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 8afa4b56f098 | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 44f6585cc42b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 552e2ad4adbd | screen_failed | S2 14 % S4 54 % S6 25 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 5f4248f7a37d | screen_failed | S2 11 % S4 43 % S6 22 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 0f5c8df46b46 | screen_failed | S2 14 % S4 55 % S6 26 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 5a4ffafe1ffa | screen_failed | S2 6 % S4 38 % S6 14 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 5b1c8c5cc45e | screen_failed | S2 11 % S4 44 % S6 21 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 72dc66d67474 | screen_failed | S2 16 % S4 60 % S6 32 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 5ac8b68c0dbc | screen_failed | S2 4 % S4 12 % S6 6 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | d74903af7035 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 8b78f12657e6 | screen_failed | S2 -3 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 1f0b51d765e3 | screen_failed | S2 -3 % S4 -12 % S6 -5 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | c97e57bf8a84 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 98d8c06dc257 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 02eafb634566 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 907d894e10b0 | screen_failed | S2 3 % S4 6 % S6 4 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 77f9e2b06f56 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | bb79c47fd7cd | screen_failed | S2 6 % S4 21 % S6 8 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 36fa0be58e76 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 009467500a50 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 0d9c0196ccc0 | screen_failed | S2 10 % S4 38 % S6 18 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 983768d2a400 | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 6db8d3ad47c7 | screen_failed | S2 6 % S4 25 % S6 11 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 996660f8dce8 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 57f9f24ccf70 | screen_failed | S2 4 % S4 14 % S6 7 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 05075630e0ad | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | b2f78d9325b7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | cf7c5309c51c | screen_failed | S2 11 % S4 43 % S6 20 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 1696eaae57df | screen_failed | S2 1 % S4 -0 % S6 1 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | bc2e59afca2f | screen_failed | S2 6 % S4 35 % S6 13 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 4f3e77d562b3 | screen_failed | S2 2 % S4 10 % S6 5 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | c6d9f6ab5f34 | evaluated | S2 89 % S4 243 % S6 175 % | c0001 | 0/6 | 9.06 | underpower / overvoltage / ripple |
| 47 | 2 | ga-140 | new_topology | 11531a197d25 | screen_failed | S2 12 % S4 45 % S6 15 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 5eb07f3d2db6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 7c9f3fd1fba8 | screen_failed | S2 -1 % S4 -17 % S6 -4 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 0ccc916d8b79 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 8a6d2e69ea4d | screen_failed | S2 5 % S4 20 % S6 9 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 42c9e0cdb635 | screen_failed | S2 2 % S4 -3 % S6 2 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | a252dfebba1f | screen_failed | S2 6 % S4 24 % S6 11 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | d3afbab79342 | screen_failed | S2 -3 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 8ba1aa0d327a | screen_failed | S2 9 % S4 36 % S6 16 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 8628e0943d01 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 79034354d9ba | screen_failed | S2 7 % S4 29 % S6 13 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 7b08f82c5eb6 | screen_failed | S2 1 % S4 -1 % S6 4 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | be90d9565aff | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 364a71c77f63 | screen_failed | S2 -98 % S4 -654 % S6 -237 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 960c0ccf6c34 | screen_failed | S2 14 % S4 55 % S6 26 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | fa17182391f9 | screen_failed | S2 9 % S4 31 % S6 17 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | a115230e567d | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 25c939a11f9d | screen_failed | S2 7 % S4 28 % S6 13 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | c8a4808db051 | screen_failed | S2 -4 % S4 -15 % S6 -7 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 1a12ada277ad | screen_failed | S2 1 % S4 4 % S6 6 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | d1f3389b6914 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 605abfa43f74 | screen_failed | S2 7 % S4 29 % S6 13 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 25b522697301 | screen_failed | S2 1 % S4 -0 % S6 1 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 4c16d38dbe73 | screen_failed | S2 11 % S4 42 % S6 20 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 8e009e1b55de | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | a52c7de0e3d8 | screen_failed | S2 15 % S4 59 % S6 28 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | cde1af9c7dbc | screen_failed | S2 1 % S4 6 % S6 2 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | b7c053868db5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 9aa30edfa40d | screen_failed | S2 6 % S4 24 % S6 11 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 880ec40b28d2 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 24fc4dbec629 | screen_failed | S2 10 % S4 38 % S6 18 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | b589728542e5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 377ba8e8d0db | screen_failed | S2 14 % S4 54 % S6 25 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 46c1d0ab3ffb | screen_failed | S2 14 % S4 53 % S6 16 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 23be94824a25 | evaluated | S2 88 % S4 239 % S6 169 % | c0050 | 0/6 | -0.06 | underpower / not_settled / ripple |
| 59 | 1 | ga-175 | new_topology | b6440dfcb3ae | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 0fb5ff92338b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | 87fdb258a03e | evaluated | S2 87 % S4 234 % S6 172 % | c0059 | 0/6 | 8.06 | underpower / overvoltage / ripple |
| 60 | 1 | ga-178 | new_topology | 83d4feb58ecc | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | 8f550cad4399 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | 84fee0ef90b6 | screen_failed | S2 20 % S4 76 % S6 39 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | fd777fe62af6 | evaluated | S2 81 % S4 208 % S6 160 % | c0076 | 0/6 | -9.83 | underpower / overvoltage / ripple |
| 61 | 2 | ga-182 | new_topology | c7952fca59ac | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 138d32a3b5b2 | screen_failed | S2 -128 % S4 -794 % S6 -298 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | ac4698041c9a | evaluated | S2 88 % S4 238 % S6 168 % | c0085 | 0/6 | 8.03 | underpower / overvoltage / ripple |
| 62 | 2 | ga-185 | new_topology | 5b8001f78a31 | screen_failed | S2 23 % S4 90 % S6 42 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 579ca66feb91 | screen_failed | S2 7 % S4 18 % S6 16 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | f5c9c03ac8b6 | screen_failed | S2 -103 % S4 -685 % S6 -249 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | ac5717b421fb | evaluated | S2 87 % S4 229 % S6 165 % | c0094 | 0/6 | 8.04 | underpower / overvoltage / ripple |
| 63 | 3 | ga-189 | new_topology | 64e8ed7be064 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | a02a4ce78c1d | evaluated | S2 65 % S4 254 % S6 124 % | c0103 | 0/6 | 6.65 | underpower / overvoltage / ripple |
| 64 | 2 | ga-191 | new_topology | dcb5e5b614f6 | evaluated | S2 88 % S4 239 % S6 173 % | c0104 | 0/6 | -6.63 | underpower / overvoltage / not_settled / ripple |
| 64 | 3 | ga-192 | new_topology | a0db1475c24c | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 3322caf0756c | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | 62d80b9b5d8e | screen_failed | S2 1 % S4 -0 % S6 0 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-139 | 48 | 9.06 | 9.06 | c0011 | 0/6 |
| c0050 | ga-174 | 8 | -0.06 | 3.86 | c0053 | 0/6 |
| c0059 | ga-177 | 48 | 8.06 | 9.06 | c0088 | 0/6 |

113 designs evaluated on the search conditions, 8 distinct structures (excluding the reference).

## Selected design

**c0088**: ga-177 (origin size, topology 87fdb258a03e)

```
D1 D 0 pzn DSCH
C1 C out n2 5.75e-06
S1 S out pzn ctrl=G1
C2 C out pzp 2.26e-06
R1 R n2 pzn 5.17e+06
S2 S 0 pzp ctrl=G1
G1 SYNC ton=9.92e-06s phase=-0.0229 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.87 | 4.58 | 4.77e+03 | 0.00204 | 20.4 | 33.1 | ok | **FAIL** | **FAIL** | ok | ok |
| S2 | 1.36 | 3.59 | 3.69e+03 | 0.00211 | 25.4 | 48.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 5.32 | 11.6 | 1.28e+04 | 0.00162 | 21.7 | 41.8 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 1.34 | 3.17 | 3.73e+03 | 0.00303 | 3.44 | 6.43 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.91 | 4.68 | 4.94e+03 | 0.00259 | 15 | 25.1 | ok | **FAIL** | **FAIL** | ok | ok |
| S6 | 1.64 | 4.01 | 4.43e+03 | 0.00223 | 16 | 24.7 | **FAIL** | **FAIL** | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.4 | 3.39 | 3.66e+03 | 0.00258 | 8.02 | 13.3 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.94 | 4.9 | 5.02e+03 | 0.00155 | 33.8 | 57.3 | ok | **FAIL** | **FAIL** | ok | ok |
| H3 | 6.63 | 14.2 | 1.59e+04 | 0.00236 | 7.26 | 38.4 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.41 | 4.04 | 5e+03 | 0.00202 | 26.1 | 42.4 | **FAIL** | **FAIL** | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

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
| search | S1 | vout_max | 4.58 | <= 3.6 | -0.27 |
| search | S1 | ripple | 4.77 | <= 0.02 | -237.59 |
| search | S2 | vout_min | 1.36 | >= 1.8 | -0.25 |
| search | S2 | ripple | 3.69 | <= 0.02 | -183.41 |
| search | S3 | vout_max | 11.6 | <= 3.6 | -2.22 |
| search | S3 | ripple | 12.8 | <= 0.02 | -640.02 |
| search | S4 | vout_min | 1.34 | >= 1.8 | -0.26 |
| search | S4 | ripple | 3.73 | <= 0.02 | -185.29 |
| search | S5 | vout_max | 4.68 | <= 3.6 | -0.30 |
| search | S5 | ripple | 4.94 | <= 0.02 | -246.03 |
| search | S6 | vout_min | 1.64 | >= 1.8 | -0.09 |
| search | S6 | vout_max | 4.01 | <= 3.6 | -0.11 |
| search | S6 | ripple | 4.43 | <= 0.02 | -220.29 |
| heldout | H1 | vout_min | 1.4 | >= 1.8 | -0.22 |
| heldout | H1 | ripple | 3.66 | <= 0.02 | -181.83 |
| heldout | H2 | vout_max | 4.9 | <= 3.6 | -0.36 |
| heldout | H2 | ripple | 5.02 | <= 0.02 | -250.19 |
| heldout | H3 | vout_max | 14.2 | <= 3.6 | -2.95 |
| heldout | H3 | ripple | 15.9 | <= 0.02 | -793.32 |
| heldout | H4 | vout_min | 1.41 | >= 1.8 | -0.22 |
| heldout | H4 | vout_max | 4.04 | <= 3.6 | -0.12 |
| heldout | H4 | ripple | 5 | <= 0.02 | -248.85 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2922 s |
| model calls | 65 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17771 s |
| simulation wall time | 2920 s |
| screening simulations | 2331 |
| screening wall time | 1978 s |
| value sizing wall time | 674 s |
| designs proposed / invalid / duplicate | 194 / 0 / 0 |
| structures / passed the screen | 194 / 8 |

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
