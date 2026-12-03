# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/sa/seed1`. Stop reason: **time_budget**. Selected design: **c0029** (sa-043).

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
| 1 | 1 | sa-001 | new_topology | 36d6b731633b | screen_failed | S2 -977835 % S4 -4595826 % S6 -2151238 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -14 % S4 -63 % S6 -30 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 4567f2867b9e | screen_failed | S2 -958632 % S4 -4505569 % S6 -2108990 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 66a5af1c1e1c | screen_failed | S2 -14 % S4 -64 % S6 -31 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | b0c5fd5cc1fe | screen_failed | S2 -13 % S4 -60 % S6 -28 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 17037c6c8f44 | screen_failed | S2 -13 % S4 -57 % S6 -27 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 2e7f484a337b | screen_failed | S2 -13 % S4 -59 % S6 -28 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 1d5496b0a43d | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 944452729509 | screen_failed | S2 -13 % S4 -58 % S6 -27 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 024b7bf6f7fd | screen_failed | S2 -12 % S4 -54 % S6 -24 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | ab46d9a18bd6 | screen_failed | S2 -11 % S4 -53 % S6 -24 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | b0bb05339b4a | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 87da8fe92adc | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | c77de6cdf0b1 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | f347128c53bd | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | f1117a06c7bf | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 2dc87b65f6e9 | screen_failed | S2 -12 % S4 -58 % S6 -25 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 73ab24cb67df | screen_failed | S2 -12 % S4 -56 % S6 -26 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 2671b5109222 | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 7c96617a222b | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | c6eac929a5e6 | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | d5b192c06b8d | screen_failed | S2 -10 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | ba919bd3f598 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 0d062a41abcf | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | ba147d7a47f4 | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 8cb6a8db7f93 | screen_failed | S2 -11 % S4 -51 % S6 -23 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 36fa1fe230ee | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | e12c547705ff | screen_failed | S2 -11 % S4 -53 % S6 -23 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | e9870188e114 | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | a8e599823134 | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 628fe739dc7a | screen_failed | S2 -10 % S4 -49 % S6 -23 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | ba485e40e8e5 | screen_failed | S2 -11 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 436b5e8e7bc2 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 9ed240c90aef | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | d6aff5714e1c | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 801fd6739d1c | screen_failed | S2 -11 % S4 -49 % S6 -23 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 47f30fe5948e | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 516e0f4b600d | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | ef18ce873fc1 | evaluated | S2 174 % S4 476 % S6 338 % | c0001 | 0/6 | -4.76 | underpower / ripple |
| 14 | 1 | sa-040 | new_topology | 4e551266d178 | evaluated | S2 199 % S4 580 % S6 396 % | c0002 | 0/6 | -1.68 | underpower / overvoltage / ripple |
| 14 | 2 | sa-041 | new_topology | fb7b95df2a84 | screen_failed | S2 -4 % S4 -22 % S6 -7 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | d2ca8d3586fe | evaluated | S2 152 % S4 450 % S6 286 % | c0003 | 0/6 | -2.74 | underpower / overvoltage / ripple |
| 15 | 1 | sa-043 | new_topology | 3fdd7491e74e | evaluated | S2 148 % S4 435 % S6 276 % | c0004 | 0/6 | -2.71 | underpower / overvoltage / ripple |
| 15 | 2 | sa-044 | new_topology | 3127caa238d4 | screen_failed | S2 -9 % S4 104 % S6 -9 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 964898d46593 | evaluated | S2 160 % S4 472 % S6 299 % | c0005 | 0/6 | -2.51 | underpower / overvoltage / ripple |
| 16 | 1 | sa-046 | new_topology | 49ea12545b43 | evaluated | S2 220 % S4 654 % S6 412 % | c0014 | 0/6 | -11.11 | underpower / overvoltage / ripple |
| 16 | 2 | sa-047 | new_topology | ec10386e7187 | evaluated | S2 230 % S4 688 % S6 449 % | c0015 | 0/6 | -10.52 | underpower / overvoltage / ripple |
| 16 | 3 | sa-048 | new_topology | c7d0fc508e5d | evaluated | S2 91 % S4 538 % S6 234 % | c0016 | 0/6 | 1.20 | underpower / overvoltage / ripple |
| 17 | 1 | sa-049 | new_topology | 2c26bc325bb8 | evaluated | S2 79 % S4 364 % S6 197 % | c0025 | 0/6 | -8.41 | underpower / ripple |
| 17 | 2 | sa-050 | new_topology | 460f9a4868cc | screen_failed | S2 -12 % S4 -55 % S6 -17 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 06f3bb74c409 | screen_failed | S2 -11 % S4 -54 % S6 -24 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 49c16ed30d97 | screen_failed | S2 23 % S4 -179 % S6 -11 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 899ba6bf922b | evaluated | S2 103 % S4 286 % S6 180 % | c0034 | 0/6 | -3.30 | underpower / ripple |
| 18 | 3 | sa-054 | new_topology | 6b71307813a7 | screen_failed | S2 -88 % S4 -409 % S6 -208 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | c6280ef56d77 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 2b609bb88350 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 44705a517cf8 | evaluated | S2 72 % S4 464 % S6 202 % | c0043 | 0/6 | -5.61 | underpower / overvoltage / ripple |
| 20 | 1 | sa-058 | new_topology | 09be3b15ac3e | evaluated | S2 144 % S4 668 % S6 364 % | c0052 | 0/6 | -30.00 | sim_failed |
| 20 | 2 | sa-059 | new_topology | c3c296267994 | screen_failed | S2 -11 % S4 -49 % S6 -21 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 4c1b59775a26 | evaluated | S2 67 % S4 246 % S6 160 % | c0053 | 0/6 | -5.56 | underpower / ripple |
| 21 | 1 | sa-061 | new_topology | 6becc3422461 | evaluated | S2 117 % S4 641 % S6 287 % | c0062 | 0/6 | -8.55 | underpower / overvoltage / ripple |
| 21 | 2 | sa-062 | new_topology | c67b1f9c9c47 | evaluated | S2 199 % S4 591 % S6 385 % | c0063 | 0/6 | -3.95 | underpower / ripple |
| 21 | 3 | sa-063 | new_topology | 271eb07582ed | evaluated | S2 128 % S4 526 % S6 343 % | c0064 | 0/6 | -2.55 | underpower / overvoltage / ripple |
| 22 | 1 | sa-064 | new_topology | 7bed58f7a7fd | evaluated | S2 153 % S4 450 % S6 270 % | c0065 | 0/6 | 1.98 | underpower / overvoltage / ripple |
| 22 | 2 | sa-065 | new_topology | b1fbb4adbb12 | screen_failed | S2 43 % S4 46 % S6 48 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 47be1f82000c | screen_failed | S2 -11 % S4 -59 % S6 -26 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 99c9ef7d9cb6 | screen_failed | S2 -152 % S4 -483 % S6 -274 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 4f895222f670 | screen_failed | S2 20 % S4 -178 % S6 -40 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | adf424ee46bd | evaluated | S2 110 % S4 322 % S6 185 % | c0066 | 0/6 | -0.07 | underpower / overvoltage / ripple |
| 24 | 1 | sa-070 | new_topology | 854332bc2d76 | evaluated | S2 80 % S4 223 % S6 146 % | c0067 | 0/6 | 0.00 | underpower / overvoltage / ripple |
| 24 | 2 | sa-071 | new_topology | f1c38e2429eb | evaluated | S2 138 % S4 420 % S6 252 % | c0068 | 0/6 | -15.94 | underpower / overvoltage / ripple |
| 24 | 3 | sa-072 | new_topology | 4d4204de4ff8 | evaluated | S2 158 % S4 472 % S6 265 % | c0069 | 0/6 | 2.04 | underpower / overvoltage / ripple |
| 25 | 1 | sa-073 | new_topology | 3a548619d476 | evaluated | S2 201 % S4 600 % S6 363 % | c0070 | 0/6 | -1.57 | underpower / overvoltage / ripple |
| 25 | 2 | sa-074 | new_topology | d2f38e940807 | evaluated | S2 158 % S4 471 % S6 266 % | c0071 | 0/6 | 2.04 | underpower / overvoltage / ripple |
| 25 | 3 | sa-075 | new_topology | 980fda727f05 | evaluated | S2 52 % S4 112 % S6 89 % | c0072 | 0/6 | 0.87 | underpower / overvoltage / ripple |
| 26 | 1 | sa-076 | new_topology | 5dd40f4eefaf | evaluated | S2 159 % S4 475 % S6 285 % | c0073 | 0/6 | 2.04 | underpower / overvoltage / ripple |
| 26 | 2 | sa-077 | new_topology | f863c200c147 | evaluated | S2 252 % S4 767 % S6 485 % | c0074 | 0/6 | 3.46 | underpower / overvoltage / ripple |
| 26 | 3 | sa-078 | new_topology | 69fe3797072e | evaluated | S2 158 % S4 471 % S6 266 % | c0075 | 0/6 | 2.04 | underpower / overvoltage / ripple |
| 27 | 1 | sa-079 | new_topology | 4ecb05c20cbb | evaluated | S2 183 % S4 546 % S6 340 % | c0084 | 0/6 | -2.36 | underpower / overvoltage / ripple |
| 27 | 2 | sa-080 | new_topology | 3bdab6ad99ab | evaluated | S2 253 % S4 760 % S6 504 % | c0085 | 0/6 | 3.78 | underpower / overvoltage / ripple |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0004 | sa-043 | 48 | -2.71 | 4.74 | c0029 | 0/6 |
| c0074 | sa-077 | 8 | 3.46 | 0.78 | c0083 | 0/6 |

86 designs evaluated on the search conditions, 29 distinct structures (excluding the reference).

## Selected design

**c0029**: sa-043 (origin size, topology 3fdd7491e74e)

```
C1 C 0 n5 5.13e-07
D1 D n3 n1 DSI
S1 S n3 n1 ctrl=G1
C2 C pzn n4 4.85e-06
L1 L n2 0 0.000615
C3 C n4 0 2.74e-09
D2 D n2 n3 DSI
C4 C n3 pzp 1.19e-05
C5 C n4 out 3.42e-08
R1 R n2 n1 9.42e+06
D3 D n5 pzp DSCH
C6 C out n1 2.85e-05
G1 SYNC ton=4e-05s phase=0.0528 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.46 | 5.02 | 4.03e+03 | 0.00897 | 3.4 | 39.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 2.22 | 5.07 | 4.56e+03 | 0.00874 | 6.93 | 37.5 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 4.81 | 8.45 | 6.04e+03 | 0.00821 | 2.61 | 158 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 0.416 | 1.94 | 2.15e+03 | - | 0.126 | 19 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S5 | 2.2 | 4.8 | 4.11e+03 | 0.0115 | 1.91 | 34.5 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.55 | 4.1 | 4.14e+03 | - | 1.8 | 30.3 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.27 | 3.08 | 2.69e+03 | - | 0.676 | 23.5 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| H2 | 3.08 | 5.98 | 4.72e+03 | 0.00695 | 7.62 | 54.5 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 1.15 | 4.89 | 7.07e+03 | 0.0195 | 0.22 | 217 | **FAIL** | ok | **FAIL** | ok | ok |
| H4 | 1.16 | 5.08 | 6.12e+03 | 0.00882 | 4.14 | 33.8 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0029: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 2.46 | >= 4.5 | -0.45 |
| search | S1 | ripple | 4.03 | <= 0.05 | -79.57 |
| search | S2 | vout_min | 2.22 | >= 4.5 | -0.51 |
| search | S2 | ripple | 4.56 | <= 0.05 | -90.21 |
| search | S3 | vout_max | 8.45 | <= 5.5 | -0.54 |
| search | S3 | ripple | 6.04 | <= 0.05 | -119.83 |
| search | S4 | vout_min | 0.416 | >= 4.5 | -0.91 |
| search | S4 | ripple | 2.15 | <= 0.05 | -41.96 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 2.2 | >= 4.5 | -0.51 |
| search | S5 | ripple | 4.11 | <= 0.05 | -81.29 |
| search | S6 | vout_min | 1.55 | >= 4.5 | -0.65 |
| search | S6 | ripple | 4.14 | <= 0.05 | -81.80 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 1.27 | >= 4.5 | -0.72 |
| heldout | H1 | ripple | 2.69 | <= 0.05 | -52.75 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 3.08 | >= 4.5 | -0.31 |
| heldout | H2 | vout_max | 5.98 | <= 5.5 | -0.09 |
| heldout | H2 | ripple | 4.72 | <= 0.05 | -93.31 |
| heldout | H3 | vout_min | 1.15 | >= 4.5 | -0.75 |
| heldout | H3 | ripple | 7.07 | <= 0.05 | -140.37 |
| heldout | H4 | vout_min | 1.16 | >= 4.5 | -0.74 |
| heldout | H4 | ripple | 6.12 | <= 0.05 | -121.31 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4735 s |
| model calls | 27 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 1647 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 31691 s |
| simulation wall time | 4732 s |
| screening simulations | 963 |
| screening wall time | 929 s |
| value sizing wall time | 1880 s |
| designs proposed / invalid / duplicate | 80 / 0 / 0 |
| structures / passed the screen | 80 / 29 |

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
