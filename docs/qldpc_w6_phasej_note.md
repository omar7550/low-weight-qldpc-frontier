# Pair-partition lifts of check weight six, Phase J: Pushing the 2-step nilpotent frontier beyond `d = 20`

Blocks marked `generated` are produced deterministically by `scripts/w6_phasej_tables.py` from the committed artifacts under `data/qldpc/w6_phasej/`; `tests/test_w6_phasej.py` verifies `screen_summary.json`, every generated block, prover regression agreement against unchanged `scripts/certify_w6_phaseh_cluster.c`, `N_2(K)` witness pullbacks, dual-mode exact certification, and independent `exactB` agreement.

## Summary

<!-- generated:summary -->
- Certified (`w6_phasej_exact_distances.json`): 1 entries: [[2646,378,21]] (H(21,3;3)). Every entry has check weight <= 6, k = 2|G|, and exact k d^2/n in {63} (peak 63 = 63.0000, vs Phase I's 400/7 = 57.1429 and the prior weight-<=6 CSS board maximum `codes/768-98-18.json` at 1323/32 = 41.3438). Each entry was proved twice by `scripts/certify_w6_phasej_cluster.c` (sym_mode 1 and sym_mode 0), all run records pass the unchanged `validate_run_record`, and independent `exactB` agrees in 4 of 4 runs (`all_agree = True`).
- Prover regression (`prover_regression.json`): `scripts/certify_w6_phasej_cluster.c` (n <= 4096) matches unchanged `scripts/certify_w6_phaseh_cluster.c` on all 2 committed reference codes (`all_agree = True`): `pp6_1344_192_18_tkm_d_G96_1` ([[1344,192,18]]), `pp6_1890_270_20_tkm_d_G135_1` ([[1890,270,20]]).
- Free 2-step nilpotent `N_2(K)` infinite-group lower bound (`tkm_d_n2k_lb.json`) & witness pullback (`n2k_witness_pullback.json`): direct exact branch-and-bound over the infinite covering graph of `N_2(K) = pi_1(K) / gamma_3(pi_1(K))` proves `d_Z(tkm_d, N_2(K)) >= 22` (783,691,214 nodes) and `d_X(tkm_d, N_2(K)) >= 22` (638,417,145 nodes), ruling out ANY universal 2-step nilpotent ceiling at `w <= 21`; pulling back all 2 certified Z/X minimum-weight witnesses into `N_2(K)` confirms `all_witnesses_finite_group_specific = True`.
- Frontier comparison (`comparison.json`, board pin `719d99facf6f` at `2026-12-02T02:48:50Z`): all 1 certified triples have 0 equal or dominating weight-<=6 entries on the challenge board (under both submission statuses and certificate tiers, including direct sums), achieve `above (confirmed)` earned-tier `k d^2/n` over all weight-<=6 CSS codes on the board, and have 0 equal, confirmed, or possible dominators in QECDB at check weight <= 6.
- Exact-oracle screen (`screen_summary.json`): 11 strictly 2-step nilpotent groups (4,428 girth >= 6 lift classes screened, 1,055 exact Stage-2 checks; all 11/11 screen records pinned to shipped Stage-1 `1dd81bd13586` and Stage-2 `59409461c242`) from the verified 35-group Phase J library (`groups.jsonl`, orders 81 to 270), yielding 2 exact `d >= 19` hits, 2 exact `d >= 20` hits, 2 exact `d >= 21` hits, and 0 exact `d >= 22` hits (maximum exact distance: `d = 21`, maximum single-sector exact distance: `21`). The order-125 `H(5,5;5)` exhaustion covers all 275 normalized surjections (224 girth >= 6: 120 with `[g_1, g_2] != 1` and 104 with `[g_1, g_2] = 1`, each of the 104 zero-commutator classes also carrying certified exact weight-18 Z and X witnesses in `h555_zero_commutator_witnesses.json`).
<!-- /generated:summary -->

## Prover extension (`n <= 4096`), direct `N_2(K)` lower bound, and witness pullbacks

To extend exact-oracle screening and dual-mode certification past `n = 2048` while leaving all Phase B–I provers and artifacts completely untouched, Phase J introduces `scripts/certify_w6_phasej_cluster.c` (`MAXN = 4096`) and `scripts/pp_lift_screen_phasej.c` (`MAXN = 4096`), incorporating CSR cache-compact adjacency, single-pass fused XOR unit propagation and stabilizer-majority pruning, timestamped disjoint-check packing, and descending-degree root ordering while maintaining 100% schema and witness compatibility with unchanged `validate_run_record` of `scripts/certify_prxq_w6.py`. Regression verification (`scripts/verify_phasej_prover_regression.py`) confirms exact agreement against unchanged `scripts/certify_w6_phaseh_cluster.c` on both committed reference codes `pp6_1344_192_18_tkm_d_G96_1` (`[[1344,192,18]]`) and `pp6_1890_270_20_tkm_d_G135_1` (`[[1890,270,20]]`).

Furthermore, direct exact branch-and-bound over the infinite covering graph of the free 2-step nilpotent quotient `N_2(K) = pi_1(K) / gamma_3(pi_1(K))` (`scripts/verify_tkm_d_n2k_lb.py`, `data/qldpc/w6_phasej/tkm_d_n2k_lb.json`) proves `d_Z(tkm_d, N_2(K)) >= 22` and `d_X(tkm_d, N_2(K)) >= 22` with zero clusters found at weights `w = 1..21` on either sector, establishing directly in `N_2(K)` that no universal 2-step nilpotent obstruction caps `tkm_d` at `w <= 21`.

<!-- generated:pullback -->
- `pp6_2646_378_21_tkm_d_G189_1` ([[2646,378,21]], H(21,3;3)): Z-witness (w=21, 26 checks, 6 cycles: 3 nonzero in Z^4, 5 nonzero in Z(N_2(K)), finite-group-specific=True); X-witness (w=21, 25 checks, 5 cycles: 2 nonzero in Z^4, 4 nonzero in Z(N_2(K)), finite-group-specific=True).
<!-- /generated:pullback -->

## Methods

- **Group library (`scripts/build_w6_phasej_groups.py`).** Explicit verified presentations for strictly 2-step nilpotent finite groups with derived-subgroup exponent `>= 3` spanning orders 81 to 270 (`n = 1134` to `n = 3780`), stored in `data/qldpc/w6_phasej/groups.jsonl` with local sequential indices `[order, idx]`, verified strictly 2-step nilpotent and pairwise non-isomorphic within each order via `qc_lab.small_groups`.
- **Two-stage exact-oracle screen (`scripts/pp_lift_screen_phasej.c`, `scripts/search_w6_phasej.py`, `scripts/verify_h555_zero_commutator_witnesses.py`).** Automorphism-reduced `w_13 = 0` (`g_3 in Z(G)`) and full-family enumerations ordered by descending shortest abelian-kernel L1 norm, filtered with 100% sound Stage 1 (`pp_lift_screen_phasej.c`, mode 2) and exact Stage 2 stepwise cascade (`certify_w6_phasej_cluster.c`, `sym_mode 1`), with all 11 committed screen files pinned to the shipped Stage 1 (`1dd81bd1…`) and Stage 2 (`59409461…`) C sources. For `H(5,5;5)` (`G125,1`), full enumeration normalizes the lexicographically first independent pair of abelianized image generators to `(1, 0, 0)` and `(0, 1, 0)`, covering all 275 automorphism classes (224 girth >= 6: 120 with `[g_1, g_2] != 1` and 104 with `[g_1, g_2] = 1`); in addition to exact Stage 1/2 screening of all 224 classes, `scripts/verify_h555_zero_commutator_witnesses.py` certifies explicit weight-18 Z and X logical witnesses (zero syndrome, nonzero modulo opposite check row space) for all 104 zero-commutator classes in `data/qldpc/w6_phasej/h555_zero_commutator_witnesses.json`.
- **Exact dual-mode certification (`scripts/certify_w6_phasej.py`).** Every selected code is rebuilt from scratch, verified for check weight `<= 6`, `H_X H_Z^T = 0`, exact `GF(2)` rank `k`, and left-translation automorphisms, proved exhaustively twice (`sym_mode 1` and `sym_mode 0`), validated by unchanged `validate_run_record`, and independently cross-checked 4/4 by T. Keller's pinned `exactB.c` (`W = d - 1` none, `W = d` found, both Z and X sectors).
- **Comparison (`scripts/w6_phasej_compare.py`).** Evaluates every certified triple against a pinned snapshot of `unitaryfoundation/qldpc-challenge` (`board_pin.json`), Phase C's `n <= 800` prior-art snapshot + primary sources, and the committed QECDB snapshot.

## Results

### Certified codes (`w6_phasej_exact_distances.json`)

<!-- generated:certified -->
| code | [[n,k,d]] | d_Z / d_X | group | generator values | k d^2/n | exhausted nodes (sym_mode 1) | exhausted nodes (sym_mode 0) | total nodes (sym_mode 1) | total nodes (sym_mode 0) | exactB runs, agree |
|---|---|---|---|---|---|---|---|---|---|---|
| `pp6_2646_378_21_tkm_d_G189_1` | [[2646,378,21]] | 21 / 21 | H(21,3;3) (G189,1) | 9, 36, 57, 109 | 63 (63.0000) | 518,256,673 | 62,964,279,790 | 1,009,269,124 | 103,566,062,595 | 4, True |
<!-- /generated:certified -->

### Comparison with published codes (`comparison.json`)

<!-- generated:comparison -->
- Board pin (`board_pin.json`): `unitaryfoundation/qldpc-challenge` HEAD `719d99facf6f7115411b48eecb2f3a87ac0b70b3` (`2026-12-02T02:48:50Z`), 4158 files in `codes/`, 1378 CSS and 107 stabilizer entries of check weight <= 6.
- [[2646,378,21]] (`k d^2/n = 63` = 63.0000): board equal/dominating = 0, dominated (confirmed) = 0, direct-sum target d = 17 (new = True), earned-tier k d^2/n vs CSS (`n' <= 2646`) = `above (confirmed)` (prior best `codes/768-98-18.json` = 1323/32); QECDB weight <= 6 equal/confirmed/possible = 0/0/0 (smallest dominator weight across all weights: None).
<!-- /generated:comparison -->

### Exact-oracle screen coverage (`screen_summary.json`)

<!-- generated:screen -->
| order | n | group | mode | dmin | lifts | stage1_surv | stage2_checked | hits (d>=19) | hits (d>=20) | hits (d>=21) | hits (d>=22) | max exact d | max sector d | screen_sec | nodes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 81 | 1134 | C3 x H(3,3;3) (G81,1) | w13zero | 19 | 300 | 0 | 0 | 0 | 0 | 0 | 0 | - | - | 6.74 | 917,568,266 |
| 81 | 1134 | H(9,3;3) (G81,2) | w13zero | 19 | 300 | 133 | 120 | 0 | 0 | 0 | 0 | - | - | 17.18 | 1,234,446,545 |
| 81 | 1134 | C9 :_4 C9 (G81,3) | w13zero | 19 | 300 | 172 | 120 | 0 | 0 | 0 | 0 | - | - | 18.61 | 1,456,234,422 |
| 81 | 1134 | C27 :_10 C3 (G81,4) | w13zero | 19 | 300 | 149 | 120 | 0 | 0 | 0 | 0 | - | - | 17.03 | 1,371,295,731 |
| 108 | 1512 | H(12,3;3) (G108,1) | w13zero | 19 | 300 | 147 | 120 | 0 | 0 | 0 | 0 | - | - | 70.2 | 2,472,794,906 |
| 108 | 1512 | H(6,6;3) (G108,2) | w13zero | 19 | 300 | 150 | 120 | 0 | 0 | 0 | 0 | - | - | 61.23 | 2,359,941,726 |
| 108 | 1512 | C9 :_4 C12 (G108,3) | w13zero | 19 | 300 | 220 | 120 | 0 | 0 | 0 | 0 | - | - | 49.77 | 2,166,335,425 |
| 125 | 1750 | H(5,5;5) (G125,1) | full | 19 | 224 | 131 | 131 | 0 | 0 | 0 | 0 | - | - | 58.82 | 1,937,009,585 |
| 125 | 1750 | C25 :_6 C5 (G125,2) | w13zero | 19 | 300 | 243 | 120 | 0 | 0 | 0 | 0 | - | - | 44.68 | 2,153,373,171 |
| 135 | 1890 | H(15,3;3) (G135,1) | w13zero | 21 | 1,404 | 838 | 60 | 0 | 0 | 0 | 0 | - | - | 103.83 | 7,639,127,057 |
| 189 | 2646 | H(21,3;3) (G189,1) | w13zero | 21 | 400 | 312 | 24 | 2 | 2 | 2 | 0 | 21 | 21 | 266.32 | 7,047,477,872 |
<!-- /generated:screen -->

## Reproduction

<!-- generated:reproduction -->
```bash
uv run python scripts/build_w6_phasej_groups.py
uv run python scripts/verify_phasej_prover_regression.py --threads 3 --out REPLAY/prover_regression.json
uv run python scripts/verify_tkm_d_n2k_lb.py --maxw 21 --out REPLAY/tkm_d_n2k_lb.json
uv run python scripts/select_w6_phasej.py --dmin 21 --max-n 4096 --max-per-group 1 --max-per-triple 1 --max-per-d 1 --strictly-pareto --out REPLAY/selection.json
uv run python scripts/certify_w6_phasej.py build
uv run python scripts/replay_w6_phasej.py run --out REPLAY/runs --threads 3 --modes 1
uv run python scripts/replay_w6_phasej.py compare --replay REPLAY/runs --modes 1
uv run python scripts/certify_w6_phasej.py assemble
uv run python scripts/analyze_w6_phasej_n2k.py
git clone -q https://github.com/TimoKellerMath/quantum-error-correction.git REPLAY/keller && git -C REPLAY/keller checkout -q 2a15e549f6f49b58a0dbcfe34f32d3c05534be18
cc -O3 -march=native -pthread -o REPLAY/exactB REPLAY/keller/two-block-and-amplified-codes/src/exactB.c
uv run python scripts/crosscheck_w6_phasej_exactB.py --exactb REPLAY/exactB --source REPLAY/keller/two-block-and-amplified-codes/src/exactB.c --threads 3 --no-symmetry-max-n 0
git clone -q --filter=blob:none --no-checkout https://github.com/unitaryfoundation/qldpc-challenge.git REPLAY/board && git -C REPLAY/board checkout -q 719d99facf6f7115411b48eecb2f3a87ac0b70b3
uv run python scripts/w6_phasej_compare.py pin-board --board REPLAY/board
uv run python scripts/w6_phasej_compare.py compare
uv run python scripts/w6_phasej_tables.py --check
uv run pytest -q tests/test_w6_phasej.py tests/test_w6_phasei.py
```
<!-- /generated:reproduction -->
