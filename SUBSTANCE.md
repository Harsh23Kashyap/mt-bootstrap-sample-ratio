# Substance

## What an expert learns
On the paper's own released outputs (1,445 held-out sentences, 4 seeds), compare-mt's default sample_ratio of 0.5 makes its 95 percent BLEU intervals 1.403 times as wide as full-size resampling (interval [1.2996, 1.5060], consistent with the square root of 2 but inconclusive under the preregistered 0.05 precision floor).

## Strongest objection
The widening follows almost directly from variance scaling with 1/m, so the measurement confirms arithmetic more than it reveals anything new. It also does not show that ratio 0.5 is wrong: half-size resampling is a deliberate, more conservative choice, and the study measures one language pair, two systems and two scores only.

## Auditor verdict
Accept. The auditor traced 15 of 15 claims in claims.json to evidence files that exist, and every display value of every claim appears in the site text. The primary numbers (mean 1.4028, ci95 [1.2996, 1.5060], seed ratios 1.465, 1.406, 1.313, 1.429) match results/eval/summary.json. The finding is modest and stated as inconclusive, which matches the preregistered rule; the strongest objection above is fair and is printed on the site under Methods and limits. Not parked as thin: it has a reproduction (6 of 6 Table 1 scores), a measured extension with a control, an independent validation (9 of 9 checks) and a matched rerun (76 of 76 fields).
