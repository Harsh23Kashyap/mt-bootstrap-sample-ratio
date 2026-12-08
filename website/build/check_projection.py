"""Compare every field in dist/data.json back to claims.json and results/. Exit 1 on any difference."""
import hashlib
import json
import os
import sys

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DIST = os.path.join(os.path.dirname(__file__), "..", "dist", "data.json")


def main():
    data = json.load(open(DIST))
    claims = {c["id"]: c for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    problems = []
    for c in data["claims"]:
        src = claims.get(c["id"])
        if not src:
            problems.append(f"claim {c['id']} not in claims.json")
        elif src["text"] != c["text"] or src["display_values"] != c["display_values"]:
            problems.append(f"claim {c['id']} differs from claims.json")
    summary = json.load(open(os.path.join(PKG, "results", "eval", "summary.json")))
    for k in ("mean", "ci95", "ratios"):
        if data["bleu"][k] != summary["bleu"][k]:
            problems.append(f"bleu.{k} differs from results/eval/summary.json")
    if data["sentences"] != summary["n"] or data["num_samples"] != summary["num_samples"]:
        problems.append("sentences or num_samples differ from summary.json")
    bleu = [json.loads(l) for l in open(os.path.join(PKG, "results", "eval", "progress.jsonl"))]
    bleu = [r for r in bleu if r["score"] == "bleu"]
    if len(bleu) != len(data["seeds"]):
        problems.append("seed count differs from progress.jsonl")
    for rec, s in zip(bleu, data["seeds"]):
        if (rec["seed"], rec["width_ratio"], rec["widths"]["1.0"], rec["widths"]["0.5"]) != (s["seed"], s["width_ratio"], s["widths_r10"], s["widths_r05"]):
            problems.append(f"seed {s['seed']} differs from progress.jsonl")
    body = {k: v for k, v in data.items() if k != "data_sha256"}
    if hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest() != data["data_sha256"]:
        problems.append("data_sha256 does not match the projected body")
    for p in problems:
        print("FAIL", p)
    print("projection check", "FAIL" if problems else "PASS")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
