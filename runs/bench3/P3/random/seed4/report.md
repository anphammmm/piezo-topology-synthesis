# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/random/seed4`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 6a981fb6cee4 | screen_failed | S2 -210 % S4 -679 % S6 -718 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 5f7b4158fd68 | screen_failed | S2 -4473749 % S4 -14473893 % S6 -6579042 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | c4f74146b6a9 | screen_failed | S2 -4267404 % S4 -13806334 % S6 -6275607 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | a433f213b3b5 | screen_failed | S2 -4936704 % S4 -15971691 % S6 -7477054 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 54d9f0280e6a | screen_failed | S2 -3628708 % S4 -11739938 % S6 -5498371 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 1a8340ab2800 | screen_failed | S2 -46682 % S4 -151030 % S6 -68660 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | f08de59953b6 | screen_failed | S2 -13709 % S4 -44352 % S6 -20177 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 1c0d63bbdc95 | screen_failed | S2 -1314 % S4 -4261 % S6 -1935 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | b138abbb4d19 | screen_failed | S2 -185 % S4 -606 % S6 -281 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 15f49d121b84 | screen_failed | S2 -3969659 % S4 -12843015 % S6 -6115447 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | adc1e8134d6e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 3767e3ba4e2e | screen_failed | S2 -121498 % S4 -393082 % S6 -186516 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 16fa85a5345d | screen_failed | S2 -223 % S4 -722 % S6 -328 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 97cdfb45c919 | screen_failed | S2 -1018 % S4 -3294 % S6 -1497 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 6e97bf1e8728 | screen_failed | S2 -210441 % S4 -680839 % S6 -309497 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 662c88e26e19 | screen_failed | S2 -2946 % S4 -9532 % S6 -4724 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 5873e55b3fb0 | screen_failed | S2 -23317 % S4 -75513 % S6 -37290 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 050659568321 | screen_failed | S2 -6602334 % S4 -21360491 % S6 -9709314 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 9ff0124c1381 | screen_failed | S2 -9472 % S4 -30627 % S6 -14885 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 9902788a7ce8 | screen_failed | S2 -8 % S4 -53 % S6 -15 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | c880d15c9de4 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 4f1dc45b7f31 | screen_failed | S2 -3211194 % S4 -10389158 % S6 -4887934 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | abc4adac162a | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | b495c658534a | screen_failed | S2 -189 % S4 -613 % S6 -278 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | e47f34e2758c | screen_failed | S2 -192 % S4 -620 % S6 -299 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | f00822f1d9e6 | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 123af9821e72 | screen_failed | S2 -20 % S4 -64 % S6 -438 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | f1c4ff61655e | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | a95855201638 | screen_failed | S2 -6172866 % S4 -19971037 % S6 -9077754 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 0e33feaece2d | screen_failed | S2 -193 % S4 -625 % S6 -302 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 5e5e3e267bdf | screen_failed | S2 -187 % S4 -607 % S6 -255 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | cb6d562f5a4d | screen_failed | S2 -12570 % S4 -40669 % S6 -18758 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | b6ca2e7b5d00 | screen_failed | S2 -3395 % S4 -10970 % S6 -4992 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 34b392a7fbc1 | screen_failed | S2 -6363442 % S4 -20587608 % S6 -9358005 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 9eb913977c85 | screen_failed | S2 -191 % S4 -618 % S6 -298 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | d3a100e84a57 | screen_failed | S2 -484361 % S4 -1567052 % S6 -741775 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 9a715120e56f | screen_failed | S2 -202 % S4 -659 % S6 -276 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | d5738bd061b9 | screen_failed | S2 -66 % S4 -200 % S6 -215 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | b59327629cfc | screen_failed | S2 -3787784 % S4 -12254596 % S6 -5835967 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | d899f79b4235 | screen_failed | S2 -21695 % S4 -70189 % S6 -31904 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 5ccc1a74fa06 | screen_failed | S2 -4107718 % S4 -13289673 % S6 -6327326 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 33acc7b01c9d | screen_failed | S2 -237 % S4 -768 % S6 -367 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 049630979329 | screen_failed | S2 -6347678 % S4 -20536604 % S6 -9334820 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 0827e7a48e22 | screen_failed | S2 -10 % S4 -31 % S6 -15 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 383f204aee29 | screen_failed | S2 -6561870 % S4 -21229581 % S6 -9649810 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 0a499b2d8076 | screen_failed | S2 -126916 % S4 -410599 % S6 -439417 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 1a9a7a209b41 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | f4fdb520bac4 | screen_failed | S2 -1483 % S4 -4801 % S6 -2182 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 0b52195bd95e | screen_failed | S2 -3645508 % S4 -11794285 % S6 -5617250 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | db0253dd1c4c | screen_failed | S2 -4190312 % S4 -13556891 % S6 -6629422 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 606877f27b44 | screen_failed | S2 -4190761 % S4 -13557629 % S6 -6629821 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | be0425a7eb5a | screen_failed | S2 -6279047 % S4 -20314565 % S6 -9236473 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 72dcffd2704c | screen_failed | S2 -322 % S4 -1050 % S6 -478 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 3a3ef5961dbd | screen_failed | S2 -846 % S4 -2734 % S6 -1279 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 6701e1ace581 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 6d21a6233026 | screen_failed | S2 -3960015 % S4 -12811812 % S6 -6100623 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | fa66ea2de9a7 | screen_failed | S2 -5235212 % S4 -16937449 % S6 -7928508 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 326e85dc8eb8 | screen_failed | S2 -725 % S4 -2346 % S6 -1179 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 03035db0f383 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 470e812e2698 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | beeca695ff29 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 1527ca8d4649 | screen_failed | S2 -197603 % S4 -639300 % S6 -435268 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 25082cda54eb | screen_failed | S2 -1558176 % S4 -5041157 % S6 -2376690 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 4cb7e1f53ef6 | screen_failed | S2 -61 % S4 -197 % S6 -90 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | b4fcf7284f0e | screen_failed | S2 -237236 % S4 -767527 % S6 -390299 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 10bd29868786 | screen_failed | S2 -200 % S4 -647 % S6 -295 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | a87e57c05cdf | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | efbce356d9fe | screen_failed | S2 -4111312 % S4 -13301306 % S6 -6333146 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 8cfb7b0804d4 | screen_failed | S2 -500 % S4 -1618 % S6 -758 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | f1322121e662 | screen_failed | S2 -25212 % S4 -81551 % S6 -39196 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 645fcfde08ba | screen_failed | S2 -4073236 % S4 -13178124 % S6 -6274642 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 2d1903250a10 | screen_failed | S2 -392 % S4 -1268 % S6 -576 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | d9b9b1fa24f6 | screen_failed | S2 -191 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 3b6da3f38dab | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | ac60f8525691 | screen_failed | S2 -953 % S4 -3083 % S6 -1236 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 53445722cdb6 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | c0d68660075b | screen_failed | S2 -5402418 % S4 -17478155 % S6 -7944775 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | aeffc229c577 | screen_failed | S2 -3177851 % S4 -10281284 % S6 -4837368 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | b56051137193 | screen_failed | S2 -20 % S4 -65 % S6 -421 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | f20d51ed911a | screen_failed | S2 -78673 % S4 -254479 % S6 -116110 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 13302d547ebb | screen_failed | S2 -6431106 % S4 -20806519 % S6 -9457508 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | d977bc44415e | screen_failed | S2 -17 % S4 -59 % S6 -36 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | f3443cb8a7fa | screen_failed | S6 -9021309 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 59d07c82a959 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | ac7fce9373a5 | screen_failed | S2 -6250307 % S4 -20221581 % S6 -9191627 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 1b7cc4d0c893 | screen_failed | S2 -692475 % S4 -2240166 % S6 -1071105 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 56d885d35b0b | screen_failed | S2 -11538 % S4 -37329 % S6 -17003 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 8041b19e45c8 | screen_failed | S2 -5992421 % S4 -19387244 % S6 -8812383 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 4741bebab787 | screen_failed | S2 -90918 % S4 -294148 % S6 -133703 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | cd08187d780c | screen_failed | S2 -45956 % S4 -148812 % S6 -67978 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 291ca8a901e4 | screen_failed | S2 -208 % S4 -673 % S6 -698 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 48cd6b147f12 | screen_failed | S2 -5924647 % S4 -19167975 % S6 -8712716 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 45209a90a015 | screen_failed | S2 -4729 % S4 -15300 % S6 -6954 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | ebfa191c85ad | screen_failed | S2 -6617688 % S4 -21410166 % S6 -9731895 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 1c23e4f7e9ef | screen_failed | S2 -2599746 % S4 -8410942 % S6 -3823203 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | e3d837d34d05 | screen_failed | S2 -22 % S4 -72 % S6 -442 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | dc96144dd041 | screen_failed | S2 -4067139 % S4 -13158190 % S6 -6265295 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 15e862dbe8e6 | screen_failed | S2 -1017 % S4 -3291 % S6 -1496 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 59d51cd33b25 | screen_failed |  | - | - | - | sim_failed |
| 34 | 1 | random-100 | new_topology | 5a3018aa17e9 | screen_failed | S2 -6633896 % S4 -21462605 % S6 -9755729 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 975f5e3d03f9 | screen_failed | S2 -4737341 % S4 -15326692 % S6 -6967584 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 56e0a961e17c | screen_failed | S2 -6625970 % S4 -21436963 % S6 -9744074 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | fcb781921dd8 | screen_failed | S2 -6336349 % S4 -20499952 % S6 -9318160 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 9c040f6af8a6 | screen_failed | S2 -1352 % S4 -4374 % S6 -2031 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 545c50bd67e6 | screen_failed | S2 -6483299 % S4 -20975378 % S6 -9534266 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 785b77f5f672 | screen_failed | S2 -4190299 % S4 -13556849 % S6 -6629425 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 12e67a9ce6f1 | screen_failed | S2 -6680132 % S4 -21612191 % S6 -9823728 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | ca8cde57f130 | screen_failed | S2 -118926 % S4 -384773 % S6 -184541 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 2c28ea284ae1 | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 942f80d96a71 | screen_failed | S2 -2401 % S4 -7769 % S6 -4127 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 227b731a92bc | screen_failed | S2 -3331301 % S4 -10777740 % S6 -5133871 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | f22187abca01 | screen_failed | S2 -5826734 % S4 -18851198 % S6 -8568727 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 0d2f133885ac | screen_failed | S2 -6356559 % S4 -20565333 % S6 -9347881 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 1d23e4258320 | screen_failed | S2 -1248119 % S4 -4038033 % S6 -2387201 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | beecb28814da | screen_failed | S2 -3 % S4 -9 % S6 -21 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | a6aec2a0f4ee | screen_failed | S2 -13179 % S4 -42638 % S6 -19398 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 48a22d367dd5 | screen_failed | S2 -189 % S4 -611 % S6 -279 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | ed2058439150 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | be9d53f865b3 | screen_failed | S2 -225 % S4 -728 % S6 -331 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 6bdc30f6ee26 | screen_failed | S2 -208 % S4 -674 % S6 -698 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 446b4258ce40 | screen_failed | S2 -4027044 % S4 -13028678 % S6 -6203665 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 8704116d528d | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 4971abbd68b2 | screen_failed | S2 -365 % S4 -1183 % S6 -542 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 89de1664cfdb | screen_failed | S2 -205 % S4 -664 % S6 -306 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 050edb9decfd | screen_failed | S2 -9 % S4 -19 % S6 -26 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | d0b0c54b2c84 | screen_failed | S2 -6648747 % S4 -21510643 % S6 -9777573 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 64bbb2fa603f | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 21d19a4d597c | screen_failed | S2 -6441802 % S4 -20841093 % S6 -9473239 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 12b885d1d6b6 | screen_failed | S2 -48346 % S4 -156413 % S6 -71594 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | f836bfdb9bf3 | screen_failed | S2 -447222 % S4 -1446895 % S6 -657680 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | b3a6ad884f0c | screen_failed | S2 -6462050 % S4 -20906633 % S6 -9503015 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | d63cd4c4bf2c | screen_failed | S2 -728 % S4 -2354 % S6 -1070 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | cdfb01b11754 | screen_failed | S2 -62529 % S4 -202134 % S6 -91878 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 2b8c5ce611e7 | screen_failed | S2 -3993383 % S4 -12920651 % S6 -6152255 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | c570aa432393 | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | c5e8b7dacc4f | screen_failed | S2 -740 % S4 -2362 % S6 -1175 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 3813810faae9 | screen_failed | S2 -463 % S4 -1496 % S6 -702 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 4740038edad4 | screen_failed | S2 -209 % S4 -675 % S6 -716 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | a8e7ced49423 | screen_failed | S2 -141 % S4 -456 % S6 -207 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | a9bc6fc6ed6f | screen_failed | S2 -192 % S4 -622 % S6 -282 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 4dc35b23f51b | screen_failed | S2 -191 % S4 -618 % S6 -298 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | c71cf41c9391 | screen_failed | S2 -3 % S4 -10 % S6 -22 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 70fe3708c081 | screen_failed |  | - | - | - | sim_failed |
| 48 | 3 | random-144 | new_topology | c3f40db7b852 | screen_failed | S2 -1248 % S4 -4025 % S6 -1835 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 2825e1363fa6 | screen_failed | S2 -7425 % S4 -24022 % S6 -10935 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 26f1278a4570 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 19e79bb3c86d | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | d4ccaf2258f5 | screen_failed | S2 -6660224 % S4 -21547782 % S6 -9794446 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | f01fdab24bc4 | screen_failed | S2 -18935 % S4 -61260 % S6 -28877 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 1c22d5928e7b | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 540087ebcb96 | screen_failed | S2 -7670 % S4 -24813 % S6 -11279 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | aa9d9885249f | screen_failed | S2 -785 % S4 -2541 % S6 -1155 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | d38c9ea2c8da | screen_failed | S2 -498844 % S4 -1613908 % S6 -739523 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 4517f6635ab2 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 014a958347ba | screen_failed | S2 -14645 % S4 -47384 % S6 -25215 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 484441155370 | screen_failed | S2 -281 % S4 -888 % S6 -418 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 2c7e6fb8b339 | screen_failed | S2 -6736634 % S4 -21794993 % S6 -9906815 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 1e0b25e0abc6 | screen_failed | S2 -2 % S4 -6 % S6 -38 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 912e3eb4ccff | screen_failed | S2 -6166449 % S4 -19950277 % S6 -9068308 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 49a79e00b536 | screen_failed |  | - | - | - | sim_failed |
| 54 | 2 | random-161 | new_topology | fd5990e3ff97 | screen_failed | S2 -2967428 % S4 -9600258 % S6 -4876473 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | d366992c3713 | screen_failed | S2 -31972 % S4 -103440 % S6 -47018 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 93000a579616 | screen_failed | S2 -2904390 % S4 -9396557 % S6 -4771318 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | bdda9d741cd1 | screen_failed | S2 3 % S4 5 % S6 3 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | c9fee3276605 | screen_failed | S2 -5192238 % S4 -16798416 % S6 -7863486 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 03af16f5c028 | screen_failed | S2 -2547 % S4 -8239 % S6 -3867 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 3478911f1596 | screen_failed | S2 -1297055 % S4 -4196355 % S6 -2266827 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | bad6da2896fa | screen_failed | S2 -35 % S4 -113 % S6 -69 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 1537174215fe | screen_failed | S2 -17929 % S4 -58006 % S6 -26366 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 4d53742be5b2 | screen_failed | S2 -2952818 % S4 -9553236 % S6 -4825334 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 71e0a5772ffd | screen_failed | S2 -210 % S4 -680 % S6 -324 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 9512202aa11a | screen_failed | S2 -191 % S4 -617 % S6 -292 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 116405fb8905 | screen_failed | S2 -1001 % S4 -3240 % S6 -1482 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 9c1e3ce25e15 | screen_failed | S2 -2098 % S4 -6731 % S6 -3110 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | af3731a9af90 | screen_failed | S2 -59 % S4 -188 % S6 -871 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | e2c72c9a0a23 | screen_failed | S2 -29263 % S4 -94674 % S6 -43424 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 7c7f6eaf0660 | screen_failed | S2 -1234357 % S4 -3993495 % S6 -2100687 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | a1112dbf68a6 | screen_failed | S2 -627153 % S4 -2028887 % S6 -922857 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 11b289210002 | screen_failed | S2 -6588309 % S4 -21315118 % S6 -9688691 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | a557e8a56689 | screen_failed | S2 -4076136 % S4 -13187497 % S6 -6279091 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 3043809fe4ac | screen_failed | S2 -204 % S4 -664 % S6 -698 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | c596a0c2bae1 | screen_failed | S2 -541 % S4 -1752 % S6 -825 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | a06b7fec170a | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 809b13acf99a | screen_failed | S2 -4561218 % S4 -14756880 % S6 -6862254 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 5589054cf9c8 | screen_failed | S2 -2 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | d312cc2e3041 | screen_failed | S2 -12 % S4 -36 % S6 -34 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 787a84ef3a14 | screen_failed | S2 -3077584 % S4 -9956852 % S6 -4664268 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 1a3535e37124 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 378d2f8e3f44 | screen_failed | S2 -6642097 % S4 -21489138 % S6 -9767791 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 32e17f2b7334 | screen_failed |  | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 4885d53345a4 | screen_failed | S2 -6278843 % S4 -20313903 % S6 -9233592 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | a6f9ad77369d | screen_failed | S2 -242 % S4 -770 % S6 -320 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 0f17ac54db59 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 126addf90575 | screen_failed | S2 -6299240 % S4 -20379893 % S6 -9263588 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | bfa2ccfaaaad | screen_failed | S2 -6480664 % S4 -20966855 % S6 -9530402 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 8f858512fff4 | screen_failed | S2 -739 % S4 -2390 % S6 -1086 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | ea3cb71f9214 | screen_failed | S2 -6623658 % S4 -21429481 % S6 -9740673 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 3d7867cc72d4 | screen_failed | S2 -5794694 % S4 -18747474 % S6 -8522758 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 27c2d34cb397 | screen_failed | S2 -4178137 % S4 -13517504 % S6 -6420542 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | ed2411444c68 | screen_failed | S2 -4439278 % S4 -14362370 % S6 -6533433 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | ded79c2f2248 | screen_failed | S2 -1646 % S4 -5320 % S6 -3203 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | af5879ec1a9a | screen_failed | S2 -543958 % S4 -1759865 % S6 -799939 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | bc6a0baa1662 | screen_failed | S2 -6367944 % S4 -20602171 % S6 -9364624 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 718b48bc174b | screen_failed | S2 -6425232 % S4 -20787515 % S6 -9448871 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 019085f587f5 | screen_failed | S2 -6025882 % S4 -19495501 % S6 -8861591 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 6737fa7b5b32 | screen_failed | S2 -214 % S4 -691 % S6 -759 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 247604dcf47c | screen_failed | S2 -5433971 % S4 -17580494 % S6 -7995232 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 729c0eeb6533 | screen_failed | S2 -4420332 % S4 -14301074 % S6 -6696005 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | a8454575ba04 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 9074e3f543e8 | screen_failed | S2 -8484 % S4 -27455 % S6 -12478 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 1990439ca90c | screen_failed | S2 -295 % S4 -933 % S6 -858 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 4d16424ce3a1 | screen_failed | S2 -6113585 % S4 -19779245 % S6 -8990568 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 3e854d761749 | screen_failed | S2 -4937007 % S4 -15972670 % S6 -7480856 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 51ca0930d3e9 | screen_failed | S2 -541 % S4 -1731 % S6 -813 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 3c3504f6a4e4 | screen_failed | S2 -4143985 % S4 -13407006 % S6 -6094152 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | a0b560f5cf38 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 2b7eafc1b623 | screen_failed | S2 -6638242 % S4 -21476665 % S6 -9762121 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 7a59075ee78e | screen_failed | S2 -4440199 % S4 -14365348 % S6 -6529704 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 86cefe9de8f8 | screen_failed | S2 -4203142 % S4 -13598369 % S6 -6645760 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | e0e3937126bf | screen_failed | S2 -16 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 06478a8bfec5 | screen_failed | S2 -5027 % S4 -14993 % S6 -7230 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 0f7ba96ada7a | screen_failed | S2 -3221216 % S4 -10421581 % S6 -4806068 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | bd205e3432cd | screen_failed | S2 -28212 % S4 -91263 % S6 -44718 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | f4a400ae693e | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | d79f98f5dd7a | screen_failed | S2 -489801 % S4 -1584651 % S6 -725465 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 74327c9f3201 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 3b6b42b50714 | screen_failed | S2 -7039 % S4 -22771 % S6 -10347 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | c0ecfaf2b744 | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | a5c4ef55ceb1 | screen_failed | S2 -5980885 % S4 -19349743 % S6 -8795413 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | fdf1ad892099 | screen_failed | S2 -6109734 % S4 -19766787 % S6 -8999008 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | c71c5e11970e | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 2f4e8dee7a26 | screen_failed | S2 -4054656 % S4 -13118006 % S6 -6246078 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 2e3888979d35 | screen_failed | S2 -1139 % S4 -3684 % S6 -1675 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | d5f14636d2eb | screen_failed | S2 -11592 % S4 -37482 % S6 -17048 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | 8893f801ba9a | screen_failed | S2 -7104 % S4 -22985 % S6 -11058 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | 173536e0e4ad | screen_failed | S2 -5223649 % S4 -16900042 % S6 -7911025 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | ac4dca56eaeb | screen_failed | S2 -44262 % S4 -143201 % S6 -65109 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 91a7073b6181 | screen_failed | S2 -71191 % S4 -230325 % S6 -104693 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | f4ed20b3edc1 | screen_failed | S2 -325 % S4 -940 % S6 -396 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | 93082a3d3918 | screen_failed | S2 -5495617 % S4 -17779801 % S6 -8081890 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | 460e7be41c45 | screen_failed | S2 -5307843 % S4 -17172444 % S6 -7816839 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 23d6226f199d | screen_failed | S2 -206 % S4 -652 % S6 -315 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 2256e58446b4 | screen_failed | S2 -6539771 % S4 -21158082 % S6 -9617310 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | 7db5ed6d0995 | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 4046c565ea8b | screen_failed | S2 -190 % S4 -613 % S6 -284 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | 52c8b90994b6 | screen_failed | S2 -6306 % S4 -20402 % S6 -9291 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | c766875daa30 | screen_failed | S2 -6025754 % S4 -19495086 % S6 -8868942 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | 2112eaaa47c8 | screen_failed | S2 -2246 % S4 -7268 % S6 -3691 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | cd417ed2743d | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | aa11870afb29 | screen_failed | S2 -37 % S4 -120 % S6 -89 % | - | - | - | underpower |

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
| wall time | 3105 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19338 s |
| simulation wall time | 3104 s |
| screening simulations | 2994 |
| screening wall time | 2934 s |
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
