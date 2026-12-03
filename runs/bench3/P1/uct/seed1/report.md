# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P1/uct/seed1`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | dcc4f1229e9d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 0adfaba9f9cd | screen_failed | S2 4 % S4 11 % S6 6 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 8ef0de9671e9 | screen_failed | S2 -2178 % S4 -14480 % S6 -4920 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 456aac09a141 | screen_failed | S2 -56192 % S4 -374614 % S6 -123627 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | b61db75ba56c | screen_failed | S2 -3 % S4 -31 % S6 -8 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 9c7800a08902 | screen_failed | S2 -146557 % S4 -977048 % S6 -322426 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | e1d4d569a3a1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 28bee71a5f3c | screen_failed | S2 1 % S4 0 % S6 0 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | c26590e38ded | screen_failed | S2 -4 % S4 -26 % S6 -1 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 72f1fe225ed6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 6405dd8edc1f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 43add12aa2ce | screen_failed | S2 -1143 % S4 -7619 % S6 -2514 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 40dbc2f0b0fd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 4ca53fd08f20 | evaluated | S2 60 % S4 123 % S6 109 % | c0001 | 0/6 | 8.34 | underpower / overvoltage / ripple |
| 5 | 3 | uct-015 | new_topology | de27500fe7e1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 4fb9c9c2fcff | screen_failed | S2 -9330 % S4 -62199 % S6 -20538 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | fa94fcc0c693 | screen_failed | S2 -83 % S4 -551 % S6 -182 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | b8b0c121421c | screen_failed | S2 -20 % S4 -192 % S6 -45 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 6dec581ef3d7 | screen_failed | S2 -6 % S4 -35 % S6 -12 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 796c0ec45fe1 | screen_failed |  | - | - | - | sim_failed |
| 7 | 3 | uct-021 | new_topology | de3d5fa3b3ea | screen_failed | S2 -59 % S4 -393 % S6 -135 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | d98f7376a9a1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 1b62cf16e488 | screen_failed | S2 -47555 % S4 -317010 % S6 -116855 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | b4b5606d7d36 | screen_failed | S2 -5 % S4 -32 % S6 -23 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | c9219a09d9b7 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 74a24f031fa0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 595f334853c9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | da417b5d51e1 | screen_failed | S2 -98686 % S4 -657904 % S6 -217108 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 4ed997fc6d4f | evaluated | S2 81 % S4 187 % S6 156 % | c0042 | 0/6 | 8.02 | underpower / overvoltage / ripple |
| 10 | 3 | uct-030 | new_topology | 0ce68eabde41 | screen_failed | S2 -20 % S4 -136 % S6 -45 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | beb29ebec7f2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 082d040d6703 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 5097a51d8a17 | screen_failed | S2 -1 % S4 -8 % S6 -16 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | da45f4deed1d | screen_failed | S2 -1 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 8554f5b2ca29 | screen_failed | S2 -48 % S4 -316 % S6 -120 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 0a4284b75203 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 307611fafc00 | screen_failed |  | - | - | - | sim_failed |
| 13 | 2 | uct-038 | new_topology | 14d43828a406 | screen_failed | S2 -146442 % S4 -976283 % S6 -322173 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | a61443989bd9 | screen_failed | S2 -5124 % S4 -34169 % S6 -11274 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 5be8e1a487e7 | screen_failed | S2 -16 % S4 -109 % S6 -36 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 7d63df858f68 | screen_failed | S2 -136 % S4 -906 % S6 -299 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 6df1ec8c7457 | evaluated | S2 80 % S4 189 % S6 164 % | c0075 | 0/6 | -12.63 | underpower / slow_start / not_settled / ripple |
| 15 | 1 | uct-043 | new_topology | 33fe12ec2f3b | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | cc744a46463e | screen_failed | S2 0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | f8c694133621 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | c0ec21582a12 | screen_failed | S2 -4007 % S4 -26713 % S6 -8816 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 2e16a33abe2a | screen_failed | S2 -26080 % S4 -173866 % S6 -57376 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | d7ea5e7ce332 | screen_failed | S2 -220 % S4 -1467 % S6 -484 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | e9a6ec814448 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 3912a9a05070 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 7a12e8d972ba | screen_failed | S2 -64995 % S4 -433301 % S6 -148041 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | e135885c05a7 | screen_failed | S2 -135449 % S4 -902991 % S6 -297987 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | cff5e4a4bfa9 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 0397f013f523 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 385325e472fc | screen_failed | S2 -89833 % S4 -598887 % S6 -207022 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | f1c82c9f3844 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 8e0a197dd442 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 49ce8eb78b30 | screen_failed | S2 -130781 % S4 -871871 % S6 -287718 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | cb71ecd750b1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | e7185d2b199e | screen_failed | S2 -117730 % S4 -784863 % S6 -266724 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | e6e4b0e2798d | screen_failed | S2 -1 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 952212a1b36a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 5918f19c6bbf | screen_failed | S2 -113655 % S4 -757702 % S6 -250042 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 2e164bf15b74 | screen_failed | S2 -328 % S4 -2190 % S6 -775 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 2cc63ac93bae | screen_failed | S2 -44 % S4 -296 % S6 -98 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 7149c3036576 | screen_failed | S2 -2846 % S4 -18976 % S6 -6535 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 59980d4932b4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 92baca76463f | screen_failed | S2 -21 % S4 -144 % S6 -49 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | e8c4ec0acab1 | screen_failed | S2 -92597 % S4 -617312 % S6 -203713 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | e8ec2d236c05 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 0390271358ea | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 16e08a5a7203 | screen_failed | S2 -18075 % S4 -120499 % S6 -41316 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 59c557e2724e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 23f8ea85a32a | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 99d97db7518f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 4008932d002c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 3ad443bc4ade | screen_failed | S2 -71540 % S4 -476936 % S6 -162903 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 763e384edaee | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 94e4e91460b5 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 317b5aa2b47a | screen_failed | S2 -0 % S4 4 % S6 1 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | bc8ef823ba5c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 6e0406a69396 | screen_failed | S2 -379 % S4 -2524 % S6 -833 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 90bc6ef81f5f | screen_failed | S2 -119 % S4 -793 % S6 -262 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 1110c50ee2c0 | screen_failed | S2 -523 % S4 -3484 % S6 -1150 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 17361f3f4840 | screen_failed | S2 -139391 % S4 -929274 % S6 -306660 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 2693d005a64b | screen_failed | S2 -89 % S4 -275 % S6 -177 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | f27f8bf16177 | screen_failed | S2 -146540 % S4 -976933 % S6 -322388 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 998f4e073e65 | screen_failed | S2 -48260 % S4 -321731 % S6 -106180 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 3d8c300a42ed | screen_failed | S2 -40 % S4 -267 % S6 -89 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 2a795f75fc70 | screen_failed | S2 -139509 % S4 -930061 % S6 -306920 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 3581d9860f0d | screen_failed | S2 -9 % S4 -58 % S6 -19 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 929aa8859b5a | screen_failed | S2 -1 % S4 -8 % S6 -16 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 898f53cd3ab5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | d26a306f22df | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 40cb3cfaa602 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | e514461e6bb5 | screen_failed | S2 -62785 % S4 -418568 % S6 -143021 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 9323ac32decc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | ad921524ba61 | screen_failed | S2 -105 % S4 -655 % S6 -228 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | f56cb47241c3 | screen_failed | S2 -18 % S4 -118 % S6 -40 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 6d57ef61d46d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 42e0b5f39236 | screen_failed | S2 -49 % S4 -326 % S6 -111 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | ba9153982926 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 8c957d8b58ed | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | ec36f536c9b3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 2bee1db50260 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 29ae1f9aab1f | screen_failed | S2 -241 % S4 -1603 % S6 -529 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 49f6535baf5d | screen_failed |  | - | - | - | sim_failed |
| 36 | 3 | uct-108 | new_topology | e4573e8355b5 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | f65c1dd42d75 | screen_failed | S2 -3142 % S4 -20947 % S6 -6912 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | bd8f28d11144 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 520d48d981b1 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | c2089fa28b05 | screen_failed | S2 -23 % S4 -155 % S6 -51 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 5425a273063b | screen_failed | S2 -99 % S4 -310 % S6 -200 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | b7ba22c66d3f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 2008ac564330 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | ae864c3445c5 | screen_failed | S2 -12 % S4 -85 % S6 -27 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 5136b91be907 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 873575855b3d | screen_failed | S2 -119 % S4 -808 % S6 -265 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 359ee420c7ab | screen_failed | S2 -1 % S4 -6 % S6 -28 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 5d78f6bb183a | screen_failed | S2 -693 % S4 -4621 % S6 -1566 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 4aa8e0481bcd | screen_failed | S2 -192 % S4 -1254 % S6 -505 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 5e2d6a47849e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 04d7a1143e70 | screen_failed | S2 -9192 % S4 -61280 % S6 -20222 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | a049423b37f8 | screen_failed | S2 -144293 % S4 -961964 % S6 -317444 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 28f59ccc244d | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 63c7f7c2bdb2 | screen_failed | S2 -658 % S4 -4384 % S6 -1447 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 63b6d37be7e6 | screen_failed | S2 -276 % S4 -1839 % S6 -607 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 39f0b9eb5c96 | screen_failed | S2 -548 % S4 -3654 % S6 -1206 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | a3c8208bb8eb | screen_failed | S2 -146669 % S4 -977794 % S6 -322672 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 4dc85c752cc9 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | b9ce13940b7d | screen_failed | S2 -59608 % S4 -397393 % S6 -135805 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 60c3dd562aad | screen_failed | S2 -52491 % S4 -349940 % S6 -119634 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | f16c790cb4d6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | ba74a996944d | screen_failed | S2 -193 % S4 -1288 % S6 -425 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 0a9fb5012c7b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 216ef2638e2c | screen_failed | S2 -69401 % S4 -462677 % S6 -158047 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 10f82941213f | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 3b37df78f341 | screen_failed | S2 -45 % S4 -206 % S6 -102 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | bfcdfd8048f2 | screen_failed | S2 -107378 % S4 -715854 % S6 -243601 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | a38b6acea2d2 | screen_failed | S2 -5 % S4 -36 % S6 -12 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | d77fa1d16a93 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 2492e16c5a80 | screen_failed | S2 -80491 % S4 -536608 % S6 -183208 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | ed78a8eb8939 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | ea680998c17e | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | cc82080753cd | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | fadb82e229ca | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 98a3e8f2f99d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | e73b2a25c840 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 3c813a5583e4 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | ed2dc5a35469 | screen_failed | S2 -18569 % S4 -123794 % S6 -50407 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 09b2773b055c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | f5b05b6f167b | screen_failed | S2 -109 % S4 -724 % S6 -263 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 9baa8be6c79e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 12107b53c513 | screen_failed | S2 1 % S4 0 % S6 1 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | adc7148974a1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | cb420407be3b | screen_failed | S2 -54 % S4 -364 % S6 -131 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 75619d97ca81 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 35cb09ab8af6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 2e11e6c4d8e0 | screen_failed | S2 -160 % S4 -1069 % S6 -392 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | de262cee40ac | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | bcb5925df48a | screen_failed | S2 -48079 % S4 -320500 % S6 -118545 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 15e120fbf217 | screen_failed |  | - | - | - | sim_failed |
| 55 | 1 | uct-163 | new_topology | 8c2f865534b5 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 8929930163dd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 87d1116fc728 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 94045bf8b279 | screen_failed | S2 -5 % S4 -33 % S6 -37 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 89811d1337b5 | screen_failed | S2 -62003 % S4 -413343 % S6 -143021 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 24a8f9694727 | screen_failed | S2 -96205 % S4 -641369 % S6 -218022 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 82142eaa51b9 | screen_failed | S6 -10 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 16d5e8a4fc78 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | f3b7d324df59 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 8dcfa37e0f27 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | ac86615c4412 | screen_failed | S2 -14 % S4 -91 % S6 -30 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | e9a6fcd49de0 | screen_failed | S2 -146956 % S4 -979710 % S6 -323304 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | e0394acd4761 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 46e031559c27 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 76690969fde7 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 04818989e040 | screen_failed | S2 -248 % S4 -1649 % S6 -561 % | - | - | - | underpower |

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
| c0001 | uct-014 | 48 | 8.34 | 9.12 | c0050 | 0/6 |
| c0042 | uct-029 | 48 | 8.02 | 8.02 | c0081 | 0/6 |
| c0075 | uct-042 | 48 | -12.63 | 15.14 | c0146 | 0/6 |

148 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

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
| S1 | 44 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 69 % |
| H1 | 0 % |
| H2 | 75 % |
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

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2991 s |
| model calls | 60 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19766 s |
| simulation wall time | 2988 s |
| screening simulations | 2112 |
| screening wall time | 1872 s |
| value sizing wall time | 919 s |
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
