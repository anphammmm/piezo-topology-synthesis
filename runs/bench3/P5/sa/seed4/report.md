# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/sa/seed4`. Stop reason: **sim_budget**. Selected design: **c0168** (sa-128).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 1.8 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.02 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.15 s | cold start: first time output reaches 1.8 V |
| settled | dv | <= 0.01 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 50 | 100 | 25 | 330 | 27 |
| S2 | search | heavy load | 50 | 100 | 25 | 150 | 27 |
| S3 | search | strong excitation, light load | 100 | 100 | 25 | 2.2e+03 | 27 |
| S4 | search | weak excitation | 30 | 100 | 25 | 1e+03 | 27 |
| S5 | search | low frequency | 40 | 80 | 25 | 470 | 27 |
| S6 | search | Cp +20 %, hot | 50 | 100 | 30 | 330 | 60 |
| H1 | held-out | weak excitation, mid load | 35 | 100 | 25 | 470 | 27 |
| H2 | held-out | high frequency, Cp −15 % | 60 | 120 | 21.2 | 220 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 120 | 100 | 25 | 1e+04 | -20 |
| H4 | held-out | hot, heavy load | 50 | 100 | 25 | 200 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | sa-001 | new_topology | 6a981fb6cee4 | screen_failed | S2 5 % S4 -31 % S6 -12 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 5f7b4158fd68 | screen_failed | S2 -98686 % S4 -657904 % S6 -217108 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | c4f74146b6a9 | screen_failed | S2 -94132 % S4 -627554 % S6 -207092 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | c45df2061f1d | screen_failed | S2 -4 % S4 -47 % S6 -28 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 9e30dc3e72d3 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 41d4d6feebeb | screen_failed | S2 -115197 % S4 -767969 % S6 -260990 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 486d0a640ba2 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 51a68e659448 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | e14a8716b329 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | f769c4f15db9 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 144bf1648af1 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | c0e959476010 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 862c273366f5 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | c1106deb065a | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 4212374aea10 | screen_failed | S2 -86992 % S4 -579946 % S6 -200490 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 2b86c0a24c3b | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 1018aafbd4f7 | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 5b948bf9631f | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 9c1eee5541fd | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 850fa5456454 | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 569acedd9059 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 1b823a99de27 | screen_failed | S2 -9670 % S4 -64466 % S6 -22403 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 540a5c5d7281 | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 359d7d61761e | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 45fcc0c6a5a7 | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 3e3649c45fb6 | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | f09be2b57de6 | screen_failed | S2 -6592 % S4 -43946 % S6 -15287 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | dfd8ccf76c71 | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | daea65c76acf | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | f7821ed1e6c1 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 9f83f6889cf1 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 5792bb05f07a | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 0fbbb896efe3 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | c6102d8dc698 | screen_failed | S2 -4408 % S4 -29383 % S6 -10221 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | b90cb8981e4d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | eb3768a547f5 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 5b050c211ba4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | cb368b38c42e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | e38e02f4ecd0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | d887fa92a3d6 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | da7c0aefb47c | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | ce06754a6d1d | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 8085e936d9de | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | dd1560d2929c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 73dfe333e03e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | c9b34ac945e0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | c6efea60239c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 3f5d0387e654 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | e8cdb051a40d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 80a7cf93d128 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 6a61eec62aa4 | screen_failed |  | - | - | - | sim_failed |
| 18 | 1 | sa-052 | new_topology | e841cfba60d2 | screen_failed | S2 -10 % S4 -0 % S6 -10 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 85865ab796be | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 5bb4f67435bc | screen_failed | S2 25 % S4 -0 % S6 39 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 78681fbb7738 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | a637c499ed4a | screen_failed | S2 -372 % S4 -2480 % S6 -819 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 8a0112a52469 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | a474fec3cc62 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 74ac864f055b | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | c57b55468611 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | f27b9b470b2e | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | ec89f693344d | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | cf1153872f2f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | b2b3104c8727 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 5ff51daa15d2 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 28164328f3fb | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 00a93bf9262a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | f2200b89a29d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 947e41d6626a | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | d7764a109795 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | a72caaec3508 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 919b2f4f44ce | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | a50dabfa572b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | d52575e6edbc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 01fbc409c880 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | eceabc0fb7bd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 6e5a5de56024 | screen_failed | S2 1 % S4 -0 % S6 3 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 262bc2da2eb0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 2a69caebe157 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 22a2890b4fd4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | e672e019e537 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 2321f2375996 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 8829a9461f30 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | b2784a01b943 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 00aad1b0f75e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | c4dbba24b5fe | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 6ad1978770ed | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | bd36b51c692e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | e9e34e6511c7 | screen_failed | S2 13 % S4 -0 % S6 20 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 4c3476ed51ca | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | d52c521c1dca | screen_failed | S2 1 % S4 -0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | ca5cb97c64e2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 5c52d890947b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 2bdcb33ed491 | screen_failed | S2 7 % S4 -2 % S6 11 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | b9180293b985 | screen_failed | S2 1 % S4 -0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | e76853174fed | evaluated | S2 65 % S4 104 % S6 121 % | c0001 | 0/6 | 7.45 | underpower / overvoltage / ripple |
| 33 | 1 | sa-097 | new_topology | 03f0e9d45846 | evaluated | S2 67 % S4 110 % S6 127 % | c0010 | 0/6 | 5.05 | underpower / overvoltage / ripple |
| 33 | 2 | sa-098 | new_topology | eee9e8dddf13 | screen_failed | S2 -87 % S4 -258 % S6 -174 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 13e332f18b71 | evaluated | S2 68 % S4 115 % S6 131 % | c0011 | 0/6 | 7.49 | underpower / overvoltage / ripple |
| 34 | 1 | sa-100 | new_topology | 537a5f68fcf8 | evaluated | S2 65 % S4 104 % S6 121 % | c0020 | 0/6 | 7.45 | underpower / overvoltage / ripple |
| 34 | 2 | sa-101 | new_topology | e9652a84518e | evaluated | S2 65 % S4 104 % S6 121 % | c0021 | 0/6 | 10.15 | underpower / ripple |
| 34 | 3 | sa-102 | new_topology | 50919a638628 | evaluated | S2 69 % S4 119 % S6 130 % | c0022 | 0/6 | 6.49 | underpower / overvoltage / ripple |
| 35 | 1 | sa-103 | new_topology | 6d2216236026 | screen_failed | S2 -263 % S4 -1769 % S6 -646 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | d6510cfca21a | screen_failed |  | - | - | - | sim_failed |
| 35 | 3 | sa-105 | new_topology | fdbd64940dd8 | evaluated | S2 57 % S4 79 % S6 101 % | c0031 | 0/6 | 9.88 | underpower / ripple |
| 36 | 1 | sa-106 | new_topology | fb5e5623ea3f | evaluated | S2 55 % S4 75 % S6 97 % | c0040 | 0/6 | 5.05 | sim_failed / underpower / ripple |
| 36 | 2 | sa-107 | new_topology | dfbec46da2cb | evaluated | S2 61 % S4 88 % S6 110 % | c0041 | 0/6 | 10.00 | underpower / ripple |
| 36 | 3 | sa-108 | new_topology | 70a73efb2e1c | evaluated | S2 57 % S4 76 % S6 88 % | c0042 | 0/6 | 11.70 | underpower / ripple |
| 37 | 1 | sa-109 | new_topology | ffee2dd18331 | evaluated | S2 64 % S4 95 % S6 93 % | c0051 | 0/6 | 11.75 | underpower / ripple |
| 37 | 2 | sa-110 | new_topology | 79d2f3086515 | evaluated | S2 64 % S4 94 % S6 104 % | c0052 | 0/6 | 11.76 | underpower / ripple |
| 37 | 3 | sa-111 | new_topology | 7fe4537b408c | evaluated | S2 57 % S4 76 % S6 88 % | c0053 | 0/6 | 9.70 | underpower / overvoltage / ripple |
| 38 | 1 | sa-112 | new_topology | 9cfca711bcfb | evaluated | S2 57 % S4 76 % S6 88 % | c0062 | 0/6 | 11.70 | underpower / ripple |
| 38 | 2 | sa-113 | new_topology | 1bba776300f4 | screen_failed | S2 -4 % S4 -34 % S6 -23 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 746c1a571202 | evaluated | S2 68 % S4 110 % S6 115 % | c0063 | 0/6 | 10.78 | underpower / overvoltage / ripple |
| 39 | 1 | sa-115 | new_topology | d38c31ce0c63 | evaluated | S2 72 % S4 129 % S6 129 % | c0072 | 0/6 | -1.31 | overvoltage / ripple / underpower |
| 39 | 2 | sa-116 | new_topology | f3431c2b2b4b | evaluated | S2 62 % S4 91 % S6 101 % | c0073 | 0/6 | 11.76 | underpower / ripple |
| 39 | 3 | sa-117 | new_topology | 16f887b4e237 | screen_failed | S2 -1 % S4 -28 % S6 -2 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 784c4250c244 | evaluated | S2 57 % S4 76 % S6 88 % | c0082 | 0/6 | 8.64 | underpower / overvoltage / ripple |
| 40 | 2 | sa-119 | new_topology | b044307afde9 | screen_failed | S2 0 % S4 -21 % S6 0 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | a3511a394917 | evaluated | S2 57 % S4 76 % S6 87 % | c0083 | 0/6 | 9.69 | underpower / overvoltage / ripple |
| 41 | 1 | sa-121 | new_topology | 0b67d2e6ae2d | evaluated | S2 58 % S4 79 % S6 90 % | c0092 | 0/6 | 7.61 | underpower / overvoltage / ripple |
| 41 | 2 | sa-122 | new_topology | 3e9fa84d7b72 | evaluated | S2 66 % S4 103 % S6 110 % | c0093 | 0/6 | 11.78 | underpower / ripple |
| 41 | 3 | sa-123 | new_topology | d248af8a44f9 | evaluated | S2 57 % S4 76 % S6 88 % | c0094 | 0/6 | 10.70 | underpower / overvoltage / ripple |
| 42 | 1 | sa-124 | new_topology | 6adec3067d4b | evaluated | S2 65 % S4 99 % S6 120 % | c0103 | 0/6 | 10.37 | underpower / ripple |
| 42 | 2 | sa-125 | new_topology | 02e6324fc494 | evaluated | S2 69 % S4 128 % S6 112 % | c0104 | 0/6 | 11.94 | underpower / ripple |
| 42 | 3 | sa-126 | new_topology | 1720df0310ed | evaluated | S2 57 % S4 75 % S6 87 % | c0105 | 0/6 | 7.61 | underpower / overvoltage / ripple |
| 43 | 1 | sa-127 | new_topology | 72c6fee59897 | evaluated | S2 62 % S4 102 % S6 92 % | c0114 | 0/6 | 11.83 | underpower / ripple |
| 43 | 2 | sa-128 | new_topology | f882b617740c | evaluated | S2 80 % S4 195 % S6 135 % | c0115 | 0/6 | 12.35 | underpower / ripple |
| 43 | 3 | sa-129 | new_topology | 4e719ab07a56 | evaluated | S2 72 % S4 136 % S6 119 % | c0116 | 0/6 | 8.85 | underpower / overvoltage / ripple |
| 44 | 1 | sa-130 | new_topology | 28e524df6a76 | evaluated | S2 82 % S4 201 % S6 139 % | c0125 | 0/6 | 11.35 | underpower / overvoltage / ripple |
| 44 | 2 | sa-131 | new_topology | 3344efd45ead | evaluated | S2 71 % S4 162 % S6 110 % | c0126 | 0/6 | 12.30 | underpower / ripple |
| 44 | 3 | sa-132 | new_topology | 5ee414641fb2 | evaluated | S2 71 % S4 162 % S6 109 % | c0127 | 0/6 | 12.29 | underpower / ripple |
| 45 | 1 | sa-133 | new_topology | 2e0b9c8532e3 | evaluated | S2 72 % S4 167 % S6 114 % | c0136 | 0/6 | 12.31 | underpower / ripple |
| 45 | 2 | sa-134 | new_topology | beddf6b86d76 | evaluated | S2 82 % S4 204 % S6 141 % | c0137 | 0/6 | 9.15 | underpower / overvoltage / ripple |
| 45 | 3 | sa-135 | new_topology | 9b9e10ac4317 | screen_failed | S2 -359 % S4 -2732 % S6 -849 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | b0fbb8538c74 | evaluated | S2 71 % S4 162 % S6 110 % | c0146 | 0/6 | 12.30 | underpower / ripple |
| 46 | 2 | sa-137 | new_topology | 5bb0ab052404 | evaluated | S2 71 % S4 162 % S6 110 % | c0147 | 0/6 | 11.35 | underpower / overvoltage / ripple |
| 46 | 3 | sa-138 | new_topology | f6ee36239fb7 | evaluated | S2 76 % S4 180 % S6 123 % | c0148 | 0/6 | 8.27 | underpower / overvoltage / ripple |
| 47 | 1 | sa-139 | new_topology | 110871a54e19 | evaluated | S2 75 % S4 175 % S6 131 % | c0157 | 0/6 | 12.19 | underpower / ripple |
| 47 | 2 | sa-140 | new_topology | 10b1cb567900 | screen_failed | S2 -5 % S4 -33 % S6 -36 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | ecf275249140 | screen_failed | S2 -4 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | c58ddfaa8f4a | evaluated | S2 73 % S4 169 % S6 115 % | c0166 | 0/6 | 12.32 | underpower / ripple |
| 48 | 2 | sa-143 | new_topology | 6d3ebd8e9b78 | screen_failed | S2 -211 % S4 -1675 % S6 -502 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | b5ee9ab509dd | evaluated | S2 72 % S4 165 % S6 124 % | c0167 | 0/6 | 10.63 | underpower / ripple |
| 49 | 1 | sa-145 | new_topology | 60e7519e890c | evaluated | S2 81 % S4 200 % S6 138 % | c0176 | 0/6 | 11.35 | underpower / overvoltage / ripple |
| 49 | 2 | sa-146 | new_topology | 15434b4e177d | evaluated | S2 78 % S4 187 % S6 128 % | c0177 | 0/6 | 12.34 | underpower / ripple |
| 49 | 3 | sa-147 | new_topology | b652acfe8f92 | evaluated | S2 74 % S4 168 % S6 119 % | c0178 | 0/6 | 10.93 | underpower / overvoltage / ripple |
| 50 | 1 | sa-148 | new_topology | 99e284708e79 | evaluated | S2 80 % S4 197 % S6 147 % | c0187 | 0/6 | 12.23 | underpower / ripple |
| 50 | 2 | sa-149 | new_topology | 42e6d0dfa6e6 | screen_failed | S2 -5 % S4 -34 % S6 -38 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | ad326c21e942 | evaluated | S2 71 % S4 162 % S6 110 % | c0188 | 0/6 | 12.30 | underpower / ripple |
| 51 | 1 | sa-151 | new_topology | 19bb4ab23f9d | evaluated | S2 79 % S4 190 % S6 119 % | c0197 | 0/6 | 9.17 | underpower / overvoltage / ripple |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-096 | 8 | 7.45 | 7.48 | c0003 | 0/6 |
| c0011 | sa-099 | 8 | 7.49 | 6.49 | c0018 | 0/6 |
| c0021 | sa-101 | 16 | 10.15 | 10.28 | c0033 | 0/6 |
| c0042 | sa-108 | 48 | 11.70 | 11.79 | c0101 | 0/6 |
| c0104 | sa-125 | 8 | 11.94 | 11.95 | c0113 | 0/6 |
| c0115 | sa-128 | 48 | 12.35 | 12.35 | c0168 | 0/6 |
| c0177 | sa-146 | 16 | 12.34 | 12.35 | c0179 | 0/6 |

198 designs evaluated on the search conditions, 45 distinct structures (excluding the reference).

## Selected design

**c0168**: sa-128 (origin size, topology f882b617740c)

```
C1 C out n5 1.35e-08
R1 R pzp out 1.25e+04
D1 D 0 n3 DSCH
D2 D n1 pzp DZ33
D3 D n1 n2 DSCH
D4 D n4 n3 DZ33
D5 D pzn out DSCH
D6 D 0 pzn DSCH
D7 D n2 n4 DSI
S1 S n5 pzn ctrl=G1
L1 L 0 n2 0.000712
R2 R n3 pzp 11.5
G1 SYNC ton=3.12e-05s phase=0.107 edges=pos
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.53 | 3.43 | 3.48e+03 | 0.00201 | 12.4 | 31.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.33 | 3.24 | 3.28e+03 | 0.00217 | 21.2 | 33.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.95 | 3.6 | 3.66e+03 | 0.00129 | 2.58 | 111 | ok | ok | **FAIL** | ok | ok |
| S4 | 1.37 | 3.19 | 3.16e+03 | 0.00265 | 3.23 | 5.05 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.55 | 3.46 | 3.52e+03 | 0.00249 | 9 | 24.9 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.48 | 3.35 | 3.36e+03 | 0.00225 | 11.3 | 24.4 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.4 | 3.33 | 3.33e+03 | 0.00247 | 7.4 | 10.6 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.53 | 3.38 | 3.43e+03 | 0.00156 | 18.3 | 46.8 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 2.02 | 3.69 | 3.86e+03 | 0.00121 | 0.611 | 151 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.2 | 3.04 | 3.04e+03 | 0.00245 | 13 | 30.9 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0168: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.53 | >= 1.8 | -0.15 |
| search | S1 | ripple | 3.48 | <= 0.02 | -173.16 |
| search | S2 | vout_min | 1.33 | >= 1.8 | -0.26 |
| search | S2 | ripple | 3.28 | <= 0.02 | -162.86 |
| search | S3 | ripple | 3.66 | <= 0.02 | -182.15 |
| search | S4 | vout_min | 1.37 | >= 1.8 | -0.24 |
| search | S4 | ripple | 3.16 | <= 0.02 | -157.09 |
| search | S5 | vout_min | 1.55 | >= 1.8 | -0.14 |
| search | S5 | ripple | 3.52 | <= 0.02 | -174.76 |
| search | S6 | vout_min | 1.48 | >= 1.8 | -0.18 |
| search | S6 | ripple | 3.36 | <= 0.02 | -166.80 |
| heldout | H1 | vout_min | 1.4 | >= 1.8 | -0.22 |
| heldout | H1 | ripple | 3.33 | <= 0.02 | -165.65 |
| heldout | H2 | vout_min | 1.53 | >= 1.8 | -0.15 |
| heldout | H2 | ripple | 3.43 | <= 0.02 | -170.45 |
| heldout | H3 | vout_max | 3.69 | <= 3.6 | -0.02 |
| heldout | H3 | ripple | 3.86 | <= 0.02 | -192.10 |
| heldout | H4 | vout_min | 1.2 | >= 1.8 | -0.33 |
| heldout | H4 | ripple | 3.04 | <= 0.02 | -150.93 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2907 s |
| model calls | 51 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18383 s |
| simulation wall time | 2905 s |
| screening simulations | 1815 |
| screening wall time | 1166 s |
| value sizing wall time | 1124 s |
| designs proposed / invalid / duplicate | 151 / 0 / 0 |
| structures / passed the screen | 151 / 45 |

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
