# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/uct/seed10`. Stop reason: **sim_budget**. Selected design: **c0030** (uct-182).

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
| 1 | 1 | uct-001 | new_topology | 04ebd2ea2b24 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 23cda637c4ed | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | uct-003 | new_topology | ca332a32ec08 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | b886ea2e9d3b | screen_failed | S2 -68 % S4 -455 % S6 -150 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 5ecef4b98f79 | screen_failed | S2 -24439 % S4 -162925 % S6 -53765 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 6acec68e99f5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | ee1b21e0a9ed | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | fa948da68020 | screen_failed | S2 -64219 % S4 -428126 % S6 -157883 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | b74dba43bb69 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | f60f2bbdf9a8 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 492e2704135a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | c9e9063c1625 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 25550d7f364f | screen_failed | S2 -2 % S4 -13 % S6 -18 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 93fdb5b26807 | screen_failed | S2 -145 % S4 -965 % S6 -318 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | e0c1944031cd | screen_failed | S2 -2 % S4 -7 % S6 -4 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | b45f2e764bbb | screen_failed | S2 -65446 % S4 -436305 % S6 -160901 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 37ee2d9350f5 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 0772781c9cf7 | screen_failed | S2 -102 % S4 -666 % S6 -226 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 1c518849d69a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | d9ace05d660d | screen_failed | S2 -69370 % S4 -462469 % S6 -157976 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 3fd18ff473b8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 2ba9d151c3ca | screen_failed | S2 -110153 % S4 -734348 % S6 -242663 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | ff071bc3ac05 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | b7e4f2bbffa1 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 9dd4e8b69fbe | screen_failed | S2 -65446 % S4 -436305 % S6 -160901 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 76ba9926e456 | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 0a9a79790163 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 03081da66fd1 | screen_failed | S2 -2198 % S4 -14656 % S6 -4836 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | faa5dd609777 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | ed8bafa23732 | screen_failed | S2 -134791 % S4 -898605 % S6 -296540 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 3ffdce32db58 | screen_failed | S2 19 % S4 127 % S6 45 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 5a166a0cb95e | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 0e95175117c7 | screen_failed | S2 -135926 % S4 -906174 % S6 -299037 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 144a0ee36ef8 | screen_failed | S2 -54 % S4 -362 % S6 -120 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 2e508087bcf5 | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 77a822b7b2f4 | screen_failed | S2 -6 % S4 -39 % S6 -14 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | d18dc15953dd | screen_failed | S2 -32 % S4 -210 % S6 -86 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 5ff892c26ee8 | screen_failed | S2 -5 % S4 -32 % S6 -9 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | fc072a14cc5c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 559dfd32e553 | screen_failed | S2 -3 % S4 -26 % S6 -7 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 1326e5d76b33 | screen_failed | S2 -118 % S4 -443 % S6 -255 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | e1dabd05d536 | screen_failed | S2 -53609 % S4 -357391 % S6 -131783 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 5d71f57ca293 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 0496ea59ace0 | screen_failed | S2 -31 % S4 -210 % S6 -69 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 2577dbe639ed | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 2769ea28a1c1 | screen_failed | S2 -14 % S4 -92 % S6 -30 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 0d9182ae65e1 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | de110f1d0f0a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 8c3bc94cea76 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | bf340fafd9ca | screen_failed | S2 45 % S4 171 % S6 84 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 753dceebd084 | screen_failed | S2 -6 % S4 -29 % S6 -21 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | ec04feeffbc4 | screen_failed | S4 -19 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 4311b8450930 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | a6cf62b1394f | screen_failed | S2 -36 % S4 -239 % S6 -81 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 377d5872d293 | screen_failed | S2 -143246 % S4 -954973 % S6 -315141 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 00a9b86bc25a | screen_failed | S2 -929 % S4 -6194 % S6 -2044 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 27694e7c295f | screen_failed | S2 -11 % S4 -73 % S6 -24 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 3462178ee6da | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 0d6fa6b516c0 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 2b534ff84855 | screen_failed | S2 -104052 % S4 -693682 % S6 -228923 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | aa1403dd5fed | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | ab1958c424f5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 986b54594515 | screen_failed | S2 -14 % S4 -92 % S6 -43 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 4e44937ec47e | screen_failed | S2 -44620 % S4 -297468 % S6 -98165 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 744dbb2333ad | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 4793b31704ae | screen_failed | S2 15 % S4 -28 % S6 17 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | d87a0874f270 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 431308f72ea5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | f58fc828d466 | screen_failed | S2 -103930 % S4 -692869 % S6 -228647 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | d177e76c88a2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 73f3d0fb3331 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 2fedd5802fd5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 7a4005808c4c | screen_failed | S2 -111935 % S4 -746234 % S6 -246257 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | bbd46a180b83 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | dbbf52fda0e5 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 0ed9ac41909b | screen_failed | S2 -5 % S4 -34 % S6 -37 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | d1bbdeea8b4d | screen_failed | S2 -100434 % S4 -669557 % S6 -220954 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 9511ccf63a6e | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | cdcd27c110dd | screen_failed | S2 -113675 % S4 -757836 % S6 -257552 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 33404422f3d1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | f20f98aabec6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 7c6ef919f3a8 | screen_failed | S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 20b0cebea66c | screen_failed | S2 -12 % S4 -77 % S6 -26 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 02eaec247503 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 6cb06845d585 | screen_failed | S2 -10 % S4 -69 % S6 -23 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | de13dd93d02d | screen_failed | S2 -0 % S4 -3 % S6 4 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 91f9bf343936 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 4f960e3c89fe | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 4eefb61bda03 | screen_failed | S2 -119991 % S4 -799940 % S6 -263985 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 9d4da65f001b | screen_failed | S2 -117 % S4 -546 % S6 -259 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 522ff8d7bf4b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 1602b499032b | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | ece32acae11f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | bc4fcbd41748 | screen_failed | S2 -393 % S4 -2631 % S6 -2931 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 4616f612cead | screen_failed | S2 -27 % S4 -179 % S6 -72 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 9703b392707b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 43be6c9da5b4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 7e8d8618e956 | screen_failed | S2 -5 % S4 -30 % S6 -23 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 23241d25e27c | screen_failed | S2 -236 % S4 -1572 % S6 -519 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | dda6009e9e1b | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | bcf6b397243e | screen_failed | S2 -1 % S4 -2 % S6 -7 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | b0d94d4a9e59 | screen_failed | S2 -2 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 63906c412c7b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 4f483eaf9dee | screen_failed | S2 -116699 % S4 -777995 % S6 -264393 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 255fa0babc85 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | d927643fbd24 | screen_failed | S2 -63 % S4 -421 % S6 -139 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | a032aabd1432 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 47ce575daa77 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 4cfe65f41f95 | screen_failed | S2 -71573 % S4 -477154 % S6 -163051 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | bc0ca15d86dc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 4f1501f53f89 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 595d7c433c8b | screen_failed | S2 -6 % S4 -43 % S6 -10 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 4cc865b5f86a | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 58725d6bae61 | screen_failed | S2 -4747 % S4 -31646 % S6 -10443 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | a763aaf42517 | screen_failed | S2 -21 % S4 -141 % S6 -47 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | cf2771003f46 | screen_failed | S2 -24210 % S4 -161400 % S6 -54965 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 75113e9df17b | screen_failed | S2 -2093 % S4 -13940 % S6 -11709 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 7dae01fb8934 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 386e11d904bf | screen_failed | S2 -94 % S4 -628 % S6 -225 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | cd80e5caa2fc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 45013a6d133b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 9a003b2cb586 | screen_failed | S2 -48381 % S4 -322540 % S6 -119171 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | feeabbcfb070 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 46a2faa41349 | screen_failed | S2 -89932 % S4 -599492 % S6 -207246 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 67ded24c4ce4 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 3e5c138bf10c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 26806162b771 | screen_failed | S2 -64052 % S4 -427047 % S6 -157471 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | d544af824cd4 | screen_failed | S2 -36 % S4 -243 % S6 -80 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 343ced9ef5b0 | screen_failed | S2 -7 % S4 -45 % S6 -16 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 14288c629079 | screen_failed | S2 -78873 % S4 -525822 % S6 -181820 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 1214a52725a3 | screen_failed | S2 -47179 % S4 -314523 % S6 -116326 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 95c7350c844d | screen_failed | S2 -5 % S4 -32 % S6 -10 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 9a8c1abfe1ae | screen_failed | S2 -22 % S4 -150 % S6 -50 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | f34aef737ca2 | screen_failed | S2 -1 % S4 -8 % S6 -17 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | af4a15210c6f | screen_failed | S2 -5 % S4 -33 % S6 -37 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 20a803c76313 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 1fac2faf2619 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | a2477c7e034a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 34613bc119e8 | screen_failed | S2 -145944 % S4 -972959 % S6 -321077 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 7dd4d41584cc | screen_failed |  | - | - | - | sim_failed |
| 47 | 3 | uct-141 | new_topology | 14f53569d724 | screen_failed | S2 -20 % S4 -137 % S6 -45 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 926d931e4beb | screen_failed | S2 -2919 % S4 -19460 % S6 -6422 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | c49330e1fa3d | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 897ac1c6aea1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 19df1b86b93a | screen_failed | S2 -99106 % S4 -660705 % S6 -218037 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | da96836ea43a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 52710a6fb018 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 4ba70484db94 | screen_failed | S2 -110 % S4 -703 % S6 -340 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 2be052e71dd9 | screen_failed | S2 -148391 % S4 -989273 % S6 -326460 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | fce39b881ccb | screen_failed | S2 -33 % S4 -221 % S6 -74 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | ddbb4459a243 | screen_failed | S2 -9 % S4 -63 % S6 -34 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | ecd9e740b50a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 966cd2f52e76 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 200d17644e94 | screen_failed | S2 -139346 % S4 -928973 % S6 -306561 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 8fb9df92ed4b | screen_failed | S2 -35539 % S4 -236925 % S6 -78185 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | d4e6dff55c29 | screen_failed | S2 -108214 % S4 -721425 % S6 -245261 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 75bfecc9c5fc | screen_failed | S2 -1 % S4 -7 % S6 -2 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | a99246985c3d | screen_failed | S2 -25187 % S4 -167914 % S6 -69070 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 0549705b295e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 516594853f61 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 701c69b2ed98 | screen_failed | S2 -67 % S4 -445 % S6 -147 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 22fb26b5e98a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 3925ce4af6ad | screen_failed | S2 -980 % S4 -6537 % S6 -2157 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | e9275dfc6ec8 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | ed012cd55167 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | ec630c3f2a7b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 5bf9905cc0f5 | screen_failed | S2 -6 % S4 -37 % S6 -13 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | db9f740823b9 | screen_failed | S2 -5 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | e2473ebb529d | screen_failed | S2 -1 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | a823b626c894 | screen_failed | S2 -15 % S4 -99 % S6 -33 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 0505b38f23d0 | screen_failed | S2 -136394 % S4 -909292 % S6 -300066 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | ab2211177107 | screen_failed | S2 -146796 % S4 -978643 % S6 -322952 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 3b30f94fd706 | screen_failed | S2 -137235 % S4 -914900 % S6 -301917 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 3286f9ba1f71 | screen_failed | S2 -146881 % S4 -979208 % S6 -323139 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 98a3e5ecf215 | screen_failed | S2 -138007 % S4 -920049 % S6 -303616 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 5e45eda944f1 | screen_failed | S2 -131614 % S4 -877426 % S6 -289551 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 0729d71780bf | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | e7718c3f8fcc | screen_failed | S2 -145960 % S4 -973064 % S6 -321111 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 1fe15575dcac | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 6d8da60fb2fc | screen_failed | S2 -89894 % S4 -599290 % S6 -207161 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 3d09e7d05283 | screen_failed | S2 -106592 % S4 -710613 % S6 -235742 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | d758b44cbcac | evaluated | S2 110 % S4 431 % S6 230 % | c0001 | 0/6 | 4.36 | underpower / overvoltage / ripple |
| 61 | 3 | uct-183 | new_topology | de96ed675ce1 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 10530d333211 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 584591786765 | screen_failed | S2 -18 % S4 -121 % S6 -40 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 381940d1fbd7 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 29e580af807e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 46793d16d71b | screen_failed | S2 -61247 % S4 -408312 % S6 -134772 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 5178b8848647 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | c96807b9af74 | screen_failed | S2 -2849 % S4 -18992 % S6 -6267 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | eca57f181f93 | screen_failed | S2 -144750 % S4 -964999 % S6 -318450 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | b35d1ba50839 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 226c98cac9da | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | e6ddee465204 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | a07edc2476af | screen_failed | S2 -5 % S4 -35 % S6 -12 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 83ce58448685 | screen_failed | S2 -122574 % S4 -817158 % S6 -269662 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | ef6b2d470ebc | screen_failed | S2 -146794 % S4 -978628 % S6 -322947 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 6a745a8b60aa | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | f04b0e16d8ca | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | b93006de89fa | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 3517e0f86a67 | screen_failed | S2 0 % S4 3 % S6 1 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | f6ff80918528 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 345f1194bb0b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | 093c761f8e6d | screen_failed | S2 -116 % S4 -446 % S6 -248 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 00b306c6646b | screen_failed | S2 -292 % S4 -1952 % S6 -645 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 9c86ae15619a | screen_failed | S2 -63238 % S4 -421587 % S6 -155471 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 8e6c9b2420a5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | af51fa61ce17 | screen_failed | S2 -47 % S4 -183 % S6 -87 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | aa3e3705ec67 | screen_failed | S2 -116785 % S4 -778561 % S6 -264587 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 0d41fdb62110 | screen_failed | S2 -122156 % S4 -814380 % S6 -268743 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 947d1507cd33 | screen_failed | S2 -2555 % S4 -17032 % S6 -5621 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 5963c9e7b084 | screen_failed | S2 -65 % S4 -432 % S6 -143 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 84c13c392882 | screen_failed | S2 -31474 % S4 -209826 % S6 -69242 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 3bc13e88cdbb | screen_failed | S2 -5 % S4 -35 % S6 -11 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 5947a0bb7ec5 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 0450f0cf2643 | screen_failed | S2 -43 % S4 -281 % S6 -106 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 7e1bdfee85bf | screen_failed | S2 -1 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 087da01600b1 | screen_failed | S2 -3200 % S4 -21333 % S6 -7297 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | ac9364fe14ac | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 367975e3afdf | screen_failed | S2 -89775 % S4 -598500 % S6 -206889 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 8cccca5b3a3b | screen_failed | S2 -87683 % S4 -584553 % S6 -202076 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 15cf0940b31c | screen_failed | S2 -92445 % S4 -616301 % S6 -204203 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | df39c9c06712 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | f1307177c6f4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 6fffe68b96e6 | screen_failed | S2 -146588 % S4 -977250 % S6 -322493 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 317bf6ffb0ed | screen_failed |  | - | - | - | sim_failed |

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
| c0001 | uct-182 | 48 | 4.36 | 8.23 | c0030 | 0/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0030**: uct-182 (origin size, topology d758b44cbcac)

```
D1 D 0 out DZ33
D2 D 0 pzp DSI
S1 S pzn out ctrl=G1
S2 S pzp 0 ctrl=G1
L1 L n2 pzn 0.00432
C1 C n2 out 1.11e-05
G1 SYNC ton=7.48e-05s phase=-0.138 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.06 | 3.48 | 5.1e+03 | 0.00369 | 9.15 | 17.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 0.818 | 3.48 | 5.59e+03 | 0.00369 | 12.5 | 26.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.12 | 4.01 | 8.05e+03 | 0.0037 | 1.93 | 119 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S4 | 0.494 | 3.48 | 4.34e+03 | 0.0037 | 1.16 | 2.6 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.05 | 3.48 | 5.08e+03 | 0.0046 | 6.57 | 13.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 0.928 | 3.5 | 4.81e+03 | 0.00369 | 6.99 | 12.4 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.658 | 3.48 | 4.61e+03 | 0.00369 | 3 | 6.01 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.09 | 3.65 | 5.89e+03 | 0.00309 | 14.1 | 35.3 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 1.04 | 27.7 | 3.3e+04 | 0.0037 | 0.433 | 177 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H4 | 0.994 | 3.51 | 5.44e+03 | 0.00369 | 13.1 | 24.6 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0030: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 5.1 | <= 0.02 | -254.10 |
| search | S2 | vout_min | 0.818 | >= 1.8 | -0.55 |
| search | S2 | ripple | 5.59 | <= 0.02 | -278.41 |
| search | S3 | vout_min | 1.12 | >= 1.8 | -0.38 |
| search | S3 | vout_max | 4.01 | <= 3.6 | -0.11 |
| search | S3 | ripple | 8.05 | <= 0.02 | -401.33 |
| search | S4 | vout_min | 0.494 | >= 1.8 | -0.73 |
| search | S4 | ripple | 4.34 | <= 0.02 | -216.03 |
| search | S5 | vout_min | 1.05 | >= 1.8 | -0.42 |
| search | S5 | ripple | 5.08 | <= 0.02 | -253.02 |
| search | S6 | vout_min | 0.928 | >= 1.8 | -0.48 |
| search | S6 | ripple | 4.81 | <= 0.02 | -239.54 |
| heldout | H1 | vout_min | 0.658 | >= 1.8 | -0.63 |
| heldout | H1 | ripple | 4.61 | <= 0.02 | -229.55 |
| heldout | H2 | vout_min | 1.09 | >= 1.8 | -0.40 |
| heldout | H2 | vout_max | 3.65 | <= 3.6 | -0.01 |
| heldout | H2 | ripple | 5.89 | <= 0.02 | -293.67 |
| heldout | H3 | vout_min | 1.04 | >= 1.8 | -0.42 |
| heldout | H3 | vout_max | 27.7 | <= 3.6 | -6.70 |
| heldout | H3 | ripple | 33 | <= 0.02 | -1650.14 |
| heldout | H4 | vout_min | 0.994 | >= 1.8 | -0.45 |
| heldout | H4 | ripple | 5.44 | <= 0.02 | -270.93 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3187 s |
| model calls | 76 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3174 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18504 s |
| simulation wall time | 3185 s |
| screening simulations | 2706 |
| screening wall time | 1926 s |
| value sizing wall time | 1054 s |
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
