# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/ga/seed2`. Stop reason: **sim_budget**. Selected design: **c0010** (ga-239).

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
| 1 | 1 | ga-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -80052 % S4 -533683 % S6 -181470 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 547a697fdb7a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -71141 % S4 -474268 % S6 -164033 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | fce7e75218a6 | screen_failed | S2 -10 % S4 -69 % S6 -23 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 714ba2f5010f | screen_failed | S2 -27 % S4 -179 % S6 -60 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | cdeee3a3144d | screen_failed | S2 -73 % S4 -489 % S6 -222 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 930307206cf8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 3c1893acad39 | screen_failed | S2 -143975 % S4 -959829 % S6 -316746 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 57e9a5e798e8 | screen_failed | S2 -136190 % S4 -907934 % S6 -299644 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 92aa7286aed1 | screen_failed | S2 -18 % S4 -117 % S6 -39 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 68062567e1a1 | screen_failed | S2 -61486 % S4 -409910 % S6 -141826 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 1f6cd5b5aaa9 | screen_failed | S2 -87 % S4 -577 % S6 -191 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 7737b63c9d81 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | af67039689d4 | screen_failed | S2 -109432 % S4 -729545 % S6 -247951 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | b8f69fd8f41b | screen_failed | S2 -8 % S4 -131 % S6 -28 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | ca4bbca73840 | screen_failed | S4 -28 % S6 -10 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 7a655cf4a62d | screen_failed | S2 -10 % S4 -69 % S6 -24 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 573d0c98f8f4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 16c674026d73 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 13a53fb379e4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 1f2c35e6459f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 5d0e983716c1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 37ff6f48fc86 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 6126665a34c8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 2dfde7313321 | screen_failed | S2 -10 % S4 -67 % S6 -23 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 281dcac940ac | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | db8bec721da6 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 75092f0ab5c6 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 1e6ff984ffd2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 77cadaa5b604 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 9639cb234a2a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 1218ab980bc6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 2f1258de764c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 37bbc014bb0b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 127d6018f3b7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 2be7ef6c90b2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | efde1fd7e4e5 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | c57e9bc86459 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 75614b760b14 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | aa5563828a2a | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | a7fe034a49b9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 33b12a6e1f60 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | cc656d458b93 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 1879b4a71d41 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 8254fc0c2bff | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 0f73835ab830 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 854d197425ba | screen_failed | S2 -140 % S4 -720 % S6 -304 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 0bf26fc68427 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 0445294fef26 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | f1501b1e05f7 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 4f90a13f343a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 6fc3516218c9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 3e041f0238ac | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | b8d98bd2b60e | screen_failed | S2 -9 % S4 -36 % S6 -13 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | a57be679233d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | fed74e5080c9 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | f066629c0e92 | screen_failed | S2 -0 % S4 -2 % S6 -6 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 3c86e7acf25d | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | b94dadf940fd | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 7459ad33dacf | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 7416d297cbe4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | c1d6fba189fc | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 0a5dec3c2f70 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 5e301863f980 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 047d701ca8ec | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | ea7138ea7ca1 | screen_failed | S2 0 % S4 23 % S6 1 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 87f32614c79f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 3462508cf326 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 6844945aa38f | screen_failed | S2 0 % S4 6 % S6 1 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | dc601f508482 | screen_failed | S2 -0 % S4 -1 % S6 -4 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | dd6acd00a013 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | d02f47be2a03 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 2cabeba9f8dd | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | e9aac36d16e0 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 7684ef8631de | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 67747eea6fb1 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 0a18b50e64f6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 501765588629 | screen_failed | S2 0 % S4 2 % S6 6 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 49da1bf82a13 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 61bcf0011e0e | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 066e9be8dcc1 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 226c984d52c8 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | d3fbd7571184 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 5f78119a5eb6 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 04dcb2b0bb80 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | bbeae80da75b | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 0f8659394d63 | screen_failed | S2 -117633 % S4 -784222 % S6 -266506 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | d9ea071147bb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | abd723a76f39 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 92c8a4a4cc7e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | f37763175831 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 111a8bcbfe70 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | cadb0922108e | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 4a34644fd16c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | d395c54457f5 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | aa2c5fc97164 | screen_failed | S2 -2 % S4 -8 % S6 -5 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 3d789fb66778 | screen_failed | S2 -54 % S4 -357 % S6 -125 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 8b84fb34fe53 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 955afe4f460b | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | b418b6b93803 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | cabd18ec8344 | screen_failed | S2 -0 % S4 -2 % S6 -6 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 596a51fd7d0e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 6726252c97e7 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 0344607ed8ea | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | df29deb3fb84 | screen_failed | S2 -1 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 95c52ed3f3f4 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | dd6dc0d502c0 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | bfc8329cfaf5 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 2d34038efe2f | screen_failed | S2 -0 % S4 -2 % S6 -5 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 7f655b3f072e | screen_failed | S2 -77885 % S4 -519233 % S6 -179547 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 23ce3d09adc1 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 41b7bff62150 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 64eaa8e00006 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 7e258510e537 | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 2360793788bf | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 02b6cb15d580 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | e5adaa46b161 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 12e7523bd9e2 | screen_failed | S2 0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 6cf9d6c003eb | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | d55684b60e54 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 9df990883615 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | dcc8a3cb70d2 | screen_failed | S2 -3 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 06bc8d40cb52 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 26b9e7337349 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 52588097cddf | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | f77425cc10c2 | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 5b4e0376fa2a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 6e407258b7ee | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 861f174bd990 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 57d33e63d433 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 9852d846f478 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | bfa2061c2a17 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | a75e9b173cf4 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 9d196f695d1a | screen_failed | S2 -3 % S4 -27 % S6 -7 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 87ab152137c3 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | c6ecfaee3e5b | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 7da4d9397df9 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | fbfbfbdea948 | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 86d8a9c1198d | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | fca42e1dda17 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | cc02d128a3b5 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | c2399e76b499 | screen_failed | S2 -60536 % S4 -403573 % S6 -139633 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 67547edebc8a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 8aefc6708a6c | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | a11be3cfed6c | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 898519333ff8 | screen_failed | S2 -4 % S4 -27 % S6 -8 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | eb7efe7da983 | screen_failed | S2 -0 % S4 -2 % S6 -4 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 38be690c2ec0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 7643d8334e86 | screen_failed | S2 -3 % S4 -24 % S6 -7 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | db056f0610f3 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | e8dabe0761b2 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | b5c9b86efd7f | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 3c9383940bd9 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 6853bd85d373 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | ac4d4628c0c0 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 6eb8b3e7ef77 | screen_failed | S2 -0 % S4 -2 % S6 -7 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | bbf21434d7bf | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | c6022d74018a | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 241fd9827d00 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 9b1accaa9ec8 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 54ae224957fb | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 41715e89f5ff | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 6ac4b51fe5d0 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | ac8bd91aae4f | screen_failed | S2 1 % S4 -0 % S6 1 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | 12d711f7f5c2 | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | 2f8aef10b289 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 7669dd7231b8 | screen_failed | S2 -0 % S4 -3 % S6 1 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | e36e601c9457 | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 79334edc13d2 | screen_failed | S2 -144546 % S4 -963638 % S6 -318000 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | aad0485a2e3a | screen_failed | S2 -1 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | 0314bcc82188 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | c2607f21e78d | screen_failed | S2 -0 % S4 -3 % S6 1 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 9e5d5ad4f629 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 327a535a3dbb | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | 724691e2d1c9 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | dcdce1576def | screen_failed | S2 0 % S4 -1 % S6 2 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | bbd1d8d47b71 | screen_failed | S2 1 % S4 30 % S6 1 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | 1f97b30c9b4d | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | b286f55a120a | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | ec355e929a4a | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | f9fc40969d73 | screen_failed | S2 -3 % S4 -16 % S6 -9 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | 18fb2bde5218 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | a227b73ce1a8 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | fdb595159846 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | f86686f6549e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | b2fbc23c7752 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | ec0af33a5b16 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | 2fb2179924d3 | screen_failed | S2 3 % S4 38 % S6 9 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | 0c84afd01edf | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 6b906bac0808 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | 16aea37cdcb3 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | 20363acda04b | screen_failed | S2 1 % S4 -0 % S6 1 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 47b1892b7458 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | 7d480c06c767 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | 73249f6e0a9a | screen_failed | S2 1 % S4 21 % S6 0 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | b6fbb4c2ad7d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | a87b494e865e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | 9ef5bf94c66d | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | 5b267f55b113 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | fa89f865b066 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 78d33f572bc1 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | d6bb76e5d772 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | b97033d6fbc3 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | 312d3ba33f34 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | 5506c86da1fb | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | 62787e7fafaa | screen_failed | S2 3 % S4 3 % S6 20 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | 2659670f3eb0 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | 6c9982d77b69 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | 7af534354f1e | screen_failed | S2 3 % S4 38 % S6 12 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | be26e7d9118f | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | e6ffe87f4492 | screen_failed | S2 2 % S4 33 % S6 3 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | 51860e638ce0 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | cb22a322d386 | screen_failed | S2 -0 % S4 -2 % S6 -4 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | e3229c5beaf8 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | ad059afe85a4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | 288f9d603b5f | screen_failed | S2 -39 % S4 -146 % S6 -73 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 83e8caaef57b | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | b7312268d884 | screen_failed | S2 -0 % S4 -2 % S6 -8 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | 482d1896a85d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | 10fc62f60127 | screen_failed | S2 2 % S4 36 % S6 5 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | 3c79ad1e6d95 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | e12755df56be | screen_failed | S2 1 % S4 30 % S6 1 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | f7360944e709 | screen_failed | S2 -1 % S4 -9 % S6 -42 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | 205ab6d1bd04 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | 905ab88454e8 | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | 9f022d2f5d2e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | 4766360de091 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | d046b58631a1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | 15dea73d8148 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | d651c299e081 | screen_failed | S2 2 % S4 34 % S6 7 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | 87363038ad25 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | d9622b5882dd | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | 70bd584337ed | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | 0c52a14f7535 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | 42931d4692ac | screen_failed | S2 3 % S4 37 % S6 8 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | 112e98d9913b | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 458b8f2838c9 | screen_failed | S2 -70 % S4 -355 % S6 -167 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | a40cea41828b | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | 50a5982dfcc7 | evaluated | S2 68 % S4 250 % S6 131 % | c0001 | 0/6 | -3.85 | underpower / ripple |
| 80 | 3 | ga-240 | new_topology | efd166ea8b4d | screen_failed | S2 -1 % S4 -3 % S6 1 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | c972538f2ab6 | screen_failed | S2 1 % S4 3 % S6 0 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | a702cece9abe | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | e1475ee6234d | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-239 | 16 | -3.85 | 1.39 | c0010 | 0/6 |

18 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0010**: ga-239 (origin size, topology 50a5982dfcc7)

```
C1 C pzn out 6.66e-08
C2 C pzn out 1.14e-08
D1 D pzp pzn DZ33
L1 L pzp n2 7.8e-05
C3 C pzn out 6.31e-09
C4 C pzn out 4.65e-08
D2 D 0 n2 DSCH
L2 L pzp n2 0.000124
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.00844 | 3.17 | 147 | 0.00723 | 0.00759 | 25.3 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 0.000493 | 3.01 | 56.2 | 0.00735 | 0.00211 | 25.3 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 0.408 | 3.32 | 1.47e+03 | 0.00645 | 0.254 | 91.1 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| S4 | 0.125 | 2.85 | 905 | 0.00802 | 0.105 | 0.787 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| S5 | 0.0241 | 3.19 | 249 | 0.00901 | 0.0174 | 20.3 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| S6 | 0.00187 | 3.24 | 931 | 0.00739 | 0.413 | 18.6 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.03 | 3.06 | 360 | 0.00778 | 0.0289 | 6.07 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| H2 | 0.00168 | 3.16 | 75.8 | 0.00588 | 0.00299 | 37.5 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 1.1 | 3.24 | 2.88e+03 | 0.00636 | 0.26 | 118 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| H4 | 1.33e-06 | 3.27 | 2.25e+03 | 0.00712 | 4.4 | 29.3 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0010: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 0.00844 | >= 1.8 | -1.00 |
| search | S1 | ripple | 0.147 | <= 0.02 | -6.34 |
| search | S2 | vout_min | 0.000493 | >= 1.8 | -1.00 |
| search | S2 | ripple | 0.0562 | <= 0.02 | -1.81 |
| search | S3 | vout_min | 0.408 | >= 1.8 | -0.77 |
| search | S3 | ripple | 1.47 | <= 0.02 | -72.54 |
| search | S3 | settled | 0.0692 | <= 0.01 | -5.92 |
| search | S4 | vout_min | 0.125 | >= 1.8 | -0.93 |
| search | S4 | ripple | 0.905 | <= 0.02 | -44.26 |
| search | S4 | settled | 0.0318 | <= 0.01 | -2.18 |
| search | S5 | vout_min | 0.0241 | >= 1.8 | -0.99 |
| search | S5 | ripple | 0.249 | <= 0.02 | -11.44 |
| search | S5 | settled | 0.0119 | <= 0.01 | -0.19 |
| search | S6 | vout_min | 0.00187 | >= 1.8 | -1.00 |
| search | S6 | ripple | 0.931 | <= 0.02 | -45.53 |
| heldout | H1 | vout_min | 0.03 | >= 1.8 | -0.98 |
| heldout | H1 | ripple | 0.36 | <= 0.02 | -17.00 |
| heldout | H1 | settled | 0.0123 | <= 0.01 | -0.23 |
| heldout | H2 | vout_min | 0.00168 | >= 1.8 | -1.00 |
| heldout | H2 | ripple | 0.0758 | <= 0.02 | -2.79 |
| heldout | H3 | vout_min | 1.1 | >= 1.8 | -0.39 |
| heldout | H3 | ripple | 2.88 | <= 0.02 | -143.01 |
| heldout | H3 | settled | 0.0462 | <= 0.01 | -3.62 |
| heldout | H4 | vout_min | 1.33e-06 | >= 1.8 | -1.00 |
| heldout | H4 | ripple | 2.25 | <= 0.02 | -111.37 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2304 s |
| model calls | 82 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3195 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14614 s |
| simulation wall time | 2300 s |
| screening simulations | 2919 |
| screening wall time | 2028 s |
| value sizing wall time | 90 s |
| designs proposed / invalid / duplicate | 243 / 0 / 0 |
| structures / passed the screen | 243 / 1 |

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
