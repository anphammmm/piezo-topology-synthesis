# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/random/seed10`. Stop reason: **time_budget**. Selected design: **c0097** (random-034).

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
| 1 | 1 | random-001 | new_topology | 526a96f97e82 | screen_failed | S2 -10403 % S4 -15330 % S6 -6409 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | a8ea649415ba | screen_failed | S2 -399215 % S4 -587080 % S6 -133001 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 0f96626eab80 | screen_failed | S2 -73907 % S4 -108687 % S6 -44731 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | b4c941d14ef0 | screen_failed | S2 -379 % S4 -558 % S6 -218 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 78924b7e5f57 | screen_failed | S2 -925 % S4 -1360 % S6 -323 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | a93d2e70cbcf | evaluated | S2 151 % S4 173 % S6 100 % | c0001 | 0/6 | 2.68 | overvoltage / ripple / underpower |
| 3 | 1 | random-007 | new_topology | 70b8bb7da8b9 | screen_failed | S2 -638178 % S4 -938497 % S6 -187700 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 5cf0f9c0290c | screen_failed | S2 -6 % S4 -9 % S6 -49 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e34acff509fa | screen_failed | S2 -37 % S4 -55 % S6 -15 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | b83984dceef8 | screen_failed | S2 -42149 % S4 -61988 % S6 -28206 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 5630656b8c77 | screen_failed | S2 -448 % S4 -660 % S6 -257 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | af881071232c | screen_failed | S2 -122 % S4 -179 % S6 -37 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 113f4c25bc24 | screen_failed | S2 -19 % S4 -27 % S6 -6 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 8c917c1a12e4 | screen_failed | S2 -35 % S4 -52 % S6 -45 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 3b0ffa0f1bf9 | screen_failed | S2 -5401 % S4 -7942 % S6 -1690 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 88d74d96f0ce | screen_failed | S2 -55782 % S4 -82032 % S6 -26555 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 010c27263b19 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 08c372841201 | screen_failed | S2 2 % S4 1 % S6 1 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 6da74b1968b8 | screen_failed | S2 -316899 % S4 -466028 % S6 -99000 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | dfca5dcdb064 | screen_failed | S2 -640567 % S4 -942011 % S6 -188402 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | b83c5203804a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 7d57218a4d31 | screen_failed | S2 -21 % S4 -31 % S6 -55 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 708ba1e728a5 | screen_failed | S2 -114175 % S4 -167905 % S6 -48231 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | c6b05d252c65 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | b1e23e5978bf | screen_failed | S2 -400769 % S4 -589367 % S6 -127772 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | b31ee5a9ab94 | screen_failed | S2 -595057 % S4 -875084 % S6 -175017 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 08fd89924a09 | screen_failed | S2 -214 % S4 -315 % S6 -121 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 2e1fc71a0b2d | screen_failed | S2 -25 % S4 -35 % S6 -7 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 272299303a96 | screen_failed | S2 -31 % S4 -45 % S6 -14 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 679d5544df65 | screen_failed | S2 -363889 % S4 -535131 % S6 -107029 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 6b239a287320 | screen_failed | S2 -12563 % S4 -18488 % S6 -7330 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | d4ae64d9e03e | screen_failed | S2 -103423 % S4 -152094 % S6 -46657 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | aef27037788d | screen_failed | S2 -785 % S4 -1154 % S6 -323 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 8b411a6319c5 | evaluated | S2 149 % S4 175 % S6 95 % | c0050 | 0/6 | -3.35 | underpower / overvoltage / slow_start / not_settled / ripple |
| 12 | 2 | random-035 | new_topology | cb77748e8a0e | screen_failed | S2 -217909 % S4 -320443 % S6 -77738 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 5f9dfc452434 | screen_failed | S2 -2 % S4 -3 % S6 -41 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 3759102d7286 | screen_failed | S2 -279314 % S4 -410756 % S6 -87310 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 1aa80a22b171 | screen_failed | S2 -564 % S4 -836 % S6 -368 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 81c8ad795116 | screen_failed | S2 -315532 % S4 -464017 % S6 -98576 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 7a31612e6080 | screen_failed | S2 -731 % S4 -1042 % S6 -311 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | c98ee39743d7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 23406c40a888 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 08fca9db5072 | screen_failed | S2 -652154 % S4 -959050 % S6 -191810 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 8402ad3db3f4 | screen_failed | S2 -7051 % S4 -10370 % S6 -2074 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | ecbdf0311924 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | c7f696483d60 | screen_failed | S2 -49 % S4 -72 % S6 -22 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 776b6b498d05 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 59b6dede0d53 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | b59ed7fe63ea | screen_failed | S2 -447367 % S4 -657892 % S6 -131578 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 7c2a93a5bfd7 | screen_failed | S2 -653148 % S4 -960511 % S6 -192102 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 6310dc5e7625 | screen_failed | S2 -21 % S4 -31 % S6 -50 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 343766d4b549 | screen_failed | S2 -533048 % S4 -783895 % S6 -165022 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | e932c43f2cea | screen_failed | S2 -449 % S4 -660 % S6 -258 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 1d607eedd176 | screen_failed | S2 -23 % S4 -33 % S6 -101 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 4f67aa3e4e94 | screen_failed | S2 -192 % S4 -282 % S6 -109 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | a18419d8950f | screen_failed | S2 -297 % S4 -437 % S6 -226 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 2f5fa4f5e465 | screen_failed | S2 -105 % S4 -155 % S6 -33 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | c0e0addb27c1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | c5fe07dee0df | screen_failed | S2 -10 % S4 -13 % S6 -6 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | c8bbde5b6896 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | a33b50815504 | screen_failed | S2 -449558 % S4 -661114 % S6 -139231 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 700c2f27f230 | screen_failed | S2 -188186 % S4 -276744 % S6 -58958 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 43c7634c893c | screen_failed | S2 -394630 % S4 -580338 % S6 -131591 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 47777e05eaf7 | screen_failed | S2 -618912 % S4 -910165 % S6 -182067 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 247e1debccfe | screen_failed | S2 -36773 % S4 -54077 % S6 -10815 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 5593e98b8efb | screen_failed | S2 -614472 % S4 -903635 % S6 -180731 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | a28aa40b4698 | screen_failed | S2 -385469 % S4 -566866 % S6 -122899 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 399b4ea620d5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | f562bfcd1795 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | d682a6677bbc | screen_failed | S2 -3 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | aec182384c28 | screen_failed | S2 -667943 % S4 -982269 % S6 -196454 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | ae3ebf8b7b1c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 5b672b41481c | screen_failed | S2 -671896 % S4 -988083 % S6 -197617 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 6d5ec238fb83 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 7b54581c20e8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 4ee41216d4da | screen_failed | S2 -39 % S4 -58 % S6 -17 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | eb86e0ca2b26 | screen_failed | S2 -299 % S4 -439 % S6 -251 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | b6ecb97af9ca | evaluated | S2 122 % S4 149 % S6 78 % | c0099 | 0/6 | 7.88 | underpower / overvoltage / ripple |
| 27 | 1 | random-079 | new_topology | b82b77643ddc | screen_failed | S2 -490185 % S4 -720862 % S6 -144176 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 60528e1e7754 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | fe8e61254312 | evaluated | S2 180 % S4 225 % S6 80 % | c0108 | 0/6 | 0.76 | overvoltage / ripple / underpower |
| 28 | 1 | random-082 | new_topology | d23fcb6a52d9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | aeed27f29632 | screen_failed | S2 -20 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 80a87c9d82e9 | screen_failed | S2 -122971 % S4 -180840 % S6 -55935 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | a44284777c17 | screen_failed | S2 -2 % S4 -3 % S6 -23 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 5ada9a3adf1a | screen_failed | S2 -5018 % S4 -7378 % S6 -1599 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 036c5d84ccbd | screen_failed | S2 -664533 % S4 -977254 % S6 -195451 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | f4b0157280e2 | screen_failed |  | - | - | - | sim_failed |
| 30 | 2 | random-089 | new_topology | 3562eb3936c1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 981f40b208d9 | screen_failed | S2 -95 % S4 -140 % S6 -97 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | cb8d3736534b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 0b3368b6622d | screen_failed | S2 -43 % S4 -64 % S6 -20 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 008d8ebca2fa | screen_failed | S2 -8946 % S4 -13156 % S6 -2633 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 1cda010da6ff | screen_failed | S2 -544436 % S4 -800642 % S6 -167558 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 10e1130694a4 | screen_failed | S2 -5370 % S4 -7898 % S6 -3154 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f996d54d46c8 | screen_failed | S2 -419407 % S4 -616783 % S6 -140001 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 7e6959a02a74 | screen_failed | S2 -34758 % S4 -51115 % S6 -10225 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 76808accb150 | screen_failed | S2 -111 % S4 -163 % S6 -35 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 68474621ce45 | screen_failed |  | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | ef4de63bccea | screen_failed | S2 -109 % S4 -193 % S6 -58 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 758c543f6622 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 1810d1f548a3 | screen_failed | S2 -41 % S4 -61 % S6 -65 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | e0328271ef9d | screen_failed | S2 -565576 % S4 -831730 % S6 -166354 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | b4d15572b260 | screen_failed | S2 -415122 % S4 -610474 % S6 -127917 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | b6b4753607e2 | screen_failed | S2 -83 % S4 -122 % S6 -32 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | e1404871194d | screen_failed | S2 -651515 % S4 -958111 % S6 -191622 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 317f2e0c1162 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | ba6a539889e6 | screen_failed | S2 -622139 % S4 -914910 % S6 -182982 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 07cf46784b8f | screen_failed | S2 -217932 % S4 -320488 % S6 -77748 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | dd562b9e2286 | screen_failed |  | - | - | - | sim_failed |
| 37 | 3 | random-111 | new_topology | d756dd895488 | screen_failed | S2 -1583 % S4 -2328 % S6 -926 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 194b0781bbf7 | screen_failed | S2 -547333 % S4 -804902 % S6 -160996 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 8db95b7de83e | screen_failed | S2 -217917 % S4 -320466 % S6 -77742 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 2af9af1103a4 | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 486c5380f8fb | screen_failed | S2 -42 % S4 -37 % S6 -113 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 7f281f5a1d0f | screen_failed | S2 -18 % S4 -26 % S6 -5 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 158280d478ec | screen_failed | S2 -141 % S4 -210 % S6 -84 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | a608d02d354e | screen_failed | S2 -182754 % S4 -268755 % S6 -73008 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 61ce5e53c243 | screen_failed | S2 -7547 % S4 -11097 % S6 -4502 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 7015b584fab8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 878d8c75e6dd | screen_failed | S2 -283 % S4 -419 % S6 -162 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 60a2e555e559 | screen_failed | S2 -660172 % S4 -970842 % S6 -194168 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 46433f92812a | screen_failed | S2 -614824 % S4 -904153 % S6 -180832 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | b8a60b82c70a | screen_failed | S2 -122 % S4 -179 % S6 -36 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 6d8889cc74b8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 4565f5d27a11 | screen_failed | S2 -174 % S4 -256 % S6 -113 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 28c82d7c05ff | screen_failed | S2 -496695 % S4 -730433 % S6 -146087 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 0afe5569846d | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 45fd5f0d9ebb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 8168ee48a436 | screen_failed | S2 -533581 % S4 -784678 % S6 -165187 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 1ac7e917f43a | screen_failed | S2 -635316 % S4 -934289 % S6 -186858 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | ed8c6b79e35e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 534b57fac3bc | screen_failed | S2 -665098 % S4 -978085 % S6 -195620 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | e6dd1c3d7d60 | screen_failed | S2 -671385 % S4 -987330 % S6 -197466 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 576ebb97d963 | screen_failed | S2 -656522 % S4 -965474 % S6 -193094 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 03909715a369 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 07e770aff914 | screen_failed | S2 -654601 % S4 -962649 % S6 -192530 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 16ea0c2f3ff0 | screen_failed | S2 -367053 % S4 -539784 % S6 -117050 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 6411f4f2dc1a | screen_failed | S2 -602057 % S4 -885377 % S6 -177083 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 380b42b99eb8 | screen_failed | S2 -663386 % S4 -975567 % S6 -195113 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 267b47d153ed | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 5a34c32938bd | screen_failed | S2 -31 % S4 -46 % S6 -61 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-006 | 48 | 2.68 | 6.97 | c0037 | 0/6 |
| c0050 | random-034 | 48 | -3.35 | 22.32 | c0097 | 1/6 |
| c0099 | random-078 | 48 | 7.88 | 9.75 | c0137 | 0/6 |
| c0108 | random-081 | 48 | 0.76 | 9.46 | c0192 | 0/6 |

197 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0097**: random-034 (origin size, topology 8b411a6319c5)

```
C1 C n3 0 8.84e-07
C2 C n2 pzn 5.84e-07
L1 L n1 n2 3.58e-05
S1 S 0 n3 ctrl=G1
L2 L n1 pzn 0.0081
S2 S pzp pzn ctrl=G1
C3 C out n1 6.68e-06
D1 D 0 pzp DSI
D2 D 0 n3 DSCH
C4 C n2 0 4.11e-07
C5 C pzn out 1e-06
L3 L out n1 0.00186
G1 SYNC ton=0.001s phase=0.0793 edges=pos
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.8 | 1.85 | 112 | 0.29 | 9.78 | 31.6 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 2.09 | 2.16 | 142 | 0.298 | 6.44 | 17.1 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.03 | 3.04 | 16.3 | 0.115 | 1.95 | 51 | ok | ok | ok | ok | ok |
| S4 | 2.12 | 2.17 | 114 | 0.318 | 4.5 | 10.7 | ok | ok | **FAIL** | ok | **FAIL** |
| S5 | 0.764 | 0.791 | 56.2 | - | 3.89 | 45.7 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S6 | 1.36 | 1.42 | 135 | - | 9.28 | 36.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.91 | 1.96 | 115 | 0.266 | 7.73 | 21.2 | ok | ok | **FAIL** | ok | ok |
| H2 | 1.57 | 1.62 | 97.9 | - | 11.2 | 61.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| H3 | 3.72 | 3.72 | 15.3 | 0.0897 | 1.38 | 68.5 | ok | **FAIL** | ok | ok | ok |
| H4 | 1.74 | 1.8 | 130 | 0.683 | 6.46 | 16.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0097: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 100 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 44 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | vout_min | 1.8 | >= 1.8 | -0.00 |
| search | S1 | ripple | 0.112 | <= 0.05 | -1.23 |
| search | S2 | ripple | 0.142 | <= 0.05 | -1.85 |
| search | S4 | ripple | 0.114 | <= 0.05 | -1.28 |
| search | S4 | settled | 0.0218 | <= 0.02 | -0.09 |
| search | S5 | vout_min | 0.764 | >= 1.8 | -0.58 |
| search | S5 | ripple | 0.0562 | <= 0.05 | -0.12 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 1.36 | >= 1.8 | -0.24 |
| search | S6 | ripple | 0.135 | <= 0.05 | -1.70 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | ripple | 0.115 | <= 0.05 | -1.30 |
| heldout | H2 | vout_min | 1.57 | >= 1.8 | -0.13 |
| heldout | H2 | ripple | 0.0979 | <= 0.05 | -0.96 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 3.72 | <= 3.6 | -0.03 |
| heldout | H4 | vout_min | 1.74 | >= 1.8 | -0.03 |
| heldout | H4 | ripple | 0.13 | <= 0.05 | -1.61 |
| heldout | H4 | startup | 0.683 | <= 0.4 | -0.71 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3772 s |
| model calls | 48 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3057 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 23044 s |
| simulation wall time | 3770 s |
| screening simulations | 1707 |
| screening wall time | 1587 s |
| value sizing wall time | 1954 s |
| designs proposed / invalid / duplicate | 142 / 0 / 0 |
| structures / passed the screen | 142 / 4 |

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
