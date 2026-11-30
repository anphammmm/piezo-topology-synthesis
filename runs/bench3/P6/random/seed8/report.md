# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/random/seed8`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 2.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 2.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 60 | 47 | 1e+03 | 27 |
| S2 | search | heavy load | 60 | 60 | 47 | 470 | 27 |
| S3 | search | strong excitation, light load | 120 | 60 | 47 | 4.7e+03 | 27 |
| S4 | search | weak excitation | 40 | 60 | 47 | 2.2e+03 | 27 |
| S5 | search | low frequency | 45 | 45 | 47 | 1e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 60 | 56.4 | 1e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 50 | 60 | 47 | 1.5e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 70 | 40 | 680 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 60 | 47 | 1e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 60 | 47 | 680 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | random-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -440064 % S4 -2059873 % S6 -936306 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 28f010b64735 | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | c9654044ecba | screen_failed | S2 -391544 % S4 -1832759 % S6 -849599 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | cc1cb042405f | screen_failed | S2 -6 % S4 -24 % S6 -40 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | a8bf84bd355a | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 9002e77b3583 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 7e2e26488c7e | screen_failed | S2 -416212 % S4 -1948225 % S6 -885557 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 25b79cbdd44c | screen_failed | S2 -3249 % S4 -15207 % S6 -6940 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 5f872fa62620 | screen_failed | S2 -342317 % S4 -1602308 % S6 -742896 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 0970af61af98 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 2f89cd032a7f | screen_failed | S2 -21 % S4 -97 % S6 -47 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | f819f753dbeb | screen_failed | S2 -201515 % S4 -943262 % S6 -428756 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | b629feea77fb | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | a3ea786f7945 | screen_failed | S2 -461334 % S4 -2159437 % S6 -981562 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 917108a9c55d | screen_failed | S2 -3607 % S4 -16885 % S6 -7675 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | bbe118870cdb | screen_failed | S2 -245 % S4 -1150 % S6 -590 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 6dff8a79d373 | screen_failed | S2 -585 % S4 -2738 % S6 -1244 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 9fe0f275ea1a | screen_failed | S2 -903 % S4 -4228 % S6 -1976 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 2fc56906f813 | screen_failed | S2 -855 % S4 -4002 % S6 -1819 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 7d119ca6880d | screen_failed | S2 -279284 % S4 -1307284 % S6 -605536 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | 912b3c9da3cf | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 135577695bce | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 30876a351ebd | screen_failed | S2 -162301 % S4 -759709 % S6 -375623 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | fc71f1d3254f | screen_failed | S2 -301234 % S4 -1410030 % S6 -659392 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | ad7430308f9f | screen_failed | S2 -125 % S4 -579 % S6 -276 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | cd715bca093c | screen_failed | S2 -568 % S4 -2597 % S6 -1228 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 6bb65df38fe9 | screen_failed | S2 -10 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 59124296b8a8 | screen_failed | S2 -319319 % S4 -1494683 % S6 -698890 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 8933623631fb | screen_failed | S2 -10 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | e5877e2d74b2 | screen_failed | S2 -388409 % S4 -1818087 % S6 -842802 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 4d8a91b2ab76 | screen_failed | S2 -455990 % S4 -2134420 % S6 -970191 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 1bdfd06773c7 | screen_failed | S2 -332874 % S4 -1558134 % S6 -741431 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 201c699e080c | screen_failed | S2 -10 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 7cde8305c662 | screen_failed | S2 -54 % S4 -252 % S6 -115 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 8363dd9e0cf1 | screen_failed | S2 -642 % S4 -3005 % S6 -6619 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 8587e17dd2f1 | screen_failed | S2 -78 % S4 -366 % S6 -170 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 35dee9655d04 | screen_failed | S2 -47055 % S4 -220242 % S6 -100145 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 6e6e45780c0d | screen_failed | S2 -325703 % S4 -1524567 % S6 -712855 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | b257c4376828 | screen_failed |  | - | - | - | sim_failed |
| 14 | 1 | random-040 | new_topology | b1a3ade170ad | screen_failed | S2 -456902 % S4 -2138692 % S6 -972133 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | c9cc01add02d | screen_failed | S2 -434 % S4 -2025 % S6 -1101 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 92683c02a19c | screen_failed | S2 -75803 % S4 -354821 % S6 -164793 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | bb7cb84cc330 | screen_failed | S2 -6 % S4 -24 % S6 -12 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 19eb37731bff | screen_failed | S2 -386277 % S4 -1808107 % S6 -838183 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 9b9ec6885267 | screen_failed | S2 -939 % S4 -4394 % S6 -1998 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 081c228adae1 | screen_failed | S2 -5890 % S4 -27566 % S6 -12532 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 313f1ec5e593 | screen_failed | S2 -7 % S4 -37 % S6 -16 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 2b997ea62f73 | screen_failed | S2 -371282 % S4 -1737917 % S6 -789962 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 4396eaaa67f7 | screen_failed | S2 -786 % S4 -3664 % S6 -1696 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | c997e0cf5e8b | screen_failed | S2 -462852 % S4 -2166542 % S6 -984792 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 5f9ec34576f4 | screen_failed | S2 -195190 % S4 -913654 % S6 -452954 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | b1f20f22dc1e | screen_failed | S4 -1060343 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 6a7f3e195c41 | screen_failed | S2 -425633 % S4 -1992325 % S6 -908136 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 838e3425666d | screen_failed | S2 -282458 % S4 -1322145 % S6 -612400 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | e289e5032ded | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 9aa8298a2a5c | screen_failed | S2 -391725 % S4 -1833606 % S6 -849984 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | e7a250110adb | screen_failed | S2 -442320 % S4 -2070400 % S6 -941101 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | a2c084fae32f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | cf63c863873d | screen_failed | S2 -26773 % S4 -125319 % S6 -57015 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 4b86093af6d5 | screen_failed | S2 -457253 % S4 -2140335 % S6 -972879 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | bb7c5ecd0b52 | screen_failed | S2 -408137 % S4 -1910426 % S6 -868376 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 41fbcec7d7e6 | screen_failed | S2 -5189 % S4 -24287 % S6 -11039 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 9c68623cd8f2 | screen_failed | S2 -6969 % S4 -32620 % S6 -14829 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | f9742fcca87d | screen_failed | S2 -1489 % S4 -6971 % S6 -3231 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 2576ea5c8280 | screen_failed | S2 -1 % S4 -5 % S6 -32 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 5ce711192fe7 | screen_failed | S2 -176 % S4 -824 % S6 -376 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 5f0066a4ebb9 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 8dbb2402b3a7 | screen_failed | S2 -269128 % S4 -1259747 % S6 -609202 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 482b5a65acff | screen_failed | S2 -191 % S4 -899 % S6 -432 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 5303ec78607d | screen_failed | S2 -10 % S4 -49 % S6 -20 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 46e8a5d3227d | screen_failed | S2 -304086 % S4 -1423381 % S6 -646991 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | c81995ad2ee4 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | e9ecfe7e6b07 | screen_failed | S2 -10569 % S4 -49469 % S6 -23015 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 5435d180ec84 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 82e685fb8e51 | screen_failed | S2 -416 % S4 -1946 % S6 -895 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 4f39d575739e | screen_failed | S2 -324647 % S4 -1519656 % S6 -710540 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | f7464fb40877 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 4f76d0e3f8b2 | screen_failed | S2 -11 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 605e4d173270 | screen_failed | S2 -82588 % S4 -387041 % S6 -175770 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 79b4f2f6495e | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | dc31152c181f | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | d9be3eb49931 | screen_failed | S2 -465 % S4 -2175 % S6 -989 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 17bc475170e1 | screen_failed | S2 -12 % S4 -57 % S6 -26 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 253f44973433 | screen_failed | S2 -283099 % S4 -1325146 % S6 -619807 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 479d67a04eaa | screen_failed | S2 -170160 % S4 -796495 % S6 -393951 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | e40f1b0c5121 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 6196c5ba47f6 | screen_failed | S2 -199119 % S4 -932048 % S6 -462006 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 7637cb8c171e | screen_failed | S2 -12 % S4 -53 % S6 -23 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 7d1ba26b06c3 | screen_failed | S2 -277 % S4 -1298 % S6 -619 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | a6a3b6102c76 | screen_failed | S2 -913 % S4 -4270 % S6 -1942 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 5f30d26d929d | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 53d3fea47137 | screen_failed | S2 -459071 % S4 -2148841 % S6 -976746 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 547b86880503 | screen_failed | S2 -121 % S4 -568 % S6 -258 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 97763f53f17e | screen_failed | S2 -365 % S4 -1451 % S6 -775 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 3218cc7d97b8 | screen_failed | S2 -429560 % S4 -2010709 % S6 -913958 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 371967e32311 | screen_failed | S2 -10 % S4 -47 % S6 -39 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | d6a57663742e | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 2123f4dfb142 | screen_failed | S2 -413240 % S4 -1934314 % S6 -879234 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | e26be37b71f3 | screen_failed | S2 -271348 % S4 -1270138 % S6 -594093 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | ceba757698dc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | c1cae011fa10 | screen_failed | S2 -395631 % S4 -1851888 % S6 -858447 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 505b1387dd81 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 0ee7f090370a | screen_failed | S2 -14 % S4 -61 % S6 -29 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 8abce634fe58 | screen_failed | S2 -113473 % S4 -531134 % S6 -286012 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | fda683bca9bc | screen_failed | S2 -11 % S4 -49 % S6 -24 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 58344a4d72ee | screen_failed | S2 -464834 % S4 -2175818 % S6 -989008 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 177a7b0af5d2 | screen_failed | S2 -440712 % S4 -2062908 % S6 -937686 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 33fa03c801ad | screen_failed | S2 -224521 % S4 -1050948 % S6 -491466 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 1a5bdd7b7fa7 | screen_failed |  | - | - | - | sim_failed |
| 37 | 2 | random-110 | new_topology | 108b48a3a86e | screen_failed | S2 -246708 % S4 -1154805 % S6 -535048 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 8dbce2067f14 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 3f06d9029117 | screen_failed | S2 -2244 % S4 -10505 % S6 -4778 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | a28c51423069 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 1c67ac34eaaf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 9904a944c476 | screen_failed | S2 -391071 % S4 -1830537 % S6 -848568 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 26036ba51de7 | screen_failed | S2 -332871 % S4 -1558118 % S6 -741439 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 237ca7425c6f | screen_failed | S2 -667 % S4 -2816 % S6 -1428 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | cfdd928a5aa1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 67c29672cb4d | screen_failed | S2 -10 % S4 -49 % S6 -53 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | fad497d2a3b3 | screen_failed | S2 -2905 % S4 -13598 % S6 -6181 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 1c852ed98a37 | screen_failed | S2 -2 % S4 -11 % S6 -6 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | ead9f5b407e1 | screen_failed | S2 -439819 % S4 -2058693 % S6 -935786 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | b13b9f194bd0 | screen_failed | S2 -428044 % S4 -2003608 % S6 -910731 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 1fd58de5ff1c | screen_failed | S2 -364 % S4 -1701 % S6 -900 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | a275392aa6e3 | screen_failed | S2 -216 % S4 -1001 % S6 -462 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 377ac6733753 | screen_failed | S2 -1726 % S4 -8081 % S6 -3813 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 71409fead7c2 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | a69e55ab2ab3 | screen_failed | S2 -194592 % S4 -910857 % S6 -451589 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 643dff1dde0f | screen_failed | S2 -454959 % S4 -2129596 % S6 -967998 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 75ef79917cc2 | screen_failed | S2 -29178 % S4 -136576 % S6 -62080 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | e1f2377fa278 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | b4a2f2245a97 | screen_failed | S2 -444097 % S4 -2078753 % S6 -944888 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 06b1d879cbd6 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | ff44cfd54c43 | screen_failed | S2 -455271 % S4 -2131055 % S6 -968665 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | d20d401aedf0 | screen_failed | S2 -387305 % S4 -1812917 % S6 -824069 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | f70906a6096d | screen_failed | S2 -315586 % S4 -1477212 % S6 -690745 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 9814acba41a0 | screen_failed | S2 -9 % S4 -43 % S6 -20 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | e1c839433f30 | screen_failed | S2 -463055 % S4 -2167490 % S6 -985223 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | e949c0cc474d | screen_failed | S2 -269274 % S4 -1260414 % S6 -609541 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | e98bb23ec60d | screen_failed | S2 -439916 % S4 -2059182 % S6 -935992 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 1021a74ea866 | screen_failed | S2 -5575 % S4 -26095 % S6 -11862 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 87c8f6c14a99 | screen_failed | S2 -11 % S4 -54 % S6 -52 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 002179625d5a | screen_failed | S2 -114 % S4 -533 % S6 -242 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | b2b2ccd8205e | screen_failed | S2 -11 % S4 -53 % S6 -28 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 31f6fc9b6f47 | screen_failed | S2 -20 % S4 -95 % S6 -72 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 5dc798736602 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 19f38bf79586 | screen_failed | S2 -449907 % S4 -2105945 % S6 -957249 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 7791b4c1274a | screen_failed | S2 -17 % S4 -78 % S6 -35 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 6513a09baef0 | screen_failed | S2 -167810 % S4 -785492 % S6 -399294 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 986416003ee7 | screen_failed | S2 -2105 % S4 -9844 % S6 -4603 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | f81130d8aa32 | screen_failed | S2 -388977 % S4 -1820745 % S6 -844035 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | b7763a78aba8 | screen_failed | S2 1 % S4 4 % S6 30 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | aa4a232587ef | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 4e2768d40624 | screen_failed | S2 -459398 % S4 -2150375 % S6 -977443 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | e89091491c59 | screen_failed | S2 -457182 % S4 -2140000 % S6 -972728 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | eacd821cccbf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 35a4a89444c4 | screen_failed | S2 -7122 % S4 -33340 % S6 -15154 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | a4aa39c5568b | screen_failed | S2 -186 % S4 -878 % S6 -390 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | dafb70f99db6 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | b9368f356785 | screen_failed | S2 -53 % S4 -209 % S6 -106 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | a711f3c6f692 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 427127a1fe48 | screen_failed | S2 -434656 % S4 -2034536 % S6 -924801 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 854b9d6f496a | screen_failed | S2 -145823 % S4 -682578 % S6 -310263 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 2a430eef3df6 | screen_failed | S2 -167858 % S4 -785709 % S6 -388685 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 01a8ebe405cf | screen_failed | S2 -3633 % S4 -17006 % S6 -7872 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 0d21e3892520 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 5df4cc58c2a2 | screen_failed | S2 -163472 % S4 -765188 % S6 -368155 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | e55ab609957f | screen_failed | S2 -11297 % S4 -52879 % S6 -24035 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 7121eea582ad | screen_failed | S2 -618 % S4 -2892 % S6 -1358 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 4885fc3fef8c | screen_failed | S2 -230441 % S4 -1078659 % S6 -490328 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | e17ae9186f7d | evaluated | S2 154 % S4 167 % S6 235 % | c0001 | 0/6 | 7.13 | underpower / ripple |
| 58 | 1 | random-172 | new_topology | 4de63793d92d | screen_failed | S2 -2 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | c90b7156a654 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 4ad24fa86daa | screen_failed | S2 -226895 % S4 -1062005 % S6 -509914 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 1ef944991c15 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | d90ed35e7098 | screen_failed | S2 -448525 % S4 -2099476 % S6 -954308 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 10806cae3a49 | screen_failed | S2 -11 % S4 -53 % S6 -80 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 873cb37c948c | screen_failed | S2 -267006 % S4 -1249821 % S6 -578972 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 90edb6e4e85b | screen_failed | S2 -4715 % S4 -22100 % S6 -10046 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | adee3b667edf | screen_failed | S2 -429841 % S4 -2012022 % S6 -914555 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 80d7881ff5ad | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | a36b753e4cbd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 5cd64e0318d0 | screen_failed | S2 -32 % S4 -151 % S6 -70 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 91a18687e880 | screen_failed | S2 -15 % S4 -64 % S6 -32 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 7eb3b07a7ce6 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | f09d4124ebbe | screen_failed | S2 -2 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | bda811de39b4 | screen_failed | S2 -108 % S4 -505 % S6 -231 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 3eeac43eed1e | screen_failed | S2 -80 % S4 -374 % S6 -170 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 8a0cd4e05e15 | screen_failed | S2 -24 % S4 -113 % S6 -51 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 7263c96d52ac | screen_failed | S2 -1162 % S4 -5435 % S6 -2501 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | b7a322ae1505 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 9536bc441372 | screen_failed | S2 -320852 % S4 -1501863 % S6 -702252 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | cad16e77269a | screen_failed | S2 -279950 % S4 -1310404 % S6 -599675 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 078fcdfcc3c7 | screen_failed | S2 -10 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | bb9db132f7e0 | screen_failed | S2 -281210 % S4 -1316300 % S6 -609703 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | bc9e7783daca | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | f2d64cb68d71 | screen_failed | S2 -1720 % S4 -8052 % S6 -3753 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 8ba881eca8ed | screen_failed | S2 -458896 % S4 -2148024 % S6 -976375 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | efa329afad8d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | cbb21bcc74cb | screen_failed | S2 -3 % S4 -15 % S6 -24 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 4511d5af5a78 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 7cd0fca27872 | screen_failed | S2 -386734 % S4 -1810246 % S6 -822844 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | babd3508dbe8 | screen_failed | S2 -168712 % S4 -789714 % S6 -390618 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 8fd29165df03 | screen_failed | S2 -455066 % S4 -2130094 % S6 -968225 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | a57f862aedce | screen_failed | S2 -398196 % S4 -1863965 % S6 -853988 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | db59bcfbf9c9 | screen_failed | S2 -326059 % S4 -1526232 % S6 -713623 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 820df6d6f9fb | screen_failed | S2 -308130 % S4 -1442304 % S6 -670647 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 53e7605f34c3 | screen_failed | S2 -372042 % S4 -1741464 % S6 -791584 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | db5d55c45654 | screen_failed | S2 -218 % S4 -1019 % S6 -464 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | f2edad841c79 | screen_failed | S2 -224106 % S4 -1049005 % S6 -504304 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 730aaa51644e | screen_failed | S2 -356769 % S4 -1669985 % S6 -777413 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | f4ed35b45387 | screen_failed | S2 -24 % S4 -115 % S6 -52 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 9b5fa7d3936f | screen_failed | S2 -156761 % S4 -733775 % S6 -362822 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 2d72176478d6 | screen_failed | S2 -666 % S4 -2827 % S6 -1454 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | a2cf37589ae9 | screen_failed | S2 -451656 % S4 -2114136 % S6 -960971 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 4e7539246a9c | screen_failed | S2 -4 % S4 -15 % S6 -36 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 9d9c3851d11f | screen_failed | S2 -2817 % S4 -13185 % S6 -5993 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | a5f284a7544a | screen_failed | S2 -20 % S4 -93 % S6 -45 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 117b92b41eb7 | screen_failed | S2 -269128 % S4 -1259749 % S6 -609203 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | cb10253fd386 | screen_failed | S2 -27 % S4 -126 % S6 -57 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | cb8642c4050d | screen_failed | S2 -10 % S4 -45 % S6 -23 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 541faa2e2560 | screen_failed |  | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | d37f8924160d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 30ce45df6644 | screen_failed | S2 -13 % S4 -61 % S6 -28 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 7bc5e6346844 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | db98d70a23d4 | screen_failed | S2 -432552 % S4 -2024713 % S6 -920324 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-171 | 48 | 7.13 | 7.13 | c0003 | 0/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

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
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 12 % |
| S2 | 6 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 12 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.0338 | <= 0.02 | -0.69 |
| search | S2 | startup | 0.474 | <= 0.4 | -0.18 |
| search | S2 | settled | 0.0236 | <= 0.02 | -0.18 |
| search | S3 | vout_max | 6.3 | <= 3.6 | -0.75 |
| search | S3 | ripple | 0.0714 | <= 0.05 | -0.43 |
| search | S3 | settled | 0.0901 | <= 0.02 | -3.50 |
| search | S4 | vout_min | 1.92 | >= 2.5 | -0.23 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0261 | <= 0.02 | -0.31 |
| search | S5 | ripple | 0.0585 | <= 0.05 | -0.17 |
| search | S5 | startup | 0.499 | <= 0.4 | -0.25 |
| search | S5 | settled | 0.0617 | <= 0.02 | -2.08 |
| search | S6 | vout_min | 2.41 | >= 2.5 | -0.03 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 2.4 | >= 2.5 | -0.04 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.031 | <= 0.02 | -0.55 |
| heldout | H2 | settled | 0.0351 | <= 0.02 | -0.76 |
| heldout | H3 | vout_max | 7.28 | <= 3.6 | -1.02 |
| heldout | H3 | ripple | 0.0821 | <= 0.05 | -0.64 |
| heldout | H3 | settled | 0.107 | <= 0.02 | -4.34 |
| heldout | H4 | vout_min | 2.29 | >= 2.5 | -0.08 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0242 | <= 0.02 | -0.21 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2628 s |
| model calls | 76 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3170 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17636 s |
| simulation wall time | 2626 s |
| screening simulations | 2706 |
| screening wall time | 2137 s |
| value sizing wall time | 299 s |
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
