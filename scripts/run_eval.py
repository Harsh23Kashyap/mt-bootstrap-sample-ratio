"""Sealed evaluation runner: held-out lines 1,001 to 2,445, seeds 0 to 3, sample ratios 0.5 and 1.0."""
import json
import os
import sys
import time

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, "../../toolkit")
import numpy as np  # noqa: E402
import boot  # noqa: E402
from prt import integrity  # noqa: E402

EX = os.path.join(PKG, "private/upstream/compare-mt/example")
START, STOP = 1000, 2445
SEEDS = range(4)
NUM_SAMPLES = 1000
SCORES = ("bleu", "length")


def main(out_dir):
    problems = integrity.check_seal(PKG)
    if problems:
        sys.exit(f"seal check failed: {problems}")
    os.makedirs(out_dir, exist_ok=False)
    progress = os.path.join(out_dir, "progress.jsonl")
    ref = boot.load(os.path.join(EX, "ted.ref.eng"), START, STOP)
    outs = [boot.load(os.path.join(EX, f"ted.sys{i}.eng"), START, STOP) for i in (1, 2)]
    assert len(ref) == STOP - START == 1445
    summary = {"lines": f"{START + 1}-{STOP}", "n": len(ref), "seeds": list(SEEDS), "num_samples": NUM_SAMPLES}
    for score_type in SCORES:
        scorer, caches = boot.make_cache(score_type, ref, outs)
        ratios = []
        for seed in SEEDS:
            r, widths = boot.width_ratio(scorer, caches, len(ref), NUM_SAMPLES, seed)
            ratios.append(r)
            integrity.append_progress(progress, {"score": score_type, "seed": seed, "width_ratio": r,
                                                 "widths": {str(k): v for k, v in widths.items()}, "t": time.time()})
        mean, sd = float(np.mean(ratios)), float(np.std(ratios, ddof=1))
        half = 3.182 * sd / np.sqrt(len(ratios))
        summary[score_type] = {"ratios": ratios, "mean": mean, "sd": sd, "ci95": [mean - half, mean + half]}
    with integrity.open_new(os.path.join(out_dir, "summary.json")) as f:
        json.dump(summary, f, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(PKG, "results/eval"))
