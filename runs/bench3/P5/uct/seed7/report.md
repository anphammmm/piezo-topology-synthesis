# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/uct/seed7`. Stop reason: **sim_budget**. Selected design: **c0043** (uct-065).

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
| 1 | 1 | uct-001 | new_topology | 3d4c81488b8a | screen_failed | S2 -143985 % S4 -959897 % S6 -316766 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 645b7630754e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 76b0ce88faf3 | screen_failed |  | - | - | - | sim_failed |
| 2 | 1 | uct-004 | new_topology | 00dcf27c30b0 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | fa27735522e5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 21ddaaa80f29 | screen_failed | S2 -231 % S4 -1535 % S6 -567 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 67947527bf09 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | f54d60c1d0e3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 18c832672d78 | screen_failed | S2 -7 % S4 -46 % S6 -33 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 68884f05d64e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 31ec330c894b | screen_failed | S2 -13 % S4 -84 % S6 -28 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 2b11f1ebed42 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 2f8f5d7800e2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | ed41f18c6cf5 | screen_failed | S2 -146372 % S4 -975814 % S6 -322018 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | e48e03910322 | screen_failed | S2 -0 % S4 -3 % S6 1 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | ea07d7f59ba1 | screen_failed | S2 -7 % S4 -47 % S6 -16 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 6b08f54cec29 | screen_failed | S2 -47241 % S4 -314939 % S6 -116481 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | c797345e196a | screen_failed | S2 -24 % S4 -139 % S6 -56 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 78deb1127f23 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 51af10095887 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 0e2b6e1d99de | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 0ac7130afedb | screen_failed | S2 -11 % S4 -61 % S6 -24 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | c6dfa277485c | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | cb1845cd7afe | screen_failed | S2 -10 % S4 -66 % S6 -21 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 20dc1f0b33a9 | screen_failed | S2 -171 % S4 -1143 % S6 -388 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 09eca9bd3629 | screen_failed | S2 -115186 % S4 -767910 % S6 -253413 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 51464a303785 | screen_failed | S2 -27 % S4 -177 % S6 -59 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 4f5ebb8c6c5d | screen_failed | S2 45 % S4 101 % S6 83 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | c7a1372a4fb8 | screen_failed |  | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | aee67153ee53 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 86b281137b9f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | f913da450bce | screen_failed | S2 -114692 % S4 -764613 % S6 -259852 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 46403d560956 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 4c149fccecaa | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | e32e38ee5ec8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | fc4bae62efd3 | screen_failed | S2 -6 % S4 -38 % S6 -14 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 087cec808cc3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 4289d7d17dc5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | a73fec84385a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | f378cd737169 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 92b87fa70b5e | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 3caca4e2f9f6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 32c915a99110 | screen_failed |  | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | e91520714efe | screen_failed | S2 -69 % S4 -191 % S6 -132 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 8e4584222454 | screen_failed | S2 -1 % S4 -7 % S6 -2 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | a3f5abeeeeb5 | screen_failed | S2 -113565 % S4 -757097 % S6 -249842 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 980d237bc476 | screen_failed | S2 -142061 % S4 -947073 % S6 -312534 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 35b072923d74 | screen_failed | S2 -117610 % S4 -784073 % S6 -266460 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 6bce150abaf7 | screen_failed | S2 -121071 % S4 -807137 % S6 -266355 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 4e13dffd811f | screen_failed | S2 -803 % S4 -5351 % S6 -1766 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 07a45cbcce18 | screen_failed | S2 -40 % S4 -265 % S6 -88 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 610fe721b756 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 766564daaedc | screen_failed | S2 -146661 % S4 -977742 % S6 -322655 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 328d77db9cb0 | screen_failed | S2 -143574 % S4 -957162 % S6 -315864 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 2bf68046ec6f | screen_failed | S2 -5 % S4 -37 % S6 -12 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 3592cc3b1467 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | a9c763a7c48c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 1575068951f6 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | ed103c60a9ac | evaluated | S2 65 % S4 146 % S6 117 % | c0001 | 0/6 | -16.53 | underpower / ripple |
| 20 | 3 | uct-060 | new_topology | 1c2ca62b13c2 | screen_failed | S2 -64 % S4 -425 % S6 -159 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 46e6f4ba1b10 | screen_failed | S2 -0 % S4 -32 % S6 -20 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 43099d6b96fa | screen_failed | S2 -141376 % S4 -942509 % S6 -311028 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | cb679c465b79 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | de705b2c868c | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 3e4fe0cce811 | evaluated | S2 63 % S4 96 % S6 124 % | c0002 | 0/6 | 6.15 | underpower / overvoltage / ripple |
| 22 | 3 | uct-066 | new_topology | f83a4090401a | screen_failed | S2 -137928 % S4 -919523 % S6 -303443 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 3ff7d13cb2ae | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | ae54a1b56fe7 | screen_failed | S4 -28 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 2b51e5f1db07 | screen_failed | S2 -5 % S4 -34 % S6 -11 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 584729376af5 | screen_failed | S2 -125470 % S4 -836465 % S6 -276033 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 94722bb24aec | screen_failed | S2 -4 % S4 -25 % S6 -8 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 2d76512bf801 | screen_failed | S2 -25222 % S4 -168033 % S6 -69137 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 9577d909ecb7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 32d073c75e82 | screen_failed | S2 -0 % S4 -16 % S6 -1 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 945863ff38c8 | screen_failed | S2 -9697 % S4 -64650 % S6 -21335 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 76659da76bff | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 9526ad576bb9 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | e372d7339ff4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 566c33be2508 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 2a223151ec2d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | a1f98bc0d5a9 | screen_failed | S2 -139 % S4 -926 % S6 -306 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | efc1c495b2dc | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | ac7068f541cf | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 272bd0ab88dd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 6691d1bd0045 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 572f11588111 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 17abe91fe4aa | screen_failed | S2 -54 % S4 -175 % S6 -111 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | b312c17ed958 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 200b22d29638 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 8f0d692dc712 | screen_failed | S2 -16 % S4 -18 % S6 -24 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 5bad9ff3a627 | screen_failed | S2 -137796 % S4 -918637 % S6 -303150 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 16ec89eb6f01 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 15dc9dbbbec0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | c69f67de0758 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 1108a04fb7f0 | screen_failed | S2 -12 % S4 -82 % S6 -28 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | f756d68f637a | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | f192241b974c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | b3d8ca15a7e8 | screen_failed | S2 -33 % S4 -220 % S6 -73 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | ca34a99a2fff | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 286dd9282236 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 3d4ddf0227f5 | screen_failed | S2 -708 % S4 -4719 % S6 -1558 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 96d25dd36975 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | eb7100416d68 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | a8cd729aaf8b | screen_failed | S2 -97 % S4 -648 % S6 -216 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | ecd9ccfa07ff | screen_failed | S2 -2776 % S4 -18508 % S6 -6108 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 8512b0ad072a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 4b5dd35db843 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | a5007b562c8e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | aeb4c4464e4f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 29bfcdb2f49b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | f6299f249c5d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | a34038e751ce | screen_failed | S2 -46 % S4 -282 % S6 -100 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | dbe1fe9ca3bf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 106d88543063 | screen_failed | S2 -131970 % S4 -879802 % S6 -290338 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | ae02a04ba661 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 88ed76f936ef | screen_failed | S2 -47 % S4 -316 % S6 -117 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 875934dad016 | screen_failed | S2 -5 % S4 -31 % S6 -10 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | e7860b917a78 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 4d380d4dc4d2 | screen_failed | S2 -739 % S4 -4926 % S6 -1626 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | ae5171704502 | screen_failed | S2 -7192 % S4 -47945 % S6 -16301 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 23071210333d | screen_failed | S2 -21 % S4 -143 % S6 -47 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 2e19b1c94118 | screen_failed | S2 -1902 % S4 -12683 % S6 -4185 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | f9d3233005aa | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 4df289730ab8 | screen_failed | S2 -143911 % S4 -959410 % S6 -316605 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 52303b30bfcb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | e6b5183ce63b | screen_failed | S2 -527 % S4 -3512 % S6 -1159 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | b178ebd46ec9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 93c3d59e38b6 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 72cdd063300f | screen_failed | S2 -1 % S4 -6 % S6 -15 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | c2f7e463484b | screen_failed | S2 1 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 4ae7abd19525 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 24a15b70ddef | screen_failed | S2 -3202 % S4 -21349 % S6 -7045 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 95c0321b0b07 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 27d220ef6a66 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 6875abb371e0 | screen_failed | S2 -1 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | b27ced193daf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 10fb79abcb5e | screen_failed | S2 -1532 % S4 -10217 % S6 -3371 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 9c500bcd1a72 | screen_failed | S2 -22 % S4 -149 % S6 -49 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | f86373e12080 | screen_failed | S2 -75355 % S4 -502366 % S6 -173726 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 1d4570a2f2ef | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 3d9716816c8e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | cf26a5582d07 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | d4685a56d01b | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | b263bd08600d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 3398685771a3 | screen_failed | S2 -58 % S4 -363 % S6 -141 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 3ed3f0625df6 | screen_failed | S2 3 % S4 -16 % S6 4 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 4720664c8567 | screen_failed | S2 -2 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | c4c22bb0a14b | screen_failed | S2 -56 % S4 -318 % S6 -457 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | d9b2c1caf3f2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | cc73ea8efbf6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 1277fd6640b6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | fb84c7e9e3be | screen_failed | S2 -5 % S4 -35 % S6 -12 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 179c636a6bea | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | ba7681548939 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | d8a2c024e4bd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 77a02e40d85d | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 500392d40fc1 | screen_failed | S2 -263 % S4 -1749 % S6 -579 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 0f2340a2272a | screen_failed | S2 -6 % S4 -42 % S6 -14 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 1a1019a2b26d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | a15af23e1195 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | ab323d943074 | screen_failed | S2 -136993 % S4 -913285 % S6 -301384 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 22b814b350a8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 00a088a1f9e6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 018ef611cbbb | screen_failed | S2 -56 % S4 -371 % S6 -123 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 5b464aad6944 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 5b9e8a75bf89 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | d93e59913a0c | screen_failed | S2 -91 % S4 -610 % S6 -201 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 7efd15c1453b | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | e51c5df0bd57 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | a41d9822a07e | screen_failed | S2 -88 % S4 -588 % S6 -194 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 07ee54f019ee | screen_failed | S2 -145907 % S4 -972713 % S6 -320995 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | ad5880458bea | screen_failed | S2 -9 % S4 -50 % S6 -19 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 10c72bcf35f4 | screen_failed | S2 -118 % S4 -784 % S6 -267 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | b2019adf2353 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 6803f8b2b651 | screen_failed | S2 -15626 % S4 -104434 % S6 -36174 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 53684b2c6bdb | screen_failed | S2 -74 % S4 -492 % S6 -180 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 9543603e4235 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | b2cf75a4f2bd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | a9c0128df2c5 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 6fe2fefbdeee | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | dc4f9935506d | screen_failed | S2 -25207 % S4 -168046 % S6 -69110 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 478ed05fd6ba | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 2bbf6cbbd642 | screen_failed | S2 -7 % S4 -42 % S6 -28 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | d86519e5696b | screen_failed | S2 -99565 % S4 -663769 % S6 -219044 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | b93ae3b06f7f | screen_failed | S2 1 % S4 -27 % S6 1 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 0b06784602cf | screen_failed | S2 -95692 % S4 -637944 % S6 -210522 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | a771f077ba81 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | f9bdf5f420bc | screen_failed | S2 -139330 % S4 -928867 % S6 -306526 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 426cbe39656c | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | df98968c3d2d | screen_failed | S2 -6 % S4 -37 % S6 -13 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | c3d5c15cdebe | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | ac76dc509065 | screen_failed | S2 -89920 % S4 -599468 % S6 -207219 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 1572937c7b13 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 125aa3ccb26b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 61d53b765bdb | screen_failed | S2 -6 % S4 -37 % S6 -25 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | b3173f1f5b9f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 71f677afd4d6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | f68ea6ce605b | screen_failed | S2 -11831 % S4 -78876 % S6 -34994 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 1440a8ea50d5 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 18dcd96bdab9 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 48a29a8f0a69 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 42652a1a9035 | screen_failed |  | - | - | - | sim_failed |
| 68 | 2 | uct-203 | new_topology | 16e41e219c80 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | eea0326c07d1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 341e80449bb2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 9705bea5e6eb | screen_failed | S2 -207 % S4 -1381 % S6 -455 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 0ebfb95291c7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 2a94c6d2e3d2 | screen_failed | S2 -5 % S4 -31 % S6 -11 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | e1cb22583172 | screen_failed | S2 -10 % S4 -70 % S6 -23 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 161acb061bdf | screen_failed | S2 -2708 % S4 -18050 % S6 -6673 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | a44dbaa55be4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | fc973b50ff24 | screen_failed | S2 -25196 % S4 -167975 % S6 -69089 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 7735a5c3bcee | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 570dbb9f03a1 | screen_failed | S2 -32989 % S4 -219926 % S6 -74870 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 9dd68aeff495 | screen_failed | S2 -578 % S4 -3849 % S6 -1270 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | b8bb0d099540 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 21017eccae5c | screen_failed |  | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 2b9334141831 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 7d3dfff46751 | screen_failed | S2 34 % S4 -53 % S6 41 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 8d08189aecf3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | a3c945fb98ee | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 7f1de3579086 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | f2c3738fc140 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | d9f24162a25b | screen_failed | S2 -2935 % S4 -19566 % S6 -6483 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 50b20f8bda33 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 4cd710b0868d | screen_failed | S2 -22 % S4 -35 % S6 -42 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 69de81d25696 | screen_failed | S2 -0 % S4 -4 % S6 -4 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | uct-065 | 48 | 6.15 | 6.65 | c0043 | 0/6 |

51 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0043**: uct-065 (origin size, topology 3e4fe0cce811)

```
D1 D n1 pzp DSCH
S1 S 0 n1 ctrl=G1
R1 R 0 pzn 7.42
D2 D n2 n1 DZ33
R2 R n1 n3 896
D3 D pzp out DZ33
C1 C n1 n3 4.7e-05
D4 D pzn n2 DZ33
G1 SYNC ton=2.38e-05s phase=-0.00974 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.63 | 4.39 | 4.44e+03 | 0.00219 | 16.9 | 27.6 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S2 | 1.2 | 3.47 | 3.46e+03 | 0.00229 | 21.5 | 38.6 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 5.03 | 11.3 | 1.24e+04 | 0.00161 | 20.3 | 29.7 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 0.959 | 2.76 | 3.23e+03 | 0.00311 | 2.38 | 4.64 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.67 | 4.49 | 4.61e+03 | 0.00273 | 12.6 | 20.8 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S6 | 1.43 | 3.76 | 3.85e+03 | 0.00241 | 12.7 | 20.7 | **FAIL** | **FAIL** | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.11 | 3.14 | 3.25e+03 | 0.00274 | 5.9 | 10.6 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.75 | 4.75 | 4.76e+03 | 0.00168 | 29.3 | 46.8 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 6.43 | 14.1 | 1.55e+04 | 0.00166 | 7.03 | 15.9 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.44 | 3.88 | 3.95e+03 | 0.0022 | 21.9 | 34.9 | **FAIL** | **FAIL** | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0043: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.63 | >= 1.8 | -0.09 |
| search | S1 | vout_max | 4.39 | <= 3.6 | -0.22 |
| search | S1 | ripple | 4.44 | <= 0.02 | -221.11 |
| search | S2 | vout_min | 1.2 | >= 1.8 | -0.33 |
| search | S2 | ripple | 3.46 | <= 0.02 | -172.25 |
| search | S3 | vout_max | 11.3 | <= 3.6 | -2.14 |
| search | S3 | ripple | 12.4 | <= 0.02 | -619.09 |
| search | S4 | vout_min | 0.959 | >= 1.8 | -0.47 |
| search | S4 | ripple | 3.23 | <= 0.02 | -160.67 |
| search | S5 | vout_min | 1.67 | >= 1.8 | -0.07 |
| search | S5 | vout_max | 4.49 | <= 3.6 | -0.25 |
| search | S5 | ripple | 4.61 | <= 0.02 | -229.74 |
| search | S6 | vout_min | 1.43 | >= 1.8 | -0.21 |
| search | S6 | vout_max | 3.76 | <= 3.6 | -0.04 |
| search | S6 | ripple | 3.85 | <= 0.02 | -191.54 |
| heldout | H1 | vout_min | 1.11 | >= 1.8 | -0.39 |
| heldout | H1 | ripple | 3.25 | <= 0.02 | -161.61 |
| heldout | H2 | vout_min | 1.75 | >= 1.8 | -0.03 |
| heldout | H2 | vout_max | 4.75 | <= 3.6 | -0.32 |
| heldout | H2 | ripple | 4.76 | <= 0.02 | -237.20 |
| heldout | H3 | vout_max | 14.1 | <= 3.6 | -2.92 |
| heldout | H3 | ripple | 15.5 | <= 0.02 | -774.13 |
| heldout | H4 | vout_min | 1.44 | >= 1.8 | -0.20 |
| heldout | H4 | vout_max | 3.88 | <= 3.6 | -0.08 |
| heldout | H4 | ripple | 3.95 | <= 0.02 | -196.42 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3144 s |
| model calls | 76 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3174 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18628 s |
| simulation wall time | 3142 s |
| screening simulations | 2700 |
| screening wall time | 2616 s |
| value sizing wall time | 332 s |
| designs proposed / invalid / duplicate | 227 / 0 / 0 |
| structures / passed the screen | 227 / 2 |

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
