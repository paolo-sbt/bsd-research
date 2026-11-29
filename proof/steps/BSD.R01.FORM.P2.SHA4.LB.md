# BSD.R01.FORM.P2.SHA4.LB — Sha(E0)[2^inf] = (Z/2^k)^2 with k >= 2 for the 14 classes

Method: computation (PARI/GP 2.19.1): one recorded run of `ellrank` on `ellrankinit` data for
each of the 14 curves, after `bnfcertify` of every cubic number field in that data; a rigorous
evaluation of L(E0,1) != 0 by a rapidly convergent series with explicit tail bounds; then the
structure of the finite group Sha(E0) under the Cassels–Tate pairing.

## Statement

For each of the 14 isogeny classes X in {5117c, 5302j, 5335a, 5854a, 6124a, 6358f, 8092j, 8954e,
9024bd, 9266a, 9386j, 9585c, 9747d, 9882g} (Cremona labels), with E0 = X1 its Cremona curve
number 1: Sha(E0/Q)[2^inf] is isomorphic to (Z/2^k)^2 for some integer k >= 2; in particular
Sha(E0/Q)[2] = (Z/2)^2, Sha(E0/Q)[2] = 2 Sha(E0/Q)[4] and #Sha(E0/Q)[2^inf] >= 16.

Hypotheses / inputs: the a-invariants of E0 are those of Cremona's table
bsd-research/data/external/ecdata/allbsd.00000-09999 [cremonadata] (copied into the script, see
the table below). No unproven conjecture is used. The computation is trusted modulo the
correctness of the PARI/GP 2.19.1 implementation [pari2026] (as for every computation in this
ledger); no GRH-conditional output is used (Step 2).

## Ledger steps used (both PROVEN)

* BSD.MOD: E0 is modular: there is a weight-2 newform f of level N = N(E0) on Gamma_0(N) with
  L(E0,s) = L(f,s); L(E0,s) has an analytic continuation.
* BSD.R01.RANK: for every E/Q with r_an(E) <= 1, rank E(Q) = r_an(E) and Sha(E/Q) is finite.

## Cited results (exact wording as read)

* **(AL) [atkinlehner1970, Theorem 3, p. 147, and (5.4), p. 149]** (as recorded in the BibTeX
  note): a newform on Gamma_0(N) is an eigenform of the Fricke involution W_N with eigenvalue +1
  or -1. Concretely, f(-1/(Nz)) = c z^2 f(z) for a constant c. (Whatever the normalisation of the
  slash operator, c is forced: substituting z -> -1/(Nz) twice gives f(z) = (c^2/N^2) f(z), so
  c = N eta with eta in {+1, -1}.)
* **(H) Hasse bound [silverman2009, Theorem V.1.1]** (locator as recorded in other drafts of this
  ledger; the book was not re-read): for p of good reduction, |a_p| <= 2 sqrt(p).
* **(SEL) Selmer sequence [silverman2009, Theorem X.4.2(a)]**: 0 -> E(Q)/2E(Q) -> Sel_2(E/Q)
  -> Sha(E/Q)[2] -> 0 is exact. Hence, with C = dim_F2 Sel_2, T = dim_F2 E(Q)[2], R = rank E(Q)
  and S = dim_F2 Sha[2]: C = T + R + S (dim E(Q)/2E(Q) = R + T by Mordell–Weil).
* **(CT-a) [milne2006adt, Chapter I, Theorem 6.13(a), p. 82]** (read in the electronic second
  edition, printed page 82): "The left and right kernels of the canonical pairing
  Sha^1(K,A)(m) x Sha^1(K,A^t)(m) -> Q/Z are the divisible subgroups" of the two groups (m a
  prime; here K = Q, A = E0, m = 2). If Sha(E0)(2) is finite, its divisible subgroup is 0, so the
  pairing on Sha(E0)(2) is nondegenerate.
* **(CT-b) [milne2006adt, Chapter I, Remark 6.11, pp. 80–81]** (read, printed pages 80–81):
  Remark 6.11 gives the geometric description of the pairing, "which in the case of elliptic
  curves reduces to the original definition of Cassels 1962, §3", and states: "if Sha(K,A) is
  mapped to Sha(K,A^t) by means of a polarization defined by a K-rational divisor, then the
  pairing on Sha(K,A) is alternating" (proof given there), leaving to the reader the check that
  this pairing agrees with that of (6.9) (footnote 16 refers to Gonzalez-Aviles 2003 for a proof of
  the agreement and to Poonen–Stoll 1999; neither is in refs.bib and neither was read). For an
  elliptic curve the principal polarization E -> E^t, P -> class of (P) - (O), is defined by the
  Q-rational divisor (O); so the Cassels–Tate pairing on Sha(E0) is alternating. Footnote 17
  warns that the pairing is not alternating for every polarized abelian variety; the case used
  here (elliptic curves, divisor (O)) is the one covered by the Remark.
* **(PARI-rank) [pari2026, manual entry `ellrank`, "Technical explanation"]** (read from the
  gp 2.19.1 online help, `??ellrank`): the output is [r_1, r_2, s, L]; "The algorithm computes
  unconditionally three quantities: the rank C of the 2-Selmer group; the rank T of the
  2-torsion subgroup; the (even) rank s of G[2]/2G[4]; then r_2 is defined by r_2 = C - T - s",
  where G is the Tate–Shafarevich group; and "C = T + R + S", R = rank E(Q), S = rank of G[2].
* **(PARI-cert) [pari2026, manual entry `bnfcertify`]** (read from `??bnfcertify`): for bnf
  output by bnfinit containing the fundamental units, bnfcertify(bnf) checks whether the result
  is correct, "i.e. whether it is possible to remove the assumption of the Generalized Riemann
  Hypothesis. It is correct if and only if the answer is 1."
* **(PARI-src) Source of `ellrank`** [pari2026]: src/basemath/ellrank.c of PARI 2.19.1, read in
  the Debian source package pari 2.19.1-1 (sources.debian.org/src/pari/2.19.1-1/). See Step 2.

## Proof

Fix one of the 14 curves E0, of conductor N. All numbers quoted are from the recorded run
(Artifacts).

### Step 1: L(E0,1) != 0, hence rank E0(Q) = 0 and Sha(E0) is finite

Let f = sum a_n q^n be the newform of BSD.MOD (a_n = a_n(E0) in Z) and F(t) = f(it/sqrt(N))
= sum_n a_n exp(-2 pi n t/sqrt(N)) for t > 0.

(a) *Coefficient bound.* For p of good reduction |a_p| <= 2 sqrt(p) (H), so
a_{p^k} = sum_{i=0}^k alpha^i beta^(k-i) with |alpha| = |beta| = sqrt(p) (Euler factor
(1 - alpha p^-s)(1 - beta p^-s)) and |a_{p^k}| <= (k+1) p^(k/2); for p | N, a_{p^k} = a_p^k with
|a_p| <= 1. By multiplicativity |a_n| <= d(n) sqrt(n) <= 2n (divisors pair as d <-> n/d, one of
each pair is <= sqrt(n), so d(n) <= 2 sqrt(n)).

(b) *Fricke relation.* By (AL), f(-1/(Nz)) = eta N z^2 f(z), eta = +-1. With z = it/sqrt(N):
-1/(Nz) = i/(t sqrt(N)) and N z^2 = -t^2, so F(1/t) = -eta t^2 F(t) for all t > 0. At t = 1:
F(1) = -eta F(1). **If F(1) != 0 then eta = -1** and F(1/t) = t^2 F(t).

(c) *Integral formula.* For Re s > 2, termwise integration (justified by (a)) gives
N^(s/2) (2 pi)^(-s) Gamma(s) L(f,s) = int_0^inf F(t) t^(s-1) dt. F decays exponentially as
t -> inf, and as t -> 0 by (b) (F(t) = -eta t^(-2) F(1/t)), so the right side is entire and is the
continuation; at s = 1: (sqrt(N)/(2 pi)) L(E0,1) = int_0^inf F(t) dt. Split at t = 1 and substitute
t = 1/u in int_0^1: int_0^1 F(t) dt = int_1^inf F(1/u) u^(-2) du = int_1^inf F(u) du when eta = -1.
Integrating termwise over [1, inf):
L(E0,1) = 2 * (2 pi/sqrt(N)) int_1^inf F(t) dt = 2 S, S := sum_{n>=1} (a_n/n) q^n,
q = exp(-2 pi/sqrt(N)).

(d) *Rigorous evaluation.* With |a_n| <= 2n, the tails after M terms satisfy
|sum_{n>M} a_n q^n| <= 2 (M+1) q^(M+1)/(1-q)^2 and |sum_{n>M} (a_n/n) q^n| <= 2 q^(M+1)/(1-q)
(using sum_{n>=m} n q^n <= m q^m/(1-q)^2). The script takes the least M (step 10) making both
bounds < 10^-40 (M between 1201 and 1681; recorded bounds tailF <= 9.6e-41, tailS <= 5.4e-45),
uses the exact integers a_n of `ellan`, and evaluates the partial sums at 100 and at 150 decimal
digits; the two evaluations agree to < 10^-112 (columns diff_F, diff_S). Each partial sum has at
most 1681 terms of absolute value < 10^3, each computed with relative error far below 10^-90,
so the floating-point error is < 10^-80. Recorded values (rounded): see the table; in every case
|F(1)| >= 0.302 and |S| >= 0.330, both far larger than the total error 10^-39. Hence F(1) != 0, so
eta = -1 by (b), and L(E0,1) = 2S != 0.

Consistency (not used): `ellrootno` = +1 for all 14 curves, and 2S / Omega_E0 equals
16 prod_l c_l / #E0(Q)_tors^2 to 38 digits (column L_over_Omega), i.e. Cremona's analytic
Sha = 16.

So r_an(E0) = 0, and BSD.R01.RANK gives **rank E0(Q) = 0 and Sha(E0/Q) finite**.

### Step 2: the 2-descent data are unconditional

The script calls Er = ellrankinit(E0), then bnfcertify on every component of Er[3] of degree 3,
then ellrank(Er). Reading of ellrank.c (PARI-src):
* `makevbnf` (called by `ellrankinit`, result stored as its third component): for each irreducible
  factor t of the 2-division polynomial, `degpol(t) <= 2 ? nfinit(t, prec) : Buchall(t, nf_FORCE,
  prec)`. Only a cubic factor gets a bnf (class group and units, GRH-conditional until
  certified).
* `ellrank_flag`: when given ellrankinit data (`lg(e)==4`), it takes `vbnf = gel(e,3)`; it does not
  rebuild it.
* `ell2selmer`: the cubic case (one factor) calls `bnfselmer`, which uses `bnfunits` and
  `isprincipal` (in `bestS`) of that bnf; the degree-1 factor uses `bnfselmerQ` and the degree-2
  factor `nf2selmer_quad`, which use only nfinit-level data (`idealprimedec`, `idealfactorback`,
  `idealispower`), no class group or unit computation.
* The Cassels pairing part (`matcassels`, `casselspairing`) uses `nfsqrt`/`nfroots` and Hilbert
  symbols, no bnf routine. No other call to bnfinit/Buchall/bnfunits/isprincipal/bnfsunit occurs
  in the file.
So the only GRH-dependent input is the bnf of the cubic field when the 2-division polynomial is
irreducible. For the 11 classes without rational 2-torsion the 2-division polynomial
4x^3 + b2 x^2 + 2 b4 x + b6 is irreducible (factor degrees [3]); its cubic field was certified,
bnfcertify = 1 in all 11 cases (field discriminants -731, 21208, -23416, -6124, -3179, 8092,
-3256, -2888, 7668, -38988, 39528). For 5335a1, 9024bd1, 9266a1 the factor degrees are [1, 2]
and no bnf is used. Hence the values C, T, s returned below are unconditional (PARI-rank).

### Step 3: the computed values

For all 14 curves ellrank returned [r_1, r_2, s] = [0, 2, 0]. T = dim E0(Q)[2] is the number of
rational roots of the 2-division polynomial: T = 0 for the 11 classes, T = 1 for 5335a1, 9024bd1,
9266a1 (agreeing with #E0(Q)_tors = 1, resp. 2, from `elltors`). Hence C = r_2 + T + s = 2,
resp. 3, and in all cases **C - T = 2 and s = 0**.

### Step 4: Sha(E0)[2] = (Z/2)^2 = 2 Sha(E0)[4]

By (SEL) and Step 1 (R = 0): S = dim Sha(E0)[2] = C - T - R = 2, so Sha(E0)[2] = (Z/2)^2. Let
G = Sha(E0)[2^inf], a finite abelian 2-group (Step 1) with G[2] = Sha(E0)[2]. Since s = 0,
G[2] = 2G[4] (always 2G[4] is contained in G[2]).

### Step 5: structure of G

*Lemma.* A finite abelian p-group G with a nondegenerate alternating pairing <,> : G x G -> Q/Z
is isomorphic to A x A for a finite abelian group A.
*Proof.* Induction on #G; G = 0 is clear. Let x have maximal order p^n. The character <x,.> has
order p^n (nondegeneracy: G -> Hom(G, Q/Z) is injective, so the character has the order of x), so
<x,y> has order p^n for some y, and then ord(y) = p^n. If ax + by = 0, pairing with y and x
(<x,x> = <y,y> = 0) gives p^n | a and p^n | b; so H = <x,y> = (Z/p^n)^2, and the restriction of
<,> to H is nondegenerate (its Gram matrix [[0, u],[-u, 0]], u = <x,y> of order p^n). Then
G = H + H^perp (for g in G subtract the element h of H with <h,.> = <g,.> on H) and
H meets H^perp in 0, and <,> restricted to H^perp is nondegenerate (an element of H^perp orthogonal
to H^perp is orthogonal to G) and alternating. By induction H^perp = B x B, and G = (Z/p^n x B)^2. QED

By (CT-a), (CT-b) and the finiteness of Sha(E0) (Step 1), the Cassels–Tate pairing restricts to a
nondegenerate alternating pairing on the 2-primary component G (components of coprime orders are
orthogonal, so the pairing on G is still nondegenerate). By the Lemma G = A x A, and
G[2] = A[2] x A[2] = (Z/2)^2 (Step 4) forces A[2] = Z/2, i.e. A = Z/2^k cyclic with k >= 1, so
G = (Z/2^k)^2. If k = 1 then G[4] = G and 2G[4] = 0 != G[2], contradicting Step 4. Hence
**k >= 2**, #Sha(E0)[2^inf] = 4^k >= 16, Sha(E0)[2] = (Z/2)^2 and Sha(E0)[2] = 2 Sha(E0)[4].
This holds for each of the 14 curves. QED

## Cross-check for 5335a1, 9024bd1, 9266a1 (independent of ellrank's C; not used above)

The first 2-isogeny descent bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.SHA4/phi_selmer.py
(rerun here, output bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.SHA4.LB/phi_selmer_classes.out,
identical to the earlier output) gives dim Sel^phi(E0) = dim Sel^phi-hat(E0') = 2 for the rational
2-isogeny phi: E0 -> E0'. From 0 -> E0[phi] -> E0[2] -> E0'[phi-hat] -> 0 the kernel of
Sel^phi(E0) -> Sel_2(E0) is the image of E0'(Q)[phi-hat]/phi(E0(Q)[2]) (dimension 1) and the image
of Sel_2(E0) lies in Sel^phi-hat(E0'), so C <= 2 - 1 + 2 = 3, i.e. dim Sha(E0)[2] <= 2; and
Sha(E0)[phi] != 0 (rank 0, E0'(Q) = Z/2), so dim Sha(E0)[2] >= 1; by the Lemma #Sha(E0)[2] is a
square, so dim Sha(E0)[2] = 2, as found by ellrank.

## Table of recorded values (from sha4_lb.out)

| E0 | N | T | cubic field disc (certified) | ellrank [r1,r2,s] | C | M | F(1) | S | 2S/Omega_E0 |
|---|---|---|---|---|---|---|---|---|---|
| 5117c1 [1,-1,0,-31288,-2376577] | 5117 | 0 | -731 (1) | [0,2,0] | 2 | 1201 | 11.8197 | 2.84867 | 32 |
| 5302j1 [1,-1,1,-13260,-584375] | 5302 | 0 | 21208 (1) | [0,2,0] | 2 | 1221 | 18.8917 | 3.55923 | 16 |
| 5335a1 [1,-1,0,-6971074,-5487367545] | 5335 | 1 | none | [0,2,0] | 3 | 1221 | -3.89325 | 0.755682 | 16 |
| 5854a1 [1,1,1,-2196,-40525] | 5854 | 0 | -23416 (1) | [0,2,0] | 2 | 1281 | 13.3674 | 2.78965 | 16 |
| 6124a1 [0,-1,0,-9064397,-10501022119] | 6124 | 0 | -6124 (1) | [0,2,0] | 2 | 1311 | 0.302238 | 1.04411 | 48 |
| 6358f1 [1,-1,0,-1015651,-404096107] | 6358 | 0 | -3179 (1) | [0,2,0] | 2 | 1341 | 3.31116 | 1.20092 | 32 |
| 8092j1 [0,0,0,-82061839,-286127745178] | 8092 | 0 | 8092 (1) | [0,2,0] | 2 | 1511 | 15.0861 | 2.80900 | 112 |
| 8954e1 [1,1,1,-1037154,-406983961] | 8954 | 0 | -3256 (1) | [0,2,0] | 2 | 1591 | 21.1067 | 3.59046 | 96 |
| 9024bd1 [0,-1,0,-1751137,-1135106687] | 9024 | 1 | none | [0,2,0] | 3 | 1601 | 4.54188 | 1.03133 | 32 |
| 9266a1 [1,-1,0,-11184907,-14394602811] | 9266 | 1 | none | [0,2,0] | 3 | 1621 | -3.94668 | 0.330219 | 8 |
| 9386j1 [1,0,0,-37274521,-87595466567] | 9386 | 0 | -2888 (1) | [0,2,0] | 2 | 1631 | 20.5823 | 3.42164 | 224 |
| 9585c1 [0,0,1,-2922124437,60798963110897] | 9585 | 0 | 7668 (1) | [0,2,0] | 2 | 1651 | 13.9214 | 2.99505 | 64 |
| 9747d1 [0,0,1,-513,-4489] | 9747 | 0 | -38988 (1) | [0,2,0] | 2 | 1671 | 26.3456 | 4.01161 | 16 |
| 9882g1 [1,-1,0,-258675,-50529547] | 9882 | 0 | 39528 (1) | [0,2,0] | 2 | 1681 | 9.09734 | 1.69366 | 16 |

Every model is a global minimal model (`ellglobalred`, column minimal = 1) of the conductor in
the label.

## Artifacts (K2)

* Script: bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.SHA4.LB/sha4_lb.gp (PARI/GP 2.19.1, run as
  `gp -q -s 1000000000 sha4_lb.gp` in that folder; total time 0.3 s).
* Output: bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.SHA4.LB/sha4_lb.out (written as .part and
  renamed after the process exited; SHA-256
  f74288291cb4f29635d109eaf0c08029eeb0c84091ef0623642b448d86be1d66; script SHA-256
  4d0cb9dbdcbe14980188eda4c4be1218b714a214b26e1f79501ee6403a85bbbc).
* Cross-check output: bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.SHA4.LB/phi_selmer_classes.out.

## Honesty notes

* Trusted: correctness of PARI/GP 2.19.1 (ellrankinit, ellrank, bnfcertify, ellan, elltors,
  ellglobalred, multiprecision exp). The source reading of Step 2 was done through a rendering of
  the Debian source page; it covered the whole file in two parts.
* (CT-b): the alternating property is taken from Milne's Remark 6.11 for the geometric pairing,
  whose agreement with the pairing of Theorem 6.13 Milne leaves to the reader (proof attributed to
  Gonzalez-Aviles 2003, not read). For elliptic curves this is Cassels' classical theorem
  (Cassels 1962, not in refs.bib, not read).
* The statement proves only the lower bound k >= 2; it says nothing about k = 2.

BibTeX keys: cremonadata, pari2026, atkinlehner1970, silverman2009, milne2006adt.
