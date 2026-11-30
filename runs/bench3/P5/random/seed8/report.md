# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/random/seed8`. Stop reason: **sim_budget**. Selected design: **c0044** (random-171).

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
| 1 | 1 | random-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -140446 % S4 -936306 % S6 -308981 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 28f010b64735 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | c9654044ecba | screen_failed | S2 -117864 % S4 -785759 % S6 -267028 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | cc1cb042405f | screen_failed | S2 -2 % S4 -12 % S6 -18 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | a8bf84bd355a | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 9002e77b3583 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 7e2e26488c7e | screen_failed | S2 -133026 % S4 -886839 % S6 -292657 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 25b79cbdd44c | screen_failed | S2 -1037 % S4 -6913 % S6 -2294 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 5f872fa62620 | screen_failed | S2 -103128 % S4 -687505 % S6 -233685 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 0970af61af98 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 2f89cd032a7f | screen_failed | S2 -9 % S4 -61 % S6 -22 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | f819f753dbeb | screen_failed | S2 -64314 % S4 -428760 % S6 -141491 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | b629feea77fb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | a3ea786f7945 | screen_failed | S2 -147234 % S4 -981562 % S6 -323915 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 917108a9c55d | screen_failed | S2 -1152 % S4 -7683 % S6 -2535 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | bbe118870cdb | screen_failed | S2 -92 % S4 -600 % S6 -227 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 6dff8a79d373 | screen_failed | S2 -188 % S4 -1252 % S6 -413 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 9fe0f275ea1a | screen_failed | S2 -303 % S4 -2023 % S6 -699 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 2fc56906f813 | screen_failed | S2 -454 % S4 -3025 % S6 -998 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 7d119ca6880d | screen_failed | S2 -71023 % S4 -473489 % S6 -161729 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | 912b3c9da3cf | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 135577695bce | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 30876a351ebd | screen_failed | S2 -24772 % S4 -165146 % S6 -67906 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | fc71f1d3254f | screen_failed | S2 -82935 % S4 -552900 % S6 -191161 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | ad7430308f9f | screen_failed | S2 -39 % S4 -257 % S6 -90 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | cd715bca093c | screen_failed | S2 -180 % S4 -1140 % S6 -403 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 6bb65df38fe9 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 59124296b8a8 | screen_failed | S2 -87850 % S4 -585673 % S6 -202456 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 8933623631fb | screen_failed | S4 -28 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | e5877e2d74b2 | screen_failed | S2 -116925 % S4 -779500 % S6 -264903 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 4d8a91b2ab76 | screen_failed | S2 -145529 % S4 -970191 % S6 -320163 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 1bdfd06773c7 | screen_failed | S2 -92439 % S4 -616260 % S6 -218781 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 201c699e080c | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 7cde8305c662 | screen_failed | S2 -21 % S4 -138 % S6 -46 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 8363dd9e0cf1 | screen_failed | S2 -402 % S4 -2678 % S6 -3127 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 8587e17dd2f1 | screen_failed | S2 -32 % S4 -212 % S6 -72 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 35dee9655d04 | screen_failed | S2 -15025 % S4 -100154 % S6 -33068 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 6e6e45780c0d | screen_failed | S2 -89571 % S4 -597138 % S6 -206423 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | b257c4376828 | screen_failed |  | - | - | - | sim_failed |
| 14 | 1 | random-040 | new_topology | b1a3ade170ad | screen_failed | S2 -145820 % S4 -972133 % S6 -320804 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | c9cc01add02d | screen_failed | S2 -144 % S4 -878 % S6 -377 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 92683c02a19c | screen_failed | S2 -23036 % S4 -153575 % S6 -52316 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | bb7cb84cc330 | screen_failed | S2 -2 % S4 -12 % S6 -4 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 19eb37731bff | screen_failed | S2 -116305 % S4 -775369 % S6 -263502 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 9b9ec6885267 | screen_failed | S2 -475 % S4 -3163 % S6 -1044 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 081c228adae1 | screen_failed | S2 -2317 % S4 -15447 % S6 -5098 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 313f1ec5e593 | screen_failed | S2 -3 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 2b997ea62f73 | screen_failed | S2 -118494 % S4 -789962 % S6 -260688 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 4396eaaa67f7 | screen_failed | S2 -294 % S4 -1957 % S6 -657 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | c997e0cf5e8b | screen_failed | S2 -147719 % S4 -984792 % S6 -324981 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 5f9ec34576f4 | screen_failed | S2 -38203 % S4 -254686 % S6 -101027 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | b1f20f22dc1e | screen_failed | S4 -389172 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 6a7f3e195c41 | screen_failed | S2 -135717 % S4 -904778 % S6 -298861 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 838e3425666d | screen_failed | S2 -71843 % S4 -478952 % S6 -163585 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | e289e5032ded | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 9aa8298a2a5c | screen_failed | S2 -117923 % S4 -786154 % S6 -267158 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | e7a250110adb | screen_failed | S2 -141166 % S4 -941087 % S6 -310563 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | a2c084fae32f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | cf63c863873d | screen_failed | S2 -8604 % S4 -57358 % S6 -18944 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 4b86093af6d5 | screen_failed | S2 -145932 % S4 -972880 % S6 -321050 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | bb7c5ecd0b52 | screen_failed | S2 -130256 % S4 -868377 % S6 -286564 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 41fbcec7d7e6 | screen_failed | S2 -1657 % S4 -11047 % S6 -3646 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 9c68623cd8f2 | screen_failed | S2 -2299 % S4 -15324 % S6 -5058 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | f9742fcca87d | screen_failed | S2 -546 % S4 -3643 % S6 -1238 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 2576ea5c8280 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 5ce711192fe7 | screen_failed | S2 -56 % S4 -375 % S6 -124 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 5f0066a4ebb9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 8dbb2402b3a7 | screen_failed | S2 -65446 % S4 -436305 % S6 -160900 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 482b5a65acff | screen_failed | S2 -59 % S4 -395 % S6 -142 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 5303ec78607d | screen_failed | S2 -5 % S4 -31 % S6 -6 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 46e8a5d3227d | screen_failed | S2 -97049 % S4 -646991 % S6 -213507 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | c81995ad2ee4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | e9ecfe7e6b07 | screen_failed | S2 -3366 % S4 -22443 % S6 -7660 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 5435d180ec84 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 82e685fb8e51 | screen_failed | S2 -159 % S4 -1057 % S6 -353 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 4f39d575739e | screen_failed | S2 -89281 % S4 -595228 % S6 -205752 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | f7464fb40877 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 4f76d0e3f8b2 | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 605e4d173270 | screen_failed | S2 -26341 % S4 -175893 % S6 -57967 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 79b4f2f6495e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | dc31152c181f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | d9be3eb49931 | screen_failed | S2 -246 % S4 -1639 % S6 -541 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 17bc475170e1 | screen_failed | S2 -5 % S4 -34 % S6 -12 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 253f44973433 | screen_failed | S2 -78043 % S4 -520285 % S6 -179918 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 479d67a04eaa | screen_failed | S2 -26789 % S4 -178589 % S6 -73083 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | e40f1b0c5121 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 6196c5ba47f6 | screen_failed | S2 -39008 % S4 -260055 % S6 -103067 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 7637cb8c171e | screen_failed | S2 -7 % S4 -34 % S6 -12 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 7d1ba26b06c3 | screen_failed | S2 -144 % S4 -967 % S6 -332 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | a6a3b6102c76 | screen_failed | S2 -293 % S4 -1948 % S6 -643 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 5f30d26d929d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 53d3fea47137 | screen_failed | S2 -146512 % S4 -976746 % S6 -322326 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 547b86880503 | screen_failed | S2 -63 % S4 -423 % S6 -140 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 97763f53f17e | screen_failed | S2 -150 % S4 -884 % S6 -328 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 3218cc7d97b8 | screen_failed | S2 -137094 % S4 -913962 % S6 -301607 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 371967e32311 | screen_failed | S2 -4 % S4 -30 % S6 -16 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | d6a57663742e | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 2123f4dfb142 | screen_failed | S2 -131885 % S4 -879234 % S6 -290147 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | e26be37b71f3 | screen_failed | S2 -74839 % S4 -498929 % S6 -172539 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | ceba757698dc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | c1cae011fa10 | screen_failed | S2 -119085 % S4 -793902 % S6 -269791 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 505b1387dd81 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 0ee7f090370a | screen_failed | S2 -6 % S4 -36 % S6 -12 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 8abce634fe58 | screen_failed | S2 -9831 % S4 -65537 % S6 -37406 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | fda683bca9bc | screen_failed | S2 -5 % S4 -30 % S6 -11 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 58344a4d72ee | screen_failed | S2 -148351 % S4 -989009 % S6 -326373 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 177a7b0af5d2 | screen_failed | S2 -140653 % S4 -937686 % S6 -309436 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 33fa03c801ad | screen_failed | S2 -63026 % S4 -420173 % S6 -144971 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 1a5bdd7b7fa7 | screen_failed |  | - | - | - | sim_failed |
| 37 | 2 | random-110 | new_topology | 108b48a3a86e | screen_failed | S2 -62868 % S4 -419123 % S6 -143210 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 8dbce2067f14 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 3f06d9029117 | screen_failed | S2 -717 % S4 -4783 % S6 -1579 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | a28c51423069 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 1c67ac34eaaf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 9904a944c476 | screen_failed | S2 -117769 % S4 -785126 % S6 -266806 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 26036ba51de7 | screen_failed | S2 -92435 % S4 -616231 % S6 -218780 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 237ca7425c6f | screen_failed | S2 -309 % S4 -1863 % S6 -680 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | cfdd928a5aa1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 67c29672cb4d | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | fad497d2a3b3 | screen_failed | S2 -1064 % S4 -7096 % S6 -2342 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 1c852ed98a37 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | ead9f5b407e1 | screen_failed | S2 -140369 % S4 -935769 % S6 -308811 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | b13b9f194bd0 | screen_failed | S2 -136610 % S4 -910731 % S6 -300541 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 1fd58de5ff1c | screen_failed | S2 -129 % S4 -768 % S6 -349 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | a275392aa6e3 | screen_failed | S2 -84 % S4 -551 % S6 -185 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 377ac6733753 | screen_failed | S2 -508 % S4 -3384 % S6 -1182 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 71409fead7c2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | a69e55ab2ab3 | screen_failed | S2 -38081 % S4 -253871 % S6 -100716 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 643dff1dde0f | screen_failed | S2 -145200 % S4 -967998 % S6 -319439 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 75ef79917cc2 | screen_failed | S2 -9313 % S4 -62087 % S6 -20489 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | e1f2377fa278 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | b4a2f2245a97 | screen_failed | S2 -141733 % S4 -944888 % S6 -311813 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 06b1d879cbd6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | ff44cfd54c43 | screen_failed | S2 -145299 % S4 -968661 % S6 -319659 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | d20d401aedf0 | screen_failed | S2 -123608 % S4 -824054 % S6 -271944 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | f70906a6096d | screen_failed | S2 -86826 % S4 -578837 % S6 -200107 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 9814acba41a0 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | e1c839433f30 | screen_failed | S2 -147783 % S4 -985223 % S6 -325124 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | e949c0cc474d | screen_failed | S2 -65501 % S4 -436654 % S6 -161034 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | e98bb23ec60d | screen_failed | S2 -140399 % S4 -935992 % S6 -308877 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 1021a74ea866 | screen_failed | S2 -1779 % S4 -11862 % S6 -3915 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 87c8f6c14a99 | screen_failed | S2 -5 % S4 -33 % S6 -23 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 002179625d5a | screen_failed | S2 -60 % S4 -398 % S6 -131 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | b2b2ccd8205e | screen_failed | S2 -5 % S4 -33 % S6 -12 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 31f6fc9b6f47 | screen_failed | S2 -10 % S4 -64 % S6 -34 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 5dc798736602 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 19f38bf79586 | screen_failed | S2 -143587 % S4 -957248 % S6 -315892 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 7791b4c1274a | screen_failed | S2 -8 % S4 -53 % S6 -18 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 6513a09baef0 | screen_failed | S2 -27187 % S4 -181245 % S6 -78177 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 986416003ee7 | screen_failed | S2 -965 % S4 -6429 % S6 -2223 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | f81130d8aa32 | screen_failed | S2 -117094 % S4 -780624 % S6 -265285 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | b7763a78aba8 | screen_failed | S2 0 % S4 3 % S6 14 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | aa4a232587ef | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 4e2768d40624 | screen_failed | S2 -146616 % S4 -977443 % S6 -322556 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | e89091491c59 | screen_failed | S2 -145909 % S4 -972727 % S6 -321000 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | eacd821cccbf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 35a4a89444c4 | screen_failed | S2 -3788 % S4 -25251 % S6 -8333 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | a4aa39c5568b | screen_failed | S2 -75 % S4 -499 % S6 -161 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | dafb70f99db6 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | b9368f356785 | screen_failed | S2 -20 % S4 -106 % S6 -41 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | a711f3c6f692 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 427127a1fe48 | screen_failed | S2 -138721 % S4 -924789 % S6 -305185 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 854b9d6f496a | screen_failed | S2 -46540 % S4 -310268 % S6 -102388 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 2a430eef3df6 | screen_failed | S2 -26795 % S4 -178632 % S6 -72964 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 01a8ebe405cf | screen_failed | S2 -1461 % S4 -9738 % S6 -3251 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 0d21e3892520 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 5df4cc58c2a2 | screen_failed | S2 -35615 % S4 -237434 % S6 -87796 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | e55ab609957f | screen_failed | S2 -3629 % S4 -24196 % S6 -7984 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 7121eea582ad | screen_failed | S2 -302 % S4 -2013 % S6 -678 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 4885fc3fef8c | screen_failed | S2 -73545 % S4 -490303 % S6 -161813 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | e17ae9186f7d | evaluated | S2 67 % S4 94 % S6 114 % | c0001 | 0/6 | 9.87 | underpower / ripple |
| 58 | 1 | random-172 | new_topology | 4de63793d92d | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | c90b7156a654 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 4ad24fa86daa | screen_failed | S2 -50010 % S4 -333345 % S6 -122541 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 1ef944991c15 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | d90ed35e7098 | screen_failed | S2 -143206 % S4 -954704 % S6 -315052 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 10806cae3a49 | screen_failed | S2 -5 % S4 -36 % S6 -38 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 873cb37c948c | screen_failed | S2 -67952 % S4 -453025 % S6 -154756 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 90edb6e4e85b | screen_failed | S2 -1862 % S4 -12412 % S6 -4096 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | adee3b667edf | screen_failed | S2 -137183 % S4 -914555 % S6 -301803 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 80d7881ff5ad | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | a36b753e4cbd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 5cd64e0318d0 | screen_failed | S2 -16 % S4 -107 % S6 -36 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 91a18687e880 | screen_failed | S2 -6 % S4 -37 % S6 -14 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 7eb3b07a7ce6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | f09d4124ebbe | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | bda811de39b4 | screen_failed | S2 -43 % S4 -285 % S6 -94 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 3eeac43eed1e | screen_failed | S2 -27 % S4 -178 % S6 -59 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 8a0cd4e05e15 | screen_failed | S2 -8 % S4 -51 % S6 -17 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 7263c96d52ac | screen_failed | S2 -371 % S4 -2471 % S6 -828 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | b7a322ae1505 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 9536bc441372 | screen_failed | S2 -88252 % S4 -588345 % S6 -203388 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | cad16e77269a | screen_failed | S2 -89106 % S4 -594041 % S6 -196207 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 078fcdfcc3c7 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | bb9db132f7e0 | screen_failed | S2 -71498 % S4 -476651 % S6 -162806 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | bc9e7783daca | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | f2d64cb68d71 | screen_failed | S2 -533 % S4 -3555 % S6 -1216 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 8ba881eca8ed | screen_failed | S2 -146456 % S4 -976375 % S6 -322204 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | efa329afad8d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | cbb21bcc74cb | screen_failed | S2 -1 % S4 -7 % S6 -9 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 4511d5af5a78 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 7cd0fca27872 | screen_failed | S2 -123426 % S4 -822841 % S6 -271540 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | babd3508dbe8 | screen_failed | S2 -27235 % S4 -181567 % S6 -73822 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 8fd29165df03 | screen_failed | S2 -145234 % S4 -968225 % S6 -319514 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | a57f862aedce | screen_failed | S2 -126466 % S4 -843162 % S6 -279152 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | db59bcfbf9c9 | screen_failed | S2 -89662 % S4 -597748 % S6 -206629 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 820df6d6f9fb | screen_failed | S2 -97180 % S4 -647816 % S6 -214727 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 53e7605f34c3 | screen_failed | S2 -118737 % S4 -791576 % S6 -261225 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | db5d55c45654 | screen_failed | S2 -85 % S4 -569 % S6 -188 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | f2edad841c79 | screen_failed | S2 -48070 % S4 -320466 % S6 -118526 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 730aaa51644e | screen_failed | S2 -106678 % S4 -711189 % S6 -242268 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | f4ed35b45387 | screen_failed | S2 -11 % S4 -75 % S6 -25 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 9b5fa7d3936f | screen_failed | S2 -24039 % S4 -160262 % S6 -65852 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 2d72176478d6 | screen_failed | S2 -263 % S4 -1494 % S6 -615 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | a2cf37589ae9 | screen_failed | S2 -144146 % S4 -960971 % S6 -317120 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 4e7539246a9c | screen_failed | S2 -2 % S4 -9 % S6 -17 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 9d9c3851d11f | screen_failed | S2 -928 % S4 -6187 % S6 -2042 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | a5f284a7544a | screen_failed | S2 -10 % S4 -66 % S6 -23 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 117b92b41eb7 | screen_failed | S2 -65446 % S4 -436308 % S6 -160901 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | cb10253fd386 | screen_failed | S2 -10 % S4 -65 % S6 -21 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | cb8642c4050d | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 541faa2e2560 | screen_failed |  | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | d37f8924160d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 30ce45df6644 | screen_failed | S2 -6 % S4 -41 % S6 -13 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 7bc5e6346844 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | db98d70a23d4 | screen_failed | S2 -138049 % S4 -920324 % S6 -303707 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-171 | 48 | 9.87 | 9.87 | c0040 | 0/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0044**: random-171 (origin size, topology e17ae9186f7d)

```
D1 D 0 pzp DZ33
D2 D pzp out DZ33
S1 S pzp pzn ctrl=G1
D3 D 0 out DSCH
R1 R out pzn 1.29e+03
L1 L pzn out 1e-05
G1 SYNC ton=0.001s phase=0.25 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.06 | 2.77 | 2.83e+03 | 0.00747 | 7.68 | 24.8 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 0.96 | 2.73 | 2.78e+03 | 0.00757 | 14.5 | 27.1 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.25 | 2.86 | 2.92e+03 | 0.0066 | 1.52 | 84.2 | **FAIL** | ok | **FAIL** | ok | ok |
| S4 | 0.864 | 2.41 | 2.47e+03 | 0.0085 | 1.68 | 4.24 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.08 | 2.78 | 2.84e+03 | 0.00932 | 5.49 | 20.2 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.08 | 2.83 | 2.85e+03 | 0.00772 | 7.51 | 18.9 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.971 | 2.71 | 2.77e+03 | 0.00815 | 4.47 | 8 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.07 | 2.76 | 2.81e+03 | 0.00605 | 11.7 | 36.5 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 1.17 | 2.78 | 2.94e+03 | 0.00649 | 0.321 | 109 | **FAIL** | ok | **FAIL** | ok | ok |
| H4 | 1.02 | 2.85 | 2.85e+03 | 0.00754 | 11.7 | 27.7 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0044: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.06 | >= 1.8 | -0.41 |
| search | S1 | ripple | 2.83 | <= 0.02 | -140.38 |
| search | S2 | vout_min | 0.96 | >= 1.8 | -0.47 |
| search | S2 | ripple | 2.78 | <= 0.02 | -137.78 |
| search | S3 | vout_min | 1.25 | >= 1.8 | -0.30 |
| search | S3 | ripple | 2.92 | <= 0.02 | -145.14 |
| search | S4 | vout_min | 0.864 | >= 1.8 | -0.52 |
| search | S4 | ripple | 2.47 | <= 0.02 | -122.70 |
| search | S5 | vout_min | 1.08 | >= 1.8 | -0.40 |
| search | S5 | ripple | 2.84 | <= 0.02 | -140.91 |
| search | S6 | vout_min | 1.08 | >= 1.8 | -0.40 |
| search | S6 | ripple | 2.85 | <= 0.02 | -141.31 |
| heldout | H1 | vout_min | 0.971 | >= 1.8 | -0.46 |
| heldout | H1 | ripple | 2.77 | <= 0.02 | -137.50 |
| heldout | H2 | vout_min | 1.07 | >= 1.8 | -0.41 |
| heldout | H2 | ripple | 2.81 | <= 0.02 | -139.67 |
| heldout | H3 | vout_min | 1.17 | >= 1.8 | -0.35 |
| heldout | H3 | ripple | 2.94 | <= 0.02 | -146.17 |
| heldout | H4 | vout_min | 1.02 | >= 1.8 | -0.44 |
| heldout | H4 | ripple | 2.85 | <= 0.02 | -141.59 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2042 s |
| model calls | 76 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3174 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 12888 s |
| simulation wall time | 2040 s |
| screening simulations | 2706 |
| screening wall time | 1600 s |
| value sizing wall time | 274 s |
| designs proposed / invalid / duplicate | 226 / 0 / 0 |
| structures / passed the screen | 226 / 1 |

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
