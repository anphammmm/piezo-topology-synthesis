# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/sa/seed7`. Stop reason: **sim_budget**. Selected design: **c0081** (sa-195).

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
| S1 | search | nominal (weak) | 12 | 100 | 25 | 1e+04 | 27 |
| S2 | search | heavy load | 12 | 100 | 25 | 6.8e+03 | 27 |
| S3 | search | strong excitation, light load | 40 | 100 | 25 | 2.2e+04 | 27 |
| S4 | search | weakest excitation | 8 | 100 | 25 | 2.2e+04 | 27 |
| S5 | search | low frequency | 10 | 80 | 25 | 1e+04 | 27 |
| S6 | search | Cp +20 %, hot | 12 | 100 | 30 | 1e+04 | 60 |
| H1 | held-out | weak, mid load | 10 | 100 | 25 | 1.5e+04 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 15 | 120 | 21.2 | 6.8e+03 | 27 |
| H3 | held-out | strong excitation, open load, cold | 50 | 100 | 25 | 1e+05 | -20 |
| H4 | held-out | warm, heavy load | 12 | 100 | 25 | 6.8e+03 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | sa-001 | new_topology | 8462338318ec | screen_failed | S2 -2958116 % S4 -9570374 % S6 -4503793 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 047d56b7e0ab | screen_failed | S2 -60 % S4 -194 % S6 -89 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 8d85f3765471 | screen_failed | S2 -3739 % S4 -12091 % S6 -5490 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 462e44dcd78e | screen_failed | S2 -6660340 % S4 -21548158 % S6 -9794617 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 9cebf49885c8 | screen_failed | S2 -58 % S4 -188 % S6 -85 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 79290cde4493 | screen_failed | S2 -45 % S4 -146 % S6 -67 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 9e59ed455ef9 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | a8a08ff9fce2 | screen_failed | S2 -63 % S4 -205 % S6 -94 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | e9082de82153 | screen_failed | S2 -107 % S4 -345 % S6 -158 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 2d6a61f8a91c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 0c743b0bcadc | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 5cb298cda43d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 4e6524ede12a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | d3a5cb1e97b1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 47b90a4e5450 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 8da2aaf29326 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 6ed59ba66148 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 9f05b59852e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 16bd1cf322f0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 4b2a47229c92 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 6b7e22cf21cb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 1d3d64d059d1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 8dc2f04f8ffb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 8c3d413b06ce | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | bf065a6241e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 3263b2f2ef50 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | a8e82b690d0a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | f334ff037eee | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 9e9e3b0f0d85 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 74ac395bff87 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 19254f0c56ff | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | f9aa839fb2ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | a20352fb1fec | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 93a9736693b7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | c2f57329b565 | screen_failed | S2 -196338 % S4 -635211 % S6 -288732 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 64e34486c85f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 5f7153e45b15 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 9de9d2a609f8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 56423cf13f19 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | cdbf6b28908f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 2353aa9dcbe2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | d8894badaf69 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 6fa1e898058b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | e1de4dcf9a21 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 4a58552ebf3a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 5ffa6b2be631 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | f65ba7568a90 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | f3bdd750922d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | a166910f7334 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 14e27b482cd3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 08c89c897911 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 0d0251141214 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 3364c6468a4b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | e9027fff49d0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | a69a616d3745 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 162b235c930c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 6ffc099e5f33 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 52f2581d625a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 4e9d1a892731 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 54b8b000bebe | screen_failed | S2 -0 % S4 -4 % S6 2 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | b7d588f79b60 | screen_failed | S2 -4 % S4 -13 % S6 -3 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 5725f56e0a39 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 046e6cbe702b | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 17e4fa5a303f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 957f36c28c81 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | ad438c56aea5 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | d9a90df36c2c | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 7fec7477d5fb | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 21629f959d09 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 9d5658a4092d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | cc041242ccdb | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 6efb8bd5cdc0 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | fe51cf1b13f6 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | d5b2626fa699 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 2c791bf8e701 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 8b85769af34d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 03d3d1bbd4f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 0c665d1383d0 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | ef8d0752666b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | f3683e23d233 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 68fb084f2625 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 38aaa26d818c | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | da7def1f537e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 5b5c9b1e74cb | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 680f54fa1c97 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 512c7a7e8e1f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 5436404623cb | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 78c0f55e0c89 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 9b882b5d04f4 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 47e365b86340 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | b8ae37e7b6ad | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 2701cf7ba1b4 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | e3856cd84d44 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 590fd96b5de5 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | bb4d6aec465a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 8dbb6e9e6d5b | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 37feac01ec1d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | ea283e82d16b | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 697510fb2ec5 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | d4c387c5970b | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 4a4090a0cb7c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 934db33c8d11 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 0a583bb4260f | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 289aee58c716 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 23bdb122f37d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 916412ed0808 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 0aebbc40b02d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 997d029b48e6 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | fbbc00285449 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 10b46eefbea4 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | be94188aa677 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 69ed0e5e6be3 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 2d13257fad5e | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 113a894fe2f2 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 10b81c8563b9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | f2b4b0cb917c | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | e1a9361b046c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 6812be91908d | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 51514cf7f02d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 059314410a39 | screen_failed | S2 1 % S4 2 % S6 10 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 2469d9bb9c32 | screen_failed | S2 1 % S4 1 % S6 5 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 6eff71988799 | screen_failed | S2 1 % S4 2 % S6 5 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 2380cfbd0667 | screen_failed | S2 5 % S4 11 % S6 41 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 0c140cf81896 | screen_failed | S2 6 % S4 14 % S6 38 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | baeee2e2b31f | screen_failed | S2 5 % S4 12 % S6 35 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 05e1353bb95a | screen_failed | S2 6 % S4 10 % S6 21 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 2d6d5e0f67c9 | screen_failed | S2 6 % S4 13 % S6 33 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 954ada5d3809 | screen_failed | S2 -2 % S4 -5 % S6 72 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | efbdd80cbf91 | screen_failed | S2 5 % S4 12 % S6 43 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 317491617a2d | screen_failed | S2 5 % S4 11 % S6 28 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | cd7695ce2735 | screen_failed | S2 4 % S4 8 % S6 29 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | ce0738fb4d14 | screen_failed | S2 7 % S4 15 % S6 33 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 6e56d794fa95 | screen_failed | S2 -185 % S4 -602 % S6 -249 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 01d388c58bfe | screen_failed | S2 4 % S4 10 % S6 23 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | a8e9846b4795 | screen_failed | S2 4 % S4 10 % S6 40 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 7bc7461226a0 | screen_failed | S2 5 % S4 12 % S6 43 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 8e4b64611da6 | screen_failed | S2 5 % S4 12 % S6 36 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 874aaecc0211 | screen_failed | S2 2 % S4 6 % S6 32 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 6b7176031f39 | screen_failed | S2 3 % S4 6 % S6 4 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 6c67b9f1614e | screen_failed | S2 7 % S4 15 % S6 44 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | ede0155be12c | screen_failed | S2 5 % S4 12 % S6 31 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 87a6d07ace2c | screen_failed | S2 -21 % S4 -69 % S6 -422 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | cae1d08b403d | screen_failed | S2 8 % S4 17 % S6 35 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | af7637b3d348 | screen_failed | S2 4 % S4 9 % S6 31 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 3ba2662bc33b | screen_failed | S2 8 % S4 17 % S6 44 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 5b104c8fec80 | screen_failed | S2 8 % S4 17 % S6 47 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 00411e00e4d7 | screen_failed | S2 4 % S4 9 % S6 31 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 46b68b195261 | screen_failed | S2 8 % S4 17 % S6 41 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 3801b89eca5b | screen_failed | S2 6 % S4 12 % S6 32 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 214abc5b14b5 | screen_failed | S2 4 % S4 9 % S6 31 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 50ea66b5929e | screen_failed | S2 4 % S4 9 % S6 31 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | bba64330a25a | screen_failed | S2 8 % S4 17 % S6 41 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | f8b05b270b14 | screen_failed | S2 4 % S4 9 % S6 31 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 8b4e0b07e4bf | screen_failed | S2 7 % S4 14 % S6 32 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | b24549244f12 | screen_failed | S2 4 % S4 9 % S6 40 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 91ebcaba41ee | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 26ecf916859c | screen_failed | S2 6 % S4 13 % S6 46 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | fc8c0b919eed | screen_failed | S2 -21 % S4 -72 % S6 -440 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 577eea2478d2 | screen_failed | S2 5 % S4 11 % S6 27 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 8208ade3f704 | screen_failed | S2 5 % S4 10 % S6 35 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 9bfad9dcc346 | screen_failed | S2 6 % S4 14 % S6 37 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | c4dd99075598 | screen_failed | S2 6 % S4 12 % S6 38 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | e044c8d61271 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 01270987ab11 | screen_failed | S2 6 % S4 13 % S6 41 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 5657f69ca5a4 | screen_failed | S2 -22 % S4 -73 % S6 -441 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | c1c99f9acd9d | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | d1b766861e8e | screen_failed | S2 9 % S4 18 % S6 40 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | a11295bb2e17 | screen_failed | S2 27 % S4 61 % S6 27 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 84d5d0fda0d6 | screen_failed | S2 17 % S4 37 % S6 22 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | 9aa23ad647da | screen_failed | S2 -23 % S4 -73 % S6 -442 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 9c468120be8d | screen_failed | S2 27 % S4 70 % S6 53 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | bea8ed48a375 | screen_failed | S2 13 % S4 27 % S6 17 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | f0d9cc034dad | screen_failed | S2 27 % S4 61 % S6 27 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | d6151ed3b6ee | screen_failed | S2 29 % S4 72 % S6 49 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | ed4255e611de | screen_failed | S2 28 % S4 59 % S6 27 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 7edd82c8f665 | screen_failed | S2 28 % S4 69 % S6 38 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | cd52c8855a68 | screen_failed | S2 15 % S4 34 % S6 15 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | 89e445e30cd0 | screen_failed | S2 12 % S4 26 % S6 14 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | 769815878332 | screen_failed | S2 -6 % S4 -19 % S6 -10 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 7cfa13a3d39a | screen_failed | S2 25 % S4 53 % S6 24 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 871e0ce5382b | screen_failed | S2 -19 % S4 -67 % S6 -56 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | e62536221c74 | evaluated | S2 87 % S4 66 % S6 116 % | c0001 | 1/6 | 21.18 | underpower |
| 61 | 3 | sa-183 | new_topology | af6a3e5e409d | screen_failed | S2 27 % S4 61 % S6 27 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | 7c5d3f681f28 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | 17eeb419fa34 | evaluated | S2 92 % S4 86 % S6 288 % | c0010 | 0/6 | 10.17 | underpower / not_settled |
| 62 | 3 | sa-186 | new_topology | 66534f83474c | evaluated | S2 81 % S4 81 % S6 223 % | c0011 | 0/6 | 9.59 | underpower / not_settled |
| 63 | 1 | sa-187 | new_topology | f6d9c3ea28d8 | screen_failed | S2 -11 % S4 -22 % S6 -12 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | 2de3b480a40a | evaluated | S2 92 % S4 112 % S6 176 % | c0020 | 0/6 | 9.39 | underpower / not_settled / ripple |
| 63 | 3 | sa-189 | new_topology | 637f2bb0c7a9 | evaluated | S2 84 % S4 73 % S6 116 % | c0021 | 1/6 | 19.48 | underpower / ripple |
| 64 | 1 | sa-190 | new_topology | 9e13d10d0389 | evaluated | S2 78 % S4 65 % S6 108 % | c0030 | 0/6 | 9.08 | underpower / not_settled |
| 64 | 2 | sa-191 | new_topology | 6f5a89a35a46 | evaluated | S2 77 % S4 50 % S6 115 % | c0031 | 1/6 | 19.46 | underpower / ripple |
| 64 | 3 | sa-192 | new_topology | ecd6686c8602 | screen_failed | S2 13 % S4 28 % S6 21 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | 97d2ae4b1e65 | evaluated | S2 75 % S4 61 % S6 104 % | c0040 | 0/6 | 10.20 | underpower / not_settled |
| 65 | 2 | sa-194 | new_topology | 968eb319bb15 | screen_failed | S2 71 % S4 37 % S6 87 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | 8ef020a62a65 | evaluated | S2 96 % S4 62 % S6 118 % | c0041 | 1/6 | 21.25 | underpower |
| 66 | 1 | sa-196 | new_topology | af2f9c531c89 | evaluated | S2 73 % S4 57 % S6 102 % | c0050 | 0/6 | -4.28 | underpower / overvoltage / ripple |
| 66 | 2 | sa-197 | new_topology | 168a405862b9 | screen_failed | S2 64 % S4 36 % S6 77 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | 05f57386f5eb | screen_failed | S2 -26 % S4 -82 % S6 -448 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | d9461a1e42f2 | screen_failed | S2 12 % S4 26 % S6 14 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | 2a7807ab47ea | screen_failed | S2 28 % S4 63 % S6 95 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | 31663414ef8a | evaluated | S2 83 % S4 70 % S6 106 % | c0059 | 1/6 | 19.33 | underpower / ripple |
| 68 | 1 | sa-202 | new_topology | 085b687f3b44 | screen_failed | S2 67 % S4 43 % S6 90 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | 09b020a587cd | evaluated | S2 263 % S4 328 % S6 246 % | c0068 | 0/6 | -5.02 | underpower / overvoltage / ripple |
| 68 | 3 | sa-204 | new_topology | c83b12dd6b11 | screen_failed | S2 45 % S4 46 % S6 64 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | f06201dc0fa2 | evaluated | S2 280 % S4 224 % S6 457 % | c0077 | 0/6 | 9.21 | underpower / overvoltage / ripple |
| 69 | 2 | sa-206 | new_topology | add545f8df59 | screen_failed | S2 79 % S4 42 % S6 93 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | c4b29a9da7d3 | screen_failed | S2 13 % S4 27 % S6 14 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-182 | 48 | 21.18 | 21.26 | c0046 | 1/6 |
| c0041 | sa-195 | 24 | 21.25 | 21.29 | c0081 | 1/6 |

86 designs evaluated on the search conditions, 13 distinct structures (excluding the reference).

## Selected design

**c0081**: sa-195 (origin size, topology 8ef020a62a65)

```
C1 C n1 n2 1.11e-08
C2 C n1 n5 4.31e-08
C3 C n2 n4 5.7e-09
L1 L n2 pzn 5.77e-05
D1 D 0 n3 DSI
C4 C pzp 0 1.6e-07
D2 D pzp n6 DZ33
D3 D n3 pzp DSI
D4 D n1 pzn DSCH
D5 D n4 pzn DSCH
C5 C pzp out 1.13e-05
D6 D n5 n3 DZ33
D7 D 0 pzn DSCH
D8 D n6 n7 DZ33
C6 C n7 n3 9.05e-10
D9 D n2 n5 DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.346 | 0.351 | 9.23 | - | 0.012 | 0.111 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.318 | 0.321 | 7.55 | - | 0.0148 | 0.122 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 3.49 | 3.5 | 15.1 | 0.0438 | 0.555 | 1.36 | ok | ok | ok | ok | ok |
| S4 | 0.193 | 0.196 | 5.84 | - | 0.0017 | 0.0423 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.381 | 0.387 | 11.4 | - | 0.0145 | 0.123 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.25 | 0.269 | 40.3 | - | 0.00626 | 0.484 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.253 | 0.256 | 6.47 | - | 0.00427 | 0.0644 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.543 | 0.548 | 9.34 | - | 0.0434 | 0.223 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 4.43 | 4.43 | 12.1 | 0.0332 | 0.196 | 1.01 | ok | **FAIL** | ok | ok | ok |
| H4 | 0.288 | 0.324 | 77 | - | 0.0123 | 0.974 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0081: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 100 % |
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
| search | S1 | vout_min | 0.346 | >= 1.8 | -0.81 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.318 | >= 1.8 | -0.82 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | vout_min | 0.193 | >= 1.8 | -0.89 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 0.381 | >= 1.8 | -0.79 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 0.25 | >= 1.8 | -0.86 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.253 | >= 1.8 | -0.86 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 0.543 | >= 1.8 | -0.70 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 4.43 | <= 3.6 | -0.23 |
| heldout | H4 | vout_min | 0.288 | >= 1.8 | -0.84 |
| heldout | H4 | ripple | 0.077 | <= 0.05 | -0.54 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2589 s |
| model calls | 70 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17349 s |
| simulation wall time | 2586 s |
| screening simulations | 2487 |
| screening wall time | 1673 s |
| value sizing wall time | 564 s |
| designs proposed / invalid / duplicate | 207 / 0 / 0 |
| structures / passed the screen | 207 / 13 |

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
