"""Scoring for EnvRx: per-feature correlation and relative error over the held-out settings."""
import numpy as np


def _ranks(x):
    x = np.asarray(x, dtype=float)
    order = np.argsort(x, kind="mergesort")
    ranks = np.empty(len(x))
    ranks[order] = np.arange(len(x))
    for v in np.unique(x):  # average ranks for ties
        m = x == v
        ranks[m] = ranks[m].mean()
    return ranks


def _spearman(a, b):
    ra, rb = _ranks(a), _ranks(b)
    if ra.std() == 0 or rb.std() == 0:
        return 0.0  # a constant answer carries no pattern
    return float(np.corrcoef(ra, rb)[0, 1])


def evaluate(hidden, submission, context):
    cases = hidden["held_out"]["held_out_settings"]
    pred = submission["predictions"]
    features = list(next(iter(pred.values())).keys())
    corrs, errs = [], []
    for f in features:
        truth = np.array([np.mean(c["truth"][f]) for c in cases])
        guess = np.array([float(pred[c["id"]][f]) for c in cases])
        corrs.append(_spearman(guess, truth))
        spread = truth.std()
        assert spread > 0, "a feature has no spread across the held-out settings"
        errs.append(float(np.mean(np.abs(guess - truth)) / spread))
    return {"feature_correlation": float(np.mean(corrs)), "relative_error": float(np.mean(errs))}
