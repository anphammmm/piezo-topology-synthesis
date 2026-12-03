# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/sa/seed1`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | 36d6b731633b | screen_failed | S2 -6649282 % S4 -21512381 % S6 -9778356 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -202 % S4 -642 % S6 -292 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 4567f2867b9e | screen_failed | S2 -6518695 % S4 -21089897 % S6 -9586317 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 66a5af1c1e1c | screen_failed | S2 -214 % S4 -685 % S6 -311 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | b0c5fd5cc1fe | screen_failed | S2 -198 % S4 -635 % S6 -289 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 17037c6c8f44 | screen_failed | S2 -195 % S4 -627 % S6 -284 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 2e7f484a337b | screen_failed | S2 -196 % S4 -629 % S6 -288 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 1d5496b0a43d | screen_failed | S2 -191 % S4 -618 % S6 -279 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 944452729509 | screen_failed | S2 -196 % S4 -628 % S6 -285 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 024b7bf6f7fd | screen_failed | S2 -191 % S4 -617 % S6 -277 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | ab46d9a18bd6 | screen_failed | S2 -190 % S4 -614 % S6 -274 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | b0bb05339b4a | screen_failed | S2 -188 % S4 -611 % S6 -274 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 87da8fe92adc | screen_failed | S2 -188 % S4 -611 % S6 -273 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | c77de6cdf0b1 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | f347128c53bd | screen_failed | S2 -188 % S4 -611 % S6 -274 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 808d2c3de227 | screen_failed | S2 -189 % S4 -614 % S6 -282 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 17b3dab4b48c | screen_failed |  | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 0a81ea3f2686 | screen_failed | S2 -188 % S4 -610 % S6 -270 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 5031f8ab506b | screen_failed | S2 -187 % S4 -608 % S6 -275 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 9ff0e903f3fb | screen_failed | S2 -188 % S4 -610 % S6 -270 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 61028dc86fec | screen_failed | S2 -188 % S4 -611 % S6 -277 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 9a717aa15688 | screen_failed | S2 -188 % S4 -608 % S6 -275 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 56c915ca9d02 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 5cf14ade9779 | screen_failed | S2 -186 % S4 -605 % S6 -276 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | ddf8ddc9ec1e | screen_failed | S2 -188 % S4 -608 % S6 -276 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | eaa4d95bf5ab | screen_failed | S2 -188 % S4 -607 % S6 -276 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | aad73110b187 | screen_failed | S2 -187 % S4 -606 % S6 -275 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 85a0334694dd | screen_failed | S2 -186 % S4 -605 % S6 -274 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 23e5f2a15ec1 | screen_failed | S2 -186 % S4 -604 % S6 -273 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 31a152a2c121 | screen_failed | S2 -187 % S4 -602 % S6 -276 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 64006cce844d | screen_failed | S2 -186 % S4 -600 % S6 -275 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 9f24e7992738 | screen_failed | S2 -186 % S4 -599 % S6 -272 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 869871d44856 | screen_failed | S2 -188 % S4 -608 % S6 -277 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 195e3dbaebc3 | screen_failed | S2 -188 % S4 -606 % S6 -276 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | cc5f6b81d92a | screen_failed | S2 -188 % S4 -606 % S6 -276 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 9f89f08e673b | screen_failed | S2 -181 % S4 -586 % S6 -265 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 0449ba9523d4 | screen_failed | S2 -188 % S4 -608 % S6 -278 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 051a2e0e4998 | screen_failed | S2 -190 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 4be1e069fb18 | screen_failed | S2 -184 % S4 -602 % S6 -271 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 67fce2fad9bd | screen_failed | S2 -183 % S4 -601 % S6 -269 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | bd26b88fc06a | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 386cc9157721 | screen_failed | S2 -183 % S4 -600 % S6 -270 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | dfe55d45d9f0 | screen_failed | S2 -184 % S4 -602 % S6 -271 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 521cdc1afd54 | screen_failed | S2 -180 % S4 -598 % S6 -266 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | fb3915e058c3 | screen_failed | S2 -184 % S4 -602 % S6 -271 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 124408f39256 | screen_failed | S2 6 % S4 10 % S6 11 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 5e10ac963189 | screen_failed | S2 -184 % S4 -602 % S6 -271 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 12fda2c15b95 | screen_failed | S2 -183 % S4 -601 % S6 -270 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | fc1deaf72617 | screen_failed | S2 3 % S4 6 % S6 5 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | ee99f9afd9c5 | screen_failed | S2 5 % S4 9 % S6 7 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 158dc83f7284 | screen_failed | S2 7 % S4 12 % S6 9 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | ee5f39157987 | screen_failed | S2 7 % S4 11 % S6 9 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | fcec13dcd4fa | screen_failed | S2 5 % S4 9 % S6 7 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | e4eae7587712 | screen_failed | S2 3 % S4 7 % S6 10 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 14d55badf535 | screen_failed | S2 9 % S4 14 % S6 14 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 32edc2ec4da0 | screen_failed | S2 -180 % S4 -597 % S6 -264 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | f6906ddaae21 | screen_failed | S2 -3 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | a932dd912f83 | screen_failed | S2 8 % S4 17 % S6 11 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 86b478f558ca | screen_failed | S2 7 % S4 11 % S6 9 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 7593fe19ff78 | screen_failed | S2 7 % S4 11 % S6 7 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 2d9fa63053b2 | screen_failed | S2 10 % S4 21 % S6 14 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 809a07e265ec | screen_failed | S2 1 % S4 6 % S6 1 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | dde9088b7b92 | screen_failed | S2 14 % S4 27 % S6 21 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | ac597caad4c7 | screen_failed | S2 11 % S4 22 % S6 15 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 943776b48909 | screen_failed | S2 11 % S4 23 % S6 15 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 3f3e878bc8cd | screen_failed | S2 3 % S4 8 % S6 8 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 58a50d52105f | screen_failed | S2 3 % S4 7 % S6 6 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 353774b828f8 | screen_failed | S2 9 % S4 19 % S6 10 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 202a7010b340 | screen_failed | S2 10 % S4 20 % S6 14 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | df48e8b067c3 | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | d5318248e661 | screen_failed | S2 2 % S4 4 % S6 5 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 5de486d15e7d | screen_failed | S2 8 % S4 16 % S6 11 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | ea448fd41f4d | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 386fb5f1dcea | screen_failed | S2 13 % S4 25 % S6 19 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | b0de911c3e67 | screen_failed | S2 6 % S4 14 % S6 9 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 38449be8db22 | screen_failed | S2 15 % S4 30 % S6 16 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 33255e38da60 | screen_failed | S2 6 % S4 14 % S6 9 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | a8a97669e777 | screen_failed | S2 9 % S4 18 % S6 14 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 097af74e0b45 | screen_failed | S2 11 % S4 22 % S6 -6 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | bb60e3bbc96c | screen_failed | S2 11 % S4 22 % S6 12 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | a548e8da1dab | screen_failed | S2 13 % S4 27 % S6 15 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 7fd943edc893 | screen_failed | S2 19 % S4 40 % S6 22 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 3a2d75d8b928 | screen_failed | S2 8 % S4 16 % S6 11 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 095ef4a5931b | screen_failed | S2 7 % S4 14 % S6 9 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | dfcdeca28de1 | screen_failed | S2 13 % S4 26 % S6 14 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 6e1d0b5e7895 | screen_failed | S2 4 % S4 9 % S6 6 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | a9e11c0b89b9 | screen_failed | S2 16 % S4 33 % S6 18 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 4e1f0f820ff4 | screen_failed | S2 11 % S4 24 % S6 13 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 8a51482cd249 | screen_failed | S2 14 % S4 29 % S6 16 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 4f294a529a2b | screen_failed | S2 4 % S4 9 % S6 3 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | bb41d4f81643 | screen_failed | S2 14 % S4 29 % S6 17 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 64de0a3deea6 | screen_failed | S2 10 % S4 23 % S6 12 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 7076958d286b | screen_failed | S2 11 % S4 23 % S6 13 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 51dfd8fedc0e | screen_failed | S2 8 % S4 18 % S6 9 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | fa0fad016d25 | screen_failed | S2 15 % S4 31 % S6 17 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | e44b766ba781 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 081a05d9dc9b | screen_failed | S2 -6100 % S4 -19745 % S6 -11644 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 80e304500af9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | c13428f2ca54 | screen_failed | S2 2 % S4 6 % S6 2 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | f64d98f1104e | screen_failed | S2 4 % S4 12 % S6 3 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 02bc596310c4 | screen_failed | S2 11 % S4 25 % S6 10 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 1b83c3933178 | screen_failed | S2 -22 % S4 -70 % S6 -21 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 08e8f6e5b695 | screen_failed | S2 6 % S4 14 % S6 5 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 2fcebac148c9 | screen_failed | S2 2 % S4 5 % S6 1 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 1fca5e874d26 | screen_failed | S2 10 % S4 20 % S6 8 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | b2e8aeaa683a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 5afc8f0656d3 | screen_failed | S2 4 % S4 8 % S6 2 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | dccf5e8012b6 | screen_failed | S2 4 % S4 8 % S6 2 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 24b7d5599f32 | screen_failed | S2 5 % S4 14 % S6 4 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 26af2fd798b0 | screen_failed | S2 2 % S4 2 % S6 2 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 21bd076f22ba | screen_failed | S2 8 % S4 16 % S6 7 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | cf8f6b5b1d17 | screen_failed | S2 4 % S4 13 % S6 3 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 72f202791272 | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 81ce6cdd3125 | screen_failed | S2 4 % S4 9 % S6 3 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 802448666573 | screen_failed | S2 3 % S4 7 % S6 2 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | ab871b573e5c | screen_failed | S2 3 % S4 7 % S6 2 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 9a911c560246 | screen_failed | S2 3 % S4 7 % S6 4 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 5c8bb53d173f | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | bb6474947ca8 | screen_failed | S2 5 % S4 13 % S6 4 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 13f1b512bf07 | screen_failed | S2 6 % S4 18 % S6 9 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | a66ca5a0f751 | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 54349fad1bd3 | screen_failed | S2 3 % S4 10 % S6 3 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 18bafb86d891 | screen_failed | S2 5 % S4 16 % S6 7 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 610f892451fd | evaluated | S2 494 % S4 378 % S6 757 % | c0001 | 0/6 | -2.29 | underpower / ripple |
| 42 | 2 | sa-125 | new_topology | d856d5f04a74 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 90e1657c2bb0 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 02908cb5c635 | evaluated | S2 491 % S4 377 % S6 752 % | c0010 | 0/6 | -2.27 | underpower / ripple |
| 43 | 2 | sa-128 | new_topology | cd6aa03ff227 | evaluated | S2 502 % S4 418 % S6 827 % | c0011 | 0/6 | -4.63 | underpower / ripple |
| 43 | 3 | sa-129 | new_topology | 2f1d49498090 | evaluated | S2 927 % S4 1650 % S6 1354 % | c0012 | 0/6 | -1.66 | underpower / ripple |
| 44 | 1 | sa-130 | new_topology | 52cac3fb06d3 | evaluated | S2 886 % S4 1554 % S6 1265 % | c0021 | 0/6 | -1.76 | underpower / ripple |
| 44 | 2 | sa-131 | new_topology | 2551621dabe7 | evaluated | S2 737 % S4 1071 % S6 938 % | c0022 | 0/6 | -2.38 | underpower / ripple |
| 44 | 3 | sa-132 | new_topology | 26a0533080c3 | evaluated | S2 893 % S4 1572 % S6 1281 % | c0023 | 0/6 | -1.74 | underpower / ripple |
| 45 | 1 | sa-133 | new_topology | 36ef1a4066b5 | evaluated | S2 904 % S4 1596 % S6 1305 % | c0032 | 0/6 | -1.75 | underpower / ripple |
| 45 | 2 | sa-134 | new_topology | 112f41712fb8 | evaluated | S2 950 % S4 1692 % S6 1402 % | c0033 | 0/6 | -1.64 | underpower / ripple |
| 45 | 3 | sa-135 | new_topology | b9a9845fd363 | evaluated | S2 925 % S4 1652 % S6 1351 % | c0034 | 0/6 | -2.61 | underpower / overvoltage / ripple |
| 46 | 1 | sa-136 | new_topology | 6d6243dcca5d | evaluated | S2 712 % S4 1034 % S6 899 % | c0043 | 0/6 | -2.38 | underpower / ripple |
| 46 | 2 | sa-137 | new_topology | 092763982bff | evaluated | S2 944 % S4 1680 % S6 1388 % | c0044 | 0/6 | -1.71 | underpower / ripple |
| 46 | 3 | sa-138 | new_topology | 6f690c887067 | evaluated | S2 959 % S4 1710 % S6 1419 % | c0045 | 0/6 | -1.65 | underpower / ripple |
| 47 | 1 | sa-139 | new_topology | 80c3b7f48197 | evaluated | S2 886 % S4 1615 % S6 1212 % | c0054 | 0/6 | -1.74 | underpower / ripple |
| 47 | 2 | sa-140 | new_topology | 799f29eae8c1 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 8d174e43f9d6 | evaluated | S2 885 % S4 1560 % S6 1267 % | c0055 | 0/6 | -2.68 | underpower / overvoltage / ripple |
| 48 | 1 | sa-142 | new_topology | fc73d3835160 | evaluated | S2 941 % S4 1675 % S6 1385 % | c0064 | 0/6 | -1.69 | underpower / ripple |
| 48 | 2 | sa-143 | new_topology | 8efd701a7038 | evaluated | S2 776 % S4 1119 % S6 986 % | c0065 | 0/6 | -2.54 | underpower / overvoltage / ripple |
| 48 | 3 | sa-144 | new_topology | a63ba05bce21 | screen_failed | S2 -13 % S4 -29 % S6 -22 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | ae858b7f04a3 | evaluated | S2 952 % S4 1700 % S6 1412 % | c0074 | 0/6 | -1.81 | underpower / overvoltage / ripple |
| 49 | 2 | sa-146 | new_topology | 20b40aaa8b5c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 0aa15cd9b2af | evaluated | S2 874 % S4 1534 % S6 1247 % | c0075 | 0/6 | -1.72 | underpower / ripple |
| 50 | 1 | sa-148 | new_topology | 0a190b9ae0f0 | evaluated | S2 931 % S4 1658 % S6 1362 % | c0084 | 0/6 | -2.61 | underpower / overvoltage / ripple |
| 50 | 2 | sa-149 | new_topology | 37d088ecb08a | evaluated | S2 900 % S4 1599 % S6 1303 % | c0085 | 0/6 | -2.63 | underpower / overvoltage / ripple |
| 50 | 3 | sa-150 | new_topology | bfcda431fd80 | evaluated | S2 918 % S4 1634 % S6 1331 % | c0086 | 0/6 | -2.60 | underpower / overvoltage / ripple |
| 51 | 1 | sa-151 | new_topology | 241708474b3c | evaluated | S2 940 % S4 1672 % S6 1377 % | c0095 | 0/6 | -2.63 | underpower / overvoltage / ripple |
| 51 | 2 | sa-152 | new_topology | 1b904e93db1a | evaluated | S2 705 % S4 1017 % S6 872 % | c0096 | 0/6 | -2.08 | underpower / ripple |
| 51 | 3 | sa-153 | new_topology | 25b6e5b693a0 | evaluated | S2 930 % S4 1657 % S6 1363 % | c0097 | 0/6 | -2.61 | underpower / overvoltage / ripple |
| 52 | 1 | sa-154 | new_topology | 782267258bdd | evaluated | S2 943 % S4 1682 % S6 1384 % | c0106 | 0/6 | -1.67 | underpower / ripple |
| 52 | 2 | sa-155 | new_topology | cece1361c425 | screen_failed | S2 -2 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | cf4943d10058 | evaluated | S2 957 % S4 1704 % S6 1416 % | c0107 | 0/6 | -1.68 | underpower / ripple |
| 53 | 1 | sa-157 | new_topology | 62bd61388aa5 | evaluated | S2 1171 % S4 2387 % S6 1510 % | c0116 | 0/6 | -1.50 | underpower / overvoltage / ripple |
| 53 | 2 | sa-158 | new_topology | 25a0209464a6 | evaluated | S2 790 % S4 1147 % S6 1001 % | c0117 | 0/6 | -2.33 | underpower / ripple |
| 53 | 3 | sa-159 | new_topology | d44831ff916d | evaluated | S2 948 % S4 1691 % S6 1393 % | c0118 | 0/6 | -1.67 | underpower / ripple |
| 54 | 1 | sa-160 | new_topology | 7cd481134657 | evaluated | S2 739 % S4 1232 % S6 1023 % | c0127 | 0/6 | -3.36 | underpower / ripple |
| 54 | 2 | sa-161 | new_topology | 7273082e4aec | screen_failed | S2 -4 % S4 -13 % S6 -8 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 60160bb02730 | evaluated | S2 1129 % S4 2300 % S6 1453 % | c0128 | 0/6 | -1.52 | underpower / overvoltage / ripple |
| 55 | 1 | sa-163 | new_topology | 45cc830697f7 | screen_failed | S2 3 % S4 6 % S6 18 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 7c928e6f6d79 | evaluated | S2 1162 % S4 2369 % S6 1502 % | c0137 | 0/6 | -1.51 | underpower / overvoltage / ripple |
| 55 | 3 | sa-165 | new_topology | 442376f2eeaa | evaluated | S2 1187 % S4 2420 % S6 1533 % | c0138 | 0/6 | -1.50 | underpower / overvoltage / ripple |
| 56 | 1 | sa-166 | new_topology | e85fe9cf93ec | evaluated | S2 1021 % S4 1907 % S6 1463 % | c0147 | 0/6 | -1.74 | underpower / overvoltage / ripple |
| 56 | 2 | sa-167 | new_topology | 439c0dac2f53 | evaluated | S2 1182 % S4 2410 % S6 1510 % | c0148 | 0/6 | -1.50 | underpower / overvoltage / ripple |
| 56 | 3 | sa-168 | new_topology | 2b68d1a7540a | screen_failed | S2 -19 % S4 -63 % S6 -411 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | c051bf51b72f | evaluated | S2 1184 % S4 2414 % S6 1529 % | c0157 | 0/6 | -1.50 | underpower / overvoltage / ripple |
| 57 | 2 | sa-170 | new_topology | cb2aa356a91d | evaluated | S2 1109 % S4 2245 % S6 1412 % | c0158 | 0/6 | -1.54 | underpower / overvoltage / ripple |
| 57 | 3 | sa-171 | new_topology | e38401db0162 | evaluated | S2 1195 % S4 2437 % S6 1544 % | c0159 | 0/6 | -1.49 | underpower / overvoltage / ripple |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-124 | 8 | -2.29 | -2.20 | c0005 | 0/6 |
| c0012 | sa-129 | 48 | -1.66 | -1.58 | c0048 | 0/6 |
| c0033 | sa-134 | 32 | -1.64 | -1.61 | c0098 | 0/6 |
| c0116 | sa-157 | 32 | -1.50 | -1.46 | c0150 | 0/6 |

160 designs evaluated on the search conditions, 39 distinct structures (excluding the reference).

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
| wall time | 3113 s |
| model calls | 57 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3179 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20509 s |
| simulation wall time | 3109 s |
| screening simulations | 2055 |
| screening wall time | 1620 s |
| value sizing wall time | 947 s |
| designs proposed / invalid / duplicate | 171 / 0 / 0 |
| structures / passed the screen | 171 / 39 |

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
