# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/uct/seed3`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 3751bce9583c | screen_failed | S2 -21 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | ef380a7b65fd | screen_failed | S2 -268533 % S4 -394902 % S6 -95321 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | c76da0c21c10 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 3df6ef5d7cae | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | a81ce398cb97 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | ddb99146920f | screen_failed | S2 -7 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 51559473af9e | screen_failed | S2 -665626 % S4 -978861 % S6 -195772 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | bdc82c3c6a7c | screen_failed | S2 -671188 % S4 -987042 % S6 -197409 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 7c523acc11ed | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 72c554a33575 | screen_failed | S2 -24 % S4 -34 % S6 -7 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | c183073019b8 | screen_failed | S2 -59 % S4 -86 % S6 -29 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 76fd40974576 | screen_failed | S2 -31 % S4 -45 % S6 -12 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 6051a2afefa4 | screen_failed | S2 -176 % S4 -259 % S6 -101 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | a37f7d07b82c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 7ff0ddbe798a | screen_failed | S2 -86 % S4 -126 % S6 -45 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 054b81b8109f | screen_failed | S2 -610283 % S4 -897475 % S6 -179498 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | c26b90f955cc | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 815e0a076652 | screen_failed | S2 -655684 % S4 -964240 % S6 -192848 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | c2ec48b424d0 | screen_failed | S2 -3 % S4 -4 % S6 0 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | f0ef9554d860 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 33c1df41e2e5 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 033439c7fb55 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 72a5098195ea | screen_failed | S2 -591467 % S4 -869804 % S6 -173963 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 6d8c3b948f7f | screen_failed | S2 -149 % S4 -220 % S6 -82 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 5238159fde61 | screen_failed | S2 -77 % S4 -113 % S6 -40 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 6d19b70427c9 | evaluated | S2 162 % S4 177 % S6 104 % | c0001 | 0/6 | 6.75 | underpower / overvoltage / ripple |
| 9 | 3 | uct-027 | new_topology | 0243a50fd7d1 | screen_failed | S2 -17 % S4 -26 % S6 -5 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 4207a126f516 | screen_failed | S2 -2 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | db601a66478b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | efef162f8951 | screen_failed | S2 -637058 % S4 -936849 % S6 -187370 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 40b1b21e33ec | screen_failed | S2 21 % S4 21 % S6 -2 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | d0f3d31982db | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 19ee512b873d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | fd80fc7c5a5c | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 984ae9e53139 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 01d7e381eda0 | screen_failed | S2 -15 % S4 -21 % S6 1 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | a01b39c7a76a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 560cfef07393 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 5dfc79eb04df | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | df14ef1517b9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 4ef09a93557e | screen_failed | S2 -2878 % S4 -4233 % S6 -1687 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 9ea2d700bf53 | screen_failed | S2 -172 % S4 -254 % S6 -96 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | af3dfd12bddb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 6cb6b9451115 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 748e73c17ca0 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | ac8678380d37 | screen_failed | S2 -568980 % S4 -836735 % S6 -167347 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 1a6480ee842d | screen_failed | S2 1 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 363ff3c19aa1 | screen_failed | S2 -572542 % S4 -841969 % S6 -168399 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | b2188464e336 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 3783301c5cb8 | screen_failed | S2 -22 % S4 -33 % S6 -8 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | fc45a25ad31c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | e4a6ee82744d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 01e7b34b8cb3 | screen_failed | S2 -287 % S4 -428 % S6 -179 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 69d8c6d32ec7 | screen_failed | S2 -72 % S4 -105 % S6 -51 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 29864b23e965 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 57c63dbbc590 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 9a0b79ea00a0 | screen_failed | S2 -215418 % S4 -316790 % S6 -89612 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | e94126178fc3 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 24f39fe8016c | screen_failed | S2 -24 % S4 -35 % S6 -9 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 1abe59da17ee | screen_failed | S2 -4 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 8cb00e7ba28c | screen_failed | S2 -324 % S4 -499 % S6 -202 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | d29b3d85792f | screen_failed | S2 -70 % S4 -103 % S6 -38 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | b43a491efa41 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 4662507ba8f1 | screen_failed | S2 -30973 % S4 -45549 % S6 -9649 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 2e855a9bc4c5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | a49e57b97f02 | screen_failed | S2 -163 % S4 -240 % S6 -92 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 277e346da6f0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 3f219e50d48a | screen_failed | S2 -414 % S4 -609 % S6 -238 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | c0295ef87b40 | screen_failed | S2 -663051 % S4 -975075 % S6 -195015 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 12a5a860c7ac | screen_failed | S2 -664509 % S4 -977220 % S6 -195444 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 9d0e0c794e68 | screen_failed | S2 -399946 % S4 -588160 % S6 -127494 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 953c2b909183 | screen_failed | S2 -490961 % S4 -722001 % S6 -152021 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 7c8a8868092a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | b70e8d0a8ace | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | af1291ca50da | screen_failed | S2 -462829 % S4 -680630 % S6 -136126 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 8bc2afd9eede | screen_failed | S2 -20 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 60b715d5c507 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 0c0f97690643 | screen_failed | S2 -110 % S4 -162 % S6 -59 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | a0844f265e15 | screen_failed | S2 -200186 % S4 -294392 % S6 -62680 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | fc9187a314bd | screen_failed | S2 -290725 % S4 -427543 % S6 -103211 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 7fe84e547125 | screen_failed | S2 -48527 % S4 -71363 % S6 -22846 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | a9e6acb7d6ab | screen_failed | S2 -400953 % S4 -589637 % S6 -127817 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 49fcddb503f3 | screen_failed | S2 -664899 % S4 -977793 % S6 -195559 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | c130bc8f8a9c | screen_failed | S2 -296687 % S4 -436305 % S6 -105325 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | ba9911f341e5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | bd44960c0fb6 | screen_failed | S2 -410667 % S4 -603927 % S6 -120805 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 6923d3dc5d6a | screen_failed | S2 -28 % S4 -42 % S6 -10 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 0770470c236b | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | f3eb6f0f65b9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 25a4b364b7ed | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | bad9eb7adb90 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 07900c20f21c | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 69ae53d84b0c | screen_failed | S2 -356 % S4 -523 % S6 -204 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | e566f795ce6e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 7bf84901c1b4 | screen_failed | S2 -4183 % S4 -6152 % S6 -1232 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 7590762c1f79 | screen_failed | S2 -117 % S4 -210 % S6 -63 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 548ff2b82e6b | screen_failed | S2 -60 % S4 -88 % S6 -76 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 07557dcf1f67 | screen_failed | S2 -662302 % S4 -973973 % S6 -194795 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 20bdc00f4deb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 54a76be161ce | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 04343bc06bbb | screen_failed | S2 -4137 % S4 -6084 % S6 -2424 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 8540fcc5a29e | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 2fd63d4c7e8e | evaluated | S2 112 % S4 92 % S6 61 % | c0050 | 0/6 | 9.01 | underpower / overvoltage / ripple |
| 35 | 2 | uct-104 | new_topology | 45cf8c83f745 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 4b4f3595859f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | ad203cbb11d8 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | a5229398ef35 | screen_failed | S2 -117 % S4 -136 % S6 -68 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | d97688658007 | screen_failed | S2 -641226 % S4 -942979 % S6 -188596 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | d3a8646e9bb6 | screen_failed | S2 -602523 % S4 -886063 % S6 -177219 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | b7f79baf4295 | screen_failed | S2 -17 % S4 -26 % S6 -5 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | bd7a498fbed3 | screen_failed | S2 -658840 % S4 -968883 % S6 -193776 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 745cfed19e6f | screen_failed |  | - | - | - | sim_failed |
| 38 | 2 | uct-113 | new_topology | 55e78824e8ce | screen_failed | S2 -556 % S4 -816 % S6 -1810 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 3bf8cb68482f | screen_failed | S2 -11449 % S4 -16836 % S6 -4684 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 9ec58185f795 | screen_failed | S2 -73 % S4 -108 % S6 -42 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | df3a448617d7 | screen_failed | S2 -407220 % S4 -598853 % S6 -121358 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | c74d91e8c935 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | f5236c5f2ba4 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | a1e805ee376e | screen_failed | S2 -12 % S4 -17 % S6 -50 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 1252987195f8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 780f2419104f | screen_failed | S2 -4 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 2fe4995dda0f | screen_failed | S2 -24 % S4 -35 % S6 -7 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | a578c6dcfeb4 | screen_failed | S2 -296693 % S4 -436317 % S6 -105320 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | f35f04a4068e | screen_failed | S2 -18824 % S4 -27742 % S6 -6612 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 012e0ccc696e | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 778d5f7a78ba | screen_failed | S2 -532 % S4 -782 % S6 -206 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 0a896463b589 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | cfcc394361ed | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 728256fdd6e6 | screen_failed | S2 -520863 % S4 -765976 % S6 -153195 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 666af2f96fe5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 62f0c34980e6 | screen_failed | S2 -404770 % S4 -595251 % S6 -126660 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | fd4c01883efb | screen_failed | S2 -210202 % S4 -309136 % S6 -74994 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | d7cc31344d64 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | d0d46e2a52b2 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | ee41bd62ab05 | screen_failed | S2 -105 % S4 -154 % S6 -56 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 6fa4cf186898 | screen_failed | S2 -197 % S4 -285 % S6 -100 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 89821e321dc2 | screen_failed | S2 -610642 % S4 -898003 % S6 -180519 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 469eeced6c69 | screen_failed | S2 -645532 % S4 -949312 % S6 -189862 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 1bd2bf94c70c | screen_failed | S2 -269436 % S4 -396231 % S6 -86034 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | f2853a1afbc6 | screen_failed | S2 44 % S4 29 % S6 8 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 53f32317ef16 | screen_failed | S2 -3969 % S4 -5836 % S6 -1167 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | be83cb11e30f | screen_failed | S2 -279 % S4 -411 % S6 -159 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 052b72067a8d | screen_failed | S4 -848389 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 8dce06a2f2da | screen_failed | S2 -28 % S4 -41 % S6 -9 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 4742fa40ebac | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | a62e7786b30b | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | f16bba7aef28 | screen_failed | S2 -35 % S4 -51 % S6 -15 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | c286c3d47fc6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 316d51a57b27 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 9fa4a4944e3f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 4f64dee55f82 | screen_failed | S2 -0 % S4 -0 % S6 -3 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 82e0a8ec1774 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 00f602be09fa | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 2c41aec3371b | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 29b43df933cc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | fad17690e178 | screen_failed | S2 -4456 % S4 -6553 % S6 -1357 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 05e34ce2b7c5 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | fff4d66af26c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 99b853e161fb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 3f26d3a3f582 | screen_failed | S2 -530232 % S4 -779754 % S6 -164151 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 9c54a6b3ceaf | screen_failed | S2 6 % S4 5 % S6 2 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | fc5c34cf597d | screen_failed | S2 -2 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | bb8d3c08dd0c | screen_failed | S2 -451473 % S4 -663931 % S6 -132790 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | f94a323dab84 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | bfcc9035392b | screen_failed | S2 -1281 % S4 -1901 % S6 -1179 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | a8df4c14cd1e | screen_failed |  | - | - | - | sim_failed |
| 56 | 2 | uct-167 | new_topology | 18064812bdae | screen_failed | S2 -182811 % S4 -268843 % S6 -73042 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 44585dcfe9ea | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | db768b0593e9 | screen_failed | S2 -615395 % S4 -904992 % S6 -180998 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | c95da5409390 | screen_failed | S2 -414 % S4 -609 % S6 -250 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | f1fd4678a728 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | a98d4fe598eb | screen_failed | S2 -185 % S4 -273 % S6 -58 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 5d7ee46aae74 | screen_failed | S2 -9 % S4 -11 % S6 -3 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 5941a7f2bc05 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | ce61ed16e7c6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 81c423aa8d56 | screen_failed | S2 -663270 % S4 -975398 % S6 -195080 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | b15d66fd774f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | ff18f39faec2 | screen_failed | S2 -1418 % S4 -2085 % S6 -871 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 9a3bd61fb765 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 6476e57d5e22 | screen_failed | S2 -23 % S4 -34 % S6 -9 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | c8dcefde6104 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 37aa92a864ed | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 118ab6bf88c7 | screen_failed | S2 -660280 % S4 -971000 % S6 -194200 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 36fee7a2d41e | screen_failed | S2 -419120 % S4 -616359 % S6 -139750 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 56cc92031013 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | f05436d8d89f | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | dc0f8922295a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 7812e6b4117a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 3f12ef49445a | screen_failed | S2 -136 % S4 -200 % S6 -76 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 22f3f0a54838 | screen_failed | S2 -85755 % S4 -126111 % S6 -25440 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | d5f792dc7f0c | screen_failed | S2 -199 % S4 -368 % S6 -111 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 96489871e9a0 | screen_failed | S2 -659404 % S4 -969712 % S6 -193943 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | d314add0c72f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 0e51724aa0cb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | cb3743439920 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | f7618874bd0b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 7e3ff17fe8e4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 855a1ac1124b | screen_failed | S2 -18 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 7e15a5df1312 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 7e006d988c45 | screen_failed | S2 -84 % S4 -123 % S6 -44 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | e2ad6bcc19e2 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | f93f9c3c1aa4 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | e86be5fed1ee | screen_failed | S2 -70 % S4 -108 % S6 -36 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-026 | 48 | 6.75 | 6.75 | c0029 | 0/6 |
| c0050 | uct-103 | 48 | 9.01 | 9.01 | c0080 | 0/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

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
| S1 | 50 % |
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
| wall time | 2872 s |
| model calls | 68 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3170 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17107 s |
| simulation wall time | 2870 s |
| screening simulations | 2412 |
| screening wall time | 2099 s |
| value sizing wall time | 584 s |
| designs proposed / invalid / duplicate | 203 / 0 / 0 |
| structures / passed the screen | 203 / 2 |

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
