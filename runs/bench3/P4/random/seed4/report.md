# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/random/seed4`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 6a981fb6cee4 | screen_failed | S2 5 % S4 -16 % S6 -38 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 5f7b4158fd68 | screen_failed | S2 -447375 % S4 -657904 % S6 -131581 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | c4f74146b6a9 | screen_failed | S2 -426717 % S4 -627529 % S6 -125510 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | a433f213b3b5 | screen_failed | S2 -493670 % S4 -725986 % S6 -152858 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 54d9f0280e6a | screen_failed | S2 -362871 % S4 -533633 % S6 -112443 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 1a8340ab2800 | screen_failed | S2 -2344 % S4 -3447 % S6 -1373 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | f08de59953b6 | screen_failed | S2 -695 % S4 -1022 % S6 -405 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 1c0d63bbdc95 | screen_failed | S2 -76 % S4 -112 % S6 -38 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | b138abbb4d19 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 15f49d121b84 | screen_failed | S2 -396966 % S4 -583773 % S6 -126550 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | adc1e8134d6e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 3767e3ba4e2e | screen_failed | S2 -12150 % S4 -17867 % S6 -3852 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 16fa85a5345d | screen_failed | S2 -60 % S4 -105 % S6 -26 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 97cdfb45c919 | screen_failed | S2 -60 % S4 -89 % S6 -30 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 6e97bf1e8728 | screen_failed | S2 -10531 % S4 -15488 % S6 -6192 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 662c88e26e19 | screen_failed | S2 -295 % S4 -433 % S6 -134 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 5873e55b3fb0 | screen_failed | S2 -1197 % S4 -1820 % S6 -779 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 050659568321 | screen_failed | S2 -660233 % S4 -970931 % S6 -194186 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 9ff0124c1381 | screen_failed | S2 -482 % S4 -782 % S6 -279 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 9902788a7ce8 | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | c880d15c9de4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 4f1dc45b7f31 | screen_failed | S2 -321119 % S4 -472234 % S6 -100308 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | abc4adac162a | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | b495c658534a | screen_failed | S2 -15 % S4 -25 % S6 -3 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | e47f34e2758c | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | f00822f1d9e6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 123af9821e72 | screen_failed | S2 -2 % S4 -3 % S6 -50 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | f1c4ff61655e | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | a95855201638 | screen_failed | S2 -617193 % S4 -907635 % S6 -181558 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 0e33feaece2d | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 5e5e3e267bdf | screen_failed | S2 -18 % S4 -27 % S6 -2 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | cb6d562f5a4d | screen_failed | S2 -638 % S4 -938 % S6 -379 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | b6ca2e7b5d00 | screen_failed | S2 -344 % S4 -504 % S6 -101 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 34b392a7fbc1 | screen_failed | S2 -636344 % S4 -935800 % S6 -187160 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 9eb913977c85 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | d3a100e84a57 | screen_failed | S2 -48436 % S4 -71230 % S6 -15346 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 9a715120e56f | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | d5738bd061b9 | screen_failed | S2 34 % S4 -8 % S6 4 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | b59327629cfc | screen_failed | S2 -378778 % S4 -557026 % S6 -120777 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | d899f79b4235 | screen_failed | S2 -2170 % S4 -3190 % S6 -638 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 5ccc1a74fa06 | screen_failed | S2 -410692 % S4 -603962 % S6 -130924 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 33acc7b01c9d | screen_failed | S2 -23 % S4 -34 % S6 -9 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 049630979329 | screen_failed | S2 -634768 % S4 -933482 % S6 -186696 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 0827e7a48e22 | screen_failed | S2 -1 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 383f204aee29 | screen_failed | S2 -656187 % S4 -964981 % S6 -192996 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 0a499b2d8076 | screen_failed | S2 -12694 % S4 -18668 % S6 -13864 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 1a9a7a209b41 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | f4fdb520bac4 | screen_failed | S2 -85 % S4 -124 % S6 -44 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 0b52195bd95e | screen_failed | S2 -364551 % S4 -536104 % S6 -116260 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | db0253dd1c4c | screen_failed | S2 -419031 % S4 -616222 % S6 -139709 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 606877f27b44 | screen_failed | S2 -419026 % S4 -616238 % S6 -139712 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | be0425a7eb5a | screen_failed | S2 -627905 % S4 -923389 % S6 -184880 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 72dcffd2704c | screen_failed | S2 -26 % S4 -38 % S6 -10 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 3a3ef5961dbd | screen_failed | S2 -52 % S4 -76 % S6 -29 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 6701e1ace581 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 6d21a6233026 | screen_failed | S2 -396004 % S4 -582356 % S6 -126245 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | fa66ea2de9a7 | screen_failed | S2 -523521 % S4 -769884 % S6 -162078 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 326e85dc8eb8 | screen_failed | S4 -87 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 03035db0f383 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 470e812e2698 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | beeca695ff29 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 1527ca8d4649 | screen_failed | S2 -19732 % S4 -29017 % S6 -11036 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 25082cda54eb | screen_failed | S2 -155805 % S4 -229127 % S6 -48837 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 4cb7e1f53ef6 | screen_failed | S2 -6 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | b4fcf7284f0e | screen_failed | S2 -23723 % S4 -34887 % S6 -8437 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 10bd29868786 | screen_failed | S2 -20 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | a87e57c05cdf | screen_failed | S2 -1 % S4 -2 % S6 0 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | efbce356d9fe | screen_failed | S2 -411135 % S4 -604610 % S6 -131044 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 8cfb7b0804d4 | screen_failed | S2 -34 % S4 -51 % S6 -17 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | f1322121e662 | screen_failed | S2 -2524 % S4 -3710 % S6 -819 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 645fcfde08ba | screen_failed | S2 -407323 % S4 -599004 % S6 -129839 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 2d1903250a10 | screen_failed | S2 -29 % S4 -42 % S6 -12 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | d9b9b1fa24f6 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 3b6da3f38dab | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | ac60f8525691 | screen_failed | S2 -58 % S4 -85 % S6 -26 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 53445722cdb6 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | c0d68660075b | screen_failed | S2 -540272 % S4 -794516 % S6 -158919 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | aeffc229c577 | screen_failed | S2 -317783 % S4 -467329 % S6 -99276 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | b56051137193 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | f20d51ed911a | screen_failed | S2 -3945 % S4 -5833 % S6 -2318 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 13302d547ebb | screen_failed | S2 -643111 % S4 -945751 % S6 -189150 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | d977bc44415e | screen_failed | S2 2 % S4 1 % S6 0 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | f3443cb8a7fa | screen_failed | S6 -180426 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 59d07c82a959 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | ac7fce9373a5 | screen_failed | S2 -625031 % S4 -919163 % S6 -183833 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 1b7cc4d0c893 | screen_failed | S2 -69234 % S4 -101826 % S6 -22237 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 56d885d35b0b | screen_failed | S2 -1153 % S4 -1697 % S6 -340 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 8041b19e45c8 | screen_failed | S2 -599242 % S4 -881238 % S6 -176248 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 4741bebab787 | screen_failed | S2 -9048 % S4 -13306 % S6 -2674 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | cd08187d780c | screen_failed | S2 -2295 % S4 -3375 % S6 -1364 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 291ca8a901e4 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 48cd6b147f12 | screen_failed | S2 -592459 % S4 -871263 % S6 -174254 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 45209a90a015 | screen_failed | S2 -250 % S4 -368 % S6 -139 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | ebfa191c85ad | screen_failed | S2 -661769 % S4 -973190 % S6 -194638 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 1c23e4f7e9ef | screen_failed | S2 -259847 % S4 -382128 % S6 -76464 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | e3d837d34d05 | screen_failed | S2 -2 % S4 -3 % S6 -50 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | dc96144dd041 | screen_failed | S2 -406631 % S4 -597990 % S6 -129642 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 15e862dbe8e6 | screen_failed | S2 -102 % S4 -150 % S6 -30 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 59d51cd33b25 | screen_failed |  | - | - | - | sim_failed |
| 34 | 1 | random-100 | new_topology | 5a3018aa17e9 | screen_failed | S2 -663390 % S4 -975573 % S6 -195115 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 975f5e3d03f9 | screen_failed | S2 -473734 % S4 -696667 % S6 -139405 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 56e0a961e17c | screen_failed | S2 -662597 % S4 -974407 % S6 -194882 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | fcb781921dd8 | screen_failed | S2 -633635 % S4 -931816 % S6 -186363 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 9c040f6af8a6 | screen_failed | S2 -77 % S4 -114 % S6 -41 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 545c50bd67e6 | screen_failed | S2 -648330 % S4 -953426 % S6 -190686 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 785b77f5f672 | screen_failed | S2 -419030 % S4 -616220 % S6 -139707 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 12e67a9ce6f1 | screen_failed | S2 -668013 % S4 -982372 % S6 -196475 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | ca8cde57f130 | screen_failed | S2 -11682 % S4 -17180 % S6 -3869 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 2c28ea284ae1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 942f80d96a71 | screen_failed | S2 -108 % S4 -192 % S6 -54 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 227b731a92bc | screen_failed | S2 -333048 % S4 -489776 % S6 -106269 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | f22187abca01 | screen_failed | S2 -582673 % S4 -856873 % S6 -171375 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 0d2f133885ac | screen_failed | S2 -635212 % S4 -934136 % S6 -186958 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 1d23e4258320 | screen_failed | S2 -124645 % S4 -183309 % S6 -56291 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | beecb28814da | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | a6aec2a0f4ee | screen_failed | S2 -1318 % S4 -1938 % S6 -390 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 48a22d367dd5 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | ed2058439150 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | be9d53f865b3 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 6bdc30f6ee26 | screen_failed | S2 -20 % S4 -29 % S6 -17 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 446b4258ce40 | screen_failed | S2 -402680 % S4 -592176 % S6 -128375 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 8704116d528d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 4971abbd68b2 | screen_failed | S2 -28 % S4 -41 % S6 -11 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 89de1664cfdb | screen_failed | S2 -20 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 050edb9decfd | screen_failed | S2 -4 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | d0b0c54b2c84 | screen_failed | S2 -664876 % S4 -977759 % S6 -195553 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 64bbb2fa603f | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 21d19a4d597c | screen_failed | S2 -644183 % S4 -947328 % S6 -189467 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 12b885d1d6b6 | screen_failed | S2 -2384 % S4 -3541 % S6 -1443 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | f836bfdb9bf3 | screen_failed | S2 -44722 % S4 -65768 % S6 -13154 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | b3a6ad884f0c | screen_failed | S2 -646205 % S4 -950301 % S6 -190060 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | d63cd4c4bf2c | screen_failed | S2 -71 % S4 -104 % S6 -21 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | cdfb01b11754 | screen_failed | S2 -3120 % S4 -4589 % S6 -1838 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 2b8c5ce611e7 | screen_failed | S2 -399343 % S4 -587279 % S6 -127307 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | c570aa432393 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | c5e8b7dacc4f | screen_failed | S2 -180 % S4 -194 % S6 -91 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 3813810faae9 | screen_failed | S2 -34 % S4 -49 % S6 -16 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 4740038edad4 | screen_failed | S2 -21 % S4 -31 % S6 -55 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | a8e7ced49423 | screen_failed | S2 -14 % S4 -21 % S6 -4 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | a9bc6fc6ed6f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 4dc35b23f51b | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | c71cf41c9391 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 70fe3708c081 | screen_failed |  | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | c3f40db7b852 | screen_failed | S2 -77 % S4 -113 % S6 -37 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 2825e1363fa6 | screen_failed | S2 -381 % S4 -561 % S6 -220 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 26f1278a4570 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 19e79bb3c86d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | d4ccaf2258f5 | screen_failed | S2 -666022 % S4 -979445 % S6 -195889 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | f01fdab24bc4 | screen_failed | S2 -1893 % S4 -2785 % S6 -593 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 1c22d5928e7b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 540087ebcb96 | screen_failed | S2 -393 % S4 -578 % S6 -225 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | aa9d9885249f | screen_failed | S2 -49 % S4 -72 % S6 -23 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | d38c9ea2c8da | screen_failed | S2 -42559 % S4 -62597 % S6 -14879 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 4517f6635ab2 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 014a958347ba | screen_failed | S2 -774 % S4 -1137 % S6 -558 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 484441155370 | screen_failed | S2 -27 % S4 -39 % S6 -10 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 2c7e6fb8b339 | screen_failed | S2 -673663 % S4 -990682 % S6 -198136 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 1e0b25e0abc6 | screen_failed | S2 -0 % S4 -0 % S6 -4 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 912e3eb4ccff | screen_failed | S2 -616611 % S4 -906781 % S6 -181366 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 49a79e00b536 | screen_failed |  | - | - | - | sim_failed |
| 54 | 2 | random-161 | new_topology | fd5990e3ff97 | screen_failed | S2 -296709 % S4 -436356 % S6 -105342 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | d366992c3713 | screen_failed | S2 -3197 % S4 -4702 % S6 -940 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 93000a579616 | screen_failed | S2 -290439 % S4 -427116 % S6 -103044 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | bdda9d741cd1 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | c9fee3276605 | screen_failed | S2 -519211 % S4 -763546 % S6 -160750 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 03af16f5c028 | screen_failed | S2 -136 % S4 -200 % S6 -79 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 3478911f1596 | screen_failed | S2 -129705 % S4 -190743 % S6 -51155 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | bad6da2896fa | screen_failed | S2 41 % S4 17 % S6 23 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 1537174215fe | screen_failed | S2 -1793 % S4 -2637 % S6 -527 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 4d53742be5b2 | screen_failed | S2 -295269 % S4 -434219 % S6 -103875 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 71e0a5772ffd | screen_failed | S2 -21 % S4 -31 % S6 -7 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 9512202aa11a | screen_failed | S2 -15 % S4 -23 % S6 -5 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 116405fb8905 | screen_failed | S2 -60 % S4 -88 % S6 -31 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 9c1e3ce25e15 | screen_failed | S2 -106 % S4 -163 % S6 -58 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | af3731a9af90 | screen_failed | S2 -10 % S4 -13 % S6 -96 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | e2c72c9a0a23 | screen_failed | S2 -1473 % S4 -2167 % S6 -907 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 7c7f6eaf0660 | screen_failed | S2 -123354 % S4 -181402 % S6 -46672 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | a1112dbf68a6 | screen_failed | S2 -62665 % S4 -92164 % S6 -18475 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 11b289210002 | screen_failed | S2 -658831 % S4 -968869 % S6 -193774 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | a557e8a56689 | screen_failed | S2 -407615 % S4 -599432 % S6 -129932 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 3043809fe4ac | screen_failed | S2 -20 % S4 -30 % S6 -53 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | c596a0c2bae1 | screen_failed | S2 -54 % S4 -80 % S6 -17 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | a06b7fec170a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 809b13acf99a | screen_failed | S2 -456099 % S4 -670734 % S6 -140139 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 5589054cf9c8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | d312cc2e3041 | screen_failed | S2 -6 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 787a84ef3a14 | screen_failed | S2 -307335 % S4 -451968 % S6 -95401 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 1a3535e37124 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 378d2f8e3f44 | screen_failed | S2 -664210 % S4 -976779 % S6 -195356 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 32e17f2b7334 | screen_failed |  | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 4885d53345a4 | screen_failed | S2 -627884 % S4 -923359 % S6 -184672 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | a6f9ad77369d | screen_failed | S2 -108 % S4 -156 % S6 -60 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 0f17ac54db59 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 126addf90575 | screen_failed | S2 -629924 % S4 -926359 % S6 -185272 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | bfa2ccfaaaad | screen_failed | S2 -648066 % S4 -953039 % S6 -190609 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 8f858512fff4 | screen_failed | S2 -74 % S4 -109 % S6 -22 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | ea3cb71f9214 | screen_failed | S2 -662366 % S4 -974067 % S6 -194813 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 3d7867cc72d4 | screen_failed | S2 -579479 % S4 -852174 % S6 -170543 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 27c2d34cb397 | screen_failed | S2 -417814 % S4 -614432 % S6 -132619 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | ed2411444c68 | screen_failed | S2 -442681 % S4 -651002 % S6 -130846 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | ded79c2f2248 | screen_failed | S2 -160 % S4 -234 % S6 -143 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | af5879ec1a9a | screen_failed | S2 -54396 % S4 -79994 % S6 -15999 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | bc6a0baa1662 | screen_failed | S2 -636794 % S4 -936462 % S6 -187293 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 718b48bc174b | screen_failed | S2 -642521 % S4 -944883 % S6 -188977 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 019085f587f5 | screen_failed | S2 -602588 % S4 -886159 % S6 -177232 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 6737fa7b5b32 | screen_failed | S2 152 % S4 169 % S6 29 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 247604dcf47c | screen_failed | S2 -543397 % S4 -799113 % S6 -160104 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 729c0eeb6533 | screen_failed | S2 -442034 % S4 -650050 % S6 -136906 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | a8454575ba04 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 9074e3f543e8 | screen_failed | S2 -846 % S4 -1246 % S6 -249 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 1990439ca90c | screen_failed | S2 -28 % S4 -53 % S6 -59 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 4d16424ce3a1 | screen_failed | S2 -611358 % S4 -899057 % S6 -179812 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 3e854d761749 | screen_failed | S2 -493701 % S4 -726030 % S6 -152984 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 51ca0930d3e9 | screen_failed | S2 -58 % S4 -84 % S6 -18 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 3c3504f6a4e4 | screen_failed | S2 -414395 % S4 -609404 % S6 -121884 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | a0b560f5cf38 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 2b7eafc1b623 | screen_failed | S2 -663824 % S4 -976212 % S6 -195242 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 7a59075ee78e | screen_failed | S2 -444020 % S4 -652970 % S6 -130594 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 86cefe9de8f8 | screen_failed | S2 -419679 % S4 -617175 % S6 -139998 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | e0e3937126bf | screen_failed | S2 -2 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 06478a8bfec5 | screen_failed | S2 -462 % S4 -616 % S6 -238 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 0f7ba96ada7a | screen_failed | S2 -322097 % S4 -473674 % S6 -97185 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | bd205e3432cd | screen_failed | S2 -2823 % S4 -4152 % S6 -1009 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | f4a400ae693e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | d79f98f5dd7a | screen_failed | S2 -48980 % S4 -72030 % S6 -14589 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 74327c9f3201 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 3b6b42b50714 | screen_failed | S2 -361 % S4 -531 % S6 -207 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | c0ecfaf2b744 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | a5c4ef55ceb1 | screen_failed | S2 -598109 % S4 -879572 % S6 -175922 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | fdf1ad892099 | screen_failed | S2 -610942 % S4 -898445 % S6 -180638 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | c71c5e11970e | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 2f4e8dee7a26 | screen_failed | S2 -405465 % S4 -596271 % S6 -129249 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 2e3888979d35 | screen_failed | S2 -259 % S6 -141 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | d5f14636d2eb | screen_failed | S2 -593 % S4 -871 % S6 -342 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | 8893f801ba9a | screen_failed | S2 -691 % S4 -1017 % S6 -230 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | 173536e0e4ad | screen_failed | S2 -522365 % S4 -768184 % S6 -161721 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | ac4dca56eaeb | screen_failed | S2 -4426 % S4 -6509 % S6 -1304 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 91a7073b6181 | screen_failed | S2 -3570 % S4 -5250 % S6 -2094 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | f4ed20b3edc1 | screen_failed | S2 -240 % S4 -317 % S6 -109 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | 93082a3d3918 | screen_failed | S2 -549575 % S4 -808199 % S6 -161652 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | 460e7be41c45 | screen_failed | S2 -529841 % S4 -779178 % S6 -156510 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 23d6226f199d | screen_failed | S2 -25 % S4 -35 % S6 -8 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 2256e58446b4 | screen_failed | S2 -653977 % S4 -961731 % S6 -192346 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | 7db5ed6d0995 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 4046c565ea8b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | 52c8b90994b6 | screen_failed | S2 -631 % S4 -927 % S6 -187 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | c766875daa30 | screen_failed | S2 -602573 % S4 -886137 % S6 -177812 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | 2112eaaa47c8 | screen_failed | S2 -123 % S4 -181 % S6 -113 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | cd417ed2743d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | aa11870afb29 | screen_failed | S2 -4 % S4 -5 % S6 -5 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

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
| S1 | 38 % |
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
| wall time | 3439 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20090 s |
| simulation wall time | 3438 s |
| screening simulations | 2994 |
| screening wall time | 3288 s |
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
