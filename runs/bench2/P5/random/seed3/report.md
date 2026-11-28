# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P5/random/seed3`. Stop reason: **sim_budget**. Selected design: **c0143** (random-142).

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
| 1 | 1 | random-001 | new_topology | b466296f34ac | screen_failed | S2 -114191 % S4 -761271 % S6 -258679 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -147107 % S4 -980714 % S6 -323636 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | a6b341814b25 | screen_failed | S2 -104089 % S4 -693928 % S6 -228996 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 25be12f6cbcb | screen_failed | S2 -8 % S4 -53 % S6 -18 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | c641a232004f | screen_failed | S2 -139870 % S4 -932467 % S6 -307714 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | a47f4597007f | screen_failed | S2 -113939 % S4 -759592 % S6 -250666 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 413552cb3f88 | screen_failed | S2 -2690 % S4 -17933 % S6 -5918 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | be27ee7fb590 | screen_failed | S2 -98684 % S4 -657895 % S6 -217105 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 5204d2b556bf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | ef7e75da4679 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | fdb7513c29e8 | screen_failed | S2 -124 % S4 -828 % S6 -276 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | afe647364fb7 | screen_failed | S2 -48181 % S4 -321197 % S6 -118798 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 9cf543930737 | screen_failed | S2 -5 % S4 -36 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 8d291ea9ab28 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 3c0ffef05f15 | screen_failed | S2 -145074 % S4 -967163 % S6 -319164 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | d4cbb8a7975d | screen_failed | S2 -84436 % S4 -562907 % S6 -194613 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 0b9187e265e0 | screen_failed | S2 -94267 % S4 -628449 % S6 -213636 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | a0085d0e27a3 | screen_failed | S2 -305 % S4 -2029 % S6 -707 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | c9ba8c87e33d | screen_failed | S2 -141 % S4 -934 % S6 -317 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 19776fe249bc | screen_failed | S2 -102098 % S4 -680657 % S6 -224616 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | 952f2a8970e1 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 45a5b5ebf603 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 6a32330a6fd1 | screen_failed | S2 -40430 % S4 -269453 % S6 -88938 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 602f7970b85f | screen_failed | S2 -138748 % S4 -924984 % S6 -305390 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 7d501f340bbd | screen_failed | S2 -148340 % S4 -988931 % S6 -326347 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 42992e61192d | screen_failed | S2 -46761 % S4 -311742 % S6 -115286 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | d7c1a9194f20 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 991c336e5073 | screen_failed | S2 -62146 % S4 -414308 % S6 -152784 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 99840fe6d33e | screen_failed | S2 -146762 % S4 -978410 % S6 -322876 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | cfeb44378c45 | screen_failed |  | - | - | - | sim_failed |
| 11 | 1 | random-031 | new_topology | 89f6f62750ec | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | cfa39c330741 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 330687c239ac | screen_failed | S2 -107266 % S4 -715108 % S6 -235986 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | fc2c03147228 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 3b291627c800 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 75e063d14d4d | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 4ed1f76e7b16 | screen_failed | S2 -19259 % S4 -128394 % S6 -42370 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | d0b8efd34b9a | screen_failed | S2 -37 % S4 -247 % S6 -81 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 26415db7df5a | screen_failed | S2 -143871 % S4 -959137 % S6 -316515 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | d1a0cc7f42f9 | screen_failed | S2 -89846 % S4 -598958 % S6 -207060 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 5a6e64d502b7 | screen_failed | S2 -233 % S4 -1549 % S6 -548 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | dff7809213d1 | screen_failed | S2 -119901 % S4 -799341 % S6 -263785 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | c60ffa90543b | screen_failed | S2 -983 % S4 -6501 % S6 -2158 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 5b4e9b835fd7 | evaluated | S2 72 % S4 130 % S6 138 % | c0001 | 0/6 | 5.40 | underpower / overvoltage / ripple |
| 15 | 3 | random-045 | new_topology | 787409c6be63 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | b34ff2b616d2 | screen_failed | S2 -5 % S4 -8 % S6 -8 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 9acc9326aae6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | f9d7c2d60072 | screen_failed | S2 -11250 % S4 -74999 % S6 -39769 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | fb29a017226c | screen_failed | S2 -5 % S4 -34 % S6 -13 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 1b1fce089b21 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 82905a444399 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | c2849596426c | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 99375913ed3b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | ee48376a26da | screen_failed | S2 -12274 % S4 -81827 % S6 -36380 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 021c19029aad | screen_failed |  | - | - | - | sim_failed |
| 19 | 2 | random-056 | new_topology | 502184d8c88a | screen_failed | S2 -4 % S4 -31 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 34078d0f619d | screen_failed | S2 -145768 % S4 -971787 % S6 -320690 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | c607c31468d6 | screen_failed | S2 0 % S4 -41 % S6 -23 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | cad1e7c14b3f | screen_failed | S2 -2168 % S4 -14457 % S6 -4955 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 44cf760504c8 | screen_failed | S2 -3487 % S4 -23247 % S6 -7672 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 81058fd154c6 | screen_failed |  | - | - | - | sim_failed |
| 21 | 2 | random-062 | new_topology | 17c72aba1b26 | screen_failed | S2 -72019 % S4 -480128 % S6 -177842 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 8184b63e880c | screen_failed | S2 -24802 % S4 -165347 % S6 -67969 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 34aced1cde75 | screen_failed | S2 -37 % S4 -250 % S6 -83 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | f50201f01224 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | d3e7d2d9b7c6 | screen_failed | S2 -138734 % S4 -924891 % S6 -305214 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | e646f415f0ff | screen_failed | S2 -234 % S4 -1559 % S6 -562 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 640086ab7c35 | screen_failed | S2 -145949 % S4 -972994 % S6 -321088 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | f9749907b2cc | screen_failed | S2 -1039 % S4 -6927 % S6 -2286 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 3e681d1e7673 | screen_failed | S2 -19 % S4 -122 % S6 -19 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | cb242f70e39b | screen_failed | S2 -77173 % S4 -514486 % S6 -169780 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 5e404a48e9c5 | screen_failed | S2 -102570 % S4 -683747 % S6 -232424 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | b5b475c5630b | screen_failed | S2 -70699 % S4 -471322 % S6 -163016 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 3e21467759b4 | screen_failed | S2 -16 % S4 -105 % S6 -35 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | e8452a3cebdc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 9c06c9161697 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 4498603ee30d | screen_failed | S2 -41816 % S4 -278771 % S6 -109636 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 836ffd999714 | screen_failed | S2 -21 % S4 -143 % S6 -47 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 8467a548d6be | screen_failed | S2 -48229 % S4 -321529 % S6 -106105 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 51a55b11b87b | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 43f4c775d61d | screen_failed | S2 -19 % S4 -172 % S6 -48 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | f883c60fa0db | screen_failed | S2 -69536 % S4 -463571 % S6 -158351 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 693bee67a745 | screen_failed | S2 -83541 % S4 -556938 % S6 -189358 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | ff1ec545fd2f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 82a03e57e92f | screen_failed | S2 -138 % S4 -594 % S6 -524 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 57f4918ee939 | screen_failed | S2 -138364 % S4 -922427 % S6 -304401 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 572b944e8741 | screen_failed | S2 -132 % S4 -880 % S6 -291 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | e15077b600f3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 3d6a1b57dd09 | screen_failed | S2 -4 % S4 -26 % S6 -8 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | a75878952b82 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 9e10a986805f | screen_failed |  | - | - | - | sim_failed |
| 31 | 2 | random-092 | new_topology | 4e3786556caa | screen_failed | S2 -423 % S4 -2818 % S6 -930 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 592c8c0711e5 | screen_failed | S2 -9806 % S4 -65375 % S6 -37384 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | ddd811ccf0d8 | screen_failed | S2 -87567 % S4 -583762 % S6 -201811 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 57387e15cecf | screen_failed | S2 -143418 % S4 -956118 % S6 -315519 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f583561ac650 | screen_failed | S2 -12 % S4 -79 % S6 -26 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 18aff6cef81f | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | ac4c75a3d819 | screen_failed | S2 -144881 % S4 -965874 % S6 -318738 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 778a491420ca | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | 1a55ffd0e342 | screen_failed | S2 -104323 % S4 -695485 % S6 -232459 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 9aa159d629e9 | evaluated | S2 77 % S4 162 % S6 149 % | c0050 | 0/6 | -13.22 | underpower / overvoltage / not_settled / ripple |
| 34 | 3 | random-102 | new_topology | 113c16110679 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | a1dd68873a47 | screen_failed | S2 -22248 % S4 -148311 % S6 -50523 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 6342eb4e86b9 | screen_failed | S2 -13 % S4 -84 % S6 -29 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | f04041af93de | screen_failed | S2 -94343 % S4 -628951 % S6 -223394 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 6886a3ae23b5 | screen_failed | S2 -36 % S4 -243 % S6 -80 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 2aaf54208275 | screen_failed | S2 -2696 % S4 -17976 % S6 -6270 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | a5fe5e1e1dc4 | screen_failed | S2 -47 % S4 -316 % S6 -122 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 5a326c4553af | screen_failed | S2 -12 % S4 -76 % S6 -40 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 9779d65588d5 | screen_failed | S2 -145072 % S4 -967146 % S6 -319158 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 3eeae79f6077 | screen_failed | S2 -134 % S4 -895 % S6 -295 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | e5c8f64a6bec | screen_failed | S2 -21 % S4 -139 % S6 -46 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | c5fdd9883036 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 30761ae606ab | screen_failed | S2 -138962 % S4 -926416 % S6 -305717 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 4d6c01cc295b | screen_failed | S2 -5 % S4 -31 % S6 -20 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 4d1d89e152b9 | screen_failed | S2 -136206 % S4 -908040 % S6 -299888 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | a960836572f0 | screen_failed | S2 -1 % S4 -8 % S6 -16 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | c63735fafc4c | screen_failed | S2 -11773 % S4 -78505 % S6 -26541 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | ee4a328911b9 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 380a0735ac73 | screen_failed | S2 -35186 % S4 -234574 % S6 -77409 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 8db9783576f3 | screen_failed | S2 -37933 % S4 -252887 % S6 -93508 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | e1b1925014aa | screen_failed | S2 -71667 % S4 -477779 % S6 -162150 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | dde0bdb702f3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 67a12e0159b2 | screen_failed | S2 -66959 % S4 -446396 % S6 -152501 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 604cf1816a29 | screen_failed | S2 19 % S4 9 % S6 28 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 9ee0c4a57474 | screen_failed | S2 -53 % S4 -352 % S6 -122 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 30e0205803c0 | screen_failed | S2 -216 % S4 -1090 % S6 -489 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | bb1a87887704 | screen_failed | S2 -77185 % S4 -514566 % S6 -178880 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | d4df618af710 | screen_failed | S2 -967 % S4 -6449 % S6 -2128 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 89b987cfbe25 | screen_failed | S2 -29 % S4 -191 % S6 -64 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 9b09914e651f | screen_failed | S2 -1 % S4 -5 % S6 -14 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | cc02e1566607 | screen_failed | S2 -551 % S4 -3675 % S6 -1282 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 6cb43a3d4dc9 | screen_failed | S2 -34 % S4 -228 % S6 -75 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | a5a39e3e2202 | screen_failed | S2 -146978 % S4 -979854 % S6 -323352 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | e27a21b4b19f | screen_failed | S2 -7 % S4 -45 % S6 -15 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 9a11bbf0801d | screen_failed | S2 -5 % S4 -33 % S6 -24 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 1a35bcbc3b5d | screen_failed | S2 -144014 % S4 -960092 % S6 -316830 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 1f57b304e113 | screen_failed | S2 -145231 % S4 -968208 % S6 -319509 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 98f3d84ef578 | screen_failed | S2 -23 % S4 -156 % S6 -52 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | f25a31afb634 | screen_failed | S2 1 % S4 -7 % S6 -1 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 13a2d70a0cf1 | screen_failed | S2 -2 % S4 -33 % S6 -8 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | c6d2736dbf4e | evaluated | S2 104 % S4 206 % S6 190 % | c0099 | 0/6 | 5.53 | underpower / overvoltage / ripple |
| 48 | 2 | random-143 | new_topology | ddb57b25a1e5 | screen_failed | S2 20 % S4 -4 % S6 25 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | f4df288dc8ea | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 2d61d43e32d4 | screen_failed | S2 -90000 % S4 -599962 % S6 -207401 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 142908209429 | screen_failed | S2 -5 % S4 -32 % S6 -10 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | b52f6d812032 | screen_failed | S2 -169 % S4 -1127 % S6 -372 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | ffb6b8d39032 | screen_failed | S2 -9 % S4 -61 % S6 -34 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 4f8a77609480 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 78d6c9c53daf | screen_failed | S2 -26 % S4 -171 % S6 -58 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 76907008ff8c | screen_failed | S2 -11 % S4 -76 % S6 -26 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | b91e4a4a44d0 | screen_failed | S2 -116063 % S4 -773757 % S6 -262955 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 1fd22031301a | screen_failed | S2 -121894 % S4 -812558 % S6 -268235 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 21b806a8ba13 | screen_failed | S2 -125954 % S4 -839679 % S6 -277101 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 29fe5d348d74 | screen_failed | S2 -35 % S4 -194 % S6 -67 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 93f6ee16b4f2 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 9b4fccfc2fe8 | screen_failed | S2 -43 % S4 -286 % S6 -94 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 6175a4a8f90d | screen_failed | S2 -14474 % S4 -96493 % S6 -35652 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | d78c4fff4a27 | screen_failed | S2 -22782 % S4 -151879 % S6 -50121 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 8048d0d1c534 | screen_failed | S2 -12 % S4 -78 % S6 -26 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | aecc39d72023 | screen_failed | S2 7 % S4 -32 % S6 -10 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 0e0e26edfbe2 | screen_failed | S2 -146034 % S4 -973557 % S6 -321274 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 4b64ca4e0370 | screen_failed | S2 -6641 % S4 -44277 % S6 -14611 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 6b0446f3ed97 | screen_failed | S2 -148 % S4 -980 % S6 -342 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | e4b035c2e64f | screen_failed | S2 -2720 % S4 -18132 % S6 -5983 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 86fcd70444ac | screen_failed | S2 -112 % S4 -753 % S6 -250 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | e99bf21acb45 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | ddfce3b218fb | screen_failed | S2 -116886 % S4 -779241 % S6 -257150 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 9fad1f02bbff | screen_failed | S2 -28358 % S4 -189182 % S6 -74759 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 5ee63edfe693 | screen_failed | S2 -89141 % S4 -594271 % S6 -204043 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 41d6def72ce4 | screen_failed | S2 -8693 % S4 -58086 % S6 -19977 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 0043dcd4279f | screen_failed | S2 -86561 % S4 -577072 % S6 -199498 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 4cae86e6c49d | screen_failed | S2 -138892 % S4 -925947 % S6 -305564 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 2e83c8682bb0 | screen_failed | S2 -146928 % S4 -979518 % S6 -323241 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 072cc6ada6e9 | screen_failed | S2 -146893 % S4 -979287 % S6 -323165 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 92a327c40c4c | screen_failed | S2 -8454 % S4 -56356 % S6 -18634 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 28302409024c | screen_failed | S2 -421 % S4 -2806 % S6 -926 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 6d52cc5790fe | screen_failed | S2 -146636 % S4 -977573 % S6 -322599 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-044 | 48 | 5.40 | 7.90 | c0044 | 0/6 |
| c0050 | random-101 | 48 | -13.22 | 8.62 | c0083 | 0/6 |
| c0099 | random-142 | 48 | 5.53 | 9.05 | c0143 | 0/6 |

148 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0143**: random-142 (origin size, topology c6d2736dbf4e)

```
D1 D 0 pzn DSCH
C1 C pzp n2 4.7e-05
S1 S out pzn ctrl=G1
L1 L out n2 0.00822
G1 SYNC ton=4.31e-05s phase=-0.112 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.33 | 5.15 | 1.31e+05 | 0.00203 | 26.3 | 29.8 | ok | **FAIL** | **FAIL** | ok | ok |
| S2 | 2.03 | 7.23 | 1.06e+05 | 0.0021 | 40.9 | 47 | ok | **FAIL** | **FAIL** | ok | ok |
| S3 | 4.86 | 11.2 | 4.79e+05 | 0.00162 | 19.2 | 24.6 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 1.4 | 3.38 | 1.17e+05 | 0.00301 | 3.46 | 4.65 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 2.34 | 5.23 | 1.65e+05 | 0.00258 | 18.9 | 21.9 | ok | **FAIL** | **FAIL** | ok | ok |
| S6 | 1.94 | 4.36 | 2.71e+05 | 0.00222 | 19.1 | 21.5 | ok | **FAIL** | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 3.72 | 1.02e+05 | 0.00257 | 9.43 | 11.2 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H2 | 2.66 | 96.2 | 8.34e+04 | 0.00155 | 48.9 | 54.7 | ok | **FAIL** | **FAIL** | ok | ok |
| H3 | 5.71 | 2.05e+03 | 1.27e+06 | 0.00234 | 6.08 | 14 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 2.09 | 4.65 | 1.1e+05 | 0.00201 | 36.9 | 40.8 | ok | **FAIL** | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0143: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_max | 5.15 | <= 3.6 | -0.43 |
| search | S1 | ripple | 131 | <= 0.02 | -6541.23 |
| search | S2 | vout_max | 7.23 | <= 3.6 | -1.01 |
| search | S2 | ripple | 106 | <= 0.02 | -5290.03 |
| search | S3 | vout_max | 11.2 | <= 3.6 | -2.10 |
| search | S3 | ripple | 479 | <= 0.02 | -23938.75 |
| search | S4 | vout_min | 1.4 | >= 1.8 | -0.22 |
| search | S4 | ripple | 117 | <= 0.02 | -5825.60 |
| search | S5 | vout_max | 5.23 | <= 3.6 | -0.45 |
| search | S5 | ripple | 165 | <= 0.02 | -8239.15 |
| search | S6 | vout_max | 4.36 | <= 3.6 | -0.21 |
| search | S6 | ripple | 271 | <= 0.02 | -13551.07 |
| heldout | H1 | vout_min | 1.63 | >= 1.8 | -0.10 |
| heldout | H1 | vout_max | 3.72 | <= 3.6 | -0.03 |
| heldout | H1 | ripple | 102 | <= 0.02 | -5095.84 |
| heldout | H2 | vout_max | 96.2 | <= 3.6 | -25.71 |
| heldout | H2 | ripple | 83.4 | <= 0.02 | -4169.14 |
| heldout | H3 | vout_max | 2.05e+03 | <= 3.6 | -569.33 |
| heldout | H3 | ripple | 1.27e+03 | <= 0.02 | -63333.10 |
| heldout | H4 | vout_max | 4.65 | <= 3.6 | -0.29 |
| heldout | H4 | ripple | 110 | <= 0.02 | -5502.02 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3394 s |
| model calls | 60 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21062 s |
| simulation wall time | 3393 s |
| screening simulations | 2121 |
| screening wall time | 2278 s |
| value sizing wall time | 937 s |
| designs proposed / invalid / duplicate | 178 / 0 / 0 |
| structures / passed the screen | 178 / 3 |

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
