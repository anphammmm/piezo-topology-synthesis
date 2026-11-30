# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/random/seed8`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -936305 % S4 -4400634 % S6 -2059872 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 28f010b64735 | screen_failed | S2 -13 % S4 -60 % S6 -29 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | c9654044ecba | screen_failed | S2 -889793 % S4 -4182027 % S6 -1976968 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | cc1cb042405f | screen_failed | S2 -10 % S4 -40 % S6 -55 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | a8bf84bd355a | screen_failed | S2 -94986 % S4 -446432 % S6 -215855 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 9002e77b3583 | screen_failed | S2 -16 % S4 -77 % S6 -36 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 7e2e26488c7e | screen_failed | S2 -886837 % S4 -4168134 % S6 -1951041 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 25b79cbdd44c | screen_failed | S2 -200558 % S4 -942622 % S6 -429802 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 5f872fa62620 | screen_failed | S2 -777284 % S4 -3653213 % S6 -1727145 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 0970af61af98 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 2f89cd032a7f | screen_failed | S2 -49 % S4 -229 % S6 -118 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | f819f753dbeb | screen_failed | S2 -428750 % S4 -2015125 % S6 -943252 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | b629feea77fb | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | a3ea786f7945 | screen_failed | S2 -981564 % S4 -4613350 % S6 -2159440 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 917108a9c55d | screen_failed | S2 -156135 % S4 -733833 % S6 -342031 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | bbe118870cdb | screen_failed | S2 -605 % S4 -2845 % S6 -1449 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 6dff8a79d373 | screen_failed | S2 -1236 % S4 -5807 % S6 -2718 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 9fe0f275ea1a | screen_failed | S2 -2711 % S4 -12743 % S6 -6041 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 2fc56906f813 | screen_failed | S2 -3008 % S4 -14137 % S6 -6617 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 7d119ca6880d | screen_failed | S2 -738619 % S4 -3471511 % S6 -1637447 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | 912b3c9da3cf | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 135577695bce | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 30876a351ebd | screen_failed | S2 -584702 % S4 -2748102 % S6 -1321139 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | fc71f1d3254f | screen_failed | S2 -747134 % S4 -3511530 % S6 -1664997 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | ad7430308f9f | screen_failed | S2 -272 % S4 -1267 % S6 -608 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | cd715bca093c | screen_failed | S2 -1281 % S4 -5889 % S6 -2836 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 6bb65df38fe9 | screen_failed | S2 -12 % S4 -58 % S6 -63 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 59124296b8a8 | screen_failed | S2 -792517 % S4 -3724829 % S6 -1766000 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 8933623631fb | screen_failed | S2 -12 % S4 -55 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | e5877e2d74b2 | screen_failed | S2 -882631 % S4 -4148368 % S6 -1961054 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 4d8a91b2ab76 | screen_failed | S2 -970191 % S4 -4559897 % S6 -2134420 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 1bdfd06773c7 | screen_failed | S2 -820510 % S4 -3856399 % S6 -1844277 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 201c699e080c | screen_failed | S2 -13 % S4 -61 % S6 -29 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 7cde8305c662 | screen_failed | S2 -122 % S4 -572 % S6 -267 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 8363dd9e0cf1 | screen_failed | S2 -1074 % S4 -5046 % S6 -20780 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 8587e17dd2f1 | screen_failed | S2 -203 % S4 -955 % S6 -452 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 35dee9655d04 | screen_failed | S2 -100132 % S4 -470609 % S6 -220330 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 6e6e45780c0d | screen_failed | S2 -808598 % S4 -3800413 % S6 -1801816 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | b257c4376828 | screen_failed |  | - | - | - | sim_failed |
| 14 | 1 | random-040 | new_topology | b1a3ade170ad | screen_failed | S2 -972133 % S4 -4569024 % S6 -2138692 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | c9cc01add02d | screen_failed | S2 -750 % S4 -3523 % S6 -1938 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 92683c02a19c | screen_failed | S2 -170579 % S4 -801722 % S6 -379421 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | bb7cb84cc330 | screen_failed | S2 -10 % S4 -41 % S6 -35 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 19eb37731bff | screen_failed | S2 -877921 % S4 -4126230 % S6 -1950598 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 9b9ec6885267 | screen_failed | S2 -3146 % S4 -14782 % S6 -6921 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 081c228adae1 | screen_failed | S2 -15430 % S4 -72517 % S6 -33901 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 313f1ec5e593 | screen_failed | S2 -8 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 2b997ea62f73 | screen_failed | S2 -789962 % S4 -3712824 % S6 -1737917 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 4396eaaa67f7 | screen_failed | S2 -2048 % S4 -9407 % S6 -4528 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | c997e0cf5e8b | screen_failed | S2 -984792 % S4 -4628523 % S6 -2166542 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 5f9ec34576f4 | screen_failed | S2 -623931 % S4 -2932474 % S6 -1416704 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | b1f20f22dc1e | screen_failed |  | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 6a7f3e195c41 | screen_failed | S2 -914184 % S4 -4296666 % S6 -2018111 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 838e3425666d | screen_failed | S2 -746946 % S4 -3510646 % S6 -1655882 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | e289e5032ded | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 9aa8298a2a5c | screen_failed | S2 -890178 % S4 -4183837 % S6 -1977808 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | e7a250110adb | screen_failed | S2 -941097 % S4 -4423119 % S6 -2070409 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | a2c084fae32f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | cf63c863873d | screen_failed | S2 -185519 % S4 -871940 % S6 -398873 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 4b86093af6d5 | screen_failed | S2 -972879 % S4 -4572533 % S6 -2140334 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | bb7c5ecd0b52 | screen_failed | S2 -868374 % S4 -4081359 % S6 -1910424 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 41fbcec7d7e6 | screen_failed | S2 -11031 % S4 -51844 % S6 -24268 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 9c68623cd8f2 | screen_failed | S2 -15308 % S4 -71946 % S6 -33678 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | f9742fcca87d | screen_failed | S2 -83769 % S4 -393972 % S6 -190345 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 2576ea5c8280 | screen_failed | S2 -1 % S4 -5 % S6 -39 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 5ce711192fe7 | screen_failed | S2 -374 % S4 -1760 % S6 -825 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 5f0066a4ebb9 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 8dbb2402b3a7 | screen_failed | S2 -742144 % S4 -3488079 % S6 -1675587 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 482b5a65acff | screen_failed | S2 -201879 % S4 -948828 % S6 -432589 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 5303ec78607d | screen_failed | S2 -12 % S4 -58 % S6 -21 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 46e8a5d3227d | screen_failed | S2 -646991 % S4 -3040860 % S6 -1423381 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | c81995ad2ee4 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | e9ecfe7e6b07 | screen_failed | S2 -24452 % S4 -114926 % S6 -54441 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 5435d180ec84 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 82e685fb8e51 | screen_failed | S2 -1114 % S4 -5234 % S6 -2462 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 4f39d575739e | screen_failed | S2 -805967 % S4 -3788073 % S6 -1795952 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | f7464fb40877 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 4f76d0e3f8b2 | screen_failed | S2 -204019 % S4 -958890 % S6 -437114 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 605e4d173270 | screen_failed | S2 -175967 % S4 -827580 % S6 -387216 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 79b4f2f6495e | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | dc31152c181f | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | d9be3eb49931 | screen_failed |  | - | - | - | sim_failed |
| 28 | 2 | random-083 | new_topology | 17bc475170e1 | screen_failed | S2 -17 % S4 -80 % S6 -38 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 253f44973433 | screen_failed | S2 -702598 % S4 -3302209 % S6 -1569865 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 479d67a04eaa | screen_failed | S2 -605861 % S4 -2847545 % S6 -1369576 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | e40f1b0c5121 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 6196c5ba47f6 | screen_failed | S2 -637724 % S4 -2997301 % S6 -1447755 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 7637cb8c171e | screen_failed | S2 -19 % S4 -85 % S6 -35 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 7d1ba26b06c3 | screen_failed | S2 -938 % S4 -4470 % S6 -2104 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | a6a3b6102c76 | screen_failed | S2 -1932 % S4 -9075 % S6 -4249 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 5f30d26d929d | screen_failed | S2 -137493 % S4 -646218 % S6 -311807 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 53d3fea47137 | screen_failed | S2 -976746 % S4 -4590704 % S6 -2148841 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 547b86880503 | screen_failed | S2 -406 % S4 -1910 % S6 -895 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 97763f53f17e | screen_failed | S2 -38246 % S4 -179695 % S6 -90413 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 3218cc7d97b8 | screen_failed | S2 -913960 % S4 -4295613 % S6 -2010713 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 371967e32311 | screen_failed | S2 -12 % S4 -58 % S6 -53 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | d6a57663742e | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 2123f4dfb142 | screen_failed | S2 -879234 % S4 -4132399 % S6 -1934314 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | e26be37b71f3 | screen_failed | S2 -671980 % S4 -3158305 % S6 -1497701 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | ceba757698dc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | c1cae011fa10 | screen_failed | S2 -899140 % S4 -4225959 % S6 -1997710 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 505b1387dd81 | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 0ee7f090370a | screen_failed | S2 -19 % S4 -84 % S6 -40 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 8abce634fe58 | screen_failed | S2 -519653 % S4 -2442370 % S6 -1197128 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | fda683bca9bc | screen_failed | S2 -14 % S4 -63 % S6 -31 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 58344a4d72ee | screen_failed | S2 -989009 % S4 -4648342 % S6 -2175820 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 177a7b0af5d2 | screen_failed | S2 -937685 % S4 -4407120 % S6 -2062907 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 33fa03c801ad | screen_failed | S2 -550592 % S4 -2587782 % S6 -1227366 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 1a5bdd7b7fa7 | screen_failed |  | - | - | - | sim_failed |
| 37 | 2 | random-110 | new_topology | 108b48a3a86e | screen_failed | S2 -654709 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 8dbce2067f14 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 3f06d9029117 | screen_failed | S2 -4766 % S4 -22401 % S6 -10488 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | a28c51423069 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 1c67ac34eaaf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 9904a944c476 | screen_failed | S2 -888717 % S4 -4176972 % S6 -1974570 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 26036ba51de7 | screen_failed | S2 -820500 % S4 -3856349 % S6 -1844290 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 237ca7425c6f | screen_failed | S2 -1795 % S4 -8067 % S6 -3980 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | cfdd928a5aa1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 67c29672cb4d | screen_failed | S2 -12 % S4 -58 % S6 -65 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | fad497d2a3b3 | screen_failed | S2 -7079 % S4 -33273 % S6 -15575 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 1c852ed98a37 | screen_failed | S2 -5 % S4 -24 % S6 -13 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | ead9f5b407e1 | screen_failed | S2 -935770 % S4 -4398078 % S6 -2058695 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | b13b9f194bd0 | screen_failed | S2 -910731 % S4 -4280436 % S6 -2003608 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 1fd58de5ff1c | screen_failed | S2 -631 % S4 -2966 % S6 -1674 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | a275392aa6e3 | screen_failed | S2 -533 % S4 -2495 % S6 -1176 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 377ac6733753 | screen_failed | S2 -4026 % S4 -18921 % S6 -9022 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 71409fead7c2 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | a69e55ab2ab3 | screen_failed | S2 -622004 % S4 -2923417 % S6 -1412354 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 643dff1dde0f | screen_failed | S2 -967998 % S4 -4549590 % S6 -2129595 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 75ef79917cc2 | screen_failed | S2 -62071 % S4 -291735 % S6 -136558 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | e1f2377fa278 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | b4a2f2245a97 | screen_failed | S2 -944887 % S4 -4440970 % S6 -2078752 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 06b1d879cbd6 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | ff44cfd54c43 | screen_failed | S2 -968662 % S4 -4552713 % S6 -2131084 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | d20d401aedf0 | screen_failed | S2 -824058 % S4 -3873073 % S6 -1812979 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | f70906a6096d | screen_failed | S2 -783182 % S4 -3680957 % S6 -1745237 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 9814acba41a0 | screen_failed | S2 -1334 % S4 -6269 % S6 -2859 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | e1c839433f30 | screen_failed | S2 -985223 % S4 -4630547 % S6 -2167491 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | e949c0cc474d | screen_failed | S2 -742449 % S4 -3489500 % S6 -1676293 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | e98bb23ec60d | screen_failed | S2 -935991 % S4 -4399159 % S6 -2059181 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 1021a74ea866 | screen_failed | S2 -11861 % S4 -55747 % S6 -26098 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 87c8f6c14a99 | screen_failed | S2 -15 % S4 -75 % S6 -69 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 002179625d5a | screen_failed | S2 -381 % S4 -1792 % S6 -838 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | b2b2ccd8205e | screen_failed | S2 -13 % S4 -63 % S6 -41 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 31f6fc9b6f47 | screen_failed | S2 -49 % S4 -233 % S6 -143 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 5dc798736602 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 19f38bf79586 | screen_failed | S2 -957248 % S4 -4499065 % S6 -2105947 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 7791b4c1274a | screen_failed | S2 -37 % S4 -173 % S6 -81 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 6513a09baef0 | screen_failed | S2 -592846 % S4 -2786376 % S6 -1353997 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 986416003ee7 | screen_failed | S2 -8669 % S4 -40732 % S6 -19314 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | f81130d8aa32 | screen_failed | S2 -883938 % S4 -4154511 % S6 -1963958 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | b7763a78aba8 | screen_failed | S2 -5 % S4 -19 % S6 -11 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | aa4a232587ef | screen_failed | S2 -0 % S4 0 % S6 -1 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 4e2768d40624 | screen_failed | S2 -977443 % S4 -4593983 % S6 -2150375 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | e89091491c59 | screen_failed | S2 -972727 % S4 -4571816 % S6 -2140000 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | eacd821cccbf | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 35a4a89444c4 | screen_failed | S2 -25235 % S4 -118604 % S6 -55516 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | a4aa39c5568b | screen_failed | S2 -483 % S4 -2277 % S6 -1050 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | dafb70f99db6 | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | b9368f356785 | screen_failed | S2 -86 % S4 -355 % S6 -182 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | a711f3c6f692 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 427127a1fe48 | screen_failed | S2 -924787 % S4 -4346465 % S6 -2034531 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 854b9d6f496a | screen_failed | S2 -310256 % S4 -1458205 % S6 -682564 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 2a430eef3df6 | screen_failed | S2 -592922 % S4 -2786730 % S6 -1340812 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 01a8ebe405cf | screen_failed | S2 -9729 % S4 -45728 % S6 -21602 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 0d21e3892520 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 5df4cc58c2a2 | screen_failed | S2 -484998 % S4 -2279490 % S6 -1090492 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | e55ab609957f | screen_failed | S2 -24179 % S4 -113644 % S6 -53194 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 7121eea582ad | screen_failed | S2 -175974 % S4 -827078 % S6 -377436 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 4885fc3fef8c | screen_failed | S2 -490297 % S4 -2304395 % S6 -1078687 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | e17ae9186f7d | screen_failed | S2 -443 % S4 -1580 % S6 -1033 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 4de63793d92d | screen_failed | S2 -8 % S4 -38 % S6 -18 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | c90b7156a654 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 4ad24fa86daa | screen_failed | S2 -676422 % S4 -3179124 % S6 -1519236 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 1ef944991c15 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | d90ed35e7098 | screen_failed | S2 -968089 % S4 -4550019 % S6 -2129796 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 10806cae3a49 | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 873cb37c948c | screen_failed | S2 -720498 % S4 -3386340 % S6 -1597318 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 90edb6e4e85b | screen_failed | S2 -12394 % S4 -58260 % S6 -27312 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | adee3b667edf | screen_failed | S2 -912912 % S4 -4290688 % S6 -2008407 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 80d7881ff5ad | screen_failed | S2 -9177 % S4 -43131 % S6 -19867 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | a36b753e4cbd | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 5cd64e0318d0 | screen_failed | S2 -74 % S4 -349 % S6 -165 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 91a18687e880 | screen_failed | S2 -20 % S4 -88 % S6 -44 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 7eb3b07a7ce6 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | f09d4124ebbe | screen_failed | S2 -5 % S4 -23 % S6 -11 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | bda811de39b4 | screen_failed | S2 -268 % S4 -1260 % S6 -591 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 3eeac43eed1e | screen_failed | S2 -161 % S4 -758 % S6 -355 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 8a0cd4e05e15 | screen_failed | S2 -33 % S4 -156 % S6 -73 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 7263c96d52ac | screen_failed | S2 -4063 % S4 -19094 % S6 -9020 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | b7a322ae1505 | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 9536bc441372 | screen_failed | S2 -794898 % S4 -3736021 % S6 -1771316 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | cad16e77269a | screen_failed | S2 -634700 % S4 -2983091 % S6 -1413292 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 078fcdfcc3c7 | screen_failed | S2 -87894 % S4 -413101 % S6 -188879 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | bb9db132f7e0 | screen_failed | S2 -726258 % S4 -3413412 % S6 -1610074 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | bc9e7783daca | screen_failed | S2 -137474 % S4 -646128 % S6 -311770 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | f2d64cb68d71 | screen_failed | S2 -137650 % S4 -646957 % S6 -312172 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 8ba881eca8ed | screen_failed | S2 -976374 % S4 -4588960 % S6 -2148024 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | efa329afad8d | screen_failed | S2 -52 % S4 -245 % S6 -116 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | cbb21bcc74cb | screen_failed | S2 -5 % S4 -23 % S6 -30 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 4511d5af5a78 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 7cd0fca27872 | screen_failed | S2 -841416 % S4 -3954657 % S6 -1851121 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | babd3508dbe8 | screen_failed | S2 -599041 % S4 -2815492 % S6 -1353821 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 8fd29165df03 | screen_failed | S2 -966825 % S4 -4544077 % S6 -2127015 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | a57f862aedce | screen_failed | S2 -849205 % S4 -3991262 % S6 -1882292 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | db59bcfbf9c9 | screen_failed | S2 -810559 % S4 -3809627 % S6 -1806172 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 820df6d6f9fb | screen_failed | S2 -804220 % S4 -3779819 % S6 -1772823 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 53e7605f34c3 | screen_failed | S2 -880091 % S4 -4136415 % S6 -1936204 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | db5d55c45654 | screen_failed | S2 -553 % S4 -2597 % S6 -1217 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | f2edad841c79 | screen_failed | S2 -671330 % S4 -3155249 % S6 -1508582 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 730aaa51644e | screen_failed | S2 -852713 % S4 -4007750 % S6 -1898739 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | f4ed35b45387 | screen_failed | S2 -43 % S4 -203 % S6 -96 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 9b5fa7d3936f | screen_failed | S2 -561205 % S4 -2637665 % S6 -1268169 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 2d72176478d6 | screen_failed | S2 -1482 % S4 -6721 % S6 -3337 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | a2cf37589ae9 | screen_failed | S2 -954653 % S4 -4486867 % S6 -2100236 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 4e7539246a9c | screen_failed | S2 -8 % S4 -28 % S6 -51 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 9d9c3851d11f | screen_failed | S2 -6171 % S4 -29004 % S6 -13576 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | a5f284a7544a | screen_failed | S2 -97 % S4 -456 % S6 -270 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 117b92b41eb7 | screen_failed | S2 -742145 % S4 -3488081 % S6 -1675588 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | cb10253fd386 | screen_failed | S2 -58 % S4 -272 % S6 -128 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | cb8642c4050d | screen_failed | S2 -11 % S4 -54 % S6 -28 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 541faa2e2560 | screen_failed |  | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | d37f8924160d | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 30ce45df6644 | screen_failed |  | - | - | - | sim_failed |
| 75 | 3 | random-225 | new_topology | 7bc5e6346844 | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | db98d70a23d4 | screen_failed | S2 -898155 % S4 -4221328 % S6 -1975941 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 00d5d878e1fc | screen_failed | S2 -863707 % S4 -4059421 % S6 -1900268 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 5f292169647a | screen_failed | S2 -21 % S4 -100 % S6 -41 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | df87b56565a8 | screen_failed | S2 -21147 % S4 -98913 % S6 -46903 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 07dfa1c6afad | screen_failed | S2 -0 % S4 0 % S6 -1 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 4a291c36f78c | screen_failed | S2 -35 % S4 -170 % S6 -78 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 6468586d3fbb | screen_failed | S2 -976954 % S4 -4591685 % S6 -2149299 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 65563c3e42c9 | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 1ee4e1a534cf | screen_failed | S2 -228885 % S4 -1075761 % S6 -510748 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | 599e24ab7542 | screen_failed | S2 -866307 % S4 -4071644 % S6 -1905876 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | fa50384c903c | screen_failed | S2 -800982 % S4 -3764616 % S6 -1779792 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | a06823ec215f | screen_failed | S2 -20 % S4 -98 % S6 -51 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 0c12041bdd06 | screen_failed | S2 -596705 % S4 -2804512 % S6 -1348195 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 63822f6a33be | screen_failed | S2 -312 % S4 -1463 % S6 -690 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | 131015400898 | screen_failed | S2 -1077 % S4 -5124 % S6 -2410 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | a752cfcac2af | screen_failed | S2 -312539 % S4 -1468930 % S6 -695493 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 9a95927d6b66 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | bc16bdda6dc2 | screen_failed | S2 -109206 % S4 -513269 % S6 -234500 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | c57b985e2b4d | screen_failed | S2 -580183 % S4 -2726862 % S6 -1293317 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 5d05fb8aa179 | screen_failed | S2 -685334 % S4 -3221069 % S6 -1533320 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | 7fe97ebaba16 | screen_failed | S2 -970846 % S4 -4562974 % S6 -2135860 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 503e6459ad11 | screen_failed | S2 -251 % S4 -1176 % S6 -559 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | 690453665c2b | screen_failed | S2 -894183 % S4 -4202590 % S6 -1967204 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 6aac43c47a1c | screen_failed | S2 -671606 % S4 -3156547 % S6 -1509176 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | 2dcad56a33ff | screen_failed |  | - | - | - | sim_failed |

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
| wall time | 3200 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17502 s |
| simulation wall time | 3198 s |
| screening simulations | 2994 |
| screening wall time | 3042 s |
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
