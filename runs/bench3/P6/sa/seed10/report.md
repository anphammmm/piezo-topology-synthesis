# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/sa/seed10`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | 526a96f97e82 | screen_failed | S2 -9287 % S4 -42919 % S6 -20178 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | a8ea649415ba | screen_failed | S2 -317186 % S4 -1484700 % S6 -705697 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 0f96626eab80 | screen_failed | S2 -108945 % S4 -509977 % S6 -261130 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 04d1a049af22 | screen_failed | S2 -1082 % S4 -4551 % S6 -2369 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | fbc841242ba7 | screen_failed | S2 -3607 % S4 -16414 % S6 -8122 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 366ae7e96093 | screen_failed | S2 -4517 % S4 -20627 % S6 -9829 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 295709b33541 | screen_failed | S2 -9440 % S4 -43642 % S6 -20510 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 5452076ec7e1 | screen_failed | S2 -1000 % S4 -4171 % S6 -2140 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | a86e743cd509 | screen_failed | S2 -1176 % S4 -4991 % S6 -2544 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 518712228188 | screen_failed | S2 -269191 % S4 -1260042 % S6 -609321 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 60c21694af47 | screen_failed | S2 -387495 % S4 -1813808 % S6 -840823 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 41ef4bc357b5 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 3ae569a27402 | screen_failed | S2 -457204 % S4 -2140103 % S6 -972774 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | e3798c573e1d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 6699950c7bca | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 101d556a163b | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 82368d64e7d8 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | a939494e217a | screen_failed | S2 -390597 % S4 -1828286 % S6 -831066 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | fe812a0f53da | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | acf3edf8bf6b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | fe9a70c0816d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 3252d74702de | screen_failed | S2 -422128 % S4 -1975917 % S6 -898145 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 0e15af8114dc | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 07f3fd7456c6 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 31430f8186bc | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | e235f83aa81c | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 4e8ca9b0aee6 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 7b73d7de3369 | screen_failed | S2 -37 % S4 -172 % S6 -78 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 3a40a356de49 | screen_failed | S2 -275868 % S4 -1291297 % S6 -598146 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 5555fc07ce63 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | a94a56db6524 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | d480cf753090 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 946c9d5ae507 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 8c3d5dc9e12f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 0ffea2ada576 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 45bf5f178f5f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | b3a3629b9523 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 2d060ad00b67 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 23b0c3af41da | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 14f8369c6e4a | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 6f6fb10e9d10 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | fb9fd0d08fd2 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 59252e7f0851 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 2d58d0ff16bd | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | f8756159ec82 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 68a5fd20d75d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 6e5713a3bff5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | a09c5020e587 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 7f1ed41a8314 | screen_failed | S2 -374982 % S4 -1755237 % S6 -797835 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 0d5765a05d88 | screen_failed | S2 -261498 % S4 -1224031 % S6 -591936 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | fe4cb5d3887a | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 71b1877f3b8b | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 734189e5b383 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | fd9cab9a8c78 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 5c4544a4f716 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 6581722d0944 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 9cbc53942906 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | f915dd1bab16 | screen_failed | S2 -324015 % S4 -1516668 % S6 -709157 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 2c1aff73a5b8 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | b279cd592774 | screen_failed | S2 -455863 % S4 -2133829 % S6 -969922 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 21b5503949ba | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | c9991c33d682 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 79a666ab76f2 | screen_failed | S2 -348338 % S4 -1630520 % S6 -755957 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | b77916e2f5a9 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 429873dd5f5b | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 24206d423582 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 7aa7c28f6bff | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 0866f8485a2b | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | d688f86e390e | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | b6c7a60f44d9 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 7c2ca8ebdef6 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | bdefaec96c88 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 180057ceb15c | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 53672646dbcf | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 303efbb15156 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | e4560b4c2eff | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 7412f7b291e1 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 9432fa7f3f87 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 7d70b4fe71ad | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | f6545c5f2a84 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | c8a9685e7866 | screen_failed | S2 -291601 % S4 -1364941 % S6 -632940 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 498a426f5f13 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 1b3a2eddb222 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 2b8efad2b705 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 05e828ca7e8c | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | b9157ffea822 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | d63ec4aed8f7 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 4327939c2878 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | b91f093e94b2 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | a48b2bcbd896 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 7b8f9e739abe | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 184f204964c4 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 73f292938d7e | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 263b51701162 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | c5ad2e7d7d13 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 6b05ae456caf | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 06f8468c2a85 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | c7415a3bce9c | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 40920192907f | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 1cf73e3c45a3 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 744369a67698 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 0144ef1c2bb6 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 8b1beed53279 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 307125112f30 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 1bd16c5b79b1 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | ab835a391d11 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 1b27b486ab35 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | f688a2cba4fe | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 7a20be76dd59 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 3404c96a3b35 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 5df233c23bbf | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | f81788406261 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 84d1e3d1fad6 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | f039c5ee1d0c | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 97cb5987163b | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | b61fd49d9061 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 6b74e72ad2fe | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 770209a3d51a | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 27f52d7df5fc | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | be5eaca949b0 | screen_failed | S2 -279284 % S4 -1307298 % S6 -621155 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | f3a0ed09bced | screen_failed | S2 -226196 % S4 -1058794 % S6 -503002 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 6d696c55c7e8 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 248f1fa095b9 | screen_failed | S2 -41 % S4 -204 % S6 -80 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 5c21aab53a61 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | cae29a832909 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 4311cc0bb6e6 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 45cee9802a3c | screen_failed | S2 -211 % S4 -986 % S6 -448 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | e00490234ef8 | screen_failed | S2 -279 % S4 -1306 % S6 -620 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 26f1508169af | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 51ccf514a75b | screen_failed | S2 -12 % S4 -51 % S6 -28 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | d75659926d69 | screen_failed | S2 -2 % S4 -23 % S6 -4 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | c9a9105be06b | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 7d21dc99754f | screen_failed | S2 -2 % S4 -23 % S6 -4 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | d6175c9a5466 | screen_failed | S2 1 % S4 -11 % S6 6 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 55b64b583718 | screen_failed | S2 -79 % S4 -390 % S6 -171 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 3ba1e7e36436 | screen_failed | S2 8 % S4 10 % S6 22 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | f1c5af1dc2ac | screen_failed | S2 -143 % S4 -679 % S6 -328 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 2494d34d3231 | screen_failed | S2 10 % S4 16 % S6 25 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 9a2749cf9a6a | screen_failed | S2 10 % S4 16 % S6 25 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 194ea4d3dbb0 | screen_failed | S2 17 % S4 39 % S6 47 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | d5a6817a7f46 | screen_failed | S2 10 % S4 16 % S6 25 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 02c422804424 | screen_failed | S2 10 % S4 16 % S6 25 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 2f2827282f3d | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 720c78b63162 | evaluated | S2 78 % S4 218 % S6 154 % | c0001 | 0/6 | -5.70 | underpower / ripple |
| 49 | 1 | sa-145 | new_topology | c54a99aefdfb | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | b98fef567ae4 | screen_failed | S2 4 % S4 11 % S6 6 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | d1e0cc65f8c1 | screen_failed | S2 -94 % S4 -451 % S6 -210 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 98e6407e695a | screen_failed | S2 10 % S4 17 % S6 28 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 504ff5b2016b | screen_failed | S2 -172 % S4 -820 % S6 -383 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | a20560b046fb | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 114f12a6f289 | screen_failed | S2 10 % S4 16 % S6 25 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 24eb7b6b8d61 | screen_failed | S2 4 % S4 11 % S6 6 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | bcdd770b69e7 | screen_failed | S2 36 % S4 150 % S6 80 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 7a6cb12d3e54 | screen_failed | S2 33 % S4 142 % S6 74 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 464b20271484 | evaluated | S2 78 % S4 336 % S6 182 % | c0002 | 0/6 | -7.76 | sim_failed / underpower / ripple |
| 52 | 3 | sa-156 | new_topology | da62510c4f54 | screen_failed | S2 -16 % S4 -76 % S6 -34 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 23eec0471b1e | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | d518a6a169c7 | screen_failed | S2 42 % S4 143 % S6 86 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 15a0050e8d84 | screen_failed | S4 142 % S6 74 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 85a7566f9030 | evaluated | S2 91 % S4 370 % S6 191 % | c0003 | 0/6 | -25.95 | sim_failed / underpower / ripple |
| 54 | 2 | sa-161 | new_topology | 62607a0ef23d | screen_failed | S2 44 % S4 129 % S6 93 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 4ce443a2a14a | evaluated | S2 68 % S4 175 % S6 123 % | c0004 | 0/6 | -9.75 | sim_failed / underpower / ripple |
| 55 | 1 | sa-163 | new_topology | 81e98b3b4733 | evaluated | S2 57 % S4 143 % S6 106 % | c0005 | 0/6 | -5.29 | underpower / overvoltage / ripple |
| 55 | 2 | sa-164 | new_topology | bd85ca3e793e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | fcb08fcd9f89 | evaluated | S2 91 % S4 370 % S6 191 % | c0006 | 0/6 | -9.76 | sim_failed / underpower / ripple |
| 56 | 1 | sa-166 | new_topology | ad6e6c0e2148 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | d24a8d1de71d | screen_failed | S2 -7 % S4 -38 % S6 -15 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 4f06be3b544c | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 5c85647c2c32 | screen_failed | S2 43 % S4 156 % S6 104 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | dd558febf2aa | screen_failed | S2 -2626 % S4 -12345 % S6 -5590 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 7d48e1e1f2c2 | evaluated | S2 50 % S4 216 % S6 107 % | c0007 | 0/6 | -3.49 | underpower / overvoltage / ripple |
| 58 | 1 | sa-172 | new_topology | a7760db60ae4 | evaluated | S2 87 % S4 392 % S6 194 % | c0008 | 0/6 | -7.75 | sim_failed / underpower / overvoltage / ripple |
| 58 | 2 | sa-173 | new_topology | 39bbb98f6d69 | screen_failed | S2 31 % S4 139 % S6 63 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 07da84a5b878 | screen_failed | S2 14 % S4 49 % S6 27 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 74d940fd6680 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 1daa21ac9699 | screen_failed | S2 -16 % S4 -73 % S6 -36 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | c4bf9b58a72f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | b5efe72fd860 | screen_failed | S2 8 % S4 36 % S6 13 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | b1e8f25ab999 | screen_failed | S2 -139 % S4 -647 % S6 -331 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 39120fa5751f | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | b299edf50c4c | screen_failed | S2 -25 % S4 -128 % S6 -56 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | 043f2604a6b5 | screen_failed | S2 -88 % S4 -414 % S6 -210 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | a7a616e0b7dd | screen_failed | S2 47 % S4 352 % S6 155 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | 0dcdb97ceeaf | screen_failed | S2 -16 % S4 -73 % S6 -33 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | caf8b073e976 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | 0673afec5004 | evaluated | S2 79 % S4 341 % S6 164 % | c0009 | 0/6 | -11.83 | sim_failed / underpower / ripple |
| 63 | 1 | sa-187 | new_topology | 87dcf0512172 | evaluated | S2 62 % S4 275 % S6 133 % | c0010 | 0/6 | 1.25 | underpower / overvoltage / ripple |
| 63 | 2 | sa-188 | new_topology | bdc50655824c | evaluated | S2 58 % S4 241 % S6 124 % | c0011 | 0/6 | -19.89 | sim_failed / underpower / ripple |
| 63 | 3 | sa-189 | new_topology | 0a036d32ae1a | screen_failed | S2 3 % S4 1 % S6 9 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | e99c72be0179 | screen_failed | S2 -32 % S4 -160 % S6 -71 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | 0dcfd8b83919 | screen_failed |  | - | - | - | sim_failed |
| 64 | 3 | sa-192 | new_topology | 78d138124a9c | evaluated | S2 194 % S4 589 % S6 351 % | c0012 | 0/6 | -6.86 | sim_failed / underpower / overvoltage / ripple |
| 65 | 1 | sa-193 | new_topology | 3c098b5892ae | evaluated | S2 189 % S4 589 % S6 351 % | c0013 | 0/6 | -1.65 | overvoltage / ripple |
| 65 | 2 | sa-194 | new_topology | e5e8d75afea0 | screen_failed | S2 23 % S4 98 % S6 46 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | 20f84a315455 | screen_failed | S2 33 % S4 134 % S6 65 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | 2cc6d595340b | evaluated | S2 51 % S4 219 % S6 107 % | c0014 | 0/6 | -15.85 | sim_failed / underpower / ripple |
| 66 | 2 | sa-197 | new_topology | 005ed3801196 | screen_failed | S2 43 % S4 176 % S6 88 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | 93786a4695e0 | evaluated | S2 65 % S4 290 % S6 147 % | c0015 | 0/6 | 2.34 | underpower / overvoltage / ripple |
| 67 | 1 | sa-199 | new_topology | 6ab202094506 | evaluated | S2 92 % S4 385 % S6 192 % | c0016 | 0/6 | -5.03 | underpower / overvoltage / ripple |
| 67 | 2 | sa-200 | new_topology | 4394c00e8312 | evaluated | S2 51 % S4 217 % S6 108 % | c0017 | 0/6 | -15.85 | sim_failed / underpower / ripple |
| 67 | 3 | sa-201 | new_topology | df2d04a9c84c | screen_failed | S2 -12 % S4 -66 % S6 28 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | 8a8a7a41ad2c | screen_failed | S2 -7 % S4 -35 % S6 -15 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | 9713dd9ce670 | evaluated | S2 67 % S4 291 % S6 141 % | c0018 | 0/6 | -9.49 | sim_failed / underpower / overvoltage / ripple |
| 68 | 3 | sa-204 | new_topology | be0fa9142f4d | screen_failed | S2 -15 % S4 -78 % S6 -34 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 712db89488ac | screen_failed | S2 -36 % S4 -189 % S6 -83 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | 78cb1a3d329a | evaluated | S2 72 % S4 319 % S6 168 % | c0019 | 0/6 | -19.89 | sim_failed / underpower / ripple |
| 69 | 3 | sa-207 | new_topology | 8e1eba05bd1f | evaluated | S2 55 % S4 252 % S6 129 % | c0020 | 0/6 | -11.07 | sim_failed / underpower / overvoltage / ripple |
| 70 | 1 | sa-208 | new_topology | bc61e5c21b8e | screen_failed | S2 9 % S4 43 % S6 16 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | 162c4ed8758a | evaluated | S2 187 % S4 566 % S6 345 % | c0021 | 0/6 | -4.02 | sim_failed / underpower / overvoltage / ripple |
| 70 | 3 | sa-210 | new_topology | f5cac9d7f4e4 | screen_failed | S2 45 % S4 202 % S6 89 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | f7b1736e387c | evaluated | S2 56 % S4 236 % S6 116 % | c0022 | 0/6 | -9.78 | sim_failed / underpower / ripple |
| 71 | 2 | sa-212 | new_topology | 0716aeb3e41f | screen_failed | S2 45 % S4 200 % S6 112 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | baa5212e9469 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | 2aca8737f499 | screen_failed | S2 -101 % S4 -461 % S6 -241 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | be9299f602cc | screen_failed | S2 -32 % S4 -161 % S6 -72 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | 8b89b653fbae | screen_failed | S2 -106 % S4 -497 % S6 -264 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | c4f687c5bc67 | screen_failed | S2 -32 % S4 -161 % S6 -71 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | 67408f060cb7 | screen_failed | S2 -7 % S4 -35 % S6 -15 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | e4c3e88941a2 | evaluated | S2 51 % S4 219 % S6 109 % | c0023 | 0/6 | -5.74 | sim_failed / underpower / overvoltage / ripple |
| 74 | 1 | sa-220 | new_topology | 47ba9bd8a94a | screen_failed | S2 -5 % S4 -25 % S6 -9 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | 971d6782babc | evaluated | S2 50 % S4 216 % S6 107 % | c0024 | 0/6 | 0.30 | underpower / ripple |
| 74 | 3 | sa-222 | new_topology | 520e613bee74 | screen_failed | S2 11 % S4 38 % S6 20 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | 0d29bcd1d383 | screen_failed | S2 43 % S4 185 % S6 95 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | 1d8465bbf303 | screen_failed | S2 -6 % S4 -29 % S6 -14 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | 2a67fd4f6464 | screen_failed | S2 49 % S4 210 % S6 104 % | - | - | - | underpower |
| 76 | 1 | sa-226 | new_topology | c90d9bc356b9 | evaluated | S2 58 % S4 242 % S6 124 % | c0025 | 0/6 | -30.00 | sim_failed / underpower |
| 76 | 2 | sa-227 | new_topology | 41051b1dc7a0 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 76 | 3 | sa-228 | new_topology | b5a3d003310e | screen_failed | S2 -87 % S4 -406 % S6 -207 % | - | - | - | underpower |
| 77 | 1 | sa-229 | new_topology | a406965ab845 | screen_failed | S2 11 % S4 45 % S6 20 % | - | - | - | underpower |
| 77 | 2 | sa-230 | new_topology | 8b45d072cc4d | evaluated | S2 289 % S4 895 % S6 593 % | c0026 | 0/6 | -8.54 | sim_failed / overvoltage / ripple |
| 77 | 3 | sa-231 | new_topology | 86e06a0f91e7 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 78 | 1 | sa-232 | new_topology | d8350b25b333 | screen_failed | S2 15 % S4 65 % S6 30 % | - | - | - | underpower |
| 78 | 2 | sa-233 | new_topology | 841155f55f90 | screen_failed | S2 -32 % S4 -160 % S6 -72 % | - | - | - | underpower |
| 78 | 3 | sa-234 | new_topology | 9f248b7dd788 | evaluated | S2 189 % S4 566 % S6 345 % | c0027 | 0/6 | -5.26 | sim_failed / underpower / overvoltage / ripple |
| 79 | 1 | sa-235 | new_topology | 238741e10646 | screen_failed | S2 -11 % S4 -51 % S6 -23 % | - | - | - | underpower |
| 79 | 2 | sa-236 | new_topology | 7e7feac200a7 | evaluated | S2 75 % S4 328 % S6 160 % | c0028 | 0/6 | -7.76 | sim_failed / underpower / ripple |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

29 designs evaluated on the search conditions, 28 distinct structures (excluding the reference).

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
| S2 | 19 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 6 % |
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
| wall time | 3035 s |
| model calls | 79 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16575 s |
| simulation wall time | 3032 s |
| screening simulations | 2835 |
| screening wall time | 2231 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 236 / 0 / 0 |
| structures / passed the screen | 236 / 28 |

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
