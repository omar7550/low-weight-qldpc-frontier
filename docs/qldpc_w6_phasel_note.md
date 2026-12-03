# Pair-partition lifts of check weight six, Phase L: `d >= 22` 2-step nilpotent frontier and exact infinite-group `N_2(K)` `w = 23..24` determination

Blocks marked `generated` are produced deterministically by `scripts/w6_phasel_tables.py` from the committed artifacts under `data/qldpc/w6_phasel/`; `tests/test_w6_phasel.py` verifies `screen_summary.json`, every generated block, the `N_2(K)` `w = 23..24` exact determination and Phase K `w = 1..22` unsplit bit-for-bit regression, `N_2(K)` witness pullbacks, prover regression, exact distance certification, live `sym_mode 1` replay, and independent `exactB` agreement.

## Summary

<!-- generated:summary -->
- Certified (`w6_phasel_exact_distances.json`): 1 entries: [[3024,432,22]] (C9 :_4 C24). Every entry has check weight <= 6, k = 2|G|, and exact k d^2/n in {484/7} (peak 484/7 = 69.1429, +67.24% above prior weight-<=6 CSS board maximum `codes/768-98-18.json` at 1323/32 = 41.3438). Every entry is certified by `scripts/certify_w6_phasel_cluster.c` (with verified full-matrix G-automorphism equivariance and zero-symmetry sym_mode 0 where within budget), all run records pass unchanged `validate_run_record`, and independent pinned `exactB` agrees in 4 of 4 runs (`all_agree = True`).
- Exact infinite-group `N_2(K)` `w = 23..24` determination (`tkm_d_n2k_w23.json`, C11 prover `scripts/verify_tkm_d_n2k_phasel.c`): exact bit-for-bit regression on `w = 1..22` in unsplit mode against Phase K (`phasek_w1_22_regression_exact = True`, 14/14 roots on every level, 2,140,919,272 Z nodes and 1,751,521,681 X nodes); depth-split `w = 1..24` (14/14 roots on every level) proves `d_Z(tkm_d, N_2(K)) >= 25` and `d_X(tkm_d, N_2(K)) >= 25` (w=23: Z 3,689,042,380 nodes, X 2,892,923,458 nodes, found=0; w=24: Z 10,037,083,572 nodes, X 7,999,168,897 nodes, found=0), ruling out ANY universal 2-step nilpotent ceiling at `w <= 24` (`k d^2 / n >= 625/7 = 89.2857` unobstructed); pulling back all 2 certified Z/X minimum-weight witnesses into `N_2(K)` confirms `all_witnesses_finite_group_specific = True`.
- Frontier comparison (`comparison.json`, board pin `f54d4345ed28` at `2026-12-02T22:17:09+01:00`): all 1 certified triples have 0 equal or dominating weight-<=6 entries on the challenge board (under both submission statuses and certificate tiers, including direct sums), achieve `above (confirmed)` earned-tier `k d^2/n` over all weight-<=6 CSS codes on the board, and have 0 equal, confirmed, or possible dominators in QECDB across ALL check weights.
- Prover regression (`prover_regression.json`): `scripts/certify_w6_phasel_cluster.c` (`MAXN = 8192`, fail-closed `pthread_create`/`pthread_join` and per-worker completion checks) passed 3/3 reference benchmarks (`all_agree = True`), including bit-for-bit UNSAT level node-count identity on Phase K `[[1008, 144, 18]]` and Phase J `[[2646, 378, 21]]`.
- Exact-oracle screen (`screen_summary.json`): 17 2-step nilpotent finite groups (5,500 girth >= 6 lift classes screened, 1,035 of 4,657 Stage-1 survivors Stage-2 tested under per-group caps/stop rules) from the verified 42-group Phase L library (`groups.jsonl`, orders 162 to 405), yielding among tested lifts 5 exact `d >= 21` hits, 5 exact `d >= 22` hits, 0 exact `d >= 23` hits, and 0 exact `d >= 24` hits (maximum exact distance: `d = 22`, maximum single-sector exact distance: `22`). Screen provenance: 17/17 files match shipped Stage-1 `scripts/pp_lift_screen_phasel.c` (`1e8c875c8b76`); exploratory Stage-2 screen JSONs record pre-hardening `scripts/certify_w6_phasel_cluster.c` revision(s) `c7f67bbe19ca` (17 files), while all certified runs, prover regressions, and replays use shipped fail-closed `182e79d3de96`.
<!-- /generated:summary -->

## Exact infinite-group `N_2(K)` `w = 23..24` determination

To determine whether the free 2-step nilpotent quotient `N_2(K) = pi_1(K) / gamma_3(pi_1(K))` of T. Keller's `6 x 14` weight-6 template `tkm_d` admits a universal logical cluster at `w = 23` or `w = 24`, Phase L extends the standalone multi-threaded C11 infinite covering-graph branch-and-bound prover (`scripts/verify_tkm_d_n2k_phasel.c`) with exact depth-splitting (`split_depth = 4`), sparse hash-table resets, strict fail-closed `pthread_create`/`pthread_join` return-code checks, explicit `14/14` per-root and per-split-task completion tracking, checked signed 16-bit conversions, and explicit trail/propagation queue bounds. Verification via `scripts/verify_tkm_d_n2k_phasel.py` first re-derives the `TX` and `TZ` edge tables directly from `data/qldpc/w6_phaseb/templates.json`, confirms bit-for-bit exact regression in unsplit mode (`split_depth = 0`) against Phase K across every weight `w = 1..22` on both sectors (`2,140,919,272` Z nodes and `1,751,521,681` X nodes, `14/14` roots on every level), and then resolves `w = 1..24` exhaustively (`14/14` roots on every level) on both Z and X sectors.

<!-- generated:n2k_w23 -->
| sector | w = 1..22 unsplit regression exact | w = 22 nodes (split) | w = 23 nodes (split) | w = 23 found | w = 24 nodes (split) | w = 24 found | proven universal lb |
|---|---|---|---|---|---|---|---|
| Z | True | 1,345,860,052 | 3,689,042,380 | 0 | 10,037,083,572 | 0 | >= 25 |
| X | True | 1,053,673,988 | 2,892,923,458 | 0 | 7,999,168,897 | 0 | >= 25 |
<!-- /generated:n2k_w23 -->

### `N_2(K)` witness pullbacks (`n2k_witness_pullback.json`)

<!-- generated:pullback -->
- `pp6_3024_432_22_tkm_d_G216_4` ([[3024,432,22]], C9 :_4 C24): Z-witness (w=22, 27 checks, 6 cycles: 3 nonzero in Z^4, 3 nonzero in Z(N_2(K)), finite-group-specific=True); X-witness (w=22, 26 checks, 5 cycles: 2 nonzero in Z^4, 4 nonzero in Z(N_2(K)), finite-group-specific=True).
<!-- /generated:pullback -->

## Methods

- **2-step nilpotent group library (`scripts/build_w6_phasel_groups.py`, `data/qldpc/w6_phasel/groups.jsonl`).** Constructs 42 pairwise non-isomorphic verified 2-step nilpotent finite groups across 13 orders (`|G| = 162..405`, `n = 2268..5670` for `tkm_d`), covering generalized Heisenberg groups `H(a,b;d)`, 2-step nilpotent metacyclic groups `C_a :_r C_b`, direct products `C_m x H_p`, and the rank-3 quotient `N_2(3,3)/<z_3>` with derived subgroup `C_3 x C_3`. Every group table passes `qc_lab.finite_groups.verify_group_table`, strict 2-step nilpotency verification (`1 < |[G,G]|`, `[G,G] <= Z(G)`), and pairwise non-isomorphism checks via `qc_lab.small_groups.isomorphic`.
- **Two-stage exact-oracle lift search (`scripts/pp_lift_screen_phasel.c`, `scripts/search_w6_phasel.py`).** Lifts are generated from the exact 2-step nilpotent commutator equations of `tkm_d`, filtered for Tanner girth >= 6, and ranked by descending exact shortest abelian-kernel L1 norm (up to L1 <= 7 via meet-in-the-middle). Stage 1 applies the 100% sound pre-filter `scripts/pp_lift_screen_phasel.c` (`MAXN = 8192`, mode 2: exact `w = 1..11` + depth-2 probes at `w = 13, 15`, discarding only lifts with verified low-weight nontrivial logicals). Stage 2 runs `scripts/certify_w6_phasel_cluster.c` (`MAXN = 8192`) in a stepwise exact cascade (`w = 17 -> ... -> dmin - 1 -> dcap`) on Stage-1 survivors subject to per-group Stage-2 caps (`--max-s2`) and optional early-stop rules (`--stop-after-hits`, `--stop-after-d`): 16 of 17 group screens stopped under budget (`complete: false`, including `G216,4` at 20 of 387 tested), for 1,035 of 4,657 Stage-1 survivors tested in total; accordingly, the reported 0 exact `d >= 23` hits apply to the tested lifts only.
- **Exact certification & independent cross-checks (`scripts/certify_w6_phasel_cluster.c`, `scripts/certify_w6_phasel.py`, `scripts/crosscheck_w6_phasel_exactB.py`).** `scripts/certify_w6_phasel_cluster.c` scales the CSR cache-compact parallel branch-and-bound prover to `MAXN = 8192` (`MAXSTAB = 131072`) with fail-closed `pthread_create`/`pthread_join` return-code checks, explicit per-worker and per-task completion checks, and checked queue/trail bounds, and passes bit-for-bit UNSAT regression against Phase K `[[1008, 144, 18]]` and Phase J `[[2646, 378, 21]]` (`prover_regression.json`). Selected codes are certified in `sym_mode 1` (with direct full-matrix `G`-automorphism equivariance verified on `H_X` and `H_Z` plus `sym_mode 0` zero-symmetry certification whenever within the 30-minute budget), validated by unchanged `validate_run_record` of `scripts/certify_prxq_w6.py` and `qc_lab.oracles.verify_css_code_params`, and independently cross-checked `4/4` (`w = d - 1` UNSAT and `w = d` SAT on both Z and X) with T. Keller's pinned `exactB.c` (`2a15e549f6f49b58a0dbcfe34f32d3c05534be18`).

## Results

### Certified codes (`w6_phasel_exact_distances.json`)

<!-- generated:certified -->
| code | [[n,k,d]] | d_Z / d_X | group | generator values | k d^2/n | proof modes | exhausted nodes (sym_mode 1) | total nodes (sym_mode 1) | sym_mode 0 total nodes | exactB runs, agree |
|---|---|---|---|---|---|---|---|---|---|---|
| `pp6_3024_432_22_tkm_d_G216_4` | [[3024,432,22]] | 22 / 22 | C9 :_4 C24 (G216,4) | 90, 198, 82, 33 | 484/7 (69.1429) | sym_mode_1 | 1,353,951,383 | 2,176,585,865 | n/a (>30m budget; G-equivariance verified) | 4, True |
<!-- /generated:certified -->

### Comparison with published codes (`comparison.json`)

<!-- generated:comparison -->
- Board pin (`board_pin.json`): `unitaryfoundation/qldpc-challenge` HEAD `f54d4345ed28268a3c8a2a0bc3f5c555fa783c76` (`2026-12-02T22:17:09+01:00`), 4208 files in `codes/`, 1381 CSS and 111 stabilizer entries of check weight <= 6.
- [[3024,432,22]] (`k d^2/n = 484/7` = 69.1429): board equal/dominating = 0, dominated (confirmed) = 0, direct-sum target d = 17 (new = True), earned-tier k d^2/n vs CSS (`n' <= 3024`) = `above (confirmed)` (prior best `codes/768-98-18.json` = 1323/32); QECDB weight <= 6 equal/confirmed/possible = 0/0/0; QECDB all weights confirmed dominators = 0 (smallest dominator weight: None).
<!-- /generated:comparison -->

### Exact-oracle screen coverage (`screen_summary.json`)

<!-- generated:screen -->
| order | n | group | mode | dmin | lifts | stage1_surv | stage2_checked | hits (d>=21) | hits (d>=22) | hits (d>=23) | max exact d | max sector d | screen_sec | nodes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 162 | 2268 | H(18,3;3) (G162,1) | full | 21 | 200 | 145 | 60 | 0 | 0 | 0 | - | - | 12.9 | 1,464,111,169 |
| 162 | 2268 | C6 x H(3,3;3) (G162,2) | full | 21 | 200 | 0 | 0 | 0 | 0 | 0 | - | - | 1.57 | 742,165,565 |
| 162 | 2268 | C2 x (C9 :_4 C9) (G162,3) | full | 21 | 200 | 181 | 60 | 0 | 0 | 0 | - | - | 18.24 | 1,922,821,092 |
| 192 | 2688 | H(12,4;4) (G192,1) | w13zero | 22 | 300 | 282 | 60 | 0 | 0 | 0 | - | - | 35.16 | 3,508,714,286 |
| 192 | 2688 | C16 :_5 C12 (G192,2) | w13zero | 22 | 300 | 292 | 60 | 0 | 0 | 0 | - | - | 113.55 | 9,146,093,289 |
| 216 | 3024 | H(24,3;3) (G216,1) | full | 22 | 400 | 358 | 100 | 0 | 0 | 0 | - | - | 19.75 | 2,552,483,562 |
| 216 | 3024 | H(12,6;3) (G216,2) | full | 22 | 400 | 302 | 100 | 0 | 0 | 0 | - | - | 70.0 | 5,891,217,168 |
| 216 | 3024 | C9 :_4 C24 (G216,4) | full | 22 | 400 | 387 | 20 | 3 | 3 | 0 | 22 | 22 | 257.59 | 21,271,348,620 |
| 243 | 3402 | C9 x H(3,3;3) (G243,1) | full | 22 | 400 | 261 | 100 | 0 | 0 | 0 | - | - | 46.96 | 3,733,208,050 |
| 243 | 3402 | H(27,3;3) (G243,2) | full | 22 | 400 | 340 | 100 | 2 | 2 | 0 | 22 | 22 | 192.37 | 14,080,820,151 |
| 243 | 3402 | H(9,9;3) (G243,3) | full | 22 | 400 | 384 | 100 | 0 | 0 | 0 | - | - | 62.35 | 4,764,348,738 |
| 243 | 3402 | C27 :_10 C9 (G243,5) | full | 22 | 400 | 371 | 100 | 0 | 0 | 0 | - | - | 67.14 | 5,112,151,796 |
| 270 | 3780 | H(30,3;3) (G270,1) | w13zero | 23 | 300 | 246 | 35 | 0 | 0 | 0 | - | - | 317.11 | 23,674,881,050 |
| 270 | 3780 | C9 :_4 C30 (G270,2) | w13zero | 23 | 300 | 288 | 35 | 0 | 0 | 0 | - | - | 488.92 | 36,277,280,624 |
| 297 | 4158 | H(33,3;3) (G297,1) | w13zero | 23 | 300 | 257 | 35 | 0 | 0 | 0 | - | - | 398.12 | 30,130,403,829 |
| 297 | 4158 | C9 :_4 C33 (G297,2) | w13zero | 23 | 300 | 292 | 35 | 0 | 0 | 0 | - | - | 510.36 | 35,020,392,798 |
| 351 | 4914 | H(39,3;3) (G351,1) | w13zero | 23 | 300 | 271 | 35 | 0 | 0 | 0 | - | - | 1084.9 | 63,392,463,417 |
<!-- /generated:screen -->

## Reproduction

<!-- generated:reproduction -->
```bash
uv run python scripts/build_w6_phasel_groups.py
uv run python scripts/verify_phasel_prover_regression.py --threads 3 --out REPLAY/prover_regression.json
uv run python scripts/verify_tkm_d_n2k_phasel.py --minw 1 --maxw 24 --reg-maxw 22 --threads 3 --out REPLAY/tkm_d_n2k_w23.json
uv run python scripts/select_w6_phasel.py --dmin 21 --max-n 8192 --max-per-group 1 --max-per-triple 1 --max-per-d 1 --strictly-pareto --out REPLAY/selection.json
uv run python scripts/certify_w6_phasel.py build
uv run python scripts/replay_w6_phasel.py run --out REPLAY/runs --threads 3 --modes 1
uv run python scripts/replay_w6_phasel.py compare --replay REPLAY/runs --modes 1
uv run python scripts/certify_w6_phasel.py assemble
uv run python scripts/analyze_w6_phasel_n2k.py
git clone -q https://github.com/TimoKellerMath/quantum-error-correction.git REPLAY/keller && git -C REPLAY/keller checkout -q 2a15e549f6f49b58a0dbcfe34f32d3c05534be18
cc -O3 -march=native -pthread -o REPLAY/exactB REPLAY/keller/two-block-and-amplified-codes/src/exactB.c
uv run python scripts/crosscheck_w6_phasel_exactB.py --exactb REPLAY/exactB --source REPLAY/keller/two-block-and-amplified-codes/src/exactB.c --threads 3 --no-symmetry-max-n 0
git clone -q --filter=blob:none --no-checkout https://github.com/unitaryfoundation/qldpc-challenge.git REPLAY/board && git -C REPLAY/board checkout -q f54d4345ed28268a3c8a2a0bc3f5c555fa783c76
uv run python scripts/w6_phasel_compare.py pin-board --board REPLAY/board
uv run python scripts/w6_phasel_compare.py compare
uv run python scripts/w6_phasel_tables.py --check
uv run pytest -q tests/test_w6_phasel.py
```
<!-- /generated:reproduction -->
