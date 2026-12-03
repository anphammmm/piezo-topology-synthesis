# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/sa/seed2`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -265329 % S4 -1241967 % S6 -575981 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 547a697fdb7a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -257805 % S4 -1206745 % S6 -564497 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | b52ca5d47734 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 0748e9051e39 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | f9841f2d0f32 | screen_failed | S2 -17812 % S4 -83407 % S6 -38833 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 8022dc6a7fba | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 7b54f11d859b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 51c89fce891d | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 6fa57da7ad26 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 447be04f41d9 | screen_failed | S2 -446 % S4 -2088 % S6 -949 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | ee4517e5fc9e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 9ec3c1e1c3ba | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 64245ff3ce53 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 657a070d9321 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 3338810887d4 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 32bfc38bf308 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 91a6012f64b6 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 59599ffc9a8f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 624510967dd4 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | eef197777e9c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 176ddfe1c79f | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 0545500cc296 | screen_failed | S2 1 % S4 3 % S6 3 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | d37d345a0e93 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | ec41ec5af395 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | f77f1f3e2cd4 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | c7adec4c1276 | screen_failed | S2 2 % S4 4 % S6 4 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 5e866fe1fd7f | screen_failed | S2 1 % S4 3 % S6 3 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | f941a7684695 | screen_failed | S2 -0 % S4 1 % S6 0 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | f13815b3cc5c | screen_failed | S2 2 % S4 5 % S6 5 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 8832ce26b566 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | e265c0fb50c2 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | ffd2ed64396d | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | a6f390d1a9fe | screen_failed | S2 4 % S4 8 % S6 7 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | b20b5734627c | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 69e5f2242b5b | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 7180dfe922f9 | screen_failed | S2 11 % S4 21 % S6 17 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | f15b9837ee76 | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 8c3b1903f39d | screen_failed | S2 5 % S4 12 % S6 10 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | e2395f6d33c3 | screen_failed | S2 10 % S4 19 % S6 15 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 6eee4cdb4b24 | screen_failed | S2 -3 % S4 -12 % S6 -6 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 149d90b903f4 | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 7729eb39a068 | screen_failed | S2 10 % S4 19 % S6 16 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | fcae462cc28f | screen_failed | S2 -1 % S4 -4 % S6 -5 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | b022a408f0f5 | screen_failed | S2 5 % S4 9 % S6 8 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 916fb0093564 | screen_failed | S2 2 % S4 2 % S6 2 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 830dec0b6bdb | screen_failed | S2 5 % S4 8 % S6 11 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | fa4e1146590d | screen_failed | S2 9 % S4 15 % S6 14 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 33ad6c85611c | screen_failed | S2 -3 % S4 -15 % S6 -7 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 1215f0b63efb | screen_failed | S2 3 % S4 7 % S6 6 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | e0982a512a21 | screen_failed | S2 5 % S4 11 % S6 9 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 52fae74a1de3 | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | aa211bb6d298 | screen_failed | S2 4 % S4 10 % S6 7 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 7916d7abb7f0 | screen_failed | S2 3 % S4 6 % S6 4 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | c5476761df44 | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | ea3d960bba9b | screen_failed | S2 -1 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 88e914e357ba | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 5724e3bb7b44 | screen_failed | S2 5 % S4 11 % S6 8 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 619cfc19e30c | screen_failed | S2 4 % S4 8 % S6 5 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | c721b368cf0c | screen_failed | S2 3 % S4 6 % S6 4 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 99526bdf665c | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 1cdf893fa197 | screen_failed | S2 4 % S4 10 % S6 7 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | ad544c3b44fb | screen_failed | S2 2 % S4 10 % S6 4 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 83cfac56b491 | screen_failed | S2 -1 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | f98110adf062 | screen_failed | S2 4 % S4 9 % S6 6 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | e2dab59061a3 | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 7d6aac1026a5 | screen_failed | S2 0 % S4 0 % S6 -2 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 8a0257fb20b1 | screen_failed | S2 5 % S4 12 % S6 7 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 5de50b12cd1f | screen_failed | S2 -1 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | cf8fe986605f | screen_failed | S2 4 % S4 9 % S6 5 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 33643df66f45 | screen_failed | S2 4 % S4 9 % S6 5 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 66e8a38cf261 | screen_failed | S2 4 % S4 11 % S6 7 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 99a36a39dab8 | screen_failed | S2 7 % S4 18 % S6 12 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | b9b8ce65f902 | screen_failed | S2 5 % S4 12 % S6 8 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 9430b462d6e6 | screen_failed | S2 8 % S4 19 % S6 14 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 84239ee4ff5f | screen_failed | S2 4 % S4 10 % S6 7 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 8cc872a6ca07 | screen_failed | S2 5 % S4 13 % S6 10 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 572b667cdbf1 | screen_failed | S2 1 % S4 3 % S6 -2 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | dd9dbe38b001 | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 59993d55134d | screen_failed | S2 4 % S4 10 % S6 6 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 5be745eb0fa9 | screen_failed | S2 6 % S4 15 % S6 10 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | c8664d4ac7f1 | screen_failed | S2 3 % S4 7 % S6 2 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 5c3651e5e8fa | screen_failed | S2 7 % S4 21 % S6 11 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 4fddca3462c4 | screen_failed | S2 5 % S4 15 % S6 8 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | bd470689b9c9 | screen_failed | S2 9 % S4 27 % S6 15 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | d9a47f62b5be | screen_failed | S2 -1 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | c31a9e25a35e | screen_failed | S2 5 % S4 15 % S6 6 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | b1b71e86b794 | screen_failed | S2 7 % S4 20 % S6 10 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | c1843f42d2c0 | screen_failed | S2 7 % S4 20 % S6 12 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 06be127e0ae0 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 406b22749d41 | screen_failed | S2 -0 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 1a8ceacb2121 | screen_failed | S2 7 % S4 16 % S6 12 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | d0990dcff4ae | screen_failed | S2 6 % S4 10 % S6 12 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | d9681117cd27 | screen_failed | S2 4 % S4 10 % S6 6 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | ae2375693d00 | screen_failed | S2 4 % S4 10 % S6 5 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 8519d2d6a764 | screen_failed | S2 -3 % S4 -13 % S6 -6 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | d34442ad3f9d | screen_failed | S2 -2 % S4 -7 % S6 -4 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 5114725862f4 | screen_failed | S2 7 % S4 16 % S6 13 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | e8e6cfb18cb7 | screen_failed | S2 6 % S4 15 % S6 11 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 2f4fb7947b1a | screen_failed | S2 23 % S4 105 % S6 22 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 4481c1831599 | screen_failed | S2 4 % S4 10 % S6 7 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 31ad57817861 | screen_failed | S2 5 % S4 16 % S6 6 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 4b2014c8198b | screen_failed | S2 4 % S4 10 % S6 6 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 745037fdcec9 | screen_failed | S2 3 % S4 6 % S6 6 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | e5c413dd1c6d | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 9063d0370470 | screen_failed | S2 10 % S4 18 % S6 12 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 15d4da8b7791 | screen_failed | S2 8 % S4 20 % S6 16 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | fbfdb50b199e | screen_failed | S2 6 % S4 15 % S6 84 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | aa587ff81ae6 | screen_failed | S2 4 % S4 10 % S6 7 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | cfcbe8aa5a2e | screen_failed | S2 6 % S4 15 % S6 11 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 733de830b207 | screen_failed | S2 11 % S4 217 % S6 7 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | b0c2479abf16 | screen_failed | S2 4 % S4 10 % S6 6 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 825029e98a8a | screen_failed | S2 4 % S4 10 % S6 7 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | aebbc996b899 | screen_failed | S2 6 % S4 20 % S6 54 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 2f74dce570b4 | screen_failed | S2 4 % S4 10 % S6 6 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 2fabe2c54f05 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | fdc6f3880305 | screen_failed | S2 5 % S4 73 % S6 22 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 12833d696867 | screen_failed | S2 5 % S4 12 % S6 4 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 9bb5ff859fd3 | screen_failed | S2 72 % S4 10 % S6 6 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 72307355e28b | screen_failed | S2 9 % S4 34 % S6 131 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | af5194c16dea | screen_failed | S2 4 % S4 9 % S6 3 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 52c82d163bcf | screen_failed | S2 9 % S4 27 % S6 24 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 10de4fe5c528 | screen_failed | S2 8 % S4 3 % S6 179 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 25f8963422c7 | screen_failed | S2 14 % S4 270 % S6 7 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 5a6a4d2e1bcb | screen_failed | S2 9 % S4 24 % S6 9 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 3888612e7c69 | screen_failed | S2 4 % S4 10 % S6 6 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 768a3d2eefec | screen_failed | S2 5 % S4 7 % S6 5 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 97f0601108ea | screen_failed | S2 7 % S4 16 % S6 11 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 47d9ffbf008e | screen_failed | S2 4 % S4 11 % S6 7 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | ae7cc5d3f2a9 | screen_failed | S2 34 % S4 23 % S6 9 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 35094d4e1595 | screen_failed | S2 -4 % S4 -19 % S6 -7 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 257a9b365885 | screen_failed | S2 -1 % S4 -4 % S6 -5 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | af485a635968 | screen_failed | S2 3 % S4 86 % S6 -0 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 09785c595b59 | screen_failed | S2 -0 % S4 -2 % S6 -18 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 9f29adbbd2c1 | screen_failed | S2 10 % S4 29 % S6 21 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 871e52767ad0 | screen_failed | S2 4 % S4 43 % S6 154 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 32af840a9054 | screen_failed | S2 5 % S4 13 % S6 8 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | e882cdcabaf9 | screen_failed | S2 14 % S4 26 % S6 30 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 19a0a37794c0 | screen_failed | S2 12 % S4 54 % S6 1 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | e6b494c1cc30 | screen_failed | S2 63 % S4 283 % S6 28 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 1d9ef642172f | screen_failed | S2 33 % S4 17 % S6 9 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 25ff4dd7ce9f | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 1cdb2ebc1197 | screen_failed | S2 5 % S4 19 % S6 340 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 6f0617b50667 | screen_failed | S2 4 % S4 7 % S6 4 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 6b7138ee194c | screen_failed | S2 1 % S4 3 % S6 5 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | f4fe144d9b2d | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 81cd46895f14 | screen_failed | S2 1 % S4 4 % S6 4 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 67073ae5e514 | screen_failed | S2 31 % S4 137 % S6 8 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 6e7db57d49e9 | screen_failed | S2 4 % S4 7 % S6 5 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 14a0f8da3445 | screen_failed | S2 5 % S4 211 % S6 17 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 6845170250b7 | screen_failed | S2 1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 97c4f0f6a2a4 | screen_failed | S2 -1 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 6a442cb516e9 | screen_failed | S2 13 % S4 52 % S6 3 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 59da7f8da8d6 | screen_failed | S2 3 % S4 7 % S6 3 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 4ca5d326ef4d | screen_failed | S2 3 % S4 4 % S6 8 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 359b7a6da6ed | screen_failed | S2 5 % S4 11 % S6 6 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 5723d5120f88 | screen_failed | S2 4 % S4 10 % S6 -0 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 9accf6b3029c | screen_failed | S2 5 % S4 15 % S6 5 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 3f9f198d310c | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 185609159a6a | screen_failed | S2 3 % S4 5 % S6 1 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | d9614af06bb3 | screen_failed | S2 3 % S4 5 % S6 3 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 5c00202d58bc | screen_failed | S2 28 % S4 74 % S6 5 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | d0e9e24dc370 | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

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
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 12 % |
| S2 | 19 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 6 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.0338 | <= 0.02 | -0.69 |
| search | S2 | startup | 0.474 | <= 0.4 | -0.18 |
| search | S2 | settled | 0.0236 | <= 0.02 | -0.18 |
| search | S3 | vout_max | 6.3 | <= 3.6 | -0.75 |
| search | S3 | ripple | 0.0714 | <= 0.05 | -0.43 |
| search | S3 | settled | 0.0901 | <= 0.02 | -3.50 |
| search | S4 | vout_min | 1.92 | >= 2.5 | -0.23 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0261 | <= 0.02 | -0.31 |
| search | S5 | ripple | 0.0585 | <= 0.05 | -0.17 |
| search | S5 | startup | 0.499 | <= 0.4 | -0.25 |
| search | S5 | settled | 0.0617 | <= 0.02 | -2.08 |
| search | S6 | vout_min | 2.41 | >= 2.5 | -0.03 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 2.4 | >= 2.5 | -0.04 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.031 | <= 0.02 | -0.55 |
| heldout | H2 | settled | 0.0351 | <= 0.02 | -0.76 |
| heldout | H3 | vout_max | 7.28 | <= 3.6 | -1.02 |
| heldout | H3 | ripple | 0.0821 | <= 0.05 | -0.64 |
| heldout | H3 | settled | 0.107 | <= 0.02 | -4.34 |
| heldout | H4 | vout_min | 2.29 | >= 2.5 | -0.08 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0242 | <= 0.02 | -0.21 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3843 s |
| model calls | 55 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2129 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15470 s |
| simulation wall time | 3835 s |
| screening simulations | 1959 |
| screening wall time | 3660 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 163 / 0 / 0 |
| structures / passed the screen | 163 / 0 |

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
