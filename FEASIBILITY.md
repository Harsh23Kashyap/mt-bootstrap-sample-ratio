# Feasibility

## Tools
- Python 3.12.13 (uv-managed CPython), uv 0.11.31.
- compare-mt 0.2.10 (PyPI wheel), numpy 1.26.4, sacrebleu 2.6.0, nltk 3.10.4, pytest 8.3.4, six 1.17.0. Full pin list: environment/requirements.lock.txt and environment/uv.lock.
- six is not declared by compare-mt 0.2.10 but its rouge module imports it; the import failed until six was added.

## Install commands used
```
cd environment
uv lock
uv sync
uv pip freeze > requirements.lock.txt
```

## Inputs (repository example/ at commit fad7ea764f78833d847fe520339ac9605a959ae4, https://github.com/neulab/compare-mt)
| File | Lines | sha256 |
|---|---|---|
| ted.ref.eng | 2,445 | 34531e41124cfdf7bada0c23c4f64a60fc89648b555b3946aa35950f87a75a6f |
| ted.sys1.eng (PBMT) | 2,445 | df2655692c322caefde1d18d22c67c8da91100f245cb9ae1def0b1ae6d9a7b1b |
| ted.sys2.eng (NMT) | 2,445 | 7ce1e028c3bb56197882015d7bd01b7816ca184ebba94a913ac34f44d1c6bf7f |

The installed sign_utils.py and scorers.py are identical to the files at that commit (diff run 2026-12-06); cache_utils.py, reporters.py, version_info.py and two rouge files differ.

## Preflight
- compare-mt CLI on the full set, bootstrap off: exit 0 in 10.3 s.
- Bootstrap of BLEU and RIBES on 1,000 lines: works; bootstrap of length: crashes in 0.2.10 (see BASELINE_FIDELITY.md).
- tests/test_boot.py: 6 of 6 pass.
- Measured cost: 5 seeds x 2 ratios x 1,000 samples of BLEU on 1,000 lines took 30 s of CPU. The sealed run (1,445 lines, BLEU and length) is estimated, not measured, at under 2 minutes.
