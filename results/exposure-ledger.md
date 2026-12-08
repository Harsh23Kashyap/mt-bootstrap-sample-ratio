# Exposure ledger

What was seen before the seal, and on which data.

| Date | What ran | Data | Seen | Touches the endpoint? |
|---|---|---|---|---|
| 2026-12-06 | compare-mt CLI, bootstrap off | full set, 2,445 lines | point BLEU, RIBES, length; word F-measure by reference frequency | No: point scores are not the endpoint; no interval on lines 1,001 to 2,445 was computed |
| 2026-12-06 | compare-mt CLI, bootstrap 1,000, ratio 0.5, seed 0 | dev slice, lines 1 to 1,000 | BLEU and RIBES intervals and win test; length crashed | Dev only |
| 2026-12-06 | scripts/power_check.py, seeds 0 to 4, ratios 0.5 and 1.0 | dev slice, lines 1 to 1,000 | BLEU width ratio per seed 1.364, 1.389, 1.428, 1.398, 1.390 (mean 1.394, SD 0.023) | Dev only; the endpoint quantity on dev data, so the held-out result is not blind to the direction |

Note: power_check.py ran outside the heavy lock (30 s of CPU, below the few-minutes threshold) after the queued heavy attempt waited behind other jobs and was cancelled before it started.
