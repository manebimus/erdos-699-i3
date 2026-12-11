"""Non-vacuous validation: each reduction step uses only the constraints from some r's.
S01: pairs meeting the low-digit constraints for r in {0,1} (n and n-1)  -> steps using X0, X1
S02: pairs meeting them for r in {0,2} (n and n-2)                       -> steps using X0, X2, odd-n lemma
"""
import sys, math
from collections import Counter
from validate import constrained   # reuse definitions (module guards argv)
NMAX = int(sys.argv[1])
cnt = Counter()
for n in range(8, NMAX + 1):
    C = constrained(n)
    C01 = [(q, r) for q, r in C if r in (0, 1)]
    C02 = [(q, r) for q, r in C if r in (0, 2)]
    a0 = (n & -n).bit_length() - 1
    d0 = 1 if (n % 3 == 0 and n % 9 != 0) else 0
    u = 2 ** a0 * 3 ** d0; X0 = n // u
    t = 3 if ((n - 1) % 3 == 0 and (n - 1) % 9 != 0) else 1
    s = 3 if ((n - 2) % 3 == 0 and (n - 2) % 9 != 0) else 1
    X1 = (n - 1) // t
    a2 = ((n - 2) & -(n - 2)).bit_length() - 1 if n > 2 else 0
    for j in range(4, n // 2 + 1):
        in01 = all(j % q <= r for q, r in C01)
        in02 = all(j % q <= r for q, r in C02)
        if in01:
            cnt['S01'] += 1
            assert j % X0 == 0; c = j // X0; assert 1 <= c and 2 * c <= u
            if n % 2 == 0:
                assert (c * (u - c)) % X1 == 0, (n, j)
                k = t * c * (u - c) // (n - 1)
                if 2 * c < u:
                    assert k == (t * c * c) % u and X0 * k == t * c - (t * c * c) // u, (n, j)    # (E1')
                    cnt['E1 tested'] += 1
                else:
                    cnt['S01 with n=2j'] += 1
                if n % 4 == 2: cnt[('S01, n=2 mod 4', n)] += 1
        if in02:
            cnt['S02'] += 1
            assert n % 2 == 0, ("odd-n lemma violated", n, j)
            c = j // X0
            X2 = (n - 2) // (2 ** a2 * s)
            assert (c * (u - c) * (u - 2 * c)) % X2 == 0, (n, j)
            cnt['X2 tested'] += 1
small = {k: v for k, v in cnt.items() if not isinstance(k, tuple)}
print(small)
print("n = 2 mod 4 in S01 (should only be tiny n):", sorted({k[1] for k in cnt if isinstance(k, tuple)}))
