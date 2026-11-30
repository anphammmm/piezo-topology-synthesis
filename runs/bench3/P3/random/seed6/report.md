# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/random/seed6`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 835b235dec51 | screen_failed | S2 -6099 % S4 -19732 % S6 -8969 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | eb3c5094776e | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 977946b9a845 | screen_failed | S2 -3930 % S4 -12714 % S6 -5783 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | b9ddbcab0fc0 | screen_failed | S2 -206 % S4 -666 % S6 -303 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 8ce09a646ffa | screen_failed | S2 -1131898 % S4 -3662013 % S6 -1664753 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | eec1254b9e8d | screen_failed | S2 -7504 % S4 -23983 % S6 -12266 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | fa6c7b10f333 | screen_failed | S2 -2179170 % S4 -7050256 % S6 -3591708 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 2e1314fe97a6 | screen_failed | S2 -6634 % S4 -20172 % S6 -11207 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 19ef87fe298f | screen_failed | S2 -210 % S4 -678 % S6 -700 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | f5390652b735 | screen_failed | S2 -38 % S4 -124 % S6 -840 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 8990a4f265a9 | screen_failed | S2 -191 % S4 -642 % S6 -318 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | e64f6a68fe9a | screen_failed | S2 -3695007 % S4 -11954434 % S6 -5582537 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | a92f231a9657 | screen_failed | S2 -6639127 % S4 -21479529 % S6 -9763422 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 3beb5bd080da | screen_failed | S2 -6604192 % S4 -21366504 % S6 -9712047 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 91d0450e8ead | screen_failed | S2 -58 % S4 -171 % S6 -474 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | b73654c3cd0e | screen_failed | S2 -4070947 % S4 -13170709 % S6 -6270277 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | fb592508ffdb | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 8543019895d0 | screen_failed | S2 -556230 % S4 -1799570 % S6 -1102174 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | b038693635b8 | screen_failed | S2 -220 % S4 -711 % S6 -325 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 5a6d09bf60ed | screen_failed | S2 -8640 % S4 -27954 % S6 -12706 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | f313e2690655 | screen_failed | S2 -6182237 % S4 -20001357 % S6 -9091526 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 4e84644a38f9 | screen_failed | S2 -2289958 % S4 -7408687 % S6 -3489124 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 97856381a203 | screen_failed | S2 -1303144 % S4 -4216052 % S6 -1996362 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | f1a9f31f7ccf | screen_failed | S2 -653 % S4 -2114 % S6 -978 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 9aa486709ec6 | screen_failed | S2 -832036 % S4 -2691884 % S6 -1223586 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 6edc3fc17925 | screen_failed | S2 -425 % S4 -1355 % S6 -897 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | ef7cf433e828 | screen_failed | S2 -8819 % S4 -28521 % S6 -13809 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | aa52186dda65 | screen_failed | S2 -6148602 % S4 -19892535 % S6 -9042090 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | b134f07327ac | screen_failed | S2 -5270305 % S4 -17050989 % S6 -7981535 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 38412ed63400 | screen_failed | S2 -236 % S4 -732 % S6 -543 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 0dd1ad7f1e9d | screen_failed | S2 -85592 % S4 -276915 % S6 -125870 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 4ad43afc4a35 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 3a6273fdc7c0 | screen_failed | S2 -5693 % S4 -18429 % S6 -8396 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 0a10cb28e556 | screen_failed | S2 -6487976 % S4 -20990543 % S6 -9541137 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | f07e52f4611f | screen_failed | S2 -192 % S4 -622 % S6 -288 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 767939e7372d | screen_failed | S2 -6659514 % S4 -21545488 % S6 -9793403 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 2dd6be6b7553 | screen_failed | S2 -5367379 % S4 -17365048 % S6 -7893210 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 119a3499e1fe | screen_failed | S2 -8168 % S4 -26426 % S6 -12011 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 87e430fdd66f | screen_failed | S2 -2179206 % S4 -7050372 % S6 -3591739 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 1c13d6914044 | screen_failed | S2 -522 % S4 -1687 % S6 -792 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 21e7e165bdb2 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 5f462d549645 | screen_failed | S2 -3925708 % S4 -12700808 % S6 -6047430 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 69c7b0c3e1ef | screen_failed | S2 -6684713 % S4 -21627012 % S6 -9830460 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | b7f85c8b7ea7 | screen_failed | S2 -23 % S4 -73 % S6 -48 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 2a07a7d62297 | screen_failed |  | - | - | - | sim_failed |
| 16 | 1 | random-046 | new_topology | cc5a8de7f52f | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | ed6cd06ed1c4 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | b23d479f6671 | screen_failed | S2 -223 % S4 -723 % S6 -329 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 65b524a775d4 | screen_failed |  | - | - | - | sim_failed |
| 17 | 2 | random-050 | new_topology | 031e03a5f781 | screen_failed | S2 -115611 % S4 -374011 % S6 -175568 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 1fbed6c8fb5b | screen_failed | S2 -3019479 % S4 -9768902 % S6 -4596584 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 32bf1bac3992 | screen_failed | S2 -6562473 % S4 -21231582 % S6 -9650699 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 287c81a9ec9f | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 908256246e15 | screen_failed | S2 -5635568 % S4 -18232719 % S6 -8287602 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 31978a3b4413 | screen_failed | S2 -6598589 % S4 -21348373 % S6 -9703807 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 3a57dded1827 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | f506c4664eb2 | screen_failed | S2 -182 % S4 -600 % S6 -287 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 80f0788fb850 | screen_failed | S2 -2071435 % S4 -6701703 % S6 -3413983 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | d37996656ab3 | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 6a39151899c1 | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | a4eef860b642 | screen_failed | S2 -5817744 % S4 -18822112 % S6 -8555505 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 98d3d871d939 | screen_failed | S2 -190 % S4 -613 % S6 -297 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 0179b443d0c3 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 7f2c4f09a2a4 | screen_failed | S2 -6245016 % S4 -20204462 % S6 -9187657 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 4b2b95b8e72b | screen_failed | S2 -145441 % S4 -470545 % S6 -214646 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 72f1855b5f64 | screen_failed | S2 -3085143 % S4 -9981344 % S6 -4696616 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | d229ba987d65 | screen_failed | S2 -196 % S4 -633 % S6 -287 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | c66bf998fc58 | screen_failed | S2 -245 % S4 -785 % S6 -362 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | eb766fee7548 | screen_failed | S2 -505523 % S4 -1635509 % S6 -934104 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 55e9fe63c4d2 | screen_failed | S2 -875 % S4 -2823 % S6 -1697 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 6200961a68c9 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | bc97cec1a8e6 | screen_failed | S2 -2622 % S4 -8473 % S6 -3830 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 6bb6e457bbac | screen_failed | S2 -6361192 % S4 -20580327 % S6 -9354695 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | f82d6a6758a8 | screen_failed | S2 -2980180 % S4 -9641759 % S6 -4891694 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 89bc761c6d61 | screen_failed | S2 -2966950 % S4 -9598956 % S6 -4875872 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 33bcfb4557d5 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | e3e507740f0b | screen_failed | S2 -6632484 % S4 -21458036 % S6 -9753653 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | f496533fced3 | screen_failed | S2 -3673449 % S4 -11884361 % S6 -5566127 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 1a11648aeda3 | screen_failed | S2 -67515 % S4 -218431 % S6 -99292 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 3c6612642b5e | screen_failed | S2 -191 % S4 -620 % S6 -281 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 545d25ac19e3 | screen_failed | S2 -2989 % S4 -9669 % S6 -4395 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 8fe02dbe3db7 | screen_failed | S2 -80852 % S4 -261638 % S6 -121117 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 1bfb50bbe018 | screen_failed | S2 -5338542 % S4 -17271754 % S6 -8084165 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 5ec13ff40994 | screen_failed | S2 -153921 % S4 -497978 % S6 -226354 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | a0bf9c7bd4af | screen_failed | S2 -6639129 % S4 -21479535 % S6 -9763453 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 08cd13e85226 | screen_failed | S2 -6555760 % S4 -21209813 % S6 -9640824 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 6a887dda17a4 | screen_failed | S2 -6127795 % S4 -19825220 % S6 -9011464 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 7d6cd58c0084 | screen_failed | S2 -1147502 % S4 -3712506 % S6 -2100859 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | a42a60ec66d5 | screen_failed | S2 -83726 % S4 -270869 % S6 -123148 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 08c5e6221a5d | screen_failed | S2 -8852 % S4 -28632 % S6 -13015 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 89d6ca0c4967 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 0aaec78a4ccf | screen_failed | S2 -2679 % S4 -8671 % S6 -4813 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 2d3f33d15384 | screen_failed | S2 -4361306 % S4 -14110108 % S6 -6414938 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 481b5ba6ce40 | screen_failed | S2 -6662181 % S4 -21554116 % S6 -9797326 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | d1a4b6c2d4f1 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 12df07ec4d24 | screen_failed | S2 -340 % S4 -1064 % S6 -498 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 74effce40577 | screen_failed | S2 -3855291 % S4 -12473003 % S6 -5841338 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 77ca02a27bc3 | screen_failed | S2 -5334552 % S4 -17258843 % S6 -8078564 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | d852fd5fc8b2 | screen_failed | S2 -55816 % S4 -180563 % S6 -85509 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | 82ea267adc20 | screen_failed | S2 -214 % S4 -692 % S6 -332 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | fb73f719943b | screen_failed | S2 -5600427 % S4 -18119030 % S6 -8235923 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | f868e5d3a220 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 273624310295 | screen_failed | S2 -4557541 % S4 -14744949 % S6 -6903607 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 6b428b19dc87 | screen_failed | S2 -6618300 % S4 -21412146 % S6 -9732794 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 779757be7ec2 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 89570ff52524 | screen_failed | S2 -2966892 % S4 -9598770 % S6 -4875800 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 56ac6e567aad | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 797ac07c9997 | screen_failed | S2 -6658762 % S4 -21543053 % S6 -9792297 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 4e205ea28edd | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 9f02eb1b326c | screen_failed | S2 -5592671 % S4 -18093908 % S6 -8224517 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 87b1dbd10fea | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | a816d35f9afc | screen_failed | S2 -5387506 % S4 -17430168 % S6 -7922804 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | e98c51b9e5ab | screen_failed | S2 -38284 % S4 -123862 % S6 -56318 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 0dbec3576600 | screen_failed | S2 -782913 % S4 -2532955 % S6 -1151516 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 0ae6bd91ed6f | screen_failed | S2 -518 % S4 -1677 % S6 -776 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 5dfd6d9b2597 | screen_failed | S2 -500577 % S4 -1619515 % S6 -736160 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 768d2d33d284 | screen_failed | S2 -6443302 % S4 -20845977 % S6 -9475444 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | 73375177e371 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 1fc92aa70d76 | screen_failed | S2 -6384073 % S4 -20654354 % S6 -9388389 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 6e9ed7f9eeca | screen_failed | S2 -423 % S4 -1377 % S6 -627 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 9ee92b7dffde | screen_failed | S2 -3275943 % S4 -10598965 % S6 -5048984 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 23d7360e576f | screen_failed | S2 -1228 % S4 -3951 % S6 -1850 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 960e2a195cd4 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 791b6575528a | screen_failed | S2 -4018959 % S4 -13002515 % S6 -6191218 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | b7eee6887964 | screen_failed | S2 -6361205 % S4 -20580369 % S6 -9354713 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | f05662ad9b13 | screen_failed | S2 -5380401 % S4 -17407180 % S6 -8098646 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 3bf690de3ec7 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 5031cf1d8402 | screen_failed | S2 -228 % S4 -730 % S6 -333 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | a881964e36ba | screen_failed | S2 -3573955 % S4 -11562795 % S6 -5519686 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | d6dce4e00e5a | screen_failed | S2 -6458235 % S4 -20894288 % S6 -9497774 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | ba9d0bbda90a | screen_failed | S2 -3139634 % S4 -10157638 % S6 -4779069 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | f63fe6454920 | screen_failed | S2 -6161 % S4 -19917 % S6 -9584 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | e472ca836a4a | screen_failed | S2 -6529018 % S4 -21123293 % S6 -9601497 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 79c84a3c29f7 | screen_failed | S2 -126548 % S4 -409420 % S6 -220961 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 9d41c7fcdad4 | screen_failed | S2 -93099 % S4 -301198 % S6 -136911 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | d52e0984ca05 | screen_failed | S2 -6683228 % S4 -21622208 % S6 -9828276 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 0429ba91f2dc | screen_failed | S2 -3270882 % S4 -10582265 % S6 -4810129 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 46dc5b8aaab3 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 1ef8b5f3a33a | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 77217c086984 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 525f9ecdbf16 | screen_failed | S2 -262 % S4 -836 % S6 -425 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 8534c709ec16 | screen_failed | S2 -3318478 % S4 -10736252 % S6 -5040425 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | d9c695076773 | screen_failed | S2 -5471710 % S4 -17702591 % S6 -8046632 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | c52c7efe8795 | screen_failed | S2 -5373989 % S4 -17386435 % S6 -8138392 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 3b17c3870ee2 | screen_failed | S2 -2803260 % S4 -9069398 % S6 -4122465 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 34b6da662719 | screen_failed | S2 -1141790 % S4 -3694035 % S6 -2093003 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | a225685e8b77 | screen_failed | S2 -1914 % S4 -6192 % S6 -2815 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | b8bfbd910a20 | screen_failed | S2 -4908423 % S4 -15880191 % S6 -7255116 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 2f0af3ed38d9 | screen_failed | S2 -6039 % S4 -19546 % S6 -8885 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | f6384019d2c6 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | f03e83b39f1b | screen_failed | S2 -15538 % S4 -50275 % S6 -23312 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 109d19840e99 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 1309516e4ff4 | screen_failed | S2 -188 % S4 -611 % S6 -277 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 134ddd22daf0 | screen_failed | S2 -1829517 % S4 -5919020 % S6 -3235888 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 5155ae4e9657 | screen_failed | S2 -6543194 % S4 -21169157 % S6 -9622344 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 9a30b6bf7447 | screen_failed | S2 -191 % S4 -618 % S6 -298 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | b0db6bae2f5f | screen_failed | S2 -6270891 % S4 -20288178 % S6 -9221899 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 2a42fd0ac482 | screen_failed | S2 -1340968 % S4 -4338426 % S6 -2315828 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 279a431a0c52 | screen_failed | S2 -1229211 % S4 -3976859 % S6 -1807663 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | b9053cf472c9 | screen_failed | S2 -209 % S4 -676 % S6 -700 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | b3d3b1031935 | screen_failed | S2 -482 % S4 -1538 % S6 -1135 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | f4cad1038358 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 054f03cfe3d2 | screen_failed | S2 -29201 % S4 -94473 % S6 -44441 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 91441f2ee6db | screen_failed | S2 -6644144 % S4 -21495729 % S6 -9770799 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 7b827b6c055e | screen_failed | S2 -6587361 % S4 -21312051 % S6 -9687296 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 1a61f9c32823 | screen_failed | S2 -3498 % S4 -11281 % S6 -5534 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | b98f5c62b0f3 | screen_failed | S2 -75477 % S4 -244188 % S6 -114955 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | 281a7a69c1a0 | screen_failed | S2 -8598 % S4 -27765 % S6 -18018 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 28842f88a361 | screen_failed | S2 -5286483 % S4 -17103327 % S6 -7774243 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 77dfafe4eb58 | screen_failed | S2 -28059 % S4 -90631 % S6 -43329 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | df2dcfab4167 | screen_failed | S2 -2516 % S4 -8147 % S6 -3689 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 2c71a7b8cbdb | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 129e216c374b | screen_failed | S2 -2345232 % S4 -7587524 % S6 -3448885 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 9f527b3204d3 | screen_failed | S2 -20 % S4 -65 % S6 -421 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 205c96ca04b0 | screen_failed | S2 -3 % S4 -11 % S6 -17 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | ddffa36b7ac1 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | f736ec2c61ff | screen_failed | S2 -5025 % S4 -16227 % S6 -7570 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 2e53c178c12b | screen_failed | S2 -5203 % S4 -16832 % S6 -7951 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | e187ab3fae80 | screen_failed | S2 0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 334829b84758 | screen_failed | S2 -4412457 % S4 -14275595 % S6 -6488913 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 26daf6f8f19f | screen_failed | S2 -212 % S4 -686 % S6 -704 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | cfc6bd353a0e | screen_failed | S2 -11545 % S4 -37353 % S6 -17861 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 2a69fcd85648 | screen_failed | S2 -203872 % S4 -659586 % S6 -310083 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | a4f2fe13a2f3 | screen_failed | S2 -9661 % S4 -31256 % S6 -14860 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | cac83706e68c | screen_failed | S2 -3590182 % S4 -11615294 % S6 -5634394 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 73b3126089f5 | screen_failed | S2 -211 % S4 -680 % S6 -717 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 0e39930ccfac | screen_failed | S2 -942484 % S4 -3049211 % S6 -1456531 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 3165f281d9b2 | screen_failed | S2 -51744 % S4 -167408 % S6 -76095 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | aaa576ae68e2 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | bf01fe068bc1 | screen_failed | S2 -127 % S4 -409 % S6 -988 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | d5fab8420d24 | screen_failed | S2 -310 % S4 -1027 % S6 -459 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 41817fdde723 | screen_failed | S2 -1315 % S4 -4240 % S6 -1944 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | b0e00dddb817 | screen_failed | S2 -11097 % S4 -35909 % S6 -16735 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | f3d43e69269d | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | 3478038cbbbb | screen_failed | S2 -4473749 % S4 -14473893 % S6 -6579042 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 36d096ff832f | screen_failed | S2 -3415 % S4 -9713 % S6 -5462 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 3be0e2db1742 | screen_failed | S2 -224 % S4 -725 % S6 -330 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | ee36659ff0e4 | screen_failed | S2 -6483670 % S4 -20976546 % S6 -9534865 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 608c93ad1400 | screen_failed | S2 -6589791 % S4 -21319913 % S6 -9690870 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 915aa59f32d9 | screen_failed | S2 -5269 % S4 -16369 % S6 -8122 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | a062fafdf364 | screen_failed | S2 -6359 % S4 -20572 % S6 -9881 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 705df4a1b236 | screen_failed | S2 -5410348 % S4 -17504066 % S6 -8191592 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | efb827cdb203 | screen_failed | S2 -3268 % S4 -10132 % S6 -5381 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | d64d5d895a13 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 6f4b6384b5ed | screen_failed | S2 -6460748 % S4 -20902420 % S6 -9501100 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | df343be57fc0 | screen_failed | S2 -5248966 % S4 -16981949 % S6 -7949309 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 0673b5e64458 | screen_failed | S2 -5929 % S4 -19330 % S6 -13349 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | b29a2771dd5f | screen_failed | S2 -5139 % S4 -16627 % S6 -7558 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 7d139b14a4b0 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 149dc785be48 | screen_failed | S2 -1827724 % S4 -5913223 % S6 -3233436 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | eb0a87dffab6 | screen_failed | S2 -5034658 % S4 -16288600 % S6 -7403909 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | cf672a8b0826 | screen_failed | S2 -298316 % S4 -965080 % S6 -442611 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 5daf5ab9ae2d | screen_failed | S2 -8964 % S4 -29002 % S6 -13183 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 107913dc25ab | screen_failed | S2 -4801694 % S4 -15534739 % S6 -7076304 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 18572ed2437e | screen_failed | S2 -5228 % S4 -16916 % S6 -8014 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | fcfc9d013abb | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | ca0d9034dd9a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 6558638a6ce6 | screen_failed | S2 -208 % S4 -671 % S6 -696 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | b1fd13e1bdd7 | screen_failed | S2 -214 % S4 -693 % S6 -333 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 0568feadf2a2 | screen_failed | S2 -2186075 % S4 -7072594 % S6 -3600924 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 664a0ad17e51 | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | de31dd9c7501 | screen_failed | S2 -2420229 % S4 -7830118 % S6 -3559160 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | e5dc7c8c44bc | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | febeaa7c1fe2 | screen_failed | S2 -296 % S4 -956 % S6 -827 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | ae79df7edc0a | screen_failed | S2 -7 % S4 -23 % S6 -10 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 22baab9bc86c | screen_failed | S2 -952 % S4 -3080 % S6 -1416 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | cbf484902211 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | df4f08cb0dad | screen_failed | S2 -67396 % S4 -218038 % S6 -99597 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | 2db183c184e5 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 730da9bf7310 | screen_failed | S2 -21 % S4 -66 % S6 -71 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 8935d7dfd69f | screen_failed | S2 -4976089 % S4 -16099111 % S6 -7317839 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | f3bc287a863f | screen_failed | S2 -188 % S4 -607 % S6 -277 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | c15bf032805c | screen_failed | S2 -274 % S4 -882 % S6 -433 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 092d846eee2c | screen_failed | S2 -201 % S4 -652 % S6 -311 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | c60c41152670 | screen_failed | S2 -3843954 % S4 -12436322 % S6 -5922268 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | c06235f75f11 | screen_failed | S2 -1904143 % S4 -6160463 % S6 -3498993 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | d8f464aa521b | screen_failed | S2 -191 % S4 -619 % S6 -319 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | c64736c2501b | screen_failed | S2 -3043 % S4 -9843 % S6 -4975 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 86c9322f37b0 | screen_failed | S2 -6096145 % S4 -19722823 % S6 -8964968 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | d2a4858b0f90 | screen_failed | S2 -223759 % S4 -723926 % S6 -329057 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | 2ee5365aeebb | screen_failed | S2 -5746695 % S4 -18592248 % S6 -8451271 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | a02cdcfbb6cf | screen_failed | S2 -46 % S4 -135 % S6 -85 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 982311fae673 | screen_failed | S2 -218 % S4 -705 % S6 -321 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | 3b44c13e79ca | screen_failed | S2 -4196434 % S4 -13576700 % S6 -6171227 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 5ee5ed30adec | screen_failed | S2 -1254 % S4 -4057 % S6 -1858 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | a69d6f851f34 | screen_failed | S2 -2243998 % S4 -7259994 % S6 -3300259 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 43ffb15ab190 | screen_failed | S2 -1997 % S4 -6472 % S6 -3724 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | cc4d33f6f774 | screen_failed | S2 -7218 % S4 -23351 % S6 -11662 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | b63e34d44a29 | screen_failed | S2 -5831321 % S4 -18865835 % S6 -8575499 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | 9908e4243c2a | screen_failed | S2 -5403047 % S4 -17480414 % S6 -8190190 % | - | - | - | underpower |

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
| wall time | 2517 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15230 s |
| simulation wall time | 2515 s |
| screening simulations | 2994 |
| screening wall time | 2350 s |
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
