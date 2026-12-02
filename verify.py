#!/usr/bin/env python3
"""Independent exact verifier for all 104 low-weight CSS qLDPC codes.

Uses only the Python standard library (zero third-party dependencies, zero
floating-point arithmetic in mathematical checks) plus the bundled C11 exact
cluster branch-and-bound distance provers `src/certify_w6_cluster.c` and
`src/certify_w6_phaseh_cluster.c`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent

DEFAULT_LIVE_BENCHMARKS = [
    ("pp6_168_24_10_tkm_c_C12", 1, 10),
    ("pp6_252_36_12_tkm_c_C18", 1, 12),
    ("pp6_350_50_13_tkm_d_C25", 1, 13),
    ("new_112_14_12", 1, 12),
    ("new_128_20_12", 1, 12),
    ("new_120_8_15", 1, 15),
]

PHASEH_LIVE_CROSSCHECKS = [
    ("pp6_252_36_12_tkm_c_C18", 1, 12),
    ("pp6_350_50_13_tkm_d_C25", 1, 13),
]

STRUCTURAL_THEOREM_CHECKS = [
    ("scripts/verify_tkm_d_abelian_ceiling.py", "data/qldpc/w6_phaseg/tkm_d_abelian_ceiling.json"),
    ("scripts/analyze_tkm_d_semidirect.py", "data/qldpc/w6_phaseh/tkm_d_semidirect_analysis.json"),
    ("scripts/verify_tkm_d_semidirect_ceiling.py", "data/qldpc/w6_phaseh/tkm_d_semidirect_ceiling.json"),
    ("scripts/analyze_tkm_d_nilpotent.py", "data/qldpc/w6_phasei/tkm_d_nilpotent_analysis.json"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_matrix_file(path: Path) -> tuple[int, list[int], list[int], list[list[int]], int]:
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    header = [int(x) for x in lines[0].split()]
    if len(header) != 4:
        raise ValueError(f"{path}: expected 4 integers on header line, got {header}")
    n, mx, mz, naut = header
    if len(lines) != 1 + mx + mz + naut:
        raise ValueError(f"{path}: expected {1 + mx + mz + naut} lines, got {len(lines)}")

    max_w = 0

    def parse_rows(start: int, count: int) -> list[int]:
        nonlocal max_w
        out: list[int] = []
        for idx in range(start, start + count):
            nums = [int(x) for x in lines[idx].split()]
            w = nums[0]
            cols = nums[1:]
            if len(cols) != w or len(set(cols)) != w:
                raise ValueError(f"{path}:{idx + 1}: malformed check row")
            if w > max_w:
                max_w = w
            mask = 0
            for c in cols:
                if c < 0 or c >= n:
                    raise ValueError(f"{path}:{idx + 1}: column {c} out of range 0..{n - 1}")
                mask |= 1 << c
            out.append(mask)
        return out

    hx = parse_rows(1, mx)
    hz = parse_rows(1 + mx, mz)

    auts: list[list[int]] = []
    for idx in range(1 + mx + mz, 1 + mx + mz + naut):
        perm = [int(x) for x in lines[idx].split()]
        if len(perm) != n or sorted(perm) != list(range(n)):
            raise ValueError(f"{path}:{idx + 1}: invalid automorphism permutation")
        auts.append(perm)

    return n, hx, hz, auts, max_w


def gf2_basis(rows: list[int]) -> dict[int, int]:
    basis: dict[int, int] = {}
    for r in rows:
        v = r
        while v:
            msb = v.bit_length() - 1
            piv = basis.get(msb)
            if piv is None:
                basis[msb] = v
                break
            v ^= piv
    return basis


def in_span(vec: int, basis: dict[int, int]) -> bool:
    v = vec
    while v:
        msb = v.bit_length() - 1
        piv = basis.get(msb)
        if piv is None:
            return False
        v ^= piv
    return True


def permute_mask(mask: int, perm: list[int]) -> int:
    out = 0
    v = mask
    while v:
        lsb = v & -v
        bit = lsb.bit_length() - 1
        out |= 1 << perm[bit]
        v ^= lsb
    return out


def verify_code_exact(entry: dict) -> None:
    mat_path = ROOT / entry["matrix_relpath"]
    if not mat_path.is_file():
        raise FileNotFoundError(f"Missing matrix file: {mat_path}")

    actual_sha = sha256_file(mat_path)
    if actual_sha != entry["input_sha256"]:
        raise RuntimeError(f"{entry['code_id']}: SHA-256 mismatch ({actual_sha} != {entry['input_sha256']})")

    n, hx, hz, auts, max_w = parse_matrix_file(mat_path)
    if n != entry["n"]:
        raise RuntimeError(f"{entry['code_id']}: n mismatch ({n} != {entry['n']})")
    if max_w != entry["max_check_weight"]:
        raise RuntimeError(f"{entry['code_id']}: max check weight mismatch ({max_w} != {entry['max_check_weight']})")
    expected_limit = 6 if entry["family"].startswith("w6_") else 8
    if max_w > expected_limit:
        raise RuntimeError(f"{entry['code_id']}: check weight {max_w} exceeds {expected_limit}")

    # Exact CSS orthogonality: H_X H_Z^T = 0 (mod 2)
    for rx in hx:
        for rz in hz:
            if (rx & rz).bit_count() & 1:
                raise RuntimeError(f"{entry['code_id']}: H_X and H_Z do not commute")

    # Exact GF(2) ranks and logical dimension k
    bx = gf2_basis(hx)
    bz = gf2_basis(hz)
    k = n - len(bx) - len(bz)
    if k != entry["k"]:
        raise RuntimeError(f"{entry['code_id']}: k mismatch ({k} != {entry['k']})")

    # Exact automorphism check
    hx_set = set(hx)
    hz_set = set(hz)
    for perm in auts:
        if {permute_mask(r, perm) for r in hx} != hx_set:
            raise RuntimeError(f"{entry['code_id']}: automorphism does not preserve H_X")
        if {permute_mask(r, perm) for r in hz} != hz_set:
            raise RuntimeError(f"{entry['code_id']}: automorphism does not preserve H_Z")

    # Exact logical witness verification on Z and X sectors
    for side, witness, check_rows, stab_basis, expected_d in [
        ("Z", entry["witness_Z"], hx, bz, entry["d_Z"]),
        ("X", entry["witness_X"], hz, bx, entry["d_X"]),
    ]:
        if len(witness) != expected_d or len(set(witness)) != expected_d:
            raise RuntimeError(f"{entry['code_id']} ({side}): witness weight != {expected_d}")
        mask = 0
        for q in witness:
            if q < 0 or q >= n:
                raise RuntimeError(f"{entry['code_id']} ({side}): witness qubit {q} out of range")
            mask |= 1 << q
        for r in check_rows:
            if (r & mask).bit_count() & 1:
                raise RuntimeError(f"{entry['code_id']} ({side}): witness fails parity check")
        if in_span(mask, stab_basis):
            raise RuntimeError(f"{entry['code_id']} ({side}): witness is a trivial stabilizer")

    # Exact rational k d^2 / n check
    d = min(entry["d_Z"], entry["d_X"])
    frac = Fraction(k * d * d, n)
    if f"{frac.numerator}/{frac.denominator}" != entry["kd2_over_n_exact"]:
        raise RuntimeError(f"{entry['code_id']}: rational kd^2/n mismatch")


def verify_raw_certificates(summary: dict) -> None:
    by_id = {c["code_id"]: c for c in summary["codes"]}
    for fname in (
        "w6_phaseb_exact_distances.json",
        "w6_phasec_exact_distances.json",
        "w6_phased_exact_distances.json",
        "w6_phasee_exact_distances.json",
        "w6_phasef_exact_distances.json",
        "w6_phaseg_exact_distances.json",
        "w6_phaseh_exact_distances.json",
        "w6_phasei_exact_distances.json",
        "w8_exact_distances.json",
    ):
        cert = json.loads((ROOT / "data/certificates" / fname).read_text(encoding="utf-8"))
        for e in cert["entries"]:
            row = by_id.get(e["code_id"])
            if row is None:
                raise RuntimeError(f"{fname}: missing {e['code_id']} in codes_summary.json")
            if e["input_sha256"] != row["input_sha256"]:
                raise RuntimeError(f"{fname}: sha mismatch on {e['code_id']}")
            runs = e["runs"]
            run_list = list(runs.values()) if isinstance(runs, dict) else list(runs)
            if not run_list:
                raise RuntimeError(f"{fname}: empty runs on {e['code_id']}")
            for r in run_list:
                for side_key, exp_d in (("sector_Z", row["d_Z"]), ("sector_X", row["d_X"])):
                    sec = r[side_key]
                    if int(sec["exact_d"]) != exp_d or not bool(sec["complete"]):
                        raise RuntimeError(f"{fname}: incomplete or mismatched {side_key} on {e['code_id']}")

    for ph in ("e", "f", "g", "h", "i"):
        cc_path = ROOT / f"data/certificates/w6_phase{ph}_crosscheck_exactB.json"
        cert_path = ROOT / f"data/certificates/w6_phase{ph}_exact_distances.json"
        cc = json.loads(cc_path.read_text(encoding="utf-8"))
        if not bool(cc.get("all_agree")):
            raise RuntimeError(f"{cc_path.name}: all_agree is not True")
        cert_sha = sha256_file(cert_path)
        if cc.get("certificate_sha256") != cert_sha:
            raise RuntimeError(f"{cc_path.name}: certificate_sha256 mismatch ({cc.get('certificate_sha256')} != {cert_sha})")
        runs = cc.get("runs", [])
        if not runs or not all(bool(r.get("agrees")) for r in runs):
            raise RuntimeError(f"{cc_path.name}: empty or disagreeing exactB runs")


def verify_structural_theorems() -> None:
    build_dir = ROOT / "build"
    build_dir.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=build_dir) as td:
        td_path = Path(td)
        for script_rel, ref_rel in STRUCTURAL_THEOREM_CHECKS:
            out_path = td_path / Path(ref_rel).name
            subprocess.run(
                [sys.executable, str(ROOT / script_rel), "--out", str(out_path)],
                check=True,
                cwd=str(ROOT),
                capture_output=True,
                text=True,
            )
            got = json.loads(out_path.read_text(encoding="utf-8"))
            exp = json.loads((ROOT / ref_rel).read_text(encoding="utf-8"))
            if got != exp:
                raise RuntimeError(f"Structural theorem mismatch: {script_rel} vs {ref_rel}")


def verify_checksums() -> int:
    checksums_path = ROOT / "CHECKSUMS"
    if not checksums_path.is_file():
        return 0
    count = 0
    for ln in checksums_path.read_text(encoding="utf-8").splitlines():
        if not ln.strip():
            continue
        digest, rel = ln.split("  ", 1)
        target = ROOT / rel
        if not target.is_file():
            raise FileNotFoundError(f"CHECKSUMS: missing file {rel}")
        actual = sha256_file(target)
        if actual != digest:
            raise RuntimeError(f"CHECKSUMS: SHA-256 mismatch for {rel} ({actual} != {digest})")
        count += 1
    return count


def build_c_prover(src_rel: str = "src/certify_w6_cluster.c", bin_name: str = "certify_w6_cluster") -> Path:
    build_dir = ROOT / "build"
    build_dir.mkdir(exist_ok=True)
    bin_path = build_dir / bin_name
    src_path = ROOT / src_rel
    cmd = [
        "cc",
        "-O3",
        "-std=c11",
        "-Wall",
        "-Wextra",
        "-Werror",
        "-pthread",
        str(src_path),
        "-o",
        str(bin_path),
    ]
    subprocess.run(cmd, check=True)
    return bin_path


def run_live_c_proof(bin_path: Path, entry: dict, sym_mode: int, maxw: int, threads: int) -> tuple[int, int, float]:
    mat_path = ROOT / entry["matrix_relpath"]
    t0 = time.monotonic()
    proc = subprocess.run(
        [str(bin_path), str(mat_path), str(maxw), str(threads), "4", str(sym_mode), "both"],
        check=True,
        capture_output=True,
        text=True,
    )
    elapsed = time.monotonic() - t0
    res = json.loads(proc.stdout)
    sz = res["sector_Z"]
    sx = res["sector_X"]
    if (
        res["n"] != entry["n"]
        or res["k"] != entry["k"]
        or res["input_sha256"] != entry["input_sha256"]
        or not sz.get("complete")
        or not sx.get("complete")
        or int(sz["exact_d"]) != entry["d_Z"]
        or int(sx["exact_d"]) != entry["d_X"]
    ):
        raise RuntimeError(
            f"Live C proof mismatch on {entry['code_id']}: got Z={sz.get('exact_d')} X={sx.get('exact_d')} "
            f"complete=({sz.get('complete')},{sx.get('complete')}), expected Z={entry['d_Z']} X={entry['d_X']}"
        )
    return int(sz["exact_d"]), int(sx["exact_d"]), elapsed


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify low-weight CSS qLDPC codes and exact distance certificates.")
    ap.add_argument("--skip-live-c", action="store_true", help="Skip compiling and running live C11 exact distance proofs.")
    ap.add_argument("--code", action="append", default=[], help="Live-prove a specific code_id (repeatable).")
    ap.add_argument("--sym-mode", type=int, default=1, choices=[0, 1], help="Symmetry mode for --code live proofs.")
    ap.add_argument("--threads", type=int, default=min(2, os.cpu_count() or 2), help="Worker threads for C11 prover.")
    args = ap.parse_args()

    checked_files = verify_checksums()
    if checked_files:
        print(f"[OK] CHECKSUMS verified ({checked_files} tracked files).")

    summary = json.loads((ROOT / "data/codes_summary.json").read_text(encoding="utf-8"))
    codes = summary["codes"]
    by_id = {c["code_id"]: c for c in codes}

    t0 = time.monotonic()
    for entry in codes:
        verify_code_exact(entry)
    verify_raw_certificates(summary)
    dt = time.monotonic() - t0
    print(
        f"[OK] Exact GF(2), SHA-256, automorphism, exactB cross-check, and Z/X logical-witness checks passed "
        f"for all {len(codes)}/{len(codes)} codes in {dt:.2f}s "
        f"({summary['counts']['new_w6_codes']} new weight-6 lifts across "
        f"{summary['counts']['new_w6_distinct_triples']} triples + "
        f"{summary['counts']['new_w8_codes']} new weight-8 CSS frontier codes + "
        f"{summary['counts']['baselines_exact_certified']} exact-certified baselines)."
    )

    t1 = time.monotonic()
    verify_structural_theorems()
    dt_th = time.monotonic() - t1
    print(
        f"[OK] Live exact symbolic structural theorem checks passed "
        f"(Phase G abelian ceiling, Phase H involution-semidirect analysis & ceiling, "
        f"Phase I N_2(K) center theorem) in {dt_th:.2f}s."
    )

    if args.skip_live_c:
        return 0

    bin_base = build_c_prover("src/certify_w6_cluster.c", "certify_w6_cluster")
    bin_phaseh = build_c_prover("src/certify_w6_phaseh_cluster.c", "certify_w6_phaseh_cluster")
    print(
        f"[OK] Compiled strict C11 exact distance provers: "
        f"{bin_base.relative_to(ROOT)} and {bin_phaseh.relative_to(ROOT)}"
    )

    if args.code:
        for cid in args.code:
            if cid not in by_id:
                raise SystemExit(f"Unknown code_id: {cid}")
            entry = by_id[cid]
            prover = (
                bin_phaseh
                if entry["n"] > 1024 or entry["family"] in {"w6_phaseh", "w6_phasei"}
                else bin_base
            )
            dz, dx, sec = run_live_c_proof(
                prover, entry, sym_mode=args.sym_mode, maxw=entry["d"] + 1, threads=args.threads
            )
            print(
                f"[LIVE EXACT PROOF OK] {cid:<30} [[{entry['n']},{entry['k']},{entry['d']}]] "
                f"w={entry['max_check_weight']}  d_Z={dz} d_X={dx}  sym_mode={args.sym_mode}  "
                f"prover={prover.name}  ({sec:.2f}s)"
            )
        return 0

    for cid, sym_mode, maxw in DEFAULT_LIVE_BENCHMARKS:
        entry = by_id[cid]
        dz, dx, sec = run_live_c_proof(bin_base, entry, sym_mode=sym_mode, maxw=maxw, threads=args.threads)
        print(
            f"[LIVE EXACT PROOF OK] {cid:<30} [[{entry['n']},{entry['k']},{entry['d']}]] "
            f"w={entry['max_check_weight']}  d_Z={dz} d_X={dx}  sym_mode={sym_mode}  "
            f"prover={bin_base.name}  ({sec:.2f}s)"
        )
    for cid, sym_mode, maxw in PHASEH_LIVE_CROSSCHECKS:
        entry = by_id[cid]
        dz, dx, sec = run_live_c_proof(bin_phaseh, entry, sym_mode=sym_mode, maxw=maxw, threads=args.threads)
        print(
            f"[LIVE EXACT PROOF OK] {cid:<30} [[{entry['n']},{entry['k']},{entry['d']}]] "
            f"w={entry['max_check_weight']}  d_Z={dz} d_X={dx}  sym_mode={sym_mode}  "
            f"prover={bin_phaseh.name}  ({sec:.2f}s)"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
