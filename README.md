# Exact-Certified Low-Weight CSS qLDPC Codes (Check Weight ≤ 6 and ≤ 8)

![Exact-Certified Low-Weight CSS qLDPC Frontier](figures/qldpc_frontier_hero.png)

Self-contained matrices, exact distance certificates, and a standalone C11 + Python verifier for **68 newly exact-certified low-weight CSS quantum LDPC codes** across **59 distinct new `[[n, k, d]]` parameter triples** (plus 6 exact-certified published baselines/leaderboard codes, **74 certified codes total**):

1. **Check Weight ≤ 6 CSS Frontier (`n = 126..658`, `d = 8..16`):** Exhaustive classification of **2,957,745 group lifts** across **all 184 finite groups of order 9 to 47** (every GAP SmallGroups isomorphism type) of the four published `6 × 14` pair-partition templates (`tkm_a`–`tkm_d`). Yields **39 new exact-certified weight-6 CSS codes** spanning **30 new distinct `[[n, k, d]]` triples**, led by **`[[644, 92, 16]]`** (`k d² / n = 36.57`, `3.05×` the `k d² / n = 12.00` parameter score of IBM Gross `[[144, 12, 12]]`), **`[[546, 78, 15]]`** (`32.14`), **`[[448, 64, 14]]`** (`28.00`), **`[[350, 50, 13]]`** (`24.14`), **`[[252, 36, 12]]`** (`20.57`), and **`[[168, 24, 10]]`** (`14.29`), plus independent exact distance confirmations of the leaderboard codes `[[196, 28, 10]]`, `[[700, 100, 15]]`, and `[[938, 134, 16]]` (whose submission files in `codes/` list upper-bound confidence, while the board's own `certs/` certificates already certified all three exact on 2026-11-27) and of T. Keller's `[[518, 74, 14]]`.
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
1. Checks SHA-256 digests of all **74 parity-check matrix files** against the pinned certificates.
2. Independently recomputes over exact `GF(2)` for all 74 codes: qubit count `n`, exact check weight (`≤ 6` or `≤ 8`), exact CSS commutation `H_X H_Z^T = 0 (mod 2)`, exact `rank(H_X)`, `rank(H_Z)`, logical dimension `k`, automorphism invariance, and exact Z- and X-logical witness validity (`w(v) = d`, zero syndrome, non-stabilizer).
3. Compiles `src/certify_w6_cluster.c` (`-O3 -std=c11 -Wall -Wextra -Werror`) and executes **live exact exhaustive C11 distance proofs** on six representative codes spanning both weight-6 and weight-8 (`[[168, 24, 10]]`, `[[252, 36, 12]]`, `[[350, 50, 13]]`, `[[112, 14, 12]]`, `[[128, 20, 12]]`, `[[120, 8, 15]]`).

To live-prove any specific code from scratch (including `[[644, 92, 16]]` or `[[196, 10, 21]]`, or `--sym-mode 0` for a symmetry-free run):

```bash
python3 -O verify.py --code pp6_448_64_14_tkm_d_SG32_1 --sym-mode 1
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

*Scope note (check weight ≤ 6):* All comparisons above are strictly among CSS codes of **check weight ≤ 6** (weight-8 codes in QECDB dominate these parameters), and compare code parameters `[[n, k, d]]` and `k d² / n` only (no circuit-level or decoding performance is claimed). Across **all 39 new weight-6 codes** (30 distinct triples across orders `9..47`), every code is strictly new against every exact and upper-bound comparator in the 4,385-code CSS + 95-code non-CSS comparison set and QECDB weight ≤ 6 subset; against six estimate-status literature points (including one 2015 hyperbolic code `[[126, 44, ~4]]` whose uncertified distance has no upper bound and which has `n' ≤ n, k' ≥ k` for 13 of the 15 earlier triples), novelty holds at nominal values only.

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

Full parameters, group descriptions, SHA-256 digests, and Z/X witnesses for all 74 codes are in [`data/codes_summary.csv`](data/codes_summary.csv) and [`data/codes_summary.json`](data/codes_summary.json).

---

## Repository Layout

```text
.
├── README.md
├── LICENSE
├── verify.sh                           # One-command exact verifier + live C11 proofs
├── verify.py                           # Zero-dependency stdlib GF(2) + witness + C11 harness
├── src/
│   └── certify_w6_cluster.c            # Exact C11 cluster branch-and-bound distance prover
├── data/
│   ├── codes_summary.csv               # All 74 exact-certified codes (CSV)
│   ├── codes_summary.json              # All 74 codes + Z/X logical witnesses + SHA-256 digests
│   ├── certificates/                   # Raw audited exact-distance certificate JSONs
│   └── matrices/                       # All 74 sparse parity-check matrices + automorphisms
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
- **G. Lee**, [`gideonlsx/bicycle-race`](https://github.com/gideonlsx/bicycle-race) (arXiv:2610.13880, arXiv:2609.30069), **Z. Liang et al.** (PRX Quantum 2025), **J. N. Eberhardt and V. Steffan** (2024), **N. Aydin et al.** (arXiv:2606.17268), and **Symons** (arXiv:2511.13560).
- **Unitary Foundation qLDPC Challenge** ([`unitaryfoundation/qldpc-challenge`](https://github.com/unitaryfoundation/qldpc-challenge), checked at `aed6bc66`) and **QECDB** ([`qecdb.org`](https://qecdb.org)).
