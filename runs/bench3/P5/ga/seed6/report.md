# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/ga/seed6`. Stop reason: **sim_budget**. Selected design: **c0006** (ga-249).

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
| 1 | 1 | ga-001 | new_topology | 835b235dec51 | screen_failed | S2 -135 % S4 -896 % S6 -296 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | eb3c5094776e | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 977946b9a845 | screen_failed | S2 -87 % S4 -578 % S6 -191 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | b9ddbcab0fc0 | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 8ce09a646ffa | screen_failed | S2 -24976 % S4 -166507 % S6 -54950 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | eec1254b9e8d | screen_failed | S2 -186 % S4 -1167 % S6 -449 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | fa6c7b10f333 | screen_failed | S2 -48070 % S4 -320466 % S6 -118526 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 2e1314fe97a6 | screen_failed | S2 -151 % S4 -1008 % S6 -368 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 19ef87fe298f | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | f5390652b735 | screen_failed | S2 -1 % S4 -6 % S6 -28 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 8990a4f265a9 | screen_failed | S2 3 % S4 -25 % S6 2 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | e64f6a68fe9a | screen_failed | S2 -81508 % S4 -543383 % S6 -184224 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 99f74d8f3f65 | screen_failed | S2 -229 % S4 -1523 % S6 -538 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 7c9778e82936 | screen_failed | S2 -4 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 7451e5b03789 | screen_failed | S2 4 % S4 -26 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 5db2caca19d5 | screen_failed | S2 -85160 % S4 -567732 % S6 -193024 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | a089cedae759 | screen_failed | S2 -13 % S4 -80 % S6 -28 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | a40012984c8c | screen_failed | S2 -20 % S4 -138 % S6 -49 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | e3d151ef7997 | screen_failed | S2 -122570 % S4 -817134 % S6 -269657 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | cbfb1ee50edc | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | fa7265e2357b | screen_failed | S2 -85 % S4 -568 % S6 -187 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | de86c0aca2d4 | screen_failed | S2 -9 % S4 -61 % S6 -20 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 887077a53320 | screen_failed | S2 3 % S4 -31 % S6 2 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 28f22a3954d2 | screen_failed | S2 -10 % S4 -65 % S6 -22 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 20421bdd57ac | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | f50b50b4e5f0 | screen_failed | S2 -4 % S4 -46 % S6 -12 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 1cbfc5e3989b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 01390eabf6e1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 1657ff236c3a | screen_failed | S2 -143670 % S4 -957803 % S6 -316075 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 797ce710af50 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 6a519155abb7 | screen_failed | S2 -4 % S4 -33 % S6 -10 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 0739275eccf4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 9327dd584261 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 09d486f187c6 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 7abae0280672 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 079c49e7029c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 6fb26db9fc1b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 26b067583ccd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 7f73ec33819f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 1e4f8169ac17 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | db0294482913 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | ff87dc5b6af4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 210c6682f88c | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | b058e00d537b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 6cf9749099fd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 5d146c3e72e3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 9ca08db30718 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | ab14b6430d53 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | a72a559f4363 | screen_failed | S2 0 % S4 0 % S6 -18 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | e099cb0e0cfb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | a055ec0902dc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 93ee97c5e97a | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 9053c34a31c9 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | a60ec2a02f7e | screen_failed | S2 -0 % S4 -2 % S6 -4 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 00753ee23102 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | f36f41e5289d | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 2efb6af491d5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 07cf11fb030e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 8ab5b73a34be | screen_failed | S2 -860 % S4 -5734 % S6 -2000 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 27e95be613e7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 94383aa3de9a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 358266fba212 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 606b9f404308 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | b49890b16af5 | screen_failed | S2 -1 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 772cec3b4283 | screen_failed | S2 -5961 % S4 -39739 % S6 -13826 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | cc4029ef272b | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 2055d5ae4cd9 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | ee20cb1a57fd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 9d746db2d9b0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | e7b02ae51c5c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 434eaa030314 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 33f1e5be70e5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 5db458eb1c7f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | a7d303d56e10 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 927f24d236c0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 99eafcdb7233 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 36bcc85d8c6e | screen_failed | S2 -141179 % S4 -941192 % S6 -310593 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | ca7e841cf742 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 673ca444885d | screen_failed | S2 -0 % S4 1 % S6 -0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 146dcf507d52 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | c8b88bb76936 | screen_failed | S2 -4 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 5e4ae50b11a2 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 50ff51765568 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 95d775a1ef4f | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | a1281873750e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | bf741e1ec76f | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 2418971b8737 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 3b2b60f03e2f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | cecf83c7a9ca | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 0638739f22da | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 6b59a1963db9 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | e93e72befb32 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 1b5193e03968 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | bb1926e00bef | screen_failed | S2 1 % S4 4 % S6 12 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 0468e5f86c5d | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | a4d9cd7b98d6 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 6920a5b68943 | screen_failed | S2 -1 % S4 -5 % S6 -28 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | dc94fc753828 | screen_failed | S2 1 % S4 3 % S6 6 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 8cb0f5087d7b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 3e3eb2835d94 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | bfe9cf645c08 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 97ed01b5c7fc | screen_failed | S2 1 % S4 3 % S6 8 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | b5bf70b32f39 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 4f23da737427 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | f92b64bfb95e | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 15451e9ba74d | screen_failed | S2 -113153 % S4 -754352 % S6 -256375 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 794063a7a3f8 | screen_failed | S2 1 % S4 3 % S6 -1 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 5e71c1157ddc | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 5df1532967ab | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | fcc248f3aef2 | screen_failed | S2 0 % S4 3 % S6 6 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 36cbc2e48b4e | screen_failed | S2 -0 % S4 -16 % S6 -11 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 31f3d6cd673c | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 507b065ee1d5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | da6c7b6acf2a | screen_failed | S2 1 % S4 4 % S6 7 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 246b18c7626b | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | f3088cc2c488 | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | cfa909d395d2 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 65a54b3c2201 | screen_failed | S2 1 % S4 4 % S6 7 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 91f776f298ce | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 522a8f261a6d | screen_failed | S2 1 % S4 3 % S6 8 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 54dfd8c5a3c8 | screen_failed | S2 0 % S4 3 % S6 10 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 431209ecf815 | screen_failed | S2 1 % S4 4 % S6 10 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 07919c91df39 | screen_failed | S2 1 % S4 4 % S6 13 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | f8f3a85ef4bf | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 4edf95a4eba4 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 3b6e472fe1ef | screen_failed | S2 0 % S4 3 % S6 14 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 1406463f5b32 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 02f3b1a24701 | screen_failed | S2 0 % S4 1 % S6 5 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 46c6640e98c3 | screen_failed | S2 -101721 % S4 -678141 % S6 -230504 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 351e1df407e1 | screen_failed | S2 1 % S4 3 % S6 -10 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 0d47dfe5c851 | screen_failed | S2 0 % S4 3 % S6 6 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 3a3684b9fed3 | screen_failed | S2 1 % S4 4 % S6 8 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | ca9d6580574d | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 3e00ff2f3dac | screen_failed | S2 1 % S4 3 % S6 5 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 044242ecb883 | screen_failed | S2 0 % S4 1 % S6 5 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | f041d4131027 | screen_failed | S2 1 % S4 4 % S6 7 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 24bf35a6416e | screen_failed | S2 1 % S4 4 % S6 10 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 96072a7d8cfa | screen_failed | S2 1 % S4 4 % S6 7 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 23dd785f3975 | screen_failed | S2 1 % S4 5 % S6 8 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 2ed701f13cc3 | screen_failed | S2 -0 % S4 -0 % S6 -12 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 2abb89fb25ec | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | d9295e6891b5 | screen_failed | S2 -1 % S4 -25 % S6 -3 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 0c72d9fded34 | screen_failed | S2 1 % S4 4 % S6 10 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 4bba6e7941e7 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 6377fc324cd7 | screen_failed | S2 1 % S4 3 % S6 8 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | c06f12fc0942 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 27564ca35b67 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 370e5d4e6739 | screen_failed | S2 -7 % S4 -49 % S6 -29 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | f78fdc4f5870 | screen_failed | S2 0 % S4 2 % S6 8 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | c29e5eb01efa | screen_failed | S2 0 % S4 3 % S6 7 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 01cb4b5fa568 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | a9b3f88acb17 | screen_failed | S2 1 % S4 4 % S6 7 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 939d2d298f8e | screen_failed | S2 1 % S4 4 % S6 10 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | e5820e6c0cce | screen_failed | S2 0 % S4 2 % S6 4 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 4cbd1e5ece6a | screen_failed | S2 1 % S4 6 % S6 10 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | a2786eb29331 | screen_failed | S2 1 % S4 4 % S6 8 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | c689275fe11c | screen_failed | S2 1 % S4 2 % S6 -3 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 3928d4e09e7d | screen_failed | S2 1 % S4 3 % S6 7 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 9684d4de43a0 | screen_failed | S2 0 % S4 1 % S6 5 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 97b7b0aa4aca | screen_failed | S2 0 % S4 1 % S6 3 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | c41d1e1a5009 | screen_failed | S2 -3 % S4 -23 % S6 -1 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 8a5624d94dd2 | screen_failed | S2 0 % S4 3 % S6 3 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | a97c04644dfd | screen_failed | S2 1 % S4 4 % S6 10 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | ccee5c741452 | screen_failed | S2 1 % S4 3 % S6 4 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | bd6ef8b0514e | screen_failed | S2 1 % S4 2 % S6 8 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | 15b661526750 | screen_failed | S2 -30 % S4 -208 % S6 -70 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 2e55c2eab733 | screen_failed | S2 1 % S4 6 % S6 9 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 9a894047a268 | screen_failed | S2 1 % S4 3 % S6 13 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | d9f6ff38138c | screen_failed | S2 1 % S4 4 % S6 7 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | a68adf0a0dcb | screen_failed | S2 1 % S4 2 % S6 -6 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | eac9c6a5931d | screen_failed | S2 -117877 % S4 -785849 % S6 -267082 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 84baebfde933 | screen_failed | S2 0 % S4 1 % S6 4 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | c44cdd67f781 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 1e9ebbf26dee | screen_failed | S2 1 % S4 9 % S6 6 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | 58a77247b9e4 | screen_failed | S2 1 % S4 6 % S6 7 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 34e9d119ad17 | screen_failed | S2 1 % S4 6 % S6 4 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | 0e6159d9c10b | screen_failed | S2 -117520 % S4 -783467 % S6 -266252 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | 01bfc203db1f | screen_failed | S2 0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | 96aa68c8ae54 | screen_failed | S2 1 % S4 6 % S6 5 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | ae2b38665dbc | screen_failed | S2 1 % S4 3 % S6 8 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | ff979e074fc8 | screen_failed | S2 1 % S4 -0 % S6 0 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | 04c812998c1e | screen_failed | S2 1 % S4 9 % S6 6 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | bf5e1c1911d8 | screen_failed | S2 1 % S4 2 % S6 5 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | 3e9a7b0f8572 | screen_failed | S2 1 % S4 6 % S6 10 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | 6db67bcc90ad | screen_failed | S2 -27139 % S4 -180928 % S6 -59704 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 7f755cded09b | screen_failed | S2 1 % S4 6 % S6 8 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | 30f3bec435fd | screen_failed | S2 1 % S4 4 % S6 8 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | e81df31d7fb4 | screen_failed | S2 1 % S4 6 % S6 9 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | 15f6aa4e4b6c | screen_failed | S2 1 % S4 6 % S6 9 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | d85636425a2e | screen_failed | S2 -86980 % S4 -579869 % S6 -200463 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | 1171c9f0958d | screen_failed | S2 1 % S4 3 % S6 4 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | 49253a511103 | screen_failed | S2 1 % S4 6 % S6 8 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 25aa3984ad11 | screen_failed | S2 1 % S4 6 % S6 8 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | c2573a787758 | screen_failed | S2 1 % S4 0 % S6 1 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | edcc19ffb1e4 | screen_failed | S2 1 % S4 4 % S6 7 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | 2ac030cfcc60 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | a1b42b95488a | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | 754a9706e50e | screen_failed | S2 1 % S4 6 % S6 8 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | 00945a031f1e | screen_failed | S2 1 % S4 7 % S6 5 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | 841254ff6684 | screen_failed | S2 -4 % S4 -27 % S6 -8 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 0deda965f38a | screen_failed | S2 -67170 % S4 -447800 % S6 -165136 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | 9ba148fbcf7e | screen_failed | S2 1 % S4 9 % S6 6 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | 9d0b897a9bcc | screen_failed | S2 3 % S4 11 % S6 9 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | 2be51723ff97 | screen_failed | S2 1 % S4 3 % S6 5 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | b9d9c7cb9076 | screen_failed | S2 4 % S4 18 % S6 4 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | 50ae84aa9e46 | screen_failed | S2 0 % S4 2 % S6 12 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | 597f472f8847 | screen_failed | S2 -0 % S4 -2 % S6 -14 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | d76fa4324eb8 | screen_failed | S2 1 % S4 7 % S6 5 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | 4b51d4f02e01 | screen_failed | S2 2 % S4 9 % S6 8 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | 1bfd4fd408ae | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 8ee2f076f6f2 | screen_failed | S2 -10 % S4 -74 % S6 -31 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | 66687baca07c | screen_failed | S2 1 % S4 7 % S6 6 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | ae7b70512890 | screen_failed | S2 1 % S4 6 % S6 5 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | 2cd293e9ae1e | screen_failed | S2 -2 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | 6bc6be486c7e | screen_failed | S2 1 % S4 0 % S6 1 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | 4c928a4397b4 | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | fdfb0d5067ff | screen_failed | S2 -4 % S4 -26 % S6 -5 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | 8b9e7b064d05 | screen_failed | S2 4 % S4 3 % S6 21 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | da0198437ed0 | screen_failed | S2 -119497 % S4 -796644 % S6 -270985 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | 1d0fbc1978e0 | screen_failed | S2 1 % S4 -0 % S6 0 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | 3465faa79eb1 | screen_failed | S2 1 % S4 5 % S6 10 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | 9bc68ae19d4d | screen_failed | S2 2 % S4 11 % S6 5 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | 39f7af9fbe4f | screen_failed | S2 5 % S4 18 % S6 5 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | d8603d00d3bd | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | 87199c8ebe3b | screen_failed | S2 20 % S4 2 % S6 6 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | 83b513991378 | screen_failed | S2 5 % S4 20 % S6 4 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | 035e6763d85d | screen_failed | S2 3 % S4 10 % S6 10 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | e0b3c7cde98a | screen_failed | S2 1 % S4 8 % S6 8 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | 39e498038e55 | screen_failed | S2 15 % S4 42 % S6 33 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | 8b0e6f2bd2d3 | screen_failed | S2 2 % S4 8 % S6 9 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | 84dde0870854 | screen_failed | S2 2 % S4 11 % S6 1 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | bff816f1726a | screen_failed | S2 4 % S4 15 % S6 6 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | fd33bde66e72 | screen_failed | S2 5 % S4 19 % S6 20 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | 2d76eca69f62 | screen_failed | S2 1 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | 3bcc101ca9cb | screen_failed | S2 5 % S4 18 % S6 5 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | 68bd39e1f350 | screen_failed | S2 -68103 % S4 -454022 % S6 -167399 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 6d6a3850f077 | screen_failed | S2 5 % S4 19 % S6 8 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | c28c60b00a05 | screen_failed | S2 6 % S4 21 % S6 6 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | 2daaacbae3ee | screen_failed | S2 -3 % S4 -22 % S6 -1 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | 7330682c93c8 | screen_failed | S2 1 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | b396f210c27e | screen_failed | S2 4 % S4 5 % S6 27 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | 3098152993c2 | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | 48ad86c8fd74 | screen_failed | S2 3 % S4 12 % S6 0 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | 7b4362853651 | screen_failed | S2 1 % S4 0 % S6 1 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | 6322423e3e78 | screen_failed | S2 -119834 % S4 -798892 % S6 -271761 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | 12a682d00af2 | screen_failed | S2 0 % S4 -13 % S6 -2 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | 8e5dc81a14fa | screen_failed | S2 3 % S4 8 % S6 30 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | 5de7c6459d1f | screen_failed | S2 -4 % S4 -24 % S6 3 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | f38d82b2dbe5 | evaluated | S2 92 % S4 271 % S6 260 % | c0001 | 0/6 | 5.34 | underpower / overvoltage / ripple |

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
| 81 | 1 | 0 | - |
| 82 | 1 | 0 | - |
| 83 | 1 | 0 | - |
| 84 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-249 | 8 | 5.34 | 8.25 | c0006 | 0/6 |

10 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0006**: ga-249 (origin size, topology f38d82b2dbe5)

```
C1 C pzn out 5.23e-10
C2 C pzn n5 1.33e-08
R1 R 0 n5 2.11e+06
D1 D pzn 0 DSCH
D2 D 0 pzn DSCH
D3 D pzn n5 DSCH
C3 C pzn n1 3.65e-08
D4 D n1 0 DSI
D5 D pzp out DSCH
R2 R 0 n5 4.06e+06
C4 C pzp n5 2.47e-05
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.2 | 3.07 | 2.95e+03 | 0.00264 | 8.15 | 13.1 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 0.914 | 2.58 | 2.44e+03 | 0.00281 | 11.4 | 17.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 3.45 | 7.37 | 7.13e+03 | 0.00166 | 8.37 | 25 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 0.832 | 2.01 | 1.96e+03 | 0.00384 | 1.21 | 2.84 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.24 | 3.11 | 3.01e+03 | 0.00327 | 6.03 | 10.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.1 | 2.8 | 2.88e+03 | 0.00278 | 7.13 | 11.7 | **FAIL** | ok | **FAIL** | ok | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.871 | 2.21 | 2.12e+03 | 0.00343 | 2.97 | 5.41 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.22 | 3.23 | 3.08e+03 | 0.00209 | 13 | 19.9 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| H3 | 5.59 | 8.94 | 6.24e+03 | 0.00157 | 3.53 | 27.5 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 0.905 | 2.58 | 2.72e+03 | 0.00279 | 9.32 | 17.4 | **FAIL** | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0006: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.2 | >= 1.8 | -0.33 |
| search | S1 | ripple | 2.95 | <= 0.02 | -146.49 |
| search | S2 | vout_min | 0.914 | >= 1.8 | -0.49 |
| search | S2 | ripple | 2.44 | <= 0.02 | -121.08 |
| search | S3 | vout_max | 7.37 | <= 3.6 | -1.05 |
| search | S3 | ripple | 7.13 | <= 0.02 | -355.73 |
| search | S4 | vout_min | 0.832 | >= 1.8 | -0.54 |
| search | S4 | ripple | 1.96 | <= 0.02 | -96.86 |
| search | S5 | vout_min | 1.24 | >= 1.8 | -0.31 |
| search | S5 | ripple | 3.01 | <= 0.02 | -149.74 |
| search | S6 | vout_min | 1.1 | >= 1.8 | -0.39 |
| search | S6 | ripple | 2.88 | <= 0.02 | -143.07 |
| search | S6 | settled | 0.01 | <= 0.01 | -0.00 |
| heldout | H1 | vout_min | 0.871 | >= 1.8 | -0.52 |
| heldout | H1 | ripple | 2.12 | <= 0.02 | -105.12 |
| heldout | H2 | vout_min | 1.22 | >= 1.8 | -0.32 |
| heldout | H2 | ripple | 3.08 | <= 0.02 | -152.89 |
| heldout | H2 | settled | 0.0106 | <= 0.01 | -0.06 |
| heldout | H3 | vout_max | 8.94 | <= 3.6 | -1.48 |
| heldout | H3 | ripple | 6.24 | <= 0.02 | -310.95 |
| heldout | H4 | vout_min | 0.905 | >= 1.8 | -0.50 |
| heldout | H4 | ripple | 2.72 | <= 0.02 | -135.02 |
| heldout | H4 | settled | 0.0135 | <= 0.01 | -0.35 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2266 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3210 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14870 s |
| simulation wall time | 2263 s |
| screening simulations | 2982 |
| screening wall time | 2007 s |
| value sizing wall time | 49 s |
| designs proposed / invalid / duplicate | 249 / 0 / 0 |
| structures / passed the screen | 249 / 1 |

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
