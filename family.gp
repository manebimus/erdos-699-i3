\\ Erdős #699, i = 3: exhaustive search of the reduced family.
\\ A counterexample (n,j), 4<=j<=n/2, must have n = 0 mod 4, j < n/2, and with u = 2^v2(n)*3^[v3(n)=1],
\\ X0 = n/u, c = j/X0 (integer), t = 3^[v3(n-1)=1], s = 3^[v3(n-2)=1], X1 = (n-1)/t, X2 = (n-2)/(2s):
\\   X1 | c(u-c),  X2 | c(u-c)(u-2c),  1 <= c < u/2,  and 27(n-1)^2(n-2)^2 <= t^2 s^2 u^6.
v3one(m) = (m % 3 == 0) && (m % 9 != 0);
\\ 1 iff p does NOT divide binomial(n,j)  (Lucas/Kummer: every base-p digit of j <= that of n)
nocarry(n, j, p) = { my(a = n, b = j); while (b > 0, if (b % p > a % p, return(0)); a \= p; b \= p); 1; }
\\ 1 iff some prime p >= 3 divides both C(n,3) and C(n,j)
hascommon(n, j) = {
  for (r = 0, 2, my(F = factor(n - r)[, 1]);
    for (i = 1, #F, my(p = F[i]);
      if (p == 2, next);
      if (p == 3 && valuation(n - r, 3) < 2, next);
      if (!nocarry(n, j, p), return(1))));
  0;
}
\\ returns [#c with X1|c(u-c), list of (n,j,c) also passing the X2 test, list of true counterexamples]
member(u, X0) = {
  my(n = u * X0, t = if (v3one(n - 1), 3, 1), s = if (v3one(n - 2), 3, 1));
  if (27 * (n - 1)^2 * (n - 2)^2 > t^2 * s^2 * u^6, return([0, [], []]));
  my(X1 = (n - 1) / t, X2 = (n - 2) / (2 * s), F = factor(X1), m = #F~, q, n1 = 0, cand = List(), ce = List());
  q = vector(m, i, F[i, 1]^F[i, 2]);
  forvec(e = vector(m, i, [0, 1]),
    my(G = prod(i = 1, m, if (e[i], q[i], 1)), H = X1 / G, c0);
    c0 = if (H == 1, 0, G * lift(Mod(u, H) / G));          \\ c = 0 mod G, c = u mod H
    forstep (c = c0, (u - 1) \ 2, X1,
      if (c >= 1 && 2 * c < u,
        n1++;
        if ((c * (u - c) * (u - 2 * c)) % X2 == 0,
          listput(cand, [n, X0 * c, c]);
          if (X0 * c >= 4 && !hascommon(n, X0 * c), listput(ce, [n, X0 * c]))))));
  [n1, Vec(cand), Vec(ce)];
}
\\ all family members with n <= N, as [u, X0]
members(N) = {
  my(L = List());
  for (a = 2, logint(N, 2),
    for (d0 = 0, 1,
      my(u = 2^a * 3^d0);
      if (u > N, next);
      forstep (X0 = 1, N \ u, 2,
        if (d0 == 1 && X0 % 3 == 0, next);
        if (d0 == 0 && v3one(X0), next);
        my(n = u * X0);
        if (3 * (n - 1)^2 * (n - 2)^2 > u^6, break);         \\ fails even with t*s = 3: larger X0 fail too
        listput(L, [u, X0]))));
  Vec(L);
}
