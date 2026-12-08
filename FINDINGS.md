# Findings: does compare-mt's default bootstrap sample ratio widen its intervals?

Label: actual local execution on a released-output replay, checked by a separately implemented local validation and a clean rerun. Paper: compare-mt, arXiv 1903.07926v2. Tool: compare-mt 0.2.10.

## Primary result

compare-mt 0.2.10 resamples half the sentences (sample_ratio 0.5) in each paired bootstrap sample by default. On lines 1,001 to 2,445 of the released PBMT and NMT Slovak-English outputs (1,445 sentences), the 95 percent BLEU interval at ratio 0.5 was 1.403 times as wide as at ratio 1.0. That is the mean over 4 of 4 seeds, with 1,000 samples per ratio per seed. The 95 percent interval on that mean is [1.2996, 1.5060] (t with 3 degrees of freedom).

The four seed ratios were 1.465, 1.406, 1.313 and 1.429. The square root of 2 (1.414), the value the 1/m variance argument predicts, lies inside the interval.

By the rule fixed before the run, this is inconclusive. The point estimate is inside the target range [1.30, 1.53], but the lower bound (1.2996) falls 0.0004 below 1.30. The half-width, 0.103, is about twice the 0.05 precision floor. The alternative range [0.90, 1.10] lies well outside the interval.

## Control beside it

The control is the same bootstrap at ratio 1.0 (Koehn 2004) with the same seed, sentences and scorer cache. Averaged over 8 intervals (4 seeds x 2 systems), BLEU intervals were 1.92 BLEU points wide at ratio 1.0 (range 1.76 to 2.16) and 2.68 points wide at ratio 0.5 (range 2.59 to 2.85).

## Secondary measure

For the length ratio score, the width ratio averaged 1.416 over 4 of 4 seeds, interval [1.358, 1.474], half-width 0.058. The mean interval width was 0.0187 at ratio 1.0 and 0.0265 at ratio 0.5. The mechanism check points the same way as BLEU, but its half-width also misses the 0.05 floor.

## Baseline

Before the study, compare-mt 0.2.10 reproduced 6 of 6 full-set point scores in the paper's Table 1 to within 0.005: BLEU 22.43 and 24.03, RIBES 80.00 and 80.00, length ratio 0.9479 and 0.9382.

## What failed

- The design was underpowered. Seed-to-seed SD on the evaluation lines was 0.065, while the 4-seed design assumed 0.023, the SD measured over 5 seeds on lines 1 to 1,000.
- compare-mt 0.2.10 crashes when it bootstraps the length ratio with no source file (TypeError, sign_utils.py line 56), although the paper's appendix command does exactly that. The study scored length from its own per-sentence length cache instead.

## Checks

- Separately implemented validation: 9 of 9 checks passed, with a maximum absolute difference of 0 across the 8 per-seed records. It also rejected 9 of 9 planted corruptions.
- Clean rerun: 76 of 76 fields matched within 1e-9.

## Limits

- One language pair, two systems, one test set of 2,445 sentences, and two scores (BLEU and length ratio). Nothing here covers RIBES, other metrics or the significance decisions.
- The independent unit is the seed. Sentences come from TED talks, and clustering by talk is not modelled.
- The development slice (lines 1 to 1,000) already showed the direction before the seal: a mean of 1.394 over 5 seeds.
- A wider interval at ratio 0.5 does not say which ratio is correct for a given use. It only measures how much the default changes the reported width.

## Unrun

- More seeds (new seeds 10 to 13, or a larger count) to narrow the interval. This needs an AMENDMENT-1.md and a new output directory, because scripts/run_eval.py takes no seed argument.
- Figure 2 word F-measure by frequency with the training file: `compare-mt example/ted.ref.eng example/ted.sys1.eng example/ted.sys2.eng --compare_word_accuracies bucket_type=freq,freq_corpus_file=example/ted.train.eng --sys_names PBMT NMT`, from the compare-mt directory in the environment venv.
- A novelty search for earlier measurements of compare-mt's sample ratio.
