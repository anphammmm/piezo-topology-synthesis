# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/uct/seed6`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | ca55a8a7917a | screen_failed | S2 -873 % S4 -2823 % S6 -1283 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 54e40d7caafa | screen_failed | S2 -1428 % S4 -4652 % S6 -2186 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | e90f23fb1907 | screen_failed | S2 -19684 % S4 -63604 % S6 -29797 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | f7eed05d9a75 | screen_failed | S2 -93190 % S4 -301498 % S6 -137044 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 644453b122e2 | screen_failed | S2 -6109 % S4 -19765 % S6 -8984 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | f38704ab17af | screen_failed | S2 -3 % S4 -10 % S6 -22 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | e15352050652 | screen_failed | S2 -991 % S4 -2826 % S6 -1481 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 513a86ee7f28 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | fa3657a15d14 | screen_failed | S2 -189 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | d7d7a30626d2 | screen_failed | S2 -2098042 % S4 -6787784 % S6 -3430765 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | fa3493d0f636 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | c439ae237a4f | screen_failed | S2 -494 % S4 -1599 % S6 -727 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 01b68a47b580 | screen_failed | S2 -6497705 % S4 -21021985 % S6 -9555448 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 8bae4be2ce21 | screen_failed | S2 -91836 % S4 -297114 % S6 -135053 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | a8410e19ad66 | screen_failed | S2 -6171991 % S4 -19968207 % S6 -9076458 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 9a2d51c88f75 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 5d06e1c8de9b | screen_failed | S2 -5302015 % S4 -17153578 % S6 -8028537 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 4e49dce0549f | screen_failed | S2 -190 % S4 -610 % S6 -283 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | f65b3707f0ac | screen_failed | S2 -6432998 % S4 -20812639 % S6 -9460291 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 25beaa0a232b | screen_failed | S2 -2179170 % S4 -7050255 % S6 -3591708 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 75995fad3728 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 308e67f062b8 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | adcc0b1402ed | screen_failed | S2 -6471 % S4 -20926 % S6 -9520 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 3338386d96a8 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | ecb6ba6f65b1 | screen_failed | S2 -6635255 % S4 -21467000 % S6 -9757728 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 5a74fa941bff | screen_failed | S2 -3847048 % S4 -12446333 % S6 -5927039 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | c925384e2fa0 | screen_failed | S2 -192 % S4 -622 % S6 -283 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 142cf48bd67e | screen_failed | S2 -6272260 % S4 -20292631 % S6 -9223917 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 193e94e902eb | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | ad702303394c | screen_failed | S2 -4093098 % S4 -13242375 % S6 -6019270 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 1829c977ce8e | screen_failed | S2 -344516 % S4 -1114612 % S6 -527549 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | d0bf424d8fbd | screen_failed | S2 -81081 % S4 -262320 % S6 -119236 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 9617ff1ed62b | screen_failed | S2 -191128 % S4 -618354 % S6 -281087 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 6027d3483985 | screen_failed | S2 -6584130 % S4 -21301589 % S6 -9682544 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | fe9e10cf3c6a | screen_failed | S2 -224 % S4 -724 % S6 -329 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 7d6ef31b3eaa | screen_failed | S2 -487 % S4 -1570 % S6 -732 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 0115a3a32ca7 | screen_failed | S2 -824 % S4 -2663 % S6 -1599 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | d18068824576 | screen_failed | S2 -243 % S4 -786 % S6 -750 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | a3a3744dc9cb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 86d22552a0d4 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 05580c87721b | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 36b02e2f6a54 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | c91529ab0556 | screen_failed | S2 -188 % S4 -613 % S6 -278 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 652be78e51df | screen_failed | S2 -194 % S4 -622 % S6 -283 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 3cd753d97540 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 80edd7b83bf8 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 0391b815c2f8 | screen_failed | S2 -190 % S4 -654 % S6 -234 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 0ad421b6f84d | screen_failed | S2 -6627898 % S4 -21443201 % S6 -9746909 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 95dcd1645a05 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | c121a6c0873e | screen_failed | S2 -213 % S4 -703 % S6 -319 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | a665e87cdfc9 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | f3039d7f8fe3 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 1fc04e40f103 | screen_failed | S2 -735 % S4 -2377 % S6 -1080 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 494c46bd4a05 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 8bb644768220 | screen_failed | S2 -4888300 % S4 -15815088 % S6 -7188676 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 967ea59331fc | screen_failed | S2 -183 % S4 -595 % S6 -271 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 6d88aad3c1a5 | screen_failed | S2 -184 % S4 -605 % S6 -271 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | aeaf4975de9b | screen_failed | S2 -2683430 % S4 -8681686 % S6 -3946221 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | ba111ef05e34 | screen_failed | S2 -6549813 % S4 -21190572 % S6 -9632079 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 818ec6699435 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 93b5ce4afebb | screen_failed | S2 -5016785 % S4 -16230776 % S6 -7377626 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | d9da051f52bb | screen_failed | S2 -8432 % S4 -27281 % S6 -12401 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 795566a1ef3a | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 8a471b471941 | screen_failed | S2 -787 % S4 -2546 % S6 -1157 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 7c63531d4a24 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 3c21bc576b86 | screen_failed | S2 -1909 % S4 -6175 % S6 -2807 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | d18f40fbf143 | screen_failed | S2 -224 % S4 -725 % S6 -330 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 3c6bce4a2a83 | screen_failed | S2 -189 % S4 -612 % S6 -279 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 07a5e64d4ad7 | screen_failed | S2 -213 % S4 -702 % S6 -317 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 80fff52a9507 | screen_failed | S2 -6479931 % S4 -20964483 % S6 -9529310 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | ded096cfe5f5 | screen_failed | S2 -3984266 % S4 -12890271 % S6 -6137896 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 4b590b0c7ce8 | screen_failed | S2 -193 % S4 -624 % S6 -284 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 53343b6ba087 | screen_failed | S2 -44 % S4 -127 % S6 -64 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 2fb782d92ceb | screen_failed | S2 -731 % S4 -2216 % S6 -1084 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | f0a40884b3ad | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 2ef8bbea45cd | screen_failed | S2 -232 % S4 -742 % S6 -341 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 1812112e56a0 | screen_failed | S2 -2066 % S4 -6688 % S6 -3270 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 9500917e1f29 | screen_failed | S2 -1092493 % S4 -3534389 % S6 -1668042 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | d92677ee1e60 | screen_failed | S2 -935 % S4 -3025 % S6 -1388 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 5455cf62a97b | screen_failed | S2 -6634735 % S4 -21465320 % S6 -9756964 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 03c0d561a320 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 92ac5d6f6804 | screen_failed | S2 -1307 % S4 -4224 % S6 -2285 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 251d17ffbf06 | screen_failed | S2 -2337650 % S4 -7562984 % S6 -3437725 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | f1f6203149f0 | screen_failed | S2 -61636 % S4 -199411 % S6 -90642 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | c2de6b358991 | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 0960ecf3d7bc | screen_failed | S2 -4995 % S4 -16156 % S6 -7594 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | a283f96e85e0 | screen_failed | S2 -2 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 5cd21a48a6d6 | screen_failed | S2 -6424 % S4 -20783 % S6 -9837 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 457fecee5a6d | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 65222335dbf3 | screen_failed | S2 -3122801 % S4 -10103181 % S6 -4753776 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 5ebcaf8665cc | screen_failed | S2 -18109 % S4 -58589 % S6 -27555 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 1bc50747d97d | screen_failed | S2 -449 % S4 -1452 % S6 -677 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | f29c5faa5449 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 3d6ad55be0fa | screen_failed | S2 -232 % S4 -742 % S6 -357 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | b44ee94cf591 | screen_failed | S2 -2688384 % S4 -8697714 % S6 -4180709 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 4a7a02cd6207 | screen_failed | S2 -2641 % S4 -8522 % S6 -4029 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | cd22ff62e202 | screen_failed | S2 6 % S4 22 % S6 7 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | ebc3ac6f9fcb | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 5c98be8cc5ef | screen_failed | S2 -3908 % S4 -12644 % S6 -5965 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 8bb12d45295d | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 0c300c4faeca | screen_failed | S2 -19 % S4 -60 % S6 -419 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 114fb415064f | screen_failed | S2 -1530539 % S4 -4951742 % S6 -2701897 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 30ab220ba630 | screen_failed | S2 -191 % S4 -620 % S6 -299 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 1e1f2d336341 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | c5febb2fa095 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 7daf62c5eced | screen_failed | S2 -47 % S4 -137 % S6 -65 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | effcbdf32146 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 84fce5cb7bc5 | screen_failed | S2 -191 % S4 -618 % S6 -282 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | fd76010fae57 | screen_failed | S2 -95747 % S4 -309768 % S6 -140811 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | a8f680633873 | screen_failed | S2 -5950189 % S4 -19250612 % S6 -8750349 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 3570ffcc4f10 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 5a3e03b84856 | screen_failed | S2 -303 % S4 -968 % S6 -841 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | c2fa5b117c53 | screen_failed | S2 -641542 % S4 -2075577 % S6 -943444 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 4564eb02d05d | screen_failed | S2 -463 % S4 -1494 % S6 -685 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | c8c59a84e87a | screen_failed | S2 -823 % S4 -2606 % S6 -1626 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | f8dfc934ce83 | screen_failed | S2 -54073 % S4 -174943 % S6 -79520 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | e6592a0f5f54 | screen_failed | S2 -6651362 % S4 -21519113 % S6 -9781415 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 050e1a4adfc5 | screen_failed | S2 -6653611 % S4 -21526389 % S6 -9784722 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | e9cf0ac1db02 | screen_failed | S2 -36 % S4 -106 % S6 -54 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | c8055bf23282 | screen_failed | S2 -17173 % S4 -56989 % S6 -25979 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | ad2aeccdbef7 | screen_failed | S2 -21 % S4 -68 % S6 -440 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | fb68c7ed38be | screen_failed |  | - | - | - | sim_failed |
| 41 | 3 | uct-123 | new_topology | ba6446e98c12 | screen_failed | S2 -15554 % S4 -50302 % S6 -24212 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | ea8b32610c7b | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 2d9879ce89d1 | screen_failed | S2 -24759 % S4 -80102 % S6 -36410 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 9830058a76d1 | screen_failed | S2 -2179169 % S4 -7050253 % S6 -3591707 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | cfed96de988b | screen_failed | S2 -4 % S4 -12 % S6 -22 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 6cf105daf8b1 | screen_failed | S2 -1924186 % S4 -6225308 % S6 -2829685 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | f7c7ba996fa9 | screen_failed | S2 -25999 % S4 -84098 % S6 -38232 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 6f7a9cbb95c0 | screen_failed | S2 -725414 % S4 -2346929 % S6 -1316923 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | d4a8a6e37ec2 | screen_failed | S2 -5238928 % S4 -16949469 % S6 -7704304 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 8ae36a2550f6 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | e62e7cc3b0f5 | screen_failed | S2 -199 % S4 -632 % S6 -288 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | d6ca2d5eba65 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 58260e35e113 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 4742b58415cc | screen_failed | S2 -11574 % S4 -37446 % S6 -17021 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 58e75eab3105 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | ee7427112cff | screen_failed | S2 0 % S4 1 % S6 2 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | d0e6ab5aa0ec | screen_failed | S2 -39 % S4 -125 % S6 -830 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | ba4a7cf3ce5f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | b24bf8efba59 | screen_failed | S2 -21 % S4 -68 % S6 -440 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 5a1e4bd781ba | screen_failed | S2 -1565 % S4 -5062 % S6 -2697 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 02774a3b5de8 | screen_failed | S2 -5 % S4 -15 % S6 -6 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 7b9186413f7b | screen_failed | S2 -282 % S4 -902 % S6 -358 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | d626596fa0b6 | screen_failed | S2 -4833654 % S4 -15638292 % S6 -7321346 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 55de3606e887 | screen_failed | S2 -13 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | f03780a17af7 | screen_failed | S2 -11096 % S4 -35900 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 5c4e5728de77 | screen_failed | S2 -201 % S4 -655 % S6 -296 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 0cc2c2bcbdf9 | screen_failed | S2 -19 % S4 -61 % S6 -28 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 7340f9a1f9d8 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 97ea01b1fdcc | screen_failed | S2 -4868064 % S4 -15749619 % S6 -7158918 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | d3d13de3b84d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 0b05d3b317c8 | screen_failed | S2 -1641 % S4 -5693 % S6 -2687 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 3856e7f8b80c | screen_failed | S2 -1119 % S4 -3625 % S6 -1722 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | f4aa49af493c | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | e41f5dc60ad5 | screen_failed | S2 -269 % S4 -869 % S6 -399 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | a4610bdc0208 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | e373afbea6b4 | screen_failed | S2 -2032 % S4 -6576 % S6 -2989 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | d78b9e7027ef | screen_failed | S2 -216 % S4 -699 % S6 -318 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | e890b83e416e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 3f13749aae3e | screen_failed | S2 -3354 % S4 -10871 % S6 -6096 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 4f8854b81d82 | screen_failed | S2 -569696 % S4 -1843132 % S6 -1030212 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 6a940649ceae | screen_failed | S2 -1 % S4 -2 % S6 -16 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 7f85fbaf352e | screen_failed | S2 -6554265 % S4 -21204974 % S6 -9638627 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | b2bf1cfab06a | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 61b3651b3068 | screen_failed | S2 -6653344 % S4 -21525524 % S6 -9784336 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | b1094f016d30 | screen_failed | S2 -2966874 % S4 -9598711 % S6 -4875771 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 3f9fde194e21 | screen_failed | S2 -3720441 % S4 -12036712 % S6 -5813620 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 1bcd2bf04080 | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 9d4fd2344bcf | screen_failed | S2 -1976 % S4 -6394 % S6 -2906 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 4476da5e2fea | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 83f2d9c78893 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | c996f1e2b78c | screen_failed | S2 -2835102 % S4 -9172388 % S6 -4317036 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 701073d32b5c | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 038b3d330b60 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 8dca00e59c73 | screen_failed | S2 -1827520 % S4 -5912563 % S6 -3233179 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 70751a0b280d | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | b9dc292cf903 | screen_failed | S2 -377 % S4 -1097 % S6 -529 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 8453186dd204 | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | f044345d2857 | screen_failed | S2 -3948467 % S4 -12774452 % S6 -6076169 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 275368d186bb | screen_failed | S2 -10520 % S4 -34034 % S6 -16393 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | bd126abdb1e6 | screen_failed | S2 -1639 % S4 -5304 % S6 -2512 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | fd2da0c74b10 | screen_failed | S2 -257 % S4 -818 % S6 -391 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 1192f2777624 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | ac03e4fc3e77 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 461b2c846d10 | screen_failed | S2 -236 % S4 -764 % S6 -348 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | d6159a9403a8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 554ebf5e5fa0 | screen_failed | S2 -173188 % S4 -560313 % S6 -254738 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | d88cc5f3bf77 | screen_failed | S2 -230 % S4 -729 % S6 -355 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 40b16026b9c0 | evaluated | S2 875 % S4 1618 % S6 1097 % | c0001 | 0/6 | -10.15 | pinned |
| 64 | 2 | uct-191 | new_topology | 3194f7b4da98 | screen_failed | S2 -201 % S4 -662 % S6 -307 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 80bdea96fca6 | screen_failed | S2 -5457579 % S4 -17656932 % S6 -8272292 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 18c469bf09b4 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 4db77197f3fa | screen_failed | S2 -9423 % S4 -30488 % S6 -13858 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 925701200a99 | screen_failed | S2 -768829 % S4 -2487385 % S6 -1167414 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | f3bdf2271eb1 | screen_failed | S2 -325 % S4 -1051 % S6 -477 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | ac8a77683040 | screen_failed | S2 -239 % S4 -779 % S6 -760 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 17b587177a0f | screen_failed | S2 -77539 % S4 -250862 % S6 -114028 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 996010fd2c46 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 3afff8d8f127 | screen_failed | S2 -2205542 % S4 -7135576 % S6 -3245977 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 5dfcf6016181 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | b85518067b1f | screen_failed | S2 -6006049 % S4 -19431335 % S6 -8832425 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | ce03701ae8b7 | screen_failed | S2 -1769233 % S4 -5723988 % S6 -2906609 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | cf4badafdc48 | screen_failed | S2 -1800439 % S4 -5824949 % S6 -2647754 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | ec5bd43bfd0c | screen_failed | S2 -189 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 07b5d393202b | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 86e7b1ed1148 | screen_failed | S2 -4058122 % S4 -13129218 % S6 -6251412 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 48d55f9c5c22 | screen_failed | S2 -6656911 % S4 -21537065 % S6 -9789575 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 22dbe9ff3bbd | screen_failed | S2 -20 % S4 -64 % S6 -36 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | 752cae5ca81f | screen_failed | S2 -424 % S4 -1372 % S6 -628 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 2147a7792aad | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 894f5d57eb25 | screen_failed | S2 -39 % S4 -111 % S6 -56 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 9bb965fa2544 | screen_failed | S2 -237 % S4 -753 % S6 -363 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 90354ff97499 | screen_failed | S2 -66 % S4 -198 % S6 -484 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 6524ebc23053 | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | eaf47eda0f7c | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 319e6e312fab | screen_failed | S2 -5415 % S4 -17520 % S6 -7964 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 3e0c63ac9ba5 | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 7438f1752262 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | e44f63391d3a | screen_failed | S2 -6049380 % S4 -19571523 % S6 -8896147 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 45072f75194b | screen_failed | S2 -6313745 % S4 -20426820 % S6 -9284919 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 70576c6b0334 | screen_failed | S2 -225 % S4 -727 % S6 -331 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 9ace80e4359e | screen_failed | S2 -2 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | f0cca04e7586 | screen_failed |  | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 619c042bf29b | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 596670c3a929 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 653e91d5fc91 | screen_failed |  | - | - | - | sim_failed |
| 76 | 3 | uct-228 | new_topology | 691ae19fc733 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | e43ce248cea3 | screen_failed | S2 -5700566 % S4 -18443007 % S6 -8383185 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 22706672540e | screen_failed | S2 -329 % S4 -1063 % S6 -483 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | ca0881ac5619 | screen_failed | S2 -6395503 % S4 -20691332 % S6 -9405173 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 877bf1903ae5 | screen_failed | S6 -277 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | 6b2307e687b9 | screen_failed | S2 -6640781 % S4 -21484879 % S6 -9765855 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | 7ee0c0cc8801 | screen_failed | S2 -1112 % S4 -3597 % S6 -1652 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | 6da91d9e10e5 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | a539c752e5b2 | screen_failed | S2 -4410451 % S4 -14269105 % S6 -6486867 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | 734bf621f71f | screen_failed | S2 -1124167 % S4 -3637015 % S6 -1653232 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | 28d5cbe758de | screen_failed | S2 -223 % S4 -723 % S6 -329 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | b0597c60dea1 | screen_failed | S2 -20585 % S4 -66590 % S6 -30294 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | 4b0fc2e0e682 | screen_failed | S2 -5605007 % S4 -18133845 % S6 -8242657 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | 8713ad677635 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | e22643005f8d | screen_failed | S2 -3815 % S4 -12120 % S6 -5790 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | 6252d61c9138 | screen_failed | S2 -1207 % S4 -3906 % S6 -1876 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | 47bfafb26e4a | screen_failed | S2 -35 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 4d761f36c528 | screen_failed | S2 -22711 % S4 -73477 % S6 -33416 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | de3f4db6000f | screen_failed | S2 -191 % S4 -619 % S6 -316 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | ef32da24eb40 | screen_failed | S2 -4635 % S4 -15002 % S6 -6833 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | 1aeab70d73ac | screen_failed | S2 -206 % S4 -667 % S6 -695 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | 0a5c4508ccd3 | screen_failed | S2 -28853 % S4 -93349 % S6 -42431 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | d7e3de207e00 | screen_failed | S2 -6654387 % S4 -21528867 % S6 -9785861 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | 06066f64a5cf | screen_failed | S2 -50565 % S4 -163576 % S6 -74358 % | - | - | - | underpower |
| 84 | 3 | uct-252 | new_topology | 77ae27095d76 | screen_failed | S2 8 % S4 18 % S6 9 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

2 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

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
| wall time | 2303 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14224 s |
| simulation wall time | 2301 s |
| screening simulations | 2991 |
| screening wall time | 2129 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 252 / 0 / 0 |
| structures / passed the screen | 252 / 1 |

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
