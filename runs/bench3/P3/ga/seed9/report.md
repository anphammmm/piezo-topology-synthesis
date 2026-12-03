# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/ga/seed9`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | fb5f2c3638af | screen_failed | S2 -7032 % S4 -22270 % S6 -12394 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -5345355 % S4 -17293795 % S6 -8027212 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -3701 % S4 -11694 % S6 -6281 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 0833d9277817 | screen_failed | S2 -975220 % S4 -3155123 % S6 -1434147 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 10982d523eda | screen_failed | S2 -4981901 % S4 -16117917 % S6 -7545411 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | c14cc0229076 | screen_failed | S2 -5645012 % S4 -18263274 % S6 -8301489 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 3483780d3328 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 95ef9fa860e2 | screen_failed | S2 -206 % S4 -666 % S6 -318 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e5fbfac0916a | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | e1ce60aa16f5 | screen_failed | S2 -192 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | e7251e5d2c2b | screen_failed |  | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 564be67efecb | screen_failed | S2 -6267183 % S4 -20276181 % S6 -9216447 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | a20ad08420c5 | screen_failed | S2 -30343 % S4 -98150 % S6 -46688 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | d82274e2d8e8 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | bcea7b78de4c | screen_failed | S2 -1187335 % S4 -3841258 % S6 -1746746 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 3723b4c7c619 | screen_failed | S2 -4453948 % S4 -14409831 % S6 -6746735 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | d23be45862c1 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | de98d04e9e45 | screen_failed | S2 -184 % S4 -602 % S6 -272 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | f99d4dd935f8 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | e743e7e44606 | screen_failed | S2 -1209 % S4 -3911 % S6 -1853 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 20abfd771194 | screen_failed | S2 -134475 % S4 -435067 % S6 -198155 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 55cfdf54ee68 | screen_failed | S2 -188 % S4 -611 % S6 -274 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 3e5ded0c51a9 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | c1c1c2739372 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 1b3fbdb84ed6 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 6ee10e9003a5 | screen_failed | S2 -6413558 % S4 -20749746 % S6 -9431703 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 38a0ac75ecab | screen_failed | S2 -411616 % S4 -1331697 % S6 -802170 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | d9e924efa77e | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | d5aab99b7bb7 | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | e893937b78bd | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | f34eb374e650 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 90cea3cb343f | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 756eff0b2520 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | dd9418e4dab8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 3713ad783c6d | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | ca337f348fb0 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 77cae80a564d | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 48f9bc7cbf0e | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | a5cf5dfa00cb | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 415428b21d03 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 47ae0e49e0c4 | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | c2c4b1558fab | screen_failed | S2 -20 % S4 -65 % S6 -421 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | ec3ddad7ad72 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 8689cfe06fca | screen_failed | S2 -2580 % S4 -8347 % S6 -3794 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 02247e3aadf4 | screen_failed | S2 -4 % S4 -10 % S6 -6 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 8bd762ce7657 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 1e6c7d93a444 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 4f565fefd32a | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 4335a1802f01 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 91f0cff70e09 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 6dc8223ea7ae | screen_failed | S2 -3023 % S4 -9781 % S6 -4446 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 906fa54d8daf | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | eef323c6c772 | screen_failed | S2 -4 % S4 -11 % S6 -6 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 8c6079ee2fb3 | screen_failed | S2 -20 % S4 -66 % S6 -421 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | d3e3399cc907 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 4152950f3092 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | bc0041dd2592 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 4297e074edb1 | screen_failed | S2 -43935 % S4 -142144 % S6 -64611 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 1d4b83294fc7 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | c9d094e482d6 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | a1b843bcbb94 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 8b03eeff7844 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | aae4875c0c6f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 065af5c1b0fc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 23aa40f86b81 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 3d17fd1ad8e6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 53a199fb3ce8 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | ca23402425fc | screen_failed | S2 -5 % S4 -12 % S6 -6 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 904f3dcb9a73 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 247cb5bca2ee | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | b54c6b96cd0f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | bf4430209a6c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | d3de2e1bfd8b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 46543c713872 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 859484edc8f3 | screen_failed | S2 -133670 % S4 -432463 % S6 -196574 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | d053a9164333 | screen_failed | S2 -6626357 % S4 -21438213 % S6 -9744642 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 81c65e91de2e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | e119a8f7819b | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 1f3cb7ca76b8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | d273d4e0e4b7 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | d54838357362 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | d065a8053922 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | a8764f4f1541 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | e0ccb7dc2dad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | fa7377e601e0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 68c267f9e762 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | c12241bad0f2 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 05e7234aba6b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 648cc3fa9903 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 6dcc11491e4a | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | b33c6c3d3651 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | b0807b4edd33 | screen_failed | S2 -5543856 % S4 -17936005 % S6 -8152730 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | e78c4f4be798 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | c17acae9e65a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 19a2fe9072e2 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | da19627cb69c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | c492cc4c8dbd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | b5bd1d281f9e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | e14cf1bf0158 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | e57acdc1da95 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 3233a89ea1f7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | c8b0328a6109 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | bdd54d466fef | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 0e3fe09439e2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 23a4d82c3d75 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 1c62ae757373 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 3b63630d118e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | bef6f5b19794 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | ec1c1216616f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 613cf42cb6c1 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 4b76f04f6abf | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 8ca7a8e0fae2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 30da978bcb67 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | fdd558122883 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 12424bd2de9c | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 730dec5728b3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 8d4b99cb43a1 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 1e6515c31102 | screen_failed | S2 -191 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | ce0b7d8b5a67 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | b67dfee46e81 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | e5eab3c3356a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 2c47a7f30c77 | screen_failed | S2 -198 % S4 -641 % S6 -288 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | c28f3d6ffeb5 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 739578e82543 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 5574818f5311 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | b819acffa024 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 1c70e901a4c2 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | edd68bbdeb86 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 34a40c43c438 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | ed3c10d7e46b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 4525b2f854d3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 2bfbb701b122 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 44189b0b3525 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | cec5e8731359 | screen_failed | S2 -6592537 % S4 -21328797 % S6 -9694908 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 18d6e3e3a642 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 2db9b4273874 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | aa9cfec5c072 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 805e92f1d640 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 1ec45be07366 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | b6d4fa90269e | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | ba900ccb00ab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 2df9111a6573 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | a434f0c68740 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | fd7dc76957b1 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 5798fcf1b942 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 3c5d5863c63a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | ce40867df41d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | dfb6328367c1 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 9d2f1017099f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | b1e686634b2b | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 4c2ede4f6d3d | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 1e04f27c7c07 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | adcdb176bbd2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 216d60bbe3a1 | screen_failed | S2 0 % S4 1 % S6 -0 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 968fc808ebc5 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 303a216ebe23 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 01191e1a7d6c | screen_failed | S2 -665 % S4 -2149 % S6 -1012 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 500dade0c3bb | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | d9a56625d066 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 115c4b4eaf2c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | a9176699f8a9 | screen_failed | S2 -875 % S4 -2830 % S6 -1333 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 5cda3df2926e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | c32190cfa2e6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | b3c3b099a40d | screen_failed | S2 -4 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | 61580dc582cd | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | f41bf4efb6be | screen_failed | S2 -0 % S4 -1 % S6 -18 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | e1a67df1e2a5 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | f00f53a680d2 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 15bfc22b4427 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 73c4cf783090 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | 3fe45b43118e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | cb8960b4f312 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 56be337b5dc3 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 99c9a5330166 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | 79857c372b51 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 2c55e42754e6 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | 83e62c163178 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | 0b8f82fdf2f3 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | fcadaef04c0d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | 2fd662cd9111 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | 8cf0a72132e8 | screen_failed | S2 -49502 % S4 -160153 % S6 -76924 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | fa9e4b5c7f43 | screen_failed | S2 0 % S4 1 % S6 2 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 5f1dd80f8b1a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | f1d0c5c5220e | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | a6d52512edf7 | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | afee596f8d49 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | 0d34bb227581 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | ad74996ab3cf | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | 319989c59561 | screen_failed | S2 0 % S4 1 % S6 2 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 652961ddabc8 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | df72a76b71be | screen_failed | S2 0 % S4 1 % S6 -0 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | f2183620e0e8 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 6a2cc1588f77 | screen_failed | S2 -1298 % S4 -4201 % S6 -1980 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | 43c5744fd1da | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | b6dcc1c5db6b | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | 9fab34b19ff9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | 96831534a74f | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | dcdd1d0f6a48 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | bc16eb65e8c1 | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | d3001c0cbd79 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | a5eabcb04ffc | screen_failed | S2 0 % S4 1 % S6 2 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | dc0778054307 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | 9971b91757a5 | screen_failed | S2 -185 % S4 -605 % S6 -272 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | 115b32cdd581 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | 233d8e9c4d44 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | 7142d5033435 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | 377c5f420242 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | 553e3564b307 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | bccfc4338c38 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | ec38297ec23b | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | d4e4a9824e83 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | c4482ee37380 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | 072c75a73616 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | 182edd8466bc | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | 2b1496e31bf3 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | a15ebe964a89 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 79406d09f89d | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | e8258286569d | screen_failed | S2 -941 % S4 -3043 % S6 -1406 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | f4e8950b2f7b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | 5aab7d0b270a | screen_failed | S2 -188 % S4 -609 % S6 -275 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | 74d1c515743f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | 9a2c4b1cacf4 | screen_failed | S2 0 % S4 1 % S6 3 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | eed6c42b73f9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | 40a042e0babe | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | bdaafdd0f159 | screen_failed | S2 -58 % S4 -188 % S6 -85 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | 7ccd245bbf30 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | 29ad131b78c5 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | 5251f7a4941a | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | 9d7b730c1001 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | 852fc1589a22 | screen_failed | S2 -4 % S4 -12 % S6 -41 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | d567e92a4027 | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | 8589782b4578 | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | fea3a545cab8 | screen_failed | S2 -1 % S4 -2 % S6 -18 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | ebeb9deff780 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | 6a64bfa993b6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | b3f80b48ad59 | screen_failed | S2 -5 % S4 -17 % S6 -60 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 8f986c8e9f3a | screen_failed | S2 -182 % S4 -598 % S6 -270 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | 180c6884ff9a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | a1cbafa75eed | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | bcfb713d50ed | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | d2dd9db39624 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | 05cd45dcdbfa | screen_failed | S2 0 % S4 -1 % S6 3 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | 3133164e98e9 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | 0931bca901fa | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | 11faf22c944c | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | 02153fb01ada | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | d9a2ca88101c | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | b7c865a6da4a | screen_failed | S2 2 % S4 3 % S6 1 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | c0afc8b29588 | screen_failed | S2 2 % S4 3 % S6 6 % | - | - | - | underpower |
| 84 | 1 | ga-250 | new_topology | 6f97c62488b8 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |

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
| wall time | 1819 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 11487 s |
| simulation wall time | 1817 s |
| screening simulations | 3003 |
| screening wall time | 1644 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 250 / 0 / 0 |
| structures / passed the screen | 250 / 0 |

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
