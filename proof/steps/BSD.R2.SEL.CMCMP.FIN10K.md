# BSD.R2.SEL.CMCMP.FIN10K — Certified bound ord L_p <= r_an for CM curves of conductor below 10^4 at the ordinary primes below 50

Method: exact computation (method 0 of the ledger entry). Certified coefficients of L_p(E_0,T)
from Mazur-Tate-Teitelbaum Riemann sums of the plus modular symbol, with the explicit congruence
a_i(L_p) == a_i(P_n) (mod p^{n-1}) for 0 <= i < p, using the GP routine `mtt_run` of
`bsd-research/scripts/padic_ub.py` unchanged, with its two run-time checks. The list of CM
classes is derived from first principles (twist enumeration with exact conductors), not read
from the database. The exclusions r_an <= 1 use the interval routines of
`bsd-research/scripts/zeven_cert.py` through `zeven_low.run_class`. Driver:
`bsd-research/scripts/cm_fin10k.py`. Outputs: `bsd-research/data/cm_fin10k/`.
No output of R15 or R17 is used.

Ledger steps used: BSD.MOD, BSD.R2.RAT.ZEVEN.ISO.

## Statement

For every elliptic curve E/Q with CM by the maximal order O_K of an imaginary quadratic field K,
conductor N_E < 10^4 and r_an(E) >= 2, and every prime p with 5 <= p < 50 of good ordinary
reduction for E: ord_{T=0} L_p(E,T) <= r_an(E). Here L_p(E,T) is the Mazur-Swinnerton-Dyer
p-adic L-function of the newform of E, as in BSD.R2.SEL.CMCMP.

More precisely, we prove:

(1) **List.** The Q-isogeny classes of conductor N < 10^4 that contain a curve with CM are exactly
189 classes. Each of them consists only of CM curves and contains a curve with CM by a maximal
order. Together they contain 462 curves.

(2) **Exclusion.** 185 of these classes have r_an <= 1, with certificates. The other four are
4761b, 8649b, 9248g and 9747f. Each of the four has root number w = +1, certified.

(3) **Bound.** For each of the four kept classes, take E_0 in the class with End(E_0) = O_K. Then
for every prime 5 <= p < 50 with p not dividing N and p split in K, the coefficient a_2 of T^2 in
L_p(E_0,T) is non-zero, with a certificate. This gives 21 pairs. Every other prime
5 <= p < 50 not dividing N has a_p = 0 for these curves, so it is not ordinary.

Consequence. Let E be as in the statement. By (1) and (2), E lies in one of the four kept
classes. For a kept class, w = +1, so (-1)^{r_an} = w and r_an >= 2. A good ordinary p in
[5, 50) is one of the 21 pairs by (3). L_p(E,T) is a non-zero constant times L_p(E_0,T) (see
"Reduction to one curve per class"). So ord_{T=0} L_p(E,T) <= 2 <= r_an(E).

## Reduction to one curve per class

Conductor, r_an and w are constant on a Q-isogeny class (BSD.R2.RAT.ZEVEN.ISO). So is the
newform (BSD.MOD and Faltings' isogeny theorem, as used in BSD.R2.RAT.ZEVEN.ISO). The
Mazur-Swinnerton-Dyer measure of E is built from the plus modular symbol of the newform,
normalized by a period of E. Two choices of curve in the class, or two non-zero rescalings of
the symbol, give p-adic L-functions that differ by a non-zero constant in Q_p^*. A non-zero
constant does not change ord_{T=0}. Changing the topological generator u of 1 + pZ_p replaces T
by (1+T)^c - 1 with c in Z_p^*, which does not change ord_{T=0} either.

## (1) The list of CM classes of conductor < 10^4

**Facts used.**
- (F1) An elliptic curve over Q with CM has j(E) in the 13 values
  {0, 1728, -3375, 8000, -32768, 54000, 287496, -884736, -12288000, 16581375, -884736000,
  -147197952000, -262537412640768000} (silverman1994, Appendix A, Section 3; class number one).
  End(E) = O_K exactly when the order discriminant D is fundamental. This holds for the nine
  values other than 54000, 287496, -12288000, 16581375 (cox1989, Theorem 7.30 and Section 12).
  This is the table `CM_J` / `FUNDAMENTAL` of `padic_ub.py`.
- (F2) Over Q, two curves with the same j are twists of each other. All curves with a given j
  are: y^2 = x^3 + B with B a sixth-power-free integer (j = 0); y^2 = x^3 + Ax with A a
  fourth-power-free integer (j = 1728); and the quadratic twists E_j^(d), d squarefree, of a
  fixed curve E_j for the other j (silverman2009, Proposition III.1.4(b) and Proposition X.5.4;
  locator to be confirmed in the citation review).
- (F3) An integral j gives potentially good reduction at every prime (silverman2009,
  Proposition VII.5.5). For a prime l >= 5 the conductor exponent is 0 for good reduction and 2
  for additive reduction, since the wild part vanishes for l >= 5 (silverman1994, Chapter IV,
  Section 10; locator to be confirmed in the citation review).

**Lemma 1.** Let E/Q have CM and conductor N < 10^4. Let S be the set of primes l >= 5 at which
E has bad reduction. Then the product of the primes in S is < 100.

Proof. By (F3), each l in S gives l^2 || N. So (prod_{l in S} l)^2 divides N < 10^4. QED.

**Lemma 2 (enumeration).** Every CM curve over Q of conductor < 10^4 is isomorphic over Q to one
of the following curves:
- (j = 0) y^2 = x^3 + B, B = s 2^a 3^b prod_{l | k} l^{e_l}, with s = +-1, 0 <= a, b <= 5,
  1 <= e_l <= 5, and k squarefree, prime to 6, k < 100;
- (j = 1728) y^2 = x^3 + Ax, A = s 2^a 3^b prod_{l | k} l^{e_l}, with s = +-1, 0 <= a, b <= 3,
  1 <= e_l <= 3, and k as above;
- (other j) E_j^(d) with E_j = ellinit(ellfromj(j)), d = s 2^a 3^b m k, s = +-1, a, b in {0,1},
  m a product of distinct primes >= 5 dividing N(E_j), and k squarefree, prime to 6 N(E_j),
  k < 100.

Proof. By (F1) and (F2), the curve is one of the given forms for some B, A or d. It remains to
show that the parameter has the stated shape.
j = 0: B is sixth-power-free, so a, b <= 5 and each exponent e_l <= 5. Let l >= 5 divide B. Then
Delta = -432 B^2 has 0 < v_l(Delta) = 2 v_l(B) <= 10 < 12. So the model is minimal at l and
the reduction is bad. c_4 = 0, so v_l(c_4) > 0 and the reduction is not multiplicative. So the
reduction is additive, and l is in S. By Lemma 1, the squarefree kernel k of the l >= 5 part
of B is < 100.
j = 1728: Delta = -64 A^3 and c_4 = -48 A. The same argument applies with v_l(Delta) = 3 v_l(A)
<= 9, and l | c_4.
Other j: let l >= 5 divide d with l not dividing N(E_j). Then E_j has good reduction at l, so
rho_{E_j} is unramified at l. If E_j^(d) also had good reduction at l, then rho_{E_j} (x) chi_d
would also be unramified at l. That forces chi_d to be unramified at l, which is false since l
divides the squarefree d. Multiplicative reduction is excluded because j is integral. So the
reduction is additive at l, l is in S, and Lemma 1 bounds k. The primes >= 5 dividing N(E_j)
are allowed in d without a bound. They form the factor m. The primes 2 and 3, and the sign,
appear with all their possible exponents. QED.

**Computation (mode `list`).** All 76456 parameters of Lemma 2 are run. For each, the conductor
is computed exactly with `ellglobalred` (Tate's algorithm), and curves with N <= 9999 are kept.
The global minimal model is taken with `ellminimalmodel`, and its j-invariant is checked to be
the intended value (`j_mismatch` is empty). Result: 462 distinct minimal models.

Comparison with `bsd-research/data/bsd_verification.csv` (the curve table from cremonadata and
ecdata for N <= 9999): the table has exactly 462 curves with j in the 13 values, and they are
the same 462 curves. Both inclusions are checked: `found_not_in_table = []` and
`table_not_found = []`. This is a cross-check only. Completeness comes from Lemma 2, not from
the database.

The curves fall into 189 table classes. For each class (`zeven_low.run_class`), every curve of
the class is checked to be Q-isomorphic (`ellisisom`) to a curve that `ellisomat(E_1,0,1)`
returns as Q-isogenous to the representative E_1 (`isog_ok = 1` for all 189 classes). So every
curve of a class has the L-function of E_1. All 189 classes consist only of curves with j in
the 13 values (`all_cm`). Each contains a curve with fundamental D (`maximal_order_curve`), as
BSD.R2.UB.ISOG(c) predicts. Distribution of the j-invariant of the first curve of each class:
j = 0: 106, 1728: 55, -3375: 9, -32768: 7, 8000: 6, -884736: 4, -884736000: 1,
-147197952000: 1. j = -262537412640768000 has minimal conductor 163^2 > 10^4.

Every isogeny class of conductor < 10^4 that contains a CM curve contains one of the 462 curves,
because all its curves are CM curves of conductor < 10^4. So the 189 classes are all of them.
This proves (1).

## (2) Exclusion r_an <= 1

For a class with representative E_1, conductor N, put c = 2 pi / sqrt(N),
F(y) = sum a_n exp(-c n y), and S0(t) = int_t^oo F(y) dy = sum_n a_n exp(-c n t)/(c n). Then
Lambda(1) = S0(t) + w S0(1/t) for every t > 0, by F(1/y) = w y^2 F(y) (functional equation,
BSD.MOD). Also Lambda'(1) = 2 sum_n a_n G_1(c n) when w = -1.

- Root number. w = -1 forces S0(6/5) = S0(5/6). w = +1 forces 2 S0(1) = S0(6/5) + S0(5/6). So an
  enclosure of D- = S0(6/5) - S0(5/6) that excludes 0 proves w = +1 (mode `w+`). An enclosure of
  D+ = 2 S0(1) - S0(6/5) - S0(5/6) that excludes 0 proves w = -1 (mode `w-`).
- w = +1: an enclosure of Lambda(1) = 2 S0(1) that excludes 0 gives L(E,1) != 0, so r_an = 0.
- w = -1: L(E,1) = 0. An enclosure of Lambda'(1) that excludes 0 gives L'(E,1) != 0, since
  Lambda'(1) = sqrt(N) (2 pi)^{-1} L'(E,1). So r_an = 1.

The enclosures are computed in interval arithmetic (mpmath iv, 320 bits). The truncation bounds
are explicit and are documented in the header of `bsd-research/scripts/zeven_cert.py`:
|a_n| <= d(n) sqrt(n) <= 2n, a geometric tail for n > M, and the j-series tail for G_1. The
constants g_i are enclosed there too.

Result (`data/cm_fin10k/list.json`, `classes.csv`): the root number is certified for all 189
classes, with 99 `w+` and 90 `w-`. It agrees with `ellrootno` in every case
(`w_pari_disagrees = []`). r_an <= 1 is certified for 185 classes: 95 with w = +1 (r_an = 0) and
90 with w = -1 (r_an = 1). The smallest certified |Lambda^(k)(1)| is 0.487. For 4761b, 8649b,
9248g and 9747f, w = +1 is certified, with D- in [2.13, 2.14], [2.35, 2.36], [2.31, 2.32] and
[2.25, 2.26]. Their Lambda(1) enclosures contain 0, with width < 10^-34. These four are kept.
Cross-check, not used: for all 95 certified w = +1 classes, the exact symbol
x^+([0]-[oo]) = L(E,1)/Omega^+ in `data/modsym_classes.csv` is non-zero. For the four kept
classes it is 0. The table's r_an agrees with every certificate (0 for `w+`, 1 for `w-`, and 2
for the kept classes). This proves (2).

## (3) Bound at the ordinary primes

**Ordinary primes.** The four kept classes have N = 4761 = 3^2 23^2, 8649 = 3^2 31^2,
9747 = 3^3 19^2 (all with D = -3), and 9248 = 2^5 17^2 (D = -4). E_0 is the first curve of the
class with fundamental D: 4761b1 [0,0,1,0,-6] (j = 0), 8649b1 [0,0,1,0,-8] (j = 0), 9747f1
[0,0,1,0,90] (j = 0), 9248g1 [0,0,0,-17,0] (j = 1728). In each case End(E_0) = O_K by (F1). For
each prime 5 <= p < 50 not dividing N, the script computes kronecker(D,p) and a_p. For the 27
non-split such primes, a_p = 0 (`nonsplit_good`), so p is not ordinary. For the 21 split ones,
a_p != 0 mod p, so p is good ordinary. The 21 pairs are:
4761b: p = 7, 13, 19, 31, 37, 43; 8649b: p = 7, 13, 19, 37, 43;
9747f: p = 7, 13, 31, 37, 43; 9248g: p = 5, 13, 29, 37, 41.

**The measure.** Let phi(r) = x^+([r] - [oo]), where x^+ is the plus symbol of
msfromell(E_0, 1), one curve per call (K1). Its values are in Q. mspathgens gives
Z[Gamma_0(N)]-generators of Div^0(P^1(Q)), and phi is Gamma_0(N)-invariant, so phi(Div^0) is the
Z-span of the generator values (`mseval(M,x)`). The script rescales x^+ by p^{scale} with
scale = -min v_p(generator values), so phi(Div^0) lies in Z_(p). For all 21 pairs, scale = 0.
alpha is the unit root of X^2 - a_p X + p in Z_p, and
mu(a + p^m Z_p) = alpha^{-m} phi(a/p^m) - alpha^{-m-1} phi(a/p^{m-1})
(mazurtateteitelbaum1986, Chapter I, Section 10; locator to be confirmed in the citation
review). mu is a Z_p-valued measure on Z_p^*. Its additivity is the T_p-eigen relation of the
eigensymbol, for p not dividing N. With u = 1 + p and <x> = u^{s(x)},
L_p(E_0,T) = int_{Z_p^*} (1+T)^{s(x)} dmu(x), up to a non-zero constant, and
a_i(L_p) = int binom(s(x), i) dmu.

**Lemma 3 (error bound).** For n >= 2 and 0 <= i < p, put
P_n(T) = sum_{a=1}^{p-1} sum_{j=0}^{p^{n-1}-1} mu(w(a) u^j (1 + p^n Z_p)) (1+T)^j,
where w is the Teichmuller character. Then a_i(L_p) == a_i(P_n) mod p^{n-1}.

Proof. Since p is odd, 1 + p^n Z_p = u^{p^{n-1} Z_p}. So on U = w(a) u^j (1 + p^n Z_p) we have
s(x) = j + p^{n-1} t(x) with t(x) in Z_p. By Vandermonde's identity,
binom(j + p^{n-1} t, i) - binom(j, i) = sum_{k=1}^{i} binom(j, i-k) binom(p^{n-1} t, k).
For 1 <= k < p, binom(p^{n-1} t, k) = (p^{n-1} t / k) binom(p^{n-1} t - 1, k - 1) has valuation
>= n - 1. So a_i(L_p) - a_i(P_n) = sum_U int_U [binom(s,i) - binom(j_U,i)] dmu is the integral of
a continuous function with values in p^{n-1} Z_p against a Z_p-valued measure. Hence it lies
in p^{n-1} Z_p. QED.

So v_p(a_i(P_n)) < n - 1 implies a_i(L_p) != 0 and ord_{T=0} L_p(E_0,T) <= i.

**Run-time checks** (`mtt_run`, at every level used; a failure would leave the pair
uncertified):
- the distribution relation sum_{k<p} mu(a + k p^{n-1} + p^n Z_p) = mu(a + p^{n-1} Z_p) for every
  a prime to p, mod p^{n-1};
- a_0(P_n) = (1 - 1/alpha)^2 phi(0) mod p^n.

Both checks passed for all 21 pairs (`checks_ok = 1`).

**Result (mode `bound CLASS`, `data/cm_fin10k/bound_<CLASS>.csv`, `summary.json`).** For each
pair, the level starts at n = 2 and is raised until some i <= 2 has v_p(a_i(P_n)) < n - 1.
Each line below gives p : n, a_2(P_n) mod p^{n-1}. In every case
(a_0, a_1) == (0, 0) mod p^{n-1}, and i = 2 is certified.

| class (E_0) | pairs p : n, a_2 mod p^{n-1} |
|---|---|
| 4761b (4761b1) | 7: 2, 3 mod 7; 13: 2, 3 mod 13; 19: 2, 5 mod 19; 31: 2, 25 mod 31; 37: 2, 12 mod 37; 43: 2, 42 mod 43 |
| 8649b (8649b1) | 7: 2, 3 mod 7; 13: 2, 2 mod 13; 19: 2, 16 mod 19; 37: 2, 36 mod 37; 43: 3, 1720 mod 43^2 (v_43 = 1 < 2) |
| 9747f (9747f1) | 7: 3, 42 mod 7^2 (v_7 = 1 < 2); 13: 2, 6 mod 13; 31: 2, 26 mod 31; 37: 2, 19 mod 37; 43: 2, 20 mod 43 |
| 9248g (9248g1) | 5: 2, 3 mod 5; 13: 2, 1 mod 13; 29: 2, 13 mod 29; 37: 2, 19 mod 37; 41: 2, 9 mod 41 |

The a_p values used are: 4761b: -5, -7, -8, -4, -11, -5; 8649b: -4, -5, -7, -11, -5; 9747f: -4,
-7, -7, -1, -13; 9248g: -4, -6, -4, -12, -8 (in the order of the primes above). `summary.json`
reports `n_pairs = 21`, `all_certified = true`, `uncertified = []` and
`nonsplit_ordinary = []`. This proves (3).

## Computation record

- Script `bsd-research/scripts/cm_fin10k.py` (new). It imports `padic_ub.py` (make_pari, CM_J,
  FUNDAMENTAL, load_classes, vp, GP routine mtt_run), `zeven_cert.py` and `zeven_low.py`
  unchanged. PARI/GP 2.19.1 via cypari2, nbthreads 1, stack 256 MB growing on demand (one
  automatic increase to 512 MB in msfromell). Below the K3 cap.
- Runs, from `bsd-research/`, each one process, direct (K19):
  `python3 scripts/cm_fin10k.py list` (6.1 s, peak RSS 0.49 GB);
  `python3 scripts/cm_fin10k.py bound 4761b` (1.0 s), `bound 8649b` (9.1 s),
  `bound 9747f` (5.5 s), `bound 9248g` (4.1 s); `python3 scripts/cm_fin10k.py summary`.
  Every output is written as .part and renamed (K17).
- Outputs: `data/cm_fin10k/curves.csv` (462 curves with label, j, D, twist parameter),
  `classes.csv` (189 classes: certificates, enclosures, isogeny check, j list, modsym
  cross-check), `list.json`, `bound_4761b.csv`, `bound_8649b.csv`, `bound_9747f.csv`,
  `bound_9248g.csv` (split pairs and non-split good primes), `summary.json`.
- Not done: an independent cross-check with PARI's overconvergent symbols (method 1 of the
  entry). `mspadicinit` for 9248g1 at p = 5, n = 3 overflowed a 3 GB stack. It was not retried
  (K8). The proof does not use it. The consistency observation (a_0, a_1) == (0, 0) mod p^{n-1},
  expected when r_an = 2, is recorded but not used.

## Citations

silverman1994 (Appendix A, Section 3; Chapter IV, Section 10), silverman2009 (Propositions
III.1.4(b), VII.5.5, X.5.4), cox1989 (Theorem 7.30, Section 12), mazurtateteitelbaum1986
(Chapter I), cremona1997 (modular symbols, for the cross-check data), cremonadata, ecdata,
pari2026 (msfromell, mseval, mspathgens, ellglobalred, ellminimalmodel, ellisomat, ellisisom),
mpmath (interval arithmetic). The locators marked "to be confirmed" go to the citation review.
