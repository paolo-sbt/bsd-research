# BSD.R01.FORM.P2.FIN5000 — 2-part of the formula for r_an <= 1 and conductor < 5000

Method: citation of [miller2011, Theorem 1.2 and Theorem 7.1] (BSD(E,2) for all curves of analytic
rank <= 1 and conductor < 5000), cross-checked with [creutzmiller2012, Theorem 1.1] (full formula
in the same range), with the reduction to optimal curves made explicit through BSD.R01.FORM.ISO,
and the matching of normalisations (period, regulator, analytic Sha) written out. Nothing new is
proved beyond this matching.

Locators refer to the arXiv versions arXiv:1010.2431 (miller2011) and arXiv:1105.4018
(creutzmiller2012), read in their ar5iv HTML renderings; the published versions (LMS J. Comput.
Math. 14 (2011); J. Algebra 372 (2012)) were not compared for numbering.

## Statement

**Theorem.** Let E/Q be an elliptic curve with r = r_an(E) <= 1 and conductor N(E) < 5000. Then
L^(r)(E,1)/(r! Omega_E Reg(E/Q)) is a non-zero rational number and

ord_2( L^(r)(E,1) / (r! Omega_E Reg(E/Q)) ) = ord_2( #Sha(E/Q) prod_l c_l(E) / #E(Q)_tors^2 ).

## Conventions (the ledger's)

* Omega_E = int_{E(R)} |omega_E|, omega_E the invariant differential of a global minimal model
  (Neron differential), as in BSD.R01.FORM.ISO.
* Reg(E/Q) = det(<P_i,P_j>) for a Z-basis of E(Q)/E(Q)_tors, Reg = 1 in rank 0; in rank 1,
  Reg(E/Q) = hhat(P_0) for a generator P_0, hhat the canonical height attached to the divisor class
  2(O) in the normalisation of [grosszagier1986, Ch. I, (4.1)-(4.3)] (statement of
  BSD.R01.FORM.RAT1, "Normalisations"; the same as <P,P> = h(P+P) - 2h(P) = 2h(P) for h the
  canonical height of [silverman1986, Chapter VIII, Section 9], the pairing of BSD.R01.FORM.ISO).
  Equivalently hhat(P) = lim_n 4^{-n} h_x([2^n]P), h_x(P) = log max(|a|, |d|) for x(P) = a/d in
  lowest terms (no factor 1/2).
* Lambda(E) = L^(r)(E,1)/r!, r = r_an(E) (BSD.MOD). R(E) = Lambda(E) #T(E)^2/(Omega_E Reg(E/Q)
  prod_l c_l(E)) (the "analytic order of Sha" of BSD.R01.FORM.ISO). P_2(E) is the 2-part of the
  formula as defined in BSD.R01.FORM.ISO (Definition).

## Ledger steps used (all PROVEN)

* BSD.R01.RANK: for r_an(E) <= 1, rank E(Q) = r_an(E) and Sha(E/Q) is finite.
* BSD.R01.FORM.RAT: for r_an(E) <= 1, Lambda(E)/(Omega_E Reg(E/Q)) is a positive rational number.
* BSD.R01.FORM.RAT1: only its statement of normalisations (above).
* BSD.R01.FORM.ISO, part (d): for an isogeny phi: E -> E' over Q and a prime p with Sha(E)(p)
  finite, P_p(E) holds if and only if P_p(E') holds.
* BSD.MOD: definition of r_an and Lambda.

## Cited results (exact wording as read)

* **(Mi-D) [miller2011, Definition 1.1].** BSD(E/Q,p) means: (1) rank E(Q) = r_an(E); (2) the
  p-primary part Sha(Q,E)(p) is finite; (3) #Sha(Q,E)_an is rational; (4)
  ord_p(#Sha(Q,E)_an) = ord_p(#Sha(Q,E)(p)). Here [miller2011, Introduction] #Sha(Q,E)_an is "the
  value of #Sha for which the conjectural formula holds", the formula being (Introduction, item (3)
  of the conjecture) L^(r)(E/Q,1)/r! = Omega(E) prod_p c_p Reg(E(Q)) #Sha / #E(Q)_tors^2, with
  Omega(E) "the real period (the least positive real element of the canonical period lattice)"
  times the order of the component group of E(R). That is,
  #Sha_an(E) = Lambda(E) #T(E)^2 / (Omega(E) Reg_Mi(E) prod c_p), Reg_Mi the paper's regulator.
* **(Mi-1.2) [miller2011, Theorem 1.2].** "Suppose E/Q is an elliptic curve of (analytic) rank at
  most 1 and conductor N < 5000." If E[p] is irreducible then BSD(E,p) holds; if E[p] is reducible
  and the pair (E,p) is not one of the 11 pairs of Table 9, then BSD(E,p) holds.
* **(Mi-T9) [miller2011, Table 9].** The 11 pairs are 546f (p=7), 570l (5), 858k (7), 870i (5),
  1050o (5), 1230k (7), 1938j (5), 1950y (5), 2550be (5), 2370m (5), 3270h (5). No pair has p = 2.
  (The same 11 classes form [creutzmiller2012, Table 1], finished there by second isogeny descents
  at l = 5, 7.)
* **(Mi-7.1) [miller2011, Theorem 7.1] and its proof.** Statement: "If E/Q has conductor N < 5000,
  then BSD(E,2) is true." Proof (Section 7): assume E optimal, T(E) = ord_2(#Sha_an); if T(E) = 0
  a 2-descent proves BSD(E,2); if T(E) > 0 a 2-descent proves Sha(Q,E)[2] = (Z/2)^2; if T(E) = 2 a
  4-descent proves BSD(E,2); "For the range of curves we are considering T(E) is at most 4"; if
  T(E) > 2 a 4-descent gives Sha[4] = (Z/4)^2, and if T(E) = 4 an 8-descent proves
  Sha[8] = Sha[4], hence BSD(E,2). In particular T(E) is in {0, 2, 4} for every optimal E with
  N < 5000 and r_an <= 1.
* **(Mi-iso) [miller2011, Section 1, before Theorem 1.2].** "Every elliptic curve over Q has an
  optimal elliptic curve in its isogeny class", unique; the paper uses optimal curves as class
  representatives "by isogeny invariance of BSD(E,p)" (citing Cassels, Arithmetic on curves of
  genus 1, VIII).
* **(Mi-7) [miller2011, Section 7, opening].** 17314 isogeny classes of conductor up to 5000:
  7914 of rank 0, 8811 of rank 1, 589 of rank 2.
* **(Mi-4) [miller2011, Section 4].** Manin constant c, defined by psi^*(omega) = alpha f,
  c = |alpha|; c = 1 for optimal curves "has been verified for N < 130000" (attributed to Cremona,
  citing [agasheribetstein2006]); the Gross-Zagier-Zhang formula is stated as
  L'(E/K,1) = 2 ||omega||^2 hhat(y_K)/(c^2 u_K^2 sqrt|Delta(K)|), with the remark that the height
  of [Gross-Zagier, Theorem 2.1, p. 311] "is equal to our 2 hhat". The Gross-Zagier height there
  is over K (hhat_K at y_K in E(K)); see Step 3(ii) for how this factor is used.
* **(CM-1.1) [creutzmiller2012, Theorem 1.1].** For every elliptic curve E/Q of conductor N < 5000
  and analytic rank at most 1, the full BSD conjecture holds: rank = analytic rank, Sha finite and
  L^(r)(E/Q,1)/r! = Omega(E) prod_p c_p(E) Reg(E(Q)) #Sha(E/Q)/#E(Q)_tors^2, where Omega(E) is "the
  integral over E(R) of the absolute value of the minimal invariant differential of E". No
  optimality hypothesis and no exception is stated. Its input at l = 2 is [miller2011]
  (creutzmiller2012, Section 1: the second author extended the l-part "to conductor up to 5000 for
  l = 2, 3"); its proof (Section 7.1) uses Cassels' isogeny invariance of the l-part.
* **(Cr) [cremonadata]** (generators table, as in PARI's elldata file ell0 in
  bsd-research/data/external/data/elldata): E(Q) = Z (0,0) for 37a1 = [0,0,1,-1,0].

## Proof

**Step 1 (every curve of the leaf is in the scope of (Mi-1.2) at p = 2).** Let E be as in the
Theorem. The hypotheses of (Mi-1.2) are r_an(E) <= 1 and N(E) < 5000, exactly those of the leaf;
no optimality is assumed. If E[2] is irreducible, (Mi-1.2) gives BSD(E,2). If E[2] is reducible,
the pair (E,2) is not in Table 9, since every pair of (Mi-T9) has p in {5, 7}; so (Mi-1.2) gives
BSD(E,2). Hence BSD(E,2) holds for every E of the leaf; no curve and no case is excluded or left
conditional (check (c)).

**Step 1' (the optimal-curve caveat, via BSD.R01.FORM.ISO).** The proof of (Mi-7.1) treats optimal
curves and passes to the rest of the class by Cassels' isogeny invariance (Mi-iso). This transfer
is also available in the ledger independently of the source: let E0 be the optimal curve of the
isogeny class of E (Mi-iso) and phi: E0 -> E an isogeny over Q. The proof of (Mi-7.1) gives
BSD(E0,2), hence P_2(E0) by Step 2 applied to E0; Sha(E0)(2) is finite (BSD.R01.RANK, r_an(E0) =
r_an(E) by BSD.R01.FORM.ISO (a)); BSD.R01.FORM.ISO (d) with p = 2 gives P_2(E). In particular the
bound T <= 4 of (Mi-7.1), which concerns optimal curves only, is not needed for non-optimal ones.
This covers the three curves of conductor < 5000 with ord_2(sha_an) = 6 in
bsd-research/data/bsd_verification.csv (check (a)): 1230f7 and 1230f8 (class 1230f, sha_an of
1230f1 equal to 1) and 2742b2 (class 2742b, sha_an of 2742b1 equal to 16); all three have
r_an = 0. In Cremona's labelling the optimal curve of a class is the one numbered 1 (the only
exception, class 990h, has conductor 990 and is not concerned), so these three curves are not
optimal, consistent with T <= 4 for optimal curves; the maximum of ord_2(sha_an) over the curves
numbered 1 with N < 5000 and r_an <= 1 in that file is 4. The argument of Step 1' does not depend
on which curve of the class is optimal, so it does not rely on the labelling convention.

**Step 2 (BSD(E,2) is the leaf identity).** Let E be as in the Theorem with BSD(E,2). By
BSD.R01.RANK, rank E(Q) = r_an(E) = r and Sha(E/Q) is finite, so #Sha(E/Q) = #Sha(E)(2) m with m
odd and ord_2 #Sha(E/Q) = ord_2 #Sha(E)(2). By BSD.R01.FORM.RAT, Lambda(E)/(Omega_E Reg(E/Q)) is a
positive rational number, so its ord_2 is defined. Assume for the moment (Step 3) that
Omega(E) = Omega_E and Reg_Mi(E) = Reg(E/Q). Then by (Mi-D)
#Sha_an(E) = Lambda(E) #T(E)^2/(Omega_E Reg(E/Q) prod_l c_l(E)) = R(E), and part (4) of BSD(E,2)
reads ord_2 R(E) = ord_2 #Sha(E)(2) = ord_2 #Sha(E/Q), i.e.
ord_2( Lambda(E)/(Omega_E Reg(E/Q)) ) = ord_2 #Sha(E/Q) + ord_2 prod_l c_l(E) - 2 ord_2 #T(E)
= ord_2( #Sha(E/Q) prod_l c_l(E)/#T(E)^2 ),
which is the Theorem (with Lambda(E) = L^(r)(E,1)/r!). Independently, (CM-1.1) gives the full
equality L^(r)(E,1)/r! = Omega_E Reg(E/Q) #Sha prod c_l/#T^2 for the same E (its Omega is
literally Omega_E; its regulator is identified in Step 3), and taking ord_2 gives the Theorem again.

**Step 3 (normalisations; check (d)).**
(i) Period. For the minimal model, E(C) = C/Lambda with omega_E = dz. The identity component
E(R)^0 is the image of the real segment [0, Omega_0) where Omega_0 is the least positive real
element of Lambda, so int_{E(R)^0} |omega_E| = Omega_0; E(R) is the disjoint union of
[E(R) : E(R)^0] in {1,2} translates of E(R)^0 and |omega_E| is translation invariant. Hence
Omega_E = [E(R):E(R)^0] Omega_0 = Omega(E) of (Mi-D), and equals Omega(E) of (CM-1.1) by
definition. The number of real components is thus included in both sources as in the ledger.
(ii) Regulator. In rank 0 both regulators are 1. In rank 1, neither source defines the height in
the text read; the factor between Reg_Mi and Reg(E/Q) is pinned down as follows.
Candidates. (Mi-4) identifies the height of [grosszagier1986, Ch. V, Theorem (2.1), p. 311] with
"our 2 hhat". That height is the height over K, hhat_K, evaluated at y_K in E(K), and on rational
points hhat_K = 2 hhat_Q [grosszagier1986, Ch. I, (6.4), p. 230] (as used in BSD.R01.FORM.RAT1,
Step 6), where hhat_Q is the ledger's hhat (statement of BSD.R01.FORM.RAT1, "Normalisations");
miller2011 also calls its hhat the absolute height. So the remark gives hhat_Mi = hhat_K/2 =
hhat_Q, i.e. Miller's hhat equals the ledger's. The proof below does not rely on this reading:
it only uses that hhat_Mi is either hhat_Q or hhat_Q/2 (the two readings of the factor 2), and that
the regulator of the formula, for a generator P_0, is either hhat_Mi(P_0) or the polarised pairing
<P_0,P_0>_Mi = hhat_Mi(2P_0) - 2 hhat_Mi(P_0) = 2 hhat_Mi(P_0). Since Reg(E/Q) = hhat_Q(P_0), the
four combinations give Reg_Mi = lambda Reg(E/Q) with lambda in {1/2, 1, 2}:
  hhat_Mi = hhat_Q:   lambda = 1 (regulator hhat_Mi(P_0)) or lambda = 2 (pairing 2 hhat_Mi(P_0));
  hhat_Mi = hhat_Q/2: lambda = 1/2 (regulator hhat_Mi(P_0)) or lambda = 1 (pairing).
lambda is a convention of the paper, the same for all curves of rank 1.
Test curve. E = 37a1 = [0,0,1,-1,0]: N = 37, r_an = 1, trivial torsion, prod c_l = 1, two real
components, E(Q) = Z (0,0) (Cr), and E has no isogeny of degree > 1 over Q (its class has one
curve), so E[p] is irreducible for every p and E is optimal. The recorded computation
(bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.FIN5000/check37a1.gp, output check37a1.out, PARI/GP
2.19.1, realprecision 150) gives q := L'(E,1)/(Omega_E Reg(E/Q)) = 1.000... with all 150 printed
digits after the point equal to 0 and printed |q - 1| = 1.5e-154, which is below the working
precision; the bound stated and used here is |q - 1| < 10^{-140} (an earlier run at
realprecision 60 agrees with the 150-digit values of Omega_E, L'(E,1) and Reg(E/Q) to its full
precision). This is a floating-point evaluation, not an interval certification; the argument
needs only |q - 1| < 1/4. Here Reg(E/Q) = hhat((0,0)) = 0.05111140823996884... (ellheight; the
same file shows 4^{-n} h_x([2^n](0,0)) -> 0.0511..., confirming the normalisation without factor
1/2). By (Mi-1.2) BSD(E,p) holds for every prime p, so (Mi-D) parts (3), (4) for all p and the
finiteness of Sha give #Sha(E/Q) = #Sha_an(E) (two positive rationals with the same p-adic
valuation for every p), and #Sha_an(E) = Lambda(E) #T^2/(Omega_E Reg_Mi prod c_l) = q/lambda.
So q/lambda is a positive integer.
* lambda = 2: q/2 lies in (3/8, 5/8), which contains no integer. Contradiction. (Equivalently
  ord_2 #Sha_an(E) = -1 if q = 1, against ord_2 #Sha(E)(2) >= 0 in BSD(E,2) part (4).)
* lambda = 1/2: #Sha(E/Q) = 2q is an integer in (3/2, 5/2), so #Sha(E/Q) = 2 and
  T(E) = ord_2 #Sha_an(E) = 1; but E is optimal with N < 5000 and r_an <= 1, so T(E) is in
  {0, 2, 4} by (Mi-7.1) (if T(E) > 0 then Sha[2] = (Z/2)^2 and #Sha(E)(2) >= 4). Contradiction.
Hence lambda = 1, Reg_Mi = Reg(E/Q), and #Sha_an(E) = R(E) for every E. The proof of the Theorem
uses only (Mi-1.2)/(Mi-7.1); for (CM-1.1), whose l = 2 input is [miller2011], the regulator is
taken to be the same (same author, same data), so Step 2's second derivation is a cross-check, not
a separate premise. As a further consistency check (not used): the regulators, periods and
analytic Sha of all 64687 curves of bsd-research/data/bsd_verification.csv (ledger normalisation,
PARI ellheight) agree with Cremona's table allbsd.00000-09999 [ecdata] to relative error 5.1e-15
(bsd-research/data/crosscheck_summary.json), and the class counts 7914 (rank 0), 8811 (rank 1),
589 (rank 2) below 5000 in that file are those of (Mi-7).
(iii) Manin constant (check (b)). Section 7 of [miller2011] does not use the Manin constant
explicitly: T(E) is defined from #Sha_an, whose definition (Mi-D) does not involve c. The constant
enters only the computation of #Sha_an for optimal curves (modular-symbol value of L(E,1)/Omega_E
in rank 0, the factor c^2 of the Gross-Zagier-Zhang formula in rank 1), where [miller2011,
Section 4] uses c = 1 for optimal curves of conductor < 130000. Since the descents of (Mi-7.1) are
made on optimal curves, this is within the stated range; non-optimal curves are reached by
isogeny invariance (Step 1') and never need their own Manin constant.

This completes the proof. QED.

## Status of the argument and of the citations

* The leaf is a consequence of the refereed statements (Mi-1.2)/(Mi-7.1), and independently of
  (CM-1.1), once the normalisations of Step 3 are matched; the matching of the regulator uses a
  recorded small floating-point computation (37a1, realprecision 150; only |q - 1| < 1/4 is
  needed) and the generator from [cremonadata].
* The computations inside [miller2011, Theorem 7.1] (2-, 4- and 8-descents on the optimal curves)
  are not redone here. The text read does not name the implementations of the 4- and 8-descents
  nor state whether class groups were certified; the theorem is stated unconditionally and is
  cited as stated.
* (Mi-7.1) is stated without a rank hypothesis; it is used here only for r_an <= 1, where
  (Mi-1.2) states the hypotheses explicitly.
* The labelling remark of Step 1' (optimal = curve number 1 except 990h) is not used in the proof.

* Revision note: the previous version read the factor 2 of (Mi-4) as a normalisation
  difference and treated only lambda in {1/2, 1}; Step 3(ii) now treats lambda in {1/2, 1, 2}.
  The rank-0 rationality step that was cited in Conventions as a convention reference only is no
  longer named (it enters logically only through BSD.R01.FORM.RAT); its depends entry is removed.

## Computation

* bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.FIN5000/check37a1.gp, output
  bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.FIN5000/check37a1.out (small direct check, PARI/GP
  2.19.1, realprecision 150, under a second of run time; no request id).

## References (BibTeX keys)

miller2011 (Definition 1.1, Theorem 1.2, Table 9, Section 4, Section 7 opening, Theorem 7.1 and
proof); creutzmiller2012 (Theorem 1.1, Table 1, Section 1, Section 7.1); cremonadata (generators
of 37a1); ecdata (allbsd.00000-09999, consistency check only); grosszagier1986 (Ch. I, (4.1)-(4.3),
p. 228, height normalisation, via BSD.R01.FORM.RAT1; Ch. I, (6.4), p. 230, hhat_K = 2 hhat_Q;
Ch. V, Theorem (2.1), p. 311, as referred to by miller2011 Section 4); silverman1986 (Chapter VIII, Section 9, height);
agasheribetstein2006 (Manin constant, as cited by miller2011).
