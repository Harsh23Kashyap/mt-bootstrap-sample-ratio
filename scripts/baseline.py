"""Baseline replay: full-set point scores, then default bootstrap on the development slice (lines 1 to 1,000)."""
import os
import sys

TOOLKIT = "../../toolkit"
sys.path.insert(0, TOOLKIT)
from prt import integrity  # noqa: E402

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EX = os.path.join(PKG, "private/upstream/compare-mt/example")
OUT = os.path.join(PKG, "results/baseline")
CMT = os.path.join(PKG, "environment/.venv/bin/compare-mt")
FILES = ["ted.ref.eng", "ted.sys1.eng", "ted.sys2.eng"]
DEV_LINES = 1000


def write_dev_slice():
    paths = []
    for name in FILES:
        with open(os.path.join(EX, name), encoding="utf-8") as f:
            lines = f.readlines()[:DEV_LINES]
        path = os.path.join(OUT, "dev", name)
        with integrity.open_new(path, "x") as g:
            g.writelines(lines)
        paths.append(path)
    return paths


def main():
    env = {"PATH": "/usr/bin:/bin", "HOME": PKG}
    full = [os.path.join(EX, n) for n in FILES]
    cmd_a = [CMT, *full, "--compare_scores", "score_type=bleu", "score_type=ribes", "score_type=length",
             "--sys_names", "PBMT", "NMT", "--output_directory", os.path.join(OUT, "full_html")]
    integrity.run_with_receipt(cmd_a, os.path.join(OUT, "receipt-full-points.json.gz"), env=env, inputs=full)
    dev = write_dev_slice()
    cmd_b = [CMT, *dev, "--compare_scores", "score_type=bleu,bootstrap=1000", "score_type=ribes,bootstrap=1000",
             "score_type=length,bootstrap=1000", "--sys_names", "PBMT", "NMT", "--seed", "0"]
    integrity.run_with_receipt(cmd_b, os.path.join(OUT, "receipt-dev-bootstrap.json.gz"), env=env, inputs=dev)


if __name__ == "__main__":
    main()
