# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/uct/seed9`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | d531aa90eb42 | screen_failed | S2 -331 % S4 -487 % S6 -189 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | a0f8554f5028 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | be983c2e3187 | screen_failed | S2 -461201 % S4 -678237 % S6 -135647 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | fe3ee5cab36a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | d407946bdbda | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 3a62e4c09672 | screen_failed | S2 -927 % S4 -1363 % S6 -273 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | cd9369e28b1a | screen_failed | S2 -457133 % S4 -672254 % S6 -134451 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 2b75450fcf7e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 6ef575f3e53d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | dccc1e262ee9 | screen_failed | S2 -58343 % S4 -85799 % S6 -17160 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 371fac750c2b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 41ba93dadb55 | screen_failed | S2 1 % S4 2 % S6 -2 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 9a0cd540d6cc | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | aa230bd225d2 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 8e1e66220a63 | screen_failed | S2 -26 % S4 -37 % S6 -8 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | a6c4b40b203b | screen_failed | S2 -34 % S4 -49 % S6 -10 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 7c34b509085b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 6772bd085c27 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 8b6d3e81ae71 | screen_failed | S2 -418 % S4 -614 % S6 -243 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 727bb6b9a053 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 4c72fa266bce | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 987e8191f0d2 | screen_failed | S2 -665837 % S4 -979172 % S6 -195834 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | e0d5e9134f30 | screen_failed | S2 -663869 % S4 -976278 % S6 -195256 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | b7c82d0d9111 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 8607553085ef | screen_failed | S2 -18036 % S4 -26524 % S6 -10604 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | e2a6657cee8e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 2c851225af9e | screen_failed | S2 -318215 % S4 -467960 % S6 -99410 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 07bfad2d2d84 | screen_failed | S2 -25 % S4 -37 % S6 -9 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | aecc1e9ecdf2 | screen_failed | S2 -22 % S4 -32 % S6 -6 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 6e006d46deb4 | screen_failed | S2 -262877 % S4 -386584 % S6 -93311 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | af961c0fe134 | screen_failed | S2 -2 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 2ecf23f88726 | screen_failed | S2 6 % S4 6 % S6 1 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 978e2d3bfcce | screen_failed | S2 -26 % S4 -36 % S6 -8 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 3e3dbb4ebab6 | screen_failed | S2 -50 % S4 -73 % S6 -23 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 68430161f845 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 27cd871f943d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 3ad01183732b | screen_failed | S2 -627392 % S4 -922635 % S6 -184529 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 9d63ef022ae6 | screen_failed |  | - | - | - | sim_failed |
| 13 | 3 | uct-039 | new_topology | c219c372d7dc | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | e09cfec9c54e | screen_failed | S2 -26 % S4 -41 % S6 -10 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 2a53a5885464 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | e6d606caeb3c | screen_failed | S2 -20 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | c957161bdacf | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 9e750f7f77d4 | screen_failed | S2 -6077 % S4 -8936 % S6 -3614 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 1173ccf1c25b | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | d839de7066b9 | screen_failed | S2 -643826 % S4 -946804 % S6 -189361 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 43761eed2c17 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 4610465041f0 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | a223aeeac5e7 | screen_failed | S2 -2 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | b343a6cb86fe | screen_failed | S2 -641325 % S4 -943125 % S6 -188625 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 6d5bf09d26e7 | screen_failed | S2 -945 % S4 -1389 % S6 -278 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 9c745156330d | screen_failed | S2 -317040 % S4 -466235 % S6 -99040 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 2357bf52ac60 | screen_failed | S2 -20 % S4 -29 % S6 -8 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 6945e24c0534 | screen_failed | S2 203 % S4 257 % S6 33 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | dd908e3f792d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | f4afacc76af6 | screen_failed | S2 5 % S4 6 % S6 1 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | c9eebd4c16d2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | e250ce3b890a | screen_failed | S2 -33 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | e5a56b0400ec | screen_failed | S2 -138 % S4 -210 % S6 -80 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | a28722819021 | screen_failed | S2 -300847 % S4 -442422 % S6 -94006 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 718b57fabf85 | screen_failed | S2 -43 % S4 -62 % S6 -64 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | a6a91dc3ca76 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | b70ec80197ae | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | d99fd1591de0 | screen_failed | S2 -659968 % S4 -970541 % S6 -194108 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 7229d856759f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | b1988560da27 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | bb19ff3abb5a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 0891caba1554 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | b36e0c7037bc | screen_failed | S2 -169 % S4 -311 % S6 -86 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 5172b2ab4a5e | screen_failed | S2 -296687 % S4 -436305 % S6 -105325 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 5c7188e5d773 | screen_failed | S2 -132 % S4 -154 % S6 -79 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | f3a492b40f4a | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 50461545c778 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 9fee4b5ddd55 | screen_failed | S2 -9 % S4 -11 % S6 -2 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | c35c2c426c17 | screen_failed | S2 -36 % S4 -53 % S6 -11 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 5729759b357d | screen_failed | S2 -396140 % S4 -582559 % S6 -126288 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 0030dfaf672b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 08ab1e0e5581 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | e4edc2eeb222 | screen_failed | S2 -20 % S4 -31 % S6 -6 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | bcc710be0dc3 | screen_failed | S2 -655194 % S4 -963521 % S6 -192705 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 794856d21655 | screen_failed | S2 -4 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 3df5c59b61ca | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 8e4ca9d775c8 | screen_failed | S2 -589305 % S4 -866625 % S6 -173325 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | dc9889462803 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | ed6e8eb24b16 | screen_failed | S2 -55623 % S4 -81799 % S6 -26517 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 4d0a30921d79 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 1d6dda02e38a | screen_failed | S2 -55623 % S4 -81799 % S6 -26517 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | c5d02d15f5c5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 786ad4bd9e34 | screen_failed | S2 -399852 % S4 -588018 % S6 -123872 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 0dab0adc33a4 | screen_failed | S2 -10 % S4 -15 % S6 -3 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 59f5449f7c8a | screen_failed | S2 -658913 % S4 -968990 % S6 -193798 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 92c23b339c66 | screen_failed | S2 -2 % S4 -16 % S6 -1 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 1da96bd9daf3 | screen_failed | S2 -49 % S4 -73 % S6 -25 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 830d89cc38b6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 725e8738e36b | screen_failed | S2 -105 % S4 -154 % S6 -58 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 50d91f881337 | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | df7a61c15938 | screen_failed |  | - | - | - | sim_failed |
| 33 | 2 | uct-098 | new_topology | 5205c4999c5c | screen_failed | S2 -8 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 558df06af37b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 3a0e0c2127a2 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | b4a6203a4b4f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | ceae90388707 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | c33cebb0cfd9 | screen_failed | S2 -438 % S4 -645 % S6 -252 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | a2e58d00f8d9 | screen_failed | S2 -643289 % S4 -946014 % S6 -189203 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 725134c06ec2 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | d4ec87a2cc70 | screen_failed | S2 -672161 % S4 -988473 % S6 -197695 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 5d23d84ac409 | screen_failed | S2 -726 % S4 -1068 % S6 -422 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 7775c71a6229 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | ef76333af0c7 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | d98e9bec84a1 | screen_failed | S2 -106 % S4 -156 % S6 -61 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | aa6073d7183b | screen_failed | S2 -447306 % S4 -657817 % S6 -131546 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 0fa298700540 | screen_failed | S2 -625143 % S4 -919328 % S6 -183866 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 9df297f3a26e | screen_failed | S2 -0 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 04ac24d6e461 | screen_failed | S2 -47 % S4 -70 % S6 -22 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 6297cd423273 | screen_failed | S2 -313116 % S4 -460465 % S6 -99923 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 7ee7de076808 | screen_failed | S2 -59 % S4 -87 % S6 -29 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | dd8412c6670d | screen_failed | S2 -9391 % S4 -13810 % S6 -3050 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 559d8e22f864 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | f2c316c33e59 | screen_failed | S2 -1159 % S4 -1706 % S6 -674 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 79bfc7d1ef62 | screen_failed | S2 -11417 % S4 -16792 % S6 -3358 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 0befd2d28006 | screen_failed | S2 -23 % S4 -34 % S6 -57 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | a83021d2732d | screen_failed | S2 -98 % S4 -128 % S6 -52 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | a5c82e487017 | screen_failed | S2 -90 % S4 -132 % S6 -47 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 9e7df36dc366 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 6b6b1a27b42a | screen_failed | S2 -23 % S4 -33 % S6 -10 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 1f411385f118 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | f0a71c9d2d1e | screen_failed | S2 -42 % S4 -63 % S6 -12 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 046d273fb853 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | d52549d63cd3 | screen_failed | S2 -145 % S4 -215 % S6 -79 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 70eec721f758 | screen_failed | S2 -46 % S4 -67 % S6 -21 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 1a1e2ec99562 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | a0594ec13011 | screen_failed |  | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 21d80c15a954 | screen_failed | S2 -585023 % S4 -860328 % S6 -172066 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | ec155a5622f3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 0dcd28cdde83 | screen_failed | S2 -88 % S4 -129 % S6 -48 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 5b03653d3179 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 84119bd2905a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | fef582eea09d | screen_failed |  | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 2e77c4ffd6fd | screen_failed | S2 -55637 % S4 -81819 % S6 -26514 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 67e691133168 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | d520da35fced | screen_failed | S2 -23 % S4 -34 % S6 -5 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | b1b7506bad45 | screen_failed | S2 -441190 % S4 -648809 % S6 -129762 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 6a93d6e2c6cc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 85565b6c27ce | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 3e5c1b5af506 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 80d4a432edff | screen_failed | S2 -206398 % S4 -303527 % S6 -60705 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 14f6d3dccbda | screen_failed | S2 -18 % S4 -27 % S6 -6 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 665f69291b92 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 5dd546db1220 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | f3738f7a6cdf | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 14d7a7074544 | screen_failed | S2 -43 % S4 -65 % S6 -22 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | f48ca032ab35 | screen_failed | S2 -164636 % S4 -242112 % S6 -48422 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | dabfc123fa9a | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | eb260710619b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 59b8f02005ac | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | f1a67f214140 | screen_failed | S2 -21 % S4 -31 % S6 -55 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | d28941536355 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 48d1b5b5703a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | bea6e6e1a86f | screen_failed | S2 -27 % S4 -39 % S6 -8 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | b2b1fd0dfcea | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | c196a5c13c7d | screen_failed | S2 -237729 % S4 -349601 % S6 -69920 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 19e056987cf9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | fd949161029b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 94d75789a076 | screen_failed | S2 -568344 % S4 -835799 % S6 -167160 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 893d4e20bc04 | screen_failed | S2 -23 % S4 -32 % S6 -7 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | d887aee8f132 | screen_failed | S2 -302294 % S4 -444550 % S6 -94456 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 4a5c7dd23b46 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 74b26a541828 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 620bd76a7e58 | screen_failed | S2 -497005 % S4 -730889 % S6 -146178 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 22ba69da4d7b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 312be06f3fe8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | afdb0aed0a33 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 8bc00a15820e | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | c5724c5b9ee6 | screen_failed | S2 -8977 % S4 -13201 % S6 -2733 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 5604ffc6fd0d | screen_failed | S2 -2952 % S4 -4340 % S6 -1786 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 43968c40619b | screen_failed | S2 -32 % S4 -47 % S6 -13 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 044fc1a328b5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | d7fa366cf5db | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | d29852e6d046 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | e68efb695a99 | screen_failed | S2 -28 % S4 -38 % S6 -8 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 4279617ca879 | screen_failed | S2 -562915 % S4 -827817 % S6 -165564 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | f5eaa5f7d027 | screen_failed | S2 -21 % S4 -32 % S6 -6 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | f8593748e380 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | a382a6455d86 | screen_failed | S2 -214 % S4 -320 % S6 -120 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 0c963158d6c3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 7816e989aa64 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | b342235f6053 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 68c3478e51e5 | screen_failed | S2 -732 % S4 -1077 % S6 -425 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 9d102196f6d8 | screen_failed | S2 -767 % S4 -1128 % S6 -446 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 6165186f039f | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 0b0b0be43a7f | screen_failed | S2 -86 % S4 -127 % S6 -62 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | ce558ae93487 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 32053d247342 | screen_failed | S2 -18 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | efd2c913d49a | screen_failed | S2 -664964 % S4 -977889 % S6 -195578 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 8bf80b4a5a23 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | c261d96db503 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | b408cc456460 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 41fa286b9756 | screen_failed | S2 -24 % S4 -35 % S6 -7 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | f1c72e842b6b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | b380d0a54fc1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 4eda88304302 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 17cb09d271e1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 4905a5a26817 | screen_failed | S2 -2 % S4 -3 % S6 -0 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | bbe8c94872b9 | screen_failed | S2 -863 % S4 -1269 % S6 -561 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 94aaaae56880 | screen_failed | S2 -634300 % S4 -932794 % S6 -186559 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | f7b050a08214 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | f1b35c220eab | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 5abc834f3e04 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 27902074dd51 | screen_failed | S2 -37416 % S4 -55023 % S6 -12075 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 78b6cae155d3 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 154b6cff01da | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | cdeef8b41e67 | screen_failed | S2 -665941 % S4 -979326 % S6 -195865 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 15609b9b0044 | screen_failed | S2 -178768 % S4 -262895 % S6 -71390 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | e019ee4e9a09 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | ef51c159b2ba | screen_failed |  | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | daf63cb4b93c | evaluated | S2 88 % S4 109 % S6 62 % | c0001 | 0/6 | -6.49 | sim_failed / pinned / underpower |
| 73 | 1 | uct-217 | new_topology | 221ae9cf87d5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | c6b3ebe63b1e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | aeffb3f01773 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | ae1d15be825b | screen_failed | S2 -8 % S4 -10 % S6 -2 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | db1a75bcd4a8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | c1728fa68de7 | screen_failed | S2 -214 % S4 -276 % S6 -128 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 3bf5cdbfb93b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 2f2ccabb4309 | screen_failed | S2 -538508 % S4 -791924 % S6 -158395 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | a56a02d2e079 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 514113cde9bc | screen_failed |  | - | - | - | sim_failed |
| 76 | 2 | uct-227 | new_topology | b7988e189995 | screen_failed | S2 -44 % S4 -65 % S6 -20 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | 420c760c866b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 6127572db6f3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 656c7b5be30e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | fee9d8705602 | screen_failed | S2 -469 % S4 -689 % S6 -164 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 3273ac8ae297 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | 1060294e0044 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | 0db15a2f0ddc | screen_failed | S2 -490979 % S4 -722028 % S6 -152008 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | 6642b5b8cf09 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | 892a855bce1f | screen_failed | S2 -19 % S4 -29 % S6 -7 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | cf0ab20d5fb9 | screen_failed | S2 -50 % S4 -73 % S6 -24 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | a9416f9b38b6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 6fafc65371aa | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | 5dd6ac404e0c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | ddee7808f738 | screen_failed | S2 -40 % S4 -59 % S6 -18 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | 36d3f61747a4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | 1085f6e21c2f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | 4319574f7cc8 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | aaf99cfc130e | screen_failed | S2 -20 % S4 -29 % S6 -8 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | c15ab3954fa0 | screen_failed | S2 2 % S4 1 % S6 1 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | 57264caf79a8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | 3833547f1b5c | screen_failed | S2 -612 % S4 -901 % S6 -363 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | cb4725c44e07 | screen_failed | S2 -2 % S4 -3 % S6 -47 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | 6795f66d36f6 | screen_failed | S2 -119 % S4 -176 % S6 -64 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | 53d58acb7c7e | screen_failed | S2 6 % S4 6 % S6 1 % | - | - | - | underpower |
| 84 | 3 | uct-252 | new_topology | 7941385ebd34 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 85 | 1 | uct-253 | new_topology | 6ee741e47245 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 85 | 2 | uct-254 | new_topology | 49c691fd9457 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 25 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 94 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.022 | <= 0.02 | -0.10 |
| search | S2 | ripple | 0.0831 | <= 0.05 | -0.66 |
| search | S2 | startup | 0.518 | <= 0.4 | -0.30 |
| search | S2 | settled | 0.0873 | <= 0.02 | -3.37 |
| search | S3 | vout_max | 4.21 | <= 3.6 | -0.17 |
| search | S3 | settled | 0.0314 | <= 0.02 | -0.57 |
| search | S4 | vout_min | 1.79 | >= 1.8 | -0.00 |
| search | S4 | ripple | 0.0571 | <= 0.05 | -0.14 |
| search | S4 | startup | 0.759 | <= 0.4 | -0.90 |
| search | S4 | settled | 0.0621 | <= 0.02 | -2.10 |
| search | S5 | vout_min | 1.74 | >= 1.8 | -0.04 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 1.55 | >= 1.8 | -0.14 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | startup | 0.412 | <= 0.4 | -0.03 |
| heldout | H1 | settled | 0.0361 | <= 0.02 | -0.80 |
| heldout | H3 | vout_max | 4.95 | <= 3.6 | -0.38 |
| heldout | H3 | settled | 0.0381 | <= 0.02 | -0.90 |
| heldout | H4 | vout_min | 1.63 | >= 1.8 | -0.10 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0378 | <= 0.02 | -0.89 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3251 s |
| model calls | 85 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17585 s |
| simulation wall time | 3249 s |
| screening simulations | 2997 |
| screening wall time | 2998 s |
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
