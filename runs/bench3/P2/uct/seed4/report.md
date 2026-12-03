# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/uct/seed4`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 66f19d207c3d | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | f8203a1aade9 | screen_failed | S2 -9 % S4 -34 % S6 -19 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 9b4a5d9bf5eb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | a3b9822786a3 | screen_failed | S2 -123 % S4 -577 % S6 -272 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 8fc4d046407c | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 5791ae02a6a1 | screen_failed | S2 -17 % S4 -78 % S6 -38 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 3d69ee3dc74a | screen_failed | S2 -35 % S4 -166 % S6 -78 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 261b78e221bc | screen_failed | S2 -4 % S4 -19 % S6 -9 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | d66626be72e0 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | d94a55c0640b | screen_failed | S2 -24 % S4 -114 % S6 -53 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 07185d807083 | screen_failed | S2 -741862 % S4 -3486753 % S6 -1632098 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | f682ab2e11bc | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 8f70dc0175fe | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | c0131258d355 | screen_failed | S2 -978336 % S4 -4598181 % S6 -2152340 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | a7ad64e7d387 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 2a8288e42eb6 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 48dd1d830555 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | b273768da33f | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 677a5d4f4d74 | screen_failed | S2 -27067 % S4 -127215 % S6 -60538 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 17cfa900614e | screen_failed |  | - | - | - | sim_failed |
| 7 | 3 | uct-021 | new_topology | cd3322718dbd | screen_failed | S2 -14 % S4 -64 % S6 -30 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 95470887087b | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 9d435a3898c7 | screen_failed | S2 -8 % S4 -55 % S6 -10 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | b60d8454a871 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 71a5bad4a5c7 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 3eb7e8df030d | screen_failed | S2 -21 % S4 -93 % S6 -79 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 4153219fc881 | screen_failed | S2 -12 % S4 -55 % S6 -28 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | eebeef4f7318 | screen_failed | S2 -6961 % S4 -32716 % S6 -14956 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | d8fb1b04f54d | screen_failed | S2 -1554 % S4 -7304 % S6 -3573 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 7765c4e31815 | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 2de67127517a | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | baa9049ebcd5 | screen_failed | S2 -260 % S4 -1234 % S6 -579 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 815357dd6f07 | screen_failed | S2 -12 % S4 -59 % S6 -30 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 4d958b4773e5 | screen_failed | S2 -2432 % S4 -11430 % S6 -5352 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | daa0a5025dd2 | screen_failed | S2 -17 % S4 -78 % S6 -37 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 7ab16b0dfefd | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 6fd2fa78373a | screen_failed | S2 -125 % S4 -590 % S6 -276 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | c1e5e8f05024 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | a590250ace25 | screen_failed | S2 -16 % S4 -75 % S6 -36 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 7074f035f53c | screen_failed | S2 -1987 % S4 -9302 % S6 -4676 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 7656899b695e | screen_failed | S2 -53 % S4 -248 % S6 -116 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 26c839c14b4a | screen_failed | S2 -3 % S4 -16 % S6 -7 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | af281fac95a2 | screen_failed | S2 -20 % S4 -85 % S6 -42 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 155a056c5607 | screen_failed | S2 -13 % S4 -63 % S6 -31 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 752bb6d14fb9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 7f3c888f16ba | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 85c2ac8db100 | screen_failed | S2 -972084 % S4 -4568796 % S6 -2138585 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | eb70f53ed566 | screen_failed | S2 -92 % S4 -432 % S6 -212 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 9aca54f83405 | screen_failed | S2 -11494 % S6 -24629 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | d123cdcf7d48 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | f8306edb5242 | screen_failed | S2 -27518 % S4 -129333 % S6 -61546 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 20d4974a156d | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | a50e66fd7dbc | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 70f1e0265247 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 6739c21cc000 | screen_failed | S2 -11625 % S4 -54632 % S6 -25883 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 09457286e193 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 0d64a7bdf060 | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | ceec49f553c0 | screen_failed | S2 -21 % S4 -85 % S6 -75 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 45e87da51001 | screen_failed | S2 -4183 % S4 -19374 % S6 -9363 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 0cd2bf91c145 | screen_failed | S2 -61 % S4 -235 % S6 -123 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 15f3deb74007 | screen_failed |  | - | - | - | sim_failed |
| 21 | 2 | uct-062 | new_topology | 65c39d2dac23 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 6a2315907049 | screen_failed | S2 -1393 % S4 -6549 % S6 -2261 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 11cc5e1e68ac | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | d3bfbc905791 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | d93cfc1c8201 | screen_failed | S2 -14 % S4 -69 % S6 -66 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 5d793cd93a91 | screen_failed | S2 -1 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 16332cd9e819 | screen_failed | S2 -4341 % S4 -20367 % S6 -9628 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 1b1c2745cf23 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | a1688ebfb067 | screen_failed | S2 -1 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | c21ac641bf6d | screen_failed | S2 -663756 % S4 -3119652 % S6 -1460264 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | b0e4d274978f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 2837e37a5a95 | screen_failed | S2 -731 % S4 -2960 % S6 -1642 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | b198cfe42f6a | screen_failed | S2 -31 % S4 -145 % S6 -69 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 7fa77faa15dd | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 4397254f4c6f | screen_failed | S2 -937982 % S4 -4408514 % S6 -2063560 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 07af15ca308b | screen_failed | S2 -15 % S4 -72 % S6 -34 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 5a9c394bcdb7 | screen_failed | S2 -20 % S4 -89 % S6 -44 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | ef75c2684b70 | screen_failed | S2 -820493 % S4 -3856317 % S6 -1844251 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 181ccacf3efc | screen_failed | S2 -12 % S4 -55 % S6 -27 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 194d0355cdeb | screen_failed | S2 -3371 % S4 -15845 % S6 -7424 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | d484442c7b79 | screen_failed | S2 -12 % S4 -55 % S6 -27 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 20ab50e6a932 | screen_failed | S2 -13 % S4 -59 % S6 -28 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | b0e678886710 | screen_failed | S2 -976664 % S4 -4590306 % S6 -2148659 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 1a1feb9a085b | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | e2ba091a7cd3 | screen_failed | S2 -741498 % S4 -3485039 % S6 -1652462 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 5baedf6ba706 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | aa3f71a3de5f | screen_failed | S2 -29 % S4 -134 % S6 -64 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 58d396d2c308 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 706fadf7113c | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 06164eaa5cdd | screen_failed | S2 -21697 % S4 -101978 % S6 -47735 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 9c0166fa6c5f | screen_failed | S4 -208 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | ce93681c36e9 | screen_failed | S2 -11 % S6 -24 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 6ab65ec934a5 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | e2a30ce798bb | screen_failed | S2 -13 % S4 -63 % S6 -37 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 6d8d272089d3 | screen_failed | S2 -11 % S4 -54 % S6 -28 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 6c26b152a99f | screen_failed | S2 -944701 % S4 -4440093 % S6 -2078341 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 1f69c21f2d46 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | a775725c5aa2 | screen_failed | S2 -975553 % S4 -4585100 % S6 -2146217 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | c5974ea8f477 | screen_failed | S2 -66555 % S4 -312808 % S6 -146421 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | b70fc61f2569 | screen_failed | S2 -189 % S4 -895 % S6 -428 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 4418413951b4 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 00513946997a | screen_failed | S4 -52 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 3849b6425362 | screen_failed | S2 -10 % S4 -48 % S6 -23 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | af6ef1a5361e | screen_failed | S2 -159216 % S4 -748315 % S6 -350275 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 253c7dca3018 | screen_failed | S2 -190348 % S4 -894474 % S6 -407878 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 17f13f98652c | screen_failed | S2 -4365 % S4 -20513 % S6 -9711 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 99ba2f6f483d | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 09b6a63fdf4e | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 1a450884ce47 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 90cd291886d4 | screen_failed | S2 -12 % S4 -57 % S6 -30 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 336772e12b2d | screen_failed | S2 -33 % S4 -157 % S6 -73 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | ecab67fc9595 | screen_failed | S2 -5045 % S4 -23708 % S6 -11244 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | fce600dbf4c8 | screen_failed | S2 -574939 % S4 -2702212 % S6 -1298288 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 04275756b48c | screen_failed | S2 -23 % S4 -108 % S6 -51 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 16cc6b652ccb | screen_failed | S2 -15 % S4 -69 % S6 -34 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 486e1a4bd785 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | f01e3fde0328 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | cf6304f18f1d | screen_failed | S2 -1222 % S4 -5744 % S6 -2714 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | b1aa230ea34c | screen_failed | S2 -416 % S4 -1955 % S6 -958 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 04a5a1956820 | screen_failed | S2 -137016 % S4 -643975 % S6 -301435 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 85ab08e43f3a | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | a7bfa01e3fb3 | screen_failed | S2 -973402 % S4 -4574988 % S6 -2141484 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 8905d0f1768c | screen_failed | S2 -823073 % S4 -3868445 % S6 -1810768 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 13efaf45d366 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 07429ac9eecf | screen_failed | S2 -820506 % S4 -3856379 % S6 -1844303 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | b2436369b2e7 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 4972c1d2d128 | screen_failed | S2 -978743 % S4 -4600093 % S6 -2153236 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 11d821fa4371 | screen_failed | S2 -785816 % S4 -3693333 % S6 -1751098 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | c2ab30872507 | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 237f43143555 | screen_failed | S2 -6639 % S4 -31204 % S6 -14720 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 9420a24a5106 | screen_failed | S2 -5038 % S4 -23679 % S6 -11013 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 6ebea19b5489 | screen_failed | S2 -979086 % S4 -4601705 % S6 -2153990 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 540a8a78375d | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | c464b8e443bf | screen_failed | S2 -944265 % S4 -4438060 % S6 -2077383 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | e70118856fb7 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | d0e679546094 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 7a7a534d71c2 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 42887bc357de | screen_failed | S2 -15 % S4 -61 % S6 -32 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 42a2a894d517 | screen_failed | S2 -17 % S4 -77 % S6 -36 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 0a242ffb7436 | screen_failed | S2 -9283 % S4 -43277 % S6 -33185 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | dd00038478c7 | screen_failed | S2 -32199 % S4 -151334 % S6 -76330 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 5bd001f243fc | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | f86e67db9d24 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | aa16fc257a52 | screen_failed | S2 -596705 % S4 -2804512 % S6 -1348195 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 465953c9220e | screen_failed | S2 -48928 % S4 -229960 % S6 -107643 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 7efb5877c185 | screen_failed | S2 -619498 % S4 -2911641 % S6 -1392532 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | d219b0d06fe3 | screen_failed | S2 -29436 % S4 -138347 % S6 -70668 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 8b9332f89b4b | screen_failed | S2 -1797 % S4 -8445 % S6 -3922 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 15fecd43262f | screen_failed |  | - | - | - | sim_failed |
| 51 | 1 | uct-151 | new_topology | f2847f5dd3bd | screen_failed | S2 -3771 % S4 -17722 % S6 -8474 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | cb754b9b58a4 | screen_failed | S2 -607767 % S4 -2856506 % S6 -1354734 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 675448bff105 | screen_failed |  | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 22ff0336ca88 | screen_failed | S2 -573 % S4 -2691 % S6 -1411 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | def6602e1d3a | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 5e2c2ba16d07 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 025827e31416 | screen_failed | S2 -59 % S4 -276 % S6 -131 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 2b3fd792a11d | screen_failed | S2 -923 % S4 -4340 % S6 -2059 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 5a33ab68a38b | screen_failed | S2 -779749 % S4 -3664818 % S6 -1737594 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 0555cb515bee | evaluated | S2 227 % S4 425 % S6 377 % | c0001 | 0/6 | -5.47 | pinned |
| 54 | 2 | uct-161 | new_topology | 8a671927abce | screen_failed | S2 -18 % S4 -82 % S6 -39 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 613083c7d44a | screen_failed | S2 -74092 % S4 -348166 % S6 -177399 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 287316373727 | screen_failed | S2 -75 % S4 -678 % S6 -296 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 8be7e196e10f | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 91b651148cd8 | screen_failed | S2 -536002 % S4 -2519206 % S6 -1188579 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 8a1ec0127ffe | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 2fa9215a5857 | screen_failed | S2 -23 % S4 -107 % S6 -51 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 603e70b18459 | screen_failed | S2 -13 % S4 -60 % S6 -28 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 57931647b70d | screen_failed | S2 -154279 % S4 -725111 % S6 -330879 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 0dfe093dea6c | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | c330ab234711 | screen_failed | S2 -951825 % S4 -4473576 % S6 -2094014 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 8fdc73e1e5a1 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 48628a98022e | screen_failed | S2 -788519 % S4 -3706037 % S6 -1734741 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 64e7b93e3e3b | screen_failed | S2 -498054 % S4 -2340854 % S6 -1119237 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | c245928f6bd2 | screen_failed | S2 -17 % S4 -81 % S6 -73 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 0f7c541f9f5d | screen_failed | S2 -722036 % S4 -3393570 % S6 -1609133 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 998c937b14d7 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 28615e2e9dd7 | screen_failed | S2 -11 % S4 -58 % S6 -27 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | c56ed2443957 | screen_failed | S2 -34 % S4 -160 % S6 -75 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | a7d8ceaa0eb0 | screen_failed | S2 -190839 % S4 -896943 % S6 -408975 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 23a9b35eae9d | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 37611cc0f01c | screen_failed | S2 -78 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 62c589a0a1d7 | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 1acaf65a929d | screen_failed | S2 -632075 % S4 -2970753 % S6 -1394983 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | bea4e2c178cf | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | e5a7382d6a5c | screen_failed | S2 -205614 % S4 -966388 % S6 -440646 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 0a9a3a3b5f8d | screen_failed | S2 -411 % S4 -1932 % S6 -904 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 0906ca16d522 | screen_failed | S2 -2 % S4 -7 % S6 -5 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | eb4a2d92a774 | screen_failed | S2 -461 % S4 -1869 % S6 -1009 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 70234d8a8ab4 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 8504428681f7 | screen_failed | S2 -8755 % S4 -41147 % S6 -19499 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 903c8b96a440 | screen_failed | S2 -23 % S4 -108 % S6 -54 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 0a2bde9fddc4 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 1435399e9716 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 8e2b4406ecc2 | screen_failed | S2 -1 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 42f27b6e208c | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | e78e86399573 | screen_failed | S2 -362 % S4 -1702 % S6 -797 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 8627e8dead89 | screen_failed | S2 -11 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | cf36a6af154b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | b47372720e02 | screen_failed | S2 -911224 % S4 -4282759 % S6 -2004699 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 4d5b2c417f40 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 0dc9c71b9496 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 70568dfcd7f9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | a41fb7ef4152 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 480b28334eb3 | screen_failed | S2 -17 % S4 -81 % S6 -38 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | d6f815290d7e | screen_failed | S2 -889772 % S4 -4181931 % S6 -1976911 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 0cf1c6c71276 | screen_failed | S2 -30 % S4 -139 % S6 -67 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | da33ebdb5cee | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 13d61d3cc745 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 486434ab848e | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | d0d0963a020a | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | ec4e745099bc | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 9c7525796a8f | screen_failed | S2 -946229 % S4 -4447277 % S6 -2081704 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 66b3a53461ed | screen_failed | S2 -12 % S4 -57 % S6 -41 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 13c6db26e406 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | fb8275431ff8 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | d29852e6d046 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 4f5019741ff2 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 8e0de5115bdb | screen_failed | S2 -880997 % S4 -4140687 % S6 -1957427 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 1519e60c7919 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 3d271d56ce58 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | e626e0bfabab | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 292a5ede0423 | screen_failed | S2 -823344 % S4 -3869716 % S6 -1811374 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 995407e52c80 | screen_failed |  | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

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

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3794 s |
| model calls | 75 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2849 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20831 s |
| simulation wall time | 3792 s |
| screening simulations | 2673 |
| screening wall time | 3613 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 224 / 0 / 0 |
| structures / passed the screen | 224 / 1 |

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
