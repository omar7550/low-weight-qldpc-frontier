# Weight-8 CSS qLDPC Phase 2 (`n = 202..320`): Exact Frontier Records & Dual-Prover Certificates

## 1. Executive Summary

This note records **7** new weight-8 binary two-block group-algebra (2BGA) CSS codes in the
`202 <= n <= 320` (`|G| = 101..160`) regime, extending the Phase 1 (`n <= 200`) weight-8 frontier
(`docs/qldpc_w8_frontier_note.md`). Every check of every code has Hamming weight at most 8, and
both `d_Z` and `d_X` of every record are **proved exact** by **two independent exact C provers**
(§3) plus exact GF(2) rank/commutation verification (`qc_lab.oracles.verify_css_code_params`) and
from-scratch raw-matrix witness verification.

- **Weight <= 8 CSS Pareto dominance:** **7/7** records strictly advance the combined
  weight-`<= 8` CSS frontier (0 confirmed, 0 possible, 0 equal-parameter dominators, and beating all
  direct sums) across live `unitaryfoundation/qldpc-challenge`, `gideonlsx/bicycle-race` (codes +
  literature), QECDB (`cssOnly=0`, `n <= 350`), typed-in papers, and Phase 1 certified records.
- **Weight <= 8 ANY-type Pareto dominance (CSS + non-CSS stabilizer):** **7/7** records
  have 0 confirmed, 0 possible, and 0 equal-parameter dominators of check weight `<= 8` of any type
  (including direct sums).
- **ANY-weight confirmed dominance:** **0/7** records have **0 confirmed
  dominators of ANY check weight or type** across the full 62,617-entry reference pool
  (none).
- **Peak encoding figure of merit:** `[[240,22,20]]` over `C_30 x C_4` achieves **`k d^2 / n = 36.667`** with exact certified `d_Z = 20`, `d_X = 20`.
- **Independent exact dual-prover agreement:** `True` across all 28 independent `exactB` verification runs (`W = d - 1` none, `W = d` yes, both sectors).

## 2. Certified Frontier Table

Rows are ordered by decreasing `k d^2 / n`. Dominance counts are `confirmed / possible / equal` (`nom=` lists separate nominal literature rows whose unverified/heuristic distance estimates are below the confirmed/possible threshold; direct-sum exclusions use stated distances).

| Code | Group `G` | Blocks `a`, `b` | `k d^2 / n` | `d_Z / d_X` | `qldpc-challenge` (`w<=8`) | QECDB (`w<=8`) | All sources (`w<=8` any) | All sources (any wt) | Strictly dominates (`w<=8` CSS) |
|---|---|---|---|---|---|---|---|---|---|
| `[[240,22,20]]` | `C_30 x C_4` | `[0, 4, 9, 29]`, `[0, 17, 53, 94]` | 36.667 | 20 / 20 | 0/0/0 | 0/0/0 | 0/0/0 (nom=3, ds OK=True) | 1/14/0 (nom=5) (min w=10) | 236 conf + 3 poss |
| `[[224,24,18]]` | `C_28 x C_4` | `[0, 4, 9, 44]`, `[0, 6, 75, 95]` | 34.714 | 18 / 18 | 0/0/0 | 0/0/0 | 0/0/0 (nom=2, ds OK=True) | 2/25/0 (nom=3) (min w=10) | 222 conf + 0 poss |
| `[[288,24,20]]` | `C_6 x SL(2, 3) (non-abelian)` | `[0, 1, 24, 30]`, `[0, 27, 53, 78]` | 33.333 | 20 / 20 | 0/0/0 | 0/0/0 | 0/0/0 (nom=3, ds OK=True) | 3/32/0 (nom=4) (min w=10) | 101 conf + 2 poss |
| `[[224,28,16]]` | `C_28 x C_4` | `[0, 1, 4, 32]`, `[0, 13, 33, 54]` | 32.000 | 16 / 16 | 0/0/0 | 0/0/0 | 0/0/0 (nom=1, ds OK=True) | 5/40/0 (nom=2) (min w=9) | 184 conf + 1 poss |
| `[[300,28,18]]` | `C_30 x C_5` | `[0, 1, 5, 96]`, `[0, 11, 45, 126]` | 30.240 | 18 / 18 | 0/0/0 | 0/0/0 | 0/0/0 (nom=1, ds OK=True) | 24/62/0 (nom=2) (min w=9) | 42 conf + 0 poss |
| `[[320,36,16]]` | `C_40 x C_4` | `[0, 4, 20, 66]`, `[0, 5, 100, 147]` | 28.800 | 16 / 16 | 0/0/0 | 0/0/0 | 0/0/0 (nom=1, ds OK=True) | 10/89/2 (nom=2; 1 ub-tie) (min w=9) | 18 conf + 0 poss |
| `[[210,16,19]]` | `C_105` | `[0, 1, 3, 97]`, `[0, 5, 23, 76]` | 27.505 | 19 / 19 | 0/0/0 | 0/0/0 | 0/0/0 (nom=2, ds OK=True) | 5/15/0 (nom=4) (min w=9) | 216 conf + 1 poss |

### Generalized Bicycle Form (Cyclic Records)

| Code | `m` | `a(x)` | `b(x)` |
|---|---|---|---|
| `[[210,16,19]]` | 105 | `1 + x + x^3 + x^97` | `1 + x^5 + x^23 + x^76` |

## 3. Dual-Prover Exact Distance Certification

Every certified code in `data/qldpc_w8_phase2/w8_phase2_exact_distances.json` is verified end-to-end by:

1. **Primary Prover (`scripts/certify_w8_phase2_cluster.c`):** Parallel indecomposable-cluster
   branch-and-bound with machine-verified automorphism orbit reduction, sound greedy disjoint-check
   packing lower bound (P2), exact `rem == 1` leaf verification, strict `pthread_create` / `pthread_join`
   error checks (`!= 0` -> immediate non-zero exit), and explicit 100% worker-completion accounting.
   Pinned source SHA-256: `28755c16a4e75561e51b61801fd30256c5117e8b5ef6fafc57c0626e37b6c3ca`.
2. **Independent Third-Party Prover (`exactB.c`):** T. Keller's independent C implementation
   (`https://github.com/TimoKellerMath/quantum-error-correction`, commit `2a15e549f6f49b58a0dbcfe34f32d3c05534be18`, MIT License,
   pinned source SHA-256 `e793e5b34eb60098f9ff72d02f6608e4a7f5975fc8e4f02ada8b5213ad0ae1a1`). Run on both sectors (`Z` and `X`) at
   `W = d - 1` (confirming `found=none`) and `W = d` (confirming `found=yes`).
3. **Independent Python / Oracle Audit (`scripts/certify_qldpc_w8_phase2.py` & `tests/test_qldpc_w8_phase2.py`):**
   Rebuilds every finite group from algebraic definitions (`scripts/qldpc_w8_phase2_groups.py`),
   reconstructs `H_X, H_Z`, verifies `H_X H_Z^T = 0 (mod 2)` and exact `[[n, k]]` via
   `qc_lab.oracles.verify_css_code_params`, verifies every automorphism generator, checks all SHA-256
   input bindings, and re-verifies every reported minimum-weight logical witness from scratch.

| Code ID | `[[n,k,d]]` | Cluster prover runs (`sym_mode`, `d_Z/d_X`, nodes Z/X) | `exactB` cross-check (`Z` & `X`, `W=d-1`/`d`) |
|---|---|---|---|
| `p2_240_22_20` | `[[240,22,20]]` | sym=1: 20/20 (1,472,120,776 / 1,421,824,522) | 4/4 AGREE |
| `p2_224_24_18` | `[[224,24,18]]` | sym=1: 18/18 (127,830,148 / 125,955,426) | 4/4 AGREE |
| `p2_288_24_20` | `[[288,24,20]]` | sym=1: 20/20 (764,734,962 / 990,553,669) | 4/4 AGREE |
| `p2_224_28_16` | `[[224,28,16]]` | sym=1: 16/16 (7,719,828 / 7,662,294); sym=0: 16/16 (103,308,229 / 114,796,902) | 4/4 AGREE |
| `p2_300_28_18` | `[[300,28,18]]` | sym=1: 18/18 (44,064,377 / 49,544,291) | 4/4 AGREE |
| `p2_320_36_16` | `[[320,36,16]]` | sym=1: 16/16 (1,831,829 / 1,941,649); sym=0: 16/16 (35,963,349 / 36,223,842) | 4/4 AGREE |
| `p2_210_16_19` | `[[210,16,19]]` | sym=1: 19/19 (725,131,425 / 798,186,449) | 4/4 AGREE |

## 4. Pinned Reference Sources

- `unitaryfoundation/qldpc-challenge`: commit `f54d4345ed28268a3c8a2a0bc3f5c555fa783c76` (4,208 JSON files; 2,917 in-scope `n <= 350`).
- `gideonlsx/bicycle-race`: commit `cee978f8b92256a4783b7e0792f0207a542a1b1e` (`codes.jsonl` SHA-256 `3f7fa063f495ee6a...`, `literature_v8.jsonl` SHA-256 `5deab8966425de18...`).
- QECDB (`cssOnly=0`, `n = 1..350`): 37,300 total records across committed snapshots `data/qldpc_w8/qecdb_snapshot_cssonly0_n200.json.gz` (36,772, SHA-256 `0f8eee2c5c9a9de4...`) and `data/qldpc_w8_phase2/qecdb_snapshot_cssonly0_n201_350.json.gz` (528, SHA-256 `207c4e19404e5b90...`).
- Phase 1 certified records (`data/qldpc_w8/w8_exact_distances.json`, SHA-256 `6a20990cc6911af4...`) and typed-in papers (`data/qldpc_w8/frontier_typed_in.json`, SHA-256 `3623abb17a1ec569...`).
