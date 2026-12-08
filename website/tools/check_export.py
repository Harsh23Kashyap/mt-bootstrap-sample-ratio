"""Accept or reject a seed export from the site: provenance, claim ids and the recomputed width ratio.

Usage: python3 website/tools/check_export.py <export.json>   (run from the package folder)
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.abspath(os.path.join(HERE, "..", ".."))


def main():
    exp = json.load(open(sys.argv[1]))
    data_path = os.path.join(HERE, "..", "dist", "data.json")
    if not os.path.exists(data_path):
        data_path = os.path.join(HERE, "..", "public", "data.json")
    data = json.load(open(data_path))
    body = {k: v for k, v in data.items() if k != "data_sha256"}
    problems = []
    if hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest() != data["data_sha256"]:
        problems.append("site data.json does not match its own data_sha256")
    if exp.get("data_sha256") != data["data_sha256"]:
        problems.append("export data_sha256 differs from the site data")
    if exp.get("package_version") != data["package_version"]:
        problems.append("package_version differs")
    known = {c["id"] for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    missing = [c for c in exp.get("claim_ids", []) if c not in known]
    if not exp.get("claim_ids") or missing:
        problems.append(f"claim ids missing or unknown: {missing}")
    case = next((s for s in data["seeds"] if s["seed"] == exp.get("seed")), None)
    if case is None:
        problems.append(f"seed {exp.get('seed')} is not in the site data")
    else:
        for key in ("widths_r10", "widths_r05", "width_ratio"):
            if exp.get(key) != case[key]:
                problems.append(f"{key} differs from the site data")
        w10, w05 = exp.get("widths_r10", []), exp.get("widths_r05", [])
        if len(w10) == len(w05) == 2:
            ratio = sum(b / a for a, b in zip(w10, w05)) / 2
            if abs(ratio - case["width_ratio"]) > 1e-9 or abs(ratio - exp.get("recomputed_ratio", -1)) > 1e-9:
                problems.append(f"recomputed ratio {ratio} does not match")
        else:
            problems.append("expected two systems")
    for p in problems:
        print("FAIL", p)
    print("export check", "FAIL" if problems else "PASS")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
