# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/sa/seed8`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -936305 % S4 -4400634 % S6 -2059872 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 28f010b64735 | screen_failed | S2 -13 % S4 -60 % S6 -29 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | c9654044ecba | screen_failed | S2 -889793 % S4 -4182027 % S6 -1976968 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 8226aabafc7d | screen_failed | S2 -12 % S4 -55 % S6 -34 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 35c335fc0ce9 | screen_failed | S2 -997 % S4 -4686 % S6 -2206 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 6555655dab81 | screen_failed | S2 -12 % S4 -55 % S6 -29 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | f9418a94fe63 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 985cb5f03af4 | screen_failed | S2 -12 % S4 -54 % S6 -26 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 65e0e140861a | screen_failed | S2 -11 % S4 -55 % S6 -27 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 91655fbdeab1 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 6110b584c029 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | e9e8bb2612d4 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 5bf33b2d55d5 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 00409ea6b85f | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 850399c13efd | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 64c0d7924c20 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 73d11cbd03a2 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 741152f26f65 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | c6673966513b | screen_failed |  | - | - | - | sim_failed |
| 7 | 2 | sa-020 | new_topology | 963cc56781b5 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 643c92004213 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 32e7231677af | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | ff818d225669 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 0d05cda5e8c8 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | d78fdcb19038 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 1649ee3bf0cb | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 729a2233518e | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | e31c9bcee99a | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 5367ae2dba31 | screen_failed |  | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 2fb105bd4ca5 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 15d1287e3cae | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 7e0531514d28 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | d327879ce322 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 66fd7cbce021 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 7e4c12238ee2 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 23078abb67b8 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | a6effd07b675 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 608ba369b83e | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 49aa71a02cdd | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 12599be6c9a3 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | fe351f5818bd | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | b17750bc587a | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | ceae17998fd3 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | a3df8e902daa | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | f2d99a6f2d62 | screen_failed |  | - | - | - | sim_failed |
| 16 | 1 | sa-046 | new_topology | 93306692c1fa | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 7b75f087e76e | screen_failed | S4 -53 % S6 -25 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | d99614fc66ed | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 6b55c9352050 | screen_failed | S2 -66 % S4 -312 % S6 -147 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 3ed625693ba9 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 574d6c417699 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 2c176a42dc82 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | a8f72a356268 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 2fd85cc6b58c | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | d1ef9e2cbafa | screen_failed | S4 -52 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 9b32fdbe8453 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 18c5b6e5870b | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | ec896c56fa54 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | b2dac800cff4 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | bf843f81a558 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 519b1044778f | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 2c0732ea8779 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | a151d3f567f5 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | e2df62d08c5d | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 26622ca2582b | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 5655176411b1 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | eb40f1e190bf | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | f0b2b760f327 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 53d35caba24e | screen_failed |  | - | - | - | sim_failed |
| 24 | 1 | sa-070 | new_topology | 5f4ab513dc14 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | baed4bfb051e | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | afa9ffd52b49 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | c31d960081bc | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | be4908ca59d8 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | deb105a49e3a | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |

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

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3770 s |
| model calls | 25 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 1073 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19876 s |
| simulation wall time | 3769 s |
| screening simulations | 903 |
| screening wall time | 3596 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 75 / 0 / 0 |
| structures / passed the screen | 75 / 0 |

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
