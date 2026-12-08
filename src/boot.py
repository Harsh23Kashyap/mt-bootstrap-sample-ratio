"""Paired bootstrap with a sample-ratio argument, scoring from compare-mt's cached sentence statistics."""
import numpy as np
from compare_mt import scorers


def load(path, start, stop):
    with open(path, encoding="utf-8") as f:
        return [line.strip().split() for line in f.readlines()[start:stop]]


class LengthCached:
    """compare-mt's LengthScorer has no sentence cache (and 0.2.10 crashes bootstrapping it without a source), so score from per-sentence lengths."""

    def cache_stats(self, ref, out):
        return np.array([len(r) for r in ref]), np.array([len(o) for o in out])

    def score_cached_corpus(self, ids, cache):
        ref_len, out_len = cache
        return float(out_len[ids].sum() / ref_len[ids].sum()), None


def make_cache(score_type, ref, outs):
    scorer = LengthCached() if score_type == "length" else scorers.create_scorer_from_profile(score_type)
    return scorer, [scorer.cache_stats(ref, out) for out in outs]


def bootstrap(scorer, caches, n, sample_ratio, num_samples, seed):
    """Return per-system sorted sample scores and (left wins, right wins, exact ties) for systems 0 vs 1."""
    rng = np.random.RandomState(seed)
    size = int(n * sample_ratio)
    scores = [[] for _ in caches]
    wins = [0, 0, 0]
    for _ in range(num_samples):
        ids = rng.choice(n, size=size, replace=True)
        s = [scorer.score_cached_corpus(ids, c)[0] for c in caches]
        wins[0 if s[0] > s[1] else 1 if s[0] < s[1] else 2] += 1
        for i, v in enumerate(s):
            scores[i].append(v)
    return [sorted(x) for x in scores], wins


def interval(sorted_scores, num_samples):
    return sorted_scores[int(num_samples * 0.025)], sorted_scores[int(num_samples * 0.975)]


def width_ratio(scorer, caches, n, num_samples, seed):
    """Mean over the two systems of interval width at ratio 0.5 divided by width at ratio 1.0, same seed."""
    widths = {}
    for r in (0.5, 1.0):
        s, _ = bootstrap(scorer, caches, n, r, num_samples, seed)
        widths[r] = [interval(x, num_samples)[1] - interval(x, num_samples)[0] for x in s]
    return float(np.mean([widths[0.5][i] / widths[1.0][i] for i in range(len(caches))])), widths
