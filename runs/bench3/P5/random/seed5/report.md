# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/random/seed5`. Stop reason: **sim_budget**. Selected design: **c0046** (random-041).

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
| 1 | 1 | random-001 | new_topology | 34fcd91db293 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | random-003 | new_topology | 98d67c240a14 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 2c54a66aa7a1 | screen_failed | S2 -146377 % S4 -975844 % S6 -322029 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 78e2ca178685 | screen_failed | S2 -5 % S4 -34 % S6 -11 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 7148b414314b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 824325c3b451 | screen_failed | S2 -91064 % S4 -607092 % S6 -209411 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 7d27ea8a639e | screen_failed | S2 -17629 % S4 -117476 % S6 -43156 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e85a777185e8 | screen_failed | S2 -123370 % S4 -822419 % S6 -271419 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 5e40adcc20e7 | screen_failed | S2 -611 % S4 -4076 % S6 -1346 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 40c719b638d7 | screen_failed | S2 -143085 % S4 -953903 % S6 -314788 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | b295e6407191 | screen_failed | S2 -496 % S4 -3305 % S6 -1123 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | fab7155107fa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | dc5222e27865 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | da0311190f7b | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 41f5ad264f6b | screen_failed | S2 -146942 % S4 -979619 % S6 -323273 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 2b6e1279300d | screen_failed | S2 -48071 % S4 -320470 % S6 -118528 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | abea959bc752 | screen_failed | S2 -96 % S4 -653 % S6 -269 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | f805dc71bff4 | screen_failed | S2 -140552 % S4 -937015 % S6 -309215 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 4bf77619106f | screen_failed | S2 -129411 % S4 -862737 % S6 -284703 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | d1569ed7964b | screen_failed | S2 -44319 % S4 -295460 % S6 -97501 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | cb9b202255d2 | screen_failed | S2 -4 % S4 -32 % S6 -10 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 27d523b94c47 | screen_failed | S2 -78497 % S4 -523312 % S6 -177755 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 74ab9f6a6f8d | screen_failed | S2 -144997 % S4 -966650 % S6 -318994 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | b2c7e74ded20 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 60f72f5ca136 | screen_failed | S2 -15355 % S4 -102366 % S6 -34885 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 9e79991f113c | screen_failed | S2 -79 % S4 -527 % S6 -175 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | ea7d2451bcbe | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 3349dc4ad621 | screen_failed | S2 -107573 % S4 -717151 % S6 -243745 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 1fc6729ba792 | screen_failed | S2 -50 % S4 -332 % S6 -122 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 947a3a623213 | screen_failed | S2 -133839 % S4 -892260 % S6 -294446 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 9c64daddcdd0 | screen_failed | S2 -59466 % S4 -396440 % S6 -135480 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 0c4332f1253d | screen_failed | S2 -101041 % S4 -673608 % S6 -222295 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 3fcf1fbd9ee3 | screen_failed | S2 -32 % S4 -214 % S6 -73 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | f57835bc29b9 | screen_failed | S2 -33799 % S4 -225328 % S6 -78062 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 04afbc74f9de | screen_failed | S2 -24930 % S4 -166197 % S6 -54845 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | f3ae5dea5051 | screen_failed | S2 -146741 % S4 -978271 % S6 -322829 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | b4b38e630baa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | ddc1ea32befc | screen_failed | S2 -59572 % S4 -397148 % S6 -135724 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 965327ae05eb | screen_failed | S2 -6 % S4 -35 % S6 -12 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 9f2842c320c0 | evaluated | S2 82 % S4 194 % S6 161 % | c0001 | 0/6 | 10.69 | underpower / ripple |
| 14 | 3 | random-042 | new_topology | 2bfe4091fa8a | screen_failed | S2 -1081 % S4 -7246 % S6 -2377 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | c5fe28d51b8d | screen_failed | S2 -40453 % S4 -269675 % S6 -106961 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | a6e5e1db5850 | screen_failed | S2 0 % S4 -0 % S6 -3 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | ddad1c8096ed | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 51503a46e99a | screen_failed | S2 -71662 % S4 -477745 % S6 -163178 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | d2f6ad3941a6 | screen_failed | S2 -993 % S4 -6625 % S6 -2243 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 6a08e430f5fa | screen_failed | S2 -15 % S4 -100 % S6 -33 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | e40f744e4330 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | b49b0ec4ca29 | screen_failed | S2 -7 % S4 -38 % S6 -36 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | e5ab60c4919d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 23b8bcbfb9aa | screen_failed | S2 -45218 % S4 -301450 % S6 -99479 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 182403728f41 | screen_failed | S2 -122827 % S4 -818846 % S6 -275392 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 63ecd62dad01 | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 21dfa8b8394e | screen_failed |  | - | - | - | sim_failed |
| 19 | 2 | random-056 | new_topology | 2d9de4fad2f6 | screen_failed | S2 -7230 % S4 -48203 % S6 -15935 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 1d6ac87eb5a6 | screen_failed | S2 -128530 % S4 -856869 % S6 -282767 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | a89804526fe8 | screen_failed | S2 -57919 % S4 -386129 % S6 -131968 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 315f8f5bdb37 | screen_failed | S2 -52300 % S4 -348668 % S6 -115060 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 136decb798c0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | e2f827daa1ae | screen_failed | S2 -146580 % S4 -977197 % S6 -322475 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 94d3dbcbce45 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | d97ee60a30a7 | screen_failed | S2 -92466 % S4 -616442 % S6 -218823 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | c19017fe0a47 | screen_failed | S2 -30 % S4 -203 % S6 -67 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 9f2bb3f686a9 | screen_failed | S2 -11817 % S4 -78784 % S6 -26011 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 88d01fb7a6d9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 629c7fe96f9c | screen_failed | S2 -25 % S4 -167 % S6 -70 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | b7722d279b05 | screen_failed | S2 -5 % S4 -35 % S6 -11 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | aca76457c224 | screen_failed | S4 -891 % S6 -294 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 35cce2d3ea7c | screen_failed | S2 -41230 % S4 -274862 % S6 -91201 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 764db4b001b0 | screen_failed | S2 -74 % S4 -492 % S6 -162 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | f255f15664b2 | screen_failed | S2 -46 % S4 -303 % S6 -100 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 659b33c45e25 | screen_failed | S2 -93122 % S4 -620815 % S6 -215112 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 30c63e1d3e8e | screen_failed | S2 -117813 % S4 -785419 % S6 -266966 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 303b55bb1d74 | screen_failed | S2 -117504 % S4 -783358 % S6 -266214 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | fc3678efc16c | screen_failed | S2 -542 % S4 -3615 % S6 -1215 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | fade50669d78 | screen_failed | S2 -94781 % S4 -631874 % S6 -216426 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 141c4fc5c84e | screen_failed | S2 -71023 % S4 -473492 % S6 -161730 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 697d7c92f4b7 | screen_failed | S2 -18379 % S4 -122530 % S6 -40435 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 610c1c39a551 | screen_failed | S2 -1449 % S4 -9662 % S6 -3245 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 91d9eeab2c26 | screen_failed | S2 -140084 % S4 -933891 % S6 -308184 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | ed0a51bc0dc0 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 7745845cab2f | screen_failed | S2 -26538 % S4 -176918 % S6 -58383 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | e9f02737af37 | screen_failed | S2 -39 % S4 -586 % S6 -115 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 2a463001a7bd | screen_failed | S2 -35 % S4 -587 % S6 -100 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 4c5e29d6980e | screen_failed | S2 7 % S4 -36 % S6 -23 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 9fc2a8e6941e | screen_failed | S2 -4 % S4 -29 % S6 -14 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | f5d9ec80ff51 | screen_failed | S2 -119612 % S4 -797414 % S6 -263147 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 329d71a3417a | screen_failed | S2 -49643 % S4 -330929 % S6 -122364 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | b8409217ece8 | screen_failed | S2 -131911 % S4 -879407 % S6 -290206 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 64dfb4ca2bdb | screen_failed | S2 -1254 % S4 -8357 % S6 -2758 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 460b26aa3c8d | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | f9721c36a021 | screen_failed | S2 -7 % S4 -47 % S6 -20 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 793f2171e12b | screen_failed | S2 -12270 % S4 -81801 % S6 -36375 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | adf988280682 | screen_failed | S2 -1658 % S4 -11052 % S6 -3649 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 79b8cd05dea6 | screen_failed | S2 -6 % S4 -37 % S6 -12 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 41766f9b4636 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 5b2c52847769 | screen_failed | S2 -143504 % S4 -956692 % S6 -315708 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 879a40b25619 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | b51b1cccb45a | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 8f19a375da05 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | c46edfa15bc6 | screen_failed | S2 -27 % S4 -180 % S6 -59 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | c2f12b07d58c | screen_failed | S2 -810 % S4 -5403 % S6 -1870 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 53e27b427ebf | screen_failed | S2 -81632 % S4 -544202 % S6 -188157 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 5c030417d94e | screen_failed | S2 -160 % S4 -1017 % S6 -444 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 86e0b4001922 | screen_failed |  | - | - | - | sim_failed |
| 36 | 2 | random-107 | new_topology | 45e579dd671a | screen_failed | S2 -567 % S4 -3778 % S6 -1319 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | d3c5d156ad85 | screen_failed | S2 -14 % S4 -67 % S6 -28 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 8b446f5b1e2a | screen_failed | S2 49 % S4 56 % S6 89 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | c9dd6037eccc | screen_failed | S2 -118151 % S4 -787677 % S6 -267251 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | d8c19c152345 | screen_failed | S2 -540 % S4 -3602 % S6 -1189 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 21ba7a33a7c5 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | b56788efc229 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 8265425847a8 | screen_failed | S2 -5 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 34bc33e3aea9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | d1f2cfd4b5bc | screen_failed | S2 -35589 % S4 -237262 % S6 -82014 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | d244b5d4a173 | screen_failed | S2 -70688 % S4 -471141 % S6 -160954 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | f99bf2819901 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 6b1a317f652a | screen_failed | S2 -89192 % S4 -594619 % S6 -205554 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 17194712bd91 | screen_failed | S2 -17888 % S4 -119252 % S6 -39353 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 819732322e65 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 74784e09c479 | screen_failed | S2 -289 % S4 -1768 % S6 -642 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 46755d77a8ca | screen_failed | S2 -8 % S4 -54 % S6 -31 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 096df3836c6d | screen_failed | S2 -89361 % S4 -595740 % S6 -205937 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 2f43f980d512 | screen_failed | S2 -101559 % S4 -677063 % S6 -227418 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 76b432622707 | screen_failed | S2 -22 % S4 -149 % S6 -76 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | bf44b4a37754 | screen_failed | S2 -49370 % S4 -329136 % S6 -108655 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 5da699b26552 | screen_failed | S2 -142082 % S4 -947205 % S6 -312579 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 54591660386c | screen_failed | S2 -6 % S4 -29 % S6 -14 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | c3d8c58b2b1a | evaluated | S2 66 % S4 119 % S6 132 % | c0050 | 0/6 | 6.75 | underpower / overvoltage / ripple |
| 44 | 2 | random-131 | new_topology | 25f1eadd2021 | screen_failed | S2 -97731 % S4 -651540 % S6 -215008 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 4ae03c3ca164 | screen_failed | S2 -90977 % S4 -606520 % S6 -200152 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 0b56112aeada | screen_failed | S2 1 % S4 -3 % S6 2 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | cda90c2d509e | screen_failed | S2 -7 % S4 -44 % S6 -15 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | a3c54b5564b7 | screen_failed | S2 -143982 % S4 -959875 % S6 -316759 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 32f16533f56f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | fdffd4790522 | screen_failed | S2 -39644 % S4 -264291 % S6 -104896 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 9adb6c54c42c | screen_failed | S2 0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 39d1f7638a66 | screen_failed | S2 -97 % S4 -649 % S6 -214 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 128f6c5ad66d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 50f87fb8c66b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | cc6ea7ebc4e7 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 00f5c3b38100 | screen_failed | S2 -126505 % S4 -843371 % S6 -278311 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | d3c822a146ed | screen_failed | S2 -208 % S4 -1386 % S6 -463 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | ad3d3cbef731 | screen_failed | S2 -61823 % S4 -412208 % S6 -135993 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | cc6c4ae8a0de | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 066be7009656 | screen_failed | S2 -4253 % S4 -28377 % S6 -9689 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 6e12a52e7ed8 | screen_failed | S2 -12270 % S4 -81799 % S6 -36372 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | efa90f8366f9 | screen_failed | S2 -3262 % S4 -21748 % S6 -7568 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | ddc9ac1772fd | screen_failed |  | - | - | - | sim_failed |
| 51 | 1 | random-151 | new_topology | 76ab200a6d2e | screen_failed | S2 -17 % S4 -116 % S6 -38 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 5f64d73f5579 | screen_failed | S2 -398 % S4 -2628 % S6 -937 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 981a8145c750 | screen_failed | S2 -181 % S4 -1209 % S6 -400 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 6327ee51f7d0 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 8f2cdff22d74 | screen_failed | S2 -120348 % S4 -802319 % S6 -272007 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | cbc8f6d099d4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 2d0f1f4d4740 | screen_failed | S2 -5191 % S4 -34608 % S6 -12034 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | eef9b413a7d5 | screen_failed | S2 -2055 % S4 -13697 % S6 -5007 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | dd90f59869df | screen_failed | S2 -82 % S4 -543 % S6 -193 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 4502c2c42719 | screen_failed | S2 -4059 % S4 -27079 % S6 -8957 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | dc22e13c7582 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | b5efe40df332 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 5a1a697bc377 | screen_failed | S2 -11 % S4 -71 % S6 -25 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 1a167a74761b | screen_failed | S2 -9 % S4 -60 % S6 -20 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 448081d3bb2f | screen_failed | S2 -77216 % S4 -514777 % S6 -182809 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | c6665511f731 | screen_failed | S2 -18 % S4 -121 % S6 -40 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 9b80c2f4e6d6 | screen_failed | S2 -141939 % S4 -946277 % S6 -312266 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | cd71033c5277 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 84873213a517 | screen_failed | S2 -1 % S4 -8 % S6 -16 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 27720c28e04d | screen_failed | S2 -146231 % S4 -974870 % S6 -321707 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | ab78ccdb43ba | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | dce5296fe862 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 609500903b08 | screen_failed | S2 -70885 % S4 -472566 % S6 -161416 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 339b53f9bcc1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 550afc6737a4 | screen_failed | S2 -98686 % S4 -657904 % S6 -217109 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 303b648ba7ae | screen_failed | S2 -48071 % S4 -320470 % S6 -118530 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 55b36ec979b5 | screen_failed | S2 -58034 % S4 -386899 % S6 -127683 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 3fc6d6ed785b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 82984df5e966 | screen_failed | S2 34 % S4 -19 % S6 43 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | c52f761b8f2d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | b9b07714a5be | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | 09ea89f01705 | screen_failed | S2 -8460 % S4 -56399 % S6 -20085 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 5f75dec07ee7 | screen_failed | S2 -126310 % S4 -842064 % S6 -277881 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | e327415dcb41 | screen_failed | S2 -1202 % S4 -8010 % S6 -2644 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | afee8d9263e9 | screen_failed | S2 -143474 % S4 -956491 % S6 -315642 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | b3f060c7e3ae | screen_failed | S2 -48070 % S4 -320466 % S6 -118526 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 9f235a3e2d1a | screen_failed | S2 -143753 % S4 -958350 % S6 -316256 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | df989d176d5a | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | cb9560ba9eff | screen_failed |  | - | - | - | sim_failed |
| 64 | 1 | random-190 | new_topology | 6b1a7f55a737 | screen_failed | S2 -45 % S4 -302 % S6 -99 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 6f3bed7e38c4 | screen_failed | S2 -145129 % S4 -967525 % S6 -319286 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 6584aae5214d | screen_failed | S2 -142531 % S4 -950207 % S6 -313568 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 6b35951752ad | screen_failed | S2 -147964 % S4 -986424 % S6 -325520 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | cff5dcd0c96c | screen_failed | S2 -257 % S4 -1714 % S6 -566 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | ee4f18600ce4 | screen_failed | S2 -1242 % S4 -8282 % S6 -2832 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 4059db572f9d | screen_failed | S2 -470 % S4 -3136 % S6 -1071 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 7195c96d90b7 | screen_failed |  | - | - | - | sim_failed |
| 66 | 3 | random-198 | new_topology | c0db7ad9df5d | screen_failed | S2 -687 % S4 -4582 % S6 -1522 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | f59ea82751a2 | screen_failed | S2 -22 % S4 -144 % S6 -48 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | d0dbedc8cc2c | screen_failed | S2 -24 % S4 -160 % S6 -79 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 5c272de40cc0 | screen_failed | S2 -11178 % S4 -74519 % S6 -24603 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-041 | 48 | 10.69 | 10.77 | c0046 | 0/6 |
| c0050 | random-130 | 48 | 6.75 | 6.91 | c0087 | 0/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0046**: random-041 (origin size, topology 9f2842c320c0)

```
D1 D n1 pzp DSCH
R1 R pzp out 14.5
C1 C pzn out 1e-10
D2 D pzn pzp DSCH
D3 D 0 pzn DSI
D4 D 0 out DZ33
D5 D out pzp DZ33
D6 D pzn pzp DZ33
L1 L n1 pzp 0.000156
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.31 | 3.02 | 3.03e+03 | 0.00205 | 10.1 | 28.8 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.17 | 2.98 | 2.98e+03 | 0.00217 | 18.8 | 30.6 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.49 | 3.13 | 3.16e+03 | 0.00133 | 1.92 | 84.2 | **FAIL** | ok | **FAIL** | ok | ok |
| S4 | 1.32 | 3.03 | 3.02e+03 | 0.00273 | 3.05 | 4.76 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.33 | 3.03 | 3.04e+03 | 0.00255 | 7.21 | 22.8 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.34 | 3.12 | 3.13e+03 | 0.00226 | 10.2 | 23.1 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.27 | 3.02 | 3.02e+03 | 0.00253 | 6.4 | 11.3 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.29 | 3.01 | 3.01e+03 | 0.00158 | 15 | 40.4 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 1.44 | 3.04 | 3.18e+03 | 0.00123 | 0.402 | 108 | **FAIL** | ok | **FAIL** | ok | ok |
| H4 | 1.23 | 3.15 | 3.18e+03 | 0.00222 | 15.4 | 28.6 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0046: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.31 | >= 1.8 | -0.27 |
| search | S1 | ripple | 3.03 | <= 0.02 | -150.31 |
| search | S2 | vout_min | 1.17 | >= 1.8 | -0.35 |
| search | S2 | ripple | 2.98 | <= 0.02 | -147.88 |
| search | S3 | vout_min | 1.49 | >= 1.8 | -0.17 |
| search | S3 | ripple | 3.16 | <= 0.02 | -157.23 |
| search | S4 | vout_min | 1.32 | >= 1.8 | -0.27 |
| search | S4 | ripple | 3.02 | <= 0.02 | -150.23 |
| search | S5 | vout_min | 1.33 | >= 1.8 | -0.26 |
| search | S5 | ripple | 3.04 | <= 0.02 | -150.89 |
| search | S6 | vout_min | 1.34 | >= 1.8 | -0.25 |
| search | S6 | ripple | 3.13 | <= 0.02 | -155.34 |
| heldout | H1 | vout_min | 1.27 | >= 1.8 | -0.29 |
| heldout | H1 | ripple | 3.02 | <= 0.02 | -149.88 |
| heldout | H2 | vout_min | 1.29 | >= 1.8 | -0.28 |
| heldout | H2 | ripple | 3.01 | <= 0.02 | -149.60 |
| heldout | H3 | vout_min | 1.44 | >= 1.8 | -0.20 |
| heldout | H3 | ripple | 3.18 | <= 0.02 | -157.80 |
| heldout | H4 | vout_min | 1.23 | >= 1.8 | -0.32 |
| heldout | H4 | ripple | 3.18 | <= 0.02 | -157.76 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3387 s |
| model calls | 67 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3168 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20718 s |
| simulation wall time | 3386 s |
| screening simulations | 2406 |
| screening wall time | 2093 s |
| value sizing wall time | 1091 s |
| designs proposed / invalid / duplicate | 201 / 0 / 0 |
| structures / passed the screen | 201 / 2 |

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
