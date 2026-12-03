# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/ga/seed3`. Stop reason: **sim_budget**. Selected design: **c0038** (ga-196).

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
| 1 | 1 | ga-001 | new_topology | b466296f34ac | screen_failed | S2 -114191 % S4 -761271 % S6 -258679 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -147107 % S4 -980714 % S6 -323636 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | a6b341814b25 | screen_failed | S2 -104089 % S4 -693928 % S6 -228996 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 25be12f6cbcb | screen_failed | S2 -8 % S4 -53 % S6 -18 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | c641a232004f | screen_failed | S2 -139870 % S4 -932467 % S6 -307714 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | a47f4597007f | screen_failed | S2 -113939 % S4 -759592 % S6 -250666 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 413552cb3f88 | screen_failed | S2 -2690 % S4 -17933 % S6 -5918 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | be27ee7fb590 | screen_failed | S2 -98684 % S4 -657895 % S6 -217105 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 5204d2b556bf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | ef7e75da4679 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | fdb7513c29e8 | screen_failed | S2 -124 % S4 -828 % S6 -276 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | afe647364fb7 | screen_failed | S2 -48181 % S4 -321197 % S6 -118798 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 0c6a4901b771 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 8bf51b9acace | screen_failed | S2 -111 % S4 -738 % S6 -248 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | e019c8707729 | screen_failed | S2 -114598 % S4 -763984 % S6 -252115 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 0caa934829fb | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | eb0e51b5b9ea | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | d678d49a5d47 | screen_failed | S2 -121532 % S4 -810213 % S6 -267371 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | c65679e7bb41 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 1d131088f917 | screen_failed | S2 -2690 % S4 -17933 % S6 -5918 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | b91c706c0615 | screen_failed | S2 -102 % S4 -678 % S6 -230 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 4d57c3ff4194 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | c103729f949d | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 767c29bfcd11 | screen_failed | S2 -13 % S4 -87 % S6 -30 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 9e6d5cd7ed61 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 8909bfd197e9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 4fc09cfa392b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 21b240d843e0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 869619acac45 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 3e52eb1dadab | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 2f666204bead | screen_failed | S2 -146471 % S4 -976472 % S6 -322236 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 9e27e5335077 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | a9012e3d5667 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 70ad5b7ecb91 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | c0e0f8967a15 | screen_failed | S2 -725 % S4 -4837 % S6 -1596 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | a39b0c7742cc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | c319d16fec8b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | d6f7cca2e435 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | f909981664be | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 8905926300e7 | screen_failed | S2 -958 % S4 -6389 % S6 -2108 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 363b623cd38c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 3b11fa526b9c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 52c33d0dc0e9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | fae520507a4c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | b6490e5c16c6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 137c9697a4bf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | c83d0decce0a | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 6fc11384295e | screen_failed | S2 -459 % S4 -3060 % S6 -1010 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 9570bd83b008 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 9dedfcb5dff9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 383ffaba5e7f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | c9ed2ed29e84 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 87a5ff967907 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 0e3e4667733a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 5e386d9900c6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | a0e1b57fe8e8 | screen_failed | S2 -6690 % S4 -44599 % S6 -15435 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | f5aa92b234fd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 731c0e064a76 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | a66bc30647b7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | c293f07605a9 | screen_failed | S2 -45121 % S4 -300806 % S6 -99266 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 50470f1c7bc2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 85dd89d991e7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | bc688540d3b7 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 58a7fd15fcbb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 5a4e723855ab | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | b303bc2726a2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 607bdd65b035 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | f65937c0390f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 363e358da068 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 70494faeaf7f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | beb01fae1417 | screen_failed | S2 1 % S4 0 % S6 2 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 95a522c5efd8 | screen_failed | S2 -47 % S4 -232 % S6 -79 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | c35548158950 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 899b246dc328 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | ca5a1cd7c58e | screen_failed | S2 -88735 % S4 -591569 % S6 -204497 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 50f565ffde1b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | e9939e19e477 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 9f24af40a6e3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 11ecb7b116ef | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 0dae5b4b84c5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | adafed0f6d49 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 799dca0aec65 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | fc96db9d7ed6 | screen_failed | S2 -146420 % S4 -976131 % S6 -322123 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 0cac0f9d8d42 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 2da522173892 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 5ec6fd13f56c | screen_failed | S2 0 % S4 0 % S6 4 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 059955284b86 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 6c83606b1580 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | ed93052b1e5e | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 72340b9f8a75 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 47cbf759bc73 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 7b70e4812b32 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 2d3d73750983 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | db230d42595c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | f4c53511968f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 8ab276d3355d | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | a137427f09fd | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 2288c9975f6e | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 2169681652f9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | a4b3c52970e3 | screen_failed | S2 1 % S4 0 % S6 2 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 40c90a9c4fcf | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 2c44a09ccfce | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 5ae4ef1080e5 | screen_failed | S2 1 % S4 -0 % S6 2 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 97e2d1357cf9 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | f669ab2cdb30 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 8d7b37d85507 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 7ef12340783f | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | bf62d7db8285 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | a533d18f1d06 | screen_failed | S2 -4 % S4 -24 % S6 -8 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | b33bf332ce1b | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 0d5d7f9144eb | screen_failed | S2 1 % S4 -0 % S6 2 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | eb820e0afad6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | c31819f77a96 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 9806ae912f82 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 3110e4704a9b | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 5a99a97c5ea4 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | cc52d57a3e82 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 4477a5ad3820 | screen_failed | S2 1 % S4 -0 % S6 2 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | b0b7ee84bc1d | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | c9d7fc0c3d12 | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 0bdfb23f8606 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 53bdd99b6819 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 48baf23a794f | screen_failed | S2 -0 % S4 -1 % S6 2 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | d3b21fc2666c | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 9a2c9ee9d8ee | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 6fe0f3433305 | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 30eeb920874e | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | cf80772363a0 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 9a9ee7f76f0f | screen_failed | S2 -0 % S4 -3 % S6 1 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 1cb23a567fa4 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 7bfa3dbb95c9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 6844635d58be | evaluated | S2 61 % S4 58 % S6 99 % | c0001 | 0/6 | -5.37 | pinned / underpower |
| 45 | 1 | ga-133 | new_topology | 6dfb45e5883d | screen_failed | S2 -171 % S4 -1141 % S6 -378 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | a5e7fc3fffd8 | screen_failed | S2 1 % S4 -0 % S6 2 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 113f94bbac2f | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 98805bacf7a6 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 4d1f6886bf85 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 5430be6e7111 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 6c55f71e8b93 | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 0e4cda6ce2d7 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | b3d158f32d80 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 11144ce165a7 | screen_failed | S2 -11 % S4 -77 % S6 -24 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | a1818d15eb55 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 4fd41cce5655 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | f71fd4d6109c | screen_failed | S2 1 % S4 -0 % S6 2 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 2615ac8c9cb1 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | c38bcfa21282 | screen_failed | S2 -0 % S4 -3 % S6 1 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | f33a3a98f8f4 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 22e795e29cab | evaluated | S2 81 % S4 296 % S6 176 % | c0002 | 0/6 | 1.65 | underpower / overvoltage / ripple |
| 50 | 3 | ga-150 | new_topology | 2da18fa78b98 | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 2c3ca2851434 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 8cb58c79ede3 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | b47d740e84fb | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 04d94617b0de | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 4207a126f516 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 45eab477b084 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | b5f04115a7c3 | screen_failed | S2 1 % S4 5 % S6 1 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | d7ce39d84d62 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | d53edaa371fc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 7eb805a74e2c | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 1598e08d3c15 | screen_failed | S2 0 % S4 3 % S6 1 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 85994198974d | screen_failed | S2 1 % S4 -0 % S6 -12 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | f708c1b6774b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 137ec6699744 | screen_failed | S2 -0 % S4 -3 % S6 0 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | 07e33568701c | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | c6a04369862b | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 4564ff0c8f98 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | fe74a73980b2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | d21af57ecd49 | screen_failed | S2 -7 % S4 -48 % S6 -15 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 8bf0d2f77501 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | 5640454c3461 | screen_failed | S2 21 % S4 -31 % S6 12 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 0f7b5c78befe | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 890e0d0d0690 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 2e57a09a0bfb | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | 25c1527913ac | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | e0b1eba19a75 | screen_failed | S2 -0 % S4 -3 % S6 1 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | 71ea6672cb16 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | 81626c937ca4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | 540d433b0929 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | eaeaaad60ec5 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | 6e231f9b0ac4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | bcfadaec9957 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | e1def6d5a767 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | e31d706a8b8a | evaluated | S2 95 % S4 351 % S6 207 % | c0003 | 0/6 | 1.36 | underpower / overvoltage / ripple |
| 62 | 2 | ga-185 | new_topology | b10b36de8e1e | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 4258a0370472 | screen_failed | S2 -0 % S4 -3 % S6 1 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | c2ed8272e1b1 | screen_failed | S2 20 % S4 -30 % S6 20 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | 7e991d208b66 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | c299fa5a5c37 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 914cf3073a9f | screen_failed | S2 0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | 76674e49f138 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | dbe617383362 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | a31069669fdb | screen_failed | S2 0 % S4 0 % S6 2 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | 14cb19f38a03 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | fcd4213c4fd3 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | bd36df684f52 | evaluated | S2 60 % S4 183 % S6 126 % | c0004 | 0/6 | 1.99 | underpower / overvoltage / ripple |
| 66 | 2 | ga-197 | new_topology | de9b805cfc70 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | a4e5f26578ed | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | ad7d84865bde | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | 29c3aa0d4466 | screen_failed | S2 -0 % S4 -3 % S6 1 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 22bec93a4486 | screen_failed | S2 20 % S4 -30 % S6 23 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | 6352fb0428ce | screen_failed | S2 -5 % S4 -32 % S6 -26 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | 4640a1a79e42 | screen_failed | S2 1 % S4 0 % S6 1 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | 4d14d9d50c70 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | 8ac17ac678ba | screen_failed | S2 41 % S4 145 % S6 89 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | bf25d90d3b6f | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | 8c93b7017320 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | 6e6a6d6c9fc2 | evaluated | S2 62 % S4 211 % S6 138 % | c0037 | 0/6 | 1.44 | underpower / overvoltage / ripple |
| 70 | 2 | ga-209 | new_topology | 87f922fdaf84 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | f18d0b1b1435 | screen_failed | S2 30 % S4 64 % S6 54 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 4fd61801d1b8 | evaluated | S2 76 % S4 277 % S6 162 % | c0046 | 0/6 | 1.64 | underpower / overvoltage / ripple |
| 71 | 2 | ga-212 | new_topology | 81a0dcb17354 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | 389012bfe416 | screen_failed | S2 -6 % S4 -37 % S6 -13 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | 3bbc51cce83e | screen_failed | S2 -64 % S4 -263 % S6 -133 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | a444eaf3b39d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | e9fe86a6a12b | evaluated | S2 68 % S4 250 % S6 146 % | c0055 | 0/6 | -15.70 | underpower / ripple |
| 73 | 1 | ga-217 | new_topology | 6bcda9e74ae7 | evaluated | S2 91 % S4 334 % S6 199 % | c0064 | 0/6 | 1.39 | underpower / overvoltage / ripple |
| 73 | 2 | ga-218 | new_topology | 183dd7149d8e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0004 | ga-196 | 48 | 1.99 | 7.52 | c0038 | 0/6 |
| c0055 | ga-216 | 8 | -15.70 | -13.66 | c0062 | 0/6 |

65 designs evaluated on the search conditions, 8 distinct structures (excluding the reference).

## Selected design

**c0038**: ga-196 (origin size, topology bd36df684f52)

```
D1 D pzn out DSCH
C1 C 0 pzp 4.53e-05
S1 S pzp n1 ctrl=G1
D2 D n1 pzn DZ33
G1 SYNC ton=1.86e-05s phase=-0.0998 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.12 | 3.55 | 3.69e+03 | 0.004 | 9.72 | 25.3 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 0.963 | 3.09 | 3.12e+03 | 0.004 | 15.8 | 33.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.13 | 8.3 | 9.47e+03 | 0.004 | 3.82 | 165 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S4 | 0.409 | 1.98 | 2.53e+03 | 0.00915 | 1.12 | 2.82 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.09 | 3.56 | 3.79e+03 | 0.005 | 6.86 | 19.5 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.01 | 3.25 | 3.63e+03 | 0.004 | 9.01 | 15.5 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.754 | 2.52 | 2.76e+03 | 0.004 | 3.63 | 7.36 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | sim failed |  |  |  |  |  | **FAIL** | **FAIL** | **FAIL** | **FAIL** | **FAIL** |
| H3 | -2.26 | 7.4 | 1.2e+04 | 0.004 | 1.57 | 258 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H4 | 0.886 | 3.56 | 4.48e+03 | 0.004 | 17.8 | 33.9 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0038: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.12 | >= 1.8 | -0.38 |
| search | S1 | ripple | 3.69 | <= 0.02 | -183.64 |
| search | S2 | vout_min | 0.963 | >= 1.8 | -0.47 |
| search | S2 | ripple | 3.12 | <= 0.02 | -154.87 |
| search | S3 | vout_min | 1.13 | >= 1.8 | -0.37 |
| search | S3 | vout_max | 8.3 | <= 3.6 | -1.31 |
| search | S3 | ripple | 9.47 | <= 0.02 | -472.34 |
| search | S4 | vout_min | 0.409 | >= 1.8 | -0.77 |
| search | S4 | ripple | 2.53 | <= 0.02 | -125.58 |
| search | S5 | vout_min | 1.09 | >= 1.8 | -0.39 |
| search | S5 | ripple | 3.79 | <= 0.02 | -188.35 |
| search | S6 | vout_min | 1.01 | >= 1.8 | -0.44 |
| search | S6 | ripple | 3.63 | <= 0.02 | -180.32 |
| heldout | H1 | vout_min | 0.754 | >= 1.8 | -0.58 |
| heldout | H1 | ripple | 2.76 | <= 0.02 | -136.96 |
| heldout | H2 | vout_min | not reached | >= 1.8 | -1.00 |
| heldout | H2 | vout_max | not reached | <= 3.6 | -1.00 |
| heldout | H2 | ripple | not reached | <= 0.02 | -1.00 |
| heldout | H2 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H2 | settled | not reached | <= 0.01 | -1.00 |
| heldout | H3 | vout_min | -2.26 | >= 1.8 | -2.26 |
| heldout | H3 | vout_max | 7.4 | <= 3.6 | -1.06 |
| heldout | H3 | ripple | 12 | <= 0.02 | -600.94 |
| heldout | H4 | vout_min | 0.886 | >= 1.8 | -0.51 |
| heldout | H4 | ripple | 4.48 | <= 0.02 | -223.15 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2924 s |
| model calls | 73 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17390 s |
| simulation wall time | 2923 s |
| screening simulations | 2619 |
| screening wall time | 1564 s |
| value sizing wall time | 844 s |
| designs proposed / invalid / duplicate | 218 / 0 / 0 |
| structures / passed the screen | 218 / 8 |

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
