# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/uct/seed9`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | d531aa90eb42 | screen_failed | S2 -268 % S4 -1254 % S6 -570 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | a0f8554f5028 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | be983c2e3187 | screen_failed | S2 -318770 % S4 -1492115 % S6 -678234 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | fe3ee5cab36a | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | d407946bdbda | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 3a62e4c09672 | screen_failed | S2 -641 % S4 -2999 % S6 -1363 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | cd9369e28b1a | screen_failed | S2 -315959 % S4 -1478958 % S6 -672254 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 2b75450fcf7e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 6ef575f3e53d | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | dccc1e262ee9 | screen_failed | S2 -40325 % S4 -188758 % S6 -85799 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 371fac750c2b | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 41ba93dadb55 | screen_failed | S2 1 % S4 3 % S6 -1 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 9a0cd540d6cc | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | aa230bd225d2 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 8e1e66220a63 | screen_failed | S2 -14 % S4 -61 % S6 -29 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | a6c4b40b203b | screen_failed | S2 -19 % S4 -86 % S6 -40 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 7c34b509085b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 6772bd085c27 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 8b6d3e81ae71 | screen_failed | S2 -459 % S4 -2142 % S6 -979 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 727bb6b9a053 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 4c72fa266bce | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 987e8191f0d2 | screen_failed | S2 -460211 % S4 -2154180 % S6 -979173 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | e0d5e9134f30 | screen_failed | S2 -458851 % S4 -2147811 % S6 -976278 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 50abf9d267b4 | screen_failed | S2 -9 % S4 -43 % S6 -19 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | c9e7a4ac3af2 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 411d0267ba53 | screen_failed | S2 -6002 % S4 -28095 % S6 -12770 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | d9aaf2630581 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | d4fe6d1b8a2c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | c6d4652cb170 | screen_failed | S6 -20 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 4de9bac46bc3 | screen_failed | S2 -331 % S4 -1549 % S6 -704 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | a4e1ee75a967 | screen_failed | S2 -9877 % S4 -46090 % S6 -21436 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | e61d9a933520 | screen_failed | S2 -244694 % S4 -1145377 % S6 -535844 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | b4bfa2794fbd | screen_failed | S2 -2 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | d195d7e6b598 | screen_failed | S2 -43 % S4 -199 % S6 -91 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 407a8af1a193 | screen_failed | S2 -906 % S4 -4243 % S6 -1929 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 3066a8036344 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 1771ba1c4e74 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | c85824c99be3 | screen_failed | S2 -391644 % S4 -1833226 % S6 -849814 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 003f46cd0418 | screen_failed | S2 -648 % S4 -3035 % S6 -1379 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | cbed12ae4711 | screen_failed | S2 -594 % S4 -2779 % S6 -1263 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 1914a25d8886 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 4decd9977665 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 89307e1c40f2 | screen_failed | S2 -111 % S4 -520 % S6 -234 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 8ebfab55602a | screen_failed | S2 -20 % S4 -96 % S6 -43 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 293d106185f0 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | d97ce850fe41 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 72da935a1802 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 0d5737c28f92 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 4b707cafb2d5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 07084fa2d514 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 613f82e207a5 | screen_failed | S2 -518 % S4 -2427 % S6 -1102 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | bf84d085120b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | d2597b25ea95 | screen_failed | S2 -99 % S4 -463 % S6 -215 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 1f0498e7086d | evaluated | S2 138 % S4 200 % S6 225 % | c0001 | 0/6 | 0.46 | underpower / overvoltage / ripple |
| 19 | 1 | uct-055 | new_topology | f26aa6ca996a | screen_failed | S2 -8 % S4 -39 % S6 -13 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | a9aa80f1b285 | screen_failed | S2 -785 % S4 -3676 % S6 -1672 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | f3df8f1c66ee | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 0d3682f88dc5 | screen_failed | S2 -185140 % S4 -866611 % S6 -393914 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | d00a51f7ccba | screen_failed |  | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 5eb4f25e3b32 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 30562e917fbb | screen_failed | S2 -464 % S4 -2170 % S6 -986 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 7911cad4157e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 84b0fd59cde3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 02f01e6b32bf | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | ee5ee9fe633a | screen_failed | S2 -314848 % S4 -1473755 % S6 -701352 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 9da17a2bfd3b | screen_failed |  | - | - | - | sim_failed |
| 23 | 1 | uct-067 | new_topology | b3f716efe5f0 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | eeaae8986d19 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 282d9aab1b89 | screen_failed |  | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | beb72ca50ca6 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 98ff19f02b8e | screen_failed | S2 -9 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 5df31fb04f49 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 3bc6126d088e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | b90d4a7cfe9b | screen_failed | S2 -457692 % S4 -2142389 % S6 -973813 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 611c06deb5c4 | screen_failed | S2 -638 % S4 -2986 % S6 -1383 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | f1cb4eacc347 | evaluated | S2 178 % S4 280 % S6 323 % | c0050 | 0/6 | 7.59 | underpower / ripple |
| 26 | 2 | uct-077 | new_topology | 31a655ed654f | screen_failed | S2 -287437 % S4 -1345449 % S6 -623918 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 0158ff21ea6c | screen_failed | S2 -26 % S4 -146 % S6 -61 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 1de3d0f873a3 | screen_failed | S2 -328371 % S4 -1537041 % S6 -718681 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 46930c7306d8 | screen_failed | S2 -363478 % S4 -1701387 % S6 -773358 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | a5505fecc8c7 | screen_failed | S2 -325701 % S4 -1524547 % S6 -712841 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 9ed4161005a8 | screen_failed | S2 -10 % S4 -49 % S6 -21 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 5ddcabfb73c9 | screen_failed | S2 -20 % S4 -93 % S6 -42 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | ccfaabdd9f1c | screen_failed | S2 -600 % S4 -2810 % S6 -1277 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 9bcdffbb9084 | screen_failed | S2 -54 % S4 -257 % S6 -116 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | d350e27de172 | screen_failed | S2 -245 % S4 -1148 % S6 -549 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 9e83d32ef4bf | screen_failed | S2 -27 % S4 -129 % S6 -58 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 42ae21ffef69 | screen_failed | S2 -15 % S4 -69 % S6 -32 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 239b0fdaa20c | screen_failed | S2 -308 % S4 -1441 % S6 -655 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 71a0a1ff74c6 | screen_failed | S2 -350575 % S4 -1640991 % S6 -745912 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | ad3e3d334a97 | screen_failed | S2 -264 % S4 -1237 % S6 -562 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 85fa35fc1036 | screen_failed | S2 -444693 % S4 -2081540 % S6 -946155 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 2770af151a10 | screen_failed | S2 -149 % S4 -698 % S6 -317 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 79e430406695 | screen_failed | S6 -7247 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 139b63c3483c | screen_failed | S2 -239 % S4 -1121 % S6 -510 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | a401a89f6bf0 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 8bd32b0f7ca3 | screen_failed |  | - | - | - | sim_failed |
| 33 | 2 | uct-098 | new_topology | 318c8a85d834 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 46127e877cc1 | screen_failed | S2 -348 % S4 -1623 % S6 -741 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | c4bbe476e720 | screen_failed | S2 -460252 % S4 -2154372 % S6 -979260 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | b35c304a78c6 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 11f380693953 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 0dd939bd476e | screen_failed | S2 -460091 % S4 -2153619 % S6 -978918 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | b8c353251b1c | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 674c1e6b7b86 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 057e60768733 | screen_failed | S2 -277592 % S4 -1299367 % S6 -601879 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | a3932f993796 | screen_failed | S2 -6567 % S4 -30451 % S6 -14260 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 4515341e3e69 | screen_failed | S2 -10 % S6 -21 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | d9627e298c8a | screen_failed | S2 -456125 % S4 -2135051 % S6 -970478 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 3535e1f1fe6e | screen_failed | S2 -121 % S4 -566 % S6 -257 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 03c39c5367a2 | screen_failed | S2 -13691 % S4 -64078 % S6 -58249 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | c81254fc9037 | screen_failed | S2 -316819 % S4 -1482982 % S6 -693427 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 32ad132a39d2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | c0eb0add572d | screen_failed | S2 -31 % S4 -49 % S6 -77 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 640b10ce5259 | screen_failed | S2 -26 % S4 -73 % S6 -47 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 579cb94ba98e | screen_failed | S2 -21 % S4 -97 % S6 -44 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | ee61cafd8e23 | screen_failed | S2 -36 % S4 -167 % S6 -76 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | cb9c51020940 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | bcf2e9fffb4c | screen_failed | S2 -448377 % S4 -2098786 % S6 -953994 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | c98815c3f957 | screen_failed | S2 -46 % S4 -209 % S6 -96 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 8daa8c18d85b | evaluated | S2 80 % S4 228 % S6 134 % | c0099 | 0/6 | 5.34 | pinned / underpower |
| 41 | 2 | uct-122 | new_topology | 1201c269010e | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 5ac8b68c0dbc | screen_failed | S2 1 % S4 -1 % S6 0 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | f2d66fa9bc32 | screen_failed | S2 -32 % S4 -148 % S6 -67 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | f6b730af10ae | screen_failed | S2 -11 % S4 -49 % S6 -48 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 14c12c4dd34e | screen_failed | S2 -11 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 3edcbbce9d9c | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 14229e18e4e2 | screen_failed | S2 -35 % S4 -163 % S6 -74 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 54f9ac8d7229 | screen_failed | S2 -6 % S4 -25 % S6 -42 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | a702a088766a | screen_failed | S2 -11 % S4 -50 % S6 -51 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | a5398348725e | evaluated | S2 121 % S4 91 % S6 197 % | c0100 | 0/6 | 1.91 | underpower / overvoltage / ripple |
| 44 | 3 | uct-132 | new_topology | 4a059ccd186b | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 64fa0a49061d | screen_failed | S2 -367 % S4 -1796 % S6 -835 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | a837f217aabc | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | ff91f56c0522 | screen_failed | S2 -11 % S4 -50 % S6 -51 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 32d87d30dbb0 | screen_failed | S2 -41020 % S4 -192008 % S6 -87276 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 306d22254e25 | screen_failed | S2 -2 % S4 -11 % S6 -36 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 00d47e683a67 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | dee6a46167e2 | screen_failed | S2 11 % S4 -286 % S6 -46 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 17f48fd73022 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | f9761afa9dc6 | screen_failed | S2 -1110 % S4 -5196 % S6 -2362 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | f543540dade2 | screen_failed | S2 -224106 % S4 -1049005 % S6 -504306 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 181434687f94 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 15180db26d65 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 44ee08502a7f | screen_failed | S2 -263 % S4 -1243 % S6 -580 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | cc169f444bf3 | screen_failed | S2 -261087 % S4 -1222108 % S6 -555504 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 168067820222 | screen_failed | S2 -269128 % S4 -1259747 % S6 -609202 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 849b192634b3 | screen_failed | S2 -398961 % S4 -1867477 % S6 -848853 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | a9cf74379cb1 | screen_failed | S2 -326917 % S4 -1530252 % S6 -715499 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | c51bc46c87ec | screen_failed | S2 -457132 % S4 -2139767 % S6 -972621 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 8f5f7f23a3bc | screen_failed | S2 -436 % S4 -2039 % S6 -953 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 5d38a161c112 | screen_failed | S2 -151 % S4 -709 % S6 -339 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 9fd5220acf50 | screen_failed | S2 -11 % S4 -49 % S6 -23 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 84d83c3965b5 | screen_failed | S2 -313358 % S4 -1466782 % S6 -685857 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 77ef32f1290f | screen_failed | S2 -6247 % S4 -29241 % S6 -13291 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 37bfd1eb992c | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 9446694c3de7 | screen_failed | S2 -319652 % S4 -1496243 % S6 -699628 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | a8b98fc12701 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 4872e270034b | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | ebba5259b8ed | screen_failed | S2 -1 % S4 -5 % S6 -5 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 50138b565748 | screen_failed | S2 -52992 % S4 -248049 % S6 -116372 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 685bf25f3f69 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 5d4769f17329 | screen_failed | S2 -305977 % S4 -1432231 % S6 -664107 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 4ff809282f1a | screen_failed | S2 -142 % S4 -663 % S6 -357 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | dcabe77715b6 | screen_failed | S2 -35 % S4 -166 % S6 -75 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 30918433eeab | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 227d4c238928 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 0d7c88c9d649 | screen_failed | S2 -385450 % S4 -1804235 % S6 -820107 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | e67d803b88ef | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | b87eb822deef | screen_failed | S2 -459633 % S4 -2151472 % S6 -977941 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | a185508530ef | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 7d62048f62b6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | e7a2d1b7f96b | screen_failed | S2 -51 % S4 -240 % S6 -109 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 918433e903b0 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 114b33f11c12 | screen_failed | S2 -373 % S4 -1746 % S6 -809 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 1c5e51988797 | screen_failed | S6 -17904 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 6973f1b8167a | screen_failed | S2 -1432 % S4 -6705 % S6 -3136 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | e21145bb22d9 | screen_failed | S2 -7 % S4 -34 % S6 -16 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-054 | 48 | 0.46 | 3.81 | c0045 | 0/6 |
| c0050 | uct-076 | 48 | 7.59 | 7.59 | c0055 | 0/6 |
| c0100 | uct-131 | 48 | 1.91 | 3.57 | c0141 | 0/6 |

149 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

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
| S2 | 12 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 12 % |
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
| wall time | 3194 s |
| model calls | 60 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3170 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20993 s |
| simulation wall time | 3192 s |
| screening simulations | 2112 |
| screening wall time | 1888 s |
| value sizing wall time | 1107 s |
| designs proposed / invalid / duplicate | 178 / 0 / 0 |
| structures / passed the screen | 178 / 4 |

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
