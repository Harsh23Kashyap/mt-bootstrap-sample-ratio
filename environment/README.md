# Environment

On a fresh macOS or Linux machine with uv installed:

```
cd environment
uv sync --frozen
.venv/bin/python -m pytest -q ../tests
```

`uv.lock` pins every package; `requirements.lock.txt` is the same set as `pip freeze` output for use without uv (`python3.12 -m venv .venv && .venv/bin/pip install -r requirements.lock.txt`). The system outputs are read from a clone of https://github.com/neulab/compare-mt at commit fad7ea764f78833d847fe520339ac9605a959ae4, placed at private/upstream/compare-mt. No credentials or network access are needed after install.
