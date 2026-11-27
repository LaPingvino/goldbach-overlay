#!/usr/bin/env python3
"""An explicit N0 for Li-Liu's Theorem 1.2 under a POINTWISE form of Hypothesis R.

What this computes (grade N: arithmetic on the paper's own explicit inequalities,
not a proof, and under a hypothesis stronger than the paper's):

    Assume, for every even N > e^10, GRH(N) and R(N), i.e. ||T_N|| <= delta_N
    (the paper's Theorem 6.1 makes R(N) equivalent to this norm bound).
    Theorem 7.1: |G(N) - c_phi S(N)| <= Q_N ||T_N||, with (2.38)
    Q_N <= e^2/(2 pi) * int |Phi(u) - u Phi'(u)|^2 du/u, Phi(u) = sqrt(u) phi(u).
    So G(N) >= c_phi S(N) - Q delta_N.  Prime pairs exist once this exceeds
    an explicit bound G_pp(N) for the pairs in which n or m is a proper prime power.

The paper states the theorems for "sufficiently large N" with a hypothesis that is
itself eventual; the N0 below is what the paper's explicit pieces give if R(N)
held pointwise from e^10 on. It says nothing about whether R holds.

Positive control (R17-style): S(30030) and delta_30030 are recomputed and must
match the paper's Appendix B value delta_N = 0.432310239587548... to 1e-6.
A planted failure (--plant) perturbs C2 and must make the control fail.

Usage: python -I tools/n0_under_R.py [--plant]
"""
import math
import sys


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, int(n ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytearray(len(range(p * p, n + 1, p)))
    return [i for i in range(n + 1) if sieve[i]]


def twin_prime_constant(limit=2_000_000):
    """C2 = prod_{p>2} (1 - 1/(p-1)^2); tail beyond `limit` bounded by ~1/(limit log limit)."""
    prod = 1.0
    for p in primes_upto(limit)[1:]:
        prod *= 1.0 - 1.0 / (p - 1) ** 2
    return prod


def singular_series(N, C2):
    s = 2.0 * C2
    m, p = N, 2
    while m % 2 == 0:
        m //= 2
    p = 3
    while p * p <= m:
        if m % p == 0:
            s *= (p - 1) / (p - 2)
            while m % p == 0:
                m //= p
        p += 2
    if m > 2:
        s *= (m - 1) / (m - 2)
    return s


def delta(N, S):
    return math.sqrt(S / N) * math.log(N) ** 1.5


# --- the weight: a standard bump on [1/3, 2/3], symmetric, 0 <= phi <= 1 -------------
def phi(u):
    x = 6.0 * (u - 0.5)
    if abs(x) >= 1.0:
        return 0.0
    return math.exp(1.0 - 1.0 / (1.0 - x * x))


def dphi(u):
    x = 6.0 * (u - 0.5)
    if abs(x) >= 1.0:
        return 0.0
    return phi(u) * (-2.0 * x / (1.0 - x * x) ** 2) * 6.0


def simpson(f, a, b, n=200_000):
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(a + i * h)
    return s * h / 3.0


def weight_constants():
    c_phi = simpson(lambda u: phi(u) ** 2, 1 / 3, 2 / 3)
    # |V(u)|^2 / u with V = Phi - u Phi' = sqrt(u) (phi/2 - u phi')
    integral = simpson(lambda u: (phi(u) / 2.0 - u * dphi(u)) ** 2, 1 / 3, 2 / 3)
    Q = math.e ** 2 / (2 * math.pi) * integral
    return c_phi, Q


def proper_prime_power_bound(N):
    """Crude upper bound for G_pp(N): pairs n + m = N, n or m a proper prime power,
    both in [N/3, 2N/3], phi <= 1.  For a proper prime power n = p^k <= x,
    Lambda(n) = log p <= (log x)/2; the partner has Lambda <= log x.  The count of
    proper prime powers <= x is at most sqrt(x) + x^(1/3) log2(x).  Factor 2: ordered pairs."""
    x = 2 * N / 3
    count = math.sqrt(x) + x ** (1 / 3) * math.log2(x)
    return 2.0 * count * 0.5 * math.log(x) * math.log(x) / N


def main():
    plant = "--plant" in sys.argv
    C2 = twin_prime_constant()
    if plant:
        C2 *= 1.001
    S = singular_series(30030, C2)
    d = delta(30030, S)
    paper = 0.432310239587548
    ok = abs(d - paper) < 1e-6
    print(f"C2 = {C2:.10f}{'  (PLANTED +0.1%)' if plant else ''}")
    print(f"control: S(30030) = {S:.10f}, delta = {d:.12f}, paper {paper}, |diff| = {abs(d - paper):.2e} -> {'PASS' if ok else 'FAIL'}")
    if not ok:
        sys.exit(1)

    c_phi, Q = weight_constants()
    Smin = 2.0 * C2  # S(N) >= 2 C2, attained at N = 2^k
    print(f"weight: bump on [1/3,2/3]; c_phi = {c_phi:.8f}, Q bound (2.38) = {Q:.6f}, Q/c_phi = {Q / c_phi:.4f}")

    # S(N) >= Smin and the margin c S - Q sqrt(S/N) L^1.5 is increasing in S on the relevant range,
    # so the worst case is S = Smin.  Scan N upwards (on a log grid, then refine).
    def margin(N):
        return c_phi * Smin - Q * delta(N, Smin) - proper_prime_power_bound(N)

    N = math.exp(10)
    while margin(N) <= 0:
        N *= 1.01
    lo, hi = N / 1.01, N
    for _ in range(200):
        mid = (lo + hi) / 2
        if margin(mid) > 0:
            hi = mid
        else:
            lo = mid
    # check the margin stays positive up to 4e18 (it is eventually increasing; sample)
    worst = min(margin(hi * 1.1 ** k) for k in range(0, 400) if hi * 1.1 ** k < 4e18)
    print(f"N0 (pointwise R, this weight) ~ {hi:.4e}  (log10 = {math.log10(hi):.2f}); min margin on [N0, 4e18] = {worst:.3e}")
    print(f"Oliveira e Silva-Herzog-Pardi verification bound 4e18 is {'ABOVE' if hi < 4e18 else 'BELOW'} N0")
    print(f"at N0: c_phi S = {c_phi * Smin:.4f}, Q delta = {Q * delta(hi, Smin):.4f}, prime-power bound = {proper_prime_power_bound(hi):.4f}")


if __name__ == "__main__":
    main()
