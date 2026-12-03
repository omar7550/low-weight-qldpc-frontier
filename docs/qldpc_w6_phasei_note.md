# Pair-partition lifts of check weight six, Phase I: 2-step nilpotent (Heisenberg-type) lifts breaking the involution-semidirect `d <= 18` ceiling

Blocks marked `generated` are produced deterministically by `scripts/w6_phasei_tables.py` from the committed artifacts under `data/qldpc/w6_phasei/`; `tests/test_w6_phasei.py` verifies `screen_summary.json`, every generated block, the free 2-step nilpotent `N_2(K)` theorem, dual-mode exact certification, and independent `exactB` agreement. Methods, validation rules (`validate_run_record` of `scripts/certify_prxq_w6.py`), and third-party cross-checks (`exactB`, pinned source) extend `docs/qldpc_w6_phaseh_note.md` using unchanged `scripts/certify_w6_phaseh_cluster.c`.

## Summary

<!-- generated:summary -->
- Certified (`w6_phasei_exact_distances.json`): 1 entries: [[1890,270,20]] (H(15,3;3)). Every entry has check weight <= 6, k = 2|G|, and exact k d^2/n in {400/7} (peak 400/7 = 57.1429, surpassing Phase H's 324/7 = 46.2857 and the prior weight-<=6 CSS board maximum `codes/768-98-18.json` at 1323/32 = 41.3438). Each entry was proved twice by unchanged `scripts/certify_w6_phaseh_cluster.c` (sym_mode 1 and sym_mode 0), all run records pass the unchanged `validate_run_record`, and independent `exactB` agrees in 4 of 4 runs (`all_agree = True`).
- Free 2-step nilpotent theorem (`tkm_d_nilpotent_analysis.json`): exact integer Smith Normal Form `U M V = diag(1, 1, 2)` over `N_2(F_4)` proves that `N_2(K) = pi_1(K) / gamma_3(pi_1(K))` for `tkm_d` has exact center `Z(N_2(K)) = [N_2(K), N_2(K)] ~= Z^3 (+) Z/2Z`. All 4 fundamental cycles of Phase G's weight-16 abelian ceiling word are nonzero in `Z(N_2(K))`, and BOTH Phase H weight-18 universal involution-semidirect codewords `c_Z` and `c_X` carry exact unit central holonomies `-w_12` and `+w_12` (`w_12 = [g_1, g_2]`), proving that every 2-step nilpotent lift with `[g_1, g_2] != 1` breaks both universal ceilings simultaneously.
- Frontier comparison (`comparison.json`, board pin `719d99facf6f` at `2026-12-02T02:48:50Z`): all 1 certified triples have 0 equal or dominating weight-<=6 entries on the challenge board (under both submission statuses and certificate tiers, including direct sums), achieve `above (confirmed)` earned-tier `k d^2/n` over all weight-<=6 CSS codes on the board, and have 0 equal, confirmed, or possible dominators in QECDB at check weight <= 6.
- Exact-oracle screen (`screen_summary.json`): 8 strictly 2-step nilpotent groups (1,218 girth >= 6 lift classes screened, 461 exact Stage-2 checks) from the verified 37-group Phase I library (`groups.jsonl`, orders 54 to 144), yielding 24 exact `d >= 18` hits, 3 exact `d >= 19` hits, and 1 exact `d >= 20` hits (maximum exact distance: `d = 20`, maximum single-sector exact distance: `20`).
<!-- /generated:summary -->

## Free 2-step nilpotent structure of `tkm_d` (`N_2(K)`)

Phase H proved that every involution-semidirect lift (`eps = [-1, 1, 1, -1]`) of T. Keller's 6 x 14 weight-6 template `tkm_d` whose abelianization pushforward satisfies `pi_ab_*(P_X) != 0` obeys `d <= 18` because of explicit universal weight-18 codewords `c_Z, c_X in F_2[S]^14`. Exact symbolic verification in `scripts/analyze_tkm_d_nilpotent.py` over the free 2-step nilpotent quotient `N_2(K) = pi_1(K) / gamma_3(pi_1(K))` proves why 2-step nilpotent (Heisenberg-type) lifts systematically escape both Phase G's `d <= 16` abelian ceiling and Phase H's `d <= 18` involution-semidirect ceiling: the three relators of `pi_1(K)` span a sublattice of `Z^6` with unimodular Smith Normal Form diagonal `(1, 1, 2)`, giving `Z(N_2(K)) = [N_2(K), N_2(K)] ~= Z^3 (+) Z/2Z`; all four fundamental cycles of Phase G's weight-16 word are nonzero in `Z(N_2(K))`; and BOTH Phase H weight-18 universal words `c_Z` and `c_X` carry exact unit commutator holonomies `-w_12` and `+w_12` (where `w_12 = [g_1, g_2]`), so every 2-step nilpotent lift with `[g_1, g_2] != 1` breaks both universal ceilings simultaneously. Moreover, unlike order-2 center lifts where `2 w_12 = 0`, odd-order 2-step nilpotent lifts with derived-subgroup exponent `>= 3` (notably `H(15, 3; 3) ~= C_5 x H_3`, the largest odd-order 2-step nilpotent group with `n = 14|G| <= 2048`) avoid order-2 torsion cycles entirely and reach exact `d_Z = d_X = 20`. Inspecting the certified weight-20 Z- and X-witnesses of `pp6_1890_270_20_tkm_d_G135_1` back in `N_2(K)` confirms that both are finite-group-specific (with nonzero fundamental-cycle abelianizations in `Z^4` and nonzero central holonomies in `Z(N_2(K))`); the absence of any universal `N_2(K)` ceiling at `w <= 21` is subsequently proved exhaustively in Phase J (`data/qldpc/w6_phasej/tkm_d_n2k_lb.json`, `d >= 22` on both sectors).

<!-- generated:nilpotent -->
- Relators in `N_2(F_4)` (`pairs = [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]]`): R_0 = `[0, 1, 0, 2, 0, 1]`, R_1 = `[0, -1, 0, -2, 2, 1]`, R_2 = `[1, 0, 0, 0, 1, 0]`.
- Exact Smith Normal Form: `U M V = diag(1, 1, 2)` (`|det U| = 1`, `|det V| = 1`), proving `Z(N_2(K)) ~= Z^3 (+) Z/2Z`.
- Exact commutator equations for 2-step nilpotent homomorphisms: `[g_0, g_1] = [g_1, g_3]^{-1} ; [g_0, g_2] = [g_1, g_2]^{-2} [g_2, g_3]^{-1} ; ([g_1, g_3] [g_2, g_3])^2 = 1`.
- Phase G weight-16 holonomies in `Z(N_2(K)) = (w_03, w_12, w_13, t_2)`: edge `[2, 4]` -> `[0, 4, -3, 0]`, edge `[1, 12]` -> `[0, -2, 2, 0]`, edge `[12, 14]` -> `[0, 1, 0, 1]`, edge `[13, 15]` -> `[0, 3, -3, 0]` (all nonzero = `True`).
- Phase H weight-18 universal words in `Z(N_2(K))`: `c_Z` nonzero chords `[[0, 4, 0, 0], [0, -1, 0, 0]]` (unit `-w_12`), `c_X` nonzero chords `[[0, 1, 0, 0], [0, -4, 0, 0]]` (unit `+w_12`).
<!-- /generated:nilpotent -->

## Methods

- **Group library (`scripts/build_w6_phasei_groups.py`).** Explicit verified presentations for strictly 2-step nilpotent finite groups (generalized Heisenberg groups `H(a, b; d)`, 2-step nilpotent metacyclic groups `C_a :_r C_b`, extraspecial groups, and cyclic/quaternion direct products) spanning orders 54 to 144 (`n = 756` to `n = 2016`), stored in `data/qldpc/w6_phasei/groups.jsonl` with local sequential indices `[order, idx]`, verified strictly 2-step nilpotent (`1 < |[G, G]|`, `[G, G] <= Z(G)`), and verified pairwise non-isomorphic within each order via `qc_lab.small_groups`.
- **Two-stage exact-oracle screen (`scripts/pp_lift_screen_phaseh.c`, `scripts/search_w6_phasei.py`).** Supports both deterministic commutator-constrained sampling (`--mode sample`, prioritizing lifts with largest shortest abelian-kernel L1 norm) and deterministic automorphism-reduced `w_13 = 0` (`g_3 in Z(G)`) enumeration (`--mode w13zero`) for derived-exponent-3 nilpotent groups (`H(15,3;3)`, `C9 :_4 C15`, `H(12,3;3)`, `C9 :_4 C12`), which enforces `[g_1, g_2]^2 != 1` while keeping `w_13 = 0`: in the exponent-3 family the chord `3 w_12 - 3 w_13` vanishes identically, while the surviving `-2 w_12 + 2 w_13` chord (`= -2 w_12 != 0`) breaks that Phase G word. Stage 1 (`pp_lift_screen_phaseh.c`, mode 2) runs exact iterative deepening `w = 1..11` plus depth-2 probes at `w = 13, 15` (100% sound). Stage 2 runs the unchanged exact prover `scripts/certify_w6_phaseh_cluster.c` (`sym_mode 1`) on Stage-1 survivors via an exact cascade (`Z <= 17 -> X <= 17 -> Z <= dmin - 1 -> X <= dmin - 1 -> both <= dcap`), subject to optional per-group early-stop rules (`--stop-after-hits`, `--stop-after-d`): 7 of 8 group screens tested all Stage-1 survivors, while `G135,1` (`H(15,3;3)`) stopped early once 3 hits (including a `d = 20` hit) were found (40 of 273 survivors tested), for 461 of 694 Stage-1 survivors tested in total.
- **Exact dual-mode certification (`scripts/certify_w6_phasei.py`).** Every selected code is rebuilt from scratch, verified for check weight `<= 6`, `H_X H_Z^T = 0`, exact `GF(2)` rank `k`, and left-translation automorphisms, proved twice (`sym_mode 1` and `sym_mode 0`) by unchanged `scripts/certify_w6_phaseh_cluster.c`, validated by unchanged `validate_run_record`, and independently cross-checked by T. Keller's pinned `exactB.c` at both `W = d - 1` (none) and `W = d` (found) on both Z and X sectors.
- **Comparison (`scripts/w6_phasei_compare.py`).** Evaluates every certified triple against a pinned snapshot of `unitaryfoundation/qldpc-challenge` (`board_pin.json`), Phase C's `n <= 800` prior-art snapshot + primary sources, and the committed QECDB snapshot.

## Results

### Certified codes (`w6_phasei_exact_distances.json`)

<!-- generated:certified -->
| code | [[n,k,d]] | d_Z / d_X | group | generator values | k d^2/n | exhausted nodes (sym_mode 1) | exhausted nodes (sym_mode 0) | total nodes (sym_mode 1) | total nodes (sym_mode 0) | exactB runs, agree |
|---|---|---|---|---|---|---|---|---|---|---|
| `pp6_1890_270_20_tkm_d_G135_1` | [[1890,270,20]] | 20 / 20 | H(15,3;3) (G135,1) | 90, 9, 84, 109 | 400/7 (57.1429) | 258,527,258 | 21,993,578,910 | 277,673,093 | 22,012,765,743 | 4, True |
<!-- /generated:certified -->

### Comparison with published codes (`comparison.json`)

<!-- generated:comparison -->
- Board pin (`board_pin.json`): `unitaryfoundation/qldpc-challenge` HEAD `719d99facf6f7115411b48eecb2f3a87ac0b70b3` (`2026-12-02T02:48:50Z`), 4158 files in `codes/`, 1378 CSS and 107 stabilizer entries of check weight <= 6.
- [[1890,270,20]] (`k d^2/n = 400/7` = 57.1429): board equal/dominating = 0, dominated (confirmed) = 0, direct-sum target d = 16 (new = True), earned-tier k d^2/n vs CSS (`n' <= 1890`) = `above (confirmed)` (prior best `codes/768-98-18.json` = 1323/32); QECDB weight <= 6 equal/confirmed/possible = 0/0/0 (smallest dominator weight across all weights: None).
<!-- /generated:comparison -->

### Exact-oracle screen coverage (`screen_summary.json`)

<!-- generated:screen -->
| order | n | group | dmin | lifts | stage1_surv | stage2_checked | hits (d >= dmin) | hits (d >= 19) | hits (d >= 20) | max exact d | max sector d | screen_sec | nodes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 64 | 896 | H(4,4;4) (G64,1) | 18 | 60 | 6 | 6 | 0 | 0 | 0 | - | - | 1.35 | 62,962,614 |
| 81 | 1134 | C3 x H(3,3;3) (G81,1) | 18 | 60 | 0 | 0 | 0 | 0 | 0 | - | - | 2.42 | 168,713,395 |
| 81 | 1134 | H(9,3;3) (G81,2) | 18 | 60 | 38 | 38 | 0 | 0 | 0 | - | - | 10.75 | 301,610,135 |
| 108 | 1512 | H(12,3;3) (G108,1) | 19 | 288 | 138 | 138 | 0 | 0 | 0 | - | - | 114.63 | 1,999,877,783 |
| 125 | 1750 | H(5,5;5) (G125,1) | 18 | 60 | 53 | 53 | 3 | 0 | 0 | 18 | 18 | 105.2 | 1,145,037,980 |
| 125 | 1750 | C25 :_6 C5 (G125,2) | 18 | 120 | 90 | 90 | 10 | 0 | 0 | 18 | 20 | 234.25 | 2,389,458,551 |
| 135 | 1890 | H(15,3;3) (G135,1) | 19 | 450 | 273 | 40 | 3 | 3 | 1 | 20 | 20 | 254.76 | 3,940,747,605 |
| 135 | 1890 | C9 :_4 C15 (G135,2) | 18 | 120 | 96 | 96 | 8 | 0 | 0 | 18 | 20 | 201.48 | 2,146,383,598 |
<!-- /generated:screen -->

## Reproduction

<!-- generated:reproduction -->
```bash
uv run python scripts/build_w6_phasei_groups.py
uv run python scripts/analyze_tkm_d_nilpotent.py
uv run python scripts/select_w6_phasei.py --dmin 20 --max-per-group 1 --max-per-triple 1 --max-per-d 1 --out REPLAY/selection.json
uv run python scripts/certify_w6_phasei.py build
uv run python scripts/replay_w6_phasei.py run --out REPLAY/runs --threads 3 --modes 1
uv run python scripts/replay_w6_phasei.py compare --replay REPLAY/runs --modes 1
uv run python scripts/certify_w6_phasei.py assemble
git clone -q https://github.com/TimoKellerMath/quantum-error-correction.git REPLAY/keller && git -C REPLAY/keller checkout -q 2a15e549f6f49b58a0dbcfe34f32d3c05534be18
cc -O3 -march=native -pthread -o REPLAY/exactB REPLAY/keller/two-block-and-amplified-codes/src/exactB.c
uv run python scripts/crosscheck_w6_phasei_exactB.py --exactb REPLAY/exactB --source REPLAY/keller/two-block-and-amplified-codes/src/exactB.c --threads 3 --no-symmetry-max-n 0
git clone -q --filter=blob:none --no-checkout https://github.com/unitaryfoundation/qldpc-challenge.git REPLAY/board && git -C REPLAY/board checkout -q 719d99facf6f7115411b48eecb2f3a87ac0b70b3
uv run python scripts/w6_phasei_compare.py pin-board --board REPLAY/board
uv run python scripts/w6_phasei_compare.py compare
uv run python scripts/w6_phasei_tables.py --check
uv run pytest -q tests/test_w6_phasei.py tests/test_w6_phaseh.py
```
<!-- /generated:reproduction -->
