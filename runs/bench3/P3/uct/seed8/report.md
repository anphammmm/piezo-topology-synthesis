# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/uct/seed8`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 15006812feee | screen_failed | S2 -301 % S4 -972 % S6 -447 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | ee5167cbf907 | screen_failed | S2 -20 % S4 -64 % S6 -47 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 6c9b139c88fc | screen_failed | S2 -225 % S4 -727 % S6 -348 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 2097576bbca8 | screen_failed |  | - | - | - | sim_failed |
| 2 | 2 | uct-005 | new_topology | 0843d6de7dc1 | screen_failed | S2 -20 % S4 -65 % S6 -421 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | fe3508a58381 | screen_failed |  | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | c73c390d3392 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 66fb0ffb9b22 | screen_failed | S2 -1815501 % S4 -5873678 % S6 -2753802 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 17e00e18ed82 | screen_failed | S2 -18971 % S4 -61368 % S6 -28289 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 2a0c2ab17d89 | screen_failed |  | - | - | - | sim_failed |
| 4 | 2 | uct-011 | new_topology | 1929b364ad93 | screen_failed | S2 -7544 % S4 -24407 % S6 -11094 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 07567243c217 | screen_failed | S2 -27862 % S4 -90139 % S6 -41022 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | ff9a23afdd7d | screen_failed | S2 -3348062 % S4 -10831963 % S6 -5159876 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | ef82de3f62c9 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 847dab1519aa | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 3462f6470262 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 58556e57fb9a | screen_failed | S2 -2324990 % S4 -7522028 % S6 -3542008 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 59184b02cf65 | screen_failed | S2 -6584427 % S4 -21302558 % S6 -9682982 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | b2196cedb59a | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 1e842cb5c177 | screen_failed | S2 -234 % S4 -727 % S6 -345 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | acbd9b0e82df | screen_failed | S2 -49 % S4 -160 % S6 -73 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 7639a021bf9a | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 600982883112 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 95a4bf0d7070 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 44b990c30af5 | screen_failed | S2 -5328597 % S4 -17239578 % S6 -7836200 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 1411c0e3e8b7 | screen_failed | S2 -44 % S4 -131 % S6 -62 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | cc4b3b046cf5 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 77eaab2b1cf6 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 8a8db993ecbd | screen_failed | S2 -35 % S4 -114 % S6 -52 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 392a1dcab7ee | screen_failed | S2 -9 % S4 -16 % S6 -32 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 2d3f2f87e6f0 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 13e39e0ee848 | screen_failed | S2 -15016 % S4 -48578 % S6 -22088 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 36c1bea5d33d | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 7c272cab1fdf | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 5a3b943092fa | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 646535676211 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | c81995ad2ee4 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | b43b236f91ee | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 3592cc3b1467 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | e01f463107d6 | screen_failed | S2 -252 % S4 -806 % S6 -771 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 87a500c2185b | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | ffe47336d7c5 | screen_failed | S2 -4444335 % S4 -14378776 % S6 -6535786 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | b31204ff3fec | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 1490b857577e | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 7d8ea52dbbf1 | screen_failed | S2 -210 % S4 -682 % S6 -313 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | dcbff934daf4 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 3fd9676f0d73 | screen_failed | S2 -517 % S4 -1671 % S6 -760 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 52683f9f8bb2 | screen_failed | S2 -786156 % S4 -2543434 % S6 -1215405 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | eecc85031759 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 726e92a1db6a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 836d41b07bb2 | screen_failed | S2 -3344709 % S4 -10821117 % S6 -5072162 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 71d726f2eebb | screen_failed | S2 -537 % S4 -1731 % S6 -790 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 717028b62a2a | screen_failed | S2 -191 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 7dcad88b5224 | screen_failed | S2 -22 % S4 -72 % S6 -424 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 97bea9cee9e1 | screen_failed | S2 -190 % S4 -615 % S6 -307 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 5fd2cfe794ed | screen_failed | S2 -2966874 % S4 -9598709 % S6 -4875768 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 8b591921d2f7 | screen_failed | S2 -47 % S4 -137 % S6 -65 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | a768905b413a | screen_failed | S2 -5230320 % S4 -16921623 % S6 -7921110 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 581726dcc1a3 | screen_failed | S2 -232 % S4 -751 % S6 -733 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | cf2e382f5b1c | screen_failed | S2 -35 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 8a05eb96065f | screen_failed | S2 -1513 % S4 -4896 % S6 -2243 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 4e41f2fb1b87 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | ae8367c1da58 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 2cf50860a4b7 | screen_failed | S2 -2587342 % S4 -8370813 % S6 -3922290 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | d21bb279b5ad | screen_failed | S2 -1192299 % S4 -3857438 % S6 -1753381 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 34161c5cb954 | screen_failed | S2 -224 % S4 -720 % S6 -330 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | bdf0ca24278c | screen_failed | S2 -3577242 % S4 -11573429 % S6 -5641315 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 2380f7fae161 | screen_failed | S2 -5067443 % S4 -16394670 % S6 -7646899 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | b9e3317b1642 | screen_failed | S2 -243 % S4 -770 % S6 -364 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | fc5ca63d4d91 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | a3015ca5d34b | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 41472de06e0f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 58d13c6c9d61 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 8ba8177ce3cf | screen_failed | S2 -1997 % S4 -6478 % S6 -3348 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 7e1914954de5 | screen_failed | S2 -190 % S4 -615 % S6 -297 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | f376a7640b13 | screen_failed | S2 -18 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | a9a441af8fd1 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 9ef45219ba33 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | e71f0ae83649 | screen_failed | S2 -1999 % S4 -6474 % S6 -2942 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 5b58f472243a | screen_failed | S2 -3778 % S4 -12225 % S6 -5557 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 844c914852fc | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | f337c697cab7 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 2ff2fdef0154 | screen_failed | S2 -1354 % S4 -4381 % S6 -1991 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | bd74b5ec313a | screen_failed | S2 -2351 % S4 -7598 % S6 -3454 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | fcb536ca3a57 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 3803e7ba6ece | screen_failed | S2 -5955099 % S4 -19266498 % S6 -8757499 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | c668ad1036bb | screen_failed | S2 -38 % S4 -122 % S6 -56 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 3371461e73ea | screen_failed | S2 -206 % S4 -667 % S6 -303 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | f1221aee6aa1 | screen_failed | S2 -7 % S4 -22 % S6 -10 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 9f4c486a1fe0 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | d5ee29b9f64f | screen_failed | S2 -1304 % S4 -4225 % S6 -1971 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 592d4b2cd1c0 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | d674eb0ceb62 | screen_failed | S2 -2967921 % S4 -9602096 % S6 -4877463 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | f16a430811b2 | screen_failed | S2 -2 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 8e5ab2617611 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 6b5beb037097 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | a878a96d9a3d | screen_failed | S2 -1 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 1ec81dc2fd1f | screen_failed | S2 -2 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 871ae808fa33 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 62fcf6714aa5 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 0ec1a8f9ff4b | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 255315359cf9 | screen_failed | S2 -2960313 % S4 -9577484 % S6 -4507126 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | e0d26850d7ee | screen_failed | S2 -213 % S4 -701 % S6 -320 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | e03a4bd894ef | screen_failed | S2 -2213812 % S4 -7162331 % S6 -3373595 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 0e3441e11f77 | screen_failed | S2 -1142042 % S4 -3694840 % S6 -2093464 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 6904284d0c51 | screen_failed | S2 -549 % S4 -1775 % S6 -807 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 9aa6fb9be9ad | screen_failed | S2 -777 % S4 -2515 % S6 -1143 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 897ac1c6aea1 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 090df3dde106 | screen_failed | S2 -2241 % S4 -7257 % S6 -3307 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 789193a40a62 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 5507d673575c | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | d54346fe17c0 | screen_failed | S2 -316 % S4 -998 % S6 -840 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 9fcef9d0dac3 | screen_failed | S2 -5270850 % S4 -17052750 % S6 -7982463 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | ff0d4ed01fc5 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | e5a7b8f04c9b | screen_failed | S2 -4340957 % S4 -14044272 % S6 -6383760 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 8c1f8eb02d3e | screen_failed | S2 -5845255 % S4 -18911119 % S6 -8595963 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 1b858322df8e | screen_failed | S2 -6404231 % S4 -20719570 % S6 -9417988 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 5252e37be30c | screen_failed | S2 -278 % S4 -898 % S6 -415 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | a44dbaa55be4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 23af6ab22e8c | screen_failed |  | - | - | - | sim_failed |
| 41 | 1 | uct-121 | new_topology | 05e95049c5f2 | screen_failed | S2 -4579104 % S4 -14814748 % S6 -6936173 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 078aa37f5a89 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 371d434cf6ba | screen_failed | S2 -253 % S4 -806 % S6 -758 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 112f37180e13 | screen_failed | S2 -1152 % S4 -3715 % S6 -1776 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 13d7eac9a2ee | screen_failed | S2 -51 % S4 -477 % S6 -118 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 47b4ea4b23fc | screen_failed | S2 -17568 % S4 -56830 % S6 -26786 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | fcabe2a81c29 | screen_failed | S2 -3213 % S4 -10382 % S6 -4905 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 213751c64f39 | screen_failed | S2 -2910 % S4 -9414 % S6 -4279 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 8a4cf6ab1071 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | de17c7d7d30b | screen_failed | S2 -1141797 % S4 -3694049 % S6 -2093059 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | e24e86e62e7f | screen_failed | S2 -1914 % S4 -6205 % S6 -2890 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 617fca4f4726 | screen_failed | S2 -14 % S4 -45 % S6 -38 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | b9005d45b89d | screen_failed | S2 -6649806 % S4 -21514077 % S6 -9779126 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 64a2e7307923 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 109ed5f4aa60 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | a74f23824816 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 2b6f675fad68 | screen_failed | S2 -2131240 % S4 -6895187 % S6 -3512112 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 74110ed7c491 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 5856c0e0a72b | screen_failed | S2 -5962989 % S4 -19292022 % S6 -8769101 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 4833baf3432d | screen_failed | S2 -268256 % S4 -867888 % S6 -411025 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | f7fcf80d0f60 | screen_failed | S2 -924 % S4 -2988 % S6 -1408 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 6bb64ce42975 | screen_failed | S2 -47 % S4 -137 % S6 -65 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 67ead9ed8978 | screen_failed | S2 -19 % S4 -63 % S6 -420 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | c130972dafa8 | screen_failed | S2 -207 % S4 -671 % S6 -697 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | c4400e535634 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 2a909a85d52d | screen_failed | S2 -2720 % S4 -8428 % S6 -4070 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 6a90eeb33416 | screen_failed | S2 -230 % S4 -738 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 5a319ba5ece5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 96d4873e4ad8 | screen_failed |  | - | - | - | sim_failed |
| 50 | 3 | uct-150 | new_topology | d56904e00133 | screen_failed | S2 -4221 % S4 -13677 % S6 -6188 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | c46863b34060 | screen_failed | S2 -4473749 % S4 -14473893 % S6 -6579042 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | a51ed88179d1 | screen_failed | S2 -4592342 % S4 -14857577 % S6 -6918370 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | db1621658b5f | screen_failed | S2 -35 % S4 -114 % S6 -52 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | ecef29e474ae | screen_failed | S2 -4426588 % S6 -6509688 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | fb029d340cc8 | screen_failed | S2 -195385 % S4 -632126 % S6 -287330 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | eb098e23e25f | screen_failed | S2 -2335 % S4 -7553 % S6 -3541 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 6da22878e4c7 | screen_failed | S2 -564 % S4 -1709 % S6 -804 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 632087828a5b | screen_failed | S2 -223292 % S4 -722415 % S6 -328371 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | a576943c1af3 | screen_failed | S2 -2487 % S4 -7640 % S6 -3707 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 047e60676eaf | screen_failed | S2 -5022 % S4 -16248 % S6 -7385 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 6ff3a078924f | screen_failed | S2 -2295 % S4 -7423 % S6 -3374 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | fa55acb4dad4 | screen_failed | S2 -5750621 % S4 -18604949 % S6 -8456795 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 169d0efbe15c | screen_failed | S2 -191 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | e78df3c7fda7 | screen_failed | S2 -6600257 % S4 -21353774 % S6 -9706261 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 7c04b03e74b0 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 15b08817c2ae | screen_failed | S2 -2966892 % S4 -9598768 % S6 -4875795 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | d4f7c7ccfd57 | screen_failed | S2 -680 % S4 -2193 % S6 -1044 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 91033aee56a3 | screen_failed | S2 -2827 % S4 -9028 % S6 -4532 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | bbffcd833571 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | c4e72d89514c | screen_failed | S2 -454034 % S4 -1468870 % S6 -719929 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 9bc8c9b514b5 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | b6d29ac490cb | screen_failed | S2 -4436360 % S4 -14352928 % S6 -6550850 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 637d731f54f5 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 56ab87b5b24d | screen_failed | S2 -4 % S4 -14 % S6 -59 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 55f9fea174e1 | screen_failed | S2 -1905 % S4 -6185 % S6 -3295 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | a09f81b923e6 | screen_failed | S2 -1219032 % S4 -3943926 % S6 -2007789 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 528773c0aad0 | screen_failed | S2 -6654781 % S4 -21530175 % S6 -9786465 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 8e2f2eee583e | screen_failed | S2 -6603250 % S4 -21363458 % S6 -9710662 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | d5b665d1622e | screen_failed | S2 -5009397 % S4 -16206874 % S6 -7366761 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 4998ff905c98 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 08ea74162c1d | screen_failed | S2 -43 % S4 -125 % S6 -62 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | c29340b4020d | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | d9e800314dfc | screen_failed | S2 -208 % S4 -673 % S6 -698 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | af841d5c28ad | screen_failed | S2 -6609566 % S4 -21383891 % S6 -9719950 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | b2533a4024c6 | screen_failed | S2 -188 % S4 -609 % S6 -277 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 9fc88e53c98a | screen_failed | S2 -2 % S4 -7 % S6 -37 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | eb4aec339b7f | screen_failed | S2 -161 % S4 -601 % S6 -269 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 192bc16df181 | screen_failed | S2 -2 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 55e9886d5bc7 | screen_failed | S2 3 % S4 5 % S6 2 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 9e41894e8ffc | screen_failed | S2 -20 % S4 -64 % S6 -43 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 279b5ff74e6a | screen_failed | S2 -127211 % S4 -411340 % S6 -439746 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 1298b0f55e31 | screen_failed | S2 -355 % S4 -1149 % S6 -601 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 7bd5c8f1b40f | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 368806dc9838 | screen_failed | S2 -449 % S4 -1453 % S6 -1067 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | ae3714cbaac4 | screen_failed | S2 -188 % S4 -608 % S6 -276 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | c62f9bf3b604 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 1effe1f681b6 | screen_failed | S2 -190 % S4 -614 % S6 -280 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 8f6ecbe0cc31 | screen_failed | S2 -5559125 % S4 -17985405 % S6 -8175184 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 5d285d861970 | screen_failed | S2 -1644942 % S4 -5321541 % S6 -2906326 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 3d8991e3f257 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | cda860985fd6 | screen_failed | S2 -2143028 % S4 -6933326 % S6 -3530567 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | be1eaa49da7d | screen_failed | S2 50 % S4 -530 % S6 33 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 8d93e9d5a243 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | 0b1f7b5863ed | screen_failed | S2 -210 % S4 -678 % S6 -700 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 56d6ec8ae44f | screen_failed | S2 -4 % S4 17 % S6 -10 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | b34965bf3d6b | screen_failed | S2 -737 % S4 -2009 % S6 -1127 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | f5384f4076d3 | screen_failed | S2 -163 % S4 -556 % S6 -241 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 82b2b79b3698 | screen_failed | S2 -1881546 % S4 -6087353 % S6 -2766979 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 8d15f4cb60f1 | screen_failed | S2 -83135 % S4 -268966 % S6 -122257 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | e0ec74350f7c | screen_failed | S2 -4042094 % S4 -13077363 % S6 -6226774 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 807fee01891e | screen_failed | S2 -3986863 % S4 -12898756 % S6 -6141701 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 79a743ec0f8d | screen_failed | S2 -200 % S4 -647 % S6 -294 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 56612be0ace0 | screen_failed | S2 -4999243 % S4 -16174021 % S6 -7571638 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 750b0213782c | screen_failed | S2 -20 % S4 -65 % S6 -422 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | f1cb93859a16 | screen_failed | S2 -2 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 221d2932159c | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 16c3cc8d9501 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 24a426c5735c | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 2c3f013da715 | screen_failed | S2 -5956758 % S4 -19271864 % S6 -8759938 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 581deb2e0d5e | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 2e55099fe852 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 569cb534199b | screen_failed | S2 -14620 % S4 -47258 % S6 -22509 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 0057fd8aeb21 | screen_failed | S2 -190 % S4 -615 % S6 -281 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 7dfa1eeb47a3 | screen_failed | S2 -26779 % S4 -86622 % S6 -39769 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 536846e7f1d8 | screen_failed | S2 -1229417 % S4 -3977525 % S6 -2365220 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 92196c58c6bb | screen_failed | S2 -21 % S4 -67 % S6 -422 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 8595ccb01dd4 | screen_failed | S2 -2 % S4 -8 % S6 -16 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | a4c894450afe | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | caaadbda0916 | screen_failed | S2 -188 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 83f4679c4fd7 | screen_failed | S2 -29189 % S4 -94413 % S6 -44578 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | 1d2896165510 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 2cba23a0d518 | screen_failed | S2 -2607635 % S4 -8436465 % S6 -3971629 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | 5893216f56ff | screen_failed | S2 -17093 % S4 -55294 % S6 -26591 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | a00b4246c697 | screen_failed | S2 -215 % S4 -692 % S6 -319 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | 4914d16770bb | screen_failed | S2 -5344867 % S4 -17292214 % S6 -8094349 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | 0a18c168c516 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | f7e639bca2f3 | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | 655ec63c3d7f | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 9b1aa900f4f6 | screen_failed | S2 -504 % S4 -1630 % S6 -741 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | f47bbd060c49 | screen_failed | S2 -16896 % S4 -54663 % S6 -25234 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | 5934780cad6d | screen_failed | S2 -196 % S4 -635 % S6 -289 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | b1d17ad94ea5 | screen_failed | S2 -774 % S4 -2384 % S6 -1075 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | 8779994c8f0b | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | 00c3227c3abb | screen_failed | S2 -7502 % S4 -24272 % S6 -11600 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 9f8f50700a9f | screen_failed | S2 -344 % S4 -1113 % S6 -506 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | 833d27fb0858 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | fc3f5f6c2047 | screen_failed | S4 -630 % S6 -288 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | e2c217c1ebb8 | screen_failed | S2 -190 % S4 -613 % S6 -280 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | f9936e5bb4db | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | d70d45af3bd5 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | 3823e7f55428 | screen_failed | S2 -231 % S4 -746 % S6 -339 % | - | - | - | underpower |
| 84 | 3 | uct-252 | new_topology | 01420a27f2c1 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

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
| wall time | 2771 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3170 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16384 s |
| simulation wall time | 2769 s |
| screening simulations | 3000 |
| screening wall time | 2610 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 252 / 0 / 0 |
| structures / passed the screen | 252 / 0 |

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
