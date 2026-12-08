# Claims

Every sentence and number intended for the site or the email, with its evidence label and source. Machine-readable copy: claims.json.

## C1 (released-output replay)

compare-mt 0.2.10 resamples half the sentences (sample_ratio 0.5) in each paired bootstrap sample by default.

Evidence: PROTOCOL.md#Question, private/upstream/compare-mt

## C2 (actual local execution)

On lines 1,001 to 2,445 of the released PBMT and NMT Slovak-English outputs (1,445 sentences), the 95 percent BLEU interval at ratio 0.5 was 1.403 times as wide as at ratio 1.0, the mean over 4 of 4 seeds with 1,000 samples per ratio per seed.

Evidence: results/eval/summary.json#/bleu/mean, results/eval/summary.json#/n, results/eval-validation.json#/recomputed

## C3 (actual local execution)

The 95 percent interval on that mean is [1.2996, 1.5060].

Evidence: results/eval/summary.json#/bleu/ci95

## C4 (actual local execution)

The four seed ratios were 1.465, 1.406, 1.313 and 1.429.

Evidence: results/eval/summary.json#/bleu/ratios

## C5 (locally frozen)

By the rule fixed before the run, this is inconclusive: the lower bound (1.2996) falls 0.0004 below 1.30 and the half-width, 0.103, is about twice the 0.05 precision floor.

Evidence: PROTOCOL.md#Analysis plan, results/extension-run.json#/primary_endpoint/verdict

## C6 (actual local execution)

The square root of 2 (1.414), the value the 1/m variance argument predicts, lies inside the interval.

Evidence: PROTOCOL.md#Hypothesis, results/eval/summary.json#/bleu/ci95

## C7 (actual local execution)

Averaged over 8 intervals (4 seeds x 2 systems), BLEU intervals were 1.92 BLEU points wide at ratio 1.0 (range 1.76 to 2.16) and 2.68 points wide at ratio 0.5 (range 2.59 to 2.85).

Evidence: results/eval/progress.jsonl

## C8 (actual local execution)

For the length ratio score, the width ratio averaged 1.416 over 4 of 4 seeds, interval [1.358, 1.474], half-width 0.058; mean width 0.0187 at ratio 1.0 and 0.0265 at ratio 0.5.

Evidence: results/eval/summary.json#/length, results/eval/progress.jsonl

## C9 (released-output replay)

compare-mt 0.2.10 reproduced 6 of 6 full-set point scores in Table 1 to within 0.005: BLEU 22.43 and 24.03, RIBES 80.00 and 80.00, length ratio 0.9479 and 0.9382.

Evidence: BASELINE_FIDELITY.md#Verdict, results/baseline

## C10 (actual local execution)

Seed-to-seed SD on the evaluation lines was 0.065, while the 4-seed design assumed 0.023, measured over 5 seeds on lines 1 to 1,000.

Evidence: results/eval/summary.json#/bleu/sd, results/exposure-ledger.md

## C11 (actual local execution)

compare-mt 0.2.10 crashes when it bootstraps the length ratio with no source file (TypeError, sign_utils.py line 56), although the paper's appendix command does exactly that.

Evidence: BASELINE_FIDELITY.md#Verdict, results/baseline/receipt-dev-bootstrap.json.gz

## C12 (separately implemented local validation)

A separately implemented validation passed 9 of 9 checks with a maximum absolute difference of 0 across the 8 per-seed records and rejected 9 of 9 planted corruptions.

Evidence: results/eval-validation.json#/passed, results/eval-validation.json#/corruption_tests

## C13 (clean rerun)

A clean rerun matched 76 of 76 fields within 1e-9.

Evidence: results/rerun.json

## C14 (unrun)

More seeds, the Figure 2 training-frequency run and a novelty search were not run.

Evidence: PROTOCOL.md#Unrun

## C15 (actual local execution)

Per seed, the BLEU interval widths in BLEU points (PBMT, NMT) at ratio 1.0 and then at ratio 0.5 were: seed 0, 1.95 and 1.76, then 2.85 and 2.59; seed 1, 1.90 and 1.89, then 2.68 and 2.64; seed 2, 2.16 and 1.96, then 2.71 and 2.68; seed 3, 1.90 and 1.80, then 2.68 and 2.60.

Evidence: results/eval/progress.jsonl, results/eval-validation.json#/passed
