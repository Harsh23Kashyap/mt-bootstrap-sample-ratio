# compare-mt bootstrap sample ratio and interval width

This is a small study of compare-mt (arXiv 1903.07926v2), a tool for comparing machine translation systems. It reproduces the paper's Table 1 point scores from the released system outputs, then measures one thing the paper does not report: how much compare-mt's default bootstrap sample ratio changes the width of its 95 percent intervals.

## Question

compare-mt 0.2.10 resamples half the sentences (sample_ratio 0.5) in each paired bootstrap sample by default. The standard Koehn (2004) bootstrap resamples all of them. On the paper's released PBMT and NMT Slovak-English outputs, how much wider are the intervals at the default ratio?

## Finding

On lines 1,001 to 2,445 (1,445 sentences), the 95 percent BLEU interval at ratio 0.5 was 1.403 times as wide as at ratio 1.0, averaged over 4 of 4 seeds with 1,000 samples per ratio per seed. The 95 percent interval on that mean is [1.2996, 1.5060]. By the rule sealed before the run this is inconclusive: the lower bound is 0.0004 below the 1.30 target bound and the half-width (0.103) is about twice the 0.05 precision floor. Seed-to-seed SD was 0.065, not the 0.023 the design assumed, so 4 seeds were too few.

Control, on the same seeds, sentences and scorer cache at ratio 1.0: over 8 intervals (4 seeds x 2 systems), BLEU intervals were 1.92 BLEU points wide at ratio 1.0 against 2.68 at ratio 0.5. For the length ratio score the width ratio was 1.416, interval [1.358, 1.474].

## What was reproduced, extended and built

- Reproduced (released-output replay): 6 of 6 full-set point scores in Table 1 to within 0.005 (BLEU 22.43 and 24.03, RIBES 80.00 and 80.00, length ratio 0.9479 and 0.9382).
- Extended and measured (actual local execution): the width ratio above, checked by a separately implemented validation (9 of 9 checks, 9 of 9 planted corruptions rejected) and a clean rerun (76 of 76 fields within 1e-9).
- Found: compare-mt 0.2.10 raises a TypeError (sign_utils.py line 56) when it bootstraps the length ratio with no source file; the study scores length from its own per-sentence cache.
- Application: the website lets you pick a seed (0 to 3), see the PBMT and NMT interval brackets at ratio 1.0 and 0.5, compare with the 4-seed mean and export the view as JSON. `website/tools/check_export.py` recomputes the ratio in an export and checks it.

## Install and run

The system outputs come from the compare-mt repository (https://github.com/neulab/compare-mt, commit fad7ea764f78833d847fe520339ac9605a959ae4); clone it to `private/upstream/compare-mt` first.

```
cd environment && uv sync --frozen && cd ..
environment/.venv/bin/python -m pytest -q tests
environment/.venv/bin/python validate/validate_eval.py results/eval "$(mktemp -d)/validation.json"
environment/.venv/bin/python scripts/run_eval.py "$(mktemp -d)/eval"
```

The last line is the rerun: it writes to a new folder and leaves `results/` alone. It needs `PYTHONPATH` set to the toolkit folder for the `prt.integrity` import.

Site:

```
cd website && npm ci && npm run build && npm run check
npm run preview
```

Set `SITE_BASE` to the path the host serves the site under before building (default `./`).

## Evidence labels

released-output replay (baseline), locally frozen (protocol), actual local execution (evaluation), separately implemented local validation, clean rerun, locally QA checked (site, 39 of 39 checks), awaiting deployment.

## Limits

One language pair, two systems, one test set of 2,445 sentences, two scores (BLEU and length ratio). The seed is the independent unit; clustering by TED talk is not modelled. The development slice (lines 1 to 1,000) showed the direction before the seal. A wider interval at ratio 0.5 does not say which ratio is right for a given use.

## Licenses and credits

Our code is MIT (LICENSE). compare-mt is BSD 3-Clause, copyright 2019 Graham Neubig; see THIRD_PARTY_NOTICES.md and DATA_AND_LICENSES.md.

This is an independent study written with AI assistance. It is not affiliated with or endorsed by the paper's authors or their institutions.

## Running the scripts from this repository

The scripts import one helper module, prt.integrity (file hashes and run receipts), which is included in vendor/prt/. Run them from the repository root with PYTHONPATH=vendor, for example `PYTHONPATH=vendor python3 -B scripts/<script>.py`. Where a command above sets PYTHONPATH=../../toolkit, use PYTHONPATH=vendor instead.
