# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/sa/seed10`. Stop reason: **time_budget**. Selected design: **c0013** (sa-096).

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
| 1 | 1 | sa-001 | new_topology | 526a96f97e82 | screen_failed | S2 -4586 % S4 -30223 % S6 -10392 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | a8ea649415ba | screen_failed | S2 -88062 % S4 -587080 % S6 -208307 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 0f96626eab80 | screen_failed | S2 -28507 % S4 -190074 % S6 -68661 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 04d1a049af22 | screen_failed | S2 -447 % S4 -2654 % S6 -1013 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | fbc841242ba7 | screen_failed | S2 -1286 % S4 -8271 % S6 -3151 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 366ae7e96093 | screen_failed | S2 -2197 % S4 -14316 % S6 -4979 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 295709b33541 | screen_failed | S2 -4662 % S4 -30731 % S6 -10563 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 5452076ec7e1 | screen_failed | S2 -406 % S4 -2386 % S6 -900 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | a86e743cd509 | screen_failed | S2 -511 % S4 -3087 % S6 -1138 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 518712228188 | screen_failed | S2 -65495 % S4 -436632 % S6 -160991 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 60c21694af47 | screen_failed | S2 -116650 % S4 -777668 % S6 -264282 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 41ef4bc357b5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 3ae569a27402 | screen_failed | S2 -145916 % S4 -972774 % S6 -321015 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | e3798c573e1d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 6699950c7bca | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 101d556a163b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 82368d64e7d8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | a939494e217a | screen_failed | S2 -124659 % S4 -831034 % S6 -274251 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | fe812a0f53da | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | acf3edf8bf6b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | fe9a70c0816d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 44e80d472626 | screen_failed | S2 -134723 % S4 -898153 % S6 -296391 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 2630171bc204 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 747cb5e4af12 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 7422915c780e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 8e375cf29bfe | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | f9f48fe45606 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | cc3c4f466b0a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 986b77c0c032 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | f66211f2cc3f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 5f00faa287b0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 58a90b30c952 | screen_failed | S2 -69513 % S4 -463420 % S6 -158300 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | d4440b61d0bb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | f8c79a0d4fed | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 4810f82c3397 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 93e1f524c181 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 8f801dfe0f13 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 1b6cb7b8c604 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 70a3d2b8aad6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 6287c3b42092 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 2b6797840c31 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 1e09a0995e9a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | e680a340cc51 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 3667447e7b48 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | b9b8ddb4535f | screen_failed | S2 -116402 % S4 -776014 % S6 -263721 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 84fe08f98848 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | daeade5297e6 | screen_failed | S2 -145753 % S4 -971687 % S6 -320657 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | a3e47b511f1f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | c667dba179de | screen_failed | S2 -84306 % S4 -562043 % S6 -194316 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 603580e5dd6f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 0387a7e5ea37 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 07eb678c0d62 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 5029b051ef08 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | e408bf0dd957 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 03a7817afacb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 373133e54142 | screen_failed | S2 -80167 % S4 -534445 % S6 -184813 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | fd5d23eb0c03 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 8bced67b21c4 | screen_failed | S2 -145483 % S4 -969888 % S6 -320063 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 2e357410359e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 06b4ec82513c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | b1f261093b4f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 61396a490bee | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 5d12fef21a30 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 345a72e2808e | screen_failed | S2 -120589 % S4 -803926 % S6 -265297 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 7d269692f05d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | c65b0f81307e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | e86683eef840 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 98744ba13168 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | afb7eadb50d4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 66105281a409 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 6b20f5ec71b8 | screen_failed | S2 -101709 % S4 -678061 % S6 -223760 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | cca1ae713b4a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 7d53383913f6 | screen_failed | S2 -63749 % S4 -424995 % S6 -156671 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | f9326822fa7e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 843a8028885e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 07c18adfca22 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 52274cbef0e6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 98dd31de8445 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | d0d253b47857 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 86a18660b722 | screen_failed | S2 39 % S4 206 % S6 93 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | e58deff0f7ef | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 1ebc687ad81b | screen_failed | S2 18 % S4 93 % S6 33 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 6569834cd823 | screen_failed | S2 -116780 % S4 -778530 % S6 -264577 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 6bf1344a05d3 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 4d1382ca7442 | screen_failed | S2 -116394 % S4 -775961 % S6 -263705 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | cc5c07507fa1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 89608c468aa2 | screen_failed | S2 19 % S4 110 % S6 36 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 67e239365dbb | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | a64f96ddff02 | screen_failed | S2 43 % S4 122 % S6 65 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 495ce8941958 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 978dac039623 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 5a68bedde59b | screen_failed | S2 44 % S4 126 % S6 65 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 88b914d3fb41 | screen_failed | S2 43 % S4 117 % S6 64 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | d3d45433a373 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 040a9b0fcd97 | screen_failed | S2 23 % S4 16 % S6 39 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 21f14ec364c0 | evaluated | S2 110 % S4 253 % S6 175 % | c0001 | 0/6 | -21.94 | sim_failed / slow_start / not_settled / ripple |
| 33 | 1 | sa-097 | new_topology | 2dc59ba6a30e | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 2ee0b4a82d08 | screen_failed |  | - | - | - | sim_failed |
| 33 | 3 | sa-099 | new_topology | 657d989eeaf3 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 4a6727877c23 | screen_failed | S2 -5 % S4 -31 % S6 -18 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 1a28be8e81d5 | screen_failed |  | - | - | - | sim_failed |
| 34 | 3 | sa-102 | new_topology | d3e946c5cb2d | screen_failed | S2 41 % S4 118 % S6 75 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 7b2d93d551f4 | screen_failed | S2 -89128 % S4 -594082 % S6 -205384 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | ef35ddfa1f70 | screen_failed | S2 34 % S4 60 % S6 61 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 9c232ded2543 | screen_failed | S2 38 % S4 146 % S6 92 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 565f2387e957 | screen_failed | S2 -4 % S4 -25 % S6 -9 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 703716a6d38a | screen_failed | S2 20 % S4 117 % S6 50 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | e673b817a78a | screen_failed | S2 42 % S4 115 % S6 73 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | aa67b025563c | screen_failed | S2 42 % S4 116 % S6 75 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | b33d57b59d42 | screen_failed | S2 49 % S4 163 % S6 89 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | d3f6a83b26d8 | evaluated | S2 55 % S4 201 % S6 115 % | c0042 | 0/6 | -5.70 | overvoltage / ripple / underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-096 | 48 | -21.94 | 4.00 | c0013 | 0/6 |

51 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0013**: sa-096 (origin size, topology 21f14ec364c0)

```
S1 S pzp out ctrl=G1
D1 D pzp n1 DZ33
L1 L pzn out 1.39e-05
D2 D 0 pzn DSCH
D3 D n1 pzn DZ33
C1 C out 0 9.26e-07
G1 SYNC ton=1.22e-05s phase=-0.208 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.942 | 0.96 | 34.9 | - | 2.69 | 17.1 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S2 | 0.691 | 0.718 | 48.1 | - | 3.19 | 17 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 2.68 | 2.69 | 25.5 | 0.0979 | 3.25 | 79.6 | ok | ok | **FAIL** | ok | ok |
| S4 | 0.475 | 0.479 | 8.37 | - | 0.226 | 4.09 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.967 | 0.985 | 35.7 | - | 1.99 | 13.8 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S6 | 0.707 | 0.723 | 32.5 | - | 1.52 | 14 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.572 | 0.579 | 14.2 | - | 0.695 | 6.67 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 1.05 | 1.07 | 48.2 | - | 4.97 | 26.2 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| H3 | 2.85 | 2.87 | 25.3 | 0.0979 | 0.815 | 112 | ok | ok | **FAIL** | ok | **FAIL** |
| H4 | 0.567 | 0.605 | 74.6 | - | 1.61 | 18.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0013: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 0.942 | >= 1.8 | -0.48 |
| search | S1 | ripple | 0.0349 | <= 0.02 | -0.75 |
| search | S1 | startup | not reached | <= 0.15 | -1.00 |
| search | S2 | vout_min | 0.691 | >= 1.8 | -0.62 |
| search | S2 | ripple | 0.0481 | <= 0.02 | -1.40 |
| search | S2 | startup | not reached | <= 0.15 | -1.00 |
| search | S3 | ripple | 0.0255 | <= 0.02 | -0.27 |
| search | S4 | vout_min | 0.475 | >= 1.8 | -0.74 |
| search | S4 | startup | not reached | <= 0.15 | -1.00 |
| search | S5 | vout_min | 0.967 | >= 1.8 | -0.46 |
| search | S5 | ripple | 0.0357 | <= 0.02 | -0.79 |
| search | S5 | startup | not reached | <= 0.15 | -1.00 |
| search | S6 | vout_min | 0.707 | >= 1.8 | -0.61 |
| search | S6 | ripple | 0.0325 | <= 0.02 | -0.63 |
| search | S6 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H1 | vout_min | 0.572 | >= 1.8 | -0.68 |
| heldout | H1 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H2 | vout_min | 1.05 | >= 1.8 | -0.42 |
| heldout | H2 | ripple | 0.0482 | <= 0.02 | -1.41 |
| heldout | H2 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H3 | ripple | 0.0253 | <= 0.02 | -0.27 |
| heldout | H3 | settled | 0.0216 | <= 0.01 | -1.16 |
| heldout | H4 | vout_min | 0.567 | >= 1.8 | -0.68 |
| heldout | H4 | ripple | 0.0746 | <= 0.02 | -2.73 |
| heldout | H4 | startup | not reached | <= 0.15 | -1.00 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 5020 s |
| model calls | 38 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 1809 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 35863 s |
| simulation wall time | 5019 s |
| screening simulations | 1335 |
| screening wall time | 834 s |
| value sizing wall time | 2801 s |
| designs proposed / invalid / duplicate | 111 / 0 / 0 |
| structures / passed the screen | 111 / 2 |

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
