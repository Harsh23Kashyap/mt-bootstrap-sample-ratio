# Protocol: does compare-mt's default bootstrap sample ratio widen its intervals?

## Status at registration
UNRUN; locally frozen. Sealed 2026-12-06 with `python3 -m prt seal` (results/freeze.json) before any interval was computed on the evaluation lines.

## Question
compare-mt 0.2.10 resamples int(0.5 x n) sentences per paired bootstrap sample by default. Koehn (2004) resamples n. On the paper's released PBMT and NMT outputs, how much wider are the 95 percent intervals at the default ratio than at ratio 1.0?

## Hypothesis
A corpus score computed from m resampled sentences has variance close to proportional to 1/m, so halving m should widen the 2.5 to 97.5 percentile interval by about the square root of 2 (1.414). Prediction: the mean BLEU width ratio (ratio 0.5 over ratio 1.0) on the evaluation lines is in [1.30, 1.53]. Alternative: it is in [0.90, 1.10], meaning the ratio does not drive width here.

## Data
Released system outputs from the compare-mt repository example/ folder at commit fad7ea7: ted.ref.eng, ted.sys1.eng (PBMT), ted.sys2.eng (NMT), sha256 in FEASIBILITY.md. Released-output replay; no generation.

## Evaluation cohort
Rule fixed now: lines 1,001 to 2,445 of each file (1,445 sentences), the lines not used before the seal. The development slice, lines 1 to 1,000, was used for the baseline and the power check only (results/exposure-ledger.md). Replications: seeds 0, 1, 2, 3, each 1,000 bootstrap samples per ratio. Four seeds is the smallest count that clears the precision floor: with the dev-slice seed SD of 0.023, the 95 percent half-width is 3.182 x 0.023 / 2 = 0.037 at 4 seeds and 4.303 x 0.023 / 1.732 = 0.057 at 3 seeds, against a floor of 0.05.

## Methods
scripts/run_eval.py, using src/boot.py. For each score (BLEU, length ratio) and seed, draw bootstrap index sets with numpy RandomState(seed), once at ratio 0.5 and once at ratio 1.0, score both systems from cached per-sentence statistics (compare-mt BleuScorer cache for BLEU; per-sentence lengths for length), take the 2.5 and 97.5 percent order statistics exactly as compare-mt does, and record width(0.5) / width(1.0) averaged over the two systems. Ties are counted only on exact equality (compare-mt's third counter also counts left wins).

## Control
The control is the same bootstrap at ratio 1.0 with the same seed, the same sentences and the same scorer cache; only the sample size differs. This is the strongest equally informed comparison: the standard Koehn (2004) setting on identical inputs.

## Primary endpoint
Mean over seeds 0 to 3 of the BLEU interval width ratio on lines 1,001 to 2,445. Target: in [1.30, 1.53].

## Analysis plan
- Independent unit: the seed (each seed's ratio is one replicate); sentences are resampled inside each replicate. No clustering by talk is modelled; this is noted as a limit.
- Interval: mean plus or minus t(3) = 3.182 times SD over square root of 4.
- Minimum detectable effect: the two outcome ranges are 0.20 apart; with a half-width of about 0.04 the design resolves a difference of 0.08 from either range. Sample size justified under Evaluation cohort.
- Discordant-pair floor: not applicable (no paired binary outcomes).
- Equivalence margin for a tie: [0.90, 1.10].
- Supports the hypothesis: the 95 percent interval lies inside [1.30, 1.53]. Supports the alternative: inside [0.90, 1.10]. Anything else, including an interval wider than 0.05 half-width, is inconclusive.
- Seeds: 0, 1, 2, 3, fixed.

## Secondary measures
- Mechanism check: the same width ratio for the length ratio score, expected in [1.30, 1.53] for the same 1/m reason.
- Per-system interval widths at each ratio (progress.jsonl).

## Costs
CPU only. The dev-slice power check (5 seeds, BLEU only, 1,000 lines) took 30 s. The sealed run is estimated, not measured, at under 2 minutes. No GPU, no network, no paid service.

## Rerun tolerance
A clean rerun with the same seeds and lockfile must reproduce every per-seed ratio to 1e-9 (the computation is deterministic given RandomState(seed)). A rerun on new seeds 10 to 13 should give a mean within 0.05 of the first run.

## Failure handling
The runner refuses to start if the seal check fails and refuses to write into an existing output directory. A crash keeps its log and partial progress.jsonl; a fix goes into AMENDMENT-1.md with a new output directory. No result is deleted or overwritten.

## Validation scope
The validation stage reimplements the width ratio from the paper's metric definition and the raw progress.jsonl, without importing src/boot.py or scripts/run_eval.py, and checks the primary endpoint. It covers BLEU and length on this one language pair and two systems only; it says nothing about other metrics, test sets or the significance decisions.

## Unrun
- The sealed evaluation: `cd <workspace>/toolkit && python3 -m prt heavy -- ./environment/.venv/bin/python ./scripts/run_eval.py`
- Figure 2 reproduction with the training-frequency file: the baseline used reference frequencies; `compare-mt example/ted.ref.eng example/ted.sys1.eng example/ted.sys2.eng --compare_word_accuracies bucket_type=freq,freq_corpus_file=example/ted.train.eng --sys_names PBMT NMT` (from the compare-mt directory, in the environment venv) was not run.
- Novelty search for prior measurements of compare-mt's sample ratio (quick depth).
