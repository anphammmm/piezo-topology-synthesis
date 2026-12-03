# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/uct/seed2`. Stop reason: **time_budget**. Selected design: **c0025** (uct-082).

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
| 1 | 1 | uct-001 | new_topology | 443bccbe503f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | e2ef884aef10 | screen_failed | S2 -224107 % S4 -1049009 % S6 -504306 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | c56953845ed1 | screen_failed | S2 -200 % S4 -782 % S6 -438 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 116b469a6781 | screen_failed | S2 -259 % S4 -1212 % S6 -551 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 48b0b7d2202c | screen_failed | S2 -1 % S4 -4 % S6 -10 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | be643e8a26a2 | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 21ad173bb8b6 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 8da79a052752 | screen_failed |  | - | - | - | sim_failed |
| 3 | 3 | uct-009 | new_topology | c2a6a572f314 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 6b11487a9c2b | screen_failed | S2 -370228 % S4 -1732981 % S6 -803394 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 30b87fa0a649 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 10dbe7c73555 | screen_failed | S2 -385 % S4 -1800 % S6 -816 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | bb591a63385a | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 0068623b14be | screen_failed | S4 -48 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | dc62598ab40c | screen_failed | S2 -448575 % S4 -2099714 % S6 -954415 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 4a0895ec6ac2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 22f026de0b9d | screen_failed | S2 -25 % S4 -119 % S6 -54 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 590fddef9ced | screen_failed | S2 -27 % S4 -128 % S6 -58 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | ebf938e1aaf3 | screen_failed |  | - | - | - | sim_failed |
| 7 | 2 | uct-020 | new_topology | bd2f248a4756 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 4f3e826f6f81 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 112f4add0347 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | f80900425750 | screen_failed | S2 -5227 % S4 -24467 % S6 -11341 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | b84151e51fa8 | screen_failed |  | - | - | - | sim_failed |
| 9 | 1 | uct-025 | new_topology | 7ba0bf19f3e3 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 8dbbcfb225eb | screen_failed | S2 -435371 % S4 -2037905 % S6 -926320 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | c05333f9bc4c | screen_failed | S2 -6374 % S4 -29837 % S6 -13564 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | dc4fb3f25262 | screen_failed | S2 -40 % S4 -189 % S6 -88 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | e1517b9fe34e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 661269bfd136 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | a6cc2df0b91d | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 2028620a7419 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 1b7c0dd919ff | screen_failed | S2 -29 % S4 -136 % S6 -63 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | e001a8eed4d4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 30c4e4dce6ca | screen_failed | S2 -26611 % S4 -124562 % S6 -56619 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 061ff13a43b9 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | edfb0f079149 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 8c4faa77d851 | screen_failed | S2 -139595 % S4 -653422 % S6 -323153 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 26863171a386 | screen_failed | S2 -15 % S4 -65 % S6 -34 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 692b3b1bf912 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 08788c805e91 | screen_failed | S4 -44 % S6 -20 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 9634c5d1a22a | screen_failed | S2 -459579 % S4 -2151220 % S6 -977827 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 9499302bc68c | screen_failed | S2 -1 % S4 -4 % S6 -22 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 384144782d16 | screen_failed | S2 -40 % S4 -186 % S6 -85 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 2a817d1e7d10 | screen_failed | S2 -455267 % S4 -2131039 % S6 -968654 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 0368d1caf79d | screen_failed | S2 -15 % S4 -68 % S6 -31 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 7d5b6c5f1fec | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 93a39483f0e4 | screen_failed | S2 -47 % S4 -218 % S6 -100 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 639c77e139d5 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 80cd99998528 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 2bfdcafd8f15 | screen_failed |  | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 87c67b365fb3 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 3c39338dae5b | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 0515a318f225 | screen_failed | S2 -10 % S4 -48 % S6 -20 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 4716e56644da | screen_failed | S2 -6 % S4 -23 % S6 -12 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 015bf23aad2c | screen_failed | S2 -7 % S4 -41 % S6 -17 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | d0287781ef68 | screen_failed | S2 -18 % S4 -84 % S6 -39 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | e8e8398d34d3 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | f11a91de0380 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 92675555c1c2 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | c117c8741fa8 | screen_failed | S2 -15 % S4 -63 % S6 -30 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | d72ff065c89a | screen_failed | S2 -460527 % S4 -2155657 % S6 -979844 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 9a07ba0834f2 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | f029ad4e18dd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 42d92c5d5ed1 | screen_failed | S2 -456758 % S4 -2138014 % S6 -971825 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | ee5edd391b40 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 0ff7bbd21b33 | screen_failed | S2 -91 % S4 -425 % S6 -198 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 57a981be29ab | screen_failed | S2 -504 % S4 -2358 % S6 -1103 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 191c914fa1af | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | ba46e392cde2 | screen_failed | S2 -207180 % S4 -969770 % S6 -480743 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 9ab99e05e90c | screen_failed | S2 -13 % S4 -57 % S6 -27 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | e7b4190e9781 | screen_failed | S2 -127105 % S4 -594958 % S6 -292998 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | a3552d638c37 | screen_failed | S2 -348783 % S4 -1632600 % S6 -756908 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | afdd90093867 | screen_failed | S2 -112 % S4 -516 % S6 -230 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 27c39eb9af03 | screen_failed | S2 -249489 % S4 -1167821 % S6 -530828 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | e626e32e5812 | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | c181bb04c7de | screen_failed | S2 -18 % S4 -86 % S6 -39 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 9b5f31501b53 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 0ba8a414993a | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | abdfa935a169 | screen_failed | S2 -11 % S4 -49 % S6 -23 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 14d74a6ad6b9 | screen_failed | S2 -452855 % S4 -2119746 % S6 -963521 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | a2d483bfb05e | evaluated | S2 137 % S4 88 % S6 228 % | c0001 | 0/6 | 14.63 | underpower / overvoltage / not_settled / ripple |
| 28 | 2 | uct-083 | new_topology | 5ed097b8b713 | screen_failed | S2 -9 % S4 -44 % S6 -19 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 928695027c04 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | d580bb5ea497 | screen_failed | S2 -14 % S4 -64 % S6 -37 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 1e323f87435c | screen_failed | S2 -2 % S4 -9 % S6 -32 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 253a08a56d4f | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 0a1f6d1a06bf | screen_failed | S2 0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 575d187e84da | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 98a81c02f71d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | c4ba9c96adc9 | screen_failed | S2 -457389 % S4 -2140971 % S6 -973169 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 589a49f2eb74 | screen_failed | S2 -16 % S4 -75 % S6 -34 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 9dbe4edede75 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 9f9885093b58 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | e71575412321 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | de6397bc8d60 | screen_failed | S2 -120 % S4 -563 % S6 -256 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 883d86292bb4 | screen_failed | S2 -10 % S4 -52 % S6 -51 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 75f4ca0f91a4 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 174827e4706d | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 710a9021a5b2 | screen_failed | S2 -10483 % S4 -49073 % S6 -22306 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | c4742e738b0b | evaluated | S2 129 % S4 192 % S6 184 % | c0050 | 0/6 | 3.09 | underpower / overvoltage / ripple |
| 34 | 3 | uct-102 | new_topology | 07bdb80a5c4a | screen_failed | S2 -332867 % S4 -1558102 % S6 -741418 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | d60c50be9c21 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 641b1fe46751 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | a7c3259b6244 | screen_failed | S2 -6 % S4 -43 % S6 -28 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | af27a39415ed | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 94dbee42e1fb | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 090b959a88e8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 0e43563b1db4 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 39b550195127 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 29fcdc3e9bf4 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 8260b461c242 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | dcd4b7433d7e | screen_failed | S2 -25 % S4 -117 % S6 -53 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 3f33d1fca3cb | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | d47b40bad7b1 | screen_failed | S2 -2492 % S4 -11664 % S6 -5302 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 1acfe50d2021 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 04ea84e8fc90 | screen_failed | S2 1 % S4 -1 % S6 0 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | a23a7966d892 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 20345d5a96ad | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | a8cdbadecfbf | screen_failed | S2 -10636 % S4 -49784 % S6 -22632 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | b834b6d25107 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | c0ee035f93f7 | screen_failed | S2 -10 % S4 -48 % S6 -19 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | c622912ce383 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 89b11b92aaf7 | screen_failed | S2 -197098 % S4 -922584 % S6 -427656 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | b3fea02035a0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 5c051a96976f | screen_failed | S2 -308880 % S4 -1445822 % S6 -676100 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | be388c79e86f | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | ac59a4203495 | screen_failed | S2 -324749 % S4 -1520100 % S6 -710722 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 7c0ddbddcb0a | screen_failed | S2 -456673 % S4 -2137620 % S6 -971645 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 328539f37d6e | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 36cf28e73fb4 | screen_failed |  | - | - | - | sim_failed |
| 44 | 3 | uct-132 | new_topology | b4b7089bf607 | screen_failed | S2 -12 % S4 -59 % S6 -27 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 6434a96633ef | screen_failed | S2 -3 % S4 -16 % S6 -35 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 6a53a03bcaa5 | screen_failed | S2 -400 % S4 -1864 % S6 -932 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | ccddf7d9b1d3 | screen_failed | S2 0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 3a6bc1b734b9 | screen_failed | S2 -353730 % S4 -1655759 % S6 -752618 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | cb62e11e307a | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | e6254f51f0d3 | screen_failed |  | - | - | - | sim_failed |
| 47 | 1 | uct-139 | new_topology | da2408127412 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 08f26f8b3627 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 46e9123aee5d | screen_failed | S2 -2369 % S4 -11088 % S6 -5040 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 7e4e33f9585f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | b0f663b1495d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 0becc9bf499c | screen_failed | S2 -122 % S4 -569 % S6 -259 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | bb475c92f8cf | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | bfe86a87806a | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 0b081fc80195 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | a7dc55c87b4e | screen_failed | S2 -47 % S4 -219 % S6 -100 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | de576fc0b2c2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 6ec7146983a2 | screen_failed | S2 -238 % S4 -1115 % S6 -507 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | dea37f2839d8 | screen_failed | S2 -377791 % S4 -1768384 % S6 -803811 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 0b6d1f7bb511 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 66049486b216 | screen_failed | S2 -308776 % S6 -656969 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | a5b1681f4d33 | screen_failed | S2 -180575 % S4 -845244 % S6 -384202 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 69f97c7279b1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | ef6861328ee9 | screen_failed | S2 -78 % S4 -363 % S6 -170 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 3f70372ecc5e | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 1bcc553a92ef | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 61158b582519 | screen_failed | S2 2 % S4 1 % S6 5 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 2f9a73ea4d47 | screen_failed | S2 -129 % S4 -608 % S6 -434 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 73965df45b89 | screen_failed | S2 -4107 % S4 -19224 % S6 -8738 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 2cbdbe00d2ed | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | a12f83b1fc0d | screen_failed | S2 -31 % S4 -145 % S6 -66 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | daad3faec502 | screen_failed | S2 -10 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | cc6ffc49e1bd | screen_failed | S2 -244 % S4 -1143 % S6 -530 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | fdffbccec48f | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | f89557c988f0 | screen_failed | S2 -19157 % S4 -89672 % S6 -42145 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 81967474bba4 | screen_failed | S2 -44 % S4 -207 % S6 -94 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | eab697116496 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | b171696fcfa9 | screen_failed | S2 -1 % S4 -6 % S6 -31 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 7bd0808a90e3 | screen_failed | S2 -431995 % S4 -2022105 % S6 -919139 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 37a0443fcaa7 | screen_failed | S2 -394191 % S4 -1845149 % S6 -838703 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | eb683e576b58 | screen_failed | S2 -455216 % S4 -2130798 % S6 -968545 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | a71c5725ab2a | screen_failed | S2 -458802 % S4 -2147585 % S6 -976175 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 7e714c29386a | screen_failed | S2 -402781 % S4 -1885357 % S6 -856980 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 64a5c171e8d5 | screen_failed | S2 -448243 % S4 -2098159 % S6 -953709 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 4253e9f51d55 | screen_failed | S2 -326451 % S4 -1528064 % S6 -727152 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 1acc9435a482 | screen_failed | S2 -552 % S4 -2585 % S6 -1198 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 8118ed39cca0 | screen_failed | S2 -13 % S4 -63 % S6 -176 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | bc5653efc576 | screen_failed | S2 -432826 % S4 -2025993 % S6 -920906 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 6dbdb044e073 | screen_failed | S2 -327022 % S4 -1530739 % S6 -715726 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 131bb9b9c533 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 188a6fa7ce6c | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 4b76a1eb9515 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 897ed1704720 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 6d0f5204e43b | screen_failed | S2 -2677 % S4 -12525 % S6 -5839 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 7ad5d2a26c40 | screen_failed | S2 -2030 % S4 -9500 % S6 -4480 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | e2718d2dae58 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | d72425e47bcd | screen_failed | S2 -259780 % S4 -1215991 % S6 -563335 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | dd4b452eac3d | screen_failed |  | - | - | - | sim_failed |
| 64 | 2 | uct-191 | new_topology | 47a8afd99c8f | screen_failed | S2 -309211 % S4 -1447368 % S6 -657895 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 5ad44ba78050 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | dc3991df8812 | screen_failed | S2 -511 % S4 -2389 % S6 -1120 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 81ef206b43f5 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | af98dcf095cd | screen_failed | S2 -125079 % S4 -585474 % S6 -287419 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-082 | 48 | 14.63 | 29.40 | c0025 | 1/6 |
| c0050 | uct-101 | 48 | 3.09 | 7.23 | c0098 | 0/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0025**: uct-082 (origin size, topology a2d483bfb05e)

```
D1 D pzp out DZ33
C1 C out pzn 5.28e-07
D2 D pzn pzp DSCH
C2 C 0 pzp 9.47e-09
L1 L 0 pzn 0.000169
R1 R 0 pzn 3.09e+05
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.21 | 3.29 | 154 | 0.125 | 10.3 | 23 | ok | ok | **FAIL** | ok | ok |
| S2 | 2.98 | 3.06 | 158 | 0.173 | 18.9 | 24.8 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.56 | 3.91 | 703 | 0.039 | 2.71 | 93.7 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.68 | 2.7 | 42.8 | 0.358 | 3.27 | 4.71 | ok | ok | ok | ok | ok |
| S5 | 3.19 | 3.26 | 151 | 0.186 | 10.2 | 11.7 | ok | ok | **FAIL** | ok | ok |
| S6 | 3.22 | 3.26 | 95 | 0.156 | 10.4 | 15.9 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.18 | 3.21 | 72.8 | 0.189 | 6.74 | 11.1 | ok | ok | **FAIL** | ok | ok |
| H2 | 3.22 | 3.32 | 195 | 0.105 | 15.3 | 34.4 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.56 | 4 | 880 | 0.0372 | 1.28 | 118 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 3.14 | 3.19 | 120 | 0.173 | 14.5 | 25.4 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0025: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 44 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | ripple | 0.154 | <= 0.05 | -2.08 |
| search | S2 | ripple | 0.158 | <= 0.05 | -2.16 |
| search | S3 | vout_max | 3.91 | <= 3.6 | -0.09 |
| search | S3 | ripple | 0.703 | <= 0.05 | -13.07 |
| search | S5 | ripple | 0.151 | <= 0.05 | -2.02 |
| search | S6 | ripple | 0.095 | <= 0.05 | -0.90 |
| heldout | H1 | ripple | 0.0728 | <= 0.05 | -0.46 |
| heldout | H2 | ripple | 0.195 | <= 0.05 | -2.90 |
| heldout | H3 | vout_max | 4 | <= 3.6 | -0.11 |
| heldout | H3 | ripple | 0.88 | <= 0.05 | -16.60 |
| heldout | H4 | ripple | 0.12 | <= 0.05 | -1.40 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3901 s |
| model calls | 65 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3105 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 23065 s |
| simulation wall time | 3898 s |
| screening simulations | 2343 |
| screening wall time | 3136 s |
| value sizing wall time | 579 s |
| designs proposed / invalid / duplicate | 195 / 0 / 0 |
| structures / passed the screen | 195 / 2 |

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
