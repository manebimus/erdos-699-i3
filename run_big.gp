read("family.gp");
member2(v) = member(v[1], v[2]);
export(v3one, nocarry, hascommon, member, member2);
main(N, A0, A1, tag) = {
  my(out = Str("results_", tag, ".txt"), tot = 0, totX1 = 0, ncand = 0, nce = 0, t0 = getwalltime());
  A1 = min(A1, logint(N, 2));
  for (a = A0, A1,
    for (d0 = 0, 1,
      my(u = 2^a * 3^d0, X0max, X0 = 1, cnt = 0, V, R, L, n, stop = 0);
      if (u > N, next);
      X0max = min(N \ u, sqrtint(u^3));
      while (!stop && X0 <= X0max,
        L = List();
        while (X0 <= X0max && #L < 20000,
          if (!(d0 == 1 && X0 % 3 == 0) && !(d0 == 0 && v3one(X0)),
            n = u * X0;
            if (3 * (n - 1)^2 * (n - 2)^2 > u^6, stop = 1; break);
            listput(L, [u, X0]));
          X0 += 2);
        if (#L == 0, break);
        V = Vec(L);
        R = parapply(member2, V);
        for (i = 1, #R,
          totX1 += R[i][1];
          for (k = 1, #R[i][2], my(w = R[i][2][k]); if (w[2] >= 4, ncand++; write(out, "CAND ", w)));
          for (k = 1, #R[i][3], nce++; write(out, "COUNTEREXAMPLE ", R[i][3][k])));
        cnt += #V; tot += #V);
      write(out, "a=", a, " d0=", d0, " members=", cnt, " cumulative=", tot, " X1sols=", totX1,
            " cand(j>=4)=", ncand, " counterexamples=", nce, " t=", (getwalltime() - t0) \ 1000, "s")));
  write(out, "DONE N=", N, " a in [", A0, ",", A1, "] members=", tot, " X1sols=", totX1, " cand=", ncand, " counterexamples=", nce);
}
main(eval(getenv("N699")), eval(getenv("A699LO")), eval(getenv("A699HI")), getenv("TAG699"));
