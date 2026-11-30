# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/random/seed5`. Stop reason: **time_budget**. Selected design: **c0046** (random-041).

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
| 1 | 1 | random-001 | new_topology | 34fcd91db293 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | random-003 | new_topology | 98d67c240a14 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 2c54a66aa7a1 | screen_failed | S2 -663574 % S4 -975844 % S6 -195169 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 78e2ca178685 | screen_failed | S2 -23 % S4 -34 % S6 -7 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 7148b414314b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 824325c3b451 | screen_failed | S2 -412822 % S4 -607092 % S6 -131104 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 7d27ea8a639e | screen_failed | S2 -79850 % S4 -117427 % S6 -29370 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e85a777185e8 | screen_failed | S2 -559241 % S4 -822413 % S6 -164504 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 5e40adcc20e7 | screen_failed | S2 -1367 % S4 -2011 % S6 -817 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 40c719b638d7 | screen_failed | S2 -648653 % S4 -953902 % S6 -190783 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | b295e6407191 | screen_failed | S2 -1133 % S4 -1667 % S6 -695 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | fab7155107fa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | dc5222e27865 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | da0311190f7b | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 41f5ad264f6b | screen_failed | S2 -666139 % S4 -979616 % S6 -195923 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 2b6e1279300d | screen_failed | S2 -217920 % S4 -320470 % S6 -77745 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | abea959bc752 | screen_failed | S2 -241 % S4 -377 % S6 -212 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | f805dc71bff4 | screen_failed | S2 -637168 % S4 -937012 % S6 -187403 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 4bf77619106f | screen_failed | S2 -586661 % S4 -862737 % S6 -172547 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | d1569ed7964b | screen_failed | S2 -200912 % S4 -295459 % S6 -59091 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | cb9b202255d2 | screen_failed | S2 -21 % S4 -31 % S6 -6 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 27d523b94c47 | screen_failed | S2 -352616 % S4 -518554 % S6 -110077 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 74ab9f6a6f8d | screen_failed | S2 -657322 % S4 -966650 % S6 -193330 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | b2c7e74ded20 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 60f72f5ca136 | screen_failed | S2 -69609 % S4 -102367 % S6 -21652 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 9e79991f113c | screen_failed | S2 -190 % S4 -279 % S6 -106 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | ea7d2451bcbe | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 3349dc4ad621 | screen_failed | S2 -487663 % S4 -717151 % S6 -151004 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 1fc6729ba792 | screen_failed | S2 -123 % S4 -181 % S6 -113 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 947a3a623213 | screen_failed | S2 -606682 % S4 -892179 % S6 -178452 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 9c64daddcdd0 | screen_failed | S2 -269452 % S4 -396253 % S6 -84285 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 0c4332f1253d | screen_failed | S2 -457289 % S4 -672483 % S6 -134736 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 3fcf1fbd9ee3 | screen_failed | S2 -82 % S4 -121 % S6 -45 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | f57835bc29b9 | screen_failed | S2 -153223 % S4 -225328 % S6 -49024 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 04afbc74f9de | screen_failed | S2 -113014 % S4 -166197 % S6 -33239 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | f3ae5dea5051 | screen_failed | S2 -665224 % S4 -978271 % S6 -195654 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | b4b38e630baa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | ddc1ea32befc | screen_failed | S2 -270060 % S4 -397148 % S6 -84435 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 965327ae05eb | screen_failed | S2 -25 % S4 -36 % S6 -7 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 9f2842c320c0 | evaluated | S2 187 % S4 228 % S6 94 % | c0001 | 0/6 | 10.72 | underpower / ripple |
| 14 | 3 | random-042 | new_topology | 2bfe4091fa8a | screen_failed | S2 -2460 % S4 -3627 % S6 -1422 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | c5fe28d51b8d | screen_failed | S2 -183288 % S4 -269568 % S6 -73156 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | a6e5e1db5850 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | ddad1c8096ed | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 51503a46e99a | screen_failed | S2 -324867 % S4 -477746 % S6 -101472 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | d2f6ad3941a6 | screen_failed | S2 -2264 % S4 -3326 % S6 -1386 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 6a08e430f5fa | screen_failed | S2 -43 % S4 -63 % S6 -20 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | e40f744e4330 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | b49b0ec4ca29 | screen_failed | S2 -25 % S4 -37 % S6 -61 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | e5ab60c4919d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 23b8bcbfb9aa | screen_failed | S2 -204986 % S4 -301450 % S6 -60290 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 182403728f41 | screen_failed | S2 -552565 % S4 -812597 % S6 -169389 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 63ecd62dad01 | screen_failed | S2 -9 % S4 -12 % S6 -2 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 21dfa8b8394e | screen_failed |  | - | - | - | sim_failed |
| 19 | 2 | random-056 | new_topology | 2d9de4fad2f6 | screen_failed | S2 -32023 % S4 -47156 % S6 -9641 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 1d6ac87eb5a6 | screen_failed | S2 -582624 % S4 -856800 % S6 -171374 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | a89804526fe8 | screen_failed | S2 -262553 % S4 -386109 % S6 -82103 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 315f8f5bdb37 | screen_failed | S2 -237094 % S4 -348668 % S6 -69734 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 136decb798c0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | e2f827daa1ae | screen_failed | S2 -664494 % S4 -977197 % S6 -195439 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 94d3dbcbce45 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | d97ee60a30a7 | screen_failed | S2 -419109 % S4 -616337 % S6 -139744 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | c19017fe0a47 | screen_failed | S2 -94 % S4 -140 % S6 -41 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 9f2bb3f686a9 | screen_failed | S2 -53568 % S4 -78777 % S6 -15800 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 88d01fb7a6d9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 629c7fe96f9c | screen_failed | S2 -67 % S4 -99 % S6 -82 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | b7722d279b05 | screen_failed | S2 -22 % S4 -32 % S6 -6 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | aca76457c224 | screen_failed | S2 -298 % S4 -439 % S6 -126 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 35cce2d3ea7c | screen_failed | S2 -175970 % S4 -258780 % S6 -55694 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 764db4b001b0 | screen_failed | S2 -177 % S4 -260 % S6 -98 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | f255f15664b2 | screen_failed | S2 -113 % S4 -166 % S6 -61 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 659b33c45e25 | screen_failed | S2 -422146 % S4 -620803 % S6 -135103 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 30c63e1d3e8e | screen_failed | S2 -534081 % S4 -785414 % S6 -165434 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 303b55bb1d74 | screen_failed | S2 -532684 % S4 -783358 % S6 -164909 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | fc3678efc16c | screen_failed | S2 -1834 % S4 -2697 % S6 -746 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | fade50669d78 | screen_failed | S2 -418507 % S4 -615451 % S6 -134886 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 141c4fc5c84e | screen_failed | S2 -321971 % S4 -473488 % S6 -100573 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 697d7c92f4b7 | screen_failed | S2 -83320 % S4 -122530 % S6 -24506 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 610c1c39a551 | screen_failed | S2 -3294 % S4 -4842 % S6 -1993 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 91d9eeab2c26 | screen_failed | S2 -635047 % S4 -933893 % S6 -186779 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | ed0a51bc0dc0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 7745845cab2f | screen_failed | S2 -120304 % S4 -176918 % S6 -35384 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | e9f02737af37 | screen_failed | S2 -330 % S4 -538 % S6 -59 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 2a463001a7bd | screen_failed | S2 -88 % S4 -190 % S6 -43 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 4c5e29d6980e | screen_failed | S2 -30 % S4 -37 % S6 -52 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 9fc2a8e6941e | screen_failed | S2 -20 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | f5d9ec80ff51 | screen_failed | S2 -542241 % S4 -797414 % S6 -159483 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 329d71a3417a | screen_failed | S2 -225003 % S4 -330884 % S6 -80243 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | b8409217ece8 | screen_failed | S2 -596768 % S4 -877600 % S6 -175887 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 64dfb4ca2bdb | screen_failed | S2 -5683 % S4 -8357 % S6 -1671 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 460b26aa3c8d | screen_failed | S2 -4 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | f9721c36a021 | screen_failed | S2 -31 % S4 -46 % S6 -12 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 793f2171e12b | screen_failed | S2 -55624 % S4 -81800 % S6 -26518 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | adf988280682 | screen_failed | S2 -3767 % S4 -5540 % S6 -2215 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 79b8cd05dea6 | screen_failed | S2 -25 % S4 -37 % S6 -7 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 41766f9b4636 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 5b2c52847769 | screen_failed | S2 -650550 % S4 -956692 % S6 -191338 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 879a40b25619 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | b51b1cccb45a | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 8f19a375da05 | screen_failed | S2 -1 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | c46edfa15bc6 | screen_failed | S2 -70 % S4 -104 % S6 -36 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | c2f12b07d58c | screen_failed | S2 -1846 % S4 -2774 % S6 -1148 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 53e27b427ebf | screen_failed | S2 -370061 % S4 -544204 % S6 -118000 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 5c030417d94e | screen_failed | S2 -380 % S4 -561 % S6 -334 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 86e0b4001922 | screen_failed |  | - | - | - | sim_failed |
| 36 | 2 | random-107 | new_topology | 45e579dd671a | screen_failed | S2 -2569 % S4 -3778 % S6 -835 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | d3c5d156ad85 | screen_failed | S2 -59 % S4 -69 % S6 -24 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 8b446f5b1e2a | evaluated | S2 69 % S4 54 % S6 55 % | c0050 | 0/6 | -6.27 | pinned / underpower |
| 37 | 2 | random-110 | new_topology | c9dd6037eccc | screen_failed | S2 -532544 % S4 -783151 % S6 -165349 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | d8c19c152345 | screen_failed | S2 -1234 % S4 -1815 % S6 -720 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 21ba7a33a7c5 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | b56788efc229 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 8265425847a8 | screen_failed | S2 -20 % S4 -31 % S6 -5 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 34bc33e3aea9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | d1f2cfd4b5bc | screen_failed | S2 -161329 % S4 -237248 % S6 -51426 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | d244b5d4a173 | screen_failed | S2 -320403 % S4 -471154 % S6 -100099 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | f99bf2819901 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 6b1a317f652a | screen_failed | S2 -404316 % S4 -594589 % S6 -128895 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 17194712bd91 | screen_failed | S2 -81091 % S4 -119252 % S6 -23850 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 819732322e65 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 74784e09c479 | screen_failed | S2 -679 % S4 -971 % S6 -407 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 46755d77a8ca | screen_failed | S2 -29 % S4 -42 % S6 -58 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 096df3836c6d | screen_failed | S2 -405102 % S4 -595739 % S6 -129136 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 2f43f980d512 | screen_failed | S2 -460167 % S4 -676720 % S6 -139938 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 76b432622707 | screen_failed | S2 -62 % S4 -94 % S6 -124 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | bf44b4a37754 | screen_failed | S2 -223802 % S4 -329120 % S6 -65891 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 5da699b26552 | screen_failed | S2 -644100 % S4 -947204 % S6 -189442 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 54591660386c | screen_failed | S2 -26 % S4 -35 % S6 -11 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | c3d8c58b2b1a | evaluated | S2 141 % S4 160 % S6 94 % | c0051 | 0/6 | 5.88 | underpower / overvoltage / ripple |
| 44 | 2 | random-131 | new_topology | 25f1eadd2021 | screen_failed | S2 -443047 % S4 -651540 % S6 -130309 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 4ae03c3ca164 | screen_failed | S2 -408721 % S4 -601064 % S6 -121304 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 0b56112aeada | screen_failed | S2 5 % S4 4 % S6 1 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | cda90c2d509e | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | a3c54b5564b7 | screen_failed | S2 -651576 % S4 -958200 % S6 -191975 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 32f16533f56f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | fdffd4790522 | screen_failed | S2 -179693 % S4 -264255 % S6 -71772 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 9adb6c54c42c | screen_failed | S2 2 % S4 1 % S6 1 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 39d1f7638a66 | screen_failed | S2 -230 % S4 -338 % S6 -130 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 128f6c5ad66d | screen_failed | S2 -19 % S4 -28 % S6 -4 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 50f87fb8c66b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | cc6ea7ebc4e7 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 00f5c3b38100 | screen_failed | S2 -573492 % S4 -843371 % S6 -168674 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | d3c822a146ed | screen_failed | S2 -482 % S4 -709 % S6 -283 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | ad3d3cbef731 | screen_failed | S2 -280295 % S4 -412150 % S6 -82438 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | cc6c4ae8a0de | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 066be7009656 | screen_failed | S2 -9761 % S4 -14360 % S6 -6020 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 6e12a52e7ed8 | screen_failed | S2 -55623 % S4 -81799 % S6 -26510 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | efa90f8366f9 | screen_failed | S2 -14784 % S4 -21741 % S6 -4769 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | ddc9ac1772fd | screen_failed |  | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 76ab200a6d2e | screen_failed | S2 -49 % S4 -72 % S6 -23 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 5f64d73f5579 | screen_failed | S2 -1785 % S4 -2625 % S6 -628 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 981a8145c750 | screen_failed | S2 -421 % S4 -620 % S6 -244 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 6327ee51f7d0 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 8f2cdff22d74 | screen_failed | S2 -545570 % S4 -802309 % S6 -168196 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | cbc8f6d099d4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 2d0f1f4d4740 | screen_failed | S2 -23533 % S4 -34607 % S6 -7577 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | eef9b413a7d5 | screen_failed | S2 -9091 % S4 -13368 % S6 -3259 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | dd90f59869df | screen_failed | S2 -337 % S4 -495 % S6 -157 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 4502c2c42719 | screen_failed | S2 -9205 % S4 -13531 % S6 -5446 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | dc22e13c7582 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | b5efe40df332 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 5a1a697bc377 | screen_failed | S2 -37 % S4 -53 % S6 -15 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 1a167a74761b | screen_failed | S2 -30 % S4 -44 % S6 -12 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 448081d3bb2f | screen_failed | S2 -350048 % S4 -514777 % S6 -116766 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | c6665511f731 | screen_failed | S2 -51 % S4 -74 % S6 -24 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 9b80c2f4e6d6 | screen_failed | S2 -643470 % S4 -946279 % S6 -189253 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | cd71033c5277 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 84873213a517 | screen_failed | S2 -5 % S4 -8 % S6 -49 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 27720c28e04d | screen_failed | S2 -662912 % S4 -974870 % S6 -194974 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | ab78ccdb43ba | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | dce5296fe862 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 609500903b08 | screen_failed | S2 -321345 % S4 -472566 % S6 -100382 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 339b53f9bcc1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 550afc6737a4 | screen_failed | S2 -447375 % S4 -657904 % S6 -131582 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 303b648ba7ae | screen_failed | S2 -217920 % S4 -320471 % S6 -77749 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 55b36ec979b5 | screen_failed | S2 -263091 % S4 -386898 % S6 -77407 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 3fc6d6ed785b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 82984df5e966 | screen_failed | S2 66 % S4 42 % S6 1 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | c52f761b8f2d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | b9b07714a5be | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | 09ea89f01705 | screen_failed | S2 -38351 % S4 -56399 % S6 -12851 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 5f75dec07ee7 | screen_failed | S2 -572603 % S4 -842064 % S6 -168413 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | e327415dcb41 | screen_failed | S2 -5446 % S4 -8009 % S6 -1602 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | afee8d9263e9 | screen_failed | S2 -650414 % S4 -956491 % S6 -191298 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | b3f060c7e3ae | screen_failed | S2 -217917 % S4 -320466 % S6 -77742 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-041 | 48 | 10.72 | 10.77 | c0046 | 0/6 |
| c0051 | random-130 | 48 | 5.88 | 6.04 | c0088 | 0/6 |

100 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0046**: random-041 (origin size, topology 9f2842c320c0)

```
D1 D n1 pzp DSCH
R1 R pzp out 26.5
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
| S2 | 1.33 | 3.04 | 3.04e+03 | 0.00408 | 4.95 | 14.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.51 | 3.17 | 3.25e+03 | 0.000787 | 0.896 | 71.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S4 | 1.34 | 3.05 | 3.06e+03 | 0.00468 | 3.32 | 9.65 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.25 | 3 | 3e+03 | 0.00121 | 20 | 39.9 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.23 | 3.15 | 3.17e+03 | 0.00222 | 15.4 | 28.6 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.28 | 3.03 | 3.03e+03 | 0.00291 | 6.77 | 16.5 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| H2 | 1.32 | 3.02 | 3.02e+03 | 0.00121 | 15.6 | 52 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 1.43 | 3.04 | 3.24e+03 | 0.000735 | 0.39 | 95.1 | **FAIL** | ok | **FAIL** | ok | ok |
| H4 | 1.3 | 3.14 | 3.16e+03 | 0.00388 | 6.9 | 13.9 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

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
| search | S1 | ripple | 3.03 | <= 0.05 | -59.52 |
| search | S2 | vout_min | 1.33 | >= 1.8 | -0.26 |
| search | S2 | ripple | 3.04 | <= 0.05 | -59.83 |
| search | S3 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S3 | ripple | 3.25 | <= 0.05 | -64.05 |
| search | S4 | vout_min | 1.34 | >= 1.8 | -0.25 |
| search | S4 | ripple | 3.06 | <= 0.05 | -60.13 |
| search | S5 | vout_min | 1.25 | >= 1.8 | -0.30 |
| search | S5 | ripple | 3 | <= 0.05 | -58.97 |
| search | S6 | vout_min | 1.23 | >= 1.8 | -0.32 |
| search | S6 | ripple | 3.17 | <= 0.05 | -62.50 |
| heldout | H1 | vout_min | 1.28 | >= 1.8 | -0.29 |
| heldout | H1 | ripple | 3.03 | <= 0.05 | -59.67 |
| heldout | H1 | settled | 0.0656 | <= 0.02 | -2.28 |
| heldout | H2 | vout_min | 1.32 | >= 1.8 | -0.27 |
| heldout | H2 | ripple | 3.02 | <= 0.05 | -59.40 |
| heldout | H3 | vout_min | 1.43 | >= 1.8 | -0.21 |
| heldout | H3 | ripple | 3.24 | <= 0.05 | -63.75 |
| heldout | H4 | vout_min | 1.3 | >= 1.8 | -0.28 |
| heldout | H4 | ripple | 3.16 | <= 0.05 | -62.29 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3771 s |
| model calls | 62 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2994 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 25033 s |
| simulation wall time | 3769 s |
| screening simulations | 2226 |
| screening wall time | 2023 s |
| value sizing wall time | 1530 s |
| designs proposed / invalid / duplicate | 186 / 0 / 0 |
| structures / passed the screen | 186 / 3 |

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
