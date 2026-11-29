\\ s16_sat.gp -- exact helper functions for s16_sat.py (PARI/GP 2.19.1): torsion test, indivisibility
\\ witnesses (reduction modulo good primes), complete small-height scan of the rational points.
\\ Every function returns exact (integer, rational or point) data only. Reads scripts/sel10k_2part.gp
\\ (s2_torspts, s2_gcd_card) and scripts/sel10k_cert.gp (c_ise0, c_e0mult, c_tamlcm).
\\ One thread: the caller sets default(nbthreads, 1).

\\ torsion exponent used for the torsion test: gcd of #E~(F_l) over 3 good primes l = 1 mod N
s16_gt(E, N) = s2_gcd_card(E, N, 3);

\\ list of the points G + t, t in the torsion subgroup T
s16_gtrans(E, G) =
{
  my(tp = s2_torspts(E));
  vector(#tp, i, elladd(E, G, tp[i]));
}

\\ Witnesses of the indivisibility lemma, for every prime q < q0 and every torsion point t, for the point
\\ P = G + t. For q >= 2 (Lemma W): a prime l (not dividing disc E, not dividing the denominators of P) with
\\ q | #E~(F_l) = m and (m/q) P~ != O. For q = 2 there is a second kind (Lemma W2, used when the first
\\ kind never occurs, e.g. cyclic cubic 2-division field or full rational 2-torsion): an odd prime l, not
\\ dividing disc E nor the denominators of P, and a root r of f = 4x^3 + b2 x^2 + 2 b4 x + b6 modulo l
\\ such that x(P) - r is a quadratic non-residue modulo l (the map x - r is a homomorphism
\\ E~(F_l) -> F_l^*/(F_l^*)^2 that vanishes on 2 E~(F_l)). Returns [ok, maxl, nmissing, missing [q, i]];
\\ lmax bounds the primes tried; the first kind is recorded in wit1, the second in wit2 (counts).
s16_wit(E, G, q0, lmax) =
{
  my(tp = s16_gtrans(E, G), nt = #tp, qs = primes([2, q0 - 1]), nq = #qs, qi, done, left, maxl = 0,
     D = E.disc, dens, miss = List(), f = Pol([4, E.b2, 2 * E.b4, E.b6], 'x));
  if (nq == 0, return([1, 0, 0, []]));
  qi = vector(q0, i, 0);
  for (i = 1, nq, qi[qs[i]] = i);
  done = matrix(nq, nt);
  left = nq * nt;
  dens = vector(nt, i, denominator(tp[i][1]) * denominator(tp[i][2]));
  forprime (l = 2, lmax,
    if (D % l == 0, next);
    my(Ep = ellinit(E, l), m = l + 1 - ellap(E, l), fa = factor(m)[, 1], Rm = vector(nt), rts = 0);
    for (j = 1, #fa,
      my(q = fa[j]);
      if (q >= q0, next);
      for (i = 1, nt,
        if (done[qi[q], i], next);
        if (dens[i] % l == 0, next);
        if (Rm[i] == 0, Rm[i] = [Mod(tp[i][1], l), Mod(tp[i][2], l)]);
        if (ellmul(Ep, Rm[i], m / q) != [0],
          done[qi[q], i] = 1; left--; maxl = max(maxl, l))));
    if (l > 2 && q0 > 2,
      for (i = 1, nt,
        if (done[1, i] || dens[i] % l == 0, next);
        if (rts == 0, rts = polrootsmod(f, l));
        for (k = 1, #rts,
          if (kronecker(lift(Mod(tp[i][1], l) - rts[k]), l) == -1,
            done[1, i] = 1; left--; maxl = max(maxl, l); break))));
    if (left == 0, break));
  if (left > 0,
    for (a = 1, nq, for (i = 1, nt, if (!done[a, i], listput(miss, [qs[a], i]))));
    return([0, maxl, left, Vec(miss)]));
  [1, maxl, 0, []];
}

\\ 1 iff R = m G + t or R = -m G + t for some t in T, m in [mlo, mhi]
s16_ident(E, G, R, tp, m) =
{
  my(P = ellmul(E, G, m), S1 = elladd(E, R, ellneg(E, P)), S2 = elladd(E, R, P));
  for (i = 1, #tp, if (S1 == tp[i] || S2 == tp[i], return(1)));
  0;
}

\\ Complete scan: all affine rational points of naive height < H. For each non-torsion point (g_t R != O)
\\ in the scope (mode "B": R in E_0(Q); mode "A": all), try to identify R = +-m G + t with m <= mmax
\\ (m guessed from the floating heights, verified in exact arithmetic). Returns
\\ [npts, nchecked, nident, vector of the points not identified].
s16_scan(E, G, N, H, gt, mode, mmax) =
{
  my(pts = ellratpoints(E, H), tp = s2_torspts(E), hG = ellheight(E, G), nchk = 0, nid = 0, bad = List());
  for (k = 1, #pts,
    my(R = pts[k]);
    if (ellmul(E, R, gt) == [0], next);
    if (mode == "B" && !c_ise0(E, R, N), next);
    nchk++;
    my(m0 = round(sqrt(ellheight(E, R) / hG)), found = 0);
    for (m = max(1, m0 - 1), min(mmax, m0 + 1), if (s16_ident(E, G, R, tp, m), found = 1; break));
    if (found, nid++, listput(bad, R)));
  [#pts, nchk, nid, Vec(bad)];
}

\\ local data at the bad primes: vector of [p, Kodaira code, c_p]
s16_loc(E) =
{
  my(f = factor(ellglobalred(E)[1])[, 1]);
  vector(#f, i, my(r = elllocalred(E, f[i])); [f[i], r[2], r[4]]);
}
