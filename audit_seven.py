"""Exact arithmetic for the seven-cell projection for every r >= 13.

Only Python 3's standard library is needed. The graph argument assumes
t <= r doubles, v_i <= v = floor((r-1)/8) for every cell, and threshold
tau. Counts here are in ordinary vertices and edges, without scaling by r.
In a row of deficit d, s counts outside vertices with only this label
and m counts outside vertices with this and at least one other label.
The check allows all binom(s,2) possible nonedges among the first group.

Write h = s+m-d. The joint row inequality implies
    F_d(h,m) = (r-A-1/2)(h+d) - (h+d)^2/2
               - m(r-A-tau-d) - (r-1)d <= 0.
For fixed h,m the derivative in d is 1/2-A-(h+d-m), which stays
nonpositive as d increases from the actual deficit to v. Thus F_v <= 0.
The subset bound gives s+m <= M. On the line h = H+q*m, F_v >= 0
at m=0,M and hence on the interval by concavity. F_v is increasing in
h throughout the relevant range, so h <= H+q*m and s <= floor(H+v).

Two nonadjacent outside points with the same sole label have at least
C total contacts into the two other support cells. If the numbers left
in those cells after avoiding the points are x,y, then x,y >= L and
xy <= g. Hence x+y <= L + floor(g/L), by (x-L)(y-L) >= 0. For L^2 > g
there is no such pair, so the choice of C is immaterial. Awarding each
sole point c times the positive part of its contact minus lambda in
each other row covers all those nonedges, since each such point has
degree at most S-1 in the graph of these nonedges.

Sample eligible outside sole points independently with probability c.
Their expected count z lies in [0,c*r] because t <= r. The expected
number of pairs of sampled points is z*(z-c)/2, giving a subtraction
of 1-c/2 in the weak-credit coefficient. The slack is concave separately
in m and z. The final four endpoint checks use 0 <= m <= floor(M),
since m is an integer, and 0 <= z <= c*r. The earlier chord calculation
uses both real endpoints 0 and M.
"""

from collections import Counter
from fractions import Fraction as Q
from math import isqrt


HALF = Q(1, 2)
RAISE_THRESHOLD = {18, 25, 73, 81}
OTHER_PERCENTAGES = {17: 9, 73: 16, 105: 13}


def smaller_root(B, N):
    """Smaller root of x(B-x)=N, rounded upwards to a multiple of 1/10000."""
    scale = 10000
    delta = B * B - 4 * N
    if delta < 0:
        return None
    # The numerator below is the ceiling of twice the scaled root.
    top = B * scale - isqrt(delta * scale * scale)
    return Q((top + 1) // 2, scale)


def certificate(r):
    """Check the fixed threshold and probability for order r."""
    tau = (413 * r + 500) // 1000 + int(r in RAISE_THRESHOLD)
    k = OTHER_PERCENTAGES.get(r, 14)
    w, v = r - 1, (r - 1) // 8
    g = max(r, r + v * v - 2 * v)
    L = r - v - 2 * (tau - 1)
    R = r - tau - v
    if not (1 <= tau <= r - v and L > 0 and R > 0 and R * R >= g):
        return None
    A = g // (R + 1)
    if not 1 <= A < w:
        return None

    M = smaller_root(2 * (tau + v) - 1, 2 * w * v)
    S0 = smaller_root(2 * (w - A) + 1, 2 * w * v)
    if M is None or S0 is None or M <= 0:
        return None
    # For u <= w, the subset inequality is weakest at deficit v.
    u = M // 1 + 1
    if not (u <= w and u * (2 * (tau + v) - u - 1) > 2 * w * v):
        return None
    H = S0 - v
    q = max(HALF, 1 - S0 / M)
    S = S0 // 1
    if not (S >= 1 and q <= 1 and max(M + v, S0 + q * M) < r - A - HALF):
        return None
    for m in (0, M):
        b = S0 + q * m
        if (r - A - HALF) * b - b * b / 2 - m * (r - A - tau - v) < w * v:
            return None

    # With X_i = d+Y, use X = v+Y and E = r-tau+Y.
    # For a >= b, ab <= g and R^2 >= g, min(a,R)+b <= R+g/R.
    # This follows by maximizing a+g/a on [sqrt(g),R] at an endpoint.
    big = max(A, Q(g, R))
    Y = min(Q(tau - 1 - S), Q(tau - 1 - v - big) / 2)
    X, E = v + Y, r - tau + Y
    if not (Y >= 0 and S + E <= w and E + X + big <= w):
        return None

    C = 2 * (r - v)
    if L * L <= g:
        C -= L + g // L
    c = Q(k, 100)
    lam = (C - (S - 1) / c) / 4
    if lam < 0 or c * (C - 4 * lam) < S - 1:
        return None
    for m in (0, M // 1):
        h = H + q * m
        for z in (Q(0), c * r):
            if (m * (Y + HALF - h + m * HALF)
                    + z * (lam - 1 + c / 2 - h - z / 2)) < 0:
                return None
    return k


def large_orders():
    """Uniform estimates for r >= 5000, normalizing sizes by r."""
    rho, d = Q(1,5000), Q(1,8)
    tau, c, lam, Y = Q('.413'), Q('.145'), Q('.100'), Q('.126')
    S, M, H, q = Q('.14'), Q('.34'), Q('.015'), Q(10,17)
    g, R, L = d*d + rho, 1-d-tau-rho, 1-d-2*tau
    A = Q('.035')
    tests = {
        "parameters": g == Q('.015825') and R == Q('.4618') and L == Q('.049'),
        "edge and miss bound": R*R >= g and g/R < A,
        "C bound": c*(2*(1-d)-L-g/L-4*lam) > Q('.141') > S,
        "label limits": 1-tau+Y == Q('.713') and d+Y == Q('.251'),
        "cell and extra": S+1-tau+Y <= 1-rho,
        "double cost": 1-tau+Y+d+Y+A == Q('.999') < 1-rho,
        "forbidden subset": M+rho < 1-rho and M*(tau+d-M/2-rho) > d,
        "derivative": max(M+d,H+q*M+d) < 1-A-rho/2,
        "line endpoints": H+d == S and H+q*M+d == M,
        "F at zero": S*(1-A-rho/2-S/2) > d,
        "F at M": M*(tau+d-M/2-rho/2) > d,
        "slope": HALF <= q <= 1,
        "no weak additions": Y-H-(q-HALF)*M > 0,
    }
    for m in (Q(0), M):
        h=H+q*m
        for z in (Q(0), c):
            # Drop the positive m/(2r) and cz/(2r) contributions in (5).
            tests[f"corner m={m}, z={z}"] = (
                m*(Y-h+m/2) + z*(lam-rho-h-z/2) >= 0)
    for label, condition in tests.items():
        if not condition:
            raise AssertionError(label)
    print(f"All {len(tests)} uniform bounds for r >= 5000 passed.")


def main():
    large_orders()
    frequencies = Counter()
    for r in range(13, 5000):
        k = certificate(r)
        if k is None:
            raise AssertionError(f"Certificate failed at r={r}")
        frequencies[k] += 1
    print(f"All {sum(frequencies.values())} orders 13..4999 passed.")
    print("Threshold increased by one at", sorted(RAISE_THRESHOLD))
    print("Counts by c in hundredths", dict(sorted(frequencies.items())))


if __name__ == "__main__":
    main()
