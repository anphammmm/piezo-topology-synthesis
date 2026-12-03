# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/ga/seed8`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -440064 % S4 -2059873 % S6 -936306 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 28f010b64735 | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | c9654044ecba | screen_failed | S2 -391544 % S4 -1832759 % S6 -849599 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | cc1cb042405f | screen_failed | S2 -6 % S4 -24 % S6 -40 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | a8bf84bd355a | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | 9002e77b3583 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 7e2e26488c7e | screen_failed | S2 -416212 % S4 -1948225 % S6 -885557 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 25b79cbdd44c | screen_failed | S2 -3249 % S4 -15207 % S6 -6940 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 5f872fa62620 | screen_failed | S2 -342317 % S4 -1602308 % S6 -742896 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 0970af61af98 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 2f89cd032a7f | screen_failed | S2 -21 % S4 -97 % S6 -47 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | f819f753dbeb | screen_failed | S2 -201515 % S4 -943262 % S6 -428756 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 9733bdb53446 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | caafcc2a6378 | screen_failed | S2 -753 % S4 -3525 % S6 -1602 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | d1e34d663088 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | d451e6eb62be | screen_failed | S2 -392739 % S4 -1838354 % S6 -852201 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 9c5d3b7145f4 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | e3f9cb61afa2 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 0a60435797e1 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | e992f72da282 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 711eece7bf75 | screen_failed | S2 -402703 % S4 -1884991 % S6 -856814 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 4caaa2c1b2b5 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 44e7d3994e21 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 6eb14e7e7c59 | screen_failed | S2 -383165 % S4 -1793537 % S6 -815244 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 61e41ee75a8f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 9be91eed3d0c | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | e685f984fbc8 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | b20b9bc5b1ae | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 036ebfec8ba1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 6d24717c9c25 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 6610dad1531f | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | dd963b48af8b | screen_failed | S2 -0 % S4 -0 % S6 -3 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 529b9e9ca019 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 56907c28dcba | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 47ebfe8759ca | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 33b70edcf223 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 92b6f8a4304e | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | e9aff6d9ce98 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 6664b9bfece0 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | a3f56d6ebe34 | screen_failed | S2 -326197 % S4 -1526879 % S6 -713925 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | d78a0b601140 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | f9b52e3c9857 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 2ad87c311645 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 7ebc1676f980 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | e2ce4f987415 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 9d4aaa83d631 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | ddef89853042 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 23009f3390fb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 0ca434af5b9d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | b3a9af31f494 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 58d5e34507c0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 3885f5311e8f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | c2e78f1e8940 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 50e025b38f83 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | dcb76d956ec2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 175c0d8d59a5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 246cd6c8d903 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | edb396e8a0b6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 9d65a473d219 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 934fd2d36b3d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 1697de19f6c6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 076dc5ebf071 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 8c4d5ffc0f09 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 0f92d23f9032 | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 185a8a37938a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 36ed4ce2b5c2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 10590e4727ef | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 5a8021f07f86 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 402d99346f35 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 3f37447f4337 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | c9df7ca66bbf | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 9b4f4643c70a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | aaa3a1574520 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 6029a563e81e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | d8ec72ccd422 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 9759271571bf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 1210dedc4647 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | ff203f285413 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 510c3f1a7380 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 50ef3007d2f2 | screen_failed | S2 -1 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 3c1b6c5c15f6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 3a4d049eebd8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 59cd19150309 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 0ae18412f03c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 1478f2862994 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 504e36cc1366 | screen_failed | S2 -277692 % S4 -1299833 % S6 -602092 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 60407b87c475 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 8b7b509f0ab3 | screen_failed | S2 21 % S4 28 % S6 30 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 3f0cee66af92 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 2435f482b954 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | d55a0093711e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | e095485cf2db | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 8edada62b4bb | screen_failed | S2 -154322 % S4 -722357 % S6 -328344 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 91118a328c02 | evaluated | S2 201 % S4 398 % S6 354 % | c0001 | 0/6 | 3.65 | overvoltage / not_settled / ripple |
| 32 | 2 | ga-095 | new_topology | 3f603067a4f9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | cc831d77c8d9 | screen_failed | S2 1 % S4 0 % S6 4 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | f798a41aa60d | screen_failed | S2 1 % S4 3 % S6 4 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 234ac674d355 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 9be7fbce4353 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | b7c46349c154 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 2acbcf5564bc | screen_failed | S2 7 % S4 10 % S6 17 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 734ef666b2cc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 8322f8189569 | evaluated | S2 202 % S4 396 % S6 356 % | c0026 | 0/6 | 3.66 | overvoltage / not_settled / ripple |
| 35 | 2 | ga-104 | new_topology | 9f5b75ff5764 | screen_failed | S2 8 % S4 25 % S6 16 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 52d298f77166 | screen_failed | S2 -1366 % S4 -6396 % S6 -2907 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 1b4bcf51e3e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 663a3086d204 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 960d69530d97 | evaluated | S2 201 % S4 393 % S6 367 % | c0035 | 0/6 | 3.68 | overvoltage / not_settled / ripple |
| 37 | 1 | ga-109 | new_topology | 1981836a72a4 | evaluated | S2 199 % S4 389 % S6 362 % | c0044 | 0/6 | 7.88 | underpower / ripple |
| 37 | 2 | ga-110 | new_topology | 412401697b90 | screen_failed | S2 0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 915b56db538a | screen_failed | S2 -2 % S4 -9 % S6 -60 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | aa8b8816e7cd | screen_failed | S2 8 % S4 24 % S6 15 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 1b9d3d4e6d2c | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | fd6ca98a3d5a | evaluated | S2 198 % S4 388 % S6 361 % | c0053 | 0/6 | 7.87 | underpower / ripple |
| 39 | 1 | ga-115 | new_topology | 2f8e670236a0 | evaluated | S2 204 % S4 404 % S6 361 % | c0062 | 0/6 | 3.65 | overvoltage / not_settled / ripple |
| 39 | 2 | ga-116 | new_topology | 7c9a27b75390 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 36bf0506df7c | evaluated | S2 123 % S4 342 % S6 278 % | c0063 | 0/6 | -8.44 | underpower / ripple |
| 40 | 1 | ga-118 | new_topology | 899297e5f480 | evaluated | S2 201 % S4 393 % S6 361 % | c0072 | 0/6 | 7.84 | underpower / ripple |
| 40 | 2 | ga-119 | new_topology | 68045dae4006 | evaluated | S2 202 % S4 400 % S6 371 % | c0073 | 0/6 | 7.88 | underpower / ripple |
| 40 | 3 | ga-120 | new_topology | fbd3d83b0774 | evaluated | S2 134 % S4 208 % S6 251 % | c0074 | 0/6 | -2.36 | underpower / overvoltage / not_settled / ripple |
| 41 | 1 | ga-121 | new_topology | 9917c7296820 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | f252dbe411f4 | evaluated | S2 175 % S4 279 % S6 316 % | c0083 | 0/6 | 2.73 | underpower / overvoltage / ripple |
| 41 | 3 | ga-123 | new_topology | c63058695076 | evaluated | S2 208 % S4 460 % S6 567 % | c0084 | 0/6 | 0.80 | underpower / overvoltage / not_settled / ripple |
| 42 | 1 | ga-124 | new_topology | 91b2c359fca7 | evaluated | S2 201 % S4 392 % S6 358 % | c0093 | 0/6 | 7.84 | underpower / ripple |
| 42 | 2 | ga-125 | new_topology | 1801753707e1 | evaluated | S2 121 % S4 152 % S6 170 % | c0094 | 0/6 | 7.24 | underpower / ripple |
| 42 | 3 | ga-126 | new_topology | b2ee0a65cd80 | evaluated | S2 205 % S4 404 % S6 364 % | c0095 | 0/6 | 7.88 | underpower / ripple |
| 43 | 1 | ga-127 | new_topology | 9c41974d1a9b | screen_failed | S2 0 % S4 0 % S6 -1 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 0c7a49d64aad | evaluated | S2 202 % S4 402 % S6 357 % | c0104 | 0/6 | 3.65 | overvoltage / not_settled / ripple |
| 43 | 3 | ga-129 | new_topology | 4cf2caf3121c | evaluated | S2 203 % S4 393 % S6 371 % | c0105 | 0/6 | 7.88 | underpower / ripple |
| 44 | 1 | ga-130 | new_topology | becdf0796c53 | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 139786327e49 | evaluated | S2 212 % S4 439 % S6 379 % | c0114 | 0/6 | 8.01 | underpower / ripple |
| 44 | 3 | ga-132 | new_topology | 1becd0ea2c1f | evaluated | S2 203 % S4 403 % S6 367 % | c0115 | 0/6 | 7.88 | underpower / ripple |
| 45 | 1 | ga-133 | new_topology | 862dfe3a488a | evaluated | S2 169 % S4 164 % S6 296 % | c0124 | 0/6 | -0.76 | underpower / ripple |
| 45 | 2 | ga-134 | new_topology | 303993029748 | evaluated | S2 205 % S4 409 % S6 378 % | c0125 | 0/6 | 3.66 | overvoltage / not_settled / ripple |
| 45 | 3 | ga-135 | new_topology | 6e180f5d9acf | evaluated | S2 203 % S4 397 % S6 372 % | c0126 | 0/6 | 7.88 | underpower / ripple |
| 46 | 1 | ga-136 | new_topology | b766e8c8426f | screen_failed | S2 -1 % S4 -4 % S6 -7 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | df356794477b | evaluated | S2 203 % S4 393 % S6 371 % | c0135 | 0/6 | 7.87 | underpower / ripple |
| 46 | 3 | ga-138 | new_topology | 4214b712bf19 | evaluated | S2 193 % S4 352 % S6 352 % | c0136 | 0/6 | 7.64 | underpower / ripple |
| 47 | 1 | ga-139 | new_topology | 2e598c79a5c4 | evaluated | S2 202 % S4 394 % S6 369 % | c0145 | 0/6 | 7.88 | underpower / ripple |
| 47 | 2 | ga-140 | new_topology | ac4cbeff4cf7 | evaluated | S2 199 % S4 390 % S6 363 % | c0146 | 0/6 | 7.86 | underpower / ripple |
| 47 | 3 | ga-141 | new_topology | 764e797006fc | evaluated | S2 204 % S4 404 % S6 376 % | c0147 | 0/6 | 3.67 | overvoltage / not_settled / ripple |
| 48 | 1 | ga-142 | new_topology | 8b7bd20d7bd3 | evaluated | S2 203 % S4 393 % S6 371 % | c0156 | 0/6 | 7.88 | underpower / ripple |
| 48 | 2 | ga-143 | new_topology | 8c853bfbda88 | evaluated | S2 193 % S4 355 % S6 351 % | c0157 | 0/6 | 7.87 | underpower / ripple |
| 48 | 3 | ga-144 | new_topology | 651f08d2a41e | evaluated | S2 201 % S4 398 % S6 368 % | c0158 | 0/6 | 3.67 | overvoltage / not_settled / ripple |
| 49 | 1 | ga-145 | new_topology | bcebfe6b72d1 | evaluated | S2 203 % S4 402 % S6 360 % | c0167 | 0/6 | 7.86 | underpower / ripple |
| 49 | 2 | ga-146 | new_topology | 6a2f848a9cff | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 5836c60ed808 | evaluated | S2 188 % S4 332 % S6 333 % | c0168 | 0/6 | 7.72 | underpower / ripple |
| 50 | 1 | ga-148 | new_topology | d333a6ef642b | evaluated | S2 279 % S4 839 % S6 566 % | c0177 | 0/6 | 7.88 | underpower / ripple |
| 50 | 2 | ga-149 | new_topology | 304a0a05c1cb | evaluated | S2 212 % S4 441 % S6 381 % | c0178 | 0/6 | 8.01 | underpower / ripple |
| 50 | 3 | ga-150 | new_topology | 521d917a2ff5 | evaluated | S2 203 % S4 394 % S6 372 % | c0179 | 0/6 | 7.86 | underpower / ripple |
| 51 | 1 | ga-151 | new_topology | 5e41828ba0b3 | screen_failed | S2 -1 % S4 -5 % S6 -32 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | f53166a676ec | evaluated | S2 213 % S4 442 % S6 382 % | c0188 | 0/6 | 3.62 | overvoltage / not_settled / ripple |
| 51 | 3 | ga-153 | new_topology | 97da4cc8e9b4 | evaluated | S2 203 % S4 396 % S6 371 % | c0189 | 0/6 | 7.88 | underpower / ripple |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-094 | 40 | 3.65 | 3.69 | c0015 | 0/6 |
| c0044 | ga-109 | 48 | 7.88 | 7.88 | c0064 | 0/6 |
| c0073 | ga-119 | 8 | 7.88 | 7.88 | c0110 | 0/6 |
| c0114 | ga-131 | 48 | 8.01 | 8.01 | c0162 | 0/6 |
| c0178 | ga-149 | 16 | 8.01 | 8.01 | c0193 | 0/6 |

198 designs evaluated on the search conditions, 37 distinct structures (excluding the reference).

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
| S2 | 6 % |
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
| wall time | 2706 s |
| model calls | 52 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3191 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18094 s |
| simulation wall time | 2704 s |
| screening simulations | 1839 |
| screening wall time | 1110 s |
| value sizing wall time | 1091 s |
| designs proposed / invalid / duplicate | 153 / 0 / 0 |
| structures / passed the screen | 153 / 37 |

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
