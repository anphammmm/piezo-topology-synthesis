# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/uct/seed7`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 3d4c81488b8a | screen_failed | S2 -6527300 % S4 -21117734 % S6 -9598970 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 645b7630754e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 76b0ce88faf3 | screen_failed |  | - | - | - | sim_failed |
| 2 | 1 | uct-004 | new_topology | 00dcf27c30b0 | screen_failed | S2 -35 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | fa27735522e5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 21ddaaa80f29 | screen_failed | S2 -10437 % S4 -33765 % S6 -17150 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 67947527bf09 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | f54d60c1d0e3 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 87dc6a9dc771 | screen_failed | S2 -2145287 % S4 -6940635 % S6 -3532294 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 33be4fc36b29 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | bd5c33e2be9c | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 39f055bf8ad0 | screen_failed | S2 -6663321 % S4 -21557803 % S6 -9799001 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | c75b7f65eada | screen_failed |  | - | - | - | sim_failed |
| 5 | 2 | uct-014 | new_topology | 58ee7e9b65f1 | screen_failed | S2 -198 % S4 -639 % S6 -290 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 084a7ea5f015 | screen_failed | S2 -2456 % S4 -7944 % S6 -3611 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 9eb80f83bc6e | screen_failed | S2 -5336265 % S4 -17264388 % S6 -8081331 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 1957f8d45b84 | screen_failed |  | - | - | - | sim_failed |
| 6 | 3 | uct-018 | new_topology | 44166e69baa0 | screen_failed | S2 -227 % S4 -731 % S6 -334 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 2133c3a469dd | screen_failed | S2 -27 % S4 -76 % S6 -62 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 6a5db1ee1b13 | screen_failed | S2 -2 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 181288625452 | screen_failed | S2 -6659619 % S4 -21545826 % S6 -9793557 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | b4660d5e6c5f | screen_failed | S2 -556231 % S4 -1799570 % S6 -1102174 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 2ba74a443a53 | screen_failed | S2 -2 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | dd410a28d80e | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 4d98df034dc2 | screen_failed | S2 -3854 % S4 -12454 % S6 -5687 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 3ea8f2bcb0ad | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | e92048ab80dd | screen_failed | S2 -248 % S4 -797 % S6 -756 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 4c3042b93433 | screen_failed | S2 -34 % S4 -109 % S6 -70 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 92964b7a7e31 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 55224117964b | screen_failed | S2 -323 % S4 -1045 % S6 -475 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | ea5a0b18eb22 | screen_failed |  | - | - | - | sim_failed |
| 11 | 2 | uct-032 | new_topology | 2e92d082251c | screen_failed | S2 -4967556 % S4 -16071492 % S6 -7523747 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 157b7442a8d8 | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 0f9ad3dde813 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | b0f7c9e64eca | screen_failed | S2 -108142 % S4 -349867 % S6 -159032 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 1d78e8bbc3db | screen_failed | S2 -210 % S4 -681 % S6 -315 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 46d909c2d30f | screen_failed |  | - | - | - | sim_failed |
| 13 | 2 | uct-038 | new_topology | 952f6d668c6a | screen_failed | S2 -224 % S4 -721 % S6 -333 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | d6dc17aa1e91 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 284872891035 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 8fe6246854cf | screen_failed | S2 -189 % S4 -613 % S6 -278 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | d7d39df0d54b | screen_failed | S2 -414 % S4 -1340 % S6 -630 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | b832838f6fde | screen_failed | S2 -426 % S4 -1376 % S6 -650 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 2fccd1d136fe | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 27982e030232 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | b6469868ac4e | screen_failed | S2 -5261069 % S4 -17021107 % S6 -7967343 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | bbc631984207 | screen_failed | S2 -6658574 % S4 -21542444 % S6 -9792020 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 1e673b5b7ad3 | screen_failed | S2 -5329283 % S4 -17241798 % S6 -8070798 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | b0c225f24f0f | screen_failed | S2 -196 % S4 -642 % S6 -294 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 3b28e8e4e098 | screen_failed | S2 -2401297 % S4 -7768902 % S6 -3531990 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | d3b9948eb4ab | screen_failed | S2 -190 % S4 -615 % S6 -297 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 963bc4c0bbc5 | screen_failed | S2 -6534313 % S4 -21140423 % S6 -9609283 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 1ef645168b11 | screen_failed | S2 -1141763 % S4 -3692976 % S6 -2092817 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 11b164192edf | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | c11091ae2180 | screen_failed | S2 -248926 % S4 -805354 % S6 -383453 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 68743d6f756f | screen_failed | S2 -191 % S4 -615 % S6 -281 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 439f73c06307 | screen_failed | S2 -201 % S4 -632 % S6 -285 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | af2362ae0db7 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | d5e0a8843460 | screen_failed | S2 -181 % S4 -601 % S6 -266 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 4fe1fd53a64f | screen_failed | S2 -191 % S4 -619 % S6 -286 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | af5b5eff29bb | screen_failed | S2 -3703795 % S4 -11982866 % S6 -5706789 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 0991fcfa6b37 | screen_failed | S2 -5763133 % S4 -18645431 % S6 -8475197 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 920d3771d143 | screen_failed | S2 -189 % S4 -610 % S6 -278 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | da643a0d891d | screen_failed | S2 -1288 % S4 -4180 % S6 -1924 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 218608bf7fe8 | screen_failed | S2 -213 % S4 -685 % S6 -311 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 0856d1e37a5d | screen_failed | S2 -2371 % S4 -7669 % S6 -3607 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 12a014ed996f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | ad7e751fb8ab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 669f7408eed6 | screen_failed | S2 -2350 % S4 -7602 % S6 -3455 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 1d6ffa9a8abb | screen_failed | S2 -20 % S4 -64 % S6 -30 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 5875a9fdc8b0 | screen_failed | S2 -4901276 % S4 -15857068 % S6 -7423469 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 3587d6d9d7e8 | screen_failed | S2 -15386 % S4 -49751 % S6 -25153 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | aeda01ba4cea | screen_failed | S2 -492 % S4 -1506 % S6 -715 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 88a5d6dd4f3b | screen_failed | S2 -3123 % S4 -10105 % S6 -4593 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 4a99f990985a | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 1d457cdc7b0c | screen_failed | S2 -465 % S4 -1502 % S6 -688 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 14480d0ea47a | screen_failed | S2 -1989580 % S4 -6436876 % S6 -3278938 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 71f7a4062ebe | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | afc3c5ace44e | screen_failed | S2 -2179197 % S4 -7050344 % S6 -3591748 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 4b7754b24a60 | screen_failed | S2 -16 % S4 -55 % S6 -17 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 9c6c16ec75e0 | screen_failed | S2 -192 % S4 -622 % S6 -282 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 875dc6f6e2b2 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 0bdaff36ca7c | screen_failed | S2 -1163 % S4 -3764 % S6 -1709 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 8b164eb4f5ee | screen_failed | S2 -39 % S4 -125 % S6 -58 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 0e344bdecdc0 | screen_failed | S2 -7 % S4 -22 % S6 -10 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 8cf282b0cfd1 | screen_failed | S2 -6583597 % S4 -21299873 % S6 -9681761 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | f539197aa961 | screen_failed | S2 -772363 % S4 -2498820 % S6 -1135827 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 82c3e25637e0 | screen_failed | S2 -1089 % S4 -3524 % S6 -1602 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 2a772f4067d4 | screen_failed | S2 -6533919 % S4 -21139149 % S6 -9608704 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 1bee106ab7c5 | screen_failed | S2 -208 % S4 -672 % S6 -276 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | eeb0843eedc3 | screen_failed | S2 -6303848 % S4 -20394803 % S6 -9270374 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 25ca288fa1a4 | screen_failed |  | - | - | - | sim_failed |
| 31 | 3 | uct-093 | new_topology | f265a9348aae | screen_failed | S2 -2874936 % S4 -9301263 % S6 -4377593 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 9424e81f22dc | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | d574cd181425 | screen_failed | S2 -754 % S4 -2408 % S6 -1128 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 7e9f291e1c61 | screen_failed | S2 -4047539 % S4 -13094979 % S6 -6132054 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | b477380ae7df | screen_failed | S2 -64953 % S4 -210141 % S6 -95554 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | c7afb494e7b0 | screen_failed | S2 -6542789 % S4 -21167847 % S6 -9621749 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 58bdaf18d6e6 | screen_failed | S2 -2179172 % S4 -7050263 % S6 -3591712 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 074f2be2aef6 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | ddf8777e5adb | screen_failed | S2 -202 % S4 -653 % S6 -297 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | de27500fe7e1 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | acfc28291b72 | screen_failed | S2 -2203924 % S4 -7130338 % S6 -3341804 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | cd8b89ecd7e9 | screen_failed | S2 -482 % S4 -1451 % S6 -678 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 6f268736e3be | screen_failed | S2 -1410 % S4 -4560 % S6 -2153 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 9d14ea2d4419 | screen_failed | S2 -441 % S4 -1427 % S6 -729 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | c7952fca59ac | screen_failed | S2 -223 % S4 -722 % S6 -334 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 3b3b687cc186 | screen_failed | S2 -14117 % S4 -45673 % S6 -20760 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 58e24973541b | screen_failed | S2 -261 % S4 -841 % S6 -402 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 98afdf511394 | screen_failed | S2 -210 % S4 -694 % S6 -313 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 21cbcdaceb82 | screen_failed | S2 -6656541 % S4 -21535869 % S6 -9789032 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 703f32aff057 | screen_failed | S2 -236 % S4 -750 % S6 -343 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 6b6664ff1b72 | screen_failed | S2 -199 % S4 -643 % S6 -292 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 204e1b2026c7 | screen_failed | S2 -985554 % S4 -3188371 % S6 -1800456 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | e3322b3c0f33 | screen_failed | S2 -5376603 % S4 -17394893 % S6 -8142332 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | fcdb46071675 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 5ad0ad4141cd | screen_failed | S2 -28934 % S4 -93609 % S6 -42550 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 881a1a91b8a2 | screen_failed | S2 -115646 % S4 -374150 % S6 -170470 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 0f774df5c270 | screen_failed | S2 -6588334 % S4 -21315198 % S6 -9688726 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 06dfeaf54969 | screen_failed | S2 -1120003 % S4 -3623539 % S6 -2052017 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | a74e0f83c223 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 7cff2000f2e4 | screen_failed | S2 -1233070 % S4 -3989424 % S6 -2369690 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 0d05d8a43b7d | screen_failed | S2 -43 % S4 -124 % S6 -63 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | e527e4edf0f1 | screen_failed | S2 -1600 % S4 -4673 % S6 -2454 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | c7513feb1c55 | screen_failed | S2 -2547606 % S4 -8241642 % S6 -3746695 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 56561cb3bdc9 | screen_failed | S2 -4076347 % S4 -13188182 % S6 -6278141 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | b77b9464f3a3 | screen_failed | S2 -695175 % S4 -2249095 % S6 -1055688 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 6940e7e84154 | screen_failed | S2 -6634251 % S4 -21463748 % S6 -9756259 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 166949d84eea | screen_failed | S2 -54 % S4 -175 % S6 -471 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 279b54b5c10f | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | bc6f643db0c1 | screen_failed | S2 31 % S4 55 % S6 40 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | ba4c51cb6b1c | screen_failed | S2 -2941871 % S4 -9517818 % S6 -4479132 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 9d01c7035b60 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 63b008149239 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 2543c58e5aed | screen_failed | S2 -4561191 % S4 -14756795 % S6 -6707634 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 29269c7a3f22 | screen_failed | S2 -397 % S4 -1287 % S6 -632 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 2f4e3d0f7a00 | screen_failed | S2 -6551549 % S4 -21196187 % S6 -9634630 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | abcb959059fc | screen_failed | S2 -3341285 % S4 -10810149 % S6 -5063474 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | c4ced3ab1e19 | screen_failed | S2 -10549 % S4 -34129 % S6 -15964 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | b8cbd3539f6a | screen_failed | S2 -3030075 % S4 -9803183 % S6 -4959641 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 6dc9718b2225 | screen_failed | S2 -790 % S4 -2132 % S6 -1184 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 45714b6a6716 | screen_failed | S2 -2021 % S4 -6538 % S6 -2989 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 855c5fee1e40 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 843a1637d42b | screen_failed | S2 -2 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | f62232776fc3 | screen_failed | S2 -2929855 % S4 -9478943 % S6 -4460890 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 01ac1e8f9f07 | screen_failed | S2 -71 % S4 -229 % S6 -104 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 5a13c044448f | screen_failed | S2 -352 % S4 -1139 % S6 -532 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 0ebef4de0665 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 9932a6e22e02 | screen_failed | S2 -117052 % S4 -377828 % S6 -181137 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 1cd5c2f405f3 | screen_failed | S2 -16594 % S4 -53679 % S6 -25317 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 44134725e4da | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 1f83b4109354 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 874b6a50135c | screen_failed | S2 -1958802 % S4 -6337289 % S6 -2880592 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 4eb36a6b19c9 | screen_failed | S2 -43 % S4 -126 % S6 -63 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 029ca601d6fe | screen_failed | S2 -234 % S4 -752 % S6 -384 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 32c439f02529 | screen_failed | S2 -20463 % S4 -66204 % S6 -30331 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 8cff85f70894 | screen_failed | S2 -3956300 % S4 -12799793 % S6 -6094914 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 910e40c20dcf | screen_failed | S2 -227 % S4 -734 % S6 -370 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 05d73f3b2a19 | screen_failed | S2 -54 % S4 -175 % S6 -471 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 2e34bb3fee5c | screen_failed | S2 -4622506 % S4 -14955167 % S6 -6797803 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | af57664b40dc | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | a8ce1a728ca9 | screen_failed | S2 -303 % S4 -981 % S6 -446 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 127aa48dad4a | screen_failed | S2 -3608 % S4 -11675 % S6 -6240 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 0ca4a1e4456d | screen_failed | S2 -5329544 % S4 -17242671 % S6 -7837579 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 3d879f82198d | screen_failed | S2 -16265 % S4 -52508 % S6 -86645 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | de034f058e1f | screen_failed | S2 -5730408 % S4 -18539555 % S6 -8427071 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 2ca49bf27320 | screen_failed | S2 -670330 % S4 -2168715 % S6 -985802 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 62e6405cff7d | screen_failed | S2 -1 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 1fdd6006c689 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | f6ecbdf268a0 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 00c8abe6134a | screen_failed | S2 -20 % S4 -66 % S6 -421 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | fe69a62f0089 | screen_failed | S2 -6659175 % S4 -21544390 % S6 -9792910 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 7ccf0193bb48 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 76a489ef1bd5 | screen_failed | S2 -6654969 % S4 -21530782 % S6 -9786725 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | c2d0acfc0671 | screen_failed | S2 -53 % S4 -173 % S6 -470 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | bdfe1e8ea74f | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 8759a7b33c22 | screen_failed | S2 -6635604 % S4 -21468132 % S6 -9758249 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 1946f7566e7f | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | ede745f236da | screen_failed | S2 -341 % S4 -1103 % S6 -895 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | c04b59963b7c | screen_failed | S2 -1624603 % S4 -5256070 % S6 -2389421 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | f507f28122d9 | screen_failed | S2 -5577 % S4 -18052 % S6 -8828 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 02711e70ee2b | screen_failed | S2 -1086 % S4 -3513 % S6 -2373 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | f4215b26d2c7 | screen_failed | S2 -2339432 % S4 -7568751 % S6 -3440342 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 2fc1db6ef483 | screen_failed | S2 -227 % S4 -734 % S6 -1117 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 8c0f113339ce | screen_failed | S2 -1600 % S4 -5176 % S6 -2455 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | 8ef13bb3a93c | screen_failed | S2 -2861157 % S4 -9256686 % S6 -4356599 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | b1bfc803f001 | screen_failed | S2 -247 % S4 -799 % S6 -362 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 938f3aabeb32 | screen_failed | S2 -7948 % S4 -25713 % S6 -12617 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 0955d01d3f69 | screen_failed | S2 -216 % S4 -702 % S6 -714 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 955690508edc | screen_failed | S2 -201 % S4 -665 % S6 -299 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 3a2586a45e89 | screen_failed | S2 -38765 % S4 -125418 % S6 -57008 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | bea474bcfd1c | screen_failed | S2 -8638 % S4 -27936 % S6 -15732 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 972efb1f8d3f | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 5a91684c040c | screen_failed | S2 -367424 % S4 -1187884 % S6 -584628 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 98d30f3c610b | screen_failed | S2 -2296052 % S4 -7428400 % S6 -3541581 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | e7d5b7d423e7 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 4dba4d644096 | screen_failed |  | - | - | - | sim_failed |
| 66 | 3 | uct-198 | new_topology | 161368a5cdb2 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 08605d216ac6 | screen_failed | S2 -223 % S4 -721 % S6 -328 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 0eeaa583c042 | screen_failed | S2 -892 % S4 -2887 % S6 -1342 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | 5b63e6cfa3da | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | f06522dba429 | screen_failed | S2 -5342611 % S4 -17284919 % S6 -8090927 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 503ef321b284 | screen_failed | S2 -982195 % S4 -3177692 % S6 -1444478 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | f366b59446f3 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 742881d36084 | screen_failed |  | - | - | - | sim_failed |
| 69 | 2 | uct-206 | new_topology | c4fb88475e28 | screen_failed | S2 -287 % S4 -927 % S6 -811 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 8473ade996fc | screen_failed | S2 -272 % S4 -879 % S6 -417 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 60586a6229ee | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | c495832640ee | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | c111b482dc07 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 335880d009f7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | a24acc5a5788 | screen_failed | S2 -6642803 % S4 -21491422 % S6 -9768828 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | d9a973236ad5 | screen_failed | S2 -2378 % S4 -7706 % S6 -3595 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | d2a681f805e7 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 2f30446db4f8 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | c37ec24774fd | screen_failed | S2 -197 % S4 -635 % S6 -290 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 2dde2ead5172 | screen_failed | S2 -263 % S4 -833 % S6 -384 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 51f6ca202c5e | screen_failed | S2 -4191751 % S4 -13561524 % S6 -6631234 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | b1d61680f696 | screen_failed |  | - | - | - | sim_failed |
| 74 | 1 | uct-220 | new_topology | 147b7ecb71aa | screen_failed | S2 -6658750 % S4 -21543015 % S6 -9792285 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 7ea8f5f7e270 | screen_failed | S2 -190 % S4 -613 % S6 -280 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | d61bc3a145a8 | screen_failed | S2 -1077 % S4 -3479 % S6 -1589 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | f8b698278cb1 | screen_failed | S2 -36 % S4 -108 % S6 -59 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 4aa98c4f6ef8 | screen_failed | S2 -2966892 % S4 -9598769 % S6 -4875797 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 8ecaa41196ff | screen_failed | S2 -3769854 % S4 -12196585 % S6 -5808335 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | bc24688309a6 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 308348ac0eb8 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | 54a00111e248 | screen_failed | S2 -2436 % S4 -7881 % S6 -3736 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | 40860aea840f | screen_failed | S2 11 % S4 -219 % S6 -384 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | 2b68164b36b0 | screen_failed | S2 -191 % S4 -620 % S6 -298 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | 2c2a81766f76 | screen_failed |  | - | - | - | sim_failed |
| 78 | 1 | uct-232 | new_topology | f8b52cbfcd51 | screen_failed |  | - | - | - | sim_failed |
| 78 | 2 | uct-233 | new_topology | aea1244984f6 | screen_failed | S2 -5430507 % S4 -17569000 % S6 -7986105 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | 75bdd75320e2 | screen_failed | S2 -189 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | b43b026832c6 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | ffd786c00f4b | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | 020b32dd370d | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | a0a456ed3479 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | a574510b47a5 | screen_failed | S2 -6620546 % S4 -21419413 % S6 -9736097 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | 204de9c6e937 | screen_failed | S2 -6377350 % S4 -20632604 % S6 -9378458 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | c80a9870338a | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | 9c3e30b0c34b | screen_failed | S2 -223 % S4 -721 % S6 -327 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | dc52dafb2f0f | screen_failed | S2 -5440959 % S4 -17603109 % S6 -8001507 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | 062d89510dd5 | screen_failed | S2 -211 % S4 -684 % S6 -311 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 80578331086f | screen_failed | S2 -4709860 % S4 -15237782 % S6 -7013165 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | 049a27b966c6 | screen_failed | S2 -28 % S4 -97 % S6 -37 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | a1f266204c00 | screen_failed | S2 -3316 % S4 -9899 % S6 -4709 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | 3b3c39402c3c | screen_failed | S2 -6520503 % S4 -21095744 % S6 -9588975 % | - | - | - | underpower |
| 83 | 3 | uct-249 | new_topology | 11ad0225d5c8 | screen_failed | S2 -2966893 % S4 -9598771 % S6 -4875798 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | a4ddc241d52d | screen_failed | S2 -227 % S4 -730 % S6 -333 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | d66c9d900a45 | screen_failed | S2 -2199 % S4 -7116 % S6 -3235 % | - | - | - | underpower |
| 84 | 3 | uct-252 | new_topology | 7f08d6a413b8 | screen_failed | S2 -618 % S4 -1992 % S6 -898 % | - | - | - | underpower |
| 85 | 1 | uct-253 | new_topology | 6a940649ceae | screen_failed | S2 -1 % S4 -2 % S6 -14 % | - | - | - | underpower |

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
| 85 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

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
| wall time | 3744 s |
| model calls | 85 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3164 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22211 s |
| simulation wall time | 3740 s |
| screening simulations | 2994 |
| screening wall time | 3564 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 253 / 0 / 0 |
| structures / passed the screen | 253 / 0 |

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
