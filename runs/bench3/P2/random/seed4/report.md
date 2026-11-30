# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/random/seed4`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 6a981fb6cee4 | screen_failed | S2 -12 % S4 -59 % S6 -63 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 5f7b4158fd68 | screen_failed | S2 -657899 % S4 -3092123 % S6 -1447377 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | c4f74146b6a9 | screen_failed | S2 -627549 % S4 -2949494 % S6 -1380612 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | a433f213b3b5 | screen_failed | S2 -821356 % S4 -3860373 % S6 -1824998 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 54d9f0280e6a | screen_failed | S2 -601523 % S4 -2827160 % S6 -1336813 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 1a8340ab2800 | screen_failed | S2 -6848 % S4 -32184 % S6 -15068 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | f08de59953b6 | screen_failed | S2 -1999 % S4 -9397 % S6 -4400 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 1c0d63bbdc95 | screen_failed | S2 -334 % S4 -1465 % S6 -755 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | b138abbb4d19 | screen_failed | S2 -10 % S4 -49 % S6 -26 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 15f49d121b84 | screen_failed | S2 -790065 % S4 -3713306 % S6 -1760557 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | adc1e8134d6e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 3767e3ba4e2e | screen_failed | S2 -25363 % S4 -119202 % S6 -56427 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 16fa85a5345d | screen_failed | S2 -49042 % S4 -230495 % S6 -109675 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 97cdfb45c919 | screen_failed | S2 -133 % S4 -626 % S6 -293 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 6e97bf1e8728 | screen_failed | S2 -30937 % S4 -145405 % S6 -68065 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 662c88e26e19 | screen_failed | S2 -80236 % S4 -377110 % S6 -172496 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 5873e55b3fb0 | screen_failed | S2 -77459 % S4 -364059 % S6 -184880 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 050659568321 | screen_failed | S2 -970931 % S4 -4563375 % S6 -2136048 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 9ff0124c1381 | screen_failed | S2 -1376 % S4 -6467 % S6 -3239 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 9902788a7ce8 | screen_failed | S2 2 % S4 -1 % S6 4 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | c880d15c9de4 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 4f1dc45b7f31 | screen_failed | S2 -736606 % S4 -3462050 % S6 -1632989 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | abc4adac162a | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | b495c658534a | screen_failed | S2 -10 % S4 -53 % S6 -24 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | e47f34e2758c | screen_failed | S2 -11 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | f00822f1d9e6 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 123af9821e72 | screen_failed | S2 -1 % S4 -5 % S6 -39 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | f1c4ff61655e | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | a95855201638 | screen_failed | S2 -907772 % S4 -4266531 % S6 -1997099 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 0e33feaece2d | screen_failed | S2 -12 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 5e5e3e267bdf | screen_failed | S2 -11 % S4 -51 % S6 -16 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | cb6d562f5a4d | screen_failed | S2 -1957 % S4 -9198 % S6 -4329 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | b6ca2e7b5d00 | screen_failed | S2 -502 % S4 -2352 % S6 -1103 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 34b392a7fbc1 | screen_failed | S2 -935799 % S4 -4398257 % S6 -2058759 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 9eb913977c85 | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | d3a100e84a57 | screen_failed | S2 -105017 % S4 -493580 % S6 -233361 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 9a715120e56f | screen_failed | S2 -12 % S4 -62 % S6 -22 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | d5738bd061b9 | screen_failed | S2 -7 % S4 -48 % S6 -33 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | b59327629cfc | screen_failed | S2 -752765 % S4 -3537994 % S6 -1677541 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | d899f79b4235 | screen_failed | S2 -3519 % S4 -16124 % S6 -7750 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 5ccc1a74fa06 | screen_failed | S2 -818047 % S4 -3844818 % S6 -1822832 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 33acc7b01c9d | screen_failed | S2 -18 % S4 -86 % S6 -42 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 049630979329 | screen_failed | S2 -933482 % S4 -4387366 % S6 -2053660 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 0827e7a48e22 | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 383f204aee29 | screen_failed | S2 -964980 % S4 -4535408 % S6 -2122957 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 0a499b2d8076 | screen_failed | S2 -461514 % S4 -2169114 % S6 -1058390 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 1a9a7a209b41 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | f4fdb520bac4 | screen_failed |  | - | - | - | sim_failed |
| 17 | 1 | random-049 | new_topology | 0b52195bd95e | screen_failed | S2 -723892 % S4 -3402286 % S6 -1613311 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | db0253dd1c4c | screen_failed | S2 -820493 % S4 -3856317 % S6 -1844251 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 606877f27b44 | screen_failed | S2 -820508 % S4 -3856375 % S6 -1844278 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | be0425a7eb5a | screen_failed | S2 -927018 % S4 -4356984 % S6 -2044572 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 72dcffd2704c | screen_failed | S2 -31 % S4 -146 % S6 -69 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 3a3ef5961dbd | screen_failed | S2 -108 % S4 -506 % S6 -240 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 6701e1ace581 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 6d21a6233026 | screen_failed | S2 -788091 % S4 -3704018 % S6 -1756162 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | fa66ea2de9a7 | screen_failed | S2 -871634 % S4 -4096682 % S6 -1936638 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 326e85dc8eb8 | screen_failed |  | - | - | - | sim_failed |
| 20 | 2 | random-059 | new_topology | 03035db0f383 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 470e812e2698 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | beeca695ff29 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 1527ca8d4649 | screen_failed | S2 -132933 % S4 -624784 % S6 -307228 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 25082cda54eb | screen_failed | S2 -349557 % S4 -1642939 % S6 -775563 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 4cb7e1f53ef6 | screen_failed | S2 -9 % S4 -42 % S6 -20 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | b4fcf7284f0e | screen_failed | S2 -61833 % S4 -290618 % S6 -139501 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 10bd29868786 | screen_failed | S2 -13 % S4 -60 % S6 -29 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | a87e57c05cdf | screen_failed | S2 -1 % S4 -4 % S6 -4 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | efbce356d9fe | screen_failed | S2 -819078 % S4 -3849665 % S6 -1825133 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 8cfb7b0804d4 | screen_failed | S2 -57 % S4 -267 % S6 -128 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | f1322121e662 | screen_failed | S2 -4397 % S4 -20657 % S6 -9850 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 645fcfde08ba | screen_failed | S2 -811272 % S4 -3812978 % S6 -1807759 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 2d1903250a10 | screen_failed | S2 -41 % S4 -193 % S6 -90 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | d9b9b1fa24f6 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 3b6da3f38dab | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | ac60f8525691 | screen_failed | S2 -75 % S4 -352 % S6 -170 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 53445722cdb6 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | c0d68660075b | screen_failed | S2 -794524 % S4 -3734147 % S6 -1747965 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | aeffc229c577 | screen_failed | S2 -728716 % S4 -3424964 % S6 -1615518 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | b56051137193 | screen_failed | S2 -37192 % S4 -174802 % S6 -88075 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | f20d51ed911a | screen_failed | S2 -14054 % S4 -66060 % S6 -31646 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 13302d547ebb | screen_failed | S2 -945751 % S4 -4445029 % S6 -2080652 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | d977bc44415e | screen_failed | S2 -1 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | f3443cb8a7fa | screen_failed | S6 -1984684 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 59d07c82a959 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | ac7fce9373a5 | screen_failed | S2 -919161 % S4 -4320059 % S6 -2022155 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 1b7cc4d0c893 | screen_failed | S2 -131447 % S4 -617707 % S6 -293556 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 56d885d35b0b | screen_failed | S2 -1680 % S4 -7896 % S6 -3699 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 8041b19e45c8 | screen_failed | S2 -881238 % S4 -4141820 % S6 -1938724 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 4741bebab787 | screen_failed | S2 -13354 % S4 -62763 % S6 -29378 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | cd08187d780c | screen_failed | S2 -208993 % S4 -982266 % S6 -448148 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 291ca8a901e4 | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 48cd6b147f12 | screen_failed | S2 -871269 % S4 -4094967 % S6 -1916793 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 45209a90a015 | screen_failed | S2 -679 % S4 -3190 % S6 -1493 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | ebfa191c85ad | screen_failed | S2 -973189 % S4 -4573989 % S6 -2141018 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 1c23e4f7e9ef | screen_failed | S2 -382307 % S4 -1796842 % S6 -841075 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | e3d837d34d05 | screen_failed | S2 -2 % S4 -7 % S6 -39 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | dc96144dd041 | screen_failed | S2 -809849 % S4 -3806278 % S6 -1804571 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 15e862dbe8e6 | screen_failed | S2 -133 % S4 -625 % S6 -293 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 59d51cd33b25 | screen_failed |  | - | - | - | sim_failed |
| 34 | 1 | random-100 | new_topology | 5a3018aa17e9 | screen_failed | S2 -975573 % S4 -4585191 % S6 -2146260 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 975f5e3d03f9 | screen_failed | S2 -710853 % S4 -3341011 % S6 -1583386 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 56e0a961e17c | screen_failed | S2 -974407 % S4 -4579713 % S6 -2143695 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | fcb781921dd8 | screen_failed | S2 -931815 % S4 -4379530 % S6 -2049993 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 9c040f6af8a6 | screen_failed | S2 -198 % S4 -931 % S6 -440 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 545c50bd67e6 | screen_failed | S2 -953427 % S4 -4481105 % S6 -2097543 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 785b77f5f672 | screen_failed | S2 -820492 % S4 -3856315 % S6 -1844249 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 12e67a9ce6f1 | screen_failed | S2 -982372 % S4 -4617149 % S6 -2161218 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | ca8cde57f130 | screen_failed | S2 -21413 % S4 -100640 % S6 -47916 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 2c28ea284ae1 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 942f80d96a71 | screen_failed | S2 -263 % S4 -1524 % S6 -705 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 227b731a92bc | screen_failed | S2 -659466 % S4 -3099506 % S6 -1469834 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | f22187abca01 | screen_failed | S2 -856870 % S4 -4027290 % S6 -1885116 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 0d2f133885ac | screen_failed | S2 -934788 % S4 -4393500 % S6 -2056533 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 1d23e4258320 | screen_failed | S2 -592915 % S4 -2786700 % S6 -1354452 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | beecb28814da | screen_failed | S2 -4 % S4 -17 % S6 -8 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | a6aec2a0f4ee | screen_failed | S2 -16874 % S4 -79309 % S6 -45596 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 48a22d367dd5 | screen_failed | S2 -204020 % S4 -958896 % S6 -437116 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | ed2058439150 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | be9d53f865b3 | screen_failed | S2 -16 % S4 -77 % S6 -36 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 6bdc30f6ee26 | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 446b4258ce40 | screen_failed | S2 -801665 % S4 -3767825 % S6 -1786381 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 8704116d528d | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 4971abbd68b2 | screen_failed | S2 -37 % S4 -174 % S6 -82 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 89de1664cfdb | screen_failed | S2 -14 % S4 -64 % S6 -31 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 050edb9decfd | screen_failed | S2 -6 % S4 -20 % S6 -12 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | d0b0c54b2c84 | screen_failed | S2 -977759 % S4 -4595461 % S6 -2151070 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 64bbb2fa603f | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 21d19a4d597c | screen_failed | S2 -947328 % S4 -4452428 % S6 -2084122 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 12b885d1d6b6 | screen_failed | S2 -8261 % S4 -38821 % S6 -17885 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | f836bfdb9bf3 | screen_failed | S2 -65768 % S4 -309110 % S6 -144690 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | b3a6ad884f0c | screen_failed | S2 -950301 % S4 -4466413 % S6 -2090662 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | d63cd4c4bf2c | screen_failed | S2 -90 % S4 -425 % S6 -199 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | cdfb01b11754 | screen_failed | S2 -9171 % S4 -43105 % S6 -20188 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 2b8c5ce611e7 | screen_failed | S2 -794985 % S4 -3736426 % S6 -1771517 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | c570aa432393 | screen_failed |  | - | - | - | sim_failed |
| 46 | 1 | random-136 | new_topology | c5e8b7dacc4f | screen_failed | S2 -534 % S4 -1956 % S6 -1156 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 3813810faae9 | screen_failed | S2 -52 % S4 -243 % S6 -115 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 4740038edad4 | screen_failed | S2 -199922 % S4 -939636 % S6 -428372 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | a8e7ced49423 | screen_failed | S2 -21 % S4 -98 % S6 -46 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | a9bc6fc6ed6f | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 4dc35b23f51b | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | c71cf41c9391 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 70fe3708c081 | screen_failed |  | - | - | - | sim_failed |
| 48 | 3 | random-144 | new_topology | c3f40db7b852 | screen_failed | S2 -169 % S4 -795 % S6 -372 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 2825e1363fa6 | screen_failed | S2 -1075 % S4 -5054 % S6 -2367 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 26f1278a4570 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 19e79bb3c86d | screen_failed | S2 -74048 % S4 -348007 % S6 -177290 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | d4ccaf2258f5 | screen_failed | S2 -979444 % S4 -4603388 % S6 -2154777 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | f01fdab24bc4 | screen_failed | S2 -204188 % S4 -959683 % S6 -437512 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 1c22d5928e7b | screen_failed | S2 -137474 % S4 -646128 % S6 -311770 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 540087ebcb96 | screen_failed | S2 -1111 % S4 -5223 % S6 -2445 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | aa9d9885249f | screen_failed | S2 -99 % S4 -462 % S6 -217 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | d38c9ea2c8da | screen_failed | S2 -77178 % S4 -362735 % S6 -170293 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 4517f6635ab2 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 014a958347ba | screen_failed | S2 -3973 % S4 -18670 % S6 -9050 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 484441155370 | screen_failed | S2 -34 % S4 -152 % S6 -76 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 2c7e6fb8b339 | screen_failed | S2 -990682 % S4 -4656203 % S6 -2179499 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 1e0b25e0abc6 | screen_failed | S2 -0 % S4 -0 % S6 -3 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 912e3eb4ccff | screen_failed | S2 -906829 % S4 -4262098 % S6 -1995024 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 49a79e00b536 | screen_failed |  | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | fd5990e3ff97 | screen_failed | S2 -742171 % S4 -3488198 % S6 -1675658 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | d366992c3713 | screen_failed | S2 -4702 % S4 -22099 % S6 -10344 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 93000a579616 | screen_failed | S2 -714064 % S4 -3356099 % S6 -1612791 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | bdda9d741cd1 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | c9fee3276605 | screen_failed | S2 -864363 % S4 -4062507 % S6 -1920491 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 03af16f5c028 | screen_failed | S2 -154388 % S4 -725621 % S6 -331220 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 3478911f1596 | screen_failed | S2 -598156 % S4 -2811332 % S6 -1351338 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | bad6da2896fa | screen_failed | S2 -204018 % S4 -958887 % S6 -437113 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 1537174215fe | screen_failed | S2 -2620 % S4 -12314 % S6 -5764 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 4d53742be5b2 | screen_failed | S2 -718786 % S4 -3378293 % S6 -1622430 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 71e0a5772ffd | screen_failed | S2 -13 % S4 -60 % S6 -33 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 9512202aa11a | screen_failed | S2 -10 % S4 -53 % S6 -23 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 116405fb8905 | screen_failed | S2 -131 % S4 -616 % S6 -291 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 9c1e3ce25e15 | screen_failed | S2 -287 % S4 -1366 % S6 -638 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | af3731a9af90 | screen_failed | S2 -8 % S4 -34 % S6 -84 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | e2c72c9a0a23 | screen_failed | S2 -4285 % S4 -20140 % S6 -9462 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 7c7f6eaf0660 | screen_failed | S2 -498125 % S4 -2341191 % S6 -1125529 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | a1112dbf68a6 | screen_failed | S2 -92287 % S4 -433655 % S6 -203103 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 11b289210002 | screen_failed | S2 -968869 % S4 -4553682 % S6 -2131511 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | a557e8a56689 | screen_failed | S2 -811870 % S4 -3815773 % S6 -1809087 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 3043809fe4ac | screen_failed | S2 -12 % S4 -56 % S6 -61 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | c596a0c2bae1 | screen_failed | S2 -75 % S4 -354 % S6 -168 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | a06b7fec170a | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 809b13acf99a | screen_failed | S2 -817189 % S4 -3840786 % S6 -1820038 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 5589054cf9c8 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | d312cc2e3041 | screen_failed | S2 -209 % S4 -981 % S6 -503 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 787a84ef3a14 | screen_failed | S2 -509115 % S4 -2392832 % S6 -1131566 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 1a3535e37124 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 378d2f8e3f44 | screen_failed | S2 -976779 % S4 -4590860 % S6 -2148913 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 32e17f2b7334 | screen_failed |  | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 4885d53345a4 | screen_failed | S2 -923358 % S4 -4339782 % S6 -2031388 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | a6f9ad77369d | screen_failed | S2 -283 % S4 -876 % S6 -570 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 0f17ac54db59 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 126addf90575 | screen_failed | S2 -926358 % S4 -4353881 % S6 -2037987 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | bfa2ccfaaaad | screen_failed | S2 -953038 % S4 -4479279 % S6 -2096685 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 8f858512fff4 | screen_failed | S2 -109 % S4 -511 % S6 -239 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | ea3cb71f9214 | screen_failed | S2 -974067 % S4 -4578115 % S6 -2142947 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 3d7867cc72d4 | screen_failed | S2 -854343 % S4 -4015389 % S6 -1887758 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 27c2d34cb397 | screen_failed | S2 -815171 % S4 -3831303 % S6 -1816069 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | ed2411444c68 | screen_failed | S2 -768173 % S4 -3610414 % S6 -1701897 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | ded79c2f2248 | screen_failed | S2 -223 % S4 -1045 % S6 -559 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | af5879ec1a9a | screen_failed | S2 -79994 % S4 -375971 % S6 -175988 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | bc6a0baa1662 | screen_failed | S2 -936462 % S4 -4401373 % S6 -2060217 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 718b48bc174b | screen_failed | S2 -944886 % S4 -4440965 % S6 -2078750 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 019085f587f5 | screen_failed | S2 -886159 % S4 -4164948 % S6 -1949550 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 6737fa7b5b32 | screen_failed | S2 56 % S4 -62 % S6 -33 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 247604dcf47c | screen_failed | S2 -829028 % S4 -3896429 % S6 -1837379 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 729c0eeb6533 | screen_failed | S2 -734474 % S4 -3452028 % S6 -1632069 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | a8454575ba04 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 9074e3f543e8 | screen_failed | S2 -1230 % S4 -5784 % S6 -2707 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 1990439ca90c | screen_failed | S2 -84 % S4 -394 % S6 -224 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 4d16424ce3a1 | screen_failed | S2 -899057 % S4 -4225566 % S6 -1977925 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 3e854d761749 | screen_failed | S2 -813258 % S4 -3822312 % S6 -1807510 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 51ca0930d3e9 | screen_failed | S2 -67 % S4 -304 % S6 -147 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 3c3504f6a4e4 | screen_failed | S2 -609414 % S4 -2864239 % S6 -1340717 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | a0b560f5cf38 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 2b7eafc1b623 | screen_failed | S2 -976212 % S4 -4588195 % S6 -2147666 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 7a59075ee78e | screen_failed | S2 -652970 % S4 -3068961 % S6 -1436535 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 86cefe9de8f8 | screen_failed | S2 -821277 % S4 -3859993 % S6 -1845759 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | e0e3937126bf | screen_failed | S2 -197142 % S4 -926569 % S6 -422433 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 06478a8bfec5 | screen_failed | S2 -1180 % S4 -4919 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 0f7ba96ada7a | screen_failed | S2 -513430 % S4 -2413122 % S6 -1135379 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | bd205e3432cd | screen_failed | S2 -7602 % S4 -35652 % S6 -17820 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | f4a400ae693e | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | d79f98f5dd7a | screen_failed | S2 -76660 % S4 -360302 % S6 -169069 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 74327c9f3201 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 3b6b42b50714 | screen_failed | S2 -1018 % S4 -4781 % S6 -2238 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | c0ecfaf2b744 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | a5c4ef55ceb1 | screen_failed | S2 -879573 % S4 -4133914 % S6 -1935063 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | fdf1ad892099 | screen_failed | S2 -921541 % S4 -4331244 % S6 -2042694 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | c71c5e11970e | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 2f4e8dee7a26 | screen_failed | S2 -807462 % S4 -3795071 % S6 -1799278 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 2e3888979d35 | screen_failed |  | - | - | - | sim_failed |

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

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3751 s |
| model calls | 78 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2960 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21984 s |
| simulation wall time | 3749 s |
| screening simulations | 2790 |
| screening wall time | 3601 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 233 / 0 / 0 |
| structures / passed the screen | 233 / 0 |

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
