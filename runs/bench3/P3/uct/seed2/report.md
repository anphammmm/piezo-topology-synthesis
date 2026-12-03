# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/uct/seed2`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 443bccbe503f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | e2ef884aef10 | screen_failed | S2 -2179197 % S4 -7050344 % S6 -3591749 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | c56953845ed1 | screen_failed | S2 -1907 % S4 -5465 % S6 -3222 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 116b469a6781 | screen_failed | S2 -3936 % S4 -12744 % S6 -5794 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 48b0b7d2202c | screen_failed | S2 -19 % S4 -61 % S6 -103 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | be643e8a26a2 | screen_failed | S2 -223 % S4 -723 % S6 -329 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 21ad173bb8b6 | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 8da79a052752 | screen_failed |  | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | c2a6a572f314 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 6b11487a9c2b | screen_failed | S2 -5053830 % S4 -16350627 % S6 -7654196 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 30b87fa0a649 | screen_failed | S2 -190 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 10dbe7c73555 | screen_failed | S2 -4852 % S4 -15719 % S6 -7097 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | bb591a63385a | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 0068623b14be | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | dc62598ab40c | screen_failed | S2 -6490024 % S4 -20997138 % S6 -9544154 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 51f359e13cea | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 19c462a5484c | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | a8f40d727eec | screen_failed | S2 -218 % S4 -705 % S6 -428 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | ce65bec85bf2 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | ccd055c2bbd1 | screen_failed | S2 -659 % S4 -2134 % S6 -994 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | b3043a8138e7 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | a25d8bf3a05a | screen_failed | S2 -6492337 % S4 -21004619 % S6 -9547554 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 0d951be7e05f | screen_failed | S2 -572 % S4 -938 % S6 -693 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | a392a7dc9fad | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 7a22a81e4e65 | screen_failed | S2 -3628639 % S4 -11739715 % S6 -5498259 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | a47b89aa6e1c | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | da89d601535a | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 61589a6e6349 | screen_failed | S2 -46 % S4 -149 % S6 -69 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 4ba207efd1f7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 6f30fe8479da | screen_failed | S2 -4294057 % S4 -13892538 % S6 -6504990 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 37e48318f20a | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | f200991e4953 | screen_failed | S2 -249135 % S4 -806015 % S6 -366391 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | c2a4f4776e96 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 451c67131e95 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 585d41d611af | screen_failed | S2 -734 % S4 -2375 % S6 -1082 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 3484f003fec3 | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 0176cf1ce7b6 | screen_failed | S2 -211 % S4 -691 % S6 -316 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 2c3ec0c0d05b | screen_failed | S2 -5932260 % S4 -19192606 % S6 -8723912 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 01ca4f513d51 | screen_failed | S2 -293 % S4 -947 % S6 -430 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | b13277dc2428 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 6d0109278e63 | screen_failed | S2 -471 % S4 -1522 % S6 -1084 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 4e37158d18ca | screen_failed | S2 -91825 % S4 -297084 % S6 -135037 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 9a4586f673c2 | screen_failed | S2 -31658 % S4 -102424 % S6 -46557 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 06985f1bb16d | screen_failed | S2 -1361 % S4 -4387 % S6 -1510 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | ad58be2996d0 | screen_failed | S2 -5200734 % S4 -16825903 % S6 -7648138 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | ee7095c7d2ac | screen_failed | S2 -3217229 % S4 -10408682 % S6 -4897017 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 266eb60cd239 | screen_failed | S2 -27506 % S4 -88990 % S6 -40797 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 47b70e369594 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 12f5c69f44a9 | screen_failed | S2 -1231745 % S4 -3985058 % S6 -2368341 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | fea69872e8d5 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | e11de2f6c81c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 119e1f1f365c | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 585489e4b9d4 | screen_failed | S2 -102044 % S4 -330143 % S6 -150065 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 84f0d5c7e382 | screen_failed | S2 -2155 % S4 -6436 % S6 -3253 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 9011e91ce444 | screen_failed | S2 -5277002 % S4 -17072699 % S6 -7991709 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | f8193f002894 | screen_failed | S2 -923349 % S4 -2987306 % S6 -1357866 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 7255223bedb6 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 8c813b1dd9a8 | screen_failed | S2 -6660375 % S4 -21548272 % S6 -9794669 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 69cc9ea441b7 | screen_failed |  | - | - | - | sim_failed |
| 20 | 3 | uct-060 | new_topology | 489378529415 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 8c7ee0289585 | screen_failed | S2 -1408241 % S4 -4556080 % S6 -2071052 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 613116ff18fa | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 917c9a187bc8 | screen_failed | S2 -1220 % S4 -3947 % S6 -1847 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | c97e0c589ba5 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 6d106826cd9d | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 10ceafa40116 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | fc2c95613b27 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 78f2dfc46267 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 3b2ffeeaea67 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | ea26f3115a80 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 3be613498078 | screen_failed | S2 -227726 % S4 -736759 % S6 -334852 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 4c821f966c07 | screen_failed |  | - | - | - | sim_failed |
| 25 | 1 | uct-073 | new_topology | 8b3c5cf60f9b | screen_failed | S2 -190 % S4 -613 % S6 -281 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | bf31f625272c | screen_failed | S2 -208 % S4 -672 % S6 -508 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 7f55fcc665b6 | screen_failed | S2 -443837 % S4 -1435940 % S6 -1131383 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | e644f0637376 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | bd0e7b2f45d8 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | ad6e1ccf36a5 | evaluated | S2 537 % S4 363 % S6 882 % | c0001 | 0/6 | -5.70 | underpower / ripple |
| 27 | 1 | uct-079 | new_topology | fa2a5d1e9bd1 | screen_failed | S2 -6431985 % S4 -20809365 % S6 -9458802 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | b582fc9fefe5 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 97a528369881 | screen_failed | S2 -11861 % S4 -38373 % S6 -17442 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 79b332a10504 | screen_failed | S2 -6111890 % S4 -19773760 % S6 -8988073 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | e22c8cec1915 | screen_failed | S2 -6655563 % S4 -21532703 % S6 -9787592 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 1d302aec7c96 | screen_failed | S2 -6694977 % S4 -21660205 % S6 -9845554 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | e0cd22d32d38 | screen_failed | S2 -5501117 % S4 -17797730 % S6 -8089977 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | cd73c65189a9 | screen_failed | S2 -6662578 % S4 -21555400 % S6 -9797909 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 58e25e7cb349 | screen_failed | S2 -6633996 % S4 -21462927 % S6 -9755876 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 37cee2616cab | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | c646a42be061 | screen_failed | S2 -665470 % S4 -2152990 % S6 -978632 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 7381fb137667 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | d496dc53b9f2 | screen_failed |  | - | - | - | sim_failed |
| 31 | 2 | uct-092 | new_topology | 9eec8419132a | screen_failed | S2 -1097701 % S4 -3551385 % S6 -1695879 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | b2e6685ab104 | screen_failed | S2 -4307911 % S4 -13937359 % S6 -6335176 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | fb00752ed793 | screen_failed | S2 -2423091 % S4 -7839413 % S6 -3563370 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 8718efd0a0c1 | screen_failed | S2 -5742235 % S4 -18577818 % S6 -8444463 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | cc5de19562f1 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | c299fa5a5c37 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 4e997e2e158e | screen_failed | S2 -5981556 % S4 -19352091 % S6 -8796405 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 81f9cea3f651 | screen_failed | S2 -19 % S4 -61 % S6 -93 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 40543fe0a46e | screen_failed | S2 -1872 % S4 -6058 % S6 -2754 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 8066c39c633e | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 61654dd978f0 | screen_failed | S2 -188 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | ac7e8805f560 | screen_failed | S2 -1 % S4 -5 % S6 -20 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 220d8e82685e | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 12bda3f8527e | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 90ccfdad2f80 | screen_failed | S2 -148 % S4 -591 % S6 -229 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | b33184026720 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | c302277df2cb | screen_failed | S2 -210 % S4 -681 % S6 -488 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 52d4ef55977f | screen_failed | S2 -190 % S4 -611 % S6 -281 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 8d81f4db17ca | screen_failed | S2 -174 % S4 -564 % S6 -256 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | eb9ded9525d9 | screen_failed | S2 -15151 % S4 -49017 % S6 -22672 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | fb835cbf3e36 | screen_failed | S2 -10679 % S4 -34551 % S6 -15268 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 58c9b048cc4d | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 3ef1607210dd | screen_failed | S2 -5964374 % S4 -19296505 % S6 -8771138 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 3505f63e0ee4 | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 7a4f7a2a93e5 | screen_failed | S2 -239 % S4 -777 % S6 -734 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | c9c09550b5a4 | screen_failed | S2 -2593447 % S4 -8390565 % S6 -3950087 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 8ac6a0ab6a7f | screen_failed | S2 -220 % S4 -727 % S6 -328 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 2cd77c79bbad | screen_failed | S2 -191 % S4 -620 % S6 -299 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | f9eeb70590bc | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 3e67c4b43475 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 7fef20431ed0 | screen_failed | S2 -5034 % S4 -16286 % S6 -7403 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | ea48dbf4a0c8 | screen_failed | S2 -6425993 % S4 -20789979 % S6 -9450006 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 4a33ad423807 | screen_failed | S2 -62981 % S4 -202424 % S6 -95073 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 32d5f26171c2 | screen_failed | S2 -2230889 % S4 -7217551 % S6 -3399327 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 6b6b00f99666 | screen_failed | S2 -5120487 % S4 -16566281 % S6 -7755043 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | dd61913f3e96 | screen_failed | S2 -168 % S4 -565 % S6 -263 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | a2f487cffd23 | screen_failed | S2 -2832 % S4 -8112 % S6 -4409 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | e5e36fa69dea | screen_failed | S2 -773 % S4 -2501 % S6 -1899 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 147b169ec4fe | screen_failed |  | - | - | - | sim_failed |
| 44 | 2 | uct-131 | new_topology | 8d39bae371e6 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | ffc91516024f | screen_failed | S2 -191 % S4 -622 % S6 -282 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 825c86a7c5ba | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 8d5c9c20711f | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 389034de420f | screen_failed | S2 -2050 % S4 -6622 % S6 -3272 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 615a8697ce90 | screen_failed | S2 -46 % S4 -134 % S6 -64 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 1ce1cda0bd56 | screen_failed | S2 -2690110 % S4 -8703300 % S6 -4096848 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 444cd5a409b1 | screen_failed | S2 -239 % S4 -758 % S6 -391 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 940d37c02cb9 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 3cce6808ee28 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 323ba22febf0 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 103427f5139f | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 6019d62911db | screen_failed | S2 -130683 % S4 -423102 % S6 -192424 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | a7820365bb20 | screen_failed | S2 -206366 % S4 -667654 % S6 -303479 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | dd3e356c70a9 | screen_failed | S2 -3806 % S4 -10791 % S6 -6113 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 332854932311 | screen_failed | S2 -8778 % S4 -27620 % S6 -13328 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 160c7395b084 | screen_failed | S2 -192 % S4 -622 % S6 -286 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | a07bbae4b850 | screen_failed | S2 -3176 % S4 -10276 % S6 -4689 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | da1260c6c16b | screen_failed | S2 -223 % S4 -723 % S6 -331 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | ab28477b1a5b | screen_failed | S2 -6013 % S4 -19456 % S6 -8843 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 7c7e7d1f0001 | screen_failed | S2 -158 % S4 -545 % S6 -233 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 4a3908750f1c | screen_failed | S2 -178 % S4 -589 % S6 -273 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | cf3e97060c91 | screen_failed | S2 -208 % S4 -672 % S6 -389 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 851e578cf0ee | screen_failed | S2 -3033 % S4 -9814 % S6 -4589 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | e17fdc8d9086 | screen_failed | S2 -461339 % S4 -1492561 % S6 -678438 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 1901ef5f523a | screen_failed | S2 -278 % S4 -901 % S6 -1192 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | b7845e11016a | screen_failed |  | - | - | - | sim_failed |
| 53 | 2 | uct-158 | new_topology | 741591e43f22 | screen_failed | S2 -4865 % S4 -15740 % S6 -7154 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 6d2c643826d2 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 85023b9df2dd | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 288e05eb2732 | screen_failed | S2 -762 % S4 -2476 % S6 -1165 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 5ffce93f96f5 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 0d50f454fd7c | screen_failed | S2 -318641 % S4 -1030896 % S6 -488019 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 8c5ea6d6b331 | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 1cb80aca2ff6 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 3cf5c67b2b27 | screen_failed | S2 -6565376 % S4 -21240923 % S6 -9654965 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 0b0580b289d0 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 3d8d56733b50 | screen_failed | S2 -630 % S4 -2037 % S6 -930 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 3fee299aee22 | screen_failed |  | - | - | - | sim_failed |
| 57 | 2 | uct-170 | new_topology | e0c74b53aec5 | screen_failed | S2 -1871 % S4 -6052 % S6 -2757 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | db9df6e07f1d | screen_failed | S2 -1932 % S4 -6250 % S6 -2841 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 62701e9b3118 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 62ca8daa16a7 | screen_failed | S2 -192 % S4 -621 % S6 -283 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 1d15abff3933 | screen_failed | S2 -192 % S4 -622 % S6 -300 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 886c4486b50a | screen_failed |  | - | - | - | sim_failed |
| 59 | 2 | uct-176 | new_topology | f939c4d75d0d | screen_failed |  | - | - | - | sim_failed |
| 59 | 3 | uct-177 | new_topology | d34bb9e8981c | screen_failed | S2 -6511153 % S4 -21065496 % S6 -9575225 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | fdc5e2d52ae1 | screen_failed | S2 -5992235 % S4 -19386642 % S6 -8812112 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 5b10ec658602 | screen_failed | S2 -193 % S4 -623 % S6 -283 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 19fbe41a6f98 | screen_failed | S2 -6632491 % S4 -21458095 % S6 -9753662 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | a08e54a70a91 | screen_failed | S2 -208 % S4 -672 % S6 -343 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 1636143f5f38 | screen_failed | S2 -11493 % S4 -37182 % S6 -17292 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 27ace22b2a03 | screen_failed | S2 -244 % S4 -785 % S6 -759 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 8e7c3db6590e | screen_failed | S2 -263819 % S4 -853532 % S6 -387984 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | fe8b0fd9b916 | screen_failed | S2 -5344202 % S4 -17290065 % S6 -7859121 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 2c61b1975507 | screen_failed | S2 -3072636 % S4 -9940881 % S6 -4677594 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | e4decb2e4655 | screen_failed | S2 -196 % S4 -634 % S6 -289 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 193fb1f63268 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | bfbc8fb02eda | screen_failed | S2 -4406 % S4 -14254 % S6 -6479 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 0c5650375ed8 | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 607e0e0527b2 | screen_failed | S2 -3388 % S4 -10966 % S6 -5250 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 3c2e4ae62aa3 | screen_failed | S2 -4459516 % S4 -14427846 % S6 -6755371 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 6e14c50ee7ef | screen_failed | S2 -3 % S4 -9 % S6 -56 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | aa7f91e4b793 | screen_failed | S2 -2465 % S4 -7983 % S6 -3746 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 6c4bef8fb2b7 | screen_failed | S2 -188 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 99d855ed0654 | screen_failed | S2 -14 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | f2468e570a4c | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | fe5f4e427c6e | screen_failed | S2 -4473684 % S4 -14473685 % S6 -6578954 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | eae030e4f358 | screen_failed | S2 -673 % S4 -2178 % S6 -990 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 27b7086d5e81 | screen_failed | S2 -191 % S4 -617 % S6 -299 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 224a981c4264 | screen_failed | S2 -314 % S4 -1023 % S6 -464 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | c3eed503b80d | screen_failed | S2 -1115 % S4 -3603 % S6 -1622 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 2bd9b316568c | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | e28a1c456971 | screen_failed | S2 -188 % S4 -609 % S6 -277 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 786096f98d5b | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 14f25aacf238 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 564729727c6f | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | c1e5e8f05024 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 09388179c217 | screen_failed | S2 -449 % S4 -1453 % S6 -678 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 5b401ed68f96 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 98a81c02f71d | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 08dc81819b84 | screen_failed | S2 -3210676 % S4 -10387481 % S6 -4888120 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | ecfad2d6a09a | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 112054b7b693 | screen_failed | S2 -6671604 % S4 -21584602 % S6 -9811183 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 1a4fb6b0e142 | screen_failed | S2 3 % S4 8 % S6 4 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | aff9e488cd2f | screen_failed | S2 -1663 % S4 -5391 % S6 -2450 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 9169bfd809fe | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 45a84d5172d9 | screen_failed | S2 -3078 % S4 -9950 % S6 -4544 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 76418a7506fd | screen_failed | S2 -3078900 % S4 -9961141 % S6 -4743195 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 26413ce78610 | screen_failed | S2 -51 % S4 -162 % S6 -482 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 5f13174259ac | screen_failed | S2 -200 % S4 -647 % S6 -294 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 6f497d217c5e | screen_failed | S2 -248 % S4 -792 % S6 -366 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 12735a6d1734 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | daa4c1472719 | screen_failed |  | - | - | - | sim_failed |
| 75 | 3 | uct-225 | new_topology | 2153a9713d08 | screen_failed | S2 -139636 % S4 -451772 % S6 -211462 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | ae33a9134d46 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | d970bc7d4b00 | screen_failed | S2 -326646 % S4 -1056794 % S6 -480377 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | 0618480ba997 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 1faec1c44a51 | screen_failed | S2 -55 % S4 -179 % S6 -508 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | fcab496f07ff | screen_failed | S2 -1726 % S4 -5611 % S6 -2538 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | ff8792dd2aaa | screen_failed | S2 -185443 % S4 -600525 % S6 -275028 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 44ef7d8a114c | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | eb812c5ff1da | screen_failed | S2 -597 % S4 -1939 % S6 -881 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | 5a398ff3fc5e | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | e5690932590f | screen_failed | S2 -15 % S4 -49 % S6 -22 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | 352f17119028 | screen_failed | S2 -6528244 % S4 -21120790 % S6 -9600359 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | 977ba6e3d373 | screen_failed | S2 -66 % S4 -197 % S6 -482 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | 95ba081edc27 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | d1ad3c082f7b | screen_failed | S2 -1607 % S4 -5219 % S6 -2523 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | 1ce3002cb9ae | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | 2417f0723f2c | screen_failed | S2 -3410 % S4 -11018 % S6 -5544 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | 5fc830b70ba8 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | beacc76cceec | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | 3092d7b7823b | screen_failed | S4 -9900 % S6 -4498 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 3d41ec68d888 | screen_failed | S2 -4888478 % S4 -15815665 % S6 -7188939 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | fc30e9d688e3 | screen_failed | S2 -1 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | 01df1557e11a | screen_failed | S2 -5833934 % S4 -18874494 % S6 -8612735 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | 784ec5515943 | screen_failed | S2 -182 % S4 -596 % S6 -273 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | cfd6093cbfc6 | screen_failed | S2 -189 % S4 -613 % S6 -279 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

2 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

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
| wall time | 3276 s |
| model calls | 83 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18649 s |
| simulation wall time | 3273 s |
| screening simulations | 2991 |
| screening wall time | 3098 s |
| value sizing wall time | 0 s |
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
