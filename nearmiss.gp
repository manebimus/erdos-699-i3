read("family.gp");
\\ for each X1-solution c (j >= 4), how much of X2 divides c(u-c)(u-2c)?  report log(gcd)/log(X2)
nm(v) = {
  my(u = v[1], X0 = v[2], n = u * X0, t = if (v3one(n - 1), 3, 1), s = if (v3one(n - 2), 3, 1), best = [-1]);
  if (27 * (n - 1)^2 * (n - 2)^2 > t^2 * s^2 * u^6, return(best));
  my(X1 = (n - 1) / t, X2 = (n - 2) / (2 * s), F = factor(X1), m = #F~, q = vector(m, i, F[i, 1]^F[i, 2]));
  forvec(e = vector(m, i, [0, 1]),
    my(G = prod(i = 1, m, if (e[i], q[i], 1)), H = X1 / G, c0 = if (H == 1, 0, G * lift(Mod(u, H) / G)));
    forstep (c = c0, (u - 1) \ 2, X1,
      if (c >= 1 && 2 * c < u && X0 * c >= 4,
        my(g = gcd(c * (u - c) * (u - 2 * c), X2), r = if (X2 > 1, log(g) / log(X2), 1.));
        if (r > best[1], best = [r, n, X0 * c, X2, g]))));
  best;
}
export(v3one, nm);
M = members(10^15);
R = parapply(nm, M);
R = select(x -> x[1] >= 0, R);
R = vecsort(R, 1, 4);
print("X1-solutions with j>=4 (best per n): ", #R);
for (i = 1, min(12, #R), my(x = R[i]); printf("ratio %.3f  n=%d  j=%d  X2=%d  gcd=%d\n", x[1], x[2], x[3], x[4], x[5]));
