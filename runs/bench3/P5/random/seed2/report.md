# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/random/seed2`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -80052 % S4 -533683 % S6 -181470 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 547a697fdb7a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -71141 % S4 -474268 % S6 -164033 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | fce7e75218a6 | screen_failed | S2 -10 % S4 -69 % S6 -23 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 714ba2f5010f | screen_failed | S2 -27 % S4 -179 % S6 -60 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | cdeee3a3144d | screen_failed | S2 -73 % S4 -489 % S6 -222 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 930307206cf8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 3c1893acad39 | screen_failed | S2 -143975 % S4 -959829 % S6 -316746 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 57e9a5e798e8 | screen_failed | S2 -136190 % S4 -907934 % S6 -299644 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 92aa7286aed1 | screen_failed | S2 -18 % S4 -117 % S6 -39 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 68062567e1a1 | screen_failed | S2 -61486 % S4 -409910 % S6 -141826 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 1f6cd5b5aaa9 | screen_failed | S2 -87 % S4 -577 % S6 -191 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 4f975407b3c8 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 425242cd12a9 | screen_failed | S2 1 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | c22294ce8c38 | screen_failed | S2 -130 % S4 -874 % S6 -291 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | efa6b8f84535 | screen_failed | S2 -117953 % S4 -786355 % S6 -267227 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 84a5ca4a39d2 | screen_failed | S2 -5 % S4 -31 % S6 -16 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | 43fab03bbc16 | screen_failed | S4 -7634 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | d1788829cbe6 | screen_failed | S2 -25179 % S4 -167849 % S6 -69058 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 49e23b502ad0 | screen_failed | S2 -73767 % S4 -491781 % S6 -162288 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | c09a28e79ff1 | screen_failed | S2 -241 % S4 -1609 % S6 -604 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 61ada920d30f | screen_failed | S2 -117331 % S4 -782207 % S6 -265823 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | fe684d314d41 | screen_failed | S2 0 % S4 3 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 951b92f327f7 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 97dd7d60aa57 | screen_failed | S2 -1 % S4 -8 % S6 -16 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | d2830b0c885e | screen_failed | S2 -25187 % S4 -167912 % S6 -69070 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 094facc9b71d | screen_failed | S2 -3943 % S4 -26288 % S6 -9049 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | a6190eac3b5a | screen_failed | S2 -1740 % S4 -11602 % S6 -3829 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 687fcd0bbbb1 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | d84cf25bfff1 | screen_failed | S2 -49224 % S4 -328157 % S6 -112208 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 6b7ab583022f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 1674d2b33a81 | screen_failed | S2 -1 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | a6c51e10fee4 | screen_failed | S2 -72343 % S4 -482286 % S6 -162741 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 9f35838ce9db | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 3ac02f121f4e | screen_failed | S2 -61 % S4 -412 % S6 -132 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | eba0ffbe0f9f | screen_failed | S2 -111485 % S4 -743232 % S6 -245267 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 107d2a1e5441 | screen_failed | S2 -48326 % S4 -322172 % S6 -106317 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 7b573ba7400c | screen_failed | S2 -6 % S4 -36 % S6 -12 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 33725e0db6ab | screen_failed | S2 -135433 % S4 -902890 % S6 -297954 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | a395409362d7 | screen_failed | S2 -25207 % S4 -168044 % S6 -69110 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | fc0008ed1ed1 | screen_failed | S2 -32997 % S4 -219981 % S6 -72594 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | a958295dce82 | screen_failed | S2 -14 % S4 -93 % S6 -10 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | a3173d5383bc | screen_failed | S2 -5 % S4 -31 % S6 -15 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 5a00b37a100d | screen_failed | S2 -134 % S4 -892 % S6 -294 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 6f2e147de296 | screen_failed | S2 -100935 % S4 -672902 % S6 -222058 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 2634af66f316 | screen_failed | S2 -89793 % S4 -598596 % S6 -206922 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 126ed070916c | screen_failed | S2 -141500 % S4 -943331 % S6 -311299 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 7cd66fd35d04 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | 96bf5d02fb7a | screen_failed | S2 -1294 % S4 -8631 % S6 -2965 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 6764a10e7233 | screen_failed | S2 -21966 % S4 -146443 % S6 -69634 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | b22b27a9d060 | screen_failed | S2 -146190 % S4 -974599 % S6 -321618 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | e3de987f2607 | screen_failed | S2 -3 % S4 -26 % S6 -2 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | a0b4f0344d3b | screen_failed | S2 -145840 % S4 -972263 % S6 -320847 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 39582de6a6c4 | screen_failed | S2 -146929 % S4 -979525 % S6 -323243 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | f10fb8d1752d | screen_failed | S2 -7017 % S4 -46644 % S6 -15514 % | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | f960e05d05d1 | screen_failed | S2 -85911 % S4 -572740 % S6 -197959 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | c19929fffeb2 | screen_failed | S2 6 % S4 12 % S6 12 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | 83ffd4bc7244 | screen_failed | S2 -678 % S4 -4432 % S6 -1656 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 9b4744d1758c | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 51572b1c077f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 4fc0d216dfe6 | screen_failed | S2 -65446 % S4 -436305 % S6 -160900 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 9319f5165048 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 1d4456b6e3c3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 87e9da98603b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 779cfded0f9b | screen_failed | S2 -9 % S4 -51 % S6 -19 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 70b95633f300 | screen_failed | S2 -89614 % S4 -597424 % S6 -212103 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 4b1502dfc9a0 | screen_failed | S2 -48716 % S4 -324788 % S6 -119858 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | f77c44eb2452 | screen_failed | S2 -60495 % S4 -403297 % S6 -137676 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | 3bdc17b9657d | screen_failed | S2 -9872 % S4 -65815 % S6 -22601 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | f316ac8a44f0 | screen_failed | S2 -17176 % S4 -114492 % S6 -42412 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 453689af5b91 | screen_failed | S2 -144321 % S4 -962150 % S6 -317507 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 9a95cbd27483 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | ccb37bcefce9 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | e5d727b5b856 | screen_failed | S2 -144 % S4 -958 % S6 -342 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 0003e83ac557 | screen_failed | S2 -7 % S4 -47 % S6 -15 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 7886a0eec794 | screen_failed |  | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 3f5aa8a9a6b6 | screen_failed | S2 -301 % S4 -2008 % S6 -677 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 7f35de8d8acb | screen_failed | S2 -146826 % S4 -978838 % S6 -323016 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | a1eae5c4dfb8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 0198994c3121 | screen_failed | S2 -35 % S4 -242 % S6 -97 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | a35849c7bd60 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 9fea28f438f7 | screen_failed | S2 -24770 % S4 -165132 % S6 -67900 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 135dc990a462 | screen_failed | S2 39 % S4 30 % S6 63 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 53d2781e545e | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 11c3dbac1073 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | becea8499125 | screen_failed | S2 -99 % S4 -568 % S6 -216 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 1070a8d0df25 | screen_failed | S2 -70436 % S4 -469572 % S6 -160395 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | a273ae8c3f45 | screen_failed | S2 -24 % S4 -150 % S6 -52 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 0b25194df1a3 | screen_failed | S2 -165 % S4 -853 % S6 -392 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | d4b52a9ddf09 | screen_failed | S2 -1357 % S4 -9051 % S6 -3007 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 85c76cf0c08c | screen_failed | S2 -87872 % S4 -585816 % S6 -202514 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 41d8a8ef5a3e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 76efcdc4bb22 | screen_failed | S2 -127709 % S4 -851392 % S6 -280960 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 4d4a096c4de9 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 46e4efd6b613 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 2af200826911 | screen_failed | S2 -147934 % S4 -986229 % S6 -325456 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 9edb27c09511 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | a4223351c151 | screen_failed | S2 -142891 % S4 -952604 % S6 -314360 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | a1a50786a641 | screen_failed | S2 -147410 % S4 -982730 % S6 -324301 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | cd8447fed3bf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | e953872eb3cb | screen_failed | S2 -2 % S4 -7 % S6 -4 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 4d0dac5a53c8 | screen_failed | S2 -65718 % S4 -438121 % S6 -160850 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | c97451428606 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | ba5be3e5c008 | screen_failed | S2 -25 % S4 -165 % S6 -55 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 8e19f9ba4cdc | screen_failed | S2 -822 % S4 -5478 % S6 -1808 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 49cf16e07d99 | screen_failed | S2 -92433 % S4 -616220 % S6 -218771 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 5f25b80876e1 | screen_failed | S2 -51 % S4 -338 % S6 -130 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | 54a05bd82856 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | eb9d539d9c65 | screen_failed | S2 -84976 % S4 -566508 % S6 -195839 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 8a3d62764f03 | screen_failed | S2 -1754 % S4 -11692 % S6 -3858 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | e6c376528ef4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 407e7941d591 | screen_failed | S2 -90456 % S4 -603038 % S6 -208443 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 7a2185771fa2 | screen_failed | S2 -105269 % S4 -701796 % S6 -233641 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 3825aecc7a29 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | bc651ba55200 | screen_failed | S2 -140200 % S4 -934663 % S6 -308439 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 91151f19b425 | screen_failed | S2 -103194 % S4 -687962 % S6 -227027 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 4f66b56845e2 | screen_failed | S2 -146528 % S4 -976854 % S6 -322362 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | 8f3d781fc5ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 85b3106fabf8 | screen_failed | S2 -36 % S4 -479 % S6 -92 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 5400936b1364 | screen_failed | S2 -169 % S4 -1128 % S6 -372 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | d6379723941b | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | ff7f807b9944 | screen_failed | S2 -182 % S4 -1214 % S6 -409 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | d84805060ef8 | screen_failed | S2 -109484 % S4 -729906 % S6 -248070 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | a11c33887e68 | screen_failed | S2 -88127 % S4 -587503 % S6 -202876 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 7d5579a2f3e4 | screen_failed | S2 -139830 % S4 -932201 % S6 -307626 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | da651247960c | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | e090a0c60e4f | screen_failed | S2 -20427 % S4 -136308 % S6 -65569 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | d82a35987514 | screen_failed | S2 -1070 % S4 -7136 % S6 -2355 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 5f6b14dbaf84 | screen_failed | S2 -283 % S4 -1889 % S6 -624 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 22e94c238e8a | screen_failed | S2 -146332 % S4 -975549 % S6 -321931 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 8fb2e92f48d6 | screen_failed | S2 -10 % S4 -65 % S6 -10 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 7fdc69c203f4 | screen_failed | S2 -146878 % S4 -979187 % S6 -323132 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 0756924bf7c8 | screen_failed | S2 -123295 % S4 -821955 % S6 -271250 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 38432c35f5d1 | screen_failed | S2 -129679 % S4 -864527 % S6 -285294 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | c7a926564050 | screen_failed | S2 -5 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | e4008840c8fd | screen_failed | S2 -36 % S4 -242 % S6 -80 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | e132bf8840a9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 463aefb55a99 | screen_failed | S2 -145008 % S4 -966716 % S6 -319016 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | b05d2b1bdf5f | screen_failed | S2 -34 % S4 -227 % S6 -81 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | b2148d35f783 | screen_failed | S2 -52 % S4 -346 % S6 -115 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 228815155226 | screen_failed | S2 -147298 % S4 -981985 % S6 -324055 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 1b54258a8bed | screen_failed | S2 -140794 % S4 -938628 % S6 -309747 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 455250562dde | screen_failed | S2 -77 % S4 -513 % S6 -169 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | f7e22a9c5978 | screen_failed | S2 -2215 % S4 -14768 % S6 -5057 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 7a5511697f2a | screen_failed | S2 -48070 % S4 -320468 % S6 -118526 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | d71afe378578 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | c5e2f8ccaa65 | screen_failed | S2 -61487 % S4 -409910 % S6 -141827 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 7d7bd6c86a01 | screen_failed | S2 -120207 % S4 -801382 % S6 -266813 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | a91429e3f127 | screen_failed | S2 -146983 % S4 -979886 % S6 -323362 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | e8e6d359e694 | screen_failed | S2 -188 % S4 -1255 % S6 -426 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 8c889a6a5615 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 8532bd38ada2 | screen_failed | S2 -143085 % S4 -953915 % S6 -314789 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | fa4cb3ef73d6 | screen_failed | S2 -118789 % S4 -791925 % S6 -261335 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | fa318823a3ab | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | b2567634b4b0 | screen_failed | S2 -5448 % S4 -36657 % S6 -12015 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | d2dccc40fc1a | screen_failed | S2 -144694 % S4 -964627 % S6 -318327 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | d8c0cc3eb0fa | screen_failed | S2 -87726 % S4 -584842 % S6 -202178 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 7abde1537a37 | screen_failed | S2 -4 % S4 -29 % S6 -12 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 13c11830734d | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | aac71a20c80a | screen_failed | S2 -68979 % S4 -459859 % S6 -157087 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | 36aa9a9fca86 | screen_failed | S2 -51 % S4 -324 % S6 -115 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 0172c2544214 | screen_failed | S2 -145290 % S4 -968602 % S6 -319639 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | c21f433279b9 | screen_failed | S2 -11270 % S4 -75142 % S6 -26096 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | bb5cd3003d47 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 34f0bde898d2 | screen_failed | S2 -79105 % S4 -527365 % S6 -179292 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | ae59bd5b7fdf | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 8a6c23b7d821 | screen_failed | S2 -106198 % S4 -708079 % S6 -233639 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | a24f223eddda | screen_failed | S2 -71111 % S4 -474071 % S6 -161929 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 6c6264aa5825 | screen_failed | S2 -58227 % S4 -388178 % S6 -132682 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | af772600dbb7 | screen_failed | S2 -117681 % S4 -784540 % S6 -266614 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 91cab4d36c3e | screen_failed | S2 -35 % S4 -233 % S6 -80 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 380ec8969dab | screen_failed | S2 -27 % S4 -179 % S6 -59 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | d098d6604a88 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 3b1a8d9bdaff | screen_failed | S2 -7 % S4 -44 % S6 -15 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | b43fd5980ab6 | screen_failed | S2 -25688 % S4 -171253 % S6 -56514 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 9505aa236168 | screen_failed | S2 -119054 % S4 -793696 % S6 -261918 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 9d6aaa39183f | screen_failed | S2 -118218 % S4 -788118 % S6 -260079 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | e384d2978742 | screen_failed | S2 -307 % S4 -2047 % S6 -676 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 90d0bcaafbaa | screen_failed | S2 -9 % S4 -59 % S6 -19 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 421440dca05b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 0787587c172a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | 81d2010d967d | screen_failed |  | - | - | - | sim_failed |
| 61 | 3 | random-183 | new_topology | 5d26f50806cc | screen_failed | S2 -12270 % S4 -81800 % S6 -36375 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 0c7036fd8cbe | screen_failed | S2 -64396 % S4 -429305 % S6 -148219 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 74e53fe428ac | screen_failed | S2 -96761 % S4 -645070 % S6 -219327 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | ade1e211b30a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 32ed2f8cac70 | screen_failed | S2 -136230 % S4 -908201 % S6 -299706 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 695c534cebed | screen_failed | S2 -126769 % S4 -845124 % S6 -278949 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 589b23f388d9 | screen_failed | S2 -146836 % S4 -978906 % S6 -323039 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 6185499398fc | screen_failed | S2 -3573 % S4 -23823 % S6 -8147 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | af6a74875b25 | screen_failed | S2 -234 % S4 -1213 % S6 -548 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 8699ab06973c | screen_failed | S2 -49 % S4 -316 % S6 -106 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 5b1ce1e4c3ea | screen_failed | S2 -146726 % S4 -978175 % S6 -322798 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | 9a084e798a4e | screen_failed | S2 40 % S4 151 % S6 86 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | 95968ff4c4e7 | screen_failed | S2 -147120 % S4 -980807 % S6 -323664 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | da14a6987240 | screen_failed | S2 -6 % S4 -38 % S6 -13 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 4380b2ff4cae | screen_failed | S2 -70308 % S4 -468718 % S6 -160104 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 27b8758ecb7f | screen_failed | S2 26 % S4 -5 % S6 36 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 38069cba266b | screen_failed | S2 -53 % S4 -353 % S6 -116 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 40e31c44ecf5 | screen_failed | S2 -5 % S4 -32 % S6 -24 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 68e6a4d394df | screen_failed | S2 -103053 % S4 -687018 % S6 -226716 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 7e8d747d1474 | screen_failed | S2 -673 % S4 -4486 % S6 -1494 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | e58be1df75b9 | screen_failed | S2 -6 % S4 -40 % S6 -13 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 0fdd2ff8988f | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | d29894b32c27 | screen_failed | S2 -146684 % S4 -977896 % S6 -322706 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | 8003d77a8be3 | screen_failed | S2 -114988 % S4 -766585 % S6 -260523 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 93d9f574a009 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 77a9928d9e13 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 0e35855d3d61 | screen_failed | S2 -1 % S4 -4 % S6 4 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | a91ca0120eee | screen_failed | S2 9 % S4 -27 % S6 1 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 93d1d6905289 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | ad3ef77605bb | screen_failed | S2 -145760 % S4 -971732 % S6 -320672 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 276282ebe8a9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 1808c59877a5 | screen_failed | S2 -147562 % S4 -983747 % S6 -324637 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 7bdaeb87f5ee | screen_failed | S2 -18 % S4 -123 % S6 -41 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 744ddf87b2d7 | screen_failed | S2 -497 % S4 -3313 % S6 -1106 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | b76d7c860eff | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 45684f9eeedd | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 525dd8c13a94 | screen_failed | S2 -144481 % S4 -963210 % S6 -317858 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 64fabbeee20e | screen_failed | S2 -145901 % S4 -972665 % S6 -320983 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 3aca91ba32ee | screen_failed | S2 -72490 % S4 -483264 % S6 -167137 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | 885763348a7c | screen_failed | S2 -146838 % S4 -978923 % S6 -323045 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | 2bff48ea9600 | screen_failed | S2 -45394 % S4 -302620 % S6 -99868 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 8244a8f383dc | screen_failed | S2 -96763 % S4 -645086 % S6 -212878 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 2c1a08df9404 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 9389ae31b17d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 11f40b660cee | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 4895b8b897bf | screen_failed | S2 -321 % S4 -2137 % S6 -705 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | c2b89e40a827 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | 4251fc310917 | screen_failed | S2 -157 % S4 -1049 % S6 -346 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 5f128f11c009 | screen_failed | S2 -1 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 5568649ffd72 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 05822f5bad15 | screen_failed | S2 -412 % S4 -2744 % S6 -2974 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 4805764814be | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | 8e6b7f0a6a60 | screen_failed | S2 -6 % S4 -324 % S6 -11 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | 29cfe443ae04 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | c8919d4b57ba | screen_failed | S2 -145373 % S4 -969155 % S6 -319821 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 3562b645cb35 | screen_failed | S2 -8909 % S4 -59069 % S6 -20228 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | f7b4139ecc67 | screen_failed | S2 -123399 % S4 -822669 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | da9250943f5b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | 5690636192bc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 04d5131f362c | screen_failed | S2 -2049 % S4 -13661 % S6 -4508 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 70d63ea46d24 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | ead93c73c583 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 6ece1b77a6f5 | screen_failed | S2 -146778 % S4 -978515 % S6 -322912 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | fc7c24db0a41 | screen_failed | S2 -120276 % S4 -801828 % S6 -264671 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 369d9da71d32 | screen_failed |  | - | - | - | sim_failed |
| 83 | 2 | random-248 | new_topology | db8fb0f12d7b | screen_failed | S2 -127955 % S4 -853032 % S6 -281501 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 3f1b19925b8d | screen_failed | S2 -127 % S4 -847 % S6 -305 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | 2d60066acd72 | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |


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
| search | S1 | ripple | 0.0262 | <= 0.02 | -0.31 |
| search | S1 | startup | 0.269 | <= 0.15 | -0.79 |
| search | S1 | settled | 0.022 | <= 0.01 | -1.20 |
| search | S2 | vout_min | 1.76 | >= 1.8 | -0.02 |
| search | S2 | ripple | 0.0203 | <= 0.02 | -0.02 |
| search | S2 | startup | not reached | <= 0.15 | -1.00 |
| search | S3 | vout_max | 5.72 | <= 3.6 | -0.59 |
| search | S3 | ripple | 0.0844 | <= 0.02 | -3.22 |
| search | S3 | settled | 0.103 | <= 0.01 | -9.29 |
| search | S4 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S4 | ripple | 0.0208 | <= 0.02 | -0.04 |
| search | S4 | startup | not reached | <= 0.15 | -1.00 |
| search | S4 | settled | 0.024 | <= 0.01 | -1.40 |
| search | S5 | ripple | 0.0435 | <= 0.02 | -1.17 |
| search | S5 | startup | 0.318 | <= 0.15 | -1.12 |
| search | S5 | settled | 0.0439 | <= 0.01 | -3.39 |
| search | S6 | startup | 0.379 | <= 0.15 | -1.53 |
| search | S6 | settled | 0.0117 | <= 0.01 | -0.17 |
| heldout | H1 | vout_min | 1.63 | >= 1.8 | -0.09 |
| heldout | H1 | ripple | 0.0202 | <= 0.02 | -0.01 |
| heldout | H1 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H1 | settled | 0.0199 | <= 0.01 | -0.99 |
| heldout | H2 | ripple | 0.0239 | <= 0.02 | -0.20 |
| heldout | H2 | startup | 0.203 | <= 0.15 | -0.35 |
| heldout | H2 | settled | 0.0155 | <= 0.01 | -0.55 |
| heldout | H3 | vout_max | 6.95 | <= 3.6 | -0.93 |
| heldout | H3 | ripple | 0.107 | <= 0.02 | -4.36 |
| heldout | H3 | settled | 0.136 | <= 0.01 | -12.57 |
| heldout | H4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| heldout | H4 | ripple | 0.0254 | <= 0.02 | -0.27 |
| heldout | H4 | startup | not reached | <= 0.15 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3472 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20053 s |
| simulation wall time | 3470 s |
| screening simulations | 3003 |
| screening wall time | 3277 s |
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
