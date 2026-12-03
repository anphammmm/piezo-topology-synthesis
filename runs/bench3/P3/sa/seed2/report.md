# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/sa/seed2`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -3629047 % S4 -11741056 % S6 -5499092 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 547a697fdb7a | screen_failed | S2 -3 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -3225006 % S4 -10433860 % S6 -4970660 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | b52ca5d47734 | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 0748e9051e39 | screen_failed | S2 -4 % S4 -12 % S6 -6 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | f9841f2d0f32 | screen_failed | S2 -214730 % S4 -694793 % S6 -329196 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 8022dc6a7fba | screen_failed | S2 -4 % S4 -12 % S6 -6 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 7b54f11d859b | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 51c89fce891d | screen_failed | S2 -4 % S4 -14 % S6 -7 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 6fa57da7ad26 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 447be04f41d9 | screen_failed | S2 -6454 % S4 -20881 % S6 -9492 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | ee4517e5fc9e | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | eb737bfcc309 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 32a1f3e8253c | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 57438f78836b | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 0a828b162bc5 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 25dabe5b604a | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 87f102ceb3d1 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 260e4ef8d43c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | e78cc8b168c2 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 1bfc8281a1dc | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | a624f3ba79f6 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 4fb1dda0696b | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 76e6fe68cf1e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 326ff0df0fc3 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 3efb825ec8b3 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 52507ae3a2e6 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 0a09f8ec2be6 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 5a0b56e1fc0a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 1027d5101634 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | eed199558bf1 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 63900f67e80a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 29a05ba30a37 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | c3cb56e76c42 | screen_failed | S2 -188 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 4164970273a9 | screen_failed | S2 -1 % S4 -2 % S6 -4 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 9bd8789ab5f2 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 8312e1c603b0 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 6edfb751eaa4 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 1d801722ec85 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 4746236bbf8c | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 1021aa657843 | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | e2eadcdaf2fe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 40af0850e291 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 02aed8082f31 | screen_failed | S2 -3 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 8115ceef5bcb | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 274b09d041e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 8531bc2fda31 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | c0d67cb60ae8 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 10b935d3de30 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 12245cbee627 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 47cfb540eb56 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 7b0d2c2f0884 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 2ea7b59db443 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 2e2f462ff599 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | afc0e2544fd5 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | cb4ea52b4ce8 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 7a2f5bc306f7 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | c19d44221593 | screen_failed | S2 1 % S4 2 % S6 -1 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 79a27b903414 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | f6c02c576fff | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | f5e8463f1be0 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 8907d0316434 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 16fa40530c4b | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 2d70c68151be | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 24ced84cb6e6 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 90b76bc81040 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 3e45ce63dbd7 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | bd2af0c521cd | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | ffeaa10be896 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | dc61bbbb6df5 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | ba38527cf284 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | a57ae47e1eac | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 82fc342ddc90 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 6e01e7e1be7a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 753b23b2bb6f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 8769c8a2ca48 | screen_failed | S2 -188 % S4 -609 % S6 -276 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | cd35ca3783e7 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | ca098a83cf97 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | aee3ae012b40 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 6eb347868d7e | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | e58f996af2b9 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 440e2816c466 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 9de4f0a69ffc | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 0bd0a40187c8 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 0eaad4a1d427 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | c6e246c1cae1 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | aef8f6df37ab | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 25e6ff82cef2 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | f471dd8e3b5d | screen_failed | S2 13 % S4 24 % S6 26 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 28fc4d6e4f4b | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 7c7f8b581749 | screen_failed | S2 2 % S4 9 % S6 1 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | bd4d49eaa238 | screen_failed | S2 -188 % S4 -609 % S6 -276 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 772151291610 | screen_failed | S2 0 % S4 1 % S6 2 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | bc27ef5ccd29 | screen_failed | S2 -1 % S4 2 % S6 -18 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | c030bd5ccfe4 | screen_failed | S2 3 % S4 10 % S6 3 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 196e0e191cf8 | screen_failed | S2 4 % S4 10 % S6 4 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 46c141db3884 | screen_failed | S2 6 % S4 7 % S6 11 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 8986935c96a1 | screen_failed | S2 -1 % S4 -2 % S6 1 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 8c1adc055c6f | screen_failed | S2 5 % S4 17 % S6 4 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 11f861f1c6d2 | screen_failed | S2 5 % S4 8 % S6 9 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 3e5e4a93a2c0 | screen_failed | S2 -1 % S4 0 % S6 -2 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 1a4e65885dd0 | screen_failed | S2 12 % S4 29 % S6 7 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | eefd928f408a | screen_failed | S2 -3 % S4 -10 % S6 -24 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 67da2b49e3ec | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 511fa20b4966 | screen_failed | S2 11 % S4 18 % S6 14 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 8d23f56458d8 | screen_failed | S2 -4 % S4 -15 % S6 -7 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | b5bd595f4b0c | screen_failed | S2 7 % S4 12 % S6 9 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 83ec1e8db1cb | screen_failed | S2 6 % S4 13 % S6 5 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | db7ad34edab4 | screen_failed | S2 10 % S4 27 % S6 5 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 352c19b889ce | screen_failed | S2 12 % S4 28 % S6 7 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 2b3a047ceadb | screen_failed | S2 12 % S4 28 % S6 8 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 52c25ab8b217 | screen_failed | S2 8 % S4 12 % S6 16 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | c0b13ebf49c6 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | d3eaf42332c5 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 73b606161b95 | screen_failed | S2 10 % S4 28 % S6 5 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | f50e842f1722 | screen_failed | S2 10 % S4 27 % S6 5 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 99407b978051 | screen_failed | S2 13 % S4 30 % S6 8 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 4de9e0753e76 | screen_failed | S2 2 % S4 7 % S6 19 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 9b2e9a63e0ad | screen_failed | S2 1 % S4 3 % S6 6 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 1c329b227a42 | screen_failed | S2 5 % S4 5 % S6 10 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | d0d41332ec45 | screen_failed | S2 -1 % S4 0 % S6 -3 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | a710297cde6e | screen_failed | S2 12 % S4 28 % S6 5 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 945d617808fe | screen_failed | S2 3 % S4 8 % S6 9 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | bf0961083b57 | screen_failed | S2 -11 % S4 -25 % S6 382 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 481ea5b5a8cc | screen_failed | S2 11 % S4 27 % S6 5 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | f451b3373c4c | screen_failed | S2 5 % S4 6 % S6 7 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 36a2fe704f3c | screen_failed | S2 -5 % S4 -14 % S6 -15 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | aefe3cd43331 | screen_failed | S2 17 % S4 30 % S6 38 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | ab5f0088a95c | screen_failed | S2 38 % S4 92 % S6 38 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | cdd61b73501d | screen_failed | S2 9 % S4 20 % S6 14 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | f290565ad296 | evaluated | S2 84 % S4 176 % S6 89 % | c0001 | 0/6 | -6.10 | underpower / overvoltage / ripple |
| 44 | 3 | sa-132 | new_topology | 09af42f6b562 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | fd1623767749 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 9b4665f5057f | screen_failed | S2 50 % S4 113 % S6 58 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 657e4c10e576 | evaluated | S2 56 % S4 128 % S6 57 % | c0002 | 0/6 | -6.20 | underpower / overvoltage / ripple |
| 46 | 1 | sa-136 | new_topology | 958bdcef30f6 | evaluated | S2 63 % S4 136 % S6 74 % | c0003 | 0/6 | -6.16 | underpower / overvoltage / ripple |
| 46 | 2 | sa-137 | new_topology | 22fc9e2f613b | evaluated | S2 69 % S4 146 % S6 82 % | c0004 | 0/6 | -6.14 | underpower / overvoltage / ripple |
| 46 | 3 | sa-138 | new_topology | aacf5a2b5f3c | screen_failed | S2 44 % S4 35 % S6 64 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 1ef9febc829a | evaluated | S2 87 % S4 53 % S6 128 % | c0005 | 0/6 | -4.68 | underpower / ripple |
| 47 | 2 | sa-140 | new_topology | 347b1079ab79 | screen_failed | S2 20 % S4 -1 % S6 30 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | df94293fe4a5 | screen_failed | S2 43 % S4 39 % S6 62 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | e0661a5a9207 | evaluated | S2 103 % S4 54 % S6 153 % | c0014 | 0/6 | -4.43 | underpower / ripple |
| 48 | 2 | sa-143 | new_topology | 8e41ad207135 | screen_failed | S2 45 % S4 52 % S6 59 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | ab68f89496a3 | evaluated | S2 269 % S4 417 % S6 343 % | c0015 | 0/6 | -5.80 | underpower / overvoltage / ripple |
| 49 | 1 | sa-145 | new_topology | 8a8d3c2e59a3 | evaluated | S2 130 % S4 235 % S6 159 % | c0024 | 0/6 | -5.04 | underpower / ripple |
| 49 | 2 | sa-146 | new_topology | 287100eace23 | screen_failed | S2 36 % S4 -1 % S6 54 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | e909f56f08eb | screen_failed | S2 -2 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 9debe5bc29a1 | screen_failed | S2 55 % S4 29 % S6 80 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 3ef6590c993e | screen_failed | S2 69 % S4 39 % S6 101 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 0013b780aab8 | evaluated | S2 110 % S4 58 % S6 163 % | c0033 | 0/6 | -4.38 | underpower / ripple |
| 51 | 1 | sa-151 | new_topology | eb4f8b49de1b | evaluated | S2 275 % S4 100 % S6 448 % | c0042 | 0/6 | -3.41 | underpower / overvoltage / ripple |
| 51 | 2 | sa-152 | new_topology | ef2cb24c1fcb | evaluated | S2 105 % S4 55 % S6 158 % | c0043 | 0/6 | -4.38 | underpower / ripple |
| 51 | 3 | sa-153 | new_topology | eb41e463fed2 | screen_failed | S2 48 % S4 -1 % S6 73 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | e4b2a2102e38 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 11c09adfd09d | screen_failed | S2 32 % S4 32 % S6 46 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 705af5872bcb | evaluated | S2 129 % S4 123 % S6 171 % | c0052 | 0/6 | -4.65 | underpower / ripple |
| 53 | 1 | sa-157 | new_topology | fcd16d93253a | screen_failed | S2 43 % S4 21 % S6 63 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 032717ee577f | evaluated | S2 74 % S4 79 % S6 98 % | c0061 | 0/6 | -4.77 | underpower / ripple |
| 53 | 3 | sa-159 | new_topology | 5fc71a3f61ab | screen_failed | S2 59 % S4 31 % S6 87 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 07412d1529b6 | screen_failed | S2 23 % S4 20 % S6 32 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | c9464c51bc02 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | e223091771c3 | screen_failed | S2 19 % S4 17 % S6 26 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 064f6f5eb076 | screen_failed | S2 78 % S4 48 % S6 115 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | da490bac6713 | evaluated | S2 60 % S4 113 % S6 87 % | c0078 | 0/6 | -4.62 | underpower / ripple |
| 55 | 3 | sa-165 | new_topology | 1df5aca2b959 | evaluated | S2 92 % S4 52 % S6 136 % | c0079 | 0/6 | -4.54 | underpower / ripple |
| 56 | 1 | sa-166 | new_topology | 7591f6b2938a | screen_failed | S2 72 % S4 41 % S6 107 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | 8049e25c709c | evaluated | S2 95 % S4 54 % S6 140 % | c0088 | 0/6 | -4.57 | underpower / ripple |
| 56 | 3 | sa-168 | new_topology | 3715138504d1 | screen_failed | S2 40 % S4 20 % S6 58 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 2da16771139c | screen_failed | S2 40 % S4 20 % S6 58 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | d047af23a8c5 | evaluated | S2 98 % S4 52 % S6 145 % | c0097 | 0/6 | -4.50 | underpower / ripple |
| 57 | 3 | sa-171 | new_topology | 58d0084f287d | screen_failed | S2 70 % S4 39 % S6 103 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | e247a5557ff6 | screen_failed | S2 65 % S4 36 % S6 97 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | c445311e5f54 | evaluated | S2 108 % S4 57 % S6 161 % | c0106 | 0/6 | -4.41 | underpower / ripple |
| 58 | 3 | sa-174 | new_topology | 2f7e87c94dd2 | evaluated | S2 91 % S4 51 % S6 134 % | c0107 | 0/6 | -4.56 | underpower / ripple |
| 59 | 1 | sa-175 | new_topology | b170aa0de3df | screen_failed | S2 56 % S4 30 % S6 82 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 856b27919dd6 | evaluated | S2 297 % S4 103 % S6 494 % | c0116 | 0/6 | -3.36 | underpower / overvoltage / ripple |
| 59 | 3 | sa-177 | new_topology | d4da76dea48d | screen_failed | S2 39 % S4 17 % S6 56 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | 0bde1e218608 | evaluated | S2 221 % S4 101 % S6 357 % | c0125 | 0/6 | -3.32 | underpower / overvoltage / ripple |
| 60 | 2 | sa-179 | new_topology | 9f91846e8118 | evaluated | S2 285 % S4 103 % S6 469 % | c0126 | 0/6 | -3.38 | underpower / overvoltage / ripple |
| 60 | 3 | sa-180 | new_topology | 9c0f39b6c21d | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 53d720cd0d83 | screen_failed | S2 -5 % S4 -14 % S6 -8 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | ca307f3a5a08 | evaluated | S2 283 % S4 99 % S6 468 % | c0135 | 0/6 | -3.35 | underpower / overvoltage / ripple |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0005 | sa-139 | 8 | -4.68 | -4.78 | c0010 | 0/6 |
| c0014 | sa-142 | 48 | -4.43 | -3.34 | c0066 | 0/6 |
| c0042 | sa-151 | 48 | -3.41 | -3.34 | c0123 | 0/6 |
| c0125 | sa-178 | 8 | -3.32 | -3.29 | c0130 | 0/6 |

136 designs evaluated on the search conditions, 23 distinct structures (excluding the reference).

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
| wall time | 2588 s |
| model calls | 61 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17207 s |
| simulation wall time | 2569 s |
| screening simulations | 2187 |
| screening wall time | 1347 s |
| value sizing wall time | 844 s |
| designs proposed / invalid / duplicate | 182 / 0 / 0 |
| structures / passed the screen | 182 / 23 |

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
