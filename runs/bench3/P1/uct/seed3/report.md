# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P1/uct/seed3`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | ok | ok | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | ok | ok |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | uct-001 | new_topology | 3751bce9583c | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | ef380a7b65fd | screen_failed | S2 -59235 % S4 -394902 % S6 -145624 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | c76da0c21c10 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 3df6ef5d7cae | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | a81ce398cb97 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | ddb99146920f | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 51559473af9e | screen_failed | S2 -146829 % S4 -978861 % S6 -323024 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | bdc82c3c6a7c | screen_failed | S2 -148056 % S4 -987042 % S6 -325724 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 7c523acc11ed | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 72c554a33575 | screen_failed | S2 -5 % S4 -31 % S6 -11 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | c183073019b8 | screen_failed | S2 -22 % S4 -144 % S6 -47 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 76fd40974576 | screen_failed | S2 -9 % S4 -62 % S6 -21 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 6051a2afefa4 | screen_failed | S2 -74 % S4 -499 % S6 -164 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | a37f7d07b82c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 7ff0ddbe798a | screen_failed | S2 -34 % S4 -222 % S6 -75 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 054b81b8109f | screen_failed | S2 -134623 % S4 -897489 % S6 -296171 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | c26b90f955cc | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 815e0a076652 | screen_failed | S2 -144636 % S4 -964240 % S6 -318199 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | c2ec48b424d0 | screen_failed | S2 -1 % S4 -3 % S6 -7 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | f0ef9554d860 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 33c1df41e2e5 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 033439c7fb55 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 473b68d27965 | screen_failed | S2 -39 % S4 -257 % S6 -85 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 31f43d4c6fa9 | screen_failed | S2 -115 % S4 -766 % S6 -256 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | c7ce1bec6e4f | screen_failed | S2 -6576 % S4 -43837 % S6 -15616 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 77f09a0943a9 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 97462ef8a099 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | ddec7e19e707 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | e025b961fe8e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | f8e653ae7d41 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | b36ec051d404 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 719b4c6fdd51 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 03ca698a6576 | screen_failed | S2 -2 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 3abed485eb3d | screen_failed | S2 -138173 % S4 -921150 % S6 -303980 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 631a90b54286 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 0cd1c8860163 | screen_failed | S2 -692 % S4 -4610 % S6 -1521 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 3871fbd06072 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | aad0f2e4c3e7 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 2f93cc92b3f1 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 7cafe1d0b15d | screen_failed | S2 -43 % S4 -286 % S6 -111 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 90256930f4fd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 8d3b60ad0012 | screen_failed | S2 43 % S4 19 % S6 80 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 5ea37b521e3b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 81604d315614 | screen_failed | S2 -6 % S4 -37 % S6 -13 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | fb9982c143ce | screen_failed | S2 -1 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 9039a7f9df9a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | f8dd872874fd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 7d977f649e51 | screen_failed | S2 -6 % S4 -36 % S6 -23 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 05d438525b99 | screen_failed | S2 -145767 % S4 -971778 % S6 -320687 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 11d984b0f39d | screen_failed | S2 -146551 % S4 -977008 % S6 -322412 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 6f44a91c2d86 | screen_failed | S2 -15 % S4 -81 % S6 -31 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 0cd90cf78f50 | screen_failed | S2 -6 % S4 -40 % S6 -13 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 8adfcc4ada6a | screen_failed | S2 -130275 % S4 -868500 % S6 -286605 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | c85c88ffc527 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 4988df3723f5 | screen_failed | S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 7fed85589a32 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | b20c5ee7f99d | screen_failed |  | - | - | - | sim_failed |
| 20 | 1 | uct-058 | new_topology | 3af1f8e57f63 | screen_failed | S2 -2936 % S4 -19563 % S6 -18478 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 07262697c80a | screen_failed | S2 -1290 % S4 -8597 % S6 -2837 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 9a2e635f729f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 23be9c7f0f54 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 40c4997d3947 | screen_failed | S2 -351 % S4 -2342 % S6 -773 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 3b4db1d41ad6 | screen_failed | S2 -53306 % S4 -355371 % S6 -117277 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | c81790d64138 | screen_failed | S2 -10 % S4 -65 % S6 -22 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | b8b8ae66be5f | screen_failed | S2 -7 % S4 -43 % S6 -14 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 537bb273f62b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 06cb587401ec | screen_failed | S2 -17411 % S4 -116044 % S6 -38311 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 17c1df476d12 | screen_failed | S2 -146799 % S4 -978658 % S6 -322957 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 47adb5a64631 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | def030d193e3 | screen_failed | S2 -144012 % S4 -960081 % S6 -316827 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 58a1580234b5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 44938ca43cff | screen_failed | S2 -5 % S4 -31 % S6 -10 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 80286bf10428 | screen_failed | S2 1 % S4 0 % S6 1 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 3058dbe95256 | screen_failed | S2 -49 % S4 -330 % S6 -124 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 946fc349147d | screen_failed | S2 -3 % S4 -27 % S6 -6 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 236a4b83b5e0 | screen_failed | S2 0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 2f85d19c7229 | screen_failed | S2 -24147 % S4 -160982 % S6 -65701 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 31079dbd4e74 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 9841909fd8ce | screen_failed | S2 -56 % S4 -372 % S6 -127 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 5f25522ee17c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 8fe93f907cf5 | screen_failed | S2 -6 % S4 -38 % S6 -13 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | d2fabc95c478 | screen_failed | S2 -17 % S4 -115 % S6 -38 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 265581cbaa33 | screen_failed | S2 27 % S4 11 % S6 58 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 837a8414a602 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 6b4e1184b5b1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 2a6d1fa6685f | screen_failed | S2 -7 % S4 -43 % S6 -28 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 70b5987aa202 | screen_failed | S2 -2 % S4 -13 % S6 -18 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | e60a8989d249 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 2a44d0c61d53 | screen_failed | S2 -9 % S4 -66 % S6 -22 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 67afbd8662ef | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 35729ea501d6 | screen_failed | S2 -4 % S4 -28 % S6 -11 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 75b6fe7e99f8 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 8c4fe35b8f74 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | bc06769b7291 | screen_failed | S2 -45 % S4 -301 % S6 -99 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 6a42e1b298c9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | cdeeea9f2554 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 9c2f2f76e9e3 | screen_failed | S2 -1276 % S4 -8498 % S6 -2822 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 9b542960adf7 | screen_failed | S2 -22 % S4 -147 % S6 -48 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 591ce8e8a169 | screen_failed | S2 -20 % S4 -134 % S6 -44 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | dbca015807a5 | screen_failed | S2 -1314 % S4 -8758 % S6 -3019 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | cee94cc9e9a5 | screen_failed | S2 -7 % S4 -48 % S6 -16 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | ae40bc23b267 | screen_failed | S2 -25186 % S4 -167904 % S6 -69067 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 7e3ff17fe8e4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | a877a773bebe | screen_failed | S2 -19 % S4 -129 % S6 -43 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | b1f5b21517d5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | f89a582d4e52 | screen_failed | S2 -11 % S4 -75 % S6 -25 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | fb16f53d53c6 | screen_failed | S2 -35 % S4 -230 % S6 -76 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 616fbf81727a | screen_failed | S2 -25172 % S4 -167855 % S6 -69044 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | eb9eca7eccf5 | screen_failed | S2 -13 % S4 -84 % S6 -28 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 9450c2b13821 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | d742c2d98387 | screen_failed | S2 -1106 % S4 -7372 % S6 -2433 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 3860016bb71e | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 64a5ae320407 | screen_failed | S2 -143493 % S4 -956618 % S6 -315685 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 566a851b021d | screen_failed | S2 2 % S4 -28 % S6 -3 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | cdf42f1e16b8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 10efa54f0a8e | screen_failed | S2 -71 % S4 -471 % S6 -186 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | f8ade95d4f37 | screen_failed | S2 -146973 % S4 -979818 % S6 -323340 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 2c0b0cffae71 | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | cccde0ac525b | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | f79fa62a6cd2 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 56fd39f1e07f | screen_failed | S2 8 % S4 97 % S6 33 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 96737a070806 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | edc2ecd3264b | screen_failed | S2 -69747 % S4 -464979 % S6 -158831 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 05f06b5c67be | screen_failed | S2 -341 % S4 -2207 % S6 -2795 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 6beb0b170a4a | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 4a1a11648800 | screen_failed | S2 -66635 % S4 -444231 % S6 -151764 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 79ba6e00faed | screen_failed |  | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 226ce41e5bf8 | screen_failed | S2 -70863 % S4 -472422 % S6 -161366 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 038eb63a71e6 | screen_failed | S2 -117779 % S4 -785193 % S6 -259114 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 4fee7a424b77 | screen_failed | S2 -3 % S4 -14 % S6 -6 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | c85f4aba6274 | screen_failed | S2 -108245 % S4 -721632 % S6 -238139 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | cabad6d43be7 | screen_failed | S2 -7173 % S4 -47819 % S6 -15780 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 00e88715c999 | screen_failed | S2 -148 % S4 -984 % S6 -324 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 175eef972bec | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 70f9c1298573 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 54c4b8ec0a8d | evaluated | S2 123 % S4 520 % S6 277 % | c0001 | 0/6 | 5.04 | underpower / overvoltage / ripple |
| 46 | 2 | uct-137 | new_topology | 88342f08c481 | screen_failed | S2 -209 % S4 -1393 % S6 -460 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 7905612c2b43 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | b33a41a49849 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | a1358087dc78 | screen_failed | S2 -3 % S4 -24 % S6 -3 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 50e4661edff1 | screen_failed | S2 -6 % S4 -41 % S6 -13 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 1a8e6d07ac1a | screen_failed | S2 -133229 % S4 -888171 % S6 -293101 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 0961b21cc81e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | bfba3f3671c3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | ce3d91f58128 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | e659b7cb84e9 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 466ca90df968 | screen_failed | S2 -70556 % S4 -470370 % S6 -160667 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 6e7025f2f679 | screen_failed | S2 -71016 % S4 -473442 % S6 -161713 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 3f3fbb57c579 | screen_failed | S2 -145987 % S4 -973247 % S6 -321171 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 141098b5dbe2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-136 | 40 | 5.04 | 6.76 | c0011 | 0/6 |

42 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | ok | ok | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 50 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 62 % |
| H1 | 0 % |
| H2 | 69 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.022 | <= 0.02 | -0.10 |
| search | S2 | vout_min | 1.76 | >= 1.8 | -0.02 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_max | 5.72 | <= 3.6 | -0.59 |
| search | S3 | ripple | 0.0844 | <= 0.05 | -0.69 |
| search | S3 | settled | 0.103 | <= 0.02 | -4.15 |
| search | S4 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.024 | <= 0.02 | -0.20 |
| search | S5 | settled | 0.0439 | <= 0.02 | -1.20 |
| heldout | H1 | vout_min | 1.63 | >= 1.8 | -0.09 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 6.95 | <= 3.6 | -0.93 |
| heldout | H3 | ripple | 0.107 | <= 0.05 | -1.14 |
| heldout | H3 | settled | 0.136 | <= 0.02 | -5.79 |
| heldout | H4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4014 s |
| model calls | 51 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2219 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 27057 s |
| simulation wall time | 4012 s |
| screening simulations | 1803 |
| screening wall time | 1663 s |
| value sizing wall time | 2102 s |
| designs proposed / invalid / duplicate | 150 / 0 / 0 |
| structures / passed the screen | 150 / 1 |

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
