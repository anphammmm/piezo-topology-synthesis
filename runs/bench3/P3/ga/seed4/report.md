# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/ga/seed4`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 6a981fb6cee4 | screen_failed | S2 -210 % S4 -679 % S6 -718 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 5f7b4158fd68 | screen_failed | S2 -4473749 % S4 -14473893 % S6 -6579042 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | c4f74146b6a9 | screen_failed | S2 -4267404 % S4 -13806334 % S6 -6275607 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | a433f213b3b5 | screen_failed | S2 -4936704 % S4 -15971691 % S6 -7477054 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 54d9f0280e6a | screen_failed | S2 -3628708 % S4 -11739938 % S6 -5498371 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | 1a8340ab2800 | screen_failed | S2 -46682 % S4 -151030 % S6 -68660 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | f08de59953b6 | screen_failed | S2 -13709 % S4 -44352 % S6 -20177 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 1c0d63bbdc95 | screen_failed | S2 -1314 % S4 -4261 % S6 -1935 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | b138abbb4d19 | screen_failed | S2 -185 % S4 -606 % S6 -281 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 15f49d121b84 | screen_failed | S2 -3969659 % S4 -12843015 % S6 -6115447 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | adc1e8134d6e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 3767e3ba4e2e | screen_failed | S2 -121498 % S4 -393082 % S6 -186516 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | b695fb9e0261 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 73b9d652b8fa | screen_failed | S2 -178 % S4 -584 % S6 -263 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 7c14a33b110a | screen_failed | S2 -212 % S4 -683 % S6 -720 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 2698f34396f0 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | ab6eedaae9d6 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 351e894c1300 | screen_failed | S2 -177 % S4 -584 % S6 -262 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | e5db7776db27 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 7114d7dae38c | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 5571f4f9a07a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 526d26332dd2 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | a1cdd8ea0680 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | ba9c6127485b | screen_failed | S2 -177 % S4 -584 % S6 -263 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 151d679dee69 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 85ffd9068515 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 8b1a916b2b77 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 0ae178aed98c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 869c9588d3ec | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 50a428a022da | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 675140f094d3 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | c0aefaefd4ef | screen_failed | S2 -192 % S4 -620 % S6 -283 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 86e88e5a3cb4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | ecebf226e4e8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | b7374f624c62 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | b11bb30c0e09 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 2b9a5801031c | screen_failed | S2 -3828606 % S4 -12386667 % S6 -5800821 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 43c9ddad049e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | b0a722723c38 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 583d8c05b06c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 7d635628be2d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 00087e494219 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 240f5498ac7d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 832e09249998 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | fada4b46eab7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | a6632aa933c3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 5c2c1ec8159e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 29e79f4b0336 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 26f6f69c03a2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | eb033c7ba420 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 27e20968bca4 | screen_failed | S2 -35 % S4 -114 % S6 -52 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 71ce47b4610a | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 43ac2a712535 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 937845f944d4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 2b53d1d5a66d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 97abec12144e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 48ba34f80ad3 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | d5117ab6d08d | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 24eee81a55ba | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 3428b7c06667 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 5e8d9cbe326e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 019b5c9b04ea | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 3054eec6d1e3 | screen_failed | S2 -1 % S4 -3 % S6 -13 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 27497ba3814f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 2dea93d207b8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 078a78cb67c9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 9a48b9c7182e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | fa9b0706bd3c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 163962dffb45 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 92acf9df2475 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | e97370bca167 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 1b7bd78d70cf | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 3020f8ebdfc6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 9548bcec4305 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | ca941bba0fbd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 93c4c4c52e79 | screen_failed |  | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 6b69185a8816 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | e43461af28ab | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 0d5628052dcc | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 56bf9dcd4ead | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 5f4fecb11f5b | screen_failed | S2 -20 % S4 -66 % S6 -60 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 2863fe0249e9 | screen_failed | S2 -18 % S4 -45 % S6 -29 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 04ec9a4407af | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 82677a232d34 | screen_failed | S2 -2 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | a12725272d87 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | a284006743a8 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | c10daf2ec107 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | f186230fb269 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | d8fb6aae7175 | screen_failed | S2 -11 % S4 -29 % S6 -27 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 05381c1edc8a | screen_failed | S2 -1 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | a7e6c57b6b6e | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | fa255f99db31 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 55e199698478 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 3508ce992287 | screen_failed | S2 -12 % S4 -25 % S6 -14 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 965e95b959d2 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 8bab64db7248 | screen_failed | S2 -17 % S4 -35 % S6 -5 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | f46eeaf8b0ab | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 5bca1146d61e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 13ac12c8e844 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | d390abfd43e1 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | e1b92bf6f1b7 | screen_failed | S2 6 % S4 11 % S6 6 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | ec0085ccb987 | screen_failed | S2 13 % S4 26 % S6 14 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | b104f63a3820 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | d6356c8a1eac | screen_failed | S2 13 % S4 26 % S6 14 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 8fdb605f42db | screen_failed | S2 -1 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | bbf9ea74bc10 | screen_failed | S2 6 % S4 11 % S6 7 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 5745c4dfcc9d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 8bd9d5038df7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | ea73337911ce | screen_failed | S2 -0 % S4 -1 % S6 -9 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 8baba2c93fb9 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | f4e12d0bee41 | screen_failed | S2 13 % S4 27 % S6 14 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 4baf6c8fc8d9 | screen_failed | S2 10 % S4 20 % S6 6 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | de939d325488 | screen_failed | S2 -16 % S4 -32 % S6 -28 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 9a4cb805d5ff | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | a243996b5654 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 7cecb36d715c | screen_failed | S2 -12 % S4 -25 % S6 -14 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 904146598718 | screen_failed | S2 -3 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | f6b3fb619cdb | screen_failed | S2 0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | dbccdd4eceba | screen_failed | S2 -18 % S4 -64 % S6 -17 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | b759df0eb3c3 | screen_failed | S2 -12 % S4 -25 % S6 -14 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | a972bd9d9b4d | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | adbb84bd7f6e | screen_failed | S2 12 % S4 26 % S6 17 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 18f1e5032061 | screen_failed | S2 4 % S4 5 % S6 2 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | d42594ddfae9 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 52ec225f2b3a | screen_failed | S2 13 % S4 26 % S6 12 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | c97b6bea7920 | screen_failed | S2 6 % S4 11 % S6 6 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 1ab6afd7a3c0 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | af224375de0f | screen_failed | S2 12 % S4 25 % S6 13 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 407a41a3e3a9 | screen_failed | S2 13 % S4 27 % S6 13 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 763858108d8a | screen_failed | S2 12 % S4 26 % S6 14 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | fd49db4f3316 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 7d6d2287033f | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 0de2bda8d718 | screen_failed | S2 12 % S4 24 % S6 13 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | b9f90f91096f | screen_failed | S2 13 % S4 26 % S6 14 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | c0c7735b7639 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 6491bd2ea16c | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 847b158bedfe | screen_failed | S2 13 % S4 27 % S6 12 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 2dbea176f223 | screen_failed | S2 12 % S4 26 % S6 14 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 5d6d409c5c88 | screen_failed | S2 5 % S4 2 % S6 4 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | b1f927534da2 | screen_failed | S2 30 % S4 61 % S6 6 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | c51168826c77 | screen_failed | S2 12 % S4 25 % S6 10 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | f369e1276182 | screen_failed | S2 13 % S4 27 % S6 13 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 21f546594cb6 | screen_failed | S2 13 % S4 26 % S6 14 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 0975b81656a2 | screen_failed | S2 12 % S4 25 % S6 13 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 2fcb5bc5c632 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 47a089baa754 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 68e22fc3fc54 | screen_failed | S2 13 % S4 26 % S6 14 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 193acfd45fa1 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 7434b9b2d638 | screen_failed | S2 13 % S4 26 % S6 14 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 0660c5949256 | screen_failed | S2 1 % S4 -1 % S6 10 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 1ee87f3f577d | screen_failed | S2 -12 % S4 -25 % S6 -14 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 2d06e7681127 | screen_failed | S2 13 % S4 26 % S6 14 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 14891e19f2ad | screen_failed | S2 -9 % S4 -21 % S6 -13 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | ae01e190e2cd | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 6b86c9b24c18 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 6358815db8ab | screen_failed | S2 13 % S4 26 % S6 14 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 1f6dc9e11436 | screen_failed | S2 12 % S4 24 % S6 13 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | c2c54051f7ee | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 3f849fc5a8e8 | screen_failed | S2 13 % S4 27 % S6 13 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 6f096683010f | evaluated | S2 151 % S4 310 % S6 150 % | c0001 | 0/6 | -3.64 | underpower / ripple |
| 54 | 2 | ga-161 | new_topology | 6cb01d618b4e | screen_failed | S2 -12 % S4 -25 % S6 -14 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 6806b0f56241 | screen_failed | S2 12 % S4 24 % S6 13 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 5162f143ded8 | screen_failed | S2 -12 % S4 -25 % S6 -14 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | bd0312e1b055 | screen_failed | S2 12 % S4 25 % S6 9 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | bde07728ff50 | evaluated | S2 197 % S4 406 % S6 198 % | c0002 | 0/6 | -3.64 | underpower / ripple |
| 56 | 1 | ga-166 | new_topology | 9d9dbb694e51 | screen_failed | S2 0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | f7c96295e693 | evaluated | S2 337 % S4 693 % S6 302 % | c0003 | 0/6 | -3.68 | underpower / ripple |
| 56 | 3 | ga-168 | new_topology | 8e4a1ed65034 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | e6c26d6c1ff4 | screen_failed | S2 12 % S4 26 % S6 12 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 43b444030942 | screen_failed | S2 13 % S4 27 % S6 13 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | c276864da3e5 | screen_failed | S2 13 % S4 27 % S6 11 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | bdf7b15db43b | evaluated | S2 321 % S4 651 % S6 384 % | c0004 | 0/6 | -3.42 | underpower / ripple |
| 58 | 2 | ga-173 | new_topology | d136adf7b171 | screen_failed | S2 12 % S4 24 % S6 13 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | f686e507b172 | screen_failed | S2 13 % S4 27 % S6 13 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | 38b52c03849f | screen_failed | S2 25 % S4 49 % S6 4 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 4f51540e968e | screen_failed | S2 40 % S4 82 % S6 46 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | ec9c2b7e4cf3 | evaluated | S2 83 % S4 170 % S6 63 % | c0005 | 0/6 | -3.43 | underpower / ripple |
| 60 | 1 | ga-178 | new_topology | 5907300d1e47 | evaluated | S2 459 % S4 791 % S6 599 % | c0006 | 0/6 | -1.78 | underpower / overvoltage / ripple |
| 60 | 2 | ga-179 | new_topology | 9cca28d21180 | evaluated | S2 402 % S4 823 % S6 427 % | c0007 | 0/6 | -3.21 | underpower / ripple |
| 60 | 3 | ga-180 | new_topology | 19e38cc5afb9 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | 6efa48a909f5 | evaluated | S2 163 % S4 311 % S6 207 % | c0016 | 0/6 | -3.42 | underpower / ripple |
| 61 | 2 | ga-182 | new_topology | 702926676437 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 24eaf3f21a60 | screen_failed | S2 -12 % S4 -25 % S6 -14 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | 4a8f8c79a659 | screen_failed | S2 3 % S4 3 % S6 -0 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | 8006a1e6d728 | screen_failed | S2 -0 % S4 0 % S6 -3 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 1c7f938678f7 | screen_failed | S2 1 % S4 2 % S6 5 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | ed5e609a2969 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | b664e5906aba | evaluated | S2 76 % S4 157 % S6 81 % | c0033 | 0/6 | -5.70 | pinned / underpower |
| 63 | 3 | ga-189 | new_topology | 634499d2f57c | evaluated | S2 186 % S4 379 % S6 216 % | c0034 | 0/6 | -5.70 | pinned |
| 64 | 1 | ga-190 | new_topology | 580a4af41c09 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | 4a2df7efee0e | screen_failed | S2 -9 % S4 -23 % S6 -15 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | 308585fd6f96 | screen_failed | S2 -13 % S4 -37 % S6 -39 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0006 | ga-178 | 40 | -1.78 | -1.76 | c0047 | 0/6 |

51 designs evaluated on the search conditions, 10 distinct structures (excluding the reference).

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

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3759 s |
| model calls | 65 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2777 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17276 s |
| simulation wall time | 3757 s |
| screening simulations | 2307 |
| screening wall time | 3284 s |
| value sizing wall time | 229 s |
| designs proposed / invalid / duplicate | 192 / 0 / 0 |
| structures / passed the screen | 192 / 10 |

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
