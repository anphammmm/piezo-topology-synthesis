# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/ga/seed10`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 526a96f97e82 | screen_failed | S2 -10403 % S4 -15330 % S6 -6409 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | a8ea649415ba | screen_failed | S2 -399215 % S4 -587080 % S6 -133001 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 0f96626eab80 | screen_failed | S2 -73907 % S4 -108687 % S6 -44731 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | b4c941d14ef0 | screen_failed | S2 -379 % S4 -558 % S6 -218 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 78924b7e5f57 | screen_failed | S2 -925 % S4 -1360 % S6 -323 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | a93d2e70cbcf | evaluated | S2 151 % S4 173 % S6 100 % | c0001 | 0/6 | 2.68 | overvoltage / ripple / underpower |
| 3 | 1 | ga-007 | new_topology | 70b8bb7da8b9 | screen_failed | S2 -638178 % S4 -938497 % S6 -187700 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 5cf0f9c0290c | screen_failed | S2 -6 % S4 -9 % S6 -49 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e34acff509fa | screen_failed | S2 -37 % S4 -55 % S6 -15 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | b83984dceef8 | screen_failed | S2 -42149 % S4 -61988 % S6 -28206 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 5630656b8c77 | screen_failed | S2 -448 % S4 -660 % S6 -257 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | af881071232c | screen_failed | S2 -122 % S4 -179 % S6 -37 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | b705cd27878c | screen_failed | S2 -33 % S4 -48 % S6 -16 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | c7d37c7918da | screen_failed | S2 -11 % S4 -16 % S6 -49 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 0bd116f75164 | screen_failed | S2 -35 % S4 -51 % S6 -14 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | b5529ac12f62 | screen_failed | S2 -35 % S4 -50 % S6 -15 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | ffead798a17d | screen_failed | S2 -33 % S4 -48 % S6 -14 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | a911e902a70f | screen_failed | S2 -27 % S4 -37 % S6 -10 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | cfe69175a0e6 | screen_failed | S2 -531885 % S4 -782184 % S6 -164662 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 5d19f6d04e15 | screen_failed | S2 -26736 % S4 -39289 % S6 -16675 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 4a3984d26143 | screen_failed | S2 -94 % S4 -123 % S6 -50 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | e1a63e7cda23 | screen_failed | S2 -378 % S4 -568 % S6 -221 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | d4ad528834a9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 3555bc167480 | screen_failed | S2 -124204 % S4 -182653 % S6 -52037 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 7dad1ae137b5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | a3ab922328c9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | db705567c209 | screen_failed | S2 -38 % S4 -55 % S6 -16 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | ca928fcbf915 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | a57a736cf5f0 | screen_failed | S2 -41 % S4 -60 % S6 -18 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | eb19dcd91eaf | screen_failed | S2 -19 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | abe801f75a51 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | edf70075a827 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 8e910bf22f4c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | a464979fcce4 | screen_failed | S2 -280401 % S4 -412355 % S6 -95474 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 874205a56269 | screen_failed | S2 15 % S4 1 % S6 13 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | f466a3b242e6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 45819f1d5d35 | screen_failed | S2 -18 % S4 -27 % S6 -7 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 6fb5875764bc | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | de4980f8c300 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 5d31f40ed912 | evaluated | S2 157 % S4 187 % S6 108 % | c0050 | 0/6 | -8.53 | sim_failed / overvoltage / ripple |
| 14 | 2 | ga-041 | new_topology | 8a834b5f173d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 6bbc2c491478 | evaluated | S2 166 % S4 201 % S6 64 % | c0051 | 0/6 | 1.34 | overvoltage / ripple / underpower |
| 15 | 1 | ga-043 | new_topology | 794e8475c4e5 | screen_failed | S2 35 % S4 9 % S6 18 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 45a71fa96c46 | screen_failed | S2 116 % S4 99 % S6 38 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | ce8e855ad338 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | ed1b1dfdf630 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | b21711fc7399 | evaluated | S2 133 % S4 139 % S6 93 % | c0068 | 0/6 | -0.34 | underpower / overvoltage / ripple |
| 16 | 3 | ga-048 | new_topology | 1b0d00cb61a7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 2279ad4f8a3a | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | edda1f8962e9 | evaluated | S2 145 % S4 163 % S6 54 % | c0077 | 0/6 | 3.57 | overvoltage / ripple / underpower |
| 17 | 3 | ga-051 | new_topology | 4c93bfbd6c15 | screen_failed | S2 -46 % S4 -68 % S6 -23 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | b415131d9089 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | d87449a482b3 | evaluated | S2 129 % S4 133 % S6 97 % | c0086 | 0/6 | 1.93 | underpower / overvoltage / ripple |
| 18 | 3 | ga-054 | new_topology | 35962089d866 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | e9f662dc48d8 | evaluated | S2 124 % S4 133 % S6 61 % | c0095 | 0/6 | 5.34 | underpower / overvoltage / ripple |
| 19 | 2 | ga-056 | new_topology | a7805df9f2f3 | screen_failed | S2 -8 % S4 -31 % S6 -41 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | a86d99ec64cc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 3e8c012b90fe | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 3cc8f6ae4a5a | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | f3b5e66f1904 | screen_failed | S2 -10737 % S4 -15791 % S6 -6841 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 8ea317227add | screen_failed | S2 158 % S4 188 % S6 44 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | aff59226e2f2 | evaluated | S2 135 % S4 137 % S6 97 % | c0112 | 0/6 | 6.28 | underpower / overvoltage / ripple |
| 21 | 3 | ga-063 | new_topology | 532a6caecb09 | screen_failed | S2 126 % S4 140 % S6 45 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | b8a099b64000 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 443a84b86f49 | screen_failed | S2 -17 % S4 -26 % S6 -7 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 9e5f9f03dbf8 | screen_failed | S2 140 % S4 154 % S6 47 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 7f303d5ba4c7 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | b86acdef1f75 | evaluated | S2 131 % S4 149 % S6 98 % | c0129 | 0/6 | -1.16 | overvoltage / ripple / underpower |
| 23 | 3 | ga-069 | new_topology | 8dd73522a70a | screen_failed | S2 -29 % S4 -42 % S6 -59 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | f1503c8cfee4 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 644df1dcf755 | evaluated | S2 151 % S4 166 % S6 102 % | c0138 | 0/6 | 6.39 | underpower / overvoltage / ripple |
| 24 | 3 | ga-072 | new_topology | bd2d2741045c | screen_failed | S2 2 % S4 -12 % S6 6 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | fefb2a9758e3 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 76457fe9dd08 | screen_failed | S2 131 % S4 133 % S6 47 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 1bd124e52564 | evaluated | S2 150 % S4 165 % S6 55 % | c0147 | 0/6 | 6.10 | underpower / overvoltage / ripple |
| 26 | 1 | ga-076 | new_topology | e8b2bbcd09ad | screen_failed | S2 -18 % S4 -29 % S6 -52 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | c83a645b1799 | screen_failed | S2 -25 % S4 -37 % S6 -7 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | ed59b3e896d2 | evaluated | S2 155 % S4 185 % S6 76 % | c0156 | 0/6 | 4.19 | overvoltage / ripple / underpower |
| 27 | 1 | ga-079 | new_topology | e55f36e29f06 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 8664aa4201a8 | evaluated | S2 179 % S4 224 % S6 96 % | c0165 | 0/6 | 4.32 | overvoltage / ripple / underpower |
| 27 | 3 | ga-081 | new_topology | 58fc91415b54 | evaluated | S2 140 % S4 157 % S6 95 % | c0166 | 0/6 | 3.03 | sim_failed / underpower / ripple |
| 28 | 1 | ga-082 | new_topology | 9616d04bbd1c | evaluated | S2 152 % S4 174 % S6 101 % | c0175 | 0/6 | 2.83 | overvoltage / ripple |
| 28 | 2 | ga-083 | new_topology | ecf1e9562bda | screen_failed | S2 -19 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | c537830433b8 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | b254528432a7 | screen_failed | S2 6 % S4 7 % S6 4 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | e4ea6afec690 | screen_failed | S2 -19 % S4 -28 % S6 -4 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 948c677818ad | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | cd80a10a73da | evaluated | S2 125 % S4 133 % S6 61 % | c0192 | 0/6 | 6.44 | underpower / overvoltage / ripple |
| 30 | 2 | ga-089 | new_topology | 992070d5947f | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 6c17c9263da0 | screen_failed | S2 -18 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 337214625014 | screen_failed | S2 -10246 % S4 -15068 % S6 -6021 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 680373870233 | evaluated | S2 166 % S4 194 % S6 86 % | c0201 | 0/6 | 7.89 | underpower / overvoltage / ripple |
| 31 | 3 | ga-093 | new_topology | 774c0b6372c7 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 4b6bb406ef39 | evaluated | S2 87 % S4 72 % S6 62 % | c0210 | 0/6 | 5.92 | underpower / overvoltage / ripple |
| 32 | 2 | ga-095 | new_topology | 69f0de1f429b | evaluated | S2 112 % S4 126 % S6 57 % | c0211 | 0/6 | 6.31 | underpower / overvoltage / ripple |
| 32 | 3 | ga-096 | new_topology | df8e93c94095 | screen_failed | S2 -275 % S4 -365 % S6 -139 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 037da0fd4f7c | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | f60ff75f747d | evaluated | S2 145 % S4 157 % S6 101 % | c0220 | 0/6 | 5.92 | underpower / overvoltage / ripple |
| 33 | 3 | ga-099 | new_topology | 4c0618927e28 | evaluated | S2 185 % S4 221 % S6 91 % | c0221 | 0/6 | 7.13 | underpower / overvoltage / ripple |
| 34 | 1 | ga-100 | new_topology | 6ea3af2e216c | screen_failed | S2 -25 % S4 -37 % S6 -9 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 145fe4bf872f | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | a70263cb98e3 | screen_failed | S2 -87 % S4 -129 % S6 -45 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-006 | 48 | 2.68 | 6.97 | c0037 | 0/6 |
| c0051 | ga-042 | 48 | 1.34 | 7.90 | c0103 | 0/6 |
| c0095 | ga-055 | 48 | 5.34 | 7.92 | c0154 | 0/6 |
| c0138 | ga-071 | 40 | 6.39 | 6.78 | c0185 | 0/6 |
| c0201 | ga-092 | 32 | 7.89 | 7.89 | c0234 | 0/6 |

238 designs evaluated on the search conditions, 21 distinct structures (excluding the reference).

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
| S1 | 44 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 88 % |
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

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3785 s |
| model calls | 35 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2810 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22039 s |
| simulation wall time | 3783 s |
| screening simulations | 1218 |
| screening wall time | 1134 s |
| value sizing wall time | 2039 s |
| designs proposed / invalid / duplicate | 102 / 0 / 0 |
| structures / passed the screen | 102 / 21 |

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
