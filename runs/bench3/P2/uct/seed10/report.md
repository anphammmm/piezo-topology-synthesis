# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/uct/seed10`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 04ebd2ea2b24 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 23cda637c4ed | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | ca332a32ec08 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | b886ea2e9d3b | screen_failed | S2 -439 % S4 -2063 % S6 -965 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | e82d4e393c52 | screen_failed | S2 -622690 % S4 -2926645 % S6 -1380701 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 6acec68e99f5 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | ee1b21e0a9ed | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 5f00622a0c2e | screen_failed | S2 -567625 % S4 -2667836 % S6 -1248789 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | ccb50c49db29 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 5bf3b73d07a3 | screen_failed | S2 -8 % S4 -32 % S6 -17 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 3e712ac7cc0b | screen_failed | S2 -976703 % S4 -4590505 % S6 -2148747 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 707fc04d0755 | screen_failed | S2 -976614 % S4 -4590084 % S6 -2148550 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | a8ce61da4e4f | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 41c6805e26a9 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | a229a97dfdd2 | screen_failed |  | - | - | - | sim_failed |
| 6 | 1 | uct-016 | new_topology | 0d3f9073d5a5 | screen_failed | S2 -979092 % S4 -4601733 % S6 -2154003 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | bb78e7978821 | screen_failed | S2 -37292 % S4 -175274 % S6 -88284 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 48b94bbb1d67 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | d5ac27647317 | screen_failed | S2 -768170 % S4 -3610399 % S6 -1711850 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 4a8b3b77e1f3 | screen_failed | S2 -817861 % S4 -3843949 % S6 -1822426 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | c280861b609e | screen_failed | S2 -969096 % S4 -4554750 % S6 -2132011 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 95fd0aebf5fd | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 0dbb039d753c | screen_failed | S2 -493 % S4 -2317 % S6 -1084 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | eb9147db8327 | screen_failed | S6 -275864 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 9ebd2bb64f2e | screen_failed | S2 -289 % S4 -1358 % S6 -623 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 81de6a39a368 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 5ed73d440a20 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 42061b362d99 | screen_failed | S2 -943611 % S4 -4434973 % S6 -2075945 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | f1bbadd3af49 | screen_failed | S2 -78 % S4 -368 % S6 -172 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 195d93f69d84 | screen_failed | S2 -23 % S4 -108 % S6 -51 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 32175b0ccfc8 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 7aa432002249 | screen_failed | S2 -663717 % S4 -3119469 % S6 -1460177 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 8302e3211040 | screen_failed | S2 -25 % S4 -115 % S6 -54 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 2584b404515d | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | e8e86fdff2fd | screen_failed | S2 -576 % S4 -2708 % S6 -1268 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 3ad4af870d92 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | d896fd57e30b | screen_failed | S2 -194 % S4 -913 % S6 -426 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 12a88a6a9c27 | screen_failed | S2 -253 % S4 -1187 % S6 -547 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 4dddcfcce485 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | fa059c9a6d52 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 25059a9451d9 | screen_failed | S2 -717042 % S4 -3370112 % S6 -1619007 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | ccaf3338f02e | screen_failed | S2 -11 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 4e85c26cb826 | screen_failed | S2 -1 % S4 -4 % S6 -4 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 44ac34bfe752 | screen_failed | S2 -806505 % S4 -3790572 % S6 -1797148 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 0ab1fc0bd82f | screen_failed | S2 -193 % S4 -419 % S6 -304 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 47df6dd94e50 | screen_failed | S2 -62 % S4 -294 % S6 -143 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 667c9296cc52 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 7b607d34857d | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | f3a5eee12b70 | screen_failed | S2 -1676 % S4 -7876 % S6 -3686 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | aadd6eac0e89 | screen_failed | S2 -44200 % S4 -207739 % S6 -97239 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 312ce21e58a8 | screen_failed | S2 -29483 % S4 -138571 % S6 -91714 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 927631af7971 | screen_failed | S2 -6 % S4 -14 % S6 -16 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 8e2325b6870f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 275bacef3adf | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 70aa8b96ccb0 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | b5df462b0e80 | screen_failed |  | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 03f92cc1773a | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | d1e989693cfe | screen_failed | S2 -39004 % S4 -183316 % S6 -91792 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 6bd3d9b05611 | screen_failed | S2 -6545 % S4 -30759 % S6 -14661 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 142531521d2d | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | a30348391b44 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | fa379b08010c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 9a0d5566adb0 | screen_failed | S2 -977288 % S4 -4593254 % S6 -2150034 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 538fda193b0b | screen_failed | S2 -975876 % S4 -4586617 % S6 -2146956 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | a36e94ba003e | screen_failed | S2 -9 % S6 -21 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | d07362540dde | screen_failed | S2 -546 % S4 -2263 % S6 -1186 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | c7c3dde0a83c | screen_failed | S2 -196939 % S4 -925615 % S6 -422073 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | e05f62ff0994 | screen_failed | S2 -16886 % S4 -79362 % S6 -37148 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 94c5b4fbe114 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 6ef7aa2f31d9 | screen_failed | S2 -23 % S4 -109 % S6 -51 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | f5c750d05670 | screen_failed | S2 -13 % S4 -59 % S6 -28 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 219a994b87ed | screen_failed | S2 -16593 % S4 -77987 % S6 -36978 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | c96a1dd28fd7 | screen_failed | S2 -40 % S4 -176 % S6 -85 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 35e303142efe | screen_failed | S2 -627602 % S4 -2949539 % S6 -1394712 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | ee62c2c6f5f7 | screen_failed | S2 -2 % S4 -7 % S6 -4 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 711a09ca2070 | screen_failed |  | - | - | - | sim_failed |
| 26 | 2 | uct-077 | new_topology | 12a1476ea953 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 74dbf24e4f36 | screen_failed | S2 14 % S4 17 % S6 23 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | a45bf7388bab | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 1f7f757039c6 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | f4e2917c0259 | screen_failed | S2 -5 % S4 -25 % S6 -13 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 01af61d85aca | screen_failed | S2 -646599 % S4 -3039015 % S6 -1433659 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 38cdb44b336a | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 4b2554ace05d | screen_failed | S2 -30 % S4 -143 % S6 -67 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 3812dd9b35f1 | screen_failed | S2 -972511 % S4 -4570800 % S6 -2139523 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 363b280bbc7c | screen_failed | S2 -7 % S4 -31 % S6 -15 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 69809901cf95 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 0a549c1c2afe | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | f977306d6a22 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 1c252c66e68c | screen_failed | S2 -944392 % S4 -4438642 % S6 -2077662 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | fdcdb09a2232 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | f0b21857a989 | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 2b5e9d0b97ca | screen_failed | S2 -662805 % S4 -3115184 % S6 -1469548 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | d743eacd885d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | ceb9d94100b8 | screen_failed | S2 -280 % S4 -1323 % S6 -730 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 34296827236d | screen_failed | S2 -948931 % S4 -4459977 % S6 -2087652 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 717addf88c5b | screen_failed | S2 -24 % S4 -99 % S6 -58 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | c0863fd4d02c | screen_failed | S2 -970102 % S4 -4559480 % S6 -2134225 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 5321072eca05 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | f86b70a04084 | screen_failed | S2 -0 % S4 1 % S6 1 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 7d62048f62b6 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 4f7e07c7821f | screen_failed |  | - | - | - | sim_failed |
| 35 | 1 | uct-103 | new_topology | fadcebc4ae9f | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 080aabec687b | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 870371ed0246 | screen_failed | S2 -204019 % S4 -958889 % S6 -437117 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 52200ad8e753 | screen_failed | S2 -723616 % S4 -3400994 % S6 -1633824 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | ffb479767192 | screen_failed | S2 -204050 % S4 -958981 % S6 -437181 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 1afdbc9762b3 | screen_failed | S2 -2919 % S4 -13720 % S6 -6422 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | ab4646f4722f | screen_failed | S2 -989572 % S4 -4650990 % S6 -2177059 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 651a41be3e33 | screen_failed | S2 -12 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 64a1d53e7ba3 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | abbff2962d8e | screen_failed | S2 -177 % S4 -830 % S6 -389 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 51714ce88522 | screen_failed | S2 -12 % S4 -57 % S6 -27 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 8d466fd2a957 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | b9317628cf1f | screen_failed | S2 -37181 % S4 -174748 % S6 -88040 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 422ae5eb9542 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 6326c71cea6b | screen_failed | S2 -759033 % S4 -3567456 % S6 -1686558 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 2ee84f256196 | screen_failed | S2 -36818 % S4 -173043 % S6 -80812 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 8d2f71da9eec | screen_failed | S2 -897078 % S4 -4216267 % S6 -1973572 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 1e1efd47a7bd | screen_failed | S2 -29309 % S4 -137750 % S6 -70441 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 3470381fd97e | screen_failed | S2 -877640 % S4 -4124907 % S6 -1949972 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 488adfb05a98 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 18c2209171dd | screen_failed | S2 -592736 % S4 -2785861 % S6 -1317297 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 1d13adbd6b65 | screen_failed | S2 -372549 % S4 -1750979 % S6 -830881 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | bd7d646b2b02 | screen_failed | S2 0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 04ebc5719893 | screen_failed | S2 -13 % S4 -58 % S6 -11 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 373667db9ec8 | screen_failed | S2 -3 % S4 -11 % S6 -6 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 607276ea72bd | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 0966d3d18c0f | screen_failed | S2 -1585 % S4 -7437 % S6 -3556 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 3878159a9c86 | screen_failed | S2 -903190 % S4 -4244995 % S6 -1987107 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | bfbd29e77c07 | screen_failed | S2 -446145 % S4 -2096883 % S6 -994820 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 3b5e442ae3d2 | screen_failed | S2 -1908 % S4 -8970 % S6 -4199 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | adc70750d356 | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | f53974d9809d | screen_failed | S2 -37214 % S4 -174897 % S6 -88120 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 9cf9abac5447 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 7baae93cdda5 | screen_failed | S2 -1972 % S4 -9270 % S6 -4339 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 10b6282f739a | screen_failed | S2 -651713 % S4 -3063051 % S6 -1452575 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | f0af48a61cbb | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 55012e80c528 | screen_failed | S2 -62 % S4 -299 % S6 -172 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 8294d73c3c74 | screen_failed | S2 -632758 % S4 -2973964 % S6 -1392079 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | e37a36f2e362 | screen_failed | S2 -37858 % S4 -177935 % S6 -83289 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | e888ba2da4c8 | screen_failed | S2 -743664 % S4 -3495218 % S6 -1657653 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 5714ccfc4ceb | screen_failed | S2 -7623 % S4 -35824 % S6 -16770 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | f1a73d68373f | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | fd65aa9107bb | screen_failed | S2 -280442 % S4 -1318138 % S6 -621482 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 255b9b02b250 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | ede1b12aeb66 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | ab83dc8c6e5c | screen_failed | S2 -662277 % S4 -3112701 % S6 -1486247 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 51dad78eeeca | screen_failed | S2 -25 % S4 -119 % S6 -56 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 76d34ad4047d | screen_failed | S2 -3 % S4 -16 % S6 -8 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | a064497cea7e | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 5076538b41ef | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 12cca2a47b4c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | f2f8090bfdc5 | screen_failed | S2 -940818 % S4 -4421846 % S6 -2070104 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 5b44bd7869fc | screen_failed | S2 -657895 % S4 -3092105 % S6 -1447368 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 7b6718b58aba | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | e2667a5ffbb2 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | f21200b0316e | screen_failed | S2 -18 % S4 -87 % S6 -41 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 03c70cb98028 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 56b7bd6d53cf | screen_failed | S2 -12 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 6826ae7901c4 | screen_failed | S2 -184 % S4 -865 % S6 -407 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 84d4cb84a75d | screen_failed | S2 -41460 % S4 -194860 % S6 -91332 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | ed68db072fa5 | screen_failed | S2 -444900 % S4 -2091030 % S6 -986811 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 4f47b2c1827d | screen_failed | S2 -6140 % S4 -28858 % S6 -13680 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 45cf9433eeba | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 4c34b23f3554 | screen_failed | S2 -332567 % S4 -1563065 % S6 -731647 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | fbaa1e58d98e | screen_failed | S2 -0 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 682624c050a3 | screen_failed | S2 -612019 % S4 -2876490 % S6 -1379371 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 6ad433b39db5 | screen_failed | S2 -881765 % S4 -4144297 % S6 -1959133 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 7735e85bb4dd | screen_failed | S2 8 % S4 39 % S6 25 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | b7442dc98771 | screen_failed | S2 4 % S4 -2 % S6 -24 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 961a9c16a926 | screen_failed | S2 -942729 % S4 -4430828 % S6 -2074005 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | af39ad06623e | screen_failed | S2 -173 % S4 -812 % S6 -386 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 2ad6f5007610 | screen_failed | S2 -890865 % S4 -4187068 % S6 -1959904 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 9def18496650 | screen_failed | S2 -140933 % S4 -662386 % S6 -302359 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 2459a0cb5450 | screen_failed | S2 -979297 % S4 -4602695 % S6 -2154453 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 3d82c15a34f0 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 8f6c817ded18 | screen_failed | S2 -974401 % S4 -4579686 % S6 -2143683 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 78648ad098ba | screen_failed | S2 -3 % S4 -15 % S6 -7 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | bbecccee767c | screen_failed | S2 -968459 % S4 -4551758 % S6 -2130610 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 6c4848f0f352 | screen_failed | S2 -774 % S4 -3636 % S6 -1702 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 1005375d252e | screen_failed | S2 -2731 % S4 -12832 % S6 -6047 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 4a29f2ce11d9 | screen_failed | S2 -9769 % S4 -45784 % S6 -21527 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | c1665e5e95c0 | screen_failed |  | - | - | - | sim_failed |
| 62 | 2 | uct-185 | new_topology | fcba9fe14f6d | screen_failed | S2 -1028 % S4 -4830 % S6 -2261 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 016fc61103cd | screen_failed | S2 -978536 % S4 -4599121 % S6 -2152780 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 0d15b0dfc806 | screen_failed |  | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 8471ddb7d845 | screen_failed | S2 -98617 % S4 -463499 % S6 -216988 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 88b630946783 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 1e11c1db89b7 | screen_failed | S2 -142637 % S4 -670394 % S6 -313801 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | d62170a8fb6e | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 6b6be57e6e2d | screen_failed | S2 -720489 % S4 -3386300 % S6 -1597302 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 7669e61b1407 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 5a1d0ac1934e | screen_failed | S2 -11 % S4 -40 % S6 -23 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 6bc38163407b | screen_failed | S2 -939925 % S4 -4417647 % S6 -2067835 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 135d2b9362ec | screen_failed | S2 -976402 % S4 -4589105 % S6 -2148085 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | b9137a8c036b | screen_failed | S2 -242 % S4 -1139 % S6 -534 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | f4b40447f275 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 852bb364a1c5 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | c5e45f4e1857 | screen_failed | S2 -7606 % S4 -35747 % S6 -17309 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 313a06312549 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 52c064e2ef35 | screen_failed | S2 -671330 % S4 -3155253 % S6 -1508584 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | e0e27ae4ddaf | screen_failed | S2 -17 % S4 -80 % S6 -37 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | f13297b2d486 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 8facb05b1183 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 7b7dfae72624 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 77f55b20c841 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 4f19a5c485fe | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 80ef3589bc95 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 530643be6310 | screen_failed | S2 -102 % S4 -481 % S6 -226 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 471841570d72 | screen_failed | S2 -889 % S4 -3798 % S6 -2049 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 4224fba17248 | screen_failed | S2 -2 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 6e06fca437d5 | screen_failed | S2 -17 % S4 -76 % S6 -36 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 8c20f661206c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 10476c1c1d04 | screen_failed | S2 -2355 % S4 -11069 % S6 -5182 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 70092c900fb3 | screen_failed | S2 -12 % S4 -55 % S6 -27 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | c80f593974e9 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 56111fa01062 | screen_failed | S2 -44 % S4 -205 % S6 -132 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 5db8fbfaa4a1 | screen_failed |  | - | - | - | sim_failed |
| 74 | 1 | uct-220 | new_topology | 05787a2441b6 | screen_failed | S2 -137473 % S4 -646121 % S6 -311767 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | a4a73c60e0b6 | screen_failed | S2 1 % S4 0 % S6 4 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | e9f40656a151 | screen_failed | S2 -978 % S4 -4594 % S6 -2151 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | f945cf98c783 | screen_failed | S2 -738638 % S4 -3471599 % S6 -1625004 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | c7b1eb1322e6 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | fa7c1d3501b3 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | bbf425dd188c | screen_failed | S2 -12 % S4 -54 % S6 -26 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | e69473dfa7e1 | screen_failed | S2 -749175 % S4 -3521124 % S6 -1690607 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | 2f364e88c8da | screen_failed | S2 -938450 % S4 -4410714 % S6 -2064589 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 56b46e7d9a86 | screen_failed | S2 -3 % S4 -16 % S6 -7 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | a84c284bc5d0 | screen_failed | S2 -968785 % S4 -4553291 % S6 -2131328 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | a0ec0ec5c168 | screen_failed | S2 -3 % S4 -14 % S6 -41 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 313f5904f62f | screen_failed | S2 -15 % S4 -68 % S6 -33 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | f09266c0a817 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | b69dd35e720a | screen_failed | S2 -546 % S4 -1933 % S6 -1308 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | f44cfc62b3f8 | screen_failed |  | - | - | - | sim_failed |
| 79 | 2 | uct-236 | new_topology | f6460f52f3d8 | screen_failed | S2 -324132 % S4 -1523386 % S6 -723002 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | 330ae77b87ab | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | 447b0e172d50 | screen_failed | S2 -194 % S4 -909 % S6 -426 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 811c57328081 | screen_failed | S2 -977916 % S4 -4596205 % S6 -2151415 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | cafe3c44ad38 | screen_failed | S2 -204018 % S4 -958886 % S6 -437115 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | dd977f605564 | screen_failed | S2 -31 % S4 -148 % S6 -69 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | 340f0fe4659a | screen_failed | S2 -108889 % S4 -511779 % S6 -241891 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | 989efc7b38cf | screen_failed | S2 -755587 % S4 -3551260 % S6 -1683813 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | d5de6bf1ce49 | screen_failed | S2 -12 % S4 -56 % S6 -26 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 3c6897f06c72 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | a420e8f32186 | screen_failed | S2 -582866 % S4 -2739456 % S6 -1304930 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | bbbffae116a9 | screen_failed | S2 -953600 % S4 -4481921 % S6 -2097922 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | c1bf0c3c3b59 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | 513b1d1f9bf7 | screen_failed | S2 -596963 % S4 -2805726 % S6 -1348778 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | 540fa8f260bc | screen_failed | S2 -593 % S4 -2803 % S6 -1329 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | f4bac76fee15 | screen_failed | S2 -979334 % S4 -4602856 % S6 -2154534 % | - | - | - | underpower |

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
| wall time | 3522 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18059 s |
| simulation wall time | 3520 s |
| screening simulations | 2997 |
| screening wall time | 3367 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 251 / 0 / 0 |
| structures / passed the screen | 251 / 0 |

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
