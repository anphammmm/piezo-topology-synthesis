# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/random/seed6`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 4.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 5.5 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 4.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 100 | 25 | 2.2e+03 | 27 |
| S2 | search | heavy load | 60 | 100 | 25 | 1e+03 | 27 |
| S3 | search | strong excitation, light load | 120 | 100 | 25 | 1e+04 | 27 |
| S4 | search | weak excitation | 40 | 100 | 25 | 4.7e+03 | 27 |
| S5 | search | low frequency | 50 | 80 | 25 | 3.3e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 100 | 30 | 2.2e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 45 | 100 | 25 | 3.3e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 120 | 21.2 | 1.5e+03 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 100 | 25 | 2.2e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 100 | 25 | 1.5e+03 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | random-001 | new_topology | 835b235dec51 | screen_failed | S2 -138216 % S4 -649613 % S6 -313344 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | eb3c5094776e | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 977946b9a845 | screen_failed | S2 -562 % S4 -2640 % S6 -1236 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | b9ddbcab0fc0 | screen_failed | S2 -14 % S4 -64 % S6 -30 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 8ce09a646ffa | screen_failed | S2 -166494 % S4 -782529 % S6 -366313 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | eec1254b9e8d | screen_failed | S2 -1248 % S4 -5730 % S6 -2917 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | fa6c7b10f333 | screen_failed | S2 -671330 % S4 -3155249 % S6 -1508582 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 2e1314fe97a6 | screen_failed | S2 -1313 % S4 -6176 % S6 -3117 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 19ef87fe298f | screen_failed | S2 -204019 % S4 -958889 % S6 -437117 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | f5390652b735 | screen_failed | S2 -2 % S4 -10 % S6 -74 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 8990a4f265a9 | screen_failed | S2 -10 % S4 -48 % S6 -30 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | e64f6a68fe9a | screen_failed | S2 -760530 % S4 -3574492 % S6 -1686984 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | a92f231a9657 | screen_failed | S2 -976342 % S4 -4588807 % S6 -2147952 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 3beb5bd080da | screen_failed | S2 -971205 % S4 -4564662 % S6 -2136650 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 91d0450e8ead | screen_failed | S2 -8 % S4 -36 % S6 -52 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | b73654c3cd0e | screen_failed | S2 -810132 % S4 -3807623 % S6 -1805159 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | fb592508ffdb | screen_failed | S2 -137474 % S4 -646128 % S6 -311770 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 8543019895d0 | screen_failed | S2 -534389 % S4 -2511629 % S6 -1200682 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | b038693635b8 | screen_failed | S2 -16 % S4 -75 % S6 -35 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 5a6d09bf60ed | screen_failed | S2 -1254 % S4 -5894 % S6 -2759 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | f313e2690655 | screen_failed | S2 -909153 % S4 -4273017 % S6 -2000136 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 4e84644a38f9 | screen_failed | S2 -519393 % S4 -2441145 % S6 -1151906 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 97856381a203 | screen_failed | S2 -542353 % S4 -2549060 % S6 -1218082 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | f1a9f31f7ccf | screen_failed | S2 -100 % S4 -471 % S6 -220 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 9aa486709ec6 | screen_failed | S2 -271438 % S4 -1275761 % S6 -588130 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 6edc3fc17925 | screen_failed | S2 -204101 % S4 -959255 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | ef7cf433e828 | screen_failed | S2 -1279 % S4 -6010 % S6 -2945 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | aa52186dda65 | screen_failed | S2 -904224 % S4 -4249850 % S6 -1989492 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | b134f07327ac | screen_failed | S2 -877508 % S4 -4124286 % S6 -1949677 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 38412ed63400 | screen_failed | S2 -59 % S4 -186 % S6 -141 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 0dd1ad7f1e9d | screen_failed | S2 -12571 % S4 -59082 % S6 -27655 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 4ad43afc4a35 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 3a6273fdc7c0 | screen_failed | S2 -827 % S4 -3888 % S6 -1822 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 0a10cb28e556 | screen_failed | S2 -954106 % S4 -4484316 % S6 -2099034 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | f07e52f4611f | screen_failed | S2 -12 % S4 -54 % S6 -26 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 767939e7372d | screen_failed | S2 -979340 % S4 -4602898 % S6 -2154548 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 2dd6be6b7553 | screen_failed | S2 -789328 % S4 -3709843 % S6 -1736529 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 119a3499e1fe | screen_failed | S2 -1185 % S4 -5567 % S6 -2606 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 87e430fdd66f | screen_failed | S2 -671330 % S4 -3155251 % S6 -1508580 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 1c13d6914044 | screen_failed | S2 -83 % S4 -387 % S6 -184 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 21e7e165bdb2 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 5f462d549645 | screen_failed | S2 -780799 % S4 -3669754 % S6 -1739596 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 69c7b0c3e1ef | screen_failed | S2 -983046 % S4 -4620315 % S6 -2162701 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | b7f85c8b7ea7 | screen_failed | S2 -3 % S4 -15 % S6 -8 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 2a07a7d62297 | screen_failed |  | - | - | - | sim_failed |
| 16 | 1 | random-046 | new_topology | cc5a8de7f52f | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | ed6cd06ed1c4 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | b23d479f6671 | screen_failed | S2 -16 % S4 -76 % S6 -36 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 65b524a775d4 | screen_failed |  | - | - | - | sim_failed |
| 17 | 2 | random-050 | new_topology | 031e03a5f781 | screen_failed | S2 -18754 % S4 -88145 % S6 -41721 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 1fbed6c8fb5b | screen_failed | S2 -682148 % S4 -3206089 % S6 -1511179 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 32bf1bac3992 | screen_failed | S2 -965068 % S4 -4535821 % S6 -2123148 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 287c81a9ec9f | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 908256246e15 | screen_failed | S2 -828757 % S4 -3895158 % S6 -1823266 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 31978a3b4413 | screen_failed | S2 -970381 % S4 -4560788 % S6 -2134837 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 3a57dded1827 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | f506c4664eb2 | screen_failed | S2 -9 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 80f0788fb850 | screen_failed | S2 -635333 % S4 -2986066 % S6 -1427832 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | d37996656ab3 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 6a39151899c1 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | a4eef860b642 | screen_failed | S2 -855551 % S4 -4021088 % S6 -1882211 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 98d3d871d939 | screen_failed | S2 -52495 % S4 -246725 % S6 -113023 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 0179b443d0c3 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 7f2c4f09a2a4 | screen_failed | S2 -927237 % S4 -4358016 % S6 -2051718 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 4b2b95b8e72b | screen_failed | S2 -203860 % S4 -958140 % S6 -437296 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 72f1855b5f64 | screen_failed | S2 -706807 % S4 -3321994 % S6 -1566998 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | d229ba987d65 | screen_failed | S2 -12 % S4 -57 % S6 -27 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | c66bf998fc58 | screen_failed | S2 -21 % S4 -93 % S6 -45 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | eb766fee7548 | screen_failed | S2 -358167 % S4 -1683532 % S6 -804974 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 55e9fe63c4d2 | screen_failed | S2 -91 % S4 -431 % S6 -237 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 6200961a68c9 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | bc97cec1a8e6 | screen_failed | S2 -371 % S4 -1689 % S6 -802 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 6bb6e457bbac | screen_failed | S2 -935468 % S4 -4396701 % S6 -2058031 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | f82d6a6758a8 | screen_failed | S2 -742437 % S4 -3489452 % S6 -1676157 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 89bc761c6d61 | screen_failed | S2 -742146 % S4 -3488087 % S6 -1675591 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 33bcfb4557d5 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | e3e507740f0b | screen_failed | S2 -975365 % S4 -4584217 % S6 -2145804 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | f496533fced3 | screen_failed | S2 -609055 % S4 -2862544 % S6 -1353542 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 1a11648aeda3 | screen_failed | S2 -9934 % S4 -46687 % S6 -21857 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 3c6612642b5e | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 545d25ac19e3 | screen_failed | S2 -423 % S4 -1988 % S6 -930 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 8fe02dbe3db7 | screen_failed | S2 -13771 % S4 -64732 % S6 -30523 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 1bfb50bbe018 | screen_failed | S2 -888705 % S4 -4176915 % S6 -1974500 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 5ec13ff40994 | screen_failed | S2 -22619 % S4 -106310 % S6 -49762 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | a0bf9c7bd4af | screen_failed | S2 -976343 % S4 -4588813 % S6 -2147981 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 08cd13e85226 | screen_failed | S2 -964082 % S4 -4531187 % S6 -2120981 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 6a887dda17a4 | screen_failed | S2 -901145 % S4 -4235380 % S6 -1982518 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 7d6cd58c0084 | screen_failed | S2 -596779 % S4 -2804863 % S6 -1348372 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | a42a60ec66d5 | screen_failed | S2 -116217 % S4 -546222 % S6 -263696 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 08c5e6221a5d | screen_failed | S2 -1302 % S4 -6120 % S6 -2864 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 89d6ca0c4967 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 0aaec78a4ccf | screen_failed | S2 -204223 % S4 -959850 % S6 -437622 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 2d3f33d15384 | screen_failed | S2 -702249 % S4 -3300568 % S6 -1549316 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 481b5ba6ce40 | screen_failed | S2 -979733 % S4 -4604743 % S6 -2155412 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | d1a4b6c2d4f1 | screen_failed | S2 -161824 % S4 -760571 % S6 -347000 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 12df07ec4d24 | screen_failed | S2 -39 % S4 -168 % S6 -84 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 74effce40577 | screen_failed | S2 -639529 % S4 -3005825 % S6 -1421240 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 77ca02a27bc3 | screen_failed | S2 -888256 % S4 -4174805 % S6 -1973536 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | d852fd5fc8b2 | screen_failed | S2 -71601 % S4 -336194 % S6 -171143 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | 82ea267adc20 | screen_failed | S2 -15 % S4 -69 % S6 -34 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | fb73f719943b | screen_failed | S2 -823592 % S4 -3870884 % S6 -1811903 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | f868e5d3a220 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 273624310295 | screen_failed | S2 -757612 % S4 -3560672 % S6 -1683459 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 6b428b19dc87 | screen_failed | S2 -973279 % S4 -4574411 % S6 -2141214 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 779757be7ec2 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 89570ff52524 | screen_failed | S2 -742145 % S4 -3488081 % S6 -1675588 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 56ac6e567aad | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 797ac07c9997 | screen_failed | S2 -979229 % S4 -4602378 % S6 -2154304 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 4e205ea28edd | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 9f02eb1b326c | screen_failed | S2 -822455 % S4 -3865523 % S6 -1809403 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 87b1dbd10fea | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | a816d35f9afc | screen_failed | S2 -792277 % S4 -3723702 % S6 -1743009 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | e98c51b9e5ab | screen_failed | S2 -5613 % S4 -26383 % S6 -12351 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 0dbec3576600 | screen_failed | S2 -116798 % S4 -548951 % S6 -258397 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 0ae6bd91ed6f | screen_failed | S2 -65 % S4 -307 % S6 -144 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 5dfd6d9b2597 | screen_failed | S2 -73614 % S4 -345987 % S6 -161953 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 768d2d33d284 | screen_failed | S2 -947544 % S4 -4453455 % S6 -2084596 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | 73375177e371 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 1fc92aa70d76 | screen_failed | S2 -938833 % S4 -4412515 % S6 -2065437 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 6e9ed7f9eeca | screen_failed | S2 -46 % S4 -226 % S6 -102 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 9ee92b7dffde | screen_failed | S2 -648575 % S4 -3048445 % S6 -1446058 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 23d7360e576f | screen_failed | S2 -164 % S4 -767 % S6 -372 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 960e2a195cd4 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 791b6575528a | screen_failed | S2 -800155 % S4 -3760729 % S6 -1783015 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | b7eee6887964 | screen_failed | S2 -935470 % S4 -4396710 % S6 -2058035 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | f05662ad9b13 | screen_failed | S2 -869005 % S4 -4084323 % S6 -1927838 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 3bf690de3ec7 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 5031cf1d8402 | screen_failed | S2 -18 % S4 -81 % S6 -39 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | a881964e36ba | screen_failed | S2 -732780 % S4 -3444064 % S6 -1643483 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | d6dce4e00e5a | screen_failed | S2 -949952 % S4 -4464775 % S6 -2091875 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | ba9d0bbda90a | screen_failed | S2 -719167 % S4 -3380083 % S6 -1594367 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | f63fe6454920 | screen_failed | S2 -2257 % S4 -10303 % S6 -5086 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | e472ca836a4a | screen_failed | S2 -960149 % S4 -4512701 % S6 -2112328 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 79c84a3c29f7 | screen_failed | S2 -38119 % S4 -179614 % S6 -86969 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 9d41c7fcdad4 | screen_failed | S2 -210608 % S4 -989859 % S6 -451866 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | d52e0984ca05 | screen_failed | S2 -982827 % S4 -4619289 % S6 -2162220 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 0429ba91f2dc | screen_failed | S2 -481003 % S4 -2260716 % S6 -1058208 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 46dc5b8aaab3 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 1ef8b5f3a33a | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 77217c086984 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 525f9ecdbf16 | screen_failed | S2 -123972 % S4 -582652 % S6 -266093 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 8534c709ec16 | screen_failed | S2 -601847 % S4 -2828679 % S6 -1338134 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | d9c695076773 | screen_failed | S2 -804667 % S4 -3781918 % S6 -1770261 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | c52c7efe8795 | screen_failed | S2 -895019 % S4 -4206589 % S6 -1988562 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 3b17c3870ee2 | screen_failed | S2 -416260 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 34b6da662719 | screen_failed | S2 -596705 % S4 -2804512 % S6 -1348195 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | a225685e8b77 | screen_failed | S2 -265 % S4 -1245 % S6 -583 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | b8bfbd910a20 | screen_failed | S2 -790490 % S4 -3715302 % S6 -1754527 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 2f0af3ed38d9 | screen_failed | S2 -872 % S4 -4098 % S6 -1918 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | f6384019d2c6 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | f03e83b39f1b | screen_failed | S2 -2412 % S4 -11375 % S6 -5345 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 109d19840e99 | screen_failed | S2 -12 % S4 -58 % S6 -61 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 1309516e4ff4 | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 134ddd22daf0 | screen_failed | S2 -664224 % S4 -3121837 % S6 -1508002 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 5155ae4e9657 | screen_failed | S2 -962234 % S4 -4522499 % S6 -2116914 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 9a30b6bf7447 | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | b0db6bae2f5f | screen_failed | S2 -922189 % S4 -4334287 % S6 -2028815 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 2a42fd0ac482 | screen_failed | S2 -598826 % S4 -2814482 % S6 -1352759 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 279a431a0c52 | screen_failed | S2 -180766 % S4 -849602 % S6 -397686 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | b9053cf472c9 | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | b3d3b1031935 | screen_failed | S2 -59 % S4 -267 % S6 -165 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | f4cad1038358 | screen_failed | S2 -2 % S4 -11 % S6 -74 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 054f03cfe3d2 | screen_failed | S2 -6667 % S4 -31335 % S6 -14779 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 91441f2ee6db | screen_failed | S2 -977087 % S4 -4592293 % S6 -2149591 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 7b827b6c055e | screen_failed | S2 -968729 % S4 -4553027 % S6 -2131204 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 1a61f9c32823 | screen_failed | S2 -502 % S4 -2344 % S6 -1137 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | b98f5c62b0f3 | screen_failed | S2 -176005 % S4 -827224 % S6 -377613 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | 281a7a69c1a0 | screen_failed | S2 -4274 % S4 -20084 % S6 -9908 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 28842f88a361 | screen_failed | S2 -777424 % S4 -3653893 % S6 -1710333 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 77dfafe4eb58 | screen_failed | S2 -4564 % S4 -21453 % S6 -10350 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | df2dcfab4167 | screen_failed | S2 -353 % S4 -1661 % S6 -776 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 2c71a7b8cbdb | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 129e216c374b | screen_failed | S2 -344875 % S4 -1620916 % S6 -758728 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 9f527b3204d3 | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 205c96ca04b0 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | ddffa36b7ac1 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | f736ec2c61ff | screen_failed | S2 -1091 % S4 -5128 % S6 -2415 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 2e53c178c12b | screen_failed | S2 -772 % S4 -3628 % S6 -1738 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | e187ab3fae80 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 334829b84758 | screen_failed | S2 -648891 % S4 -3049786 % S6 -1427560 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 26daf6f8f19f | screen_failed | S2 -13 % S4 -60 % S6 -63 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | cfc6bd353a0e | screen_failed | S2 -1901 % S4 -8942 % S6 -4319 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 2a69fcd85648 | screen_failed | S2 -32683 % S4 -153608 % S6 -72766 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | a4f2fe13a2f3 | screen_failed | S2 -30646 % S4 -144038 % S6 -94253 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | cac83706e68c | screen_failed | S2 -676275 % S4 -3178491 % S6 -1517715 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 73b3126089f5 | screen_failed | S2 -13 % S4 -59 % S6 -65 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 0e39930ccfac | screen_failed | S2 -180321 % S4 -847509 % S6 -402487 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 3165f281d9b2 | screen_failed | S2 -7593 % S4 -35687 % S6 -16704 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | aaa576ae68e2 | screen_failed |  | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | bf01fe068bc1 | screen_failed | S2 -16 % S4 -73 % S6 -105 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | d5fab8420d24 | screen_failed | S2 -29 % S4 -134 % S6 -63 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 41817fdde723 | screen_failed | S2 -179 % S4 -831 % S6 -393 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | b0e00dddb817 | screen_failed | S2 -1624 % S4 -7634 % S6 -3609 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | f3d43e69269d | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | 3478038cbbbb | screen_failed | S2 -657899 % S4 -3092123 % S6 -1447377 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 36d096ff832f | screen_failed | S2 -204136 % S4 -959442 % S6 -437411 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 3be0e2db1742 | screen_failed | S2 -16 % S4 -77 % S6 -36 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | ee36659ff0e4 | screen_failed | S2 -953493 % S4 -4481397 % S6 -2097690 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 608c93ad1400 | screen_failed | S2 -969086 % S4 -4554706 % S6 -2131990 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 915aa59f32d9 | screen_failed | S2 -922 % S4 -3981 % S6 -2026 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | a062fafdf364 | screen_failed | S2 -1057 % S4 -4967 % S6 -2370 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 705df4a1b236 | screen_failed | S2 -899861 % S4 -4229345 % S6 -1999222 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | efb827cdb203 | screen_failed | S2 -204205 % S4 -959763 % S6 -437580 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | d64d5d895a13 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 6f4b6384b5ed | screen_failed | S2 -950109 % S4 -4465513 % S6 -2090240 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | df343be57fc0 | screen_failed | S2 -873952 % S4 -4107574 % S6 -1941784 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 0673b5e64458 | screen_failed | S2 -2191 % S4 -10351 % S6 -4997 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | b29a2771dd5f | screen_failed | S2 -739 % S4 -3474 % S6 -1626 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 7d139b14a4b0 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 149dc785be48 | screen_failed | S2 -664196 % S4 -3121721 % S6 -1507928 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | eb0a87dffab6 | screen_failed | S2 -740387 % S4 -3479817 % S6 -1628851 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | cf672a8b0826 | screen_failed | S2 -46432 % S4 -218200 % S6 -102499 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 5daf5ab9ae2d | screen_failed | S2 -1302 % S4 -6118 % S6 -2864 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 107913dc25ab | screen_failed | S2 -776441 % S4 -3649258 % S6 -1745268 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 18572ed2437e | screen_failed | S2 -131637 % S4 -618693 % S6 -298560 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | fcfc9d013abb | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | ca0d9034dd9a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 6558638a6ce6 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | b1fd13e1bdd7 | screen_failed | S2 -14 % S4 -65 % S6 -37 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 0568feadf2a2 | screen_failed | S2 -671517 % S4 -3156131 % S6 -1508967 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 664a0ad17e51 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | de31dd9c7501 | screen_failed | S2 -356141 % S4 -1673442 % S6 -783489 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | e5dc7c8c44bc | screen_failed | S2 -13 % S4 -59 % S6 -28 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | febeaa7c1fe2 | screen_failed | S2 -25 % S4 -119 % S6 -90 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | ae79df7edc0a | screen_failed | S2 -141749 % S4 -666220 % S6 -322044 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 22baab9bc86c | screen_failed | S2 -124 % S4 -583 % S6 -275 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | cbf484902211 | screen_failed | S2 -196989 % S4 -925846 % S6 -422105 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | df4f08cb0dad | screen_failed |  | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | 2db183c184e5 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 730da9bf7310 | screen_failed | S2 -1 % S4 -7 % S6 -18 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 8935d7dfd69f | screen_failed | S2 -731773 % S4 -3439335 % S6 -1609915 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | f3bc287a863f | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | c15bf032805c | screen_failed | S2 -25 % S4 -114 % S6 -57 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 092d846eee2c | screen_failed | S2 -13 % S4 -63 % S6 -31 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | c60c41152670 | screen_failed | S2 -764348 % S4 -3592437 % S6 -1703317 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | c06235f75f11 | screen_failed | S2 -658595 % S4 -3095397 % S6 -1510697 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | d8f464aa521b | screen_failed | S2 -11 % S4 -53 % S6 -29 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | c64736c2501b | screen_failed |  | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 86c9322f37b0 | screen_failed | S2 -896491 % S4 -4213506 % S6 -1972284 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | d2a4858b0f90 | screen_failed | S2 -32890 % S4 -154581 % S6 -72357 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | 2ee5365aeebb | screen_failed | S2 -845498 % S4 -3973838 % S6 -1863242 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | a02cdcfbb6cf | screen_failed | S2 -9 % S4 -37 % S6 -20 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 982311fae673 | screen_failed | S2 -15 % S4 -73 % S6 -34 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | 3b44c13e79ca | screen_failed | S2 -617116 % S4 -2900447 % S6 -1357656 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 5ee5ed30adec | screen_failed | S2 -168 % S4 -785 % S6 -370 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | a69d6f851f34 | screen_failed | S2 -329999 % S4 -1550994 % S6 -726020 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 43ffb15ab190 | screen_failed | S2 -148 % S4 -1287 % S6 -483 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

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
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |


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
| search | S1 | vout_min | 3.33 | >= 4.5 | -0.26 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S1 | settled | 0.0603 | <= 0.02 | -2.02 |
| search | S2 | vout_min | 3.18 | >= 4.5 | -0.29 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | settled | 0.0507 | <= 0.02 | -1.54 |
| search | S3 | vout_max | 7.13 | <= 5.5 | -0.30 |
| search | S3 | ripple | 0.11 | <= 0.05 | -1.20 |
| search | S3 | settled | 0.139 | <= 0.02 | -5.96 |
| search | S4 | vout_min | 2.21 | >= 4.5 | -0.51 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0424 | <= 0.02 | -1.12 |
| search | S5 | vout_min | 3.4 | >= 4.5 | -0.24 |
| search | S5 | ripple | 0.0833 | <= 0.05 | -0.67 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | settled | 0.0993 | <= 0.02 | -3.97 |
| search | S6 | vout_min | 2.81 | >= 4.5 | -0.37 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | settled | 0.032 | <= 0.02 | -0.60 |
| heldout | H1 | vout_min | 2.49 | >= 4.5 | -0.45 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.0467 | <= 0.02 | -1.33 |
| heldout | H2 | vout_min | 3.78 | >= 4.5 | -0.16 |
| heldout | H2 | ripple | 0.0514 | <= 0.05 | -0.03 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | settled | 0.0622 | <= 0.02 | -2.11 |
| heldout | H3 | vout_max | 8.22 | <= 5.5 | -0.49 |
| heldout | H3 | ripple | 0.128 | <= 0.05 | -1.55 |
| heldout | H3 | settled | 0.162 | <= 0.02 | -7.12 |
| heldout | H4 | vout_min | 2.71 | >= 4.5 | -0.40 |
| heldout | H4 | ripple | 0.0506 | <= 0.05 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0465 | <= 0.02 | -1.33 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3742 s |
| model calls | 83 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3128 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20875 s |
| simulation wall time | 3740 s |
| screening simulations | 2958 |
| screening wall time | 3590 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 247 / 0 / 0 |
| structures / passed the screen | 247 / 0 |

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
