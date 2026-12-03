# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/sa/seed9`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | fb5f2c3638af | screen_failed | S2 -653 % S4 -2891 % S6 -1683 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -383593 % S4 -1795540 % S6 -828221 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -467 % S4 -1814 % S6 -1016 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 55b4446f4ca3 | screen_failed | S2 -24336 % S4 -113594 % S6 -52793 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 03d2f817851c | screen_failed | S2 -158 % S4 -429 % S6 -293 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 9e3603964f45 | screen_failed | S2 -368 % S4 -1201 % S6 -780 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 1cbdeb518942 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 727b59b91267 | screen_failed | S2 -92333 % S4 -431824 % S6 -196412 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | a1c94d61aebd | screen_failed | S2 -298 % S4 -840 % S6 -620 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | a23bf90e1628 | screen_failed | S2 -459524 % S4 -2150964 % S6 -977711 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 66b15e871f8d | screen_failed | S2 -3 % S4 -10 % S6 -6 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 21c9d63d7d25 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 6a1966c91fb5 | screen_failed | S2 -230 % S4 -930 % S6 -473 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | ef7ca3bbaa51 | screen_failed | S2 -10 % S6 -20 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | fdbb3b50c2fa | screen_failed | S2 -396615 % S4 -1856494 % S6 -843861 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | cf87fef12331 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 0acdd0563679 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | fb6f3eab7f5f | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 78fcff33d7e2 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 9f72cdedf676 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | d2e85ae8848f | screen_failed | S2 0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 5d971d191a30 | screen_failed | S2 -1 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | b44e5d021afd | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | f1eb72db1bf8 | screen_failed | S2 -1 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 7e65fd6251db | screen_failed | S2 -1 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 40f8421d255d | evaluated | S2 210 % S4 558 % S6 430 % | c0001 | 0/6 | 1.62 | overvoltage / ripple |
| 9 | 3 | sa-027 | new_topology | 1e47f381d4c1 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 3167f7851c47 | screen_failed | S2 107 % S4 195 % S6 -4 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 1600cc7e8e89 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 0c67c7f59328 | evaluated | S2 245 % S4 740 % S6 495 % | c0010 | 0/6 | 1.60 | overvoltage / ripple |
| 11 | 1 | sa-031 | new_topology | 9e3db09eab07 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 85bb01c66ebe | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 3cca1619f592 | evaluated | S2 254 % S4 758 % S6 526 % | c0019 | 0/6 | 1.26 | overvoltage / ripple |
| 12 | 1 | sa-034 | new_topology | 3e31e3072370 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 2597bba503b2 | screen_failed | S2 25 % S4 -16 % S6 -8 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 1a27f9e528d9 | evaluated | S2 182 % S4 446 % S6 365 % | c0028 | 0/6 | 7.27 | underpower / ripple |
| 13 | 1 | sa-037 | new_topology | 6e81ea09ee6e | screen_failed | S2 -142 % S4 -327 % S6 -307 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | cb7a6154af25 | screen_failed | S2 -121 % S4 -204 % S6 -233 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | c1718877f1dc | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 9a11104eac43 | evaluated | S2 176 % S4 430 % S6 353 % | c0045 | 0/6 | 7.19 | underpower / ripple |
| 14 | 2 | sa-041 | new_topology | 796112f87b20 | evaluated | S2 176 % S4 430 % S6 353 % | c0046 | 0/6 | 7.19 | underpower / ripple |
| 14 | 3 | sa-042 | new_topology | 8796cae45f33 | evaluated | S2 176 % S4 430 % S6 353 % | c0047 | 0/6 | 7.19 | underpower / ripple |
| 15 | 1 | sa-043 | new_topology | 64c9617c4c54 | screen_failed | S2 -2 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 4fa9a7679f58 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | b0f2e00c41c0 | evaluated | S2 163 % S4 374 % S6 326 % | c0056 | 0/6 | -30.00 | sim_failed |
| 16 | 1 | sa-046 | new_topology | d2fd44ef29e4 | evaluated | S2 264 % S4 761 % S6 581 % | c0065 | 0/6 | 3.60 | overvoltage / not_settled / ripple |
| 16 | 2 | sa-047 | new_topology | 95eadc4337a3 | screen_failed | S2 -116 % S4 -414 % S6 -249 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | a144e8efc1d9 | screen_failed | S2 -28 % S4 -128 % S6 -54 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 210d63569465 | evaluated | S2 209 % S4 579 % S6 448 % | c0074 | 0/6 | 0.44 | overvoltage / ripple |
| 17 | 2 | sa-050 | new_topology | 26c406eeaf9f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 731d8a9b4431 | screen_failed | S2 -158 % S4 -305 % S6 -304 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | ea47a970ce4e | screen_failed | S2 -87 % S4 -177 % S6 -191 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 213e5f5c2721 | evaluated | S2 185 % S4 446 % S6 317 % | c0083 | 0/6 | -7.72 | pinned |
| 18 | 3 | sa-054 | new_topology | a7364a002704 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 7afd073f11d3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | b9333162f349 | evaluated | S2 176 % S4 430 % S6 353 % | c0092 | 0/6 | 7.19 | underpower / ripple |
| 19 | 3 | sa-057 | new_topology | 0218b541d73e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 042318957ff8 | screen_failed | S2 -288 % S4 -1172 % S6 -677 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 7aae33157bd5 | evaluated | S2 170 % S4 406 % S6 197 % | c0101 | 0/6 | 7.19 | underpower / ripple |
| 20 | 3 | sa-060 | new_topology | 7f45d216b69f | evaluated | S2 179 % S4 433 % S6 361 % | c0102 | 0/6 | 7.24 | underpower / ripple |
| 21 | 1 | sa-061 | new_topology | 79bf44de5856 | screen_failed | S2 37 % S4 105 % S6 -276 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 1d4cbb8664f9 | evaluated | S2 176 % S4 431 % S6 353 % | c0111 | 0/6 | 7.19 | underpower / ripple |
| 21 | 3 | sa-063 | new_topology | 8877cbf122c8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 8b8872d52826 | screen_failed | S2 -159 % S4 -331 % S6 -354 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | bdc3e5f807fb | screen_failed | S2 -14 % S4 -43 % S6 -28 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 9a650fdd73b4 | screen_failed | S2 -3 % S4 1 % S6 0 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | c7fe23dbf947 | evaluated | S2 264 % S4 778 % S6 564 % | c0128 | 0/6 | 3.59 | overvoltage / not_settled / ripple |
| 23 | 2 | sa-068 | new_topology | 3fbc292986c6 | screen_failed | S2 -8 % S4 -37 % S6 -17 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | c335f5096968 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 228401effa17 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 2775ee160492 | screen_failed | S2 19 % S4 116 % S6 42 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 76be426ad5c2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 8d6338995167 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 6945f2ab58cf | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 9477d9458dbe | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 63c0f27e3362 | evaluated | S2 209 % S4 579 % S6 447 % | c0153 | 0/6 | 0.44 | overvoltage / ripple |
| 26 | 2 | sa-077 | new_topology | 46c2c857ef1a | screen_failed | S2 -111 % S4 -144 % S6 -212 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 3d05c85fe5af | screen_failed | S2 -135 % S4 -211 % S6 -263 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 40825ba9eaec | evaluated | S2 166 % S4 387 % S6 333 % | c0162 | 0/6 | 1.58 | underpower / ripple |
| 27 | 2 | sa-080 | new_topology | 6770481560d5 | evaluated | S2 159 % S4 363 % S6 331 % | c0163 | 0/6 | 2.39 | underpower / overvoltage / ripple |
| 27 | 3 | sa-081 | new_topology | 8b18b4f3c670 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 02a16b6adbed | evaluated | S2 214 % S4 527 % S6 460 % | c0172 | 0/6 | 7.20 | underpower / ripple |
| 28 | 2 | sa-083 | new_topology | 93f44b4a6364 | screen_failed | S2 -162 % S4 -322 % S6 -310 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | f833c9a3c1f3 | evaluated | S2 176 % S4 431 % S6 353 % | c0173 | 0/6 | 7.19 | underpower / ripple |
| 29 | 1 | sa-085 | new_topology | ae42bce1316a | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 21b7878be5b4 | evaluated | S2 202 % S4 474 % S6 435 % | c0182 | 0/6 | 1.58 | underpower / ripple |
| 29 | 3 | sa-087 | new_topology | d4d434e5cb18 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 967268e51041 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | b225418d7d50 | evaluated | S2 182 % S4 470 % S6 361 % | c0191 | 0/6 | 7.19 | underpower / ripple |
| 30 | 3 | sa-090 | new_topology | 34adc0554b2b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 90a175bd92f8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | bbd07932e789 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 9fcf0e7aea97 | screen_failed | S2 -105 % S4 -220 % S6 -232 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 81b5a4645ac9 | evaluated | S2 213 % S4 588 % S6 456 % | c0208 | 0/6 | 0.42 | overvoltage / ripple |
| 32 | 2 | sa-095 | new_topology | b40156649085 | evaluated | S2 263 % S4 718 % S6 558 % | c0209 | 0/6 | 7.16 | underpower / ripple |
| 32 | 3 | sa-096 | new_topology | 530c629d0885 | evaluated | S2 269 % S4 781 % S6 585 % | c0210 | 0/6 | 3.61 | overvoltage / not_settled / ripple |
| 33 | 1 | sa-097 | new_topology | 2579706ef8e5 | evaluated | S2 225 % S4 602 % S6 474 % | c0219 | 0/6 | 2.97 | underpower / ripple |
| 33 | 2 | sa-098 | new_topology | 434a5ed21799 | evaluated | S2 249 % S4 660 % S6 530 % | c0220 | 0/6 | 7.19 | underpower / ripple |
| 33 | 3 | sa-099 | new_topology | 39c40e23f42e | evaluated | S2 219 % S4 545 % S6 461 % | c0221 | 0/6 | 7.28 | underpower / ripple |
| 34 | 1 | sa-100 | new_topology | 7975b5030dcb | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 2320681fa36f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 3056c17b1353 | screen_failed | S2 75 % S4 4 % S6 90 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 32a90c459eb2 | evaluated | S2 323 % S4 982 % S6 674 % | c0238 | 0/6 | 2.29 | overvoltage / not_settled / ripple |
| 35 | 2 | sa-104 | new_topology | 82665f526747 | evaluated | S2 265 % S4 721 % S6 558 % | c0239 | 0/6 | 7.28 | underpower / ripple |
| 35 | 3 | sa-105 | new_topology | 9aed48baf26b | screen_failed | S2 -0 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 72781cfa2214 | evaluated | S2 240 % S4 654 % S6 500 % | c0248 | 0/6 | 4.25 | underpower / ripple |
| 36 | 2 | sa-107 | new_topology | 9649702612f4 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 61457730b078 | evaluated | S2 322 % S4 973 % S6 677 % | c0249 | 0/6 | 3.56 | overvoltage / not_settled / ripple |
| 37 | 1 | sa-109 | new_topology | 21f2068a0c63 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | d87133e2777b | evaluated | S2 233 % S4 590 % S6 496 % | c0258 | 0/6 | 7.20 | underpower / ripple |
| 37 | 3 | sa-111 | new_topology | 881693caa744 | evaluated | S2 279 % S4 781 % S6 583 % | c0259 | 0/6 | 7.35 | underpower / ripple |
| 38 | 1 | sa-112 | new_topology | 0b0c665cb694 | screen_failed | S2 -25 % S4 -73 % S6 -40 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | f76ac15686a4 | evaluated | S2 259 % S4 680 % S6 552 % | c0268 | 0/6 | 6.84 | underpower / ripple |
| 38 | 3 | sa-114 | new_topology | 1849f5845467 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-026 | 24 | 1.62 | 5.59 | c0024 | 0/6 |
| c0028 | sa-036 | 48 | 7.27 | 7.47 | c0067 | 0/6 |
| c0045 | sa-040 | 48 | 7.19 | 7.47 | c0121 | 0/6 |
| c0102 | sa-060 | 48 | 7.24 | 7.47 | c0188 | 0/6 |
| c0172 | sa-082 | 48 | 7.20 | 7.47 | c0244 | 0/6 |
| c0239 | sa-104 | 8 | 7.28 | 7.34 | c0252 | 0/6 |
| c0259 | sa-111 | 16 | 7.35 | 7.44 | c0269 | 0/6 |

277 designs evaluated on the search conditions, 36 distinct structures (excluding the reference).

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
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 12 % |
| S2 | 12 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 12 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.0338 | <= 0.02 | -0.69 |
| search | S2 | startup | 0.474 | <= 0.4 | -0.18 |
| search | S2 | settled | 0.0236 | <= 0.02 | -0.18 |
| search | S3 | vout_max | 6.3 | <= 3.6 | -0.75 |
| search | S3 | ripple | 0.0714 | <= 0.05 | -0.43 |
| search | S3 | settled | 0.0901 | <= 0.02 | -3.50 |
| search | S4 | vout_min | 1.92 | >= 2.5 | -0.23 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0261 | <= 0.02 | -0.31 |
| search | S5 | ripple | 0.0585 | <= 0.05 | -0.17 |
| search | S5 | startup | 0.499 | <= 0.4 | -0.25 |
| search | S5 | settled | 0.0617 | <= 0.02 | -2.08 |
| search | S6 | vout_min | 2.41 | >= 2.5 | -0.03 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 2.4 | >= 2.5 | -0.04 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.031 | <= 0.02 | -0.55 |
| heldout | H2 | settled | 0.0351 | <= 0.02 | -0.76 |
| heldout | H3 | vout_max | 7.28 | <= 3.6 | -1.02 |
| heldout | H3 | ripple | 0.0821 | <= 0.05 | -0.64 |
| heldout | H3 | settled | 0.107 | <= 0.02 | -4.34 |
| heldout | H4 | vout_min | 2.29 | >= 2.5 | -0.08 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0242 | <= 0.02 | -0.21 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3349 s |
| model calls | 39 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3197 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21168 s |
| simulation wall time | 3347 s |
| screening simulations | 1371 |
| screening wall time | 1415 s |
| value sizing wall time | 1382 s |
| designs proposed / invalid / duplicate | 114 / 0 / 0 |
| structures / passed the screen | 114 / 36 |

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
