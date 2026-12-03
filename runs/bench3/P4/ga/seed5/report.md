# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/ga/seed5`. Stop reason: **sim_budget**. Selected design: **c0044** (ga-128).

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
| 1 | 1 | ga-001 | new_topology | 34fcd91db293 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | ga-003 | new_topology | 98d67c240a14 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 2c54a66aa7a1 | screen_failed | S2 -663574 % S4 -975844 % S6 -195169 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 78e2ca178685 | screen_failed | S2 -23 % S4 -34 % S6 -7 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | 7148b414314b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 824325c3b451 | screen_failed | S2 -412822 % S4 -607092 % S6 -131104 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 7d27ea8a639e | screen_failed | S2 -79850 % S4 -117427 % S6 -29370 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e85a777185e8 | screen_failed | S2 -559241 % S4 -822413 % S6 -164504 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 5e40adcc20e7 | screen_failed | S2 -1367 % S4 -2011 % S6 -817 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 40c719b638d7 | screen_failed | S2 -648653 % S4 -953902 % S6 -190783 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | b295e6407191 | screen_failed | S2 -1133 % S4 -1667 % S6 -695 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 6c3fe2695275 | screen_failed | S2 -200208 % S4 -294423 % S6 -58919 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 0167a5954e88 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 296d05e330ca | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 01aa434ca593 | screen_failed | S2 -619 % S4 -911 % S6 -377 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | a0b80014277d | screen_failed | S2 -169443 % S4 -249181 % S6 -49836 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 9e597f6015dd | screen_failed | S2 -276553 % S4 -406695 % S6 -81367 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 7be34d2a5463 | screen_failed | S2 -267109 % S4 -392808 % S6 -82829 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 9f595366defb | screen_failed | S2 -1370 % S4 -2015 % S6 -818 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 2402b59f5b64 | screen_failed | S2 -358545 % S4 -527272 % S6 -105497 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | e406aabd698d | screen_failed | S2 -94 % S4 -138 % S6 -53 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 4c9ccd0d4212 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 1c7ead5f31a9 | screen_failed | S2 -4 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | abe6fe490dd9 | screen_failed | S2 1 % S4 -3 % S6 0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 77a5fa7f3d9e | screen_failed | S2 -17 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | b2b8797ec2b6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 9218d696d138 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | f122453d514e | screen_failed | S2 -546378 % S4 -803497 % S6 -160699 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | bbc4ada17073 | screen_failed | S2 0 % S4 -3 % S6 0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 65fb609941e0 | screen_failed | S2 -9 % S4 -12 % S6 -2 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 3a81a1a93739 | screen_failed | S2 0 % S4 -3 % S6 0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 0723dc808af7 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 17c5da9b3375 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 5e933e2fbe9a | screen_failed | S2 0 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 6b584ac6a244 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | ff3089bb288f | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 3165aa028ae7 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | c75dea028d45 | screen_failed | S2 -9 % S4 -11 % S6 -2 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | c8bf50701343 | screen_failed | S2 3 % S4 4 % S6 1 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | b92b3c85d70a | screen_failed | S2 -9 % S4 -11 % S6 -2 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | b6f45a6af657 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | e8353fd29a8b | screen_failed | S2 -18 % S4 -31 % S6 -5 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 16654f31b566 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | b8e9866ef65c | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | daad0828b687 | screen_failed | S2 -21 % S4 -31 % S6 -7 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 8de9f13ae66a | screen_failed | S2 -1010 % S4 -1487 % S6 -323 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 3c126b286806 | screen_failed | S2 6 % S4 6 % S6 1 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 456e1b2328f8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | ea7caddf9b52 | screen_failed | S2 5 % S4 3 % S6 2 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 4fbf0753ef4e | screen_failed | S2 -5 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 798a2f7659e7 | screen_failed | S2 5 % S4 6 % S6 1 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 6e372129873b | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | ed4aa1ad1ecd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | c84c3cf6f41c | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | e3c7e5dd7b88 | screen_failed | S2 1 % S4 -3 % S6 0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 267579f4a301 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 58549cb7d182 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 86fa7575af8a | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | b7d5f57b5c8d | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | adf9e7a383f0 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | fb4928498d11 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 705ec303e4c9 | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | d985925743e0 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 6c0a3366a658 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 6cafbd23572b | screen_failed | S2 -637981 % S4 -938207 % S6 -187641 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 14a63e69a7b0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 72503d487bd7 | screen_failed | S2 5 % S4 5 % S6 2 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 85415e27a8b4 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 5e18bd7da01f | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | fcebed459169 | screen_failed | S2 -5 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | db14c40d513b | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 98ab1e6b12f4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 3378a6e7fadb | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 2bf7ca8bcb8e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | fc8b37f7ce56 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | e08423c5b9b9 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | d7e29fa78354 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 66ef33c856c2 | screen_failed | S2 3 % S4 4 % S6 1 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 5003507af1cd | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 07edcd9247ed | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | e85dd2052cd7 | screen_failed | S2 -5 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | b292552240ba | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 97779402a311 | screen_failed | S2 3 % S4 4 % S6 1 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 960477e829aa | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 29edc087d653 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | cdb0c062a9c9 | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | c28eb0d43b89 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | a4adbe0d52e4 | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 9d2e89ffd884 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | a6d7df424ad2 | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 3757ce2d1f94 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 646177cc2304 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | b0f0f86d9cee | screen_failed | S2 5 % S4 5 % S6 1 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 6937f6f88b1c | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | a3af8cdffa2c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 1f55b90479d8 | screen_failed | S2 6 % S4 6 % S6 1 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 7ac43a031cc5 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 456e975c560e | screen_failed | S2 4 % S4 4 % S6 1 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 20b7573311d8 | screen_failed | S2 -5 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 3fe9190aa918 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 1a5a621e8479 | screen_failed | S2 6 % S4 6 % S6 1 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 8bbac9e1fd88 | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 96eefdb3c7e9 | screen_failed | S2 -5 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 4b9581bbb347 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 49638faaaac4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | fbe4b0a7a36a | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 8d182ff81116 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 2b2561b18618 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | daa1a92bc1a9 | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | f43637a175ae | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 50fabfea3b81 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | b9bd91125cee | screen_failed | S2 3 % S4 4 % S6 1 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 72248b6ed7e1 | screen_failed | S2 5 % S4 6 % S6 1 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 25db396ac4a1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 57e18ece719c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | abdaf4184279 | screen_failed | S2 -5 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 118671153d39 | screen_failed | S2 3 % S4 4 % S6 1 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | e43a5b869313 | screen_failed | S2 6 % S4 6 % S6 1 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 38f7fbb17249 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 0f66096b39e9 | screen_failed | S2 6 % S4 6 % S6 1 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 6b1faacaeb14 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | fc07fd5a0fd9 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 95938c6eae74 | screen_failed | S2 -0 % S4 -0 % S6 -4 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 4df831aaf951 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 45e6d63d755b | screen_failed | S2 4 % S4 3 % S6 -46 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 8ff3dfe94649 | screen_failed | S2 -637753 % S4 -937873 % S6 -187575 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | be6749fedb72 | evaluated | S2 260 % S4 363 % S6 158 % | c0001 | 0/6 | 15.96 | underpower / ripple |
| 43 | 3 | ga-129 | new_topology | 60aba7b31656 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 18c2de99773e | screen_failed | S2 -644354 % S4 -947579 % S6 -189516 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 32b37a0bbd0f | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 1c1509a231a6 | screen_failed | S2 -14 % S4 -22 % S6 -4 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | e21c809d06ee | evaluated | S2 274 % S4 390 % S6 165 % | c0018 | 0/6 | 13.93 | underpower / overvoltage / ripple |
| 45 | 2 | ga-134 | new_topology | 0c6a64fce446 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 215c0a94fcbd | screen_failed | S2 3 % S4 4 % S6 1 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | de703500ff17 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 88c7260e1ef7 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 8dacff38ad4f | screen_failed | S2 5 % S4 6 % S6 -0 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 8cee46bcaf92 | evaluated | S2 238 % S4 330 % S6 150 % | c0035 | 0/6 | 8.16 | underpower / ripple |
| 47 | 2 | ga-140 | new_topology | 155fae77505c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 72bafabaf6a7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | d992f4b14c9b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | d96f4c1cfa2c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 0eac2f6f5b28 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 704dae81ea6c | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 42c7f314755e | evaluated | S2 212 % S4 301 % S6 128 % | c0052 | 0/6 | -6.56 | underpower / overvoltage / not_settled / ripple |
| 49 | 3 | ga-147 | new_topology | 8ed25d043324 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 6bfe85b23fac | screen_failed | S2 3 % S4 3 % S6 1 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 086d2b017f36 | screen_failed | S2 6 % S4 6 % S6 1 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 35b546a516a0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | c1f7b0bbe28e | evaluated | S2 259 % S4 362 % S6 158 % | c0069 | 0/6 | 12.46 | underpower / ripple |
| 51 | 2 | ga-152 | new_topology | 870de957d78a | evaluated | S2 224 % S4 318 % S6 135 % | c0070 | 0/6 | -6.25 | underpower / overvoltage / not_settled / ripple |
| 51 | 3 | ga-153 | new_topology | bee7ea0944ac | evaluated | S2 282 % S4 406 % S6 149 % | c0071 | 0/6 | 8.10 | underpower / overvoltage / ripple |
| 52 | 1 | ga-154 | new_topology | 8f837bf72aa7 | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 28e47203d4e4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 41181acf3534 | evaluated | S2 269 % S4 382 % S6 141 % | c0080 | 0/6 | 10.62 | underpower / ripple |
| 53 | 1 | ga-157 | new_topology | ca4afbd4a1f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | dc9aa58aa8de | evaluated | S2 274 % S4 391 % S6 164 % | c0089 | 0/6 | 9.60 | underpower / overvoltage / ripple |
| 53 | 3 | ga-159 | new_topology | a1d7a26cfeaf | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | c43ce6de7c06 | evaluated | S2 260 % S4 364 % S6 158 % | c0098 | 0/6 | 12.48 | underpower / ripple |
| 54 | 2 | ga-161 | new_topology | 72691b48ce77 | evaluated | S2 273 % S4 389 % S6 165 % | c0099 | 0/6 | 13.95 | underpower / overvoltage / ripple |
| 54 | 3 | ga-162 | new_topology | 3f70f73cd52a | evaluated | S2 217 % S4 303 % S6 132 % | c0100 | 0/6 | -7.11 | underpower / not_settled / ripple |
| 55 | 1 | ga-163 | new_topology | 517df3b403b0 | evaluated | S2 281 % S4 404 % S6 148 % | c0109 | 0/6 | 5.93 | underpower / overvoltage / ripple |
| 55 | 2 | ga-164 | new_topology | 26eb05d180a2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | 5705b1e04b77 | evaluated | S2 271 % S4 385 % S6 163 % | c0110 | 0/6 | 3.22 | underpower / overvoltage / ripple |
| 56 | 1 | ga-166 | new_topology | 2bda3d9a011c | evaluated | S2 108 % S4 155 % S6 70 % | c0119 | 0/6 | 7.01 | underpower / overvoltage / ripple |
| 56 | 2 | ga-167 | new_topology | 7ef7a6d548a3 | evaluated | S2 271 % S4 384 % S6 163 % | c0120 | 0/6 | 7.43 | underpower / ripple |
| 56 | 3 | ga-168 | new_topology | a68a939f3d1a | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 36999415580c | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | e3e917170536 | evaluated | S2 276 % S4 394 % S6 165 % | c0129 | 0/6 | 6.20 | underpower / overvoltage / ripple |
| 57 | 3 | ga-171 | new_topology | bc50ed028574 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 2312d12bc747 | evaluated | S2 260 % S4 363 % S6 156 % | c0138 | 0/6 | 14.82 | underpower / ripple |
| 58 | 2 | ga-173 | new_topology | 155b5894ed67 | screen_failed | S2 6 % S4 6 % S6 1 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 968ee36616d8 | screen_failed | S2 3 % S4 4 % S6 1 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | c97e3d0c8d24 | evaluated | S2 254 % S4 354 % S6 156 % | c0147 | 0/6 | 8.73 | underpower / ripple |
| 59 | 2 | ga-176 | new_topology | 537d217177e4 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-128 | 48 | 15.96 | 30.50 | c0044 | 1/6 |
| c0018 | ga-133 | 48 | 13.93 | 18.50 | c0106 | 0/6 |
| c0099 | ga-161 | 32 | 13.95 | 18.48 | c0139 | 0/6 |

148 designs evaluated on the search conditions, 19 distinct structures (excluding the reference).

## Selected design

**c0044**: ga-128 (origin size, topology be6749fedb72)

```
C1 C pzn 0 2.39e-07
C2 C pzn out 3.16e-05
D1 D 0 pzp DSI
C3 C pzn out 4.7e-05
C4 C pzn out 1e-10
D2 D pzp pzn DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.39 | 2.52 | 229 | 0.0588 | 17.4 | 26.1 | ok | ok | **FAIL** | ok | ok |
| S2 | 2.47 | 2.57 | 226 | 0.117 | 8.95 | 13.1 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.09 | 3.1 | 10.7 | 0.0191 | 2.03 | 74.7 | ok | ok | ok | ok | ok |
| S4 | 2.44 | 2.52 | 160 | 0.119 | 5.96 | 8.75 | ok | ok | **FAIL** | ok | ok |
| S5 | 1.84 | 1.98 | 201 | 0.0448 | 22.7 | 38.5 | ok | ok | **FAIL** | ok | ok |
| S6 | 1.84 | 1.98 | 277 | 0.0793 | 16.9 | 26 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.31 | 2.42 | 209 | 0.0794 | 11.4 | 18.9 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.68 | 2.85 | 257 | 0.0327 | 32.7 | 49.1 | ok | ok | **FAIL** | ok | ok |
| H3 | 2.98 | 2.98 | 4.78 | 0.0146 | 0.887 | 101 | ok | ok | ok | ok | ok |
| H4 | 2.06 | 2.17 | 229 | 0.115 | 9.03 | 13.3 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0044: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 100 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 100 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | ripple | 0.229 | <= 0.05 | -3.58 |
| search | S2 | ripple | 0.226 | <= 0.05 | -3.53 |
| search | S4 | ripple | 0.16 | <= 0.05 | -2.21 |
| search | S5 | ripple | 0.201 | <= 0.05 | -3.03 |
| search | S6 | ripple | 0.277 | <= 0.05 | -4.54 |
| heldout | H1 | ripple | 0.209 | <= 0.05 | -3.19 |
| heldout | H2 | ripple | 0.257 | <= 0.05 | -4.15 |
| heldout | H4 | ripple | 0.229 | <= 0.05 | -3.58 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2601 s |
| model calls | 59 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17708 s |
| simulation wall time | 2599 s |
| screening simulations | 2115 |
| screening wall time | 1451 s |
| value sizing wall time | 816 s |
| designs proposed / invalid / duplicate | 176 / 0 / 0 |
| structures / passed the screen | 176 / 19 |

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
