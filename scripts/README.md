# scripts

- `baseline.py`: replays the paper's Table 1 point scores and the dev-slice bootstrap with compare-mt 0.2.10.
- `power_check.py`: dev-slice seed SD (lines 1 to 1,000), used to size the design before the seal.
- `run_eval.py`: the sealed evaluation (lines 1,001 to 2,445, seeds 0 to 3, ratios 0.5 and 1.0). Takes an optional output folder; default results/eval. Needs the toolkit on PYTHONPATH for `prt.integrity`.
