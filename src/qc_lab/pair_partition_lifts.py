r"""Group lifts of pair-partition templates: weight-6 CSS codes with exact construction data.

Template (the pair-partition rule of Okada and Kasai, arXiv:2607.14091, with the sparse 6 x 14
templates of T. Keller, github.com/TimoKellerMath/quantum-error-correction).  ``tx`` and ``tz``
are lists of row supports in ``{0, .., L-1}``; for every X-row ``i`` and Z-row ``j`` the overlap
``X_i cap Z_j`` is even and split into pairs ``Pi_ij`` (the pairing array).

Group lift.  Let ``G`` be a finite group (``qc_lab.finite_groups`` table, identity 0).  Assign
``a_iu in G`` to every X-incidence and ``b_ju in G`` to every Z-incidence.  The code has the
``n = L |G|`` qubits ``(u, g)`` with index ``u |G| + g``;

    X-check (i, r), r in G, acts on the qubits (u, r a_iu), u in X_i;
    Z-check (j, r), r in G, acts on the qubits (u, r b_ju), u in Z_j.

**Lemma 1 (orthogonality).**  If ``a_iu b_ju^-1 = a_iv b_jv^-1`` for every pair ``{u, v}`` in
``Pi_ij`` (the holonomy of the square ``(i, u, j, v)`` is trivial), then ``H_X H_Z^T = 0``.
*Proof.*  X-check ``(i, r)`` and Z-check ``(j, s)`` share the qubit ``(u, x)`` iff
``u in X_i cap Z_j`` and ``x = r a_iu = s b_ju``, i.e. ``a_iu b_ju^-1 = r^-1 s``.  The condition
holds for ``u`` iff it holds for the partner of ``u`` in ``Pi_ij``, so the overlap is a union of
pairs and has even size.  []

**Lemma 2 (left translations).**  For ``h in G`` the qubit permutation ``(u, x) -> (u, h x)`` maps
X-check ``(i, r)`` onto X-check ``(i, h r)`` and Z-check ``(j, r)`` onto ``(j, h r)``; it is an
automorphism of the code whose orbits on qubits are the ``L`` block columns (``G`` acts on itself
simply transitively).  Generators of these permutations are passed to the certifier, which
re-verifies them.

**Lemma 3 (gauge).**  Relabelling ``(u, x) -> (u, x c_u)``, X-checks ``(i, r) -> (i, r x_i^-1)`` and
Z-checks ``(j, r) -> (j, r y_j^-1)`` replaces ``a_iu`` by ``x_i a_iu c_u`` and ``b_ju`` by
``y_j b_ju c_u`` and gives an isomorphic code; an automorphism of ``G`` applied to all labels does
too.  Hence lifts are classified by homomorphisms ``pi_1(K) -> G`` up to conjugation, where ``K``
is the *pairing square complex* (vertices: block columns, X-rows, Z-rows; an edge per incidence; a
square per pair).  For abelian ``G = Z/P`` and torsion-free ``H_1(K)`` these are the classes of
``H^1(K; Z/P) = Hom(H_1(K), Z/P) = (Z/P)^{b_1}`` (universal coefficients), each the reduction mod
``P`` of an integer cocycle; multiplying a class by a unit of ``Z/P`` is an automorphism of
``Z/P`` and gives an isomorphic code, so the projective classes suffice.

Everything here is integer-exact (Python ints, exact Smith normal forms); no floats, no randomness.
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Iterator, Sequence
from dataclasses import dataclass

from qc_lab.finite_groups import Table, automorphisms, generated_order, inverses

Edge = tuple[str, int, int]  # ("X" | "Z", row, column)


@dataclass(frozen=True)
class Template:
    L: int
    tx: tuple[tuple[int, ...], ...]
    tz: tuple[tuple[int, ...], ...]
    pairing: tuple[tuple[int, int, tuple[tuple[int, int], ...]], ...]  # (i, j, pairs)

    @staticmethod
    def from_json(obj: dict) -> Template:
        tx = tuple(tuple(sorted(int(u) for u in r)) for r in obj["template"]["X"])
        tz = tuple(tuple(sorted(int(u) for u in r)) for r in obj["template"]["Z"])
        cells = []
        for c in obj["pairing"]:
            pairs = tuple(tuple(sorted((int(p[0]), int(p[1])))) for p in c["pairs"])
            cells.append((int(c["X"]), int(c["Z"]), tuple(sorted(pairs))))
        return Template(L=int(obj.get("L", 1 + max(max(r) for r in tx + tz))), tx=tx, tz=tz, pairing=tuple(sorted(cells)))

    def edges(self) -> list[Edge]:
        """Edge order used everywhere: X-rows in order (columns ascending), then Z-rows."""
        return [("X", i, u) for i, r in enumerate(self.tx) for u in r] + [("Z", j, u) for j, r in enumerate(self.tz) for u in r]


def validate_template(t: Template, *, row_weight: int = 6) -> dict[str, int]:
    """Check the template and pairing array; return degree statistics.  Raises ``ValueError``."""
    L = t.L
    for rows in (t.tx, t.tz):
        for r in rows:
            if len(r) != row_weight or len(set(r)) != len(r) or any(not 0 <= u < L for u in r):
                raise ValueError("bad template row")
    deg_x = [sum(u in r for r in t.tx) for u in range(L)]
    deg_z = [sum(u in r for r in t.tz) for u in range(L)]
    if min(deg_x + deg_z) < 1:
        raise ValueError("a block column is unused")
    cells = {(i, j): pairs for i, j, pairs in t.pairing}
    if len(cells) != len(t.pairing):
        raise ValueError("duplicate pairing cell")
    for i, rx in enumerate(t.tx):
        for j, rz in enumerate(t.tz):
            ov = sorted(set(rx) & set(rz))
            if len(ov) % 2:
                raise ValueError("odd overlap between an X-row and a Z-row")
            pairs = cells.get((i, j), ())
            if sorted(u for p in pairs for u in p) != ov:
                raise ValueError(f"pairing of cell ({i}, {j}) is not a perfect matching of the overlap")
    if any(not (0 <= i < len(t.tx) and 0 <= j < len(t.tz)) for i, j in cells):
        raise ValueError("pairing cell out of range")
    # girth rule of Okada-Kasai: no pair twice in one row or one column of the pairing array
    for axis in (0, 1):
        seen: dict[tuple[int, tuple[int, int]], int] = {}
        for i, j, pairs in t.pairing:
            key_row = (i, j)[axis]
            for p in pairs:
                if (key_row, p) in seen:
                    raise ValueError("pairing array violates the girth rule")
                seen[(key_row, p)] = 1
    return {
        "deg_x_2": deg_x.count(2), "deg_x_3": deg_x.count(3), "deg_z_2": deg_z.count(2), "deg_z_3": deg_z.count(3),
        "max_deg_x": max(deg_x), "max_deg_z": max(deg_z), "squares": sum(len(p) for _, _, p in t.pairing),
    }


# ----------------------------------------------------------------------------- integer linear algebra

def smith_normal_form(a: Sequence[Sequence[int]]) -> tuple[list[list[int]], list[list[int]], list[list[int]]]:
    """``(U, D, V)`` with ``U a V = D`` diagonal (``d_1 | d_2 | ..``, ``d_i >= 0``), ``U``, ``V`` unimodular."""
    m = len(a)
    n = len(a[0]) if m else 0
    d = [list(map(int, row)) for row in a]
    u = [[int(i == j) for j in range(m)] for i in range(m)]
    v = [[int(i == j) for j in range(n)] for i in range(n)]

    def row_op(mat: list[list[int]], dst: int, src: int, c: int) -> None:
        if c:
            rs, rd = mat[src], mat[dst]
            for k in range(len(rd)):
                rd[k] += c * rs[k]

    def col_op(mat: list[list[int]], dst: int, src: int, c: int) -> None:
        if c:
            for row in mat:
                row[dst] += c * row[src]

    def swap_cols(mat: list[list[int]], x: int, y: int) -> None:
        for row in mat:
            row[x], row[y] = row[y], row[x]

    t = 0
    while t < min(m, n):
        piv = None
        for i in range(t, m):
            for j in range(t, n):
                if d[i][j] and (piv is None or abs(d[i][j]) < abs(d[piv[0]][piv[1]])):
                    piv = (i, j)
        if piv is None:
            break
        i, j = piv
        d[t], d[i] = d[i], d[t]
        u[t], u[i] = u[i], u[t]
        swap_cols(d, t, j)
        swap_cols(v, t, j)
        while True:
            changed = False
            for i in range(t + 1, m):
                if d[i][t]:
                    q = d[i][t] // d[t][t]
                    row_op(d, i, t, -q)
                    row_op(u, i, t, -q)
                    if d[i][t]:
                        d[t], d[i] = d[i], d[t]
                        u[t], u[i] = u[i], u[t]
                        changed = True
            for j in range(t + 1, n):
                if d[t][j]:
                    q = d[t][j] // d[t][t]
                    col_op(d, j, t, -q)
                    col_op(v, j, t, -q)
                    if d[t][j]:
                        swap_cols(d, t, j)
                        swap_cols(v, t, j)
                        changed = True
            if changed:
                continue
            bad = next(((i, j) for i in range(t + 1, m) for j in range(t + 1, n) if d[i][j] % d[t][t]), None)
            if bad is None:
                break
            row_op(d, t, bad[0], 1)
            row_op(u, t, bad[0], 1)
        if d[t][t] < 0:
            d[t] = [-x for x in d[t]]
            u[t] = [-x for x in u[t]]
        t += 1
    # exact check of the decomposition
    ua = [[sum(u[i][k] * a[k][j] for k in range(m)) for j in range(n)] for i in range(m)]
    if [[sum(ua[i][k] * v[k][j] for k in range(n)) for j in range(n)] for i in range(m)] != d:
        raise AssertionError("Smith normal form check failed")
    return u, d, v


def unimodular_inverse(mat: Sequence[Sequence[int]]) -> list[list[int]]:
    from fractions import Fraction

    n = len(mat)
    aug = [[Fraction(x) for x in row] + [Fraction(int(i == j)) for j in range(n)] for i, row in enumerate(mat)]
    for c in range(n):
        p = next(r for r in range(c, n) if aug[r][c] != 0)
        aug[c], aug[p] = aug[p], aug[c]
        pv = aug[c][c]
        aug[c] = [x / pv for x in aug[c]]
        for r in range(n):
            if r != c and aug[r][c] != 0:
                f = aug[r][c]
                aug[r] = [x - f * y for x, y in zip(aug[r], aug[c], strict=True)]
    out = []
    for row in aug:
        vals = row[n:]
        if any(x.denominator != 1 for x in vals):
            raise ValueError("matrix is not unimodular")
        out.append([int(x) for x in vals])
    return out


# ----------------------------------------------------------------------------- the square complex

def coboundaries(t: Template) -> tuple[list[list[int]], list[list[int]]]:
    """``(d0, d1)``: ``d0`` (edges x vertices) and ``d1`` (squares x edges) of the pairing square complex.

    Vertices: block columns ``0..L-1``, X-rows ``L..L+J-1``, Z-rows ``L+J..``.  The value of an edge
    transforms as ``a_iu -> x_i a_iu c_u``, so for ``Z`` coefficients ``(d0 c)(i, u) = c_u - c_{row i}``;
    the square ``(i, u, j, v)`` reads ``a_iu - b_ju - a_iv + b_jv``.
    """
    edges = t.edges()
    eidx = {e: k for k, e in enumerate(edges)}
    J = len(t.tx)
    nv = t.L + J + len(t.tz)
    d0 = [[0] * nv for _ in edges]
    for k, (kind, i, u) in enumerate(edges):
        d0[k][u] += 1
        d0[k][t.L + i if kind == "X" else t.L + J + i] -= 1
    d1 = []
    for i, j, pairs in t.pairing:
        for u, v in pairs:
            row = [0] * len(edges)
            row[eidx[("X", i, u)]] += 1
            row[eidx[("Z", j, u)]] -= 1
            row[eidx[("X", i, v)]] -= 1
            row[eidx[("Z", j, v)]] += 1
            d1.append(row)
    return d0, d1


@dataclass(frozen=True)
class Cohomology:
    b1: int
    torsion: tuple[int, ...]  # invariant factors > 1 of d1 = torsion of H_1(K)
    basis: tuple[tuple[int, ...], ...]  # integer cocycles whose classes are a Z-basis of H^1(K; Z)


def cohomology(t: Template) -> Cohomology:
    d0, d1 = coboundaries(t)
    ne = len(d0)
    _, dd, v = smith_normal_form(d1)
    r = sum(1 for i in range(min(len(dd), ne)) if dd[i][i])
    torsion = tuple(dd[i][i] for i in range(r) if dd[i][i] > 1)
    vinv = unimodular_inverse(v)
    y = [[sum(vinv[i][k] * d0[k][c] for k in range(ne)) for c in range(len(d0[0]))] for i in range(ne)]
    if any(y[i][c] for i in range(r) for c in range(len(d0[0]))):
        raise AssertionError("d1 d0 != 0")
    coords = y[r:]  # coordinates of im d0 inside ker d1 = span of v[:, r:]
    u2, dd2, _ = smith_normal_form(coords)
    rho = sum(1 for i in range(min(len(dd2), len(dd2[0]))) if dd2[i][i])
    if any(dd2[i][i] != 1 for i in range(rho)):
        raise AssertionError("im d0 is not saturated in ker d1")
    u2inv = unimodular_inverse(u2)
    kdim = ne - r
    basis = []
    for mcol in range(rho, kdim):
        col = [u2inv[a][mcol] for a in range(kdim)]
        z = tuple(sum(v[e][r + a] * col[a] for a in range(kdim)) for e in range(ne))
        if any(sum(x * y2 for x, y2 in zip(row, z, strict=True)) for row in d1):
            raise AssertionError("basis vector is not a cocycle")
        basis.append(z)
    return Cohomology(b1=len(basis), torsion=torsion, basis=tuple(basis))


def projective_classes(p: int, b1: int) -> list[tuple[int, ...]]:
    """Representatives of primitive vectors of ``(Z/p)^b1`` modulo multiplication by units (least multiple)."""
    units = [u for u in range(1, p) if math.gcd(u, p) == 1]
    out = []
    for vec in itertools.product(range(p), repeat=b1):
        g = 0
        for x in vec:
            g = math.gcd(g, x)
        if math.gcd(g, p) != 1:
            continue
        if min(tuple((u * x) % p for x in vec) for u in units) == vec:
            out.append(vec)
    return out


def cyclic_exponents(coh: Cohomology, cls: Sequence[int], p: int) -> list[int]:
    return [sum(c * z[e] for c, z in zip(cls, coh.basis, strict=True)) % p for e in range(len(coh.basis[0]))]


# ----------------------------------------------------------------------------- fundamental group

Word = list[tuple[Edge, int]]


def _free_reduce(w: Word) -> Word:
    out: Word = []
    for g, s in w:
        if out and out[-1][0] == g and out[-1][1] == -s:
            out.pop()
        else:
            out.append((g, s))
    return out


def _cyclic_reduce(w: Word) -> Word:
    w = _free_reduce(w)
    while len(w) >= 2 and w[0][0] == w[-1][0] and w[0][1] == -w[-1][1]:
        w = w[1:-1]
    return w


def _inv(w: Word) -> Word:
    return [(g, -s) for g, s in reversed(w)]


@dataclass(frozen=True)
class Presentation:
    tree: frozenset[Edge]
    generators: tuple[Edge, ...]
    relators: tuple[tuple[tuple[Edge, int], ...], ...]
    eliminated: tuple[tuple[Edge, tuple[tuple[Edge, int], ...]], ...]  # in elimination order


def fundamental_group(t: Template) -> Presentation:
    """Presentation of ``pi_1(K)`` by Tietze eliminations (generators: edges off a BFS spanning tree).

    Every eliminated edge value is a word in edges eliminated later or surviving, so evaluating the
    eliminations in reverse order reconstructs all edge values from the surviving generators.
    """
    J = len(t.tx)
    edges = t.edges()

    def vert(kind: str, i: int) -> int:
        return t.L + i if kind == "X" else t.L + J + i

    adj: dict[int, list[tuple[int, Edge]]] = {}
    for e in edges:
        a, b = vert(e[0], e[1]), e[2]
        adj.setdefault(a, []).append((b, e))
        adj.setdefault(b, []).append((a, e))
    root = vert("X", 0)
    seen = {root}
    tree: set[Edge] = set()
    queue = [root]
    while queue:
        x = queue.pop(0)
        for y, e in adj[x]:
            if y not in seen:
                seen.add(y)
                tree.add(e)
                queue.append(y)
    if len(seen) != t.L + J + len(t.tz):
        raise ValueError("template graph is disconnected")

    def sym(e: Edge) -> Word:
        return [] if e in tree else [(e, 1)]

    rels: list[Word] = []
    for i, j, pairs in t.pairing:
        for u, v in pairs:
            w = _cyclic_reduce(sym(("X", i, u)) + _inv(sym(("Z", j, u))) + sym(("Z", j, v)) + _inv(sym(("X", i, v))))
            if w:
                rels.append(w)
    gens = {e for e in edges if e not in tree}
    elim: list[tuple[Edge, Word]] = []
    while True:
        best = None
        for ri, r in enumerate(rels):
            counts: dict[Edge, int] = {}
            for g, _ in r:
                counts[g] = counts.get(g, 0) + 1
            for g in sorted(counts):
                if counts[g] == 1 and (best is None or len(r) < best[0]):
                    best = (len(r), ri, g)
        if best is None:
            break
        _, ri, g = best
        r = rels.pop(ri)
        pos = next(k for k, (h, _) in enumerate(r) if h == g)
        s = r[pos][1]
        val = _inv(r[:pos]) + _inv(r[pos + 1:])  # A g^s B = 1  =>  g^s = A^-1 B^-1
        val = _free_reduce(val if s == 1 else _inv(val))
        elim.append((g, val))
        gens.discard(g)
        new = []
        for r2 in rels:
            w: Word = []
            for h, s2 in r2:
                w.extend((val if s2 == 1 else _inv(val)) if h == g else [(h, s2)])
            w = _cyclic_reduce(w)
            if w:
                new.append(w)
        rels = new
    return Presentation(
        tree=frozenset(tree),
        generators=tuple(sorted(gens)),
        relators=tuple(tuple(r) for r in rels),
        eliminated=tuple((g, tuple(w)) for g, w in elim),
    )


def _evaluate(word: Sequence[tuple[Edge, int]], assign: dict[Edge, int], table: Table, inv: list[int]) -> int:
    x = 0
    for g, s in word:
        y = assign[g]
        x = table[x][y if s == 1 else inv[y]]
    return x


def square_holonomies_trivial(t: Template, labels: dict[Edge, int], table: Table) -> bool:
    inv = inverses(table)
    for i, j, pairs in t.pairing:
        for u, v in pairs:
            if table[labels[("X", i, u)]][inv[labels[("Z", j, u)]]] != table[labels[("X", i, v)]][inv[labels[("Z", j, v)]]]:
                return False
    return True


def canonical_tuples(m: int, length: int, auts: Sequence[Sequence[int]]) -> Iterator[tuple[int, ...]]:
    """Tuples in ``G^length`` that are lexicographically least in their orbit under ``auts`` (a group of
    automorphisms given as element images).  A prefix that some automorphism makes smaller has no
    canonical extension (the first difference lies in the prefix), so such prefixes are pruned."""
    nontrivial = [phi for phi in auts if any(phi[x] != x for x in range(m))]

    def rec(prefix: list[int]) -> Iterator[tuple[int, ...]]:
        if len(prefix) == length:
            yield tuple(prefix)
            return
        for x in range(m):
            p = prefix + [x]
            tp = tuple(p)
            if any(tuple(phi[y] for y in p) < tp for phi in nontrivial):
                continue
            yield from rec(p)

    yield from rec([])


def homomorphism_lifts(t: Template, table: Table, *, surjective: bool = True) -> Iterator[tuple[tuple[int, ...], list[int]]]:
    """Homomorphisms ``pi_1(K) -> G``, one per orbit of ``Aut(G)`` (which contains conjugation), as
    (generator values, labels).  ``labels`` gives the element of every edge in ``Template.edges()``
    order.  Codes in one ``Aut(G)``-orbit are isomorphic (Lemma 3).  With ``surjective=True`` only lifts
    whose labels generate ``G`` are returned (otherwise the Tanner graph is ``[G : H]`` copies of an
    ``H``-lift, a direct sum)."""
    pres = fundamental_group(t)
    inv = inverses(table)
    m = len(table)
    auts = automorphisms(table)
    edges = t.edges()
    for vals in canonical_tuples(m, len(pres.generators), auts):
        assign = dict(zip(pres.generators, vals, strict=True))
        if any(_evaluate(r, assign, table, inv) for r in pres.relators):
            continue
        full = dict(assign)
        for e in pres.tree:
            full[e] = 0
        for g, w in reversed(pres.eliminated):
            full[g] = _evaluate(w, full, table, inv)
        labels = [full[e] for e in edges]
        if surjective and generated_order(table, labels) != m:
            continue
        if not square_holonomies_trivial(t, full, table):
            raise AssertionError("reconstructed lift violates a square condition")
        yield vals, labels


# ----------------------------------------------------------------------------- the code

def lift_checks(t: Template, table: Table, labels: Sequence[int]) -> tuple[list[list[int]], list[list[int]]]:
    """Row supports of ``H_X`` (rows ``i |G| + r``) and ``H_Z`` (rows ``j |G| + r``), qubit ``u |G| + g``."""
    m = len(table)
    edges = t.edges()
    if len(labels) != len(edges) or any(not 0 <= x < m for x in labels):
        raise ValueError("bad edge labels")
    lab = dict(zip(edges, labels, strict=True))
    hx = [sorted(u * m + table[r][lab[("X", i, u)]] for u in row) for i, row in enumerate(t.tx) for r in range(m)]
    hz = [sorted(u * m + table[r][lab[("Z", j, u)]] for u in row) for j, row in enumerate(t.tz) for r in range(m)]
    return hx, hz


def left_translation_generators(L: int, table: Table, gens: Sequence[int]) -> list[list[int]]:
    """Qubit permutations ``(u, x) -> (u, h x)`` for ``h`` in ``gens`` (image form)."""
    m = len(table)
    return [[(q // m) * m + table[h][q % m] for q in range(L * m)] for h in gens]


def canonical_input_text(n: int, hx: Sequence[Sequence[int]], hz: Sequence[Sequence[int]], gens: Sequence[Sequence[int]]) -> str:
    """The input format of ``scripts/certify_w6_cluster.c``."""
    lines = [f"{n} {len(hx)} {len(hz)} {len(gens)}"]
    lines += [f"{len(r)} " + " ".join(map(str, r)) for r in hx]
    lines += [f"{len(r)} " + " ".join(map(str, r)) for r in hz]
    lines += [" ".join(map(str, g)) for g in gens]
    return "\n".join(lines) + "\n"
