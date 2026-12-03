# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/uct/seed5`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | c28f8349fa9c | screen_failed | S2 -268216 % S4 -1255602 % S6 -587255 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | b7c7a143a25a | screen_failed | S2 -277146 % S4 -1297280 % S6 -600866 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | d4823ad36888 | screen_failed | S2 -99 % S4 -463 % S6 -211 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 4a7eb48c4011 | screen_failed | S2 -255 % S4 -1012 % S6 -513 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | b165770c52ff | screen_failed | S2 -39 % S4 -184 % S6 -84 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | fa0820dcca41 | screen_failed | S2 -37 % S4 -158 % S6 -79 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 550f369c7e64 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | df9ea4ab296f | screen_failed | S2 -85 % S4 -396 % S6 -180 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | cbb37ea42a54 | screen_failed | S2 -332919 % S4 -1558343 % S6 -741514 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 14ed32f7745b | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | c601a8a6351a | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 3b504c2b4a7d | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 918c23b150cf | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | c8950d2a1b50 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 959c41672f84 | screen_failed | S2 -288689 % S4 -1351307 % S6 -626626 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 30b6897cc997 | screen_failed | S2 -208 % S4 -976 % S6 -452 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 7359f5e22e01 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 0bcc00fb8f0d | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 60074aea5b89 | screen_failed | S2 -11 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | a9d1f573fa76 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | d2a1bd23653a | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 92cb493952fd | screen_failed | S2 -14 % S4 -56 % S6 -42 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 0128dc1492fe | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 9768c998769b | screen_failed | S2 -406718 % S4 -1903784 % S6 -865357 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 42f335712d57 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | af8e9fb0d01a | screen_failed | S2 12 % S4 -38 % S6 8 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 1d8557763fc2 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 544b04bbef9d | screen_failed | S2 -399747 % S4 -1871156 % S6 -850525 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 5675f7f7bb19 | screen_failed | S2 -113444 % S4 -531015 % S6 -285959 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 783ba64b4d36 | screen_failed | S2 -266292 % S4 -1246472 % S6 -566776 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 6aaef1acd7d4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 748b0a7136e9 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 24768d8d4c5a | screen_failed | S2 -184 % S4 -862 % S6 -402 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 481441f648f3 | screen_failed | S2 -3 % S4 -12 % S6 -9 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | b1036a2cbead | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | ba5c3e3f1d1b | screen_failed | S2 -167943 % S4 -786115 % S6 -388897 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 8465033ecb69 | screen_failed | S2 -128 % S4 -565 % S6 -272 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 733abdc30cda | screen_failed | S2 -10 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 1472e8f4d3c9 | screen_failed | S2 -10 % S4 -49 % S6 -22 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 5d2b9cd6f415 | screen_failed | S2 -101 % S4 -474 % S6 -215 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 02fe9ea24424 | screen_failed | S2 -18 % S4 -86 % S6 -39 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 45e1fbd5f1c7 | screen_failed | S2 -29436 % S4 -137787 % S6 -62631 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | c5b86fd95b86 | screen_failed | S2 -270651 % S4 -1266877 % S6 -612243 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 66225da186fc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 806cfebd1975 | screen_failed | S2 -265313 % S4 -1241888 % S6 -575937 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | c26b4a204609 | screen_failed | S2 -321751 % S4 -1506068 % S6 -684577 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | ed22da98c385 | screen_failed | S2 -58 % S4 -273 % S6 -125 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 5b7077ceae80 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | ebca2ce1a659 | screen_failed | S2 -459796 % S4 -2152235 % S6 -978288 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 78b9397346a9 | screen_failed | S2 3 % S4 36 % S6 13 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 47dc9cfc2034 | screen_failed | S2 -5 % S4 -20 % S6 -10 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | e5c65ce6ed3f | screen_failed | S2 -263568 % S4 -1233725 % S6 -571533 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 4f3f78b6e4f1 | screen_failed | S2 -453905 % S4 -2124664 % S6 -965756 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 6724a6a8941c | screen_failed | S2 -141515 % S4 -662404 % S6 -327590 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 718b7e49bbde | screen_failed | S2 -334840 % S4 -1567338 % S6 -712426 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | f87b00d2e5e9 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 1b3983193168 | screen_failed | S2 -13 % S4 -57 % S6 -27 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 81cb9ed5aa52 | screen_failed | S2 -59747 % S4 -279664 % S6 -131120 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 9e85f3069af8 | screen_failed | S2 -10530 % S4 -49289 % S6 -22404 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | d824358f36a7 | screen_failed | S2 -246113 % S4 -1152020 % S6 -538945 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | fd9626d139eb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 18ee7ffe0b89 | screen_failed | S2 -594 % S4 -2778 % S6 -1263 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 4de7f519b671 | screen_failed | S2 -2 % S4 -11 % S6 -4 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 5b022b55c365 | screen_failed | S2 -48 % S4 -225 % S6 -102 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 8f110e5cfe99 | screen_failed | S2 -301510 % S4 -1411323 % S6 -641510 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 7359511ae6c7 | screen_failed | S2 -12 % S4 -56 % S6 -26 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 58262bc8474a | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 190d8d2d99fd | screen_failed | S2 -127503 % S4 -596824 % S6 -276983 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | b1f5b21517d5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 1396b0ba1b6b | screen_failed | S2 -20 % S4 -88 % S6 -42 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 7e3ff17fe8e4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | f02b4a5dc9b7 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 522ca0226493 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | a1264262f044 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 9c4f84cf1641 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 850a6b2ab908 | screen_failed |  | - | - | - | sim_failed |
| 26 | 2 | uct-077 | new_topology | bc782e63cc51 | screen_failed | S2 -460029 % S4 -2153329 % S6 -978786 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 51cffaa0afb2 | screen_failed |  | - | - | - | sim_failed |
| 27 | 1 | uct-079 | new_topology | ba1427aa0959 | screen_failed | S2 -183 % S4 -856 % S6 -389 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | f54cd6d20499 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | bd554c6ce7d9 | screen_failed | S2 -9 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 348bd59f988b | screen_failed | S2 -5 % S4 -25 % S6 -23 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 30a3f9ee5b27 | screen_failed | S2 -11 % S4 -54 % S6 -81 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 9f618259ccc9 | screen_failed | S2 -460389 % S4 -2155012 % S6 -979551 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 4962617616da | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | e7405c3bdcfa | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | bddff6a57f29 | screen_failed | S2 -13 % S4 -59 % S6 -27 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 13ecafa21a9e | screen_failed | S2 -364620 % S4 -1706732 % S6 -775787 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 413b2a519eda | screen_failed |  | - | - | - | sim_failed |
| 30 | 3 | uct-090 | new_topology | 76ea9164ed39 | screen_failed | S2 -420974 % S4 -1970516 % S6 -895689 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 14443aff02dc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 33fba79d9d4f | screen_failed | S2 -1 % S4 -4 % S6 -6 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 28360329cdf4 | screen_failed | S2 -39 % S4 -180 % S6 -83 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 0b7f9417b461 | screen_failed | S2 49 % S4 -44 % S6 46 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 0343bd738599 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 3392f8a59710 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 807c06904aad | screen_failed | S2 -268083 % S4 -1254857 % S6 -582375 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | d703d4b2892f | screen_failed | S2 -6292 % S4 -29454 % S6 -13388 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | acbda3e3e8d8 | screen_failed | S2 -6635 % S4 -31057 % S6 -14118 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | e53f1c22570d | screen_failed | S2 -118 % S4 -551 % S6 -250 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 3f9af985b174 | screen_failed | S2 -10 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 498fd4db4746 | screen_failed | S2 -55310 % S4 -258891 % S6 -117679 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 301f06f27e85 | screen_failed | S2 -224107 % S4 -1049010 % S6 -504306 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 74b9a199c23c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 322913aaa41d | screen_failed | S2 -224511 % S4 -1050797 % S6 -505129 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 6c332121cf22 | screen_failed | S2 -546 % S4 -2016 % S6 -1183 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 0e96125105c5 | screen_failed | S2 -51175 % S4 -239542 % S6 -128135 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | b5e8a078c28a | screen_failed | S2 -10 % S4 -49 % S6 -22 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | e0245628814a | screen_failed | S2 -2 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | ebf995fe3cbd | screen_failed | S2 -23 % S4 -113 % S6 -54 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 6c6e48f48a2d | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 229e640c78eb | screen_failed | S2 -386528 % S4 -1809280 % S6 -837674 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 8ec3f60335d0 | screen_failed | S2 -21 % S4 -94 % S6 -44 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | f4ef7e814287 | screen_failed |  | - | - | - | sim_failed |
| 39 | 1 | uct-115 | new_topology | 57e094dbf942 | screen_failed | S2 -32 % S4 -148 % S6 -68 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 5c9949fa517f | screen_failed | S2 -7179 % S4 -33602 % S6 -15820 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 9f29357888fc | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 25f12ebe2078 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 857650f04a30 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | f33e3ec6b72a | screen_failed | S2 1 % S4 6 % S6 3 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 50fa93bd0454 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 74d0fbb90cbb | screen_failed | S2 -269128 % S4 -1259749 % S6 -609203 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | f8714216497b | screen_failed | S2 -388384 % S4 -1817967 % S6 -842749 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 212ff28c51cb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 31af024df79b | screen_failed | S2 -184 % S4 -862 % S6 -391 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 64ac59eaccec | screen_failed | S2 -223762 % S4 -1047398 % S6 -490089 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | e2a8d3b66aa0 | screen_failed | S2 -433629 % S4 -2029753 % S6 -922615 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | d3e57a3d4aa9 | screen_failed | S2 -25 % S4 -116 % S6 -53 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 1f89e7121e68 | screen_failed | S2 -6 % S4 -26 % S6 -18 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | adee029f9172 | screen_failed | S2 -19 % S4 -87 % S6 -38 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 760ad2eade25 | screen_failed | S2 -5 % S4 -21 % S6 -11 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 28d62c164198 | screen_failed | S2 -52918 % S4 -247672 % S6 -112588 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 720a3fc5a428 | screen_failed | S2 -311988 % S4 -1460370 % S6 -682986 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 3e8f71ed0900 | screen_failed | S2 -9 % S4 -43 % S6 -20 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 22d261fb7b46 | screen_failed | S2 -179226 % S4 -838930 % S6 -381332 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | f08726d31fa3 | screen_failed | S2 -44 % S4 -207 % S6 -94 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | c4072edca02e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 0b1f441bda0e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 15b149d8e5cc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 8d8fae5b3ab2 | screen_failed | S2 -26 % S4 -121 % S6 -55 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 5cdeae2a4e9d | screen_failed | S2 -1 % S4 -1 % S6 11 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | b81c62fa95d1 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | a708b5ed38a1 | screen_failed | S4 -1921 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | be88b610de52 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | dc135464bb76 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 7c991d39ea8b | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 1978e71d32d8 | screen_failed | S2 -459136 % S4 -2149149 % S6 -976886 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 658329c14829 | screen_failed | S2 -11 % S4 -53 % S6 -24 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 0c7ad4f3148d | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | ac3eb08623fa | screen_failed | S2 -10213 % S4 -47805 % S6 -22268 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 31ca9118cec0 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 37ac3d56c9f8 | screen_failed | S2 -320 % S4 -1498 % S6 -684 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | c07131a76440 | screen_failed | S2 -10 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | c43f25c9fad3 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | cc3c616f453f | screen_failed | S2 -7449 % S4 -34867 % S6 -15848 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | bffbdd709121 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 74579ae569ec | screen_failed | S2 -265 % S4 -1234 % S6 -563 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 01dbb849574d | screen_failed | S2 -368425 % S4 -1724559 % S6 -783885 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | b435f2edaab0 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 2a08cceb8b4c | screen_failed | S2 -325432 % S4 -1523297 % S6 -692408 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | eb68ba96346b | screen_failed | S2 -59 % S4 -274 % S6 -124 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 762958384df9 | screen_failed | S2 -263951 % S4 -1235515 % S6 -597507 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | f22c63de7bad | screen_failed | S2 -460010 % S4 -2153236 % S6 -978744 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 516f6f366bac | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 9cf933773410 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 2918d3f4c33e | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | fbb9fdf1108a | screen_failed | S2 -406 % S4 -1834 % S6 -916 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | fbabf1e275eb | screen_failed | S2 -4795 % S4 -22445 % S6 -10478 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | da75ab670fcb | screen_failed | S2 -372 % S4 -1729 % S6 -816 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | ec9a51b0fb5b | screen_failed | S2 -194347 % S4 -909708 % S6 -413504 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 93f049ac25ed | screen_failed | S2 -98 % S4 -293 % S6 -183 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 30f285457167 | evaluated | S2 150 % S4 299 % S6 250 % | c0001 | 0/6 | -2.50 | overvoltage / ripple |
| 58 | 2 | uct-173 | new_topology | 134276a2e61a | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 4f2e00a2c33d | screen_failed | S2 -451143 % S4 -2111735 % S6 -959880 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | d7e918e45840 | screen_failed |  | - | - | - | sim_failed |
| 59 | 2 | uct-176 | new_topology | ccc7bbeb8bcf | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 56eab3de35bc | screen_failed | S2 -6229 % S4 -29159 % S6 -13254 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 717b152e175d | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 41fefc6886f7 | screen_failed | S2 -15 % S4 -65 % S6 -30 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | f42ef2da8b10 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 78731921ca42 | screen_failed | S2 -9 % S4 -44 % S6 -19 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 7304fb0836eb | screen_failed | S2 -340667 % S4 -1594613 % S6 -724821 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 65b79f69e7d0 | evaluated | S2 189 % S4 329 % S6 334 % | c0002 | 0/6 | 7.37 | underpower / ripple |
| 62 | 1 | uct-184 | new_topology | ac06ab572bd6 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | cf03d9d28387 | screen_failed | S2 -81 % S4 -382 % S6 -175 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | b368d5b5b0dc | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 6de6276361c0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 5e5b878eed42 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | bd1a2b131c1e | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 27ecdd465e97 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 51506dfbf413 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | fd08992ba7e5 | screen_failed | S2 -431512 % S4 -2019844 % S6 -918155 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 861c430f37c9 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 0b691c3a4147 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 186c59f6b493 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | f611b2d8f659 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 2aef74b5e786 | screen_failed | S2 -4741 % S4 -22181 % S6 -10061 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | bd80ac2ca158 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 25c4305ba5ba | screen_failed | S2 -10 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 86318089e44d | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | e321f7045b93 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 76ba9926e456 | screen_failed | S2 -5 % S4 -20 % S6 -10 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 9f9c92e56ef0 | screen_failed | S2 -419054 % S4 -1961529 % S6 -891604 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | 127f4e468a8e | screen_failed | S2 -332865 % S4 -1558077 % S6 -741423 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 3417676651bb | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | f78247067fe3 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 0fcfe0398adf | screen_failed | S2 -166 % S4 -772 % S6 -410 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 7f0f247fe829 | screen_failed | S2 -5 % S4 -20 % S6 -11 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 8bfdd6fd35fe | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 0fad6ee26fe8 | screen_failed | S2 -95 % S4 -361 % S6 -187 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | cba98b93c1a7 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 7478edf8dfc9 | screen_failed | S2 -795 % S4 -3720 % S6 -1692 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 1e3e367c7565 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 394334bd9337 | screen_failed | S2 -320922 % S4 -1502186 % S6 -702401 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 65123fe6a4f3 | screen_failed | S2 -12 % S4 -55 % S6 -24 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 3a893da88a8e | screen_failed | S2 -399 % S4 -1866 % S6 -876 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | c798b99294de | screen_failed | S2 -17 % S4 -79 % S6 -64 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 69e289dda4b4 | screen_failed | S2 -4023 % S4 -18825 % S6 -8795 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 60dce538cc1f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | b944dc91f270 | screen_failed | S2 -304504 % S4 -1425340 % S6 -647883 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 4abce5cc64bb | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 18d111c8f67a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 116c78146abc | screen_failed | S2 -113 % S4 -529 % S6 -240 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 68c54b0aee05 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 78daf0a5acc6 | screen_failed | S2 -459665 % S4 -2151625 % S6 -978011 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | be4cfb9423eb | screen_failed | S2 5 % S4 13 % S6 11 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 3b52abe98189 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | uct-183 | 48 | 7.37 | 7.37 | c0003 | 0/6 |

51 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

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
| wall time | 2808 s |
| model calls | 76 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3170 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17040 s |
| simulation wall time | 2805 s |
| screening simulations | 2700 |
| screening wall time | 2316 s |
| value sizing wall time | 299 s |
| designs proposed / invalid / duplicate | 227 / 0 / 0 |
| structures / passed the screen | 227 / 2 |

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
