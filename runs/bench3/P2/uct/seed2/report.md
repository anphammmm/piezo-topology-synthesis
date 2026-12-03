# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/uct/seed2`. Stop reason: **time_budget**. Selected design: **c0011** (uct-071).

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
| 1 | 1 | uct-001 | new_topology | 443bccbe503f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | e2ef884aef10 | screen_failed | S2 -671330 % S4 -3155253 % S6 -1508584 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | c56953845ed1 | screen_failed | S2 -476 % S4 -2032 % S6 -1107 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 116b469a6781 | screen_failed | S2 -563 % S4 -2645 % S6 -1238 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 48b0b7d2202c | screen_failed | S2 -1 % S4 -5 % S6 -23 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | be643e8a26a2 | screen_failed | S2 -16 % S4 -76 % S6 -36 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 21ad173bb8b6 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 8da79a052752 | screen_failed |  | - | - | - | sim_failed |
| 3 | 3 | uct-009 | new_topology | c2a6a572f314 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 6b11487a9c2b | screen_failed | S2 -841081 % S4 -3953081 % S6 -1868796 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 30b87fa0a649 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 10dbe7c73555 | screen_failed | S2 -193171 % S4 -907907 % S6 -414042 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | bb591a63385a | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 0068623b14be | screen_failed |  | - | - | - | sim_failed |
| 5 | 3 | uct-015 | new_topology | f6248216f267 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | e5a6949f4a2c | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | ad63d8ee4a19 | screen_failed | S2 -120 % S4 -565 % S6 -265 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 44ccac686e18 | screen_failed | S2 -404548 % S4 -1901381 % S6 -890007 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | abfc984fd5fd | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 348c851df64e | screen_failed | S2 -916195 % S4 -4306114 % S6 -2015629 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 1c3c2b156dd7 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | dab99f361428 | screen_failed | S2 -1377 % S4 -6472 % S6 -3032 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 37cee2616cab | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 7074461baa9b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | d67a1e5e18c6 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 9323a43dfa60 | screen_failed | S2 -12 % S4 -58 % S6 -63 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 4de7f519b671 | screen_failed | S2 4 % S4 6 % S6 9 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | f70cc421355b | screen_failed | S2 -433 % S4 -1744 % S6 -894 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 527877a82d21 | screen_failed |  | - | - | - | sim_failed |
| 10 | 3 | uct-030 | new_topology | 1368d707f1bb | screen_failed | S2 -783352 % S4 -3681754 % S6 -1745614 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 613116ff18fa | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 6c2c6be1cf0c | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 51aeefa70fb5 | screen_failed | S2 -765471 % S4 -3597711 % S6 -1684035 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 24a25cf6f593 | screen_failed | S2 -93 % S4 -437 % S6 -205 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 1b9105f34bc2 | screen_failed | S2 -2 % S4 -7 % S6 -38 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 8089198bb1e1 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | b7affea75168 | screen_failed | S2 -847708 % S4 -3984227 % S6 -1864957 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 7ac50127a2ca | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | c745bee9f4d6 | screen_failed | S2 -302 % S4 -1152 % S6 -640 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 3f3b5e8474c3 | screen_failed | S2 -150532 % S4 -707538 % S6 -340680 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | c450f6d2ddb9 | screen_failed | S2 -44 % S4 -152 % S6 -86 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | db31bc7cdff2 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 457de48ddda6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | fd7e5fb8404a | screen_failed | S2 -767799 % S4 -3608649 % S6 -1727847 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 9eef6a086b3d | screen_failed | S2 -799491 % S4 -3757619 % S6 -1776452 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 3c28bab19b8d | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 1df352f6c0e5 | screen_failed | S2 -954919 % S4 -4488120 % S6 -2100822 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 5bf80f682aa8 | screen_failed | S2 -1527 % S4 -7175 % S6 -3401 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | feb908cce30d | evaluated | S2 143 % S4 672 % S6 620 % | c0001 | 0/6 | -19.07 | sim_failed / pinned |
| 17 | 2 | uct-050 | new_topology | 7fa53efc0fe1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 27f9c1f6a33f | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | a5537220c015 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | b35a6affcb3a | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 2c9961de3641 | screen_failed | S6 -745 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | ff0c70349ab9 | screen_failed | S2 -188566 % S4 -886258 % S6 -404123 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | efd9f8ad00aa | screen_failed | S2 -2 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | a594b37067c1 | screen_failed | S2 -741431 % S4 -3484728 % S6 -1653596 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 167359361492 | screen_failed | S2 -192982 % S4 -907014 % S6 -413569 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 9aa7ecb0fabf | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 68c758437967 | screen_failed | S2 -978032 % S4 -4596748 % S6 -2151669 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | ea746d8c17bb | screen_failed | S2 -418661 % S4 -1967468 % S6 -921082 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 06e2ff62c9db | screen_failed |  | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 14cc27812c70 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 9ee92584f824 | screen_failed | S2 -935164 % S4 -4395272 % S6 -2057362 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 3fe25e1c8e06 | screen_failed | S2 -215 % S4 -1009 % S6 -472 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 3b80e920f5a6 | screen_failed | S2 -57 % S4 -263 % S6 -126 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 1e9541f35a85 | screen_failed | S2 -1497 % S4 -7036 % S6 -3233 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 44e466be63bc | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | fd069b312783 | screen_failed | S2 -5125 % S4 -24083 % S6 -11424 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 9cf1bcfafa9f | screen_failed | S2 -37182 % S4 -174754 % S6 -88042 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 3994381ae3a6 | evaluated | S2 209 % S4 115 % S6 281 % | c0002 | 0/6 | 3.35 | overvoltage / ripple |
| 24 | 3 | uct-072 | new_topology | ddfb18d7b00c | screen_failed | S2 -24 % S4 -114 % S6 -54 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 2a629fdf37be | screen_failed | S2 -704971 % S4 -3313366 % S6 -1562936 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 7dc01d1090c9 | screen_failed | S2 -678301 % S4 -3188014 % S6 -1503867 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 02332e37ded6 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | e3bc08935b22 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | d9794cebc39e | screen_failed | S2 -8147 % S4 -38283 % S6 -18025 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 2a7807bafbf8 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | b8ebcbd3efba | screen_failed | S2 -977090 % S4 -4592322 % S6 -2149597 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | e0b6ab0f9a2c | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | cd1ada5cf03b | screen_failed | S2 -199742 % S4 -938788 % S6 -427984 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 69461a4ea685 | screen_failed | S2 -22 % S4 -103 % S6 -83 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | a32b297c40ee | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | dd858d8e74c6 | screen_failed | S4 -52 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 7c5e27af61a2 | screen_failed | S2 -809504 % S4 -3804667 % S6 -1780908 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 0e8c7a7bbd95 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 2c916124e3de | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 9297bf5092ef | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 4d8a0110c6a3 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 7a42ff0e4b07 | screen_failed | S2 -932220 % S4 -4381433 % S6 -2050884 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | ff205d9ab8c1 | screen_failed |  | - | - | - | sim_failed |
| 31 | 2 | uct-092 | new_topology | e0d8e8c689a8 | screen_failed | S2 -10491 % S4 -49309 % S6 -23081 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 1aae3e140511 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | d8b8036e9cba | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | e7c2cd4044de | screen_failed | S2 -20 % S4 -89 % S6 -43 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | cbc815dc0418 | screen_failed | S2 -448 % S4 -1879 % S6 -1118 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 374ac8d5383a | screen_failed | S2 -196045 % S4 -921413 % S6 -420096 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | a7e2c5df2564 | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 8b7f45c68462 | screen_failed | S2 -519624 % S4 -2442234 % S6 -1197063 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 8c39734bf259 | screen_failed | S2 -962019 % S4 -4521487 % S6 -2116441 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 7eb19d1a56a3 | screen_failed | S2 -62 % S4 -293 % S6 -137 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 4a896971f977 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 1a97675fc1a4 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | a1f85414a933 | screen_failed | S2 -12 % S4 -58 % S6 -28 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 535a7c6c9ce0 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | fff7d1ad577b | screen_failed | S2 -1 % S4 -7 % S6 -38 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | cfae563441f7 | screen_failed | S2 -5 % S4 -21 % S6 -44 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 03e647f2b764 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | d083c9fd9b8e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 8badfc57b76a | screen_failed | S2 -2 % S4 -7 % S6 -38 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 40393b5b414f | screen_failed | S2 -1 % S4 -7 % S6 -38 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | a2048e210b72 | screen_failed | S2 -1 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 62aedc3bb9e9 | evaluated | S2 127 % S4 315 % S6 254 % | c0051 | 0/6 | -5.16 | underpower / ripple |
| 38 | 3 | uct-114 | new_topology | d1e531ccdb54 | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 32d40bb7bd79 | screen_failed | S2 -7 % S4 -31 % S6 -15 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 2ba7f68930a2 | screen_failed | S2 -85 % S4 -402 % S6 -188 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 06c31cc7ac6c | screen_failed |  | - | - | - | sim_failed |
| 40 | 1 | uct-118 | new_topology | 8bdff557f27f | screen_failed | S2 -1 % S4 -4 % S6 -12 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 55c73363550f | screen_failed | S2 -31 % S4 -145 % S6 -68 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 44feacbc32ab | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | b672c0d47398 | screen_failed | S2 -1 % S4 -4 % S6 -12 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 3eb3cc86b52e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | c6027e84fac7 | screen_failed | S2 -1 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | e2ad33d663e4 | screen_failed | S2 -153 % S4 -717 % S6 -336 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | bdd0c536808c | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | f216f7fbd55e | screen_failed | S2 -52 % S4 -242 % S6 -116 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 13129a30cea6 | screen_failed | S2 -593134 % S4 -2787732 % S6 -1318180 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 88e2a4e9f516 | screen_failed | S2 -0 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 9da70ebbca52 | screen_failed | S2 -19 % S4 -86 % S6 -42 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 9519a7803753 | screen_failed |  | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | f13b61424942 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 40a15ce21667 | screen_failed | S2 -952486 % S4 -4476682 % S6 -2095468 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 20fbb97ad7b5 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 035f76f9fa55 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | da635473cd17 | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | ceedae1130ab | screen_failed | S2 -742145 % S4 -3488080 % S6 -1675588 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 9028a8c98615 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 5fb67f29370f | screen_failed | S2 -7 % S4 -40 % S6 -17 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | bada984c99c1 | screen_failed |  | - | - | - | sim_failed |
| 47 | 2 | uct-140 | new_topology | eae44f71f8cf | screen_failed | S2 -105605 % S4 -496345 % S6 -235848 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 816a5b9defc3 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 3d567a7ae19e | screen_failed | S2 -4 % S4 -21 % S6 -10 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | e0ff18100e2e | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 42e309dc2da2 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 594053ccaa13 | screen_failed | S2 -115 % S4 -539 % S6 -252 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | d1d456d694cd | screen_failed | S2 -144 % S4 -654 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | d25b6625a149 | screen_failed | S2 -16 % S4 -71 % S6 -69 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | e5760b138ab2 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | dd29433eeea2 | screen_failed | S2 -596704 % S4 -2804508 % S6 -1348193 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | be04432f42a8 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 6541dca93ea1 | screen_failed | S2 -12 % S4 -57 % S6 -27 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | de718f82a3d2 | screen_failed | S2 -803581 % S4 -3776831 % S6 -1806272 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 027c0018496b | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | c23bd9f6600f | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 43af10b47de9 | screen_failed | S2 -5 % S4 -18 % S6 -10 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 7cd56a6c5994 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | e29b680746e1 | screen_failed | S2 -658 % S4 -3091 % S6 -1460 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 69c3df505c1b | screen_failed | S2 -2010 % S4 -9449 % S6 -4423 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 5b5b84c07ca7 | screen_failed | S2 -936127 % S4 -4399797 % S6 -2064299 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 20753b5c921f | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 3a8bc2652ba5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | d8c54eb6a763 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | aebd738b0495 | screen_failed | S2 -4506 % S4 -21181 % S6 -10230 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | e84fa13cd315 | screen_failed | S2 -41249 % S4 -193876 % S6 -90743 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | cbf31250fb9b | screen_failed | S2 -129 % S4 -605 % S6 -282 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 856203cfce5d | screen_failed | S2 -13 % S4 -59 % S6 -62 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 67e92a200ad1 | screen_failed | S2 -14 % S4 -67 % S6 -31 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 052775b4aadb | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 66869c8ee8dd | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 484ff375f4da | screen_failed | S2 -657895 % S4 -3092105 % S6 -1447368 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 6cb33bda1f9c | screen_failed | S2 -5947 % S4 -27949 % S6 -13212 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | add11937a988 | screen_failed | S2 -975131 % S4 -4583114 % S6 -2145288 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | eb158545c1ff | screen_failed | S2 -2 % S4 -12 % S6 -74 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 994666e628e4 | screen_failed |  | - | - | - | sim_failed |
| 59 | 1 | uct-175 | new_topology | 0b69a1edc9c2 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 987c6b662a35 | screen_failed | S2 -204106 % S4 -959297 % S6 -437326 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 366a306a9793 | screen_failed | S2 -539638 % S4 -2536298 % S6 -1203033 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 41d193115c0d | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | d9b47cc6e685 | screen_failed |  | - | - | - | sim_failed |
| 60 | 3 | uct-180 | new_topology | a7d87023a04f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 86bdca1f8171 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | uct-071 | 48 | 3.35 | 5.50 | c0011 | 0/6 |

52 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0011**: uct-071 (origin size, topology 3994381ae3a6)

```
C1 C 0 pzn 5.17e-08
L1 L 0 n1 1e-05
S1 S n2 pzp ctrl=G1
R1 R n2 n3 2.31e+07
R2 R 0 n3 687
D1 D pzp out DSCH
S2 S n2 n1 ctrl=G1
G1 SYNC ton=7.68e-07s phase=-0.102 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.74 | 6.52 | 7.3e+03 | 0.00343 | 6.36 | 9.21 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S2 | 2.58 | 6.15 | 6.69e+03 | 0.00323 | 12.5 | 16.4 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S3 | 5.88 | 14.3 | 1.49e+04 | 0.00289 | 6.25 | 13 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 1.83 | 4.74 | 4.81e+03 | 0.0142 | 1.34 | 2.89 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 2.87 | 6.91 | 7.61e+03 | 0.00446 | 4.64 | 7.49 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S6 | 2.29 | 5.44 | 6.09e+03 | 0.00412 | 4.45 | 6.65 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.06 | 5.08 | 5.44e+03 | 0.0138 | 2.41 | 4.23 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 3.17 | 7.4 | 8.19e+03 | 0.00246 | 12.2 | 15.9 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 6.82 | 17.9 | 1.75e+04 | 0.0037 | 3.86 | 13.1 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 2.74 | 6.44 | 7.51e+03 | 0.00325 | 9.26 | 12.3 | **FAIL** | **FAIL** | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0011: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 2.74 | >= 4.5 | -0.39 |
| search | S1 | vout_max | 6.52 | <= 5.5 | -0.18 |
| search | S1 | ripple | 7.3 | <= 0.05 | -144.98 |
| search | S2 | vout_min | 2.58 | >= 4.5 | -0.43 |
| search | S2 | vout_max | 6.15 | <= 5.5 | -0.12 |
| search | S2 | ripple | 6.69 | <= 0.05 | -132.86 |
| search | S3 | vout_max | 14.3 | <= 5.5 | -1.60 |
| search | S3 | ripple | 14.9 | <= 0.05 | -296.06 |
| search | S4 | vout_min | 1.83 | >= 4.5 | -0.59 |
| search | S4 | ripple | 4.81 | <= 0.05 | -95.29 |
| search | S5 | vout_min | 2.87 | >= 4.5 | -0.36 |
| search | S5 | vout_max | 6.91 | <= 5.5 | -0.26 |
| search | S5 | ripple | 7.61 | <= 0.05 | -151.13 |
| search | S6 | vout_min | 2.29 | >= 4.5 | -0.49 |
| search | S6 | ripple | 6.09 | <= 0.05 | -120.70 |
| heldout | H1 | vout_min | 2.06 | >= 4.5 | -0.54 |
| heldout | H1 | ripple | 5.44 | <= 0.05 | -107.78 |
| heldout | H2 | vout_min | 3.17 | >= 4.5 | -0.30 |
| heldout | H2 | vout_max | 7.4 | <= 5.5 | -0.34 |
| heldout | H2 | ripple | 8.19 | <= 0.05 | -162.88 |
| heldout | H3 | vout_max | 17.9 | <= 5.5 | -2.26 |
| heldout | H3 | ripple | 17.5 | <= 0.05 | -348.40 |
| heldout | H4 | vout_min | 2.74 | >= 4.5 | -0.39 |
| heldout | H4 | vout_max | 6.44 | <= 5.5 | -0.17 |
| heldout | H4 | ripple | 7.51 | <= 0.05 | -149.11 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3751 s |
| model calls | 61 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2610 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21864 s |
| simulation wall time | 3749 s |
| screening simulations | 2130 |
| screening wall time | 3261 s |
| value sizing wall time | 309 s |
| designs proposed / invalid / duplicate | 181 / 0 / 0 |
| structures / passed the screen | 181 / 3 |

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
