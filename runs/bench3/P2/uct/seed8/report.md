# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/uct/seed8`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 15006812feee | screen_failed | S2 -33 % S4 -140 % S6 -70 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | ee5167cbf907 | screen_failed | S2 -1 % S4 -6 % S6 -5 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 6c9b139c88fc | screen_failed | S2 -17 % S4 -76 % S6 -38 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 2097576bbca8 | screen_failed |  | - | - | - | sim_failed |
| 2 | 2 | uct-005 | new_topology | 0843d6de7dc1 | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | fe3508a58381 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | c73c390d3392 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 66fb0ffb9b22 | screen_failed | S2 -298517 % S4 -1403029 % S6 -663737 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 76cce7fb3d85 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | dd9ba3b26932 | screen_failed | S2 -44 % S4 -206 % S6 -98 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | db49d9ca581b | screen_failed | S2 -846439 % S4 -3978262 % S6 -1866461 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | f7506e9efe39 | screen_failed | S4 -53 % S6 -25 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 06dca55a4b1f | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | d19108f86981 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | ea678a014749 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | c754f514168f | screen_failed | S2 -18 % S4 -81 % S6 -39 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | d7d92549f313 | screen_failed | S2 -49634 % S4 -233286 % S6 -110480 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | f4637a494c12 | screen_failed | S2 -913700 % S4 -4294391 % S6 -2010140 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | c6be3682a9e0 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 87d55983507d | screen_failed | S2 -187444 % S4 -880986 % S6 -412378 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 67d192b8206f | screen_failed | S2 -19 % S4 -90 % S6 -76 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 605dc76c5792 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 91091a750881 | screen_failed | S2 -2 % S4 -25 % S6 -2 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | a92c8e883e6d | screen_failed | S2 0 % S4 -0 % S6 10 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 761f9d5a424a | screen_failed | S2 -3052 % S4 -14323 % S6 -8434 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 702664bbc7a2 | screen_failed | S2 -26 % S4 -113 % S6 -56 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 0a85533cceb9 | screen_failed | S2 -681230 % S4 -3201780 % S6 -1498705 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 67897a4267e9 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | a8f52b286460 | screen_failed | S2 -54 % S4 -255 % S6 -120 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | de523540d929 | screen_failed | S2 -1 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | f82b644129d9 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 7b49160a06d8 | screen_failed | S2 -9 % S4 -36 % S6 -18 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 39c5b15fee7c | screen_failed | S2 -51 % S4 -240 % S6 -113 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | d1f32b836d43 | screen_failed | S2 -958151 % S4 -4503309 % S6 -2107932 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | ec1328d1aeb4 | screen_failed | S2 0 % S4 -0 % S6 10 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 86cdc486cebd | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 5381ef19d572 | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 44fcf394b9a7 | screen_failed | S2 -90 % S4 -424 % S6 -233 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | e8d858c1f44a | screen_failed | S2 -16 % S4 -77 % S6 -36 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 2ae3fbf1cf29 | screen_failed | S2 -852111 % S4 -4004924 % S6 -1874646 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 2fbd19207e55 | screen_failed | S2 -16 % S4 -75 % S6 -69 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 430da00fbeb4 | screen_failed | S2 -334 % S4 -1571 % S6 -760 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | ad806976f66a | screen_failed | S2 -686357 % S4 -3225877 % S6 -1525176 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | c7dcd61e6ea6 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 28616c8ace43 | screen_failed | S2 -15523 % S4 -72956 % S6 -34744 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | b8987473e1be | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | b2dd3985d673 | screen_failed | S2 -16 % S4 -76 % S6 -37 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | bf0c555799bc | screen_failed | S2 -15 % S4 -69 % S6 -34 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 1986aa3b0d44 | screen_failed | S2 -4 % S4 -19 % S6 -6 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 7ffee0b8397e | screen_failed | S2 -106014 % S4 -498266 % S6 -233231 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 80df2cbaaf40 | screen_failed | S2 -20 % S4 -87 % S6 -43 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 557551231175 | screen_failed | S2 -742144 % S4 -3488079 % S6 -1675587 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | d6cc823f95c8 | screen_failed | S2 -972598 % S4 -4571210 % S6 -2139716 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | c903b084216a | screen_failed | S2 -972301 % S4 -4569814 % S6 -2139062 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 8d803f726a81 | screen_failed | S2 -32 % S4 -151 % S6 -71 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | b8742edc8c3c | screen_failed | S2 -70543 % S4 -331553 % S6 -156944 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 4f9f23659822 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | b9059bf243f0 | screen_failed | S2 -742146 % S4 -3488088 % S6 -1675591 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 080c02348992 | screen_failed | S2 -23 % S4 -111 % S6 -87 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | debd6eeb7378 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 9e60e0c59b17 | screen_failed | S2 -37180 % S4 -174748 % S6 -88046 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 79b43510f909 | screen_failed | S2 -10 % S4 -71 % S6 -32 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 0e6e0d2e90d3 | screen_failed |  | - | - | - | sim_failed |
| 22 | 1 | uct-064 | new_topology | fbd3c911eeca | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | f0dcf42bbccd | screen_failed |  | - | - | - | sim_failed |
| 22 | 3 | uct-066 | new_topology | 7afe997a2874 | screen_failed | S2 -431 % S4 -2019 % S6 -946 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 80ea2399e727 | screen_failed | S2 -15 % S4 -72 % S6 -34 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | d8e98e3aecb1 | screen_failed | S2 -714070 % S4 -3356129 % S6 -1616449 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 53ccc1c957cf | screen_failed | S2 -17 % S4 -78 % S6 -37 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | a3d82abcfb32 | screen_failed | S2 -13 % S4 -67 % S6 -31 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 31ea33ea7c2f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 8b067dd9424e | screen_failed | S2 -99728 % S4 -468723 % S6 -219403 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | b85bcf200eb2 | screen_failed | S2 -74 % S4 -346 % S6 -162 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 5720d243df91 | screen_failed | S2 -9 % S4 -35 % S6 -20 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 51047be334e2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | fb2e1e09fa40 | screen_failed | S2 -21 % S4 -91 % S6 -79 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | ffb99e2c9aaf | screen_failed | S2 -199289 % S4 -936658 % S6 -427016 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 5ed48306c126 | screen_failed | S2 -804433 % S4 -3780834 % S6 -1792536 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | b7d7a6d590d1 | screen_failed | S2 -17 % S4 -78 % S6 -37 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | eacd821cccbf | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 6c3156dadcc9 | screen_failed | S2 -12 % S4 -54 % S6 -26 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 1103d5dc1d4f | screen_failed | S2 -7 % S4 -30 % S6 -18 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | b785a08b2585 | screen_failed | S2 -582546 % S4 -2738169 % S6 -1298600 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | f367584536a7 | screen_failed | S2 -978906 % S4 -4600860 % S6 -2153594 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | b435fc905f96 | screen_failed | S2 -12 % S4 -58 % S6 -63 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 4f2f98b4b33b | screen_failed | S2 -379 % S4 -1782 % S6 -838 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 0eadb1f17c5c | screen_failed | S2 1 % S4 2 % S6 -0 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | d93625d6267a | screen_failed | S2 -88 % S4 -416 % S6 -198 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 5fd1ec628cee | screen_failed | S2 -9 % S4 -47 % S6 -56 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | aa29d9ea4f31 | screen_failed | S2 -507336 % S4 -2384481 % S6 -1185644 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 44d7345539f9 | screen_failed | S2 -2 % S4 -13 % S6 -5 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 3470cb977683 | screen_failed | S2 -128481 % S4 -603419 % S6 -282834 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 96aa63fd5c33 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 7de816aaa7b1 | screen_failed | S2 -43057 % S4 -202368 % S6 -94759 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 27f54b8a2e06 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 717de653f172 | screen_failed | S2 -977895 % S4 -4596108 % S6 -2151370 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 2a75f85a5c81 | screen_failed | S2 -6 % S4 -20 % S6 -11 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 37a677679adc | screen_failed | S2 -19050 % S4 -89535 % S6 -42482 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | e1ef00dfcaea | screen_failed | S2 -836429 % S4 -3931216 % S6 -1840522 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 115fbebd2b8b | screen_failed | S2 -914 % S4 -4298 % S6 -2012 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | dc905692085a | screen_failed | S2 -199788 % S4 -939004 % S6 -428095 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 6c4e74d31d34 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | ca2aa555971d | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 563fea866ff0 | screen_failed | S2 -162794 % S4 -765134 % S6 -349159 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | acb306a8f752 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | db34d6eb1b77 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 1f3e878ebfbf | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 71933e8aa7dd | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 52ca9c936268 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 8e2b804705cd | screen_failed |  | - | - | - | sim_failed |
| 37 | 3 | uct-111 | new_topology | c997444e2d9c | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | d207a4f28dc9 | screen_failed | S2 -937516 % S4 -4406324 % S6 -2062535 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 8b08d28bc56d | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 0fe452351ca4 | screen_failed | S2 -196 % S4 -921 % S6 -436 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 2d799831b3db | screen_failed | S2 -1 % S4 -21 % S6 -2 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | a84ce9139709 | screen_failed | S2 -12 % S4 -59 % S6 -28 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 015332b18d68 | screen_failed | S2 -868752 % S4 -4083132 % S6 -1911253 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 7db6717bb52e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 8c983b501164 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | afb6e3469838 | screen_failed | S2 -86 % S4 -410 % S6 -187 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 3144798f08d9 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 9c5e025e3b55 | screen_failed | S2 -10 % S4 -42 % S6 -56 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 712f336b1f88 | screen_failed | S2 -1 % S4 -5 % S6 8 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 432c34298de8 | screen_failed | S2 0 % S4 0 % S6 10 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | ba66517199b6 | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 5a4e36afd289 | screen_failed | S2 -41 % S4 -191 % S6 -90 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 332f10d2a69c | screen_failed | S2 -902000 % S4 -4239398 % S6 -1984401 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | ee52b064c2e7 | screen_failed | S2 -979394 % S4 -4603151 % S6 -2154666 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 07db3134ef95 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | dafc0ba8e8e5 | screen_failed | S2 -4 % S4 -20 % S6 -10 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | c73e21bf15f5 | screen_failed | S2 -4 % S4 -17 % S6 -8 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 1474cc608ccb | screen_failed | S2 -941092 % S4 -4423131 % S6 -2070402 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 3ef96c61a17e | screen_failed | S2 -250 % S4 -1173 % S6 -553 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 28a9a25976b2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 23f3befd0a8a | screen_failed | S2 -79520 % S4 -373746 % S6 -202501 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 61bd050fee26 | screen_failed | S2 -19 % S4 -95 % S6 -44 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 0d05d8a43b7d | screen_failed | S2 -9 % S4 -35 % S6 -18 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 406a1a4f78f4 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 4fb87e86c4ca | screen_failed | S2 -191830 % S4 -901602 % S6 -411096 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 3518e655c5bc | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 5fa08b03c3f5 | screen_failed | S2 -664186 % S4 -3121675 % S6 -1507916 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 86be59b50e66 | screen_failed | S2 -1 % S4 -6 % S6 -40 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | bab64da08384 | screen_failed | S2 -2547 % S4 -11963 % S6 -5600 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 4894c3863769 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 306c13b2b91b | screen_failed | S2 -48 % S4 -224 % S6 -106 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 1aa082288902 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 505b862a2063 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | ea689a005eeb | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | c5996b067e36 | screen_failed | S2 -751414 % S4 -3531639 % S6 -1694010 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | f7742cf74cc6 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 35fd625dd2bc | screen_failed | S2 -32876 % S4 -154515 % S6 -72882 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 6ed5b2cc44c5 | screen_failed | S2 -596704 % S4 -2804508 % S6 -1348193 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 00576cb11802 | screen_failed | S2 -1922 % S4 -9094 % S6 -4262 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | b2f3f25fedb9 | screen_failed | S2 -8 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 09bf59b19247 | screen_failed | S2 -664774 % S4 -3124437 % S6 -1509190 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 4bc63e3df284 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | bf4a931f127f | screen_failed | S2 -15 % S4 -73 % S6 -35 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 88c560460412 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 1a0256021a4b | screen_failed | S4 -347735 % S6 -176064 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | b3491347b740 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 0c7a917f26c6 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 7c5854e64688 | screen_failed | S2 -608 % S4 -2499 % S6 -1435 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | f65b1ef8cd6c | screen_failed | S2 -52 % S4 -242 % S6 -113 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | eaa4b55bf22f | screen_failed | S2 -195 % S4 -1470 % S6 -542 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | c59656bbad8e | screen_failed | S2 -1766 % S4 -8298 % S6 -3884 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | c4103298d745 | screen_failed | S2 -636569 % S4 -2991874 % S6 -1400452 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 741e4970e2ce | screen_failed | S2 -16 % S4 -77 % S6 -72 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 236802e3e3ed | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 920863b4ffb0 | screen_failed | S2 -12 % S4 -71 % S6 -33 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | dd8608692e4a | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 805b266dcc98 | screen_failed | S2 -16 % S4 -75 % S6 -35 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | d4458cccde74 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | d8b5e019910e | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 2b4a98ebfe0c | screen_failed |  | - | - | - | sim_failed |
| 59 | 1 | uct-175 | new_topology | 34c3b6121e71 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | bf562b41cad5 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 8f255339432c | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 805ada2f0b18 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 2cccba46d340 | screen_failed | S2 -10 % S4 -51 % S6 -40 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 10c0f0894b42 | screen_failed | S2 -978703 % S4 -4599904 % S6 -2153147 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | f5ccfadde148 | screen_failed | S2 -15 % S4 -47 % S6 -38 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 73ab47652696 | screen_failed | S2 -137475 % S4 -646138 % S6 -311772 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 33a47e8d0a65 | screen_failed |  | - | - | - | sim_failed |
| 62 | 1 | uct-184 | new_topology | 0a8a07724925 | screen_failed | S2 -736130 % S4 -3459809 % S6 -1631933 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | bfbe28d77515 | screen_failed |  | - | - | - | sim_failed |
| 62 | 3 | uct-186 | new_topology | b968a34ae961 | screen_failed | S2 -2119 % S4 -9950 % S6 -4902 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | a83a2932e4ec | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | ba2d7db17d92 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 81ece32d5d67 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | c7a7c648c2ba | screen_failed | S2 -863550 % S4 -4058684 % S6 -1918689 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 875a6ff49d99 | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 5c6348aa5e91 | screen_failed | S2 -11 % S6 -24 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 501d0f230f11 | screen_failed | S2 -13 % S4 -60 % S6 -63 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 6ba2fedcf510 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 444095bcdab5 | screen_failed | S2 -598664 % S4 -2813719 % S6 -1352120 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | d1464dc792c4 | screen_failed | S2 -10123 % S4 -47585 % S6 -22271 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 861e97b41b1d | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 2a3df1d77318 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 8d94dce24779 | screen_failed | S2 -60 % S4 -245 % S6 -125 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 24d0d6f5b362 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 8ee93f8dcb5f | screen_failed |  | - | - | - | sim_failed |
| 68 | 1 | uct-202 | new_topology | d83a98c07ad2 | screen_failed | S2 -6098 % S4 -28659 % S6 -13068 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | b989fc6c208d | screen_failed | S2 -12 % S4 -58 % S6 -28 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | 6c38735bc2c7 | screen_failed | S6 -26 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 43c65d803e06 | screen_failed | S2 -140 % S4 -660 % S6 -313 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 55cab9bf834b | screen_failed | S2 -1967 % S4 -9246 % S6 -4328 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 275d8f2f412a | screen_failed | S2 -797295 % S4 -3747284 % S6 -1771568 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | b166da852d42 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 5f74e1617c3e | screen_failed | S2 -14 % S4 -68 % S6 -32 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 3eeb97e8a27d | screen_failed | S2 -519624 % S4 -2442239 % S6 -1197063 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | fa3eb4dcc652 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | b37b47b1a5f3 | screen_failed | S2 -930454 % S4 -4373134 % S6 -2047000 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 43d53120f182 | screen_failed | S2 -15 % S4 -72 % S6 -34 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 5d8be57f75cd | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 98730b9e4dfc | screen_failed | S2 -25870 % S4 -121578 % S6 -57848 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 945e792566e4 | screen_failed | S2 -9 % S4 -37 % S6 -19 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 83432192a088 | screen_failed | S2 -12 % S4 -48 % S6 -26 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | de9d2fdc79b1 | screen_failed | S2 -6814 % S4 -32028 % S6 -15184 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 62310afac8c9 | screen_failed | S2 -889443 % S4 -4180383 % S6 -1976180 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | 183d923454bd | screen_failed | S2 49 % S4 132 % S6 61 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 9d58665f2e9f | screen_failed | S2 -331 % S4 -1556 % S6 -728 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | fe647a86a367 | screen_failed | S2 -329 % S4 -1543 % S6 -713 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 64e4a6dbe19f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 6c33ff330684 | screen_failed |  | - | - | - | sim_failed |
| 75 | 3 | uct-225 | new_topology | 774692971165 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 1d9cb8613ecb | screen_failed |  | - | - | - | sim_failed |
| 76 | 2 | uct-227 | new_topology | e6db2cb06ab2 | screen_failed | S2 -380 % S4 -1805 % S6 -855 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | c829a62594e2 | screen_failed | S4 0 % S6 -30 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 51dca542148e | screen_failed | S2 -974504 % S4 -4580169 % S6 -2143909 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 01145aba9d01 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | c828f995fe5d | screen_failed | S2 -879700 % S4 -4134589 % S6 -1935341 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 282266c58210 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | c96ba6f2a56f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | 599c88868393 | screen_failed | S2 -888 % S4 -4174 % S6 -1948 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | 44130ab97569 | screen_failed | S2 -44 % S4 -205 % S6 -95 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | 49f0a8154045 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | 1610b8db9479 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | 2ee2ec75964d | screen_failed | S2 -13283 % S4 -62428 % S6 -29222 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 0cc7437c0c1e | screen_failed | S2 -713493 % S4 -3353312 % S6 -1590098 % | - | - | - | underpower |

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

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3774 s |
| model calls | 80 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2996 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 23301 s |
| simulation wall time | 3772 s |
| screening simulations | 2826 |
| screening wall time | 3592 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 239 / 0 / 0 |
| structures / passed the screen | 239 / 0 |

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
