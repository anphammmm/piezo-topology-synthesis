# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/random/seed1`. Stop reason: **sim_budget**. Selected design: **c0054** (random-181).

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
| 1 | 1 | random-001 | new_topology | 36d6b731633b | screen_failed | S2 -146675 % S4 -977836 % S6 -322686 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -5 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 4567f2867b9e | screen_failed | S2 -143795 % S4 -958632 % S6 -316348 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | aa9f35c45f32 | screen_failed | S2 -299 % S4 -1988 % S6 -673 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 8fc2e9b5522e | screen_failed | S2 -93930 % S4 -626199 % S6 -222348 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | bd86e4d36df0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | ec83d0f815c5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 98974729c58a | screen_failed | S2 -20 % S4 -134 % S6 -44 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 628c13f000d7 | screen_failed | S2 -88043 % S4 -586960 % S6 -202907 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 7936cf66bc14 | screen_failed | S2 -20589 % S4 -137260 % S6 -47585 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | f26ff7d62e5d | screen_failed | S2 47 % S4 51 % S6 88 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | a4140c47eb99 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 021502ecbbcc | screen_failed | S2 -1130 % S4 -7533 % S6 -2499 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 39fb9ca1518c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 01a2cee61aff | screen_failed | S2 -116499 % S4 -776658 % S6 -264022 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 01f1fe85a6cf | screen_failed | S2 -132885 % S4 -885900 % S6 -292347 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | c1584651c544 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 2940094776f2 | screen_failed | S2 -1439 % S4 -9471 % S6 -3251 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 9c07a640b816 | screen_failed | S2 -4842 % S4 -32281 % S6 -10653 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 89f3bbdd9685 | screen_failed | S2 -236 % S4 -1576 % S6 -519 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | ab86ad86f7b5 | screen_failed | S2 -96658 % S4 -644384 % S6 -212647 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | eb1fa2e0a28d | screen_failed | S2 -1066 % S4 -7107 % S6 -2490 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | d74331e69509 | screen_failed | S2 -886 % S4 -5912 % S6 -2190 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | e70b85b4997c | screen_failed | S2 -56953 % S4 -379689 % S6 -129774 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | a67b79398b56 | screen_failed | S2 -21 % S4 -138 % S6 -45 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 2f191d15af0a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 23881326fe27 | screen_failed | S2 -15 % S4 -105 % S6 -33 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | d932a68c39bd | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 0d6541f8056a | screen_failed | S2 -19 % S4 -128 % S6 -42 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | e272fd81299e | screen_failed | S2 -7 % S4 -48 % S6 -16 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | df705e39893a | screen_failed | S2 -124 % S4 -829 % S6 -274 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | eb80db7df3cd | screen_failed | S2 -117853 % S4 -785690 % S6 -259278 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 7b342d577ee7 | screen_failed | S2 -145762 % S4 -971745 % S6 -320678 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | fb91319dd731 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 88b7f311e143 | screen_failed | S2 -1 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 2382fdc7323c | screen_failed | S2 -212 % S4 -1409 % S6 -489 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | b4f6c8a5de9d | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | fdce4bf5e1f5 | screen_failed | S2 -3 % S4 -20 % S6 -7 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | a104b103abd0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 7dc15470ec8f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | e70c66a552f0 | screen_failed | S2 -113505 % S4 -756697 % S6 -257172 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | a1ac2e1d3213 | screen_failed | S2 -43 % S4 -118 % S6 -78 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 63895dc0b198 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 9793184b3652 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 4939cb6ab7a4 | screen_failed | S2 -146855 % S4 -979036 % S6 -323082 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 8eb30860457c | screen_failed | S2 -956 % S4 -6368 % S6 -2200 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 98f461baee71 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | cfb87155a817 | screen_failed | S2 -52 % S4 -347 % S6 -115 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 3e55bc751b5d | screen_failed | S2 -145993 % S4 -973287 % S6 -321185 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | bca1773c0808 | screen_failed | S2 -145756 % S4 -971707 % S6 -320663 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 5d6588b1eb3c | screen_failed | S2 -146837 % S4 -978915 % S6 -323043 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 12426ea8398a | screen_failed | S2 -42169 % S4 -281126 % S6 -95681 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 61021621d7db | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | e0133270ef78 | screen_failed | S2 -54 % S4 -357 % S6 -133 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 528339b14570 | screen_failed | S2 -121336 % S4 -808909 % S6 -266943 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | c42ee0399b14 | screen_failed | S2 -1 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 880e7cc24a24 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | fd8520a737f5 | screen_failed | S2 -102814 % S4 -685430 % S6 -226192 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 23b023757c44 | screen_failed | S2 -111273 % S4 -741821 % S6 -252119 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 8b1d37dce308 | screen_failed | S2 -69 % S4 -462 % S6 -153 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | da85ef24ea69 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | adf954b05915 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | a4704e17cb00 | screen_failed | S2 -2597 % S4 -17315 % S6 -5995 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 533ebc2eba58 | screen_failed | S2 -55 % S4 -362 % S6 -122 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 82e076df78e0 | screen_failed | S2 -111288 % S4 -741921 % S6 -244834 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 6bee4622e42c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 4162fe95320b | screen_failed | S2 -5 % S4 -31 % S6 -11 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | a69b14159291 | screen_failed | S2 -66761 % S4 -445071 % S6 -163493 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 57ab8040bd29 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 9fd0f53464aa | screen_failed | S2 -28739 % S4 -191590 % S6 -65864 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | efc637b5f7da | screen_failed | S2 -7019 % S6 -15441 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 37162fd7c388 | screen_failed | S2 -11 % S4 -75 % S6 -25 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 8b589d704ab9 | screen_failed | S2 -65574 % S4 -437162 % S6 -161156 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | fdbfaf00957a | screen_failed | S2 -145853 % S4 -972355 % S6 -320878 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | ddf3c1196587 | screen_failed | S2 -1 % S4 -8 % S6 -16 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 6aa02300e484 | screen_failed | S2 -146772 % S4 -978479 % S6 -322898 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 50981babe179 | screen_failed | S2 -79243 % S4 -528284 % S6 -182672 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 3b16c43204ed | screen_failed | S2 -144785 % S4 -965230 % S6 -318526 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 8efbae47a854 | screen_failed | S2 -4 % S4 -31 % S6 -36 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 73fce5669a5a | screen_failed | S2 -2 % S4 -12 % S6 -4 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | e5266f504cce | screen_failed | S2 -9 % S4 -54 % S6 -19 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 2d337656649e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 84b562698106 | screen_failed | S2 -423 % S4 -2741 % S6 -1099 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 2cae3ea45af9 | screen_failed | S2 -146283 % S4 -975221 % S6 -321823 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | eaa8e2fc9729 | screen_failed | S2 -43 % S4 -284 % S6 -97 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 4fc7c309c172 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 2db373123f35 | screen_failed | S2 -122043 % S4 -813630 % S6 -268494 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | b52f31f24b17 | screen_failed | S2 -6 % S4 -39 % S6 -27 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 6e19c0d0fe76 | screen_failed | S2 -9293 % S4 -61954 % S6 -20445 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 3aaaae9edde5 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 51388108c28b | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 920f5ba04c24 | screen_failed | S2 -125464 % S4 -836451 % S6 -276022 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | dafb649b4c17 | screen_failed | S2 -56 % S4 -362 % S6 -139 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 5f353d8fb65e | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | afdee0a7a1be | screen_failed | S2 -7383 % S4 -49237 % S6 -16252 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | c547975bc8b3 | screen_failed | S2 -114987 % S4 -766580 % S6 -259935 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 01eb1ea24801 | screen_failed | S2 -1818 % S4 -12122 % S6 -4119 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 664b66a3102f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | bdaee0e2fcbe | screen_failed | S2 -140043 % S4 -933621 % S6 -308095 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | b9e2361f6498 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 56dc79dc96b5 | screen_failed | S2 -147160 % S4 -981068 % S6 -323753 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 558bcf20579f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 656716af4c32 | screen_failed | S2 -4 % S4 -30 % S6 -9 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | b83ae647987d | screen_failed | S2 -146694 % S4 -977951 % S6 -322726 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | c6813b1e8f4c | screen_failed | S2 -144527 % S4 -963511 % S6 -317959 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 12bd86ea952c | screen_failed | S2 -77473 % S4 -516490 % S6 -175625 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 3f7d7327d736 | screen_failed | S2 -97342 % S4 -648948 % S6 -214153 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | e3f503542a1d | screen_failed | S2 -27 % S4 -184 % S6 -65 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 065bcd5447af | screen_failed | S2 -2162 % S4 -14417 % S6 -4896 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | fda2936c46d1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 8f670bc194d2 | screen_failed | S2 -48 % S4 -317 % S6 -105 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 598635ce5b56 | screen_failed | S2 -114752 % S4 -765015 % S6 -259988 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 946be9954627 | screen_failed | S2 -134593 % S4 -897287 % S6 -296105 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | b9f6c1789aea | screen_failed | S2 -105714 % S4 -704763 % S6 -232579 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 5d04256011d5 | screen_failed | S2 2 % S4 10 % S6 5 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 93763c74218d | screen_failed | S2 -11 % S4 -75 % S6 -25 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 5c0b4c19817c | evaluated | S2 81 % S4 197 % S6 163 % | c0001 | 0/6 | -15.66 | pinned / underpower |
| 40 | 1 | random-118 | new_topology | adce8ddd4faf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 00c19b5f1858 | screen_failed | S2 -100763 % S4 -671756 % S6 -221680 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | b2e80d786695 | screen_failed | S2 -73024 % S4 -486829 % S6 -168362 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 0fbb75778074 | screen_failed | S2 -50788 % S4 -338584 % S6 -117200 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 84fe92809b22 | screen_failed | S2 -437 % S4 -2575 % S6 -1031 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 3d12d9b507ef | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 7170c1459b51 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 495209980ce5 | screen_failed | S2 -146500 % S4 -976668 % S6 -322301 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | cb6172ccfceb | screen_failed | S2 -3 % S4 -26 % S6 -8 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | b03da098b176 | screen_failed | S2 -90293 % S4 -601956 % S6 -208080 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 76abc7714154 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | d591b5aa9e3e | screen_failed | S2 -7 % S4 -45 % S6 -16 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | b7e944e8f1af | screen_failed | S2 -9 % S4 -62 % S6 -20 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 69c348fb86c2 | screen_failed | S2 -142719 % S4 -951457 % S6 -313981 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 0cf35f0a38ca | screen_failed | S2 -23 % S4 -154 % S6 -51 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | c9073eebc6eb | screen_failed | S2 -67240 % S4 -448261 % S6 -156178 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 3b84ae571e6b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 8c46597c9313 | screen_failed | S2 -47 % S4 -314 % S6 -104 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | ccccadbb33cd | screen_failed | S2 -2 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | e17e6803c493 | screen_failed | S2 -146 % S4 -973 % S6 -349 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | b87fb88637bd | screen_failed | S2 -7 % S4 -47 % S6 -16 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | ce8d6e0573db | screen_failed | S2 -147847 % S4 -985647 % S6 -325264 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | b33b535e064a | screen_failed | S2 -122303 % S4 -815355 % S6 -269067 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | cf6619dda162 | screen_failed | S2 -6 % S4 -37 % S6 -13 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 2fb6cd59d43e | screen_failed |  | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 085704c21fc2 | screen_failed | S2 -1 % S4 -6 % S6 -29 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | 92451437f8fc | screen_failed | S2 -101860 % S4 -679066 % S6 -233298 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 13fd6a9563c3 | screen_failed | S2 -70643 % S4 -470956 % S6 -160866 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 8524222d66ad | screen_failed | S2 -0 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 3ed227ddda99 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | fc4b31ceaaad | screen_failed | S2 -17927 % S4 -119514 % S6 -39461 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 8c2a88a6783d | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | edf0129d0bfc | screen_failed | S2 -146218 % S4 -974785 % S6 -321680 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 64a6ab53d5ee | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 8fc9ad485bfd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | f9fd771b5ef0 | screen_failed | S2 -137577 % S4 -917159 % S6 -302671 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 29624ab5f52e | screen_failed | S2 -639 % S4 -4262 % S6 -1438 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 2dbdf0ad0dc6 | screen_failed | S2 -122 % S4 -467 % S6 -262 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 3210351aa6af | screen_failed | S2 -84614 % S4 -564095 % S6 -194966 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 83324e93ea15 | screen_failed | S2 -66464 % S4 -443093 % S6 -151174 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 85d3d5d9f1c0 | screen_failed | S2 -10286 % S4 -68570 % S6 -24342 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 80cbd2bf1fa4 | screen_failed | S2 -2787 % S4 -18233 % S6 -6146 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | d659b44e0598 | evaluated | S2 64 % S4 75 % S6 124 % | c0002 | 0/6 | -19.96 | underpower / overvoltage / ripple |
| 54 | 2 | random-161 | new_topology | eacb8e5034b4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 458863e4063d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | a9bf5d0fcea1 | screen_failed | S2 -294 % S4 -1959 % S6 -645 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 5929d9c4a5e6 | screen_failed | S2 -143388 % S4 -955927 % S6 -315454 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 24a616c9e4c2 | screen_failed | S2 -113437 % S4 -756243 % S6 -249707 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | ea198fe338d1 | screen_failed | S2 -135716 % S4 -904776 % S6 -298814 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | a920d4a5c314 | screen_failed | S2 -145050 % S4 -966998 % S6 -319110 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | b8d6c22cf151 | screen_failed | S2 -95319 % S4 -635463 % S6 -209703 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 7699ed2f9555 | screen_failed | S2 -117501 % S4 -783337 % S6 -266203 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | d3c7865cc826 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 262be6513564 | screen_failed | S2 -68680 % S4 -457864 % S6 -173746 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 5f325c355a03 | screen_failed | S2 -10731 % S4 -71540 % S6 -24858 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 15925823ddd1 | screen_failed | S2 -83638 % S4 -557583 % S6 -192184 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | e7967be64529 | screen_failed | S2 -813 % S4 -5417 % S6 -1801 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | b58dbd09d274 | evaluated | S2 60 % S4 74 % S6 113 % | c0003 | 0/6 | 9.64 | underpower / ripple |
| 59 | 2 | random-176 | new_topology | 7d9444173075 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 831a8cf79a7a | screen_failed | S2 -2612 % S4 -17410 % S6 -6060 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 9fc1de1087ff | screen_failed | S2 -82206 % S4 -548042 % S6 -180860 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | d585cbdbd84a | screen_failed | S2 -338 % S4 -2250 % S6 -743 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 77bc122f1fbd | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 30797a65d51e | evaluated | S2 76 % S4 155 % S6 132 % | c0020 | 0/6 | 12.84 | underpower / overvoltage / ripple |
| 61 | 2 | random-182 | new_topology | f3072d6e2464 | screen_failed | S2 -9 % S4 -57 % S6 -19 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | eb90937ee090 | screen_failed | S2 -13 % S4 -89 % S6 -31 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | d726434a2720 | screen_failed | S2 -90742 % S4 -604947 % S6 -214703 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 4c75b6a3510d | screen_failed | S2 -1258 % S4 -8371 % S6 -2794 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 5b927c838746 | screen_failed | S2 -372 % S4 -2479 % S6 -818 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 72734faa387c | screen_failed | S2 -131 % S4 -875 % S6 -288 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 6afeb6f3d1e4 | screen_failed | S2 -46 % S4 -308 % S6 -102 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | ab6c9e376c60 | screen_failed | S2 -36 % S4 -242 % S6 -80 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | acb61f7c2669 | screen_failed | S2 32 % S4 49 % S6 50 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 3795e2a982b8 | screen_failed | S2 -77572 % S4 -517218 % S6 -178831 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 75749137cb14 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 18e9ac354ef9 | evaluated | S2 75 % S4 154 % S6 148 % | c0053 | 0/6 | 10.56 | underpower / ripple |
| 65 | 2 | random-194 | new_topology | ca6122f73e85 | screen_failed | S2 -147769 % S4 -985128 % S6 -325092 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | 2331d9af585a | screen_failed | S2 -90214 % S4 -601424 % S6 -207898 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | d129a4382322 | screen_failed | S2 -142359 % S4 -949062 % S6 -313190 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 4645f37c751f | screen_failed | S2 -90842 % S4 -605613 % S6 -209341 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 45d89453972d | screen_failed | S2 -135729 % S4 -904857 % S6 -298604 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | a123ba339c01 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | e604eb69cc09 | screen_failed | S2 -17 % S4 -88 % S6 -33 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 56caa8064eac | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 20f6c45bfdc2 | screen_failed | S2 -6 % S4 -42 % S6 -14 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | 795cdcc569d4 | screen_failed | S2 -115242 % S4 -768278 % S6 -253567 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | db0410a182b5 | screen_failed | S2 -6 % S4 -38 % S6 -13 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | c746d5d52373 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | ea95fb511092 | screen_failed | S2 -143608 % S4 -957384 % S6 -315937 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 2eb250a2e980 | screen_failed | S2 -83268 % S4 -555118 % S6 -192223 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0003 | random-175 | 16 | 9.64 | 9.83 | c0016 | 0/6 |
| c0020 | random-181 | 48 | 12.84 | 15.75 | c0054 | 0/6 |
| c0053 | random-193 | 24 | 10.56 | 10.56 | c0070 | 0/6 |

94 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0054**: random-181 (origin size, topology 30797a65d51e)

```
D1 D n2 pzp DSI
C1 C pzp n1 3.03e-10
C2 C 0 out 6.79e-08
D2 D n1 out DZ33
R1 R n1 pzn 1.52
D3 D 0 n2 DSCH
D4 D n2 pzp DZ33
D5 D pzp out DSCH
D6 D 0 n2 DSI
L1 L 0 pzp 0.00293
S1 S pzp pzn ctrl=G1
D7 D pzp pzn DSCH
G1 SYNC ton=6.2e-05s phase=0.181 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.28 | 2.65 | 774 | 0.0186 | 16 | 26.8 | ok | ok | **FAIL** | ok | ok |
| S2 | 1.37 | 1.81 | 911 | 0.0494 | 13 | 22.6 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 3.42 | 5.25 | 2.46e+03 | 0.00786 | 5.82 | 86.4 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 1.97 | 2.11 | 287 | 0.049 | 3.89 | 10.9 | ok | ok | **FAIL** | ok | ok |
| S5 | 2.43 | 2.78 | 749 | 0.0232 | 12.7 | 21.8 | ok | ok | **FAIL** | ok | ok |
| S6 | 1.91 | 2.26 | 727 | 0.0285 | 11.2 | 22.4 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.79 | 2.01 | 467 | 0.0394 | 6.84 | 14.2 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 2.2 | 2.62 | 880 | 0.0154 | 22.3 | 34.7 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.54 | 5.97 | 3.2e+03 | 0.00762 | 1.44 | 115 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 0.919 | 1.34 | 875 | - | 4.6 | 18.6 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0054: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.774 | <= 0.02 | -37.69 |
| search | S2 | vout_min | 1.37 | >= 1.8 | -0.24 |
| search | S2 | ripple | 0.911 | <= 0.02 | -44.55 |
| search | S3 | vout_max | 5.25 | <= 3.6 | -0.46 |
| search | S3 | ripple | 2.46 | <= 0.02 | -122.16 |
| search | S4 | ripple | 0.287 | <= 0.02 | -13.35 |
| search | S5 | ripple | 0.749 | <= 0.02 | -36.45 |
| search | S6 | ripple | 0.727 | <= 0.02 | -35.35 |
| heldout | H1 | vout_min | 1.79 | >= 1.8 | -0.01 |
| heldout | H1 | ripple | 0.467 | <= 0.02 | -22.35 |
| heldout | H2 | ripple | 0.88 | <= 0.02 | -43.02 |
| heldout | H3 | vout_max | 5.97 | <= 3.6 | -0.66 |
| heldout | H3 | ripple | 3.2 | <= 0.02 | -158.80 |
| heldout | H4 | vout_min | 0.919 | >= 1.8 | -0.49 |
| heldout | H4 | ripple | 0.875 | <= 0.02 | -42.77 |
| heldout | H4 | startup | not reached | <= 0.15 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3186 s |
| model calls | 70 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3210 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19958 s |
| simulation wall time | 3184 s |
| screening simulations | 2478 |
| screening wall time | 1936 s |
| value sizing wall time | 770 s |
| designs proposed / invalid / duplicate | 207 / 0 / 0 |
| structures / passed the screen | 207 / 5 |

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
