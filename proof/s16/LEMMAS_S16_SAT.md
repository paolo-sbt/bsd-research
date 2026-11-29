# Lemmas for the rank-1 2-part: height bounds, full saturation, the constant theta, criterion R1c

Status: CLAIMED, pending review. Every statement is proved here in full or reduced to a numbered
statement recorded in `bsd-research/research/lit/` or to `bsd-research/proof/s15/LEMMAS_S15.md`
(referee report `bsd-research/research/s15/REFEREE_LEMMAS.md`). Missing locators are marked
`CITE-GAP`. No class is asserted closed in this file; Section 8 lists the direct checks that were run,
as feasibility evidence only. All paths are relative to the folder that contains `bsd-research/`.

Contents: 1 notation, standard facts, software contracts; 2 Lemma DUP (duplication on E_0, certified
height); 3 Lemma LB (lower bound for hhat); 4 Lemma W and Lemma SAT (full saturation); 5 Lemma TH
(the constant theta); 6 Lemma R1c (rank-1 2-part; gaps M4, M4s at odd p); 7 compute specification;
8 feasibility checks; 9 rank 0 with non-trivial Sha[2]; 10 gap table and CITE-GAP list.

## 1. Notation, standard facts, software contracts

Notation of LEMMAS_S15 Section 1 is kept. E is given by an integral Weierstrass equation
F(x,y) = y^2 + a1 x y + a3 y - x^3 - a2 x^2 - a4 x - a6 = 0, with b2 = a1^2 + 4 a2,
b4 = 2 a4 + a1 a3, b6 = a3^2 + 4 a6, b8 = a1^2 a6 + 4 a2 a6 - a1 a3 a4 + a2 a3^2 - a4^2,
F_x = a1 y - 3 x^2 - 2 a2 x - a4, F_y = 2 y + a1 x + a3, and

Phi_1(x) = x^4 - b4 x^2 - 2 b6 x - b8,        Psi_1(x) = 4 x^3 + b2 x^2 + 2 b4 x + b6,
Phi(a,b) = b^4 Phi_1(a/b),   Psi(a,b) = b^4 Psi_1(a/b)   (integral forms of degree 4),
rho(x) = max(|Phi_1(x)|, |Psi_1(x)|) / max(1, |x|)^4   (x real).

For P in E(Q), P != O, with x(P) = a/b in lowest terms, b >= 1: H(P) = max(|a|, b) and
h_x(P) = log H(P). hhat(P) = lim 4^{-n} h_x(2^n P) (LEMMAS_S15 Section 1; this is the `ellheight`
normalisation and the one of cps2006: `bsd-research/research/lit/cps2006.md`, "Normalisations").
T = E(Q)_tors. "Minimal model" means global minimal equation.

For a prime p, the reduction of P in E(Q) modulo p is a point of the cubic over F_p defined by
F mod p (it is the point at infinity iff p | b). E^(p)(Q) is the set of P whose reduction is a
non-singular point, and E_0(Q) is the intersection of the E^(p)(Q) over all primes p (only p | Delta
matter). A point (x0, y0) of the reduced cubic is singular iff F_x(x0,y0) = F_y(x0,y0) = 0.

Standard facts used without proof (textbook; locators to be recorded, CITE-GAP C6 of LEMMAS_S15):
(SF7) duplication: for P = (x,y) in E(Qbar), 2P = O iff F_y(P) = 0, and otherwise
x(2P) = Phi_1(x)/Psi_1(x) (silverman1986 III.2.3(d)); the same formulas hold for the group law on the
non-singular points of a Weierstrass cubic over a field.
(SF8) for every prime p, E^(p)(Q) is a subgroup of E(Q) and reduction is a group homomorphism from it
to the group of non-singular points of the reduced cubic (silverman1986 VII.2.1); for p not dividing
Delta this is a homomorphism E(Q) -> E~(F_p).
(SF9) if the equation is minimal at p, the index [E(Q_p) : E_0(Q_p)] is finite and equal to the
Tamagawa number c_p (definition of c_p; silverman1986 VII.6.1 for finiteness). Hence c_p P lies in
E^(p)(Q) for every P in E(Q), and c := lcm_p c_p satisfies c E(Q) inside E_0(Q).
(SF10) hhat is a quadratic form: hhat(mP) = m^2 hhat(P); hhat(P + t) = hhat(P) for t in T;
hhat(P) >= 0 with equality iff P is in T (silverman1986 VIII.9.3, in the doubled normalisation).
(SF11) for an odd prime l not dividing Delta, reduction is injective on T (silverman1986 VII.3.1).
(SF12) the Neron-Tate height on E attached to the divisor class 2(O) and to the absolute logarithmic
Weil height is lim 4^{-n} h(x(2^n P)), because x has polar divisor 2(O) (silverman1986 VIII.9.1,
or Hindry-Silverman B.5).

Software contracts (assumption (D4) of LEMMAS_S15, PARI/GP; version() = [2, 19, 1] in the checks of
Section 8):
(P1) `ellratpoints(E,h)`. The function exists in PARI/GP 2.19.1 (the sentence of the addendum of
`bsd-research/research/lit/simon2002.md` saying that it does not is corrected by the coordinator's
note for this step; check: `ellratpoints(ellinit([0,0,1,-1,0]),10)` returns 14 points). Built-in
help, verbatim: "E being a rational model of an elliptic curve, return a vector containing the
affine rational points on the curve of naive height less than h. If fl=1, stop as soon as a point is
found." What the documentation claims: the returned vector consists of THE affine rational points
of naive height less than h, i.e. a complete list up to that height; it says nothing about points of
larger height, does not define the naive height in this entry (the entry `hyperellratpoints`, quoted
in simon2002.md, defines it for an abscissa n/d as max(|n|, d); consistent with the outputs seen in
Section 8), and gives no statement on how completeness is certified. Contract used (an assumption
of type (D4)): the output contains every affine P in E(Q) with H(P) < h. All calls below use
h = floor(X) + 1, so that every point with H(P) <= X is covered under either reading of "less than".
CITE-GAP S1: record the full manual entry of `ellratpoints` in lit.
(P2) `elllocalred(E,p)` returns the Kodaira type and c_p; `ellglobalred`, `elltors`, `ellap`,
`ellmul`, `elladd` (exact arithmetic). `ellsaturation` and `ellisdivisible` are NOT used as proofs
(see the remark after Lemma W).

## 2. Lemma DUP (duplication on E_0 and a certified height)

**Lemma DUP.** Let E be given by an integral Weierstrass equation.
(i) Let Q be in E_0(Q), Q != O, 2Q != O, x(Q) = a/b in lowest terms. Then Psi(a,b) != 0,
gcd(Phi(a,b), Psi(a,b)) = 1, x(2Q) = Phi(a,b)/Psi(a,b), and
h_x(2Q) = 4 h_x(Q) + log rho(x(Q)).
(ii) Let Q in E_0(Q) have infinite order. Then for every n1 >= 0
4^{-n1} h_x(2^{n1} Q) = h_x(Q) + sum_{0 <= n < n1} 4^{-(n+1)} log rho(x(2^n Q)),
and hhat(Q) = h_x(Q) + sum_{n >= 0} 4^{-(n+1)} log rho(x(2^n Q)).
(iii) Let X_R be a set of real numbers containing x(P) for every P in E(R), P != O (for instance
X_R = R, or X_R = {x : Psi_1(x) >= 0}), and let 0 < mu <= rho(x) <= M for all x in X_R. Put
beta_0 = (1/3) log(1/mu) and Lam = max(|log mu|, |log M|). Then for Q in E_0(Q) of infinite order:
   h_x(Q) + (1/3) log mu <= hhat(Q) <= h_x(Q) + (1/3) log M,   so   h_x(Q) <= hhat(Q) + beta_0,
and | hhat(Q) - 4^{-n1} h_x(2^{n1} Q) | <= 4^{-n1} Lam / 3 for every n1 >= 0.
One may always take M = max(||Phi_1||_1, ||Psi_1||_1) (sum of absolute values of coefficients).
(iv) Let the equation be minimal, P in E(Q) of infinite order and c' >= 1 an integer with c'P in
E_0(Q) (c' = c = lcm c_p always works). Then hhat(P) = hhat(c'P)/c'^2, and (ii), (iii) applied to
Q = c'P give an enclosure of hhat(P).

*Proof.* Three polynomial identities in Z[a1,a2,a3,a4,a6][x,y] are used.
(I1) Psi_1(x) = F_y^2 - 4F. Indeed F_y^2 = 4y^2 + 4y(a1 x + a3) + (a1 x + a3)^2
= 4(F + x^3 + a2 x^2 + a4 x + a6) + (a1 x + a3)^2, and
4x^3 + (4a2 + a1^2) x^2 + (4a4 + 2a1a3) x + (4a6 + a3^2) = Psi_1(x).
(I2) 16 Phi_1 = (Psi_1')^2 - (4 b2 + 32 x) Psi_1, using 4 b8 = b2 b6 - b4^2. (Expand: the
coefficients of x^4, x^3, x^2, x, 1 on the right are 144 - 128 = 16, 48 b2 - 16 b2 - 32 b2 = 0,
4 b2^2 + 48 b4 - 4 b2^2 - 64 b4 = -16 b4, 8 b2 b4 - 8 b2 b4 - 32 b6 = -32 b6,
4 b4^2 - 4 b2 b6 = -16 b8. Re-checked by machine, Section 8.)
(I3) Phi_1 - F_x^2 + a1^2 F = F_y C modulo 2, with C = a1^2 y + a1 x^2 + a1 a4 + a2 (a1 x + a3).
Indeed modulo 2: b4 = a1 a3, b8 = a1^2 a6 + a1 a3 a4 + a2 a3^2 + a4^2,
Phi_1 = x^4 + a1 a3 x^2 + b8, F_x^2 = a1^2 y^2 + x^4 + a4^2, F_y = a1 x + a3, so
Phi_1 - F_x^2 + a1^2 F = a1 a3 x^2 + a1 a3 a4 + a2 a3^2 + a1^3 x y + a1^2 a3 y + a1^2 x^3 + a1^2 a2 x^2
+ a1^2 a4 x = a1^2 y (a1 x + a3) + a1 x^2 (a1 x + a3) + a1 a4 (a1 x + a3) + a2 (a1 x + a3)^2.
Also, differentiating (I1) with respect to x (the right side does not depend on y):
(I1') Psi_1' = 2 a1 F_y - 4 F_x.

(i) Psi(a,b) = b^4 Psi_1(x(Q)) = b^4 F_y(Q)^2 by (I1), and F_y(Q) != 0 by (SF7) because 2Q != O. By
(SF7), x(2Q) = Phi_1(a/b)/Psi_1(a/b) = Phi(a,b)/Psi(a,b). Let p be a prime dividing Phi(a,b) and
Psi(a,b). If p | b then Phi(a,b) = a^4 modulo p, so p | a, contradicting gcd(a,b) = 1. So p does not
divide b; then x(Q) is p-integral, y(Q) is p-integral (it is a root of a monic quadratic with
p-integral coefficients), and the reduction Q~ = (x0, y0) is an affine point with F(Q~) = 0,
Phi_1(x0) = 0 and Psi_1(x0) = 0 in F_p. By (I1), F_y(Q~)^2 = 0, so F_y(Q~) = 0. If p is odd, (I2)
gives Psi_1'(x0)^2 = 0, and (I1') gives 4 F_x(Q~) = 0, so F_x(Q~) = 0. If p = 2, (I3) gives
F_x(Q~)^2 = Phi_1(x0) = 0. In both cases Q~ is a singular point, contradicting Q in E_0(Q). Hence the
gcd is 1, H(2Q) = max(|Phi(a,b)|, |Psi(a,b)|) = b^4 max(|Phi_1(a/b)|, |Psi_1(a/b)|), and
H(Q)^4 = b^4 max(1, |a/b|)^4. Take logarithms.
(ii) By (SF8) every 2^n Q lies in E_0(Q); none is O and 2^{n+1} Q != O. Apply (i) to 2^n Q, divide
by 4^{n+1} and sum over n < n1. Let n1 tend to infinity (definition of hhat).
(iii) x(2^n Q) is the abscissa of a real point, so mu <= rho(x(2^n Q)) <= M and
|log rho(x(2^n Q))| <= Lam. sum_{n >= n1} 4^{-(n+1)} = 4^{-n1}/3. For the last sentence: if |x| <= 1,
|Phi_1(x)| <= ||Phi_1||_1; if |x| >= 1, |Phi_1(x)|/x^4 = |1 - b4 t^2 - 2 b6 t^3 - b8 t^4| with
t = 1/x; the same for Psi_1.
(iv) (SF10) and (SF9). QED.

Remarks. 1. The script certifies mu > 0 by exact rational bisection (Section 7, step 2); no abstract
positivity statement is used. 2. The two-sided bound of (iii) is the case K = Q of cps2006 Theorem 2
(`bsd-research/research/lit/cps2006.md`: for P in E_0(K_v) at all finite v,
(1/3) log(beta_inf) <= h - hhat <= (1/3) log(alpha_inf), alpha_inf^{-1} = inf, beta_inf^{-1} = sup of
phi_inf over E(R)); Lemma DUP proves it without that source. 3. Lemma DUP replaces the height window
of `bsd-research/scripts/s15_index.gp` (gap M4s): the enclosure of hhat(G) no longer depends on
silverman1990 Theorem 1.1 nor on the Gross-Silverman constant.

## 3. Lemma LB (certified lower bound for the canonical height of non-torsion points)

**Lemma LB.** Let E be given by an integral Weierstrass equation, S a subset of E(Q), and beta a real
number with
(LB0)  h_x(P) <= hhat(P) + beta for every P in S of infinite order.
Let tau > 0, let H be an integer with H > exp(tau + beta), and let L be a finite set of points with
(LB1) L contains every P in E(Q), P != O, with H(P) < H (computed on the same equation);
(LB2) every R in L that lies in S and has infinite order satisfies hhat(R) > tau.
Then hhat(P) > tau for every P in S of infinite order. In particular:
(A1) (all points, Gross-Silverman.) S = E(Q) and beta_GS = h(j)/3 + (log|Delta|)/3 + 2.14 satisfy
(LB0), where h(j) = log max(|num j|, den j) (`bsd-research/research/lit/silverman1990.md`, item 1:
Gross-Silverman 1995 Proposition 3(6), p. 268, integral equation, doubled as in the last paragraph of
that file). Conclusion: hhat(P) > tau =: lambda for every non-torsion P.
(A2) (all points, Cremona-Prickett-Siksek.) For a minimal equation, S = E(Q) and
beta_CPS = beta_0 + sum over p | Delta of a_p log p satisfy (LB0), with beta_0 as in Lemma DUP(iii)
and a_p the constant of Table 1 of `bsd-research/research/lit/cps2006.md` for the Kodaira type and
c_p at p (cps2006 Theorem 1; alpha_inf <= 1/mu because mu <= inf of rho over the abscissas of E(R)).
CITE-GAP S2: Theorem 1 and Table 1 are recorded from the preprint; published numbering not checked.
Conclusion as in (A1).
(B) (points of E_0; self-contained.) For a minimal equation, S = E_0(Q) and beta_0 satisfy (LB0) by
Lemma DUP(iii). Conclusion: hhat(Q) > tau for every non-torsion Q in E_0(Q), and
hhat(P) > tau/c^2 =: lambda for every non-torsion P in E(Q), c = lcm c_p.

*Proof.* Let P in S have infinite order and hhat(P) <= tau. By (LB0), h_x(P) <= tau + beta, so
H(P) <= exp(tau + beta) < H and P is in L by (LB1); by (LB2), hhat(P) > tau, a contradiction. In (B),
for P in E(Q) non-torsion, cP is in E_0(Q) (SF9), non-torsion, and c^2 hhat(P) = hhat(cP) > tau.
QED.

What the search must prove.
* (LB1) is completeness of the enumeration up to naive height H - 1 of the abscissa, on the SAME
  integral equation that is used for beta, for h_x and for the test "R in E_0(Q)". It is contract
  (P1). The equation must be the minimal one in (A2) and (B) (c_p and Table 1 refer to it); in (A1)
  any integral equation is allowed, with its own j and Delta.
* Torsion handling: R in L is torsion iff g R = O, where g is the gcd of #E~(F_l) over a few odd
  primes l not dividing Delta (by (SF11) the order of a torsion point divides g; conversely g R = O
  makes R torsion). This is exact arithmetic.
* Membership in E_0(Q): exact test at each p | Delta (p | den x(R), or not both F_x(R), F_y(R)
  divisible by p).
* (LB2) needs, for each of the finitely many non-torsion R in L (in S), a certified lower bound for
  hhat(R). Two exact ways: (a) the enclosure of Lemma DUP(iv); (b) an identity R = mG + t with m a
  non-zero integer, t in T and G a point with a certified lower bound h^- <= hhat(G), h^- > tau: then
  hhat(R) = m^2 hhat(G) >= h^- > tau by (SF10).
* A two-sided bound is not needed: only the inequality (LB0), h_x <= hhat + beta, enters.

## 4. Lemma W (indivisibility witness) and Lemma SAT (full saturation)

**Lemma W.** Let P be in E(Q), q a prime, l a prime not dividing Delta, m = #E~(F_l). If q | m and
(m/q) P~ != O in E~(F_l), then P is not in qE(Q). Consequently, if rank E(Q) = 1,
E(Q) = Z G0 + T, G = n G0 + t0 with n != 0, and for every t in T there is such a prime l for the
point G + t, then q does not divide n.

*Proof.* If P = qR then by (SF8) P~ = q R~ and (m/q) P~ = m R~ = O (Lagrange). If q | n then
G - t0 = q((n/q) G0) lies in qE(Q), contradicting the witness for t = -t0. QED.

Remark (`ellsaturation`). Its help text (simon2002.md, addendum s16:lit) promises a set W generating
H with "[E(Q):H] not divisible by any prime number less than B". Read literally the index contains
the torsion; the text does not say how the claim is certified. So `ellsaturation` and
`ellisdivisible` are used only to find or cross-check; the proof of q-indivisibility is the witness
of Lemma W, which is exact and independent (CITE-GAP S3: the meaning of the index in the manual
entry, only if `ellsaturation` is ever to be cited as a proof).

**Lemma SAT.** Let E be given by a minimal equation, rank E(Q) = 1, E(Q) = Z G0 + T (SF5), and let
G in E(Q) have infinite order; write G = n G0 + t0, n >= 1 (after changing the sign of G0).
(a) hhat(G) = n^2 hhat(G0).
(b) If lambda > 0 and hhat(P) >= lambda for all non-torsion P, then n^2 <= hhat(G)/lambda. If
moreover G is not in qE(Q) + T for every prime q <= sqrt(h^+/lambda), h^+ >= hhat(G), then n = 1.
(c) (Form used by the computation.) Let q0 >= 2 be such that for every prime q < q0 the witnesses of
Lemma W exist for G (all t in T). Let h^+ >= hhat(G), and suppose one of:
  (c-B) tau = c^2 h^+/q0^2 with c = lcm c_p, and (LB1), (LB2) hold for S = E_0(Q), beta = beta_0;
  (c-A) tau = h^+/q0^2, and (LB1), (LB2) hold for S = E(Q) and beta = beta_GS or beta_CPS.
Then n = 1: E(Q) = Z G + T.
(d) If G is a generator and h^- <= hhat(G) <= h^+ with q0 > c sqrt(h^+/h^-) (case B; q0 >
sqrt(h^+/h^-) in case A), then (LB2) holds. So the test does not fail for a true generator once q0 is
large enough.

*Proof.* (a) (SF10). (b) hhat(G0) >= lambda and (a). If n > 1, a prime q | n has
q <= n <= sqrt(hhat(G)/lambda) and G - t0 is in qE(Q), contradiction. (c) By Lemma W every prime
factor of n is >= q0. If n > 1 then n >= q0 and hhat(G0) = hhat(G)/n^2 <= h^+/q0^2. By Lemma LB(B)
(resp. (A1), (A2)) every non-torsion P has hhat(P) > tau/c^2 = h^+/q0^2 (resp. > tau = h^+/q0^2).
Contradiction with P = G0. (d) A non-torsion R in E(Q) is mG + t with m != 0, so
hhat(R) >= hhat(G) >= h^- > c^2 h^+/q0^2 = tau. QED.

Remark. In (c) the certified lower bound for all non-torsion points is lambda_lo = h^+/q0^2; after
(c), the minimum of hhat on non-torsion points is hhat(G) itself, enclosed by [h^-, h^+].

## 5. Lemma TH (the constant theta of (G5), (H1))

Recall (G5) of LEMMAS_S15: the height hhat_K of grosszagier1986ch4 Ch. V Theorem (2.1) restricts
on E0(Q) to 2 theta hhat, theta independent of E0 and D.

**Proposition TH'.** (Derivation from the recorded text.) By the addendum (step s16:lit) of
`bsd-research/research/lit/grosszagier1986.md`: Ch. I (4.1)-(4.3), pp. 228-229: the global pairing
(a,b) = sum_v (a,b)_v is built from Neron local symbols with normalised absolute values satisfying
the product formula, and "the quadratic form hhat(a) = (a,a) is the canonical Neron-Tate height
associated to the class of the divisor 2(Theta)"; Ch. I (6.4), p. 230: (a,b)_H = h (a,b)_K =
2h (a,b)_Q; Ch. V Section 2: the heights are taken on E and on the Jacobian over K. On E (its own
Jacobian, Theta = (O)) the height attached to 2(O) over Q is lim 4^{-n} h_x(2^n P) = hhat(P) by
(SF12). Hence hhat_K(P) = 2 hhat(P) for P in E0(Q): theta = 1.
Status: this is a derivation from a machine-read text layer; the addendum states that the page
images were not viewed. The only symbol whose misreading would change the result is the coefficient
2 in "2(Theta)" ((Theta) instead would give theta = 1/2). CITE-GAP C1' (replaces C1): confirm
"2(Theta)" in Ch. I (4.3) on the page image. Independently, miller2011 Theorem 4.1 as recorded
("h = absolute height (GZ's h is 2h here)") agrees with theta = 1 if Miller's absolute height is hhat.

**Lemma TH.** Assume (TH0): theta is 1 or 1/2 (the two readings above). Let (E0, D) satisfy
(G1)-(G4) of Lemma GZ1, let G generate E0(Q) modulo torsion, and let J be an interval containing
Q_D = L'(E0,1) L(E0^D,1) sqrt|D| / (4 area(E0) hhat(G)). Put U1 = {k^2/4 : k >= 1},
U2 = {k^2/8 : k >= 1}. Then U1 and U2 are disjoint, Q_D lies in U1 if theta = 1 and in U2 if
theta = 1/2. Hence if J meets U1 union U2 in exactly one point, and this point is k^2/4 in U1, then
theta = 1 and Q_D = k^2/4.

*Proof.* k^2/4 = k'^2/8 would give k'^2 = 2k^2. By Lemma GZ1(d), Q_D = theta m^2 with 2m a non-zero
integer: k^2/4 with k = 2|m| if theta = 1, k^2/8 with k = 2|m| if theta = 1/2. If theta = 1/2 then
Q_D is in J and in U2, but J meets U2 in no point; so theta = 1, and Q_D is the unique point of
J in U1. QED.

Consequences. (1) theta is one constant, so a single certified pair as in Lemma TH proves theta = 1
under (TH0); every row of the run of Section 7 with `theta_excl = 1` is such a pair. (2) What remains
of (H1) is exactly (TH0), i.e. that the source height is the Neron-Tate height for (O) or for 2(O)
with the standard absolute values, as recorded in the addendum; no numerical input can exclude
theta = 4^{-b}, b >= 1, because m is not bounded a priori. (3) The BSD normalisation of RAT1 alone
does not suffice at p = 2: RAT1 fixes hhat (the regulator side), and its "Normalisations" paragraph
only says that other conventions differ by a power of 2; the exact value needs TH' or (TH0) + TH.

## 6. Lemma R1c (rank 1: the 2-part, and gaps M4, M4s at odd p)

**Lemma R1c.** Let E0 be the minimal equation of Cremona curve 1 of a class, D a discriminant, with
(G1)-(G4) of Lemma GZ1 (LEMMAS_S15). Let G in E0(Q), and assume the following certificates.
(R1) Height: h^- <= hhat(G) <= h^+ from Lemma DUP(iv),(iii).
(R2) Saturation: the hypotheses of Lemma SAT(c) for G (witnesses for all primes q < q0 and all
t in T; complete list L; (LB2)).
(R3) Intervals: certified enclosures of L'(E0,1) and L(E0^D,1) (lbcert routine,
`bsd-research/research/s15/INPUTS_RUN.md` "M3 and M4"), of Omega_{E0} and area(E0) (period rows),
giving with (R1) intervals J_Q containing Q_D and J_q containing q_1 = sqrt|D| L(E0^D,1)/Omega_2,
Omega_2 = 2 area/Omega_{E0} (Lemma N(d)).
(R4) Pins: J_Q meets U1 union U2 (Lemma TH) in exactly one point, equal to k^2/4, k >= 1; and
exactly one integer j has j/g in J_q (g as in Lemma R0 for E0).
(R5) Descent: `cubic_certified = 1` and `ellrank` returns [r1, r2, s, .] with r2 = 1
((D1)-(D4) of LEMMAS_S15).
(TH0) theta is 1 or 1/2.
Then:
(a) E0(Q) = Z G + T and Reg(E0/Q) = hhat(G) lies in [h^-, h^+].
(b) theta = 1, Q_D = k^2/4, y_K = +-(k/2) G modulo torsion, and I_K = e k/2 with e in {1,2}.
(c) S_an(E0) = k^2 g #T^2 / (2 j prod_q c_q(E0)), an exact positive rational number.
(d) Sha(E0/Q)[2^infty] is isomorphic to (Z/2)^s (s is even), and

   BSD(E0, 2) holds  iff  2 ord_2 k - 1 + ord_2 g - ord_2 j + 2 ord_2 #T - ord_2 prod_q c_q(E0) = s.

If it holds, BSD(E, 2) holds for every curve E of the class.
(e) For every odd prime p: ord_p S_an(E0) = 2 ord_p k + ord_p g - ord_p j + 2 ord_p #T
- ord_p prod_q c_q(E0), and ord_p I_K = ord_p k. So on a row with (R1)-(R4) the gaps M1, M3, M4, M4s
and Q1PIN of `bsd-research/research/s15/COVERAGE_SPEC.md` are resolved, and v_an of rule C1 is this
exact value. For (e) alone, (R5) is not needed.

*Proof.* (a) rank E0(Q) = 1 by Lemma GZ1(b); Lemma SAT(c). (b) Lemma TH with the generator G, then
Lemma GZ1(c),(d): k = 2|m|. (c) j != 0 by (G4); Lemma R1b with (H1) by (b), (H2) by (a), (H3), (H4)
by (R3), (R4) (the pin over U1 is the one required in (H3)). (d) In the notation of Lemma S2 and
(D2), R = 1, C = t + 1 + S and r2 = C - t - s = 1 + S - s; r2 = 1 gives S = s, i.e.
dim Sha[2] = dim Sha[2]/2Sha[4], so 2Sha[4] = 0 and Sha[2^infty] = Sha[2] = (Z/2)^s as in the proof
of Lemma S2(e). rank = r_an = 1, S_an is rational by (c), so BSD(E0,2) iff ord_2 S_an(E0) = s; the
valuation is read from (c). The class statement is `bsd-research/proof/steps/BSD.R01.FORM.ISO.md`.
(e) Read ord_p from (c); ord_p I_K = ord_p(e k/2) = ord_p k. QED.

Remarks. 1. If r2 > 1 (r2 odd >= 3), Sha[4] != Sha[2] and the row stays E-P2 (a higher descent is
needed); in the present descent table every rank-1 row has r2 = 1 and s = 0 (Section 8), so the
criterion reads ord_2 S_an(E0) = 0. 2. Consistency checks the script must make: the value in (c) is
the same for every usable D; the left side of (d) is >= 0 and even whenever s is even (otherwise
code `anomaly`). 3. Status of (H1)-(H4) of Lemma R1b: (H2) is (R2), proved by Lemma SAT; (H3) is
(R1) + (R3) + (R4), proved by Lemma DUP with no external height bound; (H4) is the existing q_1 pin;
(H1) is reduced to (TH0), and to nothing if CITE-GAP C1' is confirmed. Other assumptions that remain:
contract (P1) for (LB1), (D1)-(D4), the AGM formulas of the period script (CITE-GAP C5 of
LEMMAS_S15), and the lbcert enclosures.

## 7. Compute specification

Files: `bsd-research/scripts/s16_sat.gp` (exact GP functions), driver
`bsd-research/scripts/s16_sat.py` (interval arithmetic, CSV; it can import `rho_bounds`, `hhat_e0`
of `bsd-research/scripts/sel10k_cert.py` and reuse `c_ise0`, `c_e0mult`, `c_tamlcm` of
`bsd-research/scripts/sel10k_cert.gp`, which implement Lemma DUP as stated here), shard runner
`bsd-research/scripts/s16_sat_run.sh`. One thread per shard, `default(nbthreads,1)`; outputs
written as `.part` and renamed; last line `#complete`.

Scope: every class with r_an = 1 and 5000 <= N < 10000, curve 1 (minimal equation), i.e. the 10810
rank-1 rows of `bsd-research/data/sel10k/sel10k_2part.csv` (repair R-SAME: `curve` = class + "1" and
`ainvs` minimal, else `sat_fail = curve_mismatch`).

Inputs: `sel10k_2part.csv` (ainvs, point G, tors, tam, g, r1, r2, s, cubic_certified);
`bsd-research/data/lbcert/lb_*.csv` (interval for Lambda'(E0,1)); period rows
`bsd-research/data/s15_inputs/period_*.csv` (omega, area); for stage 2 the twist rows of
`bsd-research/scripts/s15_index.gp` (certified Lambda(E0^D,1), q_1 pin) when present.

Stage 1 (per class; independent of the L-values). Steps, all on the minimal equation:
1. Exact: N, Delta, T (all torsion points), g_t = gcd of #E~(F_l) over 3 odd good primes (torsion
   test), c = lcm c_p, c_P = least c' >= 1 with c'G in E_0(Q), Q = c_P G.
2. mu: exact rational lower bound of rho on R (or on {Psi_1 >= 0}) by bisection with Taylor lower
   bounds on [-1,1] for (Phi_1, Psi_1) and for the reversed pair (`rho_bounds`); M = max of the
   1-norms; beta_0 = (1/3) log(1/mu) (upper end).
3. Height: [h^-, h^+] = enclosure of hhat(Q)/c_P^2 by Lemma DUP (exact doublings with the gcd
   assertion while the integers are below 3000 bits, then interval steps, tail 4^{-n1} Lam/3;
   n1 up to 60). Cross-check (not used): `ellheight` inside the interval.
4. q0: the first of 53, 101, 211, 401, 809, 1601 with q0 > c sqrt(h^+/h^-) and
   H := floor(exp(c^2 h^+/q0^2 + beta_0)) + 1 <= 10^6. If none: try case (c-A) with beta_CPS
   (tau = h^+/q0^2, flag `variant = A2`), else `sat_fail = H_too_large`.
5. Witnesses: for each prime q < q0 and each t in T, the least prime l (not dividing Delta nor the
   denominator of G + t) with q | #E~(F_l) and (#E~(F_l)/q)(G + t)~ != O; `sat_fail = divisible` if
   none below 10^6 (then the point is replaced by the output of `ellsaturation` and the class rerun).
6. L = `ellratpoints(E, H)`; for each R in L with g_t R != O and R in E_0(Q) (variant B) or every
   non-torsion R (variant A2): find 1 <= m <= 60 and t in T with R = +-mG + t (then h^- > tau
   suffices), else enclose hhat(R) by Lemma DUP and require lower end > tau; otherwise
   `sat_fail = small_point`.
7. `sat_cert = 1` iff steps 1-6 succeed.
Output `bsd-research/data/s16/sat_<shard>.csv`, columns: `class, curve, ainvs, G, ntors, c, cP,
mu_num, mu_den, beta0, variant, q0, tau, H, npts, n_checked, wit_max_l, sat_cert, sat_fail,
lambda_lo, hhat_lo, hhat_hi, ms`. `lambda_lo` = h^+/q0^2 rounded down (the bound proved by the
search); `hhat_lo`, `hhat_hi` outward-rounded decimals with at least 30 significant digits.

Stage 2 (join, seconds): for each class with `sat_cert = 1` and each usable D: J_Q and J_q from the
certified intervals with [hhat_lo, hhat_hi]; `k_pin` = k if J_Q meets U1 union U2 only in k^2/4 (else
empty, with `k_fail` in {none, ambiguous, u2}); `theta_excl` = 1 iff J_Q contains no k'^2/8;
`j_pin`; `S_an_exact` = k^2 g #T^2/(2 j prod c_q) as "num/den" (must agree over all D, else
`anomaly`); `ord2_San`; `p2_rule` = `P2r1` iff cubic_certified = 1, r2 = 1 and ord2_San = s. Columns
read by the coverage script: `sat_cert, lambda_lo, hhat_lo, hhat_hi, k_pin, S_an_exact` (plus
`theta_excl, j_pin, ord2_San, p2_rule`). Coverage rule: a class with `p2_rule = P2r1` is closed at
p = 2 modulo the gap ids R1CLEM (this file, under referee) and TH0; for odd p, rows with
`sat_cert = 1` and `k_pin` drop M1, M3, M4, M4s, Q1PIN and take v_an from `S_an_exact`.

Time estimate per class (from Section 8 and the timings recorded in the ledger draft): witnesses for
q < 211: 20-90 ms; `ellratpoints` with H <= 10^3: about 1 ms; mu and the height enclosure in exact
and interval arithmetic: 0.3-1.5 s (dominant). Total about 1-2 s per class, 3-6 h of one core for
10810 classes; with 4 shards 45-90 min. Classes not reached keep E-P2.

Is the naive search with the Gross-Silverman constant feasible? Only partly. On the 10810 rank-1
rows, log X = h/211^2 + beta_GS has median 16.4 (X about 1.3 10^7), 5% quantile 10.4, 95% quantile
28.7 (X about 3 10^12), maximum 48.4. `ellratpoints` took 73 ms at H = 10^7 on 5002a1 and 59 ms at
H = 10^6 on 37a1, growing about 30-fold per factor 10; so the search is practical up to H about
10^8-10^9, roughly the lower half of the classes, and impossible for the upper quarter. With variant
B (floating estimate of mu on a grid of 8002 points, q0 = 211): median log X = 0.62, 95% quantile
2.44, maximum 5.84 (X <= 345) on all 10810 rows. With variant A2 (cps2006 Theorem 1, same mu):
median 3.56, 95% quantile 8.05, maximum 14.7; 10687 rows have X <= 2 10^4. So variant B is the one
to implement; A2 is a fallback when c is large; A1 is not needed.

## 8. Feasibility checks performed (one thread, each under 2 minutes; evidence, not certificates)

* Identity (I2) verified symbolically in GP (with b8 = (b2 b6 - b4^2)/4): true.
* Statistics of Section 7 over the 10810 rank-1 rows (floating point, 94 s).
* Three curves, minimal equations, G from the descent table: 5002a1 (G = [-130, 625]), 5004a1
  (G = [66, 540]), 5004b1 (G = [-1, 6]). Lemma W witnesses found for all 46 primes q < 211 and all
  torsion translates (92, 46, 46 witnesses; 83, 20, 22 ms). `ellratpoints(E, 400)`: 3, 2, 8 points
  (about 1 ms); the non-torsion ones in E_0(Q) (2, 0, 0) are all of the form +-mG + t, m <= 40.
  Variant B needs H <= 2 here (log X = 0.0005, 0.56, 0.26). Gross-Silverman variant: log X = 9.85
  for 5004b1 (H = 19100: under 1 ms, 12 points), 12.05 for 5004a1 (H = 171200: 1 ms, 4 points),
  28.14 for 5002a1 (H about 1.7 10^12: not feasible; H = 10^7 took 73 ms).
* Descent table: all 10810 rank-1 rows have r1 = r2 = 1, s = 0, cubic_certified = 1 and numerical
  ord_2 = 0; all 316 rank-0 rows with s = 2 have r1 = r2 = 0 and numerical ord_2 = 2.
None of these checks certifies a height or a class; the certificates are those of Section 7.

## 9. Rank 0 with non-trivial Sha[2] (`sel_gt`, `sha2_even`): what is needed

(a) Rows with r2 = 0 and s > 0 (all 316 rank-0 rows of the descent table outside P2r0; reason
`sel_gt`). No second descent is needed: Lemma S2(e) of LEMMAS_S15 (accepted) applies with R = 0,
C = t + s: Sha(E0/Q)[2^infty] = (Z/2)^s and BSD(E0,2) iff ord_2 S_an(E0) = s. Specification (rule
`P2r0e`, in `bsd-research/scripts/s15_p2.py`): cubic_certified = 1, r1 = r2 = 0, s > 0,
`pin = pinned`, n != 0, R-SAME, and ord_2 of the exact S_an(E0) = x #T^2/prod c_q equal to s; else
`anomaly`. The only input beyond rule P2r0 is the number s itself, i.e. the sentence of the `ellrank`
manual entry quoted in (D2): the rank s of Sha[2]/2Sha[4] is computed unconditionally (2-part of the
Cassels pairing). Gap id for these rows: S2LEM plus a flag `CASSELS` (the method behind s is not
recorded in lit: CITE-GAP S4).
(b) `sha2_even` (r2 + s = 0 but ord_2 S_an > 0): the dry run found none; such a row would contradict
BSD and is an `anomaly`, not a descent task.
(c) Rows with r2 > 0 in rank 0 (the 14 `nodescent` classes): then 2Sha[4] != 0, and the order of
Sha[2^infty] needs the image of Sel^4 in Sel^2 and the pairing on it (a 4-descent with the
Cassels-Tate pairing on 4-coverings, or an 8-descent), or for the three classes with a rational
2-torsion point a second descent through the 2-isogeny. `bsd-research/research/lit/creutzmiller2012.md`
(addendum) records that the Creutz-Miller paper treats only odd l = 3, 5, 7 and proves nothing on
Sha[2^infty]; it cannot be cited here. Needed per class: a certified S-class group and S-units of
the quartic algebra of each 2-covering, local solubility at p | 2 N and infinity, and the pairing
values; PARI/GP has no such function. These classes keep E-P2 unless the existing SHA4 steps are
refereed. Specification only; nothing is claimed.

## 10. Gaps and citations

| gap | lemma here | what it closes | what remains |
|---|---|---|---|
| M4s (height window) | DUP | certified enclosure of hhat(G), no external bound | SF7-SF10; interval arithmetic of the driver |
| M4 (full saturation) | LB(B), W, SAT | E0(Q) = Z G + T | contract (P1) for (LB1); SF8, SF9, SF11 |
| (H1) theta | TH', TH | theta = 1 | (TH0); CITE-GAP C1' (page image of Ch. I (4.3)) |
| P2, rank 1 | R1c | BSD(C,2) iff ord_2 S_an(E0) = s, per class | (R1)-(R5) per class; (TH0); (D1)-(D4) |
| C1 rows, v_an (odd p) | R1c(e) | exact v_an; drops M1, M3, M4, M4s, Q1PIN | gap C1 (Lawson-Wuthrich Theorem 14) unchanged |
| P2, rank 0, s > 0 | S2(e) (LEMMAS_S15) | 316 classes, rule P2r0e | CITE-GAP S4 |

Lit files used: silverman1990.md (item 1, Gross-Silverman 1995 Prop. 3(6), p. 268); cps2006.md
(Normalisations, Theorem 1, Theorem 2, Table 1; preprint numbering); grosszagier1986.md (addendum
s16:lit: Ch. I (4.1)-(4.3), (6.4)); grosszagier1986ch4.md (Ch. V Theorem (2.1)); miller2011.md
(Theorem 4.1, 4.4); simon2002.md (manual entries `ellrank`, `bnfcertify`, `ellsaturation`,
`hyperellratpoints`); creutzmiller2012.md (addendum). Proof files: LEMMAS_S15 (Lemmas N, R0, R1a,
T, GZ1, S2, R1b), `bsd-research/proof/steps/BSD.R01.FORM.ISO.md`. The ledger draft
`bsd-research-ops/ledger/drafts/BSD.R01.FORM.P2.SEL10K.md` (Lemmas C4-C6, unreviewed) contains an
earlier form of Lemma DUP and of Lemma SAT(c-B); the proofs above are complete without it.

CITE-GAP list: S1 (full manual entry `ellratpoints`; the lit addendum wrongly says it does not exist); S2 (cps2006
published numbering of Theorem 1 and Table 1; only variant A2); S3 (`ellsaturation` index, not
needed); S4 (method behind s in `ellrank`); C1' (page image of Gross-Zagier Ch. I (4.3)); C6 of
LEMMAS_S15 extended by SF7-SF12 (silverman1986 III.2.3, VII.2.1, VII.3.1, VII.6.1, VIII.9.1,
VIII.9.3).
