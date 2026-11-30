# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/random/seed1`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| S1 | search | nominal (weak) | 12 | 100 | 25 | 1e+04 | 27 |
| S2 | search | heavy load | 12 | 100 | 25 | 6.8e+03 | 27 |
| S3 | search | strong excitation, light load | 40 | 100 | 25 | 2.2e+04 | 27 |
| S4 | search | weakest excitation | 8 | 100 | 25 | 2.2e+04 | 27 |
| S5 | search | low frequency | 10 | 80 | 25 | 1e+04 | 27 |
| S6 | search | Cp +20 %, hot | 12 | 100 | 30 | 1e+04 | 60 |
| H1 | held-out | weak, mid load | 10 | 100 | 25 | 1.5e+04 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 15 | 120 | 21.2 | 6.8e+03 | 27 |
| H3 | held-out | strong excitation, open load, cold | 50 | 100 | 25 | 1e+05 | -20 |
| H4 | held-out | warm, heavy load | 12 | 100 | 25 | 6.8e+03 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | random-001 | new_topology | 36d6b731633b | screen_failed | S2 -6649282 % S4 -21512381 % S6 -9778356 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -202 % S4 -642 % S6 -292 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 4567f2867b9e | screen_failed | S2 -6518695 % S4 -21089897 % S6 -9586317 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | aa9f35c45f32 | screen_failed | S2 -13359 % S4 -42641 % S6 -20019 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 8fc2e9b5522e | screen_failed | S2 -4258155 % S4 -13776383 % S6 -6737811 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | bd86e4d36df0 | screen_failed | S2 -3 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | ec83d0f815c5 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 98974729c58a | screen_failed | S2 -912 % S4 -2950 % S6 -1341 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 628c13f000d7 | screen_failed | S2 -3991278 % S4 -12912958 % S6 -6148725 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 7936cf66bc14 | screen_failed | S2 -933365 % S4 -3019710 % S6 -1441976 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | f26ff7d62e5d | screen_failed | S2 -217 % S4 -712 % S6 -356 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | a4140c47eb99 | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 021502ecbbcc | screen_failed | S2 -51232 % S4 -165736 % S6 -75704 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 39fb9ca1518c | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 01a2cee61aff | screen_failed | S2 -5281280 % S4 -17086497 % S6 -8000685 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 01f1fe85a6cf | screen_failed | S2 -6024123 % S4 -19489810 % S6 -8859005 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | c1584651c544 | screen_failed | S2 -380 % S4 -1230 % S6 -559 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 2940094776f2 | screen_failed | S2 -63672 % S4 -205479 % S6 -96423 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 9c07a640b816 | screen_failed | S2 -219511 % S4 -710182 % S6 -322810 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 89f3bbdd9685 | screen_failed | S2 -10745 % S4 -34777 % S6 -15817 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | ab86ad86f7b5 | screen_failed | S2 -4381814 % S4 -14176456 % S6 -6443844 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | eb1fa2e0a28d | screen_failed | S2 -48326 % S4 -156349 % S6 -75468 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | d74331e69509 | screen_failed | S2 -40220 % S4 -130137 % S6 -66415 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | e70b85b4997c | screen_failed | S2 -2581888 % S4 -8353163 % S6 -3932551 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | a67b79398b56 | screen_failed | S2 -942 % S4 -3046 % S6 -1385 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 2f191d15af0a | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 23881326fe27 | screen_failed | S2 -648 % S4 -2052 % S6 -951 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | d932a68c39bd | screen_failed | S2 -212 % S4 -698 % S6 -316 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 0d6541f8056a | screen_failed | S2 -870 % S4 -2815 % S6 -1280 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | e272fd81299e | screen_failed | S2 -325 % S4 -1052 % S6 -478 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | df705e39893a | screen_failed | S2 -5637 % S4 -18232 % S6 -8290 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | eb80db7df3cd | screen_failed | S2 -5342689 % S4 -17285169 % S6 -7856895 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 7b342d577ee7 | screen_failed | S2 -6607863 % S4 -21378380 % S6 -9717503 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | fb91319dd731 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 88b7f311e143 | screen_failed | S2 -60 % S4 -157 % S6 -94 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 2382fdc7323c | screen_failed | S2 -9577 % S4 -30973 % S6 -14803 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | b4f6c8a5de9d | screen_failed | S2 -191 % S4 -619 % S6 -316 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | fdce4bf5e1f5 | screen_failed | S2 -52 % S4 -125 % S6 -69 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | a104b103abd0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 7dc15470ec8f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | e70c66a552f0 | screen_failed | S2 -5145536 % S4 -16647323 % S6 -7793098 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | a1ac2e1d3213 | screen_failed | S2 -4 % S4 -10 % S6 -3 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 63895dc0b198 | screen_failed | S2 -190 % S4 -616 % S6 -285 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 9793184b3652 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 4939cb6ab7a4 | screen_failed | S2 -6657442 % S4 -21538783 % S6 -9790362 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 8eb30860457c | screen_failed | S2 -43280 % S4 -140018 % S6 -66577 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 98f461baee71 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | cfb87155a817 | screen_failed | S2 -2362 % S4 -7640 % S6 -3473 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 3e55bc751b5d | screen_failed | S2 -6618354 % S4 -21412324 % S6 -9732884 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | bca1773c0808 | screen_failed | S2 -6607609 % S4 -21377558 % S6 -9717072 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 5d6588b1eb3c | screen_failed | S2 -6656624 % S4 -21536137 % S6 -9789174 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 12426ea8398a | screen_failed | S2 -1911656 % S4 -6184770 % S6 -2899435 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 61021621d7db | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | e0133270ef78 | screen_failed | S2 -2429 % S4 -7859 % S6 -4031 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 528339b14570 | screen_failed | S2 -5500581 % S4 -17795996 % S6 -8089169 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | c42ee0399b14 | screen_failed | S2 -47 % S4 -146 % S6 -76 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 880e7cc24a24 | screen_failed | S2 -20 % S4 -66 % S6 -439 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | fd8520a737f5 | screen_failed | S2 -4660922 % S4 -15079452 % S6 -6854297 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 23b023757c44 | screen_failed | S2 -5044385 % S4 -16320068 % S6 -7639956 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 8b1d37dce308 | screen_failed | S2 -3143 % S4 -10168 % S6 -4622 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | da85ef24ea69 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | adf954b05915 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | a4704e17cb00 | screen_failed | S2 -117741 % S4 -380923 % S6 -181701 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 533ebc2eba58 | screen_failed | S2 -2081 % S4 -6210 % S6 -3120 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 82e076df78e0 | screen_failed | S2 -5045060 % S4 -16322254 % S6 -7419206 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 6bee4622e42c | screen_failed | S2 -189 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 4162fe95320b | screen_failed | S2 -210 % S4 -679 % S6 -347 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | a69b14159291 | screen_failed | S2 -3025679 % S4 -9788459 % S6 -4952897 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 57ab8040bd29 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 9fd0f53464aa | screen_failed | S2 -1302815 % S4 -4214988 % S6 -1995880 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | efc637b5f7da | screen_failed | S2 -196284 % S4 -635038 % S6 -288650 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 37162fd7c388 | screen_failed | S2 -507 % S4 -1641 % S6 -746 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 8b589d704ab9 | screen_failed | S2 -2972702 % S4 -9617566 % S6 -4883516 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | fdbfaf00957a | screen_failed | S2 -6612015 % S4 -21391813 % S6 -9723560 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | ddf3c1196587 | screen_failed | S2 -53 % S4 -173 % S6 -470 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 6aa02300e484 | screen_failed | S2 -6653656 % S4 -21526533 % S6 -9784788 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 50981babe179 | screen_failed | S2 -3592334 % S4 -11622257 % S6 -5535511 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 3b16c43204ed | screen_failed | S2 -6563565 % S4 -21235063 % S6 -9652303 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 8efbae47a854 | screen_failed | S2 -227 % S4 -736 % S6 -1136 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 73fce5669a5a | screen_failed | S2 -84 % S4 -272 % S6 -124 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | e5266f504cce | screen_failed | S2 -328 % S4 -1027 % S6 -474 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 2d337656649e | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 84b562698106 | screen_failed | S2 -18199 % S4 -58606 % S6 -32025 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 2cae3ea45af9 | screen_failed | S2 -6631503 % S4 -21454862 % S6 -9752210 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | eaa8e2fc9729 | screen_failed | S2 -1932 % S4 -6252 % S6 -2930 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 4fc7c309c172 | screen_failed | S2 -191 % S4 -618 % S6 -298 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 2db373123f35 | screen_failed | S2 -5532767 % S4 -17900184 % S6 -8136421 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | b52f31f24b17 | screen_failed | S2 -247 % S4 -786 % S6 -768 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 6e19c0d0fe76 | screen_failed | S2 -421290 % S4 -1362998 % S6 -619559 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 3aaaae9edde5 | screen_failed | S2 -191 % S4 -618 % S6 -298 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 51388108c28b | screen_failed | S2 -20 % S4 -64 % S6 -438 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 920f5ba04c24 | screen_failed | S2 -5688009 % S4 -18402480 % S6 -8364729 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | dafb649b4c17 | screen_failed | S2 -2408 % S4 -7772 % S6 -4051 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 5f353d8fb65e | screen_failed | S2 -21 % S4 -67 % S6 -423 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | afdee0a7a1be | screen_failed | S2 -334942 % S4 -1083726 % S6 -492979 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | c547975bc8b3 | screen_failed | S2 -5212733 % S4 -16864718 % S6 -7876794 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 01eb1ea24801 | screen_failed | S2 -82426 % S4 -266680 % S6 -124819 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 664b66a3102f | screen_failed | S2 -192 % S4 -623 % S6 -283 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | bdaee0e2fcbe | screen_failed | S2 -6348622 % S4 -20539661 % S6 -9336209 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | b9e2361f6498 | screen_failed | S2 -190 % S4 -616 % S6 -281 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 56dc79dc96b5 | screen_failed | S2 -6671281 % S4 -21583573 % S6 -9810713 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 558bcf20579f | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 656716af4c32 | screen_failed | S2 -212 % S4 -685 % S6 -311 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | b83ae647987d | screen_failed | S2 -6650023 % S4 -21514748 % S6 -9779441 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | c6813b1e8f4c | screen_failed | S2 -6551877 % S4 -21197249 % S6 -9635114 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 12bd86ea952c | screen_failed | S2 -3512129 % S4 -11362770 % S6 -5321956 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 3f7d7327d736 | screen_failed | S2 -4412847 % S4 -14276857 % S6 -6489481 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | e3f503542a1d | screen_failed | S2 -1280 % S4 -4146 % S6 -2040 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 065bcd5447af | screen_failed | S2 -98035 % S4 -317181 % S6 -148489 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | fda2936c46d1 | screen_failed | S2 -192 % S4 -623 % S6 -283 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 8f670bc194d2 | screen_failed | S2 -2154 % S4 -6969 % S6 -3168 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 598635ce5b56 | screen_failed | S2 -5202104 % S4 -16830337 % S6 -7878428 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 946be9954627 | screen_failed | S2 -6101552 % S4 -19740317 % S6 -8972873 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | b9f6c1789aea | screen_failed | S2 -4792387 % S4 -15504782 % S6 -7047839 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 5d04256011d5 | screen_failed | S2 -59 % S4 -282 % S6 -94 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 93763c74218d | screen_failed | S2 -442 % S4 -1430 % S6 -650 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 5c0b4c19817c | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | adce8ddd4faf | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 00c19b5f1858 | screen_failed | S2 -4567944 % S4 -14778643 % S6 -6717584 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | b2e80d786695 | screen_failed | S2 -3310599 % S4 -10710746 % S6 -5101841 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 0fbb75778074 | screen_failed | S2 -2302374 % S4 -7448857 % S6 -3551513 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 84fe92809b22 | screen_failed | S2 -15610 % S4 -49205 % S6 -25127 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 3d12d9b507ef | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 7170c1459b51 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 495209980ce5 | screen_failed | S2 -6641345 % S4 -21486703 % S6 -9766683 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | cb6172ccfceb | screen_failed | S2 -184 % S4 -602 % S6 -263 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | b03da098b176 | screen_failed | S2 -4093292 % S4 -13243017 % S6 -6305385 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 76abc7714154 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | d591b5aa9e3e | screen_failed | S2 -287 % S4 -912 % S6 -415 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | b7e944e8f1af | screen_failed | S2 -419 % S4 -1356 % S6 -617 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 69c348fb86c2 | screen_failed | S2 -6469909 % S4 -20932059 % S6 -9514572 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 0cf35f0a38ca | screen_failed | S2 -1049 % S4 -3393 % S6 -1542 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | c9073eebc6eb | screen_failed | S2 -3048163 % S4 -9861694 % S6 -4732606 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 3b84ae571e6b | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | 8c46597c9313 | screen_failed | S2 -2134 % S4 -6905 % S6 -3156 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | ccccadbb33cd | screen_failed | S2 -36 % S4 -103 % S6 -55 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | e17e6803c493 | screen_failed | S2 -6593 % S4 -21317 % S6 -10510 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | b87fb88637bd | screen_failed | S2 -325 % S4 -1052 % S6 -479 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | ce8d6e0573db | screen_failed | S2 -6702402 % S4 -21684242 % S6 -9856481 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | b33b535e064a | screen_failed | S2 -5675280 % S4 -18361199 % S6 -8345998 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | cf6619dda162 | screen_failed | S2 -232 % S4 -738 % S6 -341 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 2fb6cd59d43e | screen_failed |  | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 085704c21fc2 | screen_failed | S2 -40 % S4 -129 % S6 -878 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | 92451437f8fc | screen_failed | S2 -4617644 % S4 -14939434 % S6 -7069628 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 13fd6a9563c3 | screen_failed | S2 -3202499 % S4 -10361028 % S6 -4874738 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 8524222d66ad | screen_failed | S2 -20 % S4 -64 % S6 -57 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 3ed227ddda99 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | fc4b31ceaaad | screen_failed | S2 -812698 % S4 -2629317 % S6 -1195775 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 8c2a88a6783d | screen_failed | S2 -196 % S4 -635 % S6 -289 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | edf0129d0bfc | screen_failed | S2 -6628536 % S4 -21445263 % S6 -9747881 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 64a6ab53d5ee | screen_failed | S2 -3 % S4 -9 % S6 -19 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 8fc9ad485bfd | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | f9fd771b5ef0 | screen_failed | S2 -6236542 % S4 -20176949 % S6 -9171425 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 29624ab5f52e | screen_failed | S2 -28981 % S4 -93765 % S6 -43581 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 2dbdf0ad0dc6 | screen_failed | S2 -1608 % S4 -5188 % S6 -2461 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 3210351aa6af | screen_failed | S2 -3835846 % S4 -12410093 % S6 -5908064 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 83324e93ea15 | screen_failed | S2 -3013033 % S4 -9748048 % S6 -4581030 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 85d3d5d9f1c0 | screen_failed | S2 -466270 % S4 -1508516 % S6 -737617 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 80cbd2bf1fa4 | screen_failed | S2 -121885 % S4 -392844 % S6 -179726 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | d659b44e0598 | screen_failed | S2 -1063 % S4 -3446 % S6 -1603 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | eacb8e5034b4 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 458863e4063d | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | a9bf5d0fcea1 | screen_failed | S2 -13319 % S4 -42662 % S6 -19605 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 5929d9c4a5e6 | screen_failed | S2 -6500333 % S4 -21030504 % S6 -9559312 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 24a616c9e4c2 | screen_failed | S2 -5142441 % S4 -16637305 % S6 -7566840 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | ea198fe338d1 | screen_failed | S2 -6152478 % S4 -19905075 % S6 -9054965 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | a920d4a5c314 | screen_failed | S2 -6575583 % S4 -21273946 % S6 -9669988 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | b8d6c22cf151 | screen_failed | S2 -4321149 % S4 -13980189 % S6 -6354635 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 7699ed2f9555 | screen_failed | S2 -5326694 % S4 -17233421 % S6 -8066772 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | d3c7865cc826 | screen_failed | S2 -19 % S4 -60 % S6 -419 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 262be6513564 | screen_failed | S2 -3113473 % S4 -10072999 % S6 -5265036 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 5f325c355a03 | screen_failed | S2 -486470 % S4 -1573867 % S6 -753207 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 15925823ddd1 | screen_failed | S2 -3791557 % S4 -12266802 % S6 -5823628 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | e7967be64529 | screen_failed | S2 -36835 % S4 -119173 % S6 -54577 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | b58dbd09d274 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 7d9444173075 | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 831a8cf79a7a | screen_failed | S2 -143315 % S4 -463667 % S6 -222114 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 9fc1de1087ff | screen_failed | S2 -4167259 % S4 -13482309 % S6 -6128474 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | d585cbdbd84a | screen_failed | S2 -17078 % S4 -55254 % S6 -25115 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 77bc122f1fbd | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 30797a65d51e | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | f3072d6e2464 | screen_failed | S2 -501 % S4 -1621 % S6 -737 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | eb90937ee090 | screen_failed | S2 -536 % S4 -1732 % S6 -810 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | d726434a2720 | screen_failed | S2 -4113642 % S4 -13308842 % S6 -6506136 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 4c75b6a3510d | screen_failed | S2 -56660 % S4 -183121 % S6 -84002 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 5b927c838746 | screen_failed | S2 -6251 % S4 -20225 % S6 -9193 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 72734faa387c | screen_failed | S2 -5952 % S4 -19244 % S6 -8751 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 6afeb6f3d1e4 | screen_failed | S2 -1043 % S4 -3374 % S6 -1533 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | ab6c9e376c60 | screen_failed | S2 -1647 % S4 -5325 % S6 -2422 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | acb61f7c2669 | screen_failed | S2 -208 % S4 -672 % S6 -547 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 3795e2a982b8 | screen_failed | S2 -3517422 % S4 -11379896 % S6 -5420274 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 75749137cb14 | screen_failed | S2 -2 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 18e9ac354ef9 | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | ca6122f73e85 | screen_failed | S2 -6710287 % S4 -21709751 % S6 -9868069 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | 2331d9af585a | screen_failed | S2 -4087011 % S4 -13222684 % S6 -6295831 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | d129a4382322 | screen_failed | S2 -6453621 % S4 -20879364 % S6 -9490620 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 4645f37c751f | screen_failed | S2 -4117511 % S4 -13321357 % S6 -6342501 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 45d89453972d | screen_failed | S2 -6282543 % S4 -20325874 % S6 -9239063 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | a123ba339c01 | screen_failed | S2 -191 % S4 -618 % S6 -298 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | e604eb69cc09 | screen_failed | S2 -434 % S4 -1403 % S6 -646 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 56caa8064eac | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 20f6c45bfdc2 | screen_failed | S2 -285 % S4 -921 % S6 -419 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | 795cdcc569d4 | screen_failed | S2 -4831730 % S4 -15632062 % S6 -7105960 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | db0410a182b5 | screen_failed | S2 -237 % S4 -751 % S6 -344 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | c746d5d52373 | screen_failed | S2 -188 % S4 -609 % S6 -274 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | ea95fb511092 | screen_failed | S2 -6558194 % S4 -21217689 % S6 -9644416 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 2eb250a2e980 | screen_failed | S2 -3971258 % S4 -12848188 % S6 -6127043 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | a1911b08e0fc | screen_failed | S2 -5545561 % S4 -17941522 % S6 -8410689 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 1aced13580ca | screen_failed | S2 -247 % S4 -785 % S6 -770 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 68cfe12de3db | screen_failed | S2 -6219521 % S4 -20121978 % S6 -9146387 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | eaed0e235107 | screen_failed | S2 -4938105 % S4 -15976221 % S6 -7262389 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 0d763933f503 | screen_failed | S2 -13745 % S4 -44470 % S6 -20214 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | a361111d1d05 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | a10baacc422b | screen_failed | S2 -191 % S4 -618 % S6 -299 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 57a373fdbc94 | screen_failed | S2 -5871357 % S4 -18995566 % S6 -8634348 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 340a6f6ed2ad | screen_failed | S2 -2440760 % S4 -7896579 % S6 -3711957 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 7ad36e35d1a7 | evaluated | S2 5588 % S4 18080 % S6 8096 % | c0001 | 0/6 | -30.00 | sim_failed |
| 73 | 2 | random-218 | new_topology | 890548539ff5 | screen_failed | S2 -230 % S4 -743 % S6 -702 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | a8816af7a8da | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | ff09e16eb920 | screen_failed | S2 -192 % S4 -622 % S6 -283 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 646dc9b97c77 | screen_failed | S2 -3278601 % S4 -10607239 % S6 -5049644 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 4b5c50fc3811 | screen_failed | S2 -2130688 % S4 -6893405 % S6 -3511827 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | 196b289117c2 | screen_failed | S2 -1320 % S4 -4283 % S6 -1976 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | a6a044dd0ae8 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | e6bb42bbed4b | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 21555bb19c95 | screen_failed | S2 -6698559 % S4 -21671810 % S6 -9850823 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 4e8706608fbc | screen_failed | S2 -6294103 % S4 -20363275 % S6 -9256034 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 0a241930b3ca | screen_failed | S2 -617771 % S4 -1998678 % S6 -935556 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | a6f251ec8299 | screen_failed | S2 -5345320 % S4 -17293688 % S6 -8094988 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 955b490393be | screen_failed | S2 -6004989 % S4 -19427905 % S6 -8830873 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | c5e3b437a3c3 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | ee2017c37069 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 754485e3a94c | screen_failed | S2 -3201953 % S4 -10359298 % S6 -4873960 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | ed9f986fc64d | screen_failed | S2 -2850813 % S4 -9223217 % S6 -4340896 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | f4df42b8e21f | screen_failed | S2 -6608500 % S4 -21380441 % S6 -9718382 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | 7b914ff59891 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | 752bbebdcee5 | screen_failed | S2 -5211822 % S4 -16861777 % S6 -7893148 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 6ac0a580dc98 | screen_failed | S2 -485266 % S4 -1569980 % S6 -713627 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 76b49915a82d | screen_failed | S2 -1386 % S4 -4478 % S6 -2039 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | ceb654edd90c | screen_failed | S2 -4666212 % S4 -15096569 % S6 -7068186 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | b7188197ba3f | screen_failed | S2 -3220448 % S4 -10419097 % S6 -4902015 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 0f844d6e8a93 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 12df97c9458d | screen_failed | S2 -7061 % S4 -22845 % S6 -11375 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | 423a9c25338e | screen_failed | S2 -5191261 % S4 -16795257 % S6 -7862008 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 60ad9aecea33 | screen_failed | S2 -4499 % S4 -14556 % S6 -6931 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | 66793e567a2b | screen_failed | S2 -3909085 % S4 -12647045 % S6 -6022370 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 1d4e4df80225 | screen_failed | S2 -6116927 % S4 -19790057 % S6 -9008092 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | f17241d3fd16 | screen_failed | S2 -22333 % S4 -72182 % S6 -35992 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 3e8d3a298d02 | screen_failed | S2 -525 % S4 -1698 % S6 -787 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | 16af6daf72b6 | screen_failed | S2 -747 % S4 -2253 % S6 -1078 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

2 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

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
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |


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
| search | S1 | vout_min | 0.56 | >= 1.8 | -0.69 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.558 | >= 1.8 | -0.69 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | settled | 0.0449 | <= 0.02 | -1.24 |
| search | S4 | vout_min | 0.334 | >= 1.8 | -0.81 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 0.573 | >= 1.8 | -0.68 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 0.459 | >= 1.8 | -0.75 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.447 | >= 1.8 | -0.75 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 0.716 | >= 1.8 | -0.60 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | settled | 0.0539 | <= 0.02 | -1.69 |
| heldout | H4 | vout_min | 0.438 | >= 1.8 | -0.76 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2396 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3170 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14602 s |
| simulation wall time | 2394 s |
| screening simulations | 2994 |
| screening wall time | 2106 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 250 / 0 / 0 |
| structures / passed the screen | 250 / 1 |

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
