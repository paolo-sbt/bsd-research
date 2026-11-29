# BSD.R01.FORM.SSDED2 — From the signed main conjecture to the p-part of BSD in rank zero

Method: Iwasawa main conjectures (signed Selmer groups; Gamma-Euler characteristic of the
signed Selmer group, which is the exact form of Kobayashi's signed control theorem at the
bottom layer, with its Tamagawa and torsion factors).

## Statement

**Theorem.** Let E/Q be a semistable elliptic curve of conductor N and p an odd prime of good
supersingular reduction for E with a_p(E) = p + 1 - #E~(F_p) = 0. Assume the signed (Kobayashi)
main conjecture for E at p, as provided by the cited step BSD.R01.FORM.BSTW2 (bstw2024,
Theorem 1.3 with condition (1.7)). If L(E,1) != 0,
then the p-part of the BSD formula holds for E:

  ord_p( L^(r)(E,1) / (r! Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l / #E(Q)_tors^2 ),
  r = r_an(E).

More precisely, r = 0, Reg(E/Q) = 1, Sha(E/Q) is finite, p does not divide #E(Q)_tors, and

  ord_p( L(E,1)/Omega_E ) = ord_p #Sha(E/Q)[p^infty] + sum_l ord_p(c_l).

Here Omega_E = int_{E(R)} |omega_E| for a Neron differential omega_E, c_l = [E(Q_l) : E_0(Q_l)]
are the Tamagawa numbers (c_l = 1 for l not dividing N), and ord_p is the p-adic valuation on Q
(L(E,1)/Omega_E is rational by BSD.R01.FORM.RAT0, so the left side is defined).

## Hypotheses and dependencies

Ledger steps used:
- BSD.R01.FORM.BSTW2 (cited theorem, source bstw2024: Theorem 1.3 with condition (1.7)): for
  semistable E/Q and p > 2 a prime of good supersingular reduction, and if p = 3 assuming
  a_3(E) = 0 (condition (1.7)), Kobayashi's signed main conjecture holds for E at p. This step
  applies here because the present theorem assumes a_p(E) = 0 for every p (so in particular
  a_3(E) = 0 when p = 3); see Step 5.
- BSD.R01.RANK (PROVEN): for E/Q with r_an(E) <= 1, rank E(Q) = r_an(E) and Sha(E/Q) is finite.
- BSD.R01.FORM.RAT0 (PROVEN): L(E,1)/Omega_E is a rational number.
- BSD.R01.RANK: for E/Q with r_an(E) <= 1, rank E(Q) = r_an(E) and Sha(E/Q) is finite.
- BSD.R01.FORM.RAT0: L(E,1)/Omega_E is a rational number.

No computation is used.

Cited results (exact locators; all read in public copies, see the notes of the BibTeX entries):

- **[BSTW]** [bstw2024, Section 1.1.1, Conjecture 1.2, Theorem 1.3, condition (1.7)]
  (arXiv:2409.01350v2, HTML version read). Setting: E/Q of conductor N, p not dividing 2N a
  supersingular prime, and if p = 3 condition (1.7): a_p(E) = p + 1 - #E(F_p) = 0. Lambda is
  identified with Z_p[[X]] (cyclotomic Iwasawa algebra of Gal(Q_infty/Q)). Pollack's signed
  p-adic L-functions L_p^o(E) in Lambda, o in {+,-}, are normalised by the Neron period Omega_E
  and satisfy, at the trivial character (t = 0),
    phi_1(L_p^+(E)) = 2 L(1,E)/Omega_E,   phi_1(L_p^-(E)) = (p-1) L(1,E)/Omega_E
  (interpolation formula with the factors e_p^+(zeta) = 2, e_p^-(zeta) = p - 1 for t = 0,
  displayed without equation number in Section 1.1.1). The signed Selmer group S_o(E) is
  defined in (1.2) as the kernel of H^1(G_Sigma, M) -> prod_{v in Sigma, v not | p}
  H^1(Q_v, M) x H^1(Q_p, M)/H^1_o(Q_p, M), with M = T(1) (x) Lambda^vee and H^1_o(Q_p, M) the
  annihilator of Kobayashi's signed submodule; X_o(E) is its Pontryagin dual, and BSTW state
  that Kobayashi proved X_o(E) is Lambda-torsion. Conjecture 1.2 asserts the equality of
  ideals (L_p^o(E)) = xi_Lambda(X_o(E)) in Lambda, xi_Lambda the characteristic ideal.
  Theorem 1.3: if E/Q is semistable and p > 2 is supersingular (with (1.7) if p = 3), then
  Conjecture 1.2 holds for both signs o in {+,-}. This is the content of the cited step
  BSD.R01.FORM.BSTW2. Condition (1.7) restricts only the case p = 3; the present theorem
  assumes a_p(E) = 0 for all p, so (1.7) holds automatically when p = 3, and for p >= 5 no
  extra condition is imposed by Theorem 1.3 (where a_p = 0 holds anyway, by the Hasse bound).
  Coefficients: [BSTW, Section 1.1.1] write T for the p-adic Tate module and set, "following
  Kobayashi", M = T(1) (x) Lambda^vee; read literally, T(1) (x) Q_p/Z_p would be E[p^infty](1),
  while the body of [BSTW] uses the homological normalisation V(1) = M(g)^*. The present proof
  does not re-derive the coefficient module: it uses the explicit statement of [BSTW] that
  S_o(E) is Kobayashi's signed Selmer group (defined "following Kobayashi", with Kobayashi's
  torsion theorem quoted for X_o(E)), which amounts to the identification T(1) = T_pE in this
  definition (see Step 0).
- **[K]** [kobayashi2002preprint] (UTMS 2002-4, the preprint version of kobayashi2003; its
  numbering differs from the published version): Definition 1.1.1 (definition of E^{+-}(Q_{n,v})
  and Sel^{+-}(E/Q_n), Sel^{+-}(E/Q_infty) = lim_n Sel^{+-}(E/Q_n)); Theorem 1.1.2 (if a_p = 0,
  Sel^{+-}(E/Q_infty)^vee is Z_p[[Gamma]]-torsion); interpolation formulas (3.1.3):
  L_p^+(E,0) = (p-1) L(E,1)/Omega_E and L_p^-(E,0) = 2 L(E,1)/Omega_E. Used only to fix the
  definitions and as a cross-check of [BSTW] (the sign labels of [K] and [BSTW] are swapped;
  see Step 0). Index shift: Chapter 1 of [K] works over Q_n (the layer of degree p^n of
  Q_infty/Q), while Definition 5.1.2 of [K] works over K_n = Q(zeta_{p^n}), whose
  Delta-invariant subfield is Q_{n-1}; because of this shift by one in the index, the opposite
  parity convention of Definition 5.1.2 agrees with Definition 1.1.1, and both give the same
  local groups over Q_infty (E^+_K = B_n, E^-_K = A_n in the notation of Step 0).
- **[KO]** [kitajimaotsuki2018] (arXiv:1607.03612v1; Tokyo J. Math. 41 (2018) 273-303;
  reference [9] of [AL]): notation section, F_n = F(mu_{p^{n+1}}) and F_{-1} = F (the base
  field), and the definition of E^{+-}(F_{n,v}), which [AL, Section 2] reproduce ("Following
  [7, 8, 9, 10], we define ..."). Used only for the convention F_{-1} = F in Step 0.
- **[AL]** [ahmedlim2020] (arXiv:1905.11038v1 read; published Bull. Aust. Math. Soc. 101
  (2020) 238-246): the definition of E^{+-}(F_{n,w}) and of Sel^s(E/F_n), Sel^s(E/F^cyc) in
  Section 2; Theorem 1.1; Lemma 2.3; Lemma 2.6. Theorem 1.1 (F a number field, p odd, E/F with
  good reduction at every prime of F above p, and for each supersingular v above p: F_v = Q_p
  and a_v = 1 + p - #E~_v(F_p) = 0): if Sel(E/F) is finite, then Sel^s(E/F^cyc) is a cotorsion
  Z_p[[Gamma]]-module and its Gamma-Euler characteristic
    chi(Gamma, Sel^s) := #H^0(Gamma, Sel^s(E/F^cyc)) / #H^1(Gamma, Sel^s(E/F^cyc))
  equals #Sha(E/F)(p) / #E(F)(p)^2 x prod_v c_v^(p) x prod_{v in S_p^ord} (d_v^(p))^2, where
  c_v^(p) is the highest power of p dividing [E(F_v) : E_0(F_v)] and d_v^(p) the highest power
  of p dividing #E~_v(f_v). Lemma 2.6 (same hypotheses, (S1)-(S4), Sel(E/F) finite):
  H^1(Gamma, Sel^s(E/F^cyc)) = 0. In the proof of Theorem 2.2 (p. 8):
  #Sel^s(E/F^cyc)^Gamma = #Sel(E/F) #ker g, with #ker g = prod_{w not | p} c_w^(p) x
  prod_{w ordinary} (d_w^(p))^2 (supersingular w contribute nothing, Lemma 2.5). Lemma 2.3:
  E(F)(p) = 0 and E(F^cyc)(p) = 0 under (S1)-(S3).
- **[Si]** [silverman2009, Proposition VII.2.1, Proposition VII.2.2, Theorem IV.6.1, Theorem IV.6.4(b)] (standard
  facts on the reduction map and on torsion in formal groups), used in Step 2 to re-prove
  E(Q)[p] = 0 independently of [AL, Lemma 2.3].

## Notation

Q_infty is the cyclotomic Z_p-extension of Q, Q_n its layer of degree p^n, Gamma =
Gal(Q_infty/Q), gamma a topological generator, Lambda = Z_p[[Gamma]] = Z_p[[T]], T = gamma - 1
(the variable is called X in [BSTW] and [K]).
For a discrete p-primary Z_p[[Gamma]]-module S, S^vee = Hom_cont(S, Q_p/Z_p). The augmentation
phi_1: Lambda -> Z_p is the continuous Z_p-algebra map with gamma -> 1 (T -> 0); for F in Lambda
write F(0) = phi_1(F). It does not depend on gamma, and it is invariant under the involution
iota of Lambda induced by gamma -> gamma^{-1}. |.|_p is the normalised absolute value,
|p|_p = 1/p.

## Proof

### Step 0. The signed Selmer groups of the three sources coincide (as a pair of modules)

Local groups at p. For n >= 0 let Q_{n,p} be the completion of Q_n at its unique prime above p
(p is totally ramified in Q_infty/Q). Consider the two subgroups of E(Q_{n,p})

  A_n = { P : Tr_{n/j} P in E(Q_{j-1,p}) for all odd j with 1 <= j <= n },
  B_n = { P : Tr_{n/j} P in E(Q_{j-1,p}) for all even j with 1 <= j <= n }.

- [K, Definition 1.1.1] defines E^+(Q_{n,v}) by the condition for even m <= n and E^-(Q_{n,v})
  by the condition for odd m <= n, in both cases Tr_{n/m} P in E(Q_{m-1,v}); the index m runs
  over m >= 1 (for m = 0 the group E(Q_{-1,v}) is not defined). So E^+_K = B_n, E^-_K = A_n.
  (Definition 5.1.2 of [K], over K_n = Q(zeta_{p^n}), uses the opposite parity; since
  K_n^Delta = Q_{n-1}, this is the same definition after the index shift by one, and it gives
  the same E^+_K = B_n, E^-_K = A_n over Q_infty.)
- [AL, Section 2] (with F = Q, so F_n = Q_n and w = p) defines E^+(F_{n,w}) by
  tr_{n/m+1}(P) in E(F_{m,w}) for 2 | m, -1 <= m <= n-1, and E^-(F_{n,w}) by the same condition
  for odd m. Writing j = m + 1, the conditions with 0 <= m <= n - 1 are those of A_n (for +)
  and B_n (for -). The only other condition is m = -1 (in E^-), which reads
  tr_{n/0}(P) in E(F_{-1,w}); [AL] do not define F_{-1} themselves. Textual source for this
  index: [AL] state that they define these groups "following" [KO] and others, and their
  formula is that of [KO], whose notation fixes F_n = F(mu_{p^{n+1}}) and F_{-1} = F, the
  base field. In the tower of [AL] the bottom layer is F_0 = F (here Q), so the inherited
  convention gives F_{-1} = F_0 and the m = -1 condition tr_{n/0}(P) in E(F_{0,w}) is
  vacuous. (Equivalently, the groups of [AL] are the Delta-invariants of those of [KO], and
  Delta-invariant points of E(F(mu_p)_w) lie in E(F_w).) Consistency check, independent of
  [KO]: the condition must be vacuous, because the
  diagrams in the proofs of [AL, Lemma 2.5] and [AL, Lemma 2.6] contain the map
  a_w: E(F_w) (x) Q_p/Z_p -> (E^{+-}(F_w^cyc) (x) Q_p/Z_p)^Gamma induced by inclusion, which
  requires E(F_w) = E(Q_p) to lie in E^{+-}(F_{n,w}) for every n; for P in E(Q_p),
  tr_{n/0}(P) = p^n P, and E(Q_p) contains points of infinite order (it contains the formal
  group E^(pZ_p), isomorphic to pZ_p = Z_p by the formal logarithm since p is odd [Si,
  Proposition VII.2.2, Theorem IV.6.4(b)]), so
  the only reading under which a_w exists is the one with F_{-1} := F_0 (then
  tr_{n/0}(P) in E(F_0) holds for every P). With this reading E^+_AL = A_n, E^-_AL = B_n.
  For n = 0 both A_0 and B_0 equal E(Q_p) (no condition).
- At places v not dividing p (and v = infinity, p odd), E(Q_{n,v}) (x) Q_p/Z_p = 0, so all three
  sources impose the condition "restriction to H^1(Q_{n,v}, E[p^infty]) is 0". The Selmer
  classes are therefore unramified outside the primes dividing Np infinity, so H^1(Q_n, E[p^infty])
  ([K]) may be replaced by H^1(G_S(Q_n), E[p^infty]) ([AL]) for S the set of places dividing
  N p infinity. For the converse inclusion (a class in H^1(G_S(Q_n), E[p^infty]) satisfies the
  local condition of [K] at a place v of good reduction not dividing p, i.e. it is locally 0
  there), note that such a class is unramified at v and
  H^1_ur(Q_{n,v}, E[p^infty]) = H^1(Gal(Q_{n,v}^ur/Q_{n,v}), E[p^infty]) =
  E[p^infty]/(Frob_v - 1)E[p^infty] = 0: E[p^infty] is unramified at v, and Frob_v - 1 is
  surjective on the divisible group E[p^infty] because its kernel E(Q_{n,v})[p^infty] is
  finite (an endomorphism of (Q_p/Z_p)^2 with finite kernel is surjective). So both
  descriptions give the same groups.

Hence the two signed Selmer groups over Q_infty of [K] and of [AL] are the same two
Lambda-modules, Sel_A(E/Q_infty) and Sel_B(E/Q_infty) (direct limits over n of the Selmer groups
with local conditions A_n (x) Q_p/Z_p, resp. B_n (x) Q_p/Z_p, at p), only with the labels
+ and - exchanged. [BSTW, (1.2)] defines S_o(E) as the Selmer group of M = T(1) (x) Lambda^vee
with the local condition at p given by the annihilator of Kobayashi's signed submodule. The
identification of S_o(E) with one of Kobayashi's two signed Selmer groups over Q_infty is not
derived here from the definition of M alone: it rests on the explicit statement of
[BSTW, Section 1.1.1] that S_o(E) is defined "following Kobayashi" (they quote Kobayashi's
theorem that X_o(E) is Lambda-torsion for it), i.e. on their identification T(1) = T_pE in
M = T(1) (x) Lambda^vee (see the [BSTW] entry above for why this is not the literal reading
of their notation). With this identification, Shapiro's lemma gives H^1(G_Sigma, M) =
H^1(G_Sigma(Q_infty), E[p^infty]) with its Gamma-action possibly composed with iota (the
twist by Psi^{-1} in the definition of M); the Euler characteristic, the finiteness of D/TD
and the value F(0) used below are all unchanged by iota, so this does not matter.

Labels of the L-functions. [BSTW] give phi_1(L_p^+) = 2 L(E,1)/Omega_E and
phi_1(L_p^-) = (p-1) L(E,1)/Omega_E; [K, (3.1.3)] gives the same two values with the labels
exchanged. In either labelling, for each sign o the main conjecture of [BSTW] pairs one of the
two modules X_A = Sel_A(E/Q_infty)^vee, X_B = Sel_B(E/Q_infty)^vee with an element
L_o in Lambda such that

  (0.1)   L_o(0) = u_o L(E,1)/Omega_E with u_o in {2, p-1}.

Since p is odd, u_o is a p-adic unit. The argument below uses only (0.1) and the main
conjecture for one sign, so it is independent of the labelling. Fix o = + of [BSTW] for
definiteness, let D = X_o(E) be the corresponding module and S = D^vee the corresponding signed
Selmer group; by the above, S is one of Sel_A(E/Q_infty), Sel_B(E/Q_infty), and [AL, Theorem 1.1]
applies to both.

The period: [BSTW] normalise by "the Neron period Omega_E". If this denotes
int_{E(R)^0} |omega_E| rather than int_{E(R)} |omega_E|, the two differ by the factor
#pi_0(E(R)) in {1, 2}, a p-adic unit; so (0.1) holds with Omega_E = int_{E(R)} |omega_E| after
replacing u_o by u_o or 2u_o, still a p-adic unit. Below Omega_E = int_{E(R)} |omega_E| and u_o is
a p-adic unit.

### Step 1. Rank zero, finiteness of Sha and of Sel(E/Q)

Since L(E,1) != 0, r = r_an(E) = 0. By BSD.R01.RANK, rank E(Q) = 0 and Sha(E/Q) is finite. In
particular Reg(E/Q) = 1 (regulator of the empty basis), the left side of the formula is
ord_p(L(E,1)/Omega_E), and ord_p #Sha(E/Q) = ord_p #Sha(E/Q)[p^infty]. The Kummer sequence gives
0 -> E(Q) (x) Q_p/Z_p -> Sel_{p^infty}(E/Q) -> Sha(E/Q)[p^infty] -> 0, and
E(Q) (x) Q_p/Z_p = 0 because E(Q) is finite. Hence

  (1.1)   Sel(E/Q) := Sel_{p^infty}(E/Q) = Sha(E/Q)[p^infty] is finite.

### Step 2. No p-torsion

E(Q)[p] = 0 (this is [AL, Lemma 2.3]; direct proof:) E(Q)[p] injects into E(Q_p)[p]. Let
E_1(Q_p) be the kernel of reduction; E(Q_p)/E_1(Q_p) injects into E~(F_p) [Si, Proposition
VII.2.1], whose order p + 1 - a_p = p + 1 is prime to p. So E(Q_p)[p] is contained in
E_1(Q_p)[p] = E^(pZ_p)[p] [Si, Proposition VII.2.2]. A point of exact order p in E^(pZ_p) would
have valuation v(z) <= v(p)/(p - 1) = 1/(p - 1) < 1 [Si, Theorem IV.6.1], impossible for
z in pZ_p. So E(Q_p)[p] = 0 and E(Q)[p] = 0. Consequently

  (2.1)   ord_p #E(Q)_tors = 0, and #E(Q)(p) = 1 in the notation of [AL].

### Step 3. The Euler characteristic of the signed Selmer group (control theorem with
Tamagawa and torsion factors)

Hypotheses of [AL, Theorem 1.1] with F = Q: p is odd; E has good reduction at p (p does not
divide N, since p is a prime of good reduction); the only prime above p is v = p, it is
supersingular, F_v = Q_p and a_p = 0 (hypothesis of the theorem; for p >= 5 it follows from
supersingularity and the Hasse bound, for p = 3 it is exactly the hypothesis a_3 = 0); S_p^ord
is empty; Sel(E/Q) is finite by (1.1). The conditions (S1)-(S4) of [AL, Section 2] hold with
F = F' = Q: (S1) good reduction at p and S_p^ss = {p} nonempty; (S2) as just said; (S3) is
vacuous for F = F'; (S4) [Q_p : Q_p] = 1 is not 0 mod 4. Hence, by [AL, Theorem 1.1], (2.1) and
(1.1):

  (3.1)   S is a cotorsion (in particular cofinitely generated, [AL, Section 2, before the
          Conjecture]) Lambda-module, H^1(Gamma, S) = 0 [AL, Lemma 2.6], and
          #S^Gamma = chi(Gamma, S) = #Sha(E/Q)[p^infty] x prod_l c_l^(p),

where c_l^(p) is the p-part of c_l (the product is over all primes; c_l = 1 for l not dividing
N, and c_p = 1 since E has good reduction at p). No factor at p occurs because S_p^ord is
empty (the supersingular local map g_p is an isomorphism, [AL, Lemma 2.5]), and the torsion
factor #E(Q)(p)^2 equals 1 by (2.1).

### Step 4. Euler characteristic and the characteristic power series (algebra)

**Lemma 4.1.** Let Y be a finitely generated torsion Lambda-module with Y/TY finite, and let
F_Y in Lambda generate its characteristic ideal. Then Y[T] := {y : Ty = 0} is finite,
F_Y(0) != 0, and #(Y/TY) / #Y[T] = |F_Y(0)|_p^{-1}.

*Proof.* For a Lambda-module M with M/TM and M[T] finite put h(M) = #(M/TM)/#M[T].
(a) If 0 -> M' -> M -> M'' -> 0 is exact, the snake lemma for multiplication by T gives the
exact sequence 0 -> M'[T] -> M[T] -> M''[T] -> M'/TM' -> M/TM -> M''/TM'' -> 0; if all six
terms are finite, the alternating product of their orders is 1, i.e. h(M) = h(M')h(M'').
(b) If M is finite, 0 -> M[T] -> M -T-> M -> M/TM -> 0 gives h(M) = 1.
(c) If M = Lambda/(g) with g(0) != 0, then T does not divide g (Lambda is a UFD and T is prime),
so Ta in (g) implies a in (g): M[T] = 0; and M/TM = Lambda/(g, T) = Z_p/g(0)Z_p. So
h(M) = |g(0)|_p^{-1}. If g(0) = 0 then M/TM = Lambda/(T) = Z_p is infinite.
By the structure theorem there is a homomorphism psi: Y -> Z = direct sum of Lambda/(g_i) with
finite kernel K and finite cokernel C, and prod g_i generates the characteristic ideal; let
I = psi(Y). From 0 -> K -> Y -> I -> 0, I/TI is a quotient of Y/TY, hence finite. From
0 -> I -> Z -> C -> 0 and (a), Z/TZ is an extension of a quotient of C/TC by a quotient of I/TI,
hence finite; by (c) every g_i(0) != 0, Z[T] = 0 and h(Z) = prod |g_i(0)|_p^{-1}. Then I[T] is
contained in Z[T] = 0, and Y[T] is the image of the finite group K[T], so all terms in the two
six-term sequences are finite. By (a) and (b), h(Y) = h(K)h(I) = h(I) and h(Z) = h(I)h(C) = h(I).
So h(Y) = h(Z) = |prod g_i(0)|_p^{-1}. Finally F_Y = v prod g_i with v in Lambda^x, and
v(0) in Z_p^x, so |F_Y(0)|_p = |prod g_i(0)|_p != 0. QED

Apply this to Y = D = S^vee. By (3.1), D is a finitely generated torsion Lambda-module
(Pontryagin duality between cofinitely generated cotorsion and finitely generated torsion
modules). For a discrete module S, (S^Gamma)^vee = D/TD and (S_Gamma)^vee = D[T], and
H^1(Gamma, S) = S_Gamma = S/(gamma - 1)S since Gamma is pro-cyclic and S is discrete p-primary
torsion. So by (3.1), D/TD is finite of order #S^Gamma, D[T] = 0, and Lemma 4.1 gives

  (4.1)   |F_D(0)|_p^{-1} = #S^Gamma / #H^1(Gamma, S) = #Sha(E/Q)[p^infty] x prod_l c_l^(p),

with F_D a generator of xi_Lambda(D), F_D(0) != 0.

### Step 5. The main conjecture and the interpolation formula

Check of the hypotheses of [BSTW, Theorem 1.3] (= BSD.R01.FORM.BSTW2): E is semistable; p > 2
is a prime of good supersingular reduction (so p does not divide 2N); and condition (1.7),
required only when p = 3, is a_3(E) = 0. Here the hypothesis a_p(E) = 0 of the theorem is used:
when p = 3 it is exactly (1.7). (For p >= 5, Theorem 1.3 needs no condition beyond
supersingularity.) So all hypotheses of [BSTW, Theorem 1.3], including (1.7), hold, and
BSD.R01.FORM.BSTW2 gives (L_o) = xi_Lambda(D) = (F_D) in Lambda. Hence F_D = w L_o with w in Lambda^x, w(0) in
Z_p^x, and by (0.1)

  (5.1)   |F_D(0)|_p = |L_o(0)|_p = |u_o L(E,1)/Omega_E|_p = |L(E,1)/Omega_E|_p,

where L(E,1)/Omega_E is a nonzero rational number (BSD.R01.FORM.RAT0 and L(E,1) != 0), viewed
in Q_p (this is the sense in which the interpolation formula of [BSTW] equates an element of
Z_p with L(E,1)/Omega_E; the identity also shows L(E,1)/Omega_E is p-integral).

### Step 6. Conclusion

Combining (4.1) and (5.1):

  ord_p(L(E,1)/Omega_E) = ord_p #Sha(E/Q)[p^infty] + sum_l ord_p(c_l).

By Step 1 (r = 0, Reg(E/Q) = 1, Sha(E/Q) finite, so ord_p #Sha(E/Q) = ord_p #Sha(E/Q)[p^infty])
and Step 2 (ord_p #E(Q)_tors = 0), this is

  ord_p( L^(0)(E,1) / (0! Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l / #E(Q)_tors^2 ),

the p-part of the BSD formula with r = r_an(E) = 0. QED

## Remarks

- Tamagawa and torsion factors. They enter only through [AL, Theorem 1.1]: the kernels of the
  local maps at bad primes l (l != p) have order c_l^(p) (in [AL] via Coates-Sujatha
  Lemma 3.4 or Greenberg 1999 Lemma 4.4), the supersingular local map at p is an isomorphism
  (no factor at p), and the global term #E(Q)(p)^2 is 1 (Step 2). Kobayashi's own control
  theorem [K, Theorem 5.4.4] gives only finiteness of the cokernel with bounded order; the
  exact count at the bottom layer used here is [AL, Theorem 1.1] (whose proof cites
  [K] and [KO] for the local structure at p).
- The hypothesis a_p = 0 is used in Step 2 (#E~(F_p) = p + 1), in Step 3 (hypothesis (S2) of
  [AL]), and in Step 5 (to verify condition (1.7) of [BSTW, Theorem 1.3] when p = 3, which is
  exactly a_3 = 0; Kobayashi's formulation of the main conjecture also requires a_p = 0).
- Semistability is used only through BSD.R01.FORM.BSTW2.
- The only definitional identification made (Step 0) is that the signed Selmer groups of [K],
  [AL] and [BSTW] are the same pair of modules; the labelling of the signs is irrelevant
  because both values in (0.1) are p-adic units times L(E,1)/Omega_E and [AL, Theorem 1.1]
  holds for both signs.

## Remarks recorded at review (of the predecessor draft of this step, now superseded)

1. Step 0: Ahmed-Lim's definition of the signed local conditions follows the convention of Kitajima-Otsuki (arXiv:1607.03612), where F_{-1} = F is the base field; in the tower used here F_0 = F, so the m = -1 condition is automatically satisfied. [Now incorporated in Step 0, citing [KO].]
2. The identification T(1) = T_p E used in the Shapiro step relies on the explicit "following Kobayashi" identification in [bstw2024, Section 1.1.1], where M = T(1) tensor Lambda^vee. [Now stated explicitly in the [BSTW] entry and in Step 0.]
3. Away from p, H^1_ur(Q_{n,v}, E[p^infty]) = 0 is used for the local conditions. [Now proved in Step 0, places away from p.]
4. Kobayashi's preprint indexes the tower by Q(zeta_{p^n}) versus Q_n with a shift of one; the parity conventions of Chapter 1 and Definition 5.1.2 agree after this shift. The argument does not depend on which sign is labelled + or -, since both interpolation constants (2 and p-1) are p-adic units. [Now stated in the [K] entry and in Step 0.]
5. The conclusion is also stated directly as [bstw2024, Theorem 1.5]. The derivation above is independent of it.
6. (Review remark R3, the reason for this successor step.) The previously cited step (the earlier citation of [bstw2024, Theorem 1.3], now revoked) was worded in a way that omitted condition (1.7) (a_3 = 0 when p = 3); it was revoked and replaced by BSD.R01.FORM.BSTW2, which states [bstw2024, Theorem 1.3] with (1.7). The present step uses it only with a_p = 0, hence within (1.7) (Step 5).

## Changelog

- BSD.R01.FORM.SSDED2 (successor of the predecessor step with the same statement, whose proof
  was accepted by verify-proofs and superseded when its cited step, the earlier citation of
  [bstw2024, Theorem 1.3], was revoked for omitting condition (1.7)): cited step
  replaced by BSD.R01.FORM.BSTW2 (bstw2024, Theorem 1.3 with condition (1.7)); the use of
  a_p = 0 to verify (1.7) at p = 3 is stated explicitly (Hypotheses, [BSTW] entry, Step 5,
  Remarks); review remarks R1 ([KO] convention F_{-1} = F, new BibTeX entry
  kitajimaotsuki2018), R2 (reliance on the "following Kobayashi" identification T(1) = T_pE),
  R4 (H^1_ur(Q_{n,v}, E[p^infty]) = 0 away from p) and R5 (index shift in [K]) incorporated.
  The mathematics is otherwise unchanged.
