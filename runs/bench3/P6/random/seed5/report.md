# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/random/seed5`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 34fcd91db293 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | random-003 | new_topology | 98d67c240a14 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 2c54a66aa7a1 | screen_failed | S2 -458647 % S4 -2146857 % S6 -975844 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | 78e2ca178685 | screen_failed | S2 -13 % S4 -58 % S6 -27 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | 7148b414314b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 824325c3b451 | screen_failed | S2 -326857 % S4 -1529969 % S6 -715044 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 7d27ea8a639e | screen_failed | S2 -101213 % S4 -473763 % S6 -248712 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | e85a777185e8 | screen_failed | S2 -386556 % S4 -1809334 % S6 -822466 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 5e40adcc20e7 | screen_failed | S2 -1128 % S4 -5279 % S6 -2401 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 40c719b638d7 | screen_failed | S2 -448334 % S4 -2098583 % S6 -953903 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | b295e6407191 | screen_failed | S2 -990 % S4 -4631 % S6 -2147 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | fab7155107fa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | dc5222e27865 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | da0311190f7b | screen_failed | S2 -10 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | 41f5ad264f6b | screen_failed | S2 -460419 % S4 -2155156 % S6 -979615 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 2b6e1279300d | screen_failed | S2 -224107 % S4 -1049010 % S6 -504307 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | abea959bc752 | screen_failed | S2 -280 % S4 -1324 % S6 -719 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | f805dc71bff4 | screen_failed | S2 -440396 % S4 -2061430 % S6 -937014 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 4bf77619106f | screen_failed | S2 -405486 % S4 -1898021 % S6 -862737 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | d1569ed7964b | screen_failed | S2 -138864 % S4 -650008 % S6 -295453 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | cb9b202255d2 | screen_failed | S2 -10 % S4 -54 % S6 -22 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 27d523b94c47 | screen_failed | S2 -257903 % S4 -1207205 % S6 -559671 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 74ab9f6a6f8d | screen_failed | S2 -454325 % S4 -2126629 % S6 -966649 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | b2c7e74ded20 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 60f72f5ca136 | screen_failed | S2 -50419 % S4 -236003 % S6 -109643 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 9e79991f113c | screen_failed | S2 -152 % S4 -710 % S6 -325 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | ea7d2451bcbe | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 3349dc4ad621 | screen_failed | S2 -357172 % S4 -1671868 % S6 -775096 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | 1fc6729ba792 | screen_failed | S2 -95 % S4 -447 % S6 -231 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | 947a3a623213 | screen_failed | S2 -419331 % S4 -1962827 % S6 -892194 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 9c64daddcdd0 | screen_failed | S2 -233011 % S4 -1090692 % S6 -505409 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 0c4332f1253d | screen_failed | S2 -316171 % S4 -1479951 % S6 -672714 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 3fcf1fbd9ee3 | screen_failed | S2 -109 % S4 -509 % S6 -235 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | f57835bc29b9 | screen_failed | S2 -121163 % S4 -567147 % S6 -265682 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 04afbc74f9de | screen_failed | S2 -78113 % S4 -365634 % S6 -166197 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | f3ae5dea5051 | screen_failed | S2 -459787 % S4 -2152197 % S6 -978271 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | b4b38e630baa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | ddc1ea32befc | screen_failed | S2 -233554 % S4 -1093231 % S6 -506579 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | 965327ae05eb | screen_failed | S2 -14 % S4 -61 % S6 -29 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 9f2842c320c0 | evaluated | S2 194 % S4 355 % S6 354 % | c0001 | 0/6 | 7.72 | underpower / ripple |
| 14 | 3 | random-042 | new_topology | 2bfe4091fa8a | screen_failed | S2 -2039 % S4 -9577 % S6 -4330 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | c5fe28d51b8d | screen_failed | S2 -207331 % S4 -970485 % S6 -481048 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | a6e5e1db5850 | screen_failed | S2 -0 % S4 -1 % S6 -6 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | ddad1c8096ed | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | 51503a46e99a | screen_failed | S2 -281866 % S4 -1319373 % S6 -611123 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | d2f6ad3941a6 | screen_failed | S2 -2010 % S4 -9398 % S6 -4347 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 6a08e430f5fa | screen_failed | S2 -29 % S4 -138 % S6 -63 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | e40f744e4330 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | b49b0ec4ca29 | screen_failed | S2 -17 % S4 -72 % S6 -71 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | e5ab60c4919d | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 23b8bcbfb9aa | screen_failed | S2 -141679 % S4 -663178 % S6 -301445 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 182403728f41 | screen_failed | S2 -396128 % S4 -1854215 % S6 -855838 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | 63ecd62dad01 | screen_failed | S2 -5 % S4 -21 % S6 -11 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 21dfa8b8394e | screen_failed |  | - | - | - | sim_failed |
| 19 | 2 | random-056 | new_topology | 2d9de4fad2f6 | screen_failed | S2 -22339 % S4 -104566 % S6 -47623 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 1d6ac87eb5a6 | screen_failed | S2 -402717 % S4 -1885057 % S6 -856845 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | a89804526fe8 | screen_failed | S2 -226944 % S4 -1062292 % S6 -492272 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 315f8f5bdb37 | screen_failed | S2 -163871 % S4 -767058 % S6 -348663 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 136decb798c0 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | e2f827daa1ae | screen_failed | S2 -459282 % S4 -2149833 % S6 -977197 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 94d3dbcbce45 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | d97ee60a30a7 | screen_failed | S2 -332896 % S4 -1558228 % S6 -741485 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | c19017fe0a47 | screen_failed | S2 -69 % S4 -324 % S6 -150 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 9f2bb3f686a9 | screen_failed | S2 -37023 % S4 -173299 % S6 -78798 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 88d01fb7a6d9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 629c7fe96f9c | screen_failed | S2 -58 % S4 -272 % S6 -154 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | b7722d279b05 | screen_failed | S2 -12 % S4 -57 % S6 -24 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | aca76457c224 | screen_failed | S2 -205 % S4 -960 % S6 -436 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 35cce2d3ea7c | screen_failed | S2 -132029 % S4 -618008 % S6 -300804 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 764db4b001b0 | screen_failed | S2 -187 % S4 -876 % S6 -398 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | f255f15664b2 | screen_failed | S2 -148 % S4 -692 % S6 -315 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | 659b33c45e25 | screen_failed | S2 -333426 % S4 -1560719 % S6 -731236 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 30c63e1d3e8e | screen_failed | S2 -391372 % S4 -1831950 % S6 -849346 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | 303b55bb1d74 | screen_failed | S2 -390348 % S4 -1827162 % S6 -847007 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | fc3678efc16c | screen_failed | S2 -1562 % S4 -7313 % S6 -3372 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | fade50669d78 | screen_failed | S2 -331982 % S4 -1553959 % S6 -724924 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 141c4fc5c84e | screen_failed | S2 -279309 % S4 -1307403 % S6 -605592 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 697d7c92f4b7 | screen_failed | S2 -57586 % S4 -269551 % S6 -122523 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 610c1c39a551 | screen_failed | S2 -3425 % S4 -16034 % S6 -7329 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 91d9eeab2c26 | screen_failed | S2 -438929 % S4 -2054562 % S6 -933894 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | ed0a51bc0dc0 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 7745845cab2f | screen_failed | S2 -83151 % S4 -389219 % S6 -176918 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | e9f02737af37 | screen_failed | S2 -192 % S4 -1439 % S6 -497 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 2a463001a7bd | screen_failed | S2 -41 % S4 -745 % S6 -154 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 4c5e29d6980e | screen_failed | S2 -159 % S4 -402 % S6 -350 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 9fc2a8e6941e | screen_failed | S2 -10 % S4 -47 % S6 -33 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | f5d9ec80ff51 | screen_failed | S2 -374785 % S4 -1754312 % S6 -797414 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 329d71a3417a | screen_failed | S2 -228349 % S4 -1068841 % S6 -514169 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | b8409217ece8 | screen_failed | S2 -412641 % S4 -1931513 % S6 -877964 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 64dfb4ca2bdb | screen_failed | S2 -3924 % S4 -18369 % S6 -8350 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 460b26aa3c8d | screen_failed | S2 -2 % S4 -11 % S6 -6 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | f9721c36a021 | screen_failed | S2 -23 % S4 -107 % S6 -59 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 793f2171e12b | screen_failed | S2 -127103 % S4 -594950 % S6 -292997 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | adf988280682 | screen_failed | S2 -3118 % S4 -14596 % S6 -6638 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | 79b8cd05dea6 | screen_failed | S2 -13 % S4 -61 % S6 -28 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 41766f9b4636 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | 5b2c52847769 | screen_failed | S2 -449645 % S4 -2104721 % S6 -956692 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 879a40b25619 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | b51b1cccb45a | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 8f19a375da05 | screen_failed | S2 -0 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | c46edfa15bc6 | screen_failed | S2 -52 % S4 -245 % S6 -112 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | c2f12b07d58c | screen_failed | S2 -1690 % S4 -7908 % S6 -3773 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 53e27b427ebf | screen_failed | S2 -296393 % S4 -1387354 % S6 -648803 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 5c030417d94e | screen_failed | S2 -748 % S4 -3474 % S6 -1738 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 86e0b4001922 | screen_failed |  | - | - | - | sim_failed |
| 36 | 2 | random-107 | new_topology | 45e579dd671a | screen_failed | S2 -1930 % S4 -9033 % S6 -4262 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | d3c5d156ad85 | screen_failed | S2 -43 % S4 -154 % S6 -83 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 8b446f5b1e2a | screen_failed | S2 72 % S4 -28 % S6 95 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | c9dd6037eccc | screen_failed | S2 -389939 % S4 -1825247 % S6 -845601 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | d8c19c152345 | screen_failed | S2 -1371 % S4 -6420 % S6 -2918 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | 21ba7a33a7c5 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | b56788efc229 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 8265425847a8 | screen_failed | S2 -10 % S4 -49 % S6 -20 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 34bc33e3aea9 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | d1f2cfd4b5bc | screen_failed | S2 -126816 % S4 -593608 % S6 -277739 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | d244b5d4a173 | screen_failed | S2 -277905 % S4 -1300738 % S6 -602538 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | f99bf2819901 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 6b1a317f652a | screen_failed | S2 -324310 % S4 -1518047 % S6 -709801 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 17194712bd91 | screen_failed | S2 -56048 % S4 -262354 % S6 -119252 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 819732322e65 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | 74784e09c479 | screen_failed | S2 -645 % S4 -2829 % S6 -1367 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 46755d77a8ca | screen_failed | S2 -17 % S4 -79 % S6 -64 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 096df3836c6d | screen_failed | S2 -324946 % S4 -1521024 % S6 -711196 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 2f43f980d512 | screen_failed | S2 -335006 % S4 -1568111 % S6 -725043 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 76b432622707 | screen_failed | S2 -51 % S4 -240 % S6 -167 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | bf44b4a37754 | screen_failed | S2 -154741 % S4 -724318 % S6 -329322 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 5da699b26552 | screen_failed | S2 -445188 % S4 -2083850 % S6 -947209 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | 54591660386c | screen_failed | S2 -19 % S4 -72 % S6 -42 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | c3d8c58b2b1a | evaluated | S2 151 % S4 199 % S6 274 % | c0050 | 0/6 | 1.39 | overvoltage / ripple |
| 44 | 2 | random-131 | new_topology | 25f1eadd2021 | screen_failed | S2 -306224 % S4 -1433388 % S6 -651541 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | 4ae03c3ca164 | screen_failed | S2 -283015 % S4 -1324756 % S6 -602166 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 0b56112aeada | screen_failed | S2 -1 % S4 -4 % S6 2 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | cda90c2d509e | screen_failed | S4 -46 % S6 -21 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | a3c54b5564b7 | screen_failed | S2 -450512 % S4 -2108776 % S6 -958535 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 32f16533f56f | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | fdffd4790522 | screen_failed | S2 -203332 % S4 -951765 % S6 -471837 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 9adb6c54c42c | screen_failed | S2 1 % S4 -2 % S6 0 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 39d1f7638a66 | screen_failed | S2 -208 % S4 -973 % S6 -443 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 128f6c5ad66d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 50f87fb8c66b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | cc6ea7ebc4e7 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | 00f5c3b38100 | screen_failed | S2 -396383 % S4 -1855413 % S6 -843368 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | d3c822a146ed | screen_failed | S2 -405 % S4 -1893 % S6 -870 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | ad3d3cbef731 | screen_failed | S2 -193551 % S4 -906370 % S6 -411717 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | cc6c4ae8a0de | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | 066be7009656 | screen_failed | S2 -8336 % S4 -39050 % S6 -18172 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 6e12a52e7ed8 | screen_failed | S2 -127103 % S4 -594949 % S6 -292994 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | efa90f8366f9 | screen_failed | S2 -11330 % S4 -53034 % S6 -24946 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | ddc9ac1772fd | screen_failed | S2 -270675 % S4 -1266991 % S6 -612067 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 76ab200a6d2e | screen_failed | S2 -34 % S4 -160 % S6 -73 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 5f64d73f5579 | screen_failed | S2 -1338 % S4 -6244 % S6 -2983 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 981a8145c750 | screen_failed | S2 -464 % S4 -2174 % S6 -989 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 6327ee51f7d0 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 8f2cdff22d74 | screen_failed | S2 -396903 % S4 -1857843 % S6 -860169 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | cbc8f6d099d4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 2d0f1f4d4740 | screen_failed | S2 -18143 % S4 -84923 % S6 -39916 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | eef9b413a7d5 | screen_failed | S2 -8088 % S4 -37860 % S6 -18281 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | dd90f59869df | screen_failed | S2 -235 % S4 -1098 % S6 -528 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 4502c2c42719 | screen_failed | S2 -9812 % S4 -45968 % S6 -20910 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | dc22e13c7582 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | b5efe40df332 | screen_failed | S2 -9 % S4 -44 % S6 -19 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 5a1a697bc377 | screen_failed |  | - | - | - | sim_failed |
| 55 | 2 | random-164 | new_topology | 1a167a74761b | screen_failed | S2 -18 % S4 -86 % S6 -39 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | 448081d3bb2f | screen_failed | S2 -277306 % S4 -1298026 % S6 -618073 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | c6665511f731 | screen_failed | S2 -44 % S4 -207 % S6 -94 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | 9b80c2f4e6d6 | screen_failed | S2 -444744 % S4 -2081805 % S6 -946262 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | cd71033c5277 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-041 | 48 | 7.72 | 7.73 | c0046 | 0/6 |
| c0050 | random-130 | 48 | 1.39 | 1.55 | c0087 | 0/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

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

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3751 s |
| model calls | 56 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2768 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22519 s |
| simulation wall time | 3749 s |
| screening simulations | 2010 |
| screening wall time | 2385 s |
| value sizing wall time | 1188 s |
| designs proposed / invalid / duplicate | 168 / 0 / 0 |
| structures / passed the screen | 168 / 2 |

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
