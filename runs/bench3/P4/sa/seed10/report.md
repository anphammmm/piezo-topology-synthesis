# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/sa/seed10`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | 526a96f97e82 | screen_failed | S2 -10403 % S4 -15330 % S6 -6409 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | a8ea649415ba | screen_failed | S2 -399215 % S4 -587080 % S6 -133001 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 0f96626eab80 | screen_failed | S2 -73907 % S4 -108687 % S6 -44731 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 04d1a049af22 | screen_failed | S2 -1024 % S4 -1523 % S6 -606 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | fbc841242ba7 | screen_failed | S2 -2923 % S4 -4319 % S6 -2047 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 366ae7e96093 | screen_failed | S2 -4987 % S4 -7366 % S6 -3059 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 295709b33541 | screen_failed | S2 -10574 % S4 -15583 % S6 -6515 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 5452076ec7e1 | screen_failed | S2 -932 % S4 -1348 % S6 -547 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | a86e743cd509 | screen_failed | S2 -1170 % S4 -1739 % S6 -674 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 518712228188 | screen_failed | S2 -296799 % S4 -436470 % S6 -105373 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 60c21694af47 | screen_failed | S2 -528813 % S4 -777666 % S6 -163713 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 41ef4bc357b5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 3ae569a27402 | screen_failed | S2 -661486 % S4 -972774 % S6 -194555 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | e3798c573e1d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 6699950c7bca | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 101d556a163b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 82368d64e7d8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | a939494e217a | screen_failed | S2 -565103 % S4 -831034 % S6 -166214 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | fe812a0f53da | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | acf3edf8bf6b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | fe9a70c0816d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 747cb5e4af12 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 19bfd6dabc3e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 2630171bc204 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 6ea4444f996f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 7422915c780e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 8b905b07c31b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 1abf2426c6ef | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | f66211f2cc3f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 986b77c0c032 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | bcd87032112c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 73a1e7dcad15 | screen_failed | S2 -316541 % S4 -465501 % S6 -98885 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | b6794f8ecddf | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | d40a6ef5dc91 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | f14898572147 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 0730c46bfb0c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 30e48d9f055f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 502f38390f4c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 022030b06a36 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | c79b634ce0cf | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 8707ab83d8ec | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 6e72860b799c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 0c57581b2393 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 04746c6804dd | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 4cb895916f92 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 2b4176d41f37 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | da7ffe4b33f7 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 8a18f157e27c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 24a2b8ca2ce0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 140e08f050d4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | f5e375c5ca05 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 8d79435fd313 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | c042ee3a3b44 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 95b10cdf7625 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 656713bef223 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | e8aebc7cc8b4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | efbe49332f8e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 8a9b2b5c65f1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | cfea050c8e2e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | c53e3a379b64 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | c735e53fabc9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 396c7b03df3f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | afc1a338664b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 1825c40eb0b7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | e8548847a241 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | e531b41abd69 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | aacbc40e2078 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | adb114ed5fec | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 4b17f7e57eb0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 54cb51dbc15e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 9b36fbcb2987 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 7f951f671a99 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 9e3cacee1665 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | f835c374127b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 0dd8193a3511 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 6c42ed19bff5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 2e16af327fd5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 157618c560d5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | df486c4dc045 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 0aee04cf6eab | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 963f9dfa3f98 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | b68cef20df52 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 99d6fd56d087 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | ab79ed6523e6 | screen_failed | S2 -19 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | e40c25e76a21 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 1a70250b9e7b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 8d8ec5b08385 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | b9b0b7bfaa22 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 7f6087b80b9f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | d579b22ab1ad | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | aa64e9f08568 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 46fef84c0ca6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 4a5982f7abfc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 3ce3b0b48f1b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | f8e80162ddd6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | ff88f0e65d9b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 5b686e6f37e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | b940197e9132 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 5772d24172ff | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 395c49ce942d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | aa04a69567b7 | screen_failed | S2 -674 % S4 -991 % S6 -390 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | ade13d8734bd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | e4543dfc267b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 43a2e1050e22 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 16aeafd5b7e2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 8fff8c09984c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 2c9f41375c20 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | fa15290d0ec2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 7fbe00718f15 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | e9457b5f6545 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | c79984c0a861 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 2984f8e48272 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 13115d0ac9ac | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 4ce289eae1a8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | d49168dcafa0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 833018477dcc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | bbae058358c4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 98d045b4238f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | cd6cd204f8ea | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 956a52331ac1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | e24fceb715f2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 8703bfc4c412 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | b925acdf5024 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | d01337b65421 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | d92c12308bac | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | c2ad101fd428 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | c76ae85e9d63 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 91c0224c2c4c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 65c147aad6ac | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 84b18efe25aa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 247a82bef4fd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 0b6942cc2ba1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 5a6955029166 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 8a18c3e19729 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | f0deb2774fca | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 7a323307b722 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | ef85a538d62e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | fbe61ea2398b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 918a1d2fba61 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 56977c09b4c9 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 05bae87d583d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | d743077d8663 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | bd2bae39db74 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 05f826f416e8 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 73760afaa9a6 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 75d63e0d1283 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 9641cfb1ca6e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 94f638740fab | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 7ad9de24215c | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 72858af42d2e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | ab62d0c06929 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 63794c704c21 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 8457de8cba9b | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 025869957728 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 8b70e1cb57b0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 251a0df10b37 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 0786bc109aec | screen_failed |  | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 9f37f7078846 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 45dcb3be9495 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 6528e857b87e | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | b1507883953c | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | d6a4384e3908 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | fe59517c16db | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 25cecf005559 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 1622038e7c55 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 1cc461dcb1ef | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | 6c5a2bd25160 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 5123f6c04ebb | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 0e37bd8697f5 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | 85f71517a236 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | d853f60daac1 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 21b62db601fe | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | ec69f0ef7ef3 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 0dff57388df1 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 4e02aa803e7b | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 448e47dcb394 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | 536c457d1247 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | c8302268cd97 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | af0682f92fae | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 8f1e6852331e | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 380391a1fe4f | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | f42da2c17c25 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | d62dc3bcf94c | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | 07ab54d67d9b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | 95deebdfc8bd | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | 2d6f1157b837 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | 9863374dffba | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | 3a6103a47b62 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | 56d18d107c1b | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | febadf668386 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | 8eb99e19632e | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 8ee8c728380f | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | 84bd436bdc1d | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | 137b33c9632c | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | 999fcc3ca749 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | 002af49f54c4 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 7d7f9c766478 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | d40a7352c1b6 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | 92a4d180861d | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | 4d3cb3ab3a56 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | 4184fc8b05d8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | c45b6bf60048 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | a706f8e09dda | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | b0ee795c3b6b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 7c725a17a172 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | b66a567dcc15 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | 62140d01ae73 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | 8504629d653f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | e23a3a414920 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | 05fb2d47f042 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | 10fe391bcb33 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 9d7d54c3159f | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | e072ef7fbb06 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | bb03c3883ea6 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | 0b3d35d4604b | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | 1db88100611c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | e575fd8b9805 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | 2f25f9839ac6 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | b08884c8ac07 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | 747ac4cdddbc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | a3596a4ec9f4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | f33714dd2899 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | cdfb680b8045 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | b79bd7467926 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | b084afe7257e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 76 | 1 | sa-226 | new_topology | 40ea102d05e4 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 76 | 2 | sa-227 | new_topology | 6447a3504451 | screen_failed | S2 -0 % S4 0 % S6 1 % | - | - | - | underpower |
| 76 | 3 | sa-228 | new_topology | 778ad12fd92b | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 77 | 1 | sa-229 | new_topology | f36e5f6569eb | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 77 | 2 | sa-230 | new_topology | 74ae5d094c3f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 3 | sa-231 | new_topology | b936197aabb7 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 78 | 1 | sa-232 | new_topology | 16ac0f3daffd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 2 | sa-233 | new_topology | dc882284c00e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 3 | sa-234 | new_topology | 54349f1925c0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 1 | sa-235 | new_topology | 38466d225237 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 79 | 2 | sa-236 | new_topology | 844dd64adcc0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 3 | sa-237 | new_topology | 4c2206b2d849 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 80 | 1 | sa-238 | new_topology | ff942b4240d5 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 80 | 2 | sa-239 | new_topology | 9093e9ff0d3c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 3 | sa-240 | new_topology | a29c5d8c99d6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 81 | 1 | sa-241 | new_topology | 2cbb29db26f5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 2 | sa-242 | new_topology | 1dc62be07b02 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 81 | 3 | sa-243 | new_topology | a669ffdef5f8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 1 | sa-244 | new_topology | 8186d2e48935 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 82 | 2 | sa-245 | new_topology | 5ae28656a9de | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 82 | 3 | sa-246 | new_topology | 82b3de0227c8 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 83 | 1 | sa-247 | new_topology | 4c8ed55d75b1 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 83 | 2 | sa-248 | new_topology | c73daff50560 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 83 | 3 | sa-249 | new_topology | 57f87c4e1e63 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 84 | 1 | sa-250 | new_topology | 634e8436c4e5 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 44 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 88 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.022 | <= 0.02 | -0.10 |
| search | S2 | ripple | 0.0831 | <= 0.05 | -0.66 |
| search | S2 | startup | 0.518 | <= 0.4 | -0.30 |
| search | S2 | settled | 0.0873 | <= 0.02 | -3.37 |
| search | S3 | vout_max | 4.21 | <= 3.6 | -0.17 |
| search | S3 | settled | 0.0314 | <= 0.02 | -0.57 |
| search | S4 | vout_min | 1.79 | >= 1.8 | -0.00 |
| search | S4 | ripple | 0.0571 | <= 0.05 | -0.14 |
| search | S4 | startup | 0.759 | <= 0.4 | -0.90 |
| search | S4 | settled | 0.0621 | <= 0.02 | -2.10 |
| search | S5 | vout_min | 1.74 | >= 1.8 | -0.04 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 1.55 | >= 1.8 | -0.14 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | startup | 0.412 | <= 0.4 | -0.03 |
| heldout | H1 | settled | 0.0361 | <= 0.02 | -0.80 |
| heldout | H3 | vout_max | 4.95 | <= 3.6 | -0.38 |
| heldout | H3 | settled | 0.0381 | <= 0.02 | -0.90 |
| heldout | H4 | vout_min | 1.63 | >= 1.8 | -0.10 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0378 | <= 0.02 | -0.89 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2057 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 11848 s |
| simulation wall time | 2054 s |
| screening simulations | 3003 |
| screening wall time | 1908 s |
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
