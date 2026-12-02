"""Symbolic proof over F_2[Z^4] of the exact abelian distance ceiling d_Z <= 16 for tkm_d.

Constructs an explicit 16-qubit vector c in F_2[Z^4]^14 (the abelianization of pi_1(K)
for T. Keller's 6 x 14 pair-partition template ``tkm_d``) and verifies with exact integer
arithmetic:
  1. H_X(Z^4) * c = 0 identically in F_2[Z^4]^6 (every touched X-check cancels pairwise).
  2. Under the augmentation map aug: F_2[Z^4] -> F_2 (sending every group element to 1),
     aug(c) has support {0, 3, 6, 7, 8, 9, 11, 13}, which lies in ker(H_X(1)) \\ rowspace(H_Z(1)).
  3. Consequently, for EVERY finite abelian group G and EVERY abelian lift phi: pi_1(K) -> G
     (even non-surjective lifts, or lifts of arbitrarily large order |G|), the pushed-forward
     vector phi_*(c) in F_2[G]^14 satisfies:
       - wt(phi_*(c)) <= 16 (since cancellation mod 2 can only decrease weight),
       - H_X(G) * phi_*(c) = 0,
       - aug(phi_*(c)) = aug(c) not in rowspace(H_Z(1)), hence phi_*(c) not in rowspace(H_Z(G)).
     Therefore d_Z <= 16 (and d <= 16) for EVERY abelian lift of tkm_d of ANY order.
  4. Computes the 4 fundamental cycle holonomies (words in the free group <g0, g1, g2, g3>
     with zero abelianization) of the 16-vertex, 19-edge X-check incidence graph of c. Any
     non-abelian lift for which all 4 holonomies evaluate to 1 in G also satisfies d_Z <= 16.

    uv run python scripts/verify_tkm_d_abelian_ceiling.py [--out FILE]
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from qc_lab.pair_partition_lifts import Template, fundamental_group, validate_template  # noqa: E402

TEMPLATES = ROOT / "data" / "qldpc" / "w6_phaseb" / "templates.json"
OUT = ROOT / "data" / "qldpc" / "w6_phaseg" / "tkm_d_abelian_ceiling.json"

# Explicit 16-qubit codeword in F_2[Z^4]^14: list of (block_column, (e0, e1, e2, e3))
UNIVERSAL_Z16_WORD: list[tuple[int, tuple[int, int, int, int]]] = [
    (0, (0, 0, 0, 0)),
    (0, (0, 1, 0, -1)),
    (0, (0, 2, 0, -1)),
    (1, (0, 0, 0, 0)),
    (1, (0, 2, 0, -1)),
    (2, (0, 1, 0, -1)),
    (2, (0, 0, -1, 0)),
    (3, (0, 2, 0, -1)),
    (5, (0, 0, 0, 0)),
    (5, (0, 1, -1, 0)),
    (6, (0, 0, -1, 0)),
    (7, (0, 0, -2, 0)),
    (8, (0, 1, 0, -1)),
    (9, (0, 3, 1, -1)),
    (11, (0, 1, -1, 0)),
    (13, (0, 1, 1, -1)),
]


def _add(a: tuple[int, ...], b: tuple[int, ...], s: int = 1) -> tuple[int, ...]:
    return tuple(x + s * y for x, y in zip(a, b, strict=True))


def _w_inv(w: list[tuple[int, int]]) -> list[tuple[int, int]]:
    return [(g, -s) for g, s in reversed(w)]


def _w_red(w: list[tuple[int, int]]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for g, s in w:
        if out and out[-1][0] == g and out[-1][1] == -s:
            out.pop()
        else:
            out.append((g, s))
    return out


def _in_rowspace_gf2(mat: list[list[int]], vec: list[int]) -> bool:
    basis: list[tuple[list[int], int]] = []
    for r in mat:
        v = r[:]
        for b, piv in basis:
            if v[piv]:
                v = [a ^ b2 for a, b2 in zip(v, b, strict=True)]
        piv = next((i for i, x in enumerate(v) if x), None)
        if piv is not None:
            basis.append((v, piv))
    v = vec[:]
    for b, piv in basis:
        if v[piv]:
            v = [a ^ b2 for a, b2 in zip(v, b, strict=True)]
    return all(x == 0 for x in v)


def verify_and_build() -> dict:
    tdoc = json.loads(TEMPLATES.read_text(encoding="ascii"))
    t = Template.from_json(next(tm for tm in tdoc["templates"] if tm["name"] == "tkm_d"))
    validate_template(t)
    pres = fundamental_group(t)

    # Abelianized edge labels in Z^4
    vec: dict[tuple[str, int, int], tuple[int, int, int, int]] = {
        g: tuple(1 if i == idx else 0 for i in range(4)) for idx, g in enumerate(pres.generators)
    }
    for e in pres.tree:
        vec[e] = (0, 0, 0, 0)
    for g, w in reversed(pres.eliminated):
        v = (0, 0, 0, 0)
        for h, s in w:
            v = _add(v, vec[h], s)
        vec[g] = v

    # Non-abelian edge words in <g0, g1, g2, g3>
    gidx = {g: i for i, g in enumerate(pres.generators)}
    eword: dict[tuple[str, int, int], list[tuple[int, int]]] = {g: [(gidx[g], 1)] for g in pres.generators}
    for e in pres.tree:
        eword[e] = []
    for g, w in reversed(pres.eliminated):
        cur: list[tuple[int, int]] = []
        for h, s in w:
            cur.extend(eword[h] if s == 1 else _w_inv(eword[h]))
        eword[g] = _w_red(cur)

    # 1. Check 16 distinct entries in F_2[Z^4]^14
    if len(UNIVERSAL_Z16_WORD) != 16 or len(set(UNIVERSAL_Z16_WORD)) != 16:
        raise AssertionError("word must have 16 distinct (col, Z^4) entries")

    # 2. Check H_X(Z^4) * c = 0 identically and collect check incidence pairs
    touched: dict[tuple[int, tuple[int, int, int, int]], list[int]] = collections.defaultdict(list)
    for q_i, (u, qv) in enumerate(UNIVERSAL_Z16_WORD):
        for i, row in enumerate(t.tx):
            if u in row:
                sv = _add(qv, vec[("X", i, u)], -1)
                touched[(i, sv)].append(q_i)
    if any(len(v) % 2 != 0 for v in touched.values()):
        raise AssertionError("nonzero X-syndrome in F_2[Z^4]")
    if any(len(v) != 2 for v in touched.values()):
        raise AssertionError("expected every touched X-check to have degree 2")

    # 3. Check augmentation aug(c) is in ker(H_X(1)) \ rowspace(H_Z(1))
    aug = [0] * t.L
    for u, _ in UNIVERSAL_Z16_WORD:
        aug[u] ^= 1
    hx1 = [[1 if u in r else 0 for u in range(t.L)] for r in t.tx]
    hz1 = [[1 if u in r else 0 for u in range(t.L)] for r in t.tz]
    if any(sum(a * b for a, b in zip(r, aug, strict=True)) % 2 for r in hx1):
        raise AssertionError("aug(c) not in ker(H_X(1))")
    if _in_rowspace_gf2(hz1, aug):
        raise AssertionError("aug(c) is in rowspace(H_Z(1))")

    # 4. Fundamental cycle holonomies of the 16-vertex, 19-edge graph
    adj: dict[int, list[tuple[int, list[tuple[int, int]]]]] = {i: [] for i in range(16)}
    graph_edges: list[tuple[int, int, list[tuple[int, int]]]] = []
    for (i, _sv), (a, b) in sorted(touched.items()):
        ua = UNIVERSAL_Z16_WORD[a][0]
        ub = UNIVERSAL_Z16_WORD[b][0]
        step = _w_red(_w_inv(eword[("X", i, ua)]) + eword[("X", i, ub)])
        graph_edges.append((a, b, step))
        adj[a].append((b, step))
        adj[b].append((a, _w_inv(step)))

    tree_w: dict[int, list[tuple[int, int]]] = {0: []}
    tree_e: set[tuple[int, int]] = set()
    queue = [0]
    while queue:
        x = queue.pop(0)
        for y, step in adj[x]:
            if y not in tree_w:
                tree_w[y] = _w_red(tree_w[x] + step)
                tree_e.add((min(x, y), max(x, y)))
                queue.append(y)
    if len(tree_w) != 16:
        raise AssertionError("incidence graph is disconnected")

    holonomies = []
    for a, b, step in graph_edges:
        if (min(a, b), max(a, b)) not in tree_e:
            hol = _w_red(tree_w[a] + step + _w_inv(tree_w[b]))
            abel = [0, 0, 0, 0]
            for gi, s in hol:
                abel[gi] += s
            if abel != [0, 0, 0, 0]:
                raise AssertionError("cycle holonomy has nonzero abelianization")
            holonomies.append({"edge": [a, b], "length": len(hol), "abelianization": abel, "word": [list(x) for x in hol]})

    return {
        "schema": "qc-lab/tkm-d-abelian-ceiling/v1",
        "template": "tkm_d",
        "templates_sha256": hashlib.sha256(TEMPLATES.read_bytes()).hexdigest(),
        "theorem": (
            "For every finite abelian group G and every homomorphism pi_1(K) -> G of T. Keller's "
            "6 x 14 template tkm_d, the lifted CSS code has d_Z <= 16 (and therefore d <= 16)."
        ),
        "weight": 16,
        "touched_x_checks": len(touched),
        "all_touched_x_checks_degree_2": True,
        "universal_z4_syndrome_zero": True,
        "augmentation_support": [u for u, bit in enumerate(aug) if bit],
        "augmentation_in_ker_hx1": True,
        "augmentation_in_rowspace_hz1": False,
        "word_z4": [{"col": u, "z4_shift": list(qv)} for u, qv in UNIVERSAL_Z16_WORD],
        "fundamental_cycle_holonomies": holonomies,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args(argv)
    doc = verify_and_build()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(doc, indent=1) + "\n", encoding="ascii")
    print(f"PROVED: tkm_d abelian ceiling d_Z <= {doc['weight']} (touched {doc['touched_x_checks']} X-checks, "
          f"aug support {doc['augmentation_support']}, {len(doc['fundamental_cycle_holonomies'])} commutator holonomies); "
          f"wrote {args.out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
