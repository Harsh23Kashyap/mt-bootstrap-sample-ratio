import os
import sys

import numpy as np
import pytest

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, os.path.join(PKG, "scripts"))
import boot  # noqa: E402

REF = [["a", "b", "c", "d"], ["e", "f"], ["g", "h", "i"], ["j"]] * 25
OUT1 = [["a", "b", "c"], ["e", "f"], ["g", "x", "i"], ["j"]] * 25
OUT2 = [["a", "b"], ["e"], ["g", "h", "i"], ["k"]] * 25


def test_length_cache_matches_full_ratio():
    scorer, caches = boot.make_cache("length", REF, [OUT1])
    full = scorer.score_cached_corpus(np.arange(len(REF)), caches[0])[0]
    assert full == pytest.approx(sum(map(len, OUT1)) / sum(map(len, REF)))


def test_bootstrap_sample_size_and_seed():
    scorer, caches = boot.make_cache("length", REF, [OUT1, OUT2])
    a, wa = boot.bootstrap(scorer, caches, len(REF), 0.5, 50, seed=3)
    b, wb = boot.bootstrap(scorer, caches, len(REF), 0.5, 50, seed=3)
    assert a == b and wa == wb and sum(wa) == 50


def test_ties_counted_only_when_equal():
    scorer, caches = boot.make_cache("length", REF, [OUT1, OUT1])
    _, wins = boot.bootstrap(scorer, caches, len(REF), 1.0, 20, seed=0)
    assert wins == [0, 0, 20]


def test_half_ratio_gives_wider_interval():
    scorer, caches = boot.make_cache("length", REF, [OUT1, OUT2])
    r, _ = boot.width_ratio(scorer, caches, len(REF), 400, seed=1)
    assert r > 1.0


def test_runner_refuses_existing_output(tmp_path, monkeypatch):
    import run_eval
    monkeypatch.setattr(run_eval.integrity, "check_seal", lambda pkg: [])
    out = tmp_path / "eval"
    out.mkdir()
    with pytest.raises(FileExistsError):
        run_eval.main(str(out))


def test_runner_refuses_broken_seal(tmp_path, monkeypatch):
    import run_eval
    monkeypatch.setattr(run_eval.integrity, "check_seal", lambda pkg: ["changed: PROTOCOL.md"])
    with pytest.raises(SystemExit):
        run_eval.main(str(tmp_path / "eval"))
