# Pair-partition lifts of check weight six, Phase N: `d >= 24` 2-step nilpotent frontier

Blocks marked `generated` are produced deterministically by `scripts/w6_phasen_tables.py` from the committed artifacts under `data/qldpc/w6_phasen/`; `tests/test_w6_phasen.py` verifies `screen_summary.json`, every generated block, the verified 2-step nilpotent group library, fail-closed `LD_PRELOAD` fault injection on the C11 prover, `N_2(K)` witness pullbacks, exact distance certification, live `sym_mode 1` replay, independent `exactB` agreement, and frontier/QECDB dominance.

## Summary

<!-- generated:summary -->
- Certified (`w6_phasen_exact_distances.json`): 1 entries: [[5250,750,24]] (C25 :_6 C15). Every entry has check weight <= 6, k = 2|G|, and exact k d^2/n in {576/7} (peak 576/7 = 82.2857, +99.03% above the pinned `n <= 1000` weight-<=6 CSS board maximum `codes/768-98-18.json` at 1323/32 = 41.3438; note that the challenge board schema caps `n <= 1000`). Every entry is certified by fail-closed `scripts/certify_w6_phasel_cluster.c` (`182e79d3de96`, with verified full-matrix G-automorphism equivariance), all run records pass unchanged `validate_run_record` and `verify_css_code_params`, and independent pinned `exactB` agrees in 4 of 4 runs (`all_agree = True`).
- `N_2(K)` witness pullbacks (`n2k_witness_pullback.json`): pulling back all 2 certified Z/X minimum-weight witnesses into the free 2-step nilpotent quotient `N_2(K)` confirms `all_witnesses_finite_group_specific = True` (consistent with Phase L's exact universal lower bound `d_Z(tkm_d, N_2(K)) >= 25` and `d_X(tkm_d, N_2(K)) >= 25`).
- Frontier comparison (`comparison.json`, board pin `f54d4345ed28` at `2026-12-02T22:17:09+01:00`): both `unitaryfoundation/qldpc-challenge` and the pinned QECDB snapshot cover **`n <= 1000`** only. Against those pinned `n <= 1000` populations, all 1 certified triples have 0 equal or dominating weight-<=6 entries on the challenge board (under both submission statuses and certificate tiers, including direct sums), achieve `above (confirmed)` earned-tier `k d^2/n` over all weight-<=6 CSS codes on the `n <= 1000` board, and have 0 equal, confirmed, or possible dominators in the `n <= 1000` QECDB snapshot (and 0 weight-<=6 dominators in the pinned `gideonlsx/bicycle-race` table). At arbitrary check weight and `n > 1000`, heavier-weight codes such as weight-10 `[[2230, 896, 24]]` (arXiv:2607.14091v4, Table I) dominate `[[5250, 750, 24]]`, whereas no known weight-<=6 code in the pinned board, QECDB, or literature dominates it.
- Exact-oracle screen (`screen_summary.json`, `dcap = 24`): 3 2-step nilpotent finite groups (1,036 girth >= 6 lift classes sampled, 42 exact Stage-2 checks; non-exhaustive Stage-2 sample) from the verified 14-group Phase N library (`groups.jsonl`, orders 343 to 567). Exact resolution was bounded at `w <= 24` (`dcap = 24`), yielding 1 fully resolved `d = 24` hit within `dcap` (`idx = 11`, `[288, 54, 348, 136]`, `[[5250, 750, 24]]`, certified below) plus 2 capped Stage-2 survivors recorded in `exceeds_cap`: `idx = 0` (`[46, 259, 357, 284]` on `C25 :_6 C15`: `d_Z >= 25, d_X >= 25`, i.e., `[[5250, 750, >= 25]]` with `k d^2/n >= 625/7 = 89.29`, deferred to a dedicated higher-distance phase); `idx = 4` (`[178, 107, 281, 142]` on `C25 :_6 C15`: `d_Z = 24, d_X >= 25`, a second `[[5250, 750, 24]]` lift). Thus `[[5250, 750, 24]]` is the certified exact-`d = 24` code from this screen, while `idx = 0` (`d >= 25`) is the stronger capped lead. Screen provenance: 3/3 files match shipped Stage-1 `scripts/pp_lift_screen_phasel.c` (`1e8c875c8b76`) and 3/3 files match shipped fail-closed Stage-2 `scripts/certify_w6_phasel_cluster.c` (`182e79d3de96`).
<!-- /generated:summary -->

## Methods

- **2-step nilpotent group library (`scripts/build_w6_phasen_groups.py`, `data/qldpc/w6_phasen/groups.jsonl`).** Constructs 14 pairwise non-isomorphic verified 2-step nilpotent finite groups across 8 orders (`|G| = 343..567`, `n = 4802..7938 <= 8192` for `tkm_d`, identified by local indices `[order, idx]`), targeting high derived-subgroup order (`|[G, G]| in {3, 5, 7, 8}`) and high-exponent abelianizations (10 odd-order groups plus 4 even-order groups at orders 500 and 512: `H(7,7;7)`, `C_49 :_8 C_7`, `C_25 :_6 C_15`, `C_3 x H(5,5;5)`, `C_27 :_10 C_15`, `C_5 x H(9,3;3)`, `C_9 :_4 C_51`, `C_25 :_6 C_20`, `C_4 x H(5,5;5)`, `C_64 :_9 C_8`, `H(8,8;8)`, `C_9 :_4 C_57`, `C_27 :_10 C_21`, and `C_7 x H(9,3;3)`). Every group table passes `qc_lab.finite_groups.verify_group_table`, strict 2-step nilpotency verification (`1 < |[G, G]|`, `[G, G] <= Z(G)`), and pairwise non-isomorphism checks via `qc_lab.small_groups.isomorphic`.
- **Two-stage exact-oracle lift search (`scripts/pp_lift_screen_phasel.c`, `scripts/search_w6_phasen.py`).** Lifts are generated from the exact 2-step nilpotent commutator equations of `tkm_d` (allowing non-central `g_3` and order-2 commutator torsion whenever `2 | |[G, G]|`), filtered for Tanner girth >= 6, and ranked by descending exact shortest abelian-kernel L1 norm (up to L1 <= 9 via meet-in-the-middle), commutator order/diversity, and generator element orders. Stage 1 applies the pinned 100% sound pre-filter `scripts/pp_lift_screen_phasel.c` (`MAXN = 8192`, mode 2: exact `w = 1..11` + depth-2 probes at `w = 13, 15`). Stage 2 certifies survivors via the pinned fail-closed C11 prover `scripts/certify_w6_phasel_cluster.c` (`MAXN = 8192`) in a stepwise exact cascade (`w = 18, 20, 22, ... -> dmin - 1 -> dcap`), recording fully resolved `w <= dcap` hits in `hits` and any survivor whose `Z` or `X` distance exceeds `dcap` in `exceeds_cap`.
- **Exact certification & independent cross-checks (`scripts/certify_w6_phasel_cluster.c`, `scripts/certify_w6_phasen.py`, `scripts/crosscheck_w6_phasen_exactB.py`).** Selected codes are certified in `sym_mode 1` (with direct full-matrix `G`-automorphism equivariance verified on `H_X` and `H_Z`), validated by unchanged `validate_run_record` of `scripts/certify_prxq_w6.py` and `qc_lab.oracles.verify_css_code_params`, pulled back into `N_2(K)` via `scripts/analyze_w6_phasen_n2k.py`, and independently cross-checked `4/4` (`w = d - 1` UNSAT and `w = d` SAT on both Z and X) with T. Keller's pinned `exactB.c` (`2a15e549f6f49b58a0dbcfe34f32d3c05534be18`).

## Results

### Certified codes (`w6_phasen_exact_distances.json`)

<!-- generated:certified -->
| code | [[n,k,d]] | d_Z / d_X | group (local idx) | generator values | k d^2/n | proof modes | exhausted nodes (sym_mode 1) | total nodes (sym_mode 1) | sym_mode 0 total nodes | exactB runs, agree |
|---|---|---|---|---|---|---|---|---|---|---|
| `pp6_5250_750_24_tkm_d_G375_1` | [[5250,750,24]] | 24 / 24 | C25 :_6 C15 (`[375, 1]`) | 288, 54, 348, 136 | 576/7 (82.2857) | sym_mode_1 | 9,227,062,519 | 14,707,933,465 | n/a (>30m budget; G-equivariance verified) | 4, True |
<!-- /generated:certified -->

### `N_2(K)` witness pullbacks (`n2k_witness_pullback.json`)

<!-- generated:pullback -->
- `pp6_5250_750_24_tkm_d_G375_1` ([[5250,750,24]], C25 :_6 C15): Z-witness (w=24, 29 checks, 6 cycles: 3 nonzero in Z^4, 3 nonzero in Z(N_2(K)), finite-group-specific=True); X-witness (w=24, 28 checks, 5 cycles: 3 nonzero in Z^4, 4 nonzero in Z(N_2(K)), finite-group-specific=True).
<!-- /generated:pullback -->

### Comparison with published codes (`comparison.json`)

<!-- generated:comparison -->
- Board pin (`board_pin.json`, `n <= 1000` cap): `unitaryfoundation/qldpc-challenge` HEAD `f54d4345ed28268a3c8a2a0bc3f5c555fa783c76` (`2026-12-02T22:17:09+01:00`), 4208 files in `codes/`, 1381 CSS and 111 stabilizer entries of check weight <= 6 (all with `n <= 1000`; `n = 5250` exceeds the board schema cap).
- [[5250,750,24]] (`k d^2/n = 576/7` = 82.2857): `n <= 1000` board equal/dominating = 0, dominated (confirmed) = 0, direct-sum target d = 17 (new = True), earned-tier k d^2/n vs `n <= 1000` CSS (`n' <= 5250`) = `above (confirmed)` (prior best `codes/768-98-18.json` = 1323/32); `n <= 1000` QECDB weight <= 6 equal/confirmed/possible = 0/0/0; `n <= 1000` QECDB all weights confirmed dominators = 0 (smallest dominator weight: None).
- Arbitrary-weight `n > 1000` scope note: heavier-weight codes outside the `n <= 1000` board/QECDB snapshots (e.g., weight-10 `[[2230, 896, 24]]` from arXiv:2607.14091v4, Table I) dominate `[[5250, 750, 24]]` at arbitrary check weight; no known check-weight `<= 6` code in the pinned board, QECDB, or `gideonlsx/bicycle-race` dominates it.
<!-- /generated:comparison -->

### Exact-oracle screen coverage (`screen_summary.json`)

<!-- generated:screen -->
| order | n | group (local idx) | sampling | dmin / dcap | lifts | stage1_surv | stage2_checked | resolved hits (<=dcap) | exceeds_cap (>dcap) | max resolved d | max d lb | screen_sec | nodes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 343 | 4802 | H(7,7;7) (`[343, 1]`) | sampled (full) | 24 / 24 | 336 | 307 | 15 | 0 | 0 | - | - | 285.72 | 8,067,383,979 |
| 343 | 4802 | C49 :_8 C7 (`[343, 2]`) | sampled (full) | 24 / 24 | 350 | 345 | 15 | 0 | 0 | - | - | 2066.44 | 51,889,479,099 |
| 375 | 5250 | C25 :_6 C15 (`[375, 1]`) | sampled (full) | 24 / 24 | 350 | 339 | 12 | 1 | 2 | 24 | 25 | 4270.92 | 101,774,274,690 |

Capped Stage-2 survivors (`exceeds_cap` under `dcap = 24`):
- `C25 :_6 C15` (`[375, 1]`), `idx = 0`, `generator_values = [46, 259, 357, 284]`: `d_Z >= 25`, `d_X >= 25` -> `[[5250, 750, >= 25]]` (`k d^2/n >= 625/7 = 89.2857`; deferred to higher-distance phase).
- `C25 :_6 C15` (`[375, 1]`), `idx = 4`, `generator_values = [178, 107, 281, 142]`: `d_Z = 24`, `d_X >= 25` -> second `[[5250, 750, 24]]` lift (`d_Z = 24, d_X >= 25`).
<!-- /generated:screen -->

## Reproduction

<!-- generated:reproduction -->
```bash
uv run python scripts/build_w6_phasen_groups.py
uv run python scripts/select_w6_phasen.py --dmin 24 --max-n 8192 --max-per-group 1 --max-per-triple 1 --max-per-d 1 --strictly-pareto --out REPLAY/selection.json
uv run python scripts/certify_w6_phasen.py build
uv run python scripts/replay_w6_phasen.py run --out REPLAY/runs --threads 3 --modes 1
uv run python scripts/replay_w6_phasen.py compare --replay REPLAY/runs --modes 1
uv run python scripts/certify_w6_phasen.py assemble
uv run python scripts/analyze_w6_phasen_n2k.py
git clone -q https://github.com/TimoKellerMath/quantum-error-correction.git REPLAY/keller && git -C REPLAY/keller checkout -q 2a15e549f6f49b58a0dbcfe34f32d3c05534be18
cc -O3 -march=native -pthread -o REPLAY/exactB REPLAY/keller/two-block-and-amplified-codes/src/exactB.c
uv run python scripts/crosscheck_w6_phasen_exactB.py --exactb REPLAY/exactB --source REPLAY/keller/two-block-and-amplified-codes/src/exactB.c --threads 3 --no-symmetry-max-n 0
git clone -q --filter=blob:none --no-checkout https://github.com/unitaryfoundation/qldpc-challenge.git REPLAY/board && git -C REPLAY/board checkout -q f54d4345ed28268a3c8a2a0bc3f5c555fa783c76
uv run python scripts/w6_phasen_compare.py pin-board --board REPLAY/board
uv run python scripts/w6_phasen_compare.py compare
uv run python scripts/w6_phasen_tables.py --check
uv run pytest -q tests/test_w6_phasen.py
rm -rf REPLAY
```
<!-- /generated:reproduction -->
