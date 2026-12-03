# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/ga/seed6`. Stop reason: **sim_budget**. Selected design: **c0117** (ga-044).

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
| 1 | 1 | ga-001 | new_topology | 835b235dec51 | screen_failed | S2 -138216 % S4 -649613 % S6 -313344 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | eb3c5094776e | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 977946b9a845 | screen_failed | S2 -562 % S4 -2640 % S6 -1236 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | b9ddbcab0fc0 | screen_failed | S2 -14 % S4 -64 % S6 -30 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 8ce09a646ffa | screen_failed | S2 -166494 % S4 -782529 % S6 -366313 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | eec1254b9e8d | screen_failed | S2 -1248 % S4 -5730 % S6 -2917 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | fa6c7b10f333 | screen_failed | S2 -671330 % S4 -3155249 % S6 -1508582 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 2e1314fe97a6 | screen_failed | S2 -1313 % S4 -6176 % S6 -3117 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 19ef87fe298f | screen_failed | S2 -204019 % S4 -958889 % S6 -437117 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | f5390652b735 | screen_failed | S2 -2 % S4 -10 % S6 -74 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 8990a4f265a9 | screen_failed | S2 -10 % S4 -48 % S6 -30 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | e64f6a68fe9a | screen_failed | S2 -760530 % S4 -3574492 % S6 -1686984 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 8ba44c7568fb | screen_failed | S2 -166443 % S4 -782276 % S6 -366191 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 869937b5ceda | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 11462b5c1aa5 | screen_failed | S2 -505 % S4 -2370 % S6 -1144 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 0ebc54453ae6 | screen_failed | S2 -10 % S4 -41 % S6 -55 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 99afe96a0f8f | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 9acd7630d09d | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 7e3b85ff8e1b | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | bd756eb3b1dc | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 0fcc5ad7d370 | screen_failed | S2 -16 % S4 -74 % S6 -99 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | bd77a8d5ff74 | screen_failed | S2 -11 % S4 -54 % S6 -30 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 979b705f3619 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | f80a99ad0e79 | screen_failed | S2 149 % S4 41 % S6 199 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 6d681fef372c | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 90b322bc9594 | screen_failed | S2 -744813 % S4 -3500619 % S6 -1681573 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 8a2e3a77a004 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 041f88a6ee7b | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 7738fb4e4d27 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 405f23323c0e | screen_failed | S2 -16205 % S4 -76163 % S6 -35683 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 61b0bed55162 | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 603433b0cce5 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 8a27f92dbe98 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 1d8fc5ef43cf | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 609629e20d01 | evaluated | S2 161 % S4 95 % S6 208 % | c0001 | 0/6 | 4.73 | underpower / overvoltage / ripple |
| 12 | 3 | ga-036 | new_topology | 023e4577e3f9 | screen_failed | S2 -4 % S4 -21 % S6 -44 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 777cc8d6fd6e | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 0c67b84acd84 | screen_failed | S2 -129576 % S4 -609008 % S6 -293957 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 030a90f3766a | screen_failed | S2 -4 % S4 -17 % S6 -8 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 6f0373389342 | screen_failed | S2 -2 % S4 -10 % S6 -74 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 22c59f1b4ef5 | screen_failed | S2 -4874 % S4 -22906 % S6 -10791 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | b793305abf20 | screen_failed | S2 -88 % S4 -1071 % S6 -282 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | eabc7434d318 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 7ab6cc7239d4 | evaluated | S2 160 % S4 92 % S6 206 % | c0026 | 0/6 | 4.73 | underpower / overvoltage / ripple |
| 15 | 3 | ga-045 | new_topology | 854e67ef392c | screen_failed | S2 -4 % S4 -21 % S6 -44 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | d08ee58fc0b6 | screen_failed | S2 -2 % S4 -11 % S6 -6 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | aa6fa27b64d8 | screen_failed | S2 -5 % S4 -22 % S6 -45 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | f1abbefee432 | evaluated | S2 156 % S4 74 % S6 181 % | c0035 | 0/6 | 4.76 | underpower / overvoltage / ripple |
| 17 | 1 | ga-049 | new_topology | a671f0e39092 | screen_failed | S2 -953478 % S4 -4481344 % S6 -2097651 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | d25a90a77ec0 | screen_failed | S2 1 % S4 4 % S6 -2 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 7a820176b824 | screen_failed | S2 -2 % S4 -11 % S6 -6 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | bb893fbcdde1 | evaluated | S2 160 % S4 93 % S6 223 % | c0052 | 0/6 | 4.73 | underpower / overvoltage / ripple |
| 18 | 2 | ga-053 | new_topology | d59dffcbc3b8 | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | f18a3aa4a9f2 | screen_failed | S2 -6 % S4 -29 % S6 -48 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | c7ad97b46a59 | screen_failed | S2 -3 % S4 -16 % S6 -4 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | a59cc552dbad | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | a6f03f97f782 | screen_failed | S2 -1 % S4 -8 % S6 -35 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | aedac60bcdac | screen_failed | S2 -1 % S4 -8 % S6 -36 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 0e4ae8674ca1 | screen_failed | S2 -1 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | d8d0f6845611 | screen_failed | S2 -9 % S4 -35 % S6 -18 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 53f013cb1b8a | screen_failed | S2 -1 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | d2c246a5d04a | screen_failed | S2 -881820 % S4 -4144632 % S6 -1940010 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 49492b57931c | screen_failed | S2 -14 % S4 -68 % S6 -43 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 20d81f4e51e1 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | d7f698db38ac | screen_failed | S2 -3 % S4 -15 % S6 -7 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | a702a79f1336 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | bfa1ecd6a553 | screen_failed | S2 -2 % S4 -10 % S6 -74 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | d642ba98c7a4 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 7534913f9239 | screen_failed | S2 -2 % S4 -10 % S6 -74 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | ebe109a02f63 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 7672ac5392dc | evaluated | S2 160 % S4 93 % S6 223 % | c0101 | 0/6 | 4.73 | underpower / overvoltage / ripple |
| 24 | 3 | ga-072 | new_topology | 6deeb2955cd1 | screen_failed | S2 0 % S4 -0 % S6 -45 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 4b1814edaece | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 03bd6ab31273 | screen_failed | S2 -2 % S4 -10 % S6 -74 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | ddbe216b890d | screen_failed | S2 -10 % S4 -53 % S6 -24 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 2a343f2bd5da | screen_failed | S2 -1 % S4 -7 % S6 -34 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | c66ffced2f08 | screen_failed | S2 -2 % S4 -10 % S6 -23 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 648caf588956 | screen_failed | S2 2 % S4 2 % S6 24 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 45a6a4073512 | screen_failed | S2 1 % S4 -7 % S6 7 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | f803cea44713 | screen_failed | S2 -2 % S4 -10 % S6 -56 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 80f9b8797b10 | screen_failed | S2 -12 % S4 -56 % S6 -28 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 375e12206975 | screen_failed | S2 -7 % S4 -34 % S6 -85 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 11b8724dbcc1 | evaluated | S2 161 % S4 95 % S6 208 % | c0134 | 0/6 | 4.73 | underpower / overvoltage / ripple |
| 28 | 3 | ga-084 | new_topology | e0bdc89bd897 | screen_failed | S2 -10 % S4 -42 % S6 -55 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | e5ad4ec68b72 | screen_failed | S2 -1 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | a3320222f80a | screen_failed | S2 -1 % S4 -11 % S6 -44 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 77ec0abbd977 | evaluated | S2 155 % S4 68 % S6 212 % | c0143 | 0/6 | 4.76 | underpower / overvoltage / ripple |
| 30 | 1 | ga-088 | new_topology | b66622c7886c | screen_failed | S2 143 % S4 7 % S6 158 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | af6431109ebb | evaluated | S2 160 % S4 90 % S6 214 % | c0152 | 0/6 | 4.74 | underpower / overvoltage / ripple |
| 30 | 3 | ga-090 | new_topology | b504d86b4a94 | screen_failed | S2 -2 % S4 -10 % S6 -74 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 371cd8a34700 | screen_failed | S2 -6 % S4 -29 % S6 -48 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 446b9ad32511 | screen_failed | S2 -3 % S4 -16 % S6 -4 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 822d0f2709fe | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 9c6fe197c1ac | screen_failed | S2 -1 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 6d3106c9a97c | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 97293f434985 | evaluated | S2 160 % S4 93 % S6 223 % | c0169 | 0/6 | 4.73 | underpower / overvoltage / ripple |
| 33 | 1 | ga-097 | new_topology | 8da8643ef3ad | evaluated | S2 160 % S4 91 % S6 205 % | c0178 | 0/6 | 4.74 | underpower / overvoltage / ripple |
| 33 | 2 | ga-098 | new_topology | 2eb891c13153 | screen_failed | S2 151 % S4 50 % S6 203 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 25cbe9690bdf | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 7677d6e58e9a | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | b845430092ec | evaluated | S2 161 % S4 95 % S6 208 % | c0187 | 0/6 | 4.74 | underpower / overvoltage / ripple |
| 34 | 3 | ga-102 | new_topology | 3761faf60a2e | evaluated | S2 159 % S4 88 % S6 186 % | c0188 | 0/6 | 4.74 | underpower / overvoltage / ripple |
| 35 | 1 | ga-103 | new_topology | 3180d1e3b647 | screen_failed | S2 -1 % S4 -4 % S6 -23 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 7c5110b6b379 | evaluated | S2 151 % S4 88 % S6 190 % | c0197 | 0/6 | 4.73 | underpower / overvoltage / ripple |
| 35 | 3 | ga-105 | new_topology | a9d112298756 | evaluated | S2 161 % S4 95 % S6 208 % | c0198 | 0/6 | 4.74 | underpower / overvoltage / ripple |
| 36 | 1 | ga-106 | new_topology | 4595b67efcd2 | evaluated | S2 160 % S4 93 % S6 222 % | c0207 | 0/6 | 4.73 | underpower / overvoltage / ripple |
| 36 | 2 | ga-107 | new_topology | ea418492db37 | evaluated | S2 160 % S4 93 % S6 223 % | c0208 | 0/6 | -5.31 | pinned / underpower |
| 36 | 3 | ga-108 | new_topology | f8bfb2e43f14 | evaluated | S2 161 % S4 97 % S6 192 % | c0209 | 0/6 | 4.74 | underpower / overvoltage / ripple |
| 37 | 1 | ga-109 | new_topology | a8d48ef51fa1 | screen_failed | S2 -5 % S4 -22 % S6 -45 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | bd236d36598d | evaluated | S2 160 % S4 90 % S6 209 % | c0218 | 0/6 | 4.75 | underpower / overvoltage / ripple |
| 37 | 3 | ga-111 | new_topology | d1144ee0fe72 | screen_failed | S2 -48 % S4 -866 % S6 -243 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | d4c5d582aad9 | evaluated | S2 152 % S4 57 % S6 155 % | c0227 | 0/6 | 4.78 | underpower / overvoltage / ripple |
| 38 | 2 | ga-113 | new_topology | e8c59d33f542 | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | f8c481776daa | screen_failed | S2 -1 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 2ae32861505c | screen_failed | S2 140 % S4 13 % S6 186 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | c7992c5f24c8 | screen_failed | S2 147 % S4 32 % S6 170 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | b32c24bb1e2a | screen_failed | S2 -979716 % S4 -4604678 % S6 -2155376 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 57a5e2fc246a | screen_failed | S2 -12 % S4 -60 % S6 -62 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | cb4094b19f5a | screen_failed | S2 -3 % S4 -16 % S6 -111 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 00f4eac7a92c | screen_failed | S2 -2 % S4 -10 % S6 -44 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | feb290be0e83 | evaluated | S2 154 % S4 63 % S6 193 % | c0252 | 0/6 | 4.77 | underpower / overvoltage / ripple |
| 41 | 2 | ga-122 | new_topology | 8c58c6999bbc | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 7662e1cec63b | screen_failed | S2 -6 % S4 -57 % S6 -52 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-035 | 24 | 4.73 | 4.73 | c0004 | 0/6 |
| c0026 | ga-044 | 48 | 4.73 | 6.95 | c0117 | 0/6 |
| c0035 | ga-048 | 48 | 4.76 | 4.92 | c0083 | 0/6 |
| c0101 | ga-071 | 16 | 4.73 | 4.73 | c0126 | 0/6 |
| c0143 | ga-087 | 48 | 4.76 | 4.82 | c0167 | 0/6 |
| c0152 | ga-089 | 24 | 4.74 | 4.76 | c0222 | 0/6 |
| c0227 | ga-112 | 32 | 4.78 | 4.88 | c0258 | 0/6 |

261 designs evaluated on the search conditions, 20 distinct structures (excluding the reference).

## Selected design

**c0117**: ga-044 (origin size, topology 7ab6cc7239d4)

```
D1 D pzn out DSCH
D2 D pzn out DSCH
D3 D pzp pzn DSCH
R1 R 0 pzp 2.56e+05
D4 D pzp 0 DSCH
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.02 | 6.38 | 6.52e+03 | 0.00814 | 6.67 | 8.93 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S2 | 2.52 | 5.46 | 5.56e+03 | 0.00853 | 10.5 | 14.9 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 7.09 | 14.5 | 1.47e+04 | 0.00689 | 7.76 | 12.8 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.18 | 4.57 | 4.7e+03 | 0.00958 | 1.61 | 2.36 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 3.3 | 6.93 | 7.08e+03 | 0.00994 | 5.27 | 7.16 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S6 | 2.64 | 5.5 | 5.61e+03 | 0.00852 | 5.03 | 8.42 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.38 | 4.99 | 5.13e+03 | 0.00894 | 2.74 | 3.8 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 3.23 | 6.87 | 7e+03 | 0.00663 | 11.3 | 15.2 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 8.33 | 17.1 | 1.73e+04 | 0.00676 | 4.88 | 10.9 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 2.8 | 6.3 | 6.38e+03 | 0.00809 | 9 | 22.4 | **FAIL** | **FAIL** | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0117: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 3.02 | >= 4.5 | -0.33 |
| search | S1 | vout_max | 6.38 | <= 5.5 | -0.16 |
| search | S1 | ripple | 6.52 | <= 0.05 | -129.37 |
| search | S2 | vout_min | 2.52 | >= 4.5 | -0.44 |
| search | S2 | ripple | 5.56 | <= 0.05 | -110.16 |
| search | S3 | vout_max | 14.5 | <= 5.5 | -1.64 |
| search | S3 | ripple | 14.7 | <= 0.05 | -292.38 |
| search | S4 | vout_min | 2.18 | >= 4.5 | -0.52 |
| search | S4 | ripple | 4.7 | <= 0.05 | -93.04 |
| search | S5 | vout_min | 3.3 | >= 4.5 | -0.27 |
| search | S5 | vout_max | 6.93 | <= 5.5 | -0.26 |
| search | S5 | ripple | 7.08 | <= 0.05 | -140.51 |
| search | S6 | vout_min | 2.64 | >= 4.5 | -0.41 |
| search | S6 | ripple | 5.61 | <= 0.05 | -111.13 |
| heldout | H1 | vout_min | 2.38 | >= 4.5 | -0.47 |
| heldout | H1 | ripple | 5.13 | <= 0.05 | -101.64 |
| heldout | H2 | vout_min | 3.23 | >= 4.5 | -0.28 |
| heldout | H2 | vout_max | 6.87 | <= 5.5 | -0.25 |
| heldout | H2 | ripple | 7 | <= 0.05 | -138.96 |
| heldout | H3 | vout_max | 17.1 | <= 5.5 | -2.11 |
| heldout | H3 | ripple | 17.3 | <= 0.05 | -345.20 |
| heldout | H4 | vout_min | 2.8 | >= 4.5 | -0.38 |
| heldout | H4 | vout_max | 6.3 | <= 5.5 | -0.14 |
| heldout | H4 | ripple | 6.38 | <= 0.05 | -126.59 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2856 s |
| model calls | 42 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3186 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19822 s |
| simulation wall time | 2854 s |
| screening simulations | 1452 |
| screening wall time | 958 s |
| value sizing wall time | 1544 s |
| designs proposed / invalid / duplicate | 123 / 0 / 0 |
| structures / passed the screen | 123 / 20 |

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
