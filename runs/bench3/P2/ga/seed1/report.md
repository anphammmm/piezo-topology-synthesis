# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/ga/seed1`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 36d6b731633b | screen_failed | S2 -977835 % S4 -4595826 % S6 -2151238 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -14 % S4 -63 % S6 -30 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 4567f2867b9e | screen_failed | S2 -958632 % S4 -4505569 % S6 -2108990 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | aa9f35c45f32 | screen_failed | S2 -1976 % S4 -9281 % S6 -4453 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 8fc2e9b5522e | screen_failed | S2 -825232 % S4 -3878589 % S6 -1855452 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | bd86e4d36df0 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | ec83d0f815c5 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 98974729c58a | screen_failed | S2 -117 % S4 -552 % S6 -258 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 628c13f000d7 | screen_failed | S2 -794477 % S4 -3734042 % S6 -1770376 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 7936cf66bc14 | screen_failed | S2 -178176 % S4 -837430 % S6 -397676 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | f26ff7d62e5d | screen_failed | S2 15 % S4 -70 % S6 -35 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | a4140c47eb99 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 8161b852bae4 | screen_failed | S2 -821 % S4 -3852 % S6 -1893 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 3c7b20847c40 | screen_failed | S2 -461 % S4 -2035 % S6 -1004 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | c721de7854d9 | screen_failed | S2 -39901 % S4 -187529 % S6 -87852 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 23255c230331 | screen_failed | S2 -467 % S4 -2063 % S6 -1020 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 79cbd7450684 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 3f5e619bbdb6 | screen_failed | S2 -1527 % S4 -7177 % S6 -3385 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 4a61c5e6e0d0 | screen_failed | S2 -113 % S4 -406 % S6 -252 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 4afb9d71f61f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | b9533d5ce286 | screen_failed | S2 -2110 % S4 -9916 % S6 -4736 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | dfe2896dcd05 | screen_failed | S2 -30137 % S4 -141645 % S6 -66302 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | b6d7aaf0f768 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | a98aee8ec188 | screen_failed | S2 -971610 % S4 -4566566 % S6 -2137541 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 87ebd8eaadc1 | screen_failed | S2 -166685 % S4 -783418 % S6 -357518 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 48e9090a59c6 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 029b7eaa4c38 | screen_failed | S2 -11 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 35bbfc33564c | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | f1c73e3e6ddf | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 59ba6f5e5ef1 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | b621c32fb62d | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 2eb551ba92a1 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 83cec9a4e56b | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | b706b8363677 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 925b3d8f2546 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 37fe6a5e2743 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 9bb26059e17f | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 334ca4f5b0fe | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 55ec0c44a79c | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 951546f499f9 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | e6083837d6fe | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | dd35829db47c | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | c6bb046077de | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 5c8a101003a6 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 386c3a0ee1a0 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 79cc04298406 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 50b61046c7ff | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 15dcd23144c7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | d4c361399916 | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | cddd2f90436a | screen_failed | S2 -978316 % S4 -4598083 % S6 -2152294 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | f3b2549b9c77 | screen_failed | S2 -523510 % S4 -2460495 % S6 -1151721 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 94bee77fac4a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 1220a44ffa24 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 2f44fbb51c1c | screen_failed | S2 -5 % S4 -24 % S6 -12 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | ddc202db4db2 | screen_failed | S2 -401806 % S4 -1888489 % S6 -883974 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 1d94349ee210 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 5947e4270022 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 5399df496e7c | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 72fb1d91ac53 | screen_failed | S2 -21 % S4 -101 % S6 -47 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 928f15e34c4a | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | cb2526c7ed96 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | e70c5f4f2493 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 1c37e611c780 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | f22f17978463 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 077354935085 | screen_failed | S2 -975628 % S4 -4585454 % S6 -2146383 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | ff3e709b9f77 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 137af7accb8d | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | c1860f7af7bb | screen_failed | S2 -10 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | cc60118e855c | screen_failed | S2 -657895 % S4 -3092105 % S6 -1447368 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 79975d742ecb | screen_failed | S2 -10 % S4 -49 % S6 -23 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 7691bcec4127 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | cd98c177bc54 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | f0579eb2eed3 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 950d825d43af | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 7166c7cd6c81 | screen_failed | S2 4 % S4 11 % S6 8 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | e83c000f8963 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 8868286a59f4 | screen_failed | S2 -726001 % S4 -3412207 % S6 -1597203 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | eb7119ec77a2 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 40c1ee9cffcf | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | d7e23da3c5ba | screen_failed | S2 -0 % S4 -0 % S6 5 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | ced3c2b1b68d | screen_failed | S2 -11011 % S4 -51755 % S6 -24225 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 88605f283d43 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | cfbec8f85378 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 69145e5fda08 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 61f2b3d0bd65 | screen_failed | S2 -647019 % S4 -3040988 % S6 -1423441 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 09babda3eb4e | screen_failed | S2 -7196 % S4 -33822 % S6 -15831 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 543404f47484 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | c422d99b4191 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | f9874a680739 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 3c25eb6b3e4f | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | d631d54b5221 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | d66b01400544 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 9636704da7ca | screen_failed | S2 -0 % S4 -0 % S6 6 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | c8b24f7253ad | screen_failed | S2 -43 % S4 -205 % S6 -96 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 28d213170dbe | screen_failed | S2 -0 % S4 -2 % S6 -8 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 950d46326be6 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 94dbb4ca8171 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 16b796439100 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | be9bd90d06b5 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 814e1f5c0316 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | af935d86a2c2 | screen_failed | S2 -1 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 01560620895a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 5831e0fb6bdb | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 3249f2524245 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 94c84027d57d | screen_failed | S2 -17210 % S4 -80886 % S6 -37861 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | d9cd2f36417b | screen_failed | S2 -12467 % S4 -58598 % S6 -27428 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 8a390942cebf | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 87099ea649c5 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 110924d8316d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 577280ceef50 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 243306236047 | screen_failed | S2 7 % S4 23 % S6 16 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 2367aced6153 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 9f53d6c4cfab | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 6bac98a899ad | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 5f56e84ce94d | screen_failed | S2 9 % S4 29 % S6 21 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 24cbe9458058 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | ec62e558588e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | f097bc6328cb | screen_failed | S2 -198757 % S4 -934157 % S6 -426350 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | e0ccd9746adb | screen_failed | S2 7 % S4 22 % S6 15 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | cc03c391d490 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 19a7bb009413 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 13671c0fa124 | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 21908b6c4bab | screen_failed | S2 6 % S4 18 % S6 12 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 5b39e33d050b | screen_failed | S2 -841490 % S4 -3955004 % S6 -1851278 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 53893aa78c60 | screen_failed | S2 -56626 % S4 -266142 % S6 -124576 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | e25e49d254c3 | screen_failed | S2 3 % S4 8 % S6 6 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 8b2f79de1010 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | e09cdcf6418f | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 98347a4f6297 | screen_failed | S2 -14846 % S4 -69778 % S6 -32662 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | b847b5bb5f80 | screen_failed | S2 6 % S4 18 % S6 12 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 3e39c5f8dddf | screen_failed | S2 -2105 % S4 -9895 % S6 -4632 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | fd17318e2a18 | screen_failed | S2 5 % S4 16 % S6 11 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | b7a4dac3bb39 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 1d90efb04b3b | screen_failed | S2 8 % S4 23 % S6 16 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | deac28e7dcab | screen_failed | S2 9 % S4 29 % S6 20 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | c0e1ce764aed | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 2e640260b899 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 40ef8862bfaa | screen_failed | S2 9 % S4 29 % S6 19 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 85887d7936fd | screen_failed | S2 -1 % S4 -19 % S6 -0 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 769a23752e97 | screen_failed | S2 7 % S4 21 % S6 15 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | ade116ca7421 | screen_failed | S2 9 % S4 28 % S6 20 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | eccc2644024d | screen_failed | S2 7 % S4 23 % S6 16 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | a93049c36493 | screen_failed | S2 -1 % S4 -8 % S6 -2 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | bc73dd0ce589 | screen_failed | S2 3 % S4 8 % S6 6 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | c0b8de47e82c | screen_failed | S2 9 % S4 28 % S6 20 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 87275f02c924 | screen_failed | S2 -28037 % S4 -131772 % S6 -61681 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 49893844cff5 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 7cf440a44dc5 | screen_failed | S2 5 % S4 15 % S6 11 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 58a69b5ab9ec | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 16916799827a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 3e706c13e3d2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 6baaf74134c0 | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 165dfd4f0166 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | dd6e5ac52f8b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | beb23116dbb0 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 4c03be576097 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | f41ece6b5477 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 713cf6f61de1 | screen_failed | S2 6 % S4 17 % S6 12 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 68b8db038dc3 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | d287056ceb6f | screen_failed | S2 6 % S4 20 % S6 14 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 0c5c7d58c2fb | screen_failed | S2 8 % S4 24 % S6 16 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | c6d4ed958da1 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 5d82215fa7d6 | screen_failed | S2 9 % S4 26 % S6 17 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | cbde20b3a999 | screen_failed | S2 5 % S4 17 % S6 12 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | 12995c1aec9e | screen_failed | S2 9 % S4 29 % S6 21 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | 150327718624 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | fb7d8bb8a9d8 | screen_failed | S2 -2 % S4 -10 % S6 -6 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | a8bfdf48a8fc | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | a13eca8d0f7e | screen_failed | S2 9 % S4 28 % S6 18 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 26b0bd1b7afd | screen_failed | S2 -10038 % S4 -47186 % S6 -22084 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | e0d77be4a426 | screen_failed | S2 -13 % S4 -59 % S6 -28 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 41369cacfe04 | screen_failed | S2 -66169 % S4 -310993 % S6 -145571 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 6bf5855a69a1 | screen_failed | S2 -913160 % S4 -4291854 % S6 -2008953 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 26535c4811c9 | screen_failed | S2 -36 % S4 -173 % S6 -80 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | c49cfc61d2c1 | screen_failed | S2 7 % S4 23 % S6 15 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 38617f64b010 | screen_failed | S2 4 % S4 14 % S6 10 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | b6e044ae0c94 | screen_failed | S2 5 % S4 17 % S6 11 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | 6515c407e588 | screen_failed | S2 9 % S4 29 % S6 20 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | c473cfb5098a | screen_failed | S2 3 % S4 10 % S6 7 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | 2cd6feedb50f | screen_failed | S2 -31314 % S4 -147174 % S6 -68890 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | 2e64aa1e3941 | screen_failed | S2 -204017 % S4 -958883 % S6 -437110 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | d58543715b39 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 797ae121be47 | screen_failed | S2 8 % S4 25 % S6 18 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | be6bab554e58 | screen_failed | S2 4 % S4 4 % S6 8 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | a00003d1055d | screen_failed | S2 -0 % S4 -0 % S6 -3 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 74eec725cf86 | screen_failed | S2 9 % S4 27 % S6 19 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | c949f2635972 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | 0517a70b0228 | screen_failed | S2 6 % S4 19 % S6 10 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | 5dd3818d49ec | screen_failed | S2 9 % S4 28 % S6 20 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | cf65b32ef2ef | screen_failed | S2 -204018 % S4 -958884 % S6 -437111 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | 22b203756ab9 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | 48af0faff9a8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 7f25f6ca6d5b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | 1504480831c9 | screen_failed | S2 -14966 % S4 -70338 % S6 -32924 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | 68e1e980d1d6 | screen_failed | S2 -907618 % S4 -4265808 % S6 -1996760 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | 8caeef2057e8 | screen_failed | S2 9 % S4 29 % S6 19 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | 23a7471f984a | screen_failed | S2 9 % S4 28 % S6 20 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | 895b67cfc1b6 | screen_failed | S2 9 % S4 29 % S6 19 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | 235c14a17f00 | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | 2d164f5b30d0 | screen_failed | S2 8 % S4 26 % S6 17 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 27e61b97a934 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | 4cc981345169 | screen_failed | S2 -29198 % S4 -137234 % S6 -64235 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | 678f53c54d4d | screen_failed | S2 -10 % S4 -53 % S6 -23 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | a1354bdeedc5 | screen_failed | S2 -6143 % S4 -28873 % S6 -13316 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | 4b5ed807d346 | screen_failed | S2 9 % S4 29 % S6 20 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | c881da02f204 | screen_failed | S2 -18075 % S4 -84951 % S6 -39764 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | 70124788c574 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | 437a1a8c4771 | screen_failed | S2 2 % S4 -1 % S6 4 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | 4db3902ed263 | screen_failed | S2 9 % S4 28 % S6 20 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | 50818667ba8c | screen_failed | S2 9 % S4 27 % S6 19 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 77894d249dd0 | screen_failed | S2 9 % S4 29 % S6 20 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | 7111c83c1a85 | screen_failed | S2 9 % S4 28 % S6 20 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | 99be4d381caf | screen_failed | S2 9 % S4 27 % S6 16 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | 77ae05da8b84 | screen_failed | S2 8 % S4 26 % S6 18 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | a745ffe462ef | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | 96ff027f7e94 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 0c8d8c052d76 | screen_failed | S2 -962973 % S4 -4525974 % S6 -2118541 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | 602b840a304e | screen_failed | S2 -5 % S4 -23 % S6 -11 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | 648a36222658 | screen_failed | S2 7 % S4 22 % S6 14 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | 28513e2dc1b8 | screen_failed | S2 8 % S4 24 % S6 17 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | 166af7f93439 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | 75804f912ca9 | screen_failed | S2 9 % S4 29 % S6 20 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | baed40fdadb8 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | e7a47c50db80 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | 8eda9386ac9a | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | 5993eed31144 | screen_failed | S2 9 % S4 29 % S6 20 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | 45b9e71a2596 | screen_failed | S2 0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | 0e75819f779b | screen_failed | S2 -16835 % S4 -79124 % S6 -37037 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | 40445189bc04 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | 08642b8056b3 | screen_failed | S2 -5 % S4 -24 % S6 -13 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | c9cf887d658d | screen_failed | S2 -887 % S4 -4177 % S6 -1952 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | 8784c6be48e0 | screen_failed | S2 -808805 % S4 -3801385 % S6 -1802269 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | 06f35e38427f | screen_failed | S2 1 % S4 0 % S6 -33 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | 71fd32967876 | screen_failed | S2 -14574 % S4 -68498 % S6 -32618 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | 172d94227a99 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | c266dc3f82a3 | screen_failed | S2 -13127 % S4 -61696 % S6 -28879 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | a88611bd704b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | 3e9488426bda | screen_failed | S2 7 % S4 21 % S6 14 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | df3c6e0d7355 | screen_failed | S2 -944662 % S4 -4439911 % S6 -2078256 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | 50e6f01672ed | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | 1ec3a607474a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | 87a59c0ed8df | screen_failed | S2 -20148 % S4 -94699 % S6 -44326 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | 79048af7e382 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | e88b8052b866 | screen_failed | S2 -2857 % S4 -13425 % S6 -6206 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | d7388d0d014d | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | 0016e8029b7d | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | b704f06d7cd5 | screen_failed | S2 9 % S4 27 % S6 19 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | aa6afc062a65 | screen_failed | S2 9 % S4 29 % S6 21 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | 25817eea3885 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 84 | 1 | ga-250 | new_topology | a5a6e69e3e30 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |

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
| wall time | 2127 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 13259 s |
| simulation wall time | 2125 s |
| screening simulations | 3003 |
| screening wall time | 1950 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 250 / 0 / 0 |
| structures / passed the screen | 250 / 0 |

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
