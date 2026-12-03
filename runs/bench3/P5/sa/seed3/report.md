# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/sa/seed3`. Stop reason: **sim_budget**. Selected design: **c0034** (sa-181).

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
| 1 | 1 | sa-001 | new_topology | b466296f34ac | screen_failed | S2 -114191 % S4 -761271 % S6 -258679 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -147107 % S4 -980714 % S6 -323636 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | a6b341814b25 | screen_failed | S2 -104089 % S4 -693928 % S6 -228996 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 20616d059327 | screen_failed | S2 -114598 % S4 -763984 % S6 -252115 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 7a7466b9a7fa | screen_failed | S2 -101180 % S4 -674532 % S6 -222596 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 0a661cd3a651 | screen_failed | S2 -114598 % S4 -763984 % S6 -252115 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | fee8917fac2c | screen_failed | S2 -114598 % S4 -763984 % S6 -252115 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 8428ccec5ec7 | screen_failed | S2 -114197 % S4 -761338 % S6 -251239 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | df33854fea89 | screen_failed | S2 -98686 % S4 -657904 % S6 -217108 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 844cfcec8b50 | screen_failed | S2 -104098 % S4 -693989 % S6 -229016 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 9979c9d9fc62 | screen_failed | S2 -110594 % S4 -737296 % S6 -243308 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | ee6ee0c283d2 | screen_failed | S2 -114598 % S4 -763983 % S6 -252115 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | ec9206a73c8b | screen_failed | S2 -98693 % S4 -657933 % S6 -217120 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 2e354c6cbde1 | screen_failed | S2 -98686 % S4 -657904 % S6 -217108 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 8f689364a3d0 | screen_failed | S2 -114598 % S4 -763984 % S6 -252115 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 7a23f3d5930c | screen_failed | S2 -114598 % S4 -763984 % S6 -252118 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 2a8a07fa1f4a | screen_failed | S2 -114598 % S4 -763984 % S6 -252115 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 192e5e4dfeee | screen_failed | S2 -114598 % S4 -763984 % S6 -252115 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | bc0a5816119e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 8fc9f2413518 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 1cdd3e17cdca | screen_failed | S2 -114598 % S4 -763984 % S6 -252115 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | e4212c0c2991 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 5d42885bb242 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | f7350a855847 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | b8802ec66d5d | screen_failed | S2 -48107 % S4 -320713 % S6 -118605 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 6cbe5876dc40 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 6daa477449c8 | screen_failed | S2 -56 % S4 -376 % S6 -131 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 7d7b8f7ee630 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | d86f2299919b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | a005c67f7a34 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | b01de1211df5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 27625f969831 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | a79043613b55 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 256411edbb9b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | a472dbc420ab | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 92ab69086bc0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 50fbad93cb47 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 2ba668e8239e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 456bbf12f240 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | aaadd65ad962 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 385218ccbb50 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | aca52a010a3b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 33daef328e41 | screen_failed | S2 -5 % S4 -33 % S6 -22 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 842ef1eee5a5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 92abbe054a0a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 5186c14ec770 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 24485c5419bc | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 9b1bd5887243 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 0b0ec82a2dfc | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | e70f9131a94b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | d439107d8514 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 92271f7e052f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | d8dfd5500e24 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 014e94a939b9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 86699343b660 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 8deca0159896 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 54f65d2e46b9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 245d0c44b302 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | bbc72f43ba0d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 1be28eaceda1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | da00b076f03e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 0dc2048b9679 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | e41e0fddeb9e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 2f6c4c044d43 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | db80fa336fd2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 1d72088544de | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | a4d359584f8f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | caf0dcf79c4b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 052dcd1bb370 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 16dae7d982b4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | a9b001a64d58 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 05486a315a59 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | fd3bf8d75be4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | c2048091e011 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | f24c2bfabe01 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | b5459266dcff | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 220a87511d71 | screen_failed | S2 -4 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 9dc8aa10bfd9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 5d26f37aaffe | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | f6a4162dad87 | screen_failed | S2 -4 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 3a1535c0208e | screen_failed | S2 -4 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 3678f5914a51 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 3fc0a91694ee | screen_failed | S2 -5 % S4 -30 % S6 -15 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | a0e3fba6aef8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 97021b3a8a73 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | a68f46eaf629 | screen_failed | S2 -4 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | f449c48a4954 | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 406add16fd46 | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | cdf3bde626f3 | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 130a72ebfa18 | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 877587af282e | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 92df54c378a1 | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | d4ccb80d3446 | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 7aa78110079b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 56c24f120a4e | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | b9f085cc80de | screen_failed | S2 7 % S4 -28 % S6 -4 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 3fe50e21b12e | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 8b763876ccec | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 8f0adcd1b2ac | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | c541010ee305 | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 6a134abaf55f | screen_failed | S2 -4 % S4 -28 % S6 2 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 6a4ec39daf4e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 98438cd497a3 | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | b737770e1e55 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 3a581108b30b | screen_failed | S2 -4 % S4 -26 % S6 1 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | a16cd79ce104 | screen_failed | S2 -5 % S4 -30 % S6 -7 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | f53af37ea43e | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 1cc1356220bb | screen_failed | S2 -5 % S4 -33 % S6 -16 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | a92ed914e204 | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 13268b7e1e8d | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 1b026bffd0d5 | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | ea4b963fedd6 | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 0d8cfbc26c91 | screen_failed | S2 -4 % S4 -26 % S6 0 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 400d89e44931 | screen_failed | S2 -4 % S4 -26 % S6 -0 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 9eb2c160705c | screen_failed | S2 -4 % S4 -28 % S6 1 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 97f3364d066d | screen_failed | S4 -27 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 8e8809ca70a1 | screen_failed | S2 -5 % S4 -33 % S6 -16 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 712c5523b4e8 | screen_failed | S2 -4 % S4 -28 % S6 1 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 199e241fa830 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | b56490aa82a6 | screen_failed | S2 -4 % S4 -28 % S6 1 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | ecaf74525c14 | screen_failed | S2 -3 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | b89a66899eee | screen_failed | S2 -4 % S4 -28 % S6 -1 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 9cd4a111a631 | screen_failed | S2 -4 % S4 -28 % S6 1 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | ec715862b541 | screen_failed | S2 -3 % S4 -25 % S6 -8 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 95d8bae60242 | screen_failed | S2 -5 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | a698e2c7fc26 | screen_failed | S2 -3 % S4 -25 % S6 -7 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 9fd2b1c00799 | screen_failed | S2 -3 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 92d98e77e69e | screen_failed | S2 -3 % S4 -25 % S6 -8 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | da4ffa6a9712 | screen_failed | S2 -3 % S4 -25 % S6 -8 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | e0fbc98a0001 | screen_failed | S2 -3 % S4 -24 % S6 -5 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 81c213d057a8 | screen_failed | S2 -3 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | f3a9b95a1986 | screen_failed | S2 -3 % S4 -25 % S6 -8 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 69d8ac4b84d8 | screen_failed | S2 -3 % S4 -26 % S6 3 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 3439854f7268 | screen_failed | S2 -3 % S4 -27 % S6 -19 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | d0d9387ac3b8 | screen_failed | S2 -3 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 80074949ffca | screen_failed | S2 -3 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 1077af847c40 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | cc41b24f9ea5 | screen_failed | S2 -3 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 4780364f9bd9 | screen_failed | S2 -3 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 048f871684b7 | screen_failed | S2 -3 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 0e69aa6bb76e | screen_failed | S2 -5 % S4 -32 % S6 -23 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 41c5d6dc7188 | screen_failed | S2 -3 % S4 -25 % S6 -8 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | d0a26cd2855e | screen_failed | S2 6 % S4 42 % S6 5 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | ae4529162f0f | screen_failed | S2 -4 % S4 -29 % S6 -13 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 72b224d01102 | screen_failed | S2 6 % S4 42 % S6 5 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 7e7b561a927b | screen_failed | S2 -46 % S4 -305 % S6 -109 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 44b323cfb976 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 66ce2a068c63 | screen_failed | S2 -5 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | bf38013ee548 | screen_failed | S2 2 % S4 17 % S6 -5 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | eee413647719 | screen_failed | S2 6 % S4 41 % S6 5 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 0f4e69aaa3a0 | screen_failed | S2 -3 % S4 -18 % S6 -18 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 79213636ff3a | screen_failed | S2 13 % S4 91 % S6 23 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | d94bdbdffa1e | screen_failed | S2 6 % S4 609 % S6 5 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | bcef82f63bab | screen_failed | S2 13 % S4 91 % S6 23 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | cbb98d203c76 | screen_failed | S2 -5 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 9c658418e410 | screen_failed | S2 8 % S4 53 % S6 9 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | e458b102b10a | screen_failed | S2 1 % S4 7 % S6 31 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 9a8622f6ca6e | screen_failed | S2 13 % S4 88 % S6 23 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | fba757a11486 | screen_failed | S2 13 % S4 87 % S6 21 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | ad4d25420df5 | screen_failed | S2 -5 % S4 -31 % S6 -16 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 0ce8d477366d | screen_failed | S2 -3 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 3f0a5d30985e | screen_failed | S2 12 % S4 85 % S6 22 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 85e211c253ad | screen_failed | S2 7 % S4 51 % S6 9 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | b949a6c3715e | screen_failed | S2 12 % S4 85 % S6 21 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 30d348a8f627 | screen_failed | S2 -6 % S4 -34 % S6 -12 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | ad2cf47f637e | screen_failed | S2 0 % S4 5 % S6 30 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | a88318bc2f49 | screen_failed | S2 -6 % S4 -34 % S6 -12 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 5541db7b7534 | screen_failed | S2 12 % S4 85 % S6 21 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | f33cd03bedb3 | screen_failed | S2 18 % S4 120 % S6 36 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | a329869dfe0c | screen_failed | S2 12 % S4 85 % S6 21 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | c5669c521000 | screen_failed | S2 12 % S4 85 % S6 21 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 156766a00847 | screen_failed | S2 18 % S4 120 % S6 36 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | d5e7f7f92418 | screen_failed | S2 -5 % S4 -31 % S6 -13 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 0741435c1cc6 | screen_failed | S2 -2 % S4 -16 % S6 -11 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 37f1b6ec0e5d | screen_failed | S2 -3 % S4 -26 % S6 -8 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 32758fc2dce1 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | 9f0f3f925f81 | screen_failed | S2 18 % S4 124 % S6 37 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | 4ff18acdb076 | screen_failed | S2 -3 % S4 -25 % S6 -7 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | e17b7ce911d8 | screen_failed | S2 13 % S4 88 % S6 24 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 5dc97980988c | screen_failed | S2 18 % S4 124 % S6 37 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | b72d933e2325 | evaluated | S2 254 % S4 1423 % S6 591 % | c0001 | 0/6 | -14.47 | underpower / overvoltage / not_settled / ripple |
| 61 | 2 | sa-182 | new_topology | 11340a2c4be9 | screen_failed | S2 -6 % S4 -34 % S6 -12 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 0e784af5a7c6 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | ba379252973c | screen_failed | S2 15 % S4 105 % S6 29 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | 19e6d8a42735 | screen_failed | S2 18 % S4 123 % S6 37 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | 79fad3d4dc2c | screen_failed | S2 12 % S4 83 % S6 21 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | 320a53368bc1 | screen_failed | S2 18 % S4 123 % S6 37 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | 75cc53ed4ed7 | screen_failed | S2 18 % S4 125 % S6 37 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | bbe7a2edab1c | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | c3a91d8f6c84 | screen_failed | S2 -5 % S4 -30 % S6 -14 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | 89d4cd1c0a11 | screen_failed | S2 19 % S4 127 % S6 37 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 4c29024635e0 | screen_failed | S2 18 % S4 119 % S6 14 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | 5c06123c303f | screen_failed | S2 -251 % S4 -1663 % S6 -556 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | 7c8aa69ab5af | screen_failed | S2 13 % S4 92 % S6 23 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | 6d003fbf614a | screen_failed | S2 -5 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | 5deb135bc139 | screen_failed | S2 19 % S4 127 % S6 37 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 35265355ad54 | screen_failed | S2 19 % S4 131 % S6 39 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | c7dde1ec48bd | screen_failed | S2 19 % S4 127 % S6 37 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | 1e8f63d8d74c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | fef97de4f380 | screen_failed | S2 -4 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | 9076add100ca | screen_failed | S2 -6 % S4 -34 % S6 -12 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | 4f83021336ae | screen_failed | S2 19 % S4 131 % S6 39 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | 0959ff2185e8 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | b8ad54f5bda6 | screen_failed | S2 -4 % S4 -23 % S6 -8 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 693a49d04642 | screen_failed | S2 19 % S4 131 % S6 39 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | bd2feecba4ff | screen_failed | S2 -5 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | f7650acc215f | screen_failed | S2 19 % S4 130 % S6 39 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | 7f0a71e5fee5 | screen_failed | S2 -5 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | f2a2a1111294 | screen_failed | S2 -3 % S4 -25 % S6 -7 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | f131a96777aa | screen_failed | S2 19 % S4 131 % S6 39 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | e779ad9a658a | screen_failed | S2 -4 % S4 -24 % S6 1 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 5e0cebb72c80 | screen_failed | S2 19 % S4 131 % S6 39 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | 7a770e866a65 | screen_failed | S2 19 % S4 131 % S6 39 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | a0845149fe4e | screen_failed | S2 -13212 % S4 -88078 % S6 -29078 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | 7cd16c275942 | screen_failed | S2 8 % S4 59 % S6 13 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | bae2047d74f9 | screen_failed | S2 19 % S4 130 % S6 39 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | 493557b86444 | screen_failed | S2 -5 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | f7ca03ede6a8 | screen_failed | S2 19 % S4 130 % S6 39 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | b601015c68a9 | screen_failed | S2 19 % S4 131 % S6 39 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | 849ea8251fb5 | screen_failed | S2 16 % S4 106 % S6 29 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | 90c574649269 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | 0d552fe7a97d | screen_failed | S2 19 % S4 131 % S6 39 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | c42b651b6ee4 | screen_failed | S2 -6 % S4 -34 % S6 -12 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | 09aaa5050860 | screen_failed | S2 -5 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | 5bad3cde8905 | screen_failed | S2 -0 % S4 -2 % S6 -8 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-181 | 48 | -14.47 | 13.45 | c0034 | 0/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0034**: sa-181 (origin size, topology b72d933e2325)

```
D1 D pzn out DSCH
C1 C n3 n1 4.7e-05
C2 C pzp n4 1.42e-05
L1 L n3 n4 0.000172
R1 R n5 n6 1.46e+05
D2 D 0 n5 DSI
C3 C n4 pzp 7.08e-08
R2 R n2 n4 2.01e+05
D3 D n2 n6 DSCH
C4 C 0 n5 2.68e-05
S1 S n3 pzp ctrl=G1
S2 S n6 0 ctrl=G1
L2 L n1 0 8.09e-05
C5 C n1 out 8.67e-08
D4 D pzp pzn DSI
G1 SYNC ton=5.62e-05s phase=0.111 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.4 | 2.75 | 646 | 0.00117 | 17.5 | 24.7 | ok | ok | **FAIL** | ok | ok |
| S2 | 1.43 | 1.83 | 759 | 0.0492 | 13.9 | 22.6 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 9.89 | 10.2 | 498 | 0.00117 | 44.4 | 55.5 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.17 | 6.23 | 248 | 0.00117 | 4.71 | 7.61 | ok | **FAIL** | **FAIL** | ok | ok |
| S5 | 2.57 | 3.19 | 626 | 0.00144 | 14.1 | 19.8 | ok | ok | **FAIL** | ok | ok |
| S6 | 2.16 | 2.5 | 637 | 0.00117 | 14.2 | 20.5 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.93 | 3.18 | 398 | 0.00117 | 7.96 | 12.1 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.28 | 2.68 | 728 | 0.00931 | 23.8 | 34 | ok | ok | **FAIL** | ok | ok |
| H3 | 12.6 | 50.7 | 198 | 0.00117 | 15.9 | 29.5 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.55 | 2.01 | 895 | 0.0294 | 12.3 | 21 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0034: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.646 | <= 0.02 | -31.29 |
| search | S2 | vout_min | 1.43 | >= 1.8 | -0.21 |
| search | S2 | ripple | 0.759 | <= 0.02 | -36.96 |
| search | S3 | vout_max | 10.2 | <= 3.6 | -1.82 |
| search | S3 | ripple | 0.498 | <= 0.02 | -23.91 |
| search | S4 | vout_max | 6.23 | <= 3.6 | -0.73 |
| search | S4 | ripple | 0.248 | <= 0.02 | -11.39 |
| search | S5 | ripple | 0.626 | <= 0.02 | -30.31 |
| search | S6 | ripple | 0.637 | <= 0.02 | -30.86 |
| heldout | H1 | ripple | 0.398 | <= 0.02 | -18.90 |
| heldout | H2 | ripple | 0.728 | <= 0.02 | -35.39 |
| heldout | H3 | vout_max | 50.7 | <= 3.6 | -13.08 |
| heldout | H3 | ripple | 0.198 | <= 0.02 | -8.90 |
| heldout | H4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| heldout | H4 | ripple | 0.895 | <= 0.02 | -43.74 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3416 s |
| model calls | 75 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21828 s |
| simulation wall time | 3413 s |
| screening simulations | 2703 |
| screening wall time | 2192 s |
| value sizing wall time | 752 s |
| designs proposed / invalid / duplicate | 225 / 0 / 0 |
| structures / passed the screen | 225 / 1 |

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
