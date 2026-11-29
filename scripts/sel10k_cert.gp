\\ sel10k_cert.gp -- exact helper functions for sel10k_cert.py (PARI/GP 2.19.1).
\\ Every function here returns exact (integer or rational) data only.
\\ It reads sel10k_2part.gp for s2_gcd_card and s2_torspts.

\\ 1 iff the point R (affine, rational) of the integral model E has non-singular
\\ reduction at every prime p | N (R = [0] counts as non-singular)
c_ise0(E, R, N) =
{
  my(f = factor(N)[, 1], x, y, Fx, Fy);
  if (R == [0], return(1));
  x = R[1]; y = R[2];
  for (i = 1, #f, my(p = f[i]);
    if (valuation(x, p) < 0, next);
    Fx = E.a1 * y - 3 * x^2 - 2 * E.a2 * x - E.a4;
    Fy = 2 * y + E.a1 * x + E.a3;
    if ((Fx == 0 || valuation(Fx, p) > 0) && (Fy == 0 || valuation(Fy, p) > 0), return(0)));
  1;
}

\\ smallest c >= 1 with [c]P in E_0 (all bad p), searched up to cmax; returns [c, cP]
c_e0mult(E, P, N, cmax) =
{
  for (c = 1, cmax, my(Q = ellmul(E, P, c)); if (c_ise0(E, Q, N), return([c, Q])));
  error("c_e0mult: not found");
}

\\ exponent bound for E(Q)/E_0(Q): lcm of the Tamagawa numbers c_p
c_tamlcm(E) =
{ my(f = factor(ellglobalred(E)[1])[, 1], c = 1);
  for (i = 1, #f, c = lcm(c, elllocalred(E, f[i])[4])); c; }

\\ 1 iff P + t is not in qE(Q) for every prime q <= qmax and every torsion point t
c_nodiv(E, P, qmax) =
{
  my(tp = s2_torspts(E));
  forprime (q = 2, qmax,
    for (i = 1, #tp, if (ellisdivisible(E, elladd(E, P, tp[i]), q), return(0))));
  1;
}

\\ minimal model of the quadratic twist by D, its conductor and a_1..a_M
c_twist(avec, D, M) =
{
  my(Et = ellminimalmodel(ellinit(elltwist(ellinit(avec), D))), gr = ellglobalred(Et));
  if (gr[2] != [1, 0, 0, 0], error("c_twist: not minimal"));
  [vector(5, i, Et[i]), gr[1], ellan(Et, M)];
}
