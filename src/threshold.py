from decimal import Decimal, ROUND_CEILING

import numpy as np


def calculate_threshold(scores, alpha=0.10):
    """Conformal-style threshold: the k-th smallest score,
    k = ceil((n + 1) * (1 - alpha)). Returns +inf if k > n."""
    scores = np.asarray(scores, dtype=np.float64)
    if scores.ndim != 1 or len(scores) == 0:
        raise ValueError("Provide a non-empty one-dimensional score array.")
    if not np.isfinite(scores).all():
        raise ValueError("Scores contain NaN or infinity.")
    if not 0 < alpha < 1:
        raise ValueError("Alpha must be between 0 and 1.")

    rank = Decimal(len(scores) + 1) * (Decimal(1) - Decimal(str(alpha)))
    k = int(rank.to_integral_value(rounding=ROUND_CEILING))
    if k > len(scores):
        return float("inf")
    return float(np.sort(scores)[k - 1])
