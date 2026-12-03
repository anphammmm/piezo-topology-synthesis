# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/uct/seed1`. Stop reason: **time_budget**. Selected design: **c0091** (uct-030).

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
| 1 | 1 | uct-001 | new_topology | dcc4f1229e9d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 0adfaba9f9cd | screen_failed | S2 6 % S4 9 % S6 1 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 8ef0de9671e9 | screen_failed | S2 -5011 % S4 -7354 % S6 -3045 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 456aac09a141 | screen_failed | S2 -254478 % S4 -374242 % S6 -74923 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | b61db75ba56c | screen_failed | S2 -16 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 9c7800a08902 | screen_failed | S2 -664393 % S4 -977048 % S6 -195410 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | e1d4d569a3a1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 28bee71a5f3c | screen_failed | S2 2 % S4 1 % S6 0 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | c26590e38ded | screen_failed | S2 -18 % S4 -26 % S6 13 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 72f1fe225ed6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 6405dd8edc1f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 43add12aa2ce | screen_failed | S2 -5181 % S4 -7619 % S6 -1524 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 40dbc2f0b0fd | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 4ca53fd08f20 | evaluated | S2 127 % S4 146 % S6 51 % | c0001 | 0/6 | 10.04 | underpower / ripple |
| 5 | 3 | uct-015 | new_topology | de27500fe7e1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 4fb9c9c2fcff | screen_failed | S2 -42296 % S4 -62199 % S6 -12484 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | fa94fcc0c693 | screen_failed | S2 -197 % S4 -289 % S6 -110 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | b8b0c121421c | screen_failed | S2 -114 % S4 -190 % S6 23 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 6dec581ef3d7 | screen_failed | S2 -25 % S4 -37 % S6 -7 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 796c0ec45fe1 | screen_failed | S6 -6 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | de3d5fa3b3ea | screen_failed | S2 -143 % S4 -211 % S6 -85 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | b3c3c16df71b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 84bb1dc5dbee | screen_failed | S2 -215379 % S4 -316733 % S6 -76489 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | b4b5606d7d36 | screen_failed | S2 -22 % S4 -32 % S6 -53 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | c9219a09d9b7 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 74a24f031fa0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 595f334853c9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | da417b5d51e1 | screen_failed | S2 -447375 % S4 -657904 % S6 -131581 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 4ed997fc6d4f | evaluated | S2 184 % S4 219 % S6 91 % | c0042 | 0/6 | 7.12 | underpower / overvoltage / ripple |
| 10 | 3 | uct-030 | new_topology | ed489dd5100b | evaluated | S2 151 % S4 183 % S6 80 % | c0043 | 0/6 | 13.92 | underpower / overvoltage / ripple |
| 11 | 1 | uct-031 | new_topology | e04d96862ad4 | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | bbfe8fccb941 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 3216978cbb4b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 0ea334c2e444 | screen_failed | S2 -100 % S4 -147 % S6 -53 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 94f145ed8dda | screen_failed | S2 -32 % S4 -47 % S6 -10 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | e644d3db51a6 | screen_failed | S2 -143 % S4 -231 % S6 -79 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 14fc4a1a501f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | b2d4e938faca | screen_failed | S2 -159880 % S4 -235118 % S6 -56725 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 9b200e7aaf2a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 262abe8a1230 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 41ee0d0442af | screen_failed | S2 -10 % S4 -13 % S6 -3 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 257f7c13be38 | screen_failed | S2 -517079 % S4 -760411 % S6 -152090 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 009353c6816a | screen_failed | S2 -296689 % S4 -436308 % S6 -105325 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 9e24e689bcf1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | ed6a57d8d37c | screen_failed | S2 -533714 % S4 -784874 % S6 -158262 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | dac23b25135b | screen_failed | S2 -67 % S4 -104 % S6 -36 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | aa710ef406d2 | screen_failed | S2 -13251 % S4 -19487 % S6 -7789 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 36657d779962 | screen_failed | S2 -278682 % S4 -409826 % S6 -88964 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 1d4fc89a280b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | a8acfd508268 | screen_failed | S2 -537843 % S4 -790946 % S6 -166501 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 75ede6e3c95c | screen_failed | S2 1 % S4 1 % S6 7 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 38c6a5323f2b | screen_failed | S2 -334 % S4 -491 % S6 -190 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 1893946702a7 | screen_failed | S2 -141 % S4 -164 % S6 -86 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | f3558a3609b7 | screen_failed | S2 -29 % S4 -40 % S6 -10 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | f830db863b7a | screen_failed | S2 -4 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 0db95e051551 | screen_failed | S2 -69304 % S4 -101918 % S6 -20384 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | ff5ea463de29 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | f98b16c7d60f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 3e0437de772e | screen_failed |  | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 8bff43d7cb4d | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | ea16829fb00c | screen_failed | S2 5 % S4 -23 % S6 -8 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 0ae2d94491af | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | e200981b3970 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 5b45fbe79727 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 0c532d6a193b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 735984871a77 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 0f966dc361d3 | screen_failed | S2 -407115 % S4 -598699 % S6 -129773 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 341cdd3b79df | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | db043413a0ae | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | e6b7e1749866 | screen_failed | S2 -16 % S4 -26 % S6 -4 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | bc9ac866ee1f | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 6c89890280ff | screen_failed | S2 -85 % S4 -145 % S6 -45 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 12cf15da5a0c | screen_failed | S2 -296687 % S4 -436305 % S6 -105325 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 40d6930b9d48 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 1a6f7184ab00 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 6d42224ce063 | screen_failed | S2 -201315 % S4 -296051 % S6 -71810 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | af85e683470c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | de47189afbc2 | screen_failed | S2 -4940 % S4 -7265 % S6 -1598 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 55c7472186c7 | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | baecd0829f3b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 192bc16df181 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | d72158e63f8a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 6dbe429e3841 | screen_failed | S2 -66 % S4 -98 % S6 -37 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 0ce4d8d7999d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 7730024c826f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 2467599479dc | screen_failed | S2 -503 % S4 -740 % S6 -337 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | b2351159d232 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 525a76ef6165 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 4666c00842dd | screen_failed | S2 -1967 % S4 -2893 % S6 -1152 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 17c2082417df | screen_failed | S2 -663185 % S4 -975272 % S6 -195054 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 6f0c222c08e6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | ec07476e17df | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 14c0c5455286 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | cac833989ae4 | screen_failed | S2 -2557 % S4 -3761 % S6 -752 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | aeca8cc7c955 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 942a11cee354 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | c96667327da3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 98135af3555c | screen_failed | S2 -653267 % S4 -960687 % S6 -192137 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | f1a8a7e64a98 | screen_failed | S2 -84 % S4 -125 % S6 -23 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 93b98d8942d1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | faf6f7a45898 | screen_failed | S2 -281430 % S4 -413868 % S6 -87983 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | d1ad083a7381 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | d6a37b579040 | screen_failed | S2 -63 % S4 -93 % S6 -31 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 57dec7227db0 | screen_failed | S2 -27352 % S4 -40223 % S6 -8811 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | e02e332284ba | screen_failed | S2 -35 % S4 -51 % S6 -13 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 1b0e3905fdc5 | screen_failed | S2 -125 % S4 -184 % S6 -37 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 7811793b07ea | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | f430f6de224f | screen_failed | S2 -67 % S4 -98 % S6 -34 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | b3aa8a65dbdf | screen_failed | S2 29 % S4 2 % S6 5 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | af038f305995 | screen_failed | S2 -613802 % S4 -902650 % S6 -180530 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 9d9256c070a2 | screen_failed | S2 -33 % S4 -48 % S6 -13 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | a3adf23d9a67 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | ab87da98e5a2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 862670963844 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 9bbd59a0a927 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 175b23e7701a | screen_failed | S2 -3 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 08cce9cc1da2 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 1e413382f8a6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | fab5813a30bb | screen_failed | S2 11 % S4 16 % S6 12 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 6d45bfc992bf | screen_failed | S2 -5656 % S4 -8318 % S6 -1834 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 54a4a820e6d9 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 613116ff18fa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | e70cd3a5d20e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 60a4be2a0478 | screen_failed | S2 -94 % S4 -139 % S6 -50 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 2c8e967d27b2 | screen_failed | S2 -4383 % S4 -6446 % S6 -2582 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | f6cc5a8ce1f1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 2fdb78faf182 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 28c7b7f304e5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | fcd2b44e4c0a | screen_failed | S2 -216 % S4 -279 % S6 -129 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 9ac7d86d8779 | screen_failed | S2 -648807 % S4 -954128 % S6 -190826 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | ebfc0358812c | screen_failed | S2 -937 % S4 -1378 % S6 -292 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 09d3c646b48c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | f6db5228f8a2 | screen_failed | S2 -607865 % S4 -893919 % S6 -178784 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 93f1092eaa5b | screen_failed | S2 -145 % S4 -212 % S6 -79 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | ade0a5486150 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | f137fc2cf065 | screen_failed | S2 -21 % S4 -31 % S6 -55 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 431936de6fd4 | screen_failed | S2 -73 % S4 -107 % S6 -39 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | de8be0a2032f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-014 | 48 | 10.04 | 10.30 | c0040 | 0/6 |
| c0043 | uct-030 | 48 | 13.92 | 17.41 | c0091 | 0/6 |
| c0042 | uct-029 | 48 | 7.12 | 7.12 | c0100 | 0/6 |

148 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0091**: uct-030 (origin size, topology ed489dd5100b)

```
D1 D 0 pzn DSCH
S1 S pzp pzn ctrl=G1
L1 L 0 n1 0.000102
L2 L out pzp 0.00273
C1 C n1 out 2.08e-07
G1 SYNC ton=2.19e-06s phase=-0.0618 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.56 | 2.7 | 291 | 0.0435 | 19.9 | 36.8 | ok | ok | **FAIL** | ok | ok |
| S2 | 2.51 | 2.65 | 296 | 0.106 | 9.27 | 18.7 | ok | ok | **FAIL** | ok | ok |
| S3 | 7.96 | 7.98 | 48.4 | 0.0265 | 13.5 | 20.2 | ok | **FAIL** | ok | ok | ok |
| S4 | 2.59 | 2.69 | 230 | 0.107 | 6.69 | 11.8 | ok | ok | **FAIL** | ok | ok |
| S5 | 2.17 | 2.29 | 265 | 0.0268 | 31.3 | 52.8 | ok | ok | **FAIL** | ok | ok |
| S6 | 1.67 | 1.86 | 407 | 0.0945 | 14.1 | 37.1 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.48 | 2.6 | 274 | 0.0589 | 13.1 | 22.1 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.87 | 3.02 | 313 | 0.0263 | 37.5 | 72.8 | ok | ok | **FAIL** | ok | ok |
| H3 | 9.82 | 9.84 | 34.1 | 0.0297 | 9.65 | 17.4 | ok | **FAIL** | ok | ok | ok |
| H4 | 1.96 | 2.12 | 344 | 0.107 | 8.23 | 18 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0091: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.291 | <= 0.05 | -4.82 |
| search | S2 | ripple | 0.296 | <= 0.05 | -4.91 |
| search | S3 | vout_max | 7.98 | <= 3.6 | -1.22 |
| search | S4 | ripple | 0.23 | <= 0.05 | -3.60 |
| search | S5 | ripple | 0.265 | <= 0.05 | -4.31 |
| search | S6 | vout_min | 1.67 | >= 1.8 | -0.07 |
| search | S6 | ripple | 0.407 | <= 0.05 | -7.14 |
| heldout | H1 | ripple | 0.274 | <= 0.05 | -4.49 |
| heldout | H2 | ripple | 0.313 | <= 0.05 | -5.26 |
| heldout | H3 | vout_max | 9.84 | <= 3.6 | -1.73 |
| heldout | H4 | ripple | 0.344 | <= 0.05 | -5.87 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4669 s |
| model calls | 46 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2706 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 32253 s |
| simulation wall time | 4656 s |
| screening simulations | 1650 |
| screening wall time | 1206 s |
| value sizing wall time | 2264 s |
| designs proposed / invalid / duplicate | 138 / 0 / 0 |
| structures / passed the screen | 138 / 3 |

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
