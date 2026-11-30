# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/random/seed5`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 34fcd91db293 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | random-003 | new_topology | 98d67c240a14 | screen_failed | S2 3 % S4 6 % S6 3 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 2c54a66aa7a1 | screen_failed | S2 -6635741 % S4 -21468573 % S6 -9758442 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 78e2ca178685 | screen_failed | S2 -232 % S4 -751 % S6 -343 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 7148b414314b | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 824325c3b451 | screen_failed | S2 -4128222 % S4 -13356013 % S6 -6345789 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 7d27ea8a639e | screen_failed | S2 -798685 % S4 -2583927 % S6 -1307568 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e85a777185e8 | screen_failed | S2 -5592158 % S4 -18092136 % S6 -8223898 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 5e40adcc20e7 | screen_failed | S2 -27717 % S4 -87981 % S6 -40778 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 40c719b638d7 | screen_failed | S2 -6486538 % S4 -20985857 % S6 -9539043 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | b295e6407191 | screen_failed | S2 -22468 % S4 -72689 % S6 -34015 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | fab7155107fa | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | dc5222e27865 | screen_failed | S2 -34 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | da0311190f7b | screen_failed | S2 -190 % S4 -616 % S6 -297 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 41f5ad264f6b | screen_failed | S2 -6661425 % S4 -21551679 % S6 -9796213 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 2b6e1279300d | screen_failed | S2 -2179198 % S4 -7050347 % S6 -3591768 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | abea959bc752 | screen_failed | S2 -4575 % S4 -15000 % S6 -8446 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | f805dc71bff4 | screen_failed | S2 -6371699 % S4 -20614322 % S6 -9370146 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 4bf77619106f | screen_failed | S2 -5866610 % S4 -18980210 % S6 -8627368 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | d1569ed7964b | screen_failed | S2 -2009124 % S4 -6500103 % S6 -2954596 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | cb9b202255d2 | screen_failed | S2 -223 % S4 -722 % S6 -328 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 27d523b94c47 | screen_failed | S2 -3558522 % S4 -11512865 % S6 -5386498 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 74ab9f6a6f8d | screen_failed | S2 -6573218 % S4 -21266293 % S6 -9666497 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | b2c7e74ded20 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 60f72f5ca136 | screen_failed | S2 -696073 % S4 -2251990 % S6 -1057078 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 9e79991f113c | screen_failed | S2 -3577 % S4 -11573 % S6 -5269 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | ea7d2451bcbe | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 3349dc4ad621 | screen_failed | S2 -4876629 % S4 -15777330 % S6 -7386204 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 1fc6729ba792 | screen_failed | S2 -2257 % S4 -7293 % S6 -3711 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 947a3a623213 | screen_failed | S2 -6067366 % S4 -19629713 % S6 -8922597 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 9c64daddcdd0 | screen_failed | S2 -2695791 % S4 -8721676 % S6 -4105460 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 0c4332f1253d | screen_failed | S2 -4580534 % S4 -14819374 % S6 -6736200 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 3fcf1fbd9ee3 | screen_failed | S2 -1458 % S4 -4716 % S6 -2199 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | f57835bc29b9 | screen_failed | S2 -1532232 % S4 -4957221 % S6 -2365522 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 04afbc74f9de | screen_failed | S2 -1130142 % S4 -3656343 % S6 -1661974 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | f3ae5dea5051 | screen_failed | S2 -6652244 % S4 -21521966 % S6 -9782712 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | b4b38e630baa | screen_failed | S2 -2 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | ddc1ea32befc | screen_failed | S2 -2700599 % S4 -8737233 % S6 -4112841 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 965327ae05eb | screen_failed | S2 -230 % S4 -737 % S6 -337 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 9f2842c320c0 | screen_failed | S2 -3 % S4 -9 % S6 -21 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 2bfe4091fa8a | screen_failed | S2 -60886 % S4 -196983 % S6 -89521 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | c5fe28d51b8d | screen_failed | S2 -1833707 % S4 -5932573 % S6 -3241285 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | a6e5e1db5850 | screen_failed | S2 -5 % S4 -0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | ddad1c8096ed | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 51503a46e99a | screen_failed | S2 -3248672 % S4 -10510425 % S6 -4944811 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | d2f6ad3941a6 | screen_failed | S2 -78279 % S4 -253242 % S6 -117968 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 6a08e430f5fa | screen_failed | S2 -1058 % S4 -3424 % S6 -1556 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | e40f744e4330 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | b49b0ec4ca29 | screen_failed | S2 -246 % S4 -794 % S6 -767 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | e5ab60c4919d | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 23b8bcbfb9aa | screen_failed | S2 -2049861 % S4 -6631904 % S6 -3014504 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 182403728f41 | screen_failed | S2 -5745828 % S4 -18589444 % S6 -8496872 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 63ecd62dad01 | screen_failed | S2 -47 % S4 -137 % S6 -65 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 21dfa8b8394e | screen_failed |  | - | - | - | sim_failed |
| 19 | 2 | random-056 | new_topology | 2d9de4fad2f6 | screen_failed | S2 -325788 % S4 -1054020 % S6 -479926 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 1d6ac87eb5a6 | screen_failed | S2 -5826707 % S4 -18851110 % S6 -8568692 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | a89804526fe8 | screen_failed | S2 -2528477 % S4 -8180366 % S6 -3850064 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 315f8f5bdb37 | screen_failed | S2 -2116828 % S4 -6848563 % S6 -3112983 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 136decb798c0 | screen_failed | S2 -191 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | e2f827daa1ae | screen_failed | S2 -6652103 % S4 -21521508 % S6 -9782504 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 94d3dbcbce45 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | d97ee60a30a7 | screen_failed | S2 -4191260 % S4 -13559954 % S6 -6630438 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | c19017fe0a47 | screen_failed | S2 -1382 % S4 -4471 % S6 -2061 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 9f2bb3f686a9 | screen_failed | S2 -1322383 % S4 -4278293 % S6 -1944997 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 88d01fb7a6d9 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 629c7fe96f9c | screen_failed | S2 -1065 % S4 -3446 % S6 -2018 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | b7722d279b05 | screen_failed | S2 -228 % S4 -729 % S6 -349 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | aca76457c224 | screen_failed | S2 -3262 % S4 -10554 % S6 -4796 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 35cce2d3ea7c | screen_failed | S2 -2222018 % S4 -7188876 % S6 -3273551 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 764db4b001b0 | screen_failed | S2 -3342 % S4 -10813 % S6 -4922 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | f255f15664b2 | screen_failed | S2 -2063 % S4 -6679 % S6 -3036 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 659b33c45e25 | screen_failed | S2 -4221382 % S4 -13657918 % S6 -6518557 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 30c63e1d3e8e | screen_failed | S2 -5344390 % S4 -17290670 % S6 -8095221 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 303b55bb1d74 | screen_failed | S2 -5329068 % S4 -17241103 % S6 -8070458 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | fc3678efc16c | screen_failed | S2 -24579 % S4 -79522 % S6 -36807 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | fade50669d78 | screen_failed | S2 -4493489 % S4 -14537763 % S6 -6816277 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 141c4fc5c84e | screen_failed | S2 -3216415 % S4 -10406020 % S6 -4895873 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 697d7c92f4b7 | screen_failed | S2 -833204 % S4 -2695660 % S6 -1225300 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 610c1c39a551 | screen_failed | S2 -65705 % S4 -212603 % S6 -98321 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 91d9eeab2c26 | screen_failed | S2 -6316765 % S4 -20436593 % S6 -9289381 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | ed0a51bc0dc0 | screen_failed | S2 -191 % S4 -619 % S6 -289 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 7745845cab2f | screen_failed | S2 -988990 % S4 -3199673 % S6 -1454397 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | e9f02737af37 | screen_failed | S2 -4217 % S4 -13636 % S6 -6566 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 2a463001a7bd | screen_failed | S2 -4621 % S4 -14949 % S6 -6843 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 4c5e29d6980e | screen_failed | S2 -248 % S4 -801 % S6 -1540 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 9fc2a8e6941e | screen_failed | S2 -209 % S4 -676 % S6 -423 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | f5d9ec80ff51 | screen_failed | S2 -5512723 % S4 -17835282 % S6 -8106946 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 329d71a3417a | screen_failed | S2 -2250181 % S4 -7279907 % S6 -3707609 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | b8409217ece8 | screen_failed | S2 -6246193 % S4 -20208270 % S6 -9185609 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 64dfb4ca2bdb | screen_failed | S2 -56830 % S4 -183861 % S6 -83573 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 460b26aa3c8d | screen_failed | S2 -35 % S4 -115 % S6 -70 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | f9721c36a021 | screen_failed | S2 -418 % S4 -1353 % S6 -734 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 793f2171e12b | screen_failed | S2 -556239 % S4 -1799594 % S6 -1102253 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | adf988280682 | screen_failed | S2 -30607 % S4 -99023 % S6 -45045 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 79b8cd05dea6 | screen_failed | S2 -227 % S4 -721 % S6 -332 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 41766f9b4636 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 5b2c52847769 | screen_failed | S2 -6410919 % S4 -20741210 % S6 -9427823 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 879a40b25619 | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | b51b1cccb45a | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 8f19a375da05 | screen_failed | S2 -12 % S4 -58 % S6 -50 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | c46edfa15bc6 | screen_failed | S2 -1224 % S4 -3952 % S6 -1802 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | c2f12b07d58c | screen_failed | S2 -32868 % S4 -106337 % S6 -50763 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 53e27b427ebf | screen_failed | S2 -3694482 % S4 -11952688 % S6 -5692230 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 5c030417d94e | screen_failed | S2 -5483 % S4 -17694 % S6 -10639 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 86e0b4001922 | screen_failed |  | - | - | - | sim_failed |
| 36 | 2 | random-107 | new_topology | 45e579dd671a | screen_failed | S2 -22150 % S4 -71662 % S6 -34482 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | d3c5d156ad85 | screen_failed | S2 -691 % S4 -2223 % S6 -1090 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 8b446f5b1e2a | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | c9dd6037eccc | screen_failed | S2 -5333904 % S4 -17256720 % S6 -8072016 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | d8c19c152345 | screen_failed | S2 -24489 % S4 -79231 % S6 -36018 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 21ba7a33a7c5 | screen_failed | S2 -2 % S4 -6 % S6 -21 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | b56788efc229 | screen_failed | S2 -191 % S4 -618 % S6 -283 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 8265425847a8 | screen_failed | S2 -209 % S4 -675 % S6 -314 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 34bc33e3aea9 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | d1f2cfd4b5bc | screen_failed | S2 -1982901 % S4 -6415267 % S6 -3056253 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | d244b5d4a173 | screen_failed | S2 -3182302 % S4 -10295682 % S6 -4844084 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | f99bf2819901 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 6b1a317f652a | screen_failed | S2 -4018386 % S4 -13000637 % S6 -6184145 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 17194712bd91 | screen_failed | S2 -1451874 % S4 -4697240 % S6 -2135109 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 819732322e65 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 74784e09c479 | screen_failed | S2 -14176 % S4 -45472 % S6 -21742 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 46755d77a8ca | screen_failed | S2 -412 % S4 -1334 % S6 -997 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 096df3836c6d | screen_failed | S2 -4051031 % S4 -13106276 % S6 -6240527 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 2f43f980d512 | screen_failed | S2 -4608722 % S4 -14910573 % S6 -6859265 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 76b432622707 | screen_failed | S2 -1014 % S4 -3282 % S6 -2300 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | bf44b4a37754 | screen_failed | S2 -2595497 % S4 -8397192 % S6 -3819050 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 5da699b26552 | screen_failed | S2 -6440960 % S4 -20838389 % S6 -9471999 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 54591660386c | screen_failed | S2 -203 % S4 -571 % S6 -343 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | c3d8c58b2b1a | screen_failed | S2 -208 % S4 -713 % S6 -319 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 25f1eadd2021 | screen_failed | S2 -4412435 % S4 -14275525 % S6 -6488882 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 4ae03c3ca164 | screen_failed | S2 -4948901 % S4 -16011169 % S6 -7277823 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 0b56112aeada | screen_failed | S2 -18 % S4 -60 % S6 -41 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | cda90c2d509e | screen_failed | S2 -192 % S4 -621 % S6 -283 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | a3c54b5564b7 | screen_failed | S2 -6476418 % S4 -20953116 % S6 -9524143 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 32f16533f56f | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | fdffd4790522 | screen_failed | S2 -1797177 % S4 -5814396 % S6 -3178675 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 9adb6c54c42c | screen_failed | S2 -4 % S4 -17 % S6 -17 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 39d1f7638a66 | screen_failed | S2 -4410 % S4 -14268 % S6 -6490 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 128f6c5ad66d | screen_failed | S2 -190 % S4 -613 % S6 -281 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 50f87fb8c66b | screen_failed | S2 -189 % S4 -639 % S6 -278 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | cc6ea7ebc4e7 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 00f5c3b38100 | screen_failed | S2 -5734939 % S4 -18554226 % S6 -8433733 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | d3c822a146ed | screen_failed | S2 -9418 % S4 -30469 % S6 -14028 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | ad3d3cbef731 | screen_failed | S2 -2762771 % S4 -8939999 % S6 -4063251 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | cc6c4ae8a0de | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 066be7009656 | screen_failed | S2 -143470 % S4 -464160 % S6 -218252 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 6e12a52e7ed8 | screen_failed | S2 -556231 % S4 -1799570 % S6 -1102174 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | efa90f8366f9 | screen_failed | S2 -147884 % S4 -478447 % S6 -229341 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | ddc9ac1772fd | screen_failed |  | - | - | - | sim_failed |
| 51 | 1 | random-151 | new_topology | 76ab200a6d2e | screen_failed | S2 -793 % S4 -2564 % S6 -1166 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 5f64d73f5579 | screen_failed | S2 -28721 % S4 -92913 % S6 -45046 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 981a8145c750 | screen_failed | S2 -8222 % S4 -26600 % S6 -12109 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 6327ee51f7d0 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 8f2cdff22d74 | screen_failed | S2 -5478182 % S4 -17723529 % S6 -8271505 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | cbc8f6d099d4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 2d0f1f4d4740 | screen_failed | S2 -571913 % S4 -1850306 % S6 -884741 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | eef9b413a7d5 | screen_failed | S2 -84254 % S4 -272574 % S6 -138266 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | dd90f59869df | screen_failed | S2 -3695 % S4 -11956 % S6 -5851 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 4502c2c42719 | screen_failed | S2 -184026 % S4 -595393 % S6 -271581 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | dc22e13c7582 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | b5efe40df332 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 5a1a697bc377 | screen_failed | S2 -482 % S4 -1579 % S6 -709 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 1a167a74761b | screen_failed | S2 -409 % S4 -1324 % S6 -602 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 448081d3bb2f | screen_failed | S2 -2772958 % S4 -8971334 % S6 -4422677 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | c6665511f731 | screen_failed | S2 -822 % S4 -2660 % S6 -1210 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 9b80c2f4e6d6 | screen_failed | S2 -6434738 % S4 -20818273 % S6 -9462857 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | cd71033c5277 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 84873213a517 | screen_failed | S2 -53 % S4 -173 % S6 -470 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 27720c28e04d | screen_failed | S2 -6643506 % S4 -21493696 % S6 -9769862 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | ab78ccdb43ba | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | dce5296fe862 | screen_failed | S2 -191 % S4 -618 % S6 -298 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 609500903b08 | screen_failed | S2 -3206037 % S4 -10372472 % S6 -4880143 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 339b53f9bcc1 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 550afc6737a4 | screen_failed | S2 -4473749 % S4 -14473895 % S6 -6579055 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 303b648ba7ae | screen_failed | S2 -2179200 % S4 -7050354 % S6 -3591811 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 55b36ec979b5 | screen_failed | S2 -2630922 % S4 -8511808 % S6 -3869234 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 3fc6d6ed785b | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 82984df5e966 | screen_failed | S2 -235 % S4 -783 % S6 -592 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | c52f761b8f2d | screen_failed | S2 -3 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | b9b07714a5be | screen_failed | S2 -20 % S4 -64 % S6 -421 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | 09ea89f01705 | screen_failed | S2 -560795 % S4 -1814336 % S6 -889585 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 5f75dec07ee7 | screen_failed | S2 -5672460 % S4 -18352077 % S6 -8341856 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | e327415dcb41 | screen_failed | S2 -46152 % S4 -149308 % S6 -67870 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | afee8d9263e9 | screen_failed | S2 -6348844 % S4 -20540379 % S6 -9336536 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | b3f060c7e3ae | screen_failed | S2 -2179170 % S4 -7050257 % S6 -3591708 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 9f235a3e2d1a | screen_failed | S2 -6516782 % S4 -21083706 % S6 -9583513 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | df989d176d5a | screen_failed | S2 -2 % S4 -7 % S6 -20 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | cb9560ba9eff | screen_failed |  | - | - | - | sim_failed |
| 64 | 1 | random-190 | new_topology | 6b1a7f55a737 | screen_failed | S2 -2045 % S4 -6633 % S6 -3015 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 6f3bed7e38c4 | screen_failed | S2 -6628659 % S4 -21445660 % S6 -9748061 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 6584aae5214d | screen_failed | S2 -6491264 % S4 -21001149 % S6 -9545977 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 6b35951752ad | screen_failed | S2 -6707681 % S4 -21701322 % S6 -9864240 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | cff5dcd0c96c | screen_failed | S2 -5923 % S4 -19164 % S6 -8711 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | ee4f18600ce4 | screen_failed | S2 -85019 % S4 -275064 % S6 -129476 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 4059db572f9d | screen_failed | S2 -21323 % S4 -68985 % S6 -32455 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 7195c96d90b7 | screen_failed |  | - | - | - | sim_failed |
| 66 | 3 | random-198 | new_topology | c0db7ad9df5d | screen_failed | S2 -31162 % S4 -100823 % S6 -46129 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | f59ea82751a2 | screen_failed | S2 -981 % S4 -3175 % S6 -1443 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | d0dbedc8cc2c | screen_failed | S2 -1092 % S4 -3534 % S6 -2386 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 5c272de40cc0 | screen_failed | S2 -506730 % S4 -1639422 % S6 -745527 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 006dcd2551c6 | screen_failed | S2 -2966874 % S4 -9598709 % S6 -4875768 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | 8c91f163e9b0 | screen_failed | S2 -210 % S4 -678 % S6 -700 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 13ae8bf2a6e2 | screen_failed | S2 -6588364 % S4 -21315295 % S6 -9688770 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 82506fb7a56d | screen_failed | S2 -19 % S4 -63 % S6 -421 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 8e9f6cecc8b1 | screen_failed | S2 -797 % S4 -2580 % S6 -1165 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 1a234a0edc25 | screen_failed | S2 -6459699 % S4 -20899027 % S6 -9499594 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | a6aa4d4f45d0 | screen_failed | S2 -236 % S4 -752 % S6 -344 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | a34507a18fcd | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 89193018e169 | screen_failed | S2 -21 % S4 -68 % S6 -440 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | f2e2f474baf3 | screen_failed | S2 -8165 % S4 -26401 % S6 -12396 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 42c47bd564bf | screen_failed | S2 -6626825 % S4 -21439727 % S6 -9745366 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | a4c705aa5901 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 9c9b3122d2d1 | screen_failed | S2 -2999 % S4 -9703 % S6 -5346 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 365e08268638 | screen_failed | S2 -90707 % S4 -293469 % S6 -133858 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | e0b94fa478dd | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 138ef917ae70 | screen_failed | S2 -915 % S4 -2961 % S6 -1403 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 85b0dbda61bb | screen_failed | S2 -23077 % S4 -74661 % S6 -33937 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 55ccba413efe | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 28afab81b672 | screen_failed |  | - | - | - | sim_failed |
| 74 | 2 | random-221 | new_topology | 6598c8b88209 | screen_failed | S2 -213 % S4 -686 % S6 -313 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 6cb0e704286c | screen_failed | S2 -6438348 % S4 -20829948 % S6 -9468159 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | cbc70ea837eb | screen_failed | S2 -3226 % S4 -10452 % S6 -5011 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 958a66939cb1 | screen_failed | S2 -555 % S4 -1797 % S6 -811 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 272b780a83c9 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 3356775a0c25 | screen_failed | S2 -59194 % S4 -191223 % S6 -86884 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | a305f2822225 | screen_failed | S2 -3163859 % S4 -10236015 % S6 -4816005 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 697d752ca5d8 | screen_failed | S2 -26944 % S4 -87160 % S6 -40439 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | 0740c90c9771 | screen_failed | S2 -6420146 % S4 -20771062 % S6 -9441392 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 5c0e48c6c711 | screen_failed | S2 -6653957 % S4 -21527507 % S6 -9785237 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 7c7f4a2a441c | screen_failed | S2 -6339763 % S4 -20510997 % S6 -9323181 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 2a0304da066e | screen_failed | S2 -6648890 % S4 -21511114 % S6 -9777779 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | e2ed17d79f06 | screen_failed | S2 -0 % S4 0 % S6 10 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 776ee6eb427a | screen_failed | S2 -332 % S4 -1069 % S6 -470 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | 55b4590ff9aa | screen_failed | S2 -374706 % S4 -1212282 % S6 -551037 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | b5b0f94f1802 | screen_failed | S2 -5933610 % S4 -19196780 % S6 -8725896 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | 5ad19c645136 | screen_failed | S2 -170 % S4 -573 % S6 -268 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | cb546b4bd97b | screen_failed | S2 -210 % S4 -680 % S6 -701 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | a007a25c6e6e | screen_failed | S2 -194 % S4 -659 % S6 -285 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | 9be49b782a25 | screen_failed | S2 -143024 % S4 -462723 % S6 -210328 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | f628f7d03a9f | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 91bbf92e46ab | screen_failed | S2 -371 % S4 -1200 % S6 -936 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | ba476040341a | screen_failed | S2 -5581137 % S4 -18056619 % S6 -8208356 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | a658de382317 | screen_failed | S2 -6 % S4 -20 % S6 -27 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 640bafb3fdf0 | screen_failed | S2 -193 % S4 -622 % S6 -283 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | 6d0c0ff759e0 | screen_failed | S2 -223 % S4 -723 % S6 -328 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 2ee10e159cbc | screen_failed | S2 -191 % S4 -618 % S6 -316 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | fa71df29d950 | screen_failed | S2 -715 % S4 -2312 % S6 -1051 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 6e7e07edfd7f | screen_failed |  | - | - | - | sim_failed |
| 84 | 1 | random-250 | new_topology | cae9b2f3fe53 | screen_failed | S2 -6664 % S4 -21536 % S6 -10360 % | - | - | - | underpower |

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
| wall time | 2650 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16478 s |
| simulation wall time | 2648 s |
| screening simulations | 2994 |
| screening wall time | 2462 s |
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
