"""Separately implemented validator for results/eval (BLEU and length interval width ratios).

Reads only the released text files, results/eval/progress.jsonl, results/eval/summary.json and
PROTOCOL.md values. BLEU follows the compare-mt 0.2.10 corpus definition: clipped n-gram counts
for n = 1..4 summed over the sampled sentences, per-sentence denominators floored at 1, equal
weights, log of a zero precision taken as 0, brevity penalty min(1, exp(1 - r/c)), scale 100.

Usage: python validate/validate_eval.py [eval_dir] [record_path]
"""
import copy
import hashlib
import json
import math
import os
import sys
from collections import Counter

import numpy as np

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EX = os.path.join(PKG, "private/upstream/compare-mt/example")
FILES = {
    "ted.ref.eng": "34531e41124cfdf7bada0c23c4f64a60fc89648b555b3946aa35950f87a75a6f",
    "ted.sys1.eng": "df2655692c322caefde1d18d22c67c8da91100f245cb9ae1def0b1ae6d9a7b1b",
    "ted.sys2.eng": "7ce1e028c3bb56197882015d7bd01b7816ca184ebba94a913ac34f44d1c6bf7f",
}
TOTAL_LINES = 2445
DEV = (0, 1000)
EVAL = (1000, 2445)
SEEDS = [0, 1, 2, 3]
NUM_SAMPLES = 1000
RATIOS = (0.5, 1.0)
T3 = 3.182
TOL = 1e-9
FULL_SET_BLEU = (22.4309, 24.0322)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def read_lines(name):
    with open(os.path.join(EX, name), encoding="utf-8") as f:
        return [line.strip().split() for line in f.readlines()]


def bleu_stats(ref, out):
    """Per-sentence array of [ref_len, out_len, num1, den1, ..., num4, den4]."""
    rows = []
    for r, o in zip(ref, out):
        row = [len(r), len(o)]
        for n in range(1, 5):
            oc = Counter(tuple(o[i:i + n]) for i in range(len(o) - n + 1))
            rc = Counter(tuple(r[i:i + n]) for i in range(len(r) - n + 1))
            row += [sum(min(c, rc[g]) for g, c in oc.items()), max(1, sum(oc.values()))]
        rows.append(row)
    return np.array(rows, dtype=np.int64)


def bleu_from_sums(s):
    ref_len, out_len = int(s[0]), int(s[1])
    if s[2] == 0:
        return 0.0
    logp = 0.0
    for n in range(4):
        num, den = int(s[2 + 2 * n]), int(s[3 + 2 * n])
        p = num / den if den != 0 else 0
        logp += (math.log(p) if p > 0 else 0) * 0.25
    bp = min(1, math.exp(1 - ref_len / out_len)) if out_len != 0 else 0
    return 100.0 * bp * math.exp(logp)


def corpus_score(score, stats, ids):
    s = stats[ids].sum(axis=0)
    if score == "bleu":
        return bleu_from_sums(s)
    return float(s[1] / s[0])


def widths_for(score, stats_by_sys, n, ratio, seed):
    rng = np.random.RandomState(seed)
    size = int(n * ratio)
    samples = [[] for _ in stats_by_sys]
    for _ in range(NUM_SAMPLES):
        ids = rng.choice(n, size=size, replace=True)
        for i, st in enumerate(stats_by_sys):
            samples[i].append(corpus_score(score, st, ids))
    lo, hi = int(NUM_SAMPLES * 0.025), int(NUM_SAMPLES * 0.975)
    return [sorted(x)[hi] - sorted(x)[lo] for x in samples]


def recompute(seeds=SEEDS):
    texts = {k: read_lines(k) for k in FILES}
    a, b = EVAL
    ref = texts["ted.ref.eng"][a:b]
    outs = [texts["ted.sys1.eng"][a:b], texts["ted.sys2.eng"][a:b]]
    stats = [bleu_stats(ref, o) for o in outs]
    full = [bleu_stats(texts["ted.ref.eng"], texts[f"ted.sys{i}.eng"]) for i in (1, 2)]
    full_bleu = [bleu_from_sums(f.sum(axis=0)) for f in full]
    rec = {}
    for score in ("bleu", "length"):
        for seed in seeds:
            w = {r: widths_for(score, stats, len(ref), r, seed) for r in RATIOS}
            ratio = float(np.mean([w[0.5][i] / w[1.0][i] for i in range(2)]))
            rec[(score, seed)] = {"width_ratio": ratio, "widths": {str(r): w[r] for r in RATIOS}}
    return rec, full_bleu, len(ref)


def mean_ci(values):
    m, sd = float(np.mean(values)), float(np.std(values, ddof=1))
    half = T3 * sd / math.sqrt(len(values))
    return m, sd, [m - half, m + half]


def check(progress, summary, rec, n_eval):
    """Return a list of (name, ok, detail). Pure function of the inputs, so planted corruptions can reuse it."""
    out = []
    keys = [(p.get("score"), p.get("seed")) for p in progress]
    want = [(s, seed) for s in ("bleu", "length") for seed in SEEDS]
    out.append(("progress has 8 records, one per (score, seed), in run order", keys == want, f"{len(keys)} records"))
    out.append(("summary counts", summary.get("n") == n_eval == 1445 and summary.get("seeds") == SEEDS
                and summary.get("num_samples") == NUM_SAMPLES and summary.get("lines") == "1001-2445",
                f"n={summary.get('n')} seeds={summary.get('seeds')} num_samples={summary.get('num_samples')}"))
    worst = 0.0
    ok_all = True
    for p in progress:
        key = (p.get("score"), p.get("seed"))
        if key not in rec:
            ok_all = False
            continue
        r = rec[key]
        d = abs(p["width_ratio"] - r["width_ratio"])
        for k in ("0.5", "1.0"):
            d = max(d, max(abs(x - y) for x, y in zip(p["widths"][k], r["widths"][k])))
        worst = max(worst, d)
        stored = float(np.mean([p["widths"]["0.5"][i] / p["widths"]["1.0"][i] for i in range(2)]))
        if abs(stored - p["width_ratio"]) > TOL:
            ok_all = False
    out.append(("per-seed widths and ratios recomputed from text", ok_all and worst <= TOL, f"max abs diff {worst:.3g}"))
    for score in ("bleu", "length"):
        ratios = [p["width_ratio"] for p in progress if p.get("score") == score]
        indep = [rec[(score, s)]["width_ratio"] for s in SEEDS]
        m, sd, ci = mean_ci(indep)
        s = summary.get(score, {})
        same = (len(ratios) == 4 and all(abs(x - y) <= TOL for x, y in zip(s.get("ratios", []), indep))
                and len(s.get("ratios", [])) == 4
                and abs(s.get("mean", 0) - m) <= TOL and abs(s.get("sd", 0) - sd) <= TOL
                and all(abs(x - y) <= TOL for x, y in zip(s.get("ci95", [0, 0]), ci)))
        out.append((f"{score} summary mean, sd and t(3) interval", same, f"mean {m:.6f} ci [{ci[0]:.6f}, {ci[1]:.6f}]"))
    return out


def corruptions(progress, summary):
    c = []
    p = copy.deepcopy(progress)
    p[0], p[1] = p[1], p[0]
    c.append(("reorder: swap the first two progress records", p, summary))
    s = copy.deepcopy(summary)
    s["bleu"]["ratios"] = list(reversed(s["bleu"]["ratios"]))
    c.append(("reorder: reverse the BLEU ratio list in summary", progress, s))
    p = copy.deepcopy(progress)
    p[2]["width_ratio"] += 0.01
    c.append(("score change: BLEU seed 2 ratio plus 0.01", p, summary))
    s = copy.deepcopy(summary)
    s["bleu"]["mean"] += 1e-6
    c.append(("score change: BLEU mean plus 1e-6", progress, s))
    p = copy.deepcopy(progress)
    del p[3]
    c.append(("membership change: drop BLEU seed 3", p, summary))
    p = copy.deepcopy(progress)
    p[1]["seed"] = 7
    c.append(("membership change: relabel seed 1 as seed 7", p, summary))
    s = copy.deepcopy(summary)
    s["n"] = 1444
    c.append(("membership change: summary n 1444", progress, s))
    p = copy.deepcopy(progress)
    p[0]["score"], p[4]["score"] = "length", "bleu"
    c.append(("label flip: swap score labels of BLEU seed 0 and length seed 0", p, summary))
    s = copy.deepcopy(summary)
    s["bleu"], s["length"] = s["length"], s["bleu"]
    c.append(("label flip: swap bleu and length blocks in summary", progress, s))
    return c


def main(eval_dir, record_path):
    prog_path = os.path.join(eval_dir, "progress.jsonl")
    sum_path = os.path.join(eval_dir, "summary.json")
    with open(prog_path) as f:
        progress = [json.loads(line) for line in f if line.strip()]
    with open(sum_path) as f:
        summary = json.load(f)
    checks = []
    hashes_ok = {k: sha256(os.path.join(EX, k)) == v for k, v in FILES.items()}
    checks.append(("input sha256 match FEASIBILITY.md", all(hashes_ok.values()), json.dumps(hashes_ok)))
    counts = {k: len(read_lines(k)) for k in FILES}
    checks.append(("each text file has 2,445 lines", set(counts.values()) == {TOTAL_LINES}, json.dumps(counts)))
    checks.append(("evaluation lines 1,001 to 2,445 do not overlap dev lines 1 to 1,000",
                   DEV[1] <= EVAL[0] and EVAL[1] == TOTAL_LINES and EVAL[1] - EVAL[0] == 1445, "split by line index"))
    rec, full_bleu, n_eval = recompute()
    checks.append(("full-set BLEU identity against the baseline values 22.4309 and 24.0322",
                   all(abs(x - y) < 5e-5 for x, y in zip(full_bleu, FULL_SET_BLEU)),
                   f"{full_bleu[0]:.6f}, {full_bleu[1]:.6f}"))
    checks += check(progress, summary, rec, n_eval)
    ctests = []
    for name, p, s in corruptions(progress, summary):
        rejected = not all(ok for _, ok, _ in check(p, s, rec, n_eval))
        ctests.append({"name": name, "rejected": rejected})
    m, sd, ci = mean_ci([rec[("bleu", s)]["width_ratio"] for s in SEEDS])
    lm, _, lci = mean_ci([rec[("length", s)]["width_ratio"] for s in SEEDS])
    half = (ci[1] - ci[0]) / 2
    if 1.30 <= ci[0] and ci[1] <= 1.53 and half <= 0.05:
        verdict = "supports hypothesis"
    elif 0.90 <= ci[0] and ci[1] <= 1.10 and half <= 0.05:
        verdict = "supports alternative"
    else:
        verdict = "inconclusive"
    passed = all(ok for _, ok, _ in checks) and all(t["rejected"] for t in ctests)
    record = {
        "validator": "validate/validate_eval.py",
        "label": "separately implemented local validation",
        "inputs": {os.path.relpath(prog_path, PKG): sha256(prog_path), os.path.relpath(sum_path, PKG): sha256(sum_path),
                   **{f"private/upstream/compare-mt/example/{k}": v for k, v in FILES.items()}},
        "passed": passed,
        "checks": [{"name": n, "ok": bool(o), "detail": d} for n, o, d in checks],
        "corruption_tests": ctests,
        "recomputed": {"primary_endpoint": m, "primary_sd": sd, "primary_ci95": ci, "primary_half_width": half,
                       "primary_verdict_by_protocol_rule": verdict,
                       "bleu_ratios": [rec[("bleu", s)]["width_ratio"] for s in SEEDS],
                       "length_ratio_mean": lm, "length_ci95": lci, "full_set_bleu": full_bleu, "n_eval": n_eval},
    }
    fd = os.open(record_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL)
    with os.fdopen(fd, "w") as f:
        json.dump(record, f, indent=1)
    print(json.dumps({"passed": passed, "primary": m, "ci95": ci, "verdict": verdict}))
    return 0 if passed else 1


if __name__ == "__main__":
    args = sys.argv[1:]
    sys.exit(main(args[0] if args else os.path.join(PKG, "results/eval"),
                  args[1] if len(args) > 1 else os.path.join(PKG, "results/eval-validation.json")))
