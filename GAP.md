# Gap

## Demonstrated
The paper (arXiv 1903.07926v2) presents compare-mt, a tool that compares two or more system outputs against one reference. Its worked example scores the released phrase-based (PBMT) and neural (NMT) Slovak-English TED outputs, 2,445 sentences. Table 1 reports corpus BLEU, RIBES and length ratio with 95 percent intervals and a pairwise win test from 1,000 paired bootstrap samples (Koehn 2004). Figure 2 reports word F-measure bucketed by training-set frequency. The assumption behind the intervals is that resampling test sentences captures the variance due to test-set sampling; the README states this is the only variance it tests.

## Reproducible here
Everything in Table 1 and Figure 2 is a re-scoring of released outputs on a CPU, at the paper's full scale. The system outputs, reference and training-side text ship in the repository's example/ folder. No training and no generation are needed.

## Weakness
At commit fad7ea7 and in the 0.2.10 release, eval_with_paired_bootstrap draws int(n x 0.5) sentences per bootstrap sample by default (sample_ratio=0.5), not n. The standard paired bootstrap resamples a set the same size as the test set. A corpus score computed on half as many sentences has roughly twice the variance, so the printed intervals should be about 1.41 times wider than intervals for the actual 2,445-sentence test set, and the win test is conservative. The paper does not mention the ratio. Two smaller points from the code read: the default seed is None, so every run prints different intervals; and the third win counter also counts left wins (it is not printed in the two-system table).

## Prior work
Koehn (2004), "Statistical Significance Tests for Machine Translation Evaluation" (https://aclanthology.org/W04-3250), defines the paired bootstrap with samples of the test-set size. The paper cites it as the method. Whether later work has measured the effect of compare-mt's 0.5 ratio was not searched (quick depth).

## Outcomes
- Useful: the BLEU interval width at ratio 0.5 divided by the width at ratio 1.0, on the held-out lines, falls in [1.30, 1.53], close to the square-root-of-2 prediction. That would quantify how much wider the tool's default intervals are than the test set warrants.
- Tie: the ratio falls in [0.90, 1.10]: the sample ratio does not change interval width on this data, and the mechanism is wrong.
- Failure or inconclusive: any other value, or a seed-to-seed spread so large that the 95 percent interval of the mean ratio covers both ranges.
