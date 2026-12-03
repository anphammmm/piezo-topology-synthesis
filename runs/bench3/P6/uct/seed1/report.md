# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/uct/seed1`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | dcc4f1229e9d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 0adfaba9f9cd | screen_failed | S2 8 % S4 20 % S6 15 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 8ef0de9671e9 | screen_failed | S2 -4392 % S4 -20506 % S6 -9506 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 456aac09a141 | screen_failed | S2 -176013 % S4 -823889 % S6 -374510 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | b61db75ba56c | screen_failed | S2 -9 % S4 -51 % S6 -21 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 9c7800a08902 | screen_failed | S2 -459213 % S4 -2149506 % S6 -977048 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | e1d4d569a3a1 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 28bee71a5f3c | screen_failed | S2 1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | c26590e38ded | screen_failed | S2 -9 % S4 -41 % S6 -2 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 72f1fe225ed6 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 6405dd8edc1f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 43add12aa2ce | screen_failed | S2 -3581 % S4 -16762 % S6 -7619 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 40dbc2f0b0fd | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 4ca53fd08f20 | evaluated | S2 131 % S4 182 % S6 205 % | c0001 | 0/6 | 5.35 | underpower / overvoltage / ripple |
| 5 | 3 | uct-015 | new_topology | de27500fe7e1 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 4fb9c9c2fcff | screen_failed | S2 -28627 % S4 -133997 % S6 -60934 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | fa94fcc0c693 | screen_failed | S2 -79 % S4 -370 % S6 -168 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | b8b0c121421c | screen_failed | S2 -80 % S4 -398 % S6 -170 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 6dec581ef3d7 | screen_failed | S2 -13 % S4 -61 % S6 -28 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 796c0ec45fe1 | screen_failed |  | - | - | - | sim_failed |
| 7 | 3 | uct-021 | new_topology | de3d5fa3b3ea | screen_failed | S2 -173 % S4 -809 % S6 -378 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | d98f7376a9a1 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 1b62cf16e488 | screen_failed | S2 -244661 % S4 -1145194 % S6 -553842 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 324ab9afc7e4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | d92b3e03ccc1 | screen_failed | S2 -792 % S4 -3592 % S6 -1724 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | e2225314e5f9 | screen_failed | S2 -2172 % S4 -10222 % S6 -4645 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 650aacf62ebd | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 4e1ac4202eaf | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 6234e6fef58c | screen_failed | S2 -340277 % S4 -1592786 % S6 -738469 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 0ef594954685 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 4adf23f6bb50 | screen_failed | S2 -459212 % S4 -2149503 % S6 -977047 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 2ed6c57eeb14 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 5cfa57c97f23 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 3c57b5dc97a7 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | aaa6039992cc | screen_failed | S2 -20 % S4 -96 % S6 -43 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 8746316f7569 | screen_failed | S2 -14227 % S4 -66592 % S6 -30270 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | a64503ae3240 | screen_failed | S2 -11 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 2d4f1b599535 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | b152393768b4 | screen_failed | S2 -319 % S4 -1403 % S6 -681 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 97f9f68781c4 | screen_failed | S2 -826 % S4 -3861 % S6 -1837 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | b41302c56253 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 576b713043ec | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 3a62a1ce4d92 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 56614a8835f4 | screen_failed | S2 -195747 % S4 -916265 % S6 -416484 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | b15d66fd774f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | b398a57221d6 | screen_failed | S2 -11 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | d8e28cf617fc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 213a881b3309 | screen_failed | S2 -389152 % S4 -1821565 % S6 -844411 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 7147e8829d89 | screen_failed | S2 -72769 % S4 -340619 % S6 -154827 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 60168feeedf9 | screen_failed | S2 -15 % S4 -64 % S6 -30 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 1938cd74cb1e | screen_failed | S2 -14896 % S4 -69690 % S6 -32369 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 77bb11f8cbbc | screen_failed | S2 -269128 % S4 -1259749 % S6 -609203 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 4f0eb424a8f9 | screen_failed | S2 -325776 % S4 -1524907 % S6 -713012 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 444c6e92be24 | screen_failed | S2 -704 % S4 -2740 % S6 -1606 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | f83b961f4f0b | screen_failed | S2 -10 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 36a71106ce83 | screen_failed | S2 -269128 % S4 -1259747 % S6 -609202 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 618712953921 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 3341ab844342 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 22b236f50c22 | screen_failed | S2 -317 % S4 -1120 % S6 -696 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | c45983cd4112 | screen_failed | S2 -48 % S4 -226 % S6 -102 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 201c084a7f5a | screen_failed | S2 -364072 % S4 -1704170 % S6 -790647 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 33213c309027 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 7cb0baad2b65 | screen_failed | S2 -3385 % S4 -15844 % S6 -7202 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | a1e58085ad4e | screen_failed | S2 -270307 % S4 -1265267 % S6 -586115 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 1581f1fa260a | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 43fe75f48262 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | ef42a4257632 | screen_failed | S2 -23 % S4 -110 % S6 -50 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 446016408885 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 2a4bb92711ca | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | bdfc0ef5a912 | screen_failed | S2 -14 % S4 -65 % S6 -30 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 3f80e7d6d6f8 | screen_failed | S2 -309215 % S4 -1447388 % S6 -657904 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | eb801b8a454c | screen_failed | S2 -444961 % S4 -2082795 % S6 -946725 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 1ad42eef74fe | screen_failed | S2 -270591 % S4 -1266599 % S6 -586730 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | a12f47fd6875 | screen_failed | S2 -17 % S4 -80 % S6 -36 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 441cd0138913 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 9b9931316f6f | screen_failed | S2 -332867 % S4 -1558100 % S6 -741418 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 571c3b106b1b | screen_failed | S2 -25026 % S4 -117145 % S6 -55031 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | fbe37c54cfc0 | screen_failed | S2 -458988 % S4 -2148452 % S6 -976569 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 40d74f414277 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 4fa159908418 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | d5f0c98da2fd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | e1a977b80738 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 27750c56e04e | screen_failed | S2 -1861 % S4 -8710 % S6 -3959 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 8c9cb70f80c4 | screen_failed | S2 -2815 % S4 -13173 % S6 -6212 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | e45341688793 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | feca86283610 | screen_failed | S2 -286095 % S4 -1339169 % S6 -626317 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 63663edd4b61 | screen_failed | S2 -1488 % S4 -6963 % S6 -3165 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 2362f5bc4582 | screen_failed | S2 -6 % S4 -29 % S6 -13 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 7c1e48748730 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 2af15cfd3ca4 | screen_failed | S2 -107 % S4 -502 % S6 -234 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 23f6f6524e61 | screen_failed | S2 -4550 % S4 -21292 % S6 -10032 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 62487689b434 | screen_failed | S2 -15 % S4 -64 % S6 -30 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 02f2d5db8ef3 | screen_failed | S2 -29 % S4 -134 % S6 -62 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 7c44074a88fc | screen_failed | S2 -375576 % S4 -1758018 % S6 -799099 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 1a4289f07633 | screen_failed | S2 -82 % S4 -384 % S6 -177 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 4bf38aa96c1b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 6bac61930908 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | eb2258c088b9 | screen_failed | S2 -9 % S4 -45 % S6 -19 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 618bb5967e8b | screen_failed | S2 -301864 % S4 -1412981 % S6 -642265 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | c4403e836b04 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 93a6945bd2ce | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 105c52af1bf6 | screen_failed | S2 -407282 % S4 -1906429 % S6 -866558 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | cd5b6eb0c0fa | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 1c01c9468489 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | ab545495881d | screen_failed | S2 -458946 % S4 -2148259 % S6 -976481 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | b090cadeac13 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 2aaa78e940b6 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | bdd661a91d0f | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | c03c17536b5d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 970e7a7c778b | screen_failed | S2 -327 % S4 -1533 % S6 -696 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 357d0d90c068 | screen_failed | S2 -10 % S4 -48 % S6 -43 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 345e7c18ee40 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 558c837e4f47 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 4c7b7a2fe0ab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | a5602c474d13 | screen_failed | S2 -460082 % S4 -2153573 % S6 -978897 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 88308e6d67a2 | screen_failed | S2 -452962 % S4 -2120247 % S6 -963749 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 77c18759c84d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 88e9e6471ae7 | evaluated | S2 181 % S4 333 % S6 333 % | c0002 | 0/6 | -3.94 | overvoltage / ripple |
| 40 | 2 | uct-119 | new_topology | 52ae6b210895 | screen_failed | S2 -144 % S4 -672 % S6 -305 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | cb4d420e4df1 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 2334c06917ce | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 159e1a2fd4e7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 7600bb028c1c | screen_failed | S2 -92 % S4 -18 % S6 -99 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | a80b8d793e22 | screen_failed | S2 -5115 % S4 -23943 % S6 -10883 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 6ebffeaf9617 | screen_failed | S2 -23921 % S4 -111971 % S6 -50896 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 18f0329bd9a8 | screen_failed | S2 -5 % S4 -14 % S6 -8 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 15872641acb6 | screen_failed | S2 -50 % S4 -233 % S6 -135 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 461481ea3abe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 5af8e00d7696 | screen_failed | S2 -5 % S4 -20 % S6 -10 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | c8680af3e9f5 | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | e27751febc7b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 96de201df24f | screen_failed | S2 -31 % S4 -143 % S6 -65 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 4f52f21ae87e | screen_failed |  | - | - | - | sim_failed |
| 45 | 2 | uct-134 | new_topology | 7cc8ba12250f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 92445508448e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 085e25da5860 | screen_failed | S2 -1212 % S4 -5672 % S6 -2578 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 49ce36346f27 | screen_failed | S2 -17 % S4 -73 % S6 -36 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | d182813adceb | screen_failed | S2 -7 % S4 -22 % S6 -23 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 07ef900a86d4 | screen_failed | S2 -442288 % S4 -2070285 % S6 -941040 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | e996450600b0 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | d6ebb37521a2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | efc153914c77 | screen_failed | S2 -23 % S4 -110 % S6 -50 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | b825bf780a68 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 8532fa49d583 | screen_failed | S2 -18 % S4 -87 % S6 -38 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | ffd0e5c2c7a0 | screen_failed | S2 -10 % S4 -48 % S6 -20 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 576c6e08a5e7 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 21604a5caa88 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 6f3b3c4081ac | screen_failed | S2 -192285 % S4 -900056 % S6 -417234 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | c6d16fd74f73 | screen_failed | S2 -250 % S4 -1169 % S6 -543 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | aaa3f114620e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 6804d9c293ab | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 3b179bd1bf2d | screen_failed | S2 -459956 % S4 -2152985 % S6 -978629 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | e53a18cd849e | screen_failed | S2 -234 % S4 -1097 % S6 -498 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 88d5c0b7ee69 | screen_failed | S2 -338048 % S4 -1582352 % S6 -719259 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | c4d2189e2b1f | screen_failed | S2 7 % S4 18 % S6 9 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | d5fa53d39c01 | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | bd7f69ced223 | screen_failed | S2 -26 % S4 -114 % S6 -56 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 5fd5bed7e15f | screen_failed | S2 -2944 % S4 -13782 % S6 -6812 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 69bf1139137b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 2c970fca8d87 | screen_failed | S2 -9 % S4 -58 % S6 -22 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 011dc145e503 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 939f32ae07d9 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 58be4aa4c5a5 | screen_failed | S2 -382317 % S4 -1789570 % S6 -829599 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 0f93d2311ce8 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | afad8dc948ff | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 0e4bc9f85690 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 22d1bd3f42d1 | screen_failed | S2 -80 % S4 -373 % S6 -154 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | eeeb897bb003 | screen_failed | S2 -53212 % S4 -249075 % S6 -136779 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 6349ec48982a | screen_failed | S2 -384 % S4 -1798 % S6 -818 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 80788d506a9d | screen_failed | S2 -207 % S4 -970 % S6 -454 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | c305287ea697 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 22b5824a10dc | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 4428e7f15a9e | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 3c65e1c440db | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 9e9f2bc28ed0 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | f045f449d7b0 | screen_failed | S2 -9 % S4 -43 % S6 -20 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 75c0ca05a4b9 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 1eee38b8b9a2 | screen_failed | S2 -393 % S4 -1840 % S6 -838 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 95301a317eb8 | screen_failed | S2 -9 % S4 -43 % S6 -19 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 087cd56d04f9 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 698841776e9a | screen_failed | S2 -200309 % S4 -937450 % S6 -434588 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 9ea2955762f1 | screen_failed | S2 -6 % S4 -22 % S6 -40 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | d2c77abfd12b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 7612d2e5251a | screen_failed | S2 -5 % S4 -17 % S6 -9 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | d4bad4e9bf5a | screen_failed | S2 -287 % S4 -1344 % S6 -611 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 83dcc33053c5 | screen_failed | S2 -5 % S4 -18 % S6 -10 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 65abb180097e | screen_failed | S2 -2501 % S4 -11708 % S6 -5322 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 073ea969477a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | e02c38acc967 | screen_failed | S2 -22 % S4 -102 % S6 -75 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 71e7794a8ce9 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 92c8d9e03e5b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | a0eb36781555 | screen_failed | S2 -10 % S4 -47 % S6 -22 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 6f587098839a | screen_failed | S2 -452747 % S4 -2119243 % S6 -963292 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | c789ed847a1c | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 87eadd466886 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | d3fb00f3916b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | efc44ec0a7d4 | screen_failed | S2 -134 % S4 -628 % S6 -286 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 221ae9cf87d5 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | ff1bf7a3a7fc | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | d21ecebe7666 | screen_failed | S2 -232096 % S4 -1086405 % S6 -493820 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 362a932f1c0d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 9a49eb6c249e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 7c87f9e34398 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | 29b6a857e187 | screen_failed | S2 -362 % S4 -1693 % S6 -770 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 7316b63c8cdd | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | ba2ef6cb809f | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | f9f7b7314c18 | screen_failed | S2 -449140 % S4 -2102362 % S6 -955618 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | d2e8642d3440 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 7fb9167f07eb | screen_failed | S2 -285 % S4 -1336 % S6 -697 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 0a430e85afd2 | screen_failed | S2 -1 % S4 -5 % S6 9 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 8b030af92b5b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | e63ba44e3b20 | screen_failed | S2 -61 % S4 -286 % S6 -130 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 7b5cf36e95a4 | screen_failed | S2 -364 % S4 -1698 % S6 -773 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | e0ecc421e887 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 17764e929d26 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 7a6aaaa5493b | screen_failed | S2 -143 % S4 -670 % S6 -305 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | edb02582bc38 | screen_failed | S2 -124 % S4 -579 % S6 -281 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 1cee9554070d | screen_failed | S2 -9 % S4 -46 % S6 -19 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 48bd12d2376f | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | e5fec97800b2 | screen_failed | S2 -4461 % S4 -20881 % S6 -9491 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | ddf13f8e13c6 | screen_failed | S2 -354337 % S4 -1658596 % S6 -768950 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 25c81bb48a35 | screen_failed | S2 -14 % S4 -67 % S6 -31 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 4207a126f516 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | a82c4c910c47 | screen_failed | S2 0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | c09ae8256bf3 | screen_failed | S2 -358282 % S4 -1677066 % S6 -777500 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 15f942a697df | screen_failed | S2 -299679 % S4 -1402754 % S6 -637625 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | c5a04bed7a09 | screen_failed | S2 -5970 % S4 -27945 % S6 -12702 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | 0115c61f3b95 | screen_failed | S2 -13 % S4 -51 % S6 -50 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 4f16119cfcf2 | screen_failed |  | - | - | - | sim_failed |
| 77 | 2 | uct-230 | new_topology | 00420f6e0818 | screen_failed | S2 -175 % S4 -550 % S6 -337 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | 3333fc45ad85 | screen_failed | S2 -336 % S4 -1570 % S6 -737 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 62cbc508ae4d | screen_failed | S2 -458909 % S4 -2148083 % S6 -976401 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | 9fecc0c968a6 | screen_failed | S2 -208542 % S4 -976155 % S6 -484002 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | d5825a315c93 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | d34850abb8c6 | screen_failed | S2 -724 % S4 -3376 % S6 -1549 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | de763785ecde | screen_failed | S2 -30 % S4 -137 % S6 -64 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | cd4aacb3974c | screen_failed | S2 -150875 % S4 -706255 % S6 -327544 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | fc89e3e443de | screen_failed | S2 -43 % S4 -200 % S6 -91 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 5df33f55996b | screen_failed | S2 0 % S4 2 % S6 0 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | a666051ad053 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | 6921976e4ee3 | screen_failed | S2 -18152 % S4 -84967 % S6 -39571 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | 40368d77b0cb | screen_failed | S2 -72 % S4 -339 % S6 -159 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | b25fc57603eb | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | faf106a8d2fb | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 4980874c5031 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | c6424d8522af | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | 15cccb999ace | screen_failed | S2 -336249 % S4 -1573932 % S6 -729863 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | 9d9c5aee656c | screen_failed |  | - | - | - | sim_failed |
| 83 | 3 | uct-249 | new_topology | fb36cd569e31 | screen_failed | S2 -5607 % S4 -26244 % S6 -11957 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | 55c0bc69ede6 | screen_failed | S2 -135 % S4 -632 % S6 -315 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | 07dac8c2923d | screen_failed | S2 -452021 % S4 -2115841 % S6 -961750 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

3 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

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
| S1 | 31 % |
| S2 | 25 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 31 % |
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
| wall time | 2655 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3170 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16602 s |
| simulation wall time | 2653 s |
| screening simulations | 2988 |
| screening wall time | 2441 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 251 / 0 / 0 |
| structures / passed the screen | 251 / 2 |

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
