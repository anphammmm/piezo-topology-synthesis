# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/random/seed10`. Stop reason: **sim_budget**. Selected design: **c0087** (random-034).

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
| 1 | 1 | random-001 | new_topology | 526a96f97e82 | screen_failed | S2 -4586 % S4 -30223 % S6 -10392 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | a8ea649415ba | screen_failed | S2 -88062 % S4 -587080 % S6 -208307 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 0f96626eab80 | screen_failed | S2 -28507 % S4 -190074 % S6 -68661 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | b4c941d14ef0 | screen_failed | S2 -163 % S4 -1089 % S6 -359 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 78924b7e5f57 | screen_failed | S2 -207 % S4 -1381 % S6 -468 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | a93d2e70cbcf | evaluated | S2 72 % S4 158 % S6 143 % | c0001 | 0/6 | 3.68 | underpower / overvoltage / ripple |
| 3 | 1 | random-007 | new_topology | 70b8bb7da8b9 | screen_failed | S2 -140775 % S4 -938501 % S6 -309705 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 5cf0f9c0290c | screen_failed | S2 -1 % S4 -9 % S6 -16 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e34acff509fa | screen_failed | S2 -11 % S4 -74 % S6 -25 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | b83984dceef8 | screen_failed | S2 -9321 % S4 -62138 % S6 -34696 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 5630656b8c77 | screen_failed | S2 -193 % S4 -1281 % S6 -425 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | af881071232c | screen_failed | S2 -27 % S4 -179 % S6 -61 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 113f4c25bc24 | screen_failed | S2 -4 % S4 -24 % S6 -9 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 8c917c1a12e4 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 3b0ffa0f1bf9 | screen_failed | S2 -1193 % S4 -7943 % S6 -2718 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 88d74d96f0ce | screen_failed | S2 -12305 % S4 -82031 % S6 -36442 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 010c27263b19 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 08c372841201 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 6da74b1968b8 | screen_failed | S2 -69904 % S4 -466028 % S6 -159189 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | dfca5dcdb064 | screen_failed | S2 -141302 % S4 -942011 % S6 -310864 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | b83c5203804a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 7d57218a4d31 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 708ba1e728a5 | screen_failed | S2 -25186 % S4 -167905 % S6 -69067 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | c6b05d252c65 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | b1e23e5978bf | screen_failed | S2 -88416 % S4 -589438 % S6 -203759 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | b31ee5a9ab94 | screen_failed | S2 -131263 % S4 -875084 % S6 -288778 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 08fd89924a09 | screen_failed | S2 -90 % S4 -603 % S6 -199 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 2e1fc71a0b2d | screen_failed | S2 -6 % S4 -34 % S6 -12 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 272299303a96 | screen_failed | S2 -9 % S4 -62 % S6 -21 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 679d5544df65 | screen_failed | S2 -80272 % S4 -535144 % S6 -176598 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 6b239a287320 | screen_failed | S2 -5448 % S4 -36334 % S6 -12047 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | d4ae64d9e03e | screen_failed | S2 -22903 % S4 -152684 % S6 -65395 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | aef27037788d | screen_failed | S2 -211 % S4 -1407 % S6 -464 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 8b411a6319c5 | evaluated | S2 69 % S4 148 % S6 137 % | c0050 | 0/6 | -10.52 | underpower / overvoltage / slow_start / not_settled / ripple |
| 12 | 2 | random-035 | new_topology | cb77748e8a0e | screen_failed | S2 -48065 % S4 -320455 % S6 -118511 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 5f9dfc452434 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 3759102d7286 | screen_failed | S2 -61613 % S4 -410756 % S6 -140360 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 1aa80a22b171 | screen_failed | S2 -234 % S4 -1490 % S6 -678 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 81c8ad795116 | screen_failed | S2 -69608 % S4 -464056 % S6 -158513 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 7a31612e6080 | screen_failed | S2 -212 % S4 -1064 % S6 -462 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | c98ee39743d7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 23406c40a888 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 08fca9db5072 | screen_failed | S2 -143857 % S4 -959050 % S6 -316486 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 8402ad3db3f4 | screen_failed | S2 -1555 % S4 -10370 % S6 -3422 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | ecbdf0311924 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | c7f696483d60 | screen_failed | S2 -15 % S4 -103 % S6 -34 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 776b6b498d05 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 59b6dede0d53 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | b59ed7fe63ea | screen_failed | S2 -98684 % S4 -657893 % S6 -217104 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 7c2a93a5bfd7 | screen_failed | S2 -144077 % S4 -960511 % S6 -316969 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 6310dc5e7625 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 343766d4b549 | screen_failed | S2 -117585 % S4 -783899 % S6 -266397 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | e932c43f2cea | screen_failed | S2 -194 % S4 -1291 % S6 -426 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 1d607eedd176 | screen_failed | S2 -5 % S4 -33 % S6 -37 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 4f67aa3e4e94 | screen_failed | S2 -80 % S4 -532 % S6 -178 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | a18419d8950f | screen_failed | S2 -126 % S4 -843 % S6 -301 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 2f5fa4f5e465 | screen_failed | S2 -23 % S4 -155 % S6 -54 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | c0e0addb27c1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | c5fe07dee0df | screen_failed | S2 0 % S4 -0 % S6 -4 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | c8bbde5b6896 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | a33b50815504 | screen_failed | S2 -99167 % S4 -661113 % S6 -224724 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 700c2f27f230 | screen_failed | S2 -41528 % S4 -276856 % S6 -94708 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 43c7634c893c | screen_failed | S2 -87051 % S4 -580338 % S6 -206050 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 47777e05eaf7 | screen_failed | S2 -136551 % S4 -910337 % S6 -300411 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 247e1debccfe | screen_failed | S2 -8112 % S4 -54077 % S6 -17846 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 5593e98b8efb | screen_failed | S2 -135548 % S4 -903654 % S6 -298206 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | a28aa40b4698 | screen_failed | S2 -85030 % S4 -566866 % S6 -195978 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 399b4ea620d5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | f562bfcd1795 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | d682a6677bbc | screen_failed | S2 -1 % S4 -4 % S6 -14 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | aec182384c28 | screen_failed | S2 -147340 % S4 -982269 % S6 -324149 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | ae3ebf8b7b1c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 5b672b41481c | screen_failed | S2 -148212 % S4 -988083 % S6 -326067 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 6d5ec238fb83 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 7b54581c20e8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 4ee41216d4da | screen_failed | S2 -13 % S4 -87 % S6 -29 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | eb86e0ca2b26 | screen_failed | S2 -127 % S4 -847 % S6 -324 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | b6ecb97af9ca | evaluated | S2 57 % S4 113 % S6 117 % | c0099 | 0/6 | 7.54 | underpower / overvoltage / ripple |
| 27 | 1 | random-079 | new_topology | b82b77643ddc | screen_failed | S2 -108132 % S4 -720879 % S6 -237891 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 60528e1e7754 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | fe8e61254312 | evaluated | S2 81 % S4 204 % S6 155 % | c0108 | 0/6 | 1.85 | underpower / overvoltage / ripple |
| 28 | 1 | random-082 | new_topology | d23fcb6a52d9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | aeed27f29632 | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 80a87c9d82e9 | screen_failed | S2 -27133 % S4 -180885 % S6 -78080 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | a44284777c17 | screen_failed | S2 -0 % S4 -2 % S6 -9 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 5ada9a3adf1a | screen_failed | S2 -1109 % S4 -7382 % S6 -2550 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 036c5d84ccbd | screen_failed | S2 -146588 % S4 -977254 % S6 -322494 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | f4b0157280e2 | screen_failed |  | - | - | - | sim_failed |
| 30 | 2 | random-089 | new_topology | 3562eb3936c1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 981f40b208d9 | screen_failed | S2 -37 % S4 -248 % S6 -95 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | cb8d3736534b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 0b3368b6622d | screen_failed | S2 -15 % S4 -99 % S6 -33 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 008d8ebca2fa | screen_failed | S2 -1973 % S4 -13156 % S6 -4342 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 1cda010da6ff | screen_failed | S2 -120114 % S4 -800760 % S6 -271171 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 10e1130694a4 | screen_failed | S2 -2365 % S4 -15768 % S6 -5203 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f996d54d46c8 | screen_failed | S2 -92545 % S4 -616960 % S6 -219129 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 7e6959a02a74 | screen_failed | S2 -7668 % S4 -51117 % S6 -16869 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 76808accb150 | screen_failed | S2 -24 % S4 -163 % S6 -54 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 68474621ce45 | screen_failed | S6 -48586216 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | ef4de63bccea | screen_failed | S2 -43 % S4 -288 % S6 -109 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 758c543f6622 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 1810d1f548a3 | screen_failed | S2 -14 % S4 -90 % S6 -43 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | e0328271ef9d | screen_failed | S2 -124759 % S4 -831730 % S6 -274473 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | b4d15572b260 | screen_failed | S2 -91570 % S4 -610466 % S6 -206909 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | b6b4753607e2 | screen_failed | S2 -24 % S4 -160 % S6 -53 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | e1404871194d | screen_failed | S2 -143717 % S4 -958111 % S6 -316177 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 317f2e0c1162 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | ba6a539889e6 | screen_failed | S2 -137236 % S4 -914910 % S6 -301920 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 07cf46784b8f | screen_failed | S2 -48076 % S4 -320506 % S6 -118538 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | dd562b9e2286 | screen_failed |  | - | - | - | sim_failed |
| 37 | 3 | random-111 | new_topology | d756dd895488 | screen_failed | S2 -694 % S4 -4629 % S6 -1528 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 194b0781bbf7 | screen_failed | S2 -120740 % S4 -804931 % S6 -265630 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 8db95b7de83e | screen_failed | S2 -48070 % S4 -320466 % S6 -118526 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 2af9af1103a4 | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 486c5380f8fb | screen_failed | S2 -8 % S4 -34 % S6 -41 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 7f281f5a1d0f | screen_failed | S2 -4 % S4 -26 % S6 -8 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 158280d478ec | screen_failed | S2 -59 % S4 -382 % S6 -136 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | a608d02d354e | screen_failed | S2 -40313 % S4 -268755 % S6 -106696 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 61ce5e53c243 | screen_failed | S2 -3313 % S4 -22086 % S6 -7376 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 7015b584fab8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 878d8c75e6dd | screen_failed | S2 -122 % S4 -809 % S6 -269 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 60a2e555e559 | screen_failed | S2 -145626 % S4 -970842 % S6 -320378 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 46433f92812a | screen_failed | S2 -135624 % S4 -904159 % S6 -298373 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | b8a60b82c70a | screen_failed | S2 -27 % S4 -179 % S6 -59 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 6d8889cc74b8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 4565f5d27a11 | screen_failed | S2 -48 % S4 -321 % S6 -120 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 28c82d7c05ff | screen_failed | S2 -109565 % S4 -730433 % S6 -241043 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 0afe5569846d | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 45fd5f0d9ebb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 8168ee48a436 | screen_failed | S2 -117702 % S4 -784678 % S6 -266662 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 1ac7e917f43a | screen_failed | S2 -140143 % S4 -934289 % S6 -308315 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | ed8c6b79e35e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 534b57fac3bc | screen_failed | S2 -146713 % S4 -978085 % S6 -322769 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | e6dd1c3d7d60 | screen_failed | S2 -148100 % S4 -987330 % S6 -325819 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 576ebb97d963 | screen_failed | S2 -144821 % S4 -965474 % S6 -318606 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 03909715a369 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 07e770aff914 | screen_failed | S2 -144397 % S4 -962649 % S6 -317674 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 16ea0c2f3ff0 | screen_failed | S2 -80968 % S4 -539784 % S6 -186637 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 6411f4f2dc1a | screen_failed | S2 -132810 % S4 -885382 % S6 -292183 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 380b42b99eb8 | screen_failed | S2 -146335 % S4 -975567 % S6 -321937 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 267b47d153ed | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 5a34c32938bd | screen_failed | S2 -9 % S4 -60 % S6 -33 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 4a2d174603bf | screen_failed | S2 -5859 % S4 -39060 % S6 -12915 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | f44b96a252ad | screen_failed | S2 -119858 % S4 -799121 % S6 -263696 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | e0eb619c3cbe | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 42ac0fab2e93 | screen_failed | S2 -98685 % S4 -657897 % S6 -217115 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | f1325031dfd5 | screen_failed | S2 -5 % S4 -35 % S6 -13 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 55c52b37e9d9 | screen_failed | S2 -25365 % S4 -169103 % S6 -69443 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 704d79fd5020 | screen_failed | S2 -147541 % S4 -983606 % S6 -324590 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | e022c0f65d97 | screen_failed | S2 -361 % S4 -2403 % S6 -819 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | bb756640434d | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 366230664b65 | screen_failed | S2 -78917 % S4 -526112 % S6 -178527 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-006 | 48 | 3.68 | 7.82 | c0037 | 0/6 |
| c0050 | random-034 | 48 | -10.52 | 15.28 | c0087 | 0/6 |
| c0099 | random-078 | 48 | 7.54 | 9.35 | c0137 | 0/6 |
| c0108 | random-081 | 48 | 1.85 | 8.71 | c0169 | 0/6 |

197 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0087**: random-034 (origin size, topology 8b411a6319c5)

```
C1 C n3 0 1e-06
C2 C n2 pzn 1.12e-05
L1 L n1 n2 0.0017
S1 S 0 n3 ctrl=G1
L2 L n1 pzn 0.000128
S2 S pzp pzn ctrl=G1
C3 C out n1 3.58e-05
D1 D 0 pzp DSI
D2 D 0 n3 DSCH
C4 C n2 0 7.91e-08
C5 C pzn out 7.19e-07
L3 L out n1 0.00154
G1 SYNC ton=1.85e-05s phase=0.0343 edges=pos
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.45 | 2.79 | 703 | 0.0188 | 18.4 | 36.1 | ok | ok | **FAIL** | ok | ok |
| S2 | 1.47 | 1.87 | 829 | 0.0391 | 14.8 | 41.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 9.92 | 10.2 | 534 | 0.00842 | 44.7 | 60.1 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.24 | 2.36 | 266 | 0.0485 | 5.01 | 8.95 | ok | ok | **FAIL** | ok | ok |
| S5 | 2.61 | 2.93 | 679 | 0.0235 | 14.6 | 28.2 | ok | ok | **FAIL** | ok | ok |
| S6 | 2.25 | 2.56 | 653 | 0.0193 | 15.5 | 28.5 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.99 | 2.19 | 432 | 0.0389 | 8.44 | 16.1 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.33 | 2.71 | 793 | 0.0155 | 25 | 55.9 | ok | ok | **FAIL** | ok | ok |
| H3 | 13.7 | 13.8 | 217 | 0.00807 | 18.7 | 32.2 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.84 | 2.23 | 812 | 0.0283 | 17.2 | 40.4 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0087: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.703 | <= 0.02 | -34.13 |
| search | S2 | vout_min | 1.47 | >= 1.8 | -0.19 |
| search | S2 | ripple | 0.829 | <= 0.02 | -40.45 |
| search | S3 | vout_max | 10.2 | <= 3.6 | -1.82 |
| search | S3 | ripple | 0.534 | <= 0.02 | -25.68 |
| search | S4 | ripple | 0.266 | <= 0.02 | -12.30 |
| search | S5 | ripple | 0.679 | <= 0.02 | -32.96 |
| search | S6 | ripple | 0.653 | <= 0.02 | -31.64 |
| heldout | H1 | ripple | 0.432 | <= 0.02 | -20.60 |
| heldout | H2 | ripple | 0.793 | <= 0.02 | -38.67 |
| heldout | H3 | vout_max | 13.8 | <= 3.6 | -2.83 |
| heldout | H3 | ripple | 0.217 | <= 0.02 | -9.87 |
| heldout | H4 | ripple | 0.812 | <= 0.02 | -39.61 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3560 s |
| model calls | 51 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22245 s |
| simulation wall time | 3558 s |
| screening simulations | 1827 |
| screening wall time | 1510 s |
| value sizing wall time | 1826 s |
| designs proposed / invalid / duplicate | 152 / 0 / 0 |
| structures / passed the screen | 152 / 4 |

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
