\\ pbsd.gp -- test of the p-adic leading-term formula at rank 2 (step s16:B-b).
\\ Usage: the driver defines the globals TIER, OUT, CURVES, SHK, SHW, PRIMES, DEADLINE, TMAX, CHK, WLO, WHI, WSS, OUT2
\\ and then reads this file and calls run().
\\ One output line per (curve, p); fields separated by ';' (see README.md).
default(nbthreads,1);

\\ digits needed: smallest k with p^k >= 10^d
kneed(p,d) = ceil(d*log(10)/log(p));

\\ saturated basis, checked against the reference real regulator
{ satbasis(E, regref) =
  my(v, G, R);
  v = ellrank(E);
  if (#v[4] != 2, v = ellrank(E,1));
  G = v[4]; if (#G != 2, return([[], -1.]));
  G = ellsaturation(E, G, 200);
  R = matdet(ellheightmatrix(E, G));
  [G, abs(R/regref - 1)];
}

{ redtype(E, N, p) =
  my(ap);
  if (N % p == 0, if (N % (p^2) == 0, return("add")); return(if(ellap(E,p)==1, "split", "nonsplit")));
  ap = ellap(E,p);
  if (ap % p == 0, return("ss"));
  if ((p+1-ap) % p == 0, return("anom"));
  "ord";
}

pstr(x) = if(type(x)=="t_PADIC", Str("[",valuation(x,x.p),",",padicprec(x,x.p),",",lift(x/x.p^valuation(x,x.p)),"]"), Str(x));

\\ agreement of a p-adic number x with the integer s: valuation of x - s (the absolute precision when the difference is 0)
agree(x, s, p) = { my(d = x - s); if (d == 0, padicprec(d, p), valuation(d, p)); }

\\ main computation for one (E, p). Returns the output fields after label;N;p;type;n
{ item(E, G, N, p, n, typ, sha) =
  my(B, R, r, rexp, rho, k, vR, st, rat, pB);
  [r, B] = ellpadicbsd(E, p, n);
  R = ellpadicregulator(E, p, n, G);
  rexp = if (typ == "split", 3, 2);
  if (type(R) == "t_VEC",
    \\ supersingular: componentwise ratio
    my(k1, k2, z = 0);
    if (R[1] == 0 || R[2] == 0, z = 1);
    vR = Str(valuation(R[1],p), ",", valuation(R[2],p));
    pB = min(padicprec(B[1],p), padicprec(B[2],p));
    if (z,
      \\ a vanishing component: compare B and sha*R directly
      k = min(agree(B[1]-sha*R[1], 0, p), agree(B[2]-sha*R[2], 0, p));
      rat = "zerocomp"
    ,
      k1 = agree(B[1]/R[1], sha, p); k2 = agree(B[2]/R[2], sha, p); k = min(k1, k2);
      rat = Str(bestappr(B[1]/R[1]), ",", bestappr(B[2]/R[2])));
    st = if (r == rexp && k >= 1 && (R[1] != 0 || R[2] != 0) && rat == Str(sha, ",", sha), "OK", "FAIL");
  ,
    vR = Str(valuation(R, p));
    pB = padicprec(B, p);
    if (R == 0, return(Str(r, ";", vR, ";", pB, ";NA;", sha, ";0;0.0;FAIL_R0;", pstr(B), ";", pstr(R))));
    rho = B / R;
    k = agree(rho, sha, p);
    rat = Str(bestappr(rho));
    st = if (r == rexp && k >= 1 && rat == Str(sha), "OK", "FAIL");
  );
  Str(r, ";", vR, ";", pB, ";", rat, ";", sha, ";", k, ";", round(k*log(p)/log(10)*10)/10., ";", st, ";", pstr(B), ";", pstr(R));
}

\\ second computation: raw derivative of ellpadicL, explicit Euler factor, explicit height matrix.
\\ Returns c := (L_p^(r)/r!) / (eps * cinf * det(H) * sha * tam / tors^2), cinf = number of real components
\\ (ellpadicL is normalised by the real period E.omega[1]); the test expects c = 1.
{ check2(E, G, N, p, n, typ, sha, tam, tors) =
  my(ap = ellap(E,p), r, L, eps, H, s2, al, C = sha*tam/tors^2, c, cinf = if(E.disc > 0, 2, 1));
  if (typ == "ss",
    my(F = [0,-p; 1,ap], v, Rv);
    L = ellpadicL(E, p, n, , 2);
    v = (matid(2) - F/p)^(-2) * if(type(L) == "t_VEC", L~, L) / 2 / cinf;
    Rv = ellpadicregulator(E, p, n, G);
    return(Str("ss:", bestappr(v[1]/(Rv[1]*C)), ",", bestappr(v[2]/(Rv[2]*C)), ":k=", min(agree(v[1]/(Rv[1]*C),1,p), agree(v[2]/(Rv[2]*C),1,p)))));
  s2 = ellpadics2(E, p, n);
  if (typ == "split",
    my(Ep = ellinit(E[1..5], O(p^n)), u2, u, q, S);
    [u2, u, q] = Ep.tate;
    S = log(q)/valuation(q, p);
    H = ellpadicheightmatrix(E, p, n, G) * [1, -s2 + 1/log(q)/u2]~;
    L = ellpadicL(E, p, n, , 3) / 6;
    c = L / (S * matdet(H) * C * cinf);
    return(Str("split:", bestappr(c), ":k=", agree(c, bestappr(c), p), ":detH/R=", bestappr(matdet(H)/ellpadicregulator(E,p,n,G)))));
  H = ellpadicheightmatrix(E, p, n, G) * [1, -s2]~;
  L = ellpadicL(E, p, n, , 2) / 2;
  if (typ == "nonsplit", eps = 2,
    al = select(z -> valuation(z,p) == 0, polrootspadic(x^2 - ap*x + p, p, n))[1];
    eps = (1 - 1/al)^2);
  c = L / (eps * matdet(H) * C * cinf);
  Str(typ, ":", bestappr(c), ":k=", agree(c, bestappr(c), p), ":detH/R=", bestappr(matdet(H)/ellpadicregulator(E,p,n,G)));
}

\\ precision n requested for a tier and a prime: rho to >= 30 digits (tier 1), >= 20 (tier 3), >= 10 (tier 2),
\\ plus a margin for the observed loss (2 digits in B_p, the valuation of R_p, more at anomalous p = 3)
nfor(tier, p) = kneed(p, if(tier == 1, 30, if(tier == 3, 20, 10))) + if(p == 3, 8, 6);

\\ psi(N) = index of Gamma_0(N); cost weight w = psi(level) * p * n^2 / 10^6, level = N*p (good) or N (multiplicative).
\\ Measured: memory about w/10 GB and time about 0.7*w seconds (ordinary and multiplicative cases).
psi0(N) = { my(f = factor(N)[,1]); N * prod(i = 1, #f, 1 + 1/f[i]); }
wof(N, p, n) = psi0(N) * if(N % p, p + 1, 1) * p * n^2 / 10^6.;

{ run() =
  my(cur = readvec(CURVES), done = Map(), ln, t0, res, key, E, G, sb, typ, n, c2, lab, N, ainvs, tors, tam, reg, sha, pl);
  ln = iferr(readstr(OUT), e, []);
  for (i = 1, #ln, my(f = strsplit(ln[i], ";")); if (#f >= 3, mapput(done, Str(f[1], ":", f[3]), 1)));
  \\ lines with status OK in the optional second file OUT2 also count as done
  if (OUT2 != "", ln = iferr(readstr(OUT2), e, []);
    for (i = 1, #ln, my(f = strsplit(ln[i], ";")); if (#f >= 13 && f[13] == "OK", mapput(done, Str(f[1], ":", f[3]), 1))));
  for (i = 1, #cur,
    [N, lab, ainvs, tors, tam, reg, sha] = cur[i][1..7];
    pl = if (#cur[i] >= 8, cur[i][8], PRIMES);
    if (N % SHK != SHW, next);
    my(todo = select(p -> !mapisdefined(done, Str(lab, ":", p)) && (N % p^2) && wof(N, p, nfor(TIER, p)) > WLO && wof(N, p, nfor(TIER, p)) <= WHI, pl));
    if (#todo == 0, next);
    if (getwalltime()/1000 > DEADLINE, print("deadline reached before ", lab); break);
    E = ellinit(ainvs);
    sb = iferr(satbasis(E, reg), e, [[], -2.]);
    G = sb[1];
    if (#G != 2 || sb[2] > 1e-10,
      for (j = 1, #todo, write(OUT, lab, ";", N, ";", todo[j], ";NA;0;NA;NA;NA;NA;", sha, ";0;0.0;BASIS(", sb[2], ");NA;NA;0;NA"));
      next);
    for (j = 1, #todo, my(p = todo[j]);
      if (getwalltime()/1000 > DEADLINE, print("deadline reached at ", lab, " p=", p); break(2));
      typ = redtype(E, N, p);
      if (typ == "add", write(OUT, lab, ";", N, ";", p, ";add;0;NA;NA;NA;NA;", sha, ";0;0.0;SKIP_ADD;NA;NA;0;NA"); next);
      n = nfor(TIER, p);
      if (typ == "ss" && wof(N, p, n) > WSS, write(OUT, lab, ";", N, ";", p, ";ss;", n, ";NA;NA;NA;NA;", sha, ";0;0.0;SKIP_SS_COST;NA;NA;0;NA"); next);
      t0 = getabstime();
      res = alarm(TMAX, iferr(item(E, G, N, p, n, typ, sha), e, Str("NA;NA;NA;NA;", sha, ";0;0.0;ERR(", errname(e), ");NA;NA")));
      if (type(res) == "t_ERROR", res = Str("NA;NA;NA;NA;", sha, ";0;0.0;TIMEOUT;NA;NA"));
      c2 = "NA";
      if (CHK && type(res) == "t_STR",
        c2 = alarm(TMAX, iferr(check2(E, G, N, p, min(n, CHK), typ, sha, tam, tors), e, Str("ERR(", errname(e), ")")));
        if (type(c2) == "t_ERROR", c2 = "TIMEOUT"));
      write(OUT, lab, ";", N, ";", p, ";", typ, ";", n, ";", res, ";", getabstime() - t0, ";", c2);
    );
  );
  print("shard finished");
}
