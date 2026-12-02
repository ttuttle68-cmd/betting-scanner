import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from scanner.devig import devig_two_way, implied_prob  # noqa: E402


def test_pickem():
    fa, fb, over = devig_two_way(-110, -110)
    assert abs(fa - 0.5) < 1e-9 and abs(fb - 0.5) < 1e-9
    assert over > 0.04  # standard -110/-110 overround ~4.76%


def test_implied():
    assert abs(implied_prob(100) - 0.5) < 1e-9
    assert abs(implied_prob(-200) - 2 / 3) < 1e-9
