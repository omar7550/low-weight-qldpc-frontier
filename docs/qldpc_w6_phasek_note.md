# Pair-partition lifts of check weight six, Phase K: Compact `n <= 1092` `d = 18` hunt, intermediate `d = 19/20/21` frontier, and exact infinite-group `N_2(K)` `w = 22` determination

Blocks marked `generated` are produced deterministically by `scripts/w6_phasek_tables.py` from the committed artifacts under `data/qldpc/w6_phasek/`; `tests/test_w6_phasek.py` verifies `screen_summary.json`, every generated block, the `N_2(K)` `w = 22` exact determination and Phase J `w = 1..21` regression, `N_2(K)` witness pullbacks, dual-mode exact certification, live `sym_mode 1` replay, and independent `exactB` agreement.

## Summary

<!-- generated:summary -->
- Certified (`w6_phasek_exact_distances.json`): 1 entries: [[1008,144,18]] (C3 x (C3 :_-1 C8)). Every entry has check weight <= 6, k = 2|G|, and exact k d^2/n in {324/7} (peak 324/7 = 46.2857, vs prior weight-<=6 CSS board maximum `codes/768-98-18.json` at 1323/32 = 41.3438). Each entry was proved twice by unchanged `scripts/certify_w6_phasej_cluster.c` (sym_mode 1 and sym_mode 0), all run records pass unchanged `validate_run_record`, and independent `exactB` agrees in 4 of 4 runs (`all_agree = True`).
- Exact infinite-group `N_2(K)` `w = 22` determination (`tkm_d_n2k_w22.json`, C11 port `scripts/verify_tkm_d_n2k_phasek.c`): bit-for-bit exact regression on `w = 1..21` against Phase J (`phasej_w1_21_regression_exact = True`), and at `w = 22` proves `d_Z(tkm_d, N_2(K)) >= 23` (w=22: 1,357,228,058 nodes, found=0; total w=1..22: 2,140,919,272 nodes) and `d_X(tkm_d, N_2(K)) >= 23` (w=22: 1,113,104,536 nodes, found=0; total w=1..22: 1,751,521,681 nodes), ruling out ANY universal 2-step nilpotent ceiling at `w <= 22` (`k d^2 / n >= 529/7 = 75.5714` unobstructed); pulling back all 2 certified Z/X minimum-weight witnesses into `N_2(K)` confirms `all_witnesses_finite_group_specific = True`.
- Frontier comparison (`comparison.json`, board pin `719d99facf6f` at `2026-12-02T02:48:50Z`): all 1 certified triples have 0 equal or dominating weight-<=6 entries on the challenge board (under both submission statuses and certificate tiers, including direct sums), achieve `above (confirmed)` earned-tier `k d^2/n` over all weight-<=6 CSS codes on the board, and have 0 equal, confirmed, or possible dominators in QECDB at check weight <= 6.
- Exact-oracle screen (`screen_summary.json`): 64 non-abelian finite groups (26,500 girth >= 6 lift classes screened, 5,287 exact Stage-2 checks) from the verified 116-group Phase K library (`groups.jsonl`, orders 60 to 168), yielding 1 exact `d >= 18` hits, 0 exact `d >= 19` hits, 0 exact `d >= 20` hits, 0 exact `d >= 21` hits, and 0 exact `d >= 22` hits (maximum exact distance: `d = 18`, maximum single-sector exact distance: `18`).
<!-- /generated:summary -->

## Exact infinite-group `N_2(K)` `w = 22` determination

To determine whether the free 2-step nilpotent quotient `N_2(K) = pi_1(K) / gamma_3(pi_1(K))` of T. Keller's `6 x 14` weight-6 template `tkm_d` admits a universal logical cluster at `w = 22` or remains unobstructed through `w = 22`, Phase K ports the exact infinite covering-graph branch-and-bound verifier of `scripts/verify_tkm_d_n2k_lb.py` to standalone multi-threaded C11 (`scripts/verify_tkm_d_n2k_phasek.c`, parallelizing the 14 independent root columns `col = 0..13` while preserving bit-for-bit identical node counts). The C verifier is fail-closed: it strictly checks every `pthread_create` and `pthread_join` status, asserts explicit `14/14` root completion per weight level before emitting any result, and enforces checked signed 16-bit coordinate conversions plus explicit bounds on the assignment trail, unsatisfied-check list, and propagation queues. The Python driver (`scripts/verify_tkm_d_n2k_phasek.py`) rejects any wrong-sector, duplicate, misordered, zero-node, or `completed_roots != 14` line, emits global `proven_universal_d_lb`/`proven_d_Z_lb`/`proven_d_X_lb` bounds only when `--minw == 1` (emitting an `interval_only` record with null global bounds for any `--minw > 1` slice, and strictly validating any optional `--lower-record` metadata without promoting it to a global bound), confirms bit-for-bit exact regression against Phase J across every weight `w = 1..21` on both sectors (`783,691,214` Z nodes and `638,417,145` X nodes), and resolves `w = 22` exhaustively on both sectors.

<!-- generated:n2k_w22 -->
| sector | w = 1..21 regression exact | w = 21 nodes | w = 22 nodes | w = 22 found | w = 22 max_nq | total w = 1..22 nodes | proven universal lb |
|---|---|---|---|---|---|---|---|
| Z | True | 495,943,045 | 1,357,228,058 | 0 | 6,147,936 | 2,140,919,272 | >= 23 |
| X | True | 400,573,957 | 1,113,104,536 | 0 | 6,900,278 | 1,751,521,681 | >= 23 |
<!-- /generated:n2k_w22 -->

### `N_2(K)` witness pullbacks (`n2k_witness_pullback.json`)

<!-- generated:pullback -->
- `pp6_1008_144_18_tkm_d_G72_9` ([[1008,144,18]], C3 x (C3 :_-1 C8)): Z-witness (w=18, 22 checks, 5 cycles: 4 nonzero in Z^4, 4 nonzero in Z(N_2(K)), finite-group-specific=True); X-witness (w=18, 22 checks, 5 cycles: 4 nonzero in Z^4, 4 nonzero in Z(N_2(K)), finite-group-specific=True).
<!-- /generated:pullback -->

## Methods

- **Universal homomorphism reduction & group library (`scripts/build_w6_phasek_groups.py`, `scripts/search_w6_phasek.py`).** Setting `h = g_0 g_3^{-1}` in `pi_1(K)` of `tkm_d` reduces relators `R_2` and `R_0` identically to `h in C_G(g_1)` and `h g_1^2 in C_G(g_2)`, leaving only `R_1(h g_3, g_1, g_2, g_3) = 1` over `g_3 in G`. This unlocks arbitrary finite non-abelian groups (2-step & higher-step nilpotent, metacyclic, Frobenius, affine `(C_p x C_p) : C_q / Q_8`, `SL(2,3)`, `GL(2,3)`, `SL(2,5)`, `PSL(2,7)`, `A_5`, `S_4`, `S_5`) in `data/qldpc/w6_phasek/groups.jsonl` (orders 60 to 168, `n = 840` to `2352`), verified pairwise non-isomorphic within each order via `qc_lab.small_groups`.
- **Two-stage exact-oracle screen (`scripts/pp_lift_screen_phasej.c`, `scripts/search_w6_phasek.py`).** Stage 1 uses unchanged `scripts/pp_lift_screen_phasej.c` (mode 2, 100% sound); Stage 2 runs unchanged `scripts/certify_w6_phasej_cluster.c` (`sym_mode 1`) in an exact stepwise cascade (`15 -> 17 -> ... -> dmin - 1 -> dcap`).
- **Exact dual-mode certification (`scripts/certify_w6_phasek.py`).** Every selected code is rebuilt from scratch, verified for check weight `<= 6`, `H_X H_Z^T = 0`, exact `GF(2)` rank `k`, and left-translation automorphisms, proved exhaustively twice (`sym_mode 1` and zero-symmetry `sym_mode 0`) by unchanged `scripts/certify_w6_phasej_cluster.c`, validated by unchanged `validate_run_record` & `verify_css_code_params`, and independently cross-checked 4/4 by T. Keller's pinned `exactB.c` (`W = d - 1` none, `W = d` found, both Z and X sectors).
- **Comparison (`scripts/w6_phasek_compare.py`).** Evaluates every certified triple against the pinned snapshot of `unitaryfoundation/qldpc-challenge` (`board_pin.json`), Phase C's `n <= 800` prior-art snapshot + primary sources, and the committed QECDB snapshot (`38,280` rows, including all-weights dominator checks).

## Results

### Certified codes (`w6_phasek_exact_distances.json`)

<!-- generated:certified -->
| code | [[n,k,d]] | d_Z / d_X | group | generator values | k d^2/n | exhausted nodes (sym_mode 1) | exhausted nodes (sym_mode 0) | total nodes (sym_mode 1) | total nodes (sym_mode 0) | exactB runs, agree |
|---|---|---|---|---|---|---|---|---|---|---|
| `pp6_1008_144_18_tkm_d_G72_9` | [[1008,144,18]] | 18 / 18 | C3 x (C3 :_-1 C8) (G72,9) | 71, 19, 47, 10 | 324/7 (46.2857) | 35,921,000 | 1,801,585,975 | 37,471,792 | 1,803,195,661 | 4, True |
<!-- /generated:certified -->

### Comparison with published codes (`comparison.json`)

<!-- generated:comparison -->
- Board pin (`board_pin.json`): `unitaryfoundation/qldpc-challenge` HEAD `719d99facf6f7115411b48eecb2f3a87ac0b70b3` (`2026-12-02T02:48:50Z`), 4158 files in `codes/`, 1378 CSS and 107 stabilizer entries of check weight <= 6.
- [[1008,144,18]] (`k d^2/n = 324/7` = 46.2857): board equal/dominating = 0, dominated (confirmed) = 0, direct-sum target d = 15 (new = True), earned-tier k d^2/n vs CSS (`n' <= 1008`) = `above (confirmed)` (prior best `codes/768-98-18.json` = 1323/32); QECDB weight <= 6 equal/confirmed/possible = 0/0/0 (smallest dominator weight across all weights: 8).
<!-- /generated:comparison -->

### Exact-oracle screen coverage (`screen_summary.json`)

<!-- generated:screen -->
| order | n | group | mode | dmin | lifts | stage1_surv | stage2_checked | hits (d>=18) | hits (d>=19) | hits (d>=20) | hits (d>=21) | max exact d | max sector d | screen_sec | nodes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 60 | 840 | A5 (G60,1) | auto | 18 | 400 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 1.89 | 22,121,513 |
| 60 | 840 | C15 :_2 C4 (G60,2) | auto | 18 | 400 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 16.1 | 362,834,452 |
| 60 | 840 | C15 :_7 C4 (G60,3) | auto | 18 | 400 | 55 | 55 | 0 | 0 | 0 | 0 | - | - | 29.95 | 603,692,837 |
| 60 | 840 | C15 :_-1 C4 (G60,4) | auto | 18 | 400 | 34 | 34 | 0 | 0 | 0 | 0 | - | - | 20.48 | 390,575,443 |
| 60 | 840 | C5 x A4 (G60,5) | auto | 18 | 400 | 92 | 92 | 0 | 0 | 0 | 0 | - | - | 55.61 | 958,856,558 |
| 60 | 840 | C5 x (C3 :_-1 C4) (G60,6) | auto | 18 | 400 | 159 | 159 | 0 | 0 | 0 | 0 | - | - | 27.87 | 1,435,908,660 |
| 60 | 840 | C3 x (C5 :_-1 C4) (G60,7) | auto | 18 | 400 | 129 | 129 | 0 | 0 | 0 | 0 | - | - | 21.35 | 1,101,101,478 |
| 60 | 840 | C2 x (C5 :_-1 C6) (G60,8) | auto | 18 | 400 | 76 | 76 | 0 | 0 | 0 | 0 | - | - | 14.11 | 736,914,727 |
| 60 | 840 | C2 x (C3 :_-1 C10) (G60,9) | auto | 18 | 400 | 104 | 104 | 0 | 0 | 0 | 0 | - | - | 19.07 | 988,748,471 |
| 63 | 882 | C7 :_2 C9 (G63,1) | auto | 18 | 400 | 105 | 105 | 0 | 0 | 0 | 0 | - | - | 56.13 | 1,028,045,867 |
| 63 | 882 | C21 :_4 C3 (G63,2) | auto | 18 | 400 | 18 | 18 | 0 | 0 | 0 | 0 | - | - | 17.03 | 380,110,340 |
| 64 | 896 | H(4,4;4) (G64,1) | auto | 18 | 400 | 59 | 59 | 0 | 0 | 0 | 0 | - | - | 35.47 | 657,426,576 |
| 64 | 896 | C2 x H(4,4;2) (G64,2) | auto | 18 | 400 | 24 | 24 | 0 | 0 | 0 | 0 | - | - | 23.97 | 544,210,287 |
| 64 | 896 | H(8,4;2) (G64,3) | auto | 18 | 400 | 93 | 93 | 0 | 0 | 0 | 0 | - | - | 49.94 | 982,234,910 |
| 64 | 896 | C16 :_5 C4 (G64,4) | auto | 18 | 400 | 124 | 124 | 0 | 0 | 0 | 0 | - | - | 63.92 | 1,044,044,263 |
| 64 | 896 | C16 :_9 C4 (G64,5) | auto | 18 | 400 | 164 | 164 | 0 | 0 | 0 | 0 | - | - | 88.91 | 1,461,444,477 |
| 64 | 896 | C8 :_5 C8 (G64,6) | auto | 18 | 400 | 138 | 138 | 0 | 0 | 0 | 0 | - | - | 77.37 | 1,327,163,680 |
| 64 | 896 | C4 :_3 C16 (G64,7) | auto | 18 | 400 | 155 | 155 | 0 | 0 | 0 | 0 | - | - | 77.66 | 1,334,318,985 |
| 64 | 896 | Q8 x Q8 (G64,8) | auto | 18 | 400 | 136 | 136 | 0 | 0 | 0 | 0 | - | - | 193.34 | 2,051,942,222 |
| 64 | 896 | N2(F3,2) (G64,9) | auto | 18 | 400 | 13 | 13 | 0 | 0 | 0 | 0 | - | - | 13.08 | 264,421,892 |
| 64 | 896 | C16 :_3 C4 (G64,11) | auto | 18 | 400 | 51 | 51 | 0 | 0 | 0 | 0 | - | - | 44.45 | 577,823,079 |
| 64 | 896 | C16 :_7 C4 (G64,12) | auto | 18 | 400 | 73 | 73 | 0 | 0 | 0 | 0 | - | - | 41.53 | 775,079,353 |
| 64 | 896 | C8 :_3 C8 (G64,13) | auto | 18 | 400 | 130 | 130 | 0 | 0 | 0 | 0 | - | - | 80.86 | 1,177,022,751 |
| 64 | 896 | C8 :_7 C8 (G64,14) | auto | 18 | 400 | 103 | 103 | 0 | 0 | 0 | 0 | - | - | 76.41 | 1,038,976,518 |
| 64 | 896 | C8 x Q8 (G64,15) | auto | 18 | 400 | 189 | 189 | 0 | 0 | 0 | 0 | - | - | 120.01 | 1,663,697,275 |
| 64 | 896 | C8 : Q8 (G64,16) | auto | 18 | 800 | 53 | 53 | 0 | 0 | 0 | 0 | - | - | 32.84 | 660,334,311 |
| 64 | 896 | C2 x (C4 :_-1 C8) (G64,17) | auto | 18 | 400 | 142 | 142 | 0 | 0 | 0 | 0 | - | - | 29.78 | 1,377,791,753 |
| 64 | 896 | C4 x (C4 :_-1 C4) (G64,18) | auto | 18 | 400 | 129 | 129 | 0 | 0 | 0 | 0 | - | - | 28.95 | 1,280,863,621 |
| 64 | 896 | C2 x (C8 :_-1 C4) (G64,19) | auto | 18 | 400 | 64 | 64 | 0 | 0 | 0 | 0 | - | - | 15.49 | 792,395,980 |
| 66 | 924 | C11 :_-1 C6 (G66,1) | auto | 18 | 400 | 62 | 62 | 0 | 0 | 0 | 0 | - | - | 37.16 | 561,240,302 |
| 68 | 952 | C17 :_4 C4 (G68,1) | auto | 18 | 400 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 2.25 | 6,837,146 |
| 68 | 952 | C17 :_-1 C4 (G68,2) | auto | 18 | 400 | 34 | 34 | 0 | 0 | 0 | 0 | - | - | 35.19 | 386,643,511 |
| 70 | 980 | C7 :_-1 C10 (G70,1) | auto | 18 | 400 | 117 | 117 | 0 | 0 | 0 | 0 | - | - | 68.05 | 1,014,353,673 |
| 70 | 980 | C5 :_-1 C14 (G70,2) | auto | 18 | 400 | 166 | 166 | 0 | 0 | 0 | 0 | - | - | 89.48 | 1,348,633,747 |
| 72 | 1008 | C9 x Q8 (G72,1) | auto | 18 | 400 | 211 | 211 | 0 | 0 | 0 | 0 | - | - | 76.62 | 1,902,173,835 |
| 72 | 1008 | H(6,6;2) (G72,2) | auto | 18 | 400 | 153 | 153 | 0 | 0 | 0 | 0 | - | - | 49.01 | 1,466,009,424 |
| 72 | 1008 | S4 x C3 (G72,3) | auto | 18 | 400 | 31 | 31 | 0 | 0 | 0 | 0 | - | - | 17.22 | 632,518,788 |
| 72 | 1008 | SL(2,3) x C3 (G72,4) | auto | 18 | 400 | 109 | 109 | 0 | 0 | 0 | 0 | - | - | 39.51 | 1,237,973,030 |
| 72 | 1008 | (C3 x C3) : Q8 (G72,5) | auto | 18 | 400 | 112 | 112 | 0 | 0 | 0 | 0 | - | - | 21.24 | 687,737,520 |
| 72 | 1008 | (C3 x C3) : C8 (G72,6) | auto | 18 | 400 | 15 | 15 | 0 | 0 | 0 | 0 | - | - | 8.86 | 352,363,538 |
| 72 | 1008 | C6 x A4 (G72,7) | auto | 18 | 400 | 73 | 73 | 0 | 0 | 0 | 0 | - | - | 23.28 | 823,583,162 |
| 72 | 1008 | C9 : Q8 (G72,8) | auto | 18 | 800 | 68 | 68 | 0 | 0 | 0 | 0 | - | - | 47.08 | 617,537,111 |
| 72 | 1008 | C3 x (C3 :_-1 C8) (G72,9) | auto | 18 | 800 | 378 | 378 | 1 | 0 | 0 | 0 | 18 | 18 | 336.81 | 3,566,420,731 |
| 75 | 1050 | (C5 x C5) : C3 (G75,1) | auto | 18 | 400 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 21.04 | 948,403,967 |
| 78 | 1092 | C13 :_3 C6 (G78,1) | auto | 18 | 400 | 60 | 60 | 0 | 0 | 0 | 0 | - | - | 23.52 | 884,790,172 |
| 78 | 1092 | C13 :_4 C6 (G78,2) | auto | 18 | 400 | 9 | 9 | 0 | 0 | 0 | 0 | - | - | 4.74 | 157,704,480 |
| 80 | 1120 | C10 : Q8 (G80,1) | auto | 19 | 400 | 68 | 68 | 0 | 0 | 0 | 0 | - | - | 25.22 | 469,780,715 |
| 88 | 1232 | C11 : Q8 (G88,1) | auto | 19 | 400 | 2 | 2 | 0 | 0 | 0 | 0 | - | - | 5.16 | 56,299,192 |
| 104 | 1456 | C13 : Q8 (G104,1) | auto | 19 | 400 | 16 | 16 | 0 | 0 | 0 | 0 | - | - | 21.89 | 182,348,329 |
| 117 | 1638 | C13 :_3 C9 (G117,1) | auto | 19 | 400 | 254 | 120 | 0 | 0 | 0 | 0 | - | - | 427.46 | 2,918,897,830 |
| 120 | 1680 | SL(2,5) (G120,1) | auto | 19 | 400 | 51 | 51 | 0 | 0 | 0 | 0 | - | - | 53.65 | 732,135,147 |
| 120 | 1680 | C15 : Q8 (G120,9) | auto | 19 | 400 | 75 | 75 | 0 | 0 | 0 | 0 | - | - | 131.72 | 837,093,472 |
| 128 | 1792 | H(8,4;4) (G128,1) | auto | 19 | 300 | 214 | 120 | 0 | 0 | 0 | 0 | - | - | 121.83 | 1,926,382,141 |
| 128 | 1792 | C2 x H(4,4;4) (G128,2) | auto | 19 | 300 | 158 | 120 | 0 | 0 | 0 | 0 | - | - | 111.69 | 1,525,013,570 |
| 128 | 1792 | C16 :_5 C8 (G128,3) | auto | 19 | 300 | 229 | 120 | 0 | 0 | 0 | 0 | - | - | 213.48 | 2,458,027,453 |
| 136 | 1904 | C17 : Q8 (G136,1) | auto | 19 | 400 | 3 | 3 | 0 | 0 | 0 | 0 | - | - | 12.94 | 65,902,423 |
| 152 | 2128 | C19 : Q8 (G152,1) | auto | 19 | 400 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 12.41 | 43,120,316 |
| 162 | 2268 | H(18,3;3) (G162,1) | w13zero | 21 | 400 | 259 | 60 | 0 | 0 | 0 | 0 | - | - | 608.86 | 5,595,623,051 |
| 162 | 2268 | C6 x H(3,3;3) (G162,2) | w13zero | 21 | 400 | 103 | 60 | 0 | 0 | 0 | 0 | - | - | 368.18 | 3,790,062,314 |
| 162 | 2268 | C9 :_4 C18 (G162,3) | w13zero | 21 | 400 | 357 | 60 | 0 | 0 | 0 | 0 | - | - | 266.51 | 3,601,620,916 |
| 162 | 2268 | C27 :_10 C6 (G162,4) | w13zero | 21 | 400 | 336 | 60 | 0 | 0 | 0 | 0 | - | - | 501.18 | 5,321,888,135 |
| 162 | 2268 | C6 x (C9 :_4 C3) (G162,5) | w13zero | 21 | 400 | 302 | 60 | 0 | 0 | 0 | 0 | - | - | 561.08 | 5,819,338,430 |
| 168 | 2352 | PSL(2,7) (G168,1) | auto | 19 | 400 | 25 | 25 | 0 | 0 | 0 | 0 | - | - | 28.66 | 291,360,619 |
| 168 | 2352 | C21 : Q8 (G168,3) | auto | 19 | 400 | 57 | 57 | 0 | 0 | 0 | 0 | - | - | 123.42 | 692,447,195 |
<!-- /generated:screen -->

## Reproduction

<!-- generated:reproduction -->
```bash
uv run python scripts/build_w6_phasek_groups.py
uv run python scripts/verify_tkm_d_n2k_phasek.py --minw 1 --maxw 22 --threads 3 --out REPLAY/tkm_d_n2k_w22.json
uv run python scripts/select_w6_phasek.py --dmin 18 --max-n 4096 --max-per-group 1 --max-per-triple 1 --max-per-d 1 --strictly-pareto --out REPLAY/selection.json
uv run python scripts/certify_w6_phasek.py build
uv run python scripts/replay_w6_phasek.py run --out REPLAY/runs --threads 3 --modes 1
uv run python scripts/replay_w6_phasek.py compare --replay REPLAY/runs --modes 1
uv run python scripts/certify_w6_phasek.py assemble
uv run python scripts/analyze_w6_phasek_n2k.py
git clone -q https://github.com/TimoKellerMath/quantum-error-correction.git REPLAY/keller && git -C REPLAY/keller checkout -q 2a15e549f6f49b58a0dbcfe34f32d3c05534be18
cc -O3 -march=native -pthread -o REPLAY/exactB REPLAY/keller/two-block-and-amplified-codes/src/exactB.c
uv run python scripts/crosscheck_w6_phasek_exactB.py --exactb REPLAY/exactB --source REPLAY/keller/two-block-and-amplified-codes/src/exactB.c --threads 3 --no-symmetry-max-n 0
git clone -q --filter=blob:none --no-checkout https://github.com/unitaryfoundation/qldpc-challenge.git REPLAY/board && git -C REPLAY/board checkout -q 719d99facf6f7115411b48eecb2f3a87ac0b70b3
uv run python scripts/w6_phasek_compare.py pin-board --board REPLAY/board
uv run python scripts/w6_phasek_compare.py compare
uv run python scripts/w6_phasek_tables.py --check
uv run pytest -q tests/test_w6_phasek.py tests/test_w6_phasej.py
```
<!-- /generated:reproduction -->
