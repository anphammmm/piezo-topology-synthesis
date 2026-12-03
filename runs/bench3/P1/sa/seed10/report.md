# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P1/sa/seed10`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 32 | 3 | sa-096 | new_topology | 21f14ec364c0 | evaluated | S2 110 % S4 253 % S6 175 % | c0001 | 0/6 | -30.00 | sim_failed |
| 33 | 1 | sa-097 | new_topology | 2dc59ba6a30e | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 2ee0b4a82d08 | screen_failed |  | - | - | - | sim_failed |
| 33 | 3 | sa-099 | new_topology | 657d989eeaf3 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 4a6727877c23 | screen_failed | S2 -5 % S4 -31 % S6 -15 % | - | - | - | underpower |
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
| 37 | 3 | sa-111 | new_topology | d3f6a83b26d8 | evaluated | S2 55 % S4 201 % S6 115 % | c0002 | 0/6 | -5.70 | overvoltage / ripple / underpower |
| 38 | 1 | sa-112 | new_topology | 2ec5d3ca7b80 | screen_failed | S2 48 % S4 152 % S6 86 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 940895da6513 | evaluated | S2 69 % S4 245 % S6 146 % | c0003 | 0/6 | -5.70 | overvoltage / ripple / underpower |
| 38 | 3 | sa-114 | new_topology | 462aeaef2aa6 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 9ee9be770897 | evaluated | S2 230 % S4 820 % S6 487 % | c0004 | 0/6 | -5.63 | overvoltage / ripple |
| 39 | 2 | sa-116 | new_topology | 602fad6e923c | evaluated | S2 230 % S4 818 % S6 487 % | c0005 | 0/6 | -5.63 | overvoltage / ripple |
| 39 | 3 | sa-117 | new_topology | 6c49f7f1c84c | screen_failed | S2 46 % S4 142 % S6 83 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 5bc5ee927e82 | screen_failed | S2 49 % S4 160 % S6 87 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | a1fc237bdf4a | evaluated | S2 229 % S4 817 % S6 478 % | c0006 | 0/6 | -5.65 | overvoltage / ripple |
| 40 | 3 | sa-120 | new_topology | 6682a6a74eab | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | db06a1f84eb4 | screen_failed | S2 -89136 % S4 -594092 % S6 -205391 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | a7a44b9003e8 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 8e6ff39bbb03 | screen_failed | S2 49 % S4 160 % S6 87 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 1844450fee98 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 25d94f5dc6aa | evaluated | S2 51 % S4 172 % S6 91 % | c0007 | 0/6 | -5.70 | overvoltage / ripple / underpower |
| 42 | 3 | sa-126 | new_topology | ae84a2a32e61 | screen_failed | S2 47 % S4 143 % S6 84 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 0e9051a427b5 | screen_failed | S2 48 % S4 151 % S6 86 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 9fc37676d2a0 | screen_failed | S2 48 % S4 146 % S6 84 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 306e452ca1f7 | evaluated | S2 51 % S4 56 % S6 70 % | c0008 | 0/6 | -1.00 | underpower / overvoltage / ripple |
| 44 | 1 | sa-130 | new_topology | e7ff30935841 | evaluated | S2 51 % S4 56 % S6 70 % | c0009 | 0/6 | -1.00 | underpower / overvoltage / ripple |
| 44 | 2 | sa-131 | new_topology | 732715252d82 | evaluated | S2 75 % S4 131 % S6 121 % | c0010 | 0/6 | -1.69 | underpower / overvoltage / ripple |
| 44 | 3 | sa-132 | new_topology | 16fd9e23cb52 | screen_failed | S2 -115988 % S4 -773236 % S6 -262781 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 62f4d00156e6 | screen_failed | S2 -4 % S4 -30 % S6 -22 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | e61e01f77fd0 | screen_failed | S2 -124 % S4 -714 % S6 -279 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | ea037074d02f | screen_failed | S2 -4 % S4 -30 % S6 -22 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | e43a5d87553a | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | ccd57737aab5 | evaluated | S2 52 % S4 58 % S6 71 % | c0011 | 0/6 | -1.07 | underpower / overvoltage / ripple |
| 46 | 3 | sa-138 | new_topology | 6bf8455be0a2 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 5b93465116e8 | evaluated | S2 51 % S4 56 % S6 71 % | c0012 | 0/6 | -1.00 | underpower / overvoltage / ripple |
| 47 | 2 | sa-140 | new_topology | 6ccdce697863 | evaluated | S2 50 % S4 57 % S6 69 % | c0013 | 0/6 | -5.06 | sim_failed / underpower / overvoltage / ripple |
| 47 | 3 | sa-141 | new_topology | 42b614a24082 | evaluated | S2 50 % S4 57 % S6 70 % | c0014 | 0/6 | -1.01 | underpower / overvoltage / ripple |
| 48 | 1 | sa-142 | new_topology | 329e4424af18 | evaluated | S2 218 % S4 763 % S6 436 % | c0015 | 0/6 | -5.70 | overvoltage / ripple |
| 48 | 2 | sa-143 | new_topology | aae236424d76 | evaluated | S2 74 % S4 129 % S6 118 % | c0016 | 0/6 | -7.79 | sim_failed / overvoltage / ripple / underpower |
| 48 | 3 | sa-144 | new_topology | 0d75a1912953 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | ebc65ca32883 | evaluated | S2 62 % S4 92 % S6 68 % | c0017 | 0/6 | -3.70 | overvoltage / ripple / underpower |
| 49 | 2 | sa-146 | new_topology | 2139fc88f384 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | ae98956e9dbd | evaluated | S2 86 % S4 380 % S6 159 % | c0018 | 0/6 | -5.47 | overvoltage / ripple / underpower |
| 50 | 1 | sa-148 | new_topology | bd0607f18220 | screen_failed | S2 10 % S4 30 % S6 10 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | ede17bd7a35d | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | bb04a4a06e08 | evaluated | S2 238 % S4 844 % S6 474 % | c0019 | 0/6 | -5.70 | overvoltage / ripple |
| 51 | 1 | sa-151 | new_topology | 99a21e123515 | evaluated | S2 54 % S4 177 % S6 82 % | c0020 | 0/6 | -5.70 | overvoltage / ripple / underpower |
| 51 | 2 | sa-152 | new_topology | f89874074bdb | screen_failed | S2 23 % S4 26 % S6 25 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 2a36a81a5a96 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 540f9a172d27 | evaluated | S2 86 % S4 380 % S6 159 % | c0021 | 0/6 | -9.52 | sim_failed / overvoltage / ripple / underpower |
| 52 | 2 | sa-155 | new_topology | 77b1b26c336d | evaluated | S2 207 % S4 731 % S6 420 % | c0022 | 0/6 | -5.68 | overvoltage / ripple |
| 52 | 3 | sa-156 | new_topology | 697421592a52 | screen_failed | S2 -116294 % S4 -775264 % S6 -263470 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | cc312f7cafdd | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 07db78ce27d5 | evaluated | S2 51 % S4 58 % S6 70 % | c0023 | 0/6 | -25.52 | sim_failed / overvoltage / ripple / underpower |
| 53 | 3 | sa-159 | new_topology | d8e64f14c404 | evaluated | S2 51 % S4 163 % S6 79 % | c0024 | 0/6 | -5.70 | overvoltage / ripple / underpower |
| 54 | 1 | sa-160 | new_topology | e7ee3338fc80 | evaluated | S2 52 % S4 166 % S6 79 % | c0025 | 0/6 | -5.70 | overvoltage / ripple / underpower |
| 54 | 2 | sa-161 | new_topology | b1d59846dc5f | evaluated | S2 73 % S4 128 % S6 127 % | c0026 | 0/6 | -30.00 | sim_failed / underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

27 designs evaluated on the search conditions, 26 distinct structures (excluding the reference).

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
| S1 | 44 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 69 % |
| H1 | 0 % |
| H2 | 75 % |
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

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3814 s |
| model calls | 54 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2261 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20010 s |
| simulation wall time | 3813 s |
| screening simulations | 1935 |
| screening wall time | 2162 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 161 / 0 / 0 |
| structures / passed the screen | 161 / 26 |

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
