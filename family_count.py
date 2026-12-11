import math, sys
def members(N):
    out = 0
    a = 2
    while 2 ** a <= N:
        for d0 in (0, 1):
            u = 2 ** a * 3 ** d0
            if u > N: continue
            # u^3 >= sqrt(3) (n-1)(n-2) with n = u X0  => X0 <~ (u / sqrt 3)^(1/2) ... loose prefilter
            xmax = min(N // u, int(math.isqrt(int(u / math.sqrt(3))) + 2))
            for X0 in range(1, xmax + 1, 2):
                if d0 == 1 and X0 % 3 == 0: continue
                if d0 == 0 and X0 % 3 == 0 and X0 % 9 != 0: continue
                n = u * X0
                if u ** 3 >= math.sqrt(3) * (n - 1) * (n - 2):
                    out += 1
        a += 1
    return out
for e in (7, 10, 12, 15, 18, 21, 24):
    print(f"N=1e{e}: family members ~ {members(10**e):,}")
