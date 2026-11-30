# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/random/seed8`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -636688 % S4 -936306 % S6 -187261 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 28f010b64735 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | c9654044ecba | screen_failed | S2 -534313 % S4 -785755 % S6 -165414 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | cc1cb042405f | screen_failed | S2 -11 % S4 -14 % S6 -50 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | a8bf84bd355a | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 9002e77b3583 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 7e2e26488c7e | screen_failed | S2 -601962 % S4 -885238 % S6 -177368 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 25b79cbdd44c | screen_failed | S2 -4701 % S4 -6913 % S6 -1429 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 5f872fa62620 | screen_failed | S2 -467486 % S4 -687477 % S6 -144784 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 0970af61af98 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 2f89cd032a7f | screen_failed | S2 -32 % S4 -47 % S6 -14 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | f819f753dbeb | screen_failed | S2 -291557 % S4 -428760 % S6 -85752 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | b629feea77fb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | a3ea786f7945 | screen_failed | S2 -667463 % S4 -981563 % S6 -196313 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 917108a9c55d | screen_failed | S2 -5224 % S4 -7683 % S6 -1537 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | bbe118870cdb | screen_failed | S2 -244 % S4 -392 % S6 -167 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 6dff8a79d373 | screen_failed | S2 -851 % S4 -1252 % S6 -250 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 9fe0f275ea1a | screen_failed | S2 -698 % S4 -1026 % S6 -438 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 2fc56906f813 | screen_failed | S2 -1039 % S4 -1530 % S6 -605 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 7d119ca6880d | screen_failed | S2 -321935 % S4 -473433 % S6 -100573 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | 912b3c9da3cf | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 135577695bce | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 30876a351ebd | screen_failed | S2 -112299 % S4 -165146 % S6 -47409 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | fc71f1d3254f | screen_failed | S2 -375961 % S4 -552884 % S6 -119886 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | ad7430308f9f | screen_failed | S2 -175 % S4 -257 % S6 -57 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | cd715bca093c | screen_failed | S2 -795 % S4 -1150 % S6 -260 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 6bb65df38fe9 | screen_failed | S2 -21 % S4 -31 % S6 -55 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 59124296b8a8 | screen_failed | S2 -398188 % S4 -585571 % S6 -126951 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 8933623631fb | screen_failed | S2 -19 % S4 -28 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | e5877e2d74b2 | screen_failed | S2 -530060 % S4 -779500 % S6 -164097 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 4d8a91b2ab76 | screen_failed | S2 -659730 % S4 -970191 % S6 -194038 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 1bdfd06773c7 | screen_failed | S2 -419045 % S4 -616243 % S6 -139712 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 201c699e080c | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 7cde8305c662 | screen_failed | S2 -57 % S4 -83 % S6 -28 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 8363dd9e0cf1 | screen_failed | S2 -921 % S4 -1354 % S6 -1904 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 8587e17dd2f1 | screen_failed | S2 -109 % S4 -160 % S6 -44 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 35dee9655d04 | screen_failed | S2 -65425 % S4 -96220 % S6 -30678 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 6e6e45780c0d | screen_failed | S2 -406054 % S4 -597138 % S6 -129441 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | b257c4376828 | screen_failed |  | - | - | - | sim_failed |
| 14 | 1 | random-040 | new_topology | b1a3ade170ad | screen_failed | S2 -661050 % S4 -972133 % S6 -194427 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | c9cc01add02d | screen_failed | S2 -339 % S4 -627 % S6 -196 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 92683c02a19c | screen_failed | S2 -104421 % S4 -153562 % S6 -32490 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | bb7cb84cc330 | screen_failed | S2 -10 % S4 -12 % S6 -5 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 19eb37731bff | screen_failed | S2 -527138 % S4 -775203 % S6 -163230 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 9b9ec6885267 | screen_failed | S2 -1088 % S4 -1599 % S6 -633 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 081c228adae1 | screen_failed | S2 -5291 % S4 -7781 % S6 -3089 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 313f1ec5e593 | screen_failed | S2 -14 % S4 -23 % S6 -4 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 2b997ea62f73 | screen_failed | S2 -537174 % S4 -789962 % S6 -157992 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 4396eaaa67f7 | screen_failed | S2 -676 % S4 -1016 % S6 -393 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | c997e0cf5e8b | screen_failed | S2 -669659 % S4 -984792 % S6 -196958 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 5f9ec34576f4 | screen_failed | S2 -173107 % S4 -254570 % S6 -69097 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | b1f20f22dc1e | screen_failed | S4 -389174 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 6a7f3e195c41 | screen_failed | S2 -615249 % S4 -904778 % S6 -181504 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 838e3425666d | screen_failed | S2 -325565 % S4 -478772 % S6 -101723 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | e289e5032ded | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 9aa8298a2a5c | screen_failed | S2 -534585 % S4 -786154 % S6 -165491 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | e7a250110adb | screen_failed | S2 -639945 % S4 -941091 % S6 -188220 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | a2c084fae32f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | cf63c863873d | screen_failed | S2 -38551 % S4 -56726 % S6 -11474 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 4b86093af6d5 | screen_failed | S2 -661558 % S4 -972880 % S6 -194576 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | bb7c5ecd0b52 | screen_failed | S2 -590496 % S4 -868377 % S6 -173675 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 41fbcec7d7e6 | screen_failed | S2 -7512 % S4 -11047 % S6 -2209 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 9c68623cd8f2 | screen_failed | S2 -10004 % S4 -14711 % S6 -3067 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | f9742fcca87d | screen_failed | S2 -1249 % S4 -1836 % S6 -767 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 2576ea5c8280 | screen_failed | S2 -2 % S4 -3 % S6 -50 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 5ce711192fe7 | screen_failed | S2 -255 % S4 -374 % S6 -77 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 5f0066a4ebb9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 8dbb2402b3a7 | screen_failed | S2 -296687 % S4 -436305 % S6 -105325 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 482b5a65acff | screen_failed | S2 -145 % S4 -235 % S6 -83 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 5303ec78607d | screen_failed | S2 -21 % S4 -31 % S6 -7 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 46e8a5d3227d | screen_failed | S2 -439954 % S4 -646991 % S6 -129398 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | c81995ad2ee4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | e9ecfe7e6b07 | screen_failed | S2 -14569 % S4 -21424 % S6 -4759 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 5435d180ec84 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 82e685fb8e51 | screen_failed | S2 -461 % S4 -678 % S6 -216 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 4f39d575739e | screen_failed | S2 -404737 % S4 -595211 % S6 -129015 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | f7464fb40877 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 4f76d0e3f8b2 | screen_failed | S2 -21 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 605e4d173270 | screen_failed | S2 -119592 % S4 -175898 % S6 -35154 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 79b4f2f6495e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | dc31152c181f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | d9be3eb49931 | screen_failed | S2 -567 % S4 -834 % S6 -328 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 17bc475170e1 | screen_failed | S2 -23 % S4 -34 % S6 -7 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 253f44973433 | screen_failed | S2 -353638 % S4 -520060 % S6 -112848 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 479d67a04eaa | screen_failed | S2 -121441 % S4 -178589 % S6 -50888 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | e40f1b0c5121 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 6196c5ba47f6 | screen_failed | S2 -176837 % S4 -260055 % S6 -70461 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 7637cb8c171e | screen_failed | S2 -24 % S4 -34 % S6 -8 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 7d1ba26b06c3 | screen_failed | S2 -342 % S4 -504 % S6 -238 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | a6a3b6102c76 | screen_failed | S2 -1326 % S4 -1949 % S6 -390 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 5f30d26d929d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 53d3fea47137 | screen_failed | S2 -664187 % S4 -976746 % S6 -195349 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 547b86880503 | screen_failed | S2 -154 % S4 -227 % S6 -85 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 97763f53f17e | screen_failed | S2 -352 % S4 -470 % S6 -234 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 3218cc7d97b8 | screen_failed | S2 -621492 % S4 -913958 % S6 -182792 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 371967e32311 | screen_failed | S2 -20 % S4 -30 % S6 -26 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | d6a57663742e | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 2123f4dfb142 | screen_failed | S2 -597879 % S4 -879234 % S6 -175847 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | e26be37b71f3 | screen_failed | S2 -339272 % S4 -498929 % S6 -108227 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | ceba757698dc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | c1cae011fa10 | screen_failed | S2 -539844 % S4 -793888 % S6 -167123 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 505b1387dd81 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 0ee7f090370a | screen_failed | S2 -25 % S4 -37 % S6 -7 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 8abce634fe58 | screen_failed | S2 -44480 % S4 -65410 % S6 -30701 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | fda683bca9bc | screen_failed | S2 -20 % S4 -30 % S6 -8 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 58344a4d72ee | screen_failed | S2 -672526 % S4 -989008 % S6 -197802 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 177a7b0af5d2 | screen_failed | S2 -637627 % S4 -937686 % S6 -187537 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 33fa03c801ad | screen_failed | S2 -285718 % S4 -420173 % S6 -90778 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 1a5bdd7b7fa7 | screen_failed |  | - | - | - | sim_failed |
| 37 | 2 | random-110 | new_topology | 108b48a3a86e | screen_failed | S2 -285004 % S4 -419123 % S6 -89079 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 8dbce2067f14 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 3f06d9029117 | screen_failed | S2 -3252 % S4 -4783 % S6 -960 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | a28c51423069 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 1c67ac34eaaf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 9904a944c476 | screen_failed | S2 -533658 % S4 -784795 % S6 -165211 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 26036ba51de7 | screen_failed | S2 -419037 % S4 -616231 % S6 -139717 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 237ca7425c6f | screen_failed | S2 -711 % S4 -1059 % S6 -383 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | cfdd928a5aa1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 67c29672cb4d | screen_failed | S2 -21 % S4 -31 % S6 -57 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | fad497d2a3b3 | screen_failed | S2 -4054 % S4 -5961 % S6 -1419 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 1c852ed98a37 | screen_failed | S2 -4 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | ead9f5b407e1 | screen_failed | S2 -636324 % S4 -935768 % S6 -187159 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | b13b9f194bd0 | screen_failed | S2 -619297 % S4 -910731 % S6 -182146 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 1fd58de5ff1c | screen_failed | S2 -311 % S4 -570 % S6 -225 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | a275392aa6e3 | screen_failed | S2 -197 % S4 -292 % S6 -113 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 377ac6733753 | screen_failed | S2 -2301 % S4 -3384 % S6 -746 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 71409fead7c2 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | a69e55ab2ab3 | screen_failed | S2 -172625 % S4 -253860 % S6 -68896 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 643dff1dde0f | screen_failed | S2 -658239 % S4 -967998 % S6 -193600 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 75ef79917cc2 | screen_failed | S2 -42219 % S4 -62087 % S6 -12417 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | e1f2377fa278 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | b4a2f2245a97 | screen_failed | S2 -642524 % S4 -944888 % S6 -188978 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 06b1d879cbd6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | ff44cfd54c43 | screen_failed | S2 -658690 % S4 -968661 % S6 -193735 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | d20d401aedf0 | screen_failed | S2 -560357 % S4 -824054 % S6 -164831 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | f70906a6096d | screen_failed | S2 -393606 % S4 -578833 % S6 -125484 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 9814acba41a0 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | e1c839433f30 | screen_failed | S2 -669952 % S4 -985223 % S6 -197045 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | e949c0cc474d | screen_failed | S2 -296906 % S4 -436626 % S6 -105411 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | e98bb23ec60d | screen_failed | S2 -636475 % S4 -935992 % S6 -187198 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 1021a74ea866 | screen_failed | S2 -8066 % S4 -11862 % S6 -2372 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 87c8f6c14a99 | screen_failed | S2 -21 % S4 -32 % S6 -53 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 002179625d5a | screen_failed | S2 -144 % S4 -212 % S6 -79 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | b2b2ccd8205e | screen_failed | S2 -23 % S4 -33 % S6 -9 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 31f6fc9b6f47 | screen_failed | S2 -33 % S4 -48 % S6 -60 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 5dc798736602 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 19f38bf79586 | screen_failed | S2 -650929 % S4 -957248 % S6 -191452 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 7791b4c1274a | screen_failed | S2 -27 % S4 -40 % S6 -11 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 6513a09baef0 | screen_failed | S2 -123132 % S4 -181085 % S6 -55991 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 986416003ee7 | screen_failed | S2 -2198 % S4 -3231 % S6 -1393 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | f81130d8aa32 | screen_failed | S2 -530824 % S4 -780624 % S6 -164334 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | b7763a78aba8 | screen_failed | S2 2 % S4 3 % S6 48 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | aa4a232587ef | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 4e2768d40624 | screen_failed | S2 -664661 % S4 -977443 % S6 -195489 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | e89091491c59 | screen_failed | S2 -661455 % S4 -972727 % S6 -194546 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | eacd821cccbf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 35a4a89444c4 | screen_failed | S2 -8595 % S4 -12640 % S6 -5050 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | a4aa39c5568b | screen_failed | S2 -180 % S4 -260 % S6 -99 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | dafb70f99db6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | b9368f356785 | screen_failed | S2 -88 % S4 -116 % S6 -26 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | a711f3c6f692 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 427127a1fe48 | screen_failed | S2 -628855 % S4 -924786 % S6 -184961 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 854b9d6f496a | screen_failed | S2 -210982 % S4 -310268 % S6 -62054 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 2a430eef3df6 | screen_failed | S2 -121437 % S4 -178584 % S6 -50750 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 01a8ebe405cf | screen_failed | S2 -3322 % S4 -4942 % S6 -1994 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 0d21e3892520 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 5df4cc58c2a2 | screen_failed | S2 -161450 % S4 -237427 % S6 -57585 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | e55ab609957f | screen_failed | S2 -16324 % S4 -24006 % S6 -4839 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 7121eea582ad | screen_failed | S2 -696 % S4 -1050 % S6 -407 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 4885fc3fef8c | screen_failed | S2 -333404 % S4 -490306 % S6 -98092 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | e17ae9186f7d | screen_failed | S2 142 % S4 149 % S6 48 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 4de63793d92d | screen_failed | S2 -5 % S4 -8 % S6 -2 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | c90b7156a654 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 4ad24fa86daa | screen_failed | S2 -221626 % S4 -325913 % S6 -79691 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 1ef944991c15 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | d90ed35e7098 | screen_failed | S2 -658301 % S4 -968090 % S6 -193618 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 10806cae3a49 | screen_failed | S2 -23 % S4 -33 % S6 -101 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 873cb37c948c | screen_failed | S2 -314324 % S4 -462250 % S6 -98202 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 90edb6e4e85b | screen_failed | S2 -4253 % S4 -6244 % S6 -2486 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | adee3b667edf | screen_failed | S2 -620780 % S4 -912912 % S6 -182582 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 80d7881ff5ad | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | a36b753e4cbd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 5cd64e0318d0 | screen_failed | S2 -41 % S4 -60 % S6 -18 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 91a18687e880 | screen_failed | S2 -28 % S4 -39 % S6 -10 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 7eb3b07a7ce6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | f09d4124ebbe | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | bda811de39b4 | screen_failed | S2 -107 % S4 -157 % S6 -59 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 3eeac43eed1e | screen_failed | S2 -121 % S4 -178 % S6 -36 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 8a0cd4e05e15 | screen_failed | S2 -23 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 7263c96d52ac | screen_failed | S2 -2563 % S4 -3769 % S6 -817 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | b7a322ae1505 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 9536bc441372 | screen_failed | S2 -399328 % S4 -587248 % S6 -127304 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | cad16e77269a | screen_failed | S2 -403948 % S4 -594041 % S6 -119166 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 078fcdfcc3c7 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | bb9db132f7e0 | screen_failed | S2 -316744 % S4 -465800 % S6 -98948 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | bc9e7783daca | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | f2d64cb68d71 | screen_failed | S2 -1703 % S4 -2504 % S6 -533 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 8ba881eca8ed | screen_failed | S2 -663935 % S4 -976375 % S6 -195275 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | efa329afad8d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | cbb21bcc74cb | screen_failed | S2 -3 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 4511d5af5a78 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 7cd0fca27872 | screen_failed | S2 -572165 % S4 -841419 % S6 -168291 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | babd3508dbe8 | screen_failed | S2 -119765 % S4 -176126 % S6 -50047 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 8fd29165df03 | screen_failed | S2 -657441 % S4 -966825 % S6 -193365 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | a57f862aedce | screen_failed | S2 -559267 % S4 -822465 % S6 -165848 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | db59bcfbf9c9 | screen_failed | S2 -406975 % S4 -598492 % S6 -129728 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 820df6d6f9fb | screen_failed | S2 -546630 % S4 -803867 % S6 -160796 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 53e7605f34c3 | screen_failed | S2 -598463 % S4 -880093 % S6 -176025 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | db5d55c45654 | screen_failed | S2 -203 % S4 -299 % S6 -116 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | f2edad841c79 | screen_failed | S2 -217917 % S4 -320466 % S6 -77742 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 730aaa51644e | screen_failed | S2 -507566 % S4 -746421 % S6 -157327 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | f4ed35b45387 | screen_failed | S2 -32 % S4 -47 % S6 -12 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 9b5fa7d3936f | screen_failed | S2 -108601 % S4 -159707 % S6 -45793 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 2d72176478d6 | screen_failed | S2 -595 % S4 -868 % S6 -317 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | a2cf37589ae9 | screen_failed | S2 -649164 % S4 -954653 % S6 -190930 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 4e7539246a9c | screen_failed | S2 -10 % S4 -12 % S6 -50 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 9d9c3851d11f | screen_failed | S2 -3857 % S4 -5672 % S6 -1238 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | a5f284a7544a | screen_failed | S2 -55 % S4 -80 % S6 -29 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 117b92b41eb7 | screen_failed | S2 -296689 % S4 -436308 % S6 -105325 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | cb10253fd386 | screen_failed | S2 -51 % S4 -75 % S6 -15 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | cb8642c4050d | screen_failed | S2 -19 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 541faa2e2560 | screen_failed |  | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | d37f8924160d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 30ce45df6644 | screen_failed | S2 -23 % S4 -34 % S6 -8 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 7bc5e6346844 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | db98d70a23d4 | screen_failed | S2 -610745 % S4 -898155 % S6 -179631 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 00d5d878e1fc | screen_failed | S2 -587234 % S4 -863579 % S6 -172728 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 5f292169647a | screen_failed | S2 -26 % S4 -39 % S6 -8 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | df87b56565a8 | screen_failed | S2 -6044 % S4 -8920 % S6 -3624 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 07dfa1c6afad | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 4a291c36f78c | screen_failed | S2 -30 % S4 -44 % S6 -12 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 6468586d3fbb | screen_failed | S2 -664329 % S4 -976955 % S6 -195391 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 65563c3e42c9 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 1ee4e1a534cf | screen_failed | S2 -119107 % S4 -175158 % S6 -38132 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | 599e24ab7542 | screen_failed | S2 -589090 % S4 -866309 % S6 -173262 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | fa50384c903c | screen_failed | S2 -481567 % S4 -708187 % S6 -149130 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | a06823ec215f | screen_failed | S2 -19 % S4 -32 % S6 -7 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 0c12041bdd06 | screen_failed | S2 -114180 % S4 -167911 % S6 -48232 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 63822f6a33be | screen_failed | S2 -84 % S4 -124 % S6 -46 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | 131015400898 | screen_failed | S2 -315 % S4 -470 % S6 -185 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | a752cfcac2af | screen_failed | S2 -124575 % S4 -183229 % S6 -47968 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 9a95927d6b66 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | bc16bdda6dc2 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | c57b985e2b4d | screen_failed | S2 -293989 % S4 -432336 % S6 -93831 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 5d05fb8aa179 | screen_failed | S2 -410107 % S4 -603106 % S6 -127228 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | 7fe97ebaba16 | screen_failed | S2 -660175 % S4 -970846 % S6 -194169 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 503e6459ad11 | screen_failed | S2 -83 % S4 -120 % S6 -46 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | 690453665c2b | screen_failed | S2 -608044 % S4 -894181 % S6 -178846 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 6aac43c47a1c | screen_failed | S2 -218682 % S4 -321592 % S6 -77942 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | 2dcad56a33ff | screen_failed | S2 -145907 % S4 -214571 % S6 -46720 % | - | - | - | underpower |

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
| S1 | 38 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 94 % |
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
| wall time | 2330 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 13583 s |
| simulation wall time | 2328 s |
| screening simulations | 2994 |
| screening wall time | 2180 s |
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
