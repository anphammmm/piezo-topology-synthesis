# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/random/seed1`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 36d6b731633b | screen_failed | S2 -977835 % S4 -4595826 % S6 -2151238 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -14 % S4 -63 % S6 -30 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 4567f2867b9e | screen_failed | S2 -958632 % S4 -4505569 % S6 -2108990 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | aa9f35c45f32 | screen_failed | S2 -1976 % S4 -9281 % S6 -4453 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 8fc2e9b5522e | screen_failed | S2 -825232 % S4 -3878589 % S6 -1855452 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | bd86e4d36df0 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | ec83d0f815c5 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 98974729c58a | screen_failed | S2 -117 % S4 -552 % S6 -258 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 628c13f000d7 | screen_failed | S2 -794477 % S4 -3734042 % S6 -1770376 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 7936cf66bc14 | screen_failed | S2 -178176 % S4 -837430 % S6 -397676 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | f26ff7d62e5d | screen_failed | S2 15 % S4 -70 % S6 -35 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | a4140c47eb99 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 021502ecbbcc | screen_failed | S2 -7515 % S4 -35321 % S6 -16567 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 39fb9ca1518c | screen_failed | S2 -37333 % S4 -175466 % S6 -88898 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 01a2cee61aff | screen_failed | S2 -877212 % S4 -4122895 % S6 -1949270 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 01f1fe85a6cf | screen_failed | S2 -885899 % S4 -4163723 % S6 -1948977 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | c1584651c544 | screen_failed | S2 -39 % S4 -185 % S6 -86 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 2940094776f2 | screen_failed | S2 -14935 % S4 -69967 % S6 -33100 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 9c07a640b816 | screen_failed | S2 -32265 % S4 -151645 % S6 -70983 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 89f3bbdd9685 | screen_failed | S2 -1559 % S4 -7338 % S6 -3431 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | ab86ad86f7b5 | screen_failed | S2 -644385 % S4 -3028607 % S6 -1417646 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | eb1fa2e0a28d | screen_failed | S2 -8575 % S4 -40305 % S6 -19236 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | d74331e69509 | screen_failed | S2 -14437 % S4 -67862 % S6 -32340 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | e70b85b4997c | screen_failed | S2 -589412 % S4 -2770238 % S6 -1313258 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | a67b79398b56 | screen_failed | S2 -122 % S4 -573 % S6 -268 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 2f191d15af0a | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 23881326fe27 | screen_failed | S2 -77 % S4 -379 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | d932a68c39bd | screen_failed | S2 -13 % S4 -66 % S6 -30 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 0d6541f8056a | screen_failed | S2 -111 % S4 -523 % S6 -245 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | e272fd81299e | screen_failed | S2 -31 % S4 -148 % S6 -68 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | df705e39893a | screen_failed | S2 -813 % S4 -3818 % S6 -1787 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | eb80db7df3cd | screen_failed | S2 -785686 % S4 -3692724 % S6 -1728509 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 7b342d577ee7 | screen_failed | S2 -971747 % S4 -4567211 % S6 -2137906 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | fb91319dd731 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 88b7f311e143 | screen_failed | S2 -29479 % S4 -138550 % S6 -91657 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 2382fdc7323c | screen_failed | S2 -1466 % S4 -6891 % S6 -3316 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | b4f6c8a5de9d | screen_failed | S2 -11 % S4 -53 % S6 -28 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | fdce4bf5e1f5 | screen_failed | S2 -11 % S4 -54 % S6 -24 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | a104b103abd0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 7dc15470ec8f | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | e70c66a552f0 | screen_failed | S2 -856343 % S4 -4024810 % S6 -1902704 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | a1ac2e1d3213 | screen_failed | S2 -137473 % S4 -646121 % S6 -311767 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 63895dc0b198 | screen_failed | S2 -229 % S4 -1076 % S6 -511 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 9793184b3652 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 4939cb6ab7a4 | screen_failed | S2 -979036 % S4 -4601467 % S6 -2153879 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 8eb30860457c | screen_failed | S2 -8769 % S4 -41212 % S6 -19529 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 98f461baee71 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | cfb87155a817 | screen_failed | S2 -331 % S4 -1554 % S6 -727 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 3e55bc751b5d | screen_failed | S2 -973287 % S4 -4574449 % S6 -2141232 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | bca1773c0808 | screen_failed | S2 -971707 % S4 -4567024 % S6 -2137756 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 5d6588b1eb3c | screen_failed | S2 -978916 % S4 -4600905 % S6 -2153630 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 12426ea8398a | screen_failed | S2 -314517 % S4 -1478228 % S6 -699287 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 61021621d7db | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | e0133270ef78 | screen_failed | S2 -341 % S4 -1600 % S6 -846 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 528339b14570 | screen_failed | S2 -808905 % S4 -3801856 % S6 -1779600 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | c42ee0399b14 | screen_failed | S2 -9 % S4 -39 % S6 -21 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 880e7cc24a24 | screen_failed | S2 -34830 % S4 -163701 % S6 -82522 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | fd8520a737f5 | screen_failed | S2 -685430 % S4 -3221520 % S6 -1507945 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 23b023757c44 | screen_failed | S2 -839511 % S4 -3945703 % S6 -1865349 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 8b1d37dce308 | screen_failed | S2 -446 % S4 -2094 % S6 -980 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | da85ef24ea69 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | adf954b05915 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | a4704e17cb00 | screen_failed | S2 -23406 % S4 -110009 % S6 -52185 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 533ebc2eba58 | screen_failed | S2 -361 % S4 -1672 % S6 -830 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 82e076df78e0 | screen_failed | S2 -741916 % S4 -3487007 % S6 -1632216 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 6bee4622e42c | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 4162fe95320b | screen_failed | S2 -13 % S4 -59 % S6 -40 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | a69b14159291 | screen_failed | S2 -743576 % S4 -3494808 % S6 -1678644 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 57ab8040bd29 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 9fd0f53464aa | screen_failed | S2 -542339 % S4 -2548993 % S6 -1218052 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | efc637b5f7da | screen_failed |  | - | - | - | sim_failed |
| 24 | 3 | random-072 | new_topology | 37162fd7c388 | screen_failed | S2 -58 % S4 -272 % S6 -127 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 8b589d704ab9 | screen_failed | S2 -742469 % S4 -3489604 % S6 -1676247 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | fdbfaf00957a | screen_failed | S2 -972355 % S4 -4570067 % S6 -2139181 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | ddf3c1196587 | screen_failed | S2 -6 % S4 -29 % S6 -48 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 6aa02300e484 | screen_failed | S2 -978478 % S4 -4598849 % S6 -2152653 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 50981babe179 | screen_failed | S2 -712943 % S4 -3350831 % S6 -1588890 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 3b16c43204ed | screen_failed | S2 -965230 % S4 -4536579 % S6 -2123506 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 8efbae47a854 | screen_failed | S2 -12 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 73fce5669a5a | screen_failed | S2 -12 % S4 -58 % S6 -27 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | e5266f504cce | screen_failed | S2 -36 % S4 -155 % S6 -75 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 2d337656649e | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 84b562698106 | screen_failed | S2 -6472 % S4 -30330 % S6 -14680 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 2cae3ea45af9 | screen_failed | S2 -975221 % S4 -4583537 % S6 -2145485 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | eaa8e2fc9729 | screen_failed | S2 -267 % S4 -1257 % S6 -609 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 4fc7c309c172 | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 2db373123f35 | screen_failed | S2 -813630 % S4 -3824085 % S6 -1789986 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | b52f31f24b17 | screen_failed | S2 -19 % S4 -89 % S6 -78 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 6e19c0d0fe76 | screen_failed | S2 -205269 % S4 -964763 % S6 -441094 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 3aaaae9edde5 | screen_failed | S2 -172104 % S4 -808886 % S6 -369705 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 51388108c28b | screen_failed | S2 -204020 % S4 -958894 % S6 -437134 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 920f5ba04c24 | screen_failed | S2 -836454 % S4 -3931379 % S6 -1840202 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | dafb649b4c17 | screen_failed | S2 -355 % S4 -1647 % S6 -822 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 5f353d8fb65e | screen_failed | S2 -1 % S4 -7 % S6 -38 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | afdee0a7a1be | screen_failed | S2 -49228 % S4 -231410 % S6 -108387 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | c547975bc8b3 | screen_failed | S2 -859795 % S4 -4041037 % S6 -1909048 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 01eb1ea24801 | screen_failed |  | - | - | - | sim_failed |
| 33 | 2 | random-098 | new_topology | 664b66a3102f | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | bdaee0e2fcbe | screen_failed | S2 -933620 % S4 -4388013 % S6 -2053964 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | b9e2361f6498 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 56dc79dc96b5 | screen_failed | S2 -981071 % S4 -4611032 % S6 -2158355 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 558bcf20579f | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | 656716af4c32 | screen_failed | S2 -15 % S4 -68 % S6 -32 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | b83ae647987d | screen_failed | S2 -977949 % S4 -4596346 % S6 -2151487 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | c6813b1e8f4c | screen_failed | S2 -963511 % S4 -4528503 % S6 -2119725 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 12bd86ea952c | screen_failed | S2 -581974 % S4 -2735278 % S6 -1293394 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 3f7d7327d736 | screen_failed | S2 -648948 % S4 -3050056 % S6 -1427686 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | e3f503542a1d | screen_failed | S2 -170 % S4 -804 % S6 -405 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 065bcd5447af | screen_failed | S2 -151245 % S4 -710850 % S6 -342250 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | fda2936c46d1 | screen_failed | S2 -29 % S4 -136 % S6 -63 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 8f670bc194d2 | screen_failed | S2 -317 % S4 -1489 % S6 -697 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 598635ce5b56 | screen_failed | S2 -866050 % S4 -4070434 % S6 -1924237 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 946be9954627 | screen_failed | S2 -897285 % S4 -4217241 % S6 -1974028 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | b9f6c1789aea | screen_failed | S2 -763652 % S4 -3589166 % S6 -1691719 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 5d04256011d5 | screen_failed | S2 14 % S4 69 % S6 33 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 93763c74218d | screen_failed | S2 -85 % S4 -400 % S6 -190 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 5c0b4c19817c | screen_failed | S2 134 % S4 -14 % S6 190 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | adce8ddd4faf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 00c19b5f1858 | screen_failed | S2 -671984 % S4 -3158325 % S6 -1478393 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | b2e80d786695 | screen_failed | S2 -655196 % S4 -3079421 % S6 -1460300 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 0fbb75778074 | screen_failed | S2 -451290 % S4 -2121063 % S6 -1006421 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 84fe92809b22 | screen_failed | S2 -7902 % S4 -37109 % S6 -31198 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 3d12d9b507ef | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 7170c1459b51 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 495209980ce5 | screen_failed | S2 -976668 % S4 -4590339 % S6 -2148670 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | cb6172ccfceb | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | b03da098b176 | screen_failed | S2 -815347 % S4 -3832084 % S6 -1816812 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 76abc7714154 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | d591b5aa9e3e | screen_failed | S2 -28 % S4 -124 % S6 -59 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | b7e944e8f1af | screen_failed | S2 -45 % S4 -212 % S6 -99 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 69c348fb86c2 | screen_failed | S2 -951457 % S4 -4471849 % S6 -2093206 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 0cf35f0a38ca | screen_failed | S2 -138 % S4 -647 % S6 -303 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | c9073eebc6eb | screen_failed | S2 -702259 % S4 -3300622 % S6 -1574497 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 3b84ae571e6b | screen_failed |  | - | - | - | sim_failed |
| 45 | 3 | random-135 | new_topology | 8c46597c9313 | screen_failed | S2 -297 % S4 -1397 % S6 -655 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | ccccadbb33cd | screen_failed | S2 -9 % S4 -34 % S6 -18 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | e17e6803c493 | screen_failed | S2 -953 % S4 -4471 % S6 -2166 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | b87fb88637bd | screen_failed |  | - | - | - | sim_failed |
| 47 | 1 | random-139 | new_topology | ce8d6e0573db | screen_failed | S2 -985647 % S4 -4632542 % S6 -2168428 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | b33b535e064a | screen_failed | S2 -815369 % S4 -3832236 % S6 -1793813 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | cf6619dda162 | screen_failed | S2 -20 % S4 -87 % S6 -43 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 2fb6cd59d43e | screen_failed |  | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 085704c21fc2 | screen_failed | S2 -2 % S4 -11 % S6 -77 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | 92451437f8fc | screen_failed | S2 -799035 % S4 -3755465 % S6 -1786417 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 13fd6a9563c3 | screen_failed | S2 -734546 % S4 -3452365 % S6 -1628426 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 8524222d66ad | screen_failed | S2 -1 % S4 -6 % S6 -13 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 3ed227ddda99 | screen_failed |  | - | - | - | sim_failed |
| 50 | 1 | random-148 | new_topology | fc4b31ceaaad | screen_failed | S2 -207807 % S4 -976693 % S6 -447220 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 8c2a88a6783d | screen_failed | S2 -139312 % S4 -654765 % S6 -316534 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | edf0129d0bfc | screen_failed | S2 -974786 % S4 -4581493 % S6 -2144563 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 64a6ab53d5ee | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 8fc9ad485bfd | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | f9fd771b5ef0 | screen_failed | S2 -917152 % S4 -4310574 % S6 -2017738 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 29624ab5f52e | screen_failed | S2 -4245 % S4 -19953 % S6 -9551 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 2dbdf0ad0dc6 | screen_failed | S2 -5413 % S4 -25410 % S6 -25622 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 3210351aa6af | screen_failed | S2 -761320 % S4 -3578203 % S6 -1696479 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 83324e93ea15 | screen_failed | S2 -669980 % S4 -3148908 % S6 -1485328 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 85d3d5d9f1c0 | screen_failed | S2 -84477 % S4 -397042 % S6 -190262 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 80cbd2bf1fa4 | screen_failed | S2 -19023 % S4 -89401 % S6 -43553 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | d659b44e0598 | screen_failed | S2 14 % S4 -585 % S6 -76 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | eacb8e5034b4 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 458863e4063d | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | a9bf5d0fcea1 | screen_failed | S2 -1913 % S4 -9128 % S6 -4272 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 5929d9c4a5e6 | screen_failed | S2 -955927 % S4 -4492866 % S6 -2103039 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 24a616c9e4c2 | screen_failed | S2 -757222 % S4 -3558945 % S6 -1666284 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | ea198fe338d1 | screen_failed | S2 -909383 % S4 -4274100 % S6 -2003813 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | a920d4a5c314 | screen_failed | S2 -966997 % S4 -4544886 % S6 -2127395 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | b8d6c22cf151 | screen_failed | S2 -635457 % S4 -2986648 % S6 -1398006 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 7699ed2f9555 | screen_failed | S2 -887003 % S4 -4168916 % S6 -1970758 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | d3c7865cc826 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 262be6513564 | screen_failed | S2 -743633 % S4 -3495075 % S6 -1694809 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 5f325c355a03 | screen_failed | S2 -91503 % S4 -430060 % S6 -204474 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 15925823ddd1 | screen_failed | S2 -766790 % S4 -3603912 % S6 -1725363 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | e7967be64529 | screen_failed | S2 -204381 % S4 -960593 % S6 -437962 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | b58dbd09d274 | screen_failed | S2 -270 % S4 -635 % S6 -591 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 7d9444173075 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 831a8cf79a7a | screen_failed | S2 -205535 % S4 -966017 % S6 -440717 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 9fc1de1087ff | screen_failed | S2 -612832 % S4 -2880308 % S6 -1348243 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | d585cbdbd84a | screen_failed | S2 -2495 % S4 -11726 % S6 -5489 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 77bc122f1fbd | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 30797a65d51e | screen_failed | S2 -199 % S4 -1180 % S6 -610 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | f3072d6e2464 | screen_failed | S2 -178666 % S4 -839730 % S6 -382982 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | eb90937ee090 | screen_failed | S2 -79 % S4 -370 % S6 -175 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | d726434a2720 | screen_failed | S2 -804106 % S4 -3779298 % S6 -1807405 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 4c75b6a3510d | screen_failed | S2 -9014 % S4 -42373 % S6 -20008 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 5b927c838746 | screen_failed | S2 -903 % S4 -4243 % S6 -1986 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 72734faa387c | screen_failed | S2 -858 % S4 -4033 % S6 -1887 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 6afeb6f3d1e4 | screen_failed | S2 -137 % S4 -642 % S6 -301 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | ab6c9e376c60 | screen_failed | S2 -232 % S4 -1092 % S6 -515 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | acb61f7c2669 | screen_failed | S2 36 % S4 -57 % S6 7 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 3795e2a982b8 | screen_failed | S2 -697616 % S4 -3278912 % S6 -1554774 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 75749137cb14 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 18e9ac354ef9 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | ca6122f73e85 | screen_failed | S2 -986807 % S4 -4637991 % S6 -2170975 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | 2331d9af585a | screen_failed | S2 -814092 % S4 -3826232 % S6 -1814037 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | d129a4382322 | screen_failed | S2 -949061 % S4 -4460587 % S6 -2087935 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 4645f37c751f | screen_failed | S2 -820210 % S4 -3854987 % S6 -1827643 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 45d89453972d | screen_failed | S2 -923902 % S4 -4342345 % S6 -2032584 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | a123ba339c01 | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | e604eb69cc09 | screen_failed | S2 -52 % S4 -241 % S6 -114 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 56caa8064eac | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 20f6c45bfdc2 | screen_failed | S2 -204020 % S4 -958893 % S6 -437116 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | 795cdcc569d4 | screen_failed | S2 -718135 % S4 -3375234 % S6 -1593071 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | db0410a182b5 | screen_failed | S2 -20 % S4 -89 % S6 -43 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | c746d5d52373 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | ea95fb511092 | screen_failed | S2 -964439 % S4 -4532866 % S6 -2121768 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 2eb250a2e980 | screen_failed | S2 -776774 % S4 -3650838 % S6 -1732072 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | a1911b08e0fc | screen_failed | S2 -912032 % S4 -4286553 % S6 -2027767 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 1aced13580ca | screen_failed | S2 -19 % S4 -89 % S6 -78 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 68cfe12de3db | screen_failed | S2 -914634 % S4 -4298779 % S6 -2012197 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | eaed0e235107 | screen_failed | S2 -789195 % S4 -3709218 % S6 -1749136 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 0d763933f503 | screen_failed | S2 -2005 % S4 -9422 % S6 -4410 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | a361111d1d05 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | a10baacc422b | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 57a373fdbc94 | screen_failed | S2 -863433 % S4 -4058133 % S6 -1899552 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 340a6f6ed2ad | screen_failed | S2 -544955 % S4 -2561290 % S6 -1208203 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 7ad36e35d1a7 | evaluated | S2 954 % S4 4482 % S6 2097 % | c0001 | 0/6 | -19.03 | sim_failed / underpower / overvoltage / ripple |
| 73 | 2 | random-218 | new_topology | 890548539ff5 | screen_failed | S2 -15 % S4 -69 % S6 -63 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | a8816af7a8da | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | ff09e16eb920 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 646dc9b97c77 | screen_failed | S2 -652828 % S4 -3068293 % S6 -1465373 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 4b5c50fc3811 | screen_failed | S2 -655027 % S4 -3078626 % S6 -1472012 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | 196b289117c2 | screen_failed | S2 -197 % S4 -922 % S6 -433 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | a6a044dd0ae8 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | e6bb42bbed4b | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 21555bb19c95 | screen_failed | S2 -985082 % S4 -4629886 % S6 -2167181 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 4e8706608fbc | screen_failed | S2 -934054 % S4 -4390054 % S6 -2054919 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 0a241930b3ca | screen_failed | S2 -102865 % S4 -483465 % S6 -228548 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | a6f251ec8299 | screen_failed | S2 -890151 % S4 -4183706 % S6 -1977748 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 955b490393be | screen_failed | S2 -883085 % S4 -4150498 % S6 -1942788 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | c5e3b437a3c3 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | ee2017c37069 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 754485e3a94c | screen_failed | S2 -734415 % S4 -3451766 % S6 -1628139 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | ed9f986fc64d | screen_failed | S2 -651501 % S4 -3062056 % S6 -1444513 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | f4df42b8e21f | screen_failed | S2 -971838 % S4 -4567638 % S6 -2138043 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | 7b914ff59891 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | 752bbebdcee5 | screen_failed | S2 -867692 % S4 -4078153 % S6 -1927886 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 6ac0a580dc98 | screen_failed | S2 -71347 % S4 -335332 % S6 -156964 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 76b49915a82d | screen_failed | S2 -188 % S4 -882 % S6 -414 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | ceb654edd90c | screen_failed | S2 -779590 % S4 -3664073 % S6 -1744419 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | b7188197ba3f | screen_failed | S2 -738795 % S4 -3472338 % S6 -1637839 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 0f844d6e8a93 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 12df97c9458d | screen_failed | S2 -1021 % S4 -4802 % S6 -2465 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | 423a9c25338e | screen_failed | S2 -864154 % S4 -4061526 % S6 -1920047 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 60ad9aecea33 | screen_failed | S2 -835 % S4 -3923 % S6 -1862 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | 66793e567a2b | screen_failed | S2 -777674 % S4 -3655069 % S6 -1732977 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 1d4e4df80225 | screen_failed | S2 -915774 % S4 -4304136 % S6 -2025425 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | f17241d3fd16 | screen_failed | S2 -4847 % S4 -22624 % S6 -10904 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 3e8d3a298d02 | screen_failed | S2 -88 % S4 -413 % S6 -195 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | 16af6daf72b6 | screen_failed | S2 -116 % S4 -474 % S6 -244 % | - | - | - | underpower |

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
| wall time | 3657 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3170 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20931 s |
| simulation wall time | 3655 s |
| screening simulations | 2994 |
| screening wall time | 3360 s |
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
