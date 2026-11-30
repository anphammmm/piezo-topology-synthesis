# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/random/seed4`. Stop reason: **time_budget**. Selected design: **c0011** (random-206).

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
| 1 | 1 | random-001 | new_topology | 6a981fb6cee4 | screen_failed | S2 5 % S4 -31 % S6 -12 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 5f7b4158fd68 | screen_failed | S2 -98686 % S4 -657904 % S6 -217108 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | c4f74146b6a9 | screen_failed | S2 -94132 % S4 -627554 % S6 -207092 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | a433f213b3b5 | screen_failed | S2 -108898 % S4 -725986 % S6 -246743 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 54d9f0280e6a | screen_failed | S2 -80045 % S4 -533633 % S6 -181446 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 1a8340ab2800 | screen_failed | S2 -1030 % S4 -6865 % S6 -2265 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | f08de59953b6 | screen_failed | S2 -302 % S4 -2016 % S6 -666 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 1c0d63bbdc95 | screen_failed | S2 -29 % S4 -193 % S6 -63 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | b138abbb4d19 | screen_failed | S2 -4 % S4 -26 % S6 -9 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 15f49d121b84 | screen_failed | S2 -87566 % S4 -583773 % S6 -201810 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | adc1e8134d6e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 3767e3ba4e2e | screen_failed | S2 -2680 % S4 -17867 % S6 -6155 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 16fa85a5345d | screen_failed | S2 -22 % S4 -148 % S6 -53 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 97cdfb45c919 | screen_failed | S2 -22 % S4 -150 % S6 -49 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 6e97bf1e8728 | screen_failed | S2 -4642 % S4 -30947 % S6 -10213 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 662c88e26e19 | screen_failed | S2 -65 % S4 -433 % S6 -156 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 5873e55b3fb0 | screen_failed | S2 -517 % S4 -3434 % S6 -1230 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 050659568321 | screen_failed | S2 -145640 % S4 -970931 % S6 -320407 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 9ff0124c1381 | screen_failed | S2 -209 % S4 -1393 % S6 -491 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 9902788a7ce8 | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | c880d15c9de4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 4f1dc45b7f31 | screen_failed | S2 -70835 % S4 -472234 % S6 -161302 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | abc4adac162a | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | b495c658534a | screen_failed | S2 -2 % S4 -25 % S6 -6 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | e47f34e2758c | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | f00822f1d9e6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 123af9821e72 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | f1c4ff61655e | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | a95855201638 | screen_failed | S2 -136166 % S4 -907774 % S6 -299566 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 0e33feaece2d | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 5e5e3e267bdf | screen_failed | S2 -4 % S4 -27 % S6 -6 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | cb6d562f5a4d | screen_failed | S2 -277 % S4 -1849 % S6 -619 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | b6ca2e7b5d00 | screen_failed | S2 -76 % S4 -502 % S6 -167 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 34b392a7fbc1 | screen_failed | S2 -140370 % S4 -935800 % S6 -308814 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 9eb913977c85 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | d3a100e84a57 | screen_failed | S2 -10684 % S4 -71230 % S6 -24479 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 9a715120e56f | screen_failed | S2 -4 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | d5738bd061b9 | screen_failed | S2 15 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | b59327629cfc | screen_failed | S2 -83554 % S4 -557027 % S6 -192587 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | d899f79b4235 | screen_failed | S2 -479 % S4 -3190 % S6 -1053 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 5ccc1a74fa06 | screen_failed | S2 -90611 % S4 -604076 % S6 -208802 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 33acc7b01c9d | screen_failed | S2 -5 % S4 -35 % S6 -12 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 049630979329 | screen_failed | S2 -140022 % S4 -933482 % S6 -308049 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 0827e7a48e22 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 383f204aee29 | screen_failed | S2 -144747 % S4 -964981 % S6 -318444 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 0a499b2d8076 | screen_failed | S2 -2802 % S4 -18670 % S6 -14503 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 1a9a7a209b41 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | f4fdb520bac4 | screen_failed | S2 -33 % S4 -218 % S6 -72 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 0b52195bd95e | screen_failed | S2 -80416 % S4 -536106 % S6 -185370 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | db0253dd1c4c | screen_failed | S2 -92433 % S4 -616222 % S6 -218769 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 606877f27b44 | screen_failed | S2 -92435 % S4 -616272 % S6 -218780 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | be0425a7eb5a | screen_failed | S2 -138508 % S4 -923389 % S6 -304804 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 72dcffd2704c | screen_failed | S2 -7 % S4 -48 % S6 -16 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 3a3ef5961dbd | screen_failed | S2 -19 % S4 -124 % S6 -42 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 6701e1ace581 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 6d21a6233026 | screen_failed | S2 -87354 % S4 -582351 % S6 -201321 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | fa66ea2de9a7 | screen_failed | S2 -115483 % S4 -769884 % S6 -261641 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 326e85dc8eb8 | screen_failed | S4 -145 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 03035db0f383 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 470e812e2698 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | beeca695ff29 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 1527ca8d4649 | screen_failed | S2 -4360 % S4 -29061 % S6 -14365 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 25082cda54eb | screen_failed | S2 -34366 % S4 -229129 % S6 -78419 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 4cb7e1f53ef6 | screen_failed | S2 -1 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | b4fcf7284f0e | screen_failed | S2 -5233 % S4 -34888 % S6 -12880 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 10bd29868786 | screen_failed | S2 -4 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | a87e57c05cdf | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | efbce356d9fe | screen_failed | S2 -90691 % S4 -604605 % S6 -208994 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 8cfb7b0804d4 | screen_failed | S2 -11 % S4 -73 % S6 -25 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | f1322121e662 | screen_failed | S2 -558 % S4 -3713 % S6 -1297 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 645fcfde08ba | screen_failed | S2 -89850 % S4 -599004 % S6 -207062 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 2d1903250a10 | screen_failed | S2 -9 % S4 -58 % S6 -19 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | d9b9b1fa24f6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 3b6da3f38dab | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | ac60f8525691 | screen_failed | S2 -21 % S4 -140 % S6 -44 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 53445722cdb6 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | c0d68660075b | screen_failed | S2 -119188 % S4 -794527 % S6 -262215 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | aeffc229c577 | screen_failed | S2 -70100 % S4 -467331 % S6 -159633 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | b56051137193 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | f20d51ed911a | screen_failed | S2 -1739 % S4 -11580 % S6 -3839 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 13302d547ebb | screen_failed | S2 -141863 % S4 -945751 % S6 -312098 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | d977bc44415e | screen_failed | S2 1 % S4 0 % S6 1 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | f3443cb8a7fa | screen_failed | S6 -297703 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 59d07c82a959 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | ac7fce9373a5 | screen_failed | S2 -137874 % S4 -919163 % S6 -303324 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 1b7cc4d0c893 | screen_failed | S2 -15289 % S4 -101876 % S6 -35375 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 56d885d35b0b | screen_failed | S2 -254 % S4 -1697 % S6 -560 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 8041b19e45c8 | screen_failed | S2 -132186 % S4 -881238 % S6 -290809 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 4741bebab787 | screen_failed | S2 -2006 % S4 -13370 % S6 -4412 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | cd08187d780c | screen_failed | S2 -1011 % S4 -6743 % S6 -2241 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 291ca8a901e4 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 48cd6b147f12 | screen_failed | S2 -130691 % S4 -871272 % S6 -287520 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 45209a90a015 | screen_failed | S2 -104 % S4 -695 % S6 -229 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | ebfa191c85ad | screen_failed | S2 -145978 % S4 -973189 % S6 -321153 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 1c23e4f7e9ef | screen_failed | S2 -57348 % S4 -382315 % S6 -126165 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | e3d837d34d05 | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | dc96144dd041 | screen_failed | S2 -89710 % S4 -598094 % S6 -206745 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 15e862dbe8e6 | screen_failed | S2 -22 % S4 -150 % S6 -49 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 59d51cd33b25 | screen_failed |  | - | - | - | sim_failed |
| 34 | 1 | random-100 | new_topology | 5a3018aa17e9 | screen_failed | S2 -146336 % S4 -975573 % S6 -321939 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 975f5e3d03f9 | screen_failed | S2 -104500 % S4 -696668 % S6 -229930 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 56e0a961e17c | screen_failed | S2 -146161 % S4 -974407 % S6 -321554 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | fcb781921dd8 | screen_failed | S2 -139772 % S4 -931816 % S6 -307499 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 9c040f6af8a6 | screen_failed | S2 -30 % S4 -199 % S6 -67 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 545c50bd67e6 | screen_failed | S2 -143014 % S4 -953426 % S6 -314631 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 785b77f5f672 | screen_failed | S2 -92433 % S4 -616220 % S6 -218771 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 12e67a9ce6f1 | screen_failed | S2 -147356 % S4 -982372 % S6 -324183 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | ca8cde57f130 | screen_failed | S2 -2623 % S4 -17490 % S6 -6090 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 2c28ea284ae1 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 942f80d96a71 | screen_failed | S2 -7 % S4 -250 % S6 -37 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 227b731a92bc | screen_failed | S2 -73485 % S4 -489897 % S6 -169418 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | f22187abca01 | screen_failed | S2 -128531 % S4 -856873 % S6 -282768 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 0d2f133885ac | screen_failed | S2 -140218 % S4 -934789 % S6 -308481 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 1d23e4258320 | screen_failed | S2 -27532 % S4 -183547 % S6 -78778 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | beecb28814da | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | a6aec2a0f4ee | screen_failed | S2 -291 % S4 -1938 % S6 -640 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 48a22d367dd5 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | ed2058439150 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | be9d53f865b3 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 6bdc30f6ee26 | screen_failed | S2 -4 % S4 -30 % S6 -15 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 446b4258ce40 | screen_failed | S2 -88832 % S4 -592212 % S6 -204721 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 8704116d528d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 4971abbd68b2 | screen_failed | S2 -8 % S4 -54 % S6 -18 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 89de1664cfdb | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 050edb9decfd | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | d0b0c54b2c84 | screen_failed | S2 -146664 % S4 -977759 % S6 -322661 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 64bbb2fa603f | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 21d19a4d597c | screen_failed | S2 -142101 % S4 -947331 % S6 -312622 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 12b885d1d6b6 | screen_failed | S2 -1067 % S4 -7110 % S6 -2363 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | f836bfdb9bf3 | screen_failed | S2 -9865 % S4 -65768 % S6 -21703 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | b3a6ad884f0c | screen_failed | S2 -142545 % S4 -950301 % S6 -313599 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | d63cd4c4bf2c | screen_failed | S2 -16 % S4 -107 % S6 -35 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | cdfb01b11754 | screen_failed | S2 -1378 % S4 -9188 % S6 -3035 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 2b8c5ce611e7 | screen_failed | S2 -88096 % S4 -587294 % S6 -203030 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | c570aa432393 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | c5e8b7dacc4f | screen_failed | S2 -74 % S4 -202 % S6 -135 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 3813810faae9 | screen_failed | S2 -10 % S4 -68 % S6 -23 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 4740038edad4 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | a8e7ced49423 | screen_failed | S2 -3 % S4 -21 % S6 -7 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | a9bc6fc6ed6f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 4dc35b23f51b | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | c71cf41c9391 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 70fe3708c081 | screen_failed |  | - | - | - | sim_failed |
| 48 | 3 | random-144 | new_topology | c3f40db7b852 | screen_failed | S2 -28 % S4 -186 % S6 -61 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 2825e1363fa6 | screen_failed | S2 -164 % S4 -1092 % S6 -361 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 26f1278a4570 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 19e79bb3c86d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | d4ccaf2258f5 | screen_failed | S2 -146917 % S4 -979445 % S6 -323217 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | f01fdab24bc4 | screen_failed | S2 -418 % S4 -2785 % S6 -953 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 1c22d5928e7b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 540087ebcb96 | screen_failed | S2 -169 % S4 -1128 % S6 -372 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | aa9d9885249f | screen_failed | S2 -17 % S4 -115 % S6 -38 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | d38c9ea2c8da | screen_failed | S2 -11004 % S4 -73359 % S6 -24404 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 4517f6635ab2 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 014a958347ba | screen_failed | S2 -323 % S4 -2153 % S6 -832 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 484441155370 | screen_failed | S2 -8 % S4 -46 % S6 -17 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 2c7e6fb8b339 | screen_failed | S2 -148602 % S4 -990682 % S6 -326925 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 1e0b25e0abc6 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 912e3eb4ccff | screen_failed | S2 -136025 % S4 -906831 % S6 -299254 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 49a79e00b536 | screen_failed |  | - | - | - | sim_failed |
| 54 | 2 | random-161 | new_topology | fd5990e3ff97 | screen_failed | S2 -65461 % S4 -436395 % S6 -160932 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | d366992c3713 | screen_failed | S2 -705 % S4 -4702 % S6 -1552 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 93000a579616 | screen_failed | S2 -64067 % S4 -427116 % S6 -157454 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | bdda9d741cd1 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | c9fee3276605 | screen_failed | S2 -114535 % S4 -763564 % S6 -259495 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 03af16f5c028 | screen_failed | S2 -56 % S4 -375 % S6 -128 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 3478911f1596 | screen_failed | S2 -28612 % S4 -190743 % S6 -74805 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | bad6da2896fa | screen_failed | S2 7 % S4 -5 % S6 9 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 1537174215fe | screen_failed | S2 -395 % S4 -2637 % S6 -870 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 4d53742be5b2 | screen_failed | S2 -65136 % S4 -434238 % S6 -159236 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 71e0a5772ffd | screen_failed | S2 -5 % S4 -31 % S6 -10 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 9512202aa11a | screen_failed | S2 -3 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 116405fb8905 | screen_failed | S2 -22 % S4 -147 % S6 -49 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 9c1e3ce25e15 | screen_failed | S2 -43 % S4 -302 % S6 -96 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | af3731a9af90 | screen_failed | S2 -2 % S4 -10 % S6 -29 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | e2c72c9a0a23 | screen_failed | S2 -645 % S4 -4303 % S6 -1433 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 7c7f6eaf0660 | screen_failed | S2 -27228 % S4 -181522 % S6 -69323 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | a1112dbf68a6 | screen_failed | S2 -13850 % S4 -92274 % S6 -30486 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 11b289210002 | screen_failed | S2 -145330 % S4 -968869 % S6 -319727 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | a557e8a56689 | screen_failed | S2 -89916 % S4 -599432 % S6 -207212 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 3043809fe4ac | screen_failed | S2 -4 % S4 -30 % S6 -23 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | c596a0c2bae1 | screen_failed | S2 -12 % S4 -80 % S6 -27 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | a06b7fec170a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 809b13acf99a | screen_failed | S2 -100615 % S4 -670767 % S6 -226454 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 5589054cf9c8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | d312cc2e3041 | screen_failed | S2 -2 % S4 -7 % S6 -4 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 787a84ef3a14 | screen_failed | S2 -67890 % S4 -452594 % S6 -153927 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 1a3535e37124 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 378d2f8e3f44 | screen_failed | S2 -146517 % S4 -976779 % S6 -322337 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 32e17f2b7334 | screen_failed | S2 -147819 % S4 -985463 % S6 -325203 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 4885d53345a4 | screen_failed | S2 -138504 % S4 -923359 % S6 -304709 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | a6f9ad77369d | screen_failed | S2 -41 % S4 -130 % S6 -99 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 0f17ac54db59 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 126addf90575 | screen_failed | S2 -138954 % S4 -926359 % S6 -305698 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | bfa2ccfaaaad | screen_failed | S2 -142956 % S4 -953039 % S6 -314503 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 8f858512fff4 | screen_failed | S2 -16 % S4 -109 % S6 -36 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | ea3cb71f9214 | screen_failed | S2 -146110 % S4 -974067 % S6 -321442 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 3d7867cc72d4 | screen_failed | S2 -127829 % S4 -852176 % S6 -281261 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 27c2d34cb397 | screen_failed | S2 -92165 % S4 -614432 % S6 -211878 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | ed2411444c68 | screen_failed | S2 -97925 % S4 -652835 % S6 -215603 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | ded79c2f2248 | screen_failed | S2 -37 % S4 -243 % S6 -107 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | af5879ec1a9a | screen_failed | S2 -11999 % S4 -79994 % S6 -26398 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | bc6a0baa1662 | screen_failed | S2 -140469 % S4 -936462 % S6 -309033 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 718b48bc174b | screen_failed | S2 -141733 % S4 -944887 % S6 -311813 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 019085f587f5 | screen_failed | S2 -132924 % S4 -886159 % S6 -292433 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 6737fa7b5b32 | evaluated | S2 68 % S4 112 % S6 115 % | c0001 | 0/6 | 0.15 | sim_failed / underpower / overvoltage / ripple |
| 69 | 3 | random-207 | new_topology | 247604dcf47c | screen_failed | S2 -131837 % S4 -878913 % S6 -290046 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 729c0eeb6533 | screen_failed | S2 -93575 % S4 -623830 % S6 -212068 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | a8454575ba04 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 9074e3f543e8 | screen_failed | S2 -181 % S4 -1205 % S6 -397 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 1990439ca90c | screen_failed | S2 -11 % S4 -79 % S6 -39 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 4d16424ce3a1 | screen_failed | S2 -139379 % S4 -929196 % S6 -306635 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 3e854d761749 | screen_failed | S2 -99276 % S4 -661839 % S6 -225026 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 51ca0930d3e9 | screen_failed | S2 -14 % S4 -85 % S6 -29 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 3c3504f6a4e4 | screen_failed | S2 -99179 % S4 -661192 % S6 -218197 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | a0b560f5cf38 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 2b7eafc1b623 | screen_failed | S2 -146548 % S4 -976985 % S6 -322405 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 7a59075ee78e | screen_failed | S2 -118999 % S4 -793326 % S6 -261798 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 86cefe9de8f8 | screen_failed | S2 -92877 % S4 -619178 % S6 -219615 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-206 | 40 | 0.15 | 8.77 | c0011 | 0/6 |

42 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0011**: random-206 (origin size, topology 6737fa7b5b32)

```
D1 D 0 out DSCH
S1 S pzp n2 ctrl=G1
D2 D pzn n2 DZ33
D3 D n2 out DSCH
D4 D pzn n2 DZ33
D5 D n1 out DSI
D6 D 0 n2 DSI
S2 S pzp pzn ctrl=G1
D7 D n1 n2 DSI
D8 D 0 pzp DSCH
S3 S pzn n2 ctrl=G1
G1 SYNC ton=0.0003s phase=0.112 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1 | 3.4 | 3.64e+03 | 0.0079 | 8.79 | 48.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 0.798 | 2.75 | 2.98e+03 | 0.00803 | 12.2 | 48 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 2.81 | 9.08 | 9.14e+03 | 0.00713 | 9.75 | 194 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 0.578 | 2.11 | 2.39e+03 | 0.00891 | 1.08 | 17.5 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.06 | 3.55 | 3.79e+03 | 0.00979 | 6.81 | 40.3 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 0.876 | 2.9 | 3.15e+03 | 0.0081 | 6.45 | 40.3 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.658 | 2.34 | 2.64e+03 | 0.00857 | 2.85 | 23.8 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.09 | 3.69 | 3.87e+03 | 0.00647 | 15.4 | 65.2 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 3.4 | 11.2 | 1.14e+04 | 0.00612 | 3.24 | 280 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 0.857 | 2.83 | 3.04e+03 | 0.00794 | 9.87 | 46.9 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0011: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1 | >= 1.8 | -0.44 |
| search | S1 | ripple | 3.64 | <= 0.02 | -181.07 |
| search | S2 | vout_min | 0.798 | >= 1.8 | -0.56 |
| search | S2 | ripple | 2.98 | <= 0.02 | -148.24 |
| search | S3 | vout_max | 9.08 | <= 3.6 | -1.52 |
| search | S3 | ripple | 9.14 | <= 0.02 | -456.05 |
| search | S4 | vout_min | 0.578 | >= 1.8 | -0.68 |
| search | S4 | ripple | 2.39 | <= 0.02 | -118.72 |
| search | S5 | vout_min | 1.06 | >= 1.8 | -0.41 |
| search | S5 | ripple | 3.79 | <= 0.02 | -188.29 |
| search | S6 | vout_min | 0.876 | >= 1.8 | -0.51 |
| search | S6 | ripple | 3.15 | <= 0.02 | -156.26 |
| heldout | H1 | vout_min | 0.658 | >= 1.8 | -0.63 |
| heldout | H1 | ripple | 2.64 | <= 0.02 | -130.82 |
| heldout | H2 | vout_min | 1.09 | >= 1.8 | -0.39 |
| heldout | H2 | vout_max | 3.69 | <= 3.6 | -0.03 |
| heldout | H2 | ripple | 3.87 | <= 0.02 | -192.26 |
| heldout | H3 | vout_max | 11.2 | <= 3.6 | -2.11 |
| heldout | H3 | ripple | 11.4 | <= 0.02 | -566.53 |
| heldout | H4 | vout_min | 0.857 | >= 1.8 | -0.52 |
| heldout | H4 | ripple | 3.04 | <= 0.02 | -150.92 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3872 s |
| model calls | 74 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3042 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22685 s |
| simulation wall time | 3870 s |
| screening simulations | 2622 |
| screening wall time | 2853 s |
| value sizing wall time | 629 s |
| designs proposed / invalid / duplicate | 219 / 0 / 0 |
| structures / passed the screen | 219 / 1 |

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
