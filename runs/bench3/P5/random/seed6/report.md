# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/random/seed6`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 835b235dec51 | screen_failed | S2 -135 % S4 -896 % S6 -296 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | eb3c5094776e | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 977946b9a845 | screen_failed | S2 -87 % S4 -578 % S6 -191 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | b9ddbcab0fc0 | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 8ce09a646ffa | screen_failed | S2 -24976 % S4 -166507 % S6 -54950 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | eec1254b9e8d | screen_failed | S2 -186 % S4 -1167 % S6 -449 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | fa6c7b10f333 | screen_failed | S2 -48070 % S4 -320466 % S6 -118526 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 2e1314fe97a6 | screen_failed | S2 -151 % S4 -1008 % S6 -368 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 19ef87fe298f | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | f5390652b735 | screen_failed | S2 -1 % S4 -6 % S6 -28 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 8990a4f265a9 | screen_failed | S2 3 % S4 -25 % S6 2 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | e64f6a68fe9a | screen_failed | S2 -81508 % S4 -543383 % S6 -184224 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | a92f231a9657 | screen_failed | S2 -146451 % S4 -976342 % S6 -322193 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 3beb5bd080da | screen_failed | S2 -145681 % S4 -971205 % S6 -320498 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 91d0450e8ead | screen_failed | S2 -2 % S4 -12 % S6 -17 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | b73654c3cd0e | screen_failed | S2 -89800 % S4 -598669 % S6 -206919 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | fb592508ffdb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 8543019895d0 | screen_failed | S2 -12270 % S4 -81798 % S6 -36372 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | b038693635b8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 5a6d09bf60ed | screen_failed | S2 -191 % S4 -1271 % S6 -419 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | f313e2690655 | screen_failed | S2 -136373 % S4 -909153 % S6 -300020 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 4e84644a38f9 | screen_failed | S2 -50514 % S4 -336759 % S6 -115141 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 97856381a203 | screen_failed | S2 -28746 % S4 -191639 % S6 -65880 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | f1a9f31f7ccf | screen_failed | S2 -14 % S4 -96 % S6 -32 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 9aa486709ec6 | screen_failed | S2 -18354 % S4 -122359 % S6 -40378 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 6edc3fc17925 | screen_failed | S2 -15 % S4 -74 % S6 -35 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | ef7cf433e828 | screen_failed | S2 -195 % S4 -1298 % S6 -456 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | aa52186dda65 | screen_failed | S2 -135631 % S4 -904206 % S6 -298389 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | b134f07327ac | screen_failed | S2 -116257 % S4 -775045 % S6 -263391 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 38412ed63400 | screen_failed | S2 -15 % S4 -67 % S6 -46 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 0dd1ad7f1e9d | screen_failed | S2 -1888 % S4 -12587 % S6 -4154 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 4ad43afc4a35 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 3a6273fdc7c0 | screen_failed | S2 -126 % S4 -838 % S6 -277 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 0a10cb28e556 | screen_failed | S2 -143115 % S4 -954107 % S6 -314852 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | f07e52f4611f | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 767939e7372d | screen_failed | S2 -146901 % S4 -979340 % S6 -323182 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 2dd6be6b7553 | screen_failed | S2 -118398 % S4 -789320 % S6 -260476 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 119a3499e1fe | screen_failed | S2 -180 % S4 -1198 % S6 -395 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 87e430fdd66f | screen_failed | S2 -48071 % S4 -320471 % S6 -118527 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 1c13d6914044 | screen_failed | S2 -12 % S4 -77 % S6 -27 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 21e7e165bdb2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 5f462d549645 | screen_failed | S2 -86596 % S4 -577309 % S6 -199565 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 69c7b0c3e1ef | screen_failed | S2 -147457 % S4 -983046 % S6 -324405 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | b7f85c8b7ea7 | screen_failed | S2 0 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 2a07a7d62297 | screen_failed |  | - | - | - | sim_failed |
| 16 | 1 | random-046 | new_topology | cc5a8de7f52f | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | ed6cd06ed1c4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | b23d479f6671 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 65b524a775d4 | screen_failed |  | - | - | - | sim_failed |
| 17 | 2 | random-050 | new_topology | 031e03a5f781 | screen_failed | S2 -2551 % S4 -17000 % S6 -5794 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 1fbed6c8fb5b | screen_failed | S2 -66606 % S4 -444041 % S6 -151687 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 32bf1bac3992 | screen_failed | S2 -144759 % S4 -965061 % S6 -318469 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 287c81a9ec9f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 908256246e15 | screen_failed | S2 -124314 % S4 -828760 % S6 -273491 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 31978a3b4413 | screen_failed | S2 -145557 % S4 -970381 % S6 -320226 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 3a57dded1827 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | f506c4664eb2 | screen_failed | S2 -3 % S4 -25 % S6 -8 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 80f0788fb850 | screen_failed | S2 -45693 % S4 -304623 % S6 -112662 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | d37996656ab3 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 6a39151899c1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | a4eef860b642 | screen_failed | S2 -128333 % S4 -855551 % S6 -282332 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 98d3d871d939 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 0179b443d0c3 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 7f2c4f09a2a4 | screen_failed | S2 -137758 % S4 -918385 % S6 -303193 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 4b2b95b8e72b | screen_failed | S2 -3208 % S4 -21388 % S6 -7084 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 72f1855b5f64 | screen_failed | S2 -68055 % S4 -453697 % S6 -154988 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | d229ba987d65 | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | c66bf998fc58 | screen_failed | S2 -6 % S4 -38 % S6 -13 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | eb766fee7548 | screen_failed | S2 -11138 % S4 -74313 % S6 -30794 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 55e9fe63c4d2 | screen_failed | S2 -16 % S4 -109 % S6 -49 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 6200961a68c9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | bc97cec1a8e6 | screen_failed | S2 -58 % S4 -384 % S6 -126 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 6bb6e457bbac | screen_failed | S2 -140320 % S4 -935469 % S6 -308705 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | f82d6a6758a8 | screen_failed | S2 -65739 % S4 -438262 % S6 -161426 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 89bc761c6d61 | screen_failed | S2 -65447 % S4 -436316 % S6 -160904 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 33bcfb4557d5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | e3e507740f0b | screen_failed | S2 -146305 % S4 -975365 % S6 -321871 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | f496533fced3 | screen_failed | S2 -81036 % S4 -540236 % S6 -183690 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 1a11648aeda3 | screen_failed | S2 -1489 % S4 -9929 % S6 -3277 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 3c6612642b5e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 545d25ac19e3 | screen_failed | S2 -66 % S4 -440 % S6 -145 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 8fe02dbe3db7 | screen_failed | S2 -1786 % S4 -11905 % S6 -3994 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 1bfb50bbe018 | screen_failed | S2 -117763 % S4 -785080 % S6 -266777 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 5ec13ff40994 | screen_failed | S2 -3395 % S4 -22635 % S6 -7470 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | a0bf9c7bd4af | screen_failed | S2 -146451 % S4 -976343 % S6 -322194 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 08cd13e85226 | screen_failed | S2 -144612 % S4 -964082 % S6 -318147 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 6a887dda17a4 | screen_failed | S2 -135172 % S4 -901146 % S6 -297378 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 7d6cd58c0084 | screen_failed | S2 -25313 % S4 -168751 % S6 -69329 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | a42a60ec66d5 | screen_failed | S2 -1847 % S4 -12313 % S6 -4064 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 08c5e6221a5d | screen_failed | S2 -196 % S4 -1304 % S6 -430 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 89d6ca0c4967 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 0aaec78a4ccf | screen_failed | S2 -59 % S4 -395 % S6 -159 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 2d3f33d15384 | screen_failed | S2 -96205 % S4 -641369 % S6 -211693 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 481b5ba6ce40 | screen_failed | S2 -146960 % S4 -979733 % S6 -323312 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | d1a4b6c2d4f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 12df07ec4d24 | screen_failed | S2 -10 % S4 -58 % S6 -21 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 74effce40577 | screen_failed | S2 -85037 % S4 -566925 % S6 -192753 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 77ca02a27bc3 | screen_failed | S2 -117674 % S4 -784493 % S6 -266593 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | d852fd5fc8b2 | screen_failed | S2 -1232 % S4 -8212 % S6 -2824 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | 82ea267adc20 | screen_failed | S2 -5 % S4 -31 % S6 -11 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | fb73f719943b | screen_failed | S2 -123539 % S4 -823592 % S6 -271785 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | f868e5d3a220 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 273624310295 | screen_failed | S2 -100549 % S4 -670273 % S6 -227854 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 6b428b19dc87 | screen_failed | S2 -145992 % S4 -973279 % S6 -321182 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 779757be7ec2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 89570ff52524 | screen_failed | S2 -65446 % S4 -436308 % S6 -160901 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 56ac6e567aad | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 797ac07c9997 | screen_failed | S2 -146884 % S4 -979229 % S6 -323146 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 4e205ea28edd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 9f02eb1b326c | screen_failed | S2 -123370 % S4 -822457 % S6 -271413 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 87b1dbd10fea | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | a816d35f9afc | screen_failed | S2 -118842 % S4 -792280 % S6 -261453 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | e98c51b9e5ab | screen_failed | S2 -845 % S4 -5630 % S6 -1858 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 0dbec3576600 | screen_failed | S2 -17270 % S4 -115134 % S6 -38000 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 0ae6bd91ed6f | screen_failed | S2 -11 % S4 -76 % S6 -26 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 5dfd6d9b2597 | screen_failed | S2 -11042 % S4 -73614 % S6 -24293 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 768d2d33d284 | screen_failed | S2 -142132 % S4 -947544 % S6 -312690 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | 73375177e371 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 1fc92aa70d76 | screen_failed | S2 -140825 % S4 -938834 % S6 -309817 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 6e9ed7f9eeca | screen_failed | S2 -8 % S4 -59 % S6 -18 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 9ee92b7dffde | screen_failed | S2 -72241 % S4 -481687 % S6 -166569 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 23d7360e576f | screen_failed | S2 -27 % S4 -180 % S6 -61 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 960e2a195cd4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 791b6575528a | screen_failed | S2 -88654 % S4 -591023 % S6 -204310 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | b7eee6887964 | screen_failed | S2 -140321 % S4 -935471 % S6 -308706 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | f05662ad9b13 | screen_failed | S2 -118685 % S4 -791235 % S6 -267255 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 3bf690de3ec7 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 5031cf1d8402 | screen_failed | S2 -5 % S4 -34 % S6 -12 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | a881964e36ba | screen_failed | S2 -78837 % S4 -525582 % S6 -182150 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | d6dce4e00e5a | screen_failed | S2 -142461 % S4 -949740 % S6 -313427 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | ba9d0bbda90a | screen_failed | S2 -69257 % S4 -461711 % S6 -157709 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | f63fe6454920 | screen_failed | S4 -2200 % S6 -785 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | e472ca836a4a | screen_failed | S2 -144022 % S4 -960150 % S6 -316849 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 79c84a3c29f7 | screen_failed | S2 -2728 % S4 -18481 % S6 -7176 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 9d41c7fcdad4 | screen_failed | S2 -2053 % S4 -13690 % S6 -4518 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | d52e0984ca05 | screen_failed | S2 -147424 % S4 -982828 % S6 -324333 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 0429ba91f2dc | screen_failed | S2 -72152 % S4 -481012 % S6 -158734 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 46dc5b8aaab3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 1ef8b5f3a33a | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 77217c086984 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 525f9ecdbf16 | screen_failed | S2 -7 % S4 -41 % S6 -15 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 8534c709ec16 | screen_failed | S2 -73202 % S4 -488011 % S6 -166334 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | d9c695076773 | screen_failed | S2 -120700 % S4 -804663 % S6 -265539 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | c52c7efe8795 | screen_failed | S2 -118544 % S4 -790292 % S6 -268567 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 3b17c3870ee2 | screen_failed | S2 -90135 % S4 -600900 % S6 -198297 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 34b6da662719 | screen_failed | S2 -25187 % S4 -167910 % S6 -69069 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | a225685e8b77 | screen_failed | S2 -42 % S4 -281 % S6 -93 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | b8bfbd910a20 | screen_failed | S2 -108274 % S4 -721827 % S6 -239419 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 2f0af3ed38d9 | screen_failed | S2 -133 % S4 -888 % S6 -293 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | f6384019d2c6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | f03e83b39f1b | screen_failed | S2 -267 % S4 -2127 % S6 -628 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 109d19840e99 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 1309516e4ff4 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 134ddd22daf0 | screen_failed | S2 -40362 % S4 -269051 % S6 -106795 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 5155ae4e9657 | screen_failed | S2 -144335 % S4 -962234 % S6 -317537 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 9a30b6bf7447 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | b0db6bae2f5f | screen_failed | S2 -138328 % S4 -922190 % S6 -304323 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 2a42fd0ac482 | screen_failed | S2 -29581 % S4 -197202 % S6 -76422 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 279a431a0c52 | screen_failed | S2 -27115 % S4 -180766 % S6 -59653 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | b9053cf472c9 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | b3d3b1031935 | screen_failed | S2 -13 % S4 -76 % S6 -39 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | f4cad1038358 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 054f03cfe3d2 | screen_failed | S2 -644 % S4 -4294 % S6 -1467 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 91441f2ee6db | screen_failed | S2 -146564 % S4 -977087 % S6 -322441 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 7b827b6c055e | screen_failed | S2 -145309 % S4 -968730 % S6 -319681 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 1a61f9c32823 | screen_failed | S2 -80 % S4 -522 % S6 -187 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | b98f5c62b0f3 | screen_failed | S2 -1665 % S4 -11100 % S6 -3794 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | 281a7a69c1a0 | screen_failed | S2 -200 % S4 -1287 % S6 -610 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 28842f88a361 | screen_failed | S2 -116614 % S4 -777424 % S6 -256550 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 77dfafe4eb58 | screen_failed | S2 -1014 % S4 -6759 % S6 -2326 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | df2dcfab4167 | screen_failed | S2 -55 % S4 -369 % S6 -122 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 2c71a7b8cbdb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 129e216c374b | screen_failed | S2 -51732 % S4 -344885 % S6 -113812 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 9f527b3204d3 | screen_failed | S2 24 % S4 -3 % S6 31 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 205c96ca04b0 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | ddffa36b7ac1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | f736ec2c61ff | screen_failed | S2 -111 % S4 -743 % S6 -251 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 2e53c178c12b | screen_failed | S2 -115 % S4 -765 % S6 -265 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | e187ab3fae80 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 334829b84758 | screen_failed | S2 -97334 % S4 -648891 % S6 -214134 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 26daf6f8f19f | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | cfc6bd353a0e | screen_failed | S2 -254 % S4 -1696 % S6 -588 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 2a69fcd85648 | screen_failed | S2 -4497 % S4 -29981 % S6 -10233 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | a4f2fe13a2f3 | screen_failed | S2 -213 % S4 -1421 % S6 -490 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | cac83706e68c | screen_failed | S2 -79195 % S4 -527968 % S6 -185935 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 73b3126089f5 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 0e39930ccfac | screen_failed | S2 -20790 % S4 -138601 % S6 -48066 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 3165f281d9b2 | screen_failed | S2 -1141 % S4 -7609 % S6 -2511 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | aaa576ae68e2 | screen_failed | S4 -28 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | bf01fe068bc1 | screen_failed | S2 -3 % S4 -19 % S6 -33 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | d5fab8420d24 | screen_failed | S2 -6 % S4 -42 % S6 -14 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 41817fdde723 | screen_failed | S2 -30 % S4 -196 % S6 -66 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | b0e00dddb817 | screen_failed | S2 -245 % S4 -1632 % S6 -552 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | f3d43e69269d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | 3478038cbbbb | screen_failed | S2 -98686 % S4 -657904 % S6 -217108 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 36d096ff832f | screen_failed | S2 -146 % S4 -748 % S6 -338 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 3be0e2db1742 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | ee36659ff0e4 | screen_failed | S2 -143025 % S4 -953490 % S6 -314656 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 608c93ad1400 | screen_failed | S2 -145363 % S4 -969087 % S6 -319799 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 915aa59f32d9 | screen_failed | S2 -168 % S4 -938 % S6 -365 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | a062fafdf364 | screen_failed | S2 -140 % S4 -935 % S6 -326 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 705df4a1b236 | screen_failed | S2 -119346 % S4 -795639 % S6 -270323 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | efb827cdb203 | screen_failed | S2 -73 % S4 -486 % S6 -182 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | d64d5d895a13 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 6f4b6384b5ed | screen_failed | S2 -142517 % S4 -950110 % S6 -313536 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | df343be57fc0 | screen_failed | S2 -115786 % S4 -771907 % S6 -262327 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 0673b5e64458 | screen_failed | S2 -152 % S4 -890 % S6 -440 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | b29a2771dd5f | screen_failed | S2 -113 % S4 -756 % S6 -249 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 7d139b14a4b0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 149dc785be48 | screen_failed | S2 -40317 % S4 -268783 % S6 -106704 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | eb0a87dffab6 | screen_failed | S2 -111059 % S4 -740391 % S6 -244329 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | cf672a8b0826 | screen_failed | S2 -6585 % S4 -43882 % S6 -14615 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 5daf5ab9ae2d | screen_failed | S2 -198 % S4 -1319 % S6 -435 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 107913dc25ab | screen_failed | S2 -105939 % S4 -706174 % S6 -233531 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 18572ed2437e | screen_failed | S2 -115 % S4 -769 % S6 -265 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | fcfc9d013abb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | ca0d9034dd9a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 6558638a6ce6 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | b1fd13e1bdd7 | screen_failed | S2 -5 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 0568feadf2a2 | screen_failed | S2 -48222 % S4 -321482 % S6 -118830 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 664a0ad17e51 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | de31dd9c7501 | screen_failed | S2 -53436 % S4 -356020 % S6 -117542 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | e5dc7c8c44bc | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | febeaa7c1fe2 | screen_failed | S2 -7 % S4 -44 % S6 -27 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | ae79df7edc0a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 22baab9bc86c | screen_failed | S2 -21 % S4 -140 % S6 -47 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | cbf484902211 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | df4f08cb0dad | screen_failed | S2 -1485 % S4 -9902 % S6 -3279 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | 2db183c184e5 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 730da9bf7310 | screen_failed | S2 -0 % S4 -3 % S6 -5 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 8935d7dfd69f | screen_failed | S2 -109767 % S4 -731778 % S6 -241489 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | f3bc287a863f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | c15bf032805c | screen_failed | S2 -6 % S4 -40 % S6 -14 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 092d846eee2c | screen_failed | S2 -4 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | c60c41152670 | screen_failed | S2 -84793 % S4 -565287 % S6 -195435 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | c06235f75f11 | screen_failed | S2 -42003 % S4 -280021 % S6 -115467 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | d8f464aa521b | screen_failed | S2 -4 % S4 -28 % S6 -11 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | c64736c2501b | screen_failed | S2 -67 % S4 -447 % S6 -164 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 86c9322f37b0 | screen_failed | S2 -134474 % S4 -896492 % S6 -295843 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | d2a4858b0f90 | screen_failed | S2 -4936 % S4 -32906 % S6 -10859 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | 2ee5365aeebb | screen_failed | S2 -126765 % S4 -845102 % S6 -278892 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | a02cdcfbb6cf | screen_failed | S2 -2 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 982311fae673 | screen_failed | S2 -5 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | 3b44c13e79ca | screen_failed | S2 -92568 % S4 -617123 % S6 -203651 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 5ee5ed30adec | screen_failed | S2 -28 % S4 -184 % S6 -61 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | a69d6f851f34 | screen_failed | S2 -49500 % S4 -330000 % S6 -108909 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 43ffb15ab190 | screen_failed | S2 41 % S4 -77 % S6 54 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | cc4d33f6f774 | screen_failed | S2 -159 % S4 -1061 % S6 -385 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | b63e34d44a29 | screen_failed | S2 -128645 % S4 -857589 % S6 -283021 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | 9908e4243c2a | screen_failed | S2 -119187 % S4 -794572 % S6 -270281 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |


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
| search | S1 | ripple | 0.0262 | <= 0.02 | -0.31 |
| search | S1 | startup | 0.269 | <= 0.15 | -0.79 |
| search | S1 | settled | 0.022 | <= 0.01 | -1.20 |
| search | S2 | vout_min | 1.76 | >= 1.8 | -0.02 |
| search | S2 | ripple | 0.0203 | <= 0.02 | -0.02 |
| search | S2 | startup | not reached | <= 0.15 | -1.00 |
| search | S3 | vout_max | 5.72 | <= 3.6 | -0.59 |
| search | S3 | ripple | 0.0844 | <= 0.02 | -3.22 |
| search | S3 | settled | 0.103 | <= 0.01 | -9.29 |
| search | S4 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S4 | ripple | 0.0208 | <= 0.02 | -0.04 |
| search | S4 | startup | not reached | <= 0.15 | -1.00 |
| search | S4 | settled | 0.024 | <= 0.01 | -1.40 |
| search | S5 | ripple | 0.0435 | <= 0.02 | -1.17 |
| search | S5 | startup | 0.318 | <= 0.15 | -1.12 |
| search | S5 | settled | 0.0439 | <= 0.01 | -3.39 |
| search | S6 | startup | 0.379 | <= 0.15 | -1.53 |
| search | S6 | settled | 0.0117 | <= 0.01 | -0.17 |
| heldout | H1 | vout_min | 1.63 | >= 1.8 | -0.09 |
| heldout | H1 | ripple | 0.0202 | <= 0.02 | -0.01 |
| heldout | H1 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H1 | settled | 0.0199 | <= 0.01 | -0.99 |
| heldout | H2 | ripple | 0.0239 | <= 0.02 | -0.20 |
| heldout | H2 | startup | 0.203 | <= 0.15 | -0.35 |
| heldout | H2 | settled | 0.0155 | <= 0.01 | -0.55 |
| heldout | H3 | vout_max | 6.95 | <= 3.6 | -0.93 |
| heldout | H3 | ripple | 0.107 | <= 0.02 | -4.36 |
| heldout | H3 | settled | 0.136 | <= 0.01 | -12.57 |
| heldout | H4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| heldout | H4 | ripple | 0.0254 | <= 0.02 | -0.27 |
| heldout | H4 | startup | not reached | <= 0.15 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3039 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16390 s |
| simulation wall time | 3038 s |
| screening simulations | 2994 |
| screening wall time | 2896 s |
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
