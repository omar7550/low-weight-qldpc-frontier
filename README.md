# Exact-Certified Low-Weight CSS qLDPC Codes (Check Weight ≤ 6 and ≤ 8)

![Exact-Certified Low-Weight CSS qLDPC Frontier](figures/qldpc_frontier_hero.png)

Self-contained matrices, exact distance certificates, structural theorem verifiers, and standalone C11 + Python verifiers for **98 newly exact-certified low-weight CSS quantum LDPC codes** across **75 distinct new `[[n, k, d]]` parameter triples** (plus 6 exact-certified published baselines/leaderboard codes, **104 certified codes total**):

1. **Check Weight ≤ 6 CSS Frontier (`n = 126..1890`, `d = 8..20`):**
   - **Phases B–F (orders `9..57`, complete census):** Complete census of group lifts across **all 282 finite groups of order 9 to 57** (every GAP SmallGroups isomorphism type, 1,128 `(template, group)` records: 2,957,745 lifts across all 184 groups of orders 9 to 47 in Phases B–C, 1,871,219 lift classes across all 65 groups of orders 48 to 52 in Phase D, 1,000,016 lift classes across all 18 groups of orders 53 to 55 in Phase E, and 986,255 lift classes across all 15 groups of orders 56 to 57 completed in Phase F — screen results, not certificates) of the four published `6 × 14` pair-partition templates (`tkm_a`–`tkm_d`). Yields **63 new exact-certified weight-6 CSS codes** spanning **40 new distinct `[[n, k, d]]` triples**, led at orders 9–57 by **`[[784, 112, 17]]`** over non-abelian `C7 : C8` (`k d² / n = 289/7 ≈ 41.29`, the unique screened `d ≥ 17` lift class through order 57), **`[[644, 92, 16]]`** (`36.57`), **`[[700, 100, 16]]`** (dominating `700-100-15`), **`[[742, 106, 16]]`** (dominating `742-106-15`), **`[[546, 78, 15]]`** (`32.14`), **`[[448, 64, 14]]`** (`28.00`), **`[[350, 50, 13]]`** (`24.14`), **`[[252, 36, 12]]`** (`20.57`), and **`[[168, 24, 10]]`** (`14.29`), plus independent exact distance confirmations of `[[196, 28, 10]]`, `[[700, 100, 15]]`, `[[938, 134, 16]]`, and T. Keller's `[[518, 74, 14]]`.
   - **Phases G–I (orders `58..135`, non-abelian metacyclic & 2-step nilpotent frontier + exact structural ceiling theorems):** Yields **6 further exact-certified weight-6 CSS codes** across **6 new distinct triples** (**69 new weight-6 lifts across 46 distinct triples total**):
     - **Phase G:** **`[[980, 140, 17]]`** (`C5 × D14`) and **`[[1008, 144, 17]]`** (`C9 :_-1 C8`), both `k d² / n = 289/7 ≈ 41.29`, accompanied by an exact symbolic proof over `F_2[Z^4]` that **every abelian lift of `tkm_d` of any order satisfies `d_Z ≤ 16`** (`d ≤ 16`).
     - **Phase H:** **`[[1120, 160, 18]]`** (`C10 :_-1 C8`), **`[[1232, 176, 18]]`** (`C11 :_-1 C8`), and **`[[1344, 192, 18]]`** (`C12 :_-1 C8`), all `k d² / n = 324/7 ≈ 46.29` (surpassing the prior weight-≤6 CSS board peak `codes/768-98-18.json` at `1323/32 = 41.3438`), accompanied by an exact symbolic proof over `S = Z^4 :_eps Z^4` (`eps = [-1, 1, 1, -1]`) of the conditional weight-18 involution-semidirect ceiling (`d_X ≤ 18` whenever the projected 10-term Laurent polynomial `P_X` is nonzero in `F_2[G^ab]`).
     - **Phase I:** **`[[1890, 270, 20]]`** over 2-step nilpotent `H(15,3;3)` (`k d² / n = 400/7 ≈ 57.14`, `+38.21%` above the prior weight-≤6 CSS board peak `1323/32 = 41.3438`), accompanied by an exact symbolic proof over the free 2-step nilpotent quotient `N_2(K)` that `Z(N_2(K)) = [N_2(K), N_2(K)] ≅ Z^3 ⊕ Z/2Z` and that any 2-step nilpotent lift with `[g_1, g_2] ≠ 1` simultaneously breaks both Phase H weight-18 universal ceiling words.
2. **CSS Check Weight ≤ 8 Frontier (`n = 112..196`, `d = 10..21`):** Two-block group-algebra screen across **all 791 finite groups of order 51 to 100**, yielding **29 new points on the CSS check-weight ≤ 8 reference frontier** (plus 4 reproduced published baselines), led by **`[[192, 16, 18]]`** (`k d² / n = 27.00`), **`[[192, 26, 14]]`** (`26.54`), **`[[180, 14, 18]]`** (`25.20`), **`[[192, 12, 20]]`** (`25.00`), **`[[128, 20, 12]]`** (`22.50`, highest `k d² / n` in its length range among all CSS weight ≤ 8 codes), **`[[196, 10, 21]]`** (`22.50`), and **`[[192, 8, 21]]`** (`18.38`). **Five codes** (`[[180, 14, 18]]`, `[[192, 12, 20]]`, `[[196, 10, 21]]`, `[[192, 8, 21]]`, `[[186, 6, 21]]`) have **no confirmed dominator of any check weight or code type** in QECDB or the comparison literature.

Every single code has **both `d_Z` and `d_X` proved exact** (`d_Z = d_X = d`) by two independent exhaustive runs (cluster branch-and-bound with machine-verified left-translation orbits and without symmetry; cross-checked by a second independent solver / T. Keller's `exactB`).

**Scope limitation (parameters only):** Codes in this repository are compared strictly by code parameters `[[n, k, d]]`, check weight, and `k d² / n`. No syndrome-extraction circuit, hardware layout, decoding algorithm, or circuit-level threshold performance is claimed.

---

## Quick Verification

Requirements: Python 3.9+ (standard library only) and a C11 compiler (`cc` / `gcc` / `clang`).

```bash
./verify.sh
```

This runs in ~5–15 seconds and:
1. Verifies `CHECKSUMS` (SHA-256 digests of every tracked file) and checks SHA-256 digests of all **104 parity-check matrix files** against the pinned certificates.
2. Independently recomputes over exact `GF(2)` for all 104 codes: qubit count `n`, exact check weight (`≤ 6` or `≤ 8`), exact CSS commutation `H_X H_Z^T = 0 (mod 2)`, exact `rank(H_X)`, `rank(H_Z)`, logical dimension `k`, automorphism invariance, and exact Z- and X-logical witness validity (`w(v) = d`, zero syndrome, non-stabilizer), plus verifies all Phase B–I raw exact-distance certificates and Phase E–I `exactB` cross-checks.
3. Re-runs all four exact symbolic structural theorem verifiers (`scripts/verify_tkm_d_abelian_ceiling.py`, `scripts/analyze_tkm_d_semidirect.py`, `scripts/verify_tkm_d_semidirect_ceiling.py`, `scripts/analyze_tkm_d_nilpotent.py`) and checks exact equality against the committed theorem JSON certificates.
4. Compiles both `src/certify_w6_cluster.c` and `src/certify_w6_phaseh_cluster.c` (`-O3 -std=c11 -Wall -Wextra -Werror`) and executes **live exact exhaustive C11 distance proofs** on six representative codes spanning both weight-6 and weight-8 (`[[168, 24, 10]]`, `[[252, 36, 12]]`, `[[350, 50, 13]]`, `[[112, 14, 12]]`, `[[128, 20, 12]]`, `[[120, 8, 15]]`), including live cross-prover checks between `certify_w6_cluster` and `certify_w6_phaseh_cluster`.

To live-prove any specific code from scratch (including `[[644, 92, 16]]`, `[[784, 112, 17]]`, `[[980, 140, 17]]`, `[[1120, 160, 18]]`, `[[1344, 192, 18]]`, `[[1890, 270, 20]]`, or `[[196, 10, 21]]`, or `--sym-mode 0` for a symmetry-free run):

```bash
python3 -O verify.py --code pp6_448_64_14_tkm_d_SG32_1 --sym-mode 1
python3 -O verify.py --code pp6_784_112_17_tkm_d_SG56_1 --sym-mode 1
python3 -O verify.py --code pp6_980_140_17_tkm_d_G70_2 --sym-mode 1
python3 -O verify.py --code pp6_1120_160_18_tkm_d_G80_2 --sym-mode 1
python3 -O verify.py --code pp6_1890_270_20_tkm_d_G135_1 --sym-mode 1
python3 -O verify.py --code new_196_10_21 --sym-mode 1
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

*Scope note (check weight ≤ 6, Phases B–C, orders `9..47`):* All comparisons above are strictly among CSS codes of **check weight ≤ 6** (weight-8 codes in QECDB dominate these parameters), and compare code parameters `[[n, k, d]]` and `k d² / n` only (no circuit-level or decoding performance is claimed). Across **all 39 new weight-6 codes** (30 distinct triples across orders `9..47`), every code is strictly new against every exact and upper-bound comparator in the 4,385-code CSS + 95-code non-CSS comparison set and QECDB weight ≤ 6 subset; against six estimate-status literature points (including one 2015 hyperbolic code `[[126, 44, ~4]]` whose literature-set classification is an estimate without an upper bound and which has `n' ≤ n, k' ≥ k` for 13 of the 15 earlier triples), novelty holds at nominal values only.

### 1b. Check Weight ≤ 6 Phase D Extension (Group Orders `48..52`, `n = 672..728`, `d = 16`)

- **Certified (`data/certificates/w6_phased_exact_distances.json`):** 18 entries with 5 parameter triples: `[[672,96,16]]` from 1 lift class of `tkm_d` over `SmallGroup(48,9)` `C2 x (C3 : C8)`, 1 lift class of `tkm_d` over `SmallGroup(48,24)` `C3 x (C8 : C2)`, 1 lift class of `tkm_d` over `SmallGroup(48,25)` `C3 x D16` and 1 lift class of `tkm_d` over `SmallGroup(48,47)` `C3 x ((C4 x C2) : C2)`; `[[686,98,16]]` from 2 lift classes of `tkm_d` over `SmallGroup(49,1)` `C49`; `[[700,100,16]]` from 9 lift classes of `tkm_d` over `SmallGroup(50,2)` `C50`; `[[714,102,16]]` from 1 lift class of `tkm_d` over `SmallGroup(51,1)` `C51`; `[[728,104,16]]` from 1 lift class of `tkm_d` over `SmallGroup(52,1)` `C13 : C4` and 1 lift class of `tkm_d` over `SmallGroup(52,2)` `C52`. `d_X = d_Z = d` for 18 of the 18 entries and `k = 2|G|` for 18 of them; `k d^2/n = 256/7`. Each entry was proved by two exhaustive runs of `src/certify_w6_cluster.c` (`sym_mode 1` and `sym_mode 0`), and `exactB` (T. Keller's program, pinned source) agrees in 144 of 144 runs.
- **`[[700,100,16]]` vs. board entry `700-100-15`:** Against the board entry `codes/700-100-15.json` at the pinned HEAD `38e1b95bb3a07abc587cdb1a9e6f0454bca92240` (2026-11-30T10:24:18Z): its submission fields give `d = 15` as an upper bound, and the board's certificate `certs/700-100-15.json` at the same commit gives `d = 15` with `d_exact = True` (verification level solver); our own prover runs (`sym_mode 1` and `sym_mode 0`) also confirm `d_X = d_Z = 15` for that entry. Equal `n` and `k`, and `d = 16 > 15`, so each of the 9 certified `[[700,100,16]]` entries strictly dominates it under either status (confirmed).
- **Comparison & scope (check weight ≤ 6 only):** 5 of the 5 triples are new against the exact and upper-bound points of the Phase C comparison set (4,385 CSS points of check weight ≤ 6, `n ≤ 800`, and with the board's 95 non-CSS stabilizer points) and of the fresh board pin (`unitaryfoundation/qldpc-challenge` at HEAD `38e1b95bb3a07abc587cdb1a9e6f0454bca92240`: 1,332 CSS and 95 stabilizer entries of check weight ≤ 6), including direct sums (confirmed; for the board pin the result is the same under the submission statuses of `codes/<slug>.json` and under the board's certificate tiers of `certs/<slug>.json`). `[[126,44,~4]]` is classified by the pinned literature set as an estimate (`d_method` `"published without a stated method"`), and under that classification it cannot be excluded as a summand of a dominating direct sum (possible or nominal); with the distance its authors report (`d = 4`, N. P. Breuckmann and B. M. Terhal, arXiv:1506.04029v2, Fig. 12(b) legend and Section III-D, not re-run here), no estimate or lower-bound point can be such a summand, and all 5 triples are new against all points of the comparison set. No QECDB class of check weight ≤ 6 (2,977 classes in the 2026-11-30T10:49:21Z snapshot) has equal parameters or is a confirmed or possible dominator of a triple (over every check weight, the smallest check weight of a confirmed dominator in QECDB is 8, e.g., `[[472,122,16]]`, and outside check weight ≤ 6 the weight-12 CSS code `[[372,130,16]]` dominates all 5 triples).

| code | `[[n,k,d]]` | template | group | generator values | `k d^2/n` | role | prover nodes, `sym_mode 1` | prover nodes, `sym_mode 0` | `exactB` runs, agree |
|---|---|---|---|---|---|---|---|---|---|
| `pp6_672_96_16_tkm_d_SG48_24` | `[[672,96,16]]` | `tkm_d` | `SmallGroup(48,24)` `C3 x (C8 : C2)` | `25, 28, 17, 35` | `256/7` | other lift class with `d*(48) = 16` | 639,924,222 | 19,035,568,109 | 8, True |
| `pp6_672_96_16_tkm_d_SG48_25` | `[[672,96,16]]` | `tkm_d` | `SmallGroup(48,25)` `C3 x D16` | `1, 6, 14, 27` | `256/7` | other lift class with `d*(48) = 16` | 850,440,859 | 19,166,131,590 | 8, True |
| `pp6_672_96_16_tkm_d_SG48_47` | `[[672,96,16]]` | `tkm_d` | `SmallGroup(48,47)` `C3 x ((C4 x C2) : C2)` | `8, 13, 6, 25` | `256/7` | other lift class with `d*(48) = 16` | 640,926,014 | 18,941,454,542 | 8, True |
| `pp6_672_96_16_tkm_d_SG48_9` | `[[672,96,16]]` | `tkm_d` | `SmallGroup(48,9)` `C2 x (C3 : C8)` | `1, 14, 39, 21` | `256/7` | representative of `d*(48) = 16` | 670,869,912 | 19,023,498,170 | 8, True |
| `pp6_686_98_16_tkm_d_SG49_1` | `[[686,98,16]]` | `tkm_d` | `SmallGroup(49,1)` `C49` | `1, 14, 45, 43` | `256/7` | representative of `d*(49) = 16` | 735,540,719 | 19,441,152,844 | 8, True |
| `pp6_686_98_16_tkm_d_SG49_1_1` | `[[686,98,16]]` | `tkm_d` | `SmallGroup(49,1)` `C49` | `1, 38, 34, 45` | `256/7` | other lift class with `d*(49) = 16` | 744,714,534 | 19,337,309,428 | 8, True |
| `pp6_700_100_16_tkm_d_SG50_2` | `[[700,100,16]]` | `tkm_d` | `SmallGroup(50,2)` `C50` | `2, 8, 28, 47` | `256/7` | representative of `d*(50) = 16` | 703,136,312 | 19,858,791,897 | 8, True |
| `pp6_700_100_16_tkm_d_SG50_2_1` | `[[700,100,16]]` | `tkm_d` | `SmallGroup(50,2)` `C50` | `2, 24, 43, 7` | `256/7` | other lift class with `d*(50) = 16` | 643,198,618 | 19,691,432,182 | 8, True |
| `pp6_700_100_16_tkm_d_SG50_2_2` | `[[700,100,16]]` | `tkm_d` | `SmallGroup(50,2)` `C50` | `2, 38, 13, 29` | `256/7` | other lift class with `d*(50) = 16` | 735,533,398 | 19,873,920,937 | 8, True |
| `pp6_700_100_16_tkm_d_SG50_2_3` | `[[700,100,16]]` | `tkm_d` | `SmallGroup(50,2)` `C50` | `3, 4, 36, 28` | `256/7` | other lift class with `d*(50) = 16` | 683,845,026 | 19,621,867,720 | 8, True |
| `pp6_700_100_16_tkm_d_SG50_2_4` | `[[700,100,16]]` | `tkm_d` | `SmallGroup(50,2)` `C50` | `3, 16, 37, 33` | `256/7` | other lift class with `d*(50) = 16` | 672,687,517 | 19,704,330,084 | 8, True |
| `pp6_700_100_16_tkm_d_SG50_2_5` | `[[700,100,16]]` | `tkm_d` | `SmallGroup(50,2)` `C50` | `4, 27, 42, 26` | `256/7` | other lift class with `d*(50) = 16` | 733,926,874 | 19,792,325,220 | 8, True |
| `pp6_700_100_16_tkm_d_SG50_2_6` | `[[700,100,16]]` | `tkm_d` | `SmallGroup(50,2)` `C50` | `4, 32, 28, 38` | `256/7` | other lift class with `d*(50) = 16` | 744,672,020 | 19,767,883,951 | 8, True |
| `pp6_700_100_16_tkm_d_SG50_2_7` | `[[700,100,16]]` | `tkm_d` | `SmallGroup(50,2)` `C50` | `5, 11, 25, 14` | `256/7` | other lift class with `d*(50) = 16` | 742,414,188 | 19,767,217,849 | 8, True |
| `pp6_700_100_16_tkm_d_SG50_2_8` | `[[700,100,16]]` | `tkm_d` | `SmallGroup(50,2)` `C50` | `5, 12, 37, 33` | `256/7` | other lift class with `d*(50) = 16` | 742,045,487 | 19,777,816,909 | 8, True |
| `pp6_714_102_16_tkm_d_SG51_1` | `[[714,102,16]]` | `tkm_d` | `SmallGroup(51,1)` `C51` | `2, 8, 35, 46` | `256/7` | representative of `d*(51) = 16` | 667,682,350 | 19,946,719,527 | 8, True |
| `pp6_728_104_16_tkm_d_SG52_1` | `[[728,104,16]]` | `tkm_d` | `SmallGroup(52,1)` `C13 : C4` | `1, 6, 31, 5` | `256/7` | non-abelian lift with `d*(52) = 16` | 640,869,622 | 20,555,175,847 | 8, True |
| `pp6_728_104_16_tkm_d_SG52_2` | `[[728,104,16]]` | `tkm_d` | `SmallGroup(52,2)` `C52` | `1, 9, 51, 39` | `256/7` | representative of `d*(52) = 16` | 666,291,767 | 20,190,137,215 | 8, True |

*Nodes: both sectors together. `exactB` runs per entry: both sides at `W = d - 1` (expected: no nontrivial logical) and `W = d` (expected: a nontrivial logical), with the translation group (72 runs) and with no symmetry (72 runs); all `agree = True`. Entries with the same parameter triple are distinct `Aut(G)`-classes of lifts; whether some of them are isomorphic codes was not decided.*

**Phase D census summary (screen results at `dcap = 20`, not certified; every lift class of the four templates over every group of orders `48..52`):**

| order | `n` | groups (with all four records) | lift classes | `d*` | `tkm_a` | `tkm_b` | `tkm_c` | `tkm_d` | best abelian / non-abelian | lift classes with `d*` | attained by | lift classes with `d >= 17` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48 | 672 | 52 (52) | 777,390 | **16** | 15 | 15 | 14 | 16 | 15 / 16 | 4 | 1 of `tkm_d` over `SmallGroup(48,9)` `C2 x (C3 : C8)`; 1 of `tkm_d` over `SmallGroup(48,24)` `C3 x (C8 : C2)`; 1 of `tkm_d` over `SmallGroup(48,25)` `C3 x D16`; 1 of `tkm_d` over `SmallGroup(48,47)` `C3 x ((C4 x C2) : C2)` | 0 |
| 49 | 686 | 2 (2) | 148,600 | **16** | 13 | 14 | 14 | 16 | 16 / - | 2 | 2 of `tkm_d` over `SmallGroup(49,1)` `C49` | 0 |
| 50 | 700 | 5 (5) | 332,258 | **16** | 14 | 14 | 14 | 16 | 16 / 15 | 9 | 9 of `tkm_d` over `SmallGroup(50,2)` `C50` | 0 |
| 51 | 714 | 1 (1) | 220,773 | **16** | 13 | 14 | 14 | 16 | 16 / - | 11 | 11 of `tkm_d` over `SmallGroup(51,1)` `C51` | 0 |
| 52 | 728 | 5 (5) | 392,198 | **16** | 15 | 14 | 14 | 16 | 16 / 16 | 35 | 1 of `tkm_d` over `SmallGroup(52,1)` `C13 : C4`; 32 of `tkm_d` over `SmallGroup(52,2)` `C52`; 2 of `tkm_d` over `SmallGroup(52,5)` `C26 x C2` | 0 |

*`d*`: the largest screened `d` at the order (a search result, not a certificate); certified are only the entries of `w6_phased_exact_distances.json` (and of the Phase B, Phase C, and Phase E certificates). Lift classes with `d >= 17` at the orders with a complete census (`9..52`): 0. At order 48, the best screened non-abelian lift (`16`) exceeds the best abelian lift (`15`).*

### 1c. Check Weight ≤ 6 Phase E Extension (Group Orders `53..57`, `n = 742..784`, `d = 16..17`)

- **Certified (`data/certificates/w6_phasee_exact_distances.json`, `data/certificates/w6_phasee_crosscheck_exactB.json`):** 5 entries with 4 parameter triples: `[[742,106,16]]` from 1 lift class of `tkm_d` over `SmallGroup(53,1)` `C53`; `[[756,108,16]]` from 1 lift class of `tkm_d` over `SmallGroup(54,2)` `C54` and 1 lift class of `tkm_d` over `SmallGroup(54,4)` `C9 x S3`; `[[770,110,16]]` from 1 lift class of `tkm_d` over `SmallGroup(55,2)` `C55`; `[[784,112,17]]` from 1 lift class of `tkm_d` over `SmallGroup(56,1)` `C7 : C8`. `d_X = d_Z = d` for 5 of the 5 entries and `k = 2|G|` for 5 of them; `k d^2/n = 256/7` and `289/7` (`≈ 41.29`, the first distance-17 code of this series). Each entry was proved by two exhaustive runs of `src/certify_w6_cluster.c` (`sym_mode 1` and `sym_mode 0`), and `exactB` (T. Keller's program, pinned source) agrees in 40 of 40 runs.
- **Same `n` and `k`, larger `d` (`[[742,106,16]]` vs. `[[742,106,15]]`):** `[[742,106,16]]` strictly dominates `[[742,106,15]]` of the comparison set (snapshot source board `codes/742-106-15.json` (exact), snapshot source keller `pair-partition-and-two-block-codes/742-106-15/definition.json` (exact), and fresh board pin `codes/742-106-15.json` (submission exact, certificate exact); our own prover runs `sym_mode 1` and `sym_mode 0` also confirm `d_X = d_Z = 15` for it): equal `n` and `k`, `d = 16 > 15` (confirmed).
- **Comparison & scope (check weight ≤ 6 only):** 4 of the 4 triples are new against the exact and upper-bound points of Phase C's comparison set (CSS, and with the board's non-CSS points) and of the fresh board pin (`unitaryfoundation/qldpc-challenge` at HEAD `5d97ac8bf687299611d3b431311572451057dce9`, 2026-11-30T15:18:33Z: 1,342 CSS and 95 stabilizer entries of check weight ≤ 6), including direct sums (confirmed; for the board pin the result is the same under the submission statuses and under the board's certificate tiers). `[[126,44,~4]]` and `[[480,24,~8]]` are classified as estimates in the pinned literature set, and under that classification they cannot be excluded as summands of a dominating direct sum (possible or nominal); with the distance `d = 4` that the authors of `[[126,44,~4]]` report (N. P. Breuckmann and B. M. Terhal, arXiv:1506.04029v2, Fig. 12(b) legend and Section III-D, not re-run here), no estimate or lower-bound point can be such a summand, and all 4 triples are new against all points of the comparison set. No QECDB class of check weight ≤ 6 (2,977 classes in the 2026-11-30T10:49:21Z snapshot) has equal parameters or is a confirmed or possible dominator of a triple (over every check weight, the smallest check weight of a confirmed dominator in QECDB is 8, e.g., `[[472,122,16]]` for the `d = 16` triples and `[[568,146,18]]` for `[[784,112,17]]`; outside check weight ≤ 6, the weight-12 CSS code `[[372,130,16]]` dominates 3 of the 4 triples).
- **Distance ≥ 17 (screen results, not certificates):** The census is complete for every group of order 9 to 55 (267 groups and 1,068 `(template, group)` records, counting the 27 records whose enumeration found no surjective lift and the 31 excluded by the rank bound); no lift class of orders 9 to 55 has screened distance ≥ 17 (largest screened `d`: 16). **The census of orders 56 and 57 is not complete** (`SmallGroup(56,2) = C56` and `SmallGroup(57,2) = C57` not screened); in the screened groups of order 56, one lift class has screened distance ≥ 17 (`tkm_d` over `SmallGroup(56,1)` `C7 : C8`, `d = 17`, certified above), so 56 is the least order from 9 on with a screened lift of distance ≥ 17.

| code | `[[n,k,d]]` | template | group | generator values | `k d^2/n` | role | exhausted nodes (`w < d`), `sym_mode 1` | exhausted nodes (`w < d`), `sym_mode 0` | `exactB` runs, agree |
|---|---|---|---|---|---|---|---|---|---|
| `pp6_742_106_16_tkm_d_SG53_1` | `[[742,106,16]]` | `tkm_d` | `SmallGroup(53,1)` `C53` | `1, 3, 18, 29` | `256/7` | representative of `d*(53) = 16` | 622,302,039 | 20,178,917,809 | 8, True |
| `pp6_756_108_16_tkm_d_SG54_2` | `[[756,108,16]]` | `tkm_d` | `SmallGroup(54,2)` `C54` | `1, 2, 12, 16` | `256/7` | representative of `d*(54) = 16` | 621,433,738 | 21,057,420,341 | 8, True |
| `pp6_756_108_16_tkm_d_SG54_4` | `[[756,108,16]]` | `tkm_d` | `SmallGroup(54,4)` `C9 x S3` | `1, 12, 14, 7` | `256/7` | non-abelian lift with `d*(54) = 16` | 621,918,900 | 21,277,353,431 | 8, True |
| `pp6_770_110_16_tkm_d_SG55_2` | `[[770,110,16]]` | `tkm_d` | `SmallGroup(55,2)` `C55` | `1, 2, 9, 26` | `256/7` | representative of `d*(55) = 16` | 622,712,339 | 21,237,170,425 | 8, True |
| `pp6_784_112_17_tkm_d_SG56_1` | `[[784,112,17]]` | `tkm_d` | `SmallGroup(56,1)` `C7 : C8` | `1, 9, 25, 38` | `289/7` | screened `d = 17` at order 56 (order census incomplete) | 2,276,182,424 | 77,788,808,752 | 8, True |

*Nodes: both sectors together for the exhausted levels `w = 1..d - 1` (total committed run nodes including level `w = d` are recorded in `data/certificates/w6_phasee_exact_distances.json`). `exactB` runs per entry: both sides at `W = d - 1` and `W = d`, with translation symmetry (20 runs) and without symmetry (20 runs); all `agree = True`. Entries with the same parameter triple are distinct `Aut(G)`-classes of lifts; whether they are isomorphic codes was not decided.*

**Phase E census summary (screen results at `dcap = 20`, not certified; orders `53..55` complete, orders `56..57` incomplete):**

| order | `n` | groups (with all four records) | lift classes | `d*` | `tkm_a` | `tkm_b` | `tkm_c` | `tkm_d` | best abelian / non-abelian | lift classes with `d*` | attained by | lift classes with `d >= 17` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 53 | 742 | 1 (1) | 160,329 | **16** | 13 | 14 | 14 | 16 | 16 / - | 27 | 27 of `tkm_d` over `SmallGroup(53,1)` `C53` | 0 |
| 54 | 756 | 15 (15) | 598,594 | **16** | 14 | 14 | 14 | 16 | 16 / 16 | 159 | 110 of `tkm_d` over `SmallGroup(54,2)` `C54`; 16 over `SmallGroup(54,4)` `C9 x S3`; 31 over `SmallGroup(54,9)` `C18 x C3`; 1 over `SmallGroup(54,12)` `C3 x C3 x S3`; 1 over `SmallGroup(54,15)` `C6 x C3 x C3` | 0 |
| 55 | 770 | 2 (2) | 241,093 | **16** | 13 | 14 | 14 | 16 | 16 / 13 | 127 | 127 of `tkm_d` over `SmallGroup(55,2)` `C55` | 0 |
| 56 | 784 | 13 (12) | 278,504 (incomplete) | - | - | - | - | - | - | - | - | - |
| 57 | 798 | 2 (1) | 140 (incomplete) | - | - | - | - | - | - | - | - | - |

*`d*`: the largest screened `d` at the order (screen result, not a certificate). Phase E left orders 56 and 57 incomplete (`SmallGroup(56,2) = C56` and `SmallGroup(57,2) = C57` not screened); Phase F below completes both groups.*

### 1d. Check Weight ≤ 6 Phase F Extension (Complete Census of Orders `56..57` and `[[798,114,16]]`)

- **Certified (`data/certificates/w6_phasef_exact_distances.json`, `data/certificates/w6_phasef_crosscheck_exactB.json`):** 1 entry with 1 parameter triple: **`[[798,114,16]]`** from 1 lift class of `tkm_d` over `SmallGroup(57,2)` `C57` (`d_X = d_Z = 16`, `k = 2|G| = 114`, `k d^2/n = 256/7`). Proved by two exhaustive runs of `src/certify_w6_cluster.c` (`sym_mode 1` and `sym_mode 0`), and `exactB` (T. Keller's program, pinned source) agrees in 8 of 8 runs. (`pp6_784_112_17_tkm_d_SG56_1` was already certified in Phase E and is not re-proved here.)
- **Comparison & scope (check weight ≤ 6 only):** `[[798,114,16]]` is new against the exact and upper-bound points of Phase C's comparison set (4,385 CSS points of check weight ≤ 6, `n ≤ 800`, and with the board's 95 non-CSS points) and of the fresh board pin (`unitaryfoundation/qldpc-challenge` at HEAD `43875887d1a48bf4269c63d74020e684a57dd21f`, 2026-12-01T02:28:26Z: 1,364 CSS and 96 stabilizer entries of check weight ≤ 6), including direct sums (confirmed under both submission statuses and certificate tiers; 44 dominated, 1,416 not comparable, 0 equal or dominating). Its `k d^2/n = 256/7` equals that of our own merged board entry `[[644,92,16]]` (`codes/644-92-16.json`, upper bound in submission, exact in certificate tier). Under the pinned literature set's estimate classification, `[[126,44,~4]]` cannot be excluded as a summand of a dominating direct sum (possible or nominal); with the authors' reported distances (`[[126,44,~4]]` `d = 4`, `[[480,24,~8]]` `d = 8` UB, not re-run here), no estimate or lower-bound point can be such a summand, and `[[798,114,16]]` is new against all points of the comparison set. No QECDB class of check weight ≤ 6 (2,977 classes) has equal parameters or is a confirmed or possible dominator (over every check weight, the smallest check weight of a confirmed dominator in QECDB is 8, e.g., `[[472,122,16]]`; outside check weight ≤ 6, the weight-12 CSS code `[[372,130,16]]` dominates it).
- **Complete census for orders `9..57` (screen results at `dcap = 20`, not certificates):** With `SmallGroup(56,2) = C56` (384,000 lift classes of `tkm_d`, max screened `d = 16`; 6,384 each for `tkm_a`/`b`/`c`, max `13`/`14`/`14`) and `SmallGroup(57,2) = C57` (289,600 lift classes of `tkm_d`, max screened `d = 16`; 4,953 each for `tkm_a`/`b`/`c`, max `13`/`14`/`14`) finished, the census now covers **all 282 finite groups of order 9 to 57** (1,128 `(template, group)` records, counting 27 with no surjective lift and 31 excluded by the rank bound). No further lift class over orders 56 or 57 has screened `d ≥ 17`, so **`[[784,112,17]]` over `SmallGroup(56,1)` `C7 : C8` is the only lift class with screened distance `d ≥ 17` across all orders 9 to 57**.

| code | `[[n,k,d]]` | template | group | generator values | `k d^2/n` | role | exhausted nodes (`w < d`), `sym_mode 1` | exhausted nodes (`w < d`), `sym_mode 0` | `exactB` runs, agree |
|---|---|---|---|---|---|---|---|---|---|
| `pp6_798_114_16_tkm_d_SG57_2` | `[[798,114,16]]` | `tkm_d` | `SmallGroup(57,2)` `C57` | `1, 2, 34, 36` | `256/7` | representative of `d*(57) = 16` | 621,391,891 | 21,864,631,575 | 8, True |

**Complete orders `56..57` census summary (screen results at `dcap = 20`, not certified; combining Phase E and Phase F):**

| order | `n` | groups (with all four records) | lift classes | `d*` | `tkm_a` | `tkm_b` | `tkm_c` | `tkm_d` | best abelian / non-abelian | lift classes with `d*` | attained by | lift classes with `d >= 17` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 56 | 784 | 13 (13) | 681,656 | **17** | 15 | 14 | 14 | 17 | 16 / 17 | 1 | 1 of `tkm_d` over `SmallGroup(56,1)` `C7 : C8` | 1 |
| 57 | 798 | 2 (2) | 304,599 | **16** | 13 | 14 | 14 | 16 | 16 / 12 | 327 | 327 of `tkm_d` over `SmallGroup(57,2)` `C57` | 0 |

### 1e. Check Weight ≤ 6 Phase G Extension (Orders `58..72`, `d = 17` Non-Abelian Frontier & Abelian Ceiling Theorem)

- **Certified (`data/certificates/w6_phaseg_exact_distances.json`, `data/certificates/w6_phaseg_crosscheck_exactB.json`, `data/certificates/w6_phaseg_comparison.json`, note [`docs/qldpc_w6_phaseg_note.md`](docs/qldpc_w6_phaseg_note.md)):** 2 entries with 2 parameter triples: **`[[980,140,17]]`** (`tkm_d` over `C5 x D14`, `G70,2`) and **`[[1008,144,17]]`** (`tkm_d` over `C9 :_-1 C8`, `G72,1`). Both have check weight `≤ 6`, `d_X = d_Z = 17`, `k = 2|G|`, and exact `k d^2/n = 289/7` (`≈ 41.29`). Each entry was proved twice by `src/certify_w6_cluster.c` (`sym_mode 1` and `sym_mode 0`), and independent `exactB` agrees in 8 of 8 runs (`all_agree = True`).
- **Abelian structural ceiling theorem (`scripts/verify_tkm_d_abelian_ceiling.py`, `data/qldpc/w6_phaseg/tkm_d_abelian_ceiling.json`):** Exact symbolic verification over `F_2[Z^4]` constructs an explicit 16-qubit vector `c ∈ ker(H_X(Z^4))` (touching 19 X-checks, all of degree 2) whose base-template augmentation has support `[0, 3, 6, 7, 8, 9, 11, 13]` outside `rowspace(H_Z(1))`, proving **`d_Z ≤ 16` (hence `d ≤ 16`) for every finite abelian group `G` and every abelian lift of `tkm_d` of any order**. Non-abelian lifts breaking at least one of its 4 commutator cycle holonomies are mathematically required to reach `d ≥ 17` on `tkm_d`.
- **Comparison & scope (check weight ≤ 6 only):** Against board pin `2e4adbc7024ae4f509cb4abd66334cbd9539ee09` (`2026-12-02T00:29:21Z`, 1,378 CSS and 107 stabilizer entries of check weight ≤ 6) and QECDB weight ≤ 6, both certified triples have 0 equal or dominating entries (under both submission statuses and certificate tiers, including direct sums).

| code | `[[n,k,d]]` | template | group | generator values | `k d^2/n` | exhausted nodes (`sym_mode 1`) | exhausted nodes (`sym_mode 0`) | `exactB` runs, agree |
|---|---|---|---|---|---|---|---|---|
| `pp6_980_140_17_tkm_d_G70_2` | `[[980,140,17]]` | `tkm_d` | `C5 x D14 (G70,2)` | `1, 21, 4, 43` | `289/7` | 2,253,361,293 | 93,350,653,521 | 4, True |
| `pp6_1008_144_17_tkm_d_G72_1` | `[[1008,144,17]]` | `tkm_d` | `C9 :_-1 C8 (G72,1)` | `9, 1, 25, 63` | `289/7` | 2,252,255,939 | 97,747,159,389 | 4, True |

### 1f. Check Weight ≤ 6 Phase H Extension (Orders `80..96`, `d = 18` Frontier & Conditional Involution-Semidirect Ceiling)

- **Certified (`data/certificates/w6_phaseh_exact_distances.json`, `data/certificates/w6_phaseh_crosscheck_exactB.json`, `data/certificates/w6_phaseh_comparison.json`, note [`docs/qldpc_w6_phaseh_note.md`](docs/qldpc_w6_phaseh_note.md)):** 3 entries with 3 parameter triples: **`[[1120,160,18]]`** (`C10 :_-1 C8`, `G80,2`), **`[[1232,176,18]]`** (`C11 :_-1 C8`, `G88,1`), and **`[[1344,192,18]]`** (`C12 :_-1 C8`, `G96,1`). Every entry has check weight `≤ 6`, `d_X = d_Z = 18`, `k = 2|G|`, and exact `k d^2/n = 324/7` (`≈ 46.29`), surpassing the prior weight-≤6 CSS board peak `codes/768-98-18.json` (`1323/32 = 41.3438`). Each entry was proved twice by `src/certify_w6_phaseh_cluster.c` (`sym_mode 1` and `sym_mode 0`), and independent `exactB` agrees in 12 of 12 runs (`all_agree = True`).
- **Involution-semidirect structure & conditional ceiling (`scripts/analyze_tkm_d_semidirect.py`, `scripts/verify_tkm_d_semidirect_ceiling.py`, `data/qldpc/w6_phaseh/tkm_d_semidirect_{analysis,ceiling}.json`):** Exact symbolic verification proves all 3 relators of `pi_1(K)` vanish identically for `eps = [-1, 1, 1, -1]` over `Z :_-1 Z` (while breaking all 4 Phase G commutator holonomies simultaneously), and constructs explicit weight-18 universal Z- and X-codewords `c_Z, c_X ∈ F_2[S]^14` over `S = Z^4 :_eps Z^4` (each touching 22 degree-2 checks) with a nonzero 10-term Laurent overlap polynomial `P_X = <z16_abelian, pi_V(c_X)> ∈ F_2[Z^4]`, proving `d_X ≤ 18` (`d ≤ 18`) for every finite involution-semidirect lift in this family whose abelianization pushforward satisfies `pi_ab_*(P_X) ≠ 0` in `F_2[G^ab]`.
- **Comparison & scope (check weight ≤ 6 only):** Against board pin `719d99facf6f7115411b48eecb2f3a87ac0b70b3` (`2026-12-02T02:48:50Z`, 1,378 CSS and 107 stabilizer entries of check weight ≤ 6) and QECDB weight ≤ 6, all 3 triples have 0 equal or dominating entries (including direct sums) and achieve `above (confirmed)` earned-tier `k d^2/n`.

| code | `[[n,k,d]]` | `d_Z / d_X` | group | generator values | `k d^2/n` | exhausted nodes (`sym_mode 1`) | exhausted nodes (`sym_mode 0`) | `exactB` runs, agree |
|---|---|---|---|---|---|---|---|---|
| `pp6_1120_160_18_tkm_d_G80_2` | `[[1120,160,18]]` | `18 / 18` | `C10 :_-1 C8 (G80,2)` | `39, 62, 61, 59` | `324/7` (`46.2857`) | 42,516,501 | 2,272,870,293 | 4, True |
| `pp6_1232_176_18_tkm_d_G88_1` | `[[1232,176,18]]` | `18 / 18` | `C11 :_-1 C8 (G88,1)` | `78, 52, 67, 37` | `324/7` (`46.2857`) | 39,041,396 | 2,318,350,158 | 4, True |
| `pp6_1344_192_18_tkm_d_G96_1` | `[[1344,192,18]]` | `18 / 18` | `C12 :_-1 C8 (G96,1)` | `19, 74, 7, 94` | `324/7` (`46.2857`) | 36,072,409 | 2,317,750,249 | 4, True |

### 1g. Check Weight ≤ 6 Phase I Extension (2-Step Nilpotent `[[1890,270,20]]` & `N_2(K)` Center Theorem)

- **Certified (`data/certificates/w6_phasei_exact_distances.json`, `data/certificates/w6_phasei_crosscheck_exactB.json`, `data/certificates/w6_phasei_comparison.json`, note [`docs/qldpc_w6_phasei_note.md`](docs/qldpc_w6_phasei_note.md)):** 1 flagship entry: **`[[1890,270,20]]`** (`tkm_d` over 2-step nilpotent Heisenberg-type group `H(15,3;3)`, `G135,1`, `|G| = 135`). Check weight `≤ 6`, `d_X = d_Z = 20`, `k = 2|G| = 270`, and exact **`k d^2/n = 400/7` (`≈ 57.1429`, `+38.21%` above the prior weight-≤6 CSS board peak `1323/32 = 41.3438`)**. Proved twice by `src/certify_w6_phaseh_cluster.c` (`sym_mode 1` and `sym_mode 0`), and independent `exactB` agrees in 4 of 4 runs (`all_agree = True`).
- **Free 2-step nilpotent `N_2(K)` center theorem (`scripts/analyze_tkm_d_nilpotent.py`, `data/qldpc/w6_phasei/tkm_d_nilpotent_analysis.json`):** Exact symbolic Smith Normal Form verification proves `Z(N_2(K)) = [N_2(K), N_2(K)] ≅ Z^3 ⊕ Z/2Z`, that all 4 Phase G commutator holonomies are nonzero in `Z(N_2(K))`, and that both Phase H weight-18 universal ceiling words `c_Z` and `c_X` have exact central holonomies `±w_{12}, ±4 w_{12}` depending purely on `w_{12} = [g_1, g_2]`, proving that every 2-step nilpotent lift with `[g_1, g_2] ≠ 1` breaks both Phase H weight-18 universal ceiling words simultaneously.
- **Comparison & scope (check weight ≤ 6 only):** Against board pin `719d99facf6f7115411b48eecb2f3a87ac0b70b3` (`2026-12-02T02:48:50Z`), `[[1890,270,20]]` has 0 equal or dominating weight-≤6 entries on the board (including direct sums), achieves `above (confirmed)` earned-tier `k d^2/n` over all weight-≤6 CSS codes (`n' ≤ 1890`), and has 0 equal, confirmed, or possible dominators in QECDB across all weights.

| code | `[[n,k,d]]` | `d_Z / d_X` | group | generator values | `k d^2/n` | exhausted nodes (`sym_mode 1`) | exhausted nodes (`sym_mode 0`) | `exactB` runs, agree |
|---|---|---|---|---|---|---|---|---|
| `pp6_1890_270_20_tkm_d_G135_1` | `[[1890,270,20]]` | `20 / 20` | `H(15,3;3) (G135,1)` | `90, 9, 84, 109` | `400/7` (`57.1429`) | 258,527,258 | 21,993,578,910 | 4, True |

### 2. Selected CSS Check Weight ≤ 8 Frontier Codes (`n = 112..196`)

| Code | Group `G` (GAP `SmallGroup`) | `k d² / n` | Exact `d_Z / d_X` | Generalized Bicycle Polynomials / Standing |
| :--- | :--- | :---: | :---: | :--- |
| **`[[192, 16, 18]]`** | `C_24 × C_4` `(96, 46)` | **27.00** | `18 / 18` | Highest `k d² / n` among our 29 weight-8 CSS codes; beats `[[196, 16, 17]]` |
| **`[[192, 26, 14]]`** | `C_3 × ((C_4 × C_2^2) : C_2)` `(96, 168)` | **26.54** | `14 / 14` | Non-abelian; beats exact `[[192, 26, 12]]` (Symons 2025) |
| **`[[180, 14, 18]]`** ★ | `C_30 × C_3` `(90, 10)` | **25.20** | `18 / 18` | **No confirmed dominator at any weight or code type** |
| **`[[192, 12, 20]]`** ★ | `C_24 × C_4` `(96, 46)` | **25.00** | `20 / 20` | **No confirmed dominator at any weight or code type** |
| **`[[168, 12, 18]]`** | `C_42 × C_2` `(84, 15)` | **23.14** | `18 / 18` | Strictly dominates `[[168, 12, 17]]` and `[[180, 12, 18]]` |
| **`[[128, 20, 12]]`** | `(C_8 : C_2) : C_4` `(64, 86)` | **22.50** | `12 / 12` | Non-abelian; **highest `k d² / n` for `n ≤ 128`** among CSS weight ≤ 8 |
| **`[[196, 10, 21]]`** ★ | `C_98` `(98, 2)` | **22.50** | `21 / 21` | **No confirmed dominator at any weight**; `a(x)=1+x^50+x^51+x^89`, `b(x)=1+x^12+x^34+x^52` |
| **`[[192, 8, 21]]`** ★ | `C_96` `(96, 2)` | **18.38** | `21 / 21` | **No confirmed dominator at any weight**; `a(x)=1+x^33+x^37+x^64`, `b(x)=1+x+x^15+x^40` |
| **`[[186, 6, 21]]`** ★ | `C_93` `(93, 2)` | **14.23** | `21 / 21` | **No confirmed dominator at any weight**; `a(x)=1+x^31+x^34+x^63`, `b(x)=1+x^37+x^76+x^84` |
| **`[[120, 8, 15]]`** | `C_60` `(60, 4)` | **15.00** | `15 / 15` | Dominates exact `[[126, 8, 15]]` (Aydin et al.); `a(x)=1+x^7+x^16+x^45`, `b(x)=1+x+x^40+x^57` |

*Scope note (CSS check weight ≤ 8):* These 29 codes are new Pareto-frontier points among the **7,029 reference CSS codes of check weight ≤ 8 and `n ≤ 200`** (checked against QECDB `36,772`-record snapshot, Bicycle Race literature v8, and the live Unitary Foundation qLDPC Challenge leaderboard through commit `aed6bc66` on 2026-11-30; nominal-only against 7 entries without distance upper bounds). They are **not** 29 unconstrained `k d² / n` score records: only `[[128, 20, 12]]` holds the highest `k d² / n` for its length range (and `[[112, 14, 12]]` among certified-only comparators). Beyond CSS weight 8, 24 of the 29 have a confirmed dominator among heavier or non-CSS codes (including two dominated by the non-CSS weight-8 `[[148, 39, 12]]`), while the **five ★ codes above have no confirmed dominator of any check weight or code type**. Within our own 29 weight-8 codes, `[[180, 6, 20]]` is dominated by `[[176, 6, 20]]` and `[[180, 8, 20]]`.

Full parameters, group descriptions, SHA-256 digests, and Z/X witnesses for all 104 codes are in [`data/codes_summary.csv`](data/codes_summary.csv) and [`data/codes_summary.json`](data/codes_summary.json).

---

## Repository Layout

```text
.
├── README.md
├── LICENSE
├── CHECKSUMS                           # SHA-256 manifest of all tracked repository files
├── verify.sh                           # One-command exact verifier + theorem checks + live C11 proofs
├── verify.py                           # Zero-dependency stdlib GF(2) + witness + theorem + C11 harness
├── docs/
│   ├── qldpc_w6_phaseg_note.md         # Phase G research note (orders 58-72 & abelian ceiling)
│   ├── qldpc_w6_phaseh_note.md         # Phase H research note (d=18 frontier & semidirect ceiling)
│   └── qldpc_w6_phasei_note.md         # Phase I research note ([[1890,270,20]] & N_2(K) theorem)
├── src/
│   ├── certify_w6_cluster.c            # Exact C11 cluster branch-and-bound prover (n <= 1024)
│   ├── certify_w6_phaseh_cluster.c     # Exact C11 cluster prover w/ XOR unit prop + stab-majority (n <= 2048)
│   └── qc_lab/                         # Pure-stdlib finite-group & pair-partition template library
├── scripts/
│   ├── verify_tkm_d_abelian_ceiling.py     # Exact F_2[Z^4] proof of abelian ceiling d <= 16
│   ├── analyze_tkm_d_semidirect.py         # Exact pi_1(K) involution-semidirect analysis
│   ├── verify_tkm_d_semidirect_ceiling.py  # Exact F_2[S] proof of conditional weight-18 ceiling
│   └── analyze_tkm_d_nilpotent.py          # Exact N_2(K) center & holonomy-breaking proof
├── data/
│   ├── codes_summary.csv               # All 104 exact-certified codes (CSV)
│   ├── codes_summary.json              # All 104 codes + Z/X logical witnesses + SHA-256 digests
│   ├── certificates/                   # Raw exact-distance, exactB, & comparison JSONs (Phases B-I + w8)
│   ├── matrices/                       # All 104 sparse parity-check matrices + automorphisms
│   └── qldpc/                          # Pair-partition templates + exact structural theorem JSONs
└── figures/
    ├── qldpc_frontier_hero.png         # 2-panel frontier overview figure (2880x1620)
    └── make_hero_figure.py             # Reproducible matplotlib figure script
```

---

## Foundational Work & Acknowledgments

This work builds directly on open templates, constructions, and community benchmarks from:
- **S. Bravyi, A. W. Cross, J. M. Gambetta, D. Maslov, P. Rall, and T. J. Yoder**, *High-threshold and low-overhead fault-tolerant quantum memory*, Nature 627, 778–782 (2024) (IBM Gross code `[[144, 12, 12]]`).
- **T. Keller**, [`TimoKellerMath/quantum-error-correction`](https://github.com/TimoKellerMath/quantum-error-correction) (MIT License) — the four weight-6 pair-partition templates (`tkm_a`–`tkm_d`) and `exactB` independent distance prover.
- **K. Okada and K. Kasai**, *Paired-difference orthogonality for quantum LDPC codes*, arXiv:2607.14091 (2026).
- **H.-K. Lin and L. P. Pryadko**, *Quantum two-block group algebra codes*, Phys. Rev. A 109, 022421 (2024), and the two-block code archive.
- **N. P. Breuckmann and B. M. Terhal**, *Constructions and noise threshold of hyperbolic surface codes*, arXiv:1506.04029v2 (2015).
- **G. Lee**, [`gideonlsx/bicycle-race`](https://github.com/gideonlsx/bicycle-race) (arXiv:2610.13880, arXiv:2609.30069), **Z. Liang et al.** (PRX Quantum 2025), **J. N. Eberhardt and V. Steffan** (2024), **N. Aydin et al.** (arXiv:2606.17268), and **Symons** (arXiv:2511.13560).
- **Unitary Foundation qLDPC Challenge** ([`unitaryfoundation/qldpc-challenge`](https://github.com/unitaryfoundation/qldpc-challenge), checked at `aed6bc66` for Phases B–C/w8, `38e1b95bb3a07abc587cdb1a9e6f0454bca92240` for Phase D, `5d97ac8bf687299611d3b431311572451057dce9` for Phase E, `43875887d1a48bf4269c63d74020e684a57dd21f` for Phase F, `2e4adbc7024ae4f509cb4abd66334cbd9539ee09` for Phase G, and `719d99facf6f7115411b48eecb2f3a87ac0b70b3` for Phases H–I) and **QECDB** ([`qecdb.org`](https://qecdb.org)).
