# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/sa/seed9`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | fb5f2c3638af | screen_failed | S2 -1108 % S4 -4988 % S6 -2994 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -854268 % S4 -4015061 % S6 -1893808 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -936 % S4 -4187 % S6 -2116 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 55b4446f4ca3 | screen_failed | S2 -106098 % S4 -498646 % S6 -235268 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 03d2f817851c | screen_failed | S2 -326 % S4 -1138 % S6 -689 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 9e3603964f45 | screen_failed | S2 -1014 % S4 -4459 % S6 -4979 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 1cbdeb518942 | screen_failed | S2 -3 % S4 -16 % S6 -7 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 727b59b91267 | screen_failed | S2 -196374 % S4 -922501 % S6 -432006 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | a1c94d61aebd | screen_failed | S2 -72158 % S4 -339141 % S6 -172789 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | a23bf90e1628 | screen_failed | S2 -977711 % S4 -4595242 % S6 -2150964 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 66b15e871f8d | screen_failed | S2 -4 % S4 -16 % S6 -9 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 21c9d63d7d25 | screen_failed | S2 -3 % S4 -16 % S6 -7 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 30a6bb7887c6 | screen_failed | S2 -37 % S4 -37 % S6 -57 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 9b2b9e0379bc | screen_failed | S2 -5 % S4 -21 % S6 -20 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | ff3dda90528d | screen_failed | S2 -2 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | a54e3ab298b0 | screen_failed | S2 -2 % S4 -6 % S6 -5 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 48c0abe4b287 | screen_failed | S2 -4 % S4 -14 % S6 -9 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | c974b665387b | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | cd3d294abee1 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | bac24dc74c20 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | aba256c31e89 | screen_failed | S2 -2 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | dba397529063 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 1e073fcfe2ad | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 8e5faf121fed | screen_failed | S2 -2 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 49a10a995596 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | c0ed07595379 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 358acb3196cd | screen_failed | S2 -461 % S4 -2166 % S6 -1031 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | edf6917fd48f | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 94e7e5039c9e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | a016f2d379f7 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 044b024dacaa | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | e749bfe0edf5 | screen_failed |  | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 5bba34e0c19f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 45f654ccfc82 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 20b801cd4831 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 645315ab10dd | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | b8d051e2b22a | screen_failed | S2 0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 995da7096947 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 1f61b8c2e450 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 1c816c6ea3f9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 5b58938042c1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 34fcffbd3b53 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | ab56812d7c95 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | ab7b714534f7 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 038eba31dcea | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | d5a73af3f6cb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 7b58ebdd9f9a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 2f9acd7683c1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | c3be7cafbf9b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 6c55f381a5c9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 15ff5bc75037 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 576264867eb5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | ecf08429c328 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 09601c63011d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | dd2668240bb0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | a8abfcaa82a1 | screen_failed | S2 -74044 % S4 -348007 % S6 -177290 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 9397b3883c1f | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 063239ccb97f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | d81c2396d987 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 19aafc502942 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 65ba651ee0ab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 9317f7cbbdfe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | fb7339649a86 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 849f77804ebe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 5fc61290d877 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 255b8ba6bcc4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 1fbec00ca44d | screen_failed | S2 -18 % S4 -54 % S6 -26 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | f5e6483f5556 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 6e30f08d3603 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 31993a8cb724 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 1aba547f5174 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | ff27bc060643 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 5d7df1000108 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 31351d2f2db0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | f418eea673fb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 34c1955ac73f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 621438baa96b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 8352df4bc131 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 77b1348f8b01 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | c71e52ba2839 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 0e691d5a4a70 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 90f97c8488f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 4bce492ef384 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 3cdbdeb8265b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 7a718201736c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | a93037394cf0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 61310d6f4a25 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | a77f7ad5df31 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 58e3306b38c6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 6d7ab86668ee | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 1ea563fb5d57 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 6885d1566d53 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | a26011cee585 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 0e1cb496bc32 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 40f5596d8637 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | bd731cbdc8b8 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | f77680849b02 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 7aba9372f1bd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | ca2cea21790a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 4d50b4ae1544 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 098d13a714e3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 2ddc9b7c790f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | b43d66622153 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 0405ea9b2d24 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 0b9deb5fa5af | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | d68bd2ccab6b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 6bbab49d1ffe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 94eba8275e51 | screen_failed | S2 -411 % S4 -1279 % S6 -927 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | c2b542765765 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 770ee49f2a70 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | bf7f1078900b | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 1a3d0aa88a4f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 2a93c39d2d01 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 01aaaf8fa7fb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | a7e89c511185 | screen_failed | S2 -255 % S4 -552 % S6 -517 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 6c64e3bc22bf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 27a92cc43d31 | screen_failed | S2 -10 % S4 -50 % S6 -22 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 5df72fe85292 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 7894d25c10ba | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 55db79731275 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 8cc7cee75073 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 17ae3400ecda | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | b22aa51a4d5a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 53eb135f40d0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 3945cb4707b2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 3034db398f73 | screen_failed | S2 -219 % S4 -416 % S6 -441 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 3f82a115a1c1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | d05c106e82e2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 2b2d08d9fc2b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 4ccf824cb924 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | f0ec2a18c3d5 | screen_failed | S2 -5 % S4 -16 % S6 -10 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 2de49d589550 | screen_failed | S2 0 % S4 0 % S6 -1 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | e66a2efc855c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 6af49097ede2 | screen_failed | S2 1 % S4 4 % S6 3 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | f949f736cb97 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | d23ed3745680 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 283a2cf35c8d | screen_failed | S2 2 % S4 1 % S6 1 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 213a0fb45196 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 3d90b8902f08 | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 68a5f502a1e0 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 3136ea23d8dd | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 7f6da7df38d1 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 5fb47d8740ad | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | fa60ebe16f8c | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | aea5ba2aa053 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 6c3d6323edb8 | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 2e23db90c42e | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 4d52a7c6b5d8 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 0cbd7731a264 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 1c4ef97e0ff1 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 2db72ec80cc0 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | dd74496cac5e | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 101df97742ae | screen_failed | S2 -2 % S4 -10 % S6 -39 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 5604223e026c | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 13680a7246ac | screen_failed | S2 2 % S4 3 % S6 1 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 4100e6de3230 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 3f2ffebe8827 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 40d78d1eb53d | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 6aac9e3a6d42 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 3da1892544fb | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 2952e54979fb | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 14e9f4f0e116 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 1985a97bd850 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 2ad61b62f6c6 | screen_failed | S2 -2 % S4 -10 % S6 -39 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | ba445d5ba7fb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | ef9674c71829 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | 2b7c6c9ed387 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 3aeccc579689 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 07ea4a3e38a2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | ad0c2b9c48bb | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 8597d118e7e8 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 0420892771b8 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | 5957bab04bf1 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 067bef26355f | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | a7631dbbe69f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | b12772620bb3 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | f5ede4034d32 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | fcc447068c16 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | 7fca9f224ebd | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 4794d90db501 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 3506858fb603 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | 6b21f37583fb | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 703e87e8d8a8 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | 23a5b77dd4b8 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | 39e97a6532bd | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | 5907ad72a854 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | b62bcf1ac4d5 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | 5de3f3dd66fb | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | 30321b2f62cd | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | ce710cb5bd6e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | 79c7b2e801d4 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | dbb370d80d87 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | e017e22dfc2b | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | bca892be645e | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | 99a76e0b8b73 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | 99be83595175 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 16395aed924c | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | 26354dec870b | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | de8f9d077698 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | eec206907470 | screen_failed | S2 -3 % S4 -15 % S6 -63 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | 2b53b0ce5f79 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | 3f1f0d9f0337 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | 913cb641138a | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | d1ffe76c2329 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | f261dcae871f | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | eac3e4e70b01 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | 89ed27b8339e | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | c64c09d186fa | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | 467d31da5333 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | 4e1eaf0732bc | screen_failed | S2 -3 % S4 -13 % S6 -62 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | 095a077bdc1c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 85b09f3b6e3a | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | e564326142da | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | 7bb7199e0d8d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | 438483a2cafd | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | 52c3e7312a05 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | 8a5f067586be | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | 294be4763df0 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | c7656e9ca062 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | 7d72a8558707 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | d95ba1102d0f | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | d0d0ba86f967 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | ee26cbb24f83 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | 1aca6ddbf85d | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | 846afbd5bbcb | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 76 | 1 | sa-226 | new_topology | 28a703336c8c | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 76 | 2 | sa-227 | new_topology | 42a086095441 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 76 | 3 | sa-228 | new_topology | 35c64e521332 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 77 | 1 | sa-229 | new_topology | dbd436c05f18 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 2 | sa-230 | new_topology | 4031a8c0fef7 | screen_failed | S2 1 % S4 3 % S6 4 % | - | - | - | underpower |
| 77 | 3 | sa-231 | new_topology | 2fbbf10542a3 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 78 | 1 | sa-232 | new_topology | 1f6caab8f257 | screen_failed | S2 1 % S4 3 % S6 3 % | - | - | - | underpower |
| 78 | 2 | sa-233 | new_topology | 9054a748fc98 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 78 | 3 | sa-234 | new_topology | df0005b6b507 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 79 | 1 | sa-235 | new_topology | 70e86e1c9be7 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 79 | 2 | sa-236 | new_topology | 7f7fee3a55a7 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 79 | 3 | sa-237 | new_topology | a2018fde5bd0 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 80 | 1 | sa-238 | new_topology | 0e567a234483 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 80 | 2 | sa-239 | new_topology | 29a6868b86e9 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 80 | 3 | sa-240 | new_topology | 6d1e00e4dbab | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 81 | 1 | sa-241 | new_topology | 93f14a949753 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 81 | 2 | sa-242 | new_topology | 34a94c6483b9 | screen_failed | S2 -3 % S4 -15 % S6 -20 % | - | - | - | underpower |
| 81 | 3 | sa-243 | new_topology | c5a5ae3210c4 | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 82 | 1 | sa-244 | new_topology | 56c2c6c9590d | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 82 | 2 | sa-245 | new_topology | ee7013576812 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 3 | sa-246 | new_topology | 2dfef1a046ae | screen_failed | S2 2 % S4 2 % S6 3 % | - | - | - | underpower |
| 83 | 1 | sa-247 | new_topology | 7696db50fb2a | screen_failed | S2 0 % S4 1 % S6 2 % | - | - | - | underpower |
| 83 | 2 | sa-248 | new_topology | e50439a97917 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 83 | 3 | sa-249 | new_topology | c8348b4ecb71 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 84 | 1 | sa-250 | new_topology | 3e3d66b41dee | screen_failed | S2 13 % S4 7 % S6 10 % | - | - | - | underpower |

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
| wall time | 2033 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 12628 s |
| simulation wall time | 2030 s |
| screening simulations | 3003 |
| screening wall time | 1874 s |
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
