# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/sa/seed1`. Stop reason: **time_budget**. Selected design: **c0140** (sa-107).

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
| 1 | 1 | sa-001 | new_topology | 36d6b731633b | screen_failed | S2 -664927 % S4 -977833 % S6 -195567 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -22 % S4 -32 % S6 -6 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 4567f2867b9e | screen_failed | S2 -651870 % S4 -958632 % S6 -191726 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 66a5af1c1e1c | screen_failed | S2 -22 % S4 -32 % S6 -7 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | b0c5fd5cc1fe | screen_failed | S2 -21 % S4 -31 % S6 -6 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 17037c6c8f44 | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 2e7f484a337b | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 1d5496b0a43d | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 944452729509 | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 024b7bf6f7fd | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | ab46d9a18bd6 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | b0bb05339b4a | screen_failed | S2 -19 % S4 -27 % S6 -6 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 87da8fe92adc | screen_failed | S2 -19 % S4 -27 % S6 -6 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | c77de6cdf0b1 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | f347128c53bd | screen_failed | S2 -19 % S4 -27 % S6 -6 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | f1117a06c7bf | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 2dc87b65f6e9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 73ab24cb67df | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 2671b5109222 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 7c96617a222b | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | c6eac929a5e6 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | d5b192c06b8d | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | ba919bd3f598 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 0d062a41abcf | screen_failed | S2 -19 % S4 -27 % S6 -6 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | ba147d7a47f4 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 8cb6a8db7f93 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 36fa1fe230ee | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | e12c547705ff | screen_failed | S2 -17 % S4 -25 % S6 -5 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | e9870188e114 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | a8e599823134 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 47ad515a31b9 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | ad8b237c57e0 | screen_failed | S2 -3 % S4 -10 % S6 -2 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | b16640dd6e45 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | b876d23c056b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 5da6382bc128 | screen_failed | S2 -4 % S4 -11 % S6 -2 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 8c2810ef6d47 | screen_failed | S2 -3 % S4 -10 % S6 -2 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | b217d87bbe21 | screen_failed | S2 -3 % S4 -10 % S6 -2 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | b89c6280ec19 | screen_failed | S2 -21 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | a3312c455850 | screen_failed | S2 -3 % S4 -10 % S6 -2 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 0b2bed5cd8ed | screen_failed | S2 -2 % S4 -10 % S6 -2 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 8f6a26267cfc | screen_failed | S2 -15 % S4 -12 % S6 5 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 8605f496c77f | screen_failed | S2 -3 % S4 -10 % S6 -2 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | dd42c82149fa | screen_failed | S2 -19 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | d8f3f1b618ba | screen_failed | S2 2 % S4 -7 % S6 -2 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 7bdc57e58ed4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | d6386f175843 | screen_failed | S2 2 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 0f32860d472e | screen_failed | S2 -18 % S4 -28 % S6 -4 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | bc2f1877ed93 | screen_failed | S2 13 % S4 8 % S6 -0 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 22907d044422 | screen_failed | S2 -19 % S4 -29 % S6 -8 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 559edcef0318 | screen_failed | S2 0 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | ea8b59dfa1de | screen_failed | S2 0 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 85f01c2555ea | screen_failed | S2 2 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | c766224003a2 | screen_failed | S2 0 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | f38ee28b449f | screen_failed | S2 8 % S4 2 % S6 2 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | bddeb9817ccf | screen_failed | S2 7 % S4 1 % S6 1 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 842fd09995ed | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 10e7f90bea7b | screen_failed | S2 6 % S4 1 % S6 -2 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 2f86dd51aabb | screen_failed | S2 -2 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 38f74b768421 | screen_failed | S2 -21 % S4 -31 % S6 -10 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | db6fe755617b | screen_failed | S2 -2 % S4 -10 % S6 -2 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 8adc0eb78c8d | screen_failed | S2 11 % S4 10 % S6 4 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | d89c9c074f09 | screen_failed | S2 -17 % S4 -26 % S6 2 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 0bce671fb645 | screen_failed | S2 -37 % S4 -48 % S6 -10 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 650a08c82b37 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 24d07528f179 | screen_failed | S2 11 % S4 7 % S6 -1 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | f10255a20773 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 1f87cffb9d80 | screen_failed | S2 -8 % S4 -11 % S6 -3 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 7be5ff50a26f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 357b7f71ed36 | screen_failed | S2 -17 % S4 -25 % S6 -5 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 4a933ab3f1f9 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 975e76addc6e | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | ceb51336e625 | screen_failed | S2 -2 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 8769ccd6ade7 | screen_failed | S2 2 % S4 1 % S6 1 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 9de7d60a6729 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 2d8c5204e44c | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | d6ed2d8f0b10 | screen_failed | S2 1 % S4 -0 % S6 1 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | a12cc357d6d3 | screen_failed | S2 -3 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 9c4170e88ef6 | screen_failed | S2 8 % S4 7 % S6 1 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | c66fa6531b57 | screen_failed | S2 -4 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | b9bb5d1c0c24 | screen_failed | S2 5 % S4 4 % S6 0 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | dd47289a4bce | screen_failed | S2 6 % S4 4 % S6 1 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 4bbca1f9b9d9 | screen_failed | S2 8 % S4 8 % S6 6 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 50fc4f4dec59 | screen_failed | S2 7 % S4 9 % S6 1 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | eea9e6cc2723 | screen_failed | S2 -10 % S4 -14 % S6 -3 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | d7b96b3171e7 | screen_failed | S2 7 % S4 7 % S6 8 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 29dc46206a1a | screen_failed | S2 18 % S4 19 % S6 11 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 645df92781db | screen_failed | S2 40 % S4 50 % S6 13 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | f71075eb0c40 | screen_failed | S2 53 % S4 76 % S6 17 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 052afe476100 | screen_failed | S2 -0 % S4 -1 % S6 3 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 408e1d0e2b16 | screen_failed | S2 25 % S4 29 % S6 9 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | de551203f9cf | screen_failed | S2 41 % S4 58 % S6 12 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 1de71c6999c9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 3de52c9f1257 | screen_failed | S2 -1 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 1daa80361acf | screen_failed | S2 38 % S4 39 % S6 14 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | f08ab456fce9 | evaluated | S2 138 % S4 204 % S6 103 % | c0001 | 0/6 | -5.09 | underpower / overvoltage / ripple |
| 32 | 3 | sa-096 | new_topology | 00f4a47fefbc | screen_failed | S2 55 % S4 76 % S6 17 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | b6a5a91b1d1b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | cffb34bcdf4a | evaluated | S2 225 % S4 327 % S6 133 % | c0010 | 0/6 | -2.36 | underpower / overvoltage / ripple |
| 33 | 3 | sa-099 | new_topology | 25a54b9d724b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 2daf33ff573a | evaluated | S2 185 % S4 269 % S6 123 % | c0019 | 0/6 | 0.46 | underpower / overvoltage / ripple |
| 34 | 2 | sa-101 | new_topology | 9e50e6fc3282 | evaluated | S2 272 % S4 387 % S6 144 % | c0020 | 0/6 | -1.74 | underpower / overvoltage / ripple |
| 34 | 3 | sa-102 | new_topology | 105cbd5dbbe9 | evaluated | S2 242 % S4 348 % S6 124 % | c0021 | 0/6 | -4.28 | underpower / overvoltage / ripple |
| 35 | 1 | sa-103 | new_topology | 63d754883448 | screen_failed | S2 -77 % S4 -121 % S6 -37 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 97d9813b03dc | evaluated | S2 221 % S4 318 % S6 132 % | c0030 | 0/6 | -4.32 | underpower / overvoltage / ripple |
| 35 | 3 | sa-105 | new_topology | 04a3f31bd418 | evaluated | S2 164 % S4 240 % S6 124 % | c0031 | 0/6 | 1.27 | underpower / ripple |
| 36 | 1 | sa-106 | new_topology | c5e01b2be85d | evaluated | S2 93 % S4 139 % S6 87 % | c0040 | 0/6 | -3.87 | underpower / overvoltage / ripple |
| 36 | 2 | sa-107 | new_topology | a1c1a7817be6 | evaluated | S2 194 % S4 282 % S6 126 % | c0041 | 0/6 | 1.68 | underpower / overvoltage / ripple |
| 36 | 3 | sa-108 | new_topology | d54c9dae695f | evaluated | S2 95 % S4 142 % S6 87 % | c0042 | 0/6 | -0.94 | underpower / ripple |
| 37 | 1 | sa-109 | new_topology | c588487736b9 | evaluated | S2 239 % S4 343 % S6 115 % | c0051 | 0/6 | -1.69 | underpower / overvoltage / ripple |
| 37 | 2 | sa-110 | new_topology | 7cf7bcbffce9 | evaluated | S2 143 % S4 210 % S6 110 % | c0052 | 0/6 | -4.09 | underpower / overvoltage / ripple |
| 37 | 3 | sa-111 | new_topology | fa7ca1404cd2 | evaluated | S2 98 % S4 146 % S6 87 % | c0053 | 0/6 | -7.48 | underpower / overvoltage / ripple |
| 38 | 1 | sa-112 | new_topology | 09e0646d1068 | evaluated | S2 200 % S4 289 % S6 126 % | c0062 | 0/6 | -18.11 | sim_failed / underpower / overvoltage / ripple |
| 38 | 2 | sa-113 | new_topology | b08101770b74 | screen_failed | S2 -18 % S4 -26 % S6 -4 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 637e1d46708a | evaluated | S2 131 % S4 193 % S6 103 % | c0063 | 0/6 | -3.72 | underpower / overvoltage / ripple |
| 39 | 1 | sa-115 | new_topology | 314f7e7fd5e5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 4ed93874e9f9 | screen_failed | S2 -19 % S4 -28 % S6 -4 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 6fd995eabbfe | screen_failed | S2 19 % S4 28 % S6 19 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 3ca3b337cf4a | evaluated | S2 95 % S4 141 % S6 87 % | c0080 | 0/6 | -4.44 | underpower / overvoltage / ripple |
| 40 | 2 | sa-119 | new_topology | 39d5cfad18ae | evaluated | S2 94 % S4 140 % S6 87 % | c0081 | 0/6 | -2.09 | underpower / overvoltage / ripple |
| 40 | 3 | sa-120 | new_topology | c5bc5f312b1c | evaluated | S2 132 % S4 193 % S6 127 % | c0082 | 0/6 | -10.78 | overvoltage / ripple |
| 41 | 1 | sa-121 | new_topology | e41a7a8c37ac | evaluated | S2 94 % S4 140 % S6 87 % | c0091 | 0/6 | -1.95 | underpower / overvoltage / ripple |
| 41 | 2 | sa-122 | new_topology | e0830478bfdd | screen_failed | S6 87 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 3cf6aec36f69 | screen_failed | S2 -17 % S4 -25 % S6 -5 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | abc350c4b735 | evaluated | S2 179 % S4 261 % S6 122 % | c0100 | 0/6 | -1.77 | underpower / overvoltage / ripple |
| 42 | 2 | sa-125 | new_topology | 31ddd86fa169 | evaluated | S2 53 % S4 77 % S6 79 % | c0101 | 0/6 | -1.91 | underpower / overvoltage / ripple |
| 42 | 3 | sa-126 | new_topology | 92595fcbcdc6 | evaluated | S2 138 % S4 202 % S6 128 % | c0102 | 0/6 | 0.24 | underpower / overvoltage / ripple |
| 43 | 1 | sa-127 | new_topology | 2ef94d55cdc1 | evaluated | S2 94 % S4 140 % S6 87 % | c0111 | 0/6 | -1.15 | underpower / ripple |
| 43 | 2 | sa-128 | new_topology | 39623a90b0b3 | evaluated | S2 183 % S4 267 % S6 123 % | c0112 | 0/6 | -9.40 | underpower / overvoltage / ripple |
| 43 | 3 | sa-129 | new_topology | 8e5bbbadcdec | screen_failed | S2 -11 % S4 -16 % S6 1 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | b2521f3c895f | evaluated | S2 99 % S4 147 % S6 90 % | c0121 | 0/6 | 1.79 | underpower / overvoltage / ripple |
| 44 | 2 | sa-131 | new_topology | c71b44406d69 | evaluated | S2 94 % S4 140 % S6 87 % | c0122 | 0/6 | -4.24 | underpower / overvoltage / ripple |
| 44 | 3 | sa-132 | new_topology | 07f0fcbbda56 | evaluated | S2 67 % S4 98 % S6 64 % | c0123 | 0/6 | 3.70 | underpower / overvoltage / ripple |
| 45 | 1 | sa-133 | new_topology | 9cf732c21d23 | evaluated | S2 113 % S4 169 % S6 97 % | c0132 | 0/6 | -0.99 | underpower / ripple |
| 45 | 2 | sa-134 | new_topology | 38924d183c4f | evaluated | S2 88 % S4 133 % S6 78 % | c0133 | 0/6 | -8.22 | underpower / ripple |
| 45 | 3 | sa-135 | new_topology | 183076b5e836 | evaluated | S2 150 % S4 220 % S6 112 % | c0134 | 0/6 | -8.77 | overvoltage / ripple |
| 46 | 1 | sa-136 | new_topology | 1a7ad3008b2f | evaluated | S2 113 % S4 168 % S6 99 % | c0143 | 0/6 | -1.12 | underpower / ripple |
| 46 | 2 | sa-137 | new_topology | d3951a8b9927 | evaluated | S2 115 % S4 115 % S6 75 % | c0144 | 0/6 | 0.27 | sim_failed / underpower / ripple |
| 46 | 3 | sa-138 | new_topology | 9530dc68cfce | evaluated | S2 252 % S4 361 % S6 139 % | c0145 | 0/6 | -10.35 | sim_failed / underpower / overvoltage / ripple |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-095 | 16 | -5.09 | -1.72 | c0017 | 0/6 |
| c0019 | sa-100 | 48 | 0.46 | 9.69 | c0068 | 0/6 |
| c0041 | sa-107 | 48 | 1.68 | 10.02 | c0140 | 0/6 |

146 designs evaluated on the search conditions, 33 distinct structures (excluding the reference).

## Selected design

**c0140**: sa-107 (origin size, topology a1c1a7817be6)

```
C1 C 0 n5 4.7e-05
D1 D n3 n4 DSI
D2 D pzn n1 DSI
R1 R pzn n4 6.21
L1 L n2 n6 4.94e-05
D3 D n3 n2 DZ33
R2 R n3 pzp 1
C2 C out n4 1.97e-06
D4 D n5 pzp DSCH
D5 D n1 n6 DSCH
R3 R pzp n7 2e+04
D6 D n7 n5 DZ33
S1 S out n1 ctrl=G1
D7 D pzp n4 DSI
G1 SYNC ton=0.001s phase=-0.175 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.18 | 3.48 | 3.76e+03 | 0.00717 | 10.7 | 28.9 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.14 | 3.39 | 3.79e+03 | 0.0145 | 5.15 | 14.6 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.06 | 3.38 | 4.54e+03 | 0.00346 | 0.98 | 77.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S4 | 1.1 | 3.26 | 3.82e+03 | 0.0154 | 3.31 | 7.85 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.1 | 3.36 | 3.54e+03 | 0.00376 | 19.6 | 30.5 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.08 | 3.4 | 3.95e+03 | 0.00707 | 17.3 | 31.4 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.2 | 3.45 | 3.75e+03 | 0.0098 | 7.46 | 20.3 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| H2 | 1.21 | 3.76 | 3.79e+03 | 0.0046 | 17.3 | 56.1 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 0.613 | 3.09 | 4.88e+03 | 0.00346 | 0.455 | 108 | **FAIL** | ok | **FAIL** | ok | ok |
| H4 | 1.11 | 3.38 | 3.94e+03 | 0.0123 | 7.26 | 14 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0140: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.18 | >= 1.8 | -0.34 |
| search | S1 | ripple | 3.76 | <= 0.05 | -74.18 |
| search | S2 | vout_min | 1.14 | >= 1.8 | -0.37 |
| search | S2 | ripple | 3.79 | <= 0.05 | -74.74 |
| search | S3 | vout_min | 1.06 | >= 1.8 | -0.41 |
| search | S3 | ripple | 4.54 | <= 0.05 | -89.84 |
| search | S4 | vout_min | 1.1 | >= 1.8 | -0.39 |
| search | S4 | ripple | 3.82 | <= 0.05 | -75.40 |
| search | S5 | vout_min | 1.1 | >= 1.8 | -0.39 |
| search | S5 | ripple | 3.54 | <= 0.05 | -69.87 |
| search | S6 | vout_min | 1.08 | >= 1.8 | -0.40 |
| search | S6 | ripple | 3.95 | <= 0.05 | -77.91 |
| heldout | H1 | vout_min | 1.2 | >= 1.8 | -0.34 |
| heldout | H1 | ripple | 3.75 | <= 0.05 | -74.00 |
| heldout | H1 | settled | 0.0594 | <= 0.02 | -1.97 |
| heldout | H2 | vout_min | 1.21 | >= 1.8 | -0.33 |
| heldout | H2 | vout_max | 3.76 | <= 3.6 | -0.05 |
| heldout | H2 | ripple | 3.79 | <= 0.05 | -74.80 |
| heldout | H3 | vout_min | 0.613 | >= 1.8 | -0.66 |
| heldout | H3 | ripple | 4.88 | <= 0.05 | -96.67 |
| heldout | H4 | vout_min | 1.11 | >= 1.8 | -0.38 |
| heldout | H4 | ripple | 3.94 | <= 0.05 | -77.90 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3898 s |
| model calls | 46 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2703 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22738 s |
| simulation wall time | 3888 s |
| screening simulations | 1659 |
| screening wall time | 2078 s |
| value sizing wall time | 864 s |
| designs proposed / invalid / duplicate | 138 / 0 / 0 |
| structures / passed the screen | 138 / 33 |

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
