\\ lbcert.gp - per isogeny class certificate for "rank E(Q) >= r_an(E)" (Proposition A3 form).
\\
\\ For one curve E of each isogeny class of Cremona's tables (PARI elldata, ellsearch) with
\\ conductor in [N1, N2], write one CSV row:
\\   (a) an interval [lo, hi] containing Lambda^(j)(E,1), Lambda(s) = N^(s/2) (2 pi)^(-s) Gamma(s) L(E,s),
\\       computed in exact rational arithmetic (outward dyadic rounding, explicit tail bounds);
\\       j is the least integer of the parity of the root number for which 0 is not in [lo, hi]
\\       (j = 0 or 1 first, then j + 2, ... up to JMAX);
\\   (b) when j >= 2: whether the database generators P_1..P_k are certified independent modulo
\\       torsion by reduction modulo primes (F_2-characters of E(F_p)/2E(F_p), see lbc_indep).
\\ Formula used (Mellin transform and functional equation Lambda(s) = w Lambda(2-s)):
\\   Lambda^(j)(1) = (1 + w (-1)^j) sum_{n>=1} a_n I_j(n h),  h = 2 pi / sqrt(N),
\\   I_j(x) = int_1^oo e^(-x t) (log t)^j dt
\\          = (1/x) sum_m C(j,m) Gamma^(m)(1) (-log x)^(j-m) + (-1)^(j+1) j! sum_k (-x)^k / (k! (k+1)^(j+1)),
\\   0 <= I_j(x) <= j! e^(-x) / x^(j+1),  |a_n| <= d(n) sqrt(n) <= 2 n.
\\ Usage: gp -q -s 1G scripts/lbcert.gp with N1, N2, OUT set by the caller, e.g.
\\   echo 'N1=10000;N2=10099;OUT="x.csv";' | cat - scripts/lbcert.gp | gp -q
\\ (scripts/lbcert_block.sh does this per block and moves OUT.part into place).

default(datadir, "data/external/data");
LBP = 224;                       \\ working precision, bits (dyadic grid 2^-LBP)
LBS = 2^LBP;
JMAX = 4;
XCUT = 24;                       \\ truncation: terms with n h <= XCUT + h kept

\\ ---------- interval arithmetic on exact rationals, outward rounding to the grid ----------
rdn(x) = floor(x * LBS) / LBS;
rup(x) = ceil(x * LBS) / LBS;
iv(a, b) = [rdn(a), rup(b)];
ipt(a) = [a, a];                             \\ exact point (no rounding)
iadd(u, v) = [rdn(u[1] + v[1]), rup(u[2] + v[2])];
ineg(u) = [-u[2], -u[1]];
isub(u, v) = iadd(u, ineg(v));
imul(u, v) = my(c = [u[1]*v[1], u[1]*v[2], u[2]*v[1], u[2]*v[2]]); [rdn(vecmin(c)), rup(vecmax(c))];
iscal(c, u) = if(c >= 0, [rdn(c*u[1]), rup(c*u[2])], [rdn(c*u[2]), rup(c*u[1])]);
ipow(u, e) = my(r = ipt(1)); for(i = 1, e, r = imul(r, u)); r;
iinv(u) = if(u[1] <= 0 && u[2] >= 0, error("iinv: 0 in interval"), [rdn(1/u[2]), rup(1/u[1])]);
icontains0(u) = (u[1] <= 0 && u[2] >= 0);

\\ atanh(z) for rational 0 <= z <= 1/3: partial sum (lower bound) plus remainder bound
iatanh(z) =
{
  my(s = 0, t = z, z2 = z^2, k = 0, K);
  K = ceil((LBP + 20) / (2 * log(3) / log(2))) + 2;
  for(k = 0, K, s += t / (2*k + 1); t *= z2);
  \\ remainder sum_{k>K} z^(2k+1)/(2k+1) <= z^(2K+3) / ((2K+3)(1 - z^2)); t = z^(2K+3)
  [rdn(s), rup(s + t / ((2*K + 3) * (1 - z2)))];
}
LOG2 = iscal(2, iatanh(1/3));
\\ log q for rational q > 0
ilog(q) =
{
  my(m, r);
  if(q <= 0, error("ilog"));
  if(q < 1, return(ineg(ilog(1/q))));
  m = logint(floor(q), 2);
  r = q / 2^m;                               \\ 1 <= r < 2
  iadd(iscal(m, LOG2), iscal(2, iatanh((r - 1) / (r + 1))));
}
\\ pi by Machin: pi = 16 atan(1/5) - 4 atan(1/239); alternating series with decreasing terms
iatan_inv(m) =
{
  my(s = 0, K = ceil((LBP + 20) / (2 * log(m) / log(2))) + 2, a, b);
  for(k = 0, K, s += (-1)^k / ((2*k + 1) * m^(2*k + 1)));
  \\ K+1 terms summed; the next term has sign (-1)^(K+1)
  a = s; b = s + (-1)^(K + 1) / ((2*K + 3) * m^(2*K + 3));
  [rdn(min(a, b)), rup(max(a, b))];
}
IPI = isub(iscal(16, iatan_inv(5)), iscal(4, iatan_inv(239)));
\\ zeta(3) by Apery's series (5/2) sum_{k>=1} (-1)^(k+1) / (k^3 binom(2k,k)), alternating, decreasing
izeta3() =
{
  my(s = 0, K = ceil((LBP + 20) / 2) + 2, a, b);
  for(k = 1, K, s += (-1)^(k + 1) / (k^3 * binomial(2*k, k)));
  a = s; b = s + (-1)^K / ((K + 1)^3 * binomial(2*K + 2, K + 1));
  [rdn(5/2 * min(a, b)), rup(5/2 * max(a, b))];
}
IZ3 = izeta3();
\\ Euler's constant: gamma = H_n - log n - 1/(2n) + sum_{k=1}^m B_2k / (2k n^2k) + R,
\\ |R| <= |B_(2m+2)| / ((2m+2) n^(2m+2))   (Euler-Maclaurin for sum 1/k)
ieuler() =
{
  my(n = 128, m = 40, s, R);
  s = sum(k = 1, n, 1/k) - 1/(2*n) + sum(k = 1, m, bernfrac(2*k) / (2*k * n^(2*k)));
  R = abs(bernfrac(2*m + 2)) / ((2*m + 2) * n^(2*m + 2));
  isub(iv(s - R, s + R), ilog(n));
}
IGAM = ieuler();
\\ Gamma^(m)(1), m = 0..4, from log Gamma(1+e) = -gamma e + sum_{k>=2} (-1)^k zeta(k) e^k / k
igammaderivs() =
{
  my(c1, c2, c3, c4, p2, z2, z4, e1, e2, e3, e4);
  p2 = imul(IPI, IPI);
  z2 = iscal(1/6, p2); z4 = iscal(1/90, imul(p2, p2));
  c1 = ineg(IGAM); c2 = iscal(1/2, z2); c3 = iscal(-1/3, IZ3); c4 = iscal(1/4, z4);
  e1 = c1;
  e2 = iadd(c2, iscal(1/2, imul(c1, c1)));
  e3 = iadd(iadd(c3, imul(c1, c2)), iscal(1/6, ipow(c1, 3)));
  e4 = iadd(iadd(iadd(c4, imul(c1, c3)), iscal(1/2, imul(c2, c2))),
            iadd(iscal(1/2, imul(imul(c1, c1), c2)), iscal(1/24, ipow(c1, 4))));
  [ipt(1), e1, iscal(2, e2), iscal(6, e3), iscal(24, e4)];
}
GD = igammaderivs();               \\ GD[m+1] contains Gamma^(m)(1)
L2PI = [ilog(2 * IPI[1])[1], ilog(2 * IPI[2])[2]];   \\ contains log(2 pi)

\\ ---------- tables of (log n)^i / n, i = 0..JMAX, scaled by LBS (integers, outward) ----------
LBMAXN0 = if(type(LBMAXN) == "t_INT", LBMAXN, 500000);   \\ largest conductor handled (caller may set LBMAXN)
MMAX = ceil((XCUT + 1) * sqrtint(LBMAXN0) / 6) + 10;
LOGP = Map();
forprime(p = 2, MMAX, mapput(LOGP, p, ilog(p)));
LLO = vector(MMAX); LHI = vector(MMAX);      \\ LBS * log n, lower / upper integers
{
  for(n = 1, MMAX,
    my(f = factor(n), lo = 0, hi = 0, u);
    for(i = 1, #f~, u = mapget(LOGP, f[i,1]); lo += f[i,2] * u[1]; hi += f[i,2] * u[2]);
    LLO[n] = floor(lo * LBS); LHI[n] = ceil(hi * LBS));
}
QLO = vector(JMAX + 1); QHI = vector(JMAX + 1);
{
  for(i = 0, JMAX,
    QLO[i+1] = vectorv(MMAX, n, floor(LLO[n]^i / (LBS^(i-1) * n)));
    QHI[i+1] = vectorv(MMAX, n, ceil(LHI[n]^i / (LBS^(i-1) * n))));
}

\\ ---------- per conductor data ----------
\\ returns [hiv, loghiv, M, xmaxup]
lbc_cond(N) =
{
  my(r = sqrtint(N * LBS^2), sq, h, lh, M);
  sq = [r / LBS, (r + 1) / LBS];                \\ contains sqrt(N)
  h = [rdn(2 * IPI[1] / sq[2]), rup(2 * IPI[2] / sq[1])];
  my(lN = ilog(N));
  lh = [L2PI[1] - lN[2] / 2, L2PI[2] - lN[1] / 2];
  lh = [rdn(lh[1]), rup(lh[2])];
  M = ceil(XCUT / h[1]);
  if(M > MMAX, error("M > MMAX"));
  [h, lh, M, M * h[2]];
}

\\ interval for Lambda^(j)(E,1) given an = ellan(E, M) and S = [S_0..S_K] (S_k = sum a_n n^k)
lbc_lambda(j, w, an, S, cd, asum) =
{
  my(h = cd[1], lh = cd[2], M = cd[3], xmax = cd[4], K = #S - 1, A, beta, first, tsum, lo, hi,
     apos, aneg, terr, tail, c, tot, f);
  if(1 + w * (-1)^j == 0, return([0, 0]));
  apos = (an + abs(an)) / 2; aneg = (an - abs(an)) / 2;
  \\ A_i = sum_n a_n (log n)^i / n
  A = vector(j + 1, i, [ (apos * QLO[i][1..M] + aneg * QHI[i][1..M]) / LBS,
                         (apos * QHI[i][1..M] + aneg * QLO[i][1..M]) / LBS ]);
  \\ (1/x) P_j(log x), log x = log n + log h: coefficient of (log n)^i
  first = ipt(0);
  for(i = 0, j,
    beta = ipt(0);
    for(m = 0, j - i,
      beta = iadd(beta, iscal(binomial(j, m) * (-1)^(j - m) * binomial(j - m, i),
                              imul(GD[m + 1], ipow(lh, j - m - i)))));
    first = iadd(first, imul(beta, A[i + 1])));
  first = imul(first, iinv(h));
  \\ sum_n a_n sum_{k<=K} (-n h)^k / (k! (k+1)^(j+1)) = sum_k s_k h^k / (k! (k+1)^(j+1)),
  \\ s_k = (-1)^k S_k; coefficient bounds from lbc_coef (h in [h_lo, h_hi], monotone in h)
  c = lbc_coef(cd, j, K);
  my(sv = vector(K + 1, k, (-1)^(k - 1) * S[k]), spos, sneg);
  spos = (sv + abs(sv)) / 2; sneg = (sv - abs(sv)) / 2;
  lo = (spos * c[1] + sneg * c[2]) / c[3];
  hi = (spos * c[2] + sneg * c[1]) / c[3];
  tsum = iscal((-1)^(j + 1) * j!, [rdn(lo), rup(hi)]);
  \\ series truncation: j! * asum * 2 xmax^(K+1) / (K+1)!   (K + 2 >= 2 xmax)
  terr = j! * asum * 2 * xmax^(K + 1) / (K + 1)!;
  \\ tail n > M: 4 j! h^-(j+2) M^-j e^-XCUT, e^-1 < 36788/100000
  tail = 4 * j! / (h[1]^(j + 2) * M^j) * (36788/100000)^XCUT;
  tot = iadd(first, tsum);
  tot = [rdn(tot[1] - terr - tail), rup(tot[2] + terr + tail)];
  f = 1 + w * (-1)^j;
  iscal(f, tot);
}

\\ integer columns floor / ceil of 2^Q h_lo^k / (k! (k+1)^(j+1)) and of 2^Q h_hi^k / (...),
\\ k = 0..K, cached per conductor and j; returns [lower col, upper col, 2^Q]
LBC_CACHE = Map();
lbc_coef(cd, j, K) =
{
  my(key = [cd[1], j, K], Q, D, lo, hi);
  if(mapisdefined(LBC_CACHE, key), return(mapget(LBC_CACHE, key)));
  Q = 2^(ceil(K * log(cd[3] + 1) / log(2)) + LBP);
  lo = vectorv(K + 1, k, floor(Q * cd[1][1]^(k - 1) / ((k - 1)! * k^(j + 1))));
  hi = vectorv(K + 1, k, ceil(Q * cd[1][2]^(k - 1) / ((k - 1)! * k^(j + 1))));
  if(#LBC_CACHE > 40, LBC_CACHE = Map());
  mapput(LBC_CACHE, key, [lo, hi, Q]);
  [lo, hi, Q];
}

\\ series length K for given xmax and asum
lbc_K(xmax, asum, j) =
{
  my(K = ceil(2 * xmax));
  while(j! * asum * 2 * xmax^(K + 1) / (K + 1)! > 2^-40, K++);
  K;
}

\\ ---------- independence modulo torsion by F_2-characters of E(F_p)/2E(F_p) ----------
\\ For odd p of good reduction not dividing the denominators of the points:
\\  - E(F_p)[2] of order 2 (one root of the 2-division cubic mod p): chi(Q) = [(n_p/2) Q != O];
\\  - E(F_p)[2] of order 4 (three roots e1,e2,e3): chi_i(Q) = class of x(Q) - e_i in F_p*/F_p*^2,
\\    i = 1, 2 (x(Q) = e_i replaced by (e_i - e_j)(e_i - e_k)); O maps to 0.
\\ Each chi is a homomorphism E(Q) -> F_2. Return [ok, primes used].
lbc_chi_vals(E, pts, p) =
{
  my(f, rts, Ep, np, out);
  f = Pol([4, E.b2, 2 * E.b4, E.b6]);
  rts = polrootsmod(f, p);
  if(#rts == 0, return([]));
  if(#rts == 1,
    Ep = ellinit(E, p); np = ellcard(Ep);
    out = vector(#pts, i, my(Q = pts[i]);
      if(Q == [0], 0, my(R = ellmul(Ep, [Mod(Q[1], p), Mod(Q[2], p)], np / 2)); if(R == [0], 0, 1)));
    return([out]));
  if(#rts == 3,
    my(res = vector(2));
    for(i = 1, 2,
      res[i] = vector(#pts, t, my(Q = pts[t], v);
        if(Q == [0], 0,
          v = Mod(Q[1], p) - rts[i];
          if(v == 0, v = prod(l = 1, 3, if(l == i, 1, rts[i] - rts[l])));
          if(kronecker(lift(v), p) == 1, 0, 1))));
    return(res));
  error("lbc_chi_vals: unexpected root count");
}
lbc_indep(E, N, gens, tgens) =
{
  my(pts = concat(gens, tgens), k = #gens, rows = List(), used = List(), d = 1, p = 2, mat, rk, rt, tries = 0);
  if(k == 0, return([1, []]));
  for(i = 1, #pts, d = lcm(d, denominator(pts[i][1])));
  while(tries < 400,
    p = nextprime(p + 1); tries++;
    if(N % p == 0 || d % p == 0, next);
    my(ch = lbc_chi_vals(E, pts, p));
    if(#ch == 0, next);
    for(i = 1, #ch, listput(rows, ch[i])); listput(used, p);
    mat = Mod(matconcat(Vec(rows)~), 2);       \\ rows: characters, columns: points
    rk = matrank(mat);
    rt = if(#tgens, matrank(mat[, k + 1 .. #pts]), 0);
    if(rk == k + rt, return([1, Vec(used)])));
  [0, Vec(used)];
}

\\ ---------- main loop ----------
\\ decimal string of floor (up = 0) or ceil (up = 1) of x on the grid 10^-12 (exact)
lbc_fmt(x, up) =
{
  my(t = if(up, ceil(x * 10^12), floor(x * 10^12)), sg = "", q, r);
  if(t < 0, sg = "-"; t = -t);
  q = t \ 10^12; r = t % 10^12;
  r = Str(r); while(#r < 12, r = Str("0", r));
  Str(sg, q, ".", r);
}
\\ one class: row string (curve Lt = [label, ainvs, gens] from ellsearch(N), cd = lbc_cond(N))
lbc_class(N, Lt, cls, cd) =
{
  my(lab = Lt[1], E, w, an, asum, S, K, B, j, ival = [0, 0], ok = 0, k, ind = [0, []], tg, st = "ok");
  E = ellinit(Lt[2]);
  if(ellglobalred(E)[1] != N, st = "conductor_mismatch");
  w = ellrootno(E);
  an = ellan(E, cd[3]);
  asum = vecsum(abs(an));
  K = lbc_K(cd[4], asum, JMAX);
  S = vector(K + 1);
  B = Pol(Vecrev(concat(0, an)), 'y);
  for(kk = 0, K, S[kk + 1] = subst(B, 'y, 1); B = 'y * deriv(B, 'y));
  j = if(w == 1, 0, 1);
  while(j <= JMAX,
    ival = lbc_lambda(j, w, an, S, cd, asum);
    if(!icontains0(ival), ok = 1; break);
    j += 2);
  k = #Lt[3];
  tg = elltors(E);
  if(ok && j >= 2, ind = lbc_indep(E, N, Lt[3], tg[3]));
  if(st == "ok" && !ok, st = "no_nonzero_derivative_found");
  if(st == "ok" && j >= 2 && (!ind[1] || k < j), st = "points_insufficient");
  Str(N, ",", cls, ",", lab, ",\"", Lt[2], "\",", w, ",", j, ",",
      lbc_fmt(ival[1], 0), ",", lbc_fmt(ival[2], 1), ",", ok, ",", k, ",", ind[1], ",\"",
      ind[2], "\",", tg[1], ",", st);
}

lbc_run(N1, N2, out) =
{
  my(F = fileopen(out, "w"));
  filewrite(F, "conductor,class,curve,ainvs,w,j,lo,hi,certified_nonzero,k_points,indep,witness_primes,ntors,status");
  for(N = N1, N2,
    my(L = iferr(ellsearch(N), e, []), seen = Map(), cd = 0, cls, row);
    for(t = 1, #L,
      cls = Vec(L[t][1]);
      while(#cls && Vecsmall(cls[#cls])[1] >= 48 && Vecsmall(cls[#cls])[1] <= 57, cls = cls[1 .. #cls - 1]);
      cls = concat(cls);
      if(mapisdefined(seen, cls), next);
      mapput(seen, cls, 1);
      if(cd == 0, cd = lbc_cond(N));
      row = iferr(lbc_class(N, L[t], cls, cd), e,
                  Str(N, ",", cls, ",", L[t][1], ",\"", L[t][2], "\",,,,,0,,0,\"\",,error: ",
                      strjoin(strsplit(Str(errname(e)), ","), ";")));
      filewrite(F, row)));
  filewrite(F, Str("#complete ", N1, " ", N2));
  fileclose(F);
}
