# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/sa/seed3`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | b466296f34ac | screen_failed | S2 -517643 % S4 -761240 % S6 -160228 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -666886 % S4 -980714 % S6 -196143 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | a6b341814b25 | screen_failed | S2 -471871 % S4 -693928 % S6 -138786 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 20616d059327 | screen_failed | S2 -519509 % S4 -763984 % S6 -152797 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 7a7466b9a7fa | screen_failed | S2 -458682 % S4 -674532 % S6 -134906 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 0a661cd3a651 | screen_failed | S2 -519509 % S4 -763984 % S6 -152797 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | fee8917fac2c | screen_failed | S2 -519509 % S4 -763984 % S6 -152797 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 8428ccec5ec7 | screen_failed | S2 -517686 % S4 -761315 % S6 -152262 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | df33854fea89 | screen_failed | S2 -447375 % S4 -657904 % S6 -131581 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 844cfcec8b50 | screen_failed | S2 -471912 % S4 -693989 % S6 -138798 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 9979c9d9fc62 | screen_failed | S2 -501362 % S4 -737296 % S6 -147459 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | ee6ee0c283d2 | screen_failed | S2 -519509 % S4 -763983 % S6 -152797 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | ec9206a73c8b | screen_failed | S2 -447392 % S4 -657922 % S6 -131590 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 2e354c6cbde1 | screen_failed | S2 -447375 % S4 -657904 % S6 -131581 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 8f689364a3d0 | screen_failed | S2 -519509 % S4 -763984 % S6 -152797 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 7a23f3d5930c | screen_failed | S2 -519509 % S4 -763984 % S6 -152808 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 2a8a07fa1f4a | screen_failed | S2 -519509 % S4 -763984 % S6 -152797 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 192e5e4dfeee | screen_failed | S2 -519509 % S4 -763984 % S6 -152797 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | bc0a5816119e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 8fc9f2413518 | screen_failed | S2 -23 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 1cdd3e17cdca | screen_failed | S2 -519509 % S4 -763984 % S6 -152797 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | e4212c0c2991 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 5d42885bb242 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | f7350a855847 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | b8802ec66d5d | screen_failed | S2 -218085 % S4 -320713 % S6 -77788 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 6cbe5876dc40 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 6daa477449c8 | screen_failed | S2 -138 % S4 -211 % S6 -79 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 7d7b8f7ee630 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | d86f2299919b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | a005c67f7a34 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | b01de1211df5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 27625f969831 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | a79043613b55 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 930b92224596 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 4a18e7b73a38 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | c34ceb42cade | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | beebdcbad277 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | d7dd989748b3 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | de3f3903e6eb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 0513a8f09869 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 6d81dbc51064 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | abc8b10c52de | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 7173db80bfce | screen_failed | S2 -437946 % S4 -644038 % S6 -128808 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | abd061d04e7f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 0feaae30732f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 8bdf1de90a00 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 007cf10dc3ef | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 171d5d756e10 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | d8896aa061e8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 8531b49acf4d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | bf3fd9119f29 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | e0fbe3a1581b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 7cf06a49f532 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 53530ef128be | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 85323b389648 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 2916cbefc499 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 0e3d5ec7d5d1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 048d098b9213 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 442b1a640cc0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 51abb3989749 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 472a531db2fb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | bd25c1e4dd80 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 704ab7506f16 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 32ef494a1a58 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 57ba00fd4690 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 8b32dc2df6ea | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | b4eb1f22f3ab | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 5abb507566db | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 46445f6156b7 | screen_failed | S2 -19 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 1e369ded4abf | screen_failed | S2 -391971 % S4 -576428 % S6 -124967 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | b96adc836562 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | bae98f1c6ed3 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 2f80f02f05fa | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 668607263c03 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | b305f5a18021 | screen_failed | S2 -36 % S4 -53 % S6 -15 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 3399757d076d | screen_failed | S2 -10 % S4 -15 % S6 -4 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 52dca26f3545 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 81f1805d153c | screen_failed | S2 12 % S4 15 % S6 37 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 206e31552abd | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | c8a4d1af54b1 | screen_failed | S2 -9 % S4 -16 % S6 17 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 3ee86ece7b5e | screen_failed | S2 -3 % S4 -6 % S6 6 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 20187988e5e8 | screen_failed | S2 13 % S4 18 % S6 24 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 4c83d5a7b053 | screen_failed | S2 7 % S4 9 % S6 10 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | cc4c620d49de | screen_failed | S2 -0 % S4 -2 % S6 5 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 55aa96b77847 | screen_failed | S2 10 % S4 12 % S6 16 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | cae16d43d0d9 | screen_failed | S2 27 % S4 38 % S6 29 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | a8c468f656d1 | screen_failed | S2 14 % S4 18 % S6 24 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 0ff3f4a2b0ec | screen_failed | S2 -13 % S4 -21 % S6 11 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 740d67ccf39f | screen_failed | S2 17 % S4 22 % S6 43 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | eadb7b176ebc | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | aee7788b1e49 | evaluated | S2 105 % S4 66 % S6 68 % | c0001 | 0/6 | -21.77 | sim_failed / underpower / ripple |
| 31 | 2 | sa-092 | new_topology | 736291cbb85a | screen_failed | S2 -13 % S4 -21 % S6 23 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | de2a8e25b56c | screen_failed | S2 -19 % S4 -28 % S6 -4 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 20ae7bb00f9a | screen_failed | S2 18 % S4 24 % S6 43 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 38b122c7dca5 | screen_failed | S2 16 % S4 22 % S6 43 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | cc65c944788e | screen_failed | S2 -19 % S4 -28 % S6 2 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | f9b29d78de34 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 0a204751f127 | screen_failed | S2 24 % S4 8 % S6 50 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 907d5d8c27f5 | screen_failed | S2 3 % S4 2 % S6 22 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | ab5dd11b08ca | screen_failed | S2 -12 % S4 -21 % S6 23 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 3fcf271f044f | screen_failed | S2 4 % S4 -19 % S6 41 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 212f9395a4ba | screen_failed | S2 36 % S4 17 % S6 36 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | fe25e17577f5 | screen_failed | S2 -14 % S4 -23 % S6 -4 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 85377182ab07 | screen_failed | S2 -14 % S4 -22 % S6 -8 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | db3caa36eb2b | screen_failed | S2 -16 % S4 -25 % S6 -4 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | b54c4b10f508 | screen_failed | S2 -14 % S4 -23 % S6 -5 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 69057348dc2e | screen_failed | S2 -8 % S4 -22 % S6 22 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | a5068c46debd | screen_failed | S2 -14 % S4 -23 % S6 -3 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | f6087c481a1f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 69aa53c5336e | screen_failed | S2 -4 % S4 -16 % S6 8 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 4564cbaa7764 | screen_failed | S2 39 % S4 -20 % S6 22 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 50996e19b915 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | d99e9da4b4d7 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 48264e8a89ad | screen_failed | S2 15 % S4 -8 % S6 30 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | c5c4bee0b807 | screen_failed | S2 23 % S4 3 % S6 23 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | fdaa0539dd1d | evaluated | S2 101 % S4 133 % S6 57 % | c0002 | 0/6 | -13.35 | sim_failed / underpower / overvoltage / ripple |
| 39 | 3 | sa-117 | new_topology | 5de794821a00 | screen_failed | S2 11 % S4 -19 % S6 19 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 289736152e3a | screen_failed | S2 10 % S4 -6 % S6 11 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 8b0f912caee2 | screen_failed | S2 -15 % S4 -23 % S6 -6 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | c13addcc7980 | screen_failed | S2 -14 % S4 -23 % S6 -4 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 0ac894c3fb5d | screen_failed | S2 -6 % S4 -20 % S6 47 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 958c133670f4 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 811aa7210f9b | evaluated | S2 94 % S4 51 % S6 57 % | c0003 | 0/6 | 3.48 | underpower / overvoltage / ripple |
| 42 | 1 | sa-124 | new_topology | badab748d5aa | screen_failed | S2 -17 % S4 -26 % S6 -7 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 827d5b68cdfb | screen_failed | S2 80 % S4 45 % S6 51 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 9951ef873e22 | screen_failed | S2 78 % S4 41 % S6 62 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 88d0449ad418 | evaluated | S2 92 % S4 60 % S6 57 % | c0004 | 0/6 | 3.54 | underpower / overvoltage / ripple |
| 43 | 2 | sa-128 | new_topology | 473eef14441f | screen_failed | S2 -15 % S4 -29 % S6 -17 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 9cc9f7fd59a2 | screen_failed | S2 81 % S4 32 % S6 48 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 8d43fa3e778e | screen_failed | S2 64 % S4 64 % S6 50 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 8202e886f3b4 | evaluated | S2 77 % S4 80 % S6 52 % | c0005 | 0/6 | 3.49 | underpower / overvoltage / ripple |
| 44 | 3 | sa-132 | new_topology | 29e05d960483 | screen_failed | S2 5 % S4 6 % S6 -14 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 9c4bb09a2945 | screen_failed | S2 86 % S4 45 % S6 67 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 2878233d2903 | screen_failed | S2 75 % S4 48 % S6 53 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | f3bac4aa072f | screen_failed | S2 80 % S4 35 % S6 50 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | aaff2ad28bd0 | screen_failed | S2 78 % S4 34 % S6 51 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | fe3779d05548 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | b0e82eea0592 | screen_failed | S2 -4 % S4 -28 % S6 -2 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | d30461a13e2e | evaluated | S2 156 % S4 181 % S6 86 % | c0006 | 0/6 | -4.61 | underpower / overvoltage / ripple |
| 47 | 2 | sa-140 | new_topology | 80ab598fdd97 | evaluated | S2 83 % S4 95 % S6 58 % | c0007 | 0/6 | 3.55 | underpower / overvoltage / ripple |
| 47 | 3 | sa-141 | new_topology | 66a6a99e6ab0 | evaluated | S2 261 % S4 375 % S6 142 % | c0008 | 0/6 | 6.50 | underpower / overvoltage / ripple |
| 48 | 1 | sa-142 | new_topology | b6a03e35c7c9 | evaluated | S2 260 % S4 372 % S6 141 % | c0017 | 0/6 | 5.23 | underpower / overvoltage / ripple |
| 48 | 2 | sa-143 | new_topology | 5f13d12ef043 | evaluated | S2 517 % S4 750 % S6 190 % | c0018 | 0/6 | -9.26 | underpower / ripple |
| 48 | 3 | sa-144 | new_topology | f2a7b40a67a4 | evaluated | S2 261 % S4 375 % S6 143 % | c0019 | 0/6 | 1.48 | underpower / ripple |
| 49 | 1 | sa-145 | new_topology | 050a50f9b967 | screen_failed | S2 -12 % S4 -21 % S6 -19 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 6c72775ed6be | evaluated | S2 260 % S4 373 % S6 137 % | c0028 | 0/6 | -10.04 | underpower / ripple |
| 49 | 3 | sa-147 | new_topology | 88cd4f4dcf39 | evaluated | S2 260 % S4 373 % S6 142 % | c0029 | 0/6 | 4.43 | underpower / ripple |
| 50 | 1 | sa-148 | new_topology | bbd2affeb8a1 | evaluated | S2 260 % S4 373 % S6 140 % | c0038 | 0/6 | 5.46 | underpower / ripple |
| 50 | 2 | sa-149 | new_topology | d5a47928c581 | screen_failed | S2 -558 % S4 -828 % S6 -325 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 363fa2522fd4 | evaluated | S2 262 % S4 376 % S6 139 % | c0039 | 0/6 | 2.66 | underpower / ripple |
| 51 | 1 | sa-151 | new_topology | c852db38cc14 | screen_failed | S2 -25 % S4 -34 % S6 -10 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | c5ba8a460649 | evaluated | S2 261 % S4 375 % S6 142 % | c0048 | 0/6 | 2.42 | underpower / ripple |
| 51 | 3 | sa-153 | new_topology | a2ef7c5f4b6c | evaluated | S2 259 % S4 372 % S6 140 % | c0049 | 0/6 | 5.26 | underpower / ripple |
| 52 | 1 | sa-154 | new_topology | dc10f49d1577 | screen_failed | S2 40 % S4 10 % S6 21 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 34f40e09d187 | evaluated | S2 248 % S4 350 % S6 133 % | c0058 | 0/6 | 5.08 | underpower / ripple |
| 52 | 3 | sa-156 | new_topology | f97cee5c644b | evaluated | S2 262 % S4 376 % S6 141 % | c0059 | 0/6 | 6.48 | underpower / ripple |
| 53 | 1 | sa-157 | new_topology | 8cc31e997087 | evaluated | S2 262 % S4 376 % S6 142 % | c0068 | 0/6 | 4.93 | underpower / ripple |
| 53 | 2 | sa-158 | new_topology | c09275ec95c1 | evaluated | S2 262 % S4 375 % S6 143 % | c0069 | 0/6 | 3.11 | underpower / overvoltage / not_settled / ripple |
| 53 | 3 | sa-159 | new_topology | 0324f487a4f4 | evaluated | S2 262 % S4 376 % S6 143 % | c0070 | 0/6 | 1.75 | underpower / overvoltage / not_settled / ripple |
| 54 | 1 | sa-160 | new_topology | f58898b56f0d | evaluated | S2 259 % S4 371 % S6 164 % | c0079 | 0/6 | 4.82 | underpower / ripple |
| 54 | 2 | sa-161 | new_topology | 630cf611612d | evaluated | S2 255 % S4 366 % S6 127 % | c0080 | 0/6 | 2.88 | underpower / ripple |
| 54 | 3 | sa-162 | new_topology | fb700fcfd45f | evaluated | S2 261 % S4 375 % S6 141 % | c0081 | 0/6 | 4.16 | underpower / ripple |
| 55 | 1 | sa-163 | new_topology | 3229ce9511b4 | evaluated | S2 198 % S4 246 % S6 103 % | c0090 | 0/6 | 3.41 | underpower / overvoltage / not_settled / ripple |
| 55 | 2 | sa-164 | new_topology | 14b97461db7b | evaluated | S2 284 % S4 408 % S6 153 % | c0091 | 0/6 | 3.48 | underpower / overvoltage / ripple |
| 55 | 3 | sa-165 | new_topology | b660a72df3ef | evaluated | S2 310 % S4 446 % S6 168 % | c0092 | 0/6 | 4.66 | underpower / ripple |
| 56 | 1 | sa-166 | new_topology | b3ed8fbc6824 | screen_failed | S2 -998 % S4 -1520 % S6 -640 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | f0c0c33e1d21 | screen_failed | S2 -14 % S4 -22 % S6 -6 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 333b8c3daa80 | screen_failed | S2 108 % S4 135 % S6 39 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 291247a27afa | evaluated | S2 382 % S4 553 % S6 209 % | c0109 | 0/6 | 3.22 | underpower / ripple |
| 57 | 2 | sa-170 | new_topology | b0ec7e2f0f70 | evaluated | S2 177 % S4 215 % S6 92 % | c0110 | 0/6 | 2.59 | underpower / overvoltage / not_settled / ripple |
| 57 | 3 | sa-171 | new_topology | bc962f0fe8bf | screen_failed | S2 -91 % S4 -134 % S6 -57 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | cd1d856cfdb6 | evaluated | S2 254 % S4 361 % S6 138 % | c0119 | 0/6 | 6.86 | underpower / overvoltage / ripple |
| 58 | 2 | sa-173 | new_topology | 2ce96c27f673 | evaluated | S2 179 % S4 217 % S6 93 % | c0120 | 0/6 | 6.47 | underpower / overvoltage / ripple |
| 58 | 3 | sa-174 | new_topology | 7fa8847d603d | evaluated | S2 262 % S4 376 % S6 143 % | c0121 | 0/6 | 4.86 | underpower / ripple |
| 59 | 1 | sa-175 | new_topology | bb3f1a314076 | evaluated | S2 261 % S4 375 % S6 142 % | c0130 | 0/6 | 5.15 | underpower / overvoltage / ripple |
| 59 | 2 | sa-176 | new_topology | e98602642b7d | evaluated | S2 261 % S4 375 % S6 142 % | c0131 | 0/6 | -5.80 | underpower / ripple |
| 59 | 3 | sa-177 | new_topology | 2de0ee47004b | evaluated | S2 270 % S4 392 % S6 127 % | c0132 | 0/6 | 4.68 | underpower / ripple |
| 60 | 1 | sa-178 | new_topology | 17ac4fbea149 | screen_failed | S2 -106 % S4 -157 % S6 -66 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | 5b8e43e39ad7 | evaluated | S2 259 % S4 371 % S6 141 % | c0141 | 0/6 | 5.20 | underpower / ripple |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0008 | sa-141 | 48 | 6.50 | 8.15 | c0061 | 0/6 |
| c0059 | sa-156 | 48 | 6.48 | 7.66 | c0128 | 0/6 |
| c0119 | sa-172 | 8 | 6.86 | 6.90 | c0138 | 0/6 |

142 designs evaluated on the search conditions, 37 distinct structures (excluding the reference).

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
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 50 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 94 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.022 | <= 0.02 | -0.10 |
| search | S2 | ripple | 0.0831 | <= 0.05 | -0.66 |
| search | S2 | startup | 0.518 | <= 0.4 | -0.30 |
| search | S2 | settled | 0.0873 | <= 0.02 | -3.37 |
| search | S3 | vout_max | 4.21 | <= 3.6 | -0.17 |
| search | S3 | settled | 0.0314 | <= 0.02 | -0.57 |
| search | S4 | vout_min | 1.79 | >= 1.8 | -0.00 |
| search | S4 | ripple | 0.0571 | <= 0.05 | -0.14 |
| search | S4 | startup | 0.759 | <= 0.4 | -0.90 |
| search | S4 | settled | 0.0621 | <= 0.02 | -2.10 |
| search | S5 | vout_min | 1.74 | >= 1.8 | -0.04 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 1.55 | >= 1.8 | -0.14 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | startup | 0.412 | <= 0.4 | -0.03 |
| heldout | H1 | settled | 0.0361 | <= 0.02 | -0.80 |
| heldout | H3 | vout_max | 4.95 | <= 3.6 | -0.38 |
| heldout | H3 | settled | 0.0381 | <= 0.02 | -0.90 |
| heldout | H4 | vout_min | 1.63 | >= 1.8 | -0.10 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0378 | <= 0.02 | -0.89 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3400 s |
| model calls | 60 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20364 s |
| simulation wall time | 3397 s |
| screening simulations | 2151 |
| screening wall time | 1889 s |
| value sizing wall time | 718 s |
| designs proposed / invalid / duplicate | 179 / 0 / 0 |
| structures / passed the screen | 179 / 37 |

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
