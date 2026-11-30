# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/random/seed1`. Stop reason: **sim_budget**. Selected design: **c0086** (random-181).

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
| 1 | 1 | random-001 | new_topology | 36d6b731633b | screen_failed | S2 -459582 % S4 -2151234 % S6 -977834 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -12 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 4567f2867b9e | screen_failed | S2 -450557 % S4 -2108990 % S6 -958632 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | aa9f35c45f32 | screen_failed | S2 -585 % S4 -2734 % S6 -1289 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 8fc2e9b5522e | screen_failed | S2 -336312 % S4 -1574225 % S6 -749414 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | bd86e4d36df0 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | ec83d0f815c5 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 98974729c58a | screen_failed | S2 -46 % S4 -214 % S6 -97 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 628c13f000d7 | screen_failed | S2 -320078 % S4 -1498242 % S6 -700558 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 7936cf66bc14 | screen_failed | S2 -73540 % S4 -344228 % S6 -161392 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | f26ff7d62e5d | evaluated | S2 142 % S4 178 % S6 250 % | c0001 | 0/6 | 5.09 | overvoltage / slow_start / not_settled / ripple |
| 4 | 3 | random-012 | new_topology | a4140c47eb99 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 021502ecbbcc | screen_failed | S2 -1871 % S4 -8757 % S6 -4008 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 39fb9ca1518c | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 01a2cee61aff | screen_failed | S2 -375292 % S4 -1756688 % S6 -814622 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 01f1fe85a6cf | screen_failed | S2 -354941 % S4 -1661428 % S6 -755194 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | c1584651c544 | screen_failed | S2 -19 % S4 -88 % S6 -40 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 2940094776f2 | screen_failed | S2 -4700 % S4 -21799 % S6 -10153 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 9c07a640b816 | screen_failed | S2 -29620 % S4 -138647 % S6 -63021 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 89f3bbdd9685 | screen_failed | S2 -574 % S4 -2697 % S6 -1223 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | ab86ad86f7b5 | screen_failed | S2 -310474 % S4 -1453282 % S6 -660583 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | eb1fa2e0a28d | screen_failed | S2 -3634 % S4 -17009 % S6 -8042 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | d74331e69509 | screen_failed | S2 -3485 % S4 -16312 % S6 -7807 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | e70b85b4997c | screen_failed | S2 -203662 % S4 -953314 % S6 -442116 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | a67b79398b56 | screen_failed | S2 -32 % S4 -149 % S6 -68 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 2f191d15af0a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 23881326fe27 | screen_failed | S2 -28 % S4 -141 % S6 -62 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | d932a68c39bd | screen_failed | S2 -10 % S4 -50 % S6 -22 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 0d6541f8056a | screen_failed | S2 -60 % S4 -282 % S6 -128 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | e272fd81299e | screen_failed | S2 -18 % S4 -85 % S6 -38 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | df705e39893a | screen_failed | S2 -158 % S4 -737 % S6 -335 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | eb80db7df3cd | screen_failed | S2 -361938 % S4 -1694178 % S6 -770081 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 7b342d577ee7 | screen_failed | S2 -459064 % S4 -2148809 % S6 -976736 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | fb91319dd731 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 88b7f311e143 | screen_failed | S2 -5 % S4 -21 % S6 -10 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 2382fdc7323c | screen_failed | S2 -677 % S4 -3168 % S6 -1483 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | b4f6c8a5de9d | screen_failed | S2 -10 % S4 -45 % S6 -23 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | fdce4bf5e1f5 | screen_failed | S2 -3 % S4 -20 % S6 -6 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | a104b103abd0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 7dc15470ec8f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | e70c66a552f0 | screen_failed | S2 -376945 % S4 -1764422 % S6 -817970 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | a1ac2e1d3213 | screen_failed | S2 -59 % S4 -158 % S6 -102 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 63895dc0b198 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 9793184b3652 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 4939cb6ab7a4 | screen_failed | S2 -459857 % S4 -2152521 % S6 -978419 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 8eb30860457c | screen_failed | S2 -3007 % S4 -14072 % S6 -6576 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 98f461baee71 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | cfb87155a817 | screen_failed | S2 -79 % S4 -370 % S6 -168 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 3e55bc751b5d | screen_failed | S2 -452443 % S4 -2117820 % S6 -962646 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | bca1773c0808 | screen_failed | S2 -456359 % S4 -2136150 % S6 -970977 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 5d6588b1eb3c | screen_failed | S2 -460090 % S4 -2153614 % S6 -978918 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 12426ea8398a | screen_failed | S2 -135925 % S4 -636244 % S6 -295296 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 61021621d7db | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | e0133270ef78 | screen_failed | S2 -163 % S4 -761 % S6 -392 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 528339b14570 | screen_failed | S2 -380186 % S4 -1779593 % S6 -808912 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | c42ee0399b14 | screen_failed | S2 -5 % S4 -18 % S6 -12 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 880e7cc24a24 | screen_failed | S2 -1 % S4 -5 % S6 -32 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | fd8520a737f5 | screen_failed | S2 -282130 % S4 -1320609 % S6 -600277 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 23b023757c44 | screen_failed | S2 -366942 % S4 -1717600 % S6 -796276 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 8b1d37dce308 | screen_failed | S2 -132 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | da85ef24ea69 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | adf954b05915 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | a4704e17cb00 | screen_failed | S2 -10772 % S4 -50423 % S6 -23599 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 533ebc2eba58 | screen_failed | S2 -171 % S4 -789 % S6 -365 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 82e076df78e0 | screen_failed | S2 -336335 % S4 -1574334 % S6 -715606 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 6bee4622e42c | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 4162fe95320b | screen_failed | S2 -11 % S4 -49 % S6 -39 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | a69b14159291 | screen_failed | S2 -270667 % S4 -1266960 % S6 -612296 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 57ab8040bd29 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 9fd0f53464aa | screen_failed | S2 -141109 % S4 -660511 % S6 -320571 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | efc637b5f7da | screen_failed | S2 -57682 % S4 -270001 % S6 -122728 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 37162fd7c388 | screen_failed | S2 -29 % S4 -163 % S6 -1 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 8b589d704ab9 | screen_failed | S2 -269355 % S4 -1260810 % S6 -609645 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | fdbfaf00957a | screen_failed | S2 -457884 % S4 -2143286 % S6 -974222 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | ddf3c1196587 | screen_failed | S2 -3 % S4 -16 % S6 -35 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 6aa02300e484 | screen_failed | S2 -459831 % S4 -2152402 % S6 -978364 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 50981babe179 | screen_failed | S2 -266111 % S4 -1245628 % S6 -582656 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 3b16c43204ed | screen_failed | S2 -457787 % S4 -2142832 % S6 -974015 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 8efbae47a854 | screen_failed | S2 -11 % S4 -52 % S6 -81 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 73fce5669a5a | screen_failed | S2 -11 % S4 -51 % S6 -23 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | e5266f504cce | screen_failed | S2 -16 % S4 -68 % S6 -33 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 2d337656649e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 84b562698106 | screen_failed | S2 -1862 % S4 -8672 % S6 -4306 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 2cae3ea45af9 | screen_failed | S2 -458354 % S4 -2145486 % S6 -975221 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | eaa8e2fc9729 | screen_failed | S2 -114 % S4 -535 % S6 -250 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 4fc7c309c172 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 2db373123f35 | screen_failed | S2 -365564 % S4 -1711196 % S6 -777797 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | b52f31f24b17 | screen_failed | S2 -14 % S4 -66 % S6 -59 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 6e19c0d0fe76 | screen_failed | S2 -23738 % S4 -111113 % S6 -50506 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 3aaaae9edde5 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 51388108c28b | screen_failed | S2 -1 % S4 -5 % S6 -32 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 920f5ba04c24 | screen_failed | S2 -393114 % S4 -1840145 % S6 -836415 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | dafb649b4c17 | screen_failed | S2 -169 % S4 -771 % S6 -385 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 5f353d8fb65e | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | afdee0a7a1be | screen_failed | S2 -11230 % S4 -52609 % S6 -23931 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | c547975bc8b3 | screen_failed | S2 -377629 % S4 -1767626 % S6 -818733 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 01eb1ea24801 | screen_failed | S2 -4639 % S4 -21714 % S6 -10065 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 664b66a3102f | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | bdaee0e2fcbe | screen_failed | S2 -420149 % S4 -1966654 % S6 -893934 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | b9e2361f6498 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 56dc79dc96b5 | screen_failed | S2 -461012 % S4 -2157929 % S6 -980877 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 558bcf20579f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 656716af4c32 | screen_failed | S2 -9 % S4 -47 % S6 -18 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | b83ae647987d | screen_failed | S2 -459639 % S4 -2151491 % S6 -977955 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | c6813b1e8f4c | screen_failed | S2 -456512 % S4 -2136864 % S6 -971302 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 12bd86ea952c | screen_failed | S2 -282715 % S4 -1323349 % S6 -613674 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 3f7d7327d736 | screen_failed | S2 -325434 % S4 -1523309 % S6 -692413 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | e3f503542a1d | screen_failed | S2 -51 % S4 -247 % S6 -113 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 065bcd5447af | screen_failed | S2 -3038 % S4 -14224 % S6 -6589 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | fda2936c46d1 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 8f670bc194d2 | screen_failed | S2 -114 % S4 -533 % S6 -242 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 598635ce5b56 | screen_failed | S2 -385031 % S4 -1802275 % S6 -835481 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 946be9954627 | screen_failed | S2 -421725 % S4 -1974030 % S6 -897286 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | b9f6c1789aea | screen_failed | S2 -343224 % S4 -1606580 % S6 -730282 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 5d04256011d5 | screen_failed | S2 8 % S4 37 % S6 17 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 93763c74218d | screen_failed | S2 -35 % S4 -161 % S6 -73 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 5c0b4c19817c | evaluated | S2 191 % S4 349 % S6 354 % | c0050 | 0/6 | -6.94 | pinned |
| 40 | 1 | random-118 | new_topology | adce8ddd4faf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 00c19b5f1858 | screen_failed | S2 -309216 % S4 -1447393 % S6 -657907 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | b2e80d786695 | screen_failed | S2 -264636 % S4 -1238719 % S6 -579413 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 0fbb75778074 | screen_failed | S2 -183136 % S4 -857232 % S6 -401282 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 84fe92809b22 | screen_failed | S2 -716 % S4 -2822 % S6 -1649 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 3d12d9b507ef | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 7170c1459b51 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 495209980ce5 | screen_failed | S2 -459273 % S4 -2149790 % S6 -977177 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | cb6172ccfceb | screen_failed | S2 -9 % S4 -39 % S6 -20 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | b03da098b176 | screen_failed | S2 -328377 % S4 -1537079 % S6 -718667 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 76abc7714154 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | d591b5aa9e3e | screen_failed | S2 -21 % S4 -94 % S6 -43 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | b7e944e8f1af | screen_failed | S2 -22 % S4 -102 % S6 -46 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 69c348fb86c2 | screen_failed | S2 -456016 % S4 -2134541 % S6 -970246 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 0cf35f0a38ca | screen_failed | S2 -32 % S4 -148 % S6 -66 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | c9073eebc6eb | screen_failed | S2 -256664 % S4 -1201404 % S6 -569823 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 3b84ae571e6b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 8c46597c9313 | screen_failed | S2 -148 % S4 -694 % S6 -317 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | ccccadbb33cd | screen_failed | S2 -5 % S4 -18 % S6 -10 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | e17e6803c493 | screen_failed | S2 -225 % S4 -1050 % S6 -538 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | b87fb88637bd | screen_failed | S2 -15 % S4 -72 % S6 -32 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | ce8d6e0573db | screen_failed | S2 -461979 % S4 -2162455 % S6 -982935 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | b33b535e064a | screen_failed | S2 -394955 % S4 -1848725 % S6 -840329 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | cf6619dda162 | screen_failed | S2 -15 % S4 -64 % S6 -30 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 2fb6cd59d43e | screen_failed | S2 -10 % S4 -44 % S6 -22 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 085704c21fc2 | screen_failed | S2 -2 % S4 -9 % S6 -63 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | 92451437f8fc | screen_failed | S2 -365721 % S4 -1711886 % S6 -788915 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 13fd6a9563c3 | screen_failed | S2 -277790 % S4 -1300292 % S6 -602304 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 8524222d66ad | screen_failed | S2 -1 % S4 -5 % S6 -11 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 3ed227ddda99 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | fc4b31ceaaad | screen_failed | S2 -54218 % S4 -253786 % S6 -115379 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 8c2a88a6783d | screen_failed | S2 -10 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | edf0129d0bfc | screen_failed | S2 -454882 % S4 -2129233 % S6 -967845 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 64a6ab53d5ee | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 8fc9ad485bfd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | f9fd771b5ef0 | screen_failed | S2 -427503 % S4 -2001045 % S6 -909580 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 29624ab5f52e | screen_failed | S2 -1431 % S4 -6700 % S6 -3140 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 2dbdf0ad0dc6 | screen_failed | S2 -344 % S4 -1055 % S6 -723 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 3210351aa6af | screen_failed | S2 -312406 % S4 -1462325 % S6 -683799 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 83324e93ea15 | screen_failed | S2 -234506 % S4 -1097686 % S6 -508467 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 85d3d5d9f1c0 | screen_failed | S2 -42532 % S4 -199086 % S6 -94771 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 80cbd2bf1fa4 | screen_failed | S2 -4314 % S4 -19681 % S6 -9226 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | d659b44e0598 | evaluated | S2 147 % S4 144 % S6 250 % | c0051 | 0/6 | -19.10 | underpower / overvoltage / ripple |
| 54 | 2 | random-161 | new_topology | eacb8e5034b4 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 458863e4063d | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | a9bf5d0fcea1 | screen_failed | S2 -421 % S4 -1988 % S6 -859 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 5929d9c4a5e6 | screen_failed | S2 -454782 % S4 -2128771 % S6 -967621 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 24a616c9e4c2 | screen_failed | S2 -405165 % S4 -1896512 % S6 -862278 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | ea198fe338d1 | screen_failed | S2 -422775 % S4 -1978946 % S6 -901260 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | a920d4a5c314 | screen_failed | S2 -455840 % S4 -2133717 % S6 -969872 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | b8d6c22cf151 | screen_failed | S2 -298664 % S4 -1398003 % S6 -635456 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 7699ed2f9555 | screen_failed | S2 -391140 % S4 -1830867 % S6 -848716 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | d3c7865cc826 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 262be6513564 | screen_failed | S2 -274472 % S4 -1284762 % S6 -633566 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 5f325c355a03 | screen_failed | S2 -37870 % S4 -177260 % S6 -83257 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 15925823ddd1 | screen_failed | S2 -316212 % S4 -1480138 % S6 -692126 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | e7967be64529 | screen_failed | S2 -2169 % S4 -10155 % S6 -4645 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | b58dbd09d274 | screen_failed | S2 103 % S4 17 % S6 163 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 7d9444173075 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 831a8cf79a7a | screen_failed | S2 -15591 % S4 -72979 % S6 -34304 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 9fc1de1087ff | screen_failed | S2 -360427 % S4 -1687107 % S6 -766873 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | d585cbdbd84a | screen_failed | S2 -1682 % S4 -7875 % S6 -3580 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 77bc122f1fbd | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 30797a65d51e | evaluated | S2 178 % S4 279 % S6 283 % | c0052 | 0/6 | 10.01 | overvoltage / not_settled / ripple |
| 61 | 2 | random-182 | new_topology | f3072d6e2464 | screen_failed | S2 -25 % S4 -117 % S6 -53 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | eb90937ee090 | screen_failed | S2 -32 % S4 -149 % S6 -69 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | d726434a2720 | screen_failed | S2 -326416 % S4 -1527903 % S6 -726994 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 4c75b6a3510d | screen_failed | S2 -2780 % S4 -13015 % S6 -5969 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 5b927c838746 | screen_failed | S2 -271 % S4 -1266 % S6 -576 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 72734faa387c | screen_failed | S2 -237 % S4 -1109 % S6 -504 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 6afeb6f3d1e4 | screen_failed | S2 -108 % S4 -508 % S6 -231 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | ab6c9e376c60 | screen_failed | S2 -93 % S4 -433 % S6 -197 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | acb61f7c2669 | screen_failed | S2 44 % S4 38 % S6 52 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 3795e2a982b8 | screen_failed | S2 -252238 % S4 -1180842 % S6 -552343 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 75749137cb14 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 18e9ac354ef9 | evaluated | S2 175 % S4 268 % S6 316 % | c0085 | 0/6 | 7.70 | underpower / ripple |
| 65 | 2 | random-194 | new_topology | ca6122f73e85 | screen_failed | S2 -463800 % S4 -2170978 % S6 -986808 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | 2331d9af585a | screen_failed | S2 -328094 % S4 -1535757 % S6 -718069 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | d129a4382322 | screen_failed | S2 -433893 % S4 -2030990 % S6 -923177 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 4645f37c751f | screen_failed | S2 -330352 % S4 -1546326 % S6 -722986 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 45d89453972d | screen_failed | S2 -432642 % S4 -2025140 % S6 -920513 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | a123ba339c01 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | e604eb69cc09 | screen_failed | S2 -37 % S4 -150 % S6 -71 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-011 | 48 | 5.09 | 15.40 | c0046 | 0/6 |
| c0052 | random-181 | 48 | 10.01 | 17.90 | c0086 | 0/6 |

102 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0086**: random-181 (origin size, topology 30797a65d51e)

```
D1 D n2 pzp DSI
C1 C pzp n1 1e-10
C2 C 0 out 4.36e-07
D2 D n1 out DZ33
R1 R n1 pzn 1.28
D3 D 0 n2 DSCH
D4 D n2 pzp DZ33
D5 D pzp out DSCH
D6 D 0 n2 DSI
L1 L 0 pzp 0.00311
S1 S pzp pzn ctrl=G1
D7 D pzp pzn DSCH
G1 SYNC ton=2.17e-05s phase=0.16 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.19 | 3.34 | 257 | 0.113 | 10.2 | 40.4 | ok | ok | **FAIL** | ok | ok |
| S2 | 3.12 | 3.23 | 237 | 0.131 | 20.7 | 40.3 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.54 | 4.06 | 924 | 0.0454 | 2.7 | 108 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 3.07 | 3.1 | 68.7 | 0.232 | 4.29 | 19.1 | ok | ok | **FAIL** | ok | ok |
| S5 | 3.17 | 3.3 | 250 | 0.153 | 10 | 35.5 | ok | ok | **FAIL** | ok | ok |
| S6 | 3.2 | 3.29 | 179 | 0.131 | 10.2 | 35.1 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.16 | 3.25 | 159 | 0.147 | 6.68 | 29.5 | ok | ok | **FAIL** | ok | ok |
| H2 | 3.21 | 3.38 | 306 | 0.0843 | 15.2 | 51.7 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.56 | 4.19 | 1.14e+03 | 0.0321 | 1.29 | 132 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 2.47 | 2.58 | 240 | 0.366 | 8.98 | 35.2 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0086: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.257 | <= 0.05 | -4.14 |
| search | S2 | ripple | 0.237 | <= 0.05 | -3.74 |
| search | S3 | vout_max | 4.06 | <= 3.6 | -0.13 |
| search | S3 | ripple | 0.924 | <= 0.05 | -17.49 |
| search | S4 | ripple | 0.0687 | <= 0.05 | -0.37 |
| search | S5 | ripple | 0.25 | <= 0.05 | -4.00 |
| search | S6 | ripple | 0.179 | <= 0.05 | -2.58 |
| heldout | H1 | ripple | 0.159 | <= 0.05 | -2.18 |
| heldout | H2 | ripple | 0.306 | <= 0.05 | -5.12 |
| heldout | H3 | vout_max | 4.19 | <= 3.6 | -0.16 |
| heldout | H3 | ripple | 1.14 | <= 0.05 | -21.80 |
| heldout | H4 | vout_min | 2.47 | >= 2.5 | -0.01 |
| heldout | H4 | ripple | 0.24 | <= 0.05 | -3.81 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3301 s |
| model calls | 67 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3174 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20740 s |
| simulation wall time | 3300 s |
| screening simulations | 2394 |
| screening wall time | 2199 s |
| value sizing wall time | 826 s |
| designs proposed / invalid / duplicate | 200 / 0 / 0 |
| structures / passed the screen | 200 / 5 |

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
