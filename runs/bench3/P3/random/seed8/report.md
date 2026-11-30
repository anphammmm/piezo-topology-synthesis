# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/random/seed8`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -6366881 % S4 -20598735 % S6 -9363062 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 28f010b64735 | screen_failed | S2 -194 % S4 -628 % S6 -286 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | c9654044ecba | screen_failed | S2 -5343163 % S4 -17286703 % S6 -8091746 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | cc1cb042405f | screen_failed | S2 -60 % S4 -183 % S6 -478 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | a8bf84bd355a | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 9002e77b3583 | screen_failed | S2 -224 % S4 -725 % S6 -330 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 7e2e26488c7e | screen_failed | S2 -6030505 % S4 -19510458 % S6 -8868390 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 25b79cbdd44c | screen_failed | S2 -47008 % S4 -152084 % S6 -69518 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 5f872fa62620 | screen_failed | S2 -4675004 % S4 -15125004 % S6 -7081213 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 0970af61af98 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 2f89cd032a7f | screen_failed | S2 -419 % S4 -1358 % S6 -664 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | f819f753dbeb | screen_failed | S2 -2915570 % S4 -9432726 % S6 -4287603 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | b629feea77fb | screen_failed | S2 -192 % S4 -621 % S6 -283 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | a3ea786f7945 | screen_failed | S2 -6674628 % S4 -21594407 % S6 -9815630 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 917108a9c55d | screen_failed | S2 -52243 % S4 -169022 % S6 -76828 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | bbe118870cdb | screen_failed | S2 -2658 % S4 -8577 % S6 -4296 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 6dff8a79d373 | screen_failed | S2 -8515 % S4 -27550 % S6 -12523 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 9fe0f275ea1a | screen_failed | S2 -13752 % S4 -44506 % S6 -21180 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 2fc56906f813 | screen_failed | S2 -20565 % S4 -66538 % S6 -30231 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 7d119ca6880d | screen_failed | S2 -3219722 % S4 -10416745 % S6 -4900878 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | 912b3c9da3cf | screen_failed | S2 -20 % S4 -65 % S6 -420 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 135577695bce | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 30876a351ebd | screen_failed | S2 -1122990 % S4 -3633202 % S6 -2057762 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | fc71f1d3254f | screen_failed | S2 -3759719 % S4 -12163796 % S6 -5792771 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | ad7430308f9f | screen_failed | S2 -1745 % S4 -5644 % S6 -2704 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | cd715bca093c | screen_failed | S2 -7802 % S4 -25251 % S6 -12265 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 6bb65df38fe9 | screen_failed | S2 -209 % S4 -675 % S6 -716 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 59124296b8a8 | screen_failed | S2 -3982541 % S4 -12884691 % S6 -6135030 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 8933623631fb | screen_failed | S2 -192 % S4 -622 % S6 -283 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | e5877e2d74b2 | screen_failed | S2 -5300606 % S4 -17149018 % S6 -8027381 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 4d8a91b2ab76 | screen_failed | S2 -6597300 % S4 -21344207 % S6 -9701913 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 1bdfd06773c7 | screen_failed | S2 -4190567 % S4 -13557709 % S6 -6629722 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 201c699e080c | screen_failed | S2 -200 % S4 -646 % S6 -294 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 7cde8305c662 | screen_failed | S2 -941 % S4 -3043 % S6 -1383 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 8363dd9e0cf1 | screen_failed | S2 -18233 % S4 -58980 % S6 -95127 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 8587e17dd2f1 | screen_failed | S2 -1438 % S4 -4653 % S6 -2167 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 35dee9655d04 | screen_failed | S2 -680884 % S4 -2202692 % S6 -1001749 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 6e6e45780c0d | screen_failed | S2 -4060540 % S4 -13137043 % S6 -6255227 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | b257c4376828 | screen_failed |  | - | - | - | sim_failed |
| 14 | 1 | random-040 | new_topology | b1a3ade170ad | screen_failed | S2 -6610502 % S4 -21386920 % S6 -9721327 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | c9cc01add02d | screen_failed | S2 -4129 % S4 -12068 % S6 -6947 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 92683c02a19c | screen_failed | S2 -1044309 % S4 -3378648 % S6 -1585331 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | bb7cb84cc330 | screen_failed | S2 -47 % S4 -133 % S6 -83 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 19eb37731bff | screen_failed | S2 -5272512 % S4 -17058128 % S6 -7984920 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 9b9ec6885267 | screen_failed | S2 -21497 % S4 -69541 % S6 -31617 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 081c228adae1 | screen_failed | S2 -105023 % S4 -339770 % S6 -154432 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 313f1ec5e593 | screen_failed | S2 -184 % S4 -611 % S6 -276 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 2b997ea62f73 | screen_failed | S2 -5371745 % S4 -17379174 % S6 -7899625 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 4396eaaa67f7 | screen_failed | S2 -13299 % S4 -43026 % S6 -19880 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | c997e0cf5e8b | screen_failed | S2 -6696586 % S4 -21665424 % S6 -9847920 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 5f9ec34576f4 | screen_failed | S2 -1731863 % S4 -5603086 % S6 -3061464 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | b1f20f22dc1e | screen_failed | S2 -2646299 % S4 -8561545 % S6 -4027856 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 6a7f3e195c41 | screen_failed | S2 -6152492 % S4 -19905120 % S6 -9056384 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 838e3425666d | screen_failed | S2 -3256872 % S4 -10536936 % S6 -4957122 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | e289e5032ded | screen_failed | S2 -1 % S4 -2 % S6 -5 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 9aa8298a2a5c | screen_failed | S2 -5345846 % S4 -17295384 % S6 -8095701 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | e7a250110adb | screen_failed | S2 -6399364 % S4 -20703824 % S6 -9410829 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | a2c084fae32f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | cf63c863873d | screen_failed | S2 -390020 % S4 -1261821 % S6 -574024 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 4b86093af6d5 | screen_failed | S2 -6615582 % S4 -21403354 % S6 -9728797 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | bb7c5ecd0b52 | screen_failed | S2 -5904960 % S4 -19104284 % S6 -8683765 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 41fbcec7d7e6 | screen_failed | S2 -75121 % S4 -243037 % S6 -110471 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 9c68623cd8f2 | screen_failed | S2 -104204 % S4 -337131 % S6 -153258 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | f9742fcca87d | screen_failed | S2 -24773 % S4 -80141 % S6 -37509 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 2576ea5c8280 | screen_failed | S2 -20 % S4 -64 % S6 -438 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 5ce711192fe7 | screen_failed | S2 -2547 % S4 -8241 % S6 -3763 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 5f0066a4ebb9 | screen_failed | S2 -189 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 8dbb2402b3a7 | screen_failed | S2 -2966874 % S4 -9598710 % S6 -4875770 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 482b5a65acff | screen_failed | S2 -2688 % S4 -8695 % S6 -4283 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 5303ec78607d | screen_failed | S2 -209 % S4 -675 % S6 -281 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 46e8a5d3227d | screen_failed | S2 -4399542 % S4 -14233812 % S6 -6469915 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | c81995ad2ee4 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | e9ecfe7e6b07 | screen_failed | S2 -152609 % S4 -493743 % S6 -232124 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 5435d180ec84 | screen_failed | S2 -7 % S4 -22 % S6 -10 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 82e685fb8e51 | screen_failed | S2 -7185 % S4 -23245 % S6 -10704 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 4f39d575739e | screen_failed | S2 -4047694 % S4 -13095172 % S6 -6235338 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | f7464fb40877 | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 4f76d0e3f8b2 | screen_failed | S2 -206 % S4 -666 % S6 -303 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 605e4d173270 | screen_failed | S2 -1197658 % S4 -3874776 % S6 -1761585 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 79b4f2f6495e | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | dc31152c181f | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | d9be3eb49931 | screen_failed | S2 -11148 % S4 -36066 % S6 -16404 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 17bc475170e1 | screen_failed | S2 -227 % S4 -731 % S6 -333 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 253f44973433 | screen_failed | S2 -3537934 % S4 -11446256 % S6 -5452064 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 479d67a04eaa | screen_failed | S2 -1214404 % S4 -3928951 % S6 -2214647 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | e40f1b0c5121 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 6196c5ba47f6 | screen_failed | S2 -1768374 % S4 -5721209 % S6 -3123234 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 7637cb8c171e | screen_failed | S2 -163 % S4 -481 % S6 -152 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 7d1ba26b06c3 | screen_failed | S2 -6577 % S4 -21325 % S6 -10085 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | a6a3b6102c76 | screen_failed | S2 -13239 % S4 -42825 % S6 -19467 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 5f30d26d929d | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 53d3fea47137 | screen_failed | S2 -6641873 % S4 -21488412 % S6 -9767461 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 547b86880503 | screen_failed | S2 -2878 % S4 -9304 % S6 -4233 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 97763f53f17e | screen_failed | S2 -5889 % S4 -18966 % S6 -9135 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 3218cc7d97b8 | screen_failed | S2 -6214940 % S4 -20107158 % S6 -9139617 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 371967e32311 | screen_failed | S2 -193 % S4 -622 % S6 -302 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | d6a57663742e | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 2123f4dfb142 | screen_failed | S2 -5978789 % S4 -19343142 % S6 -8792337 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | e26be37b71f3 | screen_failed | S2 -3392717 % S4 -10976437 % S6 -5228443 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | ceba757698dc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | c1cae011fa10 | screen_failed | S2 -5398542 % S4 -17465868 % S6 -8175480 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 505b1387dd81 | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 0ee7f090370a | screen_failed | S2 -231 % S4 -739 % S6 -338 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 8abce634fe58 | screen_failed | S2 -445642 % S4 -1441781 % S6 -1133485 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | fda683bca9bc | screen_failed | S2 -205 % S4 -662 % S6 -319 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 58344a4d72ee | screen_failed | S2 -6725261 % S4 -21758199 % S6 -9890091 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 177a7b0af5d2 | screen_failed | S2 -6376266 % S4 -20629095 % S6 -9376861 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 33fa03c801ad | screen_failed | S2 -2857177 % S4 -9243808 % S6 -4393069 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 1a5bdd7b7fa7 | screen_failed |  | - | - | - | sim_failed |
| 37 | 2 | random-110 | new_topology | 108b48a3a86e | screen_failed | S2 -2850037 % S4 -9220708 % S6 -4339710 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 8dbce2067f14 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 3f06d9029117 | screen_failed | S2 -32523 % S4 -105222 % S6 -47863 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | a28c51423069 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 1c67ac34eaaf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 9904a944c476 | screen_failed | S2 -5336657 % S4 -17265302 % S6 -8081647 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 26036ba51de7 | screen_failed | S2 -4190374 % S4 -13557092 % S6 -6629702 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 237ca7425c6f | screen_failed | S2 -11471 % S4 -36260 % S6 -16912 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | cfdd928a5aa1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 67c29672cb4d | screen_failed | S2 -209 % S4 -678 % S6 -735 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | fad497d2a3b3 | screen_failed | S2 -48251 % S4 -156107 % S6 -70954 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 1c852ed98a37 | screen_failed | S2 -35 % S4 -114 % S6 -69 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | ead9f5b407e1 | screen_failed | S2 -6363100 % S4 -20586494 % S6 -9357507 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | b13b9f194bd0 | screen_failed | S2 -6192970 % S4 -20036081 % S6 -9107309 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 1fd58de5ff1c | screen_failed | S2 -3599 % S4 -10660 % S6 -6437 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | a275392aa6e3 | screen_failed | S2 -3706 % S4 -11973 % S6 -5476 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 377ac6733753 | screen_failed | S2 -23013 % S4 -74454 % S6 -35806 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 71409fead7c2 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | a69e55ab2ab3 | screen_failed | S2 -1726318 % S4 -5585140 % S6 -3052007 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 643dff1dde0f | screen_failed | S2 -6582389 % S4 -21295964 % S6 -9679984 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 75ef79917cc2 | screen_failed | S2 -422192 % S4 -1365915 % S6 -620873 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | e1f2377fa278 | screen_failed | S2 -190 % S4 -613 % S6 -281 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | b4a2f2245a97 | screen_failed | S2 -6425239 % S4 -20787537 % S6 -9448881 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 06b1d879cbd6 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | ff44cfd54c43 | screen_failed | S2 -6586896 % S4 -21310547 % S6 -9686641 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | d20d401aedf0 | screen_failed | S2 -5603569 % S4 -18129194 % S6 -8240718 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | f70906a6096d | screen_failed | S2 -3936098 % S4 -12734458 % S6 -6063851 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 9814acba41a0 | screen_failed | S2 -191 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | e1c839433f30 | screen_failed | S2 -6699516 % S4 -21674905 % S6 -9852236 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | e949c0cc474d | screen_failed | S2 -2969139 % S4 -9605962 % S6 -4879492 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | e98bb23ec60d | screen_failed | S2 -6364747 % S4 -20591829 % S6 -9359923 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 1021a74ea866 | screen_failed | S2 -80666 % S4 -260980 % S6 -118642 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 87c8f6c14a99 | screen_failed | S2 -235 % S4 -768 % S6 -739 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 002179625d5a | screen_failed | S2 -2707 % S4 -8755 % S6 -3981 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | b2b2ccd8205e | screen_failed | S2 -227 % S4 -733 % S6 -364 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 31f6fc9b6f47 | screen_failed | S2 -432 % S4 -1390 % S6 -1030 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 5dc798736602 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 19f38bf79586 | screen_failed | S2 -6509286 % S4 -21059455 % S6 -9572496 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 7791b4c1274a | screen_failed | S2 -364 % S4 -1176 % S6 -535 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 6513a09baef0 | screen_failed | S2 -1232462 % S4 -3987378 % S6 -2369001 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 986416003ee7 | screen_failed | S2 -43675 % S4 -141268 % S6 -67235 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | f81130d8aa32 | screen_failed | S2 -5308240 % S4 -17173719 % S6 -8038949 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | b7763a78aba8 | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | aa4a232587ef | screen_failed | S2 0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 4e2768d40624 | screen_failed | S2 -6646614 % S4 -21503751 % S6 -9774432 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | e89091491c59 | screen_failed | S2 -6614546 % S4 -21400002 % S6 -9727282 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | eacd821cccbf | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 35a4a89444c4 | screen_failed | S2 -171704 % S4 -555518 % S6 -252508 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | a4aa39c5568b | screen_failed | S2 -3417 % S4 -11067 % S6 -4959 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | dafb70f99db6 | screen_failed | S2 -186 % S4 -603 % S6 -277 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | b9368f356785 | screen_failed | S2 -563 % S4 -1717 % S6 -832 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | a711f3c6f692 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 427127a1fe48 | screen_failed | S2 -6288468 % S4 -20344977 % S6 -9247753 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 854b9d6f496a | screen_failed | S2 -2109822 % S4 -6825893 % S6 -3102679 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 2a430eef3df6 | screen_failed | S2 -1214695 % S4 -3929900 % S6 -2211032 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 01a8ebe405cf | screen_failed | S2 -66219 % S4 -214236 % S6 -98521 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 0d21e3892520 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 5df4cc58c2a2 | screen_failed | S2 -1614550 % S4 -5223519 % S6 -2660500 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | e55ab609957f | screen_failed | S2 -164530 % S4 -532295 % S6 -241952 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 7121eea582ad | screen_failed | S2 -13690 % S4 -44295 % S6 -20575 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 4885fc3fef8c | screen_failed | S2 -3334086 % S4 -10786753 % S6 -4903458 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | e17ae9186f7d | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 4de63793d92d | screen_failed | S2 -55 % S4 -178 % S6 -81 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | c90b7156a654 | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 4ad24fa86daa | screen_failed | S2 -2252785 % S4 -7288423 % S6 -3693612 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 1ef944991c15 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | d90ed35e7098 | screen_failed | S2 -6583010 % S4 -21297974 % S6 -9680898 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 10806cae3a49 | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 873cb37c948c | screen_failed | S2 -3143352 % S4 -10169182 % S6 -4784922 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 90edb6e4e85b | screen_failed | S2 -84517 % S4 -273487 % S6 -124109 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | adee3b667edf | screen_failed | S2 -6207803 % S4 -20084069 % S6 -9129122 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 80d7881ff5ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | a36b753e4cbd | screen_failed | S2 -1 % S4 -3 % S6 -4 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 5cd64e0318d0 | screen_failed | S2 -607 % S4 -1979 % S6 -914 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 91a18687e880 | screen_failed | S2 -233 % S4 -739 % S6 -359 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 7eb3b07a7ce6 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | f09d4124ebbe | screen_failed | S2 -31 % S4 -99 % S6 -47 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | bda811de39b4 | screen_failed | S2 -1934 % S4 -6257 % S6 -2862 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 3eeac43eed1e | screen_failed | S2 -1210 % S4 -3915 % S6 -1780 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 8a0cd4e05e15 | screen_failed | S2 -225 % S4 -727 % S6 -330 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 7263c96d52ac | screen_failed | S2 -25588 % S4 -82764 % S6 -38469 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | b7a322ae1505 | screen_failed | S2 -191 % S4 -618 % S6 -298 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 9536bc441372 | screen_failed | S2 -3993283 % S4 -12919445 % S6 -6151784 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | cad16e77269a | screen_failed | S2 -4039478 % S4 -13068899 % S6 -5945680 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 078fcdfcc3c7 | screen_failed | S2 -190 % S4 -616 % S6 -297 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | bb9db132f7e0 | screen_failed | S2 -3167438 % S4 -10247593 % S6 -4821530 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | bc9e7783daca | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | f2d64cb68d71 | screen_failed | S2 -17030 % S4 -55097 % S6 -25974 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 8ba881eca8ed | screen_failed | S2 -6639348 % S4 -21480244 % S6 -9763747 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | efa329afad8d | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | cbb21bcc74cb | screen_failed | S2 -44 % S4 -143 % S6 -177 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 4511d5af5a78 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 7cd0fca27872 | screen_failed | S2 -5721651 % S4 -18511223 % S6 -8414255 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | babd3508dbe8 | screen_failed | S2 -1197687 % S4 -3874870 % S6 -2179786 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 8fd29165df03 | screen_failed | S2 -6574409 % S4 -21270146 % S6 -9668248 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | a57f862aedce | screen_failed | S2 -5592883 % S4 -18094621 % S6 -8248202 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | db59bcfbf9c9 | screen_failed | S2 -4069748 % S4 -13166833 % S6 -6269276 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 820df6d6f9fb | screen_failed | S2 -5466051 % S4 -17684048 % S6 -8038433 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 53e7605f34c3 | screen_failed | S2 -5984600 % S4 -19361915 % S6 -8800925 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | db5d55c45654 | screen_failed | S2 -3871 % S4 -12526 % S6 -5710 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | f2edad841c79 | screen_failed | S2 -2179169 % S4 -7050253 % S6 -3591707 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 730aaa51644e | screen_failed | S2 -5075856 % S4 -16421887 % S6 -7691345 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | f4ed35b45387 | screen_failed | S2 -410 % S4 -1326 % S6 -610 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 9b5fa7d3936f | screen_failed | S2 -1086009 % S4 -3513558 % S6 -1988464 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 2d72176478d6 | screen_failed | S2 -7203 % S4 -23058 % S6 -11764 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | a2cf37589ae9 | screen_failed | S2 -6491638 % S4 -21002357 % S6 -9546526 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 4e7539246a9c | screen_failed | S2 -41 % S4 -106 % S6 -449 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 9d9c3851d11f | screen_failed | S2 -42076 % S4 -136120 % S6 -61873 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | a5f284a7544a | screen_failed | S2 -896 % S4 -2899 % S6 -1385 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 117b92b41eb7 | screen_failed | S2 -2966892 % S4 -9598768 % S6 -4875795 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | cb10253fd386 | screen_failed | S2 -507 % S4 -1641 % S6 -746 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | cb8642c4050d | screen_failed | S2 -192 % S4 -621 % S6 -317 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 541faa2e2560 | screen_failed |  | - | - | - | sim_failed |
| 75 | 1 | random-223 | new_topology | d37f8924160d | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 30ce45df6644 | screen_failed | S2 -280 % S4 -905 % S6 -411 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 7bc5e6346844 | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | db98d70a23d4 | screen_failed | S2 -6107454 % S4 -19759409 % S6 -8981551 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 00d5d878e1fc | screen_failed | S2 -5872338 % S4 -18998741 % S6 -8636010 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 5f292169647a | screen_failed | S2 -343 % S4 -1110 % S6 -436 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | df87b56565a8 | screen_failed | S2 -118846 % S4 -384841 % S6 -177469 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 07dfa1c6afad | screen_failed | S2 0 % S4 0 % S6 -1 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 4a291c36f78c | screen_failed | S2 -348 % S4 -1157 % S6 -527 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 6468586d3fbb | screen_failed | S2 -6643291 % S4 -21493001 % S6 -9769546 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 65563c3e42c9 | screen_failed | S2 -191 % S4 -618 % S6 -298 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 1ee4e1a534cf | screen_failed | S2 -1191134 % S4 -3853668 % S6 -1839574 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | 599e24ab7542 | screen_failed | S2 -5890903 % S4 -19058805 % S6 -8663093 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | fa50384c903c | screen_failed | S2 -4815677 % S4 -15580130 % S6 -7294155 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | a06823ec215f | screen_failed | S2 -261 % S4 -847 % S6 -393 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 0c12041bdd06 | screen_failed | S2 -1141795 % S4 -3694043 % S6 -2093007 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 63822f6a33be | screen_failed | S2 -1499 % S4 -4848 % S6 -2271 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | 131015400898 | screen_failed | S2 -5977 % S4 -19354 % S6 -9095 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | a752cfcac2af | screen_failed | S2 -1511288 % S4 -4889460 % S6 -2322496 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 9a95927d6b66 | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | bc16bdda6dc2 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | c57b985e2b4d | screen_failed | S2 -2939881 % S4 -9511379 % S6 -4532155 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 5d05fb8aa179 | screen_failed | S2 -4103695 % S4 -13276663 % S6 -6217548 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | 7fe97ebaba16 | screen_failed | S2 -6601753 % S4 -21358612 % S6 -9708460 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 503e6459ad11 | screen_failed | S2 -1400 % S4 -4514 % S6 -2138 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | 690453665c2b | screen_failed | S2 -6080245 % S4 -19671223 % S6 -8941546 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 6aac43c47a1c | screen_failed | S2 -2186825 % S4 -7075024 % S6 -3602258 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | 2dcad56a33ff | screen_failed | S2 -1460298 % S4 -4724492 % S6 -2254433 % | - | - | - | underpower |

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
| wall time | 2112 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 12177 s |
| simulation wall time | 2111 s |
| screening simulations | 2994 |
| screening wall time | 1978 s |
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
