#!/usr/bin/env python3
"""Render the hero figure of the low-weight CSS qLDPC release (2880 x 1620 px, lossless RGB PNG).

Left panel, check weight <= 6: k d^2 / n against the number of physical qubits n for the exact-certified weight-6
lift codes of Phase B (groups of order 9 to 25) and Phase C (order 32 to 47) that are new points of the (n, k, d)
frontier of the comparison set (every published and board CSS code with check weight <= 6 and n <= 800). The dashed
line is the best k d^2 / n of the comparison set with n' <= n.

Right panel, CSS check weight <= 8: distance d against k (log scale) for the 29 exact-certified weight-8 two-block
codes that are new against the 7,029 reference entries (CSS, check weight <= 8, n <= 200). Gold rings mark the five
codes that have no confirmed dominator at any check weight or code type.

Every number printed on the figure is computed here from the committed data and cross-checked by assertions:

    data/qldpc/w6_phaseb/   w6_phaseb_exact_distances.json, crosscheck_exactB.json
    data/qldpc/w6_phasec/   w6_phasec_exact_distances.json, frontier_comparison.json, crosscheck_exactB.json,
                            prior_art_w6_snapshot_n800.json, baselines.json
    data/qldpc_w8/          w8_exact_distances.json, frontier_w8_n200.json, records_prior_art.json,
                            records_prior_art_extended.json, crosscheck/*.dist.json

The (n, k, d) dominance of every plotted code is recomputed here (direct sums included) and must reproduce the
committed comparisons. The wording follows docs/qldpc_w6_phasec_note.md and docs/qldpc_w8_frontier_note.md.
A layout gate fails the run if any label overlaps another label, a marker or a line, or leaves the canvas.

Run (the repository root is the fourth parent of this file unless --data-root is given):

    uv run --no-project --with matplotlib --with numpy --with pillow python figures/make_hero_figure.py

Fonts: Spectral, Poppins and IBM Plex Mono (SIL Open Font License 1.1), fetched once from a pinned google/fonts
commit into ``figures/fonts/`` (or --font-dir) and verified by SHA-256; licence texts are stored alongside them.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import urllib.request
import warnings
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

import numpy as np
from PIL import Image

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager, patheffects  # noqa: E402
from matplotlib.colors import to_rgba_array  # noqa: E402
from matplotlib.ft2font import FT2Font, LoadFlags  # noqa: E402
from matplotlib.patches import Circle, Polygon  # noqa: E402
from matplotlib.textpath import TextPath  # noqa: E402

HERE = Path(__file__).resolve().parent
DEFAULT_ROOT = Path(__file__).resolve().parents[3]
OUT_NAME = "qldpc_frontier_hero.png"

W, H, DPI = 2880, 1620, 200

# ------------------------------------------------------------------------------------------------
# Fonts (OFL), pinned to one google/fonts commit and verified by hash
# ------------------------------------------------------------------------------------------------

FONT_COMMIT = "5026800714d07231937d92eb4cceabf06e05d74e"
FONT_FILES = {
    "spectral/Spectral-Light.ttf": "a2a530303d326473b69ab7863b879e9203ec747e51d5fa7c7b19e0e975e00740",
    "spectral/Spectral-LightItalic.ttf": "4cb424aeb1d6b822e9ce6213789afeabd403c6765fc7339e184c27ae4d6a6b01",
    "spectral/Spectral-Regular.ttf": "c89021dc20720c8d0dcf40b0b2f6e00c13665fa8041717f581396f51b8c78f5d",
    "spectral/Spectral-Italic.ttf": "7ec97244259db4008c4b1224c7914e5371c797c0044af9d85c2d761ba0e5f787",
    "spectral/Spectral-Medium.ttf": "f385bc588599c879112272711d4acecc126674009d747a27284f59e93a240e83",
    "spectral/Spectral-MediumItalic.ttf": "82388c41e76d6417ce9947418fa2cda1ed99f24d4ff295b2f05572178127663f",
    "spectral/Spectral-SemiBold.ttf": "5f86915a744832ecf6e4a17ab04bea091b9fa992ef5164ff65ae34c1da2fe94b",
    "poppins/Poppins-Light.ttf": "650ba57fa99d12ec40c31ccfb680be656be4497fbe14164617d67e32ffe9cd46",
    "poppins/Poppins-Regular.ttf": "7e65201e9b79159e2300267cc885e16c8dcef2424cdfa09a29bfb0980a94a7ba",
    "poppins/Poppins-Medium.ttf": "90373e7d838d32468438fc3e152dca0bdb12edcab99ea639f158790b1ba1fd05",
    "poppins/Poppins-SemiBold.ttf": "d3bf1bdaf0550e83da9ac0b1d1d9fe6db086835a83aa28578e609a394b9a0286",
    "poppins/Poppins-Bold.ttf": "983676516167748b74de6f4771fb384c664fd913acb8b471122ecacf5da5ea6c",
    "ibmplexmono/IBMPlexMono-Regular.ttf": "6a3412f058c7d8dfd9170c41e85ade48e5156ecb89356110ca57a0a27734af46",
    "ibmplexmono/IBMPlexMono-Medium.ttf": "a9b4c49bb299e05b5f6c481e7fb5e78943d2793249a0c8874ab574a2d1ea6755",
    "ibmplexmono/IBMPlexMono-SemiBold.ttf": "d3c38e55c78f5b0f28009fddba4834ec503278936a5986032424c9bd2d23aa46",
}
FONT_LICENSES = {
    "spectral/OFL.txt": ("OFL-Spectral.txt", "501d6ceca8e552630fe3aa9442b9a818565680a1a2f79f3fb8c13d6f309a9e98"),
    "poppins/OFL.txt": ("OFL-Poppins.txt", "6be04893d770899a015649c7aa3b582f871b272f8747a92b78b17c3e5c8b2573"),
    "ibmplexmono/OFL.txt": ("OFL-IBMPlexMono.txt", "7e6b2818edbd8f6a01ae80641cc8f16a51080d08fb4e532be3a0b6f74adb07da"),
}
SANS = ["Poppins", "Spectral"]  # Poppins has no prime (U+2032); Spectral supplies it


def _fetch_pinned(rel: str, dest: Path, sha: str) -> bool:
    if dest.exists() and hashlib.sha256(dest.read_bytes()).hexdigest() == sha:
        return True
    url = f"https://raw.githubusercontent.com/google/fonts/{FONT_COMMIT}/ofl/{rel}"
    try:
        blob = urllib.request.urlopen(url, timeout=60).read()  # noqa: S310 - pinned https URL
    except OSError as exc:
        warnings.warn(f"could not fetch {url}: {exc}")
        return False
    if hashlib.sha256(blob).hexdigest() != sha:
        warnings.warn(f"hash mismatch for {url}; not used")
        return False
    dest.write_bytes(blob)
    return True


def setup_fonts(font_dir: Path) -> None:
    font_dir.mkdir(parents=True, exist_ok=True)
    for rel, (name, sha) in FONT_LICENSES.items():
        _fetch_pinned(rel, font_dir / name, sha)
    missing = []
    for rel, sha in FONT_FILES.items():
        dest = font_dir / Path(rel).name
        if _fetch_pinned(rel, dest, sha):
            font_manager.fontManager.addfont(str(dest))
        else:
            missing.append(dest.name)
    if missing:
        raise SystemExit("fonts unavailable (network?): " + ", ".join(missing))


def rc_params() -> dict:
    """Math in Spectral (italic for symbols); anything Spectral lacks falls back to Computer Modern."""
    return {
        "mathtext.fontset": "custom",
        "mathtext.rm": "Spectral",
        "mathtext.it": "Spectral:italic",
        "mathtext.bf": "Spectral:semibold",
        "mathtext.sf": "Poppins",
        "mathtext.tt": "IBM Plex Mono",
        "mathtext.fallback": "cm",
        "axes.unicode_minus": True,
        "font.family": SANS + ["DejaVu Sans"],
    }


# ------------------------------------------------------------------------------------------------
# Data: every printed number is computed from the committed files and cross-checked here
# ------------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Code:
    n: int
    k: int
    d: int
    cid: str = ""

    @property
    def score(self) -> Fraction:
        return Fraction(self.k * self.d * self.d, self.n)

    @property
    def triple(self) -> tuple[int, int, int]:
        return (self.n, self.k, self.d)

    @property
    def name(self) -> str:
        return f"[[{self.n},{self.k},{self.d}]]"


def _load(root: Path, rel: str):
    return json.loads((root / rel).read_text(encoding="utf-8"))


def f2(x: Fraction) -> str:
    """Two decimals, rounded half up (k d^2 / n as printed in the notes)."""
    q = math.floor(x * 100 + Fraction(1, 2))
    return f"{q // 100}.{q % 100:02d}"


def max_k_table(items: list[tuple[int, int]], n_max: int) -> np.ndarray:
    """best[L]: the largest total k of a multiset of (n_i, k_i) with total length <= L (direct sums)."""
    best = np.zeros(n_max + 1, dtype=np.int64)
    if not items:
        return best
    ns = np.array([a for a, _ in items], dtype=np.int64)
    ks = np.array([b for _, b in items], dtype=np.int64)
    for length in range(1, n_max + 1):
        m = ns <= length
        v = best[length - 1]
        if m.any():
            v = max(v, int((best[length - ns[m]] + ks[m]).max()))
        best[length] = v
    return best


def new_points(codes: list[Code], pop: list[tuple[int, int, int]], n_max: int) -> dict[tuple[int, int, int], bool]:
    """A triple is new iff no point or direct sum of points of ``pop`` has n' <= n, k' >= k and d' >= d."""
    out: dict[tuple[int, int, int], bool] = {}
    tables: dict[int, np.ndarray] = {}
    for c in codes:
        if c.d not in tables:
            tables[c.d] = max_k_table(sorted({(n, k) for n, k, d in pop if d >= c.d}), n_max)
        out[c.triple] = bool(tables[c.d][c.n] < c.k)
    return out


@dataclass
class W6:
    ours: list[Code]  # the 39 new certified codes (Phase B and Phase C)
    phase_b: int
    phase_c: int
    triples: int
    orders: tuple[int, int]
    cloud: list[Code]  # the comparison set (CSS, check weight <= 6, n <= 800)
    n_uncertain: int  # comparison points whose distance is an estimate or a lower bound
    prior_steps: list[tuple[int, Fraction]]  # (n, best k d^2 / n with n' <= n) where it increases
    our_steps: list[tuple[int, Fraction]]
    landmarks: dict[str, Code]
    leads: list[tuple[int, int, int | None]]  # (d, our first n, comparison set's first n) at k d^2 / n = d^2 / 7


@dataclass
class W8:
    ours: list[Code]
    gold: list[Code]  # no confirmed dominator at any check weight or code type
    cloud: list[tuple[int, int, int]]  # reference entries (n, k, d), n <= 200
    nominal_only: int  # reference entries without an upper bound on their distance that matter at nominal values
    best_ref_128: Fraction


def load_w6(root: Path) -> W6:
    b = _load(root, "data/qldpc/w6_phaseb/w6_phaseb_exact_distances.json")
    c = _load(root, "data/qldpc/w6_phasec/w6_phasec_exact_distances.json")
    comp = _load(root, "data/qldpc/w6_phasec/frontier_comparison.json")
    snap = _load(root, "data/qldpc/w6_phasec/prior_art_w6_snapshot_n800.json")
    base = _load(root, "data/qldpc/w6_phasec/baselines.json")
    for e in b["entries"] + c["entries"]:
        assert e["exact_d_X"] == e["exact_d_Z"] == e["exact_d"] and e["max_check_weight"] == 6, e["code_id"]
    for phase, cert in (("w6_phaseb", b), ("w6_phasec", c)):
        xb = _load(root, f"data/qldpc/{phase}/crosscheck_exactB.json")  # independent exact program
        assert xb["all_agree"] is True and all(r["agrees"] for r in xb["runs"])
        assert {r["code_id"] for r in xb["runs"]} == {e["code_id"] for e in cert["entries"]}
    lifts_b = [e for e in b["entries"] if e["code_id"].startswith("pp6_")]
    assert len(b["entries"]) == 18 and len(lifts_b) == 17  # plus the exact certification of the board's [[196,28,10]]
    fields = snap["point_fields"]
    pts = [dict(zip(fields, r, strict=True)) for r in snap["points"]]
    assert snap["scope"] == {"check_weight_max": 6, "code_type": "CSS", "n_max": 800} and len(pts) == 4385
    assert all(p["w"] <= 6 and p["n"] <= 800 for p in pts)
    assert {p["status"] for p in pts} <= {"exact", "upper_bound", "estimate", "lower_bound"}
    nominal = [(p["n"], p["k"], p["d"]) for p in pts]
    certain = [(p["n"], p["k"], p["d"]) for p in pts if p["status"] in ("exact", "upper_bound")]
    n_uncertain = len(nominal) - len(certain)
    assert n_uncertain == 6
    codes_b = [Code(e["n"], e["k"], e["exact_d"], e["code_id"]) for e in lifts_b]
    codes_c = [Code(e["n"], e["k"], e["exact_d"], e["code_id"]) for e in c["entries"]]
    new_nom = new_points(codes_b + codes_c, nominal, 800)
    new_cer = new_points(codes_b + codes_c, certain, 800)
    rows = {r["code_id"]: r for r in comp["entries"]}
    for x in codes_c:  # the recomputation must reproduce the committed Phase C comparison exactly
        assert new_nom[x.triple] is rows[x.cid]["css_frontier"]["new_on_frontier"]
        assert new_cer[x.triple] is rows[x.cid]["css_status_split"]["confirmed"]["new_on_frontier"]
    new_c = [x for x in codes_c if new_nom[x.triple] and new_cer[x.triple]]
    assert len(new_c) == 22 and [x.triple for x in codes_c if x not in new_c] == [(518, 74, 14)]
    # Phase B was compared in its own note against an earlier snapshot; it is new against this set as well
    new_b = [x for x in codes_b if new_nom[x.triple] and new_cer[x.triple]]
    assert len(new_b) == 17
    ours = new_b + new_c
    triples = len({x.triple for x in ours})
    assert (len(ours), triples) == (39, 30)
    assert all(x.n % 14 == 0 and 2 * x.n == 14 * x.k for x in ours)  # n = 14|G| and k = 2|G| throughout
    orders = [e["construction"]["group_order"] for e in lifts_b] + [x.n // 14 for x in new_c]
    assert (min(orders), max(orders)) == (9, 47)

    def steps(points) -> list[tuple[int, Fraction]]:
        out, best = [], Fraction(0)
        for n in sorted({p[0] for p in points}):
            v = max(Fraction(k * d * d, m) for m, k, d in points if m == n)
            if v > best:
                best = v
                out.append((n, v))
        return out

    prior_steps = steps(nominal)
    assert prior_steps == steps(certain)  # estimates do not move the frontier of best k d^2 / n

    def landmark(n, k, d, status, source) -> Code:
        assert any((p["n"], p["k"], p["d"], p["status"], p["source"]) == (n, k, d, status, source) for p in pts)
        return Code(n, k, d)

    landmarks = {
        "gross": landmark(144, 12, 12, "exact", "bravyi2024"),
        "keller434": landmark(434, 62, 13, "exact", "keller"),
        "keller518": landmark(518, 74, 14, "exact", "keller"),
        "board700": landmark(700, 100, 15, "upper_bound", "board"),
    }
    b700 = [e for e in base["entries"] if e["slug"] == "700-100-15"]
    assert b700 and b700[0]["exact_d_X"] == b700[0]["exact_d_Z"] == 15 and set(b700[0]["runs"]) == {"sym_mode_1", "sym_mode_0"}

    def first_n(points, v) -> int | None:
        ns = [n for n, k, d in points if Fraction(k * d * d, n) >= v]
        return min(ns) if ns else None

    leads = [(d, first_n([x.triple for x in ours], Fraction(d * d, 7)), first_n(nominal, Fraction(d * d, 7))) for d in (12, 13, 14, 15, 16)]
    assert leads == [(12, 252, 322), (13, 350, 434), (14, 448, 518), (15, 546, 700), (16, 644, None)], leads
    cloud = [Code(*t) for t in nominal]
    return W6(ours, len(new_b), len(new_c), triples, (min(orders), max(orders)), cloud, n_uncertain, prior_steps,
              steps([x.triple for x in ours]), landmarks, leads)


def load_w8(root: Path) -> W8:
    cert = _load(root, "data/qldpc_w8/w8_exact_distances.json")
    ref = _load(root, "data/qldpc_w8/frontier_w8_n200.json")
    pa = _load(root, "data/qldpc_w8/records_prior_art.json")
    ex = _load(root, "data/qldpc_w8/records_prior_art_extended.json")
    recs = [e for e in cert["entries"] if e["role"] == "record"]
    assert len(recs) == 29 and len(cert["entries"]) == 33
    ours = []
    for e in recs:
        assert e["exact_d_X"] == e["exact_d_Z"] == e["exact_d"] and e["max_check_weight"] == 8
        ours.append(Code(e["n"], e["k"], e["exact_d"], e["code_id"]))
        dist = _load(root, f"data/qldpc_w8/crosscheck/{e['code_id']}.dist.json")  # second, independent engine
        assert (dist["n"], dist["k"]) == (e["n"], e["k"]) and dist["symmetry_used"] is False
        assert sorted((s["side"], s["exact"], s["distance"]) for s in dist["sides"]) == [("X", True, e["exact_d"]), ("Z", True, e["exact_d"])]
    assert len({c.triple for c in ours}) == 29 and (min(c.n for c in ours), max(c.n for c in ours)) == (112, 196)
    pts = ref["points"]
    assert ref["check_weight_max"] == 8 and ref["n_max"] == 200 and len(pts) == 7029
    assert all(p["w"] <= 8 and p["n"] <= 200 for p in pts)
    cloud = [(p["n"], p["k"], p["d"]) for p in pts]
    assert all(new_points(ours, cloud, 200).values())  # at face value, direct sums included (recomputed here)
    rows = {r["code_id"]: r for r in pa["records"]}
    assert all(rows[c.cid]["new_point"] and not rows[c.cid]["dominated_by"] and not rows[c.cid]["equal_to"] for c in ours)
    nominal_only = {(x["n"], x["k"], x["d"], x["d_kind"], x["ref"]) for r in pa["records"]
                    for x in r["not_a_dominator_at_nominal_values_only"]}
    assert len(nominal_only) == 7 and sorted(x[3] for x in nominal_only) == ["estimate"] * 6 + ["stated"]
    xrows = {r["code_id"]: r for r in ex["records"]}  # every source entry at any check weight and of any type
    gold = [c for c in ours if not xrows[c.cid]["confirmed"]]
    assert {c.triple for c in gold} == {(180, 14, 18), (192, 12, 20), (196, 10, 21), (192, 8, 21), (186, 6, 21)}
    for c in ours:
        r = xrows[c.cid]
        assert r["confirmed_weight_unknown"] == 0 and not r["confirmed_css_weight_le_8"] and not r["possible_css_weight_le_8"]
        assert all(x["w"] > 8 or x["type"] not in ("css", "selfdualcss") for x in r["confirmed"])
    assert len(ours) - len(gold) == 24
    best128 = max(Fraction(k * d * d, n) for n, k, d in cloud if n <= 128)
    assert best128 == Fraction(108, 5)  # [[120,18,12]], 21.60
    c128 = next(c for c in ours if c.triple == (128, 20, 12))
    assert c128.score == Fraction(45, 2) > best128
    assert all(x.score < c128.score for x in ours if x.n <= 128 and x is not c128)
    return W8(ours, gold, cloud, len(nominal_only), best128)


# ------------------------------------------------------------------------------------------------
# Drawing helpers (pixel coordinates, origin top-left)
# ------------------------------------------------------------------------------------------------

C = dict(
    paper="#FAF8F4", ink="#181A1F", ink2="#45474E", muted="#7E7C76", hair="#DCD6CB", grid="#EAE5DB",
    cloud="#A8A196", frontier="#57554F", accent="#C23B22", accent_dark="#A3301B", teal="#1D5E69",
    teal_dark="#164B54", gold="#C08B12", gold_dark="#87600B",
)


def pt(px: float) -> float:
    return px * 72.0 / DPI


def s_area(radius_px: float) -> float:
    """matplotlib scatter size (points^2) for a marker of the given radius in pixels."""
    return (2.0 * pt(radius_px)) ** 2


def _boxes_meet(a, b, pad=0.0) -> bool:
    return a[0] < b[2] + pad and b[0] < a[2] + pad and a[1] < b[3] + pad and b[1] < a[3] + pad


def _segment_hits_box(seg, box) -> bool:
    """Liang-Barsky clip of a segment against an axis-aligned box."""
    x0, y0, x1, y1 = seg
    dx, dy = x1 - x0, y1 - y0
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x0 - box[0]), (dx, box[2] - x0), (-dy, y0 - box[1]), (dy, box[3] - y0)):
        if p == 0:
            if q < 0:
                return False
        else:
            t = q / p
            if p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 > t1:
                return False
    return True


def _segment_circle_gap(seg, cx, cy) -> float:
    x0, y0, x1, y1 = seg
    dx, dy = x1 - x0, y1 - y0
    t = 0.0 if dx == dy == 0 else max(0.0, min(1.0, ((cx - x0) * dx + (cy - y0) * dy) / (dx * dx + dy * dy)))
    return math.hypot(x0 + t * dx - cx, y0 + t * dy - cy)


class Canvas:
    def __init__(self, bg: np.ndarray):
        self.fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI)
        self.fig.patch.set_alpha(0.0)
        self.fig.figimage((np.clip(bg, 0, 1) * 255 + 0.5).astype(np.uint8), xo=0, yo=0, origin="upper", zorder=-100)
        ax = self.fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, W)
        ax.set_ylim(H, 0)
        ax.axis("off")
        ax.patch.set_alpha(0.0)
        self.ax = ax
        self.labels: list[tuple[str, object, str]] = []  # (name, artist, family); one family = one label block
        self.markers: list[tuple[str, float, float, float]] = []  # (name, x, y, radius incl. stroke)
        self.boxes: list[tuple[str, tuple[float, float, float, float]]] = []  # other fixed boxes (tracked text)
        self.lines: list[tuple[str, tuple[float, float, float, float]]] = []  # data lines (staircases)
        self.leaders: list[tuple[str, tuple[float, float, float, float]]] = []  # (family, segment)
        self.dots: list[tuple[float, float, float]] = []  # background points (soft constraint)

    @property
    def renderer(self):
        return self.fig.canvas.get_renderer()

    def bbox(self, artist) -> tuple[float, float, float, float]:
        """Layout box (font ascent and descent included) in canvas pixels, y measured from the top."""
        bb = artist.get_window_extent(renderer=self.renderer)
        return bb.x0, H - bb.y1, bb.x1, H - bb.y0

    def ink(self, t) -> tuple[float, float, float, float]:
        """Box of the drawn glyphs (from their outlines), plus the paper halo if the text has one."""
        ext = TextPath((0, 0), t.get_text(), prop=t.get_fontproperties()).get_extents()
        scale = DPI / 72.0
        lx0, _, lx1, _ = self.bbox(t)
        x, y = t.get_position()
        assert t.get_va() == "baseline"
        x0 = {"left": x, "center": x - (lx1 - lx0) / 2, "right": x - (lx1 - lx0)}[t.get_ha()]
        h = 3.5 if t.get_path_effects() else 0.0
        return (x0 + ext.x0 * scale - h, y - ext.y1 * scale - h, x0 + ext.x1 * scale + h, y - ext.y0 * scale + h)

    def text(self, x, y, s, px, family=None, weight=400, color=None, ha="left", va="baseline", style="normal",
             z=8, name=None, fam=None, halo=False, **kw):
        t = self.ax.text(x, y, s, fontsize=pt(px), family=family or SANS, weight=weight, color=color or C["ink"],
                         ha=ha, va=va, style=style, zorder=z, **kw)
        if halo:
            t.set_path_effects([patheffects.withStroke(linewidth=pt(7), foreground=C["paper"]), patheffects.Normal()])
        if name:
            self.labels.append((name, t, fam or name))
        return t

    def tracked(self, x, y, s, px, family="Poppins", weight=600, color=None, tracking=0.16, ha="left", z=8, name=None):
        fp = font_manager.FontProperties(family=family, weight=weight)
        ft = FT2Font(font_manager.findfont(fp, fallback_to_default=False))
        ft.set_size(pt(px), DPI)
        adv = [ft.load_char(ord(ch), flags=LoadFlags.NO_HINTING).linearHoriAdvance / 65536.0 for ch in s]
        gap = tracking * px
        total = sum(adv) + gap * (len(s) - 1)
        x0 = {"left": x, "center": x - total / 2.0, "right": x - total}[ha]
        start = x0
        for ch, a in zip(s, adv):
            if ch != " ":
                self.ax.text(x0, y, ch, fontsize=pt(px), family=family, weight=weight, color=color or C["ink"],
                             va="baseline", zorder=z)
            x0 += a + gap
        if name:
            self.boxes.append((name, (start, y - 0.72 * px, start + total, y + 0.02 * px)))
        return total

    def line(self, xs, ys, px=2.0, color=None, z=4, cap="butt", name=None, **kw):
        ln = self.ax.plot(xs, ys, lw=pt(px), color=color or C["ink"], zorder=z, solid_capstyle=cap,
                          dash_capstyle=cap, solid_joinstyle="miter", **kw)[0]
        if name:
            for i in range(len(xs) - 1):
                self.lines.append((name, (xs[i], ys[i], xs[i + 1], ys[i + 1])))
        return ln

    def leader(self, pts_xy, fam, color, px=1.4, z=6):
        xs = [p[0] for p in pts_xy]
        ys = [p[1] for p in pts_xy]
        self.ax.plot(xs, ys, lw=pt(px), color=color, zorder=z, solid_capstyle="round", solid_joinstyle="round")
        for i in range(len(xs) - 1):
            self.leaders.append((fam, (xs[i], ys[i], xs[i + 1], ys[i + 1])))

    def dot(self, x, y, r, fc, ec="none", lw=0.0, z=6, name=None):
        self.ax.scatter([x], [y], s=s_area(r), c=[fc], edgecolors=[ec] if ec != "none" else "none",
                        linewidths=pt(lw), zorder=z)
        if name:
            self.markers.append((name, x, y, r + lw / 2))

    def ring(self, x, y, r, color, lw, z=7, name=None, fc="none"):
        self.ax.add_patch(Circle((x, y), r, fc=fc, ec=color, lw=pt(lw), zorder=z))
        if name:
            self.markers.append((name, x, y, r + lw / 2))

    # --------------------------------------------------------------------------------------------
    # Layout gate
    # --------------------------------------------------------------------------------------------

    def check_layout(self, margin: float = 24.0, pad: float = 6.0, marker_pad: float = 3.0,
                     leader_gap: float = 4.0) -> list[str]:
        """Glyph boxes: no two labels within ``pad`` px, none on a marker, a line or another label's leader,
        none outside the canvas margin; no leader within ``leader_gap`` px of a marker it does not belong to."""
        problems = []
        boxes = [(n, self.ink(a), f) for n, a, f in self.labels]
        for i, (n1, b1, f1) in enumerate(boxes):
            if b1[0] < margin or b1[1] < margin or b1[2] > W - margin or b1[3] > H - margin:
                problems.append(f"{n1} leaves the canvas margin: {tuple(round(v) for v in b1)}")
            for n2, b2, f2_ in boxes[i + 1 :]:
                if f1 != f2_ and _boxes_meet(b1, b2, pad):
                    problems.append(f"labels overlap: {n1} / {n2}")
            for n2, bx in self.boxes:
                if _boxes_meet(b1, bx, pad):
                    problems.append(f"label {n1} overlaps {n2}")
            for n2, x, y, r in self.markers:
                rr = r + marker_pad
                if _boxes_meet(b1, (x - rr, y - rr, x + rr, y + rr)):
                    problems.append(f"label {n1} overlaps marker {n2}")
            for n2, seg in self.lines:
                if _segment_hits_box(seg, (b1[0] - 2, b1[1] - 2, b1[2] + 2, b1[3] + 2)):
                    problems.append(f"label {n1} crosses line {n2}")
            for f2_, seg in self.leaders:
                if f2_ != f1 and _segment_hits_box(seg, (b1[0] - 2, b1[1] - 2, b1[2] + 2, b1[3] + 2)):
                    problems.append(f"label {n1} crosses the leader of {f2_}")
        for fam, seg in self.leaders:
            for n2, x, y, r in self.markers:
                if n2 == fam or n2.startswith(fam + ":"):
                    continue
                if _segment_circle_gap(seg, x, y) < r + leader_gap:
                    problems.append(f"leader of {fam} touches marker {n2}")
        return problems

    def dots_under(self) -> dict[str, int]:
        out: dict[str, int] = {}
        for n, a, _ in self.labels:
            x0, y0, x1, y1 = self.ink(a)
            cnt = sum(1 for (x, y, r) in self.dots if x0 - r < x < x1 + r and y0 - r < y < y1 + r)
            if cnt:
                out[n] = cnt
        for fam, seg in self.leaders:
            cnt = sum(1 for (x, y, r) in self.dots if _segment_circle_gap(seg, x, y) < r + 1.5)
            if cnt:
                out[f"leader:{fam}"] = out.get(f"leader:{fam}", 0) + cnt
        return out


def save(fig, path: Path) -> None:
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    im = Image.open(path).convert("RGB")
    assert im.size == (W, H), im.size
    im.save(path, format="PNG", optimize=True, compress_level=9)


def paper_background() -> np.ndarray:
    paper = np.array([int(C["paper"][i : i + 2], 16) / 255.0 for i in (1, 3, 5)])
    yy, xx = np.mgrid[0:H, 0:W]
    v = np.clip(np.hypot((xx - W / 2) / (W * 0.62), (yy - H / 2) / (H * 0.62)), 0, 1.5)
    t = np.clip((v - 0.62) / (1.30 - 0.62), 0.0, 1.0)
    shade = 1.0 - 0.022 * t * t * (3.0 - 2.0 * t)
    return paper[None, None, :] * shade[..., None]


# ------------------------------------------------------------------------------------------------
# Layout
# ------------------------------------------------------------------------------------------------

MX0, MX1 = 120, 2760  # outer margins
HR0 = 1530  # left edge of the right panel's header
LX0, LX1 = 300, 1362  # left chart box
RX0, RX1 = 1622, 2740  # right chart box
CY0, CY1 = 600, 1388  # top (data maximum) and bottom (data minimum) of both charts
N0, N1, S0, S1 = 100, 760, 0.0, 41.0  # left: n and k d^2 / n
K0, K1, D0, D1 = 1, 128, 0.0, 24.6  # right: k (log2) and d


def XL(n):
    return LX0 + (np.asarray(n, dtype=float) - N0) / (N1 - N0) * (LX1 - LX0)


def YL(s):
    return CY1 - (np.asarray(s, dtype=float) - S0) / (S1 - S0) * (CY1 - CY0)


def XR(k):
    return RX0 + (np.log2(np.asarray(k, dtype=float)) - math.log2(K0)) / (math.log2(K1) - math.log2(K0)) * (RX1 - RX0)


def YR(d):
    return CY1 - (np.asarray(d, dtype=float) - D0) / (D1 - D0) * (CY1 - CY0)


def masthead(cv: Canvas) -> None:
    cv.tracked(MX0, 126, "QUANTUM ERROR CORRECTION  ·  CSS CODES OF CHECK WEIGHT 6 AND 8", 24, weight=600,
               color=C["accent"], tracking=0.20, name="kicker")
    head = cv.text(MX0 - 5, 238, "Exact-certified low-weight CSS qLDPC codes", 100, family="Spectral", weight=400,
                   color=C["ink"], name="headline")
    assert cv.bbox(head)[2] < MX1
    deck1 = ("Exhaustive group-lift searches at check weight 6 and a two-block census at check weight 8 give new "
             "[[n, k, d]] frontier points.")
    deck2 = (r"For every code both distances, $d_X = d_Z$, are proved exact by complete search and re-confirmed by "
             "an independent program.")
    cv.text(MX0, 304, deck1, 35, family="Spectral", weight=300, style="italic", color=C["ink2"], name="deck1", fam="deck")
    cv.text(MX0, 350, deck2, 35, family="Spectral", weight=300, style="italic", color=C["ink2"], name="deck2", fam="deck")
    cv.line([MX0, MX1], [394, 394], 1.4, C["hair"], z=2)


def gold_marker(cv: Canvas, x, y, scale=1.0, name=None, z=9):
    """Teal diamond inside a gold ring: no confirmed dominator at any check weight or code type."""
    r_ring, lw_ring, r_dia = 14.0 * scale, 3.2 * scale, 9.5 * scale
    cv.ax.add_patch(Circle((x, y), r_ring, fc=C["paper"], ec=C["gold"], lw=pt(lw_ring), zorder=z))
    cv.ax.add_patch(Polygon([[x, y - r_dia], [x + r_dia * 0.82, y], [x, y + r_dia], [x - r_dia * 0.82, y]],
                            closed=True, fc=C["teal"], ec="none", zorder=z + 0.1))
    if name:
        cv.markers.append((name, x, y, r_ring + lw_ring / 2))


def panel_header(cv: Canvas, x0: float, x1: float, big: str, color: str, line1: str, line2: str, key: str,
                 gold_key: bool = False) -> None:
    yb = 512
    t = cv.text(x0 - 4, yb, big, 120, family="Spectral", weight=400, color=color, name=f"{key}:big")
    bx = cv.bbox(t)[2] + 24
    t1 = cv.text(bx, yb - 46, line1, 38, family="Spectral", weight=400, color=C["ink"], name=f"{key}:line1")
    if gold_key:
        gold_marker(cv, bx + 12, yb - 8, scale=0.78, name=f"{key}:key")
        t2 = cv.text(bx + 34, yb, line2, 23, color=C["ink2"], name=f"{key}:line2")
    else:
        t2 = cv.text(bx, yb, line2, 23, color=C["ink2"], name=f"{key}:line2")
    for a in (t, t1, t2):
        assert cv.bbox(a)[2] <= x1, (key, cv.bbox(a))


def code_label(cv: Canvas, x, y, code: str, value: str, ha: str, color: str, fam: str, size=24, vsize=21,
               vfamily="IBM Plex Mono", vcolor=None, inline=False, weight=600, value_above=False):
    """A [[n,k,d]] label and its value; (x, y) is the baseline of the code line."""
    t1 = cv.text(x, y, code, size, weight=weight, color=color, ha=ha, name=fam, fam=fam, halo=True)
    if not value:
        return t1
    if inline:
        x0, _, x1, _ = cv.bbox(t1)
        cv.text(x1 + 12 if ha == "left" else x0 - 12, y, value, vsize, family=vfamily, weight=500,
                color=vcolor or C["ink2"], ha=ha, name=fam + ":v", fam=fam, halo=True)
    else:
        dy = -(size * 1.12) if value_above else vsize * 1.34
        cv.text(x, y + dy, value, vsize, family=vfamily, weight=500, color=vcolor or C["ink2"], ha=ha,
                name=fam + ":v", fam=fam, halo=True)
    return t1


def left_panel(cv: Canvas, w6: W6) -> None:
    ax = cv.ax
    for s in (0, 10, 20, 30, 40):
        y = float(YL(s))
        cv.line([LX0, LX1], [y, y], 1.3 if s else 1.8, C["grid"] if s else C["hair"], z=1)
        cv.text(LX0 - 18, y + 8, f"{s}", 22, family="IBM Plex Mono", color=C["muted"], ha="right", name=f"ytickL{s}")
    for n in (100, 200, 300, 400, 500, 600, 700):
        x = float(XL(n))
        cv.line([x, x], [CY1, CY1 + 10], 1.4, C["muted"], z=2)
        cv.text(x, CY1 + 40, f"{n}", 22, family="IBM Plex Mono", color=C["muted"], ha="center", name=f"xtickL{n}")
    cv.text(LX1, CY1 + 78, "physical qubits  $n$", 24, color=C["ink2"], ha="right", name="xtitleL")
    cv.text(LX0 - 18, CY0 - 8, r"$k\,d^{\,2}/n$", 30, color=C["ink2"], ha="right", name="ytitleL")
    # comparison set
    xs = np.array([c.n for c in w6.cloud if N0 <= c.n <= N1], dtype=float)
    ss = np.array([float(c.score) for c in w6.cloud if N0 <= c.n <= N1])
    ax.scatter(XL(xs), YL(ss), s=s_area(3.4), c=C["cloud"], alpha=0.42, edgecolors="none", zorder=2)
    cv.dots.extend((float(XL(x)), float(YL(s)), 3.4) for x, s in zip(xs, ss))
    # prior frontier (dashed step)
    cur = max((v for n, v in w6.prior_steps if n <= N0), default=Fraction(0))
    sx, sy = [float(XL(N0))], [float(YL(float(cur)))]
    for n, v in w6.prior_steps:
        if N0 < n <= N1:
            sx += [float(XL(n)), float(XL(n))]
            sy += [float(YL(float(cur))), float(YL(float(v)))]
            cur = v
    sx.append(float(XL(N1)))
    sy.append(float(YL(float(cur))))
    cv.line(sx, sy, 2.4, C["frontier"], z=3, linestyle=(0, (5, 3.2)), name="prior frontier")
    # our staircase
    ox, oy, cur = [], [], None
    for n, v in w6.our_steps:
        if cur is None:
            ox.append(float(XL(n)))
            oy.append(float(YL(float(v))))
        else:
            ox += [float(XL(n)), float(XL(n))]
            oy += [float(YL(float(cur))), float(YL(float(v)))]
        cur = v
    ox.append(float(XL(N1)))
    oy.append(float(YL(float(cur))))
    cv.line(ox, oy, 4.6, C["accent"], z=5, name="our staircase")
    key = {(168, 24, 10), (252, 36, 12), (350, 50, 13), (448, 64, 14), (546, 78, 15), (644, 92, 16)}
    for t in sorted({c.triple for c in w6.ours}):
        c = Code(*t)
        x, y = float(XL(c.n)), float(YL(float(c.score)))
        if t in key:
            cv.dot(x, y, 12.5 if t == (644, 92, 16) else 9.5, C["accent"], ec=C["paper"], lw=3.0, z=7, name=f"our{c.n}")
        else:
            cv.dot(x, y, 6.0, C["accent"], ec=C["paper"], lw=2.0, z=7, name=f"our{c.n}")
    for nm, c in w6.landmarks.items():  # published codes: paper-filled rings that the lines pass behind
        x, y = float(XL(c.n)), float(YL(float(c.score)))
        cv.ring(x, y, 12.0, C["ink"], 2.4, z=6.5, name=f"lm:{nm}", fc=C["paper"])
        cv.dot(x, y, 5.5, C["ink"], z=6.6)
    c644 = Code(644, 92, 16)
    cv.ring(float(XL(644)), float(YL(float(c644.score))), 23, C["accent"], 1.6, z=6, name="our644:halo")
    label_left(cv, w6)


def label_left(cv: Canvas, w6: W6) -> None:
    sc = {c.triple: c.score for c in w6.ours}

    def P(n, k, d):
        return float(XL(n)), float(YL(float(sc[(n, k, d)])))

    for t in ((252, 36, 12), (350, 50, 13), (448, 64, 14), (546, 78, 15)):
        x, y = P(*t)
        code_label(cv, x - 20, y - 48, Code(*t).name, f2(sc[t]), "right", C["accent_dark"], f"our{t[0]}")
    x, y = P(168, 24, 10)
    code_label(cv, x - 18, y - 48, "[[168,24,10]]", f2(sc[(168, 24, 10)]), "right", C["accent_dark"], "our168")
    x, y = P(644, 92, 16)
    ratio = sc[(644, 92, 16)] / w6.landmarks["gross"].score
    assert f2(ratio) == "3.05"
    gross = f2(w6.landmarks["gross"].score)
    code_label(cv, x - 34, y - 54, "[[644,92,16]]",
               f"{f2(sc[(644, 92, 16)])}  ·  {f2(ratio)}× the IBM gross code’s {gross}",
               "right", C["accent_dark"], "our644", size=33, vsize=22, vfamily=SANS)
    lm = w6.landmarks

    def lmlabel(nm, x, y, who, ha):
        c = lm[nm]
        cv.text(x, y, who, 20, color=C["muted"], ha=ha, name=f"lm:{nm}:who", fam=f"lm:{nm}", halo=True)
        cv.text(x, y + 27, f"{c.name}  {f2(c.score)}", 22, weight=500, color=C["ink"], ha=ha, name=f"lm:{nm}:code",
                fam=f"lm:{nm}", halo=True)

    x, y = float(XL(144)), float(YL(12))
    lmlabel("gross", x - 22, y - 22, "IBM gross code", "right")
    x, y = float(XL(434)), float(YL(float(lm["keller434"].score)))
    lmlabel("keller434", x + 20, y + 40, "T. Keller", "left")
    x, y = float(XL(518)), float(YL(28))
    lmlabel("keller518", x + 20, y + 46, "T. Keller", "left")
    x, y = float(XL(700)), float(YL(float(lm["board700"].score)))
    lmlabel("board700", x + 24, y - 40, "qLDPC board", "left")
    # direct labels for the two lines and the cloud
    cv.text(float(XL(760)) - 2, float(YL(float(w6.our_steps[-1][1]))) - 16, "this work", 22, weight=600,
            color=C["accent"], ha="right", name="tag:ours", halo=True)
    cv.text(float(XL(546)) + 16, float(YL(28)) - 14, "published frontier", 21, family="Spectral", weight=400,
            style="italic", color=C["frontier"], ha="left", name="tag:prior", halo=True)
    cv.text(LX1, float(YL(16.2)), f"{len(w6.cloud):,} published and board codes", 21, family="Spectral", style="italic",
            color=C["muted"], ha="right", name="tag:cloudL", fam="tag:cloudL", halo=True)
    cv.text(LX1, float(YL(16.2)) + 27, "CSS, check weight ≤ 6, n ≤ 800", 21, family="Spectral", style="italic",
            color=C["muted"], ha="right", name="tag:cloudL2", fam="tag:cloudL", halo=True)


def right_panel(cv: Canvas, w8: W8) -> None:
    ax = cv.ax
    for d in (0, 4, 8, 12, 16, 20, 24):
        y = float(YR(d))
        cv.line([RX0, RX1], [y, y], 1.3 if d else 1.8, C["grid"] if d else C["hair"], z=1)
        cv.text(RX0 - 18, y + 8, f"{d}", 22, family="IBM Plex Mono", color=C["muted"], ha="right", name=f"ytickR{d}")
    for k in (1, 2, 4, 8, 16, 32, 64, 128):
        x = float(XR(k))
        cv.line([x, x], [CY1, CY1 + 10], 1.4, C["muted"], z=2)
        cv.text(x, CY1 + 40, f"{k}", 22, family="IBM Plex Mono", color=C["muted"], ha="center", name=f"xtickR{k}")
    cv.text(RX1, CY1 + 78, "logical qubits  $k$  (log scale)", 24, color=C["ink2"], ha="right", name="xtitleR")
    cv.text(RX0 - 18, CY0 - 8, "distance  $d$", 26, color=C["ink2"], ha="right", name="ytitleR")
    cells: dict[tuple[int, int], int] = {}
    for n, k, d in w8.cloud:
        cells[(k, d)] = cells.get((k, d), 0) + 1
    cmax = max(cells.values())
    ks = np.array([k for k, _ in cells], dtype=float)
    ds = np.array([d for _, d in cells], dtype=float)
    cnt = np.array(list(cells.values()), dtype=float)
    rad = 2.8 + 3.0 * np.sqrt(cnt / cmax)
    cols = to_rgba_array([C["cloud"]] * len(cnt))
    cols[:, 3] = 0.28 + 0.52 * np.log1p(cnt) / math.log1p(cmax)
    ax.scatter(XR(ks), YR(ds), s=[s_area(r) for r in rad], c=cols, edgecolors="none", zorder=2)
    cv.dots.extend((float(XR(k)), float(YR(d)), float(r)) for k, d, r in zip(ks, ds, rad))
    gold = {c.triple for c in w8.gold}
    by_kd: dict[tuple[int, int], list[Code]] = {}
    for c in w8.ours:
        by_kd.setdefault((c.k, c.d), []).append(c)
    for (k, d), cs in by_kd.items():
        for i, c in enumerate(sorted(cs, key=lambda c: c.n)):
            dodge = (i - (len(cs) - 1) / 2) * 12.0  # two records share (k, d) = (6, 20): dodged sideways
            x, y = float(XR(k)) + dodge, float(YR(d))
            if c.triple in gold:
                gold_marker(cv, x, y, name=f"r{c.n}_{c.k}_{c.d}")
            else:
                cv.dot(x, y, 8.2, C["teal"], ec=C["paper"], lw=2.2, z=8, name=f"r{c.n}_{c.k}_{c.d}")
    label_right(cv, w8)


def label_right(cv: Canvas, w8: W8) -> None:
    sc = {c.triple: c.score for c in w8.ours}

    def P(k, d):
        return float(XR(k)), float(YR(d))

    gl = C["gold_dark"]
    # d = 21: three gold codes, flags stepping up to the left
    for (n, k), lift in (((196, 10), 0), ((192, 8), 1), ((186, 6), 2)):
        x, y = P(k, 21)
        yb = y - 30 - 40 * lift
        fam = f"r{n}_{k}_21"
        cv.text(x - 8, yb, f"[[{n},{k},21]]", 23, weight=600, color=gl, ha="left", name=fam, halo=True)
        if lift:
            cv.leader([(x, y - 18), (x, yb + 8)], fam, C["gold"], px=1.4)
    # [[192,12,20]] up-right of its ring, [[180,14,18]] right above its own ring
    x, y = P(12, 20)
    cv.text(x + 26, y - 13, "[[192,12,20]]", 23, weight=600, color=gl, ha="left", name="r192_12_20", halo=True)
    x14, _ = P(14, 18)
    cv.text(x14 - 9, y + 28, "[[180,14,18]]", 23, weight=600, color=gl, ha="left", name="r180_14_18", halo=True)
    x, y = P(16, 18)
    code_label(cv, x + 20, y + 8, "[[192,16,18]]", f2(sc[(192, 16, 18)]), "left", C["teal_dark"], "r192_16_18",
               size=23, vsize=20, inline=True)
    x, y = P(26, 14)
    code_label(cv, x + 20, y + 8, "[[192,26,14]]", f2(sc[(192, 26, 14)]), "left", C["teal_dark"], "r192_26_14",
               size=23, vsize=20, inline=True)
    # [[128,20,12]]: leader dropping below row 12, then right to the free region
    x, y = P(20, 12)
    yl = float(YR(11.0))
    lx = float(XR(36))
    cv.leader([(x + 4, y + 8.5), (x + 15, yl), (lx - 8, yl)], "r128_20_12", C["teal"], px=1.4)
    code_label(cv, lx, yl + 8, "[[128,20,12]]", f"{f2(sc[(128, 20, 12)])}", "left", C["teal_dark"], "r128_20_12",
               size=23, vsize=20, inline=True)
    cv.text(lx, yl + 8 - 30, f"best  k d²/n  for  n ≤ 128", 19, color=C["ink2"], ha="left", name="r128_20_12:note",
            fam="r128_20_12", halo=True)
    # the reference cloud, labelled in the empty upper right
    cv.text(RX1, float(YR(23.0)), f"{len(w8.cloud):,} reference entries", 21, family="Spectral", style="italic",
            color=C["muted"], ha="right", name="tag:cloudR", fam="tag:cloudR", halo=True)
    cv.text(RX1, float(YR(23.0)) + 27, "CSS, check weight ≤ 8, n ≤ 200", 21, family="Spectral", style="italic",
            color=C["muted"], ha="right", name="tag:cloudR2", fam="tag:cloudR", halo=True)


def captions(cv: Canvas, w6: W6, w8: W8) -> None:
    y = CY1 + 118
    lead = [b - a for _, a, b in w6.leads if b is not None]
    capl = cv.text(MX0, y, f"Same k d²/n with {min(lead)}–{max(lead)} fewer qubits at d = 12–15; no code of the "
                   f"comparison set reaches {f2(Fraction(16 * 16, 7))}. Comparisons at check weight ≤ 6 only.", 19.5,
                   color=C["ink2"], name="capL")
    capr = cv.text(HR0, y, "Each teal point is new at its own n: no reference code has n′ ≤ n, k′ ≥ k, d′ ≥ d. "
                   "Darker gray: several entries share (k, d).", 19.5, color=C["ink2"], name="capR")
    assert cv.ink(capl)[2] < HR0 - 40 and cv.ink(capr)[2] < MX1
    f1 = ("New: no code or direct sum of codes in the comparison set has n′ ≤ n, k′ ≥ k and d′ ≥ d; confirmed "
          "against exact and upper-bound distances, at nominal values against estimated or stated ones "
          f"({w6.n_uncertain} entries at check weight ≤ 6, {w8.nominal_only} at ≤ 8). Board [[700,100,15]]: "
          "d = 15 confirmed here.")
    f2_ = (f"Gold rings: no confirmed dominator at any check weight or code type; the other {len(w8.ours) - len(w8.gold)} "
           "weight-8 codes have confirmed dominators, all heavier (weight > 8) or non-CSS. Data: arXiv:2610.13880 "
           "codes and literature set, qLDPC challenge board, T. Keller, Bravyi et al. (Nature 2024), QECDB.")
    for i, s in enumerate((f1, f2_)):
        t = cv.text(MX0, 1566 + 25 * i, s, 17, color=C["muted"], name=f"foot{i + 1}", fam="foot")
        assert cv.ink(t)[2] <= MX1, (i, cv.ink(t))


def render(root: Path, out: Path) -> list[str]:
    w6, w8 = load_w6(root), load_w8(root)
    with plt.rc_context(rc_params()):
        cv = Canvas(paper_background())
        masthead(cv)
        n6 = (min(c.n for c in w6.ours), max(c.n for c in w6.ours))
        n8 = (min(c.n for c in w8.ours), max(c.n for c in w8.ours))
        assert n6 == (126, 658) and n8 == (112, 196)
        panel_header(cv, MX0, HR0 - 48, str(w6.triples), C["accent"],
                     f"new [[n, k, d]] points at check weight ≤ 6, n = {n6[0]}–{n6[1]}",
                     f"{len(w6.ours)} certified codes from a census of lifts over every group of order "
                     f"{w6.orders[0]}–{w6.orders[1]}", "hL")
        panel_header(cv, HR0, MX1, str(len(w8.ours)), C["teal"],
                     f"new points on the CSS check-weight ≤ 8 frontier, n = {n8[0]}–{n8[1]}",
                     f"{len(w8.gold)} with no confirmed dominator at any check weight or code type", "hR", gold_key=True)
        left_panel(cv, w6)
        right_panel(cv, w8)
        captions(cv, w6, w8)
        problems = cv.check_layout()
        for p in problems:
            print("LAYOUT:", p)
        under = cv.dots_under()
        if under:
            print("background points under labels or leaders:", under)
        save(cv.fig, out)
    return problems


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--data-root", type=Path, default=DEFAULT_ROOT, help="qc-lab repository root (holds data/)")
    ap.add_argument("--font-dir", type=Path, default=HERE / "fonts")
    ap.add_argument("--out", type=Path, default=HERE / OUT_NAME)
    args = ap.parse_args()
    setup_fonts(args.font_dir)
    problems = render(args.data_root.resolve(), args.out)
    with Image.open(args.out) as im:
        assert im.size == (W, H) and im.mode == "RGB" and im.format == "PNG"
    print(f"wrote {args.out.name}: {W}x{H}, {args.out.stat().st_size:,} bytes")
    if problems:
        raise SystemExit(f"{len(problems)} layout problems")


if __name__ == "__main__":
    main()
