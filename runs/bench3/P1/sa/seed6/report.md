# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P1/sa/seed6`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | 835b235dec51 | screen_failed | S2 -135 % S4 -896 % S6 -296 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | eb3c5094776e | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 977946b9a845 | screen_failed | S2 -87 % S4 -578 % S6 -191 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | e184ed04e917 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 0a0eb3c00965 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 5917f6f0bf50 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 32334ca9161b | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | a75bacdd4f5b | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 21768701e15b | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 86f32ed063d3 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | a7213c39dd1a | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 47d9731ac9cd | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | e2ae4a0addb6 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 92758c26fb2c | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 3e3c2bbd5ba2 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 95656fd63e26 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 29bb226f4758 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | dbdcb5a00d60 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 92945ddc2238 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | b5740a1d85f5 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | cca5224303e0 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 80dc28dd32ab | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | a27a70434254 | screen_failed | S2 -4 % S4 -30 % S6 -9 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | b4dac4a1e096 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | d1387b1d3111 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 286ef375c7d3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 3120e6ebed03 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | c83e34a1b527 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 4e3819f1f091 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 106a47b596d9 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 2c188ca696d1 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | a6aec46da172 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 8af4409cc253 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 573eeee7dfb2 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 1bff12cfaa00 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 577db1b7a6aa | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | aedc4041a980 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 2400b5899110 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | fcef3bf0b761 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 4558b26ad237 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 6a5a8a888e81 | screen_failed | S2 -6 % S4 -38 % S6 -27 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 8df605b564bc | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 1a611421345e | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | d369b6285990 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | ba7bb67e73b2 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 41c2480b044b | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | d710e2a662bd | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | ba19eedd9fa1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | fb1927023f0a | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 1622b3feae5f | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 670fffd486b8 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 827f40ce0435 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | ac69dfd293ed | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | acae8f93aec7 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 2ce3fb989307 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | eb765b5be7b2 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 2f62e4326b6d | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | c461cbed16a7 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | ae7b028c952b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 7b22f7f8f23c | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 790f9e485934 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 928cf5fdd96d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | f3e478e13aee | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 4c7556379e7f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | d934a1071e38 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 5e399e36eb7c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | f9392c27ccf0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | f1ec3351657d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 365970de3f86 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 8b5a31fa420b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | b6f1ba364071 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | d438c40b9640 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | f916cf2e900d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 495cb50ecf43 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 4c19ca376507 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 2cab5d2f621a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | b70f586c858c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | ddf43f2370d2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 2fb75a3214fc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 08f4d792e279 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 0a20af457aad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 24588bc0e877 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 2f8f06a718e7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 7845b557151e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 726b14893b0a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 2c31e1f34d47 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | ee87f395d727 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 9c816b1537a2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 2ce91aa34098 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 36f4cb09f688 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | a6a9a5c36d61 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | f210dc922fff | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | fd75219204b0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | afbcae69bb3c | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 136aa3a2fea0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | d4c01ed94c2e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | c0fbf653bdc5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 513593ca1d55 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 4dacb490fee9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | d392c99cee08 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 00aa0786353b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | f561e715e8f4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | b42678db6f2d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 774bc2a53d0c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 5e1e33d46bfc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | dd4db7124477 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | d23f3fcacc81 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 907d52093fdc | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 7f99d55f89f3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | b17183971639 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | f3d36d2c0353 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | df431a560959 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | f490292a6395 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 9d114a6521a6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 3f2e4c507d03 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 4160fd90f042 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 49ddef659b37 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | c1dbf5cbe657 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 7158ac85af34 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | e76f2d4d8904 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | e7bd0b980caa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 3d1cc51163d7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 59cb3d623c6b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 5db4621f0509 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | a45feed797d0 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | b627cab0eecd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 71c59a468be6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 3f3bdfd48adf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | fc1b99541962 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 9f061f10eeb1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 15e39de4daa1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 465bb153d81c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | fb6b53b54fc8 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 3298e5d0982f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | fd5f014c9adc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 477703edc2b0 | screen_failed | S2 -0 % S4 -2 % S6 -7 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 4c4600cf20af | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 55565e78bef5 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 1d6af1040332 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 7fdaef00e205 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | d1e7b9f292a8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 4282b7b609f7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | f959c8249d52 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 7c6afba5f95b | screen_failed | S2 -517 % S4 -3446 % S6 -1348 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 4884a7dd121a | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 7a5728e21e61 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 53d0c51c1904 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 0fe38ab9116a | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | cbd8df0269dd | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 82012856d621 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | df0cff6f3204 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 3d427a7f76b7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 4c9ab56396af | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 30a23c0b578d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 505d72d987e0 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 349064c6e25b | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | e23b60d46d28 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | ffe38aeadc49 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 1055649f6db8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 359744b338b9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 9e4af52bfa60 | screen_failed | S2 -8 % S4 -11 % S6 -15 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 03e479d1fc3f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 5e3dfbd36ac7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | b2cf7080e0eb | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 2866ef4328dc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | e3790395a1f2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | f1c6d0fa1d6f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | be0baf10de79 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 457718347e4d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | 7821bb9a93f0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 8db20f433bc3 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 5e13bfabea49 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | 47b964d2c23d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | ec0e04c5381f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 5fbcf21123e8 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 65f32da7d3b6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | af796cc9dbde | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | 2c972144215e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | e65df064269e | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 55493beb2243 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 37d7a73be0d0 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | 9187e1b6f5ca | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 0f71f39869f3 | screen_failed | S2 1 % S4 1 % S6 6 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | defe29406ac1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | b2bc24cfb9af | screen_failed | S2 1 % S4 1 % S6 7 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | e7455a9ec7b8 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | 46fcd4abf265 | screen_failed | S2 1 % S4 1 % S6 8 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | cf28fb897e19 | screen_failed | S2 1 % S4 1 % S6 9 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | 11c5c4fa20d1 | screen_failed | S2 1 % S4 1 % S6 10 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | 7107f2e8eeec | screen_failed | S2 0 % S4 0 % S6 2 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | 0d79814b6d51 | screen_failed | S2 1 % S4 1 % S6 6 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 77421ff90107 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | e53b3d4a81a0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | 699e98e1649f | screen_failed | S2 0 % S4 1 % S6 7 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | 70902118ce69 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | e441532c0f95 | screen_failed | S2 17 % S4 22 % S6 57 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 36ec338c19cf | screen_failed | S2 15 % S4 18 % S6 47 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | f080dfd3ecab | screen_failed | S2 8 % S4 7 % S6 35 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | b944348c3e51 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | a9fd0609bc5a | screen_failed | S2 1 % S4 1 % S6 13 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | a80c92fe0352 | screen_failed | S2 1 % S4 1 % S6 14 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | 7039cb83f659 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | d48db575047e | screen_failed | S2 1 % S4 2 % S6 4 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | 368bedca93a0 | screen_failed | S2 3 % S4 2 % S6 21 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 370d13727cd4 | screen_failed | S2 15 % S4 18 % S6 50 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | 4ce1386c8d57 | screen_failed | S2 4 % S4 2 % S6 23 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | b06bb16ef4f8 | screen_failed | S2 23 % S4 19 % S6 83 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | 99a12155308e | screen_failed | S2 6 % S4 4 % S6 29 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | 151dc78d3acd | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | 7de152125c1b | screen_failed | S2 30 % S4 54 % S6 113 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | a0ef5481a7e6 | screen_failed | S2 40 % S4 84 % S6 133 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | cff4400cf457 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | 26c168e35bc0 | evaluated | S2 62 % S4 166 % S6 173 % | c0001 | 0/6 | -5.40 | pinned / underpower |
| 72 | 1 | sa-214 | new_topology | a0b75b590022 | evaluated | S2 60 % S4 155 % S6 169 % | c0002 | 0/6 | -5.42 | pinned / underpower |
| 72 | 2 | sa-215 | new_topology | 5fee479a7a74 | screen_failed | S2 1 % S4 2 % S6 9 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | 56a9cd717591 | evaluated | S2 76 % S4 228 % S6 195 % | c0003 | 0/6 | -5.26 | underpower / ripple |
| 73 | 1 | sa-217 | new_topology | e3d79fe748d4 | evaluated | S2 73 % S4 213 % S6 190 % | c0004 | 0/6 | -5.29 | underpower / ripple |
| 73 | 2 | sa-218 | new_topology | d6bc83b6098e | screen_failed | S2 -8 % S4 -11 % S6 -61 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | 6523de405973 | evaluated | S2 55 % S4 137 % S6 160 % | c0005 | 0/6 | -5.45 | pinned / underpower |
| 74 | 1 | sa-220 | new_topology | 61c6c72624fc | evaluated | S2 75 % S4 223 % S6 193 % | c0006 | 0/6 | -5.26 | underpower / ripple |
| 74 | 2 | sa-221 | new_topology | bbcd0ec9f122 | screen_failed | S2 29 % S4 48 % S6 113 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | 3a89a9be1f12 | screen_failed | S2 46 % S4 117 % S6 133 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | 13bcb01d7a6e | evaluated | S2 77 % S4 235 % S6 198 % | c0007 | 0/6 | -5.24 | underpower / ripple |
| 75 | 2 | sa-224 | new_topology | 885966ca8f26 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | e3f714fd961c | evaluated | S2 73 % S4 214 % S6 191 % | c0008 | 0/6 | -5.29 | underpower / ripple |
| 76 | 1 | sa-226 | new_topology | 7628fb80b8c1 | evaluated | S2 66 % S4 183 % S6 180 % | c0009 | 0/6 | -5.36 | pinned / underpower |
| 76 | 2 | sa-227 | new_topology | 4d0944ec5e1a | evaluated | S2 73 % S4 212 % S6 190 % | c0010 | 0/6 | -5.30 | underpower / ripple |
| 76 | 3 | sa-228 | new_topology | 4e85cfe83ec7 | evaluated | S2 64 % S4 174 % S6 177 % | c0011 | 0/6 | -5.38 | pinned / underpower |
| 77 | 1 | sa-229 | new_topology | 6eafe91984da | evaluated | S2 67 % S4 187 % S6 182 % | c0012 | 0/6 | -5.36 | underpower / ripple |
| 77 | 2 | sa-230 | new_topology | 574dc611ba1c | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 77 | 3 | sa-231 | new_topology | 00576adfe47b | evaluated | S2 79 % S4 246 % S6 201 % | c0013 | 0/6 | -5.21 | underpower / ripple |
| 78 | 1 | sa-232 | new_topology | e1c033ad4824 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 78 | 2 | sa-233 | new_topology | 9966be252338 | evaluated | S2 73 % S4 213 % S6 190 % | c0014 | 0/6 | -5.34 | pinned / underpower |
| 78 | 3 | sa-234 | new_topology | 387cec008b83 | evaluated | S2 61 % S4 159 % S6 170 % | c0015 | 0/6 | -5.41 | pinned / underpower |
| 79 | 1 | sa-235 | new_topology | d478fca7cfb3 | screen_failed | S2 4 % S4 7 % S6 20 % | - | - | - | underpower |
| 79 | 2 | sa-236 | new_topology | aa4e14f5e597 | screen_failed | S2 0 % S4 0 % S6 3 % | - | - | - | underpower |
| 79 | 3 | sa-237 | new_topology | 52ee2f06bb03 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 80 | 1 | sa-238 | new_topology | daae4c8a660d | screen_failed | S2 28 % S4 30 % S6 95 % | - | - | - | underpower |
| 80 | 2 | sa-239 | new_topology | 750371ea2e47 | evaluated | S2 72 % S4 216 % S6 182 % | c0016 | 0/6 | -5.28 | underpower / ripple |
| 80 | 3 | sa-240 | new_topology | 7f59a25b2b22 | screen_failed | S2 4 % S4 7 % S6 22 % | - | - | - | underpower |
| 81 | 1 | sa-241 | new_topology | dfbfa64177a6 | screen_failed | S2 -12 % S4 -17 % S6 -73 % | - | - | - | underpower |
| 81 | 2 | sa-242 | new_topology | 717412f2956b | evaluated | S2 71 % S4 203 % S6 187 % | c0017 | 0/6 | -5.32 | underpower / ripple |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

18 designs evaluated on the search conditions, 17 distinct structures (excluding the reference).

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
| S6 | 50 % |
| H1 | 0 % |
| H2 | 56 % |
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
| wall time | 2587 s |
| model calls | 81 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3179 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15489 s |
| simulation wall time | 2584 s |
| screening simulations | 2907 |
| screening wall time | 2250 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 242 / 0 / 0 |
| structures / passed the screen | 242 / 17 |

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
