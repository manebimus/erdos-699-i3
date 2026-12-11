# Independent brute force over the family for small N: every c in [1,u/2), no CRT, no factoring of X1.
import sys, math
N = int(sys.argv[1])
def v3one(m): return m % 3 == 0 and m % 9 != 0
tot1 = 0; cands = []
a = 2
while 2 ** a <= N:
    for d0 in (0, 1):
        u = 2 ** a * 3 ** d0
        X0 = 1
        while u * X0 <= N:
            if not ((d0 == 1 and X0 % 3 == 0) or (d0 == 0 and v3one(X0))):
                n = u * X0
                t = 3 if v3one(n - 1) else 1; s = 3 if v3one(n - 2) else 1
                if 27 * (n-1)**2 * (n-2)**2 <= t*t*s*s*u**6:
                    X1 = (n - 1) // t; X2 = (n - 2) // (2 * s)
                    for c in range(1, (u + 1) // 2):
                        if 2 * c < u and (c * (u - c)) % X1 == 0:
                            tot1 += 1
                            if (c * (u - c) * (u - 2 * c)) % X2 == 0: cands.append((n, X0 * c, c))
            X0 += 2
    a += 1
print(tot1, sorted(cands))
