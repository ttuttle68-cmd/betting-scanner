"""Edge of a candidate price against the devigged benchmark fair price."""
from .devig import implied_prob


def edge_cents(candidate_american: float, fair_prob: float) -> float:
    """Edge in probability cents: candidate implied prob vs fair prob.
    Positive means the candidate is cheaper than fair (a real edge)."""
    return (fair_prob - implied_prob(candidate_american)) * 100.0
