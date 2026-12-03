# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/ga/seed3`. Stop reason: **sim_budget**. Selected design: **c0077** (ga-138).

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
| 1 | 1 | ga-001 | new_topology | b466296f34ac | screen_failed | S2 -517643 % S4 -761240 % S6 -160228 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -666886 % S4 -980714 % S6 -196143 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | a6b341814b25 | screen_failed | S2 -471871 % S4 -693928 % S6 -138786 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 25be12f6cbcb | screen_failed | S2 -28 % S4 -40 % S6 -11 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | c641a232004f | screen_failed | S2 -634077 % S4 -932465 % S6 -186493 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | a47f4597007f | screen_failed | S2 -516523 % S4 -759593 % S6 -151919 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 413552cb3f88 | screen_failed | S2 -12194 % S4 -17933 % S6 -3587 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | be27ee7fb590 | screen_failed | S2 -447368 % S4 -657895 % S6 -131579 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 5204d2b556bf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | ef7e75da4679 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | fdb7513c29e8 | screen_failed | S2 -315 % S4 -463 % S6 -168 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | afe647364fb7 | screen_failed | S2 -218170 % S4 -320874 % S6 -77903 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 0084f79f30ca | screen_failed | S2 -47 % S4 -69 % S6 -68 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 8bf51b9acace | screen_failed | S2 -184 % S4 -270 % S6 -85 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | e019c8707729 | screen_failed | S2 -483539 % S4 -711087 % S6 -142217 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 0caa934829fb | screen_failed | S2 -21 % S4 -30 % S6 -7 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | eb0e51b5b9ea | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | b3d4bab2cacb | screen_failed | S2 -550945 % S4 -810213 % S6 -162046 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 4777ea79234c | screen_failed | S2 -40 % S4 -59 % S6 -19 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 5097bebbd392 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 005148c7014a | screen_failed | S2 -64733 % S4 -95196 % S6 -19125 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 7e0caa964813 | screen_failed | S2 -42 % S4 -62 % S6 -64 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 3468f5779025 | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | a5edc020dd30 | screen_failed | S2 -447138 % S4 -657556 % S6 -131512 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 30178a4f620e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 2f653c257386 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 027658bc5a2c | screen_failed | S2 -41 % S4 -60 % S6 -20 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 55f7b1c14be7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | aec2773ebcbb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 8279ddf6b188 | screen_failed | S2 -21 % S4 -30 % S6 -7 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 002f9aa918aa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 412219267e27 | screen_failed | S2 -665790 % S4 -979102 % S6 -195820 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | e73eb2effebf | screen_failed | S2 -548898 % S4 -807203 % S6 -161441 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | ea208aba213c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | ecadef612b30 | screen_failed | S2 -4 % S4 -5 % S6 -5 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | f51abfe96e5d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 305ff97fe8cd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 1e4d951c3e47 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 3fe49160d5fa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 882bafe3f98c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | ff7759127588 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 07fdd502d09e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 0c5bf218c0d3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | c903cf5f61d7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | cd5b353dd891 | screen_failed | S2 -442756 % S4 -651112 % S6 -144112 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 25d332f51a21 | screen_failed | S2 -515675 % S4 -758345 % S6 -151670 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 928431aeeb82 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | a773e943cc30 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 0f542dbf7292 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | ea6fc03df3e1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 3ca3ee082e9d | screen_failed | S2 -513459 % S4 -755087 % S6 -157668 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 67f2645284e9 | evaluated | S2 174 % S4 251 % S6 129 % | c0001 | 0/6 | -5.38 | underpower / ripple |
| 18 | 2 | ga-053 | new_topology | 5329f098962b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | a32bbe975019 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 8209c87cc294 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | e588ae367b02 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 57a0bd9edee7 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 856f427f8ca8 | screen_failed | S2 -296687 % S4 -436305 % S6 -105325 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | f37f5af1e036 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 70cb0315b68a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 7baf518bad15 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 7ee065b1c4b5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 062e15efd8c2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | b4459283b522 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 56268c3aad9f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 0e71b0926765 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 412246a4c4e4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 86c2bc281460 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | c1344d166bf4 | screen_failed | S2 -583764 % S4 -858477 % S6 -173650 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | aeb4c4464e4f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 1c886cd77e76 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 495e54f8b6d6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 55d75f6f7c01 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 1bcc00294bbd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 35f0219b0575 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | bb0989ec8563 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 40d6f4a3ac5d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 65d27f500942 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 63155a53500a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 289fb5bb4200 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 9f170dff0e50 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 846faee9e36a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | ded7e8f94ca5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 08c4f5496fd6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 309363e90ca9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | a57c9055b5dd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | b36ec051d404 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | fb45b4ddd81e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 69c844176732 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 73d4993b50c2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 23a85c7fc792 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 94a1a515be66 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | ad843e5e1a05 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | bd1e0b0a788f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 221c499cf0fe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 247181ef1cd9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 4356332d48c8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | c681368adeb4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 3a91cbb7ae2a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 0900d2486203 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 3dd4bcfa21e0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 79288051433e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | c24448da231e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 26a8b8067964 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 3e1267be0eae | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 8344e7033a18 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | d95a3fe2ba90 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 5de09a256ff8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 53f1da4e8a0b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | da344af5c917 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 12d5ce54c04c | evaluated | S2 155 % S4 179 % S6 98 % | c0002 | 0/6 | -10.03 | underpower / ripple |
| 38 | 1 | ga-112 | new_topology | d7d09e70d13f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | f1b5407051f3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 715a618826e0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | dade49cbfca1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | c63d1488308e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 52d4f9c2dfc3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 09800f36cf90 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 150946ffc284 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 9e3e42356394 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 466f3a81a85c | screen_failed | S2 4 % S4 5 % S6 1 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | f1fc64a22805 | screen_failed | S2 -164 % S4 -231 % S6 -97 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 453144e19c40 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 4f8816ae2587 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 7674c9ffcf60 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | b4c421bca4e6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | f8fd7af1924c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 117050f4a6f6 | screen_failed | S2 -1 % S4 -3 % S6 -0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 1447419e9c80 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 3948bf36b0fd | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 6a32f2cd73c1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 0c4760c203e2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 52dad115659a | screen_failed | S2 14 % S4 10 % S6 65 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 196eea6ddfe6 | screen_failed | S2 -1 % S4 -3 % S6 0 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 72922c620f5d | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | b942b1e7d7aa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 73d31c3d9beb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 510156a5ce86 | evaluated | S2 175 % S4 202 % S6 109 % | c0051 | 0/6 | -7.27 | underpower / not_settled / ripple |
| 47 | 1 | ga-139 | new_topology | 466d77a736cd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | a13f5e9613ad | screen_failed | S2 -34 % S4 -49 % S6 -18 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 2311dd369bdd | screen_failed | S2 29 % S4 22 % S6 65 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 978d81e4e33c | screen_failed | S2 -3 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 8b5f0a5417fb | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 544c63ae0aa3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | dd3f27b563ea | evaluated | S2 175 % S4 202 % S6 109 % | c0076 | 0/6 | -6.38 | underpower / ripple |
| 49 | 2 | ga-146 | new_topology | 2e096c779096 | screen_failed | S2 -0 % S4 -3 % S6 0 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 4c227a1c648f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | f44c9c7d29a3 | screen_failed | S2 103 % S4 87 % S6 48 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 32b0e672bf68 | screen_failed | S2 -87 % S4 -122 % S6 -51 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | ee1589f8e098 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 5a7c136c394d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | f000ce93234e | evaluated | S2 164 % S4 225 % S6 110 % | c0093 | 0/6 | -8.84 | underpower / ripple |
| 51 | 3 | ga-153 | new_topology | 936af3e88157 | screen_failed | S2 -169 % S4 -242 % S6 -6 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 0e693c0b4b33 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | c49c05d129eb | evaluated | S2 243 % S4 349 % S6 129 % | c0102 | 0/6 | -10.12 | underpower / ripple |
| 52 | 3 | ga-156 | new_topology | bd45c738c220 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | ae061bc8266e | evaluated | S2 177 % S4 205 % S6 109 % | c0111 | 0/6 | -11.07 | underpower / slow_start / not_settled / ripple |
| 53 | 2 | ga-158 | new_topology | 4a5a6b646d67 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | afa7204ae3d7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 8d2f22f205d8 | screen_failed | S2 25 % S4 33 % S6 60 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | b80a3581d1c5 | screen_failed | S2 -1 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 79510847dc2c | screen_failed | S2 -8 % S4 -12 % S6 -51 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | d58cfced4956 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 5d0e87bd13bf | screen_failed | S2 -4 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | 2a145de321db | screen_failed | S2 41 % S4 33 % S6 66 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | 2d0995538b4d | screen_failed | S2 -175 % S4 -227 % S6 -103 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 17ccbb50cdc6 | screen_failed | S2 12 % S4 8 % S6 54 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | c7867f9db196 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 4585dc62850a | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | fc75248f4861 | evaluated | S2 280 % S4 408 % S6 131 % | c0144 | 0/6 | 8.26 | pinned |
| 57 | 3 | ga-171 | new_topology | 85b099601a77 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 88d134ebeda4 | screen_failed | S2 98 % S4 83 % S6 45 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 5e218343891a | evaluated | S2 148 % S4 162 % S6 94 % | c0153 | 0/6 | -10.83 | underpower / slow_start / not_settled / ripple |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | ga-111 | 48 | -10.03 | 4.12 | c0039 | 0/6 |
| c0051 | ga-138 | 48 | -7.27 | 25.84 | c0077 | 2/6 |
| c0093 | ga-152 | 48 | -8.84 | 5.67 | c0151 | 0/6 |

154 designs evaluated on the search conditions, 9 distinct structures (excluding the reference).

## Selected design

**c0077**: ga-138 (origin size, topology 510156a5ce86)

```
C1 C 0 pzp 2.24e-05
C2 C pzp out 1.84e-06
D1 D pzp pzn DSI
C3 C 0 pzp 4.7e-05
C4 C 0 pzp 1.86e-05
R1 R 0 pzp 8.83
C5 C 0 pzp 7.89e-06
D2 D pzn out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.2 | 2.25 | 105 | 0.438 | 14.7 | 27.2 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.68 | 1.76 | 142 | - | 4.16 | 13.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 3.09 | 3.12 | 48.5 | 0.134 | 2.04 | 74 | ok | ok | ok | ok | ok |
| S4 | 1.63 | 1.7 | 135 | - | 2.65 | 10.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.93 | 1.95 | 33.5 | 0.36 | 24.9 | 40.3 | ok | ok | ok | ok | ok |
| S6 | 1.81 | 1.84 | 71.7 | 0.689 | 16.4 | 26.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.95 | 2.01 | 127 | 0.612 | 8.06 | 20 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.66 | 2.7 | 85.5 | 0.252 | 32.1 | 50.1 | ok | ok | **FAIL** | ok | **FAIL** |
| H3 | 2.98 | 3.01 | 65.6 | 0.109 | 0.886 | 100 | ok | ok | **FAIL** | ok | ok |
| H4 | 1.68 | 1.74 | 115 | - | 6.02 | 13.8 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0077: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 44 % |
| S4 | 0 % |
| S5 | 75 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | ripple | 0.105 | <= 0.05 | -1.10 |
| search | S1 | startup | 0.438 | <= 0.4 | -0.10 |
| search | S1 | settled | 0.0923 | <= 0.02 | -3.61 |
| search | S2 | vout_min | 1.68 | >= 1.8 | -0.07 |
| search | S2 | ripple | 0.142 | <= 0.05 | -1.84 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | settled | 0.134 | <= 0.02 | -5.69 |
| search | S4 | vout_min | 1.63 | >= 1.8 | -0.10 |
| search | S4 | ripple | 0.135 | <= 0.05 | -1.70 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.132 | <= 0.02 | -5.62 |
| search | S6 | ripple | 0.0717 | <= 0.05 | -0.43 |
| search | S6 | startup | 0.689 | <= 0.4 | -0.72 |
| search | S6 | settled | 0.0462 | <= 0.02 | -1.31 |
| heldout | H1 | ripple | 0.127 | <= 0.05 | -1.55 |
| heldout | H1 | startup | 0.612 | <= 0.4 | -0.53 |
| heldout | H1 | settled | 0.111 | <= 0.02 | -4.53 |
| heldout | H2 | ripple | 0.0855 | <= 0.05 | -0.71 |
| heldout | H2 | settled | 0.0667 | <= 0.02 | -2.34 |
| heldout | H3 | ripple | 0.0656 | <= 0.05 | -0.31 |
| heldout | H4 | vout_min | 1.68 | >= 1.8 | -0.07 |
| heldout | H4 | ripple | 0.115 | <= 0.05 | -1.29 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.103 | <= 0.02 | -4.16 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2612 s |
| model calls | 58 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18050 s |
| simulation wall time | 2610 s |
| screening simulations | 2079 |
| screening wall time | 1445 s |
| value sizing wall time | 914 s |
| designs proposed / invalid / duplicate | 173 / 0 / 0 |
| structures / passed the screen | 173 / 9 |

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
