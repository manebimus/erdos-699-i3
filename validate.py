"""
Erdős #699, i = 3.  Validation of the reduction on real data.

(1) Brute-force referee: for each n, j (4 <= j <= n/2) decide directly whether some prime p >= 3
    divides gcd(C(n,3), C(n,j)), using Legendre valuations (no Kummer/Lucas shortcuts, no reduction).
(2) "Low-digit survivors": pairs (n, j) such that for every prime power q = p^e || n-r (r in {0,1,2})
    with p >= 3 dividing C(n,3), we have j mod q <= r.  This is the ONLY consequence of Kummer the
    reduction uses, so every derived claim must hold for every survivor (a superset of counterexamples).
    Check each claim of the reduction on every survivor.
"""
import sys, math
from sympy import factorint

def vp_fact(n, p):            # v_p(n!) by Legendre
    s, q = 0, p
    while q <= n:
        s += n // q; q *= p
    return s
def vp_binom(n, k, p): return vp_fact(n, p) - vp_fact(k, p) - vp_fact(n - k, p)

def common_prime_ge3(n, j):
    """Referee: is there a prime p>=3 dividing both C(n,3) and C(n,j)?  Primes dividing C(n,3) are <= n."""
    c3 = n * (n - 1) * (n - 2) // 6
    for p in factorint(c3):
        if p >= 3 and vp_binom(n, j, p) > 0:
            return True
    return False

def constrained(n):
    """list of (q, r): q = p^e || (n-r), p >= 3 prime with p | C(n,3)."""
    out = []
    for r in range(3):
        for p, e in factorint(n - r).items():
            if p == 2: continue
            if p == 3 and e < 2: continue          # v3(C(n,3)) = v3(n(n-1)(n-2)) - 1
            out.append((p ** e, r))
    return out

def survivors(n):
    C = constrained(n)
    return [j for j in range(4, n // 2 + 1) if all(j % q <= r for q, r in C)]

NMAX = int(sys.argv[1]) if __name__ == "__main__" else 0
bad = 0; nsurv = 0; checks = 0
for n in range(8, NMAX + 1 if __name__ == "__main__" else 0):
    S = survivors(n)
    for j in S:
        nsurv += 1
        # referee on survivors (the only possible counterexamples)
        if not common_prime_ge3(n, j):
            print("COUNTEREXAMPLE", n, j); bad += 1
        # ---- claims of the reduction, each must hold for every survivor ----
        assert n % 2 == 0, ("odd n survivor", n, j)
        assert n % 4 == 0, ("n = 2 mod 4 survivor", n, j)
        assert 2 * j != n, ("n = 2j survivor", n, j)
        a0 = (n & -n).bit_length() - 1
        d0 = 1 if (n % 3 == 0 and n % 9 != 0) else 0
        u = 2 ** a0 * 3 ** d0; X0 = n // u
        assert j % X0 == 0; c = j // X0
        assert 1 <= c and 2 * c < u
        t = 3 if ((n - 1) % 3 == 0 and (n - 1) % 9 != 0) else 1
        s = 3 if ((n - 2) % 3 == 0 and (n - 2) % 9 != 0) else 1
        X1 = (n - 1) // t; a2 = ((n - 2) & -(n - 2)).bit_length() - 1
        assert a2 == 1
        X2 = (n - 2) // (2 * s)
        assert (c * (u - c)) % X1 == 0
        assert (c * (u - c) * (u - 2 * c)) % X2 == 0
        k = t * c * (u - c) // (n - 1)
        assert k == (t * c * c) % u and X0 * k == t * c - (t * c * c) // u      # (E1')
        assert (k * (u - 2 * c)) % X2 == 0
        assert u ** 3 * 1.0 >= math.sqrt(3) * (n - 1) * (n - 2) * (1 if t * s == 3 else 3) * (1 - 1e-12)
        checks += 1
    # also: referee on ALL j for small n, to make sure survivors really contain every counterexample
    if n <= 400:
        for j in range(4, n // 2 + 1):
            if j not in S: assert common_prime_ge3(n, j), ("non-survivor without common prime", n, j)
if __name__ == "__main__": print(f"n<= {NMAX}: survivors={nsurv}, all reduction claims checked on each, counterexamples={bad}")
