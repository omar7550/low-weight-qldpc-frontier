# Pair-partition lifts of check weight six, Phase O: `d >= 26` 2-step nilpotent frontier

Blocks marked `generated` are produced deterministically by `scripts/w6_phaseo_tables.py` from the committed artifacts under `data/qldpc/w6_phaseo/`; `tests/test_w6_phaseo.py` verifies `screen_summary.json`, every generated block, the verified 2-step nilpotent group library, fail-closed `LD_PRELOAD` fault injection on the C11 prover, `N_2(K)` witness pullbacks, exact distance certification, live `sym_mode 1` prefix replay, independent `exactB` agreement, and frontier/QECDB dominance.

## Summary

<!-- generated:summary -->
- Certified (`w6_phaseo_exact_distances.json`): 1 entries: [[5250,750,26]] (C25 :_6 C15). Every entry has check weight <= 6, k = 2|G|, and exact k d^2/n in {676/7} (peak 676/7 = 96.5714, +133.58% above the pinned `n <= 1000` weight-<=6 CSS board maximum `codes/768-98-18.json` at 1323/32 = 41.3438; note that the challenge board schema caps `n <= 1000`). Every entry is certified by fail-closed `scripts/certify_w6_phasel_cluster.c` (`182e79d3de96`, with verified full-matrix G-automorphism equivariance), all run records pass unchanged `validate_run_record` and `verify_css_code_params`, and independent pinned `exactB` agrees in 4 of 4 runs (`all_agree = True`).
- `N_2(K)` witness pullbacks & universal-ceiling corollary (`n2k_witness_pullback.json`): pulling back all 2 certified Z/X minimum-weight witnesses into the free 2-step nilpotent quotient `N_2(K)` confirms `all_witnesses_finite_group_specific = True`. Moreover, because every certified finite quotient `G` factors through `N_2(K) = pi_1(K) / gamma_3(pi_1(K))`, proving `d_Z >= 26` and `d_X >= 26` in `G` establishes `sup_{G 2-step nilp.} d_Z(tkm_d, G) >= 26` and `sup_{G 2-step nilp.} d_X(tkm_d, G) >= 26` (ruling out any universal 2-step nilpotent distance ceiling at `w <= 25`).
- Frontier comparison (`comparison.json`, board pin `f54d4345ed28` at `2026-12-02T22:17:09+01:00`): both `unitaryfoundation/qldpc-challenge` and the pinned QECDB snapshot cover **`n <= 1000`** only. Against those pinned `n <= 1000` populations, all 1 certified triples have 0 equal or dominating weight-<=6 entries on the challenge board (under both submission statuses and certificate tiers, including direct sums), achieve `above (confirmed)` earned-tier `k d^2/n` over all weight-<=6 CSS codes on the `n <= 1000` board, and have 0 equal, confirmed, or possible dominators in the `n <= 1000` QECDB snapshot (and 0 weight-<=6 dominators in the pinned `gideonlsx/bicycle-race` table). At arbitrary check weight and `n > 1000`, the pinned `n <= 1000` snapshots do not rule out heavier-weight codes of larger length, whereas no known check-weight `<= 6` code in the pinned board, QECDB, or literature dominates `[[5250, 750, 26]]`.
- Exact-oracle screen (`screen_summary.json`): 1 2-step nilpotent finite group (350 girth >= 6 lift classes sampled, 339 Stage-1 survivors, 1 of 339 Stage-1 survivors tested in Stage 2 — targeted non-exhaustive exact resolution of Phase N's `idx = 0` capped lead `[46, 259, 357, 284]`) from the verified 14-group Phase O library (`groups.jsonl`, orders 343 to 567), yielding 1 exact `d >= 25` hit, 1 exact `d >= 26` hit, and 0 exact `d >= 27` hits (maximum exact distance: `d = 26`, maximum single-sector exact distance: `26`). Screen provenance: 1/1 files match shipped Stage-1 `scripts/pp_lift_screen_phasel.c` (`1e8c875c8b76`) and 1/1 files match shipped fail-closed Stage-2 `scripts/certify_w6_phasel_cluster.c` (`182e79d3de96`).
<!-- /generated:summary -->

## Methods

- **2-step nilpotent group library (`scripts/build_w6_phaseo_groups.py`, `data/qldpc/w6_phaseo/groups.jsonl`).** Reuses the 14 pairwise non-isomorphic verified 2-step nilpotent finite groups across 8 orders (`|G| = 343..567`, `n = 4802..7938 <= 8192` for `tkm_d`, identified by local indices `[order, idx]`), targeting `C_25 :_6 C_15` (`[375, 1]`, `n = 5250`, `k = 750`, derived subgroup order 5, abelianization `C_5 x C_15`). Every group table passes `qc_lab.finite_groups.verify_group_table`, strict 2-step nilpotency verification (`1 < |[G, G]|`, `[G, G] <= Z(G)`), and pairwise non-isomorphism checks via `qc_lab.small_groups.isomorphic`.
- **Two-stage exact-oracle lift search (`scripts/pp_lift_screen_phasel.c`, `scripts/search_w6_phaseo.py`).** Lifts are generated from the exact 2-step nilpotent commutator equations of `tkm_d`, filtered for Tanner girth >= 6, and ranked by descending exact shortest abelian-kernel L1 norm, commutator order/diversity, and generator element orders. Stage 1 applies the pinned 100% sound pre-filter `scripts/pp_lift_screen_phasel.c` (`MAXN = 8192`, mode 2) to all 350 sampled lifts (339 Stage-1 survivors). Stage 2 performs a targeted non-exhaustive exact check of 1 of 339 Stage-1 survivors—specifically Phase N's capped `d >= 25` lead `idx = 0` (`[46, 259, 357, 284]`)—via the pinned fail-closed C11 prover `scripts/certify_w6_phasel_cluster.c` (`MAXN = 8192`) in a stepwise exact cascade resolving exact `(d_Z, d_X) = (26, 26)`.
- **Exact certification & independent cross-checks (`scripts/certify_w6_phasel_cluster.c`, `scripts/certify_w6_phaseo.py`, `scripts/crosscheck_w6_phaseo_exactB.py`).** Selected codes are certified in `sym_mode 1` (with direct full-matrix `G`-automorphism equivariance verified on `H_X` and `H_Z`), validated by unchanged `validate_run_record` of `scripts/certify_prxq_w6.py` and `qc_lab.oracles.verify_css_code_params`, pulled back into `N_2(K)` via `scripts/analyze_w6_phaseo_n2k.py`, and independently cross-checked `4/4` (`w = d - 1` UNSAT and `w = d` SAT on both Z and X) with T. Keller's pinned `exactB.c` (`2a15e549f6f49b58a0dbcfe34f32d3c05534be18`).

## Algebraic Corollary on `N_2(K)`

Let `K` be the 2-complex of T. Keller's weight-6 pair-partition template `tkm_d` and `N_2(K) = pi_1(K) / gamma_3(pi_1(K))` its free 2-step nilpotent quotient. Every finite 2-step nilpotent lift of `tkm_d` by a group `G` factors through a surjective homomorphism `phi: N_2(K) -> G`. Consequently, any universal 2-step nilpotent logical cluster whose pushforward remains nontrivial in the certified `G = C_25 :_6 C_15` quotient must have weight at least `d_Z(G)` (resp. `d_X(G)`), establishing `sup_{G 2-step nilp.} d_Z(tkm_d, G) >= d_Z(G)` and `sup_{G 2-step nilp.} d_X(tkm_d, G) >= d_X(G)` and ruling out any universal 2-step nilpotent distance ceiling below `min(d_Z(G), d_X(G))`. (Proving directly that the infinite covering complex over `N_2(K)` itself contains no compactly supported logical cluster of weight `w` whose pushforward vanishes or becomes a finite-quotient boundary in `G` is a separate infinite-cover check, established in Phase L through `w <= 24`.)

## Results

### Certified codes (`w6_phaseo_exact_distances.json`)

<!-- generated:certified -->
| code | [[n,k,d]] | d_Z / d_X | group (local idx) | generator values | k d^2/n | proof modes | exhausted nodes (sym_mode 1) | total nodes (sym_mode 1) | sym_mode 0 total nodes | exactB runs, agree |
|---|---|---|---|---|---|---|---|---|---|---|
| `pp6_5250_750_26_tkm_d_G375_1` | [[5250,750,26]] | 26 / 26 | C25 :_6 C15 (`[375, 1]`) | 46, 259, 357, 284 | 676/7 (96.5714) | sym_mode_1 | 72,361,251,738 | 150,377,282,997 | n/a (>30m budget; G-equivariance verified) | 4, True |
<!-- /generated:certified -->

### `N_2(K)` witness pullbacks (`n2k_witness_pullback.json`)

<!-- generated:pullback -->
- `pp6_5250_750_26_tkm_d_G375_1` ([[5250,750,26]], C25 :_6 C15): Z-witness (w=26, 32 checks, 7 cycles: 3 nonzero in Z^4, 3 nonzero in Z(N_2(K)), finite-group-specific=True); X-witness (w=26, 32 checks, 7 cycles: 6 nonzero in Z^4, 6 nonzero in Z(N_2(K)), finite-group-specific=True).
<!-- /generated:pullback -->

### Comparison with published codes (`comparison.json`)

<!-- generated:comparison -->
- Board pin (`board_pin.json`, `n <= 1000` cap): `unitaryfoundation/qldpc-challenge` HEAD `f54d4345ed28268a3c8a2a0bc3f5c555fa783c76` (`2026-12-02T22:17:09+01:00`), 4208 files in `codes/`, 1381 CSS and 111 stabilizer entries of check weight <= 6 (all with `n <= 1000`; `n = 5250` exceeds the board schema cap).
- [[5250,750,26]] (`k d^2/n = 676/7` = 96.5714): `n <= 1000` board equal/dominating = 0, dominated (confirmed) = 0, direct-sum target d = 17 (new = True), earned-tier k d^2/n vs `n <= 1000` CSS (`n' <= 5250`) = `above (confirmed)` (prior best `codes/768-98-18.json` = 1323/32); `n <= 1000` QECDB weight <= 6 equal/confirmed/possible = 0/0/0; `n <= 1000` QECDB all weights confirmed dominators = 0 (smallest dominator weight: None).
- Arbitrary-weight `n > 1000` scope note: the pinned board and QECDB snapshots cover `n <= 1000` only and do not rule out heavier-weight (`w > 6`) codes at `n > 1000`; no known check-weight `<= 6` code in the pinned board, QECDB, or `gideonlsx/bicycle-race` dominates `[[5250, 750, 26]]`.
<!-- /generated:comparison -->

### Exact-oracle screen coverage (`screen_summary.json`)

<!-- generated:screen -->
| order | n | group (local idx) | sampling | dmin | lifts | stage1_surv | stage2_checked | hits (d>=25) | hits (d>=26) | max exact d | max sector d | screen_sec | nodes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 375 | 5250 | C25 :_6 C15 (`[375, 1]`) | sampled (full, 1/339 Stage-2) | 26 | 350 | 339 | 1 | 1 | 1 | 26 | 26 | 6434.76 | 152,262,974,082 |
<!-- /generated:screen -->

## Reproduction

<!-- generated:reproduction -->
```bash
uv run python scripts/build_w6_phaseo_groups.py
uv run python scripts/select_w6_phaseo.py --dmin 25 --max-n 8192 --max-per-group 1 --max-per-triple 1 --max-per-d 1 --out REPLAY/selection.json
uv run python scripts/certify_w6_phaseo.py build
uv run python scripts/replay_w6_phaseo.py run --out REPLAY/runs --threads 3 --modes 1 --maxw 19
uv run python scripts/replay_w6_phaseo.py compare --replay REPLAY/runs --modes 1 --maxw 19
uv run python scripts/replay_w6_phaseo.py run --out REPLAY/runs_full --threads 3 --modes 1
uv run python scripts/replay_w6_phaseo.py compare --replay REPLAY/runs_full --modes 1
uv run python scripts/certify_w6_phaseo.py assemble
uv run python scripts/analyze_w6_phaseo_n2k.py
git clone -q https://github.com/TimoKellerMath/quantum-error-correction.git REPLAY/keller && git -C REPLAY/keller checkout -q 2a15e549f6f49b58a0dbcfe34f32d3c05534be18
cc -O3 -march=native -pthread -o REPLAY/exactB REPLAY/keller/two-block-and-amplified-codes/src/exactB.c
uv run python scripts/crosscheck_w6_phaseo_exactB.py --exactb REPLAY/exactB --source REPLAY/keller/two-block-and-amplified-codes/src/exactB.c --threads 3 --no-symmetry-max-n 0
git clone -q --filter=blob:none --no-checkout https://github.com/unitaryfoundation/qldpc-challenge.git REPLAY/board && git -C REPLAY/board checkout -q f54d4345ed28268a3c8a2a0bc3f5c555fa783c76
uv run python scripts/w6_phaseo_compare.py pin-board --board REPLAY/board
uv run python scripts/w6_phaseo_compare.py compare
uv run python scripts/w6_phaseo_tables.py --check
uv run pytest -q tests/test_w6_phaseo.py
rm -rf REPLAY
```
<!-- /generated:reproduction -->
