# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/random/seed6`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 835b235dec51 | screen_failed | S2 -315 % S4 -463 % S6 -179 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | eb3c5094776e | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 977946b9a845 | screen_failed | S2 -206 % S4 -303 % S6 -116 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | b9ddbcab0fc0 | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 8ce09a646ffa | screen_failed | S2 -112987 % S4 -166167 % S6 -33301 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | eec1254b9e8d | screen_failed | S2 -436 % S4 -673 % S6 -302 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | fa6c7b10f333 | screen_failed | S2 -217917 % S4 -320466 % S6 -77742 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 2e1314fe97a6 | screen_failed | S2 -356 % S4 -564 % S6 -223 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 19ef87fe298f | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | f5390652b735 | screen_failed | S2 -4 % S4 -6 % S6 -95 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 8990a4f265a9 | screen_failed | S2 36 % S4 -14 % S6 30 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | e64f6a68fe9a | screen_failed | S2 -369501 % S4 -543383 % S6 -114013 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | a92f231a9657 | screen_failed | S2 -663913 % S4 -976342 % S6 -195268 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 3beb5bd080da | screen_failed | S2 -660419 % S4 -971205 % S6 -194241 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 91d0450e8ead | screen_failed | S2 -8 % S4 -12 % S6 -49 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | b73654c3cd0e | screen_failed | S2 -406875 % S4 -598343 % S6 -129737 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | fb592508ffdb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 8543019895d0 | screen_failed | S2 -55623 % S4 -81798 % S6 -26509 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | b038693635b8 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 5a6d09bf60ed | screen_failed | S2 -441 % S4 -649 % S6 -254 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | f313e2690655 | screen_failed | S2 -618224 % S4 -909153 % S6 -181831 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 4e84644a38f9 | screen_failed | S2 -228996 % S4 -336759 % S6 -71669 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 97856381a203 | screen_failed | S2 -130304 % S4 -191624 % S6 -41465 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | f1a9f31f7ccf | screen_failed | S2 -65 % S4 -96 % S6 -21 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 9aa486709ec6 | screen_failed | S2 -41618 % S4 -61203 % S6 -24472 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 6edc3fc17925 | screen_failed | S2 -44 % S4 -64 % S6 -22 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | ef7cf433e828 | screen_failed | S2 -452 % S4 -697 % S6 -309 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | aa52186dda65 | screen_failed | S2 -614857 % S4 -904202 % S6 -180844 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | b134f07327ac | screen_failed | S2 -527030 % S4 -775044 % S6 -163160 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 38412ed63400 | screen_failed | S2 -45 % S4 -60 % S6 -40 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 0dd1ad7f1e9d | screen_failed | S2 -4289 % S4 -6308 % S6 -2517 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 4ad43afc4a35 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 3a6273fdc7c0 | screen_failed | S2 -294 % S4 -432 % S6 -168 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 0a10cb28e556 | screen_failed | S2 -648792 % S4 -954107 % S6 -190819 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | f07e52f4611f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 767939e7372d | screen_failed | S2 -665951 % S4 -979340 % S6 -195868 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 2dd6be6b7553 | screen_failed | S2 -536738 % S4 -789320 % S6 -157864 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 119a3499e1fe | screen_failed | S2 -424 % S4 -623 % S6 -240 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 87e430fdd66f | screen_failed | S2 -217919 % S4 -320470 % S6 -77747 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 1c13d6914044 | screen_failed | S2 -36 % S4 -53 % S6 -17 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 21e7e165bdb2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 5f462d549645 | screen_failed | S2 -392454 % S4 -577150 % S6 -125136 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 69c7b0c3e1ef | screen_failed | S2 -668471 % S4 -983046 % S6 -196609 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | b7f85c8b7ea7 | screen_failed | S2 0 % S4 -2 % S6 0 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 2a07a7d62297 | screen_failed |  | - | - | - | sim_failed |
| 16 | 1 | random-046 | new_topology | cc5a8de7f52f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | ed6cd06ed1c4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | b23d479f6671 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 65b524a775d4 | screen_failed |  | - | - | - | sim_failed |
| 17 | 2 | random-050 | new_topology | 031e03a5f781 | screen_failed | S2 -10091 % S4 -14838 % S6 -3598 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 1fbed6c8fb5b | screen_failed | S2 -301882 % S4 -443944 % S6 -94338 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 32bf1bac3992 | screen_failed | S2 -656246 % S4 -965066 % S6 -193012 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 287c81a9ec9f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 908256246e15 | screen_failed | S2 -563556 % S4 -828760 % S6 -165752 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 31978a3b4413 | screen_failed | S2 -659859 % S4 -970381 % S6 -194076 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 3a57dded1827 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | f506c4664eb2 | screen_failed | S2 -16 % S4 -24 % S6 -6 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 80f0788fb850 | screen_failed | S2 -207138 % S4 -304615 % S6 -73897 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | d37996656ab3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 6a39151899c1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | a4eef860b642 | screen_failed | S2 -581774 % S4 -855551 % S6 -171110 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 98d3d871d939 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 0179b443d0c3 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 7f2c4f09a2a4 | screen_failed | S2 -624502 % S4 -918385 % S6 -183985 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 4b2b95b8e72b | screen_failed | S2 -7241 % S4 -10685 % S6 -4370 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 72f1855b5f64 | screen_failed | S2 -308514 % S4 -453697 % S6 -96390 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | d229ba987d65 | screen_failed | S2 -19 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | c66bf998fc58 | screen_failed | S2 -24 % S4 -35 % S6 -8 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | eb766fee7548 | screen_failed | S2 -49925 % S4 -73423 % S6 -21663 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 55e9fe63c4d2 | screen_failed | S2 -51 % S4 -74 % S6 -69 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 6200961a68c9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | bc97cec1a8e6 | screen_failed | S2 -145 % S4 -218 % S6 -77 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 6bb6e457bbac | screen_failed | S2 -636119 % S4 -935469 % S6 -187094 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | f82d6a6758a8 | screen_failed | S2 -297354 % S4 -437286 % S6 -105597 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 89bc761c6d61 | screen_failed | S2 -296695 % S4 -436316 % S6 -105327 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 33bcfb4557d5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | e3e507740f0b | screen_failed | S2 -663248 % S4 -975365 % S6 -195073 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | f496533fced3 | screen_failed | S2 -367359 % S4 -540234 % S6 -113832 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 1a11648aeda3 | screen_failed | S2 -3385 % S4 -4978 % S6 -1986 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 3c6612642b5e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 545d25ac19e3 | screen_failed | S2 -160 % S4 -235 % S6 -88 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 8fe02dbe3db7 | screen_failed | S2 -4083 % S4 -6061 % S6 -2433 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 1bfb50bbe018 | screen_failed | S2 -533702 % S4 -784855 % S6 -165245 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 5ec13ff40994 | screen_failed | S2 -7706 % S4 -11332 % S6 -4527 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | a0bf9c7bd4af | screen_failed | S2 -663913 % S4 -976342 % S6 -195271 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 08cd13e85226 | screen_failed | S2 -655576 % S4 -964082 % S6 -192816 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 6a887dda17a4 | screen_failed | S2 -612780 % S4 -901146 % S6 -180229 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 7d6cd58c0084 | screen_failed | S2 -114750 % S4 -168751 % S6 -48387 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | a42a60ec66d5 | screen_failed | S2 -7801 % S4 -11473 % S6 -2464 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 08c5e6221a5d | screen_failed | S2 -887 % S4 -1304 % S6 -260 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 89d6ca0c4967 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 0aaec78a4ccf | screen_failed | S2 -147 % S4 -251 % S6 -126 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 2d3f33d15384 | screen_failed | S2 -435973 % S4 -641137 % S6 -128355 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 481b5ba6ce40 | screen_failed | S2 -666218 % S4 -979733 % S6 -195947 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | d1a4b6c2d4f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 12df07ec4d24 | screen_failed | S2 -45 % S4 -62 % S6 -13 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 74effce40577 | screen_failed | S2 -385514 % S4 -566938 % S6 -119453 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 77ca02a27bc3 | screen_failed | S2 -533455 % S4 -784493 % S6 -165140 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | d852fd5fc8b2 | screen_failed | S2 -5577 % S4 -8212 % S6 -1759 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | 82ea267adc20 | screen_failed | S2 -20 % S4 -30 % S6 -8 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | fb73f719943b | screen_failed | S2 -560043 % S4 -823592 % S6 -164718 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | f868e5d3a220 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 273624310295 | screen_failed | S2 -455790 % S4 -670277 % S6 -141169 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 6b428b19dc87 | screen_failed | S2 -661830 % S4 -973279 % S6 -194656 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 779757be7ec2 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 89570ff52524 | screen_failed | S2 -296689 % S4 -436308 % S6 -105326 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 56ac6e567aad | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 797ac07c9997 | screen_failed | S2 -665824 % S4 -979154 % S6 -195846 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 4e205ea28edd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 9f02eb1b326c | screen_failed | S2 -559194 % S4 -822344 % S6 -164493 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 87b1dbd10fea | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | a816d35f9afc | screen_failed | S2 -538751 % S4 -792280 % S6 -158456 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | e98c51b9e5ab | screen_failed | S2 -1924 % S4 -2829 % S6 -1128 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 0dbec3576600 | screen_failed | S2 -76481 % S4 -112472 % S6 -23033 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 0ae6bd91ed6f | screen_failed | S2 -46 % S4 -67 % S6 -16 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 5dfd6d9b2597 | screen_failed | S2 -50058 % S4 -73614 % S6 -14725 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 768d2d33d284 | screen_failed | S2 -644330 % S4 -947544 % S6 -189509 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | 73375177e371 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 1fc92aa70d76 | screen_failed | S2 -638407 % S4 -938834 % S6 -187772 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 6e9ed7f9eeca | screen_failed | S2 -28 % S4 -42 % S6 -11 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 9ee92b7dffde | screen_failed | S2 -326812 % S4 -480610 % S6 -104481 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 23d7360e576f | screen_failed | S2 -72 % S4 -106 % S6 -37 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 960e2a195cd4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 791b6575528a | screen_failed | S2 -401896 % S4 -591023 % S6 -128116 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | b7eee6887964 | screen_failed | S2 -636120 % S4 -935471 % S6 -187094 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | f05662ad9b13 | screen_failed | S2 -538040 % S4 -791235 % S6 -164811 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 3bf690de3ec7 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 5031cf1d8402 | screen_failed | S2 -24 % S4 -35 % S6 -7 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | a881964e36ba | screen_failed | S2 -357396 % S4 -525582 % S6 -114779 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | d6dce4e00e5a | screen_failed | S2 -645823 % S4 -949739 % S6 -189984 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | ba9d0bbda90a | screen_failed | S2 -313833 % S4 -461520 % S6 -98082 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | f63fe6454920 | screen_failed | S4 -1166 % S6 -524 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | e472ca836a4a | screen_failed | S2 -652902 % S4 -960149 % S6 -192030 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 79c84a3c29f7 | screen_failed | S2 -9713 % S4 -14342 % S6 -4907 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 9d41c7fcdad4 | screen_failed | S2 -4666 % S4 -6860 % S6 -2738 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | d52e0984ca05 | screen_failed | S2 -668323 % S4 -982828 % S6 -196566 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 0429ba91f2dc | screen_failed | S2 -327088 % S4 -481012 % S6 -96203 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 46dc5b8aaab3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 1ef8b5f3a33a | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 77217c086984 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 525f9ecdbf16 | screen_failed | S2 -26 % S4 -38 % S6 -11 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 8534c709ec16 | screen_failed | S2 -306180 % S4 -450265 % S6 -103286 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | d9c695076773 | screen_failed | S2 -547171 % S4 -804663 % S6 -160933 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | c52c7efe8795 | screen_failed | S2 -537399 % S4 -790292 % S6 -166366 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 3b17c3870ee2 | screen_failed | S2 -407349 % S4 -599043 % S6 -120181 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 34b6da662719 | screen_failed | S2 -114179 % S4 -167910 % S6 -48232 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | a225685e8b77 | screen_failed | S2 -191 % S4 -281 % S6 -56 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | b8bfbd910a20 | screen_failed | S2 -490842 % S4 -721827 % S6 -146186 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 2f0af3ed38d9 | screen_failed | S2 -312 % S4 -458 % S6 -178 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | f6384019d2c6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | f03e83b39f1b | screen_failed | S2 -618 % S4 -967 % S6 -403 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 109d19840e99 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 1309516e4ff4 | screen_failed | S2 -19 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 134ddd22daf0 | screen_failed | S2 -182944 % S4 -269035 % S6 -73066 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 5155ae4e9657 | screen_failed | S2 -654319 % S4 -962234 % S6 -192447 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 9a30b6bf7447 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | b0db6bae2f5f | screen_failed | S2 -627089 % S4 -922190 % S6 -184438 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 2a42fd0ac482 | screen_failed | S2 -133382 % S4 -196181 % S6 -51965 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 279a431a0c52 | screen_failed | S2 -122921 % S4 -180766 % S6 -36153 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | b9053cf472c9 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | b3d3b1031935 | screen_failed | S2 -57 % S4 -79 % S6 -62 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | f4cad1038358 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 054f03cfe3d2 | screen_failed | S2 -1470 % S4 -2161 % S6 -912 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 91441f2ee6db | screen_failed | S2 -664419 % S4 -977086 % S6 -195419 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 7b827b6c055e | screen_failed | S2 -658736 % S4 -968730 % S6 -193746 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 1a61f9c32823 | screen_failed | S2 -342 % S4 -501 % S6 -153 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | b98f5c62b0f3 | screen_failed | S2 -7548 % S4 -11100 % S6 -2361 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | 281a7a69c1a0 | screen_failed | S2 -868 % S4 -1277 % S6 -459 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 28842f88a361 | screen_failed | S2 -528648 % S4 -777424 % S6 -155485 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 77dfafe4eb58 | screen_failed | S2 -1416 % S4 -2161 % S6 -862 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | df2dcfab4167 | screen_failed | S2 -135 % S4 -199 % S6 -74 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 2c71a7b8cbdb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 129e216c374b | screen_failed | S2 -234247 % S4 -344482 % S6 -68977 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 9f527b3204d3 | screen_failed | S2 40 % S4 21 % S6 15 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 205c96ca04b0 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | ddffa36b7ac1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | f736ec2c61ff | screen_failed | S2 -261 % S4 -384 % S6 -155 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 2e53c178c12b | screen_failed | S2 -515 % S4 -758 % S6 -164 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | e187ab3fae80 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 334829b84758 | screen_failed | S2 -441246 % S4 -648891 % S6 -129779 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 26daf6f8f19f | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | cfc6bd353a0e | screen_failed | S2 -586 % S4 -890 % S6 -356 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 2a69fcd85648 | screen_failed | S2 -20387 % S4 -29981 % S6 -6358 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | a4f2fe13a2f3 | screen_failed | S2 -593 % S4 -872 % S6 -307 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | cac83706e68c | screen_failed | S2 -359018 % S4 -527968 % S6 -118091 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 73b3126089f5 | screen_failed | S2 -21 % S4 -31 % S6 -39 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 0e39930ccfac | screen_failed | S2 -94248 % S4 -138601 % S6 -30207 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 3165f281d9b2 | screen_failed | S2 -2601 % S4 -3826 % S6 -1522 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | aaa576ae68e2 | screen_failed |  | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | bf01fe068bc1 | screen_failed | S2 -13 % S4 -19 % S6 -100 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | d5fab8420d24 | screen_failed | S2 -24 % S4 -34 % S6 -8 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 41817fdde723 | screen_failed | S2 -82 % S4 -118 % S6 -42 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | b0e00dddb817 | screen_failed | S2 -977 % S4 -1437 % S6 -444 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | f3d43e69269d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | 3478038cbbbb | screen_failed | S2 -447375 % S4 -657904 % S6 -131581 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 36d096ff832f | screen_failed | S2 -371 % S4 -569 % S6 -198 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 3be0e2db1742 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | ee36659ff0e4 | screen_failed | S2 -648371 % S4 -953487 % S6 -190701 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 608c93ad1400 | screen_failed | S2 -657438 % S4 -966821 % S6 -193817 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 915aa59f32d9 | screen_failed | S2 -397 % S4 -556 % S6 -232 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | a062fafdf364 | screen_failed | S2 -635 % S4 -933 % S6 -206 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 705df4a1b236 | screen_failed | S2 -541026 % S4 -795626 % S6 -167425 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | efb827cdb203 | screen_failed | S2 -177 % S4 -311 % S6 -97 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | d64d5d895a13 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 6f4b6384b5ed | screen_failed | S2 -646075 % S4 -950110 % S6 -190022 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | df343be57fc0 | screen_failed | S2 -524897 % S4 -771907 % S6 -162503 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 0673b5e64458 | screen_failed | S2 -382 % S4 -570 % S6 -299 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | b29a2771dd5f | screen_failed | S2 -514 % S4 -756 % S6 -151 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 7d139b14a4b0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 149dc785be48 | screen_failed | S2 -182763 % S4 -268768 % S6 -73013 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | eb0a87dffab6 | screen_failed | S2 -503466 % S4 -740391 % S6 -148078 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | cf672a8b0826 | screen_failed | S2 -27346 % S4 -40218 % S6 -8913 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 5daf5ab9ae2d | screen_failed | S2 -535 % S4 -786 % S6 -264 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 107913dc25ab | screen_failed | S2 -477495 % S4 -702200 % S6 -142218 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 18572ed2437e | screen_failed | S2 -271 % S4 -404 % S6 -163 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | fcfc9d013abb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | ca0d9034dd9a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 6558638a6ce6 | screen_failed | S2 -21 % S4 -31 % S6 -45 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | b1fd13e1bdd7 | screen_failed | S2 -21 % S4 -31 % S6 -7 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 0568feadf2a2 | screen_failed | S2 -218388 % S4 -321159 % S6 -77912 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 664a0ad17e51 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | de31dd9c7501 | screen_failed | S2 -241987 % S4 -355829 % S6 -71227 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | e5dc7c8c44bc | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | febeaa7c1fe2 | screen_failed | S2 -25 % S4 -37 % S6 -56 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | ae79df7edc0a | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 22baab9bc86c | screen_failed | S2 -57 % S4 -85 % S6 -28 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | cbf484902211 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | df4f08cb0dad | screen_failed | S2 -3379 % S4 -4970 % S6 -2009 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | 2db183c184e5 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 730da9bf7310 | screen_failed | S2 -2 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 8935d7dfd69f | screen_failed | S2 -497598 % S4 -731766 % S6 -146356 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | f3bc287a863f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | c15bf032805c | screen_failed | S2 -27 % S4 -40 % S6 -10 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 092d846eee2c | screen_failed | S2 -21 % S4 -30 % S6 -7 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | c60c41152670 | screen_failed | S2 -384395 % S4 -565287 % S6 -122562 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | c06235f75f11 | screen_failed | S2 -190414 % S4 -280021 % S6 -80695 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | d8f464aa521b | screen_failed | S2 -19 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | c64736c2501b | screen_failed | S2 -164 % S4 -279 % S6 -90 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 86c9322f37b0 | screen_failed | S2 -609615 % S4 -896492 % S6 -179299 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | d2a4858b0f90 | screen_failed | S2 -22036 % S4 -32405 % S6 -6581 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | 2ee5365aeebb | screen_failed | S2 -574642 % S4 -845062 % S6 -169043 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | a02cdcfbb6cf | screen_failed | S2 -9 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 982311fae673 | screen_failed | S2 -22 % S4 -32 % S6 -6 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | 3b44c13e79ca | screen_failed | S2 -419635 % S4 -617110 % S6 -123425 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 5ee5ed30adec | screen_failed | S2 -72 % S4 -106 % S6 -39 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | a69d6f851f34 | screen_failed | S2 -224400 % S4 -330000 % S6 -66031 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 43ffb15ab190 | screen_failed | S2 82 % S4 81 % S6 -32 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | cc4d33f6f774 | screen_failed | S2 -370 % S4 -544 % S6 -243 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | b63e34d44a29 | screen_failed | S2 -583154 % S4 -857579 % S6 -171529 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | 9908e4243c2a | screen_failed | S2 -540308 % S4 -794571 % S6 -167540 % | - | - | - | underpower |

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
| S1 | 44 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 88 % |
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
| wall time | 3427 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19878 s |
| simulation wall time | 3425 s |
| screening simulations | 2994 |
| screening wall time | 3262 s |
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
