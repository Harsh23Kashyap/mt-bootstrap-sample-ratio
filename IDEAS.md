# Ideas

## Candidates
1. Sample-ratio effect on interval width: rerun the paired bootstrap at sample_ratio 0.5 (tool default) and 1.0 (Koehn 2004) with matched seeds; measure the BLEU interval width ratio. Mechanism: the variance of a corpus score scales about as 1/m for m resampled sentences.
2. Seed stability of Table 1: run the default bootstrap across 20 seeds and report the spread of each interval endpoint and of the RIBES p-value (0.44 in the paper), to show how far an unseeded run can move.
3. Sample-ratio effect on the win test: count how often the RIBES and length decisions change between ratio 0.5 and 1.0 across seeds.
4. Figure 2 bucket robustness: bootstrap the frequency-bucket F-measures to see whether the PBMT lead in the low-frequency buckets (1 to 4 occurrences) survives resampling; the paper shows those bars with no intervals.

## Novelty check
Not searched (quick depth). The closest paper met in the reading is Koehn (2004), https://aclanthology.org/W04-3250, which the compare-mt paper cites as the source of the paired bootstrap and which resamples at the full test-set size. No claim of novelty is made.

## Chosen hypothesis
Candidate 1. If compare-mt's default sample_ratio of 0.5 inflates its intervals through the 1/m variance of a corpus score, then on held-out lines 1,001 to 2,445 (1,445 sentences) the mean BLEU interval width ratio (ratio 0.5 over ratio 1.0, matched seeds, both systems averaged) will be in [1.30, 1.53]. If the ratio is in [0.90, 1.10], the sample ratio does not drive width on this data. The two ranges do not overlap, so the outcomes can be told apart. Mechanism check: the same width ratio for the length ratio score (a ratio of two sums, also 1/m), which should land in the same range.
