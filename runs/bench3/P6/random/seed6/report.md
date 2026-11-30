# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/random/seed6`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 835b235dec51 | screen_failed | S2 -255 % S4 -1192 % S6 -542 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | eb3c5094776e | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 977946b9a845 | screen_failed | S2 -221 % S4 -1035 % S6 -471 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | b9ddbcab0fc0 | screen_failed | S2 -10 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 8ce09a646ffa | screen_failed | S2 -78200 % S4 -366040 % S6 -166392 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | eec1254b9e8d | screen_failed | S2 -447 % S4 -1977 % S6 -1052 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | fa6c7b10f333 | screen_failed | S2 -224106 % S4 -1049005 % S6 -504304 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 2e1314fe97a6 | screen_failed | S2 -481 % S4 -2254 % S6 -1135 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 19ef87fe298f | screen_failed | S2 -11 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | f5390652b735 | screen_failed | S2 -2 % S4 -9 % S6 -61 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 8990a4f265a9 | screen_failed | S2 -4 % S4 -40 % S6 -24 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | e64f6a68fe9a | screen_failed | S2 -297459 % S4 -1392363 % S6 -645125 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | a92f231a9657 | screen_failed | S2 -458881 % S4 -2147953 % S6 -976342 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 3beb5bd080da | screen_failed | S2 -456466 % S4 -2136650 % S6 -971205 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 91d0450e8ead | screen_failed | S2 -5 % S4 -22 % S6 -38 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | b73654c3cd0e | screen_failed | S2 -326391 % S4 -1527788 % S6 -714307 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | fb592508ffdb | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 8543019895d0 | screen_failed | S2 -127103 % S4 -594949 % S6 -292994 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | b038693635b8 | screen_failed | S2 -9 % S4 -54 % S6 -20 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 5a6d09bf60ed | screen_failed | S2 -360 % S4 -1685 % S6 -766 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | f313e2690655 | screen_failed | S2 -427302 % S4 -2000136 % S6 -909153 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 4e84644a38f9 | screen_failed | S2 -197376 % S4 -923890 % S6 -428266 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 97856381a203 | screen_failed | S2 -137868 % S4 -645339 % S6 -314592 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | f1a9f31f7ccf | screen_failed | S2 -45 % S4 -211 % S6 -97 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 9aa486709ec6 | screen_failed | S2 -34512 % S4 -161544 % S6 -73429 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 6edc3fc17925 | screen_failed | S2 -33 % S4 -142 % S6 -72 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | ef7cf433e828 | screen_failed | S2 -468 % S4 -2189 % S6 -1070 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | aa52186dda65 | screen_failed | S2 -424976 % S4 -1989248 % S6 -904210 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | b134f07327ac | screen_failed | S2 -386172 % S4 -1807612 % S6 -837951 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 38412ed63400 | screen_failed | S2 -29 % S4 -109 % S6 -79 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 0dd1ad7f1e9d | screen_failed | S2 -3551 % S4 -16622 % S6 -7556 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 4ad43afc4a35 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 3a6273fdc7c0 | screen_failed | S2 -319 % S4 -1489 % S6 -679 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 0a10cb28e556 | screen_failed | S2 -448427 % S4 -2099034 % S6 -954100 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | f07e52f4611f | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 767939e7372d | screen_failed | S2 -460290 % S4 -2154548 % S6 -979340 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 2dd6be6b7553 | screen_failed | S2 -370980 % S4 -1736501 % S6 -789319 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 119a3499e1fe | screen_failed | S2 -340 % S4 -1594 % S6 -726 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 87e430fdd66f | screen_failed | S2 -224104 % S4 -1048997 % S6 -504304 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 1c13d6914044 | screen_failed | S2 -27 % S4 -122 % S6 -58 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 21e7e165bdb2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 5f462d549645 | screen_failed | S2 -314488 % S4 -1472074 % S6 -688284 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 69c7b0c3e1ef | screen_failed | S2 -462032 % S4 -2162701 % S6 -983046 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | b7f85c8b7ea7 | screen_failed | S2 -1 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 2a07a7d62297 | screen_failed | S2 -21 % S4 -92 % S6 -47 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | cc5a8de7f52f | screen_failed | S2 -0 % S4 -0 % S6 2 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | ed6cd06ed1c4 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | b23d479f6671 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 65b524a775d4 | screen_failed |  | - | - | - | sim_failed |
| 17 | 2 | random-050 | new_topology | 031e03a5f781 | screen_failed | S2 -7699 % S4 -36038 % S6 -16757 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 1fbed6c8fb5b | screen_failed | S2 -259707 % S4 -1215644 % S6 -562360 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 32bf1bac3992 | screen_failed | S2 -453580 % S4 -2123141 % S6 -965063 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 287c81a9ec9f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 908256246e15 | screen_failed | S2 -389516 % S4 -1823268 % S6 -828759 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 31978a3b4413 | screen_failed | S2 -456079 % S4 -2134838 % S6 -970381 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 3a57dded1827 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | f506c4664eb2 | screen_failed | S2 -7 % S4 -38 % S6 -18 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 80f0788fb850 | screen_failed | S2 -212443 % S4 -994415 % S6 -478124 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | d37996656ab3 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 6a39151899c1 | screen_failed | S2 -9 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | a4eef860b642 | screen_failed | S2 -402109 % S4 -1882211 % S6 -855551 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 98d3d871d939 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 0179b443d0c3 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 7f2c4f09a2a4 | screen_failed | S2 -431753 % S4 -2020971 % S6 -920095 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 4b2b95b8e72b | screen_failed | S2 -5988 % S4 -28118 % S6 -12837 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 72f1855b5f64 | screen_failed | S2 -267434 % S4 -1251821 % S6 -579898 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | d229ba987d65 | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | c66bf998fc58 | screen_failed | S2 -14 % S4 -62 % S6 -29 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | eb766fee7548 | screen_failed | S2 -90365 % S4 -423116 % S6 -207467 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 55e9fe63c4d2 | screen_failed | S2 -34 % S4 -157 % S6 -100 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 6200961a68c9 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | bc97cec1a8e6 | screen_failed | S2 -116 % S4 -541 % S6 -248 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 6bb6e457bbac | screen_failed | S2 -439670 % S4 -2058031 % S6 -935469 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | f82d6a6758a8 | screen_failed | S2 -269522 % S4 -1261593 % S6 -609905 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 89bc761c6d61 | screen_failed | S2 -269130 % S4 -1259758 % S6 -609207 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 33bcfb4557d5 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | e3e507740f0b | screen_failed | S2 -458422 % S4 -2145804 % S6 -975365 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | f496533fced3 | screen_failed | S2 -268614 % S4 -1257336 % S6 -583099 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 1a11648aeda3 | screen_failed | S2 -2803 % S4 -13122 % S6 -5965 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 3c6612642b5e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 545d25ac19e3 | screen_failed | S2 -167 % S4 -780 % S6 -355 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 8fe02dbe3db7 | screen_failed | S2 -4161 % S4 -19470 % S6 -8999 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 1bfb50bbe018 | screen_failed | S2 -391079 % S4 -1830571 % S6 -848562 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 5ec13ff40994 | screen_failed | S2 -6385 % S4 -29887 % S6 -13585 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | a0bf9c7bd4af | screen_failed | S2 -458881 % S4 -2147953 % S6 -976346 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 08cd13e85226 | screen_failed | S2 -453119 % S4 -2120981 % S6 -964082 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 6a887dda17a4 | screen_failed | S2 -423538 % S4 -1982520 % S6 -901146 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 7d6cd58c0084 | screen_failed | S2 -165581 % S4 -775060 % S6 -383186 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | a42a60ec66d5 | screen_failed | S2 -5642 % S4 -26410 % S6 -12006 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 08c5e6221a5d | screen_failed | S2 -612 % S4 -2867 % S6 -1302 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 89d6ca0c4967 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 0aaec78a4ccf | screen_failed | S2 -185 % S4 -865 % S6 -475 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 2d3f33d15384 | screen_failed | S2 -303390 % S4 -1420121 % S6 -650343 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 481b5ba6ce40 | screen_failed | S2 -460474 % S4 -2155412 % S6 -979733 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | d1a4b6c2d4f1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 12df07ec4d24 | screen_failed | S2 -27 % S4 -110 % S6 -54 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 74effce40577 | screen_failed | S2 -281967 % S4 -1319869 % S6 -612066 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 77ca02a27bc3 | screen_failed | S2 -390890 % S4 -1829696 % S6 -848169 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | d852fd5fc8b2 | screen_failed | S2 -4118 % S4 -19269 % S6 -9003 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | 82ea267adc20 | screen_failed | S2 -10 % S4 -49 % S6 -24 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | fb73f719943b | screen_failed | S2 -387088 % S4 -1811903 % S6 -823592 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | f868e5d3a220 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 273624310295 | screen_failed | S2 -333718 % S4 -1561993 % S6 -724251 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 6b428b19dc87 | screen_failed | S2 -457441 % S4 -2141214 % S6 -973279 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 779757be7ec2 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 89570ff52524 | screen_failed | S2 -269128 % S4 -1259749 % S6 -609204 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 56ac6e567aad | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 797ac07c9997 | screen_failed | S2 -460209 % S4 -2154171 % S6 -979169 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 4e205ea28edd | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 9f02eb1b326c | screen_failed | S2 -386515 % S4 -1809207 % S6 -822372 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 87b1dbd10fea | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | a816d35f9afc | screen_failed | S2 -372371 % S4 -1743013 % S6 -792279 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | e98c51b9e5ab | screen_failed | S2 -1590 % S4 -7441 % S6 -3383 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 0dbec3576600 | screen_failed | S2 -53176 % S4 -248911 % S6 -113168 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 0ae6bd91ed6f | screen_failed | S2 -30 % S4 -141 % S6 -65 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 5dfd6d9b2597 | screen_failed | S2 -34599 % S4 -161952 % S6 -73615 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 768d2d33d284 | screen_failed | S2 -445346 % S4 -2084597 % S6 -947544 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | 73375177e371 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 1fc92aa70d76 | screen_failed | S2 -441252 % S4 -2065434 % S6 -938837 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 6e9ed7f9eeca | screen_failed | S2 -17 % S4 -84 % S6 -36 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 9ee92b7dffde | screen_failed | S2 -261677 % S4 -1224990 % S6 -572967 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 23d7360e576f | screen_failed | S2 -54 % S4 -253 % S6 -116 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 960e2a195cd4 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 791b6575528a | screen_failed | S2 -322335 % S4 -1508802 % S6 -705489 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | b7eee6887964 | screen_failed | S2 -439671 % S4 -2058036 % S6 -935471 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | f05662ad9b13 | screen_failed | S2 -388068 % S4 -1816488 % S6 -839126 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 3bf690de3ec7 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 5031cf1d8402 | screen_failed | S2 -13 % S4 -60 % S6 -28 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | a881964e36ba | screen_failed | S2 -287227 % S4 -1344468 % S6 -633135 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | d6dce4e00e5a | screen_failed | S2 -446381 % S4 -2089442 % S6 -949832 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | ba9d0bbda90a | screen_failed | S2 -272074 % S4 -1273538 % S6 -589934 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | f63fe6454920 | screen_failed | S4 -3198 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | e472ca836a4a | screen_failed | S2 -451270 % S4 -2112329 % S6 -960150 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 79c84a3c29f7 | screen_failed | S2 -10094 % S4 -47705 % S6 -23599 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 9d41c7fcdad4 | screen_failed | S2 -4016 % S4 -18799 % S6 -8545 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | d52e0984ca05 | screen_failed | S2 -461929 % S4 -2162221 % S6 -982828 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 0429ba91f2dc | screen_failed | S2 -226074 % S4 -1058218 % S6 -481009 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 46dc5b8aaab3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 1ef8b5f3a33a | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 77217c086984 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 525f9ecdbf16 | screen_failed | S2 -15 % S4 -72 % S6 -35 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 8534c709ec16 | screen_failed | S2 -241326 % S4 -1129610 % S6 -526074 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | d9c695076773 | screen_failed | S2 -378192 % S4 -1770259 % S6 -804664 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | c52c7efe8795 | screen_failed | S2 -393824 % S4 -1843431 % S6 -854541 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 3b17c3870ee2 | screen_failed | S2 -281723 % S4 -1318705 % S6 -599411 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 34b6da662719 | screen_failed | S2 -165447 % S4 -774431 % S6 -382889 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | a225685e8b77 | screen_failed | S2 -186 % S4 -870 % S6 -396 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | b8bfbd910a20 | screen_failed | S2 -337699 % S4 -1580717 % S6 -731959 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 2f0af3ed38d9 | screen_failed | S2 -341 % S4 -1598 % S6 -726 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | f6384019d2c6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | f03e83b39f1b | screen_failed | S2 -500 % S4 -2867 % S6 -1147 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 109d19840e99 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 1309516e4ff4 | screen_failed | S2 -9 % S4 -43 % S6 -19 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 134ddd22daf0 | screen_failed | S2 -207209 % S4 -969882 % S6 -480812 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 5155ae4e9657 | screen_failed | S2 -452250 % S4 -2116915 % S6 -962234 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 9a30b6bf7447 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | b0db6bae2f5f | screen_failed | S2 -436315 % S4 -2042323 % S6 -928329 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 2a42fd0ac482 | screen_failed | S2 -168146 % S4 -787068 % S6 -388183 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 279a431a0c52 | screen_failed | S2 -75813 % S4 -354868 % S6 -161304 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | b9053cf472c9 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | b3d3b1031935 | screen_failed | S2 -16 % S4 -69 % S6 -57 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | f4cad1038358 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 054f03cfe3d2 | screen_failed | S2 -1198 % S4 -5609 % S6 -2598 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 91441f2ee6db | screen_failed | S2 -459234 % S4 -2149592 % S6 -977093 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 7b827b6c055e | screen_failed | S2 -452573 % S4 -2118427 % S6 -962922 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 1a61f9c32823 | screen_failed | S2 -168 % S4 -785 % S6 -386 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | b98f5c62b0f3 | screen_failed | S2 -5752 % S4 -26925 % S6 -12538 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | 281a7a69c1a0 | screen_failed | S2 -1956 % S4 -9145 % S6 -4861 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 28842f88a361 | screen_failed | S2 -371503 % S4 -1738951 % S6 -790433 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 77dfafe4eb58 | screen_failed | S2 -1546 % S4 -7236 % S6 -3457 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | df2dcfab4167 | screen_failed | S2 -170 % S4 -793 % S6 -362 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 2c71a7b8cbdb | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 129e216c374b | screen_failed | S2 -161958 % S4 -758104 % S6 -344592 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 9f527b3204d3 | screen_failed | S2 4 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 205c96ca04b0 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | ddffa36b7ac1 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | f736ec2c61ff | screen_failed | S2 -289 % S4 -1352 % S6 -624 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 2e53c178c12b | screen_failed | S2 -232 % S4 -1087 % S6 -520 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | e187ab3fae80 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 334829b84758 | screen_failed | S2 -304979 % S4 -1427560 % S6 -648891 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 26daf6f8f19f | screen_failed | S2 -11 % S4 -50 % S6 -51 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | cfc6bd353a0e | screen_failed | S2 -717 % S4 -3360 % S6 -1601 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 2a69fcd85648 | screen_failed | S2 -10363 % S4 -48509 % S6 -22572 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | a4f2fe13a2f3 | screen_failed | S2 -745 % S4 -3487 % S6 -1625 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | cac83706e68c | screen_failed | S2 -304543 % S4 -1425519 % S6 -677179 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 73b3126089f5 | screen_failed | S2 -11 % S4 -50 % S6 -53 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 0e39930ccfac | screen_failed | S2 -74021 % S4 -346481 % S6 -162456 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 3165f281d9b2 | screen_failed | S2 -1554 % S4 -7274 % S6 -3306 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | aaa576ae68e2 | screen_failed |  | - | - | - | sim_failed |
| 64 | 1 | random-190 | new_topology | bf01fe068bc1 | screen_failed | S2 -8 % S4 -39 % S6 -76 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | d5fab8420d24 | screen_failed | S2 -13 % S4 -62 % S6 -28 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 41817fdde723 | screen_failed | S2 -113 % S4 -524 % S6 -241 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | b0e00dddb817 | screen_failed | S2 -756 % S4 -3537 % S6 -1637 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | f3d43e69269d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | 3478038cbbbb | screen_failed | S2 -322098 % S4 -1507692 % S6 -685315 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 36d096ff832f | screen_failed | S2 -586 % S4 -2214 % S6 -1302 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 3be0e2db1742 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | ee36659ff0e4 | screen_failed | S2 -448145 % S4 -2097683 % S6 -953502 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 608c93ad1400 | screen_failed | S2 -464227 % S4 -2172978 % S6 -987717 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 915aa59f32d9 | screen_failed | S2 -486 % S4 -2010 % S6 -1023 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | a062fafdf364 | screen_failed | S2 -211 % S4 -988 % S6 -466 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 705df4a1b236 | screen_failed | S2 -396190 % S4 -1854505 % S6 -859571 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | efb827cdb203 | screen_failed | S2 -234 % S4 -1091 % S6 -564 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | d64d5d895a13 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 6f4b6384b5ed | screen_failed | S2 -438117 % S4 -2050759 % S6 -932163 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | df343be57fc0 | screen_failed | S2 -384852 % S4 -1801436 % S6 -835094 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 0673b5e64458 | screen_failed | S2 -414 % S4 -1769 % S6 -1040 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | b29a2771dd5f | screen_failed | S2 -222 % S4 -1037 % S6 -471 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 7d139b14a4b0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 149dc785be48 | screen_failed | S2 -207142 % S4 -969567 % S6 -480659 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | eb0a87dffab6 | screen_failed | S2 -402412 % S4 -1883632 % S6 -856197 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | cf672a8b0826 | screen_failed | S2 -23291 % S4 -109007 % S6 -49724 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 5daf5ab9ae2d | screen_failed | S2 -525 % S4 -2458 % S6 -1117 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 107913dc25ab | screen_failed | S2 -381742 % S4 -1786780 % S6 -812486 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 18572ed2437e | screen_failed | S2 -356 % S4 -1667 % S6 -777 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | fcfc9d013abb | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | ca0d9034dd9a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 6558638a6ce6 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | b1fd13e1bdd7 | screen_failed | S2 -11 % S4 -50 % S6 -26 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 0568feadf2a2 | screen_failed | S2 -224319 % S4 -1050004 % S6 -504721 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 664a0ad17e51 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | de31dd9c7501 | screen_failed | S2 -227930 % S4 -1066619 % S6 -484925 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | e5dc7c8c44bc | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | febeaa7c1fe2 | screen_failed | S2 -12 % S4 -56 % S6 -54 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | ae79df7edc0a | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 22baab9bc86c | screen_failed | S2 -50 % S4 -233 % S6 -107 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | cbf484902211 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | df4f08cb0dad | screen_failed | S2 -3243 % S4 -15180 % S6 -6922 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | 2db183c184e5 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 730da9bf7310 | screen_failed | S2 -1 % S4 -5 % S6 -13 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 8935d7dfd69f | screen_failed | S2 -343936 % S4 -1609915 % S6 -731787 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | f3bc287a863f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | c15bf032805c | screen_failed | S2 -15 % S4 -69 % S6 -34 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 092d846eee2c | screen_failed | S2 -10 % S4 -47 % S6 -22 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | c60c41152670 | screen_failed | S2 -304573 % S4 -1425662 % S6 -666690 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | c06235f75f11 | screen_failed | S2 -208624 % S4 -976538 % S6 -495671 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | d8f464aa521b | screen_failed | S2 -10 % S4 -45 % S6 -23 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | c64736c2501b | screen_failed | S2 -165 % S4 -771 % S6 -407 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 86c9322f37b0 | screen_failed | S2 -418838 % S4 -1960576 % S6 -891144 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | d2a4858b0f90 | screen_failed | S2 -15274 % S4 -71496 % S6 -32498 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | 2ee5365aeebb | screen_failed | S2 -320444 % S4 -1499951 % S6 -692910 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | a02cdcfbb6cf | screen_failed | S2 -5 % S4 -21 % S6 -12 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 982311fae673 | screen_failed | S2 -11 % S4 -54 % S6 -24 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | 3b44c13e79ca | screen_failed | S2 -286573 % S4 -1341406 % S6 -609730 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 5ee5ed30adec | screen_failed | S2 -69 % S4 -322 % S6 -148 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | a69d6f851f34 | screen_failed | S2 -128219 % S4 -600174 % S6 -272827 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 43ffb15ab190 | evaluated | S2 160 % S4 193 % S6 242 % | c0001 | 0/6 | 1.74 | overvoltage / ripple |
| 83 | 2 | random-248 | new_topology | cc4d33f6f774 | screen_failed | S2 -461 % S4 -2157 % S6 -1049 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | b63e34d44a29 | screen_failed | S2 -403083 % S4 -1886694 % S6 -857627 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-247 | 8 | 1.74 | 2.90 | c0004 | 0/6 |

10 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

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
| S2 | 12 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 12 % |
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
| wall time | 3597 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3206 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21592 s |
| simulation wall time | 3596 s |
| screening simulations | 2982 |
| screening wall time | 3328 s |
| value sizing wall time | 63 s |
| designs proposed / invalid / duplicate | 249 / 0 / 0 |
| structures / passed the screen | 249 / 1 |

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
