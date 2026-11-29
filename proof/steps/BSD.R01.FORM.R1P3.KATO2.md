# BSD.R01.FORM.R1P3.KATO2: Kato's main conjecture on the trivial component for weight-2 nonordinary forms

Method (ledger method 0): combine three numbered results of [castellaliuwan2026]:
Proposition 2.16, Theorem 5.1 and Proposition 2.22, with Proposition 2.8, Proposition 2.12 and
the exact sequence in the proof of Proposition 2.22 for the torsion of the H^1 quotient.

Source: [castellaliuwan2026] F. Castella, Z. Liu, X. Wan, "Kato's main conjecture for nonordinary
modular forms", arXiv:2608.29470v1 (unrefereed preprint). Text read: the arXiv e-print of v1
(single TeX file), Sections 2.1, 2.2, 2.3 (all of 2.3.1-2.3.3), 2.4 (2.4.1-2.4.3), 2.5
(2.5.1-2.5.4), Section 5 opening, 5.1, 5.2, 5.5, and the statement of Theorem A in Section 1.1.
Numbering: the TeX uses one shared counter per section for theorem-like environments. Counting
the uncommented environments gives, in Section 2: Lemma 2.1 (good integral basis), Lemma 2.2
(Wach basis), Definition 2.3, Remarks 2.4-2.5, Proposition 2.6 (signed Coleman maps),
Remark 2.7 (p-regular case), Proposition 2.8 (images of the Coleman maps), Remark 2.9,
Lemma 2.10, Definition 2.11, Proposition 2.12 (integrality of z_f^int), Definition 2.13
(L_xi(f), L_i(f), twist z^int_{f,k-1}), Definition 2.14, Theorem 2.15 (interpolation),
Proposition 2.16 (non-vanishing), Remark 2.17, Definition 2.18 (signed and strict Selmer groups),
Conjecture 2.19 (Kato's main conjecture), Remark 2.20, Conjecture 2.21 (signed main
conjectures), Proposition 2.22 (equivalence); in Section 5: Theorem 5.1 (signed main conjecture
over Q), Theorem 5.2 (Kato's divisibility), Theorem 5.3, Corollaries 5.4, 5.5.
Quotations below are from the TeX, with the TeX macros written in plain ASCII (O is the script
letter \scO of Section 2.1, the ring of integers of L; O_{F,P} is the different letter \cO of
Section 2.4.2).

Other sources (only as cited inside the source): [kato2004] Theorems 12.4, 12.5;
[skinner2016] Section 2.5; [rohrlich1984]. They are not used directly here.

Dependencies: no other ledger step is used. No computation is used.

## 1. Statement (the ledger wording)

Weight 2, body notation of [castellaliuwan2026]. f = sum a_n q^n in S_2(Gamma_0(N)) a newform
(trivial nebentypus), N squarefree, p >= 3 a prime, p not dividing N. Fixed embeddings iota_inf,
iota_p; F = Q({a_n}); L the completion of iota_p(F); O its ring of integers; varpi a uniformiser;
kappa_L = O/varpi. Hypotheses:

- (nonord) |iota_p(a_p)| < 1;
- (reg) alpha != beta, where x^2 - a_p x + p = (x - alpha)(x - beta);
- (irr) rhobar_f: G_Q -> GL_2(kappa_L) is irreducible;
- (ram) rhobar_f is ramified at some prime l || N.

Notation: V_f Deligne's representation (cyclotomic character of Hodge-Tate weight +1); T_f
Kato's canonical lattice [kato2004, Section 8.3] as fixed in Section 2.1; V = V_f(1),
T = T_f(1); Gal(Q(mu_{p^inf})/Q) = Delta x Gamma; Lambda_O(Gamma) = O[[Gamma]],
Lambda_O(Gamma~) = O[[Gal(Q(mu_{p^inf})/Q)]]; H^1_Iw(Q(mu_{p^inf}),T) =
projlim_n H^1(Z[mu_{p^n},1/p], j_* T); z_f^int = z^(p)_{gamma_O}, gamma_O = gamma_O^+ + gamma_O^-;
z^int_{f,1} its image under the twist by (zeta_{p^n})_n; (z^int_{f,1}) its Lambda_O(Gamma~)-span;
A_f(1) = V_f(1)/T_f(1); Sel_str and X_str as in Definition 2.18; M^eta = e_eta M with
e_eta = (1/(p-1)) sum_{sigma in Delta} eta^{-1}(sigma) sigma; eta = 1.

**Theorem.** Under these hypotheses, for eta = 1 the Lambda_O(Gamma)-modules
H^1_Iw(Q(mu_{p^inf}),T)^eta/(z^int_{f,1})^eta and X_str(f/Q(mu_{p^inf}))^eta are torsion, and

  char_{Lambda_O(Gamma)}( H^1_Iw(Q(mu_{p^inf}),T)^eta/(z^int_{f,1})^eta )
    = char_{Lambda_O(Gamma)}( X_str(f/Q(mu_{p^inf}))^eta ),

i.e. Conjecture 2.19 of [castellaliuwan2026] holds for f and eta = 1.

## 2. The cited statements, quoted with their hypotheses

### 2.0 Standing assumptions of Sections 2 to 5 (Section 2 opening and Section 2.1)

"Throughout we fix a prime p > 2, and complex and p-adic embeddings iota_inf, iota_p."
"Let f = sum a_n q^n in S_k(Gamma_0(N)) be a newform of weight k >= 2, level N with p not
dividing N, and trivial nebentypus. Throughout we assume that k < p. (FL)" ... "Let O be the
ring of integers of L, and assume that f is nonordinary at p, meaning that |iota_p(a_p)| < 1."
"Let T_f denote the canonical G_Q-stable O-lattice in V_f defined by Kato in [Kat04, Section 8.3]."
Section 2.3.2: "Put V = V_f(k-1), T = T_f(k-1)."

### 2.1 Proposition 2.8 (prop:image-Col)

"Let i in {1,2}. For every character eta: Delta -> Z_p^x, there exists a factor xi_{eta,i} of
delta_{k-1} such that Image(e_eta C~_i) is contained in xi_{eta,i} Lambda_O(Gamma) and this has
finite index." Here C~_i: H^1_Iw(Q_p(mu_{p^inf}),T) -> Lambda_O(Gamma~) is the signed Coleman map
of Proposition 2.6, and e_eta C~_i: H^1_Iw(Q_p(mu_{p^inf}),T)^eta -> Lambda_O(Gamma~)^eta
= Lambda_O(Gamma) (display (Col-eta) of Section 2.3.3).

### 2.2 Proposition 2.12 (prop:Kato-int)

"The class z_f^int is contained in H^1_Iw(Q(mu_{p^inf}),T_f) in H^1_Iw(Q(mu_{p^inf}),V_f)."
Proof as written: "under our running assumptions the residual representation rhobar_f is
irreducible, so the result thus follows from (the proof of) [Kat04, Thm. 12.5(4)]." The
irreducibility is taken from the proof of Lemma 2.10: "By a result of Fontaine (see e.g.
[Edi, Thm. 2.6]), the residual representation rhobar_f: G_Q -> GL_2(kappa_L) attached to f is
irreducible (even after restriction to G_{Q_p})".

### 2.3 Definition 2.13 (def:cyc-Lp)

"L_i(f) := C~_i(res_p(z^int_{f,k-1})), where z^int_{f,k-1} denotes the image of z_f^int under the
twisting map H^1_Iw(Q(mu_{p^inf}),V_f) -> H^1_Iw(Q(mu_{p^inf}),V) [given by tensoring with
((zeta_{p^n})_{n >= 0})^{(x)(k-1)}]. Note that these are elements in H_L(Gamma~) and
Lambda_O(Gamma~), respectively." Definition 2.14: L_i(f)^eta in Lambda_O(Gamma) is the image of
L_i(f) under the projection Lambda_O(Gamma~) -> Lambda_O(Gamma) defined by e_eta.

### 2.4 Proposition 2.16 (prop:L-nonzero)

"For every character eta: Delta -> Z_p^x, the projection L_i(f)^eta in Lambda_O(Gamma) is nonzero
for some i in {1,2}."
Hypotheses: the standing assumptions of 2.0, and p-regularity, which the proof uses through
Theorem 2.15 and the matrix Q_{alpha,beta}^{-1} M_log of (factor-Lp) (Remark 2.7 begins
"suppose the p-regularity hypothesis alpha != beta"). The proof invokes Theorem 2.15, the
non-vanishing theorem of Rohrlich, and det(Q_{alpha,beta}^{-1} M_log) != 0 ([LLZ-ANT, Cor. 3.2]).

### 2.5 Definition 2.18 (def:signed-Sel) and Conjecture 2.19 (conj:kato)

Definition 2.18: "Sel_i(f/Q(mu_{p^inf})) := ker{ H^1(Q(mu_{p^inf}),A_f(1)) ->
H^1(Q_p(mu_{p^inf}),A_f(1))/H^1_i(Q_p(mu_{p^inf}),A_f(1)) x prod_{w not dividing p}
H^1(Q(mu_{p^inf})_w,A_f(1)) }; and define the strict Selmer group by
Sel_str(f/Q(mu_{p^inf})) := ker{ Sel_i(f/Q(mu_{p^inf})) -> H^1(Q_p(mu_{p^inf}),A_f(1)) } (which is
of course independent of i)." Then X_i and X_str are the Pontryagin duals
Hom_{Z_p}(-, Q_p/Z_p). Here A_f(1) = V_f(1)/T_f(1) (Section 2.5.1).

Conjecture 2.19: "For every character eta: Delta -> Z_p^x we have
char_{Lambda_O(Gamma)}( H^1_Iw(Q(mu_{p^inf}),T)^eta/(z^int_{f,k-1})^eta )
= char_{Lambda_O(Gamma)}( X_str(f/Q(mu_{p^inf}))^eta ) as characteristic ideals of torsion
Lambda_O(Gamma)-modules."

### 2.6 Proposition 2.22 (prop:equiv-kato)

"Let i in {1,2}. If eta: Delta -> Z_p^x is such that L_i(f)^eta != 0, then the following are
equivalent:
(i) X_i(f/Q(mu_{p^inf}))^eta is Lambda_O(Gamma)-torsion with
(xi_{eta,i}) char(X_i(f/Q(mu_{p^inf}))^eta) contained in (L_i(f)^eta);
(ii) X_str(f/Q(mu_{p^inf}))^eta is Lambda_O(Gamma)-torsion with char(X_str(f/Q(mu_{p^inf}))^eta)
contained in char( H^1_Iw(Q(mu_{p^inf}),T)^eta/(z^int_{f,k-1})^eta );
and the same holds for the respective opposite divisibilities."
Hypotheses: the standing assumptions, and L_i(f)^eta != 0. Its proof: "under our assumptions
the residual representation rhobar_f is irreducible, and so by [Kat04, Thm. 12.4] we know that
H^1_Iw(Q(mu_{p^inf}),T) is a free Lambda_O(Gamma~)-module of rank 1. From Poitou-Tate duality we
have the exact sequence
H^1_Iw(Q(mu_{p^inf}),T) -> H^1_Iw(Q_p(mu_{p^inf}),T)/H^1_{Iw,i}(Q_p(mu_{p^inf}),T) ->
X_i(f/Q(mu_{p^inf})) -> X_str(f/Q(mu_{p^inf})) -> 0,
and by definition and the hypothesis on eta, the composition of the left-most map with C~_i is a
nonzero map H^1_Iw(Q(mu_{p^inf}),T) -> Lambda_O(Gamma~) taking z^int_{f,k-1} to L_i(f). Thus the
latter map is an injection, and quotienting out by the image of z^int_{f,k-1} and taking
eta-isotypic components, (PT-1) yields the short exact sequence
0 -> H^1_Iw(Q(mu_{p^inf}),T)^eta/(z^int_{f,k-1})^eta -> Image(C~_i)^eta/(L_i(f)^eta) ->
X_i(f/Q(mu_{p^inf}))^eta -> X_str(f/Q(mu_{p^inf}))^eta -> 0.
Using Proposition 2.8 and multiplicativity of characteristic ideals, this yields the result."

### 2.7 Section 5.1 opening and Theorem 5.1 (thm:signed-Q)

Opening of Section 5.1: "By Propositions 2.16 and 2.22 (see also Remark 2.20), the proof of
Theorem A is reduced to the following result."

Theorem 5.1: "Let f in S_k(Gamma_0(N)) be a newform and p > 2 be a prime of good nonordinary
reduction. Suppose
- 2 <= k < p;
- N is squarefree;
- f is p-regular;
- either k = 2, or Condition (rtn) holds.
Let eta = omega^{1-k/2} and i in {1,2} be such that L_i(f)^eta != 0. Then
X_i(f/Q(mu_{p^inf}))^eta is Lambda_O(Gamma)-torsion, with
(xi_{eta,i}) char_{Lambda_O(Gamma)}(X_i(f/Q(mu_{p^inf}))^eta) = (L_i(f)^eta)
as ideals in Lambda_O(Gamma)."

### 2.8 Theorem 5.2 (Kato's divisibility; not used directly, recorded for (irr) and (ram))

"Let f in S_k(Gamma_0(N)) be a newform and p > 2 be a prime of good nonordinary reduction for f.
Let eta = omega^{1-k/2} and i in {1,2} be such that L_i(f)^eta != 0. Then X_i^eta is
Lambda_O(Gamma)-torsion, and (xi_{eta,i}) char(X_i^eta) contains (L_i(f)^eta) as ideals in
Lambda_O(Gamma) (x) Q_p. If in addition (i) rhobar_f is irreducible; and (ii) rhobar_f is
ramified at some prime l || N, then the divisibility holds in Lambda_O(Gamma)."

## 3. Hypothesis check

### 3.1 Theorem 5.1 versus the leaf (k = 2)

| Hypothesis of Theorem 5.1 (and standing assumptions) | Where the leaf states it |
|---|---|
| f in S_k(Gamma_0(N)) newform, trivial nebentypus | "f in S_2(Gamma_0(N)) newform (trivial nebentypus)", k = 2 |
| p > 2 prime | "p >= 3 a prime" |
| good reduction at p, i.e. p not dividing N (Section 2.1) | "p not dividing N" |
| nonordinary: abs(iota_p(a_p)) < 1 (Section 2.1) | (nonord) |
| 2 <= k < p, which is also (FL) | k = 2 and p >= 3 |
| N squarefree | "N squarefree" |
| f p-regular (alpha != beta for x^2 - a_p x + p^{k-1}) | (reg), with p^{k-1} = p |
| either k = 2 or (rtn) | k = 2 |
| eta = omega^{1-k/2} | eta = omega^0 = 1, the trivial character |
| i with L_i(f)^eta != 0 | supplied by Proposition 2.16 (step 4.1) |
| T = T_f(k-1), T_f Kato's canonical lattice | T = T_f(1), T_f as in Section 2.1 |

Every hypothesis of Theorem 5.1 is a hypothesis of the leaf. (irr) and (ram) are not
hypotheses of Theorem 5.1; see 3.3.

### 3.2 Propositions 2.8, 2.12, 2.16, 2.22

Their hypotheses are the standing assumptions of Section 2 (checked in the table), p-regularity
for 2.16, and L_i(f)^eta != 0 for 2.22. No other hypothesis appears in their statements.

### 3.3 Where (irr) and (ram) enter

- (irr). The source does not assume it; it derives it in the proof of Lemma 2.10 from
  Fontaine's theorem (via [Edi, Thm. 2.6]) under k < p and nonordinarity, both of which the
  leaf assumes, and that proof also gives irreducibility of rhobar_f restricted to G_{Q_p}.
  It is used in: the proof of Lemma 2.10 (Gorenstein property); the proof of Proposition 2.12
  (integrality of z_f^int via [Kat04, Thm. 12.5(4)]); the proof of Proposition 2.22 (freeness of
  H^1_Iw(Q(mu_{p^inf}),T) via [Kat04, Thm. 12.4]); Theorem 5.2 (i); and Section 5.5, which uses
  the irreducibility of rhobar_f restricted to G_{Q_p} for hypothesis (iv) of Theorem 5.3. This
  local irreducibility is not part of (irr); under the leaf's hypotheses it comes from the proof
  of Lemma 2.10 (k = 2 < p and nonordinarity), as the source states. The leaf's (irr) is the
  global statement the source uses in Propositions 2.12 and 2.22 and Theorem 5.2 (i).
- (ram). Used in Theorem 5.2 (ii) and in Section 5.5, which begins: "By Ribet's level-lowering
  result [Rib90], there exists a prime l || N (recall that N is assumed to be squarefree) at
  which rhobar_f is ramified. If k = 2, we fix such a prime l". The proof of Theorem 5.1 uses
  of l only that l || N and that rhobar_f is ramified at l (for the choice of K in (a)-(e) and
  for Theorem 5.2 (ii)). Under (ram) such an l is given by hypothesis, so for the f of the leaf
  the proof of Theorem 5.1 does not need the level-lowering sentence. Theorem 5.1 as stated does
  not have (ram) as a hypothesis, so (ram) only makes the leaf weaker than the source.

## 4. Proof

Fix f, p as in the leaf; k = 2, eta = 1, T = T_f(1). Write Lambda = Lambda_O(Gamma),
Lambda~ = Lambda_O(Gamma~), H = H^1_Iw(Q(mu_{p^inf}),T), z = z^int_{f,1}.

### 4.0 Preliminaries on z and on e_eta

(a) z lies in H. By Proposition 2.12, z_f^int is in H^1_Iw(Q(mu_{p^inf}),T_f). The twisting map
of Definition 2.13 (k = 2) is the standard one and is defined integrally: write
H^1_Iw(-,T) = projlim_n H^1(Z[mu_{p^n},1/p], j_*(T/p^n)) (the diagonal of the double limit over n
and over T/p^m; the lim^1 terms vanish because the groups are finite). At level n the map
T_f/p^n -> T/p^n, x -> x (x) zeta_{p^n}, is an isomorphism of G_{Q(mu_{p^n})}-modules, and these
maps are compatible with corestriction and reduction since zeta_{p^{n+1}}^p = zeta_{p^n}. They
give an O-linear bijection H^1_Iw(Q(mu_{p^inf}),T_f) -> H (inverse: tensoring with
(zeta_{p^n}^{-1})_n), which after (x) Q_p is the map of Definition 2.13. Hence z is in H, and (z) = Lambda~ z is a submodule of H, so the
quotient H^eta/(z)^eta of the leaf and of Conjecture 2.19 is defined. This is also how the source
uses z^int_{f,k-1} in Conjecture 2.19 and Proposition 2.22.

(b) e_eta. Since p - 1 is a unit in O, e_1 = (1/(p-1)) sum_{sigma in Delta} sigma is an idempotent
of O[Delta], central in Lambda~, so M -> M^1 = e_1 M is an exact functor from Lambda~-modules to
Lambda-modules, and e_1 M = M^Delta. Moreover e_1 Lambda~ = Lambda e_1, free of rank 1 over
Lambda, so (z)^1 = e_1(Lambda~ z) = Lambda (e_1 z). The projection Lambda~ -> Lambda of
Definition 2.14 is x -> e_1 x under e_1 Lambda~ = Lambda. For eta = 1 the definition of the
eta-component is the same whether Delta acts on a Pontryagin dual through sigma or sigma^{-1},
because e_1 is invariant under sigma -> sigma^{-1}; so the normalisation question of Remark 2.20
does not arise.

### 4.1 Choice of i (Proposition 2.16)

The standing assumptions and (reg) hold (table 3.1). By Proposition 2.16 applied to the trivial
character eta = 1 there is i in {1,2} with L_i(f)^1 != 0. Fix such an i.

### 4.2 The signed main conjecture for eta = 1 (Theorem 5.1)

All hypotheses of Theorem 5.1 hold (table 3.1): p > 2 good nonordinary, 2 = k < p, N squarefree,
f p-regular, k = 2. With eta = omega^{1-k/2} = omega^0 = 1 and the i of 4.1, Theorem 5.1 gives:
X_i(f/Q(mu_{p^inf}))^1 is Lambda-torsion and

  (xi_{1,i}) char_Lambda( X_i(f/Q(mu_{p^inf}))^1 ) = ( L_i(f)^1 )  in Lambda.      (E)

(By Remark 2.9 xi_{1,i} = 1 for k = 2; this is not needed.)

### 4.3 Transfer to the strict Selmer group (Proposition 2.22)

Proposition 2.22 applies to (i, eta = 1) since L_i(f)^1 != 0 (4.1).

- From (E): X_i^1 is torsion and (xi_{1,i}) char(X_i^1) is contained in (L_i(f)^1). This is
  condition (i) of Proposition 2.22, so (ii) holds: X_str(f/Q(mu_{p^inf}))^1 is torsion and
  char(X_str^1) is contained in char(H^1/(z)^1).
- From (E): X_i^1 is torsion and (xi_{1,i}) char(X_i^1) contains (L_i(f)^1). This is the
  opposite of (i); by the clause "the same holds for the respective opposite divisibilities",
  the opposite of (ii) holds: X_str^1 is torsion and char(X_str^1) contains char(H^1/(z)^1).

Hence X_str(f/Q(mu_{p^inf}))^1 is Lambda-torsion and

  char_Lambda( H^1/(z)^1 ) = char_Lambda( X_str(f/Q(mu_{p^inf}))^1 ).

### 4.4 Torsion of H^1/(z)^1

Proposition 2.22 does not state that H^1/(z)^1 is torsion, and the leaf requires it. Two
arguments, both from the proof of Proposition 2.22 (2.6 above).

(1) Exact sequence. The proof of Proposition 2.22 gives, for (i, eta) with L_i(f)^eta != 0, an
injection of Lambda-modules H^eta/(z)^eta -> Image(C~_i)^eta/(L_i(f)^eta), where
Image(C~_i)^eta = Image(e_eta C~_i) is contained in Lambda (Proposition 2.8) and
(L_i(f)^eta) = Lambda L_i(f)^eta. For x in Image(C~_i)^1, x L_i(f)^1 = L_i(f)^1 x lies in
Lambda L_i(f)^1 (x is in Lambda). So the nonzero element L_i(f)^1 of the domain Lambda
annihilates Image(C~_i)^1/(L_i(f)^1); this module is torsion, and so is its submodule
H^1/(z)^1.

(2) Freeness (independent check). By [Kat04, Thm. 12.4] as cited in the proof of
Proposition 2.22 (under (irr)), H is free of rank 1 over Lambda~; by 4.0 (b) H^1 = e_1 H is free
of rank 1 over Lambda. Let phi = C~_i o res_p: H -> Lambda~; it is Lambda~-linear and
phi(z) = L_i(f) (Definition 2.13), hence phi(e_1 z) = e_1 L_i(f) = L_i(f)^1 != 0. Choose a basis
b of H^1 and write e_1 z = g b with g in Lambda. Then g != 0, since phi(e_1 z) != 0. So
H^1/(z)^1 = H^1/Lambda e_1 z is isomorphic to Lambda/(g) with g != 0, a torsion module (and its
characteristic ideal is (g)).

### 4.5 Cross-check of 4.3 with the exact sequence

All modules below are finitely generated Lambda-modules: A is a quotient of H^1 (free of rank 1
by 4.4 (2)); B is a subquotient of Lambda; X_i^1 and X_str^1 are finitely generated because they
are quotients of the Pontryagin dual of H^1(Q_S/Q(mu_{p^inf}), A_f(1)) (S the primes dividing Np
and infinity), which is finitely generated over Lambda~ (standard; the characteristic ideals in
Theorem 5.1 and Proposition 2.22 presuppose it). The sequence of 2.6 for eta = 1,

  0 -> A -> B -> X_i^1 -> X_str^1 -> 0,  A = H^1/(z)^1,  B = Image(C~_i)^1/(L_i(f)^1),

has A, B torsion (4.4) and X_i^1 torsion (4.2), hence X_str^1 torsion (quotient of X_i^1). Put
l = L_i(f)^1 and xi = xi_{1,i}. By Proposition 2.8 Image(C~_i)^1 is contained in xi Lambda with
finite index; since l is in Image(C~_i)^1, l = xi l' with l' in Lambda, and from
0 -> B -> xi Lambda/(l) -> xi Lambda/Image(C~_i)^1 -> 0 (last term finite, characteristic ideal
Lambda) and xi Lambda/(l) = Lambda/(l') we get char(B) = (l'). Multiplicativity of characteristic
ideals in the four-term sequence of torsion modules gives
char(A) char(X_i^1) = (l') char(X_str^1). Multiplying by (xi) and using (E),
(xi) char(X_i^1) = (l) = (xi)(l'):
char(A) (xi)(l') = (xi)(l') char(X_str^1). Since xi l' = l != 0 and Lambda is a domain (ideals
of a Noetherian domain cancel nonzero principal factors), char(A) = char(X_str^1). This agrees
with 4.3.

### 4.6 Conclusion

By 4.3 and 4.4, for eta = 1: H^1_Iw(Q(mu_{p^inf}),T)^eta/(z^int_{f,1})^eta and
X_str(f/Q(mu_{p^inf}))^eta are torsion Lambda_O(Gamma)-modules with equal characteristic ideals.
This is the conclusion of the leaf, and it is Conjecture 2.19 of [castellaliuwan2026] for f and
eta = 1 (k = 2, T = T_f(1), z^int_{f,k-1} = z^int_{f,1}). QED.

## 5. Remarks

(a) The conclusion is not stronger than what the cited results give: it is the content of
Theorem 5.1 for eta = 1 transported by Proposition 2.22, plus the torsion of H^1/(z)^1, which
follows from the proof of Proposition 2.22 (4.4). The source says the same reduction at the start
of Section 5.1.

(b) The leaf is in the body normalisation (T = T_f(1), A_f(1), e_eta of Section 2.3.3). It does
not use Remark 2.20 or Theorem A; so the component question raised about Remark 2.20 (body eta
versus introduction eta omega^{k-1}) is not used.

(c) The lattice is Kato's canonical T_f of Section 2.1; Proposition 2.12 (integrality of
z_f^int) and the freeness in the proof of Proposition 2.22 are about that lattice. Replacing T_f
by another lattice would change the left-hand side (homothety multiplies the H^1 side by a power
of varpi while leaving X_str unchanged), so the statement is only claimed for this T_f.

(d) Status of the source: unrefereed preprint (v1). This draft checks that the leaf follows from
the numbered results as stated and quotes their hypotheses; it does not re-verify the proofs of
Theorem 5.1, Theorem 5.3 or Corollaries 5.4-5.5 of the source. Two textual slips noted, both
harmless here: Section 2.4.2 fixes "gamma_f^{+-}" and then uses "gamma_O^{+-}"; Section 5.1 says
"The rest of this section is devoted to the proof of Theorem [subsec:reduction-signed]", a wrong
label for Theorem 5.1.

(e) No rank or BSD content.
