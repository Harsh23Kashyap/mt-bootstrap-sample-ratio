# Baseline fidelity

Written before the baseline ran. The Verdict section is appended after the run.

## Reported
Table 1 of arXiv 1903.07926v2 (page 2), produced by the appendix command (Figure 7) on the released PBMT (sys1) and NMT (sys2) Slovak-English outputs, 2,445 sentences:
- BLEU: PBMT 22.43 [21.76, 23.19]; NMT 24.03 [23.33, 24.65]; s2>s1, p<0.001
- RIBES: PBMT 80.00 [79.39, 80.64]; NMT 80.00 [79.44, 80.92]; no winner, p=0.44
- Length ratio: PBMT 94.79 [94.10, 95.49]; NMT 93.82 [92.90, 94.85]; s1>s2, p<0.001

## Ours
- Label: released-output replay. No retraining, no generation.
- Tool: compare-mt 0.2.10 from PyPI (the paper used a 2019 release; the version is not stated in the paper). Python 3.12.13, numpy 1.26.4, environment/requirements.lock.txt.
- Inputs: example/ted.ref.eng, ted.sys1.eng, ted.sys2.eng from the repository at commit fad7ea7, sha256 recorded in FEASIBILITY.md.
- Part A, full set, point scores only (bootstrap off): corpus BLEU, RIBES and length ratio on all 2,445 sentences. These point scores are not the study endpoint, so seeing them does not expose the endpoint.
- Part B, development slice only: lines 1 to 1,000. Paired bootstrap at the tool defaults (1,000 samples, sample_ratio 0.5), seed 0, to check that the reported ordering appears (NMT above PBMT on BLEU, PBMT above NMT on length). Lines 1,001 to 2,445 are not bootstrapped before the seal.
- The intervals in Table 1 come from an unseeded run, so they are not expected to match to the digit and are not part of the tolerance.

## Tolerance
- Part A: each of the 6 point scores within 0.10 of the Table 1 value counts as reproduced; within 0.005 counts as exact. Any score off by more than 0.10 is a discrepancy, and the cause (version, tokenization, scorer change) must be found before the seal.
- Part B: the BLEU and length orderings must match the paper's direction on the development slice. A significance level is not required on 1,000 sentences.

## Verdict
Filled 2026-12-06 after the run. Receipts: results/baseline/receipt-full-points.json.gz (exit 0, 10.3 s) and results/baseline/receipt-dev-bootstrap.json.gz (exit 1, 5.5 s).

Part A, full set, 6 of 6 point scores exact (each within 0.005 of Table 1 after rounding to two decimals):

| Score | Table 1 PBMT | Ours PBMT | Table 1 NMT | Ours NMT |
|---|---|---|---|---|
| BLEU | 22.43 | 22.4309 | 24.03 | 24.0322 |
| RIBES | 80.00 | 80.0020 | 80.00 | 79.9978 |
| Length ratio (x100) | 94.79 | 94.79 (0.9479) | 93.82 | 93.82 (0.9382) |

Part B, development slice (lines 1 to 1,000), seed 0, 1,000 samples, ratio 0.5:
- BLEU: PBMT 23.10 [21.63, 24.75], NMT 25.06 [23.47, 26.75], s2>s1, p=0.0010. Same direction as the paper.
- RIBES: PBMT 80.28, NMT 80.24, no winner, p=0.449. Same reading as the paper (p=0.44).
- Length: the compare-mt 0.2.10 bootstrap crashed (TypeError in sign_utils.py line 56: with no source file, the uncached path indexes src=None). The paper's Figure 7 command bootstraps length without a source file, so this is a regression in the released tool since the 2019 version the paper used. Unbootstrapped dev-slice length ratios (results/baseline/power-check-dev.json): PBMT 0.9570, NMT 0.9393, the paper's direction. Decision: the study scores length through its own per-sentence length cache (src/boot.py, LengthCached), tested against the full-corpus ratio in tests/test_boot.py.

Verdict: within tolerance. Part A is exact on 6 of 6 scores; Part B shows the BLEU and RIBES readings and, unbootstrapped, the length ordering. One discrepancy recorded: the 0.2.10 length bootstrap crash.
