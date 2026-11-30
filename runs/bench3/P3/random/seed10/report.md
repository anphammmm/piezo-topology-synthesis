# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/random/seed10`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 526a96f97e82 | screen_failed | S2 -203367 % S4 -656451 % S6 -308252 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | a8ea649415ba | screen_failed | S2 -3992145 % S4 -12915763 % S6 -6312341 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 0f96626eab80 | screen_failed | S2 -1292688 % S4 -4182359 % S6 -2081194 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | b4c941d14ef0 | screen_failed | S2 -7402 % S4 -23947 % S6 -10888 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 78924b7e5f57 | screen_failed | S2 -9388 % S4 -30372 % S6 -14197 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | a93d2e70cbcf | screen_failed | S2 -214 % S4 -706 % S6 -353 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 70b8bb7da8b9 | screen_failed | S2 -6381799 % S4 -20646993 % S6 -9384999 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 5cf0f9c0290c | screen_failed | S2 -62 % S4 -203 % S6 -470 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e34acff509fa | screen_failed | S2 -482 % S4 -1559 % S6 -708 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | b83984dceef8 | screen_failed | S2 -422533 % S4 -1367016 % S6 -1051380 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 5630656b8c77 | screen_failed | S2 -8670 % S4 -28030 % S6 -12752 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | af881071232c | screen_failed | S2 -1216 % S4 -3935 % S6 -1844 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 113f4c25bc24 | screen_failed | S2 -169 % S4 -565 % S6 -281 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 8c917c1a12e4 | screen_failed | S2 -209 % S4 -677 % S6 -717 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 3b0ffa0f1bf9 | screen_failed | S2 -56207 % S4 -181818 % S6 -85621 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 88d74d96f0ce | screen_failed | S2 -559432 % S4 -1809931 % S6 -1106372 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 010c27263b19 | screen_failed | S2 -1 % S4 -2 % S6 -18 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 08c372841201 | screen_failed | S2 -1 % S4 -2 % S6 -16 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 6da74b1968b8 | screen_failed | S2 -3168938 % S4 -10252446 % S6 -4823818 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | dfca5dcdb064 | screen_failed | S2 -6207232 % S4 -20082220 % S6 -9128282 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | b83c5203804a | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 7d57218a4d31 | screen_failed | S2 -210 % S4 -679 % S6 -718 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 708ba1e728a5 | screen_failed | S2 -1141750 % S4 -3693896 % S6 -2092946 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | c6b05d252c65 | screen_failed | S2 -34 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | b1e23e5978bf | screen_failed | S2 -3868382 % S4 -12515353 % S6 -5960009 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | b31ee5a9ab94 | screen_failed | S2 -5802857 % S4 -18773950 % S6 -8533614 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 08fd89924a09 | screen_failed | S2 -7375 % S4 -23859 % S6 -10845 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 2e1fc71a0b2d | screen_failed | S2 -221 % S4 -703 % S6 -322 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 272299303a96 | screen_failed | S2 -375 % S4 -1212 % S6 -574 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 679d5544df65 | screen_failed | S2 -3237866 % S4 -10475450 % S6 -4761568 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 6b239a287320 | screen_failed | S2 -234698 % S4 -758898 % S6 -347276 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | d4ae64d9e03e | screen_failed | S2 -1106814 % S4 -3580830 % S6 -2113349 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | aef27037788d | screen_failed | S2 -4346 % S4 -14060 % S6 -6391 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 8b411a6319c5 | screen_failed | S2 -192 % S4 -622 % S6 -300 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | cb77748e8a0e | screen_failed | S2 -2178768 % S4 -7047957 % S6 -3591143 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 5f9dfc452434 | screen_failed | S2 -21 % S4 -68 % S6 -422 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 3759102d7286 | screen_failed | S2 -3058338 % S4 -9894623 % S6 -4655931 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 1aa80a22b171 | screen_failed | S2 -5766 % S4 -18584 % S6 -10000 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 81c8ad795116 | screen_failed | S2 -3155580 % S4 -10209228 % S6 -4803426 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 7a31612e6080 | screen_failed | S2 -5214 % S4 -16857 % S6 -8060 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | c98ee39743d7 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 23406c40a888 | screen_failed | S2 -191 % S4 -617 % S6 -298 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 08fca9db5072 | screen_failed | S2 -6540867 % S4 -21161629 % S6 -9618922 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 8402ad3db3f4 | screen_failed | S2 -134670 % S4 -435698 % S6 -198044 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | ecbdf0311924 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | c7f696483d60 | screen_failed | S2 -695 % S4 -2240 % S6 -1034 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 776b6b498d05 | screen_failed | S2 -187 % S4 -609 % S6 -277 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 59b6dede0d53 | screen_failed | S2 -191 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | b59ed7fe63ea | screen_failed | S2 -4495874 % S4 -14545481 % S6 -6611580 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 7c2a93a5bfd7 | screen_failed | S2 -6538372 % S4 -21153556 % S6 -9615253 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 6310dc5e7625 | screen_failed | S2 -211 % S4 -682 % S6 -719 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 343766d4b549 | screen_failed | S2 -5309325 % S4 -17177229 % S6 -8039674 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | e932c43f2cea | screen_failed | S2 -8787 % S4 -28422 % S6 -12919 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 1d607eedd176 | screen_failed | S2 -227 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 4f67aa3e4e94 | screen_failed | S2 -3568 % S4 -11508 % S6 -5541 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | a18419d8950f | screen_failed | S2 -8941 % S4 -28927 % S6 -13990 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 2f5fa4f5e465 | screen_failed | S2 -1388 % S4 -4489 % S6 -2170 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | c0e0addb27c1 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | c5fe07dee0df | screen_failed | S2 -12 % S4 -275 % S6 -135 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | c8bbde5b6896 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | a33b50815504 | screen_failed | S2 -4513791 % S4 -14603436 % S6 -6837380 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 700c2f27f230 | screen_failed | S2 -1882618 % S4 -6090821 % S6 -2869931 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 43c7634c893c | screen_failed | S2 -3946299 % S4 -12767438 % S6 -6243935 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 47777e05eaf7 | screen_failed | S2 -6273526 % S4 -20296697 % S6 -9225774 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 247e1debccfe | screen_failed | S2 -462597 % S4 -1496638 % S6 -680290 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 5593e98b8efb | screen_failed | S2 -6359896 % S4 -20576133 % S6 -9352788 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | a28aa40b4698 | screen_failed | S2 -3854689 % S4 -12471053 % S6 -5938736 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 399b4ea620d5 | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | f562bfcd1795 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | d682a6677bbc | screen_failed | S2 1 % S4 -19 % S6 -390 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | aec182384c28 | screen_failed | S2 -6672651 % S4 -21587989 % S6 -9812727 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | ae3ebf8b7b1c | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 5b672b41481c | screen_failed | S2 -6725549 % S4 -21759131 % S6 -9890516 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 6d5ec238fb83 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 7b54581c20e8 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 4ee41216d4da | screen_failed | S2 -1041 % S4 -3366 % S6 -1531 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | eb86e0ca2b26 | screen_failed | S2 -4347 % S4 -14062 % S6 -7503 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | b6ecb97af9ca | screen_failed | S2 -365 % S4 -1182 % S6 -550 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | b82b77643ddc | screen_failed | S2 -5646055 % S4 -18266649 % S6 -8303031 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 60528e1e7754 | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | fe8e61254312 | screen_failed | S2 -245 % S4 -794 % S6 -786 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | d23fcb6a52d9 | screen_failed | S2 -189 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | aeed27f29632 | screen_failed | S2 -195 % S4 -632 % S6 -287 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 80a87c9d82e9 | screen_failed | S2 -1230023 % S4 -3979486 % S6 -2366048 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | a44284777c17 | screen_failed | S2 -19 % S4 -62 % S6 -348 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 5ada9a3adf1a | screen_failed | S2 -51572 % S4 -166827 % S6 -79318 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 036c5d84ccbd | screen_failed | S2 -6641549 % S4 -21487364 % S6 -9766984 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | f4b0157280e2 | screen_failed |  | - | - | - | sim_failed |
| 30 | 2 | random-089 | new_topology | 3562eb3936c1 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 981f40b208d9 | screen_failed | S2 -1687 % S4 -5460 % S6 -2870 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | cb8d3736534b | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 0b3368b6622d | screen_failed | S2 -675 % S4 -2182 % S6 -992 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 008d8ebca2fa | screen_failed | S2 -85556 % S4 -276800 % S6 -125835 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 1cda010da6ff | screen_failed | S2 -5454557 % S4 -17647097 % S6 -8221660 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 10e1130694a4 | screen_failed | S2 -107224 % S4 -346900 % S6 -157682 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f996d54d46c8 | screen_failed | S2 -4195158 % S4 -13572537 % S6 -6640017 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 7e6959a02a74 | screen_failed | S2 -562649 % S4 -1820335 % S6 -827441 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 76808accb150 | screen_failed | S2 -915 % S4 -2962 % S6 -1363 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 68474621ce45 | screen_failed | S2 -192 % S4 -622 % S6 -283 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | ef4de63bccea | screen_failed | S2 -1932 % S4 -6251 % S6 -3276 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 758c543f6622 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 1810d1f548a3 | screen_failed | S2 -539 % S4 -1745 % S6 -1185 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | e0328271ef9d | screen_failed | S2 -5275964 % S4 -17069296 % S6 -7758861 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | b4d15572b260 | screen_failed | S2 -4151176 % S4 -13430291 % S6 -6269974 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | b6b4753607e2 | screen_failed | S2 -928 % S4 -3000 % S6 -1360 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | e1404871194d | screen_failed | S2 -6535032 % S4 -21142749 % S6 -9610341 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 317f2e0c1162 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | ba6a539889e6 | screen_failed | S2 -6292556 % S4 -20358270 % S6 -9253759 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 07cf46784b8f | screen_failed | S2 -2179444 % S4 -7051142 % S6 -3592059 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | dd562b9e2286 | screen_failed |  | - | - | - | sim_failed |
| 37 | 3 | random-111 | new_topology | d756dd895488 | screen_failed | S2 -54254 % S4 -175529 % S6 -79786 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 194b0781bbf7 | screen_failed | S2 -5473529 % S4 -17708475 % S6 -8049388 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 8db95b7de83e | screen_failed | S2 -2179169 % S4 -7050253 % S6 -3591709 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 2af9af1103a4 | screen_failed | S2 -207 % S4 -669 % S6 -304 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 486c5380f8fb | screen_failed | S2 -231 % S4 -746 % S6 -1140 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 7f281f5a1d0f | screen_failed | S2 -190 % S4 -616 % S6 -281 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 158280d478ec | screen_failed | S2 -2521 % S4 -8166 % S6 -3899 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | a608d02d354e | screen_failed | S2 -1827533 % S4 -5912608 % S6 -3233196 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 61ce5e53c243 | screen_failed | S2 -106765 % S4 -345416 % S6 -160318 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 7015b584fab8 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 878d8c75e6dd | screen_failed | S2 -4039 % S4 -12794 % S6 -6095 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 60a2e555e559 | screen_failed | S2 -6607125 % S4 -21375992 % S6 -9716360 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 46433f92812a | screen_failed | S2 -6104897 % S4 -19751136 % S6 -8977789 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | b8a60b82c70a | screen_failed | S2 -1220 % S4 -3947 % S6 -1794 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 6d8889cc74b8 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 4565f5d27a11 | screen_failed | S2 -2186 % S4 -7072 % S6 -3625 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 28c82d7c05ff | screen_failed | S2 -5692470 % S4 -18416814 % S6 -8371279 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 0afe5569846d | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 45fd5f0d9ebb | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 8168ee48a436 | screen_failed | S2 -5338172 % S4 -17270558 % S6 -8084231 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 1ac7e917f43a | screen_failed | S2 -6367849 % S4 -20601864 % S6 -9364485 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | ed8c6b79e35e | screen_failed | S2 -189 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 534b57fac3bc | screen_failed | S2 -6650981 % S4 -21517880 % S6 -9780878 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | e6dd1c3d7d60 | screen_failed | S2 -6713846 % S4 -21721266 % S6 -9873303 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 576ebb97d963 | screen_failed | S2 -6545049 % S4 -21175162 % S6 -9625072 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 03909715a369 | screen_failed | S6 -300 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 07e770aff914 | screen_failed | S2 -6483891 % S4 -20977294 % S6 -9535134 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 16ea0c2f3ff0 | screen_failed | S2 -3712394 % S4 -12010686 % S6 -5720008 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 6411f4f2dc1a | screen_failed | S2 -5851128 % S4 -18929965 % S6 -8604621 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 380b42b99eb8 | screen_failed | S2 -6660120 % S4 -21547448 % S6 -9794294 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 267b47d153ed | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 5a34c32938bd | screen_failed | S2 -409 % S4 -1325 % S6 -1011 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 4a2d174603bf | screen_failed | S2 -400215 % S4 -1294815 % S6 -589290 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | f44b96a252ad | screen_failed | S2 -5857301 % S4 -18950092 % S6 -8613680 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | e0eb619c3cbe | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 42ac0fab2e93 | screen_failed | S2 -4473698 % S4 -14473727 % S6 -6579241 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | f1325031dfd5 | screen_failed | S2 -243 % S4 -786 % S6 -390 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 55c52b37e9d9 | screen_failed | S2 -1149900 % S4 -3720254 % S6 -2104341 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 704d79fd5020 | screen_failed | S2 -6688519 % S4 -21639326 % S6 -9836072 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | e022c0f65d97 | screen_failed | S2 -16547 % S4 -53508 % S6 -25081 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | bb756640434d | screen_failed | S2 -199 % S4 -645 % S6 -293 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 366230664b65 | screen_failed | S2 -3679222 % S4 -11903366 % S6 -5556421 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | e1082b14af04 | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | a2b6d2ebfc40 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | de663d73bda4 | screen_failed | S2 -347 % S4 -1122 % S6 -527 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | dd625544c566 | screen_failed | S2 -4912036 % S4 -15891893 % S6 -7223697 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | a042c5e4cfdd | screen_failed | S2 -7449 % S4 -24098 % S6 -11744 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | a1cc53ce499e | screen_failed | S2 -489915 % S4 -1585019 % S6 -720480 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 2fb62e19dbad | screen_failed |  | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 7f5e351a31bb | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | 3c5e8f6b9ff3 | screen_failed | S2 -4723487 % S4 -15281869 % S6 -6946306 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | e4e969a6a834 | screen_failed | S2 -2965287 % S4 -9593413 % S6 -4365628 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 27cfb1a81044 | screen_failed | S2 -6635149 % S4 -21466658 % S6 -9757579 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 95652dff20b6 | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 871684b4b4a5 | screen_failed | S2 -190674 % S4 -616887 % S6 -311997 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 9db62f0953b2 | screen_failed | S2 -143 % S4 -466 % S6 -988 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 598fe79c260a | screen_failed | S2 -4473691 % S4 -14473705 % S6 -6579091 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | b092756c045f | screen_failed | S2 -34178 % S4 -110549 % S6 -50420 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 688ecc8df486 | screen_failed | S2 -4058463 % S4 -13130323 % S6 -6251933 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 31fc6bd0bd15 | screen_failed | S2 -38 % S4 -118 % S6 -55 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | b4dbe409eb99 | screen_failed | S2 -5945429 % S4 -19235212 % S6 -8782421 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 952f623f5259 | screen_failed | S2 -191 % S4 -618 % S6 -298 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 9949623dc6d5 | screen_failed | S2 -4139791 % S4 -13393441 % S6 -6272847 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 6f42e3eade44 | screen_failed | S2 -6716610 % S4 -21730207 % S6 -9877367 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 83e1c4387656 | screen_failed | S2 -3718392 % S4 -12030090 % S6 -5726451 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | afe0d08b88d4 | screen_failed | S2 -11985 % S4 -38751 % S6 -19431 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 8c311028950e | screen_failed | S2 -1923 % S4 -6213 % S6 -2921 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 5591713052aa | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 41a9dbcb07f1 | screen_failed | S2 -1393 % S4 -4535 % S6 -2067 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 486429f0f1b6 | screen_failed | S2 -145 % S4 -519 % S6 -231 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 93a631261f03 | screen_failed | S2 -446672 % S4 -1445116 % S6 -656871 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | f9ffa8375c16 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 4df2d5e8f259 | screen_failed | S2 -6605984 % S4 -21372301 % S6 -9714683 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 5b2d14d46598 | screen_failed | S2 -5420915 % S4 -17538254 % S6 -7971947 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 66b2eeb28eeb | screen_failed | S2 -1417 % S4 -4592 % S6 -2090 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 14c860ca16ff | screen_failed | S2 -6657090 % S4 -21537637 % S6 -9789837 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 23e0171947d7 | screen_failed | S2 -6638554 % S4 -21477674 % S6 -9762579 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 93b499e4bded | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 632e6b414e33 | screen_failed | S2 -1147831 % S4 -3713569 % S6 -2102125 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 9daeac9ded64 | screen_failed | S2 -1473 % S4 -4665 % S6 -2754 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 57b7ff18c95a | screen_failed | S2 -3646561 % S4 -11797698 % S6 -5618843 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 046afcc40886 | screen_failed | S2 -4473890 % S4 -14474350 % S6 -6579384 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | f8ace13777d1 | screen_failed | S2 -10165 % S4 -32858 % S6 -15361 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 6ba7daa69756 | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | 1990ec5249bb | screen_failed | S2 -191 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 7db47b664b42 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | fc3e84ad10b6 | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | b17f41c725b0 | screen_failed | S2 -5335034 % S4 -17260405 % S6 -8079469 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 79259863cf28 | screen_failed | S2 -11279 % S4 -35684 % S6 -19093 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | eb77042444c1 | screen_failed | S2 -1263357 % S4 -4087329 % S6 -2292320 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 16ad0250dfb4 | screen_failed | S2 -5878041 % S4 -19017191 % S6 -8644179 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | f4e30f8e8f71 | screen_failed | S2 -6365903 % S4 -20595570 % S6 -9361623 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | aaa36a90f827 | screen_failed | S2 -88 % S4 -286 % S6 -130 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 949f7ccdf71b | screen_failed | S2 -1152 % S4 -3727 % S6 -1714 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | a943903052a8 | screen_failed | S2 -561 % S4 -1814 % S6 -1488 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 69cc37e79bc4 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 43b45228012f | screen_failed | S2 -9459 % S4 -30601 % S6 -13910 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 61c04afd3d87 | screen_failed | S2 -150575 % S4 -487153 % S6 -221433 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 5d9c943129f7 | screen_failed | S2 -2207 % S4 -7140 % S6 -3634 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | fcca47fa7642 | screen_failed | S2 -6588562 % S4 -21315936 % S6 -9689064 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | e54ad7dc2a2b | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 70a2123c2311 | screen_failed | S2 -654107 % S4 -2116230 % S6 -1235250 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | bbc07f345fd2 | screen_failed | S2 -5272197 % S4 -17056791 % S6 -7753250 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 03cca0875697 | screen_failed | S2 -376 % S4 -1218 % S6 -946 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 0dffea6219d0 | screen_failed | S2 -2792 % S4 -9027 % S6 -4353 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | d58f408269d4 | screen_failed | S2 -1324045 % S4 -4283675 % S6 -1947125 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 1b626d32b868 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 308efbe5483b | screen_failed | S2 -6252493 % S4 -20228653 % S6 -9194842 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 38b8cb93defd | screen_failed | S2 -4071185 % S4 -13171512 % S6 -6271406 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 3a95462df09a | screen_failed | S2 -1054615 % S4 -3411991 % S6 -1550934 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | dfcd01214b61 | screen_failed | S2 -2503589 % S4 -8099847 % S6 -3681749 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 21d3f3a6fc2a | screen_failed |  | - | - | - | sim_failed |
| 75 | 1 | random-223 | new_topology | fefc76db81ae | screen_failed | S2 -6537896 % S4 -21152016 % S6 -9614553 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | f83d9221d5c6 | screen_failed | S2 -5855603 % S4 -18944594 % S6 -8611415 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 78bc86d3d742 | screen_failed | S2 -4533076 % S4 -14665834 % S6 -6743420 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 577a699b97e6 | screen_failed | S2 -6353527 % S4 -20555530 % S6 -9343424 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 31ba98ab86e2 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 7855e2f9ce28 | screen_failed | S2 -2 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | a184f7b86d07 | screen_failed | S2 -66026 % S4 -213614 % S6 -97097 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | b5242796031a | screen_failed | S2 -21289 % S4 -68856 % S6 -31298 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | d008ab6ae55c | screen_failed | S2 -511 % S4 -1655 % S6 -770 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 2cfaa0133a54 | screen_failed | S6 -279 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 083239b2543a | screen_failed | S2 -191 % S4 -618 % S6 -298 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 10e5445fee2a | screen_failed | S2 -431 % S4 -1403 % S6 -635 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | ecb37839e5b7 | screen_failed | S2 -3841439 % S4 -12428184 % S6 -5918273 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | a8ffe881cf1a | screen_failed | S2 -6679575 % S4 -21610389 % S6 -9822905 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | 94d78330e1da | screen_failed | S2 -192 % S4 -621 % S6 -293 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 5f03a1a3f9a8 | screen_failed | S2 -1495567 % S4 -4838599 % S6 -2281611 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 96b3dd0cc0db | screen_failed | S2 -6656985 % S4 -21537306 % S6 -9789689 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | 3ea4ce071b5d | screen_failed | S2 -5348902 % S4 -17305272 % S6 -8100401 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | dcd499143ec8 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 5938deaa4581 | screen_failed | S2 -6602765 % S4 -21361886 % S6 -9709948 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 52aef73012b0 | screen_failed | S2 -15339 % S4 -49626 % S6 -22557 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | cd38bf8fc03f | screen_failed | S2 -3 % S4 -5 % S6 -5 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | dcb5d53fd8f1 | screen_failed | S2 -1049314 % S4 -3394845 % S6 -1918412 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | 41039e3ea2a1 | screen_failed | S2 -6463652 % S4 -20911814 % S6 -9505370 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 23226fe4cece | screen_failed | S2 -892 % S4 -2693 % S6 -1643 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | cf2dcacdf0cf | screen_failed | S2 -4071102 % S4 -13171212 % S6 -6271356 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 5d9d1f4c0da1 | screen_failed | S2 -190 % S4 -613 % S6 -281 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | a163a5129840 | screen_failed | S2 -20 % S4 -65 % S6 -422 % | - | - | - | underpower |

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
| wall time | 2589 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15022 s |
| simulation wall time | 2587 s |
| screening simulations | 3003 |
| screening wall time | 2431 s |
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
