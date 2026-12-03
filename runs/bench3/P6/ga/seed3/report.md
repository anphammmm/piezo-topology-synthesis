# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/ga/seed3`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | b466296f34ac | screen_failed | S2 -379111 % S4 -1774564 % S6 -822579 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -460936 % S4 -2157571 % S6 -980714 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | a6b341814b25 | screen_failed | S2 -326145 % S4 -1526636 % S6 -693925 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 25be12f6cbcb | screen_failed | S2 -18 % S4 -83 % S6 -38 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | c641a232004f | screen_failed | S2 -438259 % S4 -2051424 % S6 -932465 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | a47f4597007f | screen_failed | S2 -357009 % S4 -1671103 % S6 -759592 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 413552cb3f88 | screen_failed | S2 -8425 % S4 -39436 % S6 -17925 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | be27ee7fb590 | screen_failed | S2 -309211 % S4 -1447368 % S6 -657895 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 5204d2b556bf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | ef7e75da4679 | screen_failed |  | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | fdb7513c29e8 | screen_failed | S2 -251 % S4 -1173 % S6 -539 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | afe647364fb7 | screen_failed | S2 -224322 % S4 -1050018 % S6 -504809 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 0084f79f30ca | screen_failed | S2 -34 % S4 -158 % S6 -101 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 29ace6d03bf1 | screen_failed | S2 -5231 % S4 -24488 % S6 -11131 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | b9f462db1c77 | screen_failed | S2 -445924 % S4 -2087303 % S6 -948774 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 8d65a5e1446b | screen_failed | S2 -136 % S4 -635 % S6 -298 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 3ad11839d638 | screen_failed | S2 -128 % S4 -599 % S6 -272 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | eb0e51b5b9ea | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 47ca70d82c63 | screen_failed | S2 -250189 % S4 -1171095 % S6 -547854 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | d77dfe9df867 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 33d7f836e45b | screen_failed | S2 -21 % S4 -97 % S6 -44 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 0e7b7c0e31ee | screen_failed | S4 -1008 % S6 -458 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 8a8064eb9dd8 | screen_failed | S2 -1810 % S4 -8474 % S6 -3852 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 17382f64476c | screen_failed | S2 -29 % S4 -136 % S6 -63 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 6a2bf0c65629 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 161c3975b487 | screen_failed | S2 -30 % S4 -140 % S6 -64 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 8077175d71ea | screen_failed | S2 -34 % S4 -159 % S6 -73 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 69fa3e1d5df2 | screen_failed | S2 -31 % S4 -144 % S6 -66 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | f8c7c68b03c3 | screen_failed | S2 -380797 % S4 -1782452 % S6 -810210 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 6c0dbe916d25 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | af867e0a653e | screen_failed | S2 -45 % S4 -209 % S6 -97 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 2f1faaa4ae1b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 8c17c2f72699 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 90494e0e6f04 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | b724dd8a6ef4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 980df09e409f | screen_failed | S2 -19 % S4 -89 % S6 -41 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | c39c26b1ad89 | screen_failed | S2 -18 % S4 -83 % S6 -38 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 337b2afc1309 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 5a43d78c00f1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 811fbe37ba3b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 068e273b8c72 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 0a96cda7d025 | screen_failed | S2 -605 % S4 -2833 % S6 -1289 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 80f83b880f3d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 28d6b1cee8b1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 378e7ac43adf | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | b34d55943656 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 34e1601d91ba | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 8f05c3cb95c0 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 86921c7f2885 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 4f6c22238bc4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | e0eaf27d809b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | b268b7b8381a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 46ad76f5b49d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 10d0d5b32732 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 6bf8904a414d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | e23c45b7e134 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | ebcc6d79ddf8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 47cb67cb810d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | d8fd065ca816 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | d6c2c4b4eb6f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 51342fc7e88c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 4f41da1a754e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | c711e446a830 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | ce9f9d6a02c6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 5010653d2b54 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 6c7d9cd6a083 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 814e557d0408 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | f6b72921db6a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 35c963219531 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 663e44b3ece4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 73c5f284d4cb | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 16e0595232a1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 66c12df92026 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 4612b9ae1fe9 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 0f9360f73d74 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 10cc0e9ed5ed | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 0d8831aa3cf0 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | eeedc53b68b6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | b93cb25cec47 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 6b1aa20faf1b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 1b60a09f26e4 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 57a857174e1c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | d83c146ec1bd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 0c3c56e2d72c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 89c55093c58b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 3607ceca4220 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 9f07b87c291a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | c38a0cdd4e19 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | e54e6b3209de | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 103b8a3e0409 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 776c4c880d2e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | a6ce8d506838 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 29c6925dfd55 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 602aabe1ec1b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 94adfa2a7310 | screen_failed | S2 -9 % S4 -44 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 20b8c13885fa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 0386de57a89b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | be98091c91ab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | da9e356fbf40 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 42e7c88a72bf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 651f3a06fc44 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 157cbae9e838 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | f7e951ef1e7c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 800408ac2da4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 0b527ecefeaa | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 466e060b07da | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 83af65728cb9 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 03f03a775c83 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 083bac7251c9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 39cf5fbd18a3 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 7e3989c3b439 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | aff99869394a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | dfbee70b405a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | d07994d568d9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 924f9aa5bdf8 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 834ca3c5dc23 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | b7babf320a41 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | d2e4c731a44f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | f03106b47955 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 3eaa5b5bffb2 | screen_failed | S2 -165445 % S4 -774425 % S6 -382887 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | d0809d6dd141 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 8c2dc5488dc2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 197ecac9f4c5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | b9e5db8d611c | screen_failed | S2 -2 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 87712ddb06da | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 031b49a29502 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 921c4f29c64f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | a9f8ebb0f898 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | c143ddca5c75 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 97e0173ed918 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 3e81670f3c13 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 0940af85522f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 71738622bf31 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | e24d639c080a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 5ed00abf8f8f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 7cab71a92f48 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 1208c357cff6 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 63d0c272a844 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 4ff3ffdaa8c5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 14637bf8058a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | cc429bed8a34 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | d5a9b2477a66 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | e25a7a7cffbc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 6c5191a8a39d | screen_failed | S2 -351439 % S4 -1645033 % S6 -747742 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | bdfc7d41b99c | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | e236dcb31044 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | d6c6a31dabae | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 77fdf4591b09 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 7843b687c51b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 693102e4bc34 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 1cca60968df8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 1c2914d22fb5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 6cbf04ea4008 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 3e8cfb7c88f8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | e07fe81a493d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 9d3a821cee22 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 2068a9cfd375 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 91c65baa8604 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 14454311cbcc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | cffbe92e17e3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 472283a44238 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 657eb144c04c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 77f6eaf46ac6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 6790ec4f0736 | screen_failed | S2 -457570 % S4 -2141818 % S6 -973554 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | fdc333170f9f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | 6f4ab17f33b5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 78a90cef9137 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 859f9fdfba85 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 3714d383ad6a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 7c2576a09a85 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | cfdc0fda4e41 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 339af5483439 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 2ca7c3062ad6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 27e10c2ce7f0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | 3ba194ff808d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | e42d3eee4fc6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | 1fd587a0b45a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | dc40f53444c8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | e2bfa3002b53 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | 1ce78f0f088c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | f82c7a715c56 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | ef2913d70b35 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | e4d380a42e79 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | aee867d7f089 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | 036e726b4ff1 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 0c3eb2248da0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | 43649cec5b3e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | 287828c8e373 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | 41b0a13287e3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 9b7f3f837aea | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | 3b1365d834fc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | c82c47acd9c4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | b792817a04bb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | a3aefd8bf6b0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | 94f0f3ad003c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | b4e0808cf7a4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | 7b81d1e4302e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | 2b3d2c25f06b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | a5bea988d3fd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | 5b571aba3ca6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 1677f4bcaa16 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | 5eb3705aa887 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | d3df0d9d37d9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | 176fc17369d7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | 4fd24394ec92 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | 4a0abb23d159 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | bc6182bc73c9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | d017727b0c14 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | bff6f03dd4f9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | 28b051e2af24 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 73620139eeb3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | 98b698e03f94 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | 63d35246fd63 | screen_failed | S2 -309211 % S4 -1447368 % S6 -657895 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | 99841e0e4987 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | bc2511898529 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | 3115bba26a2a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | f08a936d1de9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | 35d974083458 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | ab510c7118ef | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | 7cd7dc4cb060 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | 79fd1d74bbc9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | e33b60a1696e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | 7a2304acf430 | screen_failed | S2 -6 % S4 -30 % S6 -13 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | bc4db5aa3f12 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | 17ce56208482 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | da5a51ac1e75 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | 2dfc1ef7b932 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | 2d61f4fabed5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | 52eb4026cd54 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | 51420111d99f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | e6dc843276f8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | 67796178f0fb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | 71bccc3a14da | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | 31d428b187a8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | 0d6f794b37f5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | bbdebc2f1d6c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 9b210340a44b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | 1da142d91c28 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | c8983a81ce42 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | 2b6e9378db66 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | cbcb991b251c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | 016024f2b638 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | 01560620895a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | a57519aeb6d6 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | c2ad327c7983 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | 41a3c086b7cc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | 75de75916352 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | 274b2e9ba08f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | b0f5628f6ff2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 84 | 1 | ga-250 | new_topology | 26df23252118 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |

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
| S1 | 19 % |
| S2 | 31 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 19 % |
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

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2342 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15431 s |
| simulation wall time | 2340 s |
| screening simulations | 2994 |
| screening wall time | 2160 s |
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
