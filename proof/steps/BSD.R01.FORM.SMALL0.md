# BSD.R01.FORM.SMALL0 — rank zero, semistable, the small primes p = 3, 5, 7

Method: Iwasawa main conjectures (cyclotomic main conjecture of Skinner-Urban with Kato's
divisibility for E[p] irreducible ordinary; the Eisenstein-prime main conjectures behind
Keller-Yin for E[p] reducible; Kato's main conjecture at nonordinary primes of
Castella-Liu-Wan for p = 3 supersingular with a_3 = +3 or -3).

## Statement

**Theorem.** Let E/Q be a semistable elliptic curve with L(E,1) != 0, and let p be a prime of
good reduction for E such that either
(O) p in {3, 5, 7} and E has ordinary reduction at p, or
(S) p = 3, E has supersingular reduction at 3 and a_3(E) = +3 or -3.
Then, with r = r_an(E) = 0,

  ord_p( L(E,1) / Omega_E ) = ord_p( #Sha(E/Q) * prod_l c_l / #E(Q)_tors^2 ),

which is the leaf's formula ord_p(L^(r)(E,1)/(r! Omega_E Reg(E/Q))) = ord_p(#Sha(E/Q) prod_l c_l
/ #E(Q)_tors^2) for r = 0 (r! = 1 and Reg(E/Q) = 1 because rank E(Q) = 0, see Step 0).

Notation. N = N_E is the conductor (square-free, since E is semistable); Omega_E is the Neron
period, the integral of |omega| over E(R) for a Neron differential omega of a global minimal
model; c_l are the Tamagawa numbers (c_l = 1 for l not dividing N); T = T_p E, rho = rho_{E,p}:
G_Q -> GL(T) = GL_2(Z_p), rhobar = rho mod p, acting on E[p]; a_p = p + 1 - #Etilde(F_p).
(irr) means E[p] is an irreducible F_p[G_Q]-module. (ram) means: there is a prime q | N
(so q || N and q != p) at which rhobar is ramified.

The proof splits into three cases, which cover all pairs (E, p) of the statement:
- Case I: (O) and (irr).
- Case II: E[p] reducible (then (O) holds, by Lemma 1).
- Case III: (S).
Cases II and III rest on preprints (Section 6).

## Dependencies (ledger steps used)

- BSD.MOD (bcdt2001): E is modular; f denotes the weight-2 newform of level N with
  L(E,s) = L(f,s).
- BSD.R01.RANK: r_an(E) <= 1 implies rank E(Q) = r_an(E) and Sha(E/Q) finite.
- BSD.R2.P.PADIC: only its Lemma 1 (no CM under an image containing SL_2(Z_p)), Lemma 3
  (normalisation invariance) and Lemma 4 (a), (b), (c), (e) (identification of the p-adic
  L-function, the main-conjecture objects and the Tamagawa/torsion factors with those of
  steinwuthrich2013). These lemmas do not use r >= 2.
No computation is used.

## 1. Cited results (exact locators and all hypotheses)

**[C1] Skinner-Urban.** [skinnerurban2014, Theorem 3.6.9] (authors' preprint numbering, text
read; the same theorem as [C1] of BSD.R2.P.PADIC). p odd; E/Q with (a) good ordinary reduction
at p, (b) rhobar irreducible, (c) a prime q || N, q != p, with rhobar ramified at q. Then
F_E = (L_E) in Lambda (x) Q_p; if the image of rho_{E,p} is surjective, the equality holds in
Lambda. Here F_E is the characteristic ideal of the dual of the usual p-adic Selmer group of E
over Q_infty and L_E the usual p-adic L-function of E [skinnerurban2014, 3.6.7].
Cross-check, not load-bearing: [skinnerurban2014, Theorem 3.6.11(a)] (= Theorem 2(a) of the
Introduction, text read): under (a), (b), (c), if L(E,1) != 0 and rho_{E,p} is surjective, then
|L(E,1)/Omega_E|_p^{-1} = #Sha(E/Q)_p prod_l c_l(E)_p, with Omega_E "the canonical period".

**[C2] Stein-Wuthrich, Theorem 7.5.** [steinwuthrich2013, Theorem 7.5]: E/Q without CM
(standing assumption from Section 3), p > 2 (Section 6), good ordinary reduction at p, rho_p
surjective, a prime q of multiplicative reduction with rhobar_p ramified at q. Then L_p(E,T)
equals f_E(T) up to a unit of Lambda, where L_p(E,T) is the Mazur-Swinnerton-Dyer p-adic
L-function normalised by the Neron period ([steinwuthrich2013, Section 3]:
L_p(E,0) = eps_p L(E,1)/Omega_E with eps_p = (1 - 1/alpha)^2, alpha the unit root of
X^2 - a_p X + p) and f_E(T) is a characteristic series of X(E/Q_infty), the dual of the
classical p^infty-Selmer group over Q_infty.

**[C3] Schneider's descent.** [steinwuthrich2013, Theorem 6.1] (for curves without CM the source
is [schneider1985]; used only in the form of [steinwuthrich2013], text read; the same as [C2] of
BSD.R2.P.PADIC). p > 2, E without CM, good ordinary reduction at p. The order of vanishing of
f_E(T) at T = 0 is at least r = rank E(Q), with equality if and only if the p-adic height pairing
is non-degenerate and Sha(E/Q)(p) is finite; in that case the leading coefficient of f_E(T) has
the same p-adic valuation as eps_p prod_v c_v #Sha(E/Q)(p) / (#E(Q)(p))^2 * Reg_gamma(E/Q).
For r = 0 the height pairing is on the zero module (non-degenerate, Reg_gamma = 1).

**[C4] Keller-Yin.** [kelleryin2024, Theorem 4.2.1] (= Theorem C of the Introduction; arXiv
PDF v2 read: statement and the opening of its proof). E/Q an elliptic curve, p > 2 a prime of
good reduction, E admits a cyclic p-isogeny with kernel C = F_p(phi) for a character
phi: G_Q -> F_p^x (stated there as equivalent to E[p] reducible), r_an(E) in {0, 1}. Then
ord_p( L*(E/Q,1) / (Omega_E Reg_{E/Q}) ) = ord_p( Tam(E/Q) #Sha(E/Q)[p^infty] / (#E(Q)_tors)^2 ),
L* the leading Taylor coefficient at s = 1. No condition on N, on phi|G_p or on E(Q)[p].
Proof structure (as stated there): rank 0 from Mazur's main conjecture at Eisenstein primes
([cgs2025] with the hypothesis phi|G_p != 1, omega removed by [kelleryin2024, Theorem 3.0.10]);
rank 1 from [cgls2022] with [kelleryin2024, Theorem 3.0.8]. Status: preprint (v2, 30 Oct 2024).

**[C5] Castella-Liu-Wan.** [castellaliuwan2026, Corollary C] (arXiv PDF v1 read: Section 1.1,
Theorems A and B, Corollary C, Remarks 1.3-1.5, Section 1.5, Section 5.6). E/Q semistable of
conductor N, p > 2 a prime of good nonordinary reduction for E. If L(E,1) != 0, then E(Q) and
Sha(E/Q)[p^infty] are finite and
ord_p( L(E,1)/Omega_E ) = ord_p( #Sha(E/Q)[p^infty] prod_{l | N} c_l(E) ),
Omega_E the positive Neron period. It is deduced (Section 5.6.2) from Theorem B, whose
hypotheses for weight k = 2 are: 2 <= k < p, N square-free, f p-regular (alpha != beta, the roots
of X^2 - a_p X + p), and (for k = 2) nothing else; the period comparison in 5.6.2 uses the
irreducibility of E[p]. The integral zeta element is introduced in Section 1.1 under the
assumption that rho_f "has large image" ("assume from now on that this is the case"), i.e. in
Kato's sense that the image of rho contains SL_2(Z_p); this assumption is not repeated in the
statements of Theorems A, B or Corollary C. We verify it in Case III (Lemma 4), so the
corollary applies under either reading. Status: preprint (v1, 29 Aug 2026).

**[C6] Ribet's level lowering.** [ribet1990], used in the form [dieulefaitsoto2017, Theorem 3.1]
(text read): g a weight-2 newform on Gamma_0(M), q a prime with q || M, l a prime with l not
dividing 2q, rhobar_{g,l} irreducible and unramified at q, and l not dividing M (condition 1
there). Then there is a weight-2 newform g' on Gamma_0(M') for some M' dividing M/q with
rhobar_{g',l} isomorphic to rhobar_{g,l}.

**[C7] Tate curve.** [silverman1994, Chapter V] (Theorems V.3.1 and V.5.3; numbers not checked
in the text). If E/Q_q has multiplicative reduction (q != p), there is q_E in Q_q^x with
ord_q(q_E) > 0 and an unramified character psi of G_{Q_q} of order <= 2 (trivial iff the
reduction is split) such that E(Qbar_q) is isomorphic to Qbar_q^x / q_E^Z twisted by psi, as
G_{Q_q}-modules.

**[C8] Formal groups.** [silverman2009, Chapter IV and Theorem V.3.1] (not re-read; standard):
for E/Q_p with good reduction, a minimal model gives a formal group Ehat over Z_p whose reduction
is the formal group of Etilde; Etilde is supersingular iff Etilde[p](Fbar_p) = 0 iff that formal
group has height 2; the kernel of reduction E_1(Qbar_p) is Ehat(mbar), mbar the maximal ideal of
the ring of integers of Qbar_p.

## 2. Lemmas

**Lemma 1 (supersingular implies irreducible).** If p is odd and E has good supersingular
reduction at p, then E[p] is an irreducible G_{Q_p}-module, hence (irr) holds. Consequently, in
Case II the prime p is ordinary, and Case III is contained in (irr).
Proof. Etilde[p](Fbar_p) = 0 [C8], so reduction sends E[p](Qbar_p) to 0 and E[p] is contained in
Ehat(mbar), and E[p](Qbar_p) is the set of roots of the p-series [p](X) in mbar. Height 2 means
[p](X) = g(X^{p^2}) mod p with g'(0) a unit; so [p](X) = pX + sum_{i >= 2} b_i X^i with
p | b_i for i < p^2 and b_{p^2} a unit. By Weierstrass preparation [p](X) = (unit) * P(X) with
P a distinguished polynomial of degree p^2, whose roots are the p^2 points of E[p]. The Newton
polygon of [p](X) up to degree p^2 has vertices (1, 1) and (p^2, 0), all intermediate points lying
on or above the segment joining them (their valuations are >= 1). So the p^2 - 1 non-zero roots
all have valuation 1/(p^2 - 1). If L subset E[p] were a G_{Q_p}-stable line and 0 != P in L, the
G_{Q_p}-orbit of P has at most p - 1 elements, so [Q_p(P) : Q_p] <= p - 1 and the ramification
index of Q_p(P)/Q_p is at most p - 1 < p^2 - 1; but X(P) in Q_p(P) has valuation 1/(p^2 - 1),
which forces ramification index >= p^2 - 1. Contradiction. A G_Q-stable line is G_{Q_p}-stable.
QED. (The same statement is [serre1972, Section 1.11], not re-read.)

**Lemma 2 (inertia at a multiplicative prime).** Let q | N (so q || N, q != p) and
v := ord_q(q_E) >= 1 [C7]. There is a Z_p-basis (e1, e2) of T and sigma in the inertia group
I_q with rho(sigma) = [[1, v],[0, 1]], and every element of rho(I_q) has the form [[1, *],[0, 1]]
in this basis. Moreover rhobar is ramified at q if and only if p does not divide v.
Proof. By [C7], T is an extension 0 -> Z_p(1)(psi) -> T -> Z_p(psi) -> 0 of G_{Q_q}-modules,
given by the Kummer cocycle of q_E (tensored with psi). psi is unramified and Q_q(mu_{p^infty})
is unramified over Q_q (q != p), so I_q acts trivially on the sub and on the quotient, and acts
through tau |-> [[1, kappa(tau)],[0, 1]], with kappa: I_q -> Z_p the restriction of the Kummer
cocycle of q_E. On I_q, kappa(tau) = t(tau) ord_q(q_E) with t: I_q -> Z_p the (surjective) p-adic
tame character (for a uniformiser varpi, tau(varpi^{1/p^n})/varpi^{1/p^n} = zeta_{p^n}^{t(tau)},
and q_E = u varpi^v with u a unit, whose p-power roots generate unramified extensions). Choose
sigma with t(sigma) = 1. rho(I_q) mod p is trivial iff v t(I_q) subset pZ_p iff p | v. QED.

**Lemma 3 ((irr) implies (ram)).** If (irr) holds and p is odd of good reduction, then (ram)
holds.
Proof. Suppose rhobar is unramified at every prime dividing N. N > 1, since S_2(Gamma_0(1)) = 0
and E is modular (BSD.MOD). We show by descent on the number of prime factors that this is
impossible. Let g be a weight-2 newform on Gamma_0(M) with M > 1 square-free, M | N, and
rhobar_{g,p} isomorphic to rhobar (start with g = f, M = N). Pick a prime q | M; then q || M,
p does not divide 2q (p is odd and p does not divide N), rhobar_{g,p} = rhobar is irreducible and
unramified at q, and p does not divide M. By [C6] there is a weight-2 newform g' on
Gamma_0(M') with M' | M/q and rhobar_{g',p} isomorphic to rhobar. M' has fewer prime factors than
M. Repeating, we reach a weight-2 newform on Gamma_0(1), which does not exist. QED.
(Residual representations of the intermediate forms g are taken over a finite extension of F_p
and compared after extending scalars to Fbar_p; irreducibility is absolute: p is odd and complex
conjugation acts on E[p] with the distinct eigenvalues 1 and -1, so an Fbar_p-stable line would be
an eigenline of it, hence defined over F_p, and then G_Q-stable, contradicting (irr).)

**Lemma 4 (big image).** Let p be odd. If (irr) and (ram) hold, then rho(G_Q) = GL_2(Z_p).
In particular rhobar is surjective, (irr) holds over every subgroup of G_Q mapping onto
GL_2(F_p), and rho has large image in Kato's sense (image containing SL_2(Z_p)).
Proof. Let G = rho(G_Q), a closed subgroup of GL_2(Z_p). Take q as in (ram); by Lemma 2,
p does not divide v. Replacing e1 by v e1 we get a basis (e1, e2) of T with
u := rho(sigma) = [[1, 1],[0, 1]]. Since G is closed and u^n = [[1, n],[0, 1]], G contains
U := {[[1, t],[0, 1]] : t in Z_p}. Let n0 := u - 1: n0(e1) = 0, n0(e2) = e1, so
n0(T) = ker n0 = Z_p e1. By (irr) the line F_p ebar1 of E[p] is not G-stable: there is g in G with
g e1 not in Z_p e1 + pT. Put w := g e1. Then (ebar1, wbar) is an F_p-basis of E[p], so (e1, w) is a
Z_p-basis of T (Nakayama). The element m := g n0 g^{-1} satisfies m(T) = g n0(T) = Z_p w and
ker m = g ker n0 = Z_p w. In the basis (e1, w): n0(w) = c e1 with c a unit (as n0(T) = Z_p e1 =
n0(Z_p w)), and m(e1) = b w with b a unit (as m(T) = Z_p w = m(Z_p e1)). Hence G contains
{1 + t n0} = {[[1, tc],[0, 1]] : t in Z_p} = all upper unitriangular matrices, and
{g(1 + t n0)g^{-1}} = {[[1, 0],[tb, 1]] : t in Z_p} = all lower unitriangular matrices (in the basis
(e1, w)). These generate SL_2(Z_p): for [[a, b'],[c', d]] in SL_2(Z_p), if a is a unit, left and
right multiplication by unitriangular matrices reduces it to a diagonal matrix diag(a, a^{-1})
([[1,0],[-c'a^{-1},1]] M [[1,-a^{-1}b'],[0,1]] = diag(a, a^{-1}) since det = 1), which is a product
of unitriangular matrices: for a unit x put
w(x) := [[1,x],[0,1]][[1,0],[-x^{-1},1]][[1,x],[0,1]] = [[0,x],[-x^{-1},0]]; then
w(a) w(-1) = diag(a, a^{-1}). If a is not a unit,
then c' is a unit and [[1, 1],[0, 1]] times the matrix has unit upper-left entry a + c'. So
SL(T) = SL_2(Z_p) is contained in G. det rho is the p-adic cyclotomic character, which maps G_Q
onto Z_p^x. Hence G = GL_2(Z_p). QED.

**Lemma 5 (normalisations).** (a) L(E,1) != 0 gives r = r_an(E) = 0, hence (BSD.R01.RANK)
rank E(Q) = 0, Reg(E/Q) = 1, r! = 1, and Sha(E/Q) is finite, so ord_p #Sha(E/Q) =
ord_p #Sha(E/Q)[p^infty] and ord_p prod_l c_l = ord_p prod_l c_l^{(p)}. (b) Under (irr),
E(Q)[p] = 0 (a non-zero rational p-torsion point spans a G_Q-stable line), so
ord_p #E(Q)_tors = 0. (c) Real periods that differ by the factor [E(R) : E(R)^0] in {1, 2} have the
same p-adic valuation (p odd); so "Neron period" as integral over E(R) and "positive Neron period"
give the same ord_p. QED.

## 3. Case I: p in {3, 5, 7} ordinary, (irr)

By Lemma 3, (ram) holds; by Lemma 4, rho(G_Q) = GL_2(Z_p), so rho_{E,p} and rhobar are
surjective. By BSD.R2.P.PADIC Lemma 1, E has no CM. q || N means multiplicative reduction at q.
So the hypotheses of [C1] (integral form), [C2] and [C3] hold (p > 2, good ordinary at p, no CM,
rho_p surjective, q multiplicative with rhobar ramified at q).

Step 1 (main conjecture). By [C2] (equivalently [C1] with BSD.R2.P.PADIC Lemma 4(b),(c)),
L_p(E,T) = U(T) f_E(T) with U in Lambda^x, where L_p(E,T) is Neron-normalised (BSD.R2.P.PADIC
Lemma 4(a)); by BSD.R2.P.PADIC Lemma 3 the choice of generator and of variable convention does
not affect the value at T = 0 up to a unit.

Step 2 (descent at r = 0). rank E(Q) = 0 and Sha(E/Q)(p) is finite (Lemma 5(a)). By [C3],
ord_T f_E = 0 and ord_p f_E(0) = ord_p( eps_p prod_v c_v #Sha(E/Q)(p) / (#E(Q)(p))^2 ).

Step 3 (conclusion). L_p(E,0) = U(0) f_E(0) with U(0) in Z_p^x, and L_p(E,0) = eps_p L(E,1)/Omega_E
([C2]). eps_p != 0: alpha = 1 would give a_p = 1 + p, contradicting the Hasse bound
|a_p| <= 2 sqrt(p) [silverman1986, Theorem V.1.1]. Cancelling ord_p eps_p,
ord_p( L(E,1)/Omega_E ) = ord_p( prod_l c_l #Sha(E/Q)[p^infty] / (#E(Q)(p))^2 ).
With Lemma 5(a),(b) and BSD.R2.P.PADIC Lemma 4(e) this is the formula of the Theorem (both
sides: #E(Q)(p) and #E(Q)_tors have p-adic valuation 0). This agrees with [skinnerurban2014,
Theorem 3.6.11(a)], whose hypotheses also hold here. QED (Case I).

## 4. Case II: E[p] reducible

If E[p] is reducible, a G_Q-stable line C subset E[p] exists; C = F_p(phi) for the character phi
by which G_Q acts on C, and E -> E/C is a cyclic p-isogeny defined over Q. p is odd and of good
reduction, and r_an(E) = 0 (Lemma 5(a)). So [C4] applies:
ord_p( L(E,1) / (Omega_E Reg_{E/Q}) ) = ord_p( Tam(E/Q) #Sha(E/Q)[p^infty] / (#E(Q)_tors)^2 ),
with L*(E/Q,1) = L(E,1) (non-zero value), Reg_{E/Q} = 1 (rank 0), Tam(E/Q) = prod_l c_l. With
Lemma 5(a) this is the formula of the Theorem. (By Lemma 1 such p is ordinary, so this case lies
in (O); p = 3, 5, 7 all occur, e.g. the curve 11a1 with p = 5.) QED (Case II).

## 5. Case III: p = 3 supersingular, a_3 = +3 or -3

By Lemma 1, (irr) holds; by Lemma 3, (ram) holds; by Lemma 4, rho(G_Q) = GL_2(Z_3), so rho has
large image in Kato's sense. Hypotheses of [C5] for f (k = 2, p = 3): 2 <= k < p holds (2 < 3);
N is square-free (E semistable); 3 does not divide N (good reduction); 3 is nonordinary
(3 | a_3); alpha != beta since the discriminant a_3^2 - 4*3 = 9 - 12 = -3 != 0; the large image
assumption of Section 1.1 holds; the irreducibility of E[3] used in 5.6.2 holds. So [C5] gives
ord_3( L(E,1)/Omega_E ) = ord_3( #Sha(E/Q)[3^infty] prod_{l | N} c_l(E) ).
By Lemma 5(b) ord_3 #E(Q)_tors = 0, and by Lemma 5(a),(c) this is the formula of the Theorem.
QED (Case III).

The three cases exhaust the pairs (E, p) of the statement: under (O) either E[p] is reducible
(Case II) or (irr) holds (Case I); under (S), Case III. This proves the Theorem.

## 6. Status of the citations (explicit)

- [C1], [C2], [C3]: published (Invent. Math. 195; Math. Comp.); the same citations and
  identifications as in the PROVEN step BSD.R2.P.PADIC (preprint numbering 3.6.9 of
  skinnerurban2014; published numbering not compared).
- [C4] kelleryin2024: preprint (arXiv v2, 30 Oct 2024, no journal reference). Review point: the
  paper writes Omega_E without a definition in the parts read; the reading as the Neron period is
  the standard one of the BSD formula and of [cgls2022], [cgs2025], on which its proof rests.
  Case II depends only on this preprint (for semistable E the isogeny character phi is 1 or the
  mod p cyclotomic character omega on G_{Q_p}, which is exactly the case excluded by
  [cgs2025, Theorem D]).
- [C5] castellaliuwan2026: preprint (arXiv v1, 29 Aug 2026, no journal reference). It relies on
  the authors' earlier work [CLW22] for one divisibility (not in bsd-research/bib/refs.bib; not
  read). Review point: the large image assumption of its Section 1.1 is verified here by Lemma 4.
- [C6]: Ribet's theorem is used in the form of [dieulefaitsoto2017, Theorem 3.1] (text read); the
  scanned original [ribet1990] was not read and no internal theorem number of it is given.
- [C7], [C8], [silverman1986, Theorem V.1.1], [serre1972, Section 1.11]: standard textbook facts,
  locators not re-checked in the texts (see the refs.bib notes).

## Bibliography keys used

skinnerurban2014, steinwuthrich2013, schneider1985, kelleryin2024, cgs2025, cgls2022,
castellaliuwan2026, ribet1990, dieulefaitsoto2017, silverman1994, silverman2009,
silverman1986, serre1972, bcdt2001 (castellaliuwan2026, ribet1990, dieulefaitsoto2017 and
silverman1994 added to bsd-research/bib/refs.bib).
