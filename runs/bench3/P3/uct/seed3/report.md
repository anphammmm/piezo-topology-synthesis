# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/uct/seed3`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 3751bce9583c | screen_failed | S2 -201 % S4 -648 % S6 -287 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | ef380a7b65fd | screen_failed | S2 -2685332 % S4 -8687840 % S6 -4412839 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | c76da0c21c10 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 3df6ef5d7cae | screen_failed | S2 -190 % S4 -618 % S6 -280 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | a81ce398cb97 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | ddb99146920f | screen_failed | S2 -31 % S4 -87 % S6 -48 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 51559473af9e | screen_failed | S2 -6656256 % S4 -21534946 % S6 -9788612 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | bdc82c3c6a7c | screen_failed | S2 -6711883 % S4 -21714917 % S6 -9870419 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 7c523acc11ed | screen_failed | S2 -22 % S4 -70 % S6 -424 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | c62718b39d16 | screen_failed | S2 -14962 % S4 -48391 % S6 -23058 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | c183073019b8 | screen_failed | S2 -976 % S4 -3158 % S6 -1435 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 76fd40974576 | screen_failed | S2 -424 % S4 -1368 % S6 -621 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 6051a2afefa4 | screen_failed | S2 -3416 % S4 -11024 % S6 -5012 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | ffdc8d25ecb3 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 7ff0ddbe798a | screen_failed | S2 -1403 % S4 -4461 % S6 -2062 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 054b81b8109f | screen_failed | S2 -6102924 % S4 -19744755 % S6 -8974889 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | d901bea34393 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | d186abb9db15 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 972f9de4c386 | screen_failed | S2 -31 % S4 -89 % S6 -50 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 7762e13eb494 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | b26588af73fb | screen_failed | S2 -2359970 % S4 -7635197 % S6 -3470544 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | f59a7381ead8 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 1f0155f49c69 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 525bc940962e | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 5fd93a368b97 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 029a88a8c915 | screen_failed | S2 -6234872 % S4 -20171646 % S6 -9168932 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 9109381a50a7 | screen_failed | S2 -236 % S4 -747 % S6 -342 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 7821be0d02a4 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 8724798a507a | screen_failed | S2 -2 % S4 -33 % S6 -5 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 74498e3bb02a | screen_failed | S2 -204 % S4 -662 % S6 -531 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | b7f45a345ae5 | screen_failed | S2 -3251 % S4 -10042 % S6 -5548 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | ed125937f68e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | c702f7ab7085 | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | b93e5582e6f2 | screen_failed | S2 -6618058 % S4 -21411363 % S6 -9732438 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 0224954e8d8c | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 415b2b1dc3c4 | screen_failed | S2 -1262811 % S4 -4085566 % S6 -1857075 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 6f632814c698 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 23ea50deeb2d | screen_failed | S2 -2 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 4d56b0d28637 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 9cd480a0262a | screen_failed | S2 -23 % S4 -46 % S6 -25 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | cae1ba7c668b | screen_failed | S2 -655 % S4 -2117 % S6 -991 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 743b0bdf5d58 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 3c62b949384d | screen_failed | S2 -5789043 % S4 -18729255 % S6 -8513298 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 785e25798c53 | screen_failed | S2 -1338 % S4 -4348 % S6 -2331 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | d57463dc4460 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 495e7d2bc557 | screen_failed | S2 -6628465 % S4 -21445035 % S6 -9747743 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 023c65ba3379 | screen_failed | S2 -6585648 % S4 -21306508 % S6 -9684777 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 80b2944859f8 | screen_failed | S2 -6615723 % S4 -21403809 % S6 -9729004 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | c4043b7eb58e | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 95619752be29 | screen_failed | S2 -3021276 % S4 -9774716 % S6 -5119590 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 49501e36a88e | screen_failed | S2 -415 % S4 -1271 % S6 -626 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | c5fb61cccc57 | screen_failed | S2 -7625 % S4 -24669 % S6 -11226 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | b4d8f4ee14a5 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 6364d2581dd9 | screen_failed | S2 -5003 % S4 -16179 % S6 -7353 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | abece1941d60 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | e5bc58e34776 | screen_failed | S2 -6239 % S4 -20184 % S6 -9494 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 8c91d8068107 | screen_failed | S2 -180321 % S4 -583391 % S6 -265178 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 23f38b90d29e | screen_failed | S2 -1367642 % S4 -4424713 % S6 -2398936 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 73b6c361d88e | screen_failed | S2 -10 % S4 -31 % S6 -14 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 0e126769b554 | screen_failed | S2 -6429200 % S4 -20800353 % S6 -9454706 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 26e1de248c6c | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 217e2acbfdfd | screen_failed | S2 -682 % S4 -2199 % S6 -1391 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | a672f8a806cb | screen_failed | S2 -203 % S4 -643 % S6 -344 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 960ef09f8d06 | screen_failed | S2 -198 % S4 -642 % S6 -292 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 2ca0c492273f | screen_failed | S2 -3262724 % S4 -10555872 % S6 -4977935 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | dda083e77ddf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 28e0be5d727c | screen_failed | S2 -2036001 % S4 -6587061 % S6 -3355493 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | b0e97000977b | screen_failed | S2 -9648 % S4 -31176 % S6 -15831 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 0c5debc210c0 | screen_failed | S2 -4689608 % S4 -15172260 % S6 -7103320 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 16a4064cec5d | screen_failed | S2 -49 % S4 -139 % S6 -64 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | dbadbb0743cc | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 0d66ac73e1d7 | screen_failed | S2 -77 % S4 -249 % S6 -131 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 21641d04c6ea | screen_failed | S2 -34203 % S4 -110658 % S6 -51790 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | f3d42d04dad9 | screen_failed | S2 -844 % S4 -2732 % S6 -1642 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 0916256a0ac1 | screen_failed | S2 -8527 % S4 -27587 % S6 -12926 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 5114b6d0bb50 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 376355e350c5 | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | dd17476490a4 | screen_failed | S2 -1206 % S4 -3901 % S6 -1773 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 9d0f23055c4b | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 477afeab70fb | screen_failed | S2 -3216879 % S4 -10407551 % S6 -4896562 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 9cd5c8d8fadd | screen_failed | S2 -2555818 % S4 -8268822 % S6 -3758556 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 08b0a25de6cf | screen_failed | S2 -5106 % S4 -16519 % S6 -7742 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | e5598147e8b4 | screen_failed | S2 -176360 % S4 -570574 % S6 -259352 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 34f57646889f | screen_failed | S2 -20877 % S4 -67544 % S6 -30702 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 6b956d683ba4 | screen_failed | S2 -9678 % S4 -31311 % S6 -14232 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | d708aa50ba00 | screen_failed | S2 -230 % S4 -736 % S6 -336 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | c5232b7a86e1 | screen_failed | S2 -27844 % S4 -90083 % S6 -40947 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 44be1a66badc | screen_failed | S2 -21 % S4 -68 % S6 -62 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 88a0e39a95c3 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 1c52b4d4a67e | screen_failed | S2 -14215 % S4 -45988 % S6 -21810 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 12837e2fe639 | screen_failed | S2 -191 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | e21c29e863f7 | screen_failed | S2 -6537643 % S4 -21151197 % S6 -9614180 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 72562a4f6ad7 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 200e4625c44b | screen_failed | S2 -3511 % S4 -11358 % S6 -5161 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 889d707b8df2 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 3ba4c06d89dd | screen_failed | S2 -3621 % S4 -11716 % S6 -5325 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 424ee0e76c27 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 84cd8d261d88 | screen_failed | S2 -3070746 % S4 -9934767 % S6 -4674766 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | a4325fff226d | screen_failed | S2 -5430604 % S4 -17569602 % S6 -8195130 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 15862ec2d63e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | d22589d8da8c | screen_failed | S2 -20 % S4 -66 % S6 -422 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | ba4bf612d93f | screen_failed | S2 -344 % S4 -1117 % S6 -942 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 14a62ceae6d3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | b1dd3e31528c | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 898173b6e632 | screen_failed | S2 -3025 % S4 -9788 % S6 -4467 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | ebd2eb443152 | screen_failed | S2 -3079690 % S4 -9963702 % S6 -4688401 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 1f79e962221e | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 0b52c81fd558 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 539215b089f6 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 8e8f2e27e237 | screen_failed | S2 -4418769 % S4 -14296016 % S6 -6498189 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | c39f0c89a85f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | b4eb6d223495 | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 1ba26bd1ba74 | screen_failed | S2 -2452 % S4 -7937 % S6 -4028 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | edf282aac382 | screen_failed | S2 -1 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 6d7eff610fa0 | screen_failed | S2 -6574471 % S4 -21270348 % S6 -9668340 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | b596c9f1a8b0 | screen_failed | S2 -214 % S4 -689 % S6 -319 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 5796846758a1 | screen_failed | S2 -190 % S4 -614 % S6 -280 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 97886d30e3e1 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 5a1fd1621876 | screen_failed | S2 -450 % S4 -1455 % S6 -661 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 3ea8f2bcb0ad | screen_failed | S2 -11 % S4 -25 % S6 -15 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | c298f846d15c | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 6cd80fc8e648 | screen_failed | S2 -1326 % S4 -4289 % S6 -1949 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 4b0189dab912 | screen_failed | S2 -1287 % S4 -4161 % S6 -3945 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | e9d3cd9e43bc | screen_failed | S2 -479 % S4 -1556 % S6 -1100 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 1126973646de | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 3ef38b3b4c6b | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | c2a84f927997 | screen_failed | S2 -39 % S4 -110 % S6 -57 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 6869ffe7f80c | screen_failed | S2 -58 % S4 -189 % S6 -477 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 7b34b1da6e79 | screen_failed | S2 -1519166 % S4 -4914976 % S6 -2304652 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 4af542e893cb | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 7df8f5588336 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | cddd90135e23 | screen_failed | S2 -519357 % S4 -1680273 % S6 -794509 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | cf5fa592fc16 | screen_failed | S2 -1265 % S4 -2636 % S6 -1625 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 0e4c090db55f | screen_failed | S2 -15345 % S4 -49648 % S6 -23332 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 6bd74a460f1b | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 3479f354d825 | screen_failed | S2 -2143004 % S4 -6933247 % S6 -3532040 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 69a2b2165a26 | screen_failed | S2 -2800 % S4 -9058 % S6 -4117 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | bf64714ab6ce | screen_failed | S2 -9495 % S4 -30712 % S6 -14044 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | a595642a2452 | screen_failed | S2 -93755 % S4 -303326 % S6 -137876 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 489a3d9056a7 | screen_failed | S2 -2033 % S4 -6576 % S6 -2989 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 5d14fb1d596e | screen_failed | S2 -20587 % S4 -66596 % S6 -30275 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 4aea49bdd30c | screen_failed | S2 -1839 % S4 -5952 % S6 -2730 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 2334c06917ce | screen_failed | S2 -214 % S4 -687 % S6 -317 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 2afdb63b07f5 | screen_failed | S2 -1717 % S4 -5550 % S6 -2496 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 23239e6ef7d0 | screen_failed | S2 -4488307 % S4 -14520993 % S6 -6600457 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 80fbb80bfc56 | screen_failed | S2 -20 % S4 -66 % S6 -422 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 524ab6f5fce5 | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 8c07bd6073ef | screen_failed | S2 -215 % S4 -653 % S6 -315 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 26a9f9cb08c3 | screen_failed | S2 -191 % S4 -619 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | dc51e2dbbb89 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | ad42528f7ce9 | screen_failed | S2 -5193140 % S4 -16801022 % S6 -7864795 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 1585948f6484 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | fb31fba35c10 | screen_failed | S2 -192 % S4 -621 % S6 -318 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 0e08b7765f46 | screen_failed | S2 -2849533 % S4 -9218946 % S6 -4338911 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 3f27e2e5fe8e | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 2257778bd5fa | screen_failed | S2 -1095 % S4 -3332 % S6 -1655 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 98f30768fccb | screen_failed | S2 -2 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | fd1643c9be39 | screen_failed | S2 -1304 % S4 -4204 % S6 -1720 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | f91ae23c2af1 | screen_failed | S4 -109396 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | d0b3d080b31d | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 07db4941ab3c | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 7b9b6429f5dc | screen_failed | S2 -217 % S4 -716 % S6 -314 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 4d03eebbc134 | screen_failed | S2 -51 % S4 -163 % S6 -467 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | f7fa7abe880a | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 40c4dabbae2e | screen_failed | S2 -63403 % S4 -205140 % S6 -93254 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 1b90f20e519a | screen_failed | S2 -63 % S4 -190 % S6 -484 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | c69535674fe3 | screen_failed | S2 -193 % S4 -623 % S6 -301 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 9f085d887ac1 | screen_failed | S2 -9184 % S4 -29715 % S6 -13507 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | cb69313bbcfe | screen_failed | S2 -205 % S4 -671 % S6 -319 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | ec0d9aff1a75 | screen_failed | S2 -1695 % S4 -5485 % S6 -2559 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 6afa7a87b493 | screen_failed | S2 -3995000 % S4 -12924999 % S6 -5875000 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | cbe3f5b5f939 | screen_failed | S2 -3184 % S4 -10296 % S6 -4642 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 5e8857635b2c | screen_failed | S2 -3023967 % S4 -9783422 % S6 -4603756 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 1110e9b9fd48 | screen_failed | S2 -217 % S4 -690 % S6 -316 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 417b257f4a4c | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 1bee874d7a82 | screen_failed | S2 -6605468 % S4 -21370631 % S6 -9713923 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | ae525e7311fa | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | d923a9144ce1 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | cac833989ae4 | screen_failed | S2 -491026 % S4 -1588612 % S6 -722096 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 424976d45703 | screen_failed | S2 -549 % S4 -1752 % S6 -949 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | cd8504363d35 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | c09aa215e03c | screen_failed | S2 -1307 % S4 -4228 % S6 -1922 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | bbe4c5158a14 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 3201ee51f4a8 | screen_failed | S2 -1 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 866429c1e87b | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 065b33eb90f2 | screen_failed | S2 -3297 % S4 -10665 % S6 -4850 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 29b93b02cb96 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 4c1078b03aa4 | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 3e9a7cd1ff75 | screen_failed | S2 -4724719 % S4 -15285857 % S6 -7000120 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | f77e650a7893 | screen_failed |  | - | - | - | sim_failed |
| 64 | 2 | uct-191 | new_topology | 25ba861f2608 | screen_failed | S2 -6409407 % S4 -20736247 % S6 -9425605 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 74f9c1248519 | screen_failed | S2 -5347743 % S4 -17301521 % S6 -8098699 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 8d500865af3c | screen_failed | S2 -1125 % S4 -3639 % S6 -1658 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 5030947de4a4 | screen_failed | S2 -684769 % S4 -2215433 % S6 -1041809 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 0f8f026a2255 | screen_failed | S2 -2 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 09d94d3dcb0a | screen_failed | S2 -4397453 % S4 -14227054 % S6 -6468682 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 55b7c3fe85bc | screen_failed | S2 -194 % S4 -631 % S6 -286 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 2b03831e8c80 | screen_failed | S2 -210 % S4 -679 % S6 -700 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | f94cda9601aa | screen_failed | S2 -7517 % S4 -24382 % S6 -11071 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | d545434de88b | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 4db59a6edfef | screen_failed | S2 -184215 % S4 -595988 % S6 -270907 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 3556858fe38f | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 93be7cbdf316 | screen_failed | S2 -187 % S4 -609 % S6 -276 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | 58a09a793362 | screen_failed | S2 -208 % S4 -673 % S6 -698 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 6bfa386d5b44 | screen_failed | S2 -3527 % S4 -11412 % S6 -5187 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | cddf794b045b | screen_failed | S2 -6245385 % S4 -20205656 % S6 -9184389 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 641abcd76e02 | screen_failed | S2 -50449 % S4 -163218 % S6 -74190 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | aa4ddd773e8f | screen_failed | S2 -5339071 % S4 -17273481 % S6 -8085575 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 37364aeb532d | screen_failed | S2 -5750 % S4 -18604 % S6 -8697 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | ece1933002db | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | ae868cf6c727 | screen_failed | S2 -754948 % S4 -2442478 % S6 -1110217 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 31c880ffe0a1 | screen_failed | S2 -1154 % S4 -3735 % S6 -1804 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 28d78cb83848 | screen_failed |  | - | - | - | sim_failed |
| 72 | 1 | uct-214 | new_topology | 39cf851212cd | screen_failed | S2 -240 % S4 -842 % S6 -869 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | d305f0f697b6 | screen_failed | S2 -202 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 0402f3d4b9f5 | screen_failed | S2 -192 % S4 -620 % S6 -299 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | c8cdcef319ba | screen_failed | S2 -3453 % S4 -10525 % S6 -5564 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 678b4710fe15 | screen_failed | S2 274 % S4 -393 % S6 463 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | fae02224ba08 | screen_failed | S2 -2707440 % S4 -8759365 % S6 -4449104 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 90893293df93 | screen_failed |  | - | - | - | sim_failed |
| 74 | 2 | uct-221 | new_topology | a0ed3cb353b8 | screen_failed | S2 -331 % S4 -1071 % S6 -490 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | ab908c30160b | screen_failed | S2 -192 % S4 -622 % S6 -283 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | b3a860b40f8a | screen_failed | S2 -1141795 % S4 -3694044 % S6 -2093007 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | a716a208a745 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 9b8d5097de6d | screen_failed | S2 -5787489 % S4 -18724228 % S6 -8511014 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 74c657879bba | screen_failed | S2 -232 % S4 -740 % S6 -338 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 35d55f6733c0 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | b1d2363cde78 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | cbcda44a3803 | screen_failed | S2 -1 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 5f06c317fdc2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | 99a84d8b5d9e | screen_failed | S2 -18 % S4 -59 % S6 -419 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | aeda824ad81a | screen_failed | S2 51 % S4 -112 % S6 -45 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | 22652f8e9c4a | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | 3c8c81fe19de | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | 06c3f9e86d61 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | 083b45ae2acf | screen_failed | S2 -369 % S4 -1345 % S6 -424 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | 8dd5f17b207b | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | 62908089e489 | screen_failed | S2 -8 % S4 -16 % S6 -8 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | d0b14ab3e3f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | e33bee67a7a8 | screen_failed | S2 -635 % S4 -2047 % S6 -951 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | f8cf8818d84c | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | 1e17bdeb5e28 | screen_failed | S2 -796 % S4 -2575 % S6 -1181 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | 7ce43c3e8f30 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | 8719481af741 | screen_failed | S2 -1296 % S4 -4170 % S6 -1959 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 7d98545cfdad | screen_failed | S2 -1985 % S4 -6423 % S6 -2943 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | 3a1e5d9209af | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | 992f41a0b74d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | f34ea2489e3e | screen_failed | S2 -209 % S4 -678 % S6 -700 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | a20ebc88da8a | screen_failed | S2 -5353083 % S4 -17318796 % S6 -8106715 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | b164b30df315 | screen_failed | S2 -3515836 % S4 -11374764 % S6 -5327567 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | 6ec2f91dad5d | screen_failed |  | - | - | - | sim_failed |
| 84 | 3 | uct-252 | new_topology | c3258c77ed4a | screen_failed | S2 -272 % S4 -878 % S6 -791 % | - | - | - | underpower |
| 85 | 1 | uct-253 | new_topology | fc85ba980638 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 85 | 2 | uct-254 | new_topology | 0f7416b71b69 | screen_failed | S2 -3314 % S4 -10723 % S6 -4874 % | - | - | - | underpower |
| 85 | 3 | uct-255 | new_topology | 473236449395 | screen_failed | S2 -353 % S4 -1143 % S6 -537 % | - | - | - | underpower |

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
| 85 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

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
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |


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
| search | S1 | vout_min | 0.56 | >= 1.8 | -0.69 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.558 | >= 1.8 | -0.69 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | settled | 0.0449 | <= 0.02 | -1.24 |
| search | S4 | vout_min | 0.334 | >= 1.8 | -0.81 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 0.573 | >= 1.8 | -0.68 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 0.459 | >= 1.8 | -0.75 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.447 | >= 1.8 | -0.75 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 0.716 | >= 1.8 | -0.60 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | settled | 0.0539 | <= 0.02 | -1.69 |
| heldout | H4 | vout_min | 0.438 | >= 1.8 | -0.76 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2307 s |
| model calls | 85 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3170 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14285 s |
| simulation wall time | 2305 s |
| screening simulations | 3000 |
| screening wall time | 2135 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 255 / 0 / 0 |
| structures / passed the screen | 255 / 0 |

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
