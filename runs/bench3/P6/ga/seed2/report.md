# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/ga/seed2`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 2.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 2.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 60 | 47 | 1e+03 | 27 |
| S2 | search | heavy load | 60 | 60 | 47 | 470 | 27 |
| S3 | search | strong excitation, light load | 120 | 60 | 47 | 4.7e+03 | 27 |
| S4 | search | weak excitation | 40 | 60 | 47 | 2.2e+03 | 27 |
| S5 | search | low frequency | 45 | 45 | 47 | 1e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 60 | 56.4 | 1e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 50 | 60 | 47 | 1.5e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 70 | 40 | 680 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 60 | 47 | 1e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 60 | 47 | 680 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | ga-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -265329 % S4 -1241967 % S6 -575981 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 547a697fdb7a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -257805 % S4 -1206745 % S6 -564497 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | fce7e75218a6 | screen_failed | S2 -23 % S4 -106 % S6 -49 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 714ba2f5010f | screen_failed | S2 -71 % S4 -331 % S6 -154 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | cdeee3a3144d | screen_failed | S2 -108 % S4 -505 % S6 -412 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 930307206cf8 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 3c1893acad39 | screen_failed | S2 -451122 % S4 -2111622 % S6 -959836 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 57e9a5e798e8 | screen_failed | S2 -426702 % S4 -1997327 % S6 -908097 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 92aa7286aed1 | screen_failed | S2 -37 % S4 -173 % S6 -81 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 68062567e1a1 | screen_failed | S2 -222328 % S4 -1040685 % S6 -486968 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 1f6cd5b5aaa9 | screen_failed | S2 -216 % S4 -1010 % S6 -461 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 7737b63c9d81 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | af67039689d4 | screen_failed | S2 -363380 % S4 -1700930 % S6 -788552 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | b8f69fd8f41b | screen_failed | S2 -39 % S4 -290 % S6 -107 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | ca4bbca73840 | screen_failed | S4 -45 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 7a655cf4a62d | screen_failed | S2 -24 % S4 -112 % S6 -52 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 573d0c98f8f4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 16c674026d73 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 13a53fb379e4 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 1f2c35e6459f | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | d51dac0db647 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | c719d01ea054 | screen_failed | S2 -97 % S4 -176 % S6 -223 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 2e93aae9e7f0 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | b3905c6868e6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | c84637a8b7cb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 9831f0e16ed2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 7b2db12809a7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 6d353aa1ff2c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | c10578293d15 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 618dd9458ea2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 6768927f4976 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 25af115f3e85 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 3d09d0e43628 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 1c254882090f | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | e1d276b404b1 | evaluated | S2 178 % S4 279 % S6 323 % | c0001 | 0/6 | 7.88 | underpower / ripple |
| 13 | 1 | ga-037 | new_topology | 3a56cb39f24f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | ef8a0acb5284 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | d46299fd2238 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | d3d3a07fdae2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 6995d1a2d694 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 721d1ec352b2 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | b0ab0053f14b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | bdaae2ca8eb2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 91930f67b2ab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 55ce56847f90 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | f9b4bbf18118 | screen_failed | S2 -1 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | b845dc62c9f8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | f058dc0676ff | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 5890d32d43ae | evaluated | S2 178 % S4 279 % S6 323 % | c0042 | 0/6 | 7.88 | underpower / ripple |
| 17 | 3 | ga-051 | new_topology | 4fbffd4eb04e | evaluated | S2 177 % S4 275 % S6 293 % | c0043 | 0/6 | 7.87 | underpower / ripple |
| 18 | 1 | ga-052 | new_topology | b693eb2f3198 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | a638fc2c3170 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 322df9170457 | evaluated | S2 178 % S4 280 % S6 323 % | c0052 | 0/6 | 7.88 | underpower / ripple |
| 19 | 1 | ga-055 | new_topology | d1f0cf34df08 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 9cebe500f0d1 | evaluated | S2 178 % S4 279 % S6 322 % | c0061 | 0/6 | 7.88 | underpower / ripple |
| 19 | 3 | ga-057 | new_topology | dde8a0e49140 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | a272392ec204 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | c71463d57859 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 8db4d8376441 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 0412c660094f | screen_failed | S2 -1 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | b2ba31584c1b | screen_failed | S2 -4 % S4 -18 % S6 -9 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | fa45b08c8832 | evaluated | S2 189 % S4 329 % S6 334 % | c0078 | 0/6 | 7.97 | underpower / ripple |
| 22 | 1 | ga-064 | new_topology | f4336d4d7f7c | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | ba737271695d | screen_failed | S2 -2 % S4 -9 % S6 -60 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 329ec8eb0226 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | d3daa4150a2e | evaluated | S2 178 % S4 279 % S6 323 % | c0095 | 0/6 | 7.88 | underpower / ripple |
| 23 | 2 | ga-068 | new_topology | 1f33203d2197 | screen_failed | S2 -5 % S4 -22 % S6 -38 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | fc244c1267c5 | screen_failed | S2 -4 % S4 -18 % S6 -11 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | da724639c5ca | evaluated | S2 166 % S4 221 % S6 290 % | c0104 | 0/6 | 7.24 | underpower / ripple |
| 24 | 2 | ga-071 | new_topology | 6bdbf6555a5b | evaluated | S2 165 % S4 216 % S6 285 % | c0105 | 0/6 | 7.24 | underpower / ripple |
| 24 | 3 | ga-072 | new_topology | 06666c7cc018 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 791b8ebc88ab | evaluated | S2 177 % S4 275 % S6 293 % | c0114 | 0/6 | 2.71 | underpower / overvoltage / ripple |
| 25 | 2 | ga-074 | new_topology | 8724e57a2bad | evaluated | S2 165 % S4 216 % S6 285 % | c0115 | 0/6 | 7.24 | underpower / ripple |
| 25 | 3 | ga-075 | new_topology | 62b52dbe61fd | evaluated | S2 181 % S4 292 % S6 329 % | c0116 | 0/6 | 2.81 | underpower / overvoltage / ripple |
| 26 | 1 | ga-076 | new_topology | 93100047d34a | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 3c05c3dafeff | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 1cecad9673e6 | evaluated | S2 191 % S4 340 % S6 340 % | c0125 | 0/6 | 7.99 | underpower / ripple |
| 27 | 1 | ga-079 | new_topology | 2712f61a348b | evaluated | S2 178 % S4 279 % S6 322 % | c0134 | 0/6 | 7.88 | underpower / ripple |
| 27 | 2 | ga-080 | new_topology | 7f69a6291ffb | evaluated | S2 178 % S4 279 % S6 321 % | c0135 | 0/6 | 7.88 | underpower / ripple |
| 27 | 3 | ga-081 | new_topology | 08b55103808d | screen_failed | S2 -2 % S4 -9 % S6 -32 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 76582db87153 | evaluated | S2 171 % S4 246 % S6 309 % | c0144 | 0/6 | 7.53 | underpower / ripple |
| 28 | 2 | ga-083 | new_topology | 048fe8772069 | evaluated | S2 189 % S4 329 % S6 334 % | c0145 | 0/6 | 7.97 | underpower / ripple |
| 28 | 3 | ga-084 | new_topology | b02cd1f1249c | evaluated | S2 181 % S4 294 % S6 331 % | c0146 | 0/6 | 2.73 | underpower / overvoltage / ripple |
| 29 | 1 | ga-085 | new_topology | 32f07e166405 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 5844e57a37cc | evaluated | S2 181 % S4 294 % S6 330 % | c0155 | 0/6 | 2.73 | underpower / overvoltage / ripple |
| 29 | 3 | ga-087 | new_topology | be8e69c99860 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 78d88e786d54 | screen_failed | S2 1 % S4 25 % S6 1 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 61ccdb78fedf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | c5a707f22880 | evaluated | S2 180 % S4 287 % S6 327 % | c0164 | 0/6 | 2.73 | underpower / overvoltage / ripple |
| 31 | 1 | ga-091 | new_topology | f455fb666919 | evaluated | S2 191 % S4 340 % S6 340 % | c0173 | 0/6 | 2.39 | overvoltage / ripple |
| 31 | 2 | ga-092 | new_topology | c1ea02e5453e | screen_failed | S2 15 % S4 185 % S6 55 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | b5ac960c4137 | evaluated | S2 181 % S4 292 % S6 329 % | c0174 | 0/6 | 7.88 | underpower / ripple |
| 32 | 1 | ga-094 | new_topology | 589d4c709a2c | screen_failed | S2 -1 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | f7159e85833b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | ba1d70b90960 | evaluated | S2 178 % S4 279 % S6 323 % | c0183 | 0/6 | 7.88 | underpower / ripple |
| 33 | 1 | ga-097 | new_topology | a92540e2d32a | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 0f4fab17401d | evaluated | S2 178 % S4 279 % S6 321 % | c0192 | 0/6 | 2.72 | underpower / overvoltage / ripple |
| 33 | 3 | ga-099 | new_topology | 967e699872e6 | evaluated | S2 173 % S4 278 % S6 313 % | c0193 | 0/6 | 7.63 | underpower / ripple |
| 34 | 1 | ga-100 | new_topology | 459a0f018f56 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 3d6bf97f9a20 | evaluated | S2 178 % S4 279 % S6 323 % | c0202 | 0/6 | 7.88 | underpower / ripple |
| 34 | 3 | ga-102 | new_topology | cdbec4f2310e | evaluated | S2 191 % S4 340 % S6 340 % | c0203 | 0/6 | 1.84 | overvoltage / ripple |
| 35 | 1 | ga-103 | new_topology | 4e3fa5b3ce28 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | bd586d4a927b | screen_failed | S2 -444267 % S4 -2079576 % S6 -945248 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 89eb6be0d2dd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | beab5522e3b7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 44756d29a41a | evaluated | S2 170 % S4 242 % S6 307 % | c0220 | 0/6 | 7.52 | underpower / ripple |
| 36 | 3 | ga-108 | new_topology | 56eb64c91e81 | evaluated | S2 54 % S4 142 % S6 219 % | c0221 | 0/6 | 5.37 | underpower / ripple |
| 37 | 1 | ga-109 | new_topology | 33a8cef99873 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 998781295d7e | evaluated | S2 178 % S4 279 % S6 323 % | c0230 | 0/6 | 7.88 | underpower / ripple |
| 37 | 3 | ga-111 | new_topology | 44fd2426d778 | evaluated | S2 165 % S4 216 % S6 285 % | c0231 | 0/6 | 7.24 | underpower / ripple |
| 38 | 1 | ga-112 | new_topology | 2eb1973bc8d1 | evaluated | S2 180 % S4 287 % S6 327 % | c0240 | 0/6 | 7.88 | underpower / ripple |
| 38 | 2 | ga-113 | new_topology | c1fdaca518fc | screen_failed | S2 -3 % S4 -12 % S6 -5 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | af7304969046 | evaluated | S2 178 % S4 279 % S6 323 % | c0241 | 0/6 | 2.80 | underpower / overvoltage / ripple |
| 39 | 1 | ga-115 | new_topology | bc4231cfe311 | evaluated | S2 189 % S4 329 % S6 334 % | c0250 | 0/6 | 7.97 | underpower / ripple |
| 39 | 2 | ga-116 | new_topology | fdc233a310ee | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | db152c363a84 | evaluated | S2 178 % S4 279 % S6 323 % | c0251 | 0/6 | 7.88 | underpower / ripple |
| 40 | 1 | ga-118 | new_topology | da74e3447b51 | evaluated | S2 190 % S4 332 % S6 322 % | c0260 | 0/6 | 7.97 | underpower / ripple |
| 40 | 2 | ga-119 | new_topology | ea0ffb7c7855 | evaluated | S2 178 % S4 279 % S6 323 % | c0261 | 0/6 | 7.88 | underpower / ripple |
| 40 | 3 | ga-120 | new_topology | 941bb492792a | evaluated | S2 178 % S4 279 % S6 323 % | c0262 | 0/6 | 7.86 | underpower / ripple |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-036 | 48 | 7.88 | 7.88 | c0002 | 0/6 |
| c0052 | ga-054 | 24 | 7.88 | 7.88 | c0062 | 0/6 |
| c0078 | ga-063 | 48 | 7.97 | 7.97 | c0079 | 0/6 |
| c0125 | ga-078 | 48 | 7.99 | 7.99 | c0126 | 0/6 |
| c0145 | ga-083 | 48 | 7.97 | 7.97 | c0223 | 0/6 |
| c0250 | ga-115 | 16 | 7.97 | 7.97 | c0265 | 0/6 |

271 designs evaluated on the search conditions, 38 distinct structures (excluding the reference).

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
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 12 % |
| S2 | 19 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 6 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.0338 | <= 0.02 | -0.69 |
| search | S2 | startup | 0.474 | <= 0.4 | -0.18 |
| search | S2 | settled | 0.0236 | <= 0.02 | -0.18 |
| search | S3 | vout_max | 6.3 | <= 3.6 | -0.75 |
| search | S3 | ripple | 0.0714 | <= 0.05 | -0.43 |
| search | S3 | settled | 0.0901 | <= 0.02 | -3.50 |
| search | S4 | vout_min | 1.92 | >= 2.5 | -0.23 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0261 | <= 0.02 | -0.31 |
| search | S5 | ripple | 0.0585 | <= 0.05 | -0.17 |
| search | S5 | startup | 0.499 | <= 0.4 | -0.25 |
| search | S5 | settled | 0.0617 | <= 0.02 | -2.08 |
| search | S6 | vout_min | 2.41 | >= 2.5 | -0.03 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 2.4 | >= 2.5 | -0.04 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.031 | <= 0.02 | -0.55 |
| heldout | H2 | settled | 0.0351 | <= 0.02 | -0.76 |
| heldout | H3 | vout_max | 7.28 | <= 3.6 | -1.02 |
| heldout | H3 | ripple | 0.0821 | <= 0.05 | -0.64 |
| heldout | H3 | settled | 0.107 | <= 0.02 | -4.34 |
| heldout | H4 | vout_min | 2.29 | >= 2.5 | -0.08 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0242 | <= 0.02 | -0.21 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3192 s |
| model calls | 41 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3206 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22010 s |
| simulation wall time | 3189 s |
| screening simulations | 1416 |
| screening wall time | 1196 s |
| value sizing wall time | 1497 s |
| designs proposed / invalid / duplicate | 120 / 0 / 0 |
| structures / passed the screen | 120 / 38 |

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
