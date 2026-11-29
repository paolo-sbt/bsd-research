# BSD.R01.FORM.P2.UNIF.LLT32 — Congruent number curves of Li-Liu-Tian (rank 1)

Method: others: Li-Liu-Tian, arXiv:1605.01481 v1, Theorem 1.2, read in full, with its 2-part
argument written out, plus the common checks (a)-(d) of the family leaves.

## 0. Sources read and what the source actually says

* [liliutian2016] arXiv:1605.01481 v1, TeX source read in full (Sections 1-4, bibliography).
  Theorem 1.2 (numbering: `thm` counter, Theorem 1.1 = main theorem for odd p, Theorem 1.2 =
  label `congruent`): "Let n = 5 mod 8 be a squarefree positive integer, all of whose prime
  factors are congruent to 1 modulo 4. Assume that Q(sqrt -n) has no ideal class of order 4.
  Then the full BSD conjecture holds for the elliptic curve y^2 = x^3 - n^2 x over Q."
  Its proof treats p = 2 in one sentence: by the explicit Gross-Zagier formula of [CST] "one can
  also check that the 2-part of BSD holds by noting that dim_F2 Sel_2(E^(n)/Q)/Im(E^(n)(Q)_tor) = 1".
  No other part of the paper concerns p = 2 (Sections 2-4 assume p odd, split in K).
  **Verdict on the sketch: it is not a proof.** It names neither the 2-adic valuation of
  L'(E_n,1)/(Omega Reg), nor how the Selmer dimension is obtained, nor the Tamagawa/torsion
  bookkeeping. Below the 2-part is proved in full from two different inputs:
  (I) the 2-adic valuation of the analytic side, from [tianyuanzhang2017, Theorem 1.2], which is
  the published consequence of the explicit Gross-Zagier formula (its proof applies the explicit
  Gross-Zagier formula [tianyuanzhang2017, Theorem 4.9], of Cai-Shu-Tian type, see the proof of
  [tianyuanzhang2017, Theorem 3.3]); (II) a complete 2-isogeny descent written out here, which
  gives Sha(E_n)[2] = 0 and the index rho(n) = 0 needed to apply (I). The class-group hypothesis
  enters through Redei's 4-rank formula in the form [fouvrykluners2007, Theorem 5].
  Cai-Shu-Tian (Algebra Number Theory 8 (2014)) is not used directly and was not read: the only
  consequence of it used is [tianyuanzhang2017, Theorem 1.2], cited as a published theorem.
* [tianyuanzhang2017] arXiv:1411.4728 v1 (only version), TeX source; read: Section 1 in full,
  statements of Section 3.1, the height-identity part of the proof of Theorem 3.3, Section 4.3.
  Theorem counters are per section (`\newtheorem{thm}{Theorem}[section]`, shared with cor, lem,
  prop, remark): Theorem 1.1 = label `lg`, Theorem 1.2 = label `lg'`, Remark 1.3, Corollary 1.4.
  Journal: Asian J. Math. 21 (2017) 721-774; journal numbering not checked (K5/K13).
* [fouvrykluners2007] preprint PDF (text layer), Section 1 (Definition 2, Theorem 5) and
  Section 3 (Lemmas 5-9, proof of Theorem 5) read. Journal numbering not checked.

## 1. Statement (ledger wording, verbatim)

Let S_32 be the set of elliptic curves E/Q isogenous to E_n: y^2 = x^3 - n^2 x, where n = 5 mod 8
is a squarefree positive integer all of whose prime factors are 1 mod 4 and the class group of
Q(sqrt -n) has no element of order 4 (the family of Li-Liu-Tian, arXiv:1605.01481 v1, Theorem 1.2;
where this wording and the theorem differ, S_32 is the set satisfying both). For every E in S_32
with r_an(E) <= 1 and N(E) >= 10000: the 2-part of the BSD formula for E, i.e.
ord_2(L^(r)(E,1)/(r! Omega_E Reg(E/Q))) = ord_2(#Sha(E/Q) prod_l c_l / #E(Q)_tors^2) with r = r_an(E).

The ledger wording and [liliutian2016, Theorem 1.2] state the same family (n = 5 mod 8,
squarefree, positive, all prime factors = 1 mod 4, no ideal class of order 4 in Q(sqrt -n)).
The proof below proves the 2-part for every such n (no use of N >= 10000; the restriction only
shrinks the set).

## 2. Conventions

* omega_E: invariant differential of a global minimal model; Omega_E = int_{E(R)} |omega_E|;
  c_l = [E(Q_l) : E_0(Q_l)]; Reg(E) = det of the Neron-Tate pairing <P,Q> = h(P+Q) - h(P) - h(Q)
  (h the canonical height with h(P) = (1/2) lim 4^{-N} log H(x(2^N P)), so <P,P> = 2 h(P));
  Lambda(E) = L^(r)(E,1)/r!, r = r_an(E).
* P_2(E) is the Definition of BSD.R01.FORM.ISO: Lambda(E)/(Omega_E Reg(E)) is a non-zero rational
  number and ord_2(Lambda(E)/(Omega_E Reg(E))) = ord_2(#Sha(E)(2) prod_l c_l(E)/#E(Q)_tors^2).
  When Sha(E/Q) is finite this is the identity of the leaf.
* [x/p] in F_2 denotes the additive Legendre symbol ((x/p) = (-1)^[x/p]) for p odd, x a p-unit.
* Throughout: n = p_1 ... p_k (k >= 1) squarefree, n = 5 mod 8, all p_i = 1 mod 4, and
  Cl(Q(sqrt -n)) has no element of order 4. Every divisor m of n is = 1 mod 4, so m = 1 or 5
  mod 8, and n/m = 5m mod 8 (as m^2 = 1 mod 8). Also (-1/p) = 1 for p | n.

Curves: E = E_n: y^2 = x^3 - n^2 x (a = 0, b = -n^2 in y^2 = x^3 + a x^2 + b x);
A: y^2 = x^3 + 4n^2 x; E': y^2 = x^3 - 16 n^2 x, and E' = E via (X,Y) = (4x, 8y).
phi: A -> E' is the 2-isogeny of [silverman2009, Proposition X.4.9] for (a,b) = (0, 4n^2), with
kernel {O, (0,0)}; psi: E -> A is the 2-isogeny of the same proposition for (a,b) = (0, -n^2),
kernel {O, (0,0)} (its target y^2 = x^3 + 4n^2 x is A). phi^ (the dual of phi) and psi are
2-isogenies E -> A with the same kernel {O,(0,0)} (ker phi^ = phi(A[2]) = {O,(0,0)}, from the
formula phi(x,y) = (y^2/x^2, ...), which sends the points (+-2n sqrt(-1), 0) to (0,0)), so
psi = u o phi^ for an isomorphism u: A -> A over Q, u = +-1 (Aut_Q of a curve y^2 = x^3 + Bx is
{+-1}). Hence phi o psi = +-[2] on E and psi(E(Q)) = phi^(E(Q)).

## 3. Cited results (exact statements used)

**(R1) [silverman2009, Proposition X.4.9] (2-isogeny descent; book not re-read, locator as in
standard use, cf. [silverman2009, Section X.4] in earlier ledger drafts).** For
C: y^2 = x^3 + a x^2 + b x, C': Y^2 = X^3 - 2aX^2 + (a^2 - 4b) X, alpha: C -> C' with kernel
{O,(0,0)}, S = {infinity, 2, primes dividing b(a^2-4b)}: the map C'(Q) -> Q*/Q*^2,
(X,Y) -> X, (0,0) -> a^2 - 4b, O -> 1, induces an injection C'(Q)/alpha(C(Q)) -> Q(S,2), and
the alpha-Selmer group is S^(alpha) = {d in Q(S,2) : C_d(Q_v) != empty for all v in S}, where
C_d: d w^2 = d^2 - 2ad z^2 + (a^2 - 4b) z^4, whose smooth projective model is the quartic
N^2 = d M^4 - 2a M^2 e^2 + ((a^2-4b)/d) e^4, (M,e) != (0,0) (put z = e/M, multiply the
equation by M^4/d and set N = w M^2; the points with M = 0 are the points at infinity of the
affine model, so local solvability of the two models is the same). Also
[silverman2009, Theorem X.4.2]: 0 -> C'(Q)/alpha(C(Q)) -> S^(alpha) -> Sha(C/Q)[alpha] -> 0.

**(R2) [silverman2009, Proposition VII.3.1(b)]**: for a prime p of good reduction, the prime-to-p
torsion of E(Q) injects into E~(F_p).

**(R3) [silverman1994, Algorithm IV.9.4] (Tate's algorithm, steps 1-6).**

**(R4) [fouvrykluners2007, Theorem 5] (with Definition 2, Lemmas 6, 7, 8 of that paper).**
For a fundamental discriminant D, 2^{rk_4(C_D)} = (1/2) #{b : b > 0 squarefree, b | D,
(b | -b') = 1}, where b' is the squarefree integer with bD = b' c^2, (a | b) = 1 iff
x^2 - a y^2 - b z^2 = 0 has a non-trivial rational solution, C_D is the narrow class group (equal
to the class group for D < 0), rk_4(G) = rk_2(G^2). Lemma 6: for squarefree coprime a, b with
b > 0, (a|b) = 1 iff a is a square mod b and b is a square mod |a|. Lemma 7: for squarefree odd
coprime a, b with b > 0, (2a|2b) = 1 iff 2a is a square mod b and 2b is a square mod |a|.
For D < 0: rk_4(Cl_D) = 0 iff Cl_D has no element of order 4 (rk_4 = 0 iff the 2-part of
Cl_D^2 is trivial iff the 2-Sylow subgroup of Cl_D is elementary abelian).

**(R5) [tianyuanzhang2017, Section 1 and Theorem 1.2].** For squarefree positive n, with E_n:
n y^2 = x^3 - x, k(n) = number of odd prime factors, a(n) = 1 for n odd,
Omega_{n,inf} = (2/sqrt n) int_1^inf dx/sqrt(x^3 - x), R_n = "twice of the Neron-Tate height of a
generator of E_n(Q)/E_n(Q)_tor (in the case of rank one)", and, when ord_{s=1} L(E_n,s) = 1,
L(n) := [L'(E_n,1)/(2^{2k(n)-2-a(n)} Omega_{n,inf} R_n)]^{1/2} ("defined up to a sign"); the
paper states: "The definition is made so that the full BSD conjecture for E_n in the case
ord_{s=1} L(E_n,s) <= 1 writes as #Sha(E_n) = L(n)^2". g(d) := #(2 Cl(Q(sqrt -d))), odd iff
Cl(Q(sqrt -d)) has no element of exact order 4. For n = 5,6,7 mod 8, 2^{rho(n)} =
[E_n(Q) : phi_n(A_n(Q)) + E_n[2]] for the 2-isogeny phi_n: A_n: 2n v^2 = u^3 + u -> E_n,
phi_n(u,v) = ((u + 1/u)/2, (v/(2u))(u - 1/u)).
Theorem 1.2: "Let n = 5, 6, 7 (mod 8) be a positive and square-free integer. Then L(n) is an
integer. If n = 5, 7 (mod 8), then 2^{-rho(n)} L(n) is even only if
Sum1 := sum_{n = d_0 ... d_l, d_i = 1 mod 8, i > 0} prod_i g(d_i) = 0 mod 2 and
Sum2 := sum_{n = d_0 ... d_l, d_0 = 5,6,7, d_1 = 1,2,3 mod 8, d_i = 1 mod 8, i > 1} prod_i g(d_i)
= 0 mod 2", decompositions non-ordered with all d_i > 1.

Hypothesis table for (R5) (K5/K13):

| [tianyuanzhang2017, Theorem 1.2] clause | where it holds |
|---|---|
| n positive, squarefree | ledger hypothesis |
| n = 5 mod 8 (the case "n = 5, 7 mod 8") | ledger hypothesis |
| conclusion used: L(n) in Z; L(n) odd if 2^{-rho} = 1 and Sum1 odd | Steps 5-6 below verify rho(n) = 0 and Sum1 odd |
| ord_{s=1} L(E_n,s) = 1 (to use the rank-one formula for L(n)) | Step 1 |

**(R6) Root numbers of twists, [radziwillsound2015, Section 1] (the same citation and form
already used in an earlier ledger draft; only the cited statement is used here):** for (d, N) = 1, d a fundamental discriminant, E^(d) has
conductor N d^2 and root number w(E) chi_d(-N).

## 4. Proof

Fix E in S_32 with r_an(E) <= 1 and N(E) >= 10000, and n as in Section 2 with E isogenous to E_n.
Write E for E_n until Step 8.

**Step 1 (r_an(E_n) = 1, rank 1, Sha finite).** E_n is the twist of E_1: y^2 = x^3 - x
(conductor 32, Cremona 32a2) by Q(sqrt n); n = 1 mod 4 is a fundamental discriminant prime to 32.
By (R6), w(E_n) = w(E_1) chi_n(-32) = w(E_1) (n/-1)(n/2)^5 = w(E_1) (n/2) = -w(E_1), since the
Kronecker symbol (n/2) = -1 for n = 5 mod 8 and (n/-1) = 1 for n > 0. w(E_1) = +1
(computed: PARI ellrootno, bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.UNIF.LLT32/llt32root.out;
also L(E_1,1) = 0.6555... != 0). So w(E_n) = -1 and by BSD.MOD (-1)^{r_an} = w, r_an(E_n) is odd.
L(E,s) = L(E_n,s) (isogenous curves have the same L-function), so r_an(E_n) = r_an(E) <= 1, hence
r_an(E_n) = 1. By BSD.R01.RANK, rank E_n(Q) = 1 and Sha(E_n/Q) is finite.

**Step 2 (local invariants of E_n).** The model y^2 = x^3 - n^2 x has Delta = 64 n^6,
c_4 = 48 n^2; v_p(Delta) = 6 < 12 for p | 2n, so it is a global minimal model.
* p | n (odd): the singular point mod p is (0,0); p | a_3, a_4, a_6, p | b_2 = 0 (not I_m),
  p^2 | a_6 = 0 (not II), p^3 | b_8 = -a_4^2 = -n^4 (not III), p^3 | b_6 = 0 (not IV); p | a_2,
  p^2 | a_4, p^3 | a_6 hold, and P(T) = T^3 + a_{2,1} T^2 + a_{4,2} T + a_{6,3} = T^3 - (n/p)^2 T
  = T(T - n/p)(T + n/p) has three distinct roots in F_p. By (R3) step 6: type I_0^*, f_p = 2,
  c_p = 1 + #{roots in F_p} = 4.
* p = 2: n odd, so n^2 = 1 mod 8 and the singular point mod 2 of y^2 = x^3 + x is (1,0).
  With x -> x + 1: y^2 = x^3 + 3x^2 + (3 - n^2) x + (1 - n^2), i.e. a_1 = a_3 = 0, a_2 = 3,
  a_4 = 3 - n^2, a_6 = 1 - n^2. Then 2 | a_3, a_4, a_6; b_2 = 12 is even (not I_m);
  v_2(a_6) >= 3 (not II); b_8 = 4 a_2 a_6 - a_4^2 = 12(1 - n^2) - (3 - n^2)^2 with
  v_2(12(1-n^2)) >= 5 and v_2((3 - n^2)^2) = 2 (3 - n^2 = 2 mod 8), so v_2(b_8) = 2 < 3. By (R3)
  step 4: type III, c_2 = 2, f_2 = v_2(Delta) - 1 = 5.
  Hence N(E_n) = 2^5 prod p^2 = 32 n^2 and prod_l c_l(E_n) = 2 * 4^k, ord_2 = 2k + 1.
* Real place: Delta > 0, E_n(R) has two components.
* Torsion: for an odd prime p = 3 mod 4 with p not dividing n, x -> -x changes the sign of
  x^3 - n^2 x and -1 is a non-square mod p, so each pair {x, -x} with x^3 - n^2 x != 0 gives exactly
  two points; with O and the three roots, #E~(F_p) = p + 1. 3 and 7 do not divide n (all prime
  factors of n are 1 mod 4), so #E~(F_3) = 4, #E~(F_7) = 8. By (R2) at p = 3 the prime-to-3
  torsion has order dividing 4; by (R2) at p = 7 the 3-primary torsion embeds in a group of order 8,
  so it is trivial. Hence #E_n(Q)_tors divides 4, and E_n[2] = {O, (0,0), (+-n, 0)} is rational:
  E_n(Q)_tors = E_n[2], of order 4.
(Checked numerically for all 161 admissible n <= 3000: llt32root.out.)

**Step 3 (the set D(n) and Redei).** For b in the group G = {2^e m : e in {0,1}, m | n}
(= squarefree divisors of 2n, multiplication modulo squares), and p | n, put
f_p(b) := [u/p], where u = b if p does not divide b and u = -b n/p^2 if p | b (u is a p-unit).
For b, b' in G, (b(-n)^{v_p(b)})(b'(-n)^{v_p(b')}) and bb'' (-n)^{v_p(bb'')} (with bb'' the
squarefree representative of bb') differ by a rational square, and each has even p-adic valuation;
so f_p is a homomorphism G -> F_2. For b = 2^e m: if p does not divide m, f_p(b) = 0 iff 2^e m is
a square mod p; if p | m, -b n/p^2 = -2^e (m/p)(n/p) and (m/p)(n/p) = (n/m)(m/p)^2, so (using
(-1/p) = 1) f_p(b) = 0 iff 2^e (n/m) is a square mod p. Let F_n = (f_p)_{p|n}: G -> F_2^k and
K(n) = ker F_n.

Claim 3a: K(n) is exactly the set counted in (R4) for D = -4n. D = -4n is a fundamental
discriminant (-n = 3 mod 4). The b > 0 squarefree dividing D are b = 2^e m, m | n. For b = m,
bD = -4m^2 (n/m), so -b' = n/m and (m | n/m) = 1 iff (R4, Lemma 6, a = m, b = n/m) m is a square
mod n/m and n/m is a square mod m, i.e. iff f_p(m) = 0 for all p | n (a unit is a square modulo a
squarefree odd number iff it is a square modulo each prime factor). For b = 2m, bD = -4m^2 2(n/m),
so -b' = 2n/m and (2m | 2(n/m)) = 1 iff (R4, Lemma 7) 2m is a square mod n/m and 2n/m is a square
mod m, i.e. iff f_p(2m) = 0 for all p | n. So 2^{rk_4(Cl_{-4n})} = #K(n)/2.

Claim 3b: K(n) = {1, n}. Since Cl(Q(sqrt -n)) has no element of order 4, rk_4 = 0 (R4), so
#K(n) = 2. f_p(1) = 0; f_p(n) = [-n^2/p^2 / p] = [-(n/p)^2/p] = 0; and n != 1. So K(n) = {1, n}.
In particular D(n) := {m | n : f_p(m) = 0 for all p | n} = {1, n}, and no b = 2m lies in K(n).

**Lemma 3c.** Let d > 1 be squarefree, d = 1 mod 8, all prime factors = 1 mod 4. Then
Cl(Q(sqrt -d)) has an element of order 4, i.e. g(d) is even.
Proof. Apply the construction above to d (k' = number of prime factors of d): F_d: G_d -> F_2^{k'},
G_d of order 2^{k'+1}, and by Claim 3a (whose proof used only d squarefree, d = 1 mod 4, all prime
factors = 1 mod 4) 2^{rk_4} = #ker F_d / 2. The image of F_d lies in the hyperplane
H = {x : sum x_p = 0}: it suffices to check generators. b = 2: sum_p [2/p] is the additive Jacobi
symbol [(2/d)] = 0 since d = 1 mod 8. b = q prime, q | d: f_p(q) = [q/p] for p != q and
f_q(q) = [-q d/q^2 / q] = [(d/q)/q] = sum_{p != q} [p/q]; so sum_p f_p(q) = sum_{p != q}([q/p] +
[p/q]) = 0 by quadratic reciprocity (p, q = 1 mod 4). Hence #ker F_d >= 2^{k'+1}/2^{k'-1} = 4,
rk_4 >= 1, and Cl has an element of order 4; 2 Cl then has even order. []

**Step 4 (the phi- and psi-Selmer groups).**
(4a) psi: E -> A, (a,b) = (0,-n^2), a^2 - 4b = 4n^2. By (R1), A(Q)/psi(E(Q)) injects into
S^(psi) = {d in Q(S,2) : C_d(Q_v) != empty, v in S}, S = {inf, 2, p | n}, C_d: N^2 = d M^4 +
(4n^2/d) e^4. Let d in S^(psi), d squarefree, d | 2n up to sign.
- v = inf: if d < 0, the right side is < 0 for real (M,e) != (0,0); so d > 0, d = 2^e m, m | n.
  Write c = n/m, so 4n^2/d = 2^{2-e} m c^2.
- v = 2, e = 1: N^2 = 2m(M^4 + c^2 e^4) with (M,e) primitive in Z_2^2. If exactly one of M, e is
  even, v_2(RHS) = 1: impossible. If both are odd, M^4 = e^4 = 1 mod 16 and c^2 = 1 mod 16 if
  c = +-1 mod 8, c^2 = 9 mod 16 if c = +-3 mod 8; so RHS = 4 m u with u = (1 + c^2)/2 mod 8. As
  c = 5m mod 8: m = 1 mod 8 gives c = 5, u = 5, m u = 5 mod 8; m = 5 mod 8 gives c = 1, u = 1,
  m u = 5 mod 8. A 2-adic unit is a square only if it is 1 mod 8: impossible. So e = 0, d = m.
- v = p | n, p does not divide m (so p | c): (M,e) primitive in Z_p^2. If p does not divide M, then
  N^2 = m M^4 mod p with m M^4 a unit: (m/p) = 1. If p | M, then p does not divide e, the term
  4 m c^2 e^4 has valuation 2 and m M^4 valuation >= 4, so N = p N' with
  N'^2 = 4 m (c/p)^2 e^4 mod p: (m/p) = 1. So f_p(m) = 0.
- v = p | m: if p | M or p | e (not both), v_p(RHS) = 1: impossible; so M, e are units,
  p | N, p^2 | m M^4 + 4 m c^2 e^4, so M^4 = -4 c^2 e^4 mod p: -4c^2 = (2ic)^2 (i^2 = -1 in F_p)
  is a fourth power, so (2ic/p) = 1 or (-2ic/p) = 1, equivalently (as (-1/p) = 1)
  (2/p)(i/p)(c/p) = 1. Here (i/p) = i^{(p-1)/2} = (-1)^{(p-1)/4} = (2/p) (p = 1 mod 4), so
  (c/p) = 1, i.e. f_p(m) = 0.
Hence S^(psi) is contained in D(n) = {1, n} (Claim 3b): #S^(psi) <= 2.
(4b) phi: A -> E', (a,b) = (0, 4n^2), a^2 - 4b = -16n^2. By (R1), E'(Q)/phi(A(Q)) injects into
S^(phi) = {d : C_d(Q_v) != empty, v in S}, C_d: N^2 = d M^4 - (16n^2/d) e^4. The image of
(0,0) is -16n^2 = -1, of (+-4n, 0) is +-n: so S^(phi) contains {1, -1, n, -n}, and S^(phi) is a
group, so it suffices to determine its positive elements d = 2^e m, m | n; c = n/m,
16n^2/d = 2^{4-e} m c^2.
- v = 2, e = 1: N^2 = 2m M^4 - 8 m c^2 e^4, (M,e) primitive. M odd: RHS = 2m(M^4 - 4c^2 e^4),
  valuation 1. M even, e odd: v_2(2mM^4) >= 5, v_2(8mc^2e^4) = 3, valuation 3. Impossible.
- v = p | n, p does not divide m: as in (4a) (the sign of the e^4 term does not matter since
  (-1/p) = 1): (m/p) = 1.
- v = p | m: M, e units, M^4 = 16 c^2 e^4 mod p, so (4c)^2 is a fourth power, (+-4c/p) = 1,
  (c/p) = 1.
So the positive elements of S^(phi) lie in D(n) = {1, n}: S^(phi) = {1, -1, n, -n}, #S^(phi) = 4.

**Step 5 (Mordell-Weil quotients; Sha[2] = 0; rho(n) = 0).**
With phi o psi = +-[2] (Section 2), the sequence
0 -> A(Q)[phi]/psi(E(Q)[2]) -> A(Q)/psi(E(Q)) --phi--> E(Q)/2E(Q) -> E(Q)/phi(A(Q)) -> 0
is exact: phi(psi E(Q)) = 2E(Q); if phi(a) = 2e = phi(psi(+-e)) then a - psi(+-e) is in
A(Q)[phi]; the right map is the quotient by phi(A(Q))/2E(Q). Here A(Q)[phi] = {O, (0,0)} and
psi(E[2]) = A[phi] (psi(E[2]) has order 2 and is killed by phi), so the first term is 0 and
#E(Q)/2E(Q) = #A(Q)/psi(E(Q)) * #E(Q)/phi(A(Q)). By Steps 1-2, E(Q) = Z x E[2], so
#E(Q)/2E(Q) = 8. The images of the four points of E[2] in E(Q)/phi(A(Q)) are 1, -1, n, -n,
pairwise distinct in Q*/Q*^2 (n > 1 squarefree), so #E(Q)/phi(A(Q)) >= 4; with Step 4b,
E(Q)/phi(A(Q)) = S^(phi) has order 4 and is the image of E[2]. Hence #A(Q)/psi(E(Q)) = 2 and, by
Step 4a, A(Q)/psi(E(Q)) = S^(psi). By [silverman2009, Theorem X.4.2], Sha(A/Q)[phi] = 0 and
Sha(E/Q)[psi] = 0. If x in Sha(E/Q)[2], then psi(x) in Sha(A/Q)[phi] = 0 (phi psi = +-2), so x is
in Sha(E/Q)[psi] = 0. So Sha(E_n/Q)[2] = 0, hence Sha(E_n/Q)(2) = 0 (a non-zero element of
2-power order has a non-zero multiple of order 2).
Moreover E(Q) = phi(A(Q)) + E[2]. TYZ's phi_n: A_n -> E_n is, after the Q-isomorphisms
A_n = A ((u,v) -> (2nu, 4n^2 v)) and E_n = E ((x,y) -> (nx, n^2 y)), a Q-rational 2-isogeny from A
whose kernel is the unique rational subgroup of order 2 of A, {O,(0,0)} (phi_n(u,v) -> O as u -> 0);
hence phi_n = iota o phi for a Q-isomorphism iota of the targets, and phi_n(A_n(Q)) + E_n[2]
corresponds to phi(A(Q)) + E[2] = E(Q). So rho(n) = 0.
(Numerical check: for 27 admissible n <= 700 with a generator P found by PARI, core(x(P)) = -1,
in {+-1, +-n}, and ellrank's 2-descent bound is 1, i.e. dim Sel_2/E[2] = 1, as in Li-Liu-Tian:
llt32check.out.)

**Step 6 (the analytic side, from (R5)).** Sum1 for n: the decomposition with l = 0 (d_0 = n)
contributes g(n), odd by hypothesis (R5: g(n) odd iff no element of order 4). Every term with
l >= 1 contains a factor g(d_1) with d_1 > 1, d_1 | n, d_1 = 1 mod 8; d_1 is squarefree with all
prime factors = 1 mod 4, so g(d_1) is even by Lemma 3c. Hence Sum1 = 1 mod 2. By (R5),
2^{-rho(n)} L(n) = L(n) (Step 5) is not even; L(n) is an integer by (R5); so L(n) is odd. By
Step 1, ord L(E_n,s) = 1, so L(n)^2 = L'(E_n,1)/(2^{2k-3} Omega_{n,inf} R_n) (k(n) = k,
a(n) = 1), with L(n)^2 an odd integer.

**Step 7 (normalisation check (a)).**
(i) L-function: E_n: n y^2 = x^3 - x is Q-isomorphic to y^2 = x^3 - n^2 x by (x,y) -> (nx, n^2 y):
same L-function.
(ii) Period: on the minimal model Y^2 = X^3 - n^2 X, omega = dX/(2Y). The identity component of
E(R) is X >= n; int over it of |omega| = 2 int_n^inf dX/(2 sqrt(X^3 - n^2 X)) = (with X = n x)
n^{-1/2} int_1^inf dx/sqrt(x^3 - x). The other component is its translate by the 2-torsion
point (0,0) (which lies on the oval -n <= X <= 0); translation preserves omega, so
Omega_E = int_{E(R)} |omega| = 2 n^{-1/2} int_1^inf dx/sqrt(x^3 - x) = Omega_{n,inf}.
(Numerically equal to 1e-38 for 27 n: llt32check.out.)
(iii) Regulator: by Steps 2 and 5, the ledger BSD formula for E_n reads
L'(E_n,1)/(Omega_E Reg) = #Sha * (2 * 4^k)/16 = #Sha * 2^{2k-3}, i.e. #Sha = L'(E_n,1)/(2^{2k-3}
Omega_E Reg). (R5) states that its definition of L(n) "is made so that the full BSD conjecture ...
writes as #Sha(E_n) = L(n)^2"; with (i)-(ii) this holds iff R_n = Reg(E_n), i.e. "the
Neron-Tate height" in R_n = 2 * (height) is the canonical height h of Section 2 and
R_n = <P,P> = Reg. This is the normalisation under which (R5) is read. It is confirmed
numerically: with R_n = Reg(E_n) (PARI ellheight, which satisfies the BSD formula numerically,
Sha_an = 1.000 for all 27 curves), L(n)^2 = 1.0000 for all 27 n tested (llt32check.out), an odd
square as (R5) asserts; with R_n = 2 Reg one would get L(n)^2 = 1/2, contradicting the integrality
in (R5), so no other power of 2 is compatible with the source. (Flag for review: the source
does not spell out its height normalisation beyond the sentence quoted; the identification
rests on that sentence and this check.)
Hence L'(E_n,1)/(Omega_E Reg(E_n)) = 2^{2k-3} L(n)^2 is a non-zero rational number with
ord_2 = 2k - 3.

**Step 8 (P_2 for E_n, then for E).** Right side for E_n: Sha(E_n/Q)(2) = 0 (Step 5),
ord_2 prod c_l = 2k + 1, #E_n(Q)_tors^2 = 16 (Step 2): ord_2 = 2k + 1 - 4 = 2k - 3. Left side
(Step 7, r = 1, Lambda = L'(E_n,1)): 2k - 3. So P_2(E_n) holds, with Sha(E_n/Q)(2) finite
(trivial). E is isogenous to E_n over Q, so by BSD.R01.FORM.ISO (p = 2) Sha(E/Q)(2) is finite and
P_2(E) holds. Sha(E/Q) is finite (BSD.R01.RANK, r_an(E) = 1), so ord_2 #Sha(E)(2) = ord_2 #Sha(E/Q)
and P_2(E) is the identity of the leaf with r = r_an(E) = 1. []

## 5. Checks (a)-(d)

(a) Normalisations: Step 7 (L-function, Omega with two real components, regulator; the one
power of 2 not fixed by the source text is fixed by its own BSD sentence and checked numerically).
(b) Hypotheses: table under (R5); (R4) applied to D = -4n and D = -4d_1 (fundamental, D < 0);
(R1) applied with S containing all bad primes and 2; (R6) with (n, 32) = 1, n a fundamental
discriminant. Locators re-checked in the versions read: [liliutian2016, Theorem 1.2],
[tianyuanzhang2017, Theorem 1.2] (arXiv v1 counters), [fouvrykluners2007, Theorem 5, Lemmas 6-8]
(preprint). Not re-read: [silverman2009] X.4.2, X.4.9, VII.3.1(b) and [silverman1994] IV.9.4
(standard locators, as in earlier ledger drafts); journal numberings of all three papers.
(c) refs.bib: entries liliutian2016, tianyuanzhang2017, fouvrykluners2007 added (public
bibliographic data, what was read).
(d) BSD.R01.FORM.ISO moves P_2 from E_n to every curve of its isogeny class (Step 8).

Dependencies used (K9): BSD.R01.FORM.ISO, BSD.R01.RANK, BSD.MOD.

Numerical files: bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.UNIF.LLT32/llt32check.gp,
llt32check.out (27 curves n <= 700: c_2 = 2, c_p = 4, tors 4, Omega_E = Omega_{n,inf},
r_an = 1, Sha_an = 1, L(n)^2 = 1, x(P) in torsion image; Lemma 3c for all d <= 20000: 0
failures; #D(n) = 2 iff Cl(Q(sqrt -n)) has no element of order 4, for all 258 n <= 5000 with n = 5 mod 8
squarefree and all prime factors = 1 mod 4: 0 mismatches) and llt32root.gp, llt32root.out (161 curves n <= 3000: root number -1,
type III with c_2 = 2, c_p = 4, torsion 4, N = 32 n^2).
