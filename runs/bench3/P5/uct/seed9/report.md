# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/uct/seed9`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 1.8 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.02 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.15 s | cold start: first time output reaches 1.8 V |
| settled | dv | <= 0.01 V | mean output changes little between the last two windows |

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | uct-001 | new_topology | d531aa90eb42 | screen_failed | S2 -141 % S4 -943 % S6 -311 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | a0f8554f5028 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | be983c2e3187 | screen_failed | S2 -101736 % S4 -678237 % S6 -223818 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | ea4c5b976b33 | screen_failed | S2 -7 % S4 -48 % S6 -16 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 5e77c1b74ecc | screen_failed | S2 -0 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 3a62e4c09672 | screen_failed | S2 -204 % S4 -1363 % S6 -450 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | cd9369e28b1a | screen_failed | S2 -100838 % S4 -672254 % S6 -221844 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 2b75450fcf7e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 54265d541c5c | screen_failed | S2 -69866 % S4 -465754 % S6 -159097 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 74091c13c656 | screen_failed | S2 -5 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 4735e56835e8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | f88b01a8f32c | screen_failed | S2 -219 % S4 -1219 % S6 -489 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 3ba7feb28026 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 5788bbd2405c | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 7ba3d5b3b4cd | screen_failed | S2 -25 % S4 -167 % S6 -55 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 9bf28f5f8e79 | screen_failed | S2 -9 % S4 -60 % S6 -20 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | a4725023c311 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 0e284186f127 | screen_failed | S2 -48070 % S4 -320466 % S6 -118526 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | b71afe4161a7 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 8e9c7f9f4f14 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 124f65caf758 | screen_failed | S2 -137769 % S4 -918463 % S6 -303093 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 7a5a1eb6c46d | screen_failed | S2 -138699 % S4 -924663 % S6 -305139 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | e3e1728fd16f | screen_failed | S2 -303 % S4 -2018 % S6 -666 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 95ad4277a0cb | screen_failed | S2 -136233 % S4 -908220 % S6 -299961 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 8dde6674e3c2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 8ce5c60a8abb | screen_failed | S2 -25 % S4 -140 % S6 -47 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | bfb6937df848 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 6815a9345dc6 | screen_failed | S2 -144633 % S4 -964217 % S6 -318192 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | a43713c94435 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 9001d5911398 | screen_failed | S2 -143725 % S4 -958164 % S6 -316194 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | eb58f1eac0bf | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 546dcdf3e383 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 2023c35b9c9d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 46ecacca7006 | screen_failed | S2 -4 % S4 -27 % S6 -8 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 3ed8fc5987ee | screen_failed | S2 -11 % S4 -74 % S6 -25 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | a0a1ed3e3224 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 6a8e4d23acfa | screen_failed | S2 -326 % S4 -2174 % S6 -731 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 0a88638fb37f | screen_failed | S2 -66648 % S4 -444317 % S6 -168945 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 01be5d659213 | screen_failed | S2 -3885 % S4 -25900 % S6 -9012 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 255d7055dd96 | screen_failed | S2 -26 % S4 -170 % S6 -59 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 0c11c70384a8 | screen_failed | S2 -48067 % S4 -320452 % S6 -118519 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | f643e6175195 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 450ced2724c4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | e8e27147c262 | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | f685d2a55b77 | screen_failed | S2 -1065 % S4 -7101 % S6 -2475 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 8a61ef9bf162 | screen_failed | S2 -135249 % S4 -901659 % S6 -297548 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | d7c0812eeec6 | screen_failed | S2 -112422 % S4 -749483 % S6 -247329 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | b783f1f72d45 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | a1fadf707271 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 90dbbb691843 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | cc65791cf887 | screen_failed | S2 -107264 % S4 -714983 % S6 -236016 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 9f24462b6f0e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 135a4fc2386c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 6fa7e38ff020 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | d664147f6983 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 0c3dc061f165 | screen_failed | S2 -232 % S4 -1545 % S6 -510 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | ca934268d5e9 | screen_failed | S2 -46 % S4 -309 % S6 -106 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | b40daeaa3a78 | screen_failed | S2 -42 % S4 -279 % S6 -92 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | ed4eff65c128 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | a3ed2b716344 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 6ffd663a1977 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 6f467a0f7b40 | screen_failed | S2 -90037 % S4 -600249 % S6 -213109 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 47ce6e06e782 | screen_failed | S2 -11 % S4 -73 % S6 -23 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | c09092bb1d7b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | cbda20a9363d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 1103c8e0633f | screen_failed | S2 -144930 % S4 -966200 % S6 -318846 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 7355d0e54a80 | screen_failed | S2 -96372 % S4 -642483 % S6 -212019 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | fdc51c810032 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 4cfb10b6e28d | screen_failed | S2 -139565 % S4 -930436 % S6 -307044 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | dbade21d96d5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | e63045eb7b16 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | efdc8b8edf41 | screen_failed | S2 -146743 % S4 -978285 % S6 -322834 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | d07a035c0a50 | screen_failed | S2 -310 % S4 -2065 % S6 -695 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 522191ebb798 | screen_failed | S2 -140413 % S4 -936084 % S6 -308908 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 3d58fcb73485 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 2998c7cf1d10 | screen_failed | S2 -45 % S4 -299 % S6 -99 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | b05589c80ffe | screen_failed | S2 -13 % S4 -85 % S6 -29 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 24904b2a94b0 | screen_failed | S2 -37 % S4 -247 % S6 -91 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | c7467493a2c1 | screen_failed | S2 -1 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 31df3f860ce4 | screen_failed | S2 -87312 % S4 -582082 % S6 -192087 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 87ef2aca12e6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | aa66e6d7c052 | screen_failed | S2 -5 % S4 -31 % S6 -18 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | da728744a78f | screen_failed | S2 -8 % S4 -52 % S6 -17 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 803793d93d40 | screen_failed | S2 -122185 % S4 -814568 % S6 -268808 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 0355329122f1 | screen_failed | S2 -7 % S4 -48 % S6 -16 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | ef579a3d0bde | screen_failed | S2 -140331 % S4 -935539 % S6 -308728 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 53e84cea1f7c | screen_failed | S2 -101 % S4 -672 % S6 -222 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | f80a956020dc | screen_failed | S2 -24 % S4 -162 % S6 -54 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 89f21c6d8210 | screen_failed | S2 -23 % S4 -156 % S6 -51 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 5810541f60b8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | ebe7be89a470 | screen_failed |  | - | - | - | sim_failed |
| 31 | 2 | uct-092 | new_topology | bd0b48b05383 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 1738c84e49b3 | screen_failed | S2 -8 % S4 -36 % S6 -17 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | be9bd90d06b5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 36f11a3d4fce | screen_failed | S2 -1604 % S4 -10387 % S6 -3683 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 89d5df0e88ce | screen_failed | S2 -40410 % S4 -269402 % S6 -106884 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | dd1f162c2cfd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 43c16dd0a0b9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 9e5f3e2cf719 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | b6a030bb1986 | screen_failed | S2 -152 % S4 -1012 % S6 -334 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 0710232d2350 | screen_failed | S2 -145731 % S4 -971537 % S6 -320607 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 73fa50fb9142 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 49028882206e | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 339eedacee14 | screen_failed | S2 -125 % S4 -988 % S6 -291 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 7ebab8b92b56 | screen_failed | S2 -3691 % S4 -24609 % S6 -8121 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 895265ddfcc2 | screen_failed | S2 -5 % S4 -31 % S6 -10 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 5c92aaf99f07 | screen_failed | S2 -16 % S4 -94 % S6 -97 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 8db7fa9ca95c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 733404d53c77 | screen_failed | S2 -182 % S4 -988 % S6 -431 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 8547ff688e71 | screen_failed | S2 -48071 % S4 -320470 % S6 -118528 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 77db97080e50 | screen_failed | S2 -65446 % S4 -436306 % S6 -160901 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 0b6d19963782 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 6f17658c729b | screen_failed | S2 -115101 % S4 -767294 % S6 -253218 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | afedaa11d8c3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | e3453ba315d5 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 65433a38dba8 | screen_failed | S2 -44 % S4 -290 % S6 -97 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | ca592ba4855e | screen_failed | S2 -88499 % S4 -589993 % S6 -203955 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 5c6bf7875f70 | screen_failed | S2 -18 % S4 -120 % S6 -53 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | cd3f50bd7175 | screen_failed | S2 -86 % S4 -576 % S6 -190 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | a7ae8010803f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 0aa6ef8d155e | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 03da648b45d6 | screen_failed |  | - | - | - | sim_failed |
| 41 | 3 | uct-123 | new_topology | c4dd493fdc2c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 7f01f5650491 | screen_failed | S2 -187 % S4 -1241 % S6 -425 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 422aa2e928a0 | screen_failed | S2 -45 % S4 -298 % S6 -98 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 924ec456228d | screen_failed | S2 -110609 % S4 -737396 % S6 -243377 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 8e5b7b5cbc91 | screen_failed | S2 -135372 % S4 -902480 % S6 -297820 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 0cfb0d875e5b | screen_failed | S2 -19 % S4 -128 % S6 -43 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 0514d768499f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 9fbb3b697adf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 0ca1e67759d0 | screen_failed | S2 -107705 % S4 -718037 % S6 -236956 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 27b4c3c780d4 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 51679936c7b8 | screen_failed | S2 -79057 % S4 -527050 % S6 -182244 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 89241d20a7fd | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 836a3e7153dc | screen_failed | S2 -7 % S4 -47 % S6 -15 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 045ca735ba3c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 041a43e4a9bb | screen_failed | S2 -85 % S4 -566 % S6 -200 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | f1256c00a6a0 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 34c045ce509d | screen_failed | S2 -206 % S4 -1376 % S6 -505 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 3dff3be9f0c8 | screen_failed | S2 -16 % S4 -109 % S6 -36 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | aadb306ebbbe | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 855994716e7f | screen_failed | S2 -96052 % S4 -640347 % S6 -211318 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 7f803487049c | screen_failed | S2 -93664 % S4 -624426 % S6 -206074 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | f51c32381c6f | screen_failed |  | - | - | - | sim_failed |
| 49 | 1 | uct-145 | new_topology | 25bafcc2af97 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | f14d952d91af | screen_failed |  | - | - | - | sim_failed |
| 49 | 3 | uct-147 | new_topology | 6916a49dc6b0 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 0f1a5b591caf | screen_failed | S2 -128075 % S4 -853834 % S6 -281765 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | ffc46e301bd0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | c1cc7ee9e24a | screen_failed | S2 -142607 % S4 -950713 % S6 -313735 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 5418154f375b | screen_failed | S2 -2 % S4 -17 % S6 -8 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 4132295043c1 | screen_failed | S2 -8265 % S4 -55101 % S6 -18196 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | fe9ab1bcd4a2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 92573a100401 | screen_failed | S2 -90825 % S4 -605502 % S6 -209116 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | b0f4c127815d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 83bee225557b | screen_failed | S2 -4 % S4 -26 % S6 -9 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 02504c4b8bf9 | screen_failed |  | - | - | - | sim_failed |
| 53 | 2 | uct-158 | new_topology | 758ca118c9e8 | screen_failed | S2 -82687 % S4 -551224 % S6 -187044 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 89357b938a24 | screen_failed | S2 -3 % S4 -32 % S6 -8 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 69869a6b9e3d | screen_failed | S2 -94 % S4 -630 % S6 -234 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | c299fa5a5c37 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 6bfdd9ec39c7 | screen_failed | S2 -8 % S4 -51 % S6 -17 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | aa6719321519 | screen_failed | S2 -98961 % S4 -659738 % S6 -217714 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 904984f6d8b2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 2b2cd5070765 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 3b5c00c5150f | screen_failed | S2 -74 % S4 -491 % S6 -162 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | e1067f7cd296 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | d8561232a4c4 | screen_failed | S2 -10 % S4 -69 % S6 -23 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | b3b2d8985950 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 9af5b6987bc8 | screen_failed | S2 -18 % S4 -122 % S6 -40 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 7447b2e2f396 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | d4fc2bdd23c5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | f2a12f311f8e | screen_failed | S2 -24685 % S4 -164569 % S6 -67529 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 549614b61fe0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 08e359f8e1b2 | screen_failed | S2 -907 % S4 -6052 % S6 -2004 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 4164490a4c5e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | e3ef53741690 | screen_failed | S2 -144321 % S4 -962141 % S6 -317507 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | e5e56d5eeb56 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 00ab12465efc | screen_failed | S2 -89912 % S4 -599412 % S6 -206638 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | b7ad3a3c860c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 757ae47d1b05 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 8b5cfad7bf17 | screen_failed | S2 -1566 % S4 -10430 % S6 -3445 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 5f8b14aaf816 | screen_failed | S2 -33 % S4 -217 % S6 -92 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | ca79ffc49585 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 0b40a9f1bb2f | screen_failed | S2 -162 % S4 -1081 % S6 -357 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 0e9c02cd54eb | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 7afa46654eb0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 130b27fe3147 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 9f95d541cc56 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 76fe05bbc0b9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 5f2c8028cdae | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 6b31dc0c8c47 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 316dc95732bf | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 312706e93f04 | screen_failed | S2 -7684 % S4 -51225 % S6 -18649 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 774685f99af4 | screen_failed | S2 -126948 % S4 -846318 % S6 -279285 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 0ae2d94491af | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 859fab5587d8 | screen_failed | S2 -144520 % S4 -963470 % S6 -317945 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 6ca9b807bd23 | screen_failed | S2 -10 % S4 -67 % S6 -23 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 4e7397659501 | screen_failed | S2 -13 % S4 -73 % S6 -27 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 8b10995de161 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | f089b3b9b81c | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 3d63c7ec2b53 | screen_failed | S2 -211 % S4 -1409 % S6 -465 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 389a462c8f4b | screen_failed | S2 -137553 % S4 -917019 % S6 -302616 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | f06040bfb1b3 | screen_failed | S2 -40 % S4 -268 % S6 -86 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | ba53285f82d0 | screen_failed | S2 -130 % S4 -516 % S6 -282 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 6ae8f490eb06 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 1b158996b05f | screen_failed | S2 -8 % S4 -50 % S6 -30 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | a9a5d9725626 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 32054645b920 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | c72981369181 | screen_failed | S2 -22652 % S4 -151013 % S6 -51747 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 55736fa0de35 | screen_failed | S2 -134272 % S4 -895146 % S6 -295398 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | c919441cd205 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 8340ae54e985 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 77e71ddd5fb2 | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | cab420a791a4 | screen_failed | S2 -5 % S4 -31 % S6 -10 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 99e88e9b42e5 | screen_failed | S2 -108670 % S4 -724466 % S6 -239077 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | a03272f6d342 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | b153fdbaa8b5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | c5fb622a6fbe | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | cd0ab708e1f8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 238ea8a23839 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 0b72958e8e04 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 5bc74ecb2786 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 38be690c2ec0 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 5c40140fc1b3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 613ab5c25a0d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 7468cd627dff | screen_failed | S2 -105 % S4 -694 % S6 -230 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | 1097c6daf9b5 | screen_failed | S2 -143926 % S4 -959506 % S6 -316637 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 3280b07f51fb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | e27148501724 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | e4f7e1b7f1f9 | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 09ebf433eb65 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | 0c217b94413f | screen_failed |  | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | 9c3f34e066f8 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | ed223d7efcb1 | screen_failed | S2 -9 % S4 -58 % S6 -19 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | 074888c254b6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | 27d9a268506a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | 3544d3e88092 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 4185a37bf72a | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | c7c343c8f945 | screen_failed | S2 -40 % S4 -273 % S6 -98 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | 9bbf60cfdadb | screen_failed | S2 -2325 % S4 -15499 % S6 -5246 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | c47a3b033094 | screen_failed | S2 -598 % S4 -3986 % S6 -1316 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | bc89c3d3465c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | 45ec140e35e1 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 2eb8d67607f1 | screen_failed | S2 -9 % S4 -53 % S6 -15 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | ee5b034fd7be | screen_failed | S2 -11 % S4 -73 % S6 -24 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | 6e70ae312e71 | screen_failed | S2 -10 % S4 -68 % S6 -22 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | 4856edbe55bd | screen_failed | S2 -5 % S4 -34 % S6 -11 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | 07733f3ede22 | screen_failed | S2 -3730 % S4 -24856 % S6 -8207 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | d96ef34e334f | screen_failed | S2 -7 % S4 -45 % S6 -15 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |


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
| search | S1 | ripple | 0.0262 | <= 0.02 | -0.31 |
| search | S1 | startup | 0.269 | <= 0.15 | -0.79 |
| search | S1 | settled | 0.022 | <= 0.01 | -1.20 |
| search | S2 | vout_min | 1.76 | >= 1.8 | -0.02 |
| search | S2 | ripple | 0.0203 | <= 0.02 | -0.02 |
| search | S2 | startup | not reached | <= 0.15 | -1.00 |
| search | S3 | vout_max | 5.72 | <= 3.6 | -0.59 |
| search | S3 | ripple | 0.0844 | <= 0.02 | -3.22 |
| search | S3 | settled | 0.103 | <= 0.01 | -9.29 |
| search | S4 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S4 | ripple | 0.0208 | <= 0.02 | -0.04 |
| search | S4 | startup | not reached | <= 0.15 | -1.00 |
| search | S4 | settled | 0.024 | <= 0.01 | -1.40 |
| search | S5 | ripple | 0.0435 | <= 0.02 | -1.17 |
| search | S5 | startup | 0.318 | <= 0.15 | -1.12 |
| search | S5 | settled | 0.0439 | <= 0.01 | -3.39 |
| search | S6 | startup | 0.379 | <= 0.15 | -1.53 |
| search | S6 | settled | 0.0117 | <= 0.01 | -0.17 |
| heldout | H1 | vout_min | 1.63 | >= 1.8 | -0.09 |
| heldout | H1 | ripple | 0.0202 | <= 0.02 | -0.01 |
| heldout | H1 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H1 | settled | 0.0199 | <= 0.01 | -0.99 |
| heldout | H2 | ripple | 0.0239 | <= 0.02 | -0.20 |
| heldout | H2 | startup | 0.203 | <= 0.15 | -0.35 |
| heldout | H2 | settled | 0.0155 | <= 0.01 | -0.55 |
| heldout | H3 | vout_max | 6.95 | <= 3.6 | -0.93 |
| heldout | H3 | ripple | 0.107 | <= 0.02 | -4.36 |
| heldout | H3 | settled | 0.136 | <= 0.01 | -12.57 |
| heldout | H4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| heldout | H4 | ripple | 0.0254 | <= 0.02 | -0.27 |
| heldout | H4 | startup | not reached | <= 0.15 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3097 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17961 s |
| simulation wall time | 3095 s |
| screening simulations | 2994 |
| screening wall time | 2906 s |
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
