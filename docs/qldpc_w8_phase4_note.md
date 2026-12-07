# Weight-8 CSS qLDPC Phase 4 (`d = 23..24`, `n = 356..434`): Frontier Records (0 Confirmed Any-Weight Dominators) & Dual-Prover Certificates

## 1. Executive Summary

This note records **4** new weight-8 binary two-block group-algebra (2BGA) CSS codes with
exact certified distance **`d = 23..24` (`d >= 23`)** in the `356 <= n <= 434` (`|G| = 178..217`)
regime, extending Phase 1 (`docs/qldpc_w8_frontier_note.md`, `n <= 200`), Phase 2
(`docs/qldpc_w8_phase2_note.md`, `n = 202..320`, `d <= 20`), and Phase 3
(`docs/qldpc_w8_phase3_note.md`, `n = 210..360`, `d = 21..22`). Every code is admissible on
`unitaryfoundation/qldpc-challenge` (`n <= 1000`, `w <= 8`, `d <= 40`), every check has Hamming weight at most 8, and
both `d_Z` and `d_X` of every record are **proved exact** by **two independent exact C provers**
(§3) plus exact GF(2) rank/commutation verification (`qc_lab.oracles.verify_css_code_params`) and
from-scratch raw-matrix witness verification.

- **Weight <= 8 CSS Pareto dominance:** **4/4** records strictly advance the combined
  weight-`<= 8` CSS frontier (0 confirmed, 0 possible, 0 equal-parameter dominators, and beating all
  direct sums) across live `unitaryfoundation/qldpc-challenge` (read from `codes/`), `gideonlsx/bicycle-race` (codes +
  literature), QECDB (`cssOnly=0`, `n <= 1000`), Phase 1 typed-in papers (`n <= 200`), and Phases 1–3 certified records.
- **Weight <= 8 ANY-type Pareto dominance (CSS + non-CSS stabilizer):** **4/4** records
  have 0 confirmed, 0 possible, and 0 equal-parameter dominators of check weight `<= 8` of any type
  (including direct sums).
- **ANY-weight confirmed dominance:** **4/4** records
  have **0 confirmed dominators of ANY check weight or type** across the full 63,591-entry reference pool (possible higher-weight upper-bound dominators exist at stated distances and are counted per record in §2)
  (`[[378,30,24]]`, `[[434,32,24]]`, `[[360,26,24]]`, `[[356,26,23]]`).
- **Live `unitaryfoundation/qldpc-challenge` validator gate (`refute=True`):** **4/4** records pass with `passed: true`, `board_advancing: true`, `dominated_by: []`, `exact_duplicate_of: null`, and `wl_equivalent_of: null`.
- **Peak encoding figure of merit:** `[[378,30,24]]` over `C_63 x C_3` achieves **`k d^2 / n = 45.714`** with exact certified `d_Z = 24`, `d_X = 24`.
- **Independent exact dual-prover agreement:** `True` across all 16 independent `exactB` verification runs (`W = d - 1` none, `W = d` yes, both sectors).

## 2. Certified Frontier Table

Rows are ordered by decreasing `k d^2 / n`. Dominance counts are `confirmed / possible / equal` (`nom=` lists separate nominal literature rows whose unverified/heuristic distance estimates are below the confirmed/possible threshold; direct-sum exclusions use stated distances).

| Code | Group `G` | Split | Blocks `a`, `b` | `k d^2 / n` | `d_Z / d_X` | `qldpc-challenge` (`w<=8`) | Board gate (`pass/adv/wl`) | QECDB (`w<=8`) | All sources (`w<=8` any) | All sources (any wt) | Strictly dominates (`w<=8` CSS) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `[[378,30,24]]` | `C_63 x C_3` | `4+4` | `[0, 3, 10, 22]`, `[0, 21, 76, 101]` | 45.714 | 24 / 24 | 0/0/0 | `True/True/null` | 0/0/0 | 0/0/0 (nom=1, ds OK=True) | 0/28/0 (nom=2) | 78 conf + 1 poss |
| `[[434,32,24]]` | `C_217` | `4+4` | `[0, 1, 14, 94]`, `[0, 31, 99, 134]` | 42.470 | 24 / 24 | 0/0/0 | `True/True/null` | 0/0/0 | 0/0/0 (nom=1, ds OK=True) | 0/64/0 (nom=2) | 42 conf + 1 poss |
| `[[360,26,24]]` | `C_15 x A_4 (non-abelian)` | `4+4` | `[0, 1, 14, 52]`, `[0, 13, 27, 122]` | 41.600 | 24 / 24 | 0/0/0 | `True/True/null` | 0/0/0 | 0/0/0 (nom=2, ds OK=True) | 0/22/0 (nom=3) | 96 conf + 1 poss |
| `[[356,26,23]]` | `C_178` | `4+4` | `[0, 1, 4, 149]`, `[0, 11, 24, 75]` | 38.635 | 23 / 23 | 0/0/0 | `True/True/null` | 0/0/0 | 0/0/0 (nom=2, ds OK=True) | 0/24/0 (nom=3) | 92 conf + 1 poss |

### Generalized Bicycle Form (Cyclic Records)

| Code | `m` | `a(x)` | `b(x)` |
|---|---|---|---|
| `[[434,32,24]]` | 217 | `1 + x + x^14 + x^94` | `1 + x^31 + x^99 + x^134` |
| `[[356,26,23]]` | 178 | `1 + x + x^4 + x^149` | `1 + x^11 + x^24 + x^75` |

## 3. Dual-Prover Exact Distance Certification

Every certified code in `data/qldpc_w8_phase4/w8_phase4_exact_distances.json` is verified end-to-end by:

1. **Primary Prover (`scripts/certify_w8_phase2_cluster.c`):** Parallel indecomposable-cluster
   branch-and-bound with machine-verified automorphism orbit reduction, sound greedy disjoint-check
   packing lower bound (P2), exact `rem == 1` leaf verification, strict `pthread_create` / `pthread_join`
   error checks (`!= 0` -> immediate non-zero exit), and explicit 100% worker-completion accounting
   (verified live against thread-creation failure via an `LD_PRELOAD` `EAGAIN` test in `tests/test_qldpc_w8_phase4.py`).
   Pinned source SHA-256: `28755c16a4e75561e51b61801fd30256c5117e8b5ef6fafc57c0626e37b6c3ca`.
2. **Independent Third-Party Prover (`exactB.c`):** T. Keller's independent C implementation
   (`https://github.com/TimoKellerMath/quantum-error-correction`, commit `2a15e549f6f49b58a0dbcfe34f32d3c05534be18`, MIT License,
   pinned source SHA-256 `e793e5b34eb60098f9ff72d02f6608e4a7f5975fc8e4f02ada8b5213ad0ae1a1`). Run on both sectors (`Z` and `X`) at
   `W = d - 1` (confirming `found=none`) and `W = d` (confirming `found=yes`).
3. **Independent Python / Oracle Audit (`scripts/certify_qldpc_w8_phase4.py` & `tests/test_qldpc_w8_phase4.py`):**
   Rebuilds every finite group from algebraic definitions (`scripts/qldpc_w8_phase4_groups.py`),
   reconstructs `H_X, H_Z`, verifies `H_X H_Z^T = 0 (mod 2)` and exact `[[n, k]]` via
   `qc_lab.oracles.verify_css_code_params`, verifies every automorphism generator, checks all SHA-256
   input bindings, and re-verifies every reported minimum-weight logical witness from scratch.

| Code ID | `[[n,k,d]]` | Cluster prover runs (`sym_mode`, `d_Z/d_X`, nodes Z/X) | `exactB` cross-check (`Z` & `X`, `W=d-1`/`d`) |
|---|---|---|---|
| `p4_378_30_24` | `[[378,30,24]]` | sym=1: 24/24 (26,290,871,620 / 28,389,119,896) | 4/4 AGREE |
| `p4_434_32_24` | `[[434,32,24]]` | sym=1: 24/24 (9,586,872,402 / 9,549,564,136) | 4/4 AGREE |
| `p4_360_26_24` | `[[360,26,24]]` | sym=1: 24/24 (44,832,894,427 / 39,612,539,784) | 4/4 AGREE |
| `p4_356_26_23` | `[[356,26,23]]` | sym=1: 23/23 (9,584,965,742 / 8,713,294,768) | 4/4 AGREE |

## 4. Pinned Reference Sources

- `unitaryfoundation/qldpc-challenge`: commit `abdcb573b80becc6fbd62f69ed2d122a153df678` (4,277 JSON files; 3,470 in-scope `n <= 512`; `verify/validate_candidate.py` SHA-256 `a8ada0d1b646cdfc...`).
- `gideonlsx/bicycle-race`: commit `cee978f8b92256a4783b7e0792f0207a542a1b1e` (`codes.jsonl` SHA-256 `3f7fa063f495ee6a...`, `literature_v8.jsonl` SHA-256 `5deab8966425de18...`).
- QECDB (`cssOnly=0`, `n = 1..1000`, SHA-256 digests of decompressed JSON payloads): 38,280 total records across committed snapshots `data/qldpc_w8/qecdb_snapshot_cssonly0_n200.json.gz` (36,772, JSON SHA-256 `0f8eee2c5c9a9de4...`), `data/qldpc_w8_phase2/qecdb_snapshot_cssonly0_n201_350.json.gz` (528, JSON SHA-256 `207c4e19404e5b90...`), `data/qldpc_w8_phase3/qecdb_snapshot_cssonly0_n351_400.json.gz` (135, JSON SHA-256 `7bb92fc1c4c00088...`), and `data/qldpc_w8_phase4/qecdb_snapshot_cssonly0_n401_1000.json.gz` (845, JSON SHA-256 `10f45eca72530b22...`).
- Phase 1 (`data/qldpc_w8/w8_exact_distances.json`, SHA-256 `6a20990cc6911af4...`), Phase 2 (`data/qldpc_w8_phase2/w8_phase2_exact_distances.json`, SHA-256 `eaed7b967b2f2bfc...`), Phase 3 (`data/qldpc_w8_phase3/w8_phase3_exact_distances.json`, SHA-256 `67481b3e8aa5be68...`), and Phase 1 typed-in papers (`n <= 200` scope only; `data/qldpc_w8/frontier_typed_in.json`, SHA-256 `3623abb17a1ec569...`).
