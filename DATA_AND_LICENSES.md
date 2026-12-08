# Data and licenses

## Data

- System outputs: example/ted.ref.eng, example/ted.sys1.eng (PBMT) and example/ted.sys2.eng (NMT) from https://github.com/neulab/compare-mt at commit fad7ea764f78833d847fe520339ac9605a959ae4, 2,445 lines each. The repository is BSD 3-Clause. sha256 values are in FEASIBILITY.md. These files are read from a local clone at private/upstream/compare-mt and are not copied into this release.
- Derived data: results/ holds per-seed interval widths, summaries and receipts computed from those outputs. website/public/data.json is a projection of results/eval/summary.json and claims.json.
- Paper: arXiv 1903.07926v2, cited and not redistributed.

## Licenses

- Code written for this study: MIT (LICENSE).
- compare-mt 0.2.10 (PyPI) and the compare-mt repository: BSD 3-Clause, copyright 2019 Graham Neubig.
- Python dependencies pinned in environment/uv.lock keep their own licenses; they are installed, not redistributed.
- Vite (MIT) and TypeScript (Apache 2.0) are build tools installed through npm.
- Unslop (CC BY 4.0) guided the visual review only; nothing from it is copied.

See THIRD_PARTY_NOTICES.md for attributions.
