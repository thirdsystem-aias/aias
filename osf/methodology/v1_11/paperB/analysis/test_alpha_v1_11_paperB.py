"""Tests run before any label is read (PRE_REGISTRATION section 2)."""
import math, random
from alpha_v1_11_paperB import alpha, n_pairable

# Krippendorff (2011) worked example: 4 observers x 12 units, missing marked None.
A = [1, 2, 3, 3, 2, 1, 4, 1, 2, None, None, None]
B = [1, 2, 3, 3, 2, 2, 4, 1, 2, 5, None, 3]
C = [None, 3, 3, 3, 2, 3, 4, 2, 2, 5, 1, None]
D = [1, 2, 3, 3, 2, 4, 4, 1, 2, 5, 1, None]
UNITS = {i: [r[i] for r in (A, B, C, D) if r[i] is not None] for i in range(12)}


def test_published_example():
    assert n_pairable(UNITS) == 11
    assert round(alpha(UNITS, "nominal"), 3) == 0.743
    assert round(alpha(UNITS, "ordinal"), 3) == 0.815
    assert round(alpha(UNITS, "interval"), 3) == 0.849


def test_perfect_agreement():
    u = {i: [v, v] for i, v in enumerate([-2, -1, 0, 1, 2] * 20)}
    for m in ("nominal", "ordinal", "interval"):
        assert alpha(u, m) == 1.0


def test_random_is_near_zero():
    rng = random.Random(1)
    u = {i: [rng.choice([-2, -1, 0, 1, 2]) for _ in range(2)] for i in range(4000)}
    assert abs(alpha(u, "ordinal")) < 0.05


def test_noisy_latent_in_range():
    rng = random.Random(2)
    u = {}
    for i in range(1000):
        t = rng.choice([-2, -1, 0, 1, 2])
        u[i] = [max(-2, min(2, t + rng.choice([-1, 0, 0, 0, 1]))) for _ in range(2)]
    a = alpha(u, "ordinal")
    assert 0.6 < a < 0.95


def test_singletons_dropped():
    u = dict(UNITS); u["x"] = [5]
    assert math.isclose(alpha(u, "interval"), alpha(UNITS, "interval"))


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f(); print("ok", n)
