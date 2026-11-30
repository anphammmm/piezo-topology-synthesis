# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/random/seed10`. Stop reason: **sim_budget**. Selected design: **c0076** (random-034).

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
| 1 | 1 | random-001 | new_topology | 526a96f97e82 | screen_failed | S2 -9287 % S4 -42919 % S6 -20178 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | a8ea649415ba | screen_failed | S2 -317186 % S4 -1484700 % S6 -705697 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 0f96626eab80 | screen_failed | S2 -108945 % S4 -509977 % S6 -261130 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | b4c941d14ef0 | screen_failed | S2 -418 % S4 -1957 % S6 -890 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 78924b7e5f57 | screen_failed | S2 -639 % S4 -2990 % S6 -1387 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | a93d2e70cbcf | evaluated | S2 162 % S4 247 % S6 290 % | c0001 | 0/6 | -0.06 | overvoltage / ripple |
| 3 | 1 | random-007 | new_topology | 70b8bb7da8b9 | screen_failed | S2 -441095 % S4 -2064698 % S6 -938499 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 5cf0f9c0290c | screen_failed | S2 -4 % S4 -17 % S6 -36 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e34acff509fa | screen_failed | S2 -24 % S4 -111 % S6 -52 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | b83984dceef8 | screen_failed | S2 -101792 % S4 -476487 % S6 -256171 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 5630656b8c77 | screen_failed | S2 -496 % S4 -2311 % S6 -1054 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | af881071232c | screen_failed | S2 -81 % S4 -381 % S6 -177 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 113f4c25bc24 | screen_failed | S2 -9 % S4 -42 % S6 -21 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 8c917c1a12e4 | screen_failed | S2 -10 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 3b0ffa0f1bf9 | screen_failed | S2 -3860 % S4 -18059 % S6 -8415 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 88d74d96f0ce | screen_failed | S2 -127143 % S4 -595135 % S6 -293080 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 010c27263b19 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 08c372841201 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 6da74b1968b8 | screen_failed | S2 -274821 % S4 -1286395 % S6 -595882 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | dfca5dcdb064 | screen_failed | S2 -442745 % S4 -2072423 % S6 -942011 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | b83c5203804a | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 7d57218a4d31 | screen_failed | S2 -10 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 708ba1e728a5 | screen_failed | S2 -165445 % S4 -774425 % S6 -382887 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | c6b05d252c65 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | b1e23e5978bf | screen_failed | S2 -321404 % S4 -1504444 % S6 -703460 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | b31ee5a9ab94 | screen_failed | S2 -411289 % S4 -1925184 % S6 -875084 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 08fd89924a09 | screen_failed | S2 -172 % S4 -804 % S6 -366 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 2e1fc71a0b2d | screen_failed | S2 -13 % S4 -57 % S6 -27 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 272299303a96 | screen_failed | S2 -19 % S4 -89 % S6 -42 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 679d5544df65 | screen_failed | S2 -251511 % S4 -1177286 % S6 -535130 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 6b239a287320 | screen_failed | S2 -10903 % S4 -51030 % S6 -23282 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | d4ae64d9e03e | screen_failed | S2 -137066 % S4 -641574 % S6 -326079 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | aef27037788d | screen_failed | S2 -574 % S4 -2686 % S6 -1221 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 8b411a6319c5 | evaluated | S2 159 % S4 250 % S6 287 % | c0050 | 0/6 | -8.30 | underpower / overvoltage / slow_start / not_settled / ripple |
| 12 | 2 | random-035 | new_topology | cb77748e8a0e | screen_failed | S2 -224094 % S4 -1048983 % S6 -504250 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 5f9dfc452434 | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 3759102d7286 | screen_failed | S2 -241699 % S4 -1131359 % S6 -524207 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 1aa80a22b171 | screen_failed | S2 -549 % S4 -2545 % S6 -1255 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 81c8ad795116 | screen_failed | S2 -273618 % S4 -1280763 % S6 -593275 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 7a31612e6080 | screen_failed | S2 -658 % S4 -2525 % S6 -1402 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | c98ee39743d7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 23406c40a888 | screen_failed | S2 -10 % S4 -44 % S6 -22 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 08fca9db5072 | screen_failed | S2 -450753 % S4 -2109909 % S6 -959050 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 8402ad3db3f4 | screen_failed | S2 -4870 % S4 -22797 % S6 -10362 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | ecbdf0311924 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | c7f696483d60 | screen_failed | S2 -33 % S4 -154 % S6 -71 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 776b6b498d05 | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 59b6dede0d53 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | b59ed7fe63ea | screen_failed | S2 -309209 % S4 -1447365 % S6 -657892 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 7c2a93a5bfd7 | screen_failed | S2 -451440 % S4 -2113125 % S6 -960511 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 6310dc5e7625 | screen_failed | S2 -11 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 343766d4b549 | screen_failed | S2 -390618 % S4 -1828424 % S6 -847591 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | e932c43f2cea | screen_failed | S2 -498 % S4 -2330 % S6 -1059 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 1d607eedd176 | screen_failed | S2 -11 % S4 -53 % S6 -80 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 4f67aa3e4e94 | screen_failed | S2 -155 % S4 -716 % S6 -333 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | a18419d8950f | screen_failed | S2 -298 % S4 -1396 % S6 -675 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 2f5fa4f5e465 | screen_failed | S2 -72 % S4 -337 % S6 -160 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | c0e0addb27c1 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | c5fe07dee0df | screen_failed | S2 -2 % S4 -9 % S6 -14 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | c8bbde5b6896 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | a33b50815504 | screen_failed | S2 -329105 % S4 -1540490 % S6 -714250 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 700c2f27f230 | screen_failed | S2 -161723 % S4 -757003 % S6 -351043 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 43c7634c893c | screen_failed | S2 -313157 % S4 -1465840 % S6 -697590 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 47777e05eaf7 | screen_failed | S2 -427793 % S4 -2002437 % S6 -910199 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 247e1debccfe | screen_failed | S2 -25422 % S4 -118954 % S6 -54070 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 5593e98b8efb | screen_failed | S2 -424710 % S4 -1988004 % S6 -903639 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | a28aa40b4698 | screen_failed | S2 -308966 % S4 -1446224 % S6 -676284 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 399b4ea620d5 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | f562bfcd1795 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | d682a6677bbc | screen_failed | S2 0 % S4 -1 % S6 -27 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | aec182384c28 | screen_failed | S2 -461666 % S4 -2160991 % S6 -982269 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | ae3ebf8b7b1c | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 5b672b41481c | screen_failed | S2 -464399 % S4 -2173782 % S6 -988083 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 6d5ec238fb83 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 7b54581c20e8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 4ee41216d4da | screen_failed | S2 -26 % S4 -122 % S6 -56 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | eb86e0ca2b26 | screen_failed | S2 -348 % S4 -1629 % S6 -809 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | b6ecb97af9ca | evaluated | S2 134 % S4 193 % S6 251 % | c0099 | 0/6 | 2.56 | underpower / overvoltage / ripple |
| 27 | 1 | random-079 | new_topology | b82b77643ddc | screen_failed | S2 -338808 % S4 -1585911 % S6 -720872 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 60528e1e7754 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | fe8e61254312 | evaluated | S2 199 % S4 386 % S6 355 % | c0108 | 0/6 | -8.30 | sim_failed / overvoltage / ripple |
| 28 | 1 | random-082 | new_topology | d23fcb6a52d9 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | aeed27f29632 | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 80a87c9d82e9 | screen_failed | S2 -167700 % S4 -784980 % S6 -399127 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | a44284777c17 | screen_failed | S2 -1 % S4 -4 % S6 -20 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 5ada9a3adf1a | screen_failed | S2 -6215 % S4 -29082 % S6 -13574 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 036c5d84ccbd | screen_failed | S2 -457720 % S4 -2142517 % S6 -973871 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | f4b0157280e2 | screen_failed |  | - | - | - | sim_failed |
| 30 | 2 | random-089 | new_topology | 3562eb3936c1 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 981f40b208d9 | screen_failed | S2 -98 % S4 -459 % S6 -236 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | cb8d3736534b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 0b3368b6622d | screen_failed | S2 -37 % S4 -173 % S6 -79 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 008d8ebca2fa | screen_failed | S2 -15481 % S4 -72465 % S6 -32940 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 1cda010da6ff | screen_failed | S2 -393904 % S4 -1843805 % S6 -852908 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 10e1130694a4 | screen_failed | S2 -6277 % S4 -29382 % S6 -13355 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f996d54d46c8 | screen_failed | S2 -333072 % S4 -1559057 % S6 -742176 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 7e6959a02a74 | screen_failed | S2 -16574 % S4 -77579 % S6 -35265 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 76808accb150 | screen_failed | S2 -77 % S4 -362 % S6 -166 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 68474621ce45 | screen_failed | S2 -9216409 % S4 -97180267 % S6 -21813897 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | ef4de63bccea | screen_failed | S2 -133 % S4 -622 % S6 -314 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 758c543f6622 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 1810d1f548a3 | screen_failed | S2 -27 % S4 -128 % S6 -86 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | e0328271ef9d | screen_failed | S2 -327283 % S4 -1531962 % S6 -696355 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | b4d15572b260 | screen_failed | S2 -301546 % S4 -1411496 % S6 -653287 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | b6b4753607e2 | screen_failed | S2 -47 % S4 -218 % S6 -99 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | e1404871194d | screen_failed | S2 -439657 % S4 -2057968 % S6 -935440 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 317f2e0c1162 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | ba6a539889e6 | screen_failed | S2 -440034 % S4 -2059734 % S6 -936243 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 07cf46784b8f | screen_failed | S2 -224114 % S4 -1049046 % S6 -504321 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | dd562b9e2286 | screen_failed |  | - | - | - | sim_failed |
| 37 | 3 | random-111 | new_topology | d756dd895488 | screen_failed | S2 -888 % S4 -4154 % S6 -1888 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 194b0781bbf7 | screen_failed | S2 -362867 % S4 -1698526 % S6 -772071 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 8db95b7de83e | screen_failed | S2 -224106 % S4 -1049005 % S6 -504304 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 2af9af1103a4 | screen_failed | S2 -10 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 486c5380f8fb | screen_failed | S2 -31 % S4 -57 % S6 -104 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 7f281f5a1d0f | screen_failed | S2 -8 % S4 -42 % S6 -18 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 158280d478ec | screen_failed | S2 -186 % S4 -868 % S6 -405 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | a608d02d354e | screen_failed | S2 -207143 % S4 -969604 % S6 -480673 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 61ce5e53c243 | screen_failed | S2 -8472 % S4 -39655 % S6 -18618 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 7015b584fab8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 878d8c75e6dd | screen_failed | S2 -234 % S4 -1092 % S6 -498 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 60a2e555e559 | screen_failed | S2 -459880 % S4 -2152628 % S6 -978467 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 46433f92812a | screen_failed | S2 -424952 % S4 -1989138 % S6 -904154 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | b8a60b82c70a | screen_failed | S2 -65 % S4 -306 % S6 -139 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 6d8889cc74b8 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 4565f5d27a11 | screen_failed | S2 -70 % S4 -329 % S6 -179 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 28c82d7c05ff | screen_failed | S2 -356329 % S4 -1667921 % S6 -758146 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 0afe5569846d | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 45fd5f0d9ebb | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 8168ee48a436 | screen_failed | S2 -390595 % S4 -1828316 % S6 -847544 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 1ac7e917f43a | screen_failed | S2 -442386 % S4 -2070742 % S6 -941246 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | ed8c6b79e35e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 534b57fac3bc | screen_failed | S2 -459700 % S4 -2151788 % S6 -978088 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | e6dd1c3d7d60 | screen_failed | S2 -464045 % S4 -2172126 % S6 -987330 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 576ebb97d963 | screen_failed | S2 -443736 % S4 -2077062 % S6 -944119 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 03909715a369 | screen_failed | S6 -22 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 07e770aff914 | screen_failed | S2 -453953 % S4 -2124887 % S6 -965858 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 16ea0c2f3ff0 | screen_failed | S2 -291216 % S4 -1363140 % S6 -637505 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 6411f4f2dc1a | screen_failed | S2 -403187 % S4 -1887225 % S6 -857847 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 380b42b99eb8 | screen_failed | S2 -460302 % S4 -2154603 % S6 -979365 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 267b47d153ed | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 5a34c32938bd | screen_failed | S2 -17 % S4 -78 % S6 -65 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 4a2d174603bf | screen_failed | S2 -27658 % S4 -129462 % S6 -58900 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | f44b96a252ad | screen_failed | S2 -398768 % S4 -1866653 % S6 -848457 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | e0eb619c3cbe | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 42ac0fab2e93 | screen_failed | S2 -309211 % S4 -1447372 % S6 -657916 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | f1325031dfd5 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 55c52b37e9d9 | screen_failed | S2 -165597 % S4 -775136 % S6 -383196 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 704d79fd5020 | screen_failed | S2 -462357 % S4 -2164226 % S6 -983741 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | e022c0f65d97 | screen_failed | S2 -363 % S4 -1699 % S6 -789 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | bb756640434d | screen_failed | S2 -10 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 366230664b65 | screen_failed | S2 -291959 % S4 -1366615 % S6 -632387 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | e1082b14af04 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | a2b6d2ebfc40 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | de663d73bda4 | screen_failed | S2 -19 % S4 -88 % S6 -41 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | dd625544c566 | screen_failed | S2 -405278 % S4 -1897045 % S6 -862297 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | a042c5e4cfdd | screen_failed | S2 -1058 % S4 -4953 % S6 -2337 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | a1cc53ce499e | screen_failed | S2 -31428 % S4 -147110 % S6 -66869 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 2fb62e19dbad | screen_failed | S2 -97 % S4 -441 % S6 -209 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 7f5e351a31bb | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | 3c5e8f6b9ff3 | screen_failed | S2 -242157 % S4 -1133501 % S6 -515228 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | e4e969a6a834 | screen_failed | S2 -174718 % S4 -817764 % S6 -371986 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 27cfb1a81044 | screen_failed | S2 -458473 % S4 -2146045 % S6 -975476 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 95652dff20b6 | screen_failed | S2 -299 % S4 -844 % S6 -598 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 871684b4b4a5 | screen_failed | S2 -13275 % S4 -62137 % S6 -30080 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 9db62f0953b2 | screen_failed | S2 -7 % S4 -36 % S6 -68 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 598fe79c260a | screen_failed | S2 -310501 % S4 -1453410 % S6 -660651 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | b092756c045f | screen_failed | S2 -2379 % S4 -11100 % S6 -5081 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 688ecc8df486 | screen_failed | S2 -324495 % S4 -1518911 % S6 -710206 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 31fc6bd0bd15 | screen_failed | S2 -3 % S4 -14 % S6 -7 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | b4dbe409eb99 | screen_failed | S2 -413427 % S4 -1935189 % S6 -889008 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 952f623f5259 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 9949623dc6d5 | screen_failed | S2 -293589 % S4 -1374246 % S6 -639264 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 6f42e3eade44 | screen_failed | S2 -463641 % S4 -2170235 % S6 -986470 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 83e1c4387656 | screen_failed | S2 -276073 % S4 -1292256 % S6 -604320 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | afe0d08b88d4 | screen_failed | S2 -1621 % S4 -7573 % S6 -3636 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-006 | 48 | -0.06 | 2.63 | c0037 | 0/6 |
| c0050 | random-034 | 48 | -8.30 | 16.73 | c0076 | 0/6 |
| c0099 | random-078 | 48 | 2.56 | 6.47 | c0143 | 0/6 |

149 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0076**: random-034 (origin size, topology 8b411a6319c5)

```
C1 C n3 0 4.7e-05
C2 C n2 pzn 1.42e-06
L1 L n1 n2 0.00106
S1 S 0 n3 ctrl=G1
L2 L n1 pzn 0.000293
S2 S pzp pzn ctrl=G1
C3 C out n1 8.33e-06
D1 D 0 pzp DSI
D2 D 0 n3 DSCH
C4 C n2 0 2.85e-07
C5 C pzn out 3.51e-06
L3 L out n1 0.01
G1 SYNC ton=0.000796s phase=-0.204 edges=pos
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.45 | 3.54 | 190 | 0.115 | 11.9 | 16 | ok | ok | **FAIL** | ok | ok |
| S2 | 2.64 | 2.77 | 279 | 0.149 | 14.9 | 21.4 | ok | ok | **FAIL** | ok | ok |
| S3 | 9.24 | 9.3 | 135 | 0.046 | 18.2 | 27.1 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.57 | 2.61 | 82.9 | 0.316 | 3 | 5.13 | ok | ok | **FAIL** | ok | ok |
| S5 | 2.98 | 3.09 | 221 | 0.176 | 8.88 | 16.4 | ok | ok | **FAIL** | ok | ok |
| S6 | 3.03 | 3.11 | 171 | 0.132 | 9.19 | 12.3 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.1 | 3.16 | 126 | 0.149 | 6.41 | 9.32 | ok | ok | **FAIL** | ok | ok |
| H2 | 3.75 | 3.87 | 242 | 0.0839 | 20.7 | 26.9 | ok | **FAIL** | **FAIL** | ok | ok |
| H3 | 11.2 | 11.2 | 96.7 | 0.0316 | 12.5 | 25.2 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 3.15 | 3.27 | 246 | 0.115 | 14.6 | 19.5 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0076: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.19 | <= 0.05 | -2.80 |
| search | S2 | ripple | 0.279 | <= 0.05 | -4.59 |
| search | S3 | vout_max | 9.3 | <= 3.6 | -1.58 |
| search | S3 | ripple | 0.135 | <= 0.05 | -1.71 |
| search | S4 | ripple | 0.0829 | <= 0.05 | -0.66 |
| search | S5 | ripple | 0.221 | <= 0.05 | -3.42 |
| search | S6 | ripple | 0.171 | <= 0.05 | -2.42 |
| heldout | H1 | ripple | 0.126 | <= 0.05 | -1.52 |
| heldout | H2 | vout_max | 3.87 | <= 3.6 | -0.07 |
| heldout | H2 | ripple | 0.242 | <= 0.05 | -3.84 |
| heldout | H3 | vout_max | 11.2 | <= 3.6 | -2.12 |
| heldout | H3 | ripple | 0.0967 | <= 0.05 | -0.93 |
| heldout | H4 | ripple | 0.246 | <= 0.05 | -3.92 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3523 s |
| model calls | 59 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22089 s |
| simulation wall time | 3521 s |
| screening simulations | 2115 |
| screening wall time | 2026 s |
| value sizing wall time | 1163 s |
| designs proposed / invalid / duplicate | 176 / 0 / 0 |
| structures / passed the screen | 176 / 4 |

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
