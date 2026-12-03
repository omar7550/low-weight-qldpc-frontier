# Compact `n <= 1000` Weight-6 CSS `d = 18` Census & Certified `[[924, 132, 17]]` Frontier Addition

Blocks marked `generated` are produced deterministically by `scripts/w6_compact_n1000_tables.py` from the committed artifacts under `data/qldpc/w6_compact_n1000/`; `tests/test_w6_compact_n1000.py` verifies `screen_summary.json`, every generated block, group-library provenance, dual-mode exact distance certification, and independent `exactB` agreement. Methods, validation rules (`validate_run_record` of `scripts/certify_prxq_w6.py`), and third-party cross-checks (`exactB`, pinned source) extend `docs/qldpc_w6_phasek_note.md` using unchanged `scripts/certify_w6_phasej_cluster.c`.

## Summary

<!-- generated:summary -->
- Compact `n <= 1000` `d = 18` census (`screen_summary.json`): 32 distinct non-abelian finite groups across 36 screen runs (47,898 `Aut(G)`-orbit visits corresponding to 45,107 distinct sampled `Aut(G)`-orbits after deduplicating 2,791 overlapping orbits across the 4 groups with both broad and deep runs: `G66,1` (247), `G68,1` (1,188), `G70,1` (532), `G70,2` (824); 15,129 exact Stage-2 visits) from the verified 71-group compact library (`groups.jsonl`, orders 60 to 70, `n = 840..980 <= 1000`), yielding 617 exact `d >= 16` visits, 16 exact `d = 17` hit visits representing 15 distinct canonical tuples (`(7, 15, 41, 23)` in `G70,2` appeared in both broad and deep runs), and 0 observed `d >= 18` hits across the screened orbits (maximum exact distance observed at `n <= 1000`: `d = 17`).
- Sharp derived-subgroup exponent barrier: across all 9 screened `|G'| = 2` (`exp(G') = 2`) order-64 groups (10,800 distinct `Aut(G)`-orbits, each group screened once), 127 lifts reached `d = 16` and 0 reached `d >= 17`; every exact `d = 17` code found in these screens at `n <= 1000` came from odd-derived-order groups with `exp(G') >= 3` (`C3 :_-1 C22 = C11 x S3` at `n = 924`, `C5 :_-1 C14` and `C7 :_-1 C10` at `n = 980`).
- Certified board-admissible (`n <= 1000`) frontier addition (`w6_compact_n1000_exact_distances.json`): 1 entry: [[924,132,17]] (C3 :_-1 C22) (check weight <= 6, `k d^2/n = 289/7 = 41.2857`). Proved twice by unchanged `scripts/certify_w6_phasej_cluster.c` (`sym_mode 1` and zero-symmetry `sym_mode 0`), validated by unchanged `validate_run_record` and `qc_lab.oracles.verify_css_code_params`, and independently cross-checked by pinned `exactB.c` in 4 of 4 runs (`all_agree = True`).
- Frontier comparison (`comparison.json`, board pin `f54d4345ed28` at `2026-12-02T22:17:09+01:00`): all 1 certified triples are strictly `n <= 1000` board-admissible with 0 equal or dominating weight-<=6 entries on `unitaryfoundation/qldpc-challenge` (including direct sums) and 0 equal, confirmed, or possible weight-<=6 dominators in QECDB.
<!-- /generated:summary -->

## Methods

- **Expanded compact group library (`scripts/build_w6_compact_n1000_groups.py`).** Explicit verified non-abelian finite groups for orders 60, 63, 64, 66, 68, and 70 (`n = 14|G| = 840..980 <= 1000`): complete non-abelian classifications of orders 60 (11 groups), 63 (2 groups), 66 (3 groups, adding `C3 :_-1 C22 = C11 x S3` with `|G'| = 3`, `|G/G'| = 22`), 68 (3 groups), and 70 (3 groups), plus 49 pairwise non-isomorphic high-exponent / nilpotent / metacyclic / central-product / split-extension groups of order 64 (71 groups total, verified pairwise non-isomorphic within each order via `qc_lab.small_groups.isomorphic`).
- **`Aut(G)`-deduplicated exact-oracle two-stage screen (`scripts/search_w6_compact_n1000.py`).** Samples distinct `Aut(G)`-orbits of surjective girth >= 6 homomorphisms `pi_1(tkm_d) -> G` using the universal `R_0/R_2` centralizer reduction. Stage 1 runs unchanged `scripts/pp_lift_screen_phasej.c` (mode 2: exact `w = 1..11` + depth-2 probes at `w = 13, 15`; zero false negatives). Stage 2 runs unchanged `scripts/certify_w6_phasej_cluster.c` (`sym_mode 1`) in an exact cascade `15 -> 16 -> 17` on every Stage-1 survivor, recording exact `d >= 16`, `d >= 17`, and `d >= 18` counts.
  - **Wave 1 (broad sweep):** 14 top-ranked groups at 1,200 unique `Aut(G)`-orbits each (16,800 lifts). Revealed a sharp `d <= 16` barrier across all 9 screened `|G'| = 2` (`exp(G') = 2`) order-64 groups (127 exact `d = 16` codes, 0 with `d >= 17` out of 10,800 lifts), while `exp(G') >= 3` groups `C3 :_-1 C22` (`n = 924`) and `C7 :_-1 C10` (`n = 980`) immediately broke through to exact `d = 17`.
  - **Wave 2 (`exp(G') >= 3` screening with `--comm3-min 2 --score-mode comm3`):** 18 unscreened high-abelianization `exp(G') >= 3` groups across orders 60, 63, 64, 66, 68 (13,674 unique `Aut(G)`-orbits, including 12 order-64 groups with `exp(G') = 4`).
  - **Wave 3A (deep `--comm3-min 3` strike at `n = 924..980`):** 5,000 unique `Aut(G)`-orbits each on `C3 :_-1 C22` (`n = 924`), `C7 :_-1 C10` (`n = 980`), `C5 :_-1 C14` (`n = 980`), plus an exhaustive sweep of all 2,424 `comm3 >= 3` `Aut(G)`-orbits of `C17 :_-1 C4` (`n = 952`).
- **Dual-mode exact certification & cross-check (`scripts/certify_w6_compact_n1000.py`, `scripts/crosscheck_w6_compact_n1000_exactB.py`).** Because 0 observed `d >= 18` hits appeared across the screened orbits (47,898 `Aut(G)`-orbit visits across 36 runs; 45,107 distinct sampled `Aut(G)`-orbits across 32 groups after deduplicating 2,791 broad/deep overlaps, yielding 16 exact `d = 17` hit visits representing 15 distinct canonical tuples), the best new compact (`n < 980`) `d = 17` frontier code `pp6_924_132_17_tkm_d_G66_1` (`[[924, 132, 17]]` over `C3 :_-1 C22`) was selected, proved twice (`sym_mode 1` and zero-symmetry `sym_mode 0`) by unchanged `scripts/certify_w6_phasej_cluster.c`, validated by unchanged `validate_run_record` and `qc_lab.oracles.verify_css_code_params`, cross-checked 4/4 by pinned T. Keller `exactB.c`, and compared against a live pin of `unitaryfoundation/qldpc-challenge` and QECDB.

## Results

### Certified compact `n <= 1000` code (`w6_compact_n1000_exact_distances.json`)

<!-- generated:certified -->
| code | [[n,k,d]] | d_Z / d_X | group | generator values | k d^2/n | exhausted nodes (sym_mode 1) | exhausted nodes (sym_mode 0) | total nodes (sym_mode 1) | total nodes (sym_mode 0) | exactB runs, agree |
|---|---|---|---|---|---|---|---|---|---|---|
| `pp6_924_132_17_tkm_d_G66_1` | [[924,132,17]] | 17 / 17 | C3 :_-1 C22 (G66,1) | 15, 6, 28, 57 | 289/7 (41.2857) | 13,973,995 | 642,230,668 | 15,780,065 | 644,081,561 | 4, True |
<!-- /generated:certified -->

### Comparison with published codes (`comparison.json`)

<!-- generated:comparison -->
- Board pin (`board_pin.json`): `unitaryfoundation/qldpc-challenge` HEAD `f54d4345ed28268a3c8a2a0bc3f5c555fa783c76` (`2026-12-02T22:17:09+01:00`), 4208 files in `codes/`, 1381 CSS and 111 stabilizer entries of check weight <= 6.
- [[924,132,17]] (`k d^2/n = 289/7` = 41.2857): board equal/dominating = 0, dominated (confirmed) = 20, direct-sum target d = 15 (new = True), earned-tier k d^2/n vs CSS (`n' <= 924`) = `below (confirmed)` (board best `codes/768-98-18.json` = 1323/32); QECDB weight <= 6 equal/confirmed/possible = 0/0/0 (smallest dominator weight across all weights: 8).
<!-- /generated:comparison -->

### Exact-oracle screen census (`screen_summary.json`)

<!-- generated:screen -->
| order | n | group | tag | |G'| | |G/G'| | lifts | stage1_surv | stage2_checked | d>=16 | d>=17 | d>=18 | screen_sec | nodes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 70 | 980 | C5 :_-1 C14 (G70,1) | deep | 5 | 14 | 5,000 | 1,690 | 1,690 | 90 | 5 | 0 | 179.59 | 14,760,191,504 |
| 70 | 980 | C5 :_-1 C14 (G70,1) | wave1 | 5 | 14 | 1,200 | 442 | 442 | 22 | 0 | 0 | 43.64 | 3,694,854,027 |
| 70 | 980 | C7 :_-1 C10 (G70,2) | deep | 7 | 10 | 5,000 | 1,555 | 1,555 | 119 | 6 | 0 | 182.63 | 14,006,734,200 |
| 70 | 980 | C7 :_-1 C10 (G70,2) | wave1 | 7 | 10 | 1,200 | 348 | 348 | 11 | 1 | 0 | 36.69 | 2,907,956,084 |
| 68 | 952 | C17 :_-1 C4 (G68,1) | deep | 17 | 4 | 2,424 | 801 | 801 | 68 | 0 | 0 | 103.13 | 7,857,830,917 |
| 68 | 952 | C17 :_-1 C4 (G68,1) | wave1 | 17 | 4 | 1,200 | 365 | 365 | 27 | 0 | 0 | 47.1 | 3,539,235,969 |
| 68 | 952 | C2 x D34 (G68,3) | wave1 | 17 | 4 | 800 | 0 | 0 | 0 | 0 | 0 | 0.53 | 21,814,805 |
| 66 | 924 | C3 :_-1 C22 (G66,1) | deep | 3 | 22 | 5,000 | 2,031 | 2,031 | 78 | 1 | 0 | 186.6 | 17,026,393,664 |
| 66 | 924 | C3 :_-1 C22 (G66,1) | wave1 | 3 | 22 | 1,200 | 540 | 540 | 21 | 3 | 0 | 59.51 | 4,569,520,945 |
| 66 | 924 | C11 :_-1 C6 (G66,2) | wave1 | 11 | 6 | 800 | 123 | 123 | 1 | 0 | 0 | 10.29 | 1,092,117,533 |
| 64 | 896 | C8 x Q8 (G64,1) | wave1 | 2 | 32 | 1,200 | 492 | 492 | 21 | 0 | 0 | 55.32 | 4,414,007,022 |
| 64 | 896 | C8 x D8 (G64,2) | wave1 | 2 | 32 | 1,200 | 324 | 324 | 7 | 0 | 0 | 32.86 | 2,985,118,605 |
| 64 | 896 | C16 :_9 C4 (G64,3) | wave1 | 2 | 32 | 1,200 | 481 | 481 | 12 | 0 | 0 | 44.93 | 4,071,249,925 |
| 64 | 896 | C16 :_5 C4 (G64,4) | wave1 | 4 | 16 | 800 | 226 | 226 | 0 | 0 | 0 | 21.23 | 1,975,312,948 |
| 64 | 896 | C8 :_5 C8 (G64,8) | wave1 | 2 | 32 | 1,200 | 485 | 485 | 13 | 0 | 0 | 47.68 | 4,272,738,597 |
| 64 | 896 | C8 :_3 C8 (G64,9) | wave1 | 4 | 16 | 800 | 265 | 265 | 8 | 0 | 0 | 26.55 | 2,204,398,538 |
| 64 | 896 | C8 :_7 C8 (G64,10) | wave1 | 4 | 16 | 800 | 232 | 232 | 5 | 0 | 0 | 23.91 | 2,098,681,537 |
| 64 | 896 | C4 :_3 C16 (G64,11) | wave1 | 2 | 32 | 1,200 | 515 | 515 | 15 | 0 | 0 | 49.04 | 4,325,826,602 |
| 64 | 896 | C32 :_17 C2 (G64,12) | wave1 | 2 | 32 | 1,200 | 506 | 506 | 16 | 0 | 0 | 51.88 | 4,317,737,383 |
| 64 | 896 | C2 x (C4 :_-1 C8) (G64,16) | wave1 | 2 | 32 | 1,200 | 305 | 305 | 9 | 0 | 0 | 32.67 | 3,256,268,359 |
| 64 | 896 | C2 x (C8 :_-1 C4) (G64,18) | wave1 | 4 | 16 | 504 | 73 | 73 | 3 | 0 | 0 | 10.72 | 1,074,418,546 |
| 64 | 896 | C2 x (C8 :_3 C4) (G64,20) | wave1 | 4 | 16 | 504 | 107 | 107 | 2 | 0 | 0 | 10.51 | 1,282,935,536 |
| 64 | 896 | C4 x Q16 (G64,21) | wave1 | 4 | 16 | 800 | 268 | 268 | 13 | 0 | 0 | 27.49 | 2,592,496,629 |
| 64 | 896 | C4 x SD16 (G64,22) | wave1 | 4 | 16 | 800 | 138 | 138 | 3 | 0 | 0 | 13.14 | 1,498,215,201 |
| 64 | 896 | C4 x D16 (G64,23) | wave1 | 4 | 16 | 800 | 55 | 55 | 0 | 0 | 0 | 6.79 | 903,519,476 |
| 64 | 896 | C2 x M32 (G64,28) | wave1 | 2 | 32 | 1,200 | 400 | 400 | 16 | 0 | 0 | 39.37 | 3,727,481,323 |
| 64 | 896 | C16 *_C2 Q8 (G64,34) | wave1 | 2 | 32 | 1,200 | 444 | 444 | 18 | 0 | 0 | 46.22 | 3,984,239,711 |
| 64 | 896 | C8 *_C2 Q16 (G64,35) | wave1 | 4 | 16 | 800 | 163 | 163 | 2 | 0 | 0 | 14.31 | 1,737,703,901 |
| 64 | 896 | H(4,4;4) (G64,40) | wave1 | 4 | 16 | 666 | 129 | 129 | 0 | 0 | 0 | 15.68 | 1,478,113,412 |
| 64 | 896 | (C8 x C2) :_3 C4 (G64,45) | wave1 | 4 | 16 | 800 | 222 | 222 | 5 | 0 | 0 | 21.46 | 2,281,328,727 |
| 64 | 896 | (C4 x C4) :_3 C4 (G64,48) | wave1 | 4 | 16 | 800 | 206 | 206 | 0 | 0 | 0 | 15.87 | 1,892,573,973 |
| 63 | 882 | C7 :_2 C9 (G63,1) | wave1 | 7 | 9 | 800 | 238 | 238 | 1 | 0 | 0 | 21.73 | 2,276,089,297 |
| 60 | 840 | C5 x (C3 :_-1 C4) (G60,1) | wave1 | 3 | 20 | 1,200 | 423 | 423 | 9 | 0 | 0 | 45.13 | 4,015,249,489 |
| 60 | 840 | C3 x (C5 :_-1 C4) (G60,2) | wave1 | 5 | 12 | 800 | 262 | 262 | 1 | 0 | 0 | 19.78 | 2,250,732,203 |
| 60 | 840 | C3 x (C5 :_2 C4) (G60,3) | wave1 | 5 | 12 | 800 | 105 | 105 | 0 | 0 | 0 | 8.99 | 1,135,299,837 |
| 60 | 840 | C2 x (C3 :_-1 C10) (G60,4) | wave1 | 3 | 20 | 800 | 170 | 170 | 1 | 0 | 0 | 14.35 | 1,701,767,083 |

Aggregate run-sum visits across 36 runs (32 distinct groups): 47,898 orbit visits (45,107 distinct sampled orbits; 2,791 repeated-group overlaps: `G66,1` (247), `G68,1` (1,188), `G70,1` (532), `G70,2` (824)), 15,129 Stage-2 visits, 617 `d >= 16` visits, 16 `d = 17` hit visits (15 distinct canonical tuples; `(7, 15, 41, 23)` in `G70,2` repeated across broad and deep runs), and 0 observed `d >= 18` hits across the screened orbits.
<!-- /generated:screen -->

## Reproduction

<!-- generated:reproduction -->
```bash
uv run python scripts/build_w6_compact_n1000_groups.py
uv run python scripts/select_w6_compact_n1000.py --dmin 17 --max-n 979 --max-per-group 1 --max-per-triple 1 --max-per-d 1 --out REPLAY/selection.json
uv run python scripts/certify_w6_compact_n1000.py build
uv run python scripts/replay_w6_compact_n1000.py run --out REPLAY/runs --threads 3 --modes 1
uv run python scripts/replay_w6_compact_n1000.py compare --replay REPLAY/runs --modes 1
uv run python scripts/certify_w6_compact_n1000.py assemble
git clone -q https://github.com/TimoKellerMath/quantum-error-correction.git REPLAY/keller && git -C REPLAY/keller checkout -q 2a15e549f6f49b58a0dbcfe34f32d3c05534be18
cc -O3 -march=native -pthread -o REPLAY/exactB REPLAY/keller/two-block-and-amplified-codes/src/exactB.c
uv run python scripts/crosscheck_w6_compact_n1000_exactB.py --exactb REPLAY/exactB --source REPLAY/keller/two-block-and-amplified-codes/src/exactB.c --threads 3 --no-symmetry-max-n 0
git clone -q --filter=blob:none --no-checkout https://github.com/unitaryfoundation/qldpc-challenge.git REPLAY/board && git -C REPLAY/board checkout -q f54d4345ed28268a3c8a2a0bc3f5c555fa783c76
uv run python scripts/w6_compact_n1000_compare.py pin-board --board REPLAY/board
uv run python scripts/w6_compact_n1000_compare.py compare
uv run python scripts/w6_compact_n1000_tables.py --check
uv run pytest -q tests/test_w6_compact_n1000.py tests/test_w6_phasek.py
```
<!-- /generated:reproduction -->
