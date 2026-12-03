# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/ga/seed10`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 526a96f97e82 | screen_failed | S2 -165039 % S4 -775682 % S6 -372783 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | a8ea649415ba | screen_failed | S2 -785797 % S4 -3693246 % S6 -1760575 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 0f96626eab80 | screen_failed | S2 -501348 % S4 -2356337 % S6 -1141404 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | b4c941d14ef0 | screen_failed | S2 -1072 % S4 -5038 % S6 -2359 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 78924b7e5f57 | screen_failed | S2 -1362 % S4 -6403 % S6 -3031 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | a93d2e70cbcf | screen_failed | S2 12 % S4 -68 % S6 -33 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 70b8bb7da8b9 | screen_failed | S2 -938499 % S4 -4410946 % S6 -2064698 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 5cf0f9c0290c | screen_failed | S2 -7 % S4 -31 % S6 -49 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e34acff509fa | screen_failed | S2 -55 % S4 -255 % S6 -120 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | b83984dceef8 | screen_failed | S2 -458962 % S4 -2157123 % S6 -1057595 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 5630656b8c77 | screen_failed | S2 -1263 % S4 -5922 % S6 -2777 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | af881071232c | screen_failed | S2 -167 % S4 -786 % S6 -373 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 60764f387a88 | screen_failed | S2 -738001 % S4 -3468605 % S6 -1636080 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | b2ab1c083c0b | screen_failed | S2 -1384 % S4 -6481 % S6 -3126 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 7686cc29588d | screen_failed | S2 -930399 % S4 -4372876 % S6 -2046878 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 0468aa199a4b | screen_failed | S2 135 % S4 -17 % S6 178 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 5b828a92057c | screen_failed | S2 -43 % S4 -199 % S6 -94 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 6e63c0aef55e | screen_failed | S2 -12 % S4 -56 % S6 -30 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 0d18abc7cf40 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 85a0c87fd5f3 | screen_failed | S2 1 % S4 3 % S6 -1 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 398eddef06c5 | screen_failed | S2 -46 % S4 -205 % S6 -104 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 44c3e1286a8d | screen_failed | S2 1 % S4 3 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 19504e3f8227 | screen_failed | S2 -13 % S4 -66 % S6 -29 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 766cec373ac8 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | c49952f06df5 | screen_failed | S2 -32 % S4 -149 % S6 -105 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 1215bcc73b07 | screen_failed | S2 -10 % S4 -42 % S6 -25 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 0c59f484558f | screen_failed | S2 -6 % S4 -26 % S6 -15 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 107f63d51524 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 2c230936f95e | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | c3fc3a100870 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | d0b28c496b5e | screen_failed | S2 -12 % S4 -55 % S6 -27 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | eaa34292a8b7 | screen_failed | S2 137 % S4 -3 % S6 197 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 621430159f2d | screen_failed | S2 1 % S4 3 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 24d91f2daa03 | screen_failed | S2 -15 % S4 -69 % S6 -34 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 0c460023976e | screen_failed | S2 -10 % S4 -38 % S6 -22 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | de1cd68cdee9 | screen_failed | S2 -6 % S4 -28 % S6 -45 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | ac330fc2c38e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | d24c42664fd4 | screen_failed | S2 -811717 % S4 -3815071 % S6 -1808750 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | fcb6cfdfc77a | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | a8166e08218b | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 32ddbdd6c042 | screen_failed | S2 -20 % S4 -90 % S6 -47 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 2d348a9848d5 | screen_failed | S2 -5 % S4 -24 % S6 -13 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | aae08cd41333 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 1c63ec749e53 | screen_failed | S2 40 % S4 -68 % S6 -16 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 0cb854b68110 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | fb7537cd1ba0 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 05bad07efbb4 | screen_failed | S2 -3174 % S4 -14919 % S6 -6986 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 56d1047144b8 | screen_failed | S2 -14 % S4 -58 % S6 -30 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 5fd25329e27e | screen_failed | S2 0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 0ba1e279f59a | screen_failed | S2 0 % S4 1 % S6 -1 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | e1cafda8b74b | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | fca420d84db7 | screen_failed | S2 2 % S4 6 % S6 2 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 5f5099e97600 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 4a46403fa995 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 25435f2c4973 | screen_failed | S2 0 % S4 2 % S6 -1 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 42c958b664c6 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 927b4e726091 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 26600fc82a7e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 6de956fc7e4f | screen_failed | S2 1 % S4 1 % S6 -1 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | de6f9f0f8a57 | screen_failed | S2 -0 % S4 0 % S6 -2 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 5dc5980bc493 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | a4d418ca451b | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | ea269bcb42cc | screen_failed | S2 0 % S4 2 % S6 -1 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | e9daea48eb7b | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 90a2fd7c2d52 | screen_failed | S2 2 % S4 7 % S6 2 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 2e42c2f9c1ef | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 97fcf3110fc7 | screen_failed | S2 -0 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 443cd453aeca | screen_failed | S2 -11 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | d7647d2ae42b | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | faabbb8eb3ff | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 7f912db349a2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 83c7a6f04706 | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 656961a87ebf | screen_failed | S2 -8 % S4 -34 % S6 -18 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 2aaa4ff6f333 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 3e22aadfa464 | screen_failed | S2 -2 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | c19801bea909 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 24f8a342dc1c | screen_failed | S2 2 % S4 7 % S6 4 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 3adf0dae45bf | screen_failed | S2 0 % S4 1 % S6 -2 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | e507e243776c | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 74e9637c31d1 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | dca7d3909cfe | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | de6b390e1717 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | fcf971919c45 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | fc1b47bc6f50 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 94f012f8997f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | f845c7bae26f | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 3ea7a8ce4cdf | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | f70c60b69204 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | b68c3669d794 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 8f6add77218a | screen_failed | S2 -15 % S4 -74 % S6 -34 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 1e5e7c56a6b8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 57a8ee407637 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 68b9fbd6fc70 | screen_failed | S2 0 % S4 2 % S6 -1 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | e314cc58dd50 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 83c13c84f6d5 | screen_failed | S2 2 % S4 5 % S6 1 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | c1821e795307 | screen_failed | S2 1 % S4 4 % S6 3 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | d6ba8c0d39f9 | screen_failed | S2 -1 % S4 -6 % S6 -6 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | bdbdf2052373 | screen_failed | S2 3 % S4 10 % S6 7 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 39f601eceac3 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | f474436e519a | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | a4da0d56f5d2 | screen_failed | S2 7 % S4 20 % S6 13 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 176dc3d740af | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | e7804f496975 | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | dc8ceb134985 | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | ab9f514db7db | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | a332a40a8002 | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | e2dd391dfd90 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 43a5f01ea28f | screen_failed | S2 -137472 % S4 -646121 % S6 -311766 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | be941f0d97b5 | screen_failed | S2 1 % S4 4 % S6 3 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 88c1e47162eb | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 6b666fea58e7 | screen_failed | S2 7 % S4 20 % S6 12 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 11f97fcc01e2 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 847295527cbf | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 019de5664e6b | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 705e3245e97c | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 9a96b3786f39 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | ca40e6a8f16d | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 8f16312a6d2e | screen_failed | S2 3 % S4 8 % S6 4 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 58662d8337c6 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 00b07e1cb821 | screen_failed | S2 -5 % S4 -21 % S6 -10 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 785cb13ef518 | screen_failed | S2 4 % S4 13 % S6 8 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 023edc376163 | screen_failed | S2 3 % S4 11 % S6 6 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 0f992f3f6d08 | screen_failed | S2 -204018 % S4 -958884 % S6 -437111 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 9bbc18010150 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | a84002e8d016 | screen_failed | S2 2 % S4 7 % S6 4 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 8fde062c8f58 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | b2534ece3b14 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | af054fde1eb1 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 1697e4f376c4 | screen_failed | S2 5 % S4 16 % S6 10 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | bb1109953127 | screen_failed | S2 3 % S4 10 % S6 7 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | b72d25e89e7b | screen_failed | S2 5 % S4 14 % S6 9 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 314e64f68fb7 | screen_failed | S2 -6 % S4 -36 % S6 -14 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 2ffbaa2640d6 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | be802502114a | screen_failed | S2 2 % S4 0 % S6 2 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 7ebb5a8f0cbc | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 47b4b0dd2221 | screen_failed | S2 3 % S4 10 % S6 7 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 295635f8a920 | screen_failed | S2 -10 % S4 -49 % S6 -22 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 5d4a5f15192d | screen_failed | S2 2 % S4 7 % S6 5 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | c16022885e32 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 970a4b7a7971 | screen_failed | S2 6 % S4 18 % S6 11 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 199b9e7d10a4 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 8bdf35a094f1 | screen_failed | S2 11 % S4 35 % S6 23 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 3e7f2c60daaf | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | a800a50f0edd | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | ff7dc08b6302 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 23be0b5ed47e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | f5a952d18f1b | screen_failed | S2 10 % S4 31 % S6 21 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | e33bc9ed0028 | screen_failed | S2 11 % S4 33 % S6 22 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 147b7a94ac78 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 8bd2636cf638 | screen_failed | S2 5 % S4 15 % S6 9 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | cfa5444cff32 | screen_failed | S2 -889772 % S4 -4181930 % S6 -1976911 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 31d3bbb4ec5a | screen_failed | S2 -836203 % S4 -3930154 % S6 -1857965 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 56d33966676f | screen_failed | S2 4 % S4 13 % S6 9 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 9cb46019b58d | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | efee89ea2f33 | screen_failed | S2 5 % S4 16 % S6 11 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 092598de0964 | screen_failed | S2 -0 % S4 1 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 01c3d3312c08 | screen_failed | S2 4 % S4 14 % S6 9 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 8175a0f52a72 | screen_failed | S2 13 % S4 41 % S6 28 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | cfa41a935ac3 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | c5e1bb5a13a1 | screen_failed | S2 1 % S4 4 % S6 3 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 07eb6f325246 | screen_failed | S2 1 % S4 -14 % S6 3 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | ebeeef66a225 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 03378a4ddb93 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | a8abf3672019 | screen_failed | S2 5 % S4 15 % S6 10 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | 557c297273fb | screen_failed | S2 1 % S4 -0 % S6 1 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | 868b00a5e933 | screen_failed | S2 11 % S4 29 % S6 23 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 95fc50859b86 | screen_failed | S2 1 % S4 3 % S6 3 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 7c2e5a0ed90a | screen_failed | S2 7 % S4 20 % S6 13 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 397443618f54 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | e1f886b0702e | screen_failed | S2 4 % S4 8 % S6 8 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | 7d8272ce6b33 | screen_failed | S2 -2 % S4 -27 % S6 -4 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | faf831e794da | screen_failed | S2 -1 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | bd82cf1bac86 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 9fb492ce682f | screen_failed | S2 10 % S4 30 % S6 20 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | 07ae8b300849 | screen_failed | S2 14 % S4 42 % S6 29 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | e74c012acd57 | screen_failed | S2 11 % S4 38 % S6 24 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | a2f320c7d9e6 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | 7d3dec31f4b0 | screen_failed | S2 1 % S4 5 % S6 24 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | d543dbdb273b | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | c71a99869dc7 | screen_failed | S2 4 % S4 11 % S6 7 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | d736ee304da2 | screen_failed | S2 11 % S4 28 % S6 22 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | 64e0e627ce7e | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 23c3fb24d038 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | 0682fe232d4b | screen_failed | S2 -3 % S4 -19 % S6 -7 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | e5e46dba6656 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | e0d9ac02105f | screen_failed | S2 9 % S4 29 % S6 19 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | e97049e7654b | screen_failed | S2 5 % S4 16 % S6 11 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | af6c64715a29 | screen_failed | S2 -327 % S4 -1538 % S6 -720 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | bd46af2235fc | screen_failed | S2 0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 11769710b4d6 | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | 196cf776d949 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | 68e4461c1361 | screen_failed | S2 5 % S4 15 % S6 11 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 5af23936a764 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | 2afa3844801e | screen_failed | S2 12 % S4 37 % S6 25 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | fba53b71ed45 | screen_failed | S2 6 % S4 25 % S6 21 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | 14891091da1e | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | e85d5733ece6 | screen_failed | S2 11 % S4 28 % S6 -12 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | 35fdc01d5b1d | screen_failed | S2 9 % S4 27 % S6 17 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | 2d867a9839c2 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | 9f513c6f2915 | screen_failed | S2 12 % S4 38 % S6 24 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 1e58d7bb7356 | screen_failed | S2 8 % S4 24 % S6 17 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | 9e2c0eedf5c4 | screen_failed | S2 10 % S4 29 % S6 21 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | df76204fb7ca | screen_failed | S2 2 % S4 6 % S6 5 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | e6f12e70ec14 | screen_failed | S2 8 % S4 29 % S6 18 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | c5d09bc6c3f9 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | d98663d0cdca | screen_failed | S2 1 % S4 4 % S6 3 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | 0f97d46f539d | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | d5539b293974 | screen_failed | S2 10 % S4 29 % S6 21 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | b9d38869d1b3 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | 750d457115df | screen_failed | S2 5 % S4 14 % S6 9 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | b0316d8fda88 | screen_failed | S2 1 % S4 3 % S6 3 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | 36365c109c18 | screen_failed | S2 11 % S4 39 % S6 25 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | f10ae75e49fc | screen_failed | S2 5 % S4 15 % S6 9 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | 223d4eeea689 | screen_failed | S2 8 % S4 29 % S6 18 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | c00af011c691 | screen_failed | S2 1 % S4 8 % S6 3 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | 2bb73e2e77b1 | screen_failed | S2 9 % S4 33 % S6 21 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 308c5ba416d1 | screen_failed | S2 2 % S4 8 % S6 6 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | cc1693cca1f1 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | 5cc20f7e734c | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | 290ea7f8e6e1 | screen_failed | S2 -1 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | 4d7af8fa9402 | screen_failed | S2 4 % S4 11 % S6 8 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | a33f9369955d | screen_failed | S2 10 % S4 30 % S6 21 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | 605c685ed2eb | screen_failed | S2 0 % S4 -18 % S6 -1 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | e01266edae4c | screen_failed | S2 11 % S4 32 % S6 22 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | 7b6460660cd2 | screen_failed | S2 13 % S4 39 % S6 26 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | d5f404b28d1f | screen_failed | S2 -17 % S4 -73 % S6 -36 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | a6c9caa49567 | screen_failed | S2 10 % S4 28 % S6 22 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | 7055d81272e0 | screen_failed | S2 7 % S4 27 % S6 17 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | 54926acb35fa | screen_failed | S2 7 % S4 21 % S6 15 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | dbb6ee125336 | screen_failed | S2 -4 % S4 -18 % S6 -9 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | 8aa9274ad37e | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | cfad0cfb760c | screen_failed | S2 5 % S4 1 % S6 9 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | 83d01a3bcec4 | screen_failed | S2 -2 % S4 -7 % S6 -2 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | 8a30beea9060 | screen_failed | S2 13 % S4 41 % S6 29 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | b7600fd8bec2 | screen_failed | S2 2 % S4 7 % S6 5 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | cf402f168cf6 | screen_failed | S2 -37177 % S4 -174736 % S6 -88031 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 6dc8206e741c | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | 3cbe141e8c25 | screen_failed | S2 12 % S4 36 % S6 25 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | e5d13e7bc634 | screen_failed | S2 13 % S4 41 % S6 27 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | 1cb1843810a0 | screen_failed | S2 4 % S4 -5 % S6 8 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | 133aca8b4aab | screen_failed | S2 -22 % S4 -100 % S6 -49 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | c0504973b272 | screen_failed | S2 14 % S4 43 % S6 30 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | 5221baf52d42 | screen_failed | S2 11 % S4 33 % S6 23 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | 1d058d32e997 | screen_failed | S2 13 % S4 38 % S6 27 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | faed77c1067e | screen_failed | S2 12 % S4 35 % S6 24 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | 1d8518423a62 | screen_failed | S2 4 % S4 11 % S6 9 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | 40ce88c13306 | screen_failed | S2 -909825 % S4 -4276180 % S6 -2001616 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | 38f9d7d895b4 | screen_failed | S2 4 % S4 14 % S6 9 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | a5dd250ef68c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 84 | 1 | ga-250 | new_topology | 5726b6e59c35 | screen_failed | S2 14 % S4 42 % S6 30 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

1 designs evaluated on the search conditions, 0 distinct structures (excluding the reference).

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
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |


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
| search | S1 | vout_min | 3.33 | >= 4.5 | -0.26 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S1 | settled | 0.0603 | <= 0.02 | -2.02 |
| search | S2 | vout_min | 3.18 | >= 4.5 | -0.29 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | settled | 0.0507 | <= 0.02 | -1.54 |
| search | S3 | vout_max | 7.13 | <= 5.5 | -0.30 |
| search | S3 | ripple | 0.11 | <= 0.05 | -1.20 |
| search | S3 | settled | 0.139 | <= 0.02 | -5.96 |
| search | S4 | vout_min | 2.21 | >= 4.5 | -0.51 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0424 | <= 0.02 | -1.12 |
| search | S5 | vout_min | 3.4 | >= 4.5 | -0.24 |
| search | S5 | ripple | 0.0833 | <= 0.05 | -0.67 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | settled | 0.0993 | <= 0.02 | -3.97 |
| search | S6 | vout_min | 2.81 | >= 4.5 | -0.37 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | settled | 0.032 | <= 0.02 | -0.60 |
| heldout | H1 | vout_min | 2.49 | >= 4.5 | -0.45 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.0467 | <= 0.02 | -1.33 |
| heldout | H2 | vout_min | 3.78 | >= 4.5 | -0.16 |
| heldout | H2 | ripple | 0.0514 | <= 0.05 | -0.03 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | settled | 0.0622 | <= 0.02 | -2.11 |
| heldout | H3 | vout_max | 8.22 | <= 5.5 | -0.49 |
| heldout | H3 | ripple | 0.128 | <= 0.05 | -1.55 |
| heldout | H3 | settled | 0.162 | <= 0.02 | -7.12 |
| heldout | H4 | vout_min | 2.71 | >= 4.5 | -0.40 |
| heldout | H4 | ripple | 0.0506 | <= 0.05 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0465 | <= 0.02 | -1.33 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1683 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 10781 s |
| simulation wall time | 1681 s |
| screening simulations | 3003 |
| screening wall time | 1532 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 250 / 0 / 0 |
| structures / passed the screen | 250 / 0 |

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
