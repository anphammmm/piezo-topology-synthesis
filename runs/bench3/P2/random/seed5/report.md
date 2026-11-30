# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/random/seed5`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 34fcd91db293 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | random-003 | new_topology | 98d67c240a14 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 2c54a66aa7a1 | screen_failed | S2 -975844 % S4 -4586466 % S6 -2146856 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 78e2ca178685 | screen_failed | S2 -17 % S4 -81 % S6 -39 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 7148b414314b | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 824325c3b451 | screen_failed | S2 -806180 % S4 -3789046 % S6 -1796346 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 7d27ea8a639e | screen_failed | S2 -487498 % S4 -2291240 % S6 -1117250 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e85a777185e8 | screen_failed | S2 -822421 % S4 -3865281 % S6 -1809340 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 5e40adcc20e7 | screen_failed | S2 -4059 % S4 -19079 % S6 -8932 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 40c719b638d7 | screen_failed | S2 -953902 % S4 -4483338 % S6 -2098586 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | b295e6407191 | screen_failed | S2 -40735 % S4 -191452 % S6 -95913 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | fab7155107fa | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | dc5222e27865 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | da0311190f7b | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 41f5ad264f6b | screen_failed | S2 -979619 % S4 -4604215 % S6 -2155162 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 2b6e1279300d | screen_failed | S2 -671330 % S4 -3155253 % S6 -1508585 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | abea959bc752 | screen_failed | S2 -1049 % S4 -4949 % S6 -2525 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | f805dc71bff4 | screen_failed | S2 -937014 % S4 -4403964 % S6 -2061430 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 4bf77619106f | screen_failed | S2 -862737 % S4 -4054863 % S6 -1898021 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | d1569ed7964b | screen_failed | S2 -295458 % S4 -1388657 % S6 -650005 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | cb9b202255d2 | screen_failed | S2 -16 % S4 -76 % S6 -36 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 27d523b94c47 | screen_failed | S2 -587107 % S4 -2759400 % S6 -1304524 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 74ab9f6a6f8d | screen_failed | S2 -966649 % S4 -4543251 % S6 -2126628 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | b2c7e74ded20 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 60f72f5ca136 | screen_failed | S2 -113199 % S4 -532035 % S6 -251838 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 9e79991f113c | screen_failed | S2 -510 % S4 -2397 % S6 -1125 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | ea7d2451bcbe | screen_failed | S2 -140125 % S4 -658589 % S6 -318377 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 3349dc4ad621 | screen_failed | S2 -811249 % S4 -3812871 % S6 -1802618 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 1fc6729ba792 | screen_failed | S2 -314 % S4 -1474 % S6 -724 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 947a3a623213 | screen_failed | S2 -892258 % S4 -4193612 % S6 -1962967 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 9c64daddcdd0 | screen_failed | S2 -614588 % S4 -2888566 % S6 -1362764 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 0c4332f1253d | screen_failed | S2 -673599 % S4 -3165917 % S6 -1481929 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 3fcf1fbd9ee3 | screen_failed | S2 -297 % S4 -1395 % S6 -659 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | f57835bc29b9 | screen_failed | S2 -297000 % S4 -1395899 % S6 -662556 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 04afbc74f9de | screen_failed | S2 -167720 % S4 -788282 % S6 -368869 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | f3ae5dea5051 | screen_failed | S2 -978271 % S4 -4597875 % S6 -2152197 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | b4b38e630baa | screen_failed | S2 -79760 % S4 -374872 % S6 -191199 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | ddc1ea32befc | screen_failed | S2 -616241 % S4 -2896332 % S6 -1367039 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 965327ae05eb | screen_failed | S2 -18 % S4 -83 % S6 -40 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 9f2842c320c0 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 2bfe4091fa8a | screen_failed | S2 -8932 % S4 -42003 % S6 -19635 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | c5fe28d51b8d | screen_failed | S2 -664332 % S4 -3122360 % S6 -1508233 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | a6e5e1db5850 | screen_failed | S2 -1 % S4 -3 % S6 -9 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | ddad1c8096ed | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 51503a46e99a | screen_failed | S2 -745470 % S4 -3503713 % S6 -1652618 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | d2f6ad3941a6 | screen_failed | S2 -12722 % S4 -59794 % S6 -28252 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 6a08e430f5fa | screen_failed | S2 -72991 % S4 -343057 % S6 -174753 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | e40f744e4330 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | b49b0ec4ca29 | screen_failed | S2 -2109 % S4 -9897 % S6 -4594 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | e5ab60c4919d | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 23b8bcbfb9aa | screen_failed | S2 -301439 % S4 -1416761 % S6 -663165 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 182403728f41 | screen_failed | S2 -880676 % S4 -4139178 % S6 -1952924 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 63ecd62dad01 | screen_failed | S2 -9 % S4 -37 % S6 -19 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 21dfa8b8394e | screen_failed |  | - | - | - | sim_failed |
| 19 | 2 | random-056 | new_topology | 2d9de4fad2f6 | screen_failed | S2 -175494 % S4 -824819 % S6 -377885 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 1d6ac87eb5a6 | screen_failed | S2 -856882 % S4 -4027358 % S6 -1885204 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | a89804526fe8 | screen_failed | S2 -573507 % S4 -2695481 % S6 -1271701 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 315f8f5bdb37 | screen_failed | S2 -311287 % S4 -1463048 % S6 -684831 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 136decb798c0 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | e2f827daa1ae | screen_failed | S2 -978250 % S4 -4597775 % S6 -2152150 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 94d3dbcbce45 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | d97ee60a30a7 | screen_failed | S2 -820557 % S4 -3856615 % S6 -1844404 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | c19017fe0a47 | screen_failed | S2 -191072 % S4 -898038 % S6 -409480 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 9f2bb3f686a9 | screen_failed | S2 -194462 % S4 -913972 % S6 -427845 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 88d01fb7a6d9 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 629c7fe96f9c | screen_failed | S2 -202 % S4 -952 % S6 -485 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | b7722d279b05 | screen_failed | S2 -16 % S4 -73 % S6 -35 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | aca76457c224 | screen_failed | S4 -4111 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 35cce2d3ea7c | screen_failed | S2 -507183 % S4 -2383761 % S6 -1155975 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 764db4b001b0 | screen_failed | S2 -475 % S4 -2234 % S6 -1046 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | f255f15664b2 | screen_failed | S2 -287 % S4 -1349 % S6 -631 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 659b33c45e25 | screen_failed | S2 -816427 % S4 -3837206 % S6 -1821481 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 30c63e1d3e8e | screen_failed | S2 -890002 % S4 -4183006 % S6 -1977621 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 303b55bb1d74 | screen_failed | S2 -887448 % S4 -4171006 % S6 -1971751 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | fc3678efc16c | screen_failed | S2 -3700 % S4 -17388 % S6 -8195 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | fade50669d78 | screen_failed | S2 -831050 % S4 -3905935 % S6 -1849150 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 141c4fc5c84e | screen_failed | S2 -737824 % S4 -3467771 % S6 -1635685 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 697d7c92f4b7 | screen_failed | S2 -122515 % S4 -575822 % S6 -269534 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 610c1c39a551 | screen_failed | S2 -11092 % S4 -52135 % S6 -24570 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 91d9eeab2c26 | screen_failed | S2 -928941 % S4 -4366023 % S6 -2043730 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | ed0a51bc0dc0 | screen_failed | S2 -13 % S4 -60 % S6 -44 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 7745845cab2f | screen_failed | S2 -216429 % S4 -1017218 % S6 -466988 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | e9f02737af37 | screen_failed | S2 -1349 % S4 -6463 % S6 -2995 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 2a463001a7bd | screen_failed | S2 -1001 % S4 -4045 % S6 -2157 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 4c5e29d6980e | screen_failed | S2 -3912 % S4 -18193 % S6 -9358 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 9fc2a8e6941e | screen_failed | S2 -12 % S4 -57 % S6 -46 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | f5d9ec80ff51 | screen_failed | S2 -810694 % S4 -3810264 % S6 -1783527 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 329d71a3417a | screen_failed | S2 -678389 % S4 -3188404 % S6 -1525143 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | b8409217ece8 | screen_failed | S2 -918556 % S4 -4317214 % S6 -2020827 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 64dfb4ca2bdb | screen_failed | S2 -8341 % S4 -39202 % S6 -18350 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 460b26aa3c8d | screen_failed | S2 -5 % S4 -24 % S6 -13 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | f9721c36a021 | screen_failed | S2 -69 % S4 -326 % S6 -157 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 793f2171e12b | screen_failed | S2 -534389 % S4 -2511630 % S6 -1200685 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | adf988280682 | screen_failed | S2 -4485 % S4 -21076 % S6 -9870 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 79b8cd05dea6 | screen_failed | S2 -18 % S4 -83 % S6 -39 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 41766f9b4636 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 5b2c52847769 | screen_failed | S2 -942782 % S4 -4431077 % S6 -2074121 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 879a40b25619 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | b51b1cccb45a | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 8f19a375da05 | screen_failed | S2 -1 % S4 -6 % S6 -5 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | c46edfa15bc6 | screen_failed | S2 -163 % S4 -768 % S6 -360 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | c2f12b07d58c | screen_failed | S2 -138104 % S4 -649090 % S6 -313305 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 53e27b427ebf | screen_failed | S2 -733577 % S4 -3447788 % S6 -1634802 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 5c030417d94e | screen_failed | S2 -4159 % S4 -19551 % S6 -9370 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 86e0b4001922 | screen_failed |  | - | - | - | sim_failed |
| 36 | 2 | random-107 | new_topology | 45e579dd671a | screen_failed | S2 -3872 % S4 -18197 % S6 -8678 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | d3c5d156ad85 | screen_failed | S2 -153 % S4 -613 % S6 -318 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 8b446f5b1e2a | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | c9dd6037eccc | screen_failed | S2 -885632 % S4 -4162472 % S6 -1967296 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | d8c19c152345 | screen_failed | S2 -3585 % S4 -16850 % S6 -7887 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 21ba7a33a7c5 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | b56788efc229 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 8265425847a8 | screen_failed | S2 -12 % S4 -59 % S6 -28 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 34bc33e3aea9 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | d1f2cfd4b5bc | screen_failed | S2 -384458 % S4 -1806950 % S6 -857219 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | d244b5d4a173 | screen_failed | S2 -729769 % S4 -3429913 % S6 -1617848 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | f99bf2819901 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 6b1a317f652a | screen_failed | S2 -795103 % S4 -3736986 % S6 -1771758 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 17194712bd91 | screen_failed | S2 -213511 % S4 -1003502 % S6 -469724 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 819732322e65 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 74784e09c479 | screen_failed | S2 -3111 % S4 -14335 % S6 -6883 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 46755d77a8ca | screen_failed | S2 -42 % S4 -198 % S6 -128 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 096df3836c6d | screen_failed | S2 -806724 % S4 -3791602 % S6 -1797662 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 2f43f980d512 | screen_failed | S2 -782529 % S4 -3677887 % S6 -1735039 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 76b432622707 | screen_failed | S2 -171 % S4 -805 % S6 -449 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | bf44b4a37754 | screen_failed | S2 -382296 % S4 -1796791 % S6 -841236 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 5da699b26552 | screen_failed | S2 -947205 % S4 -4451850 % S6 -2083850 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 54591660386c | screen_failed | S2 -50 % S4 -195 % S6 -107 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | c3d8c58b2b1a | screen_failed | S2 84 % S4 -73 % S6 108 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 25f1eadd2021 | screen_failed | S2 -648888 % S4 -3049772 % S6 -1427556 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 4ae03c3ca164 | screen_failed | S2 -727773 % S4 -3420539 % S6 -1601105 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 0b56112aeada | screen_failed | S2 -1 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | cda90c2d509e | screen_failed |  | - | - | - | sim_failed |
| 45 | 3 | random-135 | new_topology | a3c54b5564b7 | screen_failed | S2 -952414 % S4 -4476344 % S6 -2095311 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 32f16533f56f | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | fdffd4790522 | screen_failed | S2 -651326 % S4 -3061230 % S6 -1478777 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 9adb6c54c42c | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 39d1f7638a66 | screen_failed | S2 -635 % S4 -2982 % S6 -1397 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 128f6c5ad66d | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 50f87fb8c66b | screen_failed | S2 -978 % S4 -4280 % S6 -4824 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | cc6ea7ebc4e7 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 00f5c3b38100 | screen_failed | S2 -843400 % S4 -3963985 % S6 -1855698 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | d3c822a146ed | screen_failed | S2 -1475 % S4 -6932 % S6 -3266 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | ad3d3cbef731 | screen_failed | S2 -406056 % S4 -1909155 % S6 -893335 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | cc6c4ae8a0de | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 066be7009656 | screen_failed | S2 -22989 % S4 -108098 % S6 -51176 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 6e12a52e7ed8 | screen_failed | S2 -534389 % S4 -2511629 % S6 -1200682 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | efa90f8366f9 | screen_failed | S2 -26971 % S4 -126763 % S6 -60322 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | ddc9ac1772fd | screen_failed |  | - | - | - | sim_failed |
| 51 | 1 | random-151 | new_topology | 76ab200a6d2e | screen_failed | S2 -99 % S4 -468 % S6 -220 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 5f64d73f5579 | screen_failed | S2 -6181 % S4 -28937 % S6 -14067 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 981a8145c750 | screen_failed | S2 -1192 % S4 -5605 % S6 -2626 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 6327ee51f7d0 | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 8f2cdff22d74 | screen_failed | S2 -897661 % S4 -4219006 % S6 -1993272 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | cbc8f6d099d4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 2d0f1f4d4740 | screen_failed | S2 -107997 % S4 -507585 % S6 -241190 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | eef9b413a7d5 | screen_failed | S2 -20403 % S4 -95894 % S6 -46098 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | dd90f59869df | screen_failed | S2 -535 % S4 -2517 % S6 -1215 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 4502c2c42719 | screen_failed | S2 -27555 % S4 -129489 % S6 -60702 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | dc22e13c7582 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | b5efe40df332 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 5a1a697bc377 | screen_failed |  | - | - | - | sim_failed |
| 55 | 2 | random-164 | new_topology | 1a167a74761b | screen_failed | S2 -44 % S4 -205 % S6 -96 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 448081d3bb2f | screen_failed | S2 -687251 % S4 -3230081 % S6 -1545170 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | c6665511f731 | screen_failed | S2 -105 % S4 -494 % S6 -231 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 9b80c2f4e6d6 | screen_failed | S2 -946276 % S4 -4447524 % S6 -2081806 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | cd71033c5277 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 84873213a517 | screen_failed | S2 -6 % S4 -29 % S6 -48 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 27720c28e04d | screen_failed | S2 -976986 % S4 -4591835 % S6 -2149370 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | ab78ccdb43ba | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | dce5296fe862 | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 609500903b08 | screen_failed | S2 -735382 % S4 -3456296 % S6 -1630280 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 339b53f9bcc1 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 550afc6737a4 | screen_failed | S2 -657899 % S4 -3092123 % S6 -1447378 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 303b648ba7ae | screen_failed | S2 -671330 % S4 -3155253 % S6 -1508587 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 55b36ec979b5 | screen_failed | S2 -386888 % S4 -1818378 % S6 -851174 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 3fc6d6ed785b | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 82984df5e966 | screen_failed | S2 -11 % S4 -78 % S6 -36 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | c52f761b8f2d | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | b9b07714a5be | screen_failed | S2 -1 % S4 -6 % S6 -38 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | 09ea89f01705 | screen_failed | S2 -103134 % S4 -484731 % S6 -232391 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 5f75dec07ee7 | screen_failed | S2 -834183 % S4 -3920658 % S6 -1835202 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | e327415dcb41 | screen_failed | S2 -6772 % S4 -31823 % S6 -14897 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | afee8d9263e9 | screen_failed | S2 -933654 % S4 -4388172 % S6 -2054038 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | b3f060c7e3ae | screen_failed | S2 -671330 % S4 -3155249 % S6 -1508582 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 9f235a3e2d1a | screen_failed | S2 -958350 % S4 -4504243 % S6 -2108370 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | df989d176d5a | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | cb9560ba9eff | screen_failed |  | - | - | - | sim_failed |
| 64 | 1 | random-190 | new_topology | 6b1a7f55a737 | screen_failed | S2 -285 % S4 -1340 % S6 -627 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 6f3bed7e38c4 | screen_failed | S2 -974804 % S4 -4581578 % S6 -2144599 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 6584aae5214d | screen_failed | S2 -954598 % S4 -4486609 % S6 -2100115 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 6b35951752ad | screen_failed | S2 -986424 % S4 -4636191 % S6 -2170132 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | cff5dcd0c96c | screen_failed | S2 -1245 % S4 -5849 % S6 -2738 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | ee4f18600ce4 | screen_failed | S2 -13508 % S4 -63485 % S6 -30092 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 4059db572f9d | screen_failed | S2 -4856 % S4 -22822 % S6 -10764 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 7195c96d90b7 | screen_failed |  | - | - | - | sim_failed |
| 66 | 3 | random-198 | new_topology | c0db7ad9df5d | screen_failed | S2 -4566 % S4 -21460 % S6 -10111 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | f59ea82751a2 | screen_failed | S2 -128 % S4 -600 % S6 -281 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | d0dbedc8cc2c | screen_failed | S2 -140 % S4 -661 % S6 -378 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 5c272de40cc0 | screen_failed | S2 -74501 % S4 -350154 % S6 -163934 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 006dcd2551c6 | screen_failed | S2 -742144 % S4 -3488079 % S6 -1675587 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | 8c91f163e9b0 | screen_failed | S2 -12 % S4 -59 % S6 -62 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 13ae8bf2a6e2 | screen_failed | S2 -968877 % S4 -4553722 % S6 -2131530 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 82506fb7a56d | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 8e9f6cecc8b1 | screen_failed | S2 -100 % S4 -471 % S6 -221 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 1a234a0edc25 | screen_failed | S2 -949955 % S4 -4464790 % S6 -2089915 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | a6aa4d4f45d0 | screen_failed | S2 -20 % S4 -88 % S6 -42 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | a34507a18fcd | screen_failed | S2 -15 % S4 -69 % S6 -32 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 89193018e169 | screen_failed | S2 -1 % S4 -6 % S6 -39 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | f2e2f474baf3 | screen_failed |  | - | - | - | sim_failed |
| 71 | 2 | random-212 | new_topology | 42c47bd564bf | screen_failed | S2 -974534 % S4 -4580311 % S6 -2144012 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | a4c705aa5901 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 9c9b3122d2d1 | screen_failed | S2 -1330 % S4 -6250 % S6 -3008 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 365e08268638 | screen_failed | S2 -13322 % S4 -62616 % S6 -29411 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | e0b94fa478dd | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 138ef917ae70 | screen_failed | S2 -113 % S4 -569 % S6 -260 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 85b0dbda61bb | screen_failed | S2 -3377 % S4 -15872 % S6 -7430 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 55ccba413efe | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 28afab81b672 | screen_failed | S2 -810431 % S4 -3809026 % S6 -1801234 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 6598c8b88209 | screen_failed | S2 -15 % S4 -71 % S6 -33 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 6cb0e704286c | screen_failed | S2 -946815 % S4 -4450031 % S6 -2082993 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | cbc70ea837eb | screen_failed | S2 -541 % S4 -2551 % S6 -1214 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 958a66939cb1 | screen_failed | S2 -64 % S4 -302 % S6 -143 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 272b780a83c9 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 3356775a0c25 | screen_failed | S2 -8696 % S4 -40871 % S6 -19118 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | a305f2822225 | screen_failed | S2 -725243 % S4 -3408642 % S6 -1607822 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 697d752ca5d8 | screen_failed | S2 -4079 % S4 -19167 % S6 -9044 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | 0740c90c9771 | screen_failed | S2 -944138 % S4 -4437450 % S6 -2077104 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 5c0e48c6c711 | screen_failed | S2 -978523 % S4 -4599057 % S6 -2152751 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 7c7f4a2a441c | screen_failed | S2 -932318 % S4 -4381895 % S6 -2051100 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 2a0304da066e | screen_failed | S2 -977778 % S4 -4595556 % S6 -2151112 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | e2ed17d79f06 | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 776ee6eb427a | screen_failed | S2 -120 % S4 -565 % S6 -295 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | 55b4590ff9aa | screen_failed | S2 -55088 % S4 -258914 % S6 -121194 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | b5b0f94f1802 | screen_failed | S2 -872617 % S4 -4101218 % S6 -1919757 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | 5ad19c645136 | screen_failed | S2 -5 % S4 -35 % S6 -13 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | cb546b4bd97b | screen_failed | S2 -13 % S4 -59 % S6 -62 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | a007a25c6e6e | screen_failed | S2 -7 % S4 -51 % S6 -14 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | 9be49b782a25 | screen_failed | S2 -21017 % S4 -98778 % S6 -46236 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | f628f7d03a9f | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 91bbf92e46ab | screen_failed | S2 -36 % S4 -170 % S6 -114 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | ba476040341a | screen_failed | S2 -821676 % S4 -3861877 % S6 -1813066 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | a658de382317 | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 640bafb3fdf0 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | 6d0c0ff759e0 | screen_failed | S2 -1092 % S4 -4958 % S6 -2601 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 2ee10e159cbc | screen_failed | S2 -85 % S4 -303 % S6 -178 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | fa71df29d950 | screen_failed | S2 -88 % S4 -416 % S6 -195 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 6e7e07edfd7f | screen_failed | S2 -37055 % S4 -174158 % S6 -87674 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | cae9b2f3fe53 | screen_failed | S2 -991 % S4 -4656 % S6 -2245 % | - | - | - | underpower |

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

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3422 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19492 s |
| simulation wall time | 3420 s |
| screening simulations | 2994 |
| screening wall time | 3274 s |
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
