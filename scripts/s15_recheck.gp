\\ s15_recheck.gp - independent class-by-class recomputation for rank 0 classes, 5000 <= N < 10000.
\\
\\ Usage (from the folder that contains bsd-research/, one thread):
\\   gp -q -s 1G bsd-research/scripts/s15_recheck.gp   with the variables
\\   RC_IN (path of a file defining the vector rc_in) and RC_OUT (output path) set by the driver
\\   bsd-research/scripts/s15_recheck.py, which writes the input file and compares the output with the
\\   stored tables.
\\
\\ rc_in is a vector of [label, N, ainvs, den, cert, ainvs_lbcert, ainvs_descent, extra_primes] where ainvs are the a-invariants of curve 1 of the
\\ class, den = n_inf M0 g (the denominator bound of x = L(E,1)/Omega) and cert = 1 when the fields of the
\\ 2-division polynomial are to be certified with bnfcertify.
\\
\\ For every class one line of key=value fields separated by ';' is appended to RC_OUT. Nothing is read
\\ from the tables being checked, except ainvs (curve 1) and den. Everything else is recomputed:
\\   cond, minimal model, root number w, x = L(E,1)/(n_inf omega_1) to 40+ digits and the rational
\\   n/den nearest to it, torsion of every curve of the isogeny class, Tamagawa product, S_an, CM
\\   discriminant, the required prime set P_C, and for each p in P_C the hypotheses of the rules
\\   A1, B2, CM0, CM0-3 (p odd) and P2r0, P2r0e (p = 2).
\\ Identifier names avoid the PARI constants I and Pi.

default(realprecision, 60);

rc_mazur = [3,5,7,11,13,17,19,37,43,67,163];

\\ Frobenius certificate: a prime l < 400, l not dividing pN, with a_l^2-4l a non-square mod p
\\ (then the characteristic polynomial of Frob_l has no root in F_p, so E[p] is irreducible).
rc_frob(E1, N, p) =
{
  forprime(l = 2, 400,
    if(N % l == 0 || l == p, next);
    my(a = ellap(E1, l), d = Mod(a^2 - 4*l, p));
    if(d != 0 && !issquare(d), return(l)));
  0;
}

\\ certify the class groups of the fields of the irreducible factors of degree >= 2 of the
\\ 2-division polynomial; returns 1 (all certified), 0 (failure), -1 (not requested)
rc_cubic(E1, cert) =
{
  if(!cert, return(-1));
  my(f = elldivpol(E1, 2), F = factor(f)[,1], ok = 1);
  for(i = 1, #F,
    my(g = F[i], d = poldegree(g));
    if(d < 2, next);
    my(a = pollead(g), G = a^(d-1) * subst(g, x, x/a));
    G = polredbest(G);
    my(r = iferr(alarm(600, bnfcertify(bnfinit(G, 1))), er, -1));
    if(r != 1, ok = 0));
  ok;
}

rc_class(lab, N, ainv, den, cert, lbain, selain, extras) =
{
  my(E0, Em, gl, cond, w, ninf, Om, xv, n, xr, err, T0, cp, iso, M, degP, Ts, Pc, cmD, rk, r1, r2, s,
     ord2, res, Lcurves, tam, Nf, Pset, lst, minok);
  E0 = ellinit(ainv);
  if(#E0 == 0, return(Str("class=", lab, ";error=ellinit")));
  Em = ellminimalmodel(E0);
  minok = ([Em.a1, Em.a2, Em.a3, Em.a4, Em.a6] == ainv);
  gl = ellglobalred(Em);
  cond = gl[1]; cp = gl[3]; tam = gl[5];
  w = ellrootno(Em);
  ninf = if(Em.disc > 0, 2, 1);
  Om = ninf * Em.omega[1];
  xv = lfun(Em, 1) / Om;
  n = round(xv * den);
  err = abs(xv - n/den);
  xr = n / den;
  T0 = elltors(Em)[1];
  iso = ellisomat(Em, , 1);
  M = iso[2];
  Lcurves = iso[1];
  Ts = vector(#Lcurves, i, elltors(ellinit(Lcurves[i]))[1]);
  cmD = elliscm(Em);
  \\ rank-0 evidence: root number +1 and L(E,1) != 0 numerically
  \\ 2-descent
  rk = iferr(alarm(900, ellrank(Em)), er, [-1, -1, -1, []]);
  r1 = rk[1]; r2 = rk[2]; s = rk[3];
  ord2 = valuation(xr * T0^2 / cp, 2);
  \\ required prime set
  Pset = Set([2, 3]);
  Nf = factor(N);
  for(i = 1, #Nf~, Pset = setunion(Pset, Set([Nf[i,1]])));
  for(i = 1, #M, for(j = 1, #M, if(M[i,j] > 1, my(f = factor(M[i,j])[,1]); for(k = 1, #f, Pset = setunion(Pset, Set([f[k]]))))));
  if(numerator(xr) > 1, my(f = factor(numerator(xr))[,1]); for(k = 1, #f, Pset = setunion(Pset, Set([f[k]]))));
  if(denominator(xr) > 1, my(f = factor(denominator(xr))[,1]); for(k = 1, #f, Pset = setunion(Pset, Set([f[k]]))));
  if(cp > 1, my(f = factor(cp)[,1]); for(k = 1, #f, Pset = setunion(Pset, Set([f[k]]))));
  for(i = 1, #Ts, if(Ts[i] > 1, my(f = factor(Ts[i])[,1]); for(k = 1, #f, Pset = setunion(Pset, Set([f[k]])))));
  Pc = Pset;
  my(Pall = setunion(Pset, Set(extras)));
  \\ per prime data
  lst = "";
  for(i = 1, #Pall,
    my(p = Pall[i], red, ap, ord, irr, frb, ram, van, ub, A1, B2, CM0, CM03, rules = "");
    if(N % p != 0,
      red = "good"; ap = ellap(Em, p); ord = (ap % p != 0),
      my(lr = elllocalred(Em, p));
      if(lr[1] == 1,
        ap = ellap(Em, p); red = if(ap == 1, "mult_split", "mult_nonsplit"); ord = 1,
        red = "additive"; ap = 0; ord = 0));
    irr = 1;
    for(a = 1, #M, for(b = 1, #M, if(M[a,b] % p == 0, irr = 0)));
    frb = if(p > 2, rc_frob(Em, N, p), 0);
    ram = 0;
    for(k = 1, #Nf~, my(q = Nf[k,1]);
      if(q != p && Nf[k,2] == 1 && valuation(Em.disc, q) % p != 0, ram = 1));
    van = valuation(xr * T0^2 / cp, p);
    ub = valuation(xr / cp, p);
    if(p >= 3 && (red == "mult_split" || red == "mult_nonsplit" || (red == "good" && ord)) && irr && ram, rules = concat(rules, "A1,"));
    if(p >= 3 && (red != "additive") && irr && van == 0 && ub == 0 && n != 0, rules = concat(rules, "B2,"));
    if(cmD != 0 && p >= 5, rules = concat(rules, "CM0,"));
    if(cmD != 0 && p == 3 && !setsearch(Set([-3,-12,-27]), cmD), rules = concat(rules, "CM0-3,"));
    if(p == 2 && r1 == 0 && r2 == 0 && s == 0 && ord2 == 0, rules = concat(rules, "P2r0,"));
    if(p == 2 && r1 == 0 && r2 == 0 && s == 2 && ord2 == 2, rules = concat(rules, "P2r0e,"));
    lst = concat(lst, Str(p, ":", red, ":", ap, ":", ord, ":", irr, ":", frb, ":", ram, ":", van, ":", ub, ":", rules, ";;")));
  \\ Mazur primes outside P_C: irreducibility by Frobenius certificate
  my(gf = "");
  for(i = 1, #rc_mazur, my(p = rc_mazur[i]);
    if(setsearch(Pc, p), next);
    if(rc_frob(Em, N, p) == 0, gf = concat(gf, Str(p, ","))));
  my(cc = rc_cubic(Em, cert), same = 1, mm);
  foreach([lbain, selain], av, if(#av == 5, mm = ellminimalmodel(ellinit(av)); if([mm.a1, mm.a2, mm.a3, mm.a4, mm.a6] != ainv, same = 0), same = 0));
  Str("class=", lab, ";same=", same, ";cond=", cond, ";minok=", minok, ";w=", w, ";cm=", cmD, ";ninf=", ninf,
      ";x=", n, "/", den, ";xred=", numerator(xr), "/", denominator(xr), ";xerr=", if(err == 0, -99, round(log(err)/log(10))), ";xpos=", (xv > 10^(-8)),
      ";T0=", T0, ";Ts=", Str(Ts), ";cp=", cp, ";tam=", Str(tam), ";ncurves=", #Lcurves, ";r=", Str([r1, r2, s]), ";ord2=", ord2,
      ";Pc=", Str(Vec(Pc)), ";gf=", gf, ";cubic=", cc, ";primes=", lst);
}

rc_run() =
{
  my(t0 = getabstime());
  for(i = 1, #rc_in,
    my(c = rc_in[i], line);
    line = iferr(rc_class(c[1], c[2], c[3], c[4], c[5], c[6], c[7], c[8]), er, Str("class=", c[1], ";error=", errname(er)));
    write(RC_OUT, line));
  write(RC_OUT, "#done ", #rc_in);
}
