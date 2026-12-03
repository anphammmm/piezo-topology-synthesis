# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/uct/seed4`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 66f19d207c3d | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | f8203a1aade9 | screen_failed | S2 -36 % S4 -102 % S6 -70 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 9b4a5d9bf5eb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | a3b9822786a3 | screen_failed | S2 -190 % S4 -613 % S6 -285 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 8fc4d046407c | screen_failed | S2 -3 % S4 -9 % S6 -22 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 5791ae02a6a1 | screen_failed | S2 -270 % S4 -869 % S6 -410 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 3d69ee3dc74a | screen_failed | S2 -354 % S4 -1144 % S6 -520 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 261b78e221bc | screen_failed | S2 -28 % S4 -90 % S6 -41 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | d66626be72e0 | screen_failed | S2 -3 % S4 -10 % S6 -22 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | d94a55c0640b | screen_failed | S2 -277 % S4 -896 % S6 -407 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 07185d807083 | screen_failed | S2 -5044692 % S4 -16321063 % S6 -7418675 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | f682ab2e11bc | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 8f70dc0175fe | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | c0131258d355 | screen_failed | S2 -6652690 % S4 -21523407 % S6 -9783367 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | a7ad64e7d387 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 2a8288e42eb6 | screen_failed | S2 -190 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 48dd1d830555 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | b273768da33f | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 677a5d4f4d74 | screen_failed | S2 -148208 % S4 -479495 % S6 -229869 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 17cfa900614e | screen_failed |  | - | - | - | sim_failed |
| 7 | 3 | uct-021 | new_topology | cd3322718dbd | screen_failed | S2 -206 % S4 -668 % S6 -304 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 0b0588e71704 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 549444e1e756 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | ab31b2b62f2e | screen_failed | S2 -20 % S4 -66 % S6 -439 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 6d641522639b | screen_failed |  | - | - | - | sim_failed |
| 9 | 2 | uct-026 | new_topology | b8b859c75da6 | screen_failed | S4 -622 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | c18883768532 | screen_failed | S2 -225 % S4 -722 % S6 -336 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 1a9828687922 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 1f4f208ac007 | screen_failed | S2 -6655660 % S4 -21533017 % S6 -9787735 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 847bd0b0881c | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | f6389ac60498 | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 23674abdeca6 | screen_failed | S2 -64296 % S4 -208017 % S6 -97907 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | ff4356a15792 | screen_failed | S2 -57470 % S4 -184519 % S6 -88647 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 40eb9133f45d | screen_failed | S2 -494393 % S4 -1599507 % S6 -765389 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | aa2c2938eb31 | screen_failed | S2 -228 % S4 -739 % S6 -336 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 0a848f31a3c2 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 8e593f1a7ea8 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 7c7e7d1f0001 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | ab6a516382ea | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 86ed7d123890 | screen_failed | S2 -818 % S4 -2640 % S6 -1215 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | ad9ce486bc23 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 5749e7a5a20d | screen_failed | S2 -252 % S4 -807 % S6 -795 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | fb529ecfc235 | screen_failed | S2 -29284 % S4 -94743 % S6 -43065 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | c67d7711e9ea | screen_failed | S2 -256 % S4 -852 % S6 -778 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 297af2f1fbdd | screen_failed | S2 -3203289 % S4 -10363581 % S6 -4875936 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 5fd77dcb4aaa | screen_failed | S2 -1124219 % S4 -3637179 % S6 -2060042 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 31a979658e9a | screen_failed | S2 -20 % S4 -64 % S6 -438 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | fddeefdfc394 | screen_failed | S2 -192 % S4 -621 % S6 -283 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 0c223063a061 | screen_failed | S2 -3630287 % S4 -11745045 % S6 -5338657 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 2b9fe6b36f9f | screen_failed | S2 -119466 % S4 -386508 % S6 -184276 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | be7b8250d4a0 | screen_failed | S2 -38 % S4 -124 % S6 -57 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 298acca65b00 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | c761d9b1604a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 2dba4ac3b815 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 51f937084485 | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 3de409208138 | screen_failed | S2 -218 % S4 -705 % S6 -321 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 6f028aca5597 | screen_failed | S2 -34 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 1dc6c6b17d40 | screen_failed | S2 -153900 % S4 -497913 % S6 -226324 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 2f07dc77200d | screen_failed | S2 -3955085 % S4 -12795862 % S6 -6257814 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 548debdcaf7b | screen_failed | S2 -248 % S4 -804 % S6 -365 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | ffec84cceba0 | screen_failed | S2 -4558155 % S4 -14746972 % S6 -6703310 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 6c92eace3773 | screen_failed | S2 -356195 % S4 -1152393 % S6 -632604 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 046c4ca2230a | screen_failed | S2 -995 % S4 -3056 % S6 -1480 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | be9bfb3550f7 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | dfa203b2623b | screen_failed | S2 -247 % S4 -784 % S6 -750 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 35baca767a40 | screen_failed | S2 -695 % S4 -2312 % S6 -1146 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 5998da886bdd | screen_failed | S2 -4184926 % S4 -13539466 % S6 -6339903 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | bd9d66209362 | screen_failed | S2 -2 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | f189f76e2694 | screen_failed | S2 -173 % S4 -594 % S6 -257 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 0b493580541a | screen_failed | S2 -1503803 % S4 -4865244 % S6 -2321658 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 8d4b526d69a8 | screen_failed | S2 -5222916 % S4 -16897670 % S6 -7680759 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 732a6e41c0c3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 6bedd08f2ef4 | screen_failed | S2 -6573466 % S4 -21267119 % S6 -9666883 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 0b05ea72fcfb | screen_failed | S2 -4758150 % S4 -15394015 % S6 -6997896 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | ae943762de71 | screen_failed | S2 -2940 % S4 -9560 % S6 -4806 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | a5501a90b570 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | f9e074b97001 | screen_failed | S2 -13 % S4 -30 % S6 -15 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | d52024083744 | screen_failed | S2 -6551498 % S4 -21196021 % S6 -9634555 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | af80ec3b95b8 | screen_failed | S2 -194 % S4 -626 % S6 -302 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | dccd71784fee | screen_failed | S2 -194 % S4 -628 % S6 -303 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 427be165c8ca | screen_failed | S2 -257 % S4 -832 % S6 -379 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 01489dc996ba | screen_failed | S2 -41 % S4 -113 % S6 -57 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | d8be766040fa | screen_failed |  | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 675863fde881 | screen_failed | S2 -651 % S4 -2102 % S6 -988 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 292e50bf6bff | screen_failed | S2 -38 % S4 -110 % S6 -54 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | f6bb23d7a036 | screen_failed | S2 -11 % S4 -39 % S6 -51 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 5274932072cd | screen_failed | S2 -204 % S4 -665 % S6 -301 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 7e1478ce248b | screen_failed | S2 -194 % S4 -631 % S6 -304 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 3d1f3485fb3d | screen_failed | S2 -3378 % S4 -10705 % S6 -6485 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 4fc309cf496e | screen_failed | S2 -1044 % S4 -3375 % S6 -1577 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 46acba34fed0 | screen_failed | S2 -5289345 % S4 -17112544 % S6 -8010251 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 238ed0fb4865 | screen_failed | S2 -3218222 % S4 -10411895 % S6 -4898602 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 48d34d488684 | screen_failed | S2 -286 % S4 -922 % S6 -423 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 8dc6e6cb4a8a | screen_failed | S2 -190 % S4 -616 % S6 -281 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 83c3512da8dc | screen_failed | S2 -36 % S4 -102 % S6 -70 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 438057b352cd | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 8fd4da807949 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 5417fb6cb562 | screen_failed | S2 -210 % S4 -681 % S6 -712 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 29150c56b1d8 | screen_failed | S2 -890 % S4 -2878 % S6 -1345 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | a378759887f3 | screen_failed | S2 -6639089 % S4 -21479405 % S6 -9763366 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 0c928d0939f6 | screen_failed | S2 -210 % S4 -680 % S6 -701 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | feac2b34120a | screen_failed | S2 -545 % S4 -1765 % S6 -802 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 89311af3f71a | screen_failed | S2 -224 % S4 -728 % S6 -336 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 400c946499ac | screen_failed | S2 -1691 % S4 -5473 % S6 -2504 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | c002679a8b25 | screen_failed | S2 -202 % S4 -676 % S6 -301 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 4ced2e84ea24 | screen_failed | S2 -223 % S4 -722 % S6 -328 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | bc6e3057696b | screen_failed | S2 -794702 % S4 -2571094 % S6 -1168679 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 28738b9b5a56 | screen_failed | S2 -57 % S4 -184 % S6 -84 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | ef8149c5b24d | screen_failed | S2 -18313 % S4 -59249 % S6 -27223 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | bf80d5a4ede5 | screen_failed | S2 -238 % S4 -749 % S6 -348 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 7d9964a2dc80 | screen_failed | S2 -95754 % S4 -309791 % S6 -140831 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 327435b57bf7 | screen_failed | S2 -6717872 % S4 -21734292 % S6 -9879224 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 06aada9c5153 | screen_failed | S2 -6662247 % S4 -21554330 % S6 -9797423 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 2dfd68a2c279 | screen_failed | S2 -5181424 % S4 -16763406 % S6 -7847163 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | a5ebc163d6c6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 42bb6e035699 | screen_failed | S2 -3916 % S4 -12668 % S6 -5758 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 23d3fdfb600c | screen_failed | S2 -2307758 % S4 -7466276 % S6 -3514912 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | f9c9491332b4 | screen_failed | S2 -5344790 % S4 -17291967 % S6 -8094222 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 6448a8c81f14 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 3d00944284a3 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | ba34865bbcb0 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 25fa8ed39c98 | screen_failed | S2 -326 % S4 -1055 % S6 -481 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 6127572db6f3 | screen_failed | S2 -2 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 47991d854ced | screen_failed | S2 114 % S4 -394 % S6 284 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | ee1b1cbe4346 | screen_failed | S2 -191 % S4 -618 % S6 -299 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | cbfeb0b9fbf1 | screen_failed | S2 -195 % S4 -632 % S6 -304 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 489f2fa257bb | screen_failed | S2 -233 % S4 -753 % S6 -734 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | d52a390c8d60 | screen_failed | S2 -188 % S4 -613 % S6 -278 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 4fdfb3164fd5 | screen_failed | S2 -35 % S4 -114 % S6 -52 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 36ad34e83878 | screen_failed | S2 -6535337 % S4 -21143737 % S6 -9610804 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 70b0d379947a | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 1677660f6f44 | screen_failed | S2 -6136955 % S4 -19854854 % S6 -9024933 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 2744c34edf31 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 20c15213afa7 | screen_failed | S2 -210 % S4 -678 % S6 -418 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | ff8cf863345c | screen_failed | S2 -4060 % S4 -13138 % S6 -6058 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 44cb8dac6a99 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 7515b1c5f51c | screen_failed | S2 1 % S4 1 % S6 -16 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 9a28de3bc7c5 | screen_failed | S2 -1116 % S4 -4254 % S6 -2180 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | fc227b48d7e3 | screen_failed | S2 -6732212 % S4 -21780687 % S6 -9900312 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | f21fd98f4fef | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 430bde3909ee | screen_failed | S2 -3434 % S4 -11119 % S6 -5052 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | bef7a51873f3 | screen_failed | S2 -10 % S4 -30 % S6 -32 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 25f490d95ac9 | screen_failed | S2 -190 % S4 -613 % S6 -282 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 4c86c6b01aeb | screen_failed | S2 -190 % S4 -614 % S6 -281 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | fa06ca784812 | screen_failed | S2 -1145094 % S4 -3703806 % S6 -2097621 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 1d4be1f8cd61 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 93d08d861702 | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 1705cd037331 | screen_failed | S2 -4508 % S4 -14586 % S6 -7355 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | cba4999f3dc2 | screen_failed | S2 -1941 % S4 -6280 % S6 -2854 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 32c48f803442 | screen_failed | S2 -126911 % S4 -410590 % S6 -439415 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 5ddbbf8f5e16 | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | f9884a29c299 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 8e3d6502de9a | screen_failed | S2 -192 % S4 -620 % S6 -299 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | cd8f826a1670 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | c3f715e6eed7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 3c98bdc5165b | screen_failed | S2 -3 % S4 -9 % S6 -1 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | cce341f37aed | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 44216aa273e5 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | aeae5abe8626 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | f2067dc36e7b | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 936756405855 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | aab60f2a3e7f | screen_failed | S2 -803 % S4 -1219 % S6 -1199 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 11f8809d062c | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | a7f1a939fab7 | screen_failed | S2 -712 % S4 -2304 % S6 -1104 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | df409cc2bfbd | screen_failed | S2 -193 % S4 -629 % S6 -285 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | b1fe83a3602e | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 4d9207adf2a2 | screen_failed | S2 -8855 % S4 -28654 % S6 -13041 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | d86e522c0379 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | db6cf4f08c92 | screen_failed | S2 -192 % S4 -623 % S6 -283 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 6bf6d8e1c57d | screen_failed | S2 -2872663 % S4 -9293911 % S6 -4720856 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 403f7f5d4f34 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | c61a29371e2f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 02727169c706 | screen_failed | S2 -6597062 % S4 -21343435 % S6 -9701561 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 474f16480954 | screen_failed | S2 -1129 % S4 -3658 % S6 -1728 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 6e50402b98a6 | screen_failed | S2 -4072301 % S4 -13175093 % S6 -6131291 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 96adb0235719 | screen_failed | S2 -27972 % S4 -90483 % S6 -47513 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | e6332d29528b | screen_failed | S2 -151553 % S4 -490319 % S6 -235034 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | d85bada98c86 | screen_failed | S2 -3791107 % S4 -12265348 % S6 -5575158 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | d83dd5401915 | screen_failed | S2 -220 % S4 -716 % S6 -324 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | fbe02ea585f4 | screen_failed | S2 -3 % S4 -11 % S6 -4 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 2dd1710d90a7 | screen_failed | S2 -244 % S4 -788 % S6 -358 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 03a9c4197572 | screen_failed | S2 -706 % S4 -2285 % S6 -1038 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 9cf99d960041 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 8e3cc4fc4fd3 | screen_failed | S2 -2072 % S4 -6689 % S6 -3049 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | b44fab3da514 | screen_failed | S2 -192 % S4 -620 % S6 -281 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | cc2d622b4980 | screen_failed | S2 -59848 % S4 -193627 % S6 -88012 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 55e3f204c9b4 | screen_failed | S2 -625639 % S4 -2023988 % S6 -1187177 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 0d4951a2f8b2 | screen_failed | S2 -190 % S4 -614 % S6 -280 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 17ce56208482 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | d44f167150c0 | screen_failed | S2 -9477 % S4 -30369 % S6 -14296 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 3f40ace0e8cb | screen_failed | S2 -190 % S4 -613 % S6 -282 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 76e6ba3fa429 | screen_failed | S2 -3 % S4 -11 % S6 -23 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | fbec785fef32 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 34617ddabb80 | screen_failed | S2 -4589734 % S4 -14849141 % S6 -6749610 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 5e59812e2f9f | screen_failed | S2 -372500 % S4 -1205148 % S6 -570306 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 7920bd7e2a9a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 1a3109dc3bf3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 004c36794786 | screen_failed | S2 -40 % S4 -123 % S6 -81 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | d4f1307c0a7c | screen_failed | S2 -15385 % S4 -49712 % S6 -85105 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | e1c5759a548e | screen_failed | S2 -8099 % S4 -26203 % S6 -11910 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 533cfdded62f | screen_failed | S2 -8350 % S4 -27016 % S6 -12297 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 20b30a173a75 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 7a16fb914856 | screen_failed | S2 -26 % S4 -84 % S6 -39 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | b7ba0e178d35 | evaluated | S2 977 % S4 1648 % S6 1497 % | c0001 | 0/6 | -5.70 | pinned |
| 69 | 1 | uct-205 | new_topology | 6b89044ee3ab | screen_failed | S2 -20 % S4 -66 % S6 -424 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 7e2d53b76d15 | screen_failed | S2 -3 % S4 -9 % S6 -56 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 6ce7a79bf3a0 | screen_failed |  | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 0c61ee3bd247 | screen_failed | S2 -606 % S4 -1959 % S6 -891 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 22508c67443c | screen_failed | S2 -1141795 % S4 -3694043 % S6 -2093005 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 040f704f6f3d | screen_failed | S2 -2 % S4 -8 % S6 -22 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 843241280e84 | screen_failed | S2 -3 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | d69d0ebb5485 | screen_failed | S2 -1971 % S4 -6376 % S6 -2898 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 48eb0be60387 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 99cedfa5d106 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | fdef5614fc45 | screen_failed | S2 -6468135 % S4 -20926320 % S6 -9511965 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 9d9cc5f029c2 | screen_failed | S2 -3891275 % S4 -12589423 % S6 -5994907 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 32e1a27f7861 | screen_failed |  | - | - | - | sim_failed |
| 73 | 2 | uct-218 | new_topology | 0968c32a4ff6 | screen_failed | S2 -192 % S4 -620 % S6 -298 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 334c98843cc6 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 744da6ccca8f | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 590cd679f078 | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 2f792c934686 | screen_failed | S2 -6308486 % S4 -20409806 % S6 -9277186 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 1ca8a7d77f1e | screen_failed | S2 -3031880 % S4 -9809023 % S6 -4615467 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 0ff15c468212 | screen_failed | S2 -190 % S4 -613 % S6 -281 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 5a743f0a9386 | screen_failed | S2 -6562795 % S4 -21232573 % S6 -9651170 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 38beac896dd0 | screen_failed | S2 -179 % S4 -592 % S6 -267 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | fd30485ee313 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | cdf90888fa1e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | e46e3caaeda4 | screen_failed | S2 0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 220b76055c38 | screen_failed | S2 -1892 % S4 -6138 % S6 -2783 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | 160e3526e026 | screen_failed | S2 -10300 % S4 -33325 % S6 -15164 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 570a0c20a314 | screen_failed | S2 -5167717 % S4 -16719086 % S6 -7599587 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | 3659ff0570e4 | screen_failed | S2 -47996 % S4 -155281 % S6 -70972 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | be923cd99c64 | screen_failed | S2 -6730347 % S4 -21774651 % S6 -9897569 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | 2e80e1a15011 | screen_failed | S2 -121513 % S4 -393129 % S6 -178696 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | 3659e8dd62b1 | screen_failed | S2 -10067 % S4 -32567 % S6 -14807 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | 53343b6ba087 | screen_failed | S2 -44 % S4 -127 % S6 -64 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | f332e74562b8 | screen_failed | S2 -6670332 % S4 -21580487 % S6 -9809312 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 72c9d3b20acd | screen_failed | S2 -292 % S4 -944 % S6 -429 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | ad3b56bd99b5 | screen_failed | S2 -3653 % S4 -11846 % S6 -6116 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | 512579927cdf | screen_failed | S2 -192 % S4 -621 % S6 -300 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | c646cfaf6a22 | screen_failed | S2 -3175011 % S4 -10270732 % S6 -4832745 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | edbc6f57c184 | screen_failed | S2 -194 % S4 -623 % S6 -284 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | c1b42e7e9e2e | screen_failed | S2 -220 % S4 -717 % S6 -324 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 64268580e19d | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | 4acecb0ccfbb | screen_failed | S2 -2332 % S4 -7338 % S6 -3558 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | ae534043ba30 | screen_failed | S2 -5526213 % S4 -17878923 % S6 -8126783 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | dd0d3c5d0cc8 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | 2993490fc874 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | 91e74fc4d25f | screen_failed | S2 -244 % S4 -793 % S6 -360 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | fd5838854e66 | screen_failed | S2 -45 % S4 -132 % S6 -65 % | - | - | - | underpower |
| 84 | 3 | uct-252 | new_topology | 2831005d3565 | screen_failed | S2 -5950 % S4 -19243 % S6 -9176 % | - | - | - | underpower |
| 85 | 1 | uct-253 | new_topology | 0f05df3153ea | screen_failed |  | - | - | - | sim_failed |
| 85 | 2 | uct-254 | new_topology | f2e373869019 | screen_failed | S2 -2308 % S4 -6921 % S6 -3710 % | - | - | - | underpower |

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
| 85 | 1 | 0 | - |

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
| wall time | 2832 s |
| model calls | 85 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15556 s |
| simulation wall time | 2830 s |
| screening simulations | 2997 |
| screening wall time | 2624 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 254 / 0 / 0 |
| structures / passed the screen | 254 / 1 |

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
