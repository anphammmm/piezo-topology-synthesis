# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/sa/seed5`. Stop reason: **sim_budget**. Selected design: **c0118** (sa-068).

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
| 1 | 1 | sa-001 | new_topology | 34fcd91db293 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | sa-003 | new_topology | 98d67c240a14 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 7b4e5d771fec | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | cc672863f6dd | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 6cbc6cb3c794 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | cd15ef466c5b | screen_failed | S2 3 % S4 11 % S6 7 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | e31131dba6b5 | screen_failed | S2 1 % S4 3 % S6 5 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 5f842528fb87 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | d3718083aa93 | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | c76f4dc3ba6f | screen_failed | S2 2 % S4 7 % S6 4 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 35fd26d59693 | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 1800cb6eaa86 | screen_failed | S2 2 % S4 6 % S6 2 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 222492c3df8d | screen_failed | S2 2 % S4 7 % S6 4 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 2f53844fe135 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | cae1f67115f7 | screen_failed | S2 2 % S4 7 % S6 4 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 28c253fd5c4b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | aa657215bd0b | screen_failed | S2 2 % S4 7 % S6 4 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 916520e507e5 | screen_failed | S2 2 % S4 7 % S6 4 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 929afb07aa01 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | b8bfb8cb10f2 | screen_failed | S2 7 % S4 21 % S6 15 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 9adcb67ad111 | screen_failed | S2 4 % S4 13 % S6 17 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | a4064518daf8 | screen_failed | S2 10 % S4 31 % S6 22 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 26e60546a4bf | screen_failed | S2 6 % S4 20 % S6 15 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 4a61c15033a1 | screen_failed | S2 6 % S4 17 % S6 12 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 908892bd1c37 | screen_failed | S2 10 % S4 30 % S6 21 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 80e6378c59d0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 2b58a1b674bc | screen_failed | S2 4 % S4 14 % S6 10 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 65a8518fb0e7 | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 2b8892d7d656 | screen_failed | S2 -4 % S4 -26 % S6 -10 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 0415e83e87fd | screen_failed | S2 10 % S4 31 % S6 18 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 04654a58e189 | screen_failed | S2 10 % S4 30 % S6 21 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 3c5183cedaf7 | screen_failed | S2 6 % S4 19 % S6 14 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | c23ead7f5530 | screen_failed | S2 15 % S4 45 % S6 40 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | f61890bf21e4 | screen_failed | S2 8 % S4 25 % S6 22 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 066a24a196a0 | screen_failed | S2 4 % S4 13 % S6 16 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 609e8053b5a7 | screen_failed | S2 4 % S4 11 % S6 7 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 858104fd77e5 | screen_failed | S2 -399 % S4 -1878 % S6 -886 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | d67d38e14eaf | screen_failed | S2 17 % S4 51 % S6 44 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 68d8f40225ce | screen_failed | S2 22 % S4 67 % S6 38 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 65ec15db1d61 | screen_failed | S2 18 % S4 55 % S6 45 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 578b41b7e611 | screen_failed | S2 7 % S4 3 % S6 14 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | b4299045e28a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 4641a3d20f34 | screen_failed | S2 18 % S4 55 % S6 39 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 7e7ab3a07b53 | screen_failed | S2 -4 % S4 -32 % S6 7 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 1c30e26d1ace | screen_failed | S2 18 % S4 55 % S6 39 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 18f5fcf7ab80 | screen_failed | S2 -979688 % S4 -4604532 % S6 -2155313 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 8927756d7ab0 | screen_failed | S2 11 % S4 35 % S6 24 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 05fed7b851f4 | screen_failed | S2 17 % S4 52 % S6 37 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 7d56630c3418 | screen_failed | S2 10 % S4 30 % S6 21 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | d64483a145ce | screen_failed | S2 4 % S4 -6 % S6 9 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | d81d4c8c26e1 | evaluated | S2 83 % S4 199 % S6 176 % | c0001 | 0/6 | 6.80 | pinned / underpower |
| 18 | 2 | sa-053 | new_topology | e654f7283979 | screen_failed | S2 8 % S4 30 % S6 19 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 53f1173d8fb2 | screen_failed | S2 10 % S4 32 % S6 23 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 822f4662f04b | evaluated | S2 377 % S4 1111 % S6 829 % | c0002 | 0/6 | -4.82 | underpower / ripple |
| 19 | 2 | sa-056 | new_topology | be97950a9832 | screen_failed | S2 -186330 % S4 -875806 % S6 -399401 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 56c8ee976daf | evaluated | S2 98 % S4 289 % S6 215 % | c0003 | 0/6 | -11.37 | underpower / ripple |
| 20 | 1 | sa-058 | new_topology | ed663681bb3f | screen_failed | S2 -18 % S4 -53 % S6 -39 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | d4e0c13c383e | evaluated | S2 183 % S4 193 % S6 389 % | c0012 | 0/6 | 6.91 | pinned |
| 20 | 3 | sa-060 | new_topology | ee02f2af7f2a | screen_failed | S2 34 % S4 108 % S6 75 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | ded75ae6fcc8 | evaluated | S2 114 % S4 126 % S6 352 % | c0021 | 0/6 | 6.84 | pinned |
| 21 | 2 | sa-062 | new_topology | 2a2d9f388b1c | evaluated | S2 94 % S4 77 % S6 298 % | c0022 | 0/6 | 6.69 | pinned / underpower |
| 21 | 3 | sa-063 | new_topology | 6c3544dea0f5 | screen_failed | S2 -37 % S4 -184 % S6 -11 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 13a38f38bbbe | screen_failed | S2 90 % S4 41 % S6 197 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 466889c10a42 | evaluated | S2 124 % S4 120 % S6 360 % | c0031 | 0/6 | 6.87 | pinned |
| 22 | 3 | sa-066 | new_topology | 666464ff0e84 | screen_failed | S2 10 % S4 42 % S6 42 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 5a25dcfd5857 | screen_failed | S2 67 % S4 47 % S6 214 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 3ef287dc9cf6 | evaluated | S2 346 % S4 837 % S6 794 % | c0040 | 0/6 | -11.24 | underpower / ripple |
| 23 | 3 | sa-069 | new_topology | bb9d49b12a1f | evaluated | S2 184 % S4 224 % S6 389 % | c0041 | 0/6 | 6.92 | pinned |
| 24 | 1 | sa-070 | new_topology | 112f2c0d00ec | evaluated | S2 131 % S4 256 % S6 221 % | c0050 | 0/6 | 6.70 | pinned |
| 24 | 2 | sa-071 | new_topology | a108a3cc8082 | evaluated | S2 181 % S4 331 % S6 347 % | c0051 | 0/6 | 6.76 | pinned |
| 24 | 3 | sa-072 | new_topology | 02322e2ea9fe | evaluated | S2 166 % S4 187 % S6 358 % | c0052 | 0/6 | 6.90 | pinned |
| 25 | 1 | sa-073 | new_topology | f4e558e0519b | evaluated | S2 184 % S4 236 % S6 389 % | c0061 | 0/6 | 6.92 | pinned |
| 25 | 2 | sa-074 | new_topology | a3bab4925686 | evaluated | S2 132 % S4 226 % S6 353 % | c0062 | 0/6 | 6.80 | pinned |
| 25 | 3 | sa-075 | new_topology | 0515bd289e01 | evaluated | S2 144 % S4 164 % S6 374 % | c0063 | 0/6 | 6.89 | pinned |
| 26 | 1 | sa-076 | new_topology | 7a5b97929bd0 | evaluated | S2 140 % S4 284 % S6 284 % | c0072 | 0/6 | 6.92 | pinned |
| 26 | 2 | sa-077 | new_topology | db0b8e5c16b6 | screen_failed | S2 -27 % S4 -81 % S6 -90 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | dc1b05652138 | evaluated | S2 183 % S4 280 % S6 391 % | c0073 | 0/6 | 6.92 | pinned |
| 27 | 1 | sa-079 | new_topology | af403cc87956 | screen_failed | S2 -919 % S4 -4314 % S6 -2119 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | a1b5a437e382 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | e99657add95a | evaluated | S2 115 % S4 124 % S6 352 % | c0082 | 0/6 | 6.78 | pinned |
| 28 | 1 | sa-082 | new_topology | 225beacfe7d7 | screen_failed | S2 51 % S4 25 % S6 288 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 590cd8b0ed8c | evaluated | S2 218 % S4 380 % S6 404 % | c0091 | 0/6 | 6.88 | pinned |
| 28 | 3 | sa-084 | new_topology | 951eb0adb4e8 | evaluated | S2 144 % S4 116 % S6 372 % | c0092 | 0/6 | 6.84 | pinned |
| 29 | 1 | sa-085 | new_topology | 8512aba1c54a | evaluated | S2 221 % S4 384 % S6 409 % | c0101 | 0/6 | 6.81 | pinned |
| 29 | 2 | sa-086 | new_topology | aa43ef328527 | evaluated | S2 218 % S4 381 % S6 404 % | c0102 | 0/6 | 6.66 | pinned |
| 29 | 3 | sa-087 | new_topology | b1bfc78506af | evaluated | S2 218 % S4 381 % S6 404 % | c0103 | 0/6 | 6.74 | pinned |
| 30 | 1 | sa-088 | new_topology | 51f9a984b011 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | b638b329cd04 | evaluated | S2 218 % S4 380 % S6 403 % | c0112 | 0/6 | 6.78 | pinned |
| 30 | 3 | sa-090 | new_topology | 24845c675dbe | evaluated | S2 221 % S4 385 % S6 409 % | c0113 | 0/6 | 6.71 | pinned |
| 31 | 1 | sa-091 | new_topology | d179efdbd804 | evaluated | S2 220 % S4 383 % S6 407 % | c0122 | 0/6 | 6.70 | pinned |
| 31 | 2 | sa-092 | new_topology | e66bb1828bc2 | evaluated | S2 220 % S4 383 % S6 408 % | c0123 | 0/6 | 6.82 | pinned |
| 31 | 3 | sa-093 | new_topology | a3ba230a2d2d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 01a2eefe81d6 | evaluated | S2 221 % S4 384 % S6 409 % | c0124 | 0/6 | 6.91 | pinned |
| 32 | 2 | sa-095 | new_topology | 8cc8bd98a3ea | evaluated | S2 219 % S4 382 % S6 406 % | c0125 | 0/6 | 6.66 | pinned |
| 32 | 3 | sa-096 | new_topology | baefb2929519 | evaluated | S2 207 % S4 328 % S6 380 % | c0126 | 0/6 | 6.45 | pinned |
| 33 | 1 | sa-097 | new_topology | 15970af99e94 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | b6244725db00 | screen_failed | S2 -5 % S4 -8 % S6 -11 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | da6f1a1184ae | evaluated | S2 220 % S4 384 % S6 408 % | c0127 | 0/6 | 6.71 | pinned |
| 34 | 1 | sa-100 | new_topology | 0aeb5ed3d822 | evaluated | S2 218 % S4 380 % S6 403 % | c0128 | 0/6 | 6.78 | pinned |
| 34 | 2 | sa-101 | new_topology | 65dd37ea993c | evaluated | S2 220 % S4 383 % S6 408 % | c0129 | 0/6 | 6.89 | pinned |
| 34 | 3 | sa-102 | new_topology | f2b5e65034f6 | screen_failed | S2 7 % S4 29 % S6 124 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | cd1694711261 | evaluated | S2 149 % S4 260 % S6 277 % | c0130 | 0/6 | 6.88 | pinned |
| 35 | 2 | sa-104 | new_topology | 72fa2427ee5c | evaluated | S2 221 % S4 385 % S6 409 % | c0131 | 0/6 | 6.93 | pinned |
| 35 | 3 | sa-105 | new_topology | d10ed2a20723 | evaluated | S2 221 % S4 384 % S6 409 % | c0132 | 0/6 | 6.81 | pinned |
| 36 | 1 | sa-106 | new_topology | 687c316fc160 | evaluated | S2 394 % S4 1206 % S6 861 % | c0133 | 0/6 | 6.73 | pinned |
| 36 | 2 | sa-107 | new_topology | 26824d94b9e4 | evaluated | S2 221 % S4 384 % S6 409 % | c0134 | 0/6 | 6.76 | pinned |
| 36 | 3 | sa-108 | new_topology | 8af0796052d7 | evaluated | S2 233 % S4 438 % S6 421 % | c0135 | 0/6 | 0.54 | pinned |
| 37 | 1 | sa-109 | new_topology | 3739abd400d5 | evaluated | S2 220 % S4 383 % S6 408 % | c0136 | 0/6 | 6.67 | pinned |
| 37 | 2 | sa-110 | new_topology | 18adf75f05ff | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | cd5ff092347d | evaluated | S2 221 % S4 384 % S6 408 % | c0137 | 0/6 | 6.87 | pinned |
| 38 | 1 | sa-112 | new_topology | 480990cf4d18 | evaluated | S2 221 % S4 384 % S6 409 % | c0138 | 0/6 | 6.76 | pinned |
| 38 | 2 | sa-113 | new_topology | 59c2b355dc4f | evaluated | S2 221 % S4 384 % S6 408 % | c0139 | 0/6 | 6.73 | pinned |
| 38 | 3 | sa-114 | new_topology | cc94383bdb96 | evaluated | S2 115 % S4 297 % S6 240 % | c0140 | 0/6 | 6.78 | pinned |
| 39 | 1 | sa-115 | new_topology | 2dd981cb78bb | evaluated | S2 233 % S4 437 % S6 421 % | c0141 | 0/6 | 5.31 | pinned |
| 39 | 2 | sa-116 | new_topology | 7961b0687de1 | evaluated | S2 220 % S4 383 % S6 407 % | c0142 | 0/6 | 6.67 | pinned |
| 39 | 3 | sa-117 | new_topology | e3a0bdbaf0f5 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 6b7ea4cdda68 | evaluated | S2 219 % S4 382 % S6 406 % | c0143 | 0/6 | 6.76 | pinned |
| 40 | 2 | sa-119 | new_topology | b7091cb6add0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 7642e60e20af | screen_failed | S2 -369 % S4 -1086 % S6 -810 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | e68d6de9f196 | evaluated | S2 220 % S4 383 % S6 407 % | c0144 | 0/6 | 6.69 | pinned |
| 41 | 2 | sa-122 | new_topology | 2cc901025c8f | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 1f4e9c7e785a | evaluated | S2 221 % S4 384 % S6 409 % | c0145 | 0/6 | 6.72 | pinned |
| 42 | 1 | sa-124 | new_topology | 6088aae4591e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 3d73e927c97e | evaluated | S2 220 % S4 383 % S6 408 % | c0146 | 0/6 | -5.39 | pinned |
| 42 | 3 | sa-126 | new_topology | 0fdce2a23356 | evaluated | S2 219 % S4 381 % S6 405 % | c0147 | 0/6 | 6.83 | pinned |
| 43 | 1 | sa-127 | new_topology | 39eacdecf6ee | screen_failed | S2 7 % S4 116 % S6 10 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 8511a0adbe51 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 78fe82deb9f6 | evaluated | S2 218 % S4 374 % S6 403 % | c0148 | 0/6 | -5.41 | pinned |
| 44 | 1 | sa-130 | new_topology | e30e23be8046 | evaluated | S2 218 % S4 380 % S6 403 % | c0149 | 0/6 | 6.78 | pinned |
| 44 | 2 | sa-131 | new_topology | 4b015d1be0b2 | evaluated | S2 220 % S4 382 % S6 407 % | c0150 | 0/6 | -5.49 | pinned |
| 44 | 3 | sa-132 | new_topology | 258d6e642b42 | evaluated | S2 221 % S4 385 % S6 409 % | c0151 | 0/6 | 6.75 | pinned |
| 45 | 1 | sa-133 | new_topology | 151a6f229b2f | screen_failed | S2 -3 % S4 -2 % S6 -5 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | d81810a6aba2 | screen_failed | S2 3 % S4 5 % S6 9 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 5aaf7c169c7c | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 1c72efa3942a | evaluated | S2 218 % S4 380 % S6 403 % | c0152 | 0/6 | -5.44 | pinned |
| 46 | 2 | sa-137 | new_topology | 46400059e154 | evaluated | S2 137 % S4 241 % S6 254 % | c0153 | 0/6 | 6.77 | pinned |
| 46 | 3 | sa-138 | new_topology | 8d72a02f505e | evaluated | S2 371 % S4 1090 % S6 814 % | c0154 | 0/6 | -12.32 | pinned |
| 47 | 1 | sa-139 | new_topology | 7fa48294bf6b | evaluated | S2 209 % S4 372 % S6 391 % | c0155 | 0/6 | 6.72 | pinned |
| 47 | 2 | sa-140 | new_topology | 1920e629a296 | evaluated | S2 298 % S4 877 % S6 653 % | c0156 | 0/6 | -11.62 | pinned |
| 47 | 3 | sa-141 | new_topology | 61dcdf4d0461 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 39750a1d83f6 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 1b4cbf924767 | evaluated | S2 215 % S4 377 % S6 399 % | c0157 | 0/6 | 6.65 | pinned |
| 48 | 3 | sa-144 | new_topology | 5d4c59c6417d | evaluated | S2 208 % S4 372 % S6 389 % | c0158 | 0/6 | 6.70 | pinned |
| 49 | 1 | sa-145 | new_topology | 534b3ea762b6 | evaluated | S2 208 % S4 372 % S6 389 % | c0159 | 0/6 | 6.70 | pinned |
| 49 | 2 | sa-146 | new_topology | 0585adfa9937 | evaluated | S2 231 % S4 434 % S6 416 % | c0160 | 0/6 | 7.01 | pinned |
| 49 | 3 | sa-147 | new_topology | 5ce1525974d5 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 9e315bc82eb1 | screen_failed | S2 -596700 % S4 -2804503 % S6 -1348186 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | cfdd4fab8d6d | evaluated | S2 227 % S4 425 % S6 407 % | c0161 | 0/6 | 6.82 | pinned |
| 50 | 3 | sa-150 | new_topology | c16490621a61 | screen_failed | S2 -1 % S4 -7 % S6 -39 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 986778c24261 | evaluated | S2 380 % S4 1135 % S6 817 % | c0162 | 0/6 | -13.04 | pinned |
| 51 | 2 | sa-152 | new_topology | f436317e318e | screen_failed | S2 7 % S4 22 % S6 -3 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 92b1f6fc6b6f | evaluated | S2 231 % S4 433 % S6 414 % | c0163 | 0/6 | 6.72 | pinned |
| 52 | 1 | sa-154 | new_topology | 107204191dca | evaluated | S2 227 % S4 425 % S6 407 % | c0164 | 0/6 | 6.82 | pinned |
| 52 | 2 | sa-155 | new_topology | 2e9422767f5c | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 0331a866dc11 | evaluated | S2 227 % S4 426 % S6 408 % | c0165 | 0/6 | 6.76 | pinned |
| 53 | 1 | sa-157 | new_topology | 0a90286b7bb2 | screen_failed | S2 15 % S4 114 % S6 29 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | bc5db84be301 | evaluated | S2 229 % S4 430 % S6 412 % | c0166 | 0/6 | 6.69 | pinned |
| 53 | 3 | sa-159 | new_topology | ee306baa93e1 | evaluated | S2 230 % S4 430 % S6 412 % | c0167 | 0/6 | -5.52 | pinned |
| 54 | 1 | sa-160 | new_topology | 5e8c583d8f05 | evaluated | S2 151 % S4 282 % S6 271 % | c0168 | 0/6 | 5.74 | pinned |
| 54 | 2 | sa-161 | new_topology | 7a2b7f81dab0 | evaluated | S2 228 % S4 431 % S6 410 % | c0169 | 0/6 | 6.82 | pinned |
| 54 | 3 | sa-162 | new_topology | 202eb08c29e8 | screen_failed | S2 10 % S4 34 % S6 -3 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | be8bb92a16b8 | screen_failed | S2 -4 % S4 -9 % S6 17 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | a25c8fe8a0a2 | evaluated | S2 233 % S4 439 % S6 420 % | c0170 | 0/6 | 7.12 | pinned |
| 55 | 3 | sa-165 | new_topology | e598c8f0aebc | evaluated | S2 230 % S4 431 % S6 412 % | c0171 | 0/6 | 7.01 | pinned |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0003 | sa-057 | 48 | -11.37 | 10.40 | c0058 | 0/6 |
| c0040 | sa-068 | 48 | -11.24 | 10.46 | c0118 | 0/6 |

172 designs evaluated on the search conditions, 75 distinct structures (excluding the reference).

## Selected design

**c0118**: sa-068 (origin size, topology 3ef287dc9cf6)

```
L1 L pzp n4 0.00362
R1 R pzn 0 747
C1 C pzn out 2.53e-07
L2 L n2 n1 0.00329
C2 C 0 n3 4.7e-05
D1 D 0 pzn DSCH
C3 C n3 n1 3.58e-07
C4 C n3 n2 1.44e-10
C5 C n2 out 4.7e-05
D2 D n4 n2 DSI
C6 C n1 out 1e-10
C7 C n1 out 2.21e-08
D3 D pzn pzp DZ33
D4 D n1 n2 DSI
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3 | 3.02 | 18.7 | - | 4.1 | 38.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 2.94 | 2.98 | 40.3 | - | 8.62 | 38.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 3.12 | 3.13 | 3.97 | - | 0.975 | 117 | **FAIL** | ok | ok | **FAIL** | ok |
| S4 | 3.01 | 3.02 | 9.52 | - | 1.93 | 12.5 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 3.03 | 3.04 | 15.2 | - | 2.77 | 33.3 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 3.09 | 3.11 | 20.2 | - | 4.34 | 30.8 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3 | 3.02 | 13.2 | - | 2.73 | 18.9 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.98 | 3.01 | 22.8 | - | 5.93 | 50.7 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 3 | 3 | 1.56 | - | 0.409 | 145 | **FAIL** | ok | ok | **FAIL** | ok |
| H4 | 3.14 | 3.18 | 30.6 | - | 6.58 | 38.8 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0118: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 3 | >= 4.5 | -0.33 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 2.94 | >= 4.5 | -0.35 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_min | 3.12 | >= 4.5 | -0.31 |
| search | S3 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | vout_min | 3.01 | >= 4.5 | -0.33 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 3.03 | >= 4.5 | -0.33 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 3.09 | >= 4.5 | -0.31 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 3 | >= 4.5 | -0.33 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 2.98 | >= 4.5 | -0.34 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_min | 3 | >= 4.5 | -0.33 |
| heldout | H3 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | vout_min | 3.14 | >= 4.5 | -0.30 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2858 s |
| model calls | 55 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3183 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17976 s |
| simulation wall time | 2855 s |
| screening simulations | 1983 |
| screening wall time | 1271 s |
| value sizing wall time | 670 s |
| designs proposed / invalid / duplicate | 165 / 0 / 0 |
| structures / passed the screen | 165 / 75 |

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
