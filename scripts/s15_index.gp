\\ s15_index.gp - interval inputs for the Heegner index of a rank-1 optimal curve (inputs M3, M4).
\\
\\ Loads scripts/lbcert.gp (exact-rational interval arithmetic for Lambda^(j)) with the largest
\\ conductor raised to LBMAXN, then for each class of conductor N in [N1, N2] whose first curve E has
\\ root number -1 and exactly one database generator G (the same selection as heegner_index.gp):
\\   twist rows : for the first HX_MAXD fundamental discriminants D < -4 with gcd(D, 2N) = 1 and every
\\                p | N split in Q(sqrt D): interval [lo, hi] for Lambda^(j)(E^D, 1), j = 0 or 1 by the
\\                root number of E^D (same routine as lbcert.gp, conductor N D^2 <= LBMAXN).
\\   height rows: numeric Neron-Tate height of G at two precisions (ellheight), and the proved window
\\                [hlo, hhi] for it obtained from the doubling n = HX_NDBL times and the Silverman bound
\\                (see ix_hwin); p-saturation of {G} for all primes below HX_SATB (ellsaturation).
\\ Usage: echo 'N1=..;N2=..;OUT1="t.part";OUT2="h.part";' | cat - scripts/s15_index.gp | gp -q -s 1500M
\\ Output: two CSV files, last line "#complete N1 N2". Items that fail or time out are written with a
\\ status text, never dropped.

LBMAXN = 1000000000;
read("scripts/lbcert.gp");
default(nbthreads, 1);
HX_MAXD = 5;
HX_NDBL = 9;
HX_SATB = 200;
HX_TIME = 600000;     \\ ms per class

hx_discs(N, k) =
{
  my(L = List(), D = -4, fa = factor(N)[, 1]~);
  while(#L < k && D > -20000,
    D--;
    if(!isfundamental(D) || gcd(D, 2*N) != 1, next);
    if(vecmin(apply(p -> kronecker(D, p), fa)) == 1, listput(L, D)));
  Vec(L);
}

\\ interval for Lambda^(j)(F, 1), j least of the parity of the root number with 0 outside (j <= 2)
\\ returns [w, j, lo, hi, status]
ix_lam(F, Nd) =
{
  my(w = ellrootno(F), an, asum, cd, K, S, B, j, ival = [0, 0], ok = 0, st = "ok");
  if(ellglobalred(F)[1] != Nd, return([w, -1, 0, 0, "conductor_mismatch"]));
  cd = lbc_cond(Nd);
  an = ellan(F, cd[3]);
  asum = vecsum(abs(an));
  K = lbc_K(cd[4], asum, JMAX);
  S = vector(K + 1);
  B = Pol(Vecrev(concat(0, an)), 'y);
  for(kk = 0, K, S[kk + 1] = subst(B, 'y, 1); B = 'y * deriv(B, 'y));
  j = if(w == 1, 0, 1);
  while(j <= 2,
    ival = lbc_lambda(j, w, an, S, cd, asum);
    if(!icontains0(ival), ok = 1; break);
    j += 2);
  if(!ok, st = "no_nonzero_derivative_found");
  [w, j, ival[1], ival[2], st];
}

\\ proved window for the canonical height (normalisation of ellheight, = 2 x Silverman's) of P:
\\ h^(P) = h^(2^n P) / 4^n and, by Gross-Silverman (grosssilverman1995, Prop. 3(6), p. 268; constants as
\\ transcribed by the librarian: |h^_Silverman - h(x)/2| <= h(j)/6 + h(Delta)/6 + 1.07) in this normalisation
\\   |h^(Q) - h_x(Q)| <= h(j)/3 + h(Delta)/3 + 2.14
\\ for a Weierstrass equation with integer coefficients (h_x(Q) = log max(|num|, den) of x(Q)).
\\ Returns [lo, hi, hx/4^n] with a 1e-20 absolute guard for the floating-point logarithms.
ix_hwin(E, P, n) =
{
  my(Q = ellmul(E, P, 2^n), x = Q[1], hx, hj, hD, jj = E.j, c1, c2, g = 10^-20);
  hx = log(max(abs(numerator(x)), denominator(x)));
  hj = log(max(abs(numerator(jj)), denominator(jj)));
  hD = log(abs(E.disc));
  c1 = hj / 3 + hD / 3 + 2.14;
  c2 = c1;
  [(hx - c1) / 4^n - g, (hx + c2) / 4^n + g, hx / 4^n];
}

ix_fmt(x, up) = lbc_fmt(x, up);

\\ rows for one class: returns [list of twist rows, height row]
ix_class(lab, cls, ainvs, G) =
{
  my(E = ellinit(ainvs), N = ellglobalred(E)[1], Ds, T = List(), Hrow, F, Nd, r, h1, h2, W, win, st = "ok",
     sat = "", satidx = "", Ep, hw);
  Ds = hx_discs(N, HX_MAXD);
  foreach(Ds, D,
    Nd = N * D^2;
    if(Nd > LBMAXN, listput(T, Str(cls, ",", D, ",", Nd, ",,,,,conductor_above_LBMAXN")); next);
    F = ellinit(ellminimalmodel(ellinit(elltwist(E, D))));
    r = iferr(ix_lam(F, Nd), e, [0, -1, 0, 0, Str("error: ", strjoin(strsplit(Str(errname(e)), ","), ";"))]);
    listput(T, Str(cls, ",", D, ",", Nd, ",", r[1], ",", r[2], ",", if(r[2] >= 0, lbc_fmt(r[3], 0), ""), ",",
                   if(r[2] >= 0, lbc_fmt(r[4], 1), ""), ",", r[5])));
  \\ heights: two precisions
  default(realprecision, 38); Ep = ellinit(ainvs); h1 = ellheight(Ep, G);
  default(realprecision, 60); Ep = ellinit(ainvs); h2 = ellheight(Ep, G);
  win = ix_hwin(Ep, G, HX_NDBL);
  \\ saturation at all primes < HX_SATB
  W = iferr(ellsaturation(Ep, [G], HX_SATB), e, 0);
  if(W == 0, st = "saturation_error",
     satidx = ellheight(Ep, G) / ellheight(Ep, W[1]); sat = HX_SATB);
  hw = Str(cls, ",\"", G, "\",", h1, ",", h2, ",", lbc_fmt(win[1], 0), ",", lbc_fmt(win[2], 1), ",",
           HX_NDBL, ",", sat, ",", if(satidx == "", "", round(satidx)), ",", st);
  default(realprecision, 38);
  [T, hw];
}

ix_run(N1, N2, out1, out2) =
{
  my(F1 = fileopen(out1, "w"), F2 = fileopen(out2, "w"));
  filewrite(F1, "class,D,N_D,w_D,j_D,lo,hi,status");
  filewrite(F2, "class,gen,h38,h60,win_lo,win_hi,ndbl,sat_below,sat_index,status");
  for(N = N1, N2,
    my(L = iferr(ellsearch(N), e, []));
    for(t = 1, #L,
      my(lab = L[t][1], s = Vec(lab), j = #s, cls);
      while(j > 0 && Vecsmall(s[j])[1] >= 48 && Vecsmall(s[j])[1] <= 57, j--);
      if(eval(concat(s[j + 1 .. #s])) != 1, next);
      if(#L[t][3] != 1, next);
      if(ellrootno(ellinit(L[t][2])) != -1, next);
      cls = concat(s[1 .. j]);
      my(res = iferr(alarm(HX_TIME, ix_class(lab, cls, L[t][2], L[t][3][1])), e,
                     [List(), Str(cls, ",,,,,,,,,error: ", strjoin(strsplit(Str(errname(e)), ","), ";"))]));
      foreach(Vec(res[1]), row, filewrite(F1, row));
      filewrite(F2, res[2])));
  filewrite(F1, Str("#complete ", N1, " ", N2));
  filewrite(F2, Str("#complete ", N1, " ", N2));
  fileclose(F1); fileclose(F2);
}

\\ ---------------------------------------------------------------------------------------------
\\ Rank-0 classes with an odd additive prime (rule C1-0): rank-1 twists E^D. For each of the first
\\ HX_MAXD0 Heegner discriminants D: interval for Lambda^(j)(E^D,1) (j = 1 expected), a generator
\\ G_D of E^D(Q) from ellrank (time-boxed), its height window and saturation below HX_SATB.
HX_MAXD0 = 2;
HX_RANKT = 90000;     \\ ms for ellrank per twist

ix_hrow(ainvs, G) =
{
  my(Ep, h1, h2, win, W, sat = "", satidx = "", st = "ok");
  default(realprecision, 38); Ep = ellinit(ainvs); h1 = ellheight(Ep, G);
  default(realprecision, 60); Ep = ellinit(ainvs); h2 = ellheight(Ep, G);
  win = ix_hwin(Ep, G, HX_NDBL);
  W = iferr(ellsaturation(Ep, [G], HX_SATB), e, 0);
  if(W == 0, st = "saturation_error", satidx = ellheight(Ep, G) / ellheight(Ep, W[1]); sat = HX_SATB);
  default(realprecision, 38);
  Str("\"", G, "\",", h1, ",", h2, ",", lbc_fmt(win[1], 0), ",", lbc_fmt(win[2], 1), ",", HX_NDBL, ",", sat, ",",
      if(satidx == "", "", round(satidx)), ",", st);
}

ix_class0(cls, ainvs) =
{
  my(E = ellinit(ainvs), N = ellglobalred(E)[1], Ds, T = List(), H = List(), F, Nd, r, rk, pts);
  Ds = hx_discs(N, HX_MAXD0);
  foreach(Ds, D,
    Nd = N * D^2;
    if(Nd > LBMAXN, listput(T, Str(cls, ",", D, ",", Nd, ",,,,,conductor_above_LBMAXN")); next);
    F = ellinit(ellminimalmodel(ellinit(elltwist(E, D))));
    r = iferr(ix_lam(F, Nd), e, [0, -1, 0, 0, Str("error: ", strjoin(strsplit(Str(errname(e)), ","), ";"))]);
    listput(T, Str(cls, ",", D, ",", Nd, ",", r[1], ",", r[2], ",", if(r[2] >= 0, lbc_fmt(r[3], 0), ""), ",",
                   if(r[2] >= 0, lbc_fmt(r[4], 1), ""), ",", r[5]));
    if(r[2] != 1 || r[5] != "ok", next);
    rk = iferr(alarm(HX_RANKT, ellrank(F)), e, 0);
    if(rk == 0, listput(H, Str(cls, ",", D, ",,,,,,,,", "ellrank_timeout_or_error")); next);
    pts = rk[4];
    if(rk[1] != 1 || rk[2] != 1 || #pts != 1,
      listput(H, Str(cls, ",", D, ",,,,,,,,", "rank_not_proved_1:", rk[1], "-", rk[2], "_pts", #pts)); next);
    listput(H, Str(cls, ",", D, ",", ix_hrow(vector(5, i, F[i]), pts[1])));
  );
  [T, H];
}

ix_run0(N1, N2, out1, out2) =
{
  my(F1 = fileopen(out1, "w"), F2 = fileopen(out2, "w"));
  filewrite(F1, "class,D,N_D,w_D,j_D,lo,hi,status");
  filewrite(F2, "class,D,gen,h38,h60,win_lo,win_hi,ndbl,sat_below,sat_index,status");
  for(N = N1, N2,
    my(L = iferr(ellsearch(N), e, []), fa = factor(N));
    if(!vecsum(vector(#fa~, i, fa[i, 1] > 2 && fa[i, 2] >= 2)), next);
    for(t = 1, #L,
      my(lab = L[t][1], s = Vec(lab), j = #s, cls);
      while(j > 0 && Vecsmall(s[j])[1] >= 48 && Vecsmall(s[j])[1] <= 57, j--);
      if(eval(concat(s[j + 1 .. #s])) != 1, next);
      if(ellrootno(ellinit(L[t][2])) != 1, next);
      cls = concat(s[1 .. j]);
      my(res = iferr(alarm(HX_TIME, ix_class0(cls, L[t][2])), e,
                     [List(), List([Str(cls, ",,,,,,,,,error: ", strjoin(strsplit(Str(errname(e)), ","), ";"))])]));
      foreach(Vec(res[1]), row, filewrite(F1, row));
      foreach(Vec(res[2]), row, filewrite(F2, row))));
  filewrite(F1, Str("#complete ", N1, " ", N2));
  filewrite(F2, Str("#complete ", N1, " ", N2));
  fileclose(F1); fileclose(F2);
}
