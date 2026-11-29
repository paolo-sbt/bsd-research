\\ recheck.gp -- for every (curve, p) whose line in FILES has rho_p != Sha_an, recompute the explicit form of the
\\ leading-term formula (function check2 of pbsd.gp) at the full precision of the tier, and print c (expected 1).
\\ Also: rank-0 examples where ellpadicbsd does not return Sha (known unconditionally there).
default(parisizemax,"3000M");
read("pbsd.gp");
FILES = ["t2l","t2m","t2s","t2s2","t2h0","t2h1","t3","t1","t1b"]; TIERS = [2,2,2,2,2,2,3,1,1];
{ my(cur = readvec("worklist.txt"), M = Map(), seen = Map());
  for (i = 1, #cur, mapput(M, cur[i][2], cur[i]));
  for (j = 1, #FILES, my(ln = iferr(readstr(Str("../../data/s16_b_b/", FILES[j], ".txt")), e, []));
    for (i = 1, #ln, my(f = strsplit(ln[i], ";"), c, E, G, p, n, key);
      if (#f < 13 || f[13] != "FAIL", next);
      key = Str(f[1], ":", f[3], ":", TIERS[j]); if (mapisdefined(seen, key), next); mapput(seen, key, 1);
      c = mapget(M, f[1]); E = ellinit(c[3]); p = eval(f[3]); n = eval(f[5]);
      G = ellsaturation(E, ellrank(E)[4], 200);
      print("R2;", f[1], ";", p, ";", f[4], ";n=", n, ";tier=", TIERS[j], ";rho_ellpadicbsd=", f[9], ";v2(N)=", valuation(c[1], 2),
            ";tors=", c[4], ";tam=", c[5], ";cinf=", if(E.disc > 0, 2, 1), ";explicit=", iferr(check2(E, G, c[1], p, n, f[4], c[7], c[5], c[4]), e, Str("ERR(", errname(e), ")")))));
}
\\ rank 0: Sha_an = L(E,1)/(Omega * Tam / tors^2) = 1 for these curves; explicit p-adic value from ellpadicL at ordinary p
{ my(L = [[0,0,0,-4,0],[0,0,0,-11,14],[0,0,0,4,0],[0,-1,0,-2,2],[0,0,0,-1,0],[0,0,0,1,0],[0,-1,1,-10,-20]]);
  for (i = 1, #L, my(E = ellinit(L[i]), N = ellglobalred(E)[1], tam = ellglobalred(E)[3], t = elltors(E)[1], sha, cinf = if(E.disc > 0, 2, 1));
    sha = bestappr(lfun(E,1) / ellbsd(E), 100);
    forprime (p = 5, 7, my(ap = ellap(E, p), B, al, x);
      if (N % p == 0 || ap % p == 0, next);
      B = ellpadicbsd(E, p, 8);
      al = select(z -> valuation(z, p) == 0, polrootspadic('x^2 - ap*'x + p, p, 8))[1];
      x = ellpadicL(E, p, 8) / ((1 - 1/al)^2 * cinf * tam / t^2);
      print("R0;", L[i], ";N=", N, ";p=", p, ";Sha_an=", sha, ";ellpadicbsd=", bestappr(B[2]), ";explicit=", bestappr(x), ";tors=", t, ";tam=", tam, ";cinf=", cinf)));
}
quit
