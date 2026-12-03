# Pair-partition lifts of check weight six, Phase G: non-abelian frontier extension (orders 58 to 72) and the abelian ceiling of `tkm_d`

Blocks marked `generated` are produced deterministically by `scripts/w6_phaseg_tables.py` from the committed artifacts under `data/qldpc/w6_phaseg/`; `tests/test_w6_phaseg.py` checks both `screen_summary.json` and every generated block. Methods, certification rules (`scripts/certify_w6_cluster.c` unchanged, dual-mode `sym_mode 1` and `sym_mode 0`, `validate_run_record`), and third-party cross-checks (`exactB`, pinned source) follow `docs/qldpc_w6_phased_note.md`, `docs/qldpc_w6_phasee_note.md`, and `docs/qldpc_w6_phasef_note.md`.

## Summary

<!-- generated:summary -->
- Certified (`w6_phaseg_exact_distances.json`): 2 entries: [[980,140,17]] (C5 x D14), [[1008,144,17]] (C9 :_-1 C8). Every entry has check weight <= 6, d_X = d_Z = d, k = 2|G|, and exact k d^2/n = 289/7. Each entry was proved twice by the unchanged `scripts/certify_w6_cluster.c` (sym_mode 1 and sym_mode 0), all run records pass `validate_run_record`, and independent `exactB` agrees in 8 of 8 runs (`all_agree = True`).
- Abelian structural ceiling theorem (`tkm_d_abelian_ceiling.json`): exact symbolic verification over `F_2[Z^4]` proves `d_Z <= 16` (hence `d <= 16`) for every finite abelian group `G` and every abelian lift of `tkm_d` of any order (`19` touched X-checks all of degree 2, augmentation support `[0, 3, 6, 7, 8, 9, 11, 13]` outside `rowspace(H_Z(1))`, `4` commutator holonomies). Non-abelian lifts breaking these commutator holonomies are therefore mathematically required for `d >= 17` on `tkm_d`.
- Frontier comparison (`comparison.json`, board pin `2e4adbc7024a` at `2026-12-02T00:29:21Z`): all 2 certified triples have 0 equal or dominating weight-<=6 entries on the challenge board (under both submission statuses and certificate tiers, including direct sums) and 0 equal, confirmed, or possible dominators in QECDB at check weight <= 6.
- Exact-oracle screen (`screen_summary.json`): 12 exhaustive non-abelian group screens (21,743 lift classes), 3 bounded girth >= 6 non-abelian screens (5,400 lift classes), and 5 girth >= 6 cyclic sample sets (3,000 lift classes) across the verified 70-group Phase G library (`groups.jsonl`, orders 58 to 72), yielding 6 exact `d >= 17` lift classes. Source provenance: 14 of 20 screen records (including both certified-code screens) match shipped `scripts/pp_lift_screen_fast.c` (`39037a0517bc`); the remaining 6 historical zero-hit screens record pre-final screen source revision(s) `dac5ec88fabb` (6 files).
<!-- /generated:summary -->

## Abelian structural ceiling of `tkm_d`

Empirical screening through order 57 (Phases C–F) and cyclic sampling at orders 60, 64, 67, 68, and 72 (600 lifts each) found no abelian lift of `tkm_d` with distance above 16, whereas non-abelian metacyclic lifts broke through to distance 17. Symbolic verification in `scripts/verify_tkm_d_abelian_ceiling.py` proves this is an exact structural obstruction: over the free abelianization `F_2[Z^4]` of `pi_1(K)`, there is an explicit weight-16 vector in `ker(H_X(Z^4))` whose base-template augmentation lies outside `rowspace(H_Z(1))`. Under any abelian homomorphism `pi_1(K) -> G`, its pushforward remains a nontrivial Z-logical of weight at most 16. Non-abelian lifts escape this ceiling only when at least one of the four commutator cycle holonomies evaluates to a non-identity element of `G`.

<!-- generated:ceiling -->
- Template: `tkm_d` (weight 6, 6 x 14, `b_1 = 4`).
- Explicit codeword in `F_2[Z^4]^14`: weight 16, touching 19 X-checks (every touched X-check has degree 2; universal `F_2[Z^4]` syndrome = 0).
- Base-template augmentation: support `[0, 3, 6, 7, 8, 9, 11, 13]` (weight 8), verified in `ker(H_X(1))` and outside `rowspace(H_Z(1))`.
- Commutator holonomies: 4 fundamental cycles of the 16-vertex, 19-edge incidence graph, each with abelianization `[0, 0, 0, 0]` (lengths 10, 8, 12, 18).
<!-- /generated:ceiling -->

## Methods

- **Group library (`scripts/build_w6_phaseg_groups.py`).** Explicit verified presentations for orders 58 to 72 (complete isomorphism-type coverage for orders 58–63 and 65–71, plus curated metacyclic, dicyclic, and small-commutator groups at orders 64 and 72), stored in `data/qldpc/w6_phaseg/groups.jsonl` with local sequential indices `[order, idx]` (distinct from GAP SmallGroup numbering) and verified pairwise non-isomorphic within each order via `qc_lab.small_groups`.
- **Sound high-distance screen (`scripts/pp_lift_screen_fast.c`, `scripts/search_w6_phaseg.py`).** Extends the exact cluster branch-and-bound of `scripts/pp_lift_screen.c` with incremental available-qubit counts and depth-2/3 multi-branch probes below the target threshold `dmin`. A lift is discarded only when an explicit nontrivial logical operator of weight `< dmin` is exhibited; every survivor is proved `d >= dmin` exhaustively and assigned its exact `d = min(d_Z, d_X)`. Fourteen of the 20 committed screen records (including all 5 cyclic samples and both hit-producing screens `screen_70_2_tkm_d.json` and `screen_72_1_tkm_d.json`) record the shipped `scripts/pp_lift_screen_fast.c` digest `39037a0517bc…`; six earlier zero-hit exhaustive screens (`screen_60_2`, `screen_60_6`, `screen_63_1`, `screen_63_2`, `screen_64_13`, `screen_68_2`) retain their historical pre-final screen source digest `dac5ec88fabb…`, tracked explicitly in `screen_summary.json` (and independent of the dual-mode exact distance certificates).
- **Certification and cross-check (`scripts/certify_w6_phaseg.py`, `scripts/crosscheck_w6_phaseg_exactB.py`).** Every selected candidate is rebuilt from scratch, verified for check weight `<= 6`, `H_X H_Z^T = 0`, exact `GF(2)` rank `k`, and left-translation automorphisms, proved twice with the unchanged `scripts/certify_w6_cluster.c` (`sym_mode 1` and `sym_mode 0`), validated by `validate_run_record`, and cross-checked with T. Keller's pinned `exactB.c` at both `W = d - 1` (no logical) and `W = d` (logical found) on both Z and X sectors.
- **Comparison (`scripts/w6_phaseg_compare.py`).** Evaluates every certified triple against a fresh pin of `unitaryfoundation/qldpc-challenge` (`board_pin.json`, covering all `n` under both submission statuses and board certificate tiers, including direct sums), Phase C's `n <= 800` prior-art snapshot + pinned primary sources, and the committed QECDB snapshot.

## Results

### Certified codes (`w6_phaseg_exact_distances.json`)

<!-- generated:certified -->
| code | [[n,k,d]] | template | group | generator values | k d^2/n | exhausted nodes (sym_mode 1) | exhausted nodes (sym_mode 0) | total nodes (sym_mode 1) | total nodes (sym_mode 0) | exactB runs, agree |
|---|---|---|---|---|---|---|---|---|---|---|
| `pp6_980_140_17_tkm_d_G70_2` | [[980,140,17]] | tkm_d | C5 x D14 (G70,2) | 1, 21, 4, 43 | 289/7 | 2,253,361,293 | 93,350,653,521 | 2,942,785,285 | 94,039,143,457 | 4, True |
| `pp6_1008_144_17_tkm_d_G72_1` | [[1008,144,17]] | tkm_d | C9 :_-1 C8 (G72,1) | 9, 1, 25, 63 | 289/7 | 2,252,255,939 | 97,747,159,389 | 3,004,296,477 | 98,499,109,179 | 4, True |
<!-- /generated:certified -->

### Comparison with published codes (`comparison.json`)

<!-- generated:comparison -->
- Fresh board pin (`board_pin.json`): `unitaryfoundation/qldpc-challenge` HEAD `2e4adbc7024ae4f509cb4abd66334cbd9539ee09` (`2026-12-02T00:29:21Z`), 4155 files in `codes/`, 1378 CSS and 107 stabilizer entries of check weight <= 6.
- [[980,140,17]] (`k d^2/n = 289/7` = 41.2857): board equal/dominating = 0, dominated (confirmed) = 4, direct-sum target d = 15 (new = True), earned-tier k d^2/n vs CSS (`n' <= 980`) = `below (confirmed)` (best `codes/768-98-18.json` = 1323/32); QECDB weight <= 6 equal/confirmed/possible = 0/0/0 (smallest dominator weight across all weights: 8).
- [[1008,144,17]] (`k d^2/n = 289/7` = 41.2857): board equal/dominating = 0, dominated (confirmed) = 0, direct-sum target d = 15 (new = True), earned-tier k d^2/n vs CSS (`n' <= 1008`) = `below (confirmed)` (best `codes/768-98-18.json` = 1323/32); QECDB weight <= 6 equal/confirmed/possible = 0/0/0 (smallest dominator weight across all weights: 7).
<!-- /generated:comparison -->

### Exact-oracle screen coverage (`screen_summary.json`)

<!-- generated:screen -->
| order | n | group | abelian | exhaustive | lifts | dmin | hits (d >= 17) | max hit d | screen_sec | nodes |
|---|---|---|---|---|---|---|---|---|---|---|
| 60 | 840 | C15 :_2 C4 (G60,1) | False | True | 3,872 | 17 | 0 | - | 230.95 | 10,586,665,836 |
| 60 | 840 | C15 :_4 C4 (G60,2) | False | True | 546 | 17 | 0 | - | 34.45 | 1,569,450,302 |
| 60 | 840 | A5 (G60,6) | False | True | 301 | 17 | 0 | - | 1.03 | 30,796,299 |
| 60 | 840 | C3 x (C5 :_2 C4) (G60,4) | False | False | 1,800 | 17 | 0 | - | 205.26 | 13,441,394,284 |
| 60 | 840 | C60 (G60,13) | True | False | 600 | 17 | 0 | - | 97.39 | 2,219,863,098 |
| 63 | 882 | C7 : C9 (G63,1) | False | True | 1,944 | 17 | 0 | - | 317.37 | 14,636,248,648 |
| 63 | 882 | C3 x (C7 : C3) (G63,2) | False | True | 936 | 17 | 0 | - | 26.07 | 1,173,746,348 |
| 64 | 896 | C16 :_-1 C4 (G64,1) | False | True | 2,560 | 17 | 0 | - | 144.45 | 6,516,690,808 |
| 64 | 896 | Q64 (G64,6) | False | True | 2,128 | 17 | 0 | - | 145.16 | 6,487,509,822 |
| 64 | 896 | C2 x (C8 :_-1 C4) (G64,13) | False | True | 696 | 17 | 0 | - | 202.45 | 4,610,741,130 |
| 64 | 896 | C2 x Q32 (G64,16) | False | True | 960 | 17 | 0 | - | 61.01 | 2,751,802,547 |
| 64 | 896 | C64 (G64,17) | True | False | 600 | 17 | 0 | - | 107.33 | 2,418,722,231 |
| 67 | 938 | C67 (G67,1) | True | False | 600 | 17 | 0 | - | 125.84 | 2,849,661,916 |
| 68 | 952 | C17 :_-1 C4 (G68,1) | False | True | 2,960 | 17 | 0 | - | 199.86 | 9,023,469,620 |
| 68 | 952 | C17 :_4 C4 (G68,2) | False | True | 304 | 17 | 0 | - | 10.89 | 465,840,384 |
| 68 | 952 | C68 (G68,5) | True | False | 600 | 17 | 0 | - | 123.69 | 2,788,150,503 |
| 70 | 980 | C5 x D14 (G70,2) | False | False | 1,800 | 17 | 2 | 17 | 376.37 | 22,347,095,453 |
| 72 | 1008 | C2 x (C9 :_-1 C4) (G72,8) | False | True | 4,536 | 17 | 0 | - | 303.01 | 13,628,604,239 |
| 72 | 1008 | C9 :_-1 C8 (G72,1) | False | False | 1,800 | 17 | 4 | 17 | 811.14 | 53,138,883,416 |
| 72 | 1008 | C72 (G72,13) | True | False | 600 | 17 | 0 | - | 121.7 | 2,739,694,452 |
<!-- /generated:screen -->

## Reproduction

<!-- generated:reproduction -->
```bash
uv run python scripts/build_w6_phaseg_groups.py
uv run python scripts/verify_tkm_d_abelian_ceiling.py
uv run python scripts/select_w6_phaseg.py --out REPLAY/selection.json
uv run python scripts/certify_w6_phaseg.py build
uv run python scripts/replay_w6_phaseg.py run --out REPLAY/runs --threads 3 --modes 1
uv run python scripts/replay_w6_phaseg.py compare --replay REPLAY/runs --modes 1
uv run python scripts/certify_w6_phaseg.py assemble
git clone -q https://github.com/TimoKellerMath/quantum-error-correction.git REPLAY/keller && git -C REPLAY/keller checkout -q 2a15e549f6f49b58a0dbcfe34f32d3c05534be18
cc -O3 -march=native -pthread -o REPLAY/exactB REPLAY/keller/two-block-and-amplified-codes/src/exactB.c
uv run python scripts/crosscheck_w6_phaseg_exactB.py --exactb REPLAY/exactB --source REPLAY/keller/two-block-and-amplified-codes/src/exactB.c --threads 3 --no-symmetry-max-n 0
git clone -q --filter=blob:none --no-checkout https://github.com/unitaryfoundation/qldpc-challenge.git REPLAY/board && git -C REPLAY/board checkout -q 2e4adbc7024ae4f509cb4abd66334cbd9539ee09
uv run python scripts/w6_phaseg_compare.py pin-board --board REPLAY/board
uv run python scripts/w6_phaseg_compare.py compare
uv run python scripts/w6_phaseg_tables.py --check
uv run pytest -q tests/test_w6_phaseg.py
```
<!-- /generated:reproduction -->
