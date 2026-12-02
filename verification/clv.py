"""Closing line value: booked implied prob vs closing devigged fair prob."""
from scanner.devig import implied_prob


def clv_cents(booked_american: float, closing_fair_prob: float) -> float:
    return (closing_fair_prob - implied_prob(booked_american)) * 100.0
