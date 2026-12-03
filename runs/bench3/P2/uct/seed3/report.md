# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/uct/seed3`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 3751bce9583c | screen_failed | S2 -13 % S4 -62 % S6 -28 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | ef380a7b65fd | screen_failed | S2 -667207 % S4 -3135872 % S6 -1506668 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | c76da0c21c10 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 3df6ef5d7cae | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | a81ce398cb97 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | ddb99146920f | screen_failed | S2 -8 % S4 -31 % S6 -16 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 51559473af9e | screen_failed | S2 -978861 % S4 -4600648 % S6 -2153495 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | bdc82c3c6a7c | screen_failed | S2 -987041 % S4 -4639095 % S6 -2171492 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 7c523acc11ed | screen_failed | S2 -2 % S4 -7 % S6 -38 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 72c554a33575 | screen_failed | S2 -17 % S4 -78 % S6 -37 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | c183073019b8 | screen_failed | S2 -127 % S4 -596 % S6 -279 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 76fd40974576 | screen_failed | S2 -45 % S4 -210 % S6 -100 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 6051a2afefa4 | screen_failed | S2 -483 % S4 -2279 % S6 -1062 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | a37f7d07b82c | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 7ff0ddbe798a | screen_failed | S2 -204 % S4 -960 % S6 -450 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 054b81b8109f | screen_failed | S2 -897487 % S4 -4218190 % S6 -1974472 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | d901bea34393 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | d186abb9db15 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 972f9de4c386 | screen_failed | S2 -9 % S4 -33 % S6 -18 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 7762e13eb494 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | b26588af73fb | screen_failed | S2 -347044 % S4 -1631105 % S6 -763496 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | f59a7381ead8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 1f0155f49c69 | screen_failed |  | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | c4cedbf0a64a | screen_failed | S2 -146 % S4 -688 % S6 -322 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 82503a534386 | screen_failed | S2 -12 % S4 -55 % S6 -27 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 989f19885a5b | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 77af40287a0b | screen_failed | S2 -6644 % S4 -31225 % S6 -14806 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | f5c1242042b7 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 21d9db6ceed4 | screen_failed | S2 -249 % S4 -1170 % S6 -547 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 8b2cd932aa9b | screen_failed | S2 -199862 % S4 -939353 % S6 -428240 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 343f5b1ed185 | screen_failed | S2 -17 % S4 -80 % S6 -37 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | e42729967c50 | screen_failed | S2 -177 % S4 -833 % S6 -390 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 59284ed5be60 | screen_failed | S2 -175 % S4 -824 % S6 -387 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 08feb172e6bf | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 9c83f603897a | screen_failed | S2 -12 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 17bd6f8fb148 | screen_failed | S2 -21 % S4 -101 % S6 -47 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | fe9b6d23b9e7 | screen_failed | S2 -763385 % S4 -3587908 % S6 -1696269 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | f4d78dfcf1cd | screen_failed | S2 -38 % S4 -163 % S6 -110 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 5947f1dc5c3f | screen_failed | S2 -198184 % S4 -931461 % S6 -425047 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | a290a3af3f78 | screen_failed | S2 -112 % S4 -528 % S6 -272 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 9eb7c7be03c4 | screen_failed | S2 -7 % S4 -54 % S6 -28 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 4ba4c8fd7639 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | d7da24ab4180 | screen_failed | S2 -973513 % S4 -4575511 % S6 -2141729 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | b9186f134e49 | screen_failed | S2 -405788 % S4 -1907204 % S6 -912909 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | be301137fd45 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 25cb877502fa | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 2f8a41f4e8c7 | screen_failed | S2 -1008 % S4 -4738 % S6 -2219 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | e1131428c15b | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 08bd3ff71871 | screen_failed | S2 -7219 % S4 -33929 % S6 -16003 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | dd4dc7155567 | screen_failed | S2 -13 % S4 -63 % S6 -28 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 2bd4d44b5998 | screen_failed | S2 -637719 % S4 -2997284 % S6 -1440186 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 369f032300b7 | screen_failed | S2 -28 % S4 -131 % S6 -62 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 20dc3a4ba79b | screen_failed | S2 -20 % S4 -93 % S6 -45 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | d736cab37223 | screen_failed | S2 -44 % S4 -206 % S6 -97 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 6450bdba63ac | screen_failed | S2 -12 % S4 -54 % S6 -26 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | e9e0c9eb4c34 | screen_failed | S2 -21 % S4 -95 % S6 -46 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 7d94ad09945c | screen_failed | S2 -5085 % S4 -23899 % S6 -11205 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | f2ae6f270027 | screen_failed | S2 -3 % S4 -13 % S6 -6 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 7e7e623264ff | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | d3bd26937bd8 | screen_failed | S2 -810926 % S4 -3811350 % S6 -1806633 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 0ee552dbf374 | screen_failed | S2 -799037 % S4 -3755473 % S6 -1768947 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | fa1ddc2f7a8c | screen_failed | S2 -602 % S4 -2829 % S6 -1324 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 9e21fae62916 | screen_failed | S2 -12 % S4 -61 % S6 -27 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 0b5c01b4ba79 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | ffdb88dfde8b | screen_failed | S2 -78 % S4 -368 % S6 -176 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 2af7464c3b6e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 5a97a91fbf62 | screen_failed | S2 43 % S4 9 % S6 199 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 28dd167658dc | screen_failed | S2 -4 % S4 -17 % S6 -8 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | db76631cf1e5 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 0fe5c5878964 | screen_failed | S2 6 % S4 20 % S6 0 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 3170674a62d8 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 73c29ffc4145 | screen_failed | S2 -17 % S4 -83 % S6 -39 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 44947419d7ed | screen_failed | S2 -854652 % S4 -4016865 % S6 -1880235 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 9f140394a0b8 | screen_failed | S2 -723875 % S4 -3402212 % S6 -1592525 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 159823adab58 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | d3cfdd9aabbb | screen_failed | S2 -41 % S4 -199 % S6 -92 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | da0befd00b8a | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 0b5a29e91ec7 | screen_failed | S2 -20 % S4 -87 % S6 -44 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | e0056f21892c | screen_failed |  | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | d55930a73456 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 5f8261baaade | screen_failed |  | - | - | - | sim_failed |
| 28 | 1 | uct-082 | new_topology | cdd27177c7a9 | screen_failed | S2 -296 % S4 -1393 % S6 -657 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 1629379a0a8f | screen_failed | S2 -204027 % S4 -958905 % S6 -437129 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | cf25297ea2d5 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | d00821bef81d | screen_failed | S2 -978908 % S4 -4600868 % S6 -2153598 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | b600ccd2c010 | screen_failed | S2 -19 % S4 -84 % S6 -41 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 6d8efc90474c | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 904b707af01a | screen_failed | S2 -978881 % S4 -4600742 % S6 -2153539 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 536b69a6b5bb | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | e8aae4152918 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 780baa519c3c | screen_failed | S2 -42055 % S4 -197669 % S6 -94015 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 779b4c0445c6 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | e098420da1c6 | screen_failed | S2 -124 % S4 -584 % S6 -273 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | ef37af076d77 | screen_failed | S2 -720944 % S4 -3388434 % S6 -1586305 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 59c985f8b1e0 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | b96f1fd7f097 | screen_failed | S2 -854 % S4 -4014 % S6 -1880 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 3a961b0e60f0 | screen_failed | S2 -74045 % S4 -348009 % S6 -177291 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 619d0d2b8b73 | screen_failed | S2 -688686 % S4 -3236826 % S6 -1526953 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 362c0e2b28f6 | screen_failed | S2 -274 % S4 -1290 % S6 -604 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 66df002943fc | screen_failed | S2 -199 % S4 -871 % S6 -439 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 4914a425275b | screen_failed | S2 -3 % S4 -16 % S6 -50 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | ad9f9df9d1d3 | screen_failed | S2 -392202 % S4 -1843349 % S6 -862844 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 7cb2bbd194dc | screen_failed | S2 -25 % S4 -118 % S6 -55 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 421e027833ef | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 02a8a50f64d6 | screen_failed | S2 -13379 % S4 -62885 % S6 -29435 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 58cb6760f9f5 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 905584867973 | screen_failed | S2 -110 % S4 -516 % S6 -242 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 674ea7ffccad | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | e9cf0ac1db02 | screen_failed | S2 -7 % S4 -31 % S6 -15 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | d8d8f09e4c4e | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 4526460452ca | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | d1b2672a6dcb | screen_failed | S2 -15 % S4 -67 % S6 -32 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | ee588e520ca4 | screen_failed | S2 -674158 % S4 -3168540 % S6 -1528824 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | a4b8dc8e5f7c | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | ff6280a34178 | screen_failed | S2 -453547 % S4 -2131670 % S6 -997803 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 48b98c063f9d | screen_failed | S2 -757250 % S4 -3559074 % S6 -1665949 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | ec64f5ce619a | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 4009688ba00c | screen_failed | S2 -110 % S4 -517 % S6 -242 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 7cae8ee81944 | screen_failed | S2 -959929 % S4 -4511673 % S6 -2111844 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 1f4f4868c861 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | e96cd067bab2 | screen_failed | S2 -16 % S4 -76 % S6 -36 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 68d4504d7671 | screen_failed | S2 -832621 % S4 -3913327 % S6 -1831767 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | e8adff4c10d5 | screen_failed | S2 -596705 % S4 -2804512 % S6 -1348195 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 02f544ead6d2 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 84b100e5aecf | screen_failed | S2 -979724 % S4 -4604704 % S6 -2155393 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 1c5100db90c5 | screen_failed | S2 -755398 % S4 -3550372 % S6 -1681615 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 1bbd6ee6bd27 | screen_failed | S2 -979437 % S4 -4603352 % S6 -2154760 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | e70f638ac666 | screen_failed | S2 -652 % S4 -3066 % S6 -1435 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | b42e4fe30b4f | screen_failed | S2 -293901 % S4 -1381341 % S6 -646584 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 5942dabf9c98 | screen_failed | S2 -971504 % S4 -4566070 % S6 -2137309 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 69327ec64af7 | screen_failed | S2 -221 % S4 -1040 % S6 -487 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | f1f9e94bdd8c | screen_failed | S2 -801781 % S4 -3768369 % S6 -1763917 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 27d2a1d0668e | screen_failed | S2 -37 % S4 -172 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | a0267b95e669 | screen_failed | S2 -897780 % S4 -4219564 % S6 -1994667 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | f3fc6ed512f2 | screen_failed | S2 -12 % S4 -61 % S6 -27 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 3e078eed5033 | screen_failed | S2 -200 % S4 -941 % S6 -441 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | fb8329ad9ea4 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 7db29c107b4f | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 29192929e4f3 | screen_failed | S2 -803111 % S4 -3774623 % S6 -1789595 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 4c36e0c9e705 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 2e2b7a127b5d | screen_failed | S2 -909005 % S4 -4272324 % S6 -1999811 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 723bf4f27474 | screen_failed | S2 -3158 % S4 -14843 % S6 -7042 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | ecc7c181d680 | screen_failed | S2 -8 % S4 -34 % S6 -17 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | f4ffa7ac48d3 | screen_failed | S2 -14 % S4 -66 % S6 -31 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | e9a39cd2b1cb | screen_failed | S2 -808960 % S4 -3802113 % S6 -1802613 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | e8d999c40daa | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 766e78d037f5 | screen_failed | S2 -16 % S4 -76 % S6 -36 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 2eb68df0b833 | screen_failed | S2 -155272 % S4 -729780 % S6 -341600 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 442adb25441a | screen_failed | S2 -678640 % S4 -3189607 % S6 -1493008 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 61cce9c46dd3 | screen_failed | S2 -846 % S4 -3977 % S6 -1888 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | fb9448cc5f71 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 42db89bd027e | screen_failed | S2 -24 % S4 -112 % S6 -54 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 627c95fa84b8 | screen_failed | S2 -300877 % S4 -1414123 % S6 -676963 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 866c381560d2 | screen_failed | S2 -201 % S4 -943 % S6 -32 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 5108bdfc0d78 | screen_failed | S2 -3 % S4 -15 % S6 -7 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 12b5d3d11e46 | screen_failed | S2 -383 % S4 -1800 % S6 -848 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | e6eac8f5b67f | screen_failed | S2 -8141 % S4 -38264 % S6 -17924 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | f6e3c653ee08 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 72369c3dcc71 | screen_failed | S2 -14 % S4 -65 % S6 -23 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 5995f2cac00b | screen_failed | S2 -966904 % S4 -4544447 % S6 -2127188 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 92c70e84f3d6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 64abdc0241e5 | screen_failed | S2 -721901 % S4 -3392934 % S6 -1609347 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 92c426350e6b | screen_failed | S2 -884608 % S4 -4157656 % S6 -1965444 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | fcc956794d93 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 81a87042e6a9 | screen_failed | S2 -686229 % S4 -3225275 % S6 -1524944 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 71dbe51c3751 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 20d1d139c9aa | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 666a2abf7103 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | e337f2fa6702 | screen_failed | S2 -17 % S4 -78 % S6 -37 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 473a594fb64d | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 2f105ae34eec | screen_failed | S4 -52 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 4496de91e707 | screen_failed | S2 -137476 % S4 -646135 % S6 -311784 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 2fa5bbe4f7b4 | screen_failed | S2 -1002 % S4 -4710 % S6 -2205 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | d27bc13982fa | screen_failed | S2 -13 % S4 -66 % S6 -30 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 8f737e7e5ff1 | screen_failed | S2 -102 % S4 -472 % S6 -225 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | c31db8573107 | screen_failed | S2 -943347 % S4 -4433732 % S6 -2075364 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | e06617f1081d | screen_failed | S2 -17 % S4 -82 % S6 -38 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | b53d60284eb7 | screen_failed | S2 -235 % S4 -1104 % S6 -517 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 2f495fb29c33 | screen_failed | S2 -772952 % S4 -3632872 % S6 -1700496 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | a508520018ed | screen_failed | S2 -19 % S4 -85 % S6 -42 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | ff0d49e008da | screen_failed | S2 -12 % S4 -58 % S6 -61 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 83e656301d5e | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 9146087c95f8 | screen_failed | S2 -1549 % S4 -7285 % S6 -3412 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | dfd9c9491ae0 | screen_failed | S2 -979726 % S4 -4604714 % S6 -2155398 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 4078648a4558 | screen_failed | S2 -11 % S4 -54 % S6 -26 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 45988a88d689 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 8b72685556a2 | screen_failed | S2 -508 % S4 -2387 % S6 -1118 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | fb54f1745cfd | screen_failed | S2 -547188 % S4 -2571796 % S6 -1219844 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 4ea51cd31e64 | screen_failed |  | - | - | - | sim_failed |
| 64 | 1 | uct-190 | new_topology | bd2f248a4756 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 303593e0debb | screen_failed | S2 -795963 % S4 -3741028 % S6 -1773685 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | e34a4c7ad781 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | bc8fc76bbe62 | screen_failed | S2 -122 % S4 -544 % S6 -259 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 696c20a73eec | screen_failed | S2 -12 % S4 -58 % S6 -27 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 0fd4f33c55a2 | screen_failed | S2 -328 % S4 -1543 % S6 -777 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | f87edecb18dc | screen_failed | S2 -733584 % S4 -3447846 % S6 -1626297 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 836b13c06608 | screen_failed | S2 -3214 % S4 -15107 % S6 -7166 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | e655c9d6bf92 | screen_failed | S2 -12 % S4 -57 % S6 -25 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 0c205d56d8f8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 91ba58a405a9 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | ccb424d3b306 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 3fd3ce0768b8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 9c06e7fb3110 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | a17a462cb5d8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 0ad525db2523 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | f74dd0800273 | screen_failed | S2 -1031 % S4 -4845 % S6 -2268 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 4ca5952e3de0 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | b4c50410f2fb | screen_failed | S2 -204018 % S4 -958886 % S6 -437115 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 85947a77b1b4 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 77dafabed38d | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 6daa875daaa8 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | ae664206e72f | screen_failed | S2 -1 % S4 -3 % S6 -9 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 3882e8e97884 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 2a8838c64145 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 345d08ad7a74 | screen_failed | S2 -6 % S4 -30 % S6 -50 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | aa9aa39cc8dd | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | ecc8d5bea272 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 3f266b06f150 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 0b7ed6e57ca2 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 9f24462b6f0e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 64c85dbd0f92 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | eccf1e71c6ce | screen_failed | S2 -66586 % S4 -312955 % S6 -146492 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 98fb3012d7c8 | screen_failed | S2 -978868 % S4 -4600679 % S6 -2153510 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 3e4b3919f8df | screen_failed | S2 -141 % S4 -662 % S6 -310 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 67c3ff0bf174 | screen_failed | S2 -169 % S4 -795 % S6 -374 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 678cd057de0d | screen_failed | S2 -144 % S4 -675 % S6 -323 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 28b3656a3852 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | 4308181aee6f | screen_failed | S2 -137527 % S4 -646401 % S6 -311907 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | c4ec5cc92cbf | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | d70278613c71 | screen_failed | S2 -939481 % S4 -4415559 % S6 -2066859 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | e3524dd64d55 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 7dc0d72152b7 | screen_failed |  | - | - | - | sim_failed |
| 78 | 2 | uct-233 | new_topology | 6eb1dd0d6df9 | screen_failed |  | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | 1b3eb29ed39a | screen_failed | S2 -12 % S4 -58 % S6 -61 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | c8ae9abba8b2 | screen_failed | S2 -9 % S4 -47 % S6 -17 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | 23acac95c2aa | screen_failed |  | - | - | - | sim_failed |
| 79 | 3 | uct-237 | new_topology | 5803cb54e7f1 | screen_failed | S2 -20 % S4 -85 % S6 -42 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | 81ba58b54a13 | screen_failed |  | - | - | - | sim_failed |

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
| wall time | 3780 s |
| model calls | 80 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3020 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20802 s |
| simulation wall time | 3778 s |
| screening simulations | 2850 |
| screening wall time | 3621 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 238 / 0 / 0 |
| structures / passed the screen | 238 / 0 |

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
