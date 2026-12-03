# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/ga/seed10`. Stop reason: **time_budget**. Selected design: **c0103** (ga-056).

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
| 1 | 1 | ga-001 | new_topology | 526a96f97e82 | screen_failed | S2 -4586 % S4 -30223 % S6 -10392 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | a8ea649415ba | screen_failed | S2 -88062 % S4 -587080 % S6 -208307 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 0f96626eab80 | screen_failed | S2 -28507 % S4 -190074 % S6 -68661 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | b4c941d14ef0 | screen_failed | S2 -163 % S4 -1089 % S6 -359 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 78924b7e5f57 | screen_failed | S2 -207 % S4 -1381 % S6 -468 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | a93d2e70cbcf | evaluated | S2 72 % S4 158 % S6 143 % | c0001 | 0/6 | 3.68 | underpower / overvoltage / ripple |
| 3 | 1 | ga-007 | new_topology | 70b8bb7da8b9 | screen_failed | S2 -140775 % S4 -938501 % S6 -309705 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 5cf0f9c0290c | screen_failed | S2 -1 % S4 -9 % S6 -16 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e34acff509fa | screen_failed | S2 -11 % S4 -74 % S6 -25 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | b83984dceef8 | screen_failed | S2 -9321 % S4 -62138 % S6 -34696 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 5630656b8c77 | screen_failed | S2 -193 % S4 -1281 % S6 -425 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | af881071232c | screen_failed | S2 -27 % S4 -179 % S6 -61 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | b705cd27878c | screen_failed | S2 -10 % S4 -63 % S6 -23 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | c7d37c7918da | screen_failed | S2 -2 % S4 -15 % S6 -16 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 0bd116f75164 | screen_failed | S2 -11 % S4 -70 % S6 -23 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | b5529ac12f62 | screen_failed | S2 -11 % S4 -63 % S6 -24 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 1a16a95347de | screen_failed | S2 -15 % S4 -71 % S6 -29 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | a3b9545bbe0e | screen_failed | S2 -9 % S4 -52 % S6 -20 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | b5445832b03c | screen_failed | S2 -60 % S4 -359 % S6 -138 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 2c1a0113075f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 219d01031f46 | screen_failed | S2 -10 % S4 -68 % S6 -23 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 75e0cc2a0328 | screen_failed | S2 -1 % S4 -8 % S6 -14 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 4a4461aabdde | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 316e74b339e6 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 974a74adbeec | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 7eaf46da8873 | screen_failed | S2 -1 % S4 -4 % S6 -15 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 5b700b4f0c19 | screen_failed | S2 -4 % S4 -19 % S6 -19 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 5e938540fb61 | screen_failed | S2 -1 % S4 -8 % S6 -14 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 757e9ad8a213 | screen_failed | S2 -58 % S4 -282 % S6 -119 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | f030404d2e26 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 2ef1787d4b00 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | e42a27e6e04c | screen_failed | S2 -5 % S4 -38 % S6 -13 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | b5a552f902d1 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | c7c2ee1ab87e | screen_failed | S2 -2 % S4 -11 % S6 -17 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | df0790e5064c | screen_failed | S2 -3 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 46266c5193f6 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 8a5fae2cc00b | screen_failed | S2 -64058 % S4 -427056 % S6 -157488 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 454aba708f39 | screen_failed | S2 -12270 % S4 -81801 % S6 -36377 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | ef368be31ce9 | screen_failed | S2 -1 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 6b3d3ece54e8 | screen_failed | S2 -5 % S4 -35 % S6 -12 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | c73a1268be69 | screen_failed | S2 -1 % S4 -8 % S6 -14 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | b621c32fb62d | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 9ee88c8ccb45 | screen_failed | S2 -3 % S4 -14 % S6 -7 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 35e3f0d6c9e2 | evaluated | S2 61 % S4 156 % S6 140 % | c0050 | 0/6 | 0.75 | underpower / overvoltage / ripple |
| 15 | 3 | ga-045 | new_topology | e2e01ddc0b53 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | f7707a3a0b61 | evaluated | S2 84 % S4 209 % S6 169 % | c0051 | 0/6 | 3.89 | underpower / overvoltage / ripple |
| 16 | 2 | ga-047 | new_topology | 5d31f40ed912 | evaluated | S2 71 % S4 156 % S6 141 % | c0052 | 0/6 | -3.44 | overvoltage / ripple / underpower |
| 16 | 3 | ga-048 | new_topology | c28eb0d43b89 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 37290754604f | evaluated | S2 70 % S4 154 % S6 127 % | c0061 | 0/6 | -7.44 | sim_failed / overvoltage / ripple / underpower |
| 17 | 2 | ga-050 | new_topology | b4009a011287 | evaluated | S2 77 % S4 180 % S6 154 % | c0062 | 0/6 | -0.49 | overvoltage / ripple / underpower |
| 17 | 3 | ga-051 | new_topology | 4a74f4de9e68 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 09b1f80b1e1e | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 63d7445cd18e | screen_failed |  | - | - | - | sim_failed |
| 18 | 3 | ga-054 | new_topology | 8c5c883a6379 | evaluated | S2 66 % S4 121 % S6 127 % | c0071 | 0/6 | 3.73 | underpower / overvoltage / ripple |
| 19 | 1 | ga-055 | new_topology | e0b1f0075f6a | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | b57955d4be45 | evaluated | S2 70 % S4 124 % S6 137 % | c0080 | 0/6 | 14.91 | underpower / overvoltage / ripple |
| 19 | 3 | ga-057 | new_topology | 6256880b4f63 | screen_failed |  | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | fcd174999d71 | evaluated | S2 72 % S4 156 % S6 142 % | c0089 | 0/6 | 4.24 | underpower / overvoltage / ripple |
| 20 | 2 | ga-059 | new_topology | 6f2bd3ab9b1e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 072e6f17192b | screen_failed | S2 -69884 % S4 -465895 % S6 -159143 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 6c9cf6342e80 | evaluated | S2 60 % S4 71 % S6 114 % | c0098 | 0/6 | 7.21 | underpower / overvoltage / ripple |
| 21 | 2 | ga-062 | new_topology | b84133e03d6b | screen_failed | S2 36 % S4 72 % S6 64 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | d5bb21ce3c7a | screen_failed | S2 -22 % S4 -126 % S6 -48 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 5825579f2b8c | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 280025b6f715 | evaluated | S2 72 % S4 151 % S6 142 % | c0107 | 0/6 | 0.84 | underpower / overvoltage / ripple |
| 22 | 3 | ga-066 | new_topology | 0a7f6f625085 | screen_failed | S2 59 % S4 48 % S6 111 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | b67e3c9621bc | evaluated | S2 75 % S4 171 % S6 149 % | c0116 | 0/6 | 3.54 | underpower / overvoltage / ripple |
| 23 | 2 | ga-068 | new_topology | 0f1aa8e50414 | evaluated | S2 81 % S4 199 % S6 164 % | c0117 | 0/6 | 6.91 | underpower / overvoltage / ripple |
| 23 | 3 | ga-069 | new_topology | 67902d5cdc6b | screen_failed | S2 60 % S4 50 % S6 112 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 53a02c2f1b78 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | ba172453239c | screen_failed | S2 -4 % S4 -26 % S6 -9 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 82810057a771 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 651d0a81536d | screen_failed |  | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 80154fca615c | screen_failed | S2 -2 % S4 -32 % S6 -10 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | d49c54bd6fcc | evaluated | S2 84 % S4 211 % S6 170 % | c0134 | 0/6 | 6.90 | underpower / overvoltage / ripple |
| 26 | 1 | ga-076 | new_topology | 487aac8059ca | screen_failed | S2 -5 % S4 -29 % S6 -11 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 99a29600de22 | evaluated | S2 69 % S4 118 % S6 133 % | c0143 | 0/6 | 5.19 | underpower / overvoltage / ripple |
| 26 | 3 | ga-078 | new_topology | 2120fc415420 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 60b87e6357fe | screen_failed |  | - | - | - | sim_failed |
| 27 | 2 | ga-080 | new_topology | adfd2fa40b80 | screen_failed | S2 -4 % S4 -26 % S6 -9 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 7830090c05a4 | screen_failed | S2 -4 % S4 -27 % S6 -10 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 26ed03bf2078 | evaluated | S2 72 % S4 130 % S6 141 % | c0160 | 0/6 | 6.54 | underpower / overvoltage / ripple |
| 28 | 2 | ga-083 | new_topology | caeaa6fc4899 | evaluated | S2 64 % S4 78 % S6 121 % | c0161 | 0/6 | 7.57 | underpower / overvoltage / ripple |
| 28 | 3 | ga-084 | new_topology | 600e2346ee6d | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 1e35c38a0bd6 | evaluated | S2 69 % S4 139 % S6 136 % | c0170 | 0/6 | 4.74 | underpower / overvoltage / ripple |
| 29 | 2 | ga-086 | new_topology | 72c343c57948 | evaluated | S2 78 % S4 207 % S6 155 % | c0171 | 0/6 | 3.73 | underpower / overvoltage / ripple |
| 29 | 3 | ga-087 | new_topology | 6ca9f9ce6f3d | evaluated | S2 70 % S4 124 % S6 137 % | c0172 | 0/6 | 14.80 | underpower / overvoltage / ripple |
| 30 | 1 | ga-088 | new_topology | 8ec4216d92b1 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 4576ca29601e | evaluated | S2 71 % S4 126 % S6 138 % | c0181 | 0/6 | 6.63 | underpower / overvoltage / ripple |
| 30 | 3 | ga-090 | new_topology | be11507dc80c | evaluated | S2 82 % S4 199 % S6 166 % | c0182 | 0/6 | 4.63 | underpower / overvoltage / ripple |
| 31 | 1 | ga-091 | new_topology | da3b1ae4128e | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 5589dd469837 | evaluated | S2 69 % S4 137 % S6 139 % | c0191 | 0/6 | 6.70 | underpower / overvoltage / ripple |
| 31 | 3 | ga-093 | new_topology | b6ceb144b8dd | screen_failed | S2 -4 % S4 -24 % S6 -8 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-006 | 48 | 3.68 | 7.82 | c0037 | 0/6 |
| c0051 | ga-046 | 48 | 3.89 | 7.84 | c0157 | 0/6 |
| c0080 | ga-056 | 48 | 14.91 | 15.95 | c0103 | 0/6 |
| c0161 | ga-083 | 8 | 7.57 | 9.74 | c0169 | 0/6 |
| c0172 | ga-087 | 24 | 14.80 | 14.96 | c0195 | 0/6 |

200 designs evaluated on the search conditions, 23 distinct structures (excluding the reference).

## Selected design

**c0103**: ga-056 (origin size, topology b57955d4be45)

```
D1 D 0 out DSI
C1 C n1 pzn 6.8e-08
S1 S out n2 ctrl=G1
D2 D n1 out DZ33
D3 D pzn n1 DZ33
S2 S out n2 ctrl=G1
L1 L n1 pzn 5e-05
S3 S out n1 ctrl=G1
D4 D pzp pzn DSI
D5 D 0 pzp DZ33
C2 C pzn 0 1.69e-07
G1 SYNC ton=0.00062s phase=-0.25 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.06 | 2.57 | 699 | 0.0475 | 12.9 | 25.5 | ok | ok | **FAIL** | ok | ok |
| S2 | 1.23 | 1.8 | 789 | 0.128 | 10.3 | 25.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 2.94 | 3.52 | 1.16e+03 | 0.0175 | 4.01 | 81.3 | ok | ok | **FAIL** | ok | ok |
| S4 | 1.55 | 2.04 | 575 | 0.128 | 2.43 | 6.56 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 2.19 | 2.67 | 650 | 0.0594 | 10.3 | 20.2 | ok | ok | **FAIL** | ok | ok |
| S6 | 1.86 | 2.3 | 602 | 0.0575 | 10.6 | 20.8 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.49 | 1.96 | 589 | 0.108 | 4.73 | 11.5 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 2.03 | 2.6 | 797 | 0.0318 | 18.9 | 36.6 | ok | ok | **FAIL** | ok | ok |
| H3 | 2.95 | 3.65 | 1.45e+03 | 0.0175 | 0.902 | 104 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.6 | 2.07 | 681 | 0.0578 | 12.9 | 26 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0103: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.699 | <= 0.02 | -33.94 |
| search | S2 | vout_min | 1.23 | >= 1.8 | -0.31 |
| search | S2 | ripple | 0.789 | <= 0.02 | -38.45 |
| search | S3 | ripple | 1.16 | <= 0.02 | -57.24 |
| search | S4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| search | S4 | ripple | 0.575 | <= 0.02 | -27.77 |
| search | S5 | ripple | 0.65 | <= 0.02 | -31.49 |
| search | S6 | ripple | 0.602 | <= 0.02 | -29.10 |
| heldout | H1 | vout_min | 1.49 | >= 1.8 | -0.17 |
| heldout | H1 | ripple | 0.589 | <= 0.02 | -28.44 |
| heldout | H2 | ripple | 0.797 | <= 0.02 | -38.86 |
| heldout | H3 | vout_max | 3.65 | <= 3.6 | -0.01 |
| heldout | H3 | ripple | 1.45 | <= 0.02 | -71.75 |
| heldout | H4 | vout_min | 1.6 | >= 1.8 | -0.11 |
| heldout | H4 | ripple | 0.681 | <= 0.02 | -33.03 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3886 s |
| model calls | 32 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2487 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22988 s |
| simulation wall time | 3884 s |
| screening simulations | 1119 |
| screening wall time | 1482 s |
| value sizing wall time | 1709 s |
| designs proposed / invalid / duplicate | 93 / 0 / 0 |
| structures / passed the screen | 93 / 23 |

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
