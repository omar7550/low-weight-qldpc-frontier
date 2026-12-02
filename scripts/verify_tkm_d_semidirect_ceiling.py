"""Symbolic proof over S = Z^4 :_eps Z^4 (eps = [-1, 1, 1, -1]) of the exact
involution-semidirect weight-18 ceiling mechanism for tkm_d.

Constructs explicit 18-qubit vectors c_Z, c_X in F_2[S]^14 over the universal
involution-semidirect quotient S = Z^4 :_eps Z^4 of pi_1(K) (elements (u, v) in Z^4 x Z^4
with multiplication (u1, v1)(u2, v2) = (u1 + (-1)^{v1_0 + v1_3} u2, v1 + v2)) and verifies
with exact integer arithmetic:
  1. All 3 relators of pi_1(K) evaluate to the identity ((0,0,0,0), (0,0,0,0)) in S, so
     the diagonal generator map g_i -> (e_i, e_i) induces a well-defined homomorphism
     pi_1(K) -> S through which every involution-semidirect lift
     phi: pi_1(K) -> (C_a :_-1 C_{2b}) x A with eps = [-1, 1, 1, -1] factors via the
     homomorphism S -> (C_a :_-1 C_{2b}) x A sending (e_i, 0) -> (u_i, 0) and
     (0, e_i) -> (0, v_i) (determined uniquely on the diagonal image of pi_1(K), not
     claimed unique on all of S).
  2. H_X(S) * c_Z = 0 identically in F_2[S]^6 (22 touched X-checks, all of degree 2) and
     H_Z(S) * c_X = 0 identically in F_2[S]^6 (22 touched Z-checks, all of degree 2).
  3. Under the abelianization quotient pi_V: S -> Z^4 sending (u, v) -> v, the exact
     symplectic overlap polynomial P_X = <z16_abelian, pi_V(c_X)> in F_2[Z^4] (where
     z16_abelian in ker(H_X(Z^4)) is Phase G's verified universal weight-16 Z-codeword)
     is nonzero with 10 explicit shifts in Z^4. Since z16_abelian is orthogonal to all
     of rowspace(H_X(G^ab)), for EVERY lift phi: pi_1(K) -> (C_a :_-1 C_{2b}) x A with
     eps = [-1, 1, 1, -1] whose abelianization pushforward satisfies pi_ab_*(P_X) != 0 in
     F_2[G^ab], the pushforward phi_*(c_X) lies in ker(H_Z(G)) \\ rowspace(H_X(G)) and has
     weight <= 18, proving d_X <= 18 (hence d <= 18).
  4. Independently verifies that both c_Z and c_X push forward to nontrivial logicals
     outside rowspace(H_other) on the 3, 8, and 24 normalized cyclic-quotient choices
     (v_0, v_1, v_2, v_3) = (1, a, b, 1) with (a, b) != (0, 0) over C_2, C_3, and C_5
     (35 normalized choices total).

    uv run python scripts/verify_tkm_d_semidirect_ceiling.py [--out FILE]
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

from qc_lab.pair_partition_lifts import Template, fundamental_group, lift_checks, validate_template, _evaluate  # noqa: E402

TEMPLATES = ROOT / "data" / "qldpc" / "w6_phaseb" / "templates.json"
ABELIAN_CEILING = ROOT / "data" / "qldpc" / "w6_phaseg" / "tkm_d_abelian_ceiling.json"
OUT = ROOT / "data" / "qldpc" / "w6_phaseh" / "tkm_d_semidirect_ceiling.json"

EPS = (-1, 1, 1, -1)

UNIVERSAL_Z18_S: list[tuple[int, tuple[int, int, int, int], tuple[int, int, int, int]]] = [
    (0, (0, -2, 0, 0), (0, -2, 0, 0)),
    (0, (0, 0, 0, 0), (0, 0, 0, 0)),
    (1, (0, 0, 0, 0), (0, 0, 0, 0)),
    (3, (0, -1, -2, 1), (0, 1, 2, -1)),
    (5, (0, -1, -2, 1), (0, -1, -2, 1)),
    (6, (0, -2, 0, 0), (0, -2, 0, 0)),
    (8, (0, -1, -2, 1), (0, 1, 2, -1)),
    (8, (0, 0, 0, 0), (0, 0, 0, 0)),
    (9, (0, -2, -2, 0), (0, 0, 0, 0)),
    (9, (0, -1, -1, 0), (0, 1, 1, 0)),
    (10, (-1, -3, -2, 1), (-1, -3, -2, 1)),
    (10, (-1, -2, -1, 1), (-1, -2, -1, 1)),
    (11, (0, -2, -2, 1), (0, -2, -2, 1)),
    (11, (0, -1, -2, 1), (0, -1, -2, 1)),
    (11, (0, -1, -1, 1), (0, -1, -1, 1)),
    (12, (-1, -3, -2, 1), (-1, -3, -2, 1)),
    (12, (-1, -2, -1, 1), (-1, -2, -1, 1)),
    (13, (0, -2, 0, 0), (0, -2, 0, 0)),
]

UNIVERSAL_X18_S: list[tuple[int, tuple[int, int, int, int], tuple[int, int, int, int]]] = [
    (1, (0, 0, -1, 1), (0, 0, -1, 1)),
    (1, (0, 0, 0, 0), (0, 0, 0, 0)),
    (1, (0, 1, 1, 0), (0, 1, 1, 0)),
    (2, (0, -1, 0, 0), (0, -1, 0, 0)),
    (2, (0, 0, 1, 0), (0, 0, 1, 0)),
    (2, (0, 1, -1, 1), (0, -1, -1, 1)),
    (3, (0, 0, 0, 0), (0, 0, 0, 0)),
    (3, (0, 1, 1, 0), (0, 1, 1, 0)),
    (4, (-1, -3, 0, 1), (-1, -3, 0, 1)),
    (6, (0, -1, 1, 0), (0, -1, 1, 0)),
    (7, (0, 0, -1, 1), (0, 0, -1, 1)),
    (7, (0, 0, 0, 0), (0, 0, 0, 0)),
    (7, (0, 0, 1, 0), (0, 0, 1, 0)),
    (7, (0, 1, 1, 0), (0, 1, 1, 0)),
    (9, (0, 0, -1, 1), (0, 0, -1, 1)),
    (10, (-1, -2, -1, 1), (-1, -2, -1, 1)),
    (13, (0, -1, 1, 0), (0, -1, 1, 0)),
    (13, (0, 0, -3, 1), (0, -2, -1, 1)),
]

SElem = tuple[tuple[int, int, int, int], tuple[int, int, int, int]]
S_ID: SElem = ((0, 0, 0, 0), (0, 0, 0, 0))


def _s_sig(v: tuple[int, int, int, int]) -> int:
    return -1 if ((v[0] + v[3]) & 1) else 1


def _s_mul(a: SElem, b: SElem) -> SElem:
    u1, v1 = a
    u2, v2 = b
    sg = _s_sig(v1)
    return (
        (u1[0] + sg * u2[0], u1[1] + sg * u2[1], u1[2] + sg * u2[2], u1[3] + sg * u2[3]),
        (v1[0] + v2[0], v1[1] + v2[1], v1[2] + v2[2], v1[3] + v2[3]),
    )


def _s_inv(a: SElem) -> SElem:
    u, v = a
    sg = _s_sig(v)
    return ((-sg * u[0], -sg * u[1], -sg * u[2], -sg * u[3]), (-v[0], -v[1], -v[2], -v[3]))


def _s_gen(gi: int) -> SElem:
    e = tuple(1 if i == gi else 0 for i in range(4))
    return (e, e)  # type: ignore[return-value]


def _s_eval(word: list[tuple[int, int]]) -> SElem:
    cur = S_ID
    for gi, p in word:
        g = _s_gen(gi)
        cur = _s_mul(cur, g if p == 1 else _s_inv(g))
    return cur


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


def _verify_sector_syndrome(
    eS: dict[tuple[str, int, int], SElem],
    word: list[tuple[int, tuple[int, int, int, int], tuple[int, int, int, int]]],
    check_kind: str,
    check_rows: tuple[tuple[int, ...], ...],
) -> dict:
    if len(word) != 18 or len(set(word)) != 18:
        raise AssertionError("word must have 18 distinct (col, u, v) entries")
    touched: dict[tuple[int, SElem], int] = collections.defaultdict(int)
    for col, uvec, vvec in word:
        el: SElem = (uvec, vvec)
        for i, row in enumerate(check_rows):
            if col in row:
                rS = _s_mul(el, _s_inv(eS[(check_kind, i, col)]))
                touched[(i, rS)] += 1
    if any(c % 2 != 0 for c in touched.values()):
        raise AssertionError("nonzero universal syndrome in F_2[S]")
    if any(c != 2 for c in touched.values()):
        raise AssertionError("expected every touched check to have degree 2")
    aug = [0] * 14
    for col, _, _ in word:
        aug[col] ^= 1
    return {
        "weight": len(word),
        "touched_checks": len(touched),
        "all_touched_checks_degree_2": True,
        "universal_syndrome_zero": True,
        "augmentation_support": [u for u, bit in enumerate(aug) if bit],
        "word_S": [{"col": col, "u": list(u), "v": list(v)} for col, u, v in word],
    }


def verify_and_build() -> dict:
    tdoc = json.loads(TEMPLATES.read_text(encoding="ascii"))
    t = Template.from_json(next(tm for tm in tdoc["templates"] if tm["name"] == "tkm_d"))
    validate_template(t)
    pres = fundamental_group(t)
    gidx = {g: i for i, g in enumerate(pres.generators)}

    # 1. All 3 relators vanish identically in S
    for ri, r in enumerate(pres.relators):
        if _s_eval([(gidx[g], p) for g, p in r]) != S_ID:
            raise AssertionError(f"relator {ri} does not vanish in S")

    eS: dict[tuple[str, int, int], SElem] = {g: _s_gen(gidx[g]) for g in pres.generators}
    for e in pres.tree:
        eS[e] = S_ID
    for g, w in reversed(pres.eliminated):
        cur = S_ID
        for h, s in w:
            cur = _s_mul(cur, eS[h] if s == 1 else _s_inv(eS[h]))
        eS[g] = cur

    # 2. Universal zero syndrome in F_2[S]^6 for both c_Z and c_X
    sec_z = _verify_sector_syndrome(eS, UNIVERSAL_Z18_S, "X", t.tx)
    sec_x = _verify_sector_syndrome(eS, UNIVERSAL_X18_S, "Z", t.tz)

    # 3. Exact symplectic pairing P_X = <z16_abelian, pi_V(c_X)> in F_2[Z^4]
    ac = json.loads(ABELIAN_CEILING.read_text(encoding="ascii"))
    z16 = [(int(e["col"]), tuple(int(x) for x in e["z4_shift"])) for e in ac["word_z4"]]
    ov: dict[tuple[int, int, int, int], int] = collections.defaultdict(int)
    for cz, vz in z16:
        for cx, _ux, vx in UNIVERSAL_X18_S:
            if cz == cx:
                diff = (vz[0] - vx[0], vz[1] - vx[1], vz[2] - vx[2], vz[3] - vx[3])
                ov[diff] ^= 1
    px_shifts = sorted([list(d) for d, bit in ov.items() if bit == 1])
    if len(px_shifts) == 0:
        raise AssertionError("symplectic pairing polynomial P_X vanished")

    # 4. Exact prime-quotient nontriviality check for C_p (p in {2, 3, 5})
    prime_checks = {}
    for p in (2, 3, 5):
        tab = [[(a + b) % p for b in range(p)] for a in range(p)]
        inv = [(p - a) % p for a in range(p)]
        tested = 0
        for v1 in range(p):
            for v2 in range(p):
                if v1 == 0 and v2 == 0:
                    continue
                vals = [1 % p, v1, v2, 1 % p]
                tested += 1
                assign = dict(zip(pres.generators, vals, strict=True))
                full = dict(assign)
                for e in pres.tree:
                    full[e] = 0
                for ge, w in reversed(pres.eliminated):
                    full[ge] = _evaluate(w, full, tab, inv)
                lab = [full[e] for e in t.edges()]
                hx, hz = lift_checks(t, tab, lab)
                hx_m = [[1 if q in r else 0 for q in range(14 * p)] for r in hx]
                hz_m = [[1 if q in r else 0 for q in range(14 * p)] for r in hz]

                def _push(word: list[tuple[int, tuple[int, int, int, int], tuple[int, int, int, int]]]) -> list[int]:
                    vec = [0] * (14 * p)
                    for col, _u, vvec in word:
                        V = sum(vvec[i] * vals[i] for i in range(4)) % p
                        vec[col * p + V] ^= 1
                    return vec

                if _in_rowspace_gf2(hz_m, _push(UNIVERSAL_Z18_S)):
                    raise AssertionError(f"c_Z trivial on C_{p} for {(v1, v2)}")
                if _in_rowspace_gf2(hx_m, _push(UNIVERSAL_X18_S)):
                    raise AssertionError(f"c_X trivial on C_{p} for {(v1, v2)}")
        prime_checks[f"C_{p}"] = {"nonzero_pairs_tested": tested, "all_Z_nontrivial": True, "all_X_nontrivial": True}

    return {
        "schema": "qc-lab/tkm-d-semidirect-ceiling/v1",
        "template": "tkm_d",
        "templates_sha256": hashlib.sha256(TEMPLATES.read_bytes()).hexdigest(),
        "abelian_ceiling_sha256": hashlib.sha256(ABELIAN_CEILING.read_bytes()).hexdigest(),
        "eps": list(EPS),
        "relators_vanish_in_S": True,
        "theorem": (
            "Over the universal involution-semidirect quotient S = Z^4 :_eps Z^4 (eps = [-1, 1, 1, -1]) "
            "of pi_1(K) for tkm_d, explicit weight-18 vectors c_Z in ker(H_X(S)) and c_X in ker(H_Z(S)) "
            "exist with identically zero universal syndrome (22 degree-2 checks each). Under abelianization "
            "pi_V: S -> Z^4, the exact symplectic pairing <z16_abelian, pi_V(c_X)> in F_2[Z^4] is a "
            "10-term nonzero polynomial P_X; therefore c_X is nontrivial in F_2[S]^14, and for EVERY finite "
            "involution-semidirect lift phi: pi_1(K) -> (C_a :_-1 C_{2b}) x A (eps = [-1, 1, 1, -1]) with "
            "pi_ab_*(P_X) != 0 in F_2[G^ab], d_X <= 18 (hence d <= 18)."
        ),
        "sector_Z": sec_z,
        "sector_X": sec_x,
        "symplectic_pairing_P_X_in_Z4": {
            "nonzero": True,
            "num_terms": len(px_shifts),
            "shifts": px_shifts,
        },
        "prime_cyclic_quotient_nontriviality": prime_checks,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args(argv)
    doc = verify_and_build()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(doc, indent=1) + "\n", encoding="ascii")
    print(f"PROVED: tkm_d involution-semidirect weight-18 universal codewords over S "
          f"(c_Z wt={doc['sector_Z']['weight']}, c_X wt={doc['sector_X']['weight']}, "
          f"P_X terms={doc['symplectic_pairing_P_X_in_Z4']['num_terms']}, "
          f"3/8/24 normalized C_2/C_3/C_5 choices all nontrivial); wrote {args.out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
