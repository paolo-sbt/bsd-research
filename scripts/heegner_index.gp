\\ heegner_index.gp - Heegner index of the optimal curve of each rank-1 isogeny class.
\\
\\ For E optimal of conductor N with a single generator G of E(Q)/torsion (database generator,
\\ saturated; see sat_ok in data/bsd_verification.csv), and a fundamental discriminant D < -4
\\ satisfying the Heegner hypothesis (gcd(D,2N) = 1, every p | N split in Q(sqrt D)), the
\\ Gross-Zagier formula in the normalisation used here reads
\\     L'(E,1) L(E^D,1) sqrt(|D|) / (area(E) * h(G)) = 4 * I^2,
\\ where h is PARI's ellheight, area(E) = omega_1 * Im(omega_2) for the Neron lattice, and
\\ I = [E(Q)/tors : Z y_K] is the Heegner index (Manin constant 1, unit group of K trivial).
\\ The left side is evaluated with lfun at 24 digits; I^2 must be an integer square, which is
\\ checked (|Q/4 - round| < 1e-9) and recorded.
\\ A prime p is kept in "bad_primes" when it divides I_D for EVERY discriminant D tried.
\\ Usage: echo 'N1=...;N2=...;OUT="file.part";' | cat - scripts/heegner_index.gp | gp -q -s 1500M
\\ Output: CSV, last line "#complete N1 N2". Items that fail or exceed the time limit are
\\ written with a status text (never dropped).

default(datadir, "data/external/data");
default(nbthreads, 1);
default(realprecision, 24);
HG_MAXD = 5;          \\ discriminants tried per curve
HG_TIME = 120000;     \\ ms per curve

hg_discs(N, k) =
{
  my(L = List(), D = -4, fa = factor(N)[, 1]~);
  while(#L < k && D > -20000,
    D--;
    if(!isfundamental(D) || gcd(D, 2*N) != 1, next);
    if(vecmin(apply(p -> kronecker(D, p), fa)) == 1, listput(L, D)));
  Vec(L);
}

hg_curve(lab, ainvs, G) =
{
  my(E = ellinit(ainvs), N = ellglobalred(E)[1], hG = ellheight(E, G), area, Ls, bad = 0, first = 1,
     Ds = hg_discs(N, HG_MAXD), best = 0, tried = List(), Q, I2, I, LD, F, dbest = 0, errmax = 0, st = "ok");
  if(#Ds == 0, return(Str(lab, ",", N, ",,,,,,no_heegner_discriminant")));
  area = abs(E.omega[1] * imag(E.omega[2]));
  Ls = lfun(lfuncreate(E), 1, 1);
  foreach(Ds, D,
    F = ellinit(elltwist(E, D));
    LD = lfun(lfuncreate(F), 1);
    if(abs(LD) < 1e-12, listput(tried, [D, 0]); next);      \\ L(E^D,1) = 0: unusable D
    Q = Ls * LD * sqrt(-D) / (area * hG) / 4;
    I2 = round(Q); 
    if(abs(Q - I2) > 1e-9 || !issquare(I2), listput(tried, [D, -1]); st = "nonintegral_square"; next);
    I = sqrtint(I2);
    listput(tried, [D, I]);
    bad = if(first, I, gcd(bad, I)); first = 0;
    if(best == 0 || I < best, best = I; dbest = D);
    if(I == 1, break));
  Str(lab, ",", N, ",", dbest, ",", best, ",", if(first, "", bad), ",\"", Vec(tried), "\",", if(first, "", factor(bad)[, 1]~) , ",", if(first, "no_valid_D", st));
}

hg_run(N1, N2, out) =
{
  my(F = fileopen(out, "w"));
  filewrite(F, "label,N,D_best,I_best,gcd_all_I,tried_D_I,primes_dividing_gcd,status");
  for(N = N1, N2,
    my(L = iferr(ellsearch(N), e, []));
    for(t = 1, #L,
      my(lab = L[t][1], s = Vec(lab), j = #s);
      while(j > 0 && Vecsmall(s[j])[1] >= 48 && Vecsmall(s[j])[1] <= 57, j--);
      if(eval(concat(s[j + 1 .. #s])) != 1, next);          \\ optimal curve of the class only
      if(#L[t][3] != 1, next);                              \\ rank-1 classes (one database generator)
      my(row = iferr(alarm(HG_TIME, hg_curve(lab, L[t][2], L[t][3][1])), e,
                     Str(lab, ",", N, ",,,,,,error: ", strjoin(strsplit(Str(errname(e)), ","), ";"))));
      filewrite(F, row)));
  filewrite(F, Str("#complete ", N1, " ", N2));
  fileclose(F);
}
