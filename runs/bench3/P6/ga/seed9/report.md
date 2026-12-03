# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/ga/seed9`. Stop reason: **sim_budget**. Selected design: **c0166** (ga-164).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 2.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 2.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 60 | 47 | 1e+03 | 27 |
| S2 | search | heavy load | 60 | 60 | 47 | 470 | 27 |
| S3 | search | strong excitation, light load | 120 | 60 | 47 | 4.7e+03 | 27 |
| S4 | search | weak excitation | 40 | 60 | 47 | 2.2e+03 | 27 |
| S5 | search | low frequency | 45 | 45 | 47 | 1e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 60 | 56.4 | 1e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 50 | 60 | 47 | 1.5e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 70 | 40 | 680 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 60 | 47 | 1e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 60 | 47 | 680 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | ga-001 | new_topology | fb5f2c3638af | screen_failed | S2 -653 % S4 -2891 % S6 -1683 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -383593 % S4 -1795540 % S6 -828221 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -467 % S4 -1814 % S6 -1016 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 0833d9277817 | screen_failed | S2 -67402 % S4 -315498 % S6 -143408 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 10982d523eda | screen_failed | S2 -364928 % S4 -1708172 % S6 -791906 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | c14cc0229076 | screen_failed | S2 -390169 % S4 -1826322 % S6 -830147 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 3483780d3328 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 95ef9fa860e2 | screen_failed | S2 -10 % S4 -48 % S6 -24 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e5fbfac0916a | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | e1ce60aa16f5 | screen_failed | S2 -315 % S4 -927 % S6 -649 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | e7251e5d2c2b | screen_failed |  | - | - | - | sim_failed |
| 4 | 3 | ga-012 | new_topology | 564be67efecb | screen_failed | S2 -433173 % S4 -2027617 % S6 -921644 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 59b93c133fe3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 14031b6d237d | screen_failed | S2 -950 % S4 -4445 % S6 -2019 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 1d7e5a33b4c5 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | db3913e98725 | screen_failed | S2 -311285 % S4 -1457079 % S6 -662309 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | c8e01d4e29ef | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 601f67839877 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | a2bddb006b83 | screen_failed | S2 -9 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 3a94515fe46c | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | a2a78016b583 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 4638fafa93b7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 7d9af95fca71 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | a91a4f4830ff | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | ff345d126b7b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 7aa477786362 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 219749a4ad2f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | c14c1bbebd49 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | a181e85b2510 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 90f78a6bcf84 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | fe82a584c335 | screen_failed | S2 -135845 % S4 -635871 % S6 -297812 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 01611b1b8fe3 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 212c343dd3bd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | c138133d97c2 | screen_failed | S2 -79493 % S4 -372089 % S6 -172835 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 3b3f88ec351a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 7dc2f13a6646 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 409086a04763 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 6014debc1ec4 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 32a3f297c788 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 9a023bf51886 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | e18c543e0bdb | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | d790338ae217 | screen_failed | S2 -115945 % S4 -542460 % S6 -246734 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | fe2fab833c0d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 2fe2e350714b | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 321755889586 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 1be7889758a1 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 6097244fa065 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 4c69647f098f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 34ec10a4c18d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | d01a4d035236 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | d9635980399f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 21556c0010df | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 3300ceadcc98 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 96d3475ae053 | screen_failed | S2 -445106 % S4 -2083475 % S6 -947034 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | b39c637ac5f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | e934582ca97f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | e1ef663ca09d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 9f474f40eb19 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | a79e4d077b24 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 0ac314376e40 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 81b12e08ddf9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 121fd0e3e6e6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | f209a1fb7385 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | b57961724ef5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 9b30945dfe7e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 980c540e9e1b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 242a397a8ab5 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 87f117f0d53e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | c3e390696196 | screen_failed | S2 -52288 % S4 -244747 % S6 -123746 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 634a2127dea6 | screen_failed | S2 -5 % S4 -20 % S6 -10 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 7e0a2d35693c | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 48fd257f64ba | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | e43bf06d93b1 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 232be7d57ee4 | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | b08b4dab8e16 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 4364c84e12cb | screen_failed | S2 -39 % S4 -184 % S6 -85 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 74f164046108 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | ea83a076d4ff | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 2df46fabf3fc | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 9422d1245870 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | b940fdb7abd7 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 9015c23c090e | screen_failed | S2 -8 % S4 -40 % S6 -18 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 6a833e74b7e2 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 5cd3d274e896 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | e208227abab3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | ccb2ab6bfd0c | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 84d1d1daec42 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | eb9deabb1d28 | screen_failed | S2 1 % S4 4 % S6 3 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | c914943a7b96 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | f33032e5798f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | fbf87553478f | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 9d83336783b2 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 70019e3a083b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | f1e42458e569 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 301f35267c7f | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 126e005f507a | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 06f6e44d34cb | screen_failed | S2 -20 % S4 -92 % S6 -44 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | b73b27aaef63 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 1ace0441bcbb | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | a34ff137e71f | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 52fef7bfa514 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | abb72c21ee85 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 820fb0204d12 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | abea685fcf63 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 76f4d573cc22 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 901372b6ac2e | screen_failed | S2 0 % S4 2 % S6 0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | ee8617adfbb8 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 8540fcc5a29e | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 49638faaaac4 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | fccba5078523 | evaluated | S2 189 % S4 331 % S6 352 % | c0001 | 0/6 | 1.79 | overvoltage / ripple |
| 37 | 3 | ga-111 | new_topology | e36ccfe8dc8f | screen_failed | S2 -434857 % S4 -2035503 % S6 -925229 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | b07333f7c4b2 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 6c5a89427257 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 80726b5a4386 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | db30fba25e08 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 8dacff38ad4f | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 6038f8c6980d | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 3112abf5c3bc | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | addd0c381f85 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 7a110a62a41b | evaluated | S2 189 % S4 329 % S6 353 % | c0026 | 0/6 | 1.80 | overvoltage / ripple |
| 41 | 1 | ga-121 | new_topology | f8900d8e0fec | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 3653973a206a | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | c012d2380719 | screen_failed | S2 -5 % S4 -20 % S6 -11 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 4fc98f1bf242 | evaluated | S2 193 % S4 349 % S6 363 % | c0043 | 0/6 | 1.77 | overvoltage / ripple |
| 42 | 2 | ga-125 | new_topology | 8343a154ee93 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 2b983110990a | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 3c126b286806 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 5ca94e600343 | screen_failed | S2 3 % S4 9 % S6 3 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | f7729a0bc8f4 | screen_failed | S2 -7 % S4 -37 % S6 -16 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 6bc554deac87 | evaluated | S2 194 % S4 352 % S6 358 % | c0060 | 0/6 | 2.78 | overvoltage / ripple |
| 44 | 2 | ga-131 | new_topology | 702514e00161 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 7f34ea30b98c | screen_failed | S2 4 % S4 12 % S6 5 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 6b86b185a66c | evaluated | S2 191 % S4 342 % S6 359 % | c0069 | 0/6 | 1.76 | overvoltage / ripple |
| 45 | 2 | ga-134 | new_topology | 70465422ca9f | evaluated | S2 194 % S4 354 % S6 355 % | c0070 | 0/6 | 2.77 | overvoltage / ripple |
| 45 | 3 | ga-135 | new_topology | bfd7f386e00a | screen_failed | S2 2 % S4 3 % S6 3 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 8f91117685de | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 3c6f799cae61 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 0a7cab028a64 | evaluated | S2 200 % S4 379 % S6 364 % | c0079 | 0/6 | 3.79 | overvoltage / not_settled / ripple |
| 47 | 1 | ga-139 | new_topology | 83475eaed0a3 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | dfa7e4344e6b | screen_failed | S2 2 % S4 6 % S6 2 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 50fabfea3b81 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | f676376ff51a | screen_failed | S2 -1 % S4 -5 % S6 -32 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 75e5461429b1 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 018e6b0c76b2 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 8bb97807cbca | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 616ce60a5f9f | evaluated | S2 193 % S4 346 % S6 359 % | c0104 | 0/6 | 1.77 | overvoltage / ripple |
| 49 | 3 | ga-147 | new_topology | dc7e09432d5c | evaluated | S2 191 % S4 342 % S6 359 % | c0105 | 0/6 | 1.76 | overvoltage / ripple |
| 50 | 1 | ga-148 | new_topology | ec7d7e689526 | screen_failed | S2 11 % S4 32 % S6 13 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | e2608e8df33d | evaluated | S2 191 % S4 342 % S6 354 % | c0114 | 0/6 | 1.77 | overvoltage / ripple |
| 50 | 3 | ga-150 | new_topology | f01c0a75c361 | evaluated | S2 192 % S4 347 % S6 355 % | c0115 | 0/6 | 1.80 | overvoltage / ripple |
| 51 | 1 | ga-151 | new_topology | 29128a87334b | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 8ceea61acc96 | screen_failed | S2 -0 % S4 -2 % S6 -4 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 3004a227f482 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | eab61ef331c1 | evaluated | S2 195 % S4 356 % S6 367 % | c0132 | 0/6 | 2.76 | overvoltage / ripple |
| 52 | 2 | ga-155 | new_topology | 3d97f85fdc8c | evaluated | S2 190 % S4 337 % S6 353 % | c0133 | 0/6 | 7.67 | underpower / ripple |
| 52 | 3 | ga-156 | new_topology | a4d278c83d7c | evaluated | S2 191 % S4 341 % S6 359 % | c0134 | 0/6 | 1.76 | overvoltage / ripple |
| 53 | 1 | ga-157 | new_topology | 79b70d88520d | evaluated | S2 192 % S4 345 % S6 362 % | c0143 | 0/6 | 1.78 | overvoltage / ripple |
| 53 | 2 | ga-158 | new_topology | 5d336dce422a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 9b3c62038c62 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 5657054bd97a | evaluated | S2 193 % S4 349 % S6 363 % | c0152 | 0/6 | 1.76 | overvoltage / ripple |
| 54 | 2 | ga-161 | new_topology | d21259ed3bee | screen_failed | S2 -3 % S4 -12 % S6 -8 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 6fc9395da385 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 325f4ecf5770 | evaluated | S2 200 % S4 380 % S6 365 % | c0161 | 0/6 | 3.79 | overvoltage / not_settled / ripple |
| 55 | 2 | ga-164 | new_topology | 4044a0258ce4 | evaluated | S2 190 % S4 336 % S6 349 % | c0162 | 0/6 | 13.88 | underpower / ripple |
| 55 | 3 | ga-165 | new_topology | ee496d416975 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-110 | 48 | 1.79 | 5.25 | c0042 | 0/6 |
| c0026 | ga-120 | 8 | 1.80 | 1.83 | c0052 | 0/6 |
| c0060 | ga-130 | 16 | 2.78 | 2.78 | c0073 | 0/6 |
| c0079 | ga-138 | 48 | 3.79 | 3.80 | c0124 | 0/6 |
| c0133 | ga-155 | 24 | 7.67 | 7.69 | c0156 | 0/6 |
| c0162 | ga-164 | 8 | 13.88 | 17.29 | c0166 | 0/6 |

171 designs evaluated on the search conditions, 18 distinct structures (excluding the reference).

## Selected design

**c0166**: ga-164 (origin size, topology 4044a0258ce4)

```
C1 C out pzn 4.93e-09
C2 C pzp n1 5e-10
D1 D 0 pzp DSI
D2 D n1 pzn DSI
D3 D n1 pzn DSCH
R1 R out pzn 2.75e+03
D4 D pzp pzn DSI
C3 C out 0 3.58e-08
D5 D 0 n3 DSCH
D6 D pzp pzn DZ33
R2 R n2 pzp 157
C4 C n3 n2 1.17e-09
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.67 | 3.06 | 884 | 0.0141 | 7.2 | 33.4 | ok | ok | **FAIL** | ok | ok |
| S2 | 2.32 | 3.01 | 1.49e+03 | 0.0142 | 12 | 31.9 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 3.06 | 3.15 | 224 | 0.0119 | 1.99 | 109 | ok | ok | **FAIL** | ok | ok |
| S4 | 2.82 | 3.05 | 480 | 0.0312 | 3.62 | 9.43 | ok | ok | **FAIL** | ok | ok |
| S5 | 2.55 | 3.05 | 1.1e+03 | 0.0188 | 6.66 | 29.3 | ok | ok | **FAIL** | ok | ok |
| S6 | 2.69 | 3.15 | 917 | 0.0146 | 7.35 | 24.8 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.77 | 3.07 | 651 | 0.0153 | 5.14 | 21.4 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.6 | 3.05 | 1.03e+03 | 0.0118 | 10.1 | 45.6 | ok | ok | **FAIL** | ok | ok |
| H3 | 2.98 | 3.02 | 97.1 | 0.0117 | 0.886 | 135 | ok | ok | **FAIL** | ok | ok |
| H4 | 2.61 | 3.21 | 1.25e+03 | 0.0139 | 10.3 | 32 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0166: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.884 | <= 0.05 | -16.67 |
| search | S2 | vout_min | 2.32 | >= 2.5 | -0.07 |
| search | S2 | ripple | 1.49 | <= 0.05 | -28.80 |
| search | S3 | ripple | 0.224 | <= 0.05 | -3.48 |
| search | S4 | ripple | 0.48 | <= 0.05 | -8.61 |
| search | S5 | ripple | 1.1 | <= 0.05 | -20.93 |
| search | S6 | ripple | 0.917 | <= 0.05 | -17.34 |
| heldout | H1 | ripple | 0.651 | <= 0.05 | -12.01 |
| heldout | H2 | ripple | 1.03 | <= 0.05 | -19.67 |
| heldout | H3 | ripple | 0.0971 | <= 0.05 | -0.94 |
| heldout | H4 | ripple | 1.25 | <= 0.05 | -23.98 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2512 s |
| model calls | 56 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17024 s |
| simulation wall time | 2510 s |
| screening simulations | 1983 |
| screening wall time | 1230 s |
| value sizing wall time | 943 s |
| designs proposed / invalid / duplicate | 165 / 0 / 0 |
| structures / passed the screen | 165 / 18 |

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
