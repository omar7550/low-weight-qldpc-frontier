# Exact-Certified Low-Weight CSS qLDPC Codes (Check Weight ≤ 6 and ≤ 8)

![Exact-Certified Low-Weight CSS qLDPC Frontier](figures/qldpc_frontier_hero.png)

Self-contained matrices, exact distance certificates, structural ceiling and infinite-group `N_2(K)` lower-bound verifiers, and standalone C11 + Python verifiers for **135 newly exact-certified low-weight CSS quantum LDPC frontier codes** across **112 distinct new `[[n, k, d]]` parameter triples** (plus 1 `main_only` superseded weight-6 lift `[[992, 128, 17]]` and 8 exact-certified published baselines/leaderboard reproductions, **144 exact-certified codes total**):

1. **Check Weight ≤ 6 CSS Frontier (`n = 126..5250`, `d = 8..26`, 87 new frontier codes across 64 distinct triples + 1 `main_only` + 4 baselines):**
   - **Phases B–F (orders `9..57`, complete census):** Complete census of group lifts across **all 282 finite groups of order 9 to 57** (every GAP SmallGroups isomorphism type, 1,128 `(template, group)` records: 2,957,745 lifts across all 184 groups of orders 9 to 47 in Phases B–C, 1,871,219 lift classes across all 65 groups of orders 48 to 52 in Phase D, 1,000,016 lift classes across all 18 groups of orders 53 to 55 in Phase E, and 986,255 lift classes across all 15 groups of orders 56 to 57 completed in Phase F — screen results, not certificates) of the four published `6 × 14` pair-partition templates (`tkm_a`–`tkm_d`). Yields **63 new exact-certified weight-6 CSS codes** spanning **40 new distinct `[[n, k, d]]` triples**, led at orders 9–57 by **`[[784, 112, 17]]`** over non-abelian `C_7 : C_8` (`k d² / n = 289/7 ≈ 41.29`, the unique screened `d ≥ 17` lift class through order 57), **`[[644, 92, 16]]`** (`36.57`), **`[[700, 100, 16]]`** (dominating `700-100-15`), **`[[742, 106, 16]]`** (dominating `742-106-15`), **`[[546, 78, 15]]`** (`32.14`), **`[[448, 64, 14]]`** (`28.00`), **`[[350, 50, 13]]`** (`24.14`), **`[[252, 36, 12]]`** (`20.57`), and **`[[168, 24, 10]]`** (`14.29`), plus independent exact distance confirmations of `[[196, 28, 10]]`, `[[700, 100, 15]]`, `[[938, 134, 16]]`, and T. Keller's `[[518, 74, 14]]`.
   - **Phases G–I (orders `58..135`, metacyclic & 2-step nilpotent frontier + exact structural ceiling theorems):** Yields **6 exact-certified weight-6 CSS codes** across **6 new distinct triples**:
     - **Phase G:** **`[[980, 140, 17]]`** (`C_5 × D_14`) and **`[[1008, 144, 17]]`** (`C_9 :_-1 C_8`), both `k d² / n = 289/7 ≈ 41.29`, accompanied by an exact symbolic proof over `F_2[Z^4]` that **every abelian lift of `tkm_d` of any order satisfies `d_Z ≤ 16`** (`d ≤ 16`).
     - **Phase H:** **`[[1120, 160, 18]]`** (`C_10 :_-1 C_8`), **`[[1232, 176, 18]]`** (`C_11 :_-1 C_8`), and **`[[1344, 192, 18]]`** (`C_12 :_-1 C_8`), all `k d² / n = 324/7 ≈ 46.29`, accompanied by an exact symbolic proof over `S = Z^4 :_eps Z^4` (`eps = [-1, 1, 1, -1]`) of the conditional weight-18 involution-semidirect ceiling (`d_X ≤ 18` whenever `pi_ab_*(P_X) ≠ 0` in `F_2[G^ab]`).
     - **Phase I:** **`[[1890, 270, 20]]`** over 2-step nilpotent `H(15, 3; 3)` (`k d² / n = 400/7 ≈ 57.14`), accompanied by an exact symbolic proof over the free 2-step nilpotent quotient `N_2(K)` that `Z(N_2(K)) = [N_2(K), N_2(K)] ≅ Z^3 ⊕ Z/2Z` and that any 2-step nilpotent lift with `[g_1, g_2] ≠ 1` simultaneously breaks both Phase H weight-18 universal ceiling words.
   - **Compact `n ≤ 1000` `tkm_d` & `mm_7x16` Board Crown (8 new globally & internally undominated `n ≤ 1000` weight-6 codes + 1 `main_only` + 1 baseline):**
     - **Compact `n ≤ 1000` `tkm_d`:** **`[[924, 132, 17]]`** (`C_3 :_-1 C_22`, `k d² / n = 289/7 ≈ 41.2857`), certified from a 32-group / 45,107-distinct-orbit screen at `n ≤ 1000`.
     - **`mm_7x16` `n ≤ 1000` Board Crown:** **7 globally & internally undominated `n ≤ 1000` codes** — **`[[816, 104, 18]]`** (`#2` board score `702/17 = 41.2941`), **`[[832, 106, 18]]`** (`4293/104 = 41.2788`), **`[[864, 110, 18]]`** (`165/4 = 41.2500`), **`[[896, 114, 18]]`** (`4617/112 = 41.2232`), **`[[960, 122, 18]]`** (`1647/40 = 41.1750`), **`[[720, 92, 17]]`** (`6647/180 = 36.9278`), and **`[[752, 96, 17]]`** (`1734/47 = 36.8936`) — plus the `#1` board baseline reproduction **`[[768, 98, 18]]`** (`1323/32 = 41.3438`) and 1 `main_only` entry **`[[992, 128, 17]]`** (`1156/31 = 37.2903`, superseded by `[[980, 140, 17]]` and `[[924, 132, 17]]`).
     - **Compact `n ≤ 1000` `3+3` 2BGA Non-Abelian Frontier ([`docs/qldpc_w6_2bga_n1000_note.pdf`](docs/qldpc_w6_2bga_n1000_note.pdf)):** **4 mutually non-dominated compact high-distance weight-6 CSS codes** over 4 distinct non-abelian finite groups — **`[[720, 32, 26]]`** (`SL(2,3) × C_15`, `k d² / n = 1352/45 = 30.0444`, slashing block length in the pinned weight-`≤ 6` CSS population for `k ≥ 32, d ≥ 26` from `960` [`[[960, 32, ≤32]]` upper-bound indexed distance] to `720`, `-240` qubits, and for `k ≥ 32, d ≥ 21/22` from `800` [two copies of `[[400, 16, 22]]`] to `720`, `-80` qubits), **`[[896, 36, 22]]`** (`D_8 × C_28`, `1089/56 = 19.4464`), **`[[588, 24, 24]]`** (`D_7 × C_21`, `1152/49 = 23.5102`), and **`[[504, 18, 22]]`** (`A_4 × C_21`, `121/7 = 17.2857`) — alongside exact Gross code baseline reproduction **`[[144, 12, 12]]`** (`20/20` `exactB` agreement, `4/4` live `qldpc-challenge` validator `board_advancing = True, wl_equivalent_of = null`, scoped strictly to CSS check weight `≤ 6`).
   - **Phases J–O (`n = 1008..5250`, `d = 18..26`, 2-step nilpotent & infinite-group `N_2(K)` frontier):** Yields **6 further exact-certified weight-6 CSS codes** pushing `d` to **26** and `k d² / n` to **`676/7 ≈ 96.5714`** (`+133.58%` above the pinned `n ≤ 1000` weight-≤6 CSS board peak `1323/32 = 41.3438`), proving `sup_{2-step nilpotent lifts} d_Z, d_X ≥ 26` alongside Phase L's separate exact infinite-cover lower bound `d(tkm_d, N_2(K)) ≥ 25`:
     - **Phase K:** **`[[1008, 144, 18]]`** (`C_3 × (C_3 :_-1 C_8)`, `324/7 ≈ 46.2857`, strictly improving Phase G's `[[1008, 144, 17]]`), plus `N_2(K)` `w = 1..22` proof (`d ≥ 23`).
     - **Phase J:** **`[[2646, 378, 21]]`** (`H(21, 3; 3)`, `k d² / n = 63`), plus `N_2(K)` `d ≥ 22` and 104 certified `H(5, 5; 5)` zero-commutator weight-18 witnesses.
     - **Phase L:** **`[[3024, 432, 22]]`** (`C_9 :_4 C_24`, `484/7 ≈ 69.1429`, `+67.24%` over the `n ≤ 1000` board peak), plus `N_2(K)` `w = 1..24` proof (`d_Z, d_X ≥ 25`, ruling out any universal 2-step nilpotent ceiling at `w ≤ 24`).
     - **Phase M:** **`[[5250, 750, 23]]`** (`C_25 :_6 C_15`, `d_Z = 23`, `d_X = 24`, `529/7 ≈ 75.5714`, `+82.79%`).
     - **Phase N:** **`[[5250, 750, 24]]`** (`C_25 :_6 C_15`, generator tuple `[288, 54, 348, 136]`, `d_Z = d_X = 24`, `k d² / n = 576/7 ≈ 82.2857`, `+99.03%` over the `n ≤ 1000` board peak; plus two disclosed `exceeds_cap` leads at `dcap = 24` including `idx = 0` with `d_Z, d_X ≥ 25`).
     - **Phase O:** **`[[5250, 750, 26]]`** (`C_25 :_6 C_15`, local index `[375, 1]`, generator tuple `[46, 259, 357, 284]`, `d_Z = d_X = 26`, **`k d² / n = 676/7 ≈ 96.5714`**, **`+133.58%`** above the pinned `n ≤ 1000` weight-≤6 CSS board peak `1323/32 = 41.3438`; targeted non-exhaustive Stage-2 resolution of `1 of 339` Stage-1 survivors — specifically Phase N's capped `idx = 0` lead).
2. **Check Weight ≤ 8 CSS 2BGA Frontier (`n = 112..450`, `d = 10..26`, 48 new frontier codes + 4 baselines):**
   - **Phase 1 (`n = 112..196`, `d = 10..21`):** Screen across all 791 finite groups of order 51 to 100, yielding **29 new points** (plus 4 reproduced published baselines), led by `[[192, 16, 18]]` (`27.00`), `[[192, 26, 14]]` (`26.54`), `[[180, 14, 18]]` (`25.20`), `[[192, 12, 20]]` (`25.00`), `[[128, 20, 12]]` (`22.50`), `[[196, 10, 21]]` (`22.50`), and `[[192, 8, 21]]` (`18.38`). Five Phase 1 codes have 0 confirmed any-weight dominators.
   - **Phase 2 (`n = 210..320`, `d = 16..20`):** **7 new weight-8 2BGA CSS codes** (`[[240, 22, 20]]` at `k d² / n = 110/3 ≈ 36.667`, `[[224, 24, 18]]`, `[[288, 24, 20]]`, `[[224, 28, 16]]`, `[[300, 28, 18]]`, `[[320, 36, 16]]`, `[[210, 16, 19]]`), all 7 strictly advancing both the weight-≤8 CSS and weight-≤8 any-type frontiers.
   - **Phase 3 (`n = 210..360`, `d = 21..22`):** **6 new weight-8 2BGA CSS codes** (`[[360, 28, 22]]` at `1694/45 ≈ 37.644`, `[[252, 18, 22]]`, `[[336, 26, 21]]`, `[[240, 16, 22]]`, `[[224, 14, 22]]`, `[[210, 12, 21]]`) — all 6 strictly advance the weight-≤8 CSS and any-type frontiers and have **0 confirmed any-weight dominators** across the 62,725-entry reference pool (possible higher-weight upper-bound dominators exist at stated distances and are disclosed per code below).
   - **Phase 4 (`n = 356..434`, `d = 23..24`, [`docs/qldpc_w8_phase4_note.pdf`](docs/qldpc_w8_phase4_note.pdf)):** **4 mutually non-dominated weight-8 `4+4` 2BGA CSS records** — **`[[378, 30, 24]]`** (`C_63 × C_3`, **`k d² / n = 320/7 ≈ 45.714`**), **`[[434, 32, 24]]`** (`C_217`, `9216/217 ≈ 42.470`), **`[[360, 26, 24]]`** (non-abelian `C_15 × A_4`, `208/5 = 41.600`), and **`[[356, 26, 23]]`** (`C_178`, `6877/178 ≈ 38.635`) — all 4 dual-prover certified (`16/16` pinned `exactB.c` agreement), `0/0/0` weight-`≤ 8` CSS/any-type dominators (including direct sums), `0` confirmed any-weight dominators across the pinned 63,591-entry (live 63,732-entry) pool, and `4/4` live `qldpc-challenge` `validate_candidate(refute=True)` (`board_advancing = True, wl_equivalent_of = null`).
   - **Phase 5 (`n = 448..450`, `d = 25..26`, [`docs/qldpc_w8_phase5_note.pdf`](docs/qldpc_w8_phase5_note.pdf)):** **2 mutually non-dominated weight-8 `4+4` 2BGA CSS records** pushing exact certified weight-8 distance to `d = 26` and peak `k d² / n` to **`425/9 ≈ 47.222`** — **`[[450, 34, 25]]`** (`C_15 × C_15`, `d_Z = d_X = 25`, `k d² / n = 425/9 ≈ 47.222`, strictly beating Phase 4's `[[378, 30, 24]]` ratio `320/7 ≈ 45.714`) and **`[[448, 28, 26]]`** (`C_56 × C_4`, `d_Z = d_X = 26`, `k d² / n = 169/4 = 42.250`) — alongside exact baseline reproductions `[[146, 18, 14]]` and `[[224, 28, 16]]`, `16/16` pinned `exactB.c` agreement, `0/0/0` weight-`≤ 8` CSS/any-type dominators (including direct sums), `0` confirmed any-weight dominators across the pinned 64,344-entry pool (including all 38,280 `cssOnly=0` QECDB records for `n = 1..1000` and Phases 1–4), and `2/2` live `qldpc-challenge` `validate_candidate(refute=True)` (`board_advancing = True, wl_equivalent_of = null`).

Every single one of the **144 codes** has **both `d_Z` and `d_X` proved exact** (`d_Z = d_X = d` for 143 codes; `d_Z = 23, d_X = 24` for Phase M's `[[5250, 750, 23]]`) by exhaustive cluster branch-and-bound (`sym_mode 1` with machine-verified automorphism equivariance, plus zero-symmetry `sym_mode 0` where within budget) AND independently cross-checked by a second solver (T. Keller's pinned `exactB.c` agrees on **100% of runs** across all 18 cross-check certificates).

**Scope limitation (parameters only):** Codes in this repository are compared strictly by code parameters `[[n, k, d]]`, check weight, and `k d² / n`. No syndrome-extraction circuit, hardware layout, decoding algorithm, or circuit-level threshold performance is claimed. For `n > 1000` weight-6 codes (Phases H–O), note explicitly that the pinned `unitaryfoundation/qldpc-challenge` board and QECDB snapshots cover **`n ≤ 1000`** only and do not rule out heavier-weight (`w > 6`) codes at `n > 1000` (for example, at arbitrary check weight, weight-10 `[[2230, 896, 24]]` from arXiv:2607.14091v4 Table I dominates Phase N's `[[5250, 750, 24]]`). For Phase O's **`[[5250, 750, 26]]`**, there are **0 dominators** in the pinned `n ≤ 1000` board, QECDB, `gideonlsx/bicycle-race`, and `arXiv:2607.14091v4` (max `d = 24`), and no known check-weight `≤ 6` code in the pinned board, QECDB, or comparison literature dominates any of Phases H–O.

---

## Quick Verification

Requirements: Python 3.9+ (standard library only) and a C11 compiler (`cc` / `gcc` / `clang`).

```bash
./verify.sh
```

This runs in ~15–25 seconds and:
1. Verifies `CHECKSUMS` via `sha256sum -c` (and Python SHA-256 verification) across every tracked file in the repository, plus verifies SHA-256 digests of all **144 parity-check matrix files** against the pinned certificates.
2. Independently recomputes over exact `GF(2)` for all **144 codes**: qubit count `n`, exact check weight (`≤ 6` or `≤ 8`), exact CSS commutation `H_X H_Z^T = 0 (mod 2)`, exact `rank(H_X)`, `rank(H_Z)`, logical dimension `k`, automorphism invariance, exact Z- and X-logical witness validity (`w(v) = d_Z, d_X`, zero syndrome, non-stabilizer), exact rational `k d² / n`, all **22 raw exact-distance certificates**, prover C source SHA-256 bindings, and all **18 `exactB` cross-check certificates** (`all_agree == True` with complete `W = d - 1` and `W = d` coverage on both sectors).
3. Re-runs all four exact symbolic structural theorem verifiers (`scripts/verify_tkm_d_abelian_ceiling.py`, `scripts/analyze_tkm_d_semidirect.py`, `scripts/verify_tkm_d_semidirect_ceiling.py`, `scripts/analyze_tkm_d_nilpotent.py`) against their committed JSON certificates, and verifies SHA-256 bindings and consistency across all Phase J–O `N_2(K)` lower-bound, witness-pullback, `H(5, 5; 5)` zero-commutator, and prover-regression certificates.
4. Compiles all **9** shipped C11 provers (`src/certify_w6_cluster.c`, `src/certify_w6_phaseh_cluster.c`, `src/certify_w6_phasej_cluster.c`, `src/certify_w6_phasel_cluster.c`, `src/certify_w6_crown_cluster.c`, `src/certify_w8_phase2_cluster.c`, `src/certify_w8_phase5_cluster.c`, `src/verify_tkm_d_n2k_phasek.c`, `src/verify_tkm_d_n2k_phasel.c`) with `-O3 -std=c11 -Wall -Wextra -Werror -pthread`, executes **live exact exhaustive C11 distance proofs** spanning all seven cluster provers (including `[[168, 24, 10]]`, `[[252, 36, 12]]`, `[[350, 50, 13]]`, `[[720, 92, 17]]`, `[[924, 132, 17]]`, `[[112, 14, 12]]`, `[[128, 20, 12]]`, `[[120, 8, 15]]`, `[[320, 36, 16]]`, and `[[146, 18, 14]]`), and runs live infinite-group `N_2(K)` `w = 1..15` bit-for-bit node-count verification on both `verify_tkm_d_n2k_phasek` and `verify_tkm_d_n2k_phasel`.

To live-prove any specific code from scratch (automatically selecting the appropriate C11 prover):

```bash
python3 -O verify.py --code pp6_924_132_17_tkm_d_G66_1 --sym-mode 1
python3 -O verify.py --code mm7x16_51_1_816_104_18 --sym-mode 1
python3 -O verify.py --code pp6_1008_144_18_tkm_d_G72_9 --sym-mode 1
python3 -O verify.py --code pp6_2646_378_21_tkm_d_G189_1 --sym-mode 1
python3 -O verify.py --code pp6_3024_432_22_tkm_d_G216_4 --sym-mode 1
python3 -O verify.py --code p2_320_36_16 --sym-mode 1
```

---

## Headline Results

### 1. Check Weight ≤ 6 CSS Codes (First Group Orders for `d = 10..16`, `k = n/7`, `k d² / n = d² / 7`)

| Code | Group `G` | `k d² / n` | Exact `d_Z / d_X` | Shortest Prior Weight ≤ 6 CSS Comparator (`k ≥ n/7`, `d' ≥ d`) |
| :--- | :--- | :---: | :---: | :--- |
| **`[[168, 24, 10]]`** | `C_12` | **14.29** | `10 / 10` | `[[196, 28, 10]]` (board submission: `upper_bound`; exact 10 by the board's own certificate since 2026-11-27; confirmed independently here) |
| **`[[252, 36, 12]]`** | `C_18` | **20.57** | `12 / 12` | `[[322, 46, 12]]` (T. Keller; `3×` Gross `k` at `d = 12`, parameter comparison only) |
| **`[[350, 50, 13]]`** | `C_25` | **24.14** | `13 / 13` | `[[434, 62, 13]]` (T. Keller) |
| **`[[448, 64, 14]]`** | `C_32`, `Q_32`, `C_4.D_8` | **28.00** | `14 / 14` | `[[518, 74, 14]]` (T. Keller) |
| **`[[546, 78, 15]]`** | `C_39` | **32.14** | `15 / 15` | `[[700, 100, 15]]` (board submission: UB; exact 15 by the board's own certificate since 2026-11-27; confirmed independently here) |
| **`[[644, 92, 16]]`** | `C_46` | **36.57** | `16 / 16` | None with `k ≥ n/7` and `n ≤ 800` (`[[938, 134, 16]]` on board: submission UB; exact 16 by the board's own certificate since 2026-11-27; confirmed independently here); no code in the 4,385-code w≤6 set reaches `36.57` |

*Scope note (check weight ≤ 6, Phases B–C, orders `9..47`):* All comparisons above are strictly among CSS codes of **check weight ≤ 6** (weight-8 codes in QECDB dominate these parameters), and compare code parameters `[[n, k, d]]` and `k d² / n` only. Across **all 39 new weight-6 codes** (30 distinct triples across orders `9..47`), every code is strictly new against every exact and upper-bound comparator in the 4,385-code CSS + 95-code non-CSS comparison set and QECDB weight ≤ 6 subset; against six estimate-status literature points (including one 2015 hyperbolic code `[[126, 44, ~4]]` whose literature-set classification is an estimate without an upper bound), novelty holds at nominal values only.

### 1b. Check Weight ≤ 6 Phases D–F (Complete Census of Orders `48..57`, `n = 672..798`, `d = 16..17`)

- **Phase D (`data/certificates/w6_phased_exact_distances.json`):** 18 certified entries across 5 parameter triples (`[[672, 96, 16]]` over four order-48 non-abelian groups, `[[686, 98, 16]]` over `C_49`, `[[700, 100, 16]]` over `C_50` strictly dominating board entry `700-100-15`, `[[714, 102, 16]]` over `C_51`, and `[[728, 104, 16]]` over `C_13 : C_4` and `C_52`), all `d_Z = d_X = 16`, `k d² / n = 256/7`, proved in both `sym_mode 1` and `sym_mode 0` with `144/144` `exactB` agreement.
- **Phase E (`data/certificates/w6_phasee_exact_distances.json`):** 5 certified entries across 4 triples: `[[742, 106, 16]]` (`C_53`, strictly dominating `742-106-15`), `[[756, 108, 16]]` (`C_54` and `C_9 × S_3`), `[[770, 110, 16]]` (`C_55`), and **`[[784, 112, 17]]`** (`SmallGroup(56, 1) = C_7 : C_8`, `k d² / n = 289/7 ≈ 41.2857`), proved in both `sym_mode 1` and `sym_mode 0` with `40/40` `exactB` agreement.
- **Phase F (`data/certificates/w6_phasef_exact_distances.json`):** Completes the census of all **282 finite groups of orders `9..57`** (1,128 `(template, group)` records) and certifies **`[[798, 114, 16]]`** (`C_57`, `k d² / n = 256/7`, `8/8` `exactB` agreement). Across all orders `9..57`, `[[784, 112, 17]]` over `C_7 : C_8` is the unique lift class with screened distance `d ≥ 17`.

### 1c. Check Weight ≤ 6 Phases G–I (Orders `58..135`, `d = 17..20` & Exact Structural Ceiling Theorems)

- **Phase G (`docs/qldpc_w6_phaseg_note.pdf`):** Certifies **`[[980, 140, 17]]`** (`C_5 × D_14`) and **`[[1008, 144, 17]]`** (`C_9 :_-1 C_8`, later improved at the same `n, k` by Phase K's `[[1008, 144, 18]]`), both `k d² / n = 289/7` (`8/8` `exactB` agreement). Exact symbolic verification (`scripts/verify_tkm_d_abelian_ceiling.py`, `data/qldpc/w6_phaseg/tkm_d_abelian_ceiling.json`) constructs an explicit weight-16 element of `ker(H_X(Z^4))` outside `rowspace(H_Z(1))`, proving **`d_Z ≤ 16` (hence `d ≤ 16`) for every abelian lift of `tkm_d` of any order**.
- **Phase H (`docs/qldpc_w6_phaseh_note.pdf`):** Certifies **`[[1120, 160, 18]]`** (`C_10 :_-1 C_8`), **`[[1232, 176, 18]]`** (`C_11 :_-1 C_8`), and **`[[1344, 192, 18]]`** (`C_12 :_-1 C_8`), all `d_Z = d_X = 18`, `k d² / n = 324/7 ≈ 46.2857` (`12/12` `exactB` agreement). Exact symbolic verification (`scripts/analyze_tkm_d_semidirect.py`, `scripts/verify_tkm_d_semidirect_ceiling.py`) proves the conditional weight-18 involution-semidirect ceiling (`d_X ≤ 18` whenever `pi_ab_*(P_X) ≠ 0` in `F_2[G^ab]`).
- **Phase I (`docs/qldpc_w6_phasei_note.pdf`):** Certifies **`[[1890, 270, 20]]`** (`H(15, 3; 3)`, `d_Z = d_X = 20`, `k d² / n = 400/7 ≈ 57.1429`, `4/4` `exactB` agreement). Exact symbolic verification (`scripts/analyze_tkm_d_nilpotent.py`, `data/qldpc/w6_phasei/tkm_d_nilpotent_analysis.json`) proves `Z(N_2(K)) = [N_2(K), N_2(K)] ≅ Z^3 ⊕ Z/2Z` and that any 2-step nilpotent lift with `[g_1, g_2] ≠ 1` simultaneously breaks both Phase H weight-18 universal ceiling words.

### 1d. Check Weight ≤ 6 Compact `n ≤ 1000` Frontier (`tkm_d` & `mm_7x16` Board Crown)

#### Compact `n ≤ 1000` `tkm_d` (`data/certificates/w6_compact_n1000_exact_distances.json`, [`docs/qldpc_w6_compact_n1000_note.pdf`](docs/qldpc_w6_compact_n1000_note.pdf))

A 32-group non-abelian census at `n = 840..980 ≤ 1000` (45,107 distinct sampled `Aut(G)`-orbits, 15,129 Stage-2 checks) observed 0 `d ≥ 18` hits on `tkm_d` at `n ≤ 1000` (exposing a sharp derived-exponent barrier across 9 screened `|G'| = 2` order-64 groups: 127 exact `d = 16`, 0 `d ≥ 17`) and certified the new board-admissible `d = 17` frontier code:

| Code | `[[n, k, d]]` | `d_Z / d_X` | Group | Generator Values | `k d² / n` | Proof Modes | `exactB` |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `pp6_924_132_17_tkm_d_G66_1` | **`[[924, 132, 17]]`** | `17 / 17` | `C_3 :_-1 C_22` (`G66,1`) | `15, 6, 28, 57` | `289/7` (`41.2857`) | `sym_mode_1`, `sym_mode_0` | 4/4, True |

#### `mm_7x16` `n ≤ 1000` Board Crown (`data/certificates/w6_crown_exact_distances.json`, [`docs/qldpc_w6_crown_note.pdf`](docs/qldpc_w6_crown_note.pdf))

Group lifts of the `7 × 16` check-weight-6 pair-partition template `mm_7x16` (`data/qldpc/w6_crown/templates.json`, guaranteeing `k ≥ 2|G| + 2` for every finite group `G`) yield **7 globally and internally undominated `n ≤ 1000` weight-6 CSS codes** (all 7 passing the pinned `unitaryfoundation/qldpc-challenge` validator at commit `f54d4345ed28` with 0 dominators across merged `main`, open PRs, sibling weight-6 codes, `gideonlsx/bicycle-race`, QECDB `w ≤ 6`, and direct sums), alongside 1 reproduced `#1` board baseline (`[[768, 98, 18]]`) and 1 `main_only` code (`[[992, 128, 17]]`, superseded by `[[980, 140, 17]]` and `[[924, 132, 17]]`). All 9 entries are proved by fail-closed `src/certify_w6_crown_cluster.c` and cross-checked `36/36` by pinned `exactB.c` (`all_agree = True`).

| Code ID | Classification | Group | `[[n, k, d]]` | `d_Z / d_X` | Exact `k d² / n` | `k d² / n` | `exactB` |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `mm7x16_48_2_768_98_18` | `baseline` (`#1` board repro) | `C_48` | `[[768, 98, 18]]` | `18 / 18` | `1323/32` | `41.3438` | 4/4, True |
| `mm7x16_51_1_816_104_18` | **undominated (`#2` board score)** | `C_51` | **`[[816, 104, 18]]`** | `18 / 18` | `702/17` | **41.2941** | 4/4, True |
| `mm7x16_52_2_832_106_18` | **undominated** | `C_52` | **`[[832, 106, 18]]`** | `18 / 18` | `4293/104` | **41.2788** | 4/4, True |
| `mm7x16_54_9_864_110_18` | **undominated** | `C_18 × C_3` | **`[[864, 110, 18]]`** | `18 / 18` | `165/4` | **41.2500** | 4/4, True |
| `mm7x16_56_8_896_114_18` | **undominated** | `C_28 × C_2` | **`[[896, 114, 18]]`** | `18 / 18` | `4617/112` | **41.2232** | 4/4, True |
| `mm7x16_60_1_960_122_18` | **undominated** | `C_5 × (C_3 : C_4)` | **`[[960, 122, 18]]`** | `18 / 18` | `1647/40` | **41.1750** | 4/4, True |
| `mm7x16_45_1_720_92_17` | **undominated** | `C_45` | **`[[720, 92, 17]]`** | `17 / 17` | `6647/180` | **36.9278** | 4/4, True |
| `mm7x16_47_1_752_96_17` | **undominated** | `C_47` | **`[[752, 96, 17]]`** | `17 / 17` | `1734/47` | **36.8936** | 4/4, True |
| `mm7x16_62_2_992_128_17` | `main_only` (superseded by `[[980,140,17]]`, `[[924,132,17]]`) | `C_62` | `[[992, 128, 17]]` | `17 / 17` | `1156/31` | `37.2903` | 4/4, True |

### 1e. Check Weight ≤ 6 Phases J–O (`n = 1008..5250`, `d = 18..26`, 2-Step Nilpotent Frontier & Infinite-Group `N_2(K)` Lower Bounds)

| Phase | Code ID | `[[n, k, d]]` | `d_Z / d_X` | Group | Generator Values | Exact `k d² / n` | vs. `n ≤ 1000` Board Peak (`1323/32`) | Proof Modes | `exactB` |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **K** | `pp6_1008_144_18_tkm_d_G72_9` | **`[[1008, 144, 18]]`** | `18 / 18` | `C_3 × (C_3 :_-1 C_8)` | `71, 19, 47, 10` | `324/7` (`46.2857`) | `+11.95%` | `sym_1`, `sym_0` | 4/4, True |
| **J** | `pp6_2646_378_21_tkm_d_G189_1` | **`[[2646, 378, 21]]`** | `21 / 21` | `H(21, 3; 3)` | `9, 36, 57, 109` | `63` (`63.0000`) | `+52.38%` | `sym_1`, `sym_0` | 4/4, True |
| **L** | `pp6_3024_432_22_tkm_d_G216_4` | **`[[3024, 432, 22]]`** | `22 / 22` | `C_9 :_4 C_24` | `90, 198, 82, 33` | `484/7` (`69.1429`) | `+67.24%` | `sym_1` (`G`-equiv.) | 4/4, True |
| **M** | `pp6_5250_750_23_tkm_d_G375_1` | **`[[5250, 750, 23]]`** | `23 / 24` | `C_25 :_6 C_15` | `4, 290, 311, 64` | `529/7` (`75.5714`) | `+82.79%` | `sym_1` (`G`-equiv.) | 4/4, True |
| **N** | `pp6_5250_750_24_tkm_d_G375_1` | **`[[5250, 750, 24]]`** | `24 / 24` | `C_25 :_6 C_15` | `288, 54, 348, 136` | `576/7` (`82.2857`) | `+99.03%` | `sym_1` (`G`-equiv.) | 4/4, True |
| **O** | `pp6_5250_750_26_tkm_d_G375_1` | **`[[5250, 750, 26]]`** | `26 / 26` | `C_25 :_6 C_15` (`[375, 1]`) | `46, 259, 357, 284` | **`676/7` (`96.5714`)** | **`+133.58%`** | `sym_1` (`G`-equiv.) | 4/4, True |

- **Exact 2-step nilpotent lift supremum & infinite-group `N_2(K)` lower bounds (`tkm_d`):**
  - Phase J (`data/qldpc/w6_phasej/tkm_d_n2k_lb.json`): direct exhaustive branch-and-bound over the infinite covering graph of `N_2(K) = pi_1(K) / gamma_3(pi_1(K))` proves `d_Z, d_X(tkm_d, N_2(K)) ≥ 22` (`w = 1..21`, `783,691,214` Z nodes / `638,417,145` X nodes, `0` clusters found), plus 104 certified weight-18 Z and X witnesses for every zero-commutator (`[g_1, g_2] = 1`) lift class of `H(5, 5; 5)` (`data/qldpc/w6_phasej/h555_zero_commutator_witnesses.json`).
  - Phase K (`data/qldpc/w6_phasek/tkm_d_n2k_w22.json`, `src/verify_tkm_d_n2k_phasek.c`): bit-for-bit regression on `w = 1..21` and exhaustive `w = 22` resolution proving **`d_Z, d_X(tkm_d, N_2(K)) ≥ 23`** (`2,140,919,272` Z nodes / `1,751,521,681` X nodes, `0` clusters found).
  - Phase L (`data/qldpc/w6_phasel/tkm_d_n2k_w23.json`, `src/verify_tkm_d_n2k_phasel.c`): bit-for-bit unsplit regression on `w = 1..22` against Phase K and exhaustive depth-split `w = 1..24` resolution (`14/14` roots on every level) proving **`d_Z, d_X(tkm_d, N_2(K)) ≥ 25`** (`w = 23`: `3.69B` Z / `2.89B` X nodes; `w = 24`: `10.04B` Z / `8.00B` X nodes; `0` clusters found), ruling out any universal 2-step nilpotent ceiling at `w ≤ 24`.
  - Phase O (`docs/qldpc_w6_phaseo_note.pdf`): certifying `d_Z = d_X = 26` for the finite 2-step nilpotent lift `[[5250, 750, 26]]` over `C_25 :_6 C_15` (`[375, 1]`) establishes **`sup_{2-step nilpotent lifts} d_Z, d_X ≥ 26`** (ruling out any universal 2-step nilpotent distance ceiling at `w ≤ 25`). Note that the separate direct infinite-cover lower bound remains **`d(tkm_d, N_2(K)) ≥ 25`** from Phase L (`N_2(K) = pi_1(K) / gamma_3(pi_1(K))` has commutator subgroup `Z^3 ⊕ Z/2Z`, and a finite quotient lift proves the finite-lift supremum, not the infinite cover directly).
  - Across Phases J–O, pulling back every certified Z and X minimum-weight witness into `N_2(K)` confirms `all_witnesses_finite_group_specific = True` (`data/qldpc/w6_phase{j,k,l,m,n,o}/n2k_witness_pullback.json`).
- **Phase N `exceeds_cap` leads & Phase O Stage-2 coverage ([`docs/qldpc_w6_phasen_note.pdf`](docs/qldpc_w6_phasen_note.pdf), [`docs/qldpc_w6_phaseo_note.pdf`](docs/qldpc_w6_phaseo_note.pdf)):** The Phase N screen (`dcap = 24`, 3 groups, 42 Stage-2 checks) resolved `idx = 11` (`[[5250, 750, 24]]`) and recorded two capped Stage-2 survivors on `C_25 :_6 C_15` (`[375, 1]`): `idx = 0` (`[46, 259, 357, 284]`, `d_Z, d_X ≥ 25`) and `idx = 4` (`[178, 107, 281, 142]`, `d_Z = 24, d_X ≥ 25`). Phase O performed a targeted non-exhaustive Stage-2 resolution of **`1 of 339` Stage-1 survivors** on `C_25 :_6 C_15` (`[375, 1]`) — specifically Phase N's capped `idx = 0` lead `[46, 259, 357, 284]` — proving exact **`d_Z = d_X = 26`** (`72.36B` exhausted / `150.38B` total `sym_mode 1` nodes, `4/4` `exactB` agreement).
- **Internal progression & `n > 1000` comparison scope:** Within this repository, Phase K's `[[1008, 144, 18]]` strictly dominates Phase G's `[[1008, 144, 17]]`, and Phase O's `[[5250, 750, 26]]` strictly dominates both Phase N's `[[5250, 750, 24]]` and Phase M's `[[5250, 750, 23]]`. The pinned `unitaryfoundation/qldpc-challenge` board (`f54d4345ed28`) and QECDB snapshots cover **`n ≤ 1000`** only and do not rule out arbitrary-weight (`w > 6`) codes at `n > 1000`. Against the pinned `n ≤ 1000` board, QECDB, `gideonlsx/bicycle-race`, and `arXiv:2607.14091v4` (max `d = 24`), Phase O's `[[5250, 750, 26]]` has **`0` dominators** (including direct sums); across all six Phases J–O codes, there are `0` equal or dominating weight-≤6 entries in the pinned `n ≤ 1000` board, QECDB, or `gideonlsx/bicycle-race`, while at arbitrary check weight weight-10 `[[2230, 896, 24]]` (arXiv:2607.14091v4, Table I) dominates Phase N's `[[5250, 750, 24]]`.

---

### 2. CSS Check Weight ≤ 8 Frontier Codes (`n = 112..450`, `d = 10..26`)

#### 2a. Phase 1 Selected Frontier Codes (`n = 112..196`, 29 new codes + 4 baselines)

| Code | Group `G` (GAP `SmallGroup`) | `k d² / n` | Exact `d_Z / d_X` | Generalized Bicycle Polynomials / Standing |
| :--- | :--- | :---: | :---: | :--- |
| **`[[192, 16, 18]]`** | `C_24 × C_4` `(96, 46)` | **27.00** | `18 / 18` | Highest `k d² / n` among our 29 Phase 1 weight-8 CSS codes; beats `[[196, 16, 17]]` |
| **`[[192, 26, 14]]`** | `C_3 × ((C_4 × C_2^2) : C_2)` `(96, 168)` | **26.54** | `14 / 14` | Non-abelian; beats exact `[[192, 26, 12]]` (Symons 2025) |
| **`[[180, 14, 18]]`** ★ | `C_30 × C_3` `(90, 10)` | **25.20** | `18 / 18` | **0 confirmed any-weight dominators** |
| **`[[192, 12, 20]]`** ★ | `C_24 × C_4` `(96, 46)` | **25.00** | `20 / 20` | **0 confirmed any-weight dominators** |
| **`[[168, 12, 18]]`** | `C_42 × C_2` `(84, 15)` | **23.14** | `18 / 18` | Strictly dominates `[[168, 12, 17]]` and `[[180, 12, 18]]` |
| **`[[128, 20, 12]]`** | `(C_8 : C_2) : C_4` `(64, 86)` | **22.50** | `12 / 12` | Non-abelian; **highest `k d² / n` for `n ≤ 128`** among CSS weight ≤ 8 |
| **`[[196, 10, 21]]`** ★ | `C_98` `(98, 2)` | **22.50** | `21 / 21` | **0 confirmed any-weight dominators**; `a(x)=1+x^50+x^51+x^89`, `b(x)=1+x^12+x^34+x^52` |
| **`[[192, 8, 21]]`** ★ | `C_96` `(96, 2)` | **18.38** | `21 / 21` | **0 confirmed any-weight dominators**; `a(x)=1+x^33+x^37+x^64`, `b(x)=1+x+x^15+x^40` |
| **`[[186, 6, 21]]`** ★ | `C_93` `(93, 2)` | **14.23** | `21 / 21` | **0 confirmed any-weight dominators**; `a(x)=1+x^31+x^34+x^63`, `b(x)=1+x^37+x^76+x^84` |
| **`[[120, 8, 15]]`** | `C_60` `(60, 4)` | **15.00** | `15 / 15` | Dominates exact `[[126, 8, 15]]` (Aydin et al.); `a(x)=1+x^7+x^16+x^45`, `b(x)=1+x+x^40+x^57` |

*Scope note (Phase 1, `n ≤ 200`):* These 29 codes are new Pareto-frontier points among the 7,029 reference CSS codes of check weight ≤ 8 and `n ≤ 200` (nominal-only against 7 entries without distance upper bounds). Within Phase 1, `[[180, 6, 20]]` is dominated by `[[176, 6, 20]]` and `[[180, 8, 20]]`.

#### 2b. Weight-8 2BGA Phase 2 (`n = 210..320`, `d = 16..20`, [`docs/qldpc_w8_phase2_note.pdf`](docs/qldpc_w8_phase2_note.pdf))

All **7** codes strictly advance both the weight-≤8 CSS and weight-≤8 any-type frontiers (0 confirmed, 0 possible, 0 equal dominators, direct sums excluded) across `unitaryfoundation/qldpc-challenge` (`f54d4345ed28`), `gideonlsx/bicycle-race`, QECDB (`cssOnly=0`, `n ≤ 350`), typed-in papers, and Phase 1 records. Every code is proved exact by fail-closed `src/certify_w8_phase2_cluster.c` and cross-checked `28/28` by pinned `exactB.c` (`all_agree = True`). At arbitrary check weight (`w ≥ 9`), confirmed higher-weight dominators exist for all 7 Phase 2 codes (`min w = 9` or `10`).

| Code ID | `[[n, k, d]]` | Group `G` | Exact `k d² / n` | `k d² / n` | `d_Z / d_X` | All Sources (`w ≤ 8` any) | All Sources (any wt, conf/poss/eq) | `exactB` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `p2_240_22_20` | **`[[240, 22, 20]]`** | `C_30 × C_4` | `110/3` | **36.6667** | `20 / 20` | `0/0/0` (ds OK) | `1/14/0` (min `w = 10`) | 4/4, True |
| `p2_224_24_18` | **`[[224, 24, 18]]`** | `C_28 × C_4` | `243/7` | **34.7143** | `18 / 18` | `0/0/0` (ds OK) | `2/25/0` (min `w = 10`) | 4/4, True |
| `p2_288_24_20` | **`[[288, 24, 20]]`** | `C_6 × SL(2, 3)` (non-abelian) | `100/3` | **33.3333** | `20 / 20` | `0/0/0` (ds OK) | `3/32/0` (min `w = 10`) | 4/4, True |
| `p2_224_28_16` | **`[[224, 28, 16]]`** | `C_28 × C_4` | `32/1` | **32.0000** | `16 / 16` | `0/0/0` (ds OK) | `5/40/0` (min `w = 9`) | 4/4, True |
| `p2_300_28_18` | **`[[300, 28, 18]]`** | `C_30 × C_5` | `756/25` | **30.2400** | `18 / 18` | `0/0/0` (ds OK) | `24/62/0` (min `w = 9`) | 4/4, True |
| `p2_320_36_16` | **`[[320, 36, 16]]`** | `C_40 × C_4` | `144/5` | **28.8000** | `16 / 16` | `0/0/0` (ds OK) | `10/89/2` (min `w = 9`) | 4/4, True |
| `p2_210_16_19` | **`[[210, 16, 19]]`** | `C_105` | `2888/105` | **27.5048** | `19 / 19` | `0/0/0` (ds OK) | `5/15/0` (min `w = 9`) | 4/4, True |

#### 2c. Weight-8 2BGA Phase 3 (`n = 210..360`, `d = 21..22`, [`docs/qldpc_w8_phase3_note.pdf`](docs/qldpc_w8_phase3_note.pdf))

All **6** codes strictly advance both the weight-≤8 CSS and weight-≤8 any-type frontiers AND have **0 confirmed any-weight dominators** across the full 62,725-entry reference pool (`unitaryfoundation/qldpc-challenge` at `f54d4345ed28`, `gideonlsx/bicycle-race`, QECDB `cssOnly=0` `n ≤ 400`, Phase 1 typed-in papers, and Phases 1–2 certified records). **Possible higher-weight upper-bound dominators** exist at stated distances and are explicitly counted per code in the `any wt (conf/poss/eq)` column below. Every code is proved exact by fail-closed `src/certify_w8_phase2_cluster.c` and cross-checked `24/24` by pinned `exactB.c` (`all_agree = True`).

| Code ID | `[[n, k, d]]` | Group `G` | Exact `k d² / n` | `k d² / n` | `d_Z / d_X` | All Sources (`w ≤ 8` any) | All Sources (any wt, conf/poss/eq) | `exactB` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `p3_360_28_22` | **`[[360, 28, 22]]`** | `C_15 × A_4` (non-abelian) | `1694/45` | **37.6444** | `22 / 22` | `0/0/0` (ds OK) | **`0/33/0`** (0 confirmed; 33 poss. UB) | 4/4, True |
| `p3_252_18_22` | **`[[252, 18, 22]]`** | `C_42 × C_3` | `242/7` | **34.5714** | `22 / 22` | `0/0/0` (ds OK) | **`0/9/0`** (0 confirmed; 9 poss. UB) | 4/4, True |
| `p3_336_26_21` | **`[[336, 26, 21]]`** | `C_14 × A_4` (non-abelian) | `273/8` | **34.1250** | `21 / 21` | `0/0/0` (ds OK) | **`0/31/0`** (0 confirmed; 31 poss. UB) | 4/4, True |
| `p3_240_16_22` | **`[[240, 16, 22]]`** | `C_30 × C_4` | `484/15` | **32.2667** | `22 / 22` | `0/0/0` (ds OK) | **`0/5/0`** (0 confirmed; 5 poss. UB) | 4/4, True |
| `p3_224_14_22` | **`[[224, 14, 22]]`** | `C_14 × C_8` | `121/4` | **30.2500** | `22 / 22` | `0/0/0` (ds OK) | **`0/2/0`** (0 confirmed; 2 poss. UB) | 4/4, True |
| `p3_210_12_21` | **`[[210, 12, 21]]`** | `C_105` | `126/5` | **25.2000** | `21 / 21` | `0/0/0` (ds OK) | **`0/2/0`** (0 confirmed; 2 poss. UB) | 4/4, True |

#### 2d. Weight-8 2BGA Phase 5 (`n = 448..450`, `d = 25..26`, [`docs/qldpc_w8_phase5_note.pdf`](docs/qldpc_w8_phase5_note.pdf))

| Code ID | `[[n, k, d]]` | Group `G` | Exact `k d² / n` | `k d² / n` | `d_Z / d_X` | All Sources (`w ≤ 8` any) | All Sources (any wt, conf/poss/eq) | Board Gate | `exactB` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `p5_450_34_25` | **`[[450, 34, 25]]`** | `C_15 × C_15` | `425/9` | **47.2222** | `25 / 25` | `0/0/0` (ds OK) | **`0/56/0`** (0 confirmed; 56 poss. UB) | `pass/adv/null` | 4/4, True |
| `p5_448_28_26` | **`[[448, 28, 26]]`** | `C_56 × C_4` | `169/4` | **42.2500** | `26 / 26` | `0/0/0` (ds OK) | **`0/70/0`** (0 confirmed; 70 poss. UB) | `pass/adv/null` | 4/4, True |

Full parameters, group descriptions, SHA-256 digests, and Z/X witnesses for all **144 exact-certified codes** are in [`data/codes_summary.csv`](data/codes_summary.csv) and [`data/codes_summary.json`](data/codes_summary.json).

---

## Repository Layout

```text
.
├── README.md
├── LICENSE
├── CHECKSUMS                           # SHA-256 manifest of all tracked repository files
├── verify.sh                           # One-command SHA-256 + exact GF(2) + theorem + live C11 verifier
├── verify.py                           # Zero-dependency stdlib GF(2) + witness + certificate + C11 harness
├── docs/
│   ├── qldpc_w6_phase{g..o}_note.pdf    # Weight-6 Phases G-O research notes (PDF)
│   ├── qldpc_w6_compact_n1000_note.pdf  # Compact n <= 1000 weight-6 tkm_d census & [[924,132,17]]
│   ├── qldpc_w6_crown_note.pdf          # Weight-6 mm_7x16 n <= 1000 board crown note (9 certified entries)
│   ├── qldpc_w8_phase2_note.pdf         # Weight-8 2BGA Phase 2 note (n=210..320, d=16..20)
│   ├── qldpc_w8_phase3_note.pdf         # Weight-8 2BGA Phase 3 note (n=210..360, d=21..22)
│   ├── qldpc_w8_phase4_note.pdf         # Weight-8 2BGA Phase 4 note (n=356..434, d=23..24)
│   └── qldpc_w8_phase5_note.pdf         # Weight-8 2BGA Phase 5 note (n=448..450, d=25..26)
├── src/
│   ├── certify_w6_cluster.c            # Exact C11 cluster prover (n <= 1024, Phases B-G + w8 Phase 1)
│   ├── certify_w6_phaseh_cluster.c     # Exact C11 cluster prover (n <= 2048, Phases H-I)
│   ├── certify_w6_phasej_cluster.c     # Exact C11 CSR cluster prover (n <= 4096, Phases J-K + compact)
│   ├── certify_w6_phasel_cluster.c     # Fail-closed C11 cluster prover (MAXN = 8192, Phases L-O)
│   ├── certify_w6_crown_cluster.c      # Fail-closed C11 cluster prover for mm_7x16 board crown
│   ├── certify_w8_phase2_cluster.c     # Fail-closed C11 cluster prover for w8 2BGA Phases 2-4
│   ├── certify_w8_phase5_cluster.c     # Fail-closed C11 cluster prover for w8 2BGA Phase 5
│   ├── verify_tkm_d_n2k_phasek.c       # Fail-closed C11 infinite-group N_2(K) prover (w = 1..22)
│   ├── verify_tkm_d_n2k_phasel.c       # Fail-closed depth-split C11 N_2(K) prover (w = 1..24)
│   └── qc_lab/                         # Pure-stdlib finite-group & pair-partition template library
├── scripts/
│   ├── verify_tkm_d_abelian_ceiling.py     # Exact F_2[Z^4] proof of abelian ceiling d <= 16
│   ├── analyze_tkm_d_semidirect.py         # Exact pi_1(K) involution-semidirect analysis
│   ├── verify_tkm_d_semidirect_ceiling.py  # Exact F_2[S] proof of conditional weight-18 ceiling
│   └── analyze_tkm_d_nilpotent.py          # Exact N_2(K) center & holonomy-breaking proof
├── data/
│   ├── codes_summary.csv               # All 144 exact-certified codes (CSV)
│   ├── codes_summary.json              # All 144 codes + Z/X logical witnesses + SHA-256 digests
│   ├── certificates/                   # All 22 exact-distance, 18 exactB, & prior-art/comparison JSONs
│   ├── matrices/                       # All 144 sparse parity-check matrices + automorphisms
│   └── qldpc/                          # Templates, structural theorems, N_2(K) LBs, pullbacks, regressions
└── figures/
    ├── qldpc_frontier_hero.png         # 2-panel frontier overview figure (2880x1620)
    └── make_hero_figure.py             # Reproducible matplotlib figure script
```

---

## Foundational Work & Acknowledgments

This work builds directly on open templates, constructions, and community benchmarks from:
- **S. Bravyi, A. W. Cross, J. M. Gambetta, D. Maslov, P. Rall, and T. J. Yoder**, *High-threshold and low-overhead fault-tolerant quantum memory*, Nature 627, 778–782 (2024) (IBM Gross code `[[144, 12, 12]]`).
- **T. Keller**, [`TimoKellerMath/quantum-error-correction`](https://github.com/TimoKellerMath/quantum-error-correction) (MIT License) — the four weight-6 pair-partition templates (`tkm_a`–`tkm_d`) and `exactB` independent distance prover (pinned commit `2a15e549f6f49b58a0dbcfe34f32d3c05534be18`).
- **K. Okada and K. Kasai**, *Paired-difference orthogonality for quantum LDPC codes*, arXiv:2607.14091 (2026).
- **H.-K. Lin and L. P. Pryadko**, *Quantum two-block group algebra codes*, Phys. Rev. A 109, 022421 (2024), and the two-block code archive.
- **N. P. Breuckmann and B. M. Terhal**, *Constructions and noise threshold of hyperbolic surface codes*, arXiv:1506.04029v2 (2015).
- **G. Lee**, [`gideonlsx/bicycle-race`](https://github.com/gideonlsx/bicycle-race) (arXiv:2610.13880, arXiv:2609.30069), **Z. Liang et al.** (PRX Quantum 2025), **J. N. Eberhardt and V. Steffan** (2024), **N. Aydin et al.** (arXiv:2606.17268), and **Symons** (arXiv:2511.13560).
- **Unitary Foundation qLDPC Challenge** ([`unitaryfoundation/qldpc-challenge`](https://github.com/unitaryfoundation/qldpc-challenge), checked through `f54d4345ed28268a3c8a2a0bc3f5c555fa783c76` on 2026-12-02) and **QECDB** ([`qecdb.org`](https://qecdb.org)).
