"""Exact numerical checks for nine.md, using only the Python 3 standard library.

For 13 <= r <= 999, quantities with a possible denominator of two are
stored doubled. Larger orders use uniform rational endpoint bounds.
The mathematical proof supplies the graph-theoretic arguments.
"""

from fractions import Fraction as Q


def require(condition, *context):
    if not condition:
        raise AssertionError(context)


def works(r, tau):
    """Check (5), (8)-(11) for this order and one threshold."""
    v, w = (r - 1) // 10, r - 1
    g = max(r, r + v * v - 2 * v)
    L = r - v - 2 * (tau - 1)
    if not (1 <= tau <= r - v and L > 0 and L * L > g):
        return False

    A = g // (r - v - tau + 1)
    if A >= w:
        return False

    sigmas, twice_xis = [], []
    for d in range(v + 1):
        # First forbidden subset size in (10). All smaller sizes
        # must be considered because its left side is concave in b.
        for b in range(1, r + 1):
            if b * (2 * (tau + d) - b - 1) > 2 * w * d:
                beta = b - 1
                break
        else:
            return False
        sigma = w * d // (w - A)
        sigmas.append(sigma)
        twice_xis.append(beta + sigma - 1)

    S = max(sigmas)
    X2 = max(twice_xis)
    Y2 = max(xi2 - 2 * d for d, xi2 in enumerate(twice_xis))
    E2 = 2 * (r - tau) + Y2
    if 2 * S + E2 > 2 * w or 2 * A + X2 + E2 > 2 * w:
        return False
    for a in range(r - tau + 1):
        b = min(a, g // a) if a else 0
        if min(2 * a + X2, E2) + 2 * b + X2 > 2 * w:
            return False
    return True


def large_orders():
    """Verify the rational inequalities in Section 4."""
    rho, c, p = Q(1, 1000), Q(1, 10), Q(77, 200)
    require(p == Q(".385"), "threshold")
    g = rho + c * c
    L = 1 - c - 2 * p
    require(L == Q(".13") and L**2 > g == Q(".011"), "(5)")
    require(0 < p and p + rho <= 1 - c, "threshold range")

    A = Q(".022")
    require(1 - c - p == Q(".515") and g / (1 - c - p) < A, "(8)")
    denominator = 1 - rho - A
    S = Q(".103")
    require(denominator == Q(".977") and c / denominator <= S, "(9)")

    cap = Q(".31")
    rounded = cap / 2 + rho
    require(rounded == Q(".156") and p > rounded, "(10) ceiling")
    require(cap < 1 and cap * (p + c - rounded) > c, "(10) excluded size")
    base = p - cap / 2 - rho / 2
    require(base == Q(".2295"), "(10) refined denominator")
    X, Y = Q(".21"), Q(".11")
    require((cap + S) / 2 <= X, "X")
    require(base / (base + c) ** 2 + 1 / denominator - 2 > 0, "Y derivative")
    require((c / (base + c) + c / denominator - 2 * c) / 2 < Y, "Y")

    E = 1 - p + Y
    require(E == Q(".725"), "outside label")
    require(S + E == Q(".828") <= 1 - rho, "(11) cell member")
    require(A + X + E == Q(".957") <= 1 - rho, "(11) one support label")
    split = Q(".25")
    require(2 * split + 2 * X == Q(".92") <= 1 - rho, "(11) small a")
    require(g / split == Q(".044"), "(11) small b")
    require(E + g / split + X == Q(".979") <= 1 - rho, "(11) large a")


def main():
    lowered = []
    for r in range(13, 1000):
        tau = (77 * r + 199) // 200
        if works(r, tau):
            continue
        require(works(r, tau - 1), "no passing threshold", r)
        lowered.append(r)
    large_orders()
    print("All 987 orders 13..999 passed. Lowered the threshold by one for")
    print(len(lowered), "orders:", ", ".join(map(str, lowered)))
    print("All rational inequalities for r >= 1000 passed.")


if __name__ == "__main__":
    main()
