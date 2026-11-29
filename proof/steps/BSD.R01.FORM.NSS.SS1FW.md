# BSD.R01.FORM.NSS.SS1FW — supersingular p, rank one, a Fouquet–Wan prime l || N

Method (Euler systems, rewritten after the REJECT of the first draft): Kato's main conjecture
for g = f_E alone, obtained from [fouquetwan2021, Theorem 5.1] in the homological form used by
the authors in the proof of [fouquetwan2021, Corollary 5.4]; then the rank-one deduction
"Kato's main conjecture + supersingular p-adic Gross–Zagier formula => p-part of BSD", in the
published form [bko2024, Corollary A.5]. This is the route taken for r = 1 by [bstw2024] itself in
the proof of [bstw2024, Corollary 10.2], and the argument of the PROVEN step
BSD.R01.FORM.R1P3.KOBCOR (reading of [bko2024, Corollary A.5]) is reused. No auxiliary imaginary
quadratic field, no quadratic twist g', no use of [bstw2024, Propositions 9.18, 11.3, 11.11]
or [bstw2024, Corollary 9.23]. Transfer to E by BSD.R01.FORM.ISO.

Source texts read for this attempt:
- bstw2024 = arXiv:2409.01350v2 (LaTeX source; numbering checked by counting the shared
  theorem counter, which is per section): Section 2.1.5 (Lambda, canonical character Psi);
  Section 3.1 (definition of H^1(O_K[1/p], M(1) (x) Lambda), "G_K acts on Lambda via the inverse
  Psi^{-1} of the canonical character", and the Remark after it); Section 9.1 (definitions of
  M = T(1) (x) Lambda^dual, S_st(g), X_st(g)); Section 9.2 (Conjecture 9.6 and Remark 9.7);
  Section 10.1 (Theorem 10.1, Corollary 10.2 and its proof).
- fouquetwan2021 = arXiv:2107.13726v3 (LaTeX source): Section 1 (the fundamental line,
  Conjecture 1.5 with its "Equivalently" clause, Theorem 1.7); Section 2 (Hypothesis HypTW);
  Section 3 (Hypothesis HypNakamura, Hypothesis HypEnL); Section 5.1 (Theorem 5.1, the remark
  after it, Corollary 5.4 and its proof).
- bko2024 (published version, J. Inst. Math. Jussieu 23 (2024); the open-access PDF of the
  accepted version was read): Appendix A, Section A.3 (standing setting, Theorem A.2,
  Corollaries A.3, A.4, A.5 and their proofs).

## Statement

**Theorem.** Let E/Q be an elliptic curve without CM that is not semistable, of conductor N,
with r = r_an(E) <= 1, and let p be an odd prime of good reduction for E;
a_p = p + 1 - #E~(F_p); p is supersingular for E if p | a_p. Let rhobar = rhobar_{f_E} be the
residual representation mod p of the newform f_E of E in the normalisation of
[fouquetwan2021] (reduction of a G_Q-stable lattice in the cohomological realisation; its
determinant is chi_cyc^{-1}; rhobar is isomorphic to E[p]^dual = Hom(E[p], F_p), which by the
Weil pairing is E[p](-1)). Assume:

1. E[p] is an irreducible G_Q-module;
2. p is supersingular for E;
3. (D) fails (not used in the proof; it only places the leaf in its parent's partition);
4. r = 1;
5. p >= 5, or p = 3 and a_3(E) = 0;
6. (FW2): there is a prime l != p with l || N such that rhobar|G_{Q_l} is a ramified extension
   0 -> mu -> rhobar|G_{Q_l} -> mu chi_cyc^{-1} -> 0, mu the non-trivial unramified quadratic
   character of G_{Q_l} (hypothesis (2) of [fouquetwan2021, Theorem 1.7] with k = 2).

Then Sha(E/Q) is finite, L'(E,1)/(Omega_E Reg(E/Q)) is a non-zero rational number, and

  ord_p( L'(E,1) / (Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l(E) / #E(Q)_tors^2 ),

with Omega_E the Neron period (the integral of |omega| over E(R), omega a Neron differential),
Reg(E/Q) the Neron–Tate regulator and c_l(E) = [E(Q_l) : E_0(Q_l)] (= 1 for l not dividing N).
This is the leaf's formula, since r = 1 and r! = 1. The hypotheses "non-CM", "not semistable"
and "(D) fails" are not used.

## Ledger steps used

- BSD.MOD (PROVEN): E is modular, with newform f_E in S_2(Gamma_0(N)), L(E,s) = L(f_E,s) entire,
  and (-1)^{r_an(E)} = w(E).
- BSD.R01.RANK (PROVEN): for r_an(E) <= 1, Sha(E/Q) is finite and rank E(Q) = r_an(E).
- BSD.R01.FORM.RAT1 (PROVEN): for r_an(E) = 1, L'(E,1)/(Omega_E Reg(E/Q)) is a non-zero
  rational number.
- BSD.R01.FORM.ISO (PROVEN): for an isogeny E -> E' over Q and a prime p, if Sha(E/Q)[p^infty]
  is finite then so is Sha(E'/Q)[p^infty], and the p-part P_p of the BSD formula holds for E if
  and only if it holds for E'. (P_p(E): Lambda(E)/(Omega_E Reg(E)) is a non-zero rational
  number, Lambda(E) = L^(r)(E,1)/r!, and ord_p(Lambda(E)/(Omega_E Reg(E))) =
  ord_p(#Sha(E)[p^infty] prod_l c_l(E) / #E(Q)_tors^2), same Neron-period convention.)
- BSD.R01.FORM.R1P3.KOBCOR (PROVEN): its Steps 1, 3, 4 and Remark 2, i.e. the hypothesis check
  of [bko2024, Corollary A.5] for a weight-2 newform with rational coefficients at a good
  non-ordinary prime, the reading of "the Iwasawa main conjecture for f" there as Kato's main
  conjecture over the cyclotomic Z_p-extension Q_infty (confirmed at its review by
  [bstw2024, proof of Corollary 10.2]), and the passage from A_f to E by Faltings' isogeny
  theorem. That step is for p = 3, a_3 = +-3 and semistable E; only the parts of its argument
  that do not use those hypotheses are reused, and they are re-checked below (Step 4).

No computation is used.

## Cited results

**[BKO] [bko2024, Corollary A.5]** (text read). Standing setting of Section A.3: f is a
normalised eigen-newform of weight 2 for Gamma_0(M) with p not dividing M; A_f a modular
abelian variety over Q associated to f; K_f the Hecke field; L a finite extension of Q_p
containing K_f and the roots of the Hecke polynomial of f at p; alpha, beta distinct roots of
that polynomial in L; N_alpha, N_beta the corresponding splittings of the Hodge filtration.
Corollary A.5: "Let p be a non-ordinary (good) prime for f. Suppose that ord_{s=1} L(f,s) = 1
and the Iwasawa main conjecture for f is true for p. Then, the p-part of the full Birch and
Swinnerton-Dyer conjecture (Bloch-Kato's tamagawa number conjecture) is true for f." Proof in
the source: choose alpha with the cyclotomic p-adic height for N_alpha non-trivial (possible by
Corollary A.3, which uses Theorem A.2 and [phi omega_f, omega_f] != 0, the latter shown in the
proof of Corollary A.4 for every good non-ordinary p), then argue as in Kobayashi's
Corollary 1.3(iii) (reference [33] of the source). The source puts no condition on p (beyond
good and non-ordinary), on a_p or on M.

**[bstw2024, Corollary 10.2 and its proof]** (text read; used only as confirmation of the reading
of [BKO], not applied). Statement: g in S_2(Gamma_0(N)) a newform with N square-free, p not
dividing 2N, a_p(g) = 0, ord_{s=1} L(s,g) = r <= 1 => p-part of BSD for A_g. Proof, r = 1: "In
view of Theorem 10.1 [and Lemma 9.16], Kato's main Conjecture 9.6 is true"; rank and finiteness
of Sha by Gross–Zagier–Kolyvagin; "In the r = 1 non-ordinary case, Kato's main conjecture in
combination with the lambda-adic Gross–Zagier formula implies the lambda-part of the Birch and
Swinnerton-Dyer formula, as observed by Kobayashi (cf. [Ko1], [Ko2], [BKO2, Cor. A.5])". So the
source feeds exactly [bstw2024, Conjecture 9.6] for g into [BKO]; square-free N is used there
only to obtain Conjecture 9.6 (via Theorem 10.1, Kobayashi's main conjecture). Here Conjecture
9.6 comes instead from [fouquetwan2021] (Step 3).

**[K9.6] [bstw2024, Conjecture 9.6]** (text read; "cf. [K, Conj. 12.10]"). For a newform h in
S_2(Gamma_0(N_h)) and a prime p: (a) X_st(h) is Lambda_{O_lambda}-torsion; (b) for
gamma = gamma_h as in [bstw2024, Lemma 2.5],
  xi( H^1(Z[1/p], T (x) Lambda) / Lambda_{O_lambda} z_gamma(h) ) = xi( X_st(h) )
in Lambda_{O_lambda} (x) Q_p, and even in Lambda_{O_lambda} if (irr_Q) holds for p != 2.
Definitions ([bstw2024, Sections 2.1.5, 3.1, 3.2.1, 9.1]): Lambda = Z_p[[Gamma]],
Gamma = Gal(Q_infty/Q); Psi: G_Q -> Gamma subset Lambda^x the canonical character; in
H^1(Z[1/p], T(1) (x) Lambda) = H^1(G_Sigma, T(1) (x) Lambda) "G_Q acts on Lambda via the inverse
Psi^{-1} of the canonical character" (Section 3.1); T is a G_Q-stable lattice in the
cohomological V, so T(1) is a lattice in the homological V_pE; z_gamma(h) lies in
H^1(Z[1/p], T(1) (x) Lambda) (x) Q_p (integral under (irr_Q)), the image of Kato's
z_gamma^{(p)} in the Delta-trivial summand. M = T(1) (x) Lambda^dual with "the G_Q-action on
Lambda^dual via the inverse of the canonical character Psi", Sigma the set of primes dividing
N_h p, S_st(h) = Ker( H^1(G_Sigma, M) -> prod_{v in Sigma, v not dividing p} H^1(Q_v, M) x
H^1(Q_p, M) ), X_st(h) = Hom_cont(S_st(h), Q_p/Z_p). The source does not say which
Lambda-module structure it puts on Lambda^dual and on the Pontryagin dual X_st; see
convention (C) in Step 3.

**[FW] [fouquetwan2021, Theorem 5.1]** (text read). p >= 3; f in S_k(Gamma_0(N p^r)) a
normalised eigencuspform, k >= 2. Assume: (1) rhobar_f is absolutely irreducible as a
G_{Q,Sigma}-representation; (2) (rhobar_f|G_{Q_p})^ss is not chibar (+) chi_cyc-bar chibar;
(3) there is l not dividing p with rhobar_f|G_{Q_l} a ramified extension
0 -> mu chi_cyc^{1-k/2} -> rhobar|G_{Q_l} -> mu chi_cyc^{-k/2} -> 0, mu: G_{Q_l} -> {+-1}
unramified, and mu non-trivial if rhobar_f|G_{Q_p} is irreducible. If l || N, the zeta morphism
is an isomorphism triv_{z(f)_Iw}: Delta_{Lambda_Iw}(T(f)_Iw) -> Lambda_Iw; "Equivalently,
conjecture [3.24] is true". Standing hypotheses of the body that are not repeated in the
statement (K5): Hypothesis HypTW of Section 2: (i) rhobar|G_{Q(sqrt(p*))} is absolutely
irreducible, p* = (-1)^{(p-1)/2} p; (ii) if rhobar|G_{Q_p} is an extension of chi_2 by chi_1,
then chi_1^{-1} chi_2 is not in {1, chibar_cyc}. Hypothesis HypNakamura of Section 3: if
(rhobar|G_{Q_p})^ss = chibar_1 (+) chibar_2 then chibar_1^{-1} chibar_2 != chibar_cyc.
Hypothesis HypEnL ("Henceforth, we consistently assume"): there is l || N, l != p, with
dim rhobar_f^{I_l} = 1.
Conjecture 1.5 ([fouquetwan2021, Conjecture 1.5], attributed to [kato2004, Conjecture 12.10]):
z(f)_Iw is a basis of the fundamental line Delta(M(f))_Iw = Det^{-1} RGamma_et(Z[1/p],
T (x) Lambda_Iw) (x) Det^{-1}(T (x) Lambda_Iw)(-1)^+; "Equivalently", char H^2_et(Z[1/p],
T (x) Lambda_Iw) = char H^1_et(Z[1/p], T (x) Lambda_Iw)/Lambda_Iw z(f)_Iw. Here
Lambda_Iw = Z_p[[Gamma_Iw]], Gamma_Iw = Gal(Q_infty/Q), RGamma_et(Z[1/p], -) is etale cohomology
of j_* along j: Spec Q -> Spec Z[1/p] (Section 1.1), and z(f)_Iw is Kato's zeta element
([fouquetwan2021, Theorem 1.4] = [kato2004, Theorems 12.4, 12.5]), the image of a generator of
the free rank-one module T(f)_Iw(-1)^+ under the {p}-partial zeta morphism ([fouquetwan2021,
Theorem 3.4]; unique if it exists).
Proof of [fouquetwan2021, Corollary 5.4], first sentence (text read): for an abelian variety
A/Q of GL_2-type of conductor N whose associated weight-two form f satisfies the assumptions
of Theorem 5.1, "According to theorem 5.1 conjecture [3.24] holds and the zeta morphism
triv_{z(A)_Iw}: Delta_{Lambda_Iw}(T_pA (x) Lambda_Iw) -> Lambda_Iw is an isomorphism." This
sentence does not use the hypothesis L(A,1) != 0 of Corollary 5.4 (that hypothesis is used only
afterwards, at the augmentation ideal).

**[3.13/3.14] [bstw2024, Theorems 3.13, 3.14, Lemma 3.4(i), Section 2.4.2]** (as recorded in
the first draft and accepted at its review, point R3): for alpha a root of x^2 - a_p x + p with
ord_p(alpha) < 1, the p-adic L-function L_{alpha,omega,gamma}(h) is characterised by values
e_p(zeta) L(1, h (x) psi_zeta^{-1}) / Omega^+_{omega,gamma}, where per(omega) =
Omega^+ gamma^+ + Omega^- gamma^-; Col_{eta_omega} o loc_p (z_gamma(h)) = L_{alpha,omega,gamma}(h)
and this is non-zero.

**[ADT]** [milne2006adt]: Chapter I, Corollary 2.3 (local Tate duality); Chapter I,
Theorem 4.10 (Poitou–Tate: Sha^1_S(K, M^D) and Sha^2_S(K, M) finite and in canonical perfect
duality; nine-term sequence); Chapter II, Proposition 1.1 (cohomology of a henselian trait);
Chapter II, Proposition 2.9 (H^r(U, F)(l) = H^r(G_S, M)(l)); excision for local cohomology
(Milne, Etale cohomology, III.1.28, as quoted in [milne2006adt, Chapter II, proof of
Theorem 2.3]).

**[faltings1983, Section 5, Korollar 2]** (as in BSD.R01.FORM.R1P3.KOBCOR): two elliptic curves
over Q whose L-functions agree are isogenous over Q.

**Standard facts** (not re-read; same status as in the ledger's other steps): Hasse's bound
|a_p| <= 2 sqrt(p) [silverman1986, Theorem V.1.1]; for good supersingular reduction the formal
group has height 2 and E[p] lies in the kernel of reduction [silverman2009, Chapter IV and
Theorem V.3.1]; local class field theory (the image of the inertia group I_K in G_K^ab is O_K^x
for a finite extension K/Q_p); the wild inertia group is a normal pro-p subgroup of I_K with
procyclic quotient of order prime to p; Shapiro's lemma; cup products and the invariant maps of
local class field theory commute with conjugation by elements of G_Q (inv_{sigma w}(sigma_* c)
= inv_w(c)); corestriction and restriction are adjoint for the Poitou–Tate pairing.

## Proof

Throughout, rho = rho_{E,p}: G_Q -> Aut(E[p]), T_pE the p-adic Tate module, A = E[p^infty],
g = f_E in S_2(Gamma_0(N)) (BSD.MOD). Since p is odd and of good reduction, p does not divide
2N. Hecke field K_g = Q, so O = O_lambda = Z_p and Lambda_O = Lambda.

### Step 1. a_p = 0.

For p >= 5: p | a_p and |a_p| <= 2 sqrt(p) < p (Hasse), so a_p = 0. For p = 3 it is
hypothesis 5. Hence the Hecke polynomial of g at p is X^2 + p.

### Step 2. Lemma 1 (local and quadratic-field irreducibility).

(a) Let P_p be the wild inertia subgroup of I_p and t the order of the cyclic group
rho(I_p)/rho(P_p). Then p^2 - 1 divides t.
(b) Let K' be a finite extension of Q_p inside Qbar_p with [K' : Q_p] <= 2 and residue field
F_p. Then E[p] (x) Fbar_p is an irreducible G_{K'}-module.

Proof. (a) Let 0 != P in E[p]. As E~[p](Fbar_p) = 0, P lies in the kernel of reduction and its
formal-group coordinate X(P) is a non-zero root in mbar of the p-series [p](X). Height 2 gives
[p](X) = pX + sum_{i >= 2} b_i X^i with p | b_i for i < p^2 and b_{p^2} a unit; the Newton polygon
of [p](X) up to degree p^2 is the segment from (1,1) to (p^2,0), so its p^2 - 1 non-zero roots in
the maximal ideal have valuation 1/(p^2 - 1). Hence p^2 - 1 divides the ramification index of
Q_p(P)/Q_p, hence that of Q_p(E[p])/Q_p, which is #rho(I_p). The image rho(P_p) is a normal
p-subgroup of rho(I_p) with cyclic quotient of order prime to p (a quotient of I_p/P_p), so it
is the Sylow p-subgroup and t is the prime-to-p part of #rho(I_p). As gcd(p^2 - 1, p) = 1,
p^2 - 1 divides t.
(b) Put I' = I_p ∩ G_{K'}, the inertia group of K'; [I_p : I'] <= [G_{Q_p} : G_{K'}] <= 2. Put
H = rho(I'), a subgroup of index <= 2 of rho(I_p). The group H ∩ rho(P_p) is a normal p-subgroup
of H and H/(H ∩ rho(P_p)) embeds in the cyclic group rho(I_p)/rho(P_p) (order t, prime to p)
with index <= 2; so H ∩ rho(P_p) is the Sylow p-subgroup S_H of H, and C' := H/S_H is cyclic of
order t' in {t, t/2}. By (a), (p^2 - 1)/2 divides t'.
Suppose E[p] (x) Fbar_p has a G_{K'}-stable line. In a suitable basis rho(G_{K'}) lies in the
upper triangular group B(Fbar_p), with diagonal characters chi_1, chi_2: G_{K'} -> Fbar_p^x.
Each chi_i(I') is finite of order prime to p (Fbar_p^x has no p-torsion); by local class field
theory it is a quotient of O_{K'}^x, of order prime to p, hence a quotient of
O_{K'}^x/(1 + m_{K'}) = F_p^x (1 + m_{K'} is pro-p). So chi_1(I') x chi_2(I') has exponent
dividing p - 1. Let delta: B -> (diagonal torus) be the diagonal map; its kernel is unipotent,
a p-group, so H ∩ ker(delta) is contained in S_H, and C' = H/S_H is a quotient of
delta(H) subset chi_1(I') x chi_2(I'). Hence the cyclic group C' has order t' dividing p - 1.
Then (p - 1)(p + 1)/2 divides p - 1, so (p + 1)/2 = 1, impossible for p >= 3. QED.

Consequences.
- (i) With K' = Q_p: E[p] is absolutely irreducible over G_{Q_p}, hence so is its dual
  rhobar = E[p]^dual (a line in the dual is stable iff its annihilator is); in particular rhobar
  is absolutely irreducible over G_Q and over G_{Q,Sigma}; and (E[p])^{G_{Q_p}} = 0, since a
  non-zero invariant vector spans a stable line. The same holds for (T'/p) for any G_Q-stable
  lattice T' in V_pE or in its dual or in a Tate twist (its reduction is E[p] or E[p]^dual up to
  a character twist, which preserves irreducibility).
- (ii) (rhobar|G_{Q_p})^ss = rhobar|G_{Q_p} is not a sum of two characters: hypothesis (2) of
  [FW] (and (1) of [fouquetwan2021, Theorem 1.7]) holds; HypNakamura is vacuous; HypTW(ii) is
  vacuous (rhobar|G_{Q_p} is not an extension of two characters).
- (iii) With K' = Q_p(sqrt(p*)) (x^2 - p* is Eisenstein, so K'/Q_p is totally ramified quadratic
  with residue field F_p): the decomposition group G_{K'} at the place above p induced by the
  fixed embedding Qbar -> Qbar_p is a subgroup of G_{Q(sqrt(p*))}, so rhobar|G_{Q(sqrt(p*))} is
  absolutely irreducible: HypTW(i) holds. (This is the non-split Cartan argument of the SS0FW
  review, written without identifying the image of inertia: (a) is the statement that the tame
  image has order divisible by p^2 - 1; it covers p = 3.)
- (iv) rhobar is odd: det rhobar = chibar_cyc^{-1} and chi_cyc(complex conjugation) = -1.
- (v) (irr_Q) of [bstw2024] holds for g; hence any two G_Q-stable lattices in V_pE are
  homothetic.
- (vi) HypEnL holds with the prime l of (FW2): l || N, l != p; the characters mu and
  mu chi_cyc^{-1} are unramified at l (chi_cyc is unramified at l != p), so I_l acts trivially on
  the sub and on the quotient of (FW2), and non-trivially on rhobar since the extension is
  ramified; hence rhobar^{I_l} is exactly the sub line, of dimension 1.

### Step 3. Lemma 2: Kato's main conjecture for g.

(1) The form (KFW). By Step 2, [FW] applies to f = g in S_2(Gamma_0(N)) (r = 0, k = 2, p >= 3):
(1) is consequence (i); (2) is (ii); (3) is (FW2) with mu non-trivial (as required since
rhobar|G_{Q_p} is irreducible); l || N by (FW2); the hidden hypotheses HypTW, HypNakamura,
HypEnL hold by (ii), (iii), (vi). E is an abelian variety of GL_2-type (dimension 1, Z in
End(E)) of conductor N whose associated weight-two form is g (BSD.MOD). So the first sentence of
the proof of [fouquetwan2021, Corollary 5.4] applies with A = E (it does not use L(A,1) != 0):
the zeta morphism trivialises Delta_{Lambda}(T_pE (x) Lambda) integrally, which by the
"Equivalently" clause of [fouquetwan2021, Conjecture 1.5] is the equality of ideals of Lambda
  (KFW) char H^2(Z[1/p], T_pE (x) Lambda) = char H^1(Z[1/p], T_pE (x) Lambda) / Lambda z(g)_Iw,
with H^q(Z[1/p], T_pE (x) Lambda) = lim_{n,m} H^q_et(Spec O_{Q_n}[1/p], j_*(T_pE/p^m)) (Kato's
definition, [fouquetwan2021, Section 1.1]), Q_n the n-th layer of Q_infty. This rests on the
proof of [fouquetwan2021, Corollary 5.4], i.e. on [FW] in the homological normalisation used by
the authors there, not on the literal statement of [fouquetwan2021, Theorem 1.7] (review
point R2 of the first draft).
Both sides of (KFW) are cohomology of one complex RGamma(Z[1/p], T_pE (x) Lambda). Whatever the
convention by which [fouquetwan2021] lets G_Q act on Lambda_Iw (through Psi or Psi^{-1}), the
two resulting Lambda-structures on H^1 and on H^2 differ simultaneously by the involution iota
of Lambda (iota(gamma) = gamma^{-1}), which maps characteristic ideals to characteristic ideals
and the submodule Lambda z to itself; so (KFW) holds for the natural Lambda-structure defined in
(2) below, which is the one we use from now on.

(2) Convention (C) and the natural Lambda-structures. For a closed subgroup H_n = G_{Q_n,Sigma}
of G = G_{Q,Sigma} (Sigma = {infty} and the primes dividing Np) and an H_n-cohomology group, let
gamma in Gamma_n = Gal(Q_n/Q) act by conjugation gamma_* (through any lift); this is the natural
action, for which restriction and corestriction are equivariant; in the limits over n it makes
lim_n H^q(H_n, T_pE/p^m), colim_n H^q(H_n, A) and their local analogues Lambda-modules (by
continuity). Convention (C):
- Lambda^dual = Hom_cont(Lambda, Q_p/Z_p) carries the Lambda-structure (lambda phi)(x) =
  phi(lambda x), and G_Q acts on it by sigma phi = Psi(sigma)^{-1} phi, as stated in
  [bstw2024, Section 9.1];
- the Pontryagin dual X = Hom_cont(S, Q_p/Z_p) of a discrete Lambda-module S carries
  (lambda f)(s) = f(iota(lambda) s), i.e. gamma acts by (gamma f)(s) = f(gamma^{-1} s) (the
  contragredient action).
[bstw2024] does not specify these two structures. Under (C), part (3) gives X_st(g) = H^2 with
its natural structure, which is how H^2 enters Kato's formulation (KFW), as the source's
attribution "cf. [K, Conj. 12.10]" of Conjecture 9.6 requires. If exactly one of the two
structures is taken the other way, the isomorphism of (3) becomes iota-semilinear and
xi(X_st(g)) is replaced by iota(xi(X_st(g))); the statement proved below is [K9.6] under (C).

Shapiro with the inverse character. Let Lambda_n = Z_p[Gamma_n] and, for a discrete or finite
G-module Y, let Y (x) Lambda_n^{(-)} be Y (x) Lambda_n with sigma acting by
sigma(y (x) x) = sigma y (x) [sigma]^{-1} x, and Lambda acting by multiplication on Lambda_n.
Claim: H^q(G, Y (x) Lambda_n^{(-)}) = H^q(H_n, Y) (Shapiro: Y (x) Lambda_n^{(-)} is the induced
module), and under this isomorphism multiplication by [gamma] corresponds to the natural action
gamma_*. Proof: both families are universal delta-functors in Y (coinduced G-modules are
H_n-acyclic), and multiplication by [gamma] and gamma_* are endomorphisms of delta-functors, so
it suffices to compare them in degree 0. An element x = sum_tau y_tau [tau] is G-invariant iff
y_{tau sigmabar^{-1}} = sigma y_tau for all sigma, tau; then y_1 lies in Y^{H_n} and
x = sum_sigmabar (sigma y_1) [sigmabar^{-1}], and x -> y_1 is the degree-0 isomorphism. The
coefficient of [1] in [gamma] x is y_{gamma^{-1}} = gammatilde y_1, i.e. [gamma] acts as
gamma_*. Transition maps: the projections Lambda_{n+1} -> Lambda_n correspond to corestriction,
and the norm maps Lambda_n -> Lambda_{n+1} ([tau] -> sum of its lifts) to restriction (check in
degree 0 in the same way: the coefficient of [1] is preserved).
Consequences: (2a) H^1(Z[1/p], T(1) (x) Lambda) of [bstw2024, Section 3.1] (G acting on Lambda via
Psi^{-1}) is lim_n H^1(H_n, T_pE) with its natural structure (this is also the source's Remark
in Section 3.1), after replacing T(1) by the homothetic lattice T_pE (consequence (v); a
homothety is an isomorphism of all modules involved and maps the zeta module to the zeta module
of the other lattice, so neither side of [K9.6](b) or (KFW) changes). (2b) Under (C), the map
delta_tau -> [tau^{-1}] (dual basis) is a Lambda-isomorphism Lambda_n^dual = Lambda_n (x) Q_p/Z_p
(since [gamma] delta_tau = delta_{gamma^{-1} tau}), so M = T_pE (x) Lambda^dual =
colim_n A (x) Lambda_n^{(-)} (transition maps the norm maps), and
H^1(G_Sigma, M) = colim_n H^1(H_n, A) = H^1(G_{Q_infty,Sigma}, A), H^1(Q_v, M) =
colim_n sum_{w | v} H^1(Q_{n,w}, A) = sum_{w | v} H^1(Q_{infty,w}, A) (semi-local Shapiro, same
computation over G_{Q_v}), Lambda-linearly for the natural structures. Hence
S_st(g) = Ker( H^1(G_{Q_infty,Sigma}, A) -> prod_{v in Sigma, v finite} prod_{w | v}
H^1(Q_{infty,w}, A) ) =: Sha^1_Sigma(Q_infty, A), Lambda-linearly.

(3) X_st(g) and H^2(Z[1/p], T_pE (x) Lambda) are isomorphic Lambda-modules (natural structure on
H^2, convention (C) on X_st); in particular their characteristic ideals coincide.
Proof. Write F = F_m = T_pE/p^m; A[p^m] = F^D (Cartier dual, Weil pairing); G_n = H_n;
H^q_Iw(G_Sigma, T) = lim_{n,m} H^q(G_n, F_m), H^q_Iw(Q_v, T) = lim_{n,m} sum_{w | v}
H^q(Q_{n,w}, F_m) (finite groups, exact limits), all with the natural action.
(b1) Comparison of j_* cohomology with Galois cohomology. Fix n, m; put U = Spec O_{Q_n}[1/p],
V = Spec O_{Q_n}[1/Np], Z = U \ V. By [ADT, II, Proposition 2.9], H^q(V, F) = H^q(G_n, F).
The sequence of the pair (U, V) and excision give ... -> sum_{w in Z} H^q_w(U_w^h, j_*F) ->
H^q(U, j_*F) -> H^q(V, F) -> sum_{w in Z} H^{q+1}_w(U_w^h, j_*F) -> ...; for each w the local
sequence H^q(U_w^h, j_*F) -> H^q(K_w, F) -> H^{q+1}_w(U_w^h, j_*F) -> H^{q+1}(U_w^h, j_*F),
with H^q(U_w^h, j_*F) = H^q(k_w, F^{I_w}) ([ADT, II, Proposition 1.1]), which vanishes for
q >= 2 and injects into H^q(K_w, F) for q = 1 (inflation), gives H^2_w = H^1(K_w, F)/H^1_ur and
H^3_w = H^2(K_w, F) (K_w the henselian field; its Galois cohomology is that of the completion).
Hence the exact sequence H^1(G_n, F) -> sum_{w | N} H^1(K_w, F)/H^1_ur -> H^2(U, j_*F) ->
H^2(G_n, F) -> sum_{w | N} H^2(K_w, F). All maps commute with gamma_* (they are natural and
gamma permutes the places w).
(b2) Iwasawa limit at w | l, l | N (l != p). The prime l is finitely decomposed in Q_infty and,
for n >= n_0, each w over l is inert in Q_{n+1}/Q_n (the local extension is the unramified
Z_p-extension of Q_l). H^1(K_w, F)/H^1_ur injects into H^1(I_w, F)^{G_{k_w}}, a subgroup of
the finite group H^1(I_w, F); these subgroups are eventually constant, equal to some B, on which
Gal(k_{w,n+1}/k_{w,n}) acts trivially, and corestriction in the unramified degree-p extension
is the trace, so the transition maps are eventually multiplication by p on the finite p-group
B: the inverse limit is 0. Hence H^2(Z[1/p], T_pE (x) Lambda) =
Ker( H^2_Iw(G_Sigma, T) -> sum_{l | N} H^2_Iw(Q_l, T) ).
(b3) Poitou–Tate. [ADT, I, Theorem 4.10] gives 0 -> Sha^2(G_n, F) -> H^2(G_n, F) ->
sum_{v in Sigma} H^2(Q_{n,v}, F) and a perfect pairing Sha^2(G_n, F) x Sha^1(G_n, A[p^m]) ->
Q/Z; it satisfies <gamma_* a, gamma_* b> = <a, b> (cup products and local invariants commute
with conjugation), <cor a, b> = <a, res b>, and is compatible with the maps in m. The
archimedean terms vanish (p odd). Passing to the limit,
Ker( H^2_Iw(G_Sigma, T) -> sum_{v in Sigma finite} H^2_Iw(Q_v, T) ) = lim_{n,m} Sha^2(G_n, F_m)
= Hom( colim_{n,m} Sha^1(G_n, A[p^m]), Q_p/Z_p ) = Hom( Sha^1_Sigma(Q_infty, A), Q_p/Z_p ),
and by the invariance of the pairing this isomorphism carries gamma_* on the left to the
contragredient action f -> f o gamma_*^{-1} on the right. By (2b) and (C) the right-hand side is
X_st(g), Lambda-linearly (Lambda-linearity follows from Gamma-equivariance by Z_p-linearity and
continuity).
(b4) The local term at p. By [ADT, I, Corollary 2.3], H^2(Q_{n,p}, F_m) is dual to
H^0(Q_{n,p}, A[p^m]) (Q_{n,p} the unique place over p), so H^2_Iw(Q_p, T) is dual to
H^0(Q_{infty,p}, A). The group A^{G_{Q_infty,p}}[p] = E[p]^{G_{Q_infty,p}} is a finite p-group with
an action of the pro-p group Gal(Q_{infty,p}/Q_p); if non-zero it has a non-zero fixed vector,
which is G_{Q_p}-invariant in E[p], contradicting consequence (i). So H^2_Iw(Q_p, T) = 0.
Combining (b2), (b3), (b4): H^2(Z[1/p], T_pE (x) Lambda) = X_st(g) as Lambda-modules. QED (3).

(4) The zeta modules agree. In [K9.6] the zeta module is Lambda z_{gamma_g}(g), z_gamma(g) the
image of Kato's z_gamma^{(p)} in the Delta-trivial summand ([bstw2024, Section 3.2.1]), with
gamma_g = gamma_g^+ + gamma_g^-, gamma_g^{+-} generators of the free rank-one Z_p-modules
T_O^{+-} of the integral cohomological lattice ((irr_Q) and [bstw2024, Lemma 2.5(ii)]). In
(KFW) it is Lambda z(g)_Iw, the image of a generator of T(g)_Iw(-1)^+ (for the homological
lattice T_pE, T_pE(-1) is the cohomological lattice, so T_pE(-1)^+ = T_O^+) under Kato's
{p}-partial zeta morphism ([fouquetwan2021, Theorem 3.4], attributed to [kato2004,
Theorem 12.5]). It remains to see that gamma -> z_gamma(g) depends only on gamma^+. Let
alpha = sqrt(-p), a root of X^2 + p (Step 1), with ord_p(alpha) = 1/2 < 1, and 0 != omega in S_F.
By [3.13/3.14], L_{alpha,omega,gamma}(g) depends on gamma only through gamma^+ (for gamma^+,
gamma^- non-zero), and Phi(z_gamma(g)) = L_{alpha,omega,gamma}(g) != 0 for the Lambda-linear map
Phi = Col_{eta_omega} o loc_p. The module H^1(Z[1/p], T_pE (x) Lambda) (x) Q_p is torsion-free
of rank one ([bstw2024, Section 3.1] under (irr_Q); rank one by [kato2004, Theorem 12.4] as
restated in [fouquetwan2021, Theorem 1.4]), so ker(Phi), which meets Lambda z_gamma(g) in 0, has
rank 0 and is torsion, hence 0. For delta in V^- non-zero and gamma^+ != 0,
gamma^+ + 2 delta and gamma^+ + delta have the same + component, so their zeta elements agree,
and by linearity z_delta(g) = 0. Hence z_{gamma_g}(g) = z_{gamma_g^+}(g) and
Lambda z_{gamma_g}(g) = Lambda z(g)_Iw. The remaining identification (bstw's z_gamma^{(p)} and
FW's zeta morphism are both Kato's object of [kato2004, Theorem 12.5], both p-partial) is taken
from the sources' definitions, as accepted at the review of the first draft (point R3).

(5) Conclusion. By (2a), (3), (4), under convention (C), (KFW) is the equality [K9.6](b) for g,
in Lambda_O = Lambda (as (irr_Q) holds and p != 2). [K9.6](a): X_st(g) = H^2 has the
characteristic ideal of the quotient of the torsion-free rank-one module H^1 by the non-zero
submodule Lambda z(g)_Iw, which is non-zero; so X_st(g) is torsion. Hence Kato's main
conjecture holds for g at p, both in Kato's own formulation (KFW) over Q_infty and as
[bstw2024, Conjecture 9.6]. QED Lemma 2.

### Step 4. Application of [BKO].

Hypotheses of [BKO, Corollary A.5] for f = g, clause by clause (K5/K13):
- f is a normalised eigen-newform of weight 2 for Gamma_0(M) with M = N (BSD.MOD), and p does
  not divide M (good reduction).
- The Hecke field is K_f = Q; the Hecke polynomial at p is X^2 + p (Step 1), whose roots
  alpha, beta = +-sqrt(-p) are distinct (p != 0); L := Q_p(sqrt(-p)) contains K_f and both roots.
  So the setting of Section A.3 exists. (As in BSD.R01.FORM.R1P3.KOBCOR, Remark 2: X^2 + p is
  irreducible over Q_p, its roots having valuation 1/2, so [BKO, Corollary A.3] gives the
  non-triviality of the p-adic height used in the proof of Corollary A.5; this is internal to
  the source's proof.)
- p is a non-ordinary good prime for f: a_p(f) = 0 is not a p-adic unit.
- ord_{s=1} L(f,s) = ord_{s=1} L(E,s) = r_an(E) = 1 (BSD.MOD, hypothesis 4).
- "The Iwasawa main conjecture for f is true for p": read, as in BSD.R01.FORM.R1P3.KOBCOR
  Step 3, as Kato's main conjecture for f over the cyclotomic Z_p-extension Q_infty/Q; the review
  of that step confirmed this reading by [bstw2024, proof of Corollary 10.2], which feeds
  exactly [bstw2024, Conjecture 9.6] for g into [BKO, Corollary A.5]. Lemma 2 gives it in both
  forms: (KFW), Kato's formulation [kato2004, Conjecture 12.10] over Q_infty as stated in
  [fouquetwan2021, Conjecture 1.5], and [bstw2024, Conjecture 9.6] (under convention (C)). For
  p odd, Kato's formulation over Q(mu_{p^infty}) restricted to the Delta-trivial component is
  the formulation over Q_infty (Delta has order prime to p; BSD.R01.FORM.R1P3.KOBCOR Step 2 and
  [bstw2024, Section 3.1, Remark]); the other Delta-components are not supplied, exactly as in
  BSD.R01.FORM.R1P3.KOBCOR, and they are not what [bstw2024] supplies in Corollary 10.2 either.
- No other hypothesis appears in [BKO, Section A.3] or Corollary A.5 (no condition on the level,
  on p beyond good non-ordinary, or on a_p).

Hence the p-part of the full BSD conjecture holds for f, i.e. for a modular abelian variety
A_f over Q associated to f. As K_f = Q, A_f is an elliptic curve over Q with
L(A_f, s) = L(f, s) = L(E, s), so A_f is isogenous to E over Q by [faltings1983, Section 5,
Korollar 2]. For the elliptic curve A_f the p-part of the BSD formula is P_p(A_f) in the sense
of BSD.R01.FORM.ISO (the Neron period of A_f; any period convention differing by the number of
real components, a factor in {1, 2}, gives the same p-adic valuation as p is odd). The torsion
term needs no interpretation: A_f[p] = E[p] as G_Q-modules. (Every isogeny E -> A_f over Q is
psi o [m] with psi: E -> A_f cyclic; if p divided deg psi, the cyclic G_Q-stable group ker psi
would contain a unique, hence G_Q-stable, subgroup of order p, a G_Q-stable line in E[p],
contradicting hypothesis 1; so psi has degree prime to p and restricts to a G_Q-isomorphism
E[p] -> A_f[p].) Hence A_f(Q)[p] = 0 and E(Q)[p] = 0 (a rational point of order p would span a
stable line), and ord_p of both torsion orders is 0. (If "BSD for f" is read as the statement for the motive of f, which depends
only on the isogeny class, the passage to A_f is vacuous.)

### Step 5. Transfer to E.

By BSD.R01.RANK (r_an(E) = 1), rank E(Q) = 1 and Sha(E/Q) is finite; Sha(A_f/Q)[p^infty] is
finite by BSD.R01.FORM.ISO (applied to an isogeny E -> A_f) or directly by [BKO]. By
BSD.R01.FORM.ISO applied to an isogeny A_f -> E, P_p(A_f) (Step 4) gives P_p(E):
  ord_p( L'(E,1)/(Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q)[p^infty] prod_l c_l(E) / #E(Q)_tors^2 ),
with L'(E,1)/(Omega_E Reg(E/Q)) a non-zero rational number (BSD.R01.FORM.RAT1). Since Sha(E/Q)
is finite, ord_p #Sha(E/Q) = ord_p #Sha(E/Q)[p^infty]. This is the leaf's formula with r = 1.
QED.

## Hypotheses of the results applied (K13 table)

| Source clause | Where it is established | Check |
|---|---|---|
| [FW] p >= 3 | statement: p odd | OK |
| [FW] f in S_k(Gamma_0(N p^r)) normalised eigencuspform, k >= 2 | g = f_E, k = 2, r = 0 (BSD.MOD) | OK |
| [FW] (1) rhobar_f absolutely irreducible over G_{Q,Sigma} | Step 2 (i) | OK |
| [FW] (2) (rhobar_f|G_{Q_p})^ss != chibar + chibar_cyc chibar | Step 2 (ii) | OK |
| [FW] (3) l not dividing p, ramified extension of mu chi^{-1} by mu, mu unramified, non-trivial as rhobar|G_{Q_p} irreducible | hypothesis 6 (FW2) | OK |
| [FW] l || N | (FW2) | OK |
| [FW] hidden: HypTW(i) | Step 2 (iii) (Lemma 1(b) with K' = Q_p(sqrt(p*))) | OK |
| [FW] hidden: HypTW(ii), HypNakamura | Step 2 (ii), vacuous | OK |
| [FW] hidden: HypEnL | Step 2 (vi) | OK |
| [fouquetwan2021, proof of Cor 5.4]: A/Q GL_2-type, conductor N, associated form satisfying Thm 5.1 | A = E, form g (BSD.MOD) | OK; L(A,1) != 0 not used by the sentence applied |
| [K9.6]: newform of weight 2, Gamma_0; (irr_Q) for integrality; gamma = gamma_g | Step 2 (v), Step 3 (4) | OK under convention (C) |
| [BKO A.3]: weight-2 eigen-newform for Gamma_0(M), p not dividing M | M = N, good reduction | OK |
| [BKO A.3]: alpha != beta roots of the Hecke polynomial | X^2 + p, roots +-sqrt(-p) | OK |
| [BKO A.5]: p non-ordinary good | a_p = 0 (Step 1) | OK |
| [BKO A.5]: ord_{s=1} L(f,s) = 1 | hypothesis 4, BSD.MOD | OK |
| [BKO A.5]: Iwasawa main conjecture for f at p | Lemma 2 (KFW) and [K9.6]; reading as in BSD.R01.FORM.R1P3.KOBCOR | OK |
| [BKO A.5] conclusion: p-part of BSD for f (A_f) | Step 4; transfer Step 5 | not stronger than the source |

## Review points (explicit; nothing below is claimed beyond what is written)

- R1. Change from the first draft: the auxiliary field L, the twist g', [friedberghoffstein1995]
  and [bstw2024, Propositions 9.18, 11.3, 11.11, Corollary 9.23] are no longer used. The
  rank-one deduction is [bko2024, Corollary A.5] (published, refereed), the deduction used by
  [bstw2024] itself for r = 1 in the proof of Corollary 10.2.
- R2. [fouquetwan2021] is a preprint (arXiv v3). The main conjecture is taken from the first
  sentence of the proof of its Corollary 5.4 (homological form T_pA (x) O_Iw, over Q_infty),
  which does not use L(A,1) != 0; the hidden hypotheses HypTW, HypNakamura, HypEnL are checked
  in Step 2.
- R3. Lemma 2(4): the remaining identification of bstw's z_gamma^{(p)} with FW's zeta morphism is
  citation-level (both attributed to [kato2004, Theorem 12.5]); [kato2004] was not opened.
- R4. Convention (C): [bstw2024] does not state the Lambda-structures on Lambda^dual and on
  Pontryagin duals. Lemma 2(3) proves X_st = H^2 under (C) and records that the other choice
  replaces xi(X_st) by its iota-image. The hypothesis of [bko2024, Corollary A.5] is in any case
  supplied in Kato's own formulation (KFW), which involves no such choice.
- R5. The reading of "the Iwasawa main conjecture for f" in [bko2024, Corollary A.5] is that of
  the PROVEN step BSD.R01.FORM.R1P3.KOBCOR (Kato's conjecture over Q_infty), confirmed at its
  review by [bstw2024, proof of Corollary 10.2]. Kobayashi's argument referred to in the proof of
  Corollary A.5 (reference [33] there) was not opened.
- R6. Hasse's bound, formal-group facts, local class field theory, Shapiro's lemma, the
  conjugation invariance of the Poitou–Tate pairing and Faltings' isogeny theorem are standard
  facts cited without re-reading (same status as in the ledger's other steps).
