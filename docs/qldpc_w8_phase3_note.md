# Weight-8 CSS qLDPC Phase 3 (`d = 21..22`, `n = 210..360`): Frontier Records (0 Confirmed Any-Weight Dominators) & Dual-Prover Certificates

## 1. Executive Summary

This note records **6** new weight-8 binary two-block group-algebra (2BGA) CSS codes with
exact certified distance **`d = 21..22` (`d >= 21`)** in the `210 <= n <= 360` (`|G| = 105..180`)
regime, extending Phase 1 (`docs/qldpc_w8_frontier_note.md`, `n <= 200`) and Phase 2
(`docs/qldpc_w8_phase2_note.md`, `n = 202..320`, `d <= 20`). Every code is admissible on
`unitaryfoundation/qldpc-challenge` (`n <= 1000`, `w <= 8`, `d <= 40`), every check has Hamming weight at most 8, and
both `d_Z` and `d_X` of every record are **proved exact** by **two independent exact C provers**
(§3) plus exact GF(2) rank/commutation verification (`qc_lab.oracles.verify_css_code_params`) and
from-scratch raw-matrix witness verification.

- **Weight <= 8 CSS Pareto dominance:** **6/6** records strictly advance the combined
  weight-`<= 8` CSS frontier (0 confirmed, 0 possible, 0 equal-parameter dominators, and beating all
  direct sums) across live `unitaryfoundation/qldpc-challenge` (read from `codes/`), `gideonlsx/bicycle-race` (codes +
  literature), QECDB (`cssOnly=0`, `n <= 400`), Phase 1 typed-in papers (`n <= 200`), and Phase 1 + Phase 2 certified records.
- **Weight <= 8 ANY-type Pareto dominance (CSS + non-CSS stabilizer):** **6/6** records
  have 0 confirmed, 0 possible, and 0 equal-parameter dominators of check weight `<= 8` of any type
  (including direct sums).
- **ANY-weight confirmed dominance:** **6/6** records
  have **0 confirmed dominators of ANY check weight or type** across the full 62,725-entry reference pool (possible higher-weight upper-bound dominators exist at stated distances and are counted per record in §2)
  (`[[360,28,22]]`, `[[252,18,22]]`, `[[336,26,21]]`, `[[240,16,22]]`, `[[224,14,22]]`, `[[210,12,21]]`).
- **Peak encoding figure of merit:** `[[360,28,22]]` over `C_15 x A_4` achieves **`k d^2 / n = 37.644`** with exact certified `d_Z = 22`, `d_X = 22`.
- **Independent exact dual-prover agreement:** `True` across all 24 independent `exactB` verification runs (`W = d - 1` none, `W = d` yes, both sectors).

## 2. Certified Frontier Table

Rows are ordered by decreasing `k d^2 / n`. Dominance counts are `confirmed / possible / equal` (`nom=` lists separate nominal literature rows whose unverified/heuristic distance estimates are below the confirmed/possible threshold; direct-sum exclusions use stated distances).

| Code | Group `G` | Split | Blocks `a`, `b` | `k d^2 / n` | `d_Z / d_X` | `qldpc-challenge` (`w<=8`) | QECDB (`w<=8`) | All sources (`w<=8` any) | All sources (any wt) | Strictly dominates (`w<=8` CSS) |
|---|---|---|---|---|---|---|---|---|---|---|
| `[[360,28,22]]` | `C_15 x A_4 (non-abelian)` | `4+4` | `[0, 1, 14, 52]`, `[0, 27, 95, 132]` | 37.644 | 22 / 22 | 0/0/0 | 0/0/0 | 0/0/0 (nom=1, ds OK=True) | 0/33/0 (nom=2) | 6 conf + 0 poss |
| `[[252,18,22]]` | `C_42 x C_3` | `4+4` | `[0, 1, 3, 79]`, `[0, 10, 21, 91]` | 34.571 | 22 / 22 | 0/0/0 | 0/0/0 | 0/0/0 (nom=3, ds OK=True) | 0/9/0 (nom=5) | 220 conf + 3 poss |
| `[[336,26,21]]` | `C_14 x A_4 (non-abelian)` | `4+4` | `[0, 12, 85, 101]`, `[0, 13, 123, 166]` | 34.125 | 21 / 21 | 0/0/0 | 0/0/0 | 0/0/0 (nom=2, ds OK=True) | 0/31/0 (nom=3) | 30 conf + 1 poss |
| `[[240,16,22]]` | `C_30 x C_4` | `4+4` | `[0, 4, 9, 103]`, `[0, 7, 51, 86]` | 32.267 | 22 / 22 | 0/0/0 | 0/0/0 | 0/0/0 (nom=3, ds OK=True) | 0/5/0 (nom=5) | 245 conf + 2 poss |
| `[[224,14,22]]` | `C_14 x C_8` | `4+4` | `[0, 8, 17, 88]`, `[0, 13, 51, 81]` | 30.250 | 22 / 22 | 0/0/0 | 0/0/0 | 0/0/0 (nom=5, ds OK=True) | 0/2/0 (nom=7) | 234 conf + 1 poss |
| `[[210,12,21]]` | `C_105` | `4+4` | `[0, 1, 3, 76]`, `[0, 4, 43, 93]` | 25.200 | 21 / 21 | 0/0/0 | 0/0/0 | 0/0/0 (nom=6, ds OK=True) | 0/2/0 (nom=8) | 221 conf + 0 poss |

### Generalized Bicycle Form (Cyclic Records)

| Code | `m` | `a(x)` | `b(x)` |
|---|---|---|---|
| `[[210,12,21]]` | 105 | `1 + x + x^3 + x^76` | `1 + x^4 + x^43 + x^93` |

## 3. Dual-Prover Exact Distance Certification

Every certified code in `data/qldpc_w8_phase3/w8_phase3_exact_distances.json` is verified end-to-end by:

1. **Primary Prover (`scripts/certify_w8_phase2_cluster.c`):** Parallel indecomposable-cluster
   branch-and-bound with machine-verified automorphism orbit reduction, sound greedy disjoint-check
   packing lower bound (P2), exact `rem == 1` leaf verification, strict `pthread_create` / `pthread_join`
   error checks (`!= 0` -> immediate non-zero exit), and explicit 100% worker-completion accounting.
   Pinned source SHA-256: `28755c16a4e75561e51b61801fd30256c5117e8b5ef6fafc57c0626e37b6c3ca`.
2. **Independent Third-Party Prover (`exactB.c`):** T. Keller's independent C implementation
   (`https://github.com/TimoKellerMath/quantum-error-correction`, commit `2a15e549f6f49b58a0dbcfe34f32d3c05534be18`, MIT License,
   pinned source SHA-256 `e793e5b34eb60098f9ff72d02f6608e4a7f5975fc8e4f02ada8b5213ad0ae1a1`). Run on both sectors (`Z` and `X`) at
   `W = d - 1` (confirming `found=none`) and `W = d` (confirming `found=yes`).
3. **Independent Python / Oracle Audit (`scripts/certify_qldpc_w8_phase3.py` & `tests/test_qldpc_w8_phase3.py`):**
   Rebuilds every finite group from algebraic definitions (`scripts/qldpc_w8_phase3_groups.py`),
   reconstructs `H_X, H_Z`, verifies `H_X H_Z^T = 0 (mod 2)` and exact `[[n, k]]` via
   `qc_lab.oracles.verify_css_code_params`, verifies every automorphism generator, checks all SHA-256
   input bindings, and re-verifies every reported minimum-weight logical witness from scratch.

| Code ID | `[[n,k,d]]` | Cluster prover runs (`sym_mode`, `d_Z/d_X`, nodes Z/X) | `exactB` cross-check (`Z` & `X`, `W=d-1`/`d`) |
|---|---|---|---|
| `p3_360_28_22` | `[[360,28,22]]` | sym=1: 22/22 (2,403,503,358 / 2,033,157,218) | 4/4 AGREE |
| `p3_252_18_22` | `[[252,18,22]]` | sym=1: 22/22 (18,385,508,495 / 17,582,785,150) | 4/4 AGREE |
| `p3_336_26_21` | `[[336,26,21]]` | sym=1: 21/21 (3,666,069,679 / 1,948,272,581) | 4/4 AGREE |
| `p3_240_16_22` | `[[240,16,22]]` | sym=1: 22/22 (24,215,671,288 / 23,143,789,809) | 4/4 AGREE |
| `p3_224_14_22` | `[[224,14,22]]` | sym=1: 22/22 (39,254,274,957 / 37,233,002,797) | 4/4 AGREE |
| `p3_210_12_21` | `[[210,12,21]]` | sym=1: 21/21 (12,686,583,773 / 14,075,708,144) | 4/4 AGREE |

## 4. Pinned Reference Sources

- `unitaryfoundation/qldpc-challenge`: commit `f54d4345ed28268a3c8a2a0bc3f5c555fa783c76` (4,208 JSON files; 2,972 in-scope `n <= 360`).
- `gideonlsx/bicycle-race`: commit `cee978f8b92256a4783b7e0792f0207a542a1b1e` (`codes.jsonl` SHA-256 `3f7fa063f495ee6a...`, `literature_v8.jsonl` SHA-256 `5deab8966425de18...`).
- QECDB (`cssOnly=0`, `n = 1..400`, SHA-256 digests of decompressed JSON payloads): 37,435 total records across committed snapshots `data/qldpc_w8/qecdb_snapshot_cssonly0_n200.json.gz` (36,772, JSON SHA-256 `0f8eee2c5c9a9de4...`), `data/qldpc_w8_phase2/qecdb_snapshot_cssonly0_n201_350.json.gz` (528, JSON SHA-256 `207c4e19404e5b90...`), and `data/qldpc_w8_phase3/qecdb_snapshot_cssonly0_n351_400.json.gz` (135, JSON SHA-256 `7bb92fc1c4c00088...`).
- Phase 1 (`data/qldpc_w8/w8_exact_distances.json`, SHA-256 `6a20990cc6911af4...`), Phase 2 (`data/qldpc_w8_phase2/w8_phase2_exact_distances.json`, SHA-256 `eaed7b967b2f2bfc...`), and Phase 1 typed-in papers (`n <= 200` scope only; `data/qldpc_w8/frontier_typed_in.json`, SHA-256 `3623abb17a1ec569...`).
