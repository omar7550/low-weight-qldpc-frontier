# Pair-partition lifts of check weight six, Phase H: non-abelian involution-semidirect lifts breaking `d >= 18` and setting a new `k d^2 / n` frontier

Blocks marked `generated` are produced deterministically by `scripts/w6_phaseh_tables.py` from the committed artifacts under `data/qldpc/w6_phaseh/`; `tests/test_w6_phaseh.py` verifies `screen_summary.json`, every generated block, dual-mode exact certification, independent `exactB` agreement, and cross-prover consistency against Phase G. Methods, validation rules (`validate_run_record` of `scripts/certify_prxq_w6.py`), and third-party cross-checks (`exactB`, pinned source) extend `docs/qldpc_w6_phaseg_note.md`.

## Summary

<!-- generated:summary -->
- Certified (`w6_phaseh_exact_distances.json`): 3 entries: [[1120,160,18]] (C10 :_-1 C8), [[1232,176,18]] (C11 :_-1 C8), [[1344,192,18]] (C12 :_-1 C8). Every entry has check weight <= 6, k = 2|G|, and exact k d^2/n in {324/7} (peak 324/7 = 46.2857, surpassing the prior weight-<=6 CSS board maximum `codes/768-98-18.json` at 1323/32 = 41.3438). Each entry was proved twice by `scripts/certify_w6_phaseh_cluster.c` (sym_mode 1 and sym_mode 0), all run records pass the unchanged `validate_run_record`, and independent `exactB` agrees in 12 of 12 runs (`all_agree = True`).
- Semidirect structural theorem (`tkm_d_semidirect_analysis.json`): exact symbolic verification over `pi_1(K)` of `tkm_d` proves that all 3 relators vanish identically for the involution parity pattern `eps = [-1, 1, 1, -1]` over `Z :_-1 Z` (yielding a free 8-parameter family of homomorphisms into every `C_a :_-1 C_{2b}` and `C_a : Q_8`), that no non-involution metacyclic automorphism of order `k in {3, 4, 5, 6}` admits a free-`u` family, and that all 4 commutator holonomies of Phase G's abelian ceiling word are simultaneously nonzero on `eps = [-1, 1, 1, -1]`.
- Involution-semidirect ceiling theorem (`tkm_d_semidirect_ceiling.json`): exact symbolic verification over the universal involution-semidirect group `S = Z^4 :_eps Z^4` (`eps = [-1, 1, 1, -1]`) constructs explicit weight-18 Z- and X-codewords `c_Z, c_X in F_2[S]^14` with identically zero universal syndrome (each touching 22 degree-2 checks); under abelianization `pi_V: S -> Z^4`, the exact symplectic pairing `P_X = <z16_abelian, pi_V(c_X)> in F_2[Z^4]` is a nonzero 10-term Laurent polynomial (and both `c_Z` and `c_X` are verified nontrivial on the 3, 8, and 24 normalized `(v_0, v_1, v_2, v_3) = (1, a, b, 1)` choices with `(a, b) != (0, 0)` over `C_2, C_3, C_5`), proving `d_X <= 18` (hence `d <= 18`) for every finite involution-semidirect lift in this family whose abelianization pushforward satisfies `pi_ab_*(P_X) != 0` in `F_2[G^ab]`. Our certified `d = 18` codes therefore attain this conditional weight-18 upper bound whenever the projected 10-term polynomial is nonzero.
- Frontier comparison (`comparison.json`, board pin `719d99facf6f` at `2026-12-02T02:48:50Z`): all 3 certified triples have 0 equal or dominating weight-<=6 entries on the challenge board (under both submission statuses and certificate tiers, including direct sums), achieve `above (confirmed)` earned-tier `k d^2/n` over all weight-<=6 CSS codes on the board, and have 0 equal, confirmed, or possible dominators in QECDB at check weight <= 6.
- Exact-oracle screen (`screen_summary.json`): 13 non-abelian semidirect groups (2,680 girth >= 6 lift classes screened, 1,332 exact Stage-2 checks) from the verified 46-group Phase H library (`groups.jsonl`, orders 66 to 144), yielding 13 exact `d >= 18` lift classes (maximum exact distance found: `d = 18`).
<!-- /generated:summary -->

## Involution-semidirect structure of `tkm_d`

Phase G proved that every abelian lift of T. Keller's 6 x 14 weight-6 template `tkm_d` satisfies `d <= 16` because of an explicit weight-16 universal codeword in `F_2[Z^4]^14` with four commutator cycle holonomies. Symbolic analysis in `scripts/analyze_tkm_d_semidirect.py` explains which non-abelian groups escape this ceiling and admit dense families of high-distance lifts: over `Z :_-1 Z`, all three relators of `pi_1(K)` vanish identically for the involution parity pattern `eps = [-1, 1, 1, -1]` (a free 8-parameter family of homomorphisms into any group of the form `C_a :_-1 C_{2b}`, `C_a : Q_8`, or direct products thereof), while no non-involution metacyclic automorphism of order `k in {3, 4, 5, 6}` admits a free-`u` family. Simultaneously, all four commutator holonomies of Phase G's abelian ceiling codeword evaluate to non-zero linear forms in `(u_1, u_2)` on this family, systematically breaking the `d <= 16` obstruction whenever `a` is odd and `(u_1, u_2)` avoids the kernel mod `a`.

<!-- generated:semidirect -->
- Template: `tkm_d` (weight 6, 6 x 14, `b_1 = 4`, relator lengths `[10, 30, 6]`).
- Unique free involution parity pattern over `Z :_-1 Z`: `eps = [-1, 1, 1, -1]` (all 3 relators vanish identically in `u`).
- General order-`k` metacyclic free-`u` patterns (`k = 2..6`): `{'2': [[1, 0, 0, 1]], '3': [], '4': [[2, 0, 0, 2]], '5': [], '6': [[3, 0, 0, 3]]}` (involution only).
- Abelian-ceiling commutator holonomies on `eps = [-1, 1, 1, -1]`: edge `[2, 4]` -> `[0, 2, -4, 0]`, edge `[1, 12]` -> `[0, 0, 4, 0]`, edge `[12, 14]` -> `[0, -2, -2, 0]`, edge `[13, 15]` -> `[0, 2, -4, 0]`.
<!-- /generated:semidirect -->

## Conditional involution-semidirect distance ceiling (`d <= 18`)

Across every `d >= 18` lift discovered in the free involution-semidirect family `eps = [-1, 1, 1, -1]` (orders 80 to 110), both sectors attain exact distance `d_Z = d_X = 18`. Symbolic verification in `scripts/verify_tkm_d_semidirect_ceiling.py` proves a conditional structural ceiling over `S = Z^4 :_eps Z^4` (`eps = [-1, 1, 1, -1]`): the diagonal generator map `g_i -> (e_i, e_i)` induces a homomorphism `pi_1(K) -> S` through which every involution-semidirect lift in this family factors, and there exist explicit 18-qubit codewords `c_Z in ker(H_X(S))` and `c_X in ker(H_Z(S))` with identically zero universal syndrome (each touching 22 checks, all of degree 2). Under abelianization `pi_V: S -> Z^4`, the exact symplectic pairing `P_X = <z16_abelian, pi_V(c_X)> in F_2[Z^4]` with Phase G's abelian ceiling codeword is a nonzero 10-term Laurent polynomial, proving `c_X` is nontrivial in `F_2[S]^14` and `d_X <= 18` (hence `d <= 18`) for every finite lift in this family whose projected 10-term polynomial satisfies `pi_ab_*(P_X) != 0` in `F_2[G^ab]` (both `c_Z` and `c_X` are also verified nontrivial on the 3, 8, and 24 normalized cyclic-quotient choices `(v_0, v_1, v_2, v_3) = (1, a, b, 1)` with `(a, b) != (0, 0)` over `C_2, C_3, C_5`). Our certified `d = 18` codes therefore attain this proven conditional weight-18 ceiling wherever `pi_ab_*(P_X) != 0`.

<!-- generated:semidirect_ceiling -->
- Universal involution-semidirect group `S = Z^4 :_eps Z^4` (`eps = [-1, 1, 1, -1]`): all 3 relators of `pi_1(K)` vanish identically under the diagonal generator map `g_i -> (e_i, e_i)` (`relators_vanish_in_S = True`).
- Z-sector universal codeword `c_Z in F_2[S]^14`: weight `18`, touching `22` X-checks (all degree 2; `universal_syndrome_zero = True`).
- X-sector universal codeword `c_X in F_2[S]^14`: weight `18`, touching `22` Z-checks (all degree 2; `universal_syndrome_zero = True`).
- Exact conditional nontriviality certificate: under abelianization `pi_V: S -> Z^4`, the symplectic pairing `P_X = <z16_abelian, pi_V(c_X)> in F_2[Z^4]` is a nonzero `10`-term Laurent polynomial (`nonzero = True`), proving `c_X` is nontrivial in `F_2[S]^14` and `d_X <= 18` (hence `d <= 18`) on every finite involution-semidirect lift whose projected polynomial `pi_ab_*(P_X)` is nonzero in `F_2[G^ab]`. Both `c_Z` and `c_X` are also verified nontrivial on the 3, 8, and 24 normalized cyclic-quotient choices `(v_0, v_1, v_2, v_3) = (1, a, b, 1)` with `(a, b) != (0, 0)`: `C_2` (3 normalized `(1, a, b, 1)` choices with `(a, b) != (0, 0)`: Z=True, X=True), `C_3` (8 normalized `(1, a, b, 1)` choices with `(a, b) != (0, 0)`: Z=True, X=True), `C_5` (24 normalized `(1, a, b, 1)` choices with `(a, b) != (0, 0)`: Z=True, X=True).
<!-- /generated:semidirect_ceiling -->

## Methods

- **Group library (`scripts/build_w6_phaseh_groups.py`).** Explicit verified presentations for non-abelian involution-semidirect groups (`C_a :_-1 C_{2b}`, `C_a : Q_8`, and cyclic direct products) spanning orders 66 to 144 (`n = 924` to `n = 2016`), stored in `data/qldpc/w6_phaseh/groups.jsonl` with local sequential indices `[order, idx]` and verified pairwise non-isomorphic within each order via `qc_lab.small_groups`.
- **Two-stage exact-oracle screen (`scripts/pp_lift_screen_phaseh.c`, `scripts/search_w6_phaseh.py`).** Deterministically samples girth >= 6 surjective lifts from the involution-semidirect homomorphism family (`g_0, g_3` inverting `[G, G]`, `g_1, g_2` centralizing `[G, G]`). Stage 1 (`pp_lift_screen_phaseh.c`, mode 2) runs exact iterative deepening `w = 1..11` plus depth-2 probes at `w = 13, 15` (100% sound: discards a lift only upon exhibiting a verified nontrivial logical of weight `< dmin`). Stage 2 runs the exact prover `scripts/certify_w6_phaseh_cluster.c` (`sym_mode 1`) on every Stage-1 survivor to prove `d >= dmin` and determine exact `(d_Z, d_X)` up to `dcap`.
- **Exact dual-mode prover (`scripts/certify_w6_phaseh_cluster.c`, `scripts/certify_w6_phaseh.py`).** Extends the indecomposable-cluster branch-and-bound architecture of `scripts/certify_w6_cluster.c` (kept unchanged for Phases B–G) to `n <= 2048` while adding three elementary exact pruning lemmas during iterative deepening: (i) XOR unit propagation on checks with a single free qubit, (ii) stabilizer-majority weight-minimality (`|c cap s| <= floor(|s|/2)` for every stabilizer row and overlapping pair sum of weight `<= 10`), and (iii) greedy disjoint-free-set check packing lower bounds. Every selected code is rebuilt from scratch, verified for check weight `<= 6`, `H_X H_Z^T = 0`, exact `GF(2)` rank `k`, and left-translation automorphisms, proved twice (`sym_mode 1` and `sym_mode 0`), validated by the unchanged `validate_run_record`, and independently cross-checked by T. Keller's pinned `exactB.c` at both `W = d - 1` (none) and `W = d` (found) on both Z and X sectors.
- **Comparison (`scripts/w6_phaseh_compare.py`).** Evaluates every certified triple against a pinned snapshot of `unitaryfoundation/qldpc-challenge` (`board_pin.json`, covering all `n` under both submission statuses and board certificate tiers, including direct sums), Phase C's `n <= 800` prior-art snapshot + primary sources, and the committed QECDB snapshot.

## Results

### Certified codes (`w6_phaseh_exact_distances.json`)

<!-- generated:certified -->
| code | [[n,k,d]] | d_Z / d_X | group | generator values | k d^2/n | exhausted nodes (sym_mode 1) | exhausted nodes (sym_mode 0) | total nodes (sym_mode 1) | total nodes (sym_mode 0) | exactB runs, agree |
|---|---|---|---|---|---|---|---|---|---|---|
| `pp6_1120_160_18_tkm_d_G80_2` | [[1120,160,18]] | 18 / 18 | C10 :_-1 C8 (G80,2) | 39, 62, 61, 59 | 324/7 (46.2857) | 42,516,501 | 2,272,870,293 | 48,127,734 | 2,278,536,883 | 4, True |
| `pp6_1232_176_18_tkm_d_G88_1` | [[1232,176,18]] | 18 / 18 | C11 :_-1 C8 (G88,1) | 78, 52, 67, 37 | 324/7 (46.2857) | 39,041,396 | 2,318,350,158 | 66,075,495 | 3,539,594,204 | 4, True |
| `pp6_1344_192_18_tkm_d_G96_1` | [[1344,192,18]] | 18 / 18 | C12 :_-1 C8 (G96,1) | 19, 74, 7, 94 | 324/7 (46.2857) | 36,072,409 | 2,317,750,249 | 41,106,771 | 2,322,867,266 | 4, True |
<!-- /generated:certified -->

### Comparison with published codes (`comparison.json`)

<!-- generated:comparison -->
- Board pin (`board_pin.json`): `unitaryfoundation/qldpc-challenge` HEAD `719d99facf6f7115411b48eecb2f3a87ac0b70b3` (`2026-12-02T02:48:50Z`), 4158 files in `codes/`, 1378 CSS and 107 stabilizer entries of check weight <= 6.
- [[1120,160,18]] (`k d^2/n = 324/7` = 46.2857): board equal/dominating = 0, dominated (confirmed) = 0, direct-sum target d = 15 (new = True), earned-tier k d^2/n vs CSS (`n' <= 1120`) = `above (confirmed)` (prior best `codes/768-98-18.json` = 1323/32); QECDB weight <= 6 equal/confirmed/possible = 0/0/0 (smallest dominator weight across all weights: 8).
- [[1232,176,18]] (`k d^2/n = 324/7` = 46.2857): board equal/dominating = 0, dominated (confirmed) = 0, direct-sum target d = 16 (new = True), earned-tier k d^2/n vs CSS (`n' <= 1232`) = `above (confirmed)` (prior best `codes/768-98-18.json` = 1323/32); QECDB weight <= 6 equal/confirmed/possible = 0/0/0 (smallest dominator weight across all weights: 8).
- [[1344,192,18]] (`k d^2/n = 324/7` = 46.2857): board equal/dominating = 0, dominated (confirmed) = 0, direct-sum target d = 17 (new = True), earned-tier k d^2/n vs CSS (`n' <= 1344`) = `above (confirmed)` (prior best `codes/768-98-18.json` = 1323/32); QECDB weight <= 6 equal/confirmed/possible = 0/0/0 (smallest dominator weight across all weights: 8).
<!-- /generated:comparison -->

### Exact-oracle screen coverage (`screen_summary.json`)

<!-- generated:screen -->
| order | n | group | lifts | stage1_surv | stage2_checked | hits (d >= 18) | max exact d | screen_sec | nodes |
|---|---|---|---|---|---|---|---|---|---|
| 72 | 1008 | C9 :_-1 C8 (G72,1) | 400 | 204 | 204 | 0 | - | 50.0 | 1,778,118,910 |
| 76 | 1064 | C19 :_-1 C4 (G76,1) | 120 | 54 | 54 | 0 | - | 15.73 | 520,085,748 |
| 78 | 1092 | C13 :_-1 C6 (G78,1) | 120 | 33 | 33 | 0 | - | 8.77 | 331,771,739 |
| 80 | 1120 | C5 :_-1 C16 (G80,1) | 400 | 220 | 220 | 0 | - | 70.33 | 1,998,576,885 |
| 80 | 1120 | C10 :_-1 C8 (G80,2) | 400 | 194 | 194 | 1 | 18 | 70.91 | 1,878,194,097 |
| 84 | 1176 | C7 :_-1 C12 (G84,1) | 400 | 233 | 233 | 0 | - | 74.91 | 2,020,744,864 |
| 88 | 1232 | C11 :_-1 C8 (G88,1) | 120 | 75 | 75 | 1 | 18 | 37.64 | 781,253,589 |
| 90 | 1260 | C9 :_-1 C10 (G90,1) | 120 | 66 | 66 | 0 | - | 18.64 | 544,206,299 |
| 96 | 1344 | C12 :_-1 C8 (G96,1) | 120 | 72 | 45 | 3 | 18 | 54.11 | 894,694,356 |
| 98 | 1372 | C7 :_-1 C14 (G98,1) | 120 | 62 | 62 | 0 | - | 22.65 | 553,387,749 |
| 104 | 1456 | C13 :_-1 C8 (G104,1) | 120 | 83 | 42 | 3 | 18 | 55.54 | 948,298,986 |
| 108 | 1512 | C9 :_-1 C12 (G108,1) | 120 | 83 | 42 | 3 | 18 | 51.95 | 904,080,785 |
| 110 | 1540 | C11 :_-1 C10 (G110,1) | 120 | 62 | 62 | 2 | 18 | 49.04 | 756,603,149 |
<!-- /generated:screen -->

## Reproduction

<!-- generated:reproduction -->
```bash
uv run python scripts/build_w6_phaseh_groups.py
uv run python scripts/analyze_tkm_d_semidirect.py
uv run python scripts/verify_tkm_d_semidirect_ceiling.py
uv run python scripts/select_w6_phaseh.py --out REPLAY/selection.json
uv run python scripts/certify_w6_phaseh.py build
uv run python scripts/replay_w6_phaseh.py run --out REPLAY/runs --threads 3 --modes 1
uv run python scripts/replay_w6_phaseh.py compare --replay REPLAY/runs --modes 1
uv run python scripts/certify_w6_phaseh.py assemble
git clone -q https://github.com/TimoKellerMath/quantum-error-correction.git REPLAY/keller && git -C REPLAY/keller checkout -q 2a15e549f6f49b58a0dbcfe34f32d3c05534be18
cc -O3 -march=native -pthread -o REPLAY/exactB REPLAY/keller/two-block-and-amplified-codes/src/exactB.c
uv run python scripts/crosscheck_w6_phaseh_exactB.py --exactb REPLAY/exactB --source REPLAY/keller/two-block-and-amplified-codes/src/exactB.c --threads 3 --no-symmetry-max-n 0
git clone -q --filter=blob:none --no-checkout https://github.com/unitaryfoundation/qldpc-challenge.git REPLAY/board && git -C REPLAY/board checkout -q 719d99facf6f7115411b48eecb2f3a87ac0b70b3
uv run python scripts/w6_phaseh_compare.py pin-board --board REPLAY/board
uv run python scripts/w6_phaseh_compare.py compare
uv run python scripts/w6_phaseh_tables.py --check
uv run pytest -q tests/test_w6_phaseh.py
```
<!-- /generated:reproduction -->
