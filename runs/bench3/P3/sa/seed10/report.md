# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/sa/seed10`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | 526a96f97e82 | screen_failed | S2 -203367 % S4 -656451 % S6 -308252 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | a8ea649415ba | screen_failed | S2 -3992145 % S4 -12915763 % S6 -6312341 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 0f96626eab80 | screen_failed | S2 -1292688 % S4 -4182359 % S6 -2081194 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 04d1a049af22 | screen_failed | S2 -16088 % S4 -50672 % S6 -24608 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | fbc841242ba7 | screen_failed | S2 -54424 % S4 -174791 % S6 -89775 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 366ae7e96093 | screen_failed | S2 -95351 % S4 -307086 % S6 -144687 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 295709b33541 | screen_failed | S2 -206853 % S4 -667732 % S6 -313512 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 5452076ec7e1 | screen_failed | S2 -14532 % S4 -46314 % S6 -21889 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | a86e743cd509 | screen_failed | S2 -19038 % S4 -60207 % S6 -28410 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 518712228188 | screen_failed | S2 -2969095 % S4 -9605895 % S6 -4878506 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 60c21694af47 | screen_failed | S2 -5288139 % S4 -17108686 % S6 -8008551 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 41ef4bc357b5 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 3ae569a27402 | screen_failed | S2 -6614864 % S4 -21401032 % S6 -9727742 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | e3798c573e1d | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 6699950c7bca | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 101d556a163b | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 82368d64e7d8 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | a939494e217a | screen_failed | S2 -5650923 % S4 -18282343 % S6 -8310192 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | f6c0c1ad5e53 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 232eb24a615b | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 1302a2c2d27a | screen_failed | S2 -191 % S4 -618 % S6 -298 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 531bac2dd9ee | screen_failed | S2 -4321166 % S4 -13980238 % S6 -6354657 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 38dc004e3c22 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | c04e30c26a95 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 964e5057e866 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 3b5cbdd20811 | screen_failed | S2 -192 % S4 -618 % S6 -284 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | a65b79a61d2a | screen_failed | S2 -3026265 % S4 -9790856 % S6 -4607250 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 4d4782c39b4a | screen_failed | S2 -3191358 % S4 -10324981 % S6 -4857829 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | a4c2cbf072b2 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | ea7e35498edb | screen_failed | S2 -6658091 % S4 -21540882 % S6 -9791310 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 2502a6b4648b | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 9a53a4e21424 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | b3dc4410ad35 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | c31ba2fbf70c | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | b80ff3fa31d9 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 8630f739a881 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 9cae8d4a9aaf | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 8c1995d2c01a | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 11891dd50285 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 672689375b1d | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 1138d6771d1e | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 587d6195dfb2 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | b2bd33e7f402 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | f7cf3182d538 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 1f6279d663fa | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | a280d45158e1 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 54853d0f751c | screen_failed | S2 -191 % S4 -619 % S6 -280 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 0944d664976d | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 0b6893775d07 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | ce673aabc839 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | f62b3225934d | screen_failed | S2 -5595512 % S4 -18103127 % S6 -8228754 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | bb737c4778b3 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 78e76d290385 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 8b63d56e915c | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | b9b662b8a429 | screen_failed | S2 -191 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 39b8fade255e | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | de9c170a7f6c | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 09349da048f3 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 5e23d205f456 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 9f03a23ff6f4 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | db0de8db8f64 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 592e9a9aff8e | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 94f082236248 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 22f3dcddf489 | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | c0c391316413 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 95977b222d34 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 6010e12dd4ab | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | d8b6fedd7166 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 835b67e8d9dd | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 47bb86d9e63d | screen_failed | S2 -5606679 % S4 -18139255 % S6 -8247783 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | e7db50130d5d | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 63df71b06dcf | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | f700861944dd | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | ad54725b18ef | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | c5d9f068636f | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 5fba529d8e86 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 2c66d4b2f3d3 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | b44ece5ecb4d | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 5f05c1751bf0 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | a348aa87fd25 | screen_failed | S2 -4631 % S4 -14987 % S6 -6799 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 6fb2fd1a6b3b | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 2ae634f8322a | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 5c317d3e9eea | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 790f52bbe816 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 04615dafdce4 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 3586b88fcba7 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | e18243057ab7 | screen_failed | S2 -6046767 % S4 -19563069 % S6 -8892304 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 8ec85a2b13fb | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 1196ba1b3b40 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 04cbc8d1e853 | screen_failed | S2 -5458261 % S4 -17659079 % S6 -8026854 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 18742471dd4e | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 906234fae571 | screen_failed | S2 -71775 % S4 -232213 % S6 -105551 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | b70a303960a9 | screen_failed | S2 -5485399 % S4 -17746879 % S6 -8066763 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 69b9b4c02bdb | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | ac1ac270d5dd | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 939c422d941a | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 0fbac265d9e1 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 9cb55d18f23e | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | e4a31dd4b01f | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | ec334a2331ff | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | c20bbf1b30ba | screen_failed | S2 -6051937 % S4 -19579795 % S6 -8899907 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | e8bacd7c9f95 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | d31b86101f3b | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 1064849adcaf | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 2611b125606e | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | bfa5208223a8 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 19226b83531f | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 9bff5aef934c | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | a1f19b853e0c | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 73edfb54639d | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 9f92bc2aefb0 | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 524730d61325 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | dbb39bc8764e | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | f814cbe91f6e | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | d4c49e63427d | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | a45050a1e20e | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 5960ad2907eb | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | fc377fa88965 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 2ebd6809feed | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 1f635105f0e5 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 8974f18e146f | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 30fb0391ca3e | screen_failed | S2 -5603086 % S4 -18127633 % S6 -8239833 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 08495aedf104 | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 5ca553f80a70 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 42dfef6d65eb | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 2d2111d89193 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | bed167114362 | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 358cfeb6f75e | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | a8e38b4fd023 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | dbf1264cdae6 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | d70e67b79cc7 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | a3c5c6a01282 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 0de5258eed40 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 3d7ae4537e36 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | d5f054c1b480 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 18a2645c5ab6 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 4baeddd95e1d | screen_failed | S2 -193 % S4 -624 % S6 -301 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 2ae0dcfb0d4a | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | bf9ced1520db | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 494f34248672 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 2b38201d8391 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 5e8336ee4a27 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 560f48c3dc88 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | d14fc5fa12a2 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | b2d495fa5cab | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | fc6d9b449f5d | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 6510ee12ce46 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 816c0e390e7a | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 3da23a0f644a | screen_failed | S2 -204 % S4 -672 % S6 -298 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 003221b8a102 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 87b1c0cd2f04 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | f000bf63aa9e | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 60f660e56cc1 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | a5bfc965f689 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 27850122232d | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 484b13445fa2 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | cbb612e1f117 | screen_failed | S2 -5831954 % S4 -18868085 % S6 -8576402 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | c2cf4c244f48 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 4a2a0e59454f | screen_failed | S2 -3667746 % S4 -11866236 % S6 -5651371 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | ad284c65fd96 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 4783f4080fff | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | c6737ba38233 | screen_failed | S2 -188 % S4 -610 % S6 -272 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | f833613e0abd | screen_failed | S2 -189 % S4 -612 % S6 -277 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | e3fa80c3c315 | screen_failed | S2 -189 % S4 -612 % S6 -275 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 54e935b10ff7 | screen_failed | S2 -189 % S4 -612 % S6 -277 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 1efab351f2e5 | screen_failed | S2 -188 % S4 -609 % S6 -265 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | b222203d4951 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 9924819d066d | screen_failed | S2 -189 % S4 -612 % S6 -277 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 06821dfe4f40 | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | b3cda2fc9fe7 | screen_failed | S2 -188 % S4 -609 % S6 -265 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 287c97ab9e3c | screen_failed | S2 -188 % S4 -609 % S6 -265 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | c27b6bb5d646 | screen_failed | S2 -190 % S4 -614 % S6 -290 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | 5d91b86f2266 | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | e9487144dc38 | screen_failed | S2 107 % S4 -331 % S6 448 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 17c790750b24 | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | f4ec62fda8f5 | screen_failed | S2 16 % S4 -407 % S6 212 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | 51444a987eb2 | screen_failed | S2 -188 % S4 -613 % S6 -273 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | b0766056a3ac | screen_failed | S2 -190 % S4 -614 % S6 -290 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | 55410cc7ef37 | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | e5883528ddaf | screen_failed | S2 45 % S4 -384 % S6 286 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 5573d83db665 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | 35e5c7762663 | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 6ed33052df45 | screen_failed | S2 88 % S4 -411 % S6 474 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | 7633e105042d | evaluated | S2 284 % S4 384 % S6 252 % | c0001 | 0/6 | -7.39 | pinned |
| 62 | 2 | sa-185 | new_topology | d548fcaffa1c | screen_failed | S2 37 % S4 -386 % S6 261 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | 5f515d8c95f8 | screen_failed | S2 -190 % S4 -614 % S6 -280 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | 419a47b7e244 | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | 056a7f77cc0f | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | f69be6a8a8da | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | b9c14e7253b2 | screen_failed | S2 -188 % S4 -609 % S6 -279 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | f0478ed3f493 | screen_failed | S2 -190 % S4 -614 % S6 -293 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 89e29ace6de5 | screen_failed | S2 -190 % S4 -614 % S6 -281 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | b17eaccdef6f | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | 85dc33e281fc | screen_failed | S2 -190 % S4 -614 % S6 -297 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | fb51e0f192fc | screen_failed | S2 52 % S4 -378 % S6 308 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | dcf8581b2b01 | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | d0b03f68c127 | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | de11e9e22b82 | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | 19c8b555b463 | screen_failed | S2 193 % S4 -272 % S6 710 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | 2a7466448b56 | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | aa36a6486323 | screen_failed | S2 39 % S4 -390 % S6 274 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | 960eb3333bb5 | screen_failed | S2 -190 % S4 -614 % S6 -282 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | 84b64e20a390 | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | 7356f8911d0d | screen_failed | S2 30 % S4 -392 % S6 243 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 7b515a6494ca | screen_failed | S2 89 % S4 -345 % S6 393 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | 7aad8fc4a708 | evaluated | S2 360 % S4 439 % S6 515 % | c0002 | 0/6 | -5.70 | pinned |
| 69 | 3 | sa-207 | new_topology | c576f197b2fe | screen_failed | S2 43 % S4 -386 % S6 285 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | 88d125873d7b | screen_failed | S2 -121 % S4 -474 % S6 -194 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | a523cc5e7083 | evaluated | S2 337 % S4 386 % S6 475 % | c0003 | 0/6 | -5.70 | pinned |
| 70 | 3 | sa-210 | new_topology | 10dd67d2ee37 | evaluated | S2 433 % S4 562 % S6 642 % | c0004 | 0/6 | -5.71 | pinned |
| 71 | 1 | sa-211 | new_topology | 01b5c8933774 | screen_failed | S2 -200 % S4 -637 % S6 -292 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 0692163df491 | screen_failed | S2 -188 % S4 -612 % S6 -277 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | 956eb8c31c41 | screen_failed | S2 110 % S4 -171 % S6 98 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | 6078de9dce3f | screen_failed | S2 110 % S4 -171 % S6 98 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | ae45f68f8ebb | screen_failed | S2 123 % S4 -149 % S6 116 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | 4c126f22b7fe | screen_failed | S2 109 % S4 -174 % S6 96 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | b79d82a30c0b | screen_failed | S2 -184 % S4 -638 % S6 -286 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | da9cb9c2bdd5 | screen_failed | S2 110 % S4 -171 % S6 98 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | 056041dabecc | screen_failed | S2 -179 % S4 -591 % S6 -266 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | 6ab2ba4fa475 | evaluated | S2 290 % S4 123 % S6 347 % | c0005 | 0/6 | -6.73 | pinned |
| 74 | 2 | sa-221 | new_topology | f59ee62fca17 | screen_failed | S2 110 % S4 -171 % S6 98 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | c58139a731e9 | screen_failed | S2 -189 % S4 -613 % S6 -278 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | ca941512dfc3 | screen_failed | S2 110 % S4 -171 % S6 98 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | 9cfbef4e8baf | screen_failed | S2 110 % S4 -171 % S6 98 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | 25493b1fc987 | screen_failed | S2 -177 % S4 -588 % S6 -264 % | - | - | - | underpower |
| 76 | 1 | sa-226 | new_topology | 1daef1943cae | screen_failed | S2 203 % S4 -148 % S6 209 % | - | - | - | underpower |
| 76 | 2 | sa-227 | new_topology | e2e14706bcf0 | screen_failed | S2 -132 % S4 -515 % S6 -207 % | - | - | - | underpower |
| 76 | 3 | sa-228 | new_topology | 11aee929a426 | screen_failed | S2 -186 % S4 -606 % S6 -258 % | - | - | - | underpower |
| 77 | 1 | sa-229 | new_topology | 583d09c32f5b | evaluated | S2 281 % S4 378 % S6 249 % | c0006 | 0/6 | -8.04 | pinned |
| 77 | 2 | sa-230 | new_topology | cabe2e3b329d | screen_failed | S2 37 % S4 -348 % S6 -5 % | - | - | - | underpower |
| 77 | 3 | sa-231 | new_topology | 0d910594be8f | screen_failed | S2 110 % S4 -171 % S6 98 % | - | - | - | underpower |
| 78 | 1 | sa-232 | new_topology | 3da4913fd78c | screen_failed | S2 -178 % S4 -589 % S6 -265 % | - | - | - | underpower |
| 78 | 2 | sa-233 | new_topology | b9c0b9326c92 | screen_failed | S2 110 % S4 -173 % S6 97 % | - | - | - | underpower |
| 78 | 3 | sa-234 | new_topology | 155bd53c860f | screen_failed | S2 110 % S4 -171 % S6 98 % | - | - | - | underpower |
| 79 | 1 | sa-235 | new_topology | 67bfb3de73da | screen_failed | S2 -213 % S4 -688 % S6 -315 % | - | - | - | underpower |
| 79 | 2 | sa-236 | new_topology | daaf76c61b9b | screen_failed | S2 -194 % S4 -623 % S6 -284 % | - | - | - | underpower |
| 79 | 3 | sa-237 | new_topology | 15da7cb64a77 | screen_failed | S2 -193 % S4 -628 % S6 -284 % | - | - | - | underpower |
| 80 | 1 | sa-238 | new_topology | 3dfd7ab451f0 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 80 | 2 | sa-239 | new_topology | deb5c0e7d255 | screen_failed | S2 110 % S4 -171 % S6 98 % | - | - | - | underpower |
| 80 | 3 | sa-240 | new_topology | ecb318e03904 | screen_failed | S2 110 % S4 -171 % S6 98 % | - | - | - | underpower |
| 81 | 1 | sa-241 | new_topology | f91268933fef | screen_failed | S2 110 % S4 -172 % S6 91 % | - | - | - | underpower |
| 81 | 2 | sa-242 | new_topology | f6eb8a13d2c6 | screen_failed | S2 126 % S4 -134 % S6 120 % | - | - | - | underpower |
| 81 | 3 | sa-243 | new_topology | ed8fc762d490 | screen_failed | S2 -201 % S4 -653 % S6 -297 % | - | - | - | underpower |
| 82 | 1 | sa-244 | new_topology | 7bf60b1ef831 | screen_failed | S2 154 % S4 -154 % S6 148 % | - | - | - | underpower |
| 82 | 2 | sa-245 | new_topology | 0eaad99ff28c | screen_failed | S2 110 % S4 -171 % S6 98 % | - | - | - | underpower |
| 82 | 3 | sa-246 | new_topology | 984bf69883ca | screen_failed | S2 237 % S4 19 % S6 271 % | - | - | - | underpower |
| 83 | 1 | sa-247 | new_topology | 90911449d5ea | screen_failed | S2 155 % S4 -62 % S6 162 % | - | - | - | underpower |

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

7 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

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
| wall time | 2618 s |
| model calls | 83 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15204 s |
| simulation wall time | 2615 s |
| screening simulations | 2967 |
| screening wall time | 2400 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 247 / 0 / 0 |
| structures / passed the screen | 247 / 6 |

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
