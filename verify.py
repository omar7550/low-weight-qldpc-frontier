#!/usr/bin/env python3
"""Independent exact verifier for all 144 low-weight CSS qLDPC codes.

Uses only the Python standard library (zero third-party dependencies, zero
floating-point arithmetic in mathematical checks) plus all nine bundled C11
exact cluster branch-and-bound distance and infinite-group N_2(K) provers
under `src/`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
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

PROVER_LIVE_CHECKS = [
    ("certify_w6_phaseh_cluster", "pp6_252_36_12_tkm_c_C18", 1, 12),
    ("certify_w6_phaseh_cluster", "pp6_350_50_13_tkm_d_C25", 1, 13),
    ("certify_w6_phasej_cluster", "pp6_924_132_17_tkm_d_G66_1", 1, 17),
    ("certify_w6_phasel_cluster", "pp6_924_132_17_tkm_d_G66_1", 1, 17),
    ("certify_w6_crown_cluster", "mm7x16_45_1_720_92_17", 1, 17),
    ("certify_w6_crown_cluster", "gross_144_12_12", 1, 12),
    ("certify_w8_phase2_cluster", "p2_320_36_16", 1, 16),
    ("certify_w8_phase5_cluster", "lee_146_18_14", 1, 14),
]

C_PROVERS = [
    ("src/certify_w6_cluster.c", "certify_w6_cluster"),
    ("src/certify_w6_phaseh_cluster.c", "certify_w6_phaseh_cluster"),
    ("src/certify_w6_phasej_cluster.c", "certify_w6_phasej_cluster"),
    ("src/certify_w6_phasel_cluster.c", "certify_w6_phasel_cluster"),
    ("src/certify_w6_crown_cluster.c", "certify_w6_crown_cluster"),
    ("src/certify_w8_phase2_cluster.c", "certify_w8_phase2_cluster"),
    ("src/certify_w8_phase5_cluster.c", "certify_w8_phase5_cluster"),
    ("src/verify_tkm_d_n2k_phasek.c", "verify_tkm_d_n2k_phasek"),
    ("src/verify_tkm_d_n2k_phasel.c", "verify_tkm_d_n2k_phasel"),
]

STRUCTURAL_THEOREM_CHECKS = [
    ("scripts/verify_tkm_d_abelian_ceiling.py", "data/qldpc/w6_phaseg/tkm_d_abelian_ceiling.json"),
    ("scripts/analyze_tkm_d_semidirect.py", "data/qldpc/w6_phaseh/tkm_d_semidirect_analysis.json"),
    ("scripts/verify_tkm_d_semidirect_ceiling.py", "data/qldpc/w6_phaseh/tkm_d_semidirect_ceiling.json"),
    ("scripts/analyze_tkm_d_nilpotent.py", "data/qldpc/w6_phasei/tkm_d_nilpotent_analysis.json"),
]

EXACT_DISTANCE_CERTS = [
    ("w6_phaseb_exact_distances.json", None),
    ("w6_phasec_exact_distances.json", None),
    ("w6_phased_exact_distances.json", None),
    ("w6_phasee_exact_distances.json", None),
    ("w6_phasef_exact_distances.json", None),
    ("w6_phaseg_exact_distances.json", None),
    ("w6_phaseh_exact_distances.json", "src/certify_w6_phaseh_cluster.c"),
    ("w6_phasei_exact_distances.json", "src/certify_w6_phaseh_cluster.c"),
    ("w6_phasej_exact_distances.json", "src/certify_w6_phasej_cluster.c"),
    ("w6_phasek_exact_distances.json", "src/certify_w6_phasej_cluster.c"),
    ("w6_compact_n1000_exact_distances.json", "src/certify_w6_phasej_cluster.c"),
    ("w6_phasel_exact_distances.json", "src/certify_w6_phasel_cluster.c"),
    ("w6_phasem_exact_distances.json", "src/certify_w6_phasel_cluster.c"),
    ("w6_phasen_exact_distances.json", "src/certify_w6_phasel_cluster.c"),
    ("w6_phaseo_exact_distances.json", "src/certify_w6_phasel_cluster.c"),
    ("w6_crown_exact_distances.json", "src/certify_w6_crown_cluster.c"),
    ("w6_2bga_n1000_exact_distances.json", "src/certify_w6_crown_cluster.c"),
    ("w8_exact_distances.json", None),
    ("w8_phase2_exact_distances.json", "src/certify_w8_phase2_cluster.c"),
    ("w8_phase3_exact_distances.json", "src/certify_w8_phase2_cluster.c"),
    ("w8_phase4_exact_distances.json", "src/certify_w8_phase2_cluster.c"),
    ("w8_phase5_exact_distances.json", "src/certify_w8_phase5_cluster.c"),
]

EXACTB_CROSSCHECKS = [
    ("w6_phasee_crosscheck_exactB.json", "w6_phasee_exact_distances.json"),
    ("w6_phasef_crosscheck_exactB.json", "w6_phasef_exact_distances.json"),
    ("w6_phaseg_crosscheck_exactB.json", "w6_phaseg_exact_distances.json"),
    ("w6_phaseh_crosscheck_exactB.json", "w6_phaseh_exact_distances.json"),
    ("w6_phasei_crosscheck_exactB.json", "w6_phasei_exact_distances.json"),
    ("w6_phasej_crosscheck_exactB.json", "w6_phasej_exact_distances.json"),
    ("w6_phasek_crosscheck_exactB.json", "w6_phasek_exact_distances.json"),
    ("w6_compact_n1000_crosscheck_exactB.json", "w6_compact_n1000_exact_distances.json"),
    ("w6_phasel_crosscheck_exactB.json", "w6_phasel_exact_distances.json"),
    ("w6_phasem_crosscheck_exactB.json", "w6_phasem_exact_distances.json"),
    ("w6_phasen_crosscheck_exactB.json", "w6_phasen_exact_distances.json"),
    ("w6_phaseo_crosscheck_exactB.json", "w6_phaseo_exact_distances.json"),
    ("w6_crown_crosscheck_exactB.json", "w6_crown_exact_distances.json"),
    ("w6_2bga_n1000_crosscheck_exactB.json", "w6_2bga_n1000_exact_distances.json"),
    ("w8_phase2_crosscheck_exactB.json", "w8_phase2_exact_distances.json"),
    ("w8_phase3_crosscheck_exactB.json", "w8_phase3_exact_distances.json"),
    ("w8_phase4_crosscheck_exactB.json", "w8_phase4_exact_distances.json"),
    ("w8_phase5_crosscheck_exactB.json", "w8_phase5_exact_distances.json"),
]

N2K_PULLBACK_CERTS = [
    ("data/qldpc/w6_phasej/n2k_witness_pullback.json", "data/certificates/w6_phasej_exact_distances.json"),
    ("data/qldpc/w6_phasek/n2k_witness_pullback.json", "data/certificates/w6_phasek_exact_distances.json"),
    ("data/qldpc/w6_phasel/n2k_witness_pullback.json", "data/certificates/w6_phasel_exact_distances.json"),
    ("data/qldpc/w6_phasem/n2k_witness_pullback.json", "data/certificates/w6_phasem_exact_distances.json"),
    ("data/qldpc/w6_phasen/n2k_witness_pullback.json", "data/certificates/w6_phasen_exact_distances.json"),
    ("data/qldpc/w6_phaseo/n2k_witness_pullback.json", "data/certificates/w6_phaseo_exact_distances.json"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_matrix_file(
    path: Path,
) -> tuple[int, list[int], list[int], list[list[int]], list[list[int]], list[list[int]], int]:
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    header = [int(x) for x in lines[0].split()]
    if len(header) != 4:
        raise ValueError(f"{path}: expected 4 integers on header line, got {header}")
    n, mx, mz, naut = header
    if len(lines) != 1 + mx + mz + naut:
        raise ValueError(f"{path}: expected {1 + mx + mz + naut} lines, got {len(lines)}")

    max_w = 0

    def parse_rows(start: int, count: int) -> tuple[list[int], list[list[int]]]:
        nonlocal max_w
        masks: list[int] = []
        supports: list[list[int]] = []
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
            masks.append(mask)
            supports.append(cols)
        return masks, supports

    hx, hx_cols = parse_rows(1, mx)
    hz, hz_cols = parse_rows(1 + mx, mz)

    auts: list[list[int]] = []
    for idx in range(1 + mx + mz, 1 + mx + mz + naut):
        perm = [int(x) for x in lines[idx].split()]
        if len(perm) != n or sorted(perm) != list(range(n)):
            raise ValueError(f"{path}:{idx + 1}: invalid automorphism permutation")
        auts.append(perm)

    return n, hx, hz, hx_cols, hz_cols, auts, max_w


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

    n, hx, hz, hx_cols, hz_cols, auts, max_w = parse_matrix_file(mat_path)
    if n != entry["n"]:
        raise RuntimeError(f"{entry['code_id']}: n mismatch ({n} != {entry['n']})")
    if max_w != entry["max_check_weight"]:
        raise RuntimeError(f"{entry['code_id']}: max check weight mismatch ({max_w} != {entry['max_check_weight']})")
    expected_limit = 6 if entry["family"].startswith("w6_") else 8
    if max_w > expected_limit:
        raise RuntimeError(f"{entry['code_id']}: check weight {max_w} exceeds {expected_limit}")

    # Exact CSS orthogonality: H_X H_Z^T = 0 (mod 2), via sparse column incidence
    z_by_col: list[list[int]] = [[] for _ in range(n)]
    for zi, cols in enumerate(hz_cols):
        for c in cols:
            z_by_col[c].append(zi)
    for cols in hx_cols:
        odd_z: set[int] = set()
        for c in cols:
            for zi in z_by_col[c]:
                if zi in odd_z:
                    odd_z.remove(zi)
                else:
                    odd_z.add(zi)
        if odd_z:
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
    if d != entry["d"]:
        raise RuntimeError(f"{entry['code_id']}: d mismatch ({d} != {entry['d']})")
    frac = Fraction(k * d * d, n)
    if f"{frac.numerator}/{frac.denominator}" != entry["kd2_over_n_exact"]:
        raise RuntimeError(f"{entry['code_id']}: rational kd^2/n mismatch")


def verify_raw_certificates(summary: dict) -> None:
    by_id = {c["code_id"]: c for c in summary["codes"]}
    seen_cert_ids: set[str] = set()

    for fname, prover_src_rel in EXACT_DISTANCE_CERTS:
        cert_path = ROOT / "data/certificates" / fname
        cert = json.loads(cert_path.read_text(encoding="utf-8"))
        if prover_src_rel is not None:
            expected_prover_sha = sha256_file(ROOT / prover_src_rel)
            recorded_prover_sha = cert.get("prover_c_sha256")
            if recorded_prover_sha is None and isinstance(cert.get("source_sha256"), dict):
                for key, val in cert["source_sha256"].items():
                    if Path(key).name == Path(prover_src_rel).name:
                        recorded_prover_sha = val
                        break
            if recorded_prover_sha is not None and recorded_prover_sha != expected_prover_sha:
                raise RuntimeError(
                    f"{fname}: prover SHA-256 mismatch ({recorded_prover_sha} != {expected_prover_sha})"
                )

        for e in cert["entries"]:
            cid = e["code_id"]
            seen_cert_ids.add(cid)
            row = by_id.get(cid)
            if row is None:
                raise RuntimeError(f"{fname}: missing {cid} in codes_summary.json")
            if e["input_sha256"] != row["input_sha256"]:
                raise RuntimeError(f"{fname}: sha mismatch on {cid}")
            runs = e["runs"]
            run_list = list(runs.values()) if isinstance(runs, dict) else list(runs)
            if not run_list:
                raise RuntimeError(f"{fname}: empty runs on {cid}")
            for r in run_list:
                for side_key, exp_d in (("sector_Z", row["d_Z"]), ("sector_X", row["d_X"])):
                    sec = r[side_key]
                    if int(sec["exact_d"]) != exp_d or not bool(sec["complete"]):
                        raise RuntimeError(f"{fname}: incomplete or mismatched {side_key} on {cid}")

    if seen_cert_ids != set(by_id.keys()):
        missing = sorted(set(by_id.keys()) - seen_cert_ids)
        raise RuntimeError(f"Summary codes not covered by raw certificates: {missing}")

    for cc_name, cert_name in EXACTB_CROSSCHECKS:
        cc_path = ROOT / "data/certificates" / cc_name
        cert_path = ROOT / "data/certificates" / cert_name
        cc = json.loads(cc_path.read_text(encoding="utf-8"))
        cert = json.loads(cert_path.read_text(encoding="utf-8"))
        if not bool(cc.get("all_agree")):
            raise RuntimeError(f"{cc_name}: all_agree is not True")
        cert_sha = sha256_file(cert_path)
        if cc.get("certificate_sha256") != cert_sha:
            raise RuntimeError(f"{cc_name}: certificate_sha256 mismatch ({cc.get('certificate_sha256')} != {cert_sha})")
        runs = cc.get("runs", [])
        if not runs or not all(bool(r.get("agrees")) for r in runs):
            raise RuntimeError(f"{cc_name}: empty or disagreeing exactB runs")
        # Confirm every certified code in cert has Z and X runs at W=d-1 and W=d
        covered = {(r["code_id"], r["side"], int(r["W"])) for r in runs}
        for e in cert["entries"]:
            cid = e["code_id"]
            row = by_id[cid]
            for side, exp_d in (("Z", row["d_Z"]), ("X", row["d_X"])):
                if (cid, side, exp_d - 1) not in covered or (cid, side, exp_d) not in covered:
                    raise RuntimeError(f"{cc_name}: missing exactB coverage for {cid} {side} at W={exp_d-1}/{exp_d}")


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

    # Verify N_2(K) lower-bound, pullback, H(5,5;5) witness, and prover-regression certificates
    templates_sha = sha256_file(ROOT / "data/qldpc/w6_phaseb/templates.json")

    lb_j_path = ROOT / "data/qldpc/w6_phasej/tkm_d_n2k_lb.json"
    lb_j = json.loads(lb_j_path.read_text(encoding="utf-8"))
    if lb_j.get("templates_sha256") != templates_sha or lb_j.get("proven_universal_d_lb") != 22:
        raise RuntimeError("w6_phasej/tkm_d_n2k_lb.json failed consistency check")

    lb_k_path = ROOT / "data/qldpc/w6_phasek/tkm_d_n2k_w22.json"
    lb_k = json.loads(lb_k_path.read_text(encoding="utf-8"))
    if (
        lb_k.get("templates_sha256") != templates_sha
        or lb_k.get("c_source_sha256") != sha256_file(ROOT / "src/verify_tkm_d_n2k_phasek.c")
        or lb_k.get("phasej_lb_sha256") != sha256_file(lb_j_path)
        or not lb_k.get("phasej_w1_21_regression_exact")
        or lb_k.get("proven_universal_d_lb") != 23
        or lb_k.get("found_any_cluster") is not False
    ):
        raise RuntimeError("w6_phasek/tkm_d_n2k_w22.json failed consistency check")

    lb_l_path = ROOT / "data/qldpc/w6_phasel/tkm_d_n2k_w23.json"
    lb_l = json.loads(lb_l_path.read_text(encoding="utf-8"))
    if (
        lb_l.get("templates_sha256") != templates_sha
        or lb_l.get("c_source_sha256") != sha256_file(ROOT / "src/verify_tkm_d_n2k_phasel.c")
        or not lb_l.get("phasek_w1_22_regression_exact")
        or lb_l.get("proven_universal_d_lb") != 25
        or lb_l.get("found_any_cluster") is not False
    ):
        raise RuntimeError("w6_phasel/tkm_d_n2k_w23.json failed consistency check")

    for pb_rel, cert_rel in N2K_PULLBACK_CERTS:
        pb = json.loads((ROOT / pb_rel).read_text(encoding="utf-8"))
        if not pb.get("all_witnesses_finite_group_specific"):
            raise RuntimeError(f"{pb_rel}: all_witnesses_finite_group_specific is not True")
        if pb.get("certificate_sha256") != sha256_file(ROOT / cert_rel):
            raise RuntimeError(f"{pb_rel}: certificate_sha256 mismatch vs {cert_rel}")

    h555 = json.loads((ROOT / "data/qldpc/w6_phasej/h555_zero_commutator_witnesses.json").read_text(encoding="utf-8"))
    if (
        h555.get("templates_sha256") != templates_sha
        or not h555.get("all_zero_commutator_d_le_18_verified")
        or len(h555.get("witnesses", [])) != 104
    ):
        raise RuntimeError("w6_phasej/h555_zero_commutator_witnesses.json failed consistency check")

    reg_j = json.loads((ROOT / "data/qldpc/w6_phasej/prover_regression.json").read_text(encoding="utf-8"))
    if (
        not reg_j.get("all_agree")
        or reg_j.get("phaseh_prover_sha256") != sha256_file(ROOT / "src/certify_w6_phaseh_cluster.c")
        or reg_j.get("phasej_prover_sha256") != sha256_file(ROOT / "src/certify_w6_phasej_cluster.c")
    ):
        raise RuntimeError("w6_phasej/prover_regression.json failed consistency check")

    reg_l = json.loads((ROOT / "data/qldpc/w6_phasel/prover_regression.json").read_text(encoding="utf-8"))
    if (
        not reg_l.get("all_agree")
        or reg_l.get("phasel_prover_sha256") != sha256_file(ROOT / "src/certify_w6_phasel_cluster.c")
    ):
        raise RuntimeError("w6_phasel/prover_regression.json failed consistency check")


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


def build_c_prover(src_rel: str, bin_name: str) -> Path:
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


def run_live_n2k_check(
    bin_path: Path,
    ref_json_rel: str,
    maxw: int,
    threads: int,
    split_depth: int | None = None,
) -> float:
    ref = json.loads((ROOT / ref_json_rel).read_text(encoding="utf-8"))
    level_re = re.compile(
        r"^LEVEL\s+side=([ZX])\s+w=(\d+)\s+nodes=(\d+)\s+found=(\d+).*completed_roots=(\d+)/14"
    )
    t0 = time.monotonic()
    for side in ("Z", "X"):
        cmd = [str(bin_path), side, "1", str(maxw), str(threads)]
        if split_depth is not None:
            cmd.append(str(split_depth))
        proc = subprocess.run(cmd, check=True, capture_output=True, text=True)
        exp_levels = {int(lv["w"]): lv for lv in ref["sectors"][f"sector_{side}"]["levels"]}
        seen_w: set[int] = set()
        for ln in proc.stdout.splitlines():
            m = level_re.match(ln.strip())
            if not m:
                continue
            s_got, w_got, nodes_got, found_got, roots_got = (
                m.group(1),
                int(m.group(2)),
                int(m.group(3)),
                int(m.group(4)),
                int(m.group(5)),
            )
            if s_got != side or roots_got != 14 or found_got != 0:
                raise RuntimeError(f"Live N_2(K) check failed on {bin_path.name} {side} w={w_got}: {ln}")
            exp = exp_levels[w_got]
            if nodes_got != int(exp["nodes"]):
                raise RuntimeError(
                    f"Live N_2(K) node mismatch on {bin_path.name} {side} w={w_got}: "
                    f"{nodes_got} != {exp['nodes']}"
                )
            seen_w.add(w_got)
        if seen_w != set(range(1, maxw + 1)):
            raise RuntimeError(f"Live N_2(K) missing levels on {bin_path.name} {side}: {sorted(seen_w)}")
    return time.monotonic() - t0


def select_prover(entry: dict, bins: dict[str, Path]) -> Path:
    fam = entry["family"]
    if fam == "w8_phase5":
        return bins["certify_w8_phase5_cluster"]
    if fam in {"w8_phase2", "w8_phase3", "w8_phase4"}:
        return bins["certify_w8_phase2_cluster"]
    if fam in {"w6_crown", "w6_2bga_n1000"}:
        return bins["certify_w6_crown_cluster"]
    if fam in {"w6_phasel", "w6_phasem", "w6_phasen", "w6_phaseo"} or entry["n"] > 4096:
        return bins["certify_w6_phasel_cluster"]
    if fam in {"w6_phasej", "w6_phasek", "w6_compact_n1000"} or entry["n"] > 2048:
        return bins["certify_w6_phasej_cluster"]
    if fam in {"w6_phaseh", "w6_phasei"} or entry["n"] > 1024:
        return bins["certify_w6_phaseh_cluster"]
    return bins["certify_w6_cluster"]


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
    counts = summary["counts"]
    print(
        f"[OK] Exact GF(2), SHA-256, automorphism, exactB cross-check ({len(EXACTB_CROSSCHECKS)}/{len(EXACTB_CROSSCHECKS)} files), and Z/X logical-witness checks passed "
        f"for all {len(codes)}/{len(codes)} codes in {dt:.2f}s "
        f"({counts['new_w6_codes']} new weight-6 lifts across {counts['new_w6_distinct_triples']} triples + "
        f"{counts['new_w8_codes']} new weight-8 CSS frontier codes + "
        f"{counts['main_only_superseded_w6_codes']} main-only superseded weight-6 + "
        f"{counts['baselines_exact_certified']} exact-certified baselines)."
    )

    t1 = time.monotonic()
    verify_structural_theorems()
    dt_th = time.monotonic() - t1
    print(
        f"[OK] Live exact symbolic structural theorem checks & N_2(K)/pullback/regression certificate audits passed "
        f"(Phases G–O) in {dt_th:.2f}s."
    )

    if args.skip_live_c:
        return 0

    bins: dict[str, Path] = {}
    for src_rel, bin_name in C_PROVERS:
        bins[bin_name] = build_c_prover(src_rel, bin_name)
    print(f"[OK] Compiled all {len(bins)} strict C11 provers (-O3 -std=c11 -Wall -Wextra -Werror -pthread).")

    if args.code:
        for cid in args.code:
            if cid not in by_id:
                raise SystemExit(f"Unknown code_id: {cid}")
            entry = by_id[cid]
            prover = select_prover(entry, bins)
            maxw = max(entry["d_Z"], entry["d_X"]) + 1
            dz, dx, sec = run_live_c_proof(
                prover, entry, sym_mode=args.sym_mode, maxw=maxw, threads=args.threads
            )
            print(
                f"[LIVE EXACT PROOF OK] {cid:<30} [[{entry['n']},{entry['k']},{entry['d']}]] "
                f"w={entry['max_check_weight']}  d_Z={dz} d_X={dx}  sym_mode={args.sym_mode}  "
                f"prover={prover.name}  ({sec:.2f}s)"
            )
        return 0

    bin_base = bins["certify_w6_cluster"]
    for cid, sym_mode, maxw in DEFAULT_LIVE_BENCHMARKS:
        entry = by_id[cid]
        dz, dx, sec = run_live_c_proof(bin_base, entry, sym_mode=sym_mode, maxw=maxw, threads=args.threads)
        print(
            f"[LIVE EXACT PROOF OK] {cid:<30} [[{entry['n']},{entry['k']},{entry['d']}]] "
            f"w={entry['max_check_weight']}  d_Z={dz} d_X={dx}  sym_mode={sym_mode}  "
            f"prover={bin_base.name}  ({sec:.2f}s)"
        )

    for prover_name, cid, sym_mode, maxw in PROVER_LIVE_CHECKS:
        entry = by_id[cid]
        prover = bins[prover_name]
        dz, dx, sec = run_live_c_proof(prover, entry, sym_mode=sym_mode, maxw=maxw, threads=args.threads)
        print(
            f"[LIVE EXACT PROOF OK] {cid:<30} [[{entry['n']},{entry['k']},{entry['d']}]] "
            f"w={entry['max_check_weight']}  d_Z={dz} d_X={dx}  sym_mode={sym_mode}  "
            f"prover={prover.name}  ({sec:.2f}s)"
        )

    dt_n2k_k = run_live_n2k_check(
        bins["verify_tkm_d_n2k_phasek"],
        "data/qldpc/w6_phasek/tkm_d_n2k_w22.json",
        maxw=15,
        threads=args.threads,
    )
    print(f"[LIVE N_2(K) PROOF OK] verify_tkm_d_n2k_phasek  Z & X w=1..15 exact node-count match ({dt_n2k_k:.2f}s)")

    dt_n2k_l = run_live_n2k_check(
        bins["verify_tkm_d_n2k_phasel"],
        "data/qldpc/w6_phasel/tkm_d_n2k_w23.json",
        maxw=15,
        threads=args.threads,
        split_depth=4,
    )
    print(f"[LIVE N_2(K) PROOF OK] verify_tkm_d_n2k_phasel  Z & X w=1..15 (split=4) exact node-count match ({dt_n2k_l:.2f}s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
