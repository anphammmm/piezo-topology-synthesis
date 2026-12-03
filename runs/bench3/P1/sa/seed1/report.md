# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P1/sa/seed1`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | ok | ok | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | ok | ok |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | sa-001 | new_topology | 36d6b731633b | screen_failed | S2 -146675 % S4 -977836 % S6 -322686 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -5 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 4567f2867b9e | screen_failed | S2 -143795 % S4 -958632 % S6 -316348 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 66a5af1c1e1c | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | b0c5fd5cc1fe | screen_failed | S2 -5 % S4 -31 % S6 -10 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 17037c6c8f44 | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 2e7f484a337b | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 1d5496b0a43d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 944452729509 | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 024b7bf6f7fd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | ab46d9a18bd6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | b0bb05339b4a | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 87da8fe92adc | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | c77de6cdf0b1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | f347128c53bd | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | f1117a06c7bf | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 2dc87b65f6e9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 73ab24cb67df | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 2671b5109222 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 7c96617a222b | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | c6eac929a5e6 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | d5b192c06b8d | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | ba919bd3f598 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 0d062a41abcf | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | ba147d7a47f4 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 8cb6a8db7f93 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 36fa1fe230ee | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | e12c547705ff | screen_failed | S2 -4 % S4 -26 % S6 -8 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | e9870188e114 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | a8e599823134 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 47ad515a31b9 | screen_failed | S2 -4 % S4 -27 % S6 -8 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | ad8b237c57e0 | screen_failed | S2 1 % S4 -10 % S6 -1 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | b16640dd6e45 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | b876d23c056b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 5da6382bc128 | screen_failed | S2 -0 % S4 -13 % S6 -2 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 8c2810ef6d47 | screen_failed | S2 1 % S4 -10 % S6 -1 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | b217d87bbe21 | screen_failed | S2 1 % S4 -10 % S6 -1 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | b89c6280ec19 | screen_failed | S2 -5 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | a3312c455850 | screen_failed | S2 1 % S4 -10 % S6 -1 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | aeb35a442ea7 | screen_failed | S2 1 % S4 -9 % S6 -1 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 7084720404fe | screen_failed | S2 2 % S4 -6 % S6 0 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | f20823919186 | screen_failed | S2 -5 % S4 -35 % S6 -13 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | bdae4de62c11 | screen_failed | S2 -2 % S4 -19 % S6 -5 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | b53c642282ab | screen_failed | S2 -1 % S4 -15 % S6 -4 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 50ceb031678b | screen_failed | S2 -4 % S4 -30 % S6 -11 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 3e397caa0025 | screen_failed | S2 -1 % S4 -17 % S6 -5 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | d7a8f9ce1662 | screen_failed | S2 4 % S4 5 % S6 5 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | eb466524d998 | screen_failed | S2 5 % S4 21 % S6 9 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 8366c69cc882 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 18e847b1eb91 | screen_failed | S2 2 % S4 10 % S6 4 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | c0b67740cf04 | screen_failed | S2 3 % S4 11 % S6 4 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 361f09250ff0 | screen_failed | S2 -3 % S4 -20 % S6 -7 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 3a500903653f | screen_failed | S2 0 % S4 2 % S6 3 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 68b95a65dc0f | screen_failed | S2 2 % S4 8 % S6 3 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 78a7b57b42c5 | screen_failed | S2 4 % S4 15 % S6 5 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 2d3f0b522d45 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 3bb87379aa7d | screen_failed | S2 6 % S4 22 % S6 10 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 4781548ff2ef | screen_failed | S2 -2 % S4 -16 % S6 -6 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | e2a349e8d259 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 6290332d635e | screen_failed | S2 3 % S4 12 % S6 5 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 3f42144e4959 | screen_failed | S2 5 % S4 15 % S6 9 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 978f6da106de | screen_failed | S2 3 % S4 13 % S6 5 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | cf51f68c819f | screen_failed | S2 8 % S4 24 % S6 19 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 0ae185f08685 | screen_failed | S2 10 % S4 35 % S6 19 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 1d9c3ce7c351 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | f5df060082a8 | screen_failed | S2 4 % S4 10 % S6 10 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 9d07d62c18dd | screen_failed | S2 -0 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | c68d9e5e673a | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 1c9aab7a184a | screen_failed | S2 -2 % S4 -17 % S6 -6 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 0ce9ce382e7f | screen_failed | S2 6 % S4 18 % S6 12 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 97fe1b45922e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | d322db823fe8 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | c1f3294b113c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 034ccb6c5291 | screen_failed | S2 6 % S4 16 % S6 11 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | b52a9a6c563a | screen_failed | S2 7 % S4 20 % S6 13 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 018e7abe0fa8 | screen_failed | S2 0 % S4 1 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | ef447e54007e | screen_failed | S2 12 % S4 44 % S6 20 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 26735ff22620 | screen_failed | S2 6 % S4 22 % S6 10 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 5e4ebbf12c82 | screen_failed | S2 11 % S4 38 % S6 20 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 4ccd7d29cb38 | screen_failed | S2 9 % S4 32 % S6 17 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 1e3d5f1106e4 | screen_failed | S2 13 % S4 27 % S6 19 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 8d0ceabf6b6b | screen_failed | S2 9 % S4 20 % S6 14 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | b6896489fc66 | screen_failed | S2 8 % S4 17 % S6 11 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 8346286eff07 | screen_failed | S2 8 % S4 17 % S6 11 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 3c7c39b66528 | screen_failed | S2 9 % S4 19 % S6 12 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 622d83306adb | screen_failed | S2 9 % S4 18 % S6 17 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 57f610e12635 | screen_failed | S2 6 % S4 6 % S6 10 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | c2bced076e31 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 809330d80894 | screen_failed | S2 4 % S4 13 % S6 10 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 2b5c3c7864e1 | screen_failed | S2 13 % S4 26 % S6 22 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 64f3cfa80950 | evaluated | S2 75 % S4 150 % S6 153 % | c0001 | 0/6 | 6.88 | underpower / overvoltage / ripple |
| 31 | 2 | sa-092 | new_topology | c13ef7d45ef5 | evaluated | S2 75 % S4 150 % S6 153 % | c0002 | 0/6 | 6.87 | underpower / overvoltage / ripple |
| 31 | 3 | sa-093 | new_topology | ea7ce2bc60a5 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | ee7a60606ffc | evaluated | S2 79 % S4 179 % S6 164 % | c0011 | 0/6 | 8.01 | underpower / overvoltage / ripple |
| 32 | 2 | sa-095 | new_topology | b9ea523f4268 | evaluated | S2 75 % S4 154 % S6 155 % | c0012 | 0/6 | 6.89 | underpower / overvoltage / ripple |
| 32 | 3 | sa-096 | new_topology | 1c49c2b2acda | evaluated | S2 72 % S4 133 % S6 149 % | c0013 | 0/6 | 6.79 | underpower / overvoltage / ripple |
| 33 | 1 | sa-097 | new_topology | ee33339a5b9c | evaluated | S2 79 % S4 179 % S6 164 % | c0022 | 0/6 | 8.01 | underpower / overvoltage / ripple |
| 33 | 2 | sa-098 | new_topology | 0507bad8cfb9 | evaluated | S2 69 % S4 114 % S6 138 % | c0023 | 0/6 | 7.68 | underpower / overvoltage / ripple |
| 33 | 3 | sa-099 | new_topology | f1e269354350 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 2af394d8567a | evaluated | S2 79 % S4 179 % S6 164 % | c0032 | 0/6 | 8.03 | underpower / overvoltage / ripple |
| 34 | 2 | sa-101 | new_topology | 5ae287a2aa87 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 106d0a5a19f4 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | c69bfa42e54f | evaluated | S2 83 % S4 207 % S6 167 % | c0041 | 0/6 | 9.04 | underpower / overvoltage / ripple |
| 35 | 2 | sa-104 | new_topology | f536c63b762f | evaluated | S2 79 % S4 179 % S6 164 % | c0042 | 0/6 | 8.01 | underpower / overvoltage / ripple |
| 35 | 3 | sa-105 | new_topology | d699af7c44da | evaluated | S2 79 % S4 179 % S6 164 % | c0043 | 0/6 | 8.02 | underpower / overvoltage / ripple |
| 36 | 1 | sa-106 | new_topology | d9c5fffe6079 | evaluated | S2 86 % S4 224 % S6 172 % | c0052 | 0/6 | 9.07 | underpower / overvoltage / ripple |
| 36 | 2 | sa-107 | new_topology | 2d5e246686a0 | screen_failed | S2 -1 % S4 -3 % S6 1 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 972515937f2c | screen_failed | S2 -1 % S4 -4 % S6 -0 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 42048837c4cc | evaluated | S2 78 % S4 173 % S6 155 % | c0061 | 0/6 | 8.11 | underpower / overvoltage / ripple |
| 37 | 2 | sa-110 | new_topology | af85bcc897e1 | evaluated | S2 86 % S4 224 % S6 172 % | c0062 | 0/6 | 9.07 | underpower / overvoltage / ripple |
| 37 | 3 | sa-111 | new_topology | b426b411b02a | evaluated | S2 86 % S4 224 % S6 172 % | c0063 | 0/6 | 9.07 | underpower / overvoltage / ripple |
| 38 | 1 | sa-112 | new_topology | 503a447dc5fc | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 15a7e23de48f | evaluated | S2 90 % S4 250 % S6 174 % | c0072 | 0/6 | 8.12 | underpower / overvoltage / ripple |
| 38 | 3 | sa-114 | new_topology | 621f13a5529e | evaluated | S2 86 % S4 224 % S6 172 % | c0073 | 0/6 | 9.07 | underpower / overvoltage / ripple |
| 39 | 1 | sa-115 | new_topology | a93783600815 | evaluated | S2 84 % S4 207 % S6 168 % | c0082 | 0/6 | 10.86 | underpower / ripple |
| 39 | 2 | sa-116 | new_topology | a1f764659f2b | evaluated | S2 86 % S4 224 % S6 172 % | c0083 | 0/6 | 9.08 | underpower / overvoltage / ripple |
| 39 | 3 | sa-117 | new_topology | 161c52a9a0fd | screen_failed | S2 -119868 % S4 -799172 % S6 -263710 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | d967480d4509 | evaluated | S2 84 % S4 207 % S6 168 % | c0092 | 0/6 | 9.04 | underpower / overvoltage / ripple |
| 40 | 2 | sa-119 | new_topology | 044e4b1dd222 | evaluated | S2 84 % S4 207 % S6 168 % | c0093 | 0/6 | 10.86 | underpower / ripple |
| 40 | 3 | sa-120 | new_topology | e9ccbcde4b93 | evaluated | S2 84 % S4 207 % S6 168 % | c0094 | 0/6 | 10.88 | underpower / ripple |
| 41 | 1 | sa-121 | new_topology | 0927248b3885 | evaluated | S2 81 % S4 187 % S6 155 % | c0103 | 0/6 | 10.76 | underpower / ripple |
| 41 | 2 | sa-122 | new_topology | eb219f279d15 | evaluated | S2 84 % S4 207 % S6 168 % | c0104 | 0/6 | 10.89 | underpower / ripple |
| 41 | 3 | sa-123 | new_topology | 99092560eb03 | evaluated | S2 84 % S4 207 % S6 168 % | c0105 | 0/6 | 10.89 | underpower / ripple |
| 42 | 1 | sa-124 | new_topology | d0ac1d309216 | evaluated | S2 84 % S4 210 % S6 168 % | c0114 | 0/6 | 10.91 | underpower / ripple |
| 42 | 2 | sa-125 | new_topology | b9298ebda7ee | screen_failed | S2 -1 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 18b29608094f | evaluated | S2 81 % S4 188 % S6 158 % | c0115 | 0/6 | 10.77 | underpower / ripple |
| 43 | 1 | sa-127 | new_topology | 9e23172897a8 | evaluated | S2 81 % S4 188 % S6 157 % | c0124 | 0/6 | 10.76 | underpower / ripple |
| 43 | 2 | sa-128 | new_topology | bb5bea89a56b | evaluated | S2 84 % S4 207 % S6 168 % | c0125 | 0/6 | 10.90 | underpower / ripple |
| 43 | 3 | sa-129 | new_topology | 70c266b4e660 | evaluated | S2 90 % S4 250 % S6 174 % | c0126 | 0/6 | 8.13 | underpower / overvoltage / ripple |
| 44 | 1 | sa-130 | new_topology | db5f8192606d | evaluated | S2 81 % S4 187 % S6 156 % | c0135 | 0/6 | 10.76 | underpower / ripple |
| 44 | 2 | sa-131 | new_topology | 8393b711acbf | evaluated | S2 79 % S4 178 % S6 159 % | c0136 | 0/6 | 10.80 | underpower / ripple |
| 44 | 3 | sa-132 | new_topology | e00d5bac7f3f | evaluated | S2 84 % S4 207 % S6 168 % | c0137 | 0/6 | 10.90 | underpower / ripple |
| 45 | 1 | sa-133 | new_topology | dfdd0a4b73ab | evaluated | S2 90 % S4 250 % S6 174 % | c0146 | 0/6 | 8.12 | underpower / overvoltage / ripple |
| 45 | 2 | sa-134 | new_topology | dcdc32e36437 | evaluated | S2 84 % S4 207 % S6 168 % | c0147 | 0/6 | 10.98 | underpower / ripple |
| 45 | 3 | sa-135 | new_topology | 5d090c75d7d3 | evaluated | S2 84 % S4 210 % S6 168 % | c0148 | 0/6 | 10.92 | underpower / ripple |
| 46 | 1 | sa-136 | new_topology | 960408554c6f | evaluated | S2 84 % S4 207 % S6 168 % | c0157 | 0/6 | 10.94 | underpower / ripple |
| 46 | 2 | sa-137 | new_topology | a04f3d11eb56 | evaluated | S2 81 % S4 187 % S6 156 % | c0158 | 0/6 | 10.85 | underpower / ripple |
| 46 | 3 | sa-138 | new_topology | a5cf1889da05 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | ca36c9971082 | evaluated | S2 84 % S4 207 % S6 168 % | c0167 | 0/6 | 10.94 | underpower / ripple |
| 47 | 2 | sa-140 | new_topology | 3441e11c1bdd | evaluated | S2 84 % S4 207 % S6 168 % | c0168 | 0/6 | 10.94 | underpower / ripple |
| 47 | 3 | sa-141 | new_topology | 6ff7e00fdf67 | evaluated | S2 81 % S4 187 % S6 156 % | c0169 | 0/6 | 10.82 | underpower / ripple |
| 48 | 1 | sa-142 | new_topology | c824be928d7b | evaluated | S2 84 % S4 207 % S6 168 % | c0178 | 0/6 | 10.94 | underpower / ripple |
| 48 | 2 | sa-143 | new_topology | 774b035d1af8 | evaluated | S2 84 % S4 207 % S6 168 % | c0179 | 0/6 | 10.94 | underpower / ripple |
| 48 | 3 | sa-144 | new_topology | 394bc5e45314 | evaluated | S2 81 % S4 187 % S6 156 % | c0180 | 0/6 | 10.82 | underpower / ripple |
| 49 | 1 | sa-145 | new_topology | 8d3424b2c3c0 | evaluated | S2 121 % S4 457 % S6 266 % | c0189 | 0/6 | 10.84 | underpower / ripple |
| 49 | 2 | sa-146 | new_topology | 0107a0798dd6 | evaluated | S2 84 % S4 207 % S6 168 % | c0190 | 0/6 | 10.94 | underpower / ripple |
| 49 | 3 | sa-147 | new_topology | 30ddfee22a83 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | f44392e7b904 | evaluated | S2 79 % S4 180 % S6 164 % | c0199 | 0/6 | 10.67 | underpower / ripple |
| 50 | 2 | sa-149 | new_topology | bd8071775db1 | evaluated | S2 84 % S4 207 % S6 168 % | c0200 | 0/6 | 10.94 | underpower / ripple |
| 50 | 3 | sa-150 | new_topology | f2fbe5c80e43 | screen_failed | S2 -99 % S4 -310 % S6 -201 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-091 | 8 | 6.88 | 6.90 | c0009 | 0/6 |
| c0011 | sa-094 | 24 | 8.01 | 8.10 | c0033 | 0/6 |
| c0041 | sa-103 | 8 | 9.04 | 9.05 | c0047 | 0/6 |
| c0052 | sa-106 | 24 | 9.07 | 9.09 | c0077 | 0/6 |
| c0082 | sa-115 | 8 | 10.86 | 10.87 | c0085 | 0/6 |
| c0094 | sa-120 | 8 | 10.88 | 10.89 | c0096 | 0/6 |
| c0104 | sa-122 | 32 | 10.89 | 10.94 | c0139 | 0/6 |
| c0147 | sa-134 | 40 | 10.98 | 10.98 | c0191 | 0/6 |

201 designs evaluated on the search conditions, 48 distinct structures (excluding the reference).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | ok | ok | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 44 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 69 % |
| H1 | 0 % |
| H2 | 75 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.022 | <= 0.02 | -0.10 |
| search | S2 | vout_min | 1.76 | >= 1.8 | -0.02 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_max | 5.72 | <= 3.6 | -0.59 |
| search | S3 | ripple | 0.0844 | <= 0.05 | -0.69 |
| search | S3 | settled | 0.103 | <= 0.02 | -4.15 |
| search | S4 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.024 | <= 0.02 | -0.20 |
| search | S5 | settled | 0.0439 | <= 0.02 | -1.20 |
| heldout | H1 | vout_min | 1.63 | >= 1.8 | -0.09 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 6.95 | <= 3.6 | -0.93 |
| heldout | H3 | ripple | 0.107 | <= 0.05 | -1.14 |
| heldout | H3 | settled | 0.136 | <= 0.02 | -5.79 |
| heldout | H4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2689 s |
| model calls | 50 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15875 s |
| simulation wall time | 2686 s |
| screening simulations | 1803 |
| screening wall time | 1264 s |
| value sizing wall time | 902 s |
| designs proposed / invalid / duplicate | 150 / 0 / 0 |
| structures / passed the screen | 150 / 48 |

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
