# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/uct/seed10`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 04ebd2ea2b24 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 23cda637c4ed | screen_failed | S4 -0 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | ca332a32ec08 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | b886ea2e9d3b | screen_failed | S2 -131 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 5ecef4b98f79 | screen_failed | S2 -76572 % S4 -358419 % S6 -162918 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 6acec68e99f5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | ee1b21e0a9ed | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | fa948da68020 | screen_failed | S2 -263862 % S4 -1235099 % S6 -597313 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | b74dba43bb69 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | f60f2bbdf9a8 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 492e2704135a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | c9e9063c1625 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 25550d7f364f | screen_failed | S2 -6 % S4 -25 % S6 -41 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 93fdb5b26807 | screen_failed | S2 -369 % S4 -1728 % S6 -785 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | e0c1944031cd | screen_failed | S2 -3 % S4 -12 % S6 -11 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | b45f2e764bbb | screen_failed | S2 -269128 % S4 -1259746 % S6 -609203 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 37ee2d9350f5 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 0772781c9cf7 | screen_failed | S2 -259 % S4 -1194 % S6 -555 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 1c518849d69a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | d9ace05d660d | screen_failed | S2 -272696 % S4 -1276449 % S6 -591283 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | ec10cc48e45a | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | e2c87e959b7c | screen_failed | S2 -132 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 0171d5a70bb6 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 15ffb099171a | screen_failed | S2 -380868 % S4 -1782786 % S6 -826443 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | c54cf664f4ef | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 1c79f57ed42a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 4e9da6d07f56 | screen_failed | S2 -451894 % S4 -2115249 % S6 -961477 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | ef27d9fc70e1 | screen_failed | S2 -7949 % S4 -37209 % S6 -16941 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 7c4eda204b60 | screen_failed | S2 1 % S4 -1 % S6 0 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | caaeefe22f5d | screen_failed | S2 -23003 % S4 -107671 % S6 -48942 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | e853e5d9aeb6 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | ff3faac6b6c9 | screen_failed |  | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 4958669fda04 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | c6c7bdacafee | screen_failed | S2 -423462 % S4 -1982180 % S6 -900975 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 2d9a20ae3972 | screen_failed | S2 -314945 % S4 -1474208 % S6 -689345 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 4cff5d130500 | screen_failed | S2 -12 % S4 -57 % S6 -26 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 6b86552dab99 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | c8cd1cb4baf0 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | c406b4e95590 | screen_failed | S2 4 % S4 8 % S6 9 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | b03b5b7969f3 | screen_failed | S2 -13 % S4 -61 % S6 -28 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 906ed23161d1 | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 5b4be8f0cc80 | screen_failed | S2 -6 % S4 -35 % S6 -11 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 97cb8f77939f | screen_failed | S2 -112 % S4 -59 % S6 -161 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | fe3f83812c73 | screen_failed | S2 -455179 % S4 -2130625 % S6 -968466 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 3c0fe291aff6 | screen_failed | S2 -112461 % S4 -526412 % S6 -239301 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | ad6c8f7bf5a3 | screen_failed | S2 -2 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | a3456ca93000 | screen_failed | S2 -264107 % S4 -1236246 % S6 -572324 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | c5574cc85874 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | aa723d493942 | screen_failed | S2 -352986 % S4 -1652277 % S6 -751035 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | eb29aa3f1469 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 8471ab30adf1 | screen_failed | S2 -4 % S4 -37 % S6 -10 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 38794839a343 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 0563646a9ced | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 3d3a10b9994c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | b383f59902f2 | screen_failed | S2 -22 % S4 -91 % S6 -44 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 057904dfe931 | screen_failed | S2 -37 % S4 -174 % S6 -79 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 32b0394c85df | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 79733ead7b8c | screen_failed | S2 -0 % S4 -0 % S6 -3 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 25be0fc0e6be | screen_failed | S2 -131 % S4 -462 % S6 -287 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | d8b7dbbc8257 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | a0dfaa739e71 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 48aa1d540694 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | d2de12ae9fbd | screen_failed | S2 -11 % S4 -52 % S6 -43 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 2ba4d5ecc495 | screen_failed | S2 -62691 % S4 -293445 % S6 -176089 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | c6d43bd29fb8 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 97b073b586a9 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | bb9f0ad65eb8 | screen_failed | S2 -9 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 6811a73f253c | screen_failed | S2 -1 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 5618903e3c85 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 9ed301ccaf99 | screen_failed | S2 -457930 % S4 -2143496 % S6 -974318 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 3dd658758f6e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 77e98e34df11 | evaluated | S2 224 % S4 565 % S6 440 % | c0001 | 0/6 | 7.13 | underpower / ripple |
| 25 | 1 | uct-073 | new_topology | bbaea1e76a46 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 22824e2ab00b | screen_failed | S2 -244 % S4 -698 % S6 -476 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 12043b557c30 | screen_failed | S2 -263866 % S4 -1235117 % S6 -572177 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 14e4f1e9f7c8 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | b25d559068aa | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 7e370a94e4eb | screen_failed | S2 -45 % S4 -209 % S6 -95 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 6c0cefe8072b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | c4dd044e2210 | evaluated | S2 749 % S4 2132 % S6 1517 % | c0026 | 0/6 | -5.70 | overvoltage / ripple |
| 27 | 3 | uct-081 | new_topology | ed075667f632 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | cbe20100c978 | screen_failed | S2 -9 % S4 -43 % S6 -20 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 0896c2ac4997 | screen_failed | S2 -8 % S4 -41 % S6 -17 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 109fd232a191 | screen_failed | S2 -341541 % S4 -1598702 % S6 -726683 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | cb43eb5c8d1d | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | a0cab0a275ca | screen_failed | S2 -436259 % S4 -2042065 % S6 -928221 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 0238b45976d6 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 5e1ee2e2061a | screen_failed | S2 -41 % S4 -190 % S6 -86 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | cae34b09a00e | screen_failed | S2 -99 % S4 -463 % S6 -215 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 11a72cb44a0e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 266bfd9cb59b | screen_failed | S2 -446658 % S4 -2090738 % S6 -950336 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | b36ec051d404 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 9d25318c99c4 | screen_failed | S2 -16 % S4 -68 % S6 -62 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | a62684b9af3c | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 5eec07216e83 | screen_failed | S2 -61 % S4 -285 % S6 -130 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | a057b24f56bd | screen_failed | S2 -460331 % S4 -2154741 % S6 -979428 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 611054bf2641 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 04ab955a4f2c | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 36aa5289a073 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 5503d8a9f460 | screen_failed | S2 18 % S4 -132 % S6 53 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | f07c38ad1e2c | screen_failed | S2 -153328 % S4 -717704 % S6 -345347 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 47b654ff9a38 | screen_failed | S2 -2398 % S4 -11224 % S6 -5248 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 5c8759d64efd | screen_failed | S2 -8 % S4 -44 % S6 -16 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | e5f3a09d3f0a | screen_failed | S2 -6154 % S4 -28805 % S6 -13093 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | d79e4cf07ff6 | screen_failed | S2 -5318 % S4 -24893 % S6 -11316 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | c56d8ae3778e | screen_failed | S2 -63 % S4 -295 % S6 -136 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | dcca91eb5489 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 2db3e23f4124 | screen_failed | S2 -460014 % S4 -2153256 % S6 -978753 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | c68a143a5fec | screen_failed | S2 -79 % S4 -375 % S6 -170 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | ad0ca4b92f5f | screen_failed | S2 -222289 % S4 -1040503 % S6 -486870 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 6a9f2179e388 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 9f3b857e0cb7 | screen_failed | S2 -30 % S4 -58 % S6 -46 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 48c1dcf3a168 | screen_failed | S2 0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 22191a08d0fb | screen_failed | S2 -54 % S4 -56 % S6 -53 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | cccc7684da8b | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 24c1fca36b02 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | beb46479a7e8 | screen_failed | S2 -43 % S4 -201 % S6 -92 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 9dfb7e8e153f | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 8104194ff3d0 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | a179459fdfe8 | screen_failed | S2 0 % S4 1 % S6 -7 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 44518d2ccc83 | screen_failed | S2 -91 % S4 -425 % S6 -193 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 23429b2ff684 | screen_failed | S2 -3 % S4 -14 % S6 -6 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 375c146b67e1 | screen_failed | S2 -460419 % S4 -2155154 % S6 -979616 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | ff272207bfea | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | ce8631099b0b | screen_failed | S2 -35 % S4 -166 % S6 -75 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | a9882d9b8f41 | screen_failed | S2 -3948 % S4 -18480 % S6 -8400 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | a8ee29e34083 | screen_failed | S2 -322635 % S4 -1510205 % S6 -686457 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 202eb6c7c92d | screen_failed | S2 -153328 % S4 -717706 % S6 -345348 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | a4f9b1c90f5a | screen_failed | S2 -11 % S4 -50 % S6 -51 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 89a03034f92a | screen_failed | S2 -153529 % S4 -718646 % S6 -355353 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | e33b37093436 | screen_failed | S2 -18273 % S4 -85532 % S6 -38878 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 79b9cbf0df69 | screen_failed | S2 -235 % S4 -652 % S6 -445 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 0fb5208134e7 | screen_failed | S2 -2 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | d734c67b6ca9 | screen_failed | S2 -442409 % S4 -2070850 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | dfd382773ccd | screen_failed | S2 -303 % S4 -1420 % S6 -646 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | c96f534a13ca | screen_failed | S2 -403251 % S4 -1887558 % S6 -868249 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 41a176280de8 | screen_failed | S2 -1 % S4 -5 % S6 -20 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 7dab82daf3c5 | screen_failed | S2 -343180 % S4 -1606373 % S6 -730170 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 68f425f2ec41 | screen_failed | S2 -460073 % S4 -2153531 % S6 -978878 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 6dafb9c749c2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | d99232bc40c5 | screen_failed | S2 -377221 % S4 -1765714 % S6 -812674 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 69fe168c992e | screen_failed | S2 -269128 % S4 -1259748 % S6 -609204 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 960920b81e83 | screen_failed | S2 -309026 % S4 -1446506 % S6 -670720 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 3701e6f866fa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 1064445b7751 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 94eb0ffdf76a | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 0b5667682a15 | screen_failed | S2 -392414 % S4 -1836829 % S6 -834925 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 84c5de9b9482 | screen_failed | S2 -15 % S4 -70 % S6 -33 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 80d93cab7c86 | screen_failed | S2 -37 % S4 -171 % S6 -80 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | c513e0470900 | screen_failed | S2 -9 % S4 -43 % S6 -8 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | e250f68ae671 | evaluated | S2 152 % S4 155 % S6 258 % | c0051 | 0/6 | 3.02 | underpower / overvoltage / ripple |
| 51 | 2 | uct-152 | new_topology | 1b34f4ae3998 | screen_failed | S2 -44889 % S4 -210116 % S6 -97687 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | e1cd89255e1c | screen_failed | S2 -503 % S4 -2357 % S6 -1126 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 92cbf04b645f | screen_failed | S2 -112823 % S4 -528106 % S6 -283708 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | ba8435114793 | screen_failed |  | - | - | - | sim_failed |
| 52 | 3 | uct-156 | new_topology | 221833a23f1c | screen_failed | S2 -30 % S4 -142 % S6 -65 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | d6d208a2910b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 2b9e2d9549a6 | screen_failed | S2 -152 % S4 -427 % S6 -298 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | db50e7358ebf | screen_failed |  | - | - | - | sim_failed |
| 54 | 1 | uct-160 | new_topology | 88b1bcad8fe0 | screen_failed | S2 -6 % S4 -28 % S6 -13 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 31124af5793a | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 87e7591448eb | screen_failed | S2 -433676 % S4 -2029974 % S6 -922716 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 3b7b20f26024 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 8013807cfab6 | screen_failed | S2 -389957 % S4 -1825331 % S6 -846158 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 4690ecdda240 | screen_failed | S2 -221169 % S4 -1035258 % S6 -470572 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 98f3dc52cc1c | screen_failed | S2 -459807 % S4 -2152290 % S6 -978314 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 2d481a8b49ec | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 5fe91dffe468 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | b1b5a6583004 | screen_failed |  | - | - | - | sim_failed |
| 57 | 2 | uct-170 | new_topology | 7c986bd37a89 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | cb501d377b31 | screen_failed | S2 -366 % S4 -1711 % S6 -778 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 242d9ee5b2e3 | screen_failed | S2 -142 % S4 -665 % S6 -302 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 185872e0fbca | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | d0f1ff194a3e | screen_failed | S2 -30 % S4 -144 % S6 -67 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 33ee4286aa84 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | c67ba663a253 | screen_failed | S2 -271987 % S4 -1273133 % S6 -578696 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 864c6d2f9288 | screen_failed | S2 -443143 % S4 -2074287 % S6 -942858 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 1cf7ff77e235 | screen_failed | S2 -430829 % S4 -2016647 % S6 -916658 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | ea5753cb8b19 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | f87515bb4133 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 407636af8d94 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | f0d840d6d241 | screen_failed | S2 -460542 % S4 -2155729 % S6 -979877 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | cb0545e174c1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | d96fb3b30328 | screen_failed | S2 -13 % S4 -57 % S6 -55 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 6bdf1ce64965 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | bc0612d4451d | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | fb2e5a149427 | screen_failed | S2 -265 % S4 -1238 % S6 -563 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | b618d072364b | screen_failed | S2 -309217 % S4 -1447401 % S6 -657912 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | ab48fc637490 | screen_failed | S2 -107 % S4 -499 % S6 -234 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | b5c351ae3cee | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | e177ffcfc387 | screen_failed | S2 -272975 % S4 -1277538 % S6 -591852 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 38164f09386c | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | a27a33cd548b | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 90c33eb9e03f | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 075ac7b784d6 | screen_failed | S2 -113 % S4 -528 % S6 -246 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 91e0f3ab1104 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | b0d41b37b27c | screen_failed | S2 -410495 % S4 -1921466 % S6 -873394 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 9ed4472d867b | screen_failed | S2 -5574 % S4 -26090 % S6 -11859 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | c10b7c6799ab | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 8b0a196fb6f0 | screen_failed | S2 -299481 % S4 -1401827 % S6 -657614 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-072 | 48 | 7.13 | 7.18 | c0021 | 0/6 |
| c0051 | uct-151 | 48 | 3.02 | 6.68 | c0081 | 0/6 |

100 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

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
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 12 % |
| S2 | 19 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 6 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.0338 | <= 0.02 | -0.69 |
| search | S2 | startup | 0.474 | <= 0.4 | -0.18 |
| search | S2 | settled | 0.0236 | <= 0.02 | -0.18 |
| search | S3 | vout_max | 6.3 | <= 3.6 | -0.75 |
| search | S3 | ripple | 0.0714 | <= 0.05 | -0.43 |
| search | S3 | settled | 0.0901 | <= 0.02 | -3.50 |
| search | S4 | vout_min | 1.92 | >= 2.5 | -0.23 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0261 | <= 0.02 | -0.31 |
| search | S5 | ripple | 0.0585 | <= 0.05 | -0.17 |
| search | S5 | startup | 0.499 | <= 0.4 | -0.25 |
| search | S5 | settled | 0.0617 | <= 0.02 | -2.08 |
| search | S6 | vout_min | 2.41 | >= 2.5 | -0.03 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 2.4 | >= 2.5 | -0.04 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.031 | <= 0.02 | -0.55 |
| heldout | H2 | settled | 0.0351 | <= 0.02 | -0.76 |
| heldout | H3 | vout_max | 7.28 | <= 3.6 | -1.02 |
| heldout | H3 | ripple | 0.0821 | <= 0.05 | -0.64 |
| heldout | H3 | settled | 0.107 | <= 0.02 | -4.34 |
| heldout | H4 | vout_min | 2.29 | >= 2.5 | -0.08 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0242 | <= 0.02 | -0.21 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3529 s |
| model calls | 67 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19476 s |
| simulation wall time | 3527 s |
| screening simulations | 2403 |
| screening wall time | 2828 s |
| value sizing wall time | 529 s |
| designs proposed / invalid / duplicate | 200 / 0 / 0 |
| structures / passed the screen | 200 / 3 |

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
