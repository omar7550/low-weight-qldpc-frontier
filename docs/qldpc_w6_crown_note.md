# Weight-6 CSS qLDPC Frontier at `n <= 1000`: Exact Lifts of `mm_7x16`

Generated deterministically by `scripts/w6_crown_note.py` from `data/qldpc/w6_crown/`.

## 1. Summary

We study group lifts of the `7 x 16` check-weight-6 pair-partition template `mm_7x16` (extracted from `codes/944-120-18.json` and `codes/768-98-18.json` of `unitaryfoundation/qldpc-challenge` at commit `f54d4345ed28`), targeting the `n <= 1000`, `w <= 6` CSS frontier where the #1 board entry is `[[768, 98, 18]]` (`k d^2 / n = 1323/32 = 41.34375`).

This package certifies **7 new strictly undominated weight-6 CSS board-submission records** at `n <= 1000` (`[[720, 92, 17]]`, `[[752, 96, 17]]`, `[[816, 104, 18]]`, `[[832, 106, 18]]`, `[[864, 110, 18]]`, `[[896, 114, 18]]`, `[[960, 122, 18]]`), plus 1 additional certified live-`main`-only record (`mm7x16_62_2_992_128_17` (`[[992, 128, 17]]`, dominated by open board PR `#8107` (`[[980, 140, 17]]`, check weight 6) and certified weight-6 code `[[924, 132, 17]]`), excluded from board submission) and 1 reproduced baseline reference (`[[768, 98, 18]]`). Every committed code (9 total) is independently verified on both `Z` and `X` sectors by two separate exhaustive C11 branch-and-bound provers: our fail-closed `scripts/certify_w6_crown_cluster.c` and pinned third-party `exactB.c` (`2a15e549f6f4`, SHA-256 `e793e5b34eb60098...`), with `36/36` cross-check runs agreeing (`all_agree = True`).

## 2. Verified Template Structure and Certified Lifts (`mm_7x16`)

1. **Base homology and guaranteed dimension:** `mm_7x16` has `J = 7` weight-6 rows per sector over `L = 16` block columns (`54` pairing squares). Over `GF(2)`, the unique non-empty row dependencies are `X` rows `{0, 1, 2, 4, 5}` and `Z` rows `{0, 2, 3, 4, 5}` (each summing to `0 mod 2`), giving base `GF(2)` rank `6` per sector and `k >= 2|G| + 2` for every finite group lift `G`. Its fundamental group `pi_1(K)` has `4` generators and `3` relators, each abelianizing to `0` in `Z^4`, so `H_1(K) = Z^4`.
2. **Certified `n <= 1000` lifts in this package:** Across the `9` committed `mm_7x16` lifts (`|G| in {45, 47, 48, 51, 52, 54, 56, 60, 62}`, `n in [720, 992]`), `8` achieve the base dimension `k = 2|G| + 2` (5 abelian and 1 non-abelian `C5 x (C3 : C4)` lifts at exact `d_Z = d_X = 18`, plus `2` cyclic lifts at exact `d_Z = d_X = 17`), and `1` cyclic lift (`C62`, `mm7x16_62_2_992_128_17`) achieves extra dimension `k = 2|G| + 4 = 128` at exact `d_Z = d_X = 17`.
3. **Submission scope and dominance disclosure:** All `8` non-baseline codes pass the pinned `unitaryfoundation/qldpc-challenge` validator at commit `f54d4345ed28` with `0` dominators in the merged board `main`, `gideonlsx/bicycle-race`, QECDB (`w <= 6`), or direct sums. Outside merged `main`, `mm7x16_62_2_992_128_17` (`[[992, 128, 17]]`) is dominated by open board PR `#8107` (`[[980, 140, 17]]`, check weight 6) and certified weight-6 code `[[924, 132, 17]]`, so it is excluded from board submission. The remaining **7** codes (`[[720, 92, 17]]`, `[[752, 96, 17]]`, `[[816, 104, 18]]`, `[[832, 106, 18]]`, `[[864, 110, 18]]`, `[[896, 114, 18]]`, `[[960, 122, 18]]`) are strictly undominated against merged `main`, open board PRs, and all sibling weight-6 records, and form the board-submission set.

## 3. Certified Exact Weight-6 CSS Codes (`n <= 1000`)

| Code ID | Status | Group | `[[n, k, d]]` | `(d_Z, d_X)` | `k d^2 / n` | Exact `k d^2 / n` | `board` / `lee` / `QECDB` dom | Direct-sum `max k` | Board gate (`passed`/`adv`/`wl`) ; board doms | `exactB` 4/4 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `mm7x16_48_2_768_98_18` | `baseline` | `C48` | `[[768, 98, 18]]` | `(18, 18)` | `41.3438` | `1323/32` | `0/0/1 ; 0/0/0 ; 0/0/0` | `40 < 98` | `True/True/768-98-18.json ; 49` | `4/4` |
| `mm7x16_45_1_720_92_17` | `submit` | `C45` | `[[720, 92, 17]]` | `(17, 17)` | `36.9278` | `6647/180` | `0/0/0 ; 0/0/0 ; 0/0/0` | `40 < 92` | `True/True/null ; 53` | `4/4` |
| `mm7x16_47_1_752_96_17` | `submit` | `C47` | `[[752, 96, 17]]` | `(17, 17)` | `36.8936` | `1734/47` | `0/0/0 ; 0/0/0 ; 0/0/0` | `40 < 96` | `True/True/null ; 50` | `4/4` |
| `mm7x16_51_1_816_104_18` | `submit` | `C51` | `[[816, 104, 18]]` | `(18, 18)` | `41.2941` | `702/17` | `0/0/0 ; 0/0/0 ; 0/0/0` | `98 < 104` | `True/True/null ; 37` | `4/4` |
| `mm7x16_52_2_832_106_18` | `submit` | `C52` | `[[832, 106, 18]]` | `(18, 18)` | `41.2788` | `4293/104` | `0/0/0 ; 0/0/0 ; 0/0/0` | `98 < 106` | `True/True/null ; 37` | `4/4` |
| `mm7x16_54_9_864_110_18` | `submit` | `C18 x C3` | `[[864, 110, 18]]` | `(18, 18)` | `41.2500` | `165/4` | `0/0/0 ; 0/0/0 ; 0/0/0` | `98 < 110` | `True/True/null ; 25` | `4/4` |
| `mm7x16_56_8_896_114_18` | `submit` | `C28 x C2` | `[[896, 114, 18]]` | `(18, 18)` | `41.2232` | `4617/112` | `0/0/0 ; 0/0/0 ; 0/0/0` | `98 < 114` | `True/True/null ; 25` | `4/4` |
| `mm7x16_60_1_960_122_18` | `submit` | `C5 x (C3 : C4)` | `[[960, 122, 18]]` | `(18, 18)` | `41.1750` | `1647/40` | `0/0/0 ; 0/0/0 ; 0/0/0` | `120 < 122` | `True/True/null ; 5` | `4/4` |
| `mm7x16_62_2_992_128_17` | `main_only (dom. by #8107, [[924,132,17]])` | `C62` | `[[992, 128, 17]]` | `(17, 17)` | `37.2903` | `1156/31` | `0/0/0 ; 0/0/0 ; 0/0/0` | `120 < 128` | `True/True/null ; 1` | `4/4` |

## 4. Dual-Prover Exactness and Fail-Closed Verification

| Code ID | Sector `Z` nodes (`sym1`) | Sector `X` nodes (`sym1`) | `exactB` `Z` `(d-1, d)` | `exactB` `X` `(d-1, d)` | Input SHA-256 (prefix) |
|---|---:|---:|---|---|---|
| `mm7x16_48_2_768_98_18` | `16999544` | `16483607` | `(none, yes)` | `(none, yes)` | `363bbb003b2f1e4a` |
| `mm7x16_45_1_720_92_17` | `6217934` | `6112216` | `(none, yes)` | `(none, yes)` | `e784d6e21cb9d871` |
| `mm7x16_47_1_752_96_17` | `6651462` | `7215060` | `(none, yes)` | `(none, yes)` | `07db58e8380b7d88` |
| `mm7x16_51_1_816_104_18` | `15693916` | `15444790` | `(none, yes)` | `(none, yes)` | `7943167692966d5a` |
| `mm7x16_52_2_832_106_18` | `15675164` | `15149318` | `(none, yes)` | `(none, yes)` | `37193ba75f470b3f` |
| `mm7x16_54_9_864_110_18` | `15104172` | `14817696` | `(none, yes)` | `(none, yes)` | `209e1e79a458f0b7` |
| `mm7x16_56_8_896_114_18` | `14696609` | `14737296` | `(none, yes)` | `(none, yes)` | `b520a0d0a3921ec2` |
| `mm7x16_60_1_960_122_18` | `14549527` | `15466414` | `(none, yes)` | `(none, yes)` | `db917447f81193d4` |
| `mm7x16_62_2_992_128_17` | `5569262` | `5452706` | `(none, yes)` | `(none, yes)` | `7ac535b94b27d301` |

- **Primary prover:** `scripts/certify_w6_crown_cluster.c` (SHA-256 `5bb731734f357acc0c07f71d9a94d88c55f45c17dcdba3c86137eaf7c163733b`), compiled with `-std=c11 -O3 -Wall -Wextra -Werror -DNDEBUG -pthread`. Checks every `pthread_create` and `pthread_join` return code (`!= 0` exits immediately with non-zero status and zero stdout), verifies 100% worker and task completion, and is verified against thread-creation failure via an `LD_PRELOAD` `EAGAIN` test in `tests/test_w6_crown.py`.
- **Independent third-party prover:** `TimoKellerMath/quantum-error-correction` commit `2a15e549f6f49b58a0dbcfe34f32d3c05534be18`, file `two-block-and-amplified-codes/src/exactB.c` (SHA-256 `e793e5b34eb60098f9ff72d02f6608e4a7f5975fc8e4f02ada8b5213ad0ae1a1`), run on both `Z` and `X` at `W = d - 1` (`none`) and `W = d` (`yes`).
- **Pinned prior-art sources:** `unitaryfoundation/qldpc-challenge` commit `f54d4345ed28268a3c8a2a0bc3f5c555fa783c76` (1381 CSS and 111 stabilizer entries at `w <= 6, n <= 1000`; `verify/validate_candidate.py` SHA-256 `9728b82d233e3d8a...`), `gideonlsx/bicycle-race` commit `cee978f8b92256a4783b7e0792f0207a542a1b1e`, and `data/qldpc/w6_phasec/qecdb_snapshot.json.gz` (SHA-256 `df528f391f42b446...`).

## 5. Reproduction

```bash
uv run python scripts/certify_w6_crown.py build
REPLAY_DIR="$(mktemp -d)"
uv run python scripts/certify_w6_crown.py run --threads 3 --modes 1 --runs-dir "$REPLAY_DIR" --force
rm -rf "$REPLAY_DIR"
uv run python scripts/certify_w6_crown.py assemble
uv run python scripts/w6_crown_note.py --check
uv run pytest -q tests/test_w6_crown.py
```
