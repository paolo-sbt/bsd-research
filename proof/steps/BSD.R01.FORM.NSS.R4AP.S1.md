# BSD.R01.FORM.NSS.R4AP.S1 — supersingular p = 3, a_3 = +-3, rank one, an (FW2) prime l || N

Method (Iwasawa main conjectures): Kato's main conjecture for g = f_E at p = 3 over the
cyclotomic Z_3-extension Q_infty, obtained from [fouquetwan2021, Theorem 5.1] (= Theorem 1.7 of
its introduction) in the homological form used by the authors in the first sentence of the proof
of [fouquetwan2021, Corollary 5.4]; its hypotheses are checked at p = 3 exactly as in the PROVEN
steps BSD.R01.FORM.NSS.SS0FW (Steps 2-3) and BSD.R01.FORM.NSS.SS1FW (Step 2), whose argument does
not use a_p and is repeated below (Lemma 1). Then the rank-one deduction [bko2024, Corollary A.5],
read and checked for p = 3, a_3 = +-3 in the PROVEN step BSD.R01.FORM.R1P3.KOBCOR (Steps 1, 3, 4
and Remark 2), whose argument is repeated below without semistability. Sprung's form
[sprung2012, Conjecture 7.20] at eta = 1 (the hypothesis (H) of KOBCOR) is derived in Step 4 as a
supplementary form; it is not needed for the application of [bko2024, Corollary A.5], whose
hypothesis is supplied in Kato's own formulation, as accepted at the review of SS1FW.

Source texts. No new source text was read for this attempt. Every quotation and clause list of
[fouquetwan2021], [bko2024] and [sprung2012] below is taken from the PROVEN steps
bsd-research/proof/steps/BSD.R01.FORM.NSS.SS1FW.md and
bsd-research/proof/steps/BSD.R01.FORM.R1P3.KOBCOR.md and from their review reports
bsd-research-ops/ledger/reviews/BSD.R01.FORM.NSS.SS1FW.verify-proofs.md and
bsd-research-ops/ledger/reviews/BSD.R01.FORM.R1P3.KOBCOR.verify-proofs.md, where the source
texts were compared clause by clause (fouquetwan2021 = arXiv:2107.13726v3, LaTeX source;
bko2024 = J. Inst. Math. Jussieu 23 (2024), published open-access PDF; sprung2012 =
arXiv:0903.3419v2, Section 7.2).

## Statement

**Theorem.** Let E/Q be an elliptic curve without CM that is not semistable, of conductor N, with
r = r_an(E) <= 1, and let p be an odd prime of good reduction for E; a_p = p + 1 - #E~(F_p); p is
supersingular for E if p | a_p. Let rhobar = rhobar_{f_E} be the residual representation mod p of
the newform f_E of E in the normalisation of [fouquetwan2021] (reduction of a G_Q-stable lattice
in the cohomological realisation; det rhobar = chibar_cyc^{-1}; rhobar is isomorphic to
E[p]^dual = Hom(E[p], F_p), which by the Weil pairing is E[p](-1)). Assume:

1. E[p] is an irreducible G_Q-module;
2. p is supersingular for E;
3. (D) fails (not used in the proof; it only places the leaf in its parent's partition);
4. r = 1;
5. p = 3 and a_3(E) is 3 or -3;
6. (FW2): there is a prime l != p with l || N such that rhobar|G_{Q_l} is a ramified extension
   0 -> mu -> rhobar|G_{Q_l} -> mu chi_cyc^{-1} -> 0, mu the non-trivial unramified quadratic
   character of G_{Q_l} (hypothesis (2) of [fouquetwan2021, Theorem 1.7] with k = 2; it is
   hypothesis (3) of the body version [fouquetwan2021, Theorem 5.1]).

Then Sha(E/Q) is finite, L'(E,1)/(Omega_E Reg(E/Q)) is a non-zero rational number, and

  ord_3( L'(E,1) / (Omega_E Reg(E/Q)) ) = ord_3( #Sha(E/Q) prod_l c_l(E) / #E(Q)_tors^2 ),

with Omega_E the Neron period (the integral of |omega| over E(R), omega a Neron differential),
Reg(E/Q) the Neron-Tate regulator and c_l(E) = [E(Q_l) : E_0(Q_l)] (= 1 for l not dividing N).
This is the leaf's formula, since r = 1, r! = 1 and p = 3. The hypotheses "non-CM", "not
semistable" and "(D) fails" are not used. (The fact that a_3 is 0, 3 or -3 for supersingular 3,
by Hasse's bound, is not used: hypothesis 5 states a_3 = +-3.)

## Ledger steps used

- BSD.MOD (PROVEN): E is modular, with newform f_E in S_2(Gamma_0(N)), L(E,s) = L(f_E,s) entire.
- BSD.R01.RANK (PROVEN): for r_an(E) <= 1, Sha(E/Q) is finite and rank E(Q) = r_an(E).
- BSD.R01.FORM.RAT1 (PROVEN): for r_an(E) = 1, L'(E,1)/(Omega_E Reg(E/Q)) is a non-zero rational
  number.
- BSD.R01.FORM.ISO (PROVEN): for an isogeny E -> E' over Q and a prime p, if Sha(E/Q)[p^infty] is
  finite then so is Sha(E'/Q)[p^infty], and the p-part P_p of the BSD formula holds for E if and
  only if it holds for E'. (P_p(E): Lambda(E)/(Omega_E Reg(E)) is a non-zero rational number,
  Lambda(E) = L^(r)(E,1)/r!, and ord_p(Lambda(E)/(Omega_E Reg(E))) =
  ord_p(#Sha(E)[p^infty] prod_l c_l(E) / #E(Q)_tors^2), same Neron-period convention.)
- BSD.R01.FORM.R1P3.KOBCOR (PROVEN; stated for semistable E under a main-conjecture hypothesis
  (H), so its statement is NOT applied here): its reading of [bko2024, Corollary A.5] is reused,
  namely the hypothesis check for a weight-2 newform with rational coefficients at a good prime p
  = 3 with a_3 = +-3 (its Step 1), the reading of "the Iwasawa main conjecture for f" as Kato's
  main conjecture over Q_infty (its Step 3, confirmed at its review by [bstw2024, proof of
  Corollary 10.2]), the passage A_f -> E (its Step 4), the non-degeneracy of the 3-adic height
  for an Eisenstein Hecke polynomial (its Remark 2), and its Delta-descent (Step 2) for the
  supplementary form of Step 4 below. None of these parts uses semistability or square-free N;
  each is re-written below for the present E.
- BSD.R01.FORM.NSS.SS1FW (PROVEN; stated under "p >= 5 or a_3 = 0", so its statement is NOT
  applied here): the arguments of its Step 2 (Lemma 1, hypotheses of [fouquetwan2021,
  Theorem 5.1]), Step 3 parts (1) and (3) (the form (KFW) and H^2 = dual of the fine Selmer group)
  and Step 4 (application of [bko2024, Corollary A.5], torsion) are reused. Its hypothesis 5 is
  used there only in Step 1 (a_p = 0) and, through alpha = sqrt(-p), in Step 3(4) and the
  [bstw2024] form [K9.6]; none of these is used here. The reused parts are repeated below.
- BSD.R01.FORM.NSS.SS0FW (PROVEN): its Steps 2-3 check the hypotheses of [fouquetwan2021,
  Theorem 1.7] for every odd supersingular p, p = 3 included, without using a_p; Lemma 1 below
  is the version of that check written in SS1FW, repeated here in full.

No computation is used.

## Cited results

**[FW] [fouquetwan2021, Theorem 5.1]** (clauses as compared with the source text in the SS1FW
review, Section 2). p >= 3; f in S_k(Gamma_0(N p^r)) a normalised eigencuspform, k >= 2. Assume:
(1) rhobar_f is absolutely irreducible as a G_{Q,Sigma}-representation; (2)
(rhobar_f|G_{Q_p})^ss is not chibar (+) chibar_cyc chibar; (3) there is l not dividing p with
rhobar_f|G_{Q_l} a ramified extension 0 -> mu chi_cyc^{1-k/2} -> rhobar|G_{Q_l} ->
mu chi_cyc^{-k/2} -> 0, mu: G_{Q_l} -> {+-1} unramified, and mu non-trivial if rhobar_f|G_{Q_p}
is irreducible. If l || N, the zeta morphism is an isomorphism triv_{z(f)_Iw}:
Delta_{Lambda_Iw}(T(f)_Iw) -> Lambda_Iw; "Equivalently, conjecture [3.24] is true". No condition
on a_p appears. Extra clause of [fouquetwan2021, Theorem 1.7]: rhobar odd. Standing hypotheses of
the body (K5): HypTW of Section 2: (i) rhobar|G_{Q(sqrt(p*))} absolutely irreducible,
p* = (-1)^{(p-1)/2} p; (ii) if rhobar|G_{Q_p} is an extension of chi_2 by chi_1, then
chi_1^{-1} chi_2 is not in {1, chibar_cyc}. HypNakamura of Section 3: if
(rhobar|G_{Q_p})^ss = chibar_1 (+) chibar_2 then chibar_1^{-1} chibar_2 != chibar_cyc. HypEnL:
there is l || N, l != p, with dim rhobar_f^{I_l} = 1.
Proof of [fouquetwan2021, Corollary 5.4], first sentence: for an abelian variety A/Q of
GL_2-type of conductor N whose associated weight-two form satisfies the assumptions of
Theorem 5.1, "According to theorem 5.1 conjecture [3.24] holds and the zeta morphism
triv_{z(A)_Iw}: Delta_{O_Iw}(T_pA (x) O_Iw) -> O_Iw is an isomorphism." This sentence does not use
the hypothesis L(A,1) != 0 of Corollary 5.4 (SS1FW review, Section 1).
[fouquetwan2021, Conjecture 1.5] (attributed to [kato2004, Conjecture 12.10]), "Equivalently"
clause: char H^2_et(Z[1/p], T (x) Lambda_Iw) = char H^1_et(Z[1/p], T (x) Lambda_Iw) /
Lambda_Iw z(f)_Iw, with Lambda_Iw = Z_p[[Gal(Q_infty/Q)]], RGamma_et(Z[1/p], -) etale cohomology of
j_* along j: Spec Q -> Spec Z[1/p] in the limit over the layers Q_n of Q_infty (Section 1.1), and
z(f)_Iw Kato's zeta element ([fouquetwan2021, Theorem 1.4] = [kato2004, Theorems 12.4, 12.5]),
the image of a generator of T(f)_Iw(-1)^+ under the {p}-partial zeta morphism
([fouquetwan2021, Theorem 3.4]).

**[BKO] [bko2024, Corollary A.5]** (clauses as compared with the published text in the KOBCOR
review). Standing setting of Section A.3 (p. 1452): f a normalised eigen-newform of weight 2 for
Gamma_0(M) with p not dividing M; A_f a modular abelian variety over Q associated to f; K_f the
Hecke field; L a finite extension of Q_p containing K_f and the roots alpha, beta of the Hecke
polynomial X^2 - a_p(f) X + p, taken distinct; N_alpha, N_beta the corresponding splittings of
the Hodge filtration. Corollary A.5 (p. 1453): "Let p be a non-ordinary (good) prime for f.
Suppose that ord_{s=1} L(f,s) = 1 and the Iwasawa main conjecture for f is true for p. Then, the
p-part of the full Birch and Swinnerton-Dyer conjecture (Bloch-Kato's tamagawa number
conjecture) is true for f." The source puts no condition on p beyond good and non-ordinary, on
a_p or on M. Theorem A.2, Corollaries A.3, A.4 (p. 1453): used only in Remark 2 below (internal to
the source's proof of Corollary A.5).

**[sprung2012]** arXiv:0903.3419v2, Section 7.2 (as recorded in KOBCOR): notation K_n =
Q(mu_{3^{n+1}}), K_infty, Delta = Gal(K_0/Q), Lambda = Z_3[[Gal(K_infty/Q)]], T = T_3E;
H^1(T) = projlim_n H^1(Spec O_{K_n}[1/3], j_*T) and Z(T) the Lambda-submodule generated by Kato's
zeta elements (Definition 7.12); Sel^0(E/K_infty) = ker(Sel(E/K_infty) -> E(K_{infty,p}) (x)
Q_3/Z_3) and X^0(E/K_infty) its Pontryagin dual (Definition 7.13); the sentence before
Conjecture 7.20 ("Since p is odd supersingular, Kato's main conjecture [Ka, Conjecture 12.10]
reads:"); Conjecture 7.20 ("(Kato). For a character eta: Delta -> Z_p^x,
Char X^0(E/K_infty)^eta = Char H^1(T)^eta / Z(T)^eta"). Used only in Step 4 (supplementary form).

**[ADT]** [milne2006adt]: Chapter I, Corollary 2.3 (local Tate duality); Chapter I, Theorem 4.10
(Poitou-Tate: Sha^1_S(K, M^D) and Sha^2_S(K, M) finite and in canonical perfect duality; nine-term
sequence); Chapter II, Proposition 1.1 (cohomology of a henselian trait); Chapter II,
Proposition 2.9 (H^r(U, F)(l) = H^r(G_S, M)(l)); excision for local cohomology (Milne, Etale
cohomology, III.1.28, as quoted in [milne2006adt, Chapter II, proof of Theorem 2.3]).

**[faltings1983, Section 5, Korollar 2]**: two elliptic curves over Q whose L-functions agree are
isogenous over Q.

**Standard facts** (not re-read; same status as in SS1FW): for good supersingular reduction the
formal group has height 2 and E[p] lies in the kernel of reduction [silverman2009, Chapter IV and
Theorem V.3.1]; local class field theory (the image of the inertia group I_K in G_K^ab is O_K^x);
the wild inertia group is a normal pro-p subgroup of I_K with procyclic quotient of order prime
to p; Shapiro's lemma; inflation-restriction; cup products and local invariants commute with
conjugation by elements of G_Q; corestriction and restriction are adjoint for the Poitou-Tate
pairing; the Weil bound for the Frobenius eigenvalues of T_pE at a prime of good reduction
l != p (absolute value sqrt(l)) [silverman2009, Theorem V.1.1 and Section V.2].

## Proof

Throughout p = 3, rho = rho_{E,3}: G_Q -> Aut(E[3]), T_3E the 3-adic Tate module,
A = E[3^infty], g = f_E in S_2(Gamma_0(N)) (BSD.MOD). Since 3 is a prime of good reduction, 3 does
not divide N, and 2N is prime to 3. The Hecke field of g is Q (its coefficients are the integers
a_n(E)), so O = Z_3 and Lambda_O = Lambda = Z_3[[Gamma]], Gamma = Gal(Q_infty/Q), Q_infty the
cyclotomic Z_3-extension of Q with layers Q_n. Sigma = {infty} together with the primes dividing
3N.

### Step 1. The Hecke polynomial at 3.

By hypothesis 5, a_3(g) = a_3(E) = epsilon 3 with epsilon in {1, -1}, so the Hecke polynomial of g
at 3 is P(X) = X^2 - 3 epsilon X + 3. It is 3-Eisenstein (3 | 3 epsilon, 3 | 3, 9 does not divide
3), hence irreducible over Q_3, and its two roots alpha, beta in Qbar_3 have ord_3 = 1/2. Its
discriminant is 9 - 12 = -3 != 0, so alpha != beta. Explicitly alpha, beta =
(3 epsilon +- sqrt(-3))/2 lie in L := Q_3(sqrt(-3)), which contains K_g = Q. Since a_3(g) is
divisible by 3, it is not a 3-adic unit: 3 is a non-ordinary good prime for g.

### Step 2. Lemma 1 (local and quadratic-field irreducibility at p = 3).

(This is Lemma 1 of SS1FW; its proof uses only that p is odd and of good supersingular
reduction, not the value of a_p. It is written here for general odd p and applied with p = 3.)

(a) Let P_p be the wild inertia subgroup of I_p and t the order of the cyclic group
rho(I_p)/rho(P_p). Then p^2 - 1 divides t.
(b) Let K' be a finite extension of Q_p inside Qbar_p with [K' : Q_p] <= 2 and residue field F_p.
Then E[p] (x) Fbar_p is an irreducible G_{K'}-module.

Proof. (a) Let 0 != P in E[p]. As E~[p](Fbar_p) = 0 (supersingular), P lies in the kernel of
reduction and its formal-group coordinate X(P) is a non-zero root in mbar of the p-series [p](X).
Height 2 gives [p](X) = pX + sum_{i >= 2} b_i X^i with p | b_i for i < p^2 and b_{p^2} a unit; the
Newton polygon of [p](X) up to degree p^2 is the segment from (1,1) to (p^2,0), so its p^2 - 1
non-zero roots in the maximal ideal have valuation 1/(p^2 - 1). Hence p^2 - 1 divides the
ramification index of Q_p(P)/Q_p, hence that of Q_p(E[p])/Q_p, which is #rho(I_p). The image
rho(P_p) is a normal p-subgroup of rho(I_p) with cyclic quotient of order prime to p (a quotient
of I_p/P_p), so it is the Sylow p-subgroup and t is the prime-to-p part of #rho(I_p). As
gcd(p^2 - 1, p) = 1, p^2 - 1 divides t.
(b) Put I' = I_p ∩ G_{K'}, the inertia group of K'; [I_p : I'] <= [G_{Q_p} : G_{K'}] <= 2. Put
H = rho(I'), of index <= 2 in rho(I_p). The group H ∩ rho(P_p) is a normal p-subgroup of H and
H/(H ∩ rho(P_p)) embeds in the cyclic group rho(I_p)/rho(P_p) (order t, prime to p) with index
<= 2; so H ∩ rho(P_p) is the Sylow p-subgroup S_H of H, and C' := H/S_H is cyclic of order t' in
{t, t/2}. By (a), (p^2 - 1)/2 divides t'.
Suppose E[p] (x) Fbar_p has a G_{K'}-stable line. In a suitable basis rho(G_{K'}) lies in the
upper triangular group B(Fbar_p), with diagonal characters chi_1, chi_2: G_{K'} -> Fbar_p^x. Each
chi_i(I') is finite of order prime to p; by local class field theory it is a quotient of
O_{K'}^x of order prime to p, hence a quotient of O_{K'}^x/(1 + m_{K'}) = F_p^x (1 + m_{K'} is
pro-p). So chi_1(I') x chi_2(I') has exponent dividing p - 1. The kernel of the diagonal map
delta: B -> (diagonal torus) is unipotent, a p-group, so H ∩ ker(delta) is contained in S_H, and
C' = H/S_H is a quotient of delta(H), contained in chi_1(I') x chi_2(I'). Hence the cyclic group C'
has order t' dividing p - 1. Then (p - 1)(p + 1)/2 divides p - 1, so (p + 1)/2 = 1, impossible
for p >= 3. At p = 3 explicitly: 8 divides t, 4 divides t', and t' divides 2. QED.

Consequences (p = 3).
- (i) With K' = Q_3: E[3] is absolutely irreducible over G_{Q_3}, hence so is its dual
  rhobar = E[3]^dual (a line in the dual is stable iff its annihilator is); in particular rhobar
  is absolutely irreducible over G_Q and over G_{Q,Sigma}; and E[3]^{G_{Q_3}} = 0, since a non-zero
  invariant vector spans a stable line.
- (ii) (rhobar|G_{Q_3})^ss = rhobar|G_{Q_3} is not a sum of two characters: hypothesis (2) of [FW]
  holds; HypNakamura and HypTW(ii) are vacuous (rhobar|G_{Q_3} is not an extension of two
  characters).
- (iii) With K' = Q_3(sqrt(-3)) (p* = -3; x^2 + 3 is Eisenstein, so K'/Q_3 is totally ramified
  quadratic with residue field F_3): the decomposition group G_{K'} at the place above 3 induced
  by the fixed embedding Qbar -> Qbar_3 is a subgroup of G_{Q(sqrt(-3))}, so
  rhobar|G_{Q(sqrt(-3))} is absolutely irreducible: HypTW(i) holds.
- (iv) rhobar is odd: det rhobar = chibar_cyc^{-1} and chi_cyc(complex conjugation) = -1.
- (v) Any two G_Q-stable lattices in V_3E (or in its dual, or in a Tate twist) are homothetic:
  by (i) the reduction T'/3T' of any such lattice T' is irreducible. Given two stable lattices
  T', T'', scale T'' by a power of 3 so that T'' is contained in T' but not in 3T'. The image of
  T'' in T'/3T' is a non-zero G_Q-stable subspace, hence all of T'/3T'; so T'' + 3T' = T' and
  T'' = T' by Nakayama's lemma.
- (vi) HypEnL holds with the prime l of (FW2): l || N, l != 3; the characters mu and
  mu chi_cyc^{-1} are unramified at l, so I_l acts trivially on the sub and on the quotient of
  (FW2), and non-trivially on rhobar since the extension is ramified; hence rhobar^{I_l} is
  exactly the sub line, of dimension 1.

### Step 3. Lemma 2: Kato's main conjecture for g at 3 over Q_infty (the form (KFW)).

By Step 2, [FW] applies to f = g in S_2(Gamma_0(N)) (r = 0, k = 2, p = 3 >= 3), clause by clause:
(1) is consequence (i); (2) is consequence (ii); (3) is (FW2), with mu non-trivial as required
since rhobar|G_{Q_3} is irreducible; l || N by (FW2); the standing hypotheses HypTW, HypNakamura,
HypEnL hold by (ii), (iii), (vi); oddness (clause of Theorem 1.7) is (iv). No clause of [FW]
involves a_p, so hypothesis 5 (a_3 = +-3) is compatible with [FW]. E is an abelian variety of
GL_2-type (dimension 1, Z in End(E)) of conductor N whose associated weight-two form is g
(BSD.MOD). So the first sentence of the proof of [fouquetwan2021, Corollary 5.4] applies with
A = E (it does not use L(A,1) != 0): the zeta morphism trivialises Delta_Lambda(T_3E (x) Lambda)
integrally, which by the "Equivalently" clause of [fouquetwan2021, Conjecture 1.5] is the equality
of ideals of Lambda

  (KFW) char H^2(Z[1/3], T_3E (x) Lambda) = char H^1(Z[1/3], T_3E (x) Lambda) / Lambda z(g)_Iw,

with H^q(Z[1/3], T_3E (x) Lambda) = lim_{n,m} H^q_et(Spec O_{Q_n}[1/3], j_*(T_3E/3^m)) (Kato's
definition, [fouquetwan2021, Section 1.1]). The lattice: the source states the result for the
homological lattice T_pA = T_3E over Q_infty (proof of Corollary 5.4; the SS1FW review, Section 1,
checked that the source's Section 4 works with T(f)(k/2), which for k = 2 is T_pE); by
consequence (v) any other G_Q-stable lattice in V_3E is homothetic to T_3E, and a homothety
changes neither side of (KFW). So (KFW) is review point (a) settled: the source gives the
Delta-trivial (Q_infty) component for the homological lattice T_3E itself, with no Tate twist.
Integrality (review point (c)): the conclusion of [FW] is that the zeta morphism is an
isomorphism onto Lambda_Iw, so (KFW) is an equality of ideals of Lambda, not of
Lambda (x) Q_3. The Lambda-structure: both sides of (KFW) are cohomology of one complex; whichever
convention lets G_Q act on Lambda_Iw (through the canonical character or its inverse), the
Lambda-structures on H^1 and on H^2 change simultaneously by the involution iota of Lambda, which
maps characteristic ideals to characteristic ideals and Lambda z to itself; so (KFW) holds for the
natural Lambda-structure (gamma in Gamma acting by conjugation gamma_* on the cohomology of the
layers), which is used from now on.

Hence Kato's main conjecture [kato2004, Conjecture 12.10], in the form stated in
[fouquetwan2021, Conjecture 1.5], holds for g at p = 3 over Q_infty. QED Lemma 2.

### Step 4. Supplementary form: [sprung2012, Conjecture 7.20] for E, p = 3, eta = 1.

This step identifies (KFW) with the hypothesis (H) (first half) of KOBCOR, review point (b). It is
not used in Steps 5-6.

(4a) The H^1 side. By KOBCOR Step 2(a)-(b) (which uses only that #Delta = 2 is a unit in Z_3 and
that K_n = Q_n(mu_3) with Q(mu_3)/Q unramified outside 3 and infinity; no property of E), with
e = (1 + delta)/2: e Lambda_{K_infty} = Z_3[[Gamma]] = Lambda, and e H^1(T) =
projlim_n H^1(Spec O_{Q_n}[1/3], j_*T_3E) = H^1(Z[1/3], T_3E (x) Lambda); and e Z(T) is the
Lambda-module generated by the corestrictions to Q_infty of Kato's zeta elements. That this is
Lambda z(g)_Iw (Kato's zeta module over Q_infty, image of the {p}-partial zeta morphism of
[fouquetwan2021, Theorem 3.4]) is the identification of two descriptions of the object of
[kato2004, Theorem 12.5]; it is citation-level (review point R3 below).

(4b) The X^0 side. By KOBCOR Step 2(c) (same remark: no property of E is used),
X^0(E/K_infty)^{eta=1} = Sel^0(E/Q_infty)^vee. Claim: Sel^0(E/Q_infty) =
Sha^1_Sigma(Q_infty, A) := Ker( H^1(G_{Q_infty,Sigma}, A) -> prod_{v in Sigma finite}
prod_{w | v} H^1(Q_{infty,w}, A) ).
Proof. For a place w of Q_infty above a prime l != 3, E(Q_{n,w}) has a pro-l subgroup of finite
index (the kernel of reduction of a Neron model is pro-l), so E(Q_{n,w}) (x) Q_3/Z_3 = 0, and the
local Kummer condition at w is 0 for every n, hence over Q_infty. At w | 3 the condition in
Sel^0 is 0 by definition. So Sel^0(E/Q_infty) is the set of classes in H^1(Q_infty, A) that are
locally 0 everywhere (archimedean places: Q_infty is totally real and 3 is odd, so
H^1(R, A) = 0). Such a class is unramified outside Sigma, hence lies in H^1(G_{Q_infty,Sigma}, A)
(inflation-restriction, A being unramified outside Sigma), and lies in Sha^1_Sigma. Conversely, a
class c in Sha^1_Sigma is locally 0 at the finite places in Sigma, and at w not above a prime of
Sigma it is unramified; at such w, of residue characteristic l not dividing 3N, the unramified
cohomology of each Q_{n,w} is A/(Frob_w - 1)A, which is 0: the eigenvalues of Frob_w on V_3E
are Weil numbers of absolute value sqrt(q_w) != 1 (q_w the residue cardinality), so Frob_w - 1
is injective, hence surjective, on V_3E, hence surjective on A = V_3E/T_3E; passing to the
colimit, loc_w c = 0. So c is in Sel^0. QED.
By Lemma 2(3) of SS1FW, steps (b1)-(b4), repeated in (4c) below, H^2(Z[1/3], T_3E (x) Lambda) is
isomorphic, Lambda-linearly, to Hom(Sha^1_Sigma(Q_infty, A), Q_3/Z_3) with the contragredient
action (gamma f)(s) = f(gamma^{-1} s), which is the standard Lambda-structure on a Pontryagin
dual. Hence X^0(E/K_infty)^{eta=1} = H^2(Z[1/3], T_3E (x) Lambda) as Lambda-modules (under this
standard convention on duals; the other convention replaces Char X^0 by its iota-image).

(4c) H^2 and the fine Selmer group (SS1FW Lemma 2(3); its proof uses only Lemma 1(i), which holds
at p = 3). Write F = F_m = T_3E/3^m, A[3^m] = F^D (Weil pairing), G_n = G_{Q_n,Sigma}, all groups
with the natural action.
(b1) Fix n, m; put U = Spec O_{Q_n}[1/3], V = Spec O_{Q_n}[1/3N], Z = U \ V. By [ADT, II,
Proposition 2.9], H^q(V, F) = H^q(G_n, F). The sequence of the pair (U, V), excision and
[ADT, II, Proposition 1.1] (H^q(U_w^h, j_*F) = H^q(k_w, F^{I_w}), which vanishes for q >= 2 and
injects into H^q(K_w, F) for q = 1) give the exact sequence H^1(G_n, F) ->
sum_{w | N} H^1(K_w, F)/H^1_ur -> H^2(U, j_*F) -> H^2(G_n, F) -> sum_{w | N} H^2(K_w, F),
compatible with gamma_*.
(b2) For l | N (l != 3), l is finitely decomposed in Q_infty and for n >= n_0 each w over l is
inert in Q_{n+1}/Q_n; H^1(K_w, F)/H^1_ur injects into the finite group H^1(I_w, F)^{G_{k_w}},
these subgroups are eventually constant, Frobenius of the degree-3 unramified extension acts on
them trivially, and corestriction is eventually multiplication by 3 on a finite 3-group: the
inverse limit vanishes. Hence H^2(Z[1/3], T_3E (x) Lambda) =
Ker( H^2_Iw(G_Sigma, T) -> sum_{l | N} H^2_Iw(Q_l, T) ).
(b3) Poitou-Tate [ADT, I, Theorem 4.10]: 0 -> Sha^2(G_n, F) -> H^2(G_n, F) ->
sum_{v in Sigma} H^2(Q_{n,v}, F), with Sha^2(G_n, F) dual to Sha^1(G_n, A[3^m]) by a pairing
invariant under conjugation, with cor adjoint to res and compatible in m; archimedean terms vanish
(3 odd). In the limit, Ker( H^2_Iw(G_Sigma, T) -> sum_{v in Sigma finite} H^2_Iw(Q_v, T) ) =
Hom( Sha^1_Sigma(Q_infty, A), Q_3/Z_3 ), carrying gamma_* to the contragredient action.
(b4) By [ADT, I, Corollary 2.3], H^2_Iw(Q_3, T) is dual to H^0(Q_{infty,3}, A); if this were
non-zero, its 3-torsion E[3]^{G_{Q_{infty,3}}} would be a non-zero finite 3-group with an action of
the pro-3 group Gal(Q_{infty,3}/Q_3), hence would have a non-zero fixed vector, which is
G_{Q_3}-invariant in E[3], contradicting Lemma 1(i). So H^2_Iw(Q_3, T) = 0, and (b2)-(b4) give
H^2(Z[1/3], T_3E (x) Lambda) = Hom(Sha^1_Sigma(Q_infty, A), Q_3/Z_3).
(This is the expected reason, recorded in the notes 5937a2 point (b), why Sprung can write
Kato's H^2 as X^0 at supersingular p: the local H^2 at p vanishes.)

(4d) Conclusion. By (4a)-(4c), (KFW) is [sprung2012, Conjecture 7.20] for E, p = 3, eta = 1, up to
the citation-level identification of the zeta modules in (4a). Together with the sentence of
[sprung2012] before Conjecture 7.20, this agrees with Sprung's own reading of Kato's
[kato2004, Conjecture 12.10]. So the first half of the hypothesis (H) of KOBCOR holds for the
present E (only that half is used in KOBCOR).

### Step 5. Application of [BKO].

Hypotheses of [BKO, Corollary A.5] for f = g at p = 3, clause by clause (K5/K13); this repeats
KOBCOR Steps 1, 3 and SS1FW Step 4, neither of which uses semistability or square-free level:
- f = g is a normalised eigen-newform of weight 2 for Gamma_0(M) with M = N (BSD.MOD); 3 does not
  divide M (good reduction at 3). N is not square-free here (E is not semistable); the setting of
  Section A.3 puts no condition on M beyond p not dividing M.
- K_f = Q; the Hecke polynomial at 3 is X^2 - a_3 X + 3 with a_3 = +-3, whose roots alpha, beta
  are distinct (discriminant -3, Step 1) and lie in L = Q_3(sqrt(-3)), which contains K_f. So the
  setting of Section A.3 exists.
- 3 is a non-ordinary good prime for f: a_3(f) = +-3 is not a 3-adic unit (Step 1).
- ord_{s=1} L(f,s) = ord_{s=1} L(E,s) = r_an(E) = 1 (BSD.MOD, hypothesis 4).
- "The Iwasawa main conjecture for f is true for p": read, as in KOBCOR Step 3, as Kato's main
  conjecture for f over the cyclotomic Z_p-extension Q_infty/Q (the review of KOBCOR confirmed
  this reading by [bstw2024, proof of Corollary 10.2], which feeds Kato's main conjecture over
  Z_p[[Gal(Q_infty/Q)]] into [BKO, Corollary A.5]; the review of SS1FW accepted (KFW) as supplying
  it). Lemma 2 gives it: (KFW) is [kato2004, Conjecture 12.10] for the homological lattice T_3E
  over Q_infty, as stated in [fouquetwan2021, Conjecture 1.5]; Step 4 shows that it is also
  Sprung's Conjecture 7.20 at eta = 1, the form used in KOBCOR (zeta-module identification at
  citation level). The other Delta-component (eta = omega) is not required, exactly as in KOBCOR
  and SS1FW.
- No other hypothesis appears in [BKO, Section A.3] or Corollary A.5 (no condition on the level,
  on p beyond good non-ordinary, or on a_p; KOBCOR established this for p = 3, a_3 = +-3).

Hence the 3-part of the full BSD conjecture holds for f, i.e. for a modular abelian variety A_f
over Q associated to f. As K_f = Q, A_f is an elliptic curve over Q with
L(A_f, s) = L(f, s) = L(E, s), so A_f is isogenous to E over Q by [faltings1983, Section 5,
Korollar 2]. (If "BSD for f" is read as the statement for the motive of f, which depends only on
the isogeny class, the passage to A_f is vacuous.) For the elliptic curve A_f the 3-part of the
BSD formula is P_3(A_f) in the sense of BSD.R01.FORM.ISO (any period convention differing by the
number of real components, a factor in {1, 2}, gives the same 3-adic valuation). Torsion: every
isogeny E -> A_f over Q is psi o [m] with psi: E -> A_f cyclic; if 3 divided deg psi, the cyclic
G_Q-stable group ker psi would contain a unique, hence G_Q-stable, subgroup of order 3, a
G_Q-stable line in E[3], contradicting hypothesis 1; so psi has degree prime to 3 and restricts
to a G_Q-isomorphism E[3] -> A_f[3]. Hence A_f(Q)[3] = 0 and E(Q)[3] = 0 (a rational point of
order 3 would span a stable line), and ord_3 of both torsion orders is 0.

Remark 2 (non-degeneracy of the 3-adic height; internal to the proof of [BKO, Corollary A.5], as
in KOBCOR Remark 2). [bko2024, Corollary A.3] gives that the cyclotomic p-adic height for
N_alpha is non-trivial on A_f(Q) (x) Q when the Hecke polynomial is irreducible over Q_p, using
[bko2024, Theorem A.2] and [phi omega_f, omega_f] != 0 (shown in the proof of
[bko2024, Corollary A.4] for every good non-ordinary p). Here X^2 -+ 3X + 3 is 3-Eisenstein
(Step 1), hence irreducible over Q_3; in rank one, non-trivial means non-degenerate. Nothing
here uses semistability.

### Step 6. Transfer to E.

By BSD.R01.RANK (r_an(E) = 1), rank E(Q) = 1 and Sha(E/Q) is finite; Sha(A_f/Q)[3^infty] is
finite by BSD.R01.FORM.ISO applied to an isogeny E -> A_f. By BSD.R01.FORM.ISO applied to an
isogeny A_f -> E, P_3(A_f) (Step 5) gives P_3(E):

  ord_3( L'(E,1)/(Omega_E Reg(E/Q)) ) = ord_3( #Sha(E/Q)[3^infty] prod_l c_l(E) / #E(Q)_tors^2 ),

with L'(E,1)/(Omega_E Reg(E/Q)) a non-zero rational number (BSD.R01.FORM.RAT1; Reg(E/Q) != 0 since
rank E(Q) = 1 and the Neron-Tate pairing is positive definite on E(Q) (x) R). Since Sha(E/Q) is
finite, ord_3 #Sha(E/Q) = ord_3 #Sha(E/Q)[3^infty]. This is the leaf's formula with r = 1 and
p = 3. QED.

## Hypotheses of the results applied (K13 table)

| Source clause | Where it is established | Check |
|---|---|---|
| [FW] p >= 3 | p = 3 (hypothesis 5) | OK |
| [FW] f in S_k(Gamma_0(N p^r)) normalised eigencuspform, k >= 2 | g = f_E, k = 2, r = 0 (BSD.MOD) | OK |
| [FW] (1) rhobar_f absolutely irreducible over G_{Q,Sigma} | Step 2 (i) | OK |
| [FW] (2) (rhobar_f|G_{Q_p})^ss != chibar + chibar_cyc chibar | Step 2 (ii) | OK |
| [FW] (3) l not dividing p, ramified extension of mu chi^{-1} by mu, mu unramified, non-trivial as rhobar|G_{Q_p} irreducible | hypothesis 6 (FW2) | OK |
| [FW] l || N | (FW2) | OK |
| [FW, Theorem 1.7] rhobar odd | Step 2 (iv) | OK |
| [FW] standing: HypTW(i) | Step 2 (iii), Lemma 1(b) with K' = Q_3(sqrt(-3)) | OK |
| [FW] standing: HypTW(ii), HypNakamura | Step 2 (ii), vacuous | OK |
| [FW] standing: HypEnL | Step 2 (vi) | OK |
| [FW] any condition on a_p | none in the statement (SS1FW review, Section 2) | OK for a_3 = +-3 |
| [fouquetwan2021, proof of Cor 5.4]: A/Q GL_2-type, conductor N, associated form satisfying Thm 5.1 | A = E, form g (BSD.MOD) | OK; L(A,1) != 0 not used by the sentence applied |
| [BKO A.3]: weight-2 eigen-newform for Gamma_0(M), p not dividing M | M = N (not square-free; no condition on M), good reduction at 3 | OK |
| [BKO A.3]: alpha != beta roots of the Hecke polynomial | X^2 - a_3 X + 3, discriminant -3 (Step 1) | OK |
| [BKO A.5]: p non-ordinary good | 3 divides a_3 = +-3 (Step 1) | OK |
| [BKO A.5]: ord_{s=1} L(f,s) = 1 | hypothesis 4, BSD.MOD | OK |
| [BKO A.5]: Iwasawa main conjecture for f at p | Lemma 2 (KFW); reading as in KOBCOR Step 3; also Sprung 7.20, eta = 1 (Step 4) | OK |
| [BKO A.5] conclusion: p-part of BSD for f (A_f) | Step 5; transfer Step 6 | not stronger than the source |
| [sprung2012, Conj 7.20], eta = 1 | Step 4 (supplementary, not used in Steps 5-6) | X^0 side proved; zeta side citation-level |

## Review points (explicit; nothing below is claimed beyond what is written)

- (a) Lattice and twist normalisation. The form of [FW] applied is the authors' own homological
  form T_pA (x) O_Iw over Q_infty (proof of Corollary 5.4), accepted in the review of SS1FW
  (Section 1) as the source's consistent meaning T(f)(k/2) = T_pE for k = 2. It gives directly the
  Delta-trivial component for T_3E; no Tate twist and no other eta-component is used. Lattice
  choice is irrelevant by Step 2 (v).
- (b) Sprung's identification of Kato's Conjecture 12.10 with Conjecture 7.20 is not relied on: the
  hypothesis of [BKO] is supplied by (KFW) in Kato's formulation. Step 4 proves the X^0 side
  (X^0(E/K_infty)^{eta=1} = H^2 over Q_infty, using the vanishing of the local H^2 at 3); the
  identification of Sprung's Z(T)^{eta=1} with FW's Lambda z(g)_Iw is citation-level (R3).
- (c) Integrality: [FW] asserts that the zeta morphism is an isomorphism onto Lambda_Iw, so (KFW)
  is an equality of ideals of Lambda.
- (d) p = 3 in [FW]: Theorem 5.1 is stated for p >= 3; the hypothesis check at p = 3 is Lemma 1
  (explicit at p = 3: 8 | t, 4 | t', t' | 2), as accepted in the reviews of SS0FW and SS1FW. No
  clause of [FW] involves a_p.
- R1. [fouquetwan2021] is a preprint (arXiv v3); this is the same residual caveat as in SS0FW and
  SS1FW.
- R2. No source text was re-read in this attempt; all clause lists are those compared with the
  sources in the reviews of SS1FW and KOBCOR. [kato2004] and Kobayashi's article (reference [33]
  of [bko2024]) were not opened, as in those steps.
- R3. The identification of the zeta modules (Sprung's Definition 7.12 versus FW's {p}-partial
  zeta morphism, both [kato2004, Theorem 12.5]) is citation-level; it enters only Step 4.
- R4. The statements of KOBCOR (semistable E, under (H)) and SS1FW (p >= 5 or a_3 = 0) are not
  applied. Their arguments are reused and repeated here; their parts that depend on semistability
  (none) or on a_p = 0 (SS1FW Step 1, Step 3(4), [K9.6]) are not used.
- R5. Standard facts (formal groups, local class field theory, Shapiro, inflation-restriction,
  Poitou-Tate invariance, Weil bound, Faltings' isogeny theorem) are cited without re-reading, as
  in the ledger's other steps.
