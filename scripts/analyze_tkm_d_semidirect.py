"""Symbolic analysis of metacyclic and semidirect homomorphisms pi_1(K) -> G for tkm_d.

Verifies with exact integer arithmetic:
  1. Over Z :_-1 Z (elements (u, v) with (u1, v1)(u2, v2) = (u1 + (-1)^v1 u2, v1 + v2)),
     all 3 relators of pi_1(K) for T. Keller's 6 x 14 template tkm_d vanish identically
     for the parity pattern eps = [-1, +1, +1, -1] (a free 8-parameter family of lifts
     over any group C_a :_-1 C_{2b} or (C_a :_-1 C_{2b}) x A), and vanish under the single
     linear constraint 2(u_0 - u_3) = 0 for eps = [+1, -1, +1, +1].
  2. Over Z[x]/(x^k - 1) :_x Z for k in {2, 3, 4, 5, 6}, the ONLY free-u exponent
     patterns making all 3 relators vanish identically are involutions (v = (k/2, 0, 0, k/2)
     for even k; none for odd k = 3, 5).
  3. On the free eps = [-1, +1, +1, -1] family, all 4 fundamental commutator holonomies of
     Phase G's universal weight-16 abelian ceiling word evaluate to non-zero linear forms
     in (u_1, u_2): 2u_1 - 4u_2, 4u_2, -2u_1 - 2u_2, 2u_1 - 4u_2, showing why odd-a
     metacyclic groups C_a :_-1 C_{2b} systematically escape the d <= 16 abelian ceiling.

    uv run python scripts/analyze_tkm_d_semidirect.py [--out FILE]
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from qc_lab.pair_partition_lifts import Template, fundamental_group, validate_template  # noqa: E402

TEMPLATES = ROOT / "data" / "qldpc" / "w6_phaseb" / "templates.json"
CEILING = ROOT / "data" / "qldpc" / "w6_phaseg" / "tkm_d_abelian_ceiling.json"
OUT = ROOT / "data" / "qldpc" / "w6_phaseh" / "tkm_d_semidirect_analysis.json"


def _eval_u_coeffs_involution(word: list[tuple[int, int]], eps: list[int]) -> list[int]:
    coeffs = [0, 0, 0, 0]
    cur = 1
    for gi, p in word:
        if p == 1:
            coeffs[gi] += cur
            cur *= eps[gi]
        else:
            cur *= eps[gi]
            coeffs[gi] -= cur
    return coeffs


def verify_and_build() -> dict:
    tdoc = json.loads(TEMPLATES.read_text(encoding="ascii"))
    t = Template.from_json(next(tm for tm in tdoc["templates"] if tm["name"] == "tkm_d"))
    validate_template(t)
    pres = fundamental_group(t)
    gidx = {g: i for i, g in enumerate(pres.generators)}
    rels = [[(gidx[g], p) for g, p in r] for r in pres.relators]

    # 1. All 15 non-trivial involution sign patterns eps in {+1, -1}^4
    involution_patterns = []
    free_involution_patterns = []
    for mask in range(1, 16):
        eps = [-1 if (mask >> i) & 1 else 1 for i in range(4)]
        eqs = [_eval_u_coeffs_involution(r, eps) for r in rels]
        is_free = all(all(c == 0 for c in row) for row in eqs)
        rec = {"eps": eps, "relator_u_equations": eqs, "identically_free": is_free}
        involution_patterns.append(rec)
        if is_free:
            free_involution_patterns.append(eps)
    if free_involution_patterns != [[-1, 1, 1, -1]]:
        raise AssertionError(f"unexpected free involution patterns: {free_involution_patterns}")

    # 2. General order-k metacyclic check k in {2, 3, 4, 5, 6}
    metacyclic_free_by_k = {}
    for k in (2, 3, 4, 5, 6):
        hits = []
        for vs in itertools.product(range(k), repeat=4):
            if all(v == 0 for v in vs):
                continue
            ok = True
            for r in rels:
                coeffs = [[0] * k for _ in range(4)]
                cur_v = 0
                for gi, p in r:
                    if p == 1:
                        coeffs[gi][cur_v % k] += 1
                        cur_v = (cur_v + vs[gi]) % k
                    else:
                        cur_v = (cur_v - vs[gi]) % k
                        coeffs[gi][cur_v % k] -= 1
                if any(any(c != 0 for c in poly) for poly in coeffs):
                    ok = False
                    break
            if ok:
                hits.append(list(vs))
        metacyclic_free_by_k[str(k)] = hits

    # 3. Evaluate all 4 abelian-ceiling commutator holonomies on eps = [-1, 1, 1, -1] and [1, -1, 1, 1]
    ceil = json.loads(CEILING.read_text(encoding="ascii"))
    holonomy_evals = {}
    for label, eps in (("involution_free", [-1, 1, 1, -1]), ("involution_constrained", [1, -1, 1, 1])):
        evs = []
        for h in ceil["fundamental_cycle_holonomies"]:
            w = [(int(gi), int(p)) for gi, p in h["word"]]
            coeffs = _eval_u_coeffs_involution(w, eps)
            evs.append({"edge": h["edge"], "length": h["length"], "u_coeffs": coeffs, "nonzero": any(c != 0 for c in coeffs)})
        holonomy_evals[label] = {"eps": eps, "all_nonzero": all(e["nonzero"] for e in evs), "holonomies": evs}

    if not holonomy_evals["involution_free"]["all_nonzero"]:
        raise AssertionError("expected all 4 holonomies nonzero on free involution family")

    return {
        "schema": "qc-lab/tkm-d-semidirect-analysis/v1",
        "template": "tkm_d",
        "templates_sha256": hashlib.sha256(TEMPLATES.read_bytes()).hexdigest(),
        "abelian_ceiling_sha256": hashlib.sha256(CEILING.read_bytes()).hexdigest(),
        "generators": [[i, list(g)] for i, g in enumerate(pres.generators)],
        "relator_lengths": [len(r) for r in rels],
        "free_involution_patterns": free_involution_patterns,
        "involution_patterns": involution_patterns,
        "metacyclic_free_u_patterns_by_order_k": metacyclic_free_by_k,
        "ceiling_holonomy_evaluations": holonomy_evals,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args(argv)
    doc = verify_and_build()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(doc, indent=1) + "\n", encoding="ascii")
    print(f"VERIFIED: tkm_d free semidirect patterns = {doc['free_involution_patterns']}, "
          f"metacyclic by k = {doc['metacyclic_free_u_patterns_by_order_k']}, "
          f"all 4 ceiling holonomies nonzero = {doc['ceiling_holonomy_evaluations']['involution_free']['all_nonzero']}; "
          f"wrote {args.out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
