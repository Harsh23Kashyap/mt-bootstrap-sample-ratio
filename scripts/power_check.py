"""Discriminating-power check on the development slice (lines 1 to 1,000) only."""
import json
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, "../../toolkit")
import numpy as np  # noqa: E402
import boot  # noqa: E402
from prt import integrity  # noqa: E402

EX = os.path.join(PKG, "private/upstream/compare-mt/example")
ref = boot.load(os.path.join(EX, "ted.ref.eng"), 0, 1000)
outs = [boot.load(os.path.join(EX, f"ted.sys{i}.eng"), 0, 1000) for i in (1, 2)]
scorer, caches = boot.make_cache("bleu", ref, outs)
ratios = [boot.width_ratio(scorer, caches, len(ref), 1000, seed)[0] for seed in range(5)]
length = [scorers_len for scorers_len in [boot.make_cache("length", ref, [o])[0].score_corpus(ref, o)[0] for o in outs]]
rec = {"slice": "lines 1-1000", "bleu_width_ratio_by_seed": ratios, "mean": float(np.mean(ratios)),
       "sd": float(np.std(ratios, ddof=1)), "length_ratio_pbmt_nmt": length}
with integrity.open_new(os.path.join(PKG, "results/baseline/power-check-dev.json")) as f:
    json.dump(rec, f, indent=1)
print(json.dumps(rec, indent=1))
