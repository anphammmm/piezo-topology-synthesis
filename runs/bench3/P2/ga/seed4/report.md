# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/ga/seed4`. Stop reason: **sim_budget**. Selected design: **c0138** (ga-094).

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
| 1 | 1 | ga-001 | new_topology | 6a981fb6cee4 | screen_failed | S2 -12 % S4 -59 % S6 -63 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 5f7b4158fd68 | screen_failed | S2 -657899 % S4 -3092123 % S6 -1447377 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | c4f74146b6a9 | screen_failed | S2 -627549 % S4 -2949494 % S6 -1380612 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | a433f213b3b5 | screen_failed | S2 -821356 % S4 -3860373 % S6 -1824998 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 54d9f0280e6a | screen_failed | S2 -601523 % S4 -2827160 % S6 -1336813 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | 1a8340ab2800 | screen_failed | S2 -6848 % S4 -32184 % S6 -15068 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | f08de59953b6 | screen_failed | S2 -1999 % S4 -9397 % S6 -4400 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 1c0d63bbdc95 | screen_failed | S2 -334 % S4 -1465 % S6 -755 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | b138abbb4d19 | screen_failed | S2 -10 % S4 -49 % S6 -26 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 15f49d121b84 | screen_failed | S2 -790065 % S4 -3713306 % S6 -1760557 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | adc1e8134d6e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 3767e3ba4e2e | screen_failed | S2 -25363 % S4 -119202 % S6 -56427 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | b695fb9e0261 | screen_failed |  | - | - | - | sim_failed |
| 5 | 2 | ga-014 | new_topology | 73b9d652b8fa | screen_failed | S2 -8 % S4 -42 % S6 -18 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 7c14a33b110a | screen_failed | S2 -13 % S4 -62 % S6 -65 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 16385b4afba8 | screen_failed | S2 -612720 % S4 -2879786 % S6 -1405798 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 1dafd342fc93 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 8b30b2b93c24 | screen_failed | S2 -883543 % S4 -4152652 % S6 -1943798 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 7340e206419c | screen_failed | S2 -7 % S4 -41 % S6 -18 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | ad4ee0aebf09 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 9dc22fa1e343 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | acb3eb5e58eb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 97841f21e79b | screen_failed | S2 -22 % S4 -106 % S6 -49 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | f08e7b74e6e3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | c6c92aa4c7d6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | e813806d8304 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 06f44fbee701 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 20a83825f1ac | screen_failed | S2 -562004 % S4 -2641421 % S6 -1252838 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 302509d316e0 | screen_failed | S2 -648976 % S4 -3050188 % S6 -1427748 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 692a76739f4c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | a57404dabf57 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | e15626dd213c | screen_failed | S2 -4 % S4 -19 % S6 -9 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 3635ecbd5df0 | evaluated | S2 378 % S4 1138 % S6 833 % | c0001 | 0/6 | 2.65 | underpower / overvoltage / not_settled / ripple |
| 12 | 1 | ga-034 | new_topology | c00910099e70 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 0828d2d88485 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 050be0adfcfe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 719e05be8649 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | a4e185d452e7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 634ea0739e8d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | afc88ce34dd0 | screen_failed | S2 2 % S4 6 % S6 5 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | d0ec41fd63c4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | fe75cffea59b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | e772893e88c9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 2d69c83c5103 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 3bfab82de19a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 9f94ebd5dc16 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | dbecb26c0e3c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 3e1f4184f351 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 7777e1145a8d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 303bdbe8159c | screen_failed | S2 2 % S4 6 % S6 5 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 7699ca813fe4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 6358866deb30 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | a8c84f945bf8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 0d619029c742 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | d80380ff94cb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 8f2c00f5a128 | screen_failed | S2 -9 % S4 -46 % S6 -20 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 6d0bcebc5d59 | screen_failed | S2 4 % S4 12 % S6 10 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 4eed6be731a4 | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | c8e25c58f959 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | c23b72970e44 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 878feedb15d8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 3037069781b9 | screen_failed | S2 13 % S4 23 % S6 20 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | b6a408fea142 | screen_failed | S2 1 % S4 2 % S6 -32 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | c3c5f89a45bc | screen_failed | S2 10 % S4 19 % S6 16 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 85aef78740c9 | evaluated | S2 373 % S4 1117 % S6 823 % | c0050 | 0/6 | -0.52 | underpower / overvoltage / ripple |
| 22 | 3 | ga-066 | new_topology | 81f729d08daa | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 3836b65cb91c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | b85a77e1e4c0 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | a74689234113 | screen_failed | S2 1 % S4 4 % S6 3 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 1ed54aed8014 | screen_failed | S2 -7 % S4 -21 % S6 -11 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 8c0032e5baf5 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 6dd9519263df | screen_failed | S2 -107 % S4 -334 % S6 -257 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 111a708d8362 | screen_failed | S2 1 % S4 5 % S6 22 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 2f5990e9185c | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | f3afb35ca229 | evaluated | S2 371 % S4 1091 % S6 829 % | c0075 | 0/6 | -2.77 | underpower / overvoltage / ripple |
| 26 | 1 | ga-076 | new_topology | b22f0a8e59a6 | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | b3ebfc5ae642 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 821626eecd9b | screen_failed | S2 9 % S4 19 % S6 16 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 9e2e2bb90bfd | evaluated | S2 396 % S4 1207 % S6 866 % | c0092 | 0/6 | 3.60 | underpower / overvoltage / ripple |
| 27 | 2 | ga-080 | new_topology | 11a47dcc0bc3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 7fefab82af48 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | d4cd6d8372dc | evaluated | S2 385 % S4 1154 % S6 850 % | c0101 | 0/6 | -15.65 | underpower / ripple |
| 28 | 2 | ga-083 | new_topology | d23efc53397c | screen_failed | S2 4 % S4 12 % S6 10 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 86560d57992d | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | ed970b7d092d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 001a73218eb6 | screen_failed | S2 -1 % S4 -3 % S6 -5 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 140c8e8ca424 | screen_failed | S2 -2 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 2b215d5cfd2a | screen_failed | S2 4 % S4 12 % S6 9 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | a975ea069436 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | a5adeee541d3 | evaluated | S2 344 % S4 963 % S6 765 % | c0118 | 0/6 | -2.75 | underpower / overvoltage / ripple |
| 31 | 1 | ga-091 | new_topology | ea90e7708724 | evaluated | S2 333 % S4 921 % S6 744 % | c0127 | 0/6 | -2.87 | underpower / overvoltage / ripple |
| 31 | 2 | ga-092 | new_topology | 53bd4e5c747c | evaluated | S2 352 % S4 1016 % S6 768 % | c0128 | 0/6 | -2.76 | underpower / overvoltage / ripple |
| 31 | 3 | ga-093 | new_topology | a8a0f1714cca | evaluated | S2 379 % S4 1132 % S6 839 % | c0129 | 0/6 | -2.50 | underpower / overvoltage / ripple |
| 32 | 1 | ga-094 | new_topology | 61feedccf504 | evaluated | S2 367 % S4 1104 % S6 794 % | c0138 | 0/6 | 6.73 | pinned |
| 32 | 2 | ga-095 | new_topology | ecf9c0412734 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 2a74347e697a | evaluated | S2 388 % S4 1179 % S6 851 % | c0139 | 0/6 | -2.69 | underpower / overvoltage / ripple |
| 33 | 1 | ga-097 | new_topology | 179c17ffceb1 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 49014ac28e32 | evaluated | S2 220 % S4 651 % S6 453 % | c0148 | 0/6 | 3.12 | underpower / overvoltage / ripple |
| 33 | 3 | ga-099 | new_topology | e130080dec6a | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | a952f47e6962 | evaluated | S2 357 % S4 1025 % S6 775 % | c0157 | 0/6 | -4.05 | underpower / ripple |
| 34 | 2 | ga-101 | new_topology | 435cf124f6f7 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 3f3fae85572f | screen_failed | S2 -0 % S4 -1 % S6 -4 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | c6a093c2a37c | evaluated | S2 395 % S4 1203 % S6 862 % | c0166 | 0/6 | 2.61 | underpower / overvoltage / ripple |
| 35 | 2 | ga-104 | new_topology | e720c183e428 | screen_failed | S2 -0 % S4 0 % S6 1 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 7fc7164d3a5b | screen_failed | S2 1 % S4 0 % S6 -7 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | fc13f9010534 | screen_failed | S2 -11 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 984ebe57912d | evaluated | S2 393 % S4 1195 % S6 835 % | c0175 | 0/6 | -5.32 | pinned |
| 36 | 3 | ga-108 | new_topology | 32704c6ee676 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 55b28d0de061 | evaluated | S2 119 % S4 287 % S6 257 % | c0184 | 0/6 | -10.95 | underpower / ripple |
| 37 | 2 | ga-110 | new_topology | dd54e0bd6e2f | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 3c3218590e03 | evaluated | S2 147 % S4 497 % S6 331 % | c0185 | 0/6 | 6.59 | pinned |
| 38 | 1 | ga-112 | new_topology | 87c3178c8602 | evaluated | S2 372 % S4 1093 % S6 818 % | c0194 | 0/6 | 3.62 | underpower / overvoltage / ripple |
| 38 | 2 | ga-113 | new_topology | 705339b31aff | screen_failed | S2 2 % S4 7 % S6 4 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 61a00300ad1e | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 23461e46fdd5 | evaluated | S2 376 % S4 1122 % S6 822 % | c0203 | 0/6 | 3.56 | underpower / overvoltage / ripple |
| 39 | 2 | ga-116 | new_topology | 459501e37b96 | evaluated | S2 397 % S4 1213 % S6 846 % | c0204 | 0/6 | 4.66 | underpower / overvoltage / ripple |
| 39 | 3 | ga-117 | new_topology | 55ac910d42b7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | ed80544e5ceb | evaluated | S2 163 % S4 518 % S6 361 % | c0213 | 0/6 | 6.55 | pinned |
| 40 | 2 | ga-119 | new_topology | a75987b0baa6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 896c5731f4a7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | daa41a029678 | evaluated | S2 153 % S4 498 % S6 341 % | c0222 | 0/6 | 6.51 | pinned |
| 41 | 2 | ga-122 | new_topology | 7b7a5333856c | evaluated | S2 266 % S4 809 % S6 542 % | c0223 | 0/6 | -9.40 | underpower / overvoltage / not_settled / ripple |
| 41 | 3 | ga-123 | new_topology | 0edffa6b2906 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | e0a68739d132 | evaluated | S2 399 % S4 1220 % S6 873 % | c0232 | 0/6 | 4.65 | underpower / overvoltage / ripple |
| 42 | 2 | ga-125 | new_topology | be7c1969f48f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | bba909891de8 | screen_failed | S2 2 % S4 8 % S6 4 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 59414dcbbbd9 | screen_failed | S2 -358 % S4 -1049 % S6 -790 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 21df162d5526 | evaluated | S2 338 % S4 938 % S6 757 % | c0241 | 0/6 | -4.02 | underpower / ripple |
| 43 | 3 | ga-129 | new_topology | ba04fb4a375d | screen_failed | S2 -937467 % S4 -4406131 % S6 -2062426 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-033 | 48 | 2.65 | 5.68 | c0041 | 0/6 |
| c0050 | ga-065 | 48 | -0.52 | 6.63 | c0077 | 0/6 |
| c0092 | ga-079 | 48 | 3.60 | 6.41 | c0124 | 0/6 |
| c0148 | ga-098 | 48 | 3.12 | 6.60 | c0208 | 0/6 |
| c0204 | ga-116 | 24 | 4.66 | 4.67 | c0225 | 0/6 |

242 designs evaluated on the search conditions, 25 distinct structures (excluding the reference).

## Selected design

**c0138**: ga-094 (origin llm, topology 61feedccf504)

```
C1 C n1 out 1.1e-05
C2 C pzp pzn 1.69e-08
R1 R pzn n2 8.94e+06
L1 L n1 pzn 1.17e-05
D1 D 0 pzp DSCH
D2 D pzp n2 DSI
C3 C n2 out 1.74e-05
D3 D n2 pzp DSI
L2 L 0 pzn 1e-05
R2 R pzn n2 4.12e+06
L3 L 0 pzn 1.61e-05
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.215 | 0.223 | 16 | - | 0.0211 | 14.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.211 | 0.219 | 15.4 | - | 0.0446 | 14.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 0.241 | 0.258 | 33.1 | - | 0.00584 | 33.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S4 | 0.202 | 0.208 | 11.1 | - | 0.00871 | 8.5 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.211 | 0.22 | 17 | - | 0.0135 | 11.9 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.195 | 0.202 | 15.1 | - | 0.0172 | 12.1 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.206 | 0.212 | 12.2 | - | 0.0129 | 9.95 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.218 | 0.226 | 15.4 | - | 0.0318 | 17.3 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 0.254 | 0.273 | 37.7 | - | 0.00294 | 47.8 | **FAIL** | ok | ok | **FAIL** | ok |
| H4 | 0.156 | 0.164 | 14.3 | - | 0.0162 | 10.3 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0138: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 0.215 | >= 4.5 | -0.95 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.211 | >= 4.5 | -0.95 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_min | 0.241 | >= 4.5 | -0.95 |
| search | S3 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | vout_min | 0.202 | >= 4.5 | -0.96 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 0.211 | >= 4.5 | -0.95 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 0.195 | >= 4.5 | -0.96 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.206 | >= 4.5 | -0.95 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 0.218 | >= 4.5 | -0.95 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_min | 0.254 | >= 4.5 | -0.94 |
| heldout | H3 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | vout_min | 0.156 | >= 4.5 | -0.97 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3092 s |
| model calls | 43 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19908 s |
| simulation wall time | 3090 s |
| screening simulations | 1551 |
| screening wall time | 1225 s |
| value sizing wall time | 1438 s |
| designs proposed / invalid / duplicate | 129 / 0 / 0 |
| structures / passed the screen | 129 / 25 |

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
