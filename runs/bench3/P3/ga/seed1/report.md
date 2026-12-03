# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/ga/seed1`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 36d6b731633b | screen_failed | S2 -6649282 % S4 -21512381 % S6 -9778356 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -202 % S4 -642 % S6 -292 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 4567f2867b9e | screen_failed | S2 -6518695 % S4 -21089897 % S6 -9586317 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | aa9f35c45f32 | screen_failed | S2 -13359 % S4 -42641 % S6 -20019 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 8fc2e9b5522e | screen_failed | S2 -4258155 % S4 -13776383 % S6 -6737811 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | bd86e4d36df0 | screen_failed | S2 -3 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | ec83d0f815c5 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 98974729c58a | screen_failed | S2 -912 % S4 -2950 % S6 -1341 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 628c13f000d7 | screen_failed | S2 -3991278 % S4 -12912958 % S6 -6148725 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 7936cf66bc14 | screen_failed | S2 -933365 % S4 -3019710 % S6 -1441976 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | f26ff7d62e5d | screen_failed | S2 -217 % S4 -712 % S6 -356 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | a4140c47eb99 | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 8161b852bae4 | screen_failed | S2 -5707 % S4 -18464 % S6 -9021 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 5924fff94de3 | screen_failed | S2 -3138072 % S4 -10152636 % S6 -4754989 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | d69c9367e919 | screen_failed | S2 -22497 % S4 -72786 % S6 -33034 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | a450631ec1b3 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | da60c983d5c2 | screen_failed | S2 -6521908 % S4 -21100292 % S6 -9591042 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | da15db7e46c6 | screen_failed | S2 -192 % S4 -618 % S6 -282 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 91ac67ca74eb | screen_failed | S2 26 % S4 53 % S6 36 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 8efe4d74634e | screen_failed | S2 -193 % S4 -625 % S6 -284 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 8b9bd5b17fec | screen_failed | S2 -196 % S4 -628 % S6 -287 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 013c1fd58dee | screen_failed | S2 -213 % S4 -684 % S6 -330 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 434c27a72a1b | screen_failed | S2 -253 % S4 -753 % S6 -346 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 3e467f9b1681 | screen_failed | S2 -1 % S4 -2 % S6 -6 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | d1efd9a6febe | screen_failed | S2 -2029 % S4 -6563 % S6 -2979 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 3ea8f2bcb0ad | screen_failed | S2 2 % S4 2 % S6 2 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 5c8421dc24e4 | screen_failed | S2 27 % S4 56 % S6 39 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 922d24f1b34e | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 96bf3fba9b83 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 55fca668ba53 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 3c93ec2fb908 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | eefcb5e35934 | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 1db427c7f911 | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 4f236cfd8226 | screen_failed | S2 -2 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 1695ad35208f | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 020b32dd370d | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 52e545cd6a39 | screen_failed | S2 -2 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 41308afa7888 | screen_failed | S2 29 % S4 60 % S6 42 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 177e8c6ecf0f | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 20591ea0f8a4 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 02a1a5532911 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | c9d7a74c36b1 | screen_failed | S2 -745 % S4 -2409 % S6 -1095 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | b0395110fd46 | screen_failed | S2 23 % S4 47 % S6 33 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 4b7f7e9b4dab | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 49cbc89a82f8 | screen_failed | S2 -19 % S4 -62 % S6 -49 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 6c9009acc61b | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 516a210f3de4 | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 970a959d1115 | screen_failed | S2 26 % S4 53 % S6 36 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 348b350f78b0 | screen_failed | S2 -16 % S4 -36 % S6 -22 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | a7f72cc43f0d | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 7f8b4d691814 | screen_failed | S2 -6277741 % S4 -20310338 % S6 -9231972 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 8f36120e6b8a | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | d8a631d9c1fd | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | a7f24cbfa689 | screen_failed | S2 -5678730 % S4 -18372367 % S6 -8351074 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | c62329ff40ba | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 00ddbf9bc4e2 | screen_failed | S2 29 % S4 60 % S6 41 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | d3c533c3db9b | screen_failed | S2 24 % S4 49 % S6 34 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 46ce146bcb3a | screen_failed | S2 -3255716 % S4 -10533198 % S6 -4955502 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 2a7cc56c1111 | screen_failed | S2 -1 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 316ef5f2cb09 | screen_failed | S2 2 % S4 3 % S6 3 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 7cced21eb8a2 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | b0bfe0146893 | screen_failed | S2 -2 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | b65f3281cd9e | screen_failed | S2 -11522 % S4 -37299 % S6 -16944 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 7e85e777f76f | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 5d0fd681e452 | screen_failed | S2 27 % S4 57 % S6 39 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | f9d500f4100a | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 92257f454a7b | screen_failed | S2 29 % S4 57 % S6 37 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | cd5b5d18cae8 | screen_failed | S2 28 % S4 58 % S6 41 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 05c9034dd2f3 | screen_failed | S2 28 % S4 62 % S6 -1 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 9df3aa4104ea | screen_failed | S2 25 % S4 51 % S6 35 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 0fc6634594b5 | screen_failed | S2 26 % S4 55 % S6 37 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 476b613c0ba6 | screen_failed | S2 26 % S4 53 % S6 36 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | d1f38e0b06e0 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 5568524c7470 | screen_failed | S2 26 % S4 54 % S6 37 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | f4a479626d31 | screen_failed | S2 -172 % S4 -588 % S6 -254 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 53531c046768 | screen_failed | S2 26 % S4 55 % S6 41 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | f8ce77082931 | screen_failed | S2 -809555 % S4 -2619150 % S6 -1190522 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 41afbde7dffa | screen_failed | S2 -625391 % S4 -2023353 % S6 -919692 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 83eb6175041b | screen_failed | S2 28 % S4 59 % S6 41 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | d4eafed53e54 | screen_failed | S2 16 % S4 28 % S6 22 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | c96ad458e8fc | screen_failed | S2 28 % S4 58 % S6 40 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | e4d7ca1a2da9 | screen_failed | S2 28 % S4 58 % S6 41 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | acc92d3df2bd | screen_failed | S2 30 % S4 62 % S6 43 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 511c47f3b2dc | screen_failed | S2 29 % S4 60 % S6 42 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | fca38c7e4b0e | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 2b02ca819681 | screen_failed | S2 -3218 % S4 -10412 % S6 -4733 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 4aa15346aa9a | screen_failed | S2 -6073938 % S4 -19650977 % S6 -8932261 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 4fa89c1f5bdc | screen_failed | S2 29 % S4 61 % S6 41 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 7c7b439ff17c | screen_failed | S2 29 % S4 60 % S6 42 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | b72200e2c57c | screen_failed | S2 0 % S4 -2 % S6 0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 0530329e4f59 | screen_failed | S2 21 % S4 48 % S6 -2 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | b235cf82281c | screen_failed | S2 21 % S4 44 % S6 30 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 516e1381a2a7 | screen_failed | S2 28 % S4 57 % S6 40 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | bf97eea52d79 | screen_failed | S2 14 % S4 41 % S6 -4 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | e460c5dc82f5 | screen_failed | S2 26 % S4 53 % S6 38 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 3434f60eb1b5 | screen_failed | S2 26 % S4 56 % S6 38 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | d4cb9a83e240 | screen_failed | S2 -1 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 202788b3ae92 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 8d00cae15201 | screen_failed | S2 30 % S4 62 % S6 43 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 92f8d5ab4473 | screen_failed | S2 29 % S4 58 % S6 40 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 1f80637aa23f | screen_failed | S2 -6499244 % S4 -21026968 % S6 -9557712 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 10f3d8ab5864 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 5836069a948c | screen_failed | S2 13 % S4 25 % S6 18 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | c20ef22b4088 | screen_failed | S2 28 % S4 59 % S6 41 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | f679e62c5bd9 | screen_failed | S2 -2158 % S4 -6981 % S6 -3173 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 14613f41e422 | screen_failed | S2 24 % S4 49 % S6 34 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 8a7c944ee153 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 9c3b79966a7e | screen_failed | S2 24 % S4 46 % S6 34 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | ee1d024d126f | screen_failed | S2 20 % S4 42 % S6 30 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 2bbb91e6b9e0 | screen_failed | S2 22 % S4 42 % S6 35 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 2c067fe34de9 | screen_failed | S2 -6623 % S4 -21459 % S6 -9740 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | e840aa368829 | screen_failed | S2 -0 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 224412108997 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 5e066ef22ef9 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 90af3e1be8a1 | screen_failed | S2 23 % S4 47 % S6 32 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 6e2206531357 | screen_failed | S2 -609 % S4 -1970 % S6 -895 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 9e58f843385a | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 1c34a363d19d | screen_failed | S2 -321 % S4 -1043 % S6 -488 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 5cbf92260385 | screen_failed | S2 17 % S4 34 % S6 24 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | c1b3ffc36254 | screen_failed | S2 3 % S4 -1 % S6 7 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | c912d369cfb7 | screen_failed | S2 -267 % S4 -885 % S6 -391 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | f673aeea4164 | screen_failed | S2 30 % S4 63 % S6 43 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 0c6e4f4f0f1f | screen_failed | S2 28 % S4 58 % S6 41 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 81f3ed31bd22 | screen_failed | S2 29 % S4 60 % S6 42 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | c666b42f13fa | screen_failed | S2 28 % S4 59 % S6 40 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | edcf85c9004f | screen_failed | S2 -181 % S4 -618 % S6 -267 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 9bed3a97de84 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 058022e153d1 | screen_failed | S2 22 % S4 45 % S6 32 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 67ef8f05f031 | screen_failed | S2 -312 % S4 -1037 % S6 -456 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | d460ceaeddb2 | screen_failed | S2 28 % S4 59 % S6 40 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 3ca0dcd33c67 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 0455f1dc4960 | screen_failed | S2 23 % S4 46 % S6 33 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | ae505edc13ca | screen_failed | S2 16 % S4 32 % S6 22 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 926861b2dcb0 | screen_failed | S2 29 % S4 59 % S6 24 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 017812c8041d | screen_failed | S2 24 % S4 49 % S6 33 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 8ff9be028c92 | screen_failed | S2 28 % S4 57 % S6 40 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 26fa6d44a415 | screen_failed | S2 29 % S4 62 % S6 42 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | d5c5ed5fbdf2 | screen_failed | S2 27 % S4 57 % S6 40 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 16f5d909d95a | screen_failed | S2 20 % S4 41 % S6 28 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 88cfafdc9b81 | screen_failed | S2 26 % S4 55 % S6 38 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | fd0dc05164a4 | screen_failed | S2 23 % S4 47 % S6 33 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 7c5f75c59afb | screen_failed | S2 26 % S4 55 % S6 37 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 7adce8630f27 | screen_failed | S2 25 % S4 53 % S6 36 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 53c1cb8cacbb | screen_failed | S2 29 % S4 61 % S6 42 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 2686c5abc905 | screen_failed | S2 29 % S4 59 % S6 42 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | c724fd06f61b | screen_failed | S2 -1 % S4 -5 % S6 5 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | ee0e45d3c668 | screen_failed | S2 26 % S4 55 % S6 38 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 620a091a8026 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 831d53cfa2f8 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 87951c821a26 | screen_failed | S2 28 % S4 57 % S6 40 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 82fb3e75ca26 | screen_failed | S2 26 % S4 52 % S6 36 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | bb08de91cfe9 | screen_failed | S2 -164 % S4 -560 % S6 -243 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 6c81cc303960 | screen_failed | S2 23 % S4 48 % S6 33 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 8944dbb581b3 | screen_failed | S2 29 % S4 60 % S6 41 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 5ef884292a0d | screen_failed | S2 28 % S4 59 % S6 42 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 8092da60d613 | screen_failed | S2 -2892 % S4 -9425 % S6 -4316 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 0b94c7d86ffd | screen_failed | S2 3 % S4 6 % S6 5 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 935ff98c9bdd | screen_failed | S2 -6632481 % S4 -21458025 % S6 -9753648 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | f36b96a5019b | screen_failed | S2 28 % S4 59 % S6 40 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 7017cb2fd86b | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 4ba3df8c3fff | screen_failed | S2 28 % S4 57 % S6 40 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | bb2e957ce593 | screen_failed | S2 -5849697 % S4 -18925492 % S6 -8602495 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 2bec0b62d211 | screen_failed | S2 -2085929 % S4 -6748608 % S6 -3163104 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 57d2fec6d1ff | screen_failed | S2 30 % S4 57 % S6 31 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | 8bd39e975a93 | screen_failed | S2 -2117095 % S4 -6849425 % S6 -3113375 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | e4299ee96691 | screen_failed | S2 6 % S4 13 % S6 4 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | b16195443145 | screen_failed | S2 -55 % S4 -177 % S6 -472 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 302b4ca60e5e | screen_failed | S2 25 % S4 53 % S6 36 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | bae75c32014f | screen_failed | S2 26 % S4 54 % S6 38 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 7646ceb2107a | screen_failed | S2 27 % S4 57 % S6 35 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | 404e89242555 | screen_failed | S2 -343 % S4 -1130 % S6 -496 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | cc26f8f8e25b | screen_failed | S2 9 % S4 22 % S6 37 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | b3d33e6d4605 | screen_failed | S2 11 % S4 15 % S6 22 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 4ad9cb1adbe4 | screen_failed | S2 -739 % S4 -2392 % S6 -1479 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | 0da879d51ae5 | screen_failed | S2 -238 % S4 -809 % S6 -351 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | cd2c1a0da92f | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | 4b84bb060287 | screen_failed | S2 -506 % S4 -1636 % S6 -744 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | d45d3e0549fa | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | 2e5a2725adba | screen_failed | S2 21 % S4 44 % S6 29 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | a203f82b0653 | screen_failed | S2 0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | 0f7ddcb4c97e | screen_failed | S2 29 % S4 61 % S6 42 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | 05fb7013eb9b | screen_failed | S2 14 % S4 29 % S6 21 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | dffcd20b4c26 | screen_failed | S2 -6633363 % S4 -21460880 % S6 -9754945 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | 105da328762e | screen_failed | S2 28 % S4 58 % S6 40 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | eab697116496 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | c0fa8f25b020 | screen_failed | S2 20 % S4 41 % S6 27 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | bb3819ca7b8f | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | a38a19186d44 | screen_failed | S2 -2974212 % S4 -9622450 % S6 -4373841 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | e0f61e256e42 | screen_failed | S2 27 % S4 56 % S6 39 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 68c4daf4f7ff | screen_failed | S2 27 % S4 55 % S6 38 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | 12aacc36bd22 | screen_failed | S2 26 % S4 54 % S6 38 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | ce41b7a548b1 | screen_failed | S2 -191 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 7eaee2cc6d1f | screen_failed | S2 29 % S4 60 % S6 42 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | 45061fb74715 | screen_failed | S2 29 % S4 56 % S6 4 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | 833efff6f49d | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | 6732e2ac0ac0 | screen_failed | S2 26 % S4 53 % S6 37 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | 40909b536dfe | screen_failed | S2 0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | 54787c76ff4d | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | 7105bb04a761 | screen_failed | S2 29 % S4 60 % S6 42 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | dbb0871dfeb4 | screen_failed | S2 -168 % S4 -569 % S6 -247 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 70dc397d2177 | screen_failed | S2 13 % S4 27 % S6 19 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | 05f49f0d9467 | screen_failed | S2 25 % S4 53 % S6 37 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | f59a18cb8037 | screen_failed | S2 24 % S4 46 % S6 34 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | 27d8fe68c209 | screen_failed | S2 27 % S4 57 % S6 39 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | 3b66b55f0cc0 | screen_failed | S2 1 % S4 -4 % S6 2 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | aef546e61742 | screen_failed | S2 28 % S4 59 % S6 41 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | fe66b7b362c8 | screen_failed | S2 27 % S4 56 % S6 39 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | 64838e0f962d | screen_failed | S2 29 % S4 61 % S6 43 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | abc02bc6925f | screen_failed | S2 28 % S4 53 % S6 33 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | f7a408e7fa4a | screen_failed | S2 -70 % S4 -226 % S6 -103 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 70878e773bf4 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | b8f2c0106ce9 | screen_failed | S2 -565 % S4 -1849 % S6 -831 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | 963042a91397 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | 64ff90f597b6 | screen_failed | S2 0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | ff673c00afba | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | e61ef1270be7 | screen_failed | S2 23 % S4 46 % S6 16 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 96b6ca2a64cd | screen_failed | S2 29 % S4 61 % S6 38 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | 519b2a9dba1c | screen_failed | S2 28 % S4 58 % S6 40 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | 5fe8b0dda22b | screen_failed | S2 24 % S4 49 % S6 34 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | a9710277b9e4 | screen_failed | S2 29 % S4 62 % S6 43 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | c5025cfb6ee4 | screen_failed | S2 25 % S4 52 % S6 38 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | e1cff6d76f7f | screen_failed | S2 19 % S4 40 % S6 28 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | aeb903a25295 | screen_failed | S2 18 % S4 37 % S6 25 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | 59027246654b | screen_failed | S2 -6533055 % S4 -21136355 % S6 -9607434 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | 3ebe6b6afd1b | screen_failed | S2 24 % S4 46 % S6 34 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | 666f95429144 | screen_failed | S2 -1194735 % S4 -3865320 % S6 -1756964 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | a676c3ef66bd | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | 1e56cb8dc535 | screen_failed | S2 23 % S4 49 % S6 34 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | 7fab4fea610b | screen_failed | S2 27 % S4 57 % S6 35 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | 9c730b1fa387 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | 088fb2ccae6c | screen_failed | S2 -190 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | e8a5fafcfd6d | screen_failed | S2 27 % S4 57 % S6 39 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | e24c9efdb198 | screen_failed | S2 25 % S4 47 % S6 34 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | 3dd9c389c174 | screen_failed | S2 22 % S4 46 % S6 33 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | 3052d725248f | screen_failed | S2 28 % S4 57 % S6 40 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | e40b278f4f5f | screen_failed | S2 28 % S4 58 % S6 41 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 203c57d724b7 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | 595f334853c9 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | 865abe9a4bf1 | screen_failed | S2 25 % S4 51 % S6 36 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | 6f16a1ee634b | screen_failed | S2 21 % S4 42 % S6 30 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | 4f9fa01644f2 | screen_failed | S2 30 % S4 59 % S6 46 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | 606ea341c220 | screen_failed | S2 -2830888 % S4 -9158765 % S6 -4364504 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | 9790d3dcbc42 | screen_failed | S2 27 % S4 54 % S6 40 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | e442027e24c5 | screen_failed | S2 -121424 % S4 -392844 % S6 -178565 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | b4bb655ae21e | screen_failed | S2 -2646 % S4 -8560 % S6 -3891 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | 73d6d2c23140 | screen_failed | S2 15 % S4 15 % S6 20 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | cf9b6abfc1b5 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | ed5a5180408b | screen_failed | S2 23 % S4 49 % S6 34 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | cd4b83583899 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 84 | 1 | ga-250 | new_topology | cab33138c855 | screen_failed | S2 -1061 % S4 -3433 % S6 -1560 % | - | - | - | underpower |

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
| wall time | 1795 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 11625 s |
| simulation wall time | 1793 s |
| screening simulations | 3003 |
| screening wall time | 1622 s |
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
