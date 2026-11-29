\\ sel10k_2part.gp -- per-curve data for the 2-part of the BSD formula,
\\ analytic rank 0 or 1 (used for 5000 <= N < 10000 by sel10k_2part.py).
\\ PARI/GP 2.19.1. Functions only; the driver calls s2_curve(avec, ran).
\\
\\ Output of s2_curve: a vector of named fields [name, value] (see end of file).
\\ Exact quantities: torsion, Tamagawa product, isogeny matrix, gcd of #E(F_p),
\\ ellrank on ellrankinit data whose cubic fields are certified by bnfcertify.
\\ The L-ratio is read from numerics only after an explicit denominator bound
\\ (see the draft BSD.R01.FORM.P2.SEL10K for the proof of each bound).

\\ gcd of p+1-a_p over the first cnt primes p = 1 mod N
s2_gcd_card(E, N, cnt) =
{
  my(g = 0, p = 1, k = 0);
  while (k < cnt, p += N; if (isprime(p), g = gcd(g, p + 1 - ellap(E, p)); k++));
  g;
}

\\ integral Bezout identity U*P + V*Q = D (D a non-zero integer); returns [U,V,D]
s2_bezout(P, Q) =
{
  my(r = gcdext(P, Q), U, V, d, den);
  d = r[3];
  if (poldegree(d) != 0 || d == 0, error("s2_bezout: not coprime"));
  U = r[1] / d; V = r[2] / d;
  den = lcm(denominator(content(U)), denominator(content(V)));
  U *= den; V *= den;
  if (U*P + V*Q != den, error("s2_bezout: identity check failed"));
  [U, V, den];
}
s2_norm1(U) = { my(v = Vec(U)); sum(i = 1, #v, abs(v[i])); }

\\ S with H(x(2Q)) >= H(x(Q))^4 / S for every Q in E(Q) with 2Q != 0 (model E)
s2_dupS(E) =
{
  my(b2 = E.b2, b4 = E.b4, b6 = E.b6, b8 = E.b8, P, Q, Pr, Qr, r1, r2, C1, C2);
  P  = x^4 - b4*x^2 - 2*b6*x - b8;
  Q  = 4*x^3 + b2*x^2 + 2*b4*x + b6;
  Pr = 1 - b4*x^2 - 2*b6*x^3 - b8*x^4;
  Qr = x*(4 + b2*x + 2*b4*x^2 + b6*x^3);
  r1 = s2_bezout(P, Q); r2 = s2_bezout(Pr, Qr);
  if (poldegree(r1[1]) > 3 || poldegree(r1[2]) > 3 || poldegree(r2[1]) > 3
      || poldegree(r2[2]) > 3, error("s2_dupS: degree"));
  C1 = s2_norm1(r1[1]) + s2_norm1(r1[2]);
  C2 = s2_norm1(r2[1]) + s2_norm1(r2[2]);
  max(C1 * abs(r2[3]), C2 * abs(r1[3]));
}

\\ all torsion points (including 0)
s2_torspts(E) =
{
  my(t = elltors(E), G = t[3], v = [[0]]);
  if (#G >= 1,
    v = vector(t[2][1], i, ellmul(E, G[1], i - 1)));
  if (#G == 2,
    my(w = List());
    for (j = 0, t[2][2] - 1, my(Q = ellmul(E, G[2], j));
      for (i = 1, #v, listput(w, elladd(E, v[i], Q))));
    v = Vec(w));
  v;
}

\\ lattice data: [Omega_1, Omega_2] with Lambda cap R = Z Omega_1, Lambda cap iR = Z i Omega_2
s2_periods(E) =
{
  my(w = E.omega, ninf = if (E.disc > 0, 2, 1));
  [abs(real(w[1])), abs(imag(w[2])) * if (ninf == 2, 1, 2)];
}

\\ round X; return [n, |X - n|]
s2_round(X) = { my(n = round(X)); [n, abs(X - n)]; }

\\ quantities at a given precision (fresh ellinit so that the periods are recomputed)
s2_L0(avec, M0, g, d) =
{ localprec(d); my(E = ellinit(avec)); s2_round(lfun(E, 1) * M0 * g / s2_periods(E)[1]); }
s2_Q1(avec, D, M0, g, d) =
{ localprec(d); my(E = ellinit(avec));
  s2_round(sqrt(-D) * lfun(elltwist(E, D), 1) / s2_periods(E)[2] * M0 * g); }
s2_L1(avec, P, B, d) =
{ localprec(d); my(E = ellinit(avec), ninf = if (E.disc > 0, 2, 1));
  s2_round(lfun(E, 1, 1) / (ninf * s2_periods(E)[1] * ellheight(E, P)) * B); }

\\ rank 0: L(E,1)/Omega_E = n/(ninf*M0*g) with n an integer (draft, Lemma R0)
s2_ratio0(E, M0, g, dig) =
{
  my(avec = vector(5, i, E[i]), ninf = if (E.disc > 0, 2, 1), a, b);
  a = s2_L0(avec, M0, g, dig); b = s2_L0(avec, M0, g, dig + 20);
  [a[1], b[1], max(a[2], b[2]), ninf * M0 * g];
}

\\ rank 1: twist datum. D < -4 odd fundamental, (D,N)=1, D square mod 4N;
\\ q1 = sqrt|D| L(E^D,1)/Omega_2, and q1*M0*g is an integer (draft, Lemma R1a)
s2_twist(E, N, M0, g, dig, Dmax) =
{
  my(avec = vector(5, i, E[i]), a, b);
  forstep (D = -7, -Dmax, -4,
    if (!isfundamental(D) || gcd(D, N) != 1 || !issquare(Mod(D, 4*N)), next);
    a = s2_Q1(avec, D, M0, g, dig);
    if (a[1] == 0 || a[2] > 10^(-20), next);
    b = s2_Q1(avec, D, M0, g, dig + 20);
    if (b[1] != a[1], next);
    return([D, a[1], max(a[2], b[2])]));
  [0, 0, 1.];
}

\\ main per-curve routine; ran in {0,1}
s2_curve(avec, ran) =
{
  my(E, gr, N, minimal, ninf, tors, T, tam, w, J, M0, g, Er, vb, ncub = 0, certok = 1,
     rk, r1, r2, s, ord2 = "", n0 = "", Bden = "", err = "", D = "", qn = "",
     logS = "", logM2 = "", dig = 60, Ppt = "", oddidx = "", t0 = getabstime(), res);
  E = ellinit(avec); avec = vector(5, i, E[i]); gr = ellglobalred(E); N = gr[1];
  minimal = (gr[2] == [1, 0, 0, 0]);
  if (!minimal, error("s2_curve: model not minimal"));
  ninf = if (E.disc > 0, 2, 1);
  tors = elltors(E); T = tors[1]; tam = gr[3]; w = ellrootno(E);  \\ tam: product of c_p, finite p
  J = ellisomat(E); M0 = lcm(Vec(J[2][, 1]));
  g = s2_gcd_card(E, N, 20);
  \\ 2-descent with certified class groups and units of the cubic fields
  Er = ellrankinit(E); vb = Er[3];
  for (k = 1, #vb,
    if (poldegree(vb[k].pol) == 3, ncub++;
      if (bnfcertify(vb[k]) != 1, certok = 0)));
  rk = ellrank(Er); r1 = rk[1]; r2 = rk[2]; s = rk[3];
  if (ran == 0,
    if (w != 1, error("s2_curve: root number"));
    res = s2_ratio0(E, M0, g, dig);
    if (res[1] != res[2] || res[3] > 10^(-30) || res[1] == 0,
      error("s2_curve: rank 0 rounding"));
    n0 = res[1]; Bden = res[4]; err = res[3];
    ord2 = valuation(n0 / Bden * T^2 / tam, 2));
  if (ran == 1,
    my(P, Q, tp, S, K, h, LS, a, b, B);
    if (w != -1, error("s2_curve: root number"));
    if (#rk[4] >= 1, P = rk[4][1], P = ellheegner(E));
    if (!ellisoncurve(E, P) || ellorder(E, P) != 0, error("s2_curve: point"));
    P = ellsaturation(E, [P], 50)[1];  \\ index of P now prime to every p < 50
    tp = s2_torspts(E);
    for (i = 1, #tp, if (ellisdivisible(E, elladd(E, P, tp[i]), 2),
      error("s2_curve: point 2-divisible")));
    oddidx = 1; Ppt = P;
    S = s2_dupS(E); logS = log(S) / log(10);
    K = floor(3 * exp(2) * 1.0001 * exp(2/3 * log(S))) + 2;
    h = ellheight(E, P);
    logM2 = ceil(log(K^2 * h) / log(10));
    dig = max(60, logM2 + 40);
    a = s2_twist(E, N, M0, g, 60, 2000);
    if (a[1] == 0, error("s2_curve: no twist"));
    D = a[1]; qn = a[2];
    B = 16 * M0 * abs(qn); Bden = B;
    LS = s2_L1(avec, P, B, dig); b = s2_L1(avec, P, B, dig + 20);
    if (LS[1] != b[1] || LS[1] == 0 || max(LS[2], b[2]) > 10^(-(logM2 + 20)),
      error("s2_curve: rank 1 rounding"));
    n0 = LS[1]; err = max(LS[2], b[2]);
    ord2 = valuation(n0 / B * T^2 / tam, 2));
  [["N", N], ["ninf", ninf], ["tors", T], ["tam", tam], ["root", w], ["M0", M0],
   ["g", g], ["ncubic", ncub], ["cubic_certified", certok], ["r1", r1], ["r2", r2],
   ["s", s], ["ord2_L", ord2], ["n0", n0], ["den", Bden],
   ["err_log10", if (err === "", "", if (err == 0, -999, floor(log(err) / log(10))))],
   ["twist_D", D], ["twist_int", qn], ["log10S", if (logS === "", "", round(logS))],
   ["log10M2", logM2], ["digits", dig], ["point", Ppt], ["odd_index", oddidx],
   ["ms", getabstime() - t0]];
}
