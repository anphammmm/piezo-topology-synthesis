# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P4/random/seed1`. Stop reason: **sim_budget**. Selected design: **c0046** (random-011).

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
| 1 | 1 | random-001 | new_topology | 36d6b731633b | screen_failed | S2 -664927 % S4 -977833 % S6 -195567 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -22 % S4 -32 % S6 -6 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 4567f2867b9e | screen_failed | S2 -651870 % S4 -958632 % S6 -191726 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | aa9f35c45f32 | screen_failed | S2 -687 % S4 -1044 % S6 -400 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 8fc2e9b5522e | screen_failed | S2 -425587 % S4 -625863 % S6 -141994 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | bd86e4d36df0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | ec83d0f815c5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 98974729c58a | screen_failed | S2 -91 % S4 -134 % S6 -27 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 628c13f000d7 | screen_failed | S2 -399124 % S4 -586949 % S6 -127237 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 7936cf66bc14 | screen_failed | S2 -93145 % S4 -136980 % S6 -29899 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | f26ff7d62e5d | evaluated | S2 97 % S4 100 % S6 65 % | c0001 | 0/6 | 9.44 | underpower / overvoltage / slow_start / ripple |
| 4 | 3 | random-012 | new_topology | a4140c47eb99 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 021502ecbbcc | screen_failed | S2 -2571 % S4 -3781 % S6 -1553 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 39fb9ca1518c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 01a2cee61aff | screen_failed | S2 -528127 % S4 -776657 % S6 -163589 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 01f1fe85a6cf | screen_failed | S2 -580814 % S4 -854138 % S6 -170828 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | c1584651c544 | screen_failed | S2 -32 % S4 -46 % S6 -13 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 2940094776f2 | screen_failed | S2 -3532 % S4 -5226 % S6 -1996 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 9c07a640b816 | screen_failed | S2 -16185 % S4 -23802 % S6 -4760 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 89f3bbdd9685 | screen_failed | S2 -785 % S4 -1155 % S6 -457 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | ab86ad86f7b5 | screen_failed | S2 -437649 % S4 -643602 % S6 -128720 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | eb1fa2e0a28d | screen_failed | S2 -4788 % S4 -7042 % S6 -1609 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | d74331e69509 | screen_failed | S2 -2029 % S4 -2985 % S6 -1441 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | e70b85b4997c | screen_failed | S2 -270844 % S4 -398299 % S6 -84680 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | a67b79398b56 | screen_failed | S2 -49 % S4 -72 % S6 -23 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 2f191d15af0a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 23881326fe27 | screen_failed | S2 -43 % S4 -65 % S6 -19 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | d932a68c39bd | screen_failed | S2 -19 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 0d6541f8056a | screen_failed | S2 -114 % S4 -168 % S6 -34 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | e272fd81299e | screen_failed | S2 -26 % S4 -37 % S6 -9 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | df705e39893a | screen_failed | S2 -291 % S4 -428 % S6 -166 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | eb80db7df3cd | screen_failed | S2 -534269 % S4 -785690 % S6 -157138 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 7b342d577ee7 | screen_failed | S2 -664177 % S4 -976731 % S6 -195350 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | fb91319dd731 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 88b7f311e143 | screen_failed | S2 -5 % S4 -8 % S6 -2 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 2382fdc7323c | screen_failed | S2 -1097 % S4 -1622 % S6 -674 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | b4f6c8a5de9d | screen_failed | S2 -19 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | fdce4bf5e1f5 | screen_failed | S2 -10 % S4 -14 % S6 -3 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | a104b103abd0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 7dc15470ec8f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | e70c66a552f0 | screen_failed | S2 -487383 % S4 -716740 % S6 -150937 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | a1ac2e1d3213 | screen_failed | S2 -72 % S4 -88 % S6 -37 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 63895dc0b198 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 9793184b3652 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 4939cb6ab7a4 | screen_failed | S2 -665375 % S4 -978493 % S6 -195699 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 8eb30860457c | screen_failed | S2 -2584 % S4 -3800 % S6 -826 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 98f461baee71 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | cfb87155a817 | screen_failed | S2 -153 % S4 -226 % S6 -85 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 3e55bc751b5d | screen_failed | S2 -654568 % S4 -962600 % S6 -192522 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | bca1773c0808 | screen_failed | S2 -652745 % S4 -959918 % S6 -191984 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 5d6588b1eb3c | screen_failed | S2 -665822 % S4 -979150 % S6 -195832 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 12426ea8398a | screen_failed | S2 -186621 % S4 -274442 % S6 -57949 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 61021621d7db | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | e0133270ef78 | screen_failed | S2 -131 % S4 -224 % S6 -74 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 528339b14570 | screen_failed | S2 -512750 % S4 -754044 % S6 -150844 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | c42ee0399b14 | screen_failed | S2 -5 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 880e7cc24a24 | screen_failed | S2 -2 % S4 -3 % S6 -50 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | fd8520a737f5 | screen_failed | S2 -389104 % S4 -572212 % S6 -114442 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 23b023757c44 | screen_failed | S2 -504438 % S4 -741821 % S6 -156190 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 8b1d37dce308 | screen_failed | S2 -155 % S4 -228 % S6 -86 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | da85ef24ea69 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | adf954b05915 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | a4704e17cb00 | screen_failed | S2 -5906 % S4 -8685 % S6 -3802 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 533ebc2eba58 | screen_failed | S2 -181 % S4 -266 % S6 -55 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 82e076df78e0 | screen_failed | S2 -492207 % S4 -723833 % S6 -144767 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 6bee4622e42c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 4162fe95320b | screen_failed | S2 -21 % S4 -31 % S6 -8 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | a69b14159291 | screen_failed | S2 -305310 % S4 -449000 % S6 -107381 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 57ab8040bd29 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 9fd0f53464aa | screen_failed | S2 -140995 % S4 -207345 % S6 -44498 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | efc637b5f7da | screen_failed | S2 -31752 % S4 -46694 % S6 -9350 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 37162fd7c388 | screen_failed | S2 -36 % S4 -53 % S6 -8 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 8b589d704ab9 | screen_failed | S2 -296980 % S4 -436735 % S6 -105468 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | fdbfaf00957a | screen_failed | S2 -663786 % S4 -976156 % S6 -195232 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | ddf3c1196587 | screen_failed | S2 -5 % S4 -8 % S6 -49 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 6aa02300e484 | screen_failed | S2 -664267 % S4 -976863 % S6 -195373 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 50981babe179 | screen_failed | S2 -364208 % S4 -535600 % S6 -116148 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 3b16c43204ed | screen_failed | S2 -630167 % S4 -926716 % S6 -185345 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 8efbae47a854 | screen_failed | S2 -20 % S4 -31 % S6 -101 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 73fce5669a5a | screen_failed | S2 -11 % S4 -17 % S6 -3 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | e5266f504cce | screen_failed | S2 -31 % S4 -43 % S6 -12 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 2d337656649e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 84b562698106 | screen_failed | S2 -1314 % S4 -1927 % S6 -1031 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 2cae3ea45af9 | screen_failed | S2 -661584 % S4 -972918 % S6 -194584 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | eaa8e2fc9729 | screen_failed | S2 -107 % S4 -163 % S6 -57 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 4fc7c309c172 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 2db373123f35 | screen_failed | S2 -544633 % S4 -800931 % S6 -160182 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | b52f31f24b17 | screen_failed | S2 -27 % S4 -39 % S6 -57 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 6e19c0d0fe76 | screen_failed | S2 -21527 % S4 -31658 % S6 -12391 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 3aaaae9edde5 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 51388108c28b | screen_failed | S2 -2 % S4 -3 % S6 -50 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 920f5ba04c24 | screen_failed | S2 -568749 % S4 -836397 % S6 -167287 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | dafb649b4c17 | screen_failed | S2 -138 % S4 -203 % S6 -123 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 5f353d8fb65e | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | afdee0a7a1be | screen_failed | S2 -22905 % S4 -33719 % S6 -6765 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | c547975bc8b3 | screen_failed | S2 -500977 % S4 -736733 % S6 -155678 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 01eb1ea24801 | screen_failed | S2 -5693 % S4 -8372 % S6 -3519 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 664b66a3102f | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | bdaee0e2fcbe | screen_failed | S2 -597781 % S4 -879090 % S6 -175818 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | b9e2361f6498 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 56dc79dc96b5 | screen_failed | S2 -667011 % S4 -980899 % S6 -196180 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 558bcf20579f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 656716af4c32 | screen_failed | S2 -20 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | b83ae647987d | screen_failed | S2 -665006 % S4 -977949 % S6 -195591 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | c6813b1e8f4c | screen_failed | S2 -659598 % S4 -969997 % S6 -193999 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 12bd86ea952c | screen_failed | S2 -349788 % S4 -514394 % S6 -108396 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 3f7d7327d736 | screen_failed | S2 -514734 % S4 -756962 % S6 -151392 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | e3f503542a1d | screen_failed | S2 -110 % S4 -179 % S6 -59 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 065bcd5447af | screen_failed | S2 -2968 % S4 -4364 % S6 -1830 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | fda2936c46d1 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 8f670bc194d2 | screen_failed | S2 -107 % S4 -158 % S6 -32 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 598635ce5b56 | screen_failed | S2 -527635 % S4 -775934 % S6 -163349 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 946be9954627 | screen_failed | S2 -568006 % S4 -835304 % S6 -167061 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | b9f6c1789aea | screen_failed | S2 -495724 % S4 -729005 % S6 -145804 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 5d04256011d5 | screen_failed | S2 -3 % S4 -4 % S6 6 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 93763c74218d | screen_failed | S2 -40 % S4 -58 % S6 -17 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 5c0b4c19817c | evaluated | S2 175 % S4 213 % S6 111 % | c0050 | 0/6 | -5.76 | pinned |
| 40 | 1 | random-118 | new_topology | adce8ddd4faf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 00c19b5f1858 | screen_failed | S2 -447375 % S4 -657905 % S6 -131582 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | b2e80d786695 | screen_failed | S2 -330918 % S4 -486672 % S6 -105603 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 0fbb75778074 | screen_failed | S2 -165820 % S4 -243852 % S6 -53066 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 84fe92809b22 | screen_failed | S2 -972 % S4 -1448 % S6 -672 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 3d12d9b507ef | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 7170c1459b51 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 495209980ce5 | screen_failed | S2 -661969 % S4 -973484 % S6 -194700 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | cb6172ccfceb | screen_failed | S2 -16 % S4 -24 % S6 -6 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | b03da098b176 | screen_failed | S2 -400423 % S4 -588857 % S6 -127691 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 76abc7714154 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | d591b5aa9e3e | screen_failed | S2 -31 % S4 -44 % S6 -10 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | b7e944e8f1af | screen_failed | S2 -42 % S4 -62 % S6 -12 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 69c348fb86c2 | screen_failed | S2 -666453 % S4 -980078 % S6 -196016 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 0cf35f0a38ca | screen_failed | S2 -84 % S4 -123 % S6 -44 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | c9073eebc6eb | screen_failed | S2 -333355 % S4 -490239 % S6 -102670 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 3b84ae571e6b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 8c46597c9313 | screen_failed | S2 -538 % S4 -791 % S6 -160 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | ccccadbb33cd | screen_failed | S2 -8 % S4 -10 % S6 -3 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | e17e6803c493 | screen_failed | S2 -406 % S4 -596 % S6 -328 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | b87fb88637bd | screen_failed | S2 -26 % S4 -38 % S6 -10 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | ce8d6e0573db | screen_failed | S2 -670240 % S4 -985647 % S6 -197130 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | b33b535e064a | screen_failed | S2 -598078 % S4 -879527 % S6 -176046 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | cf6619dda162 | screen_failed | S2 -28 % S4 -39 % S6 -8 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 2fb6cd59d43e | screen_failed |  | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 085704c21fc2 | screen_failed | S2 -4 % S4 -6 % S6 -99 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | 92451437f8fc | screen_failed | S2 -525829 % S4 -773278 % S6 -156872 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 13fd6a9563c3 | screen_failed | S2 -320250 % S4 -470956 % S6 -100038 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 8524222d66ad | screen_failed | S2 -2 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 3ed227ddda99 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | fc4b31ceaaad | screen_failed | S2 -37159 % S4 -54645 % S6 -10930 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 8c2a88a6783d | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | edf0129d0bfc | screen_failed | S2 -662377 % S4 -974084 % S6 -194821 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 64a6ab53d5ee | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 8fc9ad485bfd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | f9fd771b5ef0 | screen_failed | S2 -623665 % S4 -917153 % S6 -183440 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 29624ab5f52e | screen_failed | S2 -1640 % S4 -2475 % S6 -958 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 2dbdf0ad0dc6 | screen_failed | S2 -254 % S4 -329 % S6 -150 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 3210351aa6af | screen_failed | S2 -370267 % S4 -544513 % S6 -118074 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 83324e93ea15 | screen_failed | S2 -294311 % S4 -432811 % S6 -91296 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 85d3d5d9f1c0 | screen_failed | S2 -42868 % S4 -63042 % S6 -14420 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 80cbd2bf1fa4 | screen_failed | S2 -6908 % S4 -10193 % S6 -4037 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | d659b44e0598 | evaluated | S2 119 % S4 131 % S6 86 % | c0051 | 0/6 | -15.11 | underpower / overvoltage / ripple |
| 54 | 2 | random-161 | new_topology | eacb8e5034b4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 458863e4063d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | a9bf5d0fcea1 | screen_failed | S2 -641 % S4 -911 % S6 -383 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 5929d9c4a5e6 | screen_failed | S2 -654126 % S4 -961950 % S6 -192391 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 24a616c9e4c2 | screen_failed | S2 -586037 % S4 -861817 % S6 -172467 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | ea198fe338d1 | screen_failed | S2 -615245 % S4 -904772 % S6 -181353 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | a920d4a5c314 | screen_failed | S2 -663775 % S4 -976139 % S6 -195229 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | b8d6c22cf151 | screen_failed | S2 -291341 % S4 -428443 % S6 -85691 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 7699ed2f9555 | screen_failed | S2 -533832 % S4 -785047 % S6 -165267 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | d3c7865cc826 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 262be6513564 | screen_failed | S2 -310520 % S4 -456648 % S6 -115736 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 5f325c355a03 | screen_failed | S2 -48596 % S4 -71469 % S6 -15673 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 15925823ddd1 | screen_failed | S2 -394369 % S4 -579955 % S6 -125767 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | e7967be64529 | screen_failed | S2 -1850 % S4 -2720 % S6 -1136 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | b58dbd09d274 | evaluated | S2 114 % S4 115 % S6 85 % | c0052 | 0/6 | 9.73 | underpower / ripple |
| 59 | 2 | random-176 | new_topology | 7d9444173075 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 831a8cf79a7a | screen_failed | S2 -8891 % S4 -13075 % S6 -2874 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 9fc1de1087ff | screen_failed | S2 -502779 % S4 -739381 % S6 -147888 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | d585cbdbd84a | screen_failed | S2 -1256 % S4 -1847 % S6 -733 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 77bc122f1fbd | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 30797a65d51e | screen_failed | S2 162 % S4 188 % S6 38 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | f3072d6e2464 | screen_failed | S2 -29 % S4 -43 % S6 -11 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | eb90937ee090 | screen_failed | S2 -41 % S4 -60 % S6 -19 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | d726434a2720 | screen_failed | S2 -411109 % S4 -604572 % S6 -137087 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 4c75b6a3510d | screen_failed | S2 -2859 % S4 -4213 % S6 -1737 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 5b927c838746 | screen_failed | S2 -852 % S4 -1254 % S6 -496 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 72734faa387c | screen_failed | S2 -308 % S4 -452 % S6 -175 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 6afeb6f3d1e4 | screen_failed | S2 -147 % S4 -216 % S6 -61 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | ab6c9e376c60 | screen_failed | S2 -92 % S4 -135 % S6 -49 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | acb61f7c2669 | screen_failed | S2 63 % S4 52 % S6 24 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 3795e2a982b8 | screen_failed | S2 -351701 % S4 -517216 % S6 -112160 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 75749137cb14 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 18e9ac354ef9 | evaluated | S2 173 % S4 199 % S6 90 % | c0101 | 0/6 | 10.65 | underpower / ripple |
| 65 | 2 | random-194 | new_topology | ca6122f73e85 | screen_failed | S2 -669880 % S4 -985117 % S6 -197026 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | 2331d9af585a | screen_failed | S2 -408968 % S4 -601424 % S6 -130364 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | d129a4382322 | screen_failed | S2 -645362 % S4 -949062 % S6 -189812 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-011 | 48 | 9.44 | 18.54 | c0046 | 0/6 |
| c0052 | random-175 | 48 | 9.73 | 10.04 | c0087 | 0/6 |
| c0101 | random-193 | 8 | 10.65 | 10.65 | c0102 | 0/6 |

110 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0046**: random-011 (origin size, topology f26ff7d62e5d)

```
D1 D pzp 0 DSI
L1 L 0 pzp 1.79e-05
D2 D 0 pzp DZ33
C1 C pzp pzn 2.69e-09
D3 D pzp pzn DSI
C2 C out pzp 2.65e-07
S1 S pzn out ctrl=G1
R1 R pzp 0 16.5
D4 D pzp out DSI
D5 D 0 pzp DZ33
G1 SYNC ton=8.78e-06s phase=0.0197 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.41 | 2.56 | 296 | 0.0602 | 17.7 | 34.8 | ok | ok | **FAIL** | ok | ok |
| S2 | 2.36 | 2.52 | 302 | 0.14 | 8.22 | 17.7 | ok | ok | **FAIL** | ok | ok |
| S3 | 6.97 | 6.99 | 38.2 | 0.0251 | 10.3 | 16.3 | ok | **FAIL** | ok | ok | ok |
| S4 | 2.41 | 2.53 | 222 | 0.14 | 5.83 | 11.2 | ok | ok | **FAIL** | ok | ok |
| S5 | 2.02 | 2.16 | 265 | 0.0401 | 27.3 | 50.8 | ok | ok | **FAIL** | ok | ok |
| S6 | 1.81 | 2 | 368 | 0.0902 | 16.5 | 40.1 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.32 | 2.47 | 275 | 0.0936 | 11.5 | 24.6 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.71 | 2.87 | 323 | 0.0401 | 33.3 | 67.2 | ok | ok | **FAIL** | ok | ok |
| H3 | 8.57 | 8.58 | 26.4 | 0.0201 | 7.34 | 14.2 | ok | **FAIL** | ok | ok | ok |
| H4 | 2.01 | 2.16 | 305 | 0.134 | 8.59 | 18.3 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0046: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.296 | <= 0.05 | -4.91 |
| search | S2 | ripple | 0.302 | <= 0.05 | -5.04 |
| search | S3 | vout_max | 6.99 | <= 3.6 | -0.94 |
| search | S4 | ripple | 0.222 | <= 0.05 | -3.45 |
| search | S5 | ripple | 0.265 | <= 0.05 | -4.29 |
| search | S6 | ripple | 0.368 | <= 0.05 | -6.36 |
| heldout | H1 | ripple | 0.275 | <= 0.05 | -4.50 |
| heldout | H2 | ripple | 0.323 | <= 0.05 | -5.46 |
| heldout | H3 | vout_max | 8.58 | <= 3.6 | -1.38 |
| heldout | H4 | ripple | 0.305 | <= 0.05 | -5.10 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2745 s |
| model calls | 66 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3174 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16889 s |
| simulation wall time | 2743 s |
| screening simulations | 2346 |
| screening wall time | 1871 s |
| value sizing wall time | 647 s |
| designs proposed / invalid / duplicate | 196 / 0 / 0 |
| structures / passed the screen | 196 / 5 |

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
