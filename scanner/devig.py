"""Proportional devig of American odds."""


def implied_prob(american: float) -> float:
    if american > 0:
        return 100.0 / (american + 100.0)
    return (-american) / ((-american) + 100.0)


def devig_two_way(price_a: float, price_b: float):
    """Return (fair_prob_a, fair_prob_b, overround) with the vig removed
    proportionally."""
    pa, pb = implied_prob(price_a), implied_prob(price_b)
    total = pa + pb
    return pa / total, pb / total, total - 1.0


def fair_american(prob: float) -> float:
    if prob >= 0.5:
        return -100.0 * prob / (1.0 - prob)
    return 100.0 * (1.0 - prob) / prob
