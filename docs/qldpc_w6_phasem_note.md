# Pair-partition lifts of check weight six, Phase M: `d >= 23` 2-step nilpotent frontier

Blocks marked `generated` are produced deterministically by `scripts/w6_phasem_tables.py` from the committed artifacts under `data/qldpc/w6_phasem/`; `tests/test_w6_phasem.py` verifies `screen_summary.json`, every generated block, the verified 2-step nilpotent group library, fail-closed `LD_PRELOAD` fault injection on the C11 prover, `N_2(K)` witness pullbacks, exact distance certification, live `sym_mode 1` replay, independent `exactB` agreement, and frontier/QECDB dominance.

## Summary

<!-- generated:summary -->
- Certified (`w6_phasem_exact_distances.json`): 1 entries: [[5250,750,23]] (C25 :_6 C15). Every entry has check weight <= 6, k = 2|G|, and exact k d^2/n in {529/7} (peak 529/7 = 75.5714, +82.79% above prior weight-<=6 CSS board maximum `codes/768-98-18.json` at 1323/32 = 41.3438). Every entry is certified by fail-closed `scripts/certify_w6_phasel_cluster.c` (`182e79d3de96`, with verified full-matrix G-automorphism equivariance), all run records pass unchanged `validate_run_record` and `verify_css_code_params`, and independent pinned `exactB` agrees in 4 of 4 runs (`all_agree = True`).
- `N_2(K)` witness pullbacks (`n2k_witness_pullback.json`): pulling back all 2 certified Z/X minimum-weight witnesses into the free 2-step nilpotent quotient `N_2(K)` confirms `all_witnesses_finite_group_specific = True` (consistent with Phase L's exact universal lower bound `d_Z(tkm_d, N_2(K)) >= 25` and `d_X(tkm_d, N_2(K)) >= 25`).
- Frontier comparison (`comparison.json`, board pin `f54d4345ed28` at `2026-12-02T22:17:09+01:00`): all 1 certified triples have 0 equal or dominating weight-<=6 entries on the challenge board (under both submission statuses and certificate tiers, including direct sums), achieve `above (confirmed)` earned-tier `k d^2/n` over all weight-<=6 CSS codes on the board, and have 0 equal, confirmed, or possible dominators in QECDB across ALL check weights.
- Exact-oracle screen (`screen_summary.json`): 10 2-step nilpotent finite groups (3,500 girth >= 6 lift classes screened, 106 of 3,375 Stage-1 survivors Stage-2 tested under per-group caps/stop rules) from the verified 16-group Phase M library (`groups.jsonl`, orders 324 to 512), yielding among tested lifts 1 exact `d >= 23` hits and 0 exact `d >= 24` hits (maximum exact distance: `d = 23`, maximum single-sector exact distance: `24`). Screen provenance: 10/10 files match shipped Stage-1 `scripts/pp_lift_screen_phasel.c` (`1e8c875c8b76`) and 10/10 files match shipped fail-closed Stage-2 `scripts/certify_w6_phasel_cluster.c` (`182e79d3de96`).
<!-- /generated:summary -->

## Methods

- **2-step nilpotent group library (`scripts/build_w6_phasem_groups.py`, `data/qldpc/w6_phasem/groups.jsonl`).** Constructs 16 pairwise non-isomorphic verified 2-step nilpotent finite groups across 9 orders (`|G| = 324..512`, `n = 4536..7168 <= 8192` for `tkm_d`), targeting high derived-subgroup order (`|[G, G]| in {2, 3, 4, 5, 6, 7}`) and high abelianization exponent (including prime-exponent `H(7,7;7)`, `C_49 :_8 C_7`, `C_25 :_6 C_15`, `C_16 :_5 C_24`, `C_36 :_7 C_12`, `H(12,6;6)`, `C_25 :_6 C_20`, and `C_16 :_5 C_32`). Every group table passes `qc_lab.finite_groups.verify_group_table`, strict 2-step nilpotency verification (`1 < |[G, G]|`, `[G, G] <= Z(G)`), and pairwise non-isomorphism checks via `qc_lab.small_groups.isomorphic`.
- **Two-stage exact-oracle lift search (`scripts/pp_lift_screen_phasel.c`, `scripts/search_w6_phasem.py`).** Lifts are generated from the exact 2-step nilpotent commutator equations of `tkm_d` (allowing non-central `g_3` and order-2 commutator torsion whenever `2 | |[G, G]|`), filtered for Tanner girth >= 6, and ranked by descending exact shortest abelian-kernel L1 norm (up to L1 <= 9 via meet-in-the-middle) and commutator diversity. Stage 1 applies the pinned 100% sound pre-filter `scripts/pp_lift_screen_phasel.c` (`MAXN = 8192`, mode 2: exact `w = 1..11` + depth-2 probes at `w = 13, 15`). Stage 2 runs the pinned fail-closed C11 prover `scripts/certify_w6_phasel_cluster.c` (`MAXN = 8192`) in a stepwise exact cascade (`w = 18, 20, ... -> dmin - 1 -> dcap`) on Stage-1 survivors subject to per-group Stage-2 caps (`--max-s2`) and optional early-stop rules (`--stop-after-hits`, `--stop-after-d`): all 10 group screens stopped under budget (`complete: false`, including the hit group `G375,1` at 1 of 334 tested), for 106 of 3,375 Stage-1 survivors tested in total; accordingly, the reported 0 exact `d >= 24` hits apply to the tested lifts only.
- **Exact certification & independent cross-checks (`scripts/certify_w6_phasel_cluster.c`, `scripts/certify_w6_phasem.py`, `scripts/crosscheck_w6_phasem_exactB.py`).** Selected codes are certified in `sym_mode 1` (with direct full-matrix `G`-automorphism equivariance verified on `H_X` and `H_Z`), validated by unchanged `validate_run_record` of `scripts/certify_prxq_w6.py` and `qc_lab.oracles.verify_css_code_params`, pulled back into `N_2(K)` via `scripts/analyze_w6_phasem_n2k.py`, and independently cross-checked `4/4` (`w = d - 1` UNSAT and `w = d` SAT on both Z and X) with T. Keller's pinned `exactB.c` (`2a15e549f6f49b58a0dbcfe34f32d3c05534be18`).

## Results

### Certified codes (`w6_phasem_exact_distances.json`)

<!-- generated:certified -->
| code | [[n,k,d]] | d_Z / d_X | group | generator values | k d^2/n | proof modes | exhausted nodes (sym_mode 1) | total nodes (sym_mode 1) | sym_mode 0 total nodes | exactB runs, agree |
|---|---|---|---|---|---|---|---|---|---|---|
| `pp6_5250_750_23_tkm_d_G375_1` | [[5250,750,23]] | 23 / 24 | C25 :_6 C15 (G375,1) | 4, 290, 311, 64 | 529/7 (75.5714) | sym_mode_1 | 6,845,296,517 | 10,924,791,144 | n/a (>30m budget; G-equivariance verified) | 4, True |
<!-- /generated:certified -->

### `N_2(K)` witness pullbacks (`n2k_witness_pullback.json`)

<!-- generated:pullback -->
- `pp6_5250_750_23_tkm_d_G375_1` ([[5250,750,23]], C25 :_6 C15): Z-witness (w=23, 27 checks, 5 cycles: 3 nonzero in Z^4, 3 nonzero in Z(N_2(K)), finite-group-specific=True); X-witness (w=24, 29 checks, 6 cycles: 5 nonzero in Z^4, 5 nonzero in Z(N_2(K)), finite-group-specific=True).
<!-- /generated:pullback -->

### Comparison with published codes (`comparison.json`)

<!-- generated:comparison -->
- Board pin (`board_pin.json`): `unitaryfoundation/qldpc-challenge` HEAD `f54d4345ed28268a3c8a2a0bc3f5c555fa783c76` (`2026-12-02T22:17:09+01:00`), 4208 files in `codes/`, 1381 CSS and 111 stabilizer entries of check weight <= 6.
- [[5250,750,23]] (`k d^2/n = 529/7` = 75.5714): board equal/dominating = 0, dominated (confirmed) = 0, direct-sum target d = 17 (new = True), earned-tier k d^2/n vs CSS (`n' <= 5250`) = `above (confirmed)` (prior best `codes/768-98-18.json` = 1323/32); QECDB weight <= 6 equal/confirmed/possible = 0/0/0; QECDB all weights confirmed dominators = 0 (smallest dominator weight: None).
<!-- /generated:comparison -->

### Exact-oracle screen coverage (`screen_summary.json`)

<!-- generated:screen -->
| order | n | group | mode | dmin | lifts | stage1_surv | stage2_checked | hits (d>=23) | hits (d>=24) | max exact d | max sector d | screen_sec | nodes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 324 | 4536 | C9 :_4 C36 (G324,1) | full | 23 | 350 | 340 | 15 | 0 | 0 | - | - | 38.98 | 2,113,163,971 |
| 324 | 4536 | C27 :_10 C12 (G324,2) | full | 23 | 350 | 340 | 15 | 0 | 0 | - | - | 40.19 | 2,192,911,935 |
| 343 | 4802 | C49 :_8 C7 (G343,2) | full | 23 | 350 | 340 | 5 | 0 | 0 | - | - | 328.52 | 8,410,643,214 |
| 375 | 5250 | C25 :_6 C15 (G375,1) | full | 23 | 350 | 334 | 1 | 1 | 0 | 23 | 24 | 719.71 | 16,899,019,658 |
| 375 | 5250 | C3 x H(5,5;5) (G375,2) | full | 24 | 350 | 330 | 5 | 0 | 0 | - | - | 80.31 | 2,813,277,873 |
| 384 | 5376 | C16 :_5 C24 (G384,1) | full | 23 | 350 | 339 | 15 | 0 | 0 | - | - | 48.02 | 2,114,950,258 |
| 405 | 5670 | C9 :_4 C45 (G405,1) | full | 23 | 350 | 350 | 5 | 0 | 0 | - | - | 44.51 | 2,070,253,951 |
| 432 | 6048 | C36 :_7 C12 (G432,1) | full | 23 | 350 | 323 | 15 | 0 | 0 | - | - | 144.57 | 3,706,851,072 |
| 500 | 7000 | C25 :_6 C20 (G500,1) | full | 23 | 350 | 337 | 15 | 0 | 0 | - | - | 71.81 | 2,025,206,278 |
| 512 | 7168 | C16 :_5 C32 (G512,2) | full | 23 | 350 | 342 | 15 | 0 | 0 | - | - | 76.01 | 2,071,741,290 |
<!-- /generated:screen -->

## Reproduction

<!-- generated:reproduction -->
```bash
uv run python scripts/build_w6_phasem_groups.py
uv run python scripts/select_w6_phasem.py --dmin 23 --max-n 8192 --max-per-group 1 --max-per-triple 1 --max-per-d 1 --strictly-pareto --out REPLAY/selection.json
uv run python scripts/certify_w6_phasem.py build
uv run python scripts/replay_w6_phasem.py run --out REPLAY/runs --threads 3 --modes 1
uv run python scripts/replay_w6_phasem.py compare --replay REPLAY/runs --modes 1
uv run python scripts/certify_w6_phasem.py assemble
uv run python scripts/analyze_w6_phasem_n2k.py
git clone -q https://github.com/TimoKellerMath/quantum-error-correction.git REPLAY/keller && git -C REPLAY/keller checkout -q 2a15e549f6f49b58a0dbcfe34f32d3c05534be18
cc -O3 -march=native -pthread -o REPLAY/exactB REPLAY/keller/two-block-and-amplified-codes/src/exactB.c
uv run python scripts/crosscheck_w6_phasem_exactB.py --exactb REPLAY/exactB --source REPLAY/keller/two-block-and-amplified-codes/src/exactB.c --threads 3 --no-symmetry-max-n 0
git clone -q --filter=blob:none --no-checkout https://github.com/unitaryfoundation/qldpc-challenge.git REPLAY/board && git -C REPLAY/board checkout -q f54d4345ed28268a3c8a2a0bc3f5c555fa783c76
uv run python scripts/w6_phasem_compare.py pin-board --board REPLAY/board
uv run python scripts/w6_phasem_compare.py compare
uv run python scripts/w6_phasem_tables.py --check
uv run pytest -q tests/test_w6_phasem.py
```
<!-- /generated:reproduction -->
