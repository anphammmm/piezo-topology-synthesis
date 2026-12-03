# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/uct/seed7`. Stop reason: **sim_budget**. Selected design: **c0104** (uct-190).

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
| S2 | search | low frequency, mid load | 25 | 50 | 25 | 680 | 27 |
| S3 | search | high frequency, small Cp, light load | 100 | 200 | 17.5 | 4.7e+03 | 27 |
| S4 | search | low frequency, large Cp | 25 | 50 | 32.5 | 1e+03 | 27 |
| S5 | search | high frequency, large Cp, heavy load | 100 | 200 | 32.5 | 150 | 27 |
| S6 | search | hot, heavy load | 50 | 100 | 25 | 200 | 85 |
| H1 | held-out | 75 Hz, Cp +12 % | 37.5 | 75 | 28 | 470 | 27 |
| H2 | held-out | 150 Hz, Cp -20 % | 75 | 150 | 20 | 220 | 27 |
| H3 | held-out | 200 Hz, strong, open load, cold | 120 | 200 | 17.5 | 1e+04 | -20 |
| H4 | held-out | 60 Hz, Cp +20 %, warm | 30 | 60 | 30 | 470 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | uct-001 | new_topology | 3d4c81488b8a | screen_failed | S2 -652730 % S4 -959897 % S6 -191979 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 645b7630754e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 76b0ce88faf3 | screen_failed |  | - | - | - | sim_failed |
| 2 | 1 | uct-004 | new_topology | 00dcf27c30b0 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | fa27735522e5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 21ddaaa80f29 | screen_failed | S2 -1045 % S4 -1535 % S6 -372 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 67947527bf09 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | f54d60c1d0e3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 18c832672d78 | screen_failed | S2 -27 % S4 -40 % S6 -45 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 68884f05d64e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 31ec330c894b | screen_failed | S2 -57 % S4 -84 % S6 -17 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 2b11f1ebed42 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 2f8f5d7800e2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | ed41f18c6cf5 | screen_failed | S2 -663553 % S4 -975814 % S6 -195163 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | e48e03910322 | screen_failed | S2 0 % S4 -3 % S6 0 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | ea07d7f59ba1 | screen_failed | S2 -32 % S4 -47 % S6 -9 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 6b08f54cec29 | screen_failed | S2 -214159 % S4 -314939 % S6 -76401 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | c797345e196a | screen_failed | S2 -53 % S4 -81 % S6 -32 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 78deb1127f23 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 51af10095887 | screen_failed | S2 -22 % S4 -33 % S6 -6 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 0e2b6e1d99de | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 0ac7130afedb | screen_failed | S2 -36 % S4 -48 % S6 -17 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | c6dfa277485c | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | cb1845cd7afe | screen_failed | S2 -32 % S4 -46 % S6 -13 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 20dc1f0b33a9 | screen_failed | S2 -398 % S4 -585 % S6 -240 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 09eca9bd3629 | screen_failed | S2 -522178 % S4 -767910 % S6 -153593 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 51464a303785 | screen_failed | S2 -70 % S4 -103 % S6 -37 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 4f5ebb8c6c5d | evaluated | S2 139 % S4 148 % S6 63 % | c0001 | 0/6 | 8.62 | underpower / overvoltage / ripple |
| 10 | 2 | uct-029 | new_topology | c7a1372a4fb8 | screen_failed |  | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | aee67153ee53 | screen_failed | S2 -22 % S4 -33 % S6 -9 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 86b281137b9f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 4e3ab259ee42 | screen_failed | S2 -24 % S4 -35 % S6 -7 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 9ff1cc7f1dd7 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | c09f2379a771 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 3349ecc2094c | screen_failed |  | - | - | - | sim_failed |
| 12 | 3 | uct-036 | new_topology | 4cd98dd8b74a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | f109f2fa128f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 0ac0ebcbf4a5 | screen_failed | S2 -9 % S4 -12 % S6 -4 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | d1d6f21f598c | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 74a3cd331b3e | screen_failed | S2 -441358 % S4 -649055 % S6 -129880 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 05b0898489a6 | screen_failed | S2 -117 % S4 -171 % S6 -63 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | e908f4f5026f | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | b512e3fdc11e | screen_failed | S2 -661201 % S4 -972355 % S6 -194471 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | bb9f0ad65eb8 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 398748864702 | screen_failed | S2 -10 % S4 -16 % S6 -6 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | c7b58ba1051b | screen_failed | S2 -599436 % S4 -881524 % S6 -176305 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 3dd1350784b2 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | cb0718976e44 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 6970bd9eb7de | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 93bcc1c28189 | screen_failed | S2 -192 % S4 -344 % S6 -90 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 5bf790261b4f | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 8f0ac08884cf | screen_failed | S2 -413 % S4 -608 % S6 -294 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | a9be98dcc90b | screen_failed | S2 -563033 % S4 -827989 % S6 -165598 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 7e27abe394ec | screen_failed | S2 -512 % S4 -889 % S6 -296 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 142fff1eafdf | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | e02510072779 | screen_failed | S2 -649403 % S4 -955004 % S6 -191001 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 884873a79506 | screen_failed | S2 -2155 % S4 -3163 % S6 -1220 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 2518557125c0 | screen_failed | S2 -646230 % S4 -950338 % S6 -190068 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 58eb90ef73c9 | evaluated | S2 404 % S4 566 % S6 216 % | c0050 | 0/6 | -5.35 | overvoltage / ripple |
| 20 | 3 | uct-060 | new_topology | 05097904f24c | screen_failed | S2 -25 % S4 -38 % S6 -8 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | a9047488f154 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | f97daf6fabe5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 91021edf3086 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 18c59d965bb1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 96a733f5c78f | screen_failed | S2 -6 % S4 -8 % S6 -2 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | ba07347f5a31 | screen_failed | S2 -94438 % S4 -138879 % S6 -51712 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 4b458d635dd0 | screen_failed | S2 -25 % S4 -37 % S6 -7 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 1232f54277e7 | screen_failed | S2 -72 % S4 -106 % S6 -32 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 2b7105973b67 | screen_failed | S2 -9 % S4 -11 % S6 -2 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 6afc6e015c4b | screen_failed | S2 -26 % S4 -37 % S6 -8 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 0dbb6ff5d9fc | screen_failed | S2 -534694 % S4 -786315 % S6 -165529 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 71a9bd782181 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | b6bfa5fe970d | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | cf5230b202ce | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | d60796115996 | screen_failed | S2 1 % S4 1 % S6 3 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 4b5176aa741b | screen_failed | S2 -28 % S4 -39 % S6 -8 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 7cb94540c6dc | screen_failed | S2 -54 % S4 -80 % S6 -27 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | f4be4d02231b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 4d77dae2786f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 4336350bfcdc | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 225111e675c9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 29f768843b7a | screen_failed | S2 -25 % S4 -37 % S6 -80 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | ca767591ec63 | screen_failed | S2 -128952 % S4 -189635 % S6 -51186 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 0c55465cdceb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 644f1f556e81 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 851f9d28822b | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | eacc7a52058e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 3a01428969ec | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | a5e97dfe8151 | screen_failed | S2 -1 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 8048291c2bac | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 464d4b152423 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | efdfd57cc998 | screen_failed | S2 -464845 % S4 -683588 % S6 -136786 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 674ea2448a57 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 443ea2e9e571 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 861430c5b22b | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 3a957735b4c7 | screen_failed | S2 -1 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 67dfd32df7cc | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 89b939b303b0 | screen_failed | S2 -1 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 99d4e3c028c9 | screen_failed | S2 -19 % S4 -27 % S6 -6 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 30d1d000f91c | screen_failed | S2 -2 % S4 -3 % S6 -50 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | f619f0bb7d28 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 80b800054e5b | screen_failed | S2 -28 % S4 -39 % S6 -8 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 59c586cca91a | screen_failed | S2 -1389 % S4 -2042 % S6 -811 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 6ebbb79f10fe | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 2d7c25822abd | screen_failed | S2 -18834 % S4 -27697 % S6 -5539 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 4ad4261d1bd9 | screen_failed | S2 -17635 % S4 -25936 % S6 -5220 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 5132d409d662 | screen_failed | S2 -50 % S4 -71 % S6 -31 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 0452e596d533 | screen_failed | S2 -32 % S4 -47 % S6 -56 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | b93139c46b58 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 2705efdd5e83 | screen_failed | S2 -507344 % S4 -746094 % S6 -157082 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | df01a0100a5e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 0ce815d46790 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 1b64367a779a | screen_failed | S2 -2161 % S4 -3177 % S6 -635 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | b37d2bca9d83 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 4cd795d499fc | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 98c28cc3bf48 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 46c4e83625ca | screen_failed | S2 -45 % S4 -65 % S6 -22 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | dcca40ecc589 | screen_failed | S2 -22 % S4 -32 % S6 -8 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 50fcb7f15e9d | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 4a8744af56a4 | screen_failed | S2 -137184 % S4 -201741 % S6 -40486 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | c97e630e7858 | screen_failed | S2 -189 % S4 -278 % S6 -114 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | cdc782cf688d | screen_failed | S2 -552 % S4 -811 % S6 -164 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | ac18818d3dd3 | screen_failed | S2 -10984 % S4 -16152 % S6 -3526 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | fd54bc9a06b4 | screen_failed | S2 -55 % S4 -81 % S6 -16 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | a9d3b32f9025 | screen_failed | S2 -1237 % S4 -1841 % S6 -720 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 37af55dc976f | screen_failed | S2 -655630 % S4 -964162 % S6 -192832 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 495d907147b5 | screen_failed | S2 -430 % S4 -632 % S6 -127 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | df372267a41c | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | d8d51954a0cd | screen_failed | S2 -117 % S4 -92 % S6 -69 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | c52d6817de8a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | b633f0ae04e6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | b313de0b0b71 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | f44233004a65 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | d77545460fb7 | screen_failed | S2 -33 % S4 -44 % S6 -23 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | efcc1c96efbe | screen_failed | S2 -447375 % S4 -657904 % S6 -131581 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 38b17f20ef4b | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | a2888b9dce35 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 72ce20545dda | screen_failed | S2 -25 % S4 -36 % S6 -7 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | d85840905c6a | screen_failed | S2 -14 % S4 -23 % S6 -4 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | a107b7982b7a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | f22974589389 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | ab3de3f52112 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 390c3bd2142a | screen_failed | S2 -65 % S4 -96 % S6 -35 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 43b19eb47d74 | screen_failed | S2 -160 % S4 -236 % S6 -84 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 32a965424ebf | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 098c8ec16be2 | screen_failed | S2 -269620 % S4 -396500 % S6 -79300 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | ab7aba1f280f | screen_failed | S2 -6 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | dfa30db3361e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 363b280bbc7c | screen_failed | S2 -6 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | b0b5557bdcb7 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 5b519ff0c0a3 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 940c1c7d4188 | screen_failed | S2 -320800 % S4 -471764 % S6 -100209 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 414f6a66958b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 754abc55f1e8 | screen_failed | S2 -89 % S4 -130 % S6 -97 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | c7a8668485f5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 266954bc0950 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | a367c95ce19a | screen_failed | S2 -31 % S4 -46 % S6 -15 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 8824a6f2c298 | screen_failed | S2 -145 % S4 -213 % S6 -80 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | f2092e561ad4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 6538c477ae56 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 3cf5c67b2b27 | screen_failed | S2 -447368 % S4 -657895 % S6 -131579 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 89fcd18b8b09 | screen_failed | S4 -29 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | ae5b2c1fc9ad | screen_failed | S2 -380 % S4 -559 % S6 -212 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | c8fb691a9eef | screen_failed | S2 -303 % S4 -445 % S6 -96 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | ed73a3de51cb | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 75c207808f1c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 1fad4dc2df17 | screen_failed | S2 -19 % S4 -27 % S6 -6 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 70b12c062cdf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 217462e6a8a3 | screen_failed | S2 -321959 % S4 -473469 % S6 -100569 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 2209f7d57d1c | screen_failed | S2 -22 % S4 -33 % S6 -54 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 1c7bb6e7cf9b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 455b9415b9f4 | screen_failed |  | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 6eaaff020c6d | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | c2f93eb72fbf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 4fe3753dd8d2 | screen_failed | S2 -10 % S4 -14 % S6 -50 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | d27b9c3c4f51 | screen_failed | S2 -218 % S4 -284 % S6 -130 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | fd622197d878 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 14784e8ff2ef | screen_failed | S2 -111 % S4 -137 % S6 -61 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | b1518ffad582 | evaluated | S2 168 % S4 189 % S6 107 % | c0051 | 0/6 | 5.84 | underpower / overvoltage / ripple |
| 60 | 3 | uct-180 | new_topology | c6a9c74adf6b | screen_failed | S2 -593 % S4 -942 % S6 -356 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | f971fa078458 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 8b4d9370a8c9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 8fd0ec358b21 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | f66eeed791fd | screen_failed | S2 -82 % S4 -120 % S6 -46 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | cf8c123ea303 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | ee74c3f4de34 | screen_failed | S2 -15 % S4 -23 % S6 -4 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 8dc9cd314d95 | screen_failed | S2 -29 % S4 -43 % S6 -12 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 54e36c69934a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 488d914e3c9b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 36ab24272dfc | evaluated | S2 173 % S4 226 % S6 100 % | c0084 | 0/6 | 8.71 | underpower / overvoltage / ripple |
| 64 | 2 | uct-191 | new_topology | 99fc7fc55e5f | screen_failed | S2 -19 % S4 -29 % S6 -5 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | a95898feec58 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 9f536fac7cb4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 0df3f274b29e | screen_failed | S2 -447368 % S4 -657895 % S6 -131579 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | fa074f92cebb | screen_failed | S2 -55 % S4 -81 % S6 -28 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | c0a6046c377f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 649f67ec66c8 | screen_failed | S2 -296689 % S4 -436308 % S6 -105325 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | abd7afc08dd3 | screen_failed | S2 -259 % S4 -383 % S6 -148 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-028 | 48 | 8.62 | 8.87 | c0041 | 0/6 |
| c0051 | uct-179 | 48 | 5.84 | 9.93 | c0080 | 0/6 |
| c0084 | uct-190 | 8 | 8.71 | 10.75 | c0104 | 0/6 |

109 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0104**: uct-190 (origin size, topology 36ab24272dfc)

```
D1 D n1 pzn DZ33
S1 S 0 pzp ctrl=G1
L1 L n2 pzn 0.000159
D2 D 0 pzp DSCH
C1 C n2 out 4.52e-05
D3 D pzp out DSI
S2 S 0 pzn ctrl=G1
D4 D n1 pzp DSCH
C2 C n2 n3 8.22e-06
L2 L n2 n3 6.49e-05
G1 SYNC ton=1.58e-05s phase=-0.244 edges=pos
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.34 | 3.34 | 3.66e+03 | 0.0071 | 11.7 | 29.3 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.25 | 3.25 | 3.61e+03 | 0.0142 | 5.42 | 14.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.51 | 3.59 | 4.13e+03 | 0.00333 | 1.12 | 75.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S4 | 1.24 | 3.23 | 3.66e+03 | 0.0149 | 3.55 | 9.85 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.34 | 3.37 | 3.46e+03 | 0.00375 | 23.9 | 37.6 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.31 | 3.39 | 3.69e+03 | 0.00704 | 19 | 30.6 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.33 | 3.29 | 3.55e+03 | 0.00965 | 8.05 | 21.3 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| H2 | 1.43 | 3.46 | 3.78e+03 | 0.00457 | 19.4 | 54.6 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 1.36 | 3.52 | 4.29e+03 | 0.00329 | 0.519 | 102 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| H4 | 1.32 | 3.33 | 3.64e+03 | 0.0121 | 7.87 | 14.3 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0104: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.34 | >= 1.8 | -0.25 |
| search | S1 | ripple | 3.66 | <= 0.05 | -72.18 |
| search | S2 | vout_min | 1.25 | >= 1.8 | -0.30 |
| search | S2 | ripple | 3.61 | <= 0.05 | -71.28 |
| search | S3 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S3 | ripple | 4.13 | <= 0.05 | -81.65 |
| search | S4 | vout_min | 1.24 | >= 1.8 | -0.31 |
| search | S4 | ripple | 3.66 | <= 0.05 | -72.28 |
| search | S5 | vout_min | 1.34 | >= 1.8 | -0.25 |
| search | S5 | ripple | 3.46 | <= 0.05 | -68.20 |
| search | S6 | vout_min | 1.31 | >= 1.8 | -0.27 |
| search | S6 | ripple | 3.69 | <= 0.05 | -72.72 |
| heldout | H1 | vout_min | 1.33 | >= 1.8 | -0.26 |
| heldout | H1 | ripple | 3.55 | <= 0.05 | -69.96 |
| heldout | H1 | settled | 0.0749 | <= 0.02 | -2.75 |
| heldout | H2 | vout_min | 1.43 | >= 1.8 | -0.21 |
| heldout | H2 | ripple | 3.78 | <= 0.05 | -74.51 |
| heldout | H3 | vout_min | 1.36 | >= 1.8 | -0.24 |
| heldout | H3 | ripple | 4.29 | <= 0.05 | -84.71 |
| heldout | H3 | settled | 0.0246 | <= 0.02 | -0.23 |
| heldout | H4 | vout_min | 1.32 | >= 1.8 | -0.27 |
| heldout | H4 | ripple | 3.64 | <= 0.05 | -71.76 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3357 s |
| model calls | 67 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3192 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19983 s |
| simulation wall time | 3355 s |
| screening simulations | 2370 |
| screening wall time | 2425 s |
| value sizing wall time | 616 s |
| designs proposed / invalid / duplicate | 198 / 0 / 0 |
| structures / passed the screen | 198 / 4 |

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
