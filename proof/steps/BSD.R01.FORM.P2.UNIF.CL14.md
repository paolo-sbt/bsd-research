# BSD.R01.FORM.P2.UNIF.CL14 — Twists of X_0(14) (Choi-Li, rank 0), attempt 2 (repair)

Method: others: Choi-Li, J. Number Theory 224 (2021) 142-164, read in full (journal version, the
only version found), with the common checks (a)-(d) of the family leaves.

What changed against attempt 1 (rejected, report
bsd-research-ops/ledger/reviews/BSD.R01.FORM.P2.UNIF.CL14.verify-proofs.md). Attempt 1 cited
[choili2021, Theorem 1.1], whose proof omits Theorem 5.4 for r odd (p. 161) and Theorem 5.6 for
t odd (p. 163) and only sketches Propositions 2.1, 2.2. This draft does **not** cite Theorem 1.1,
Theorems 5.3, 5.4, 5.6, Proposition 5.5, Propositions 2.1, 2.2 or Corollary 2.3 of [choili2021].
Their content is re-proved below, for all parities, from the written ingredients I1-I9 of
[choili2021] listed in Section 2:
* Lemma 3 (Gross-point congruence) is one uniform argument that gives Theorem 5.3, the second
  assertion of Theorem 5.4, and Theorem 5.6 for t even **and t odd** (the parity of t plays no
  role in it);
* Lemma 4 (genus-period congruence) gives the first assertion of Theorem 5.4 for r even **and r
  odd** (the two parities differ only in ord_2 C, C = 6 or 3);
* Proposition 6 (2-descent) replaces Propositions 2.1, 2.2 and Corollary 2.3, computed directly
  for the family; Cassels/parity is not needed.
The accepted parts of attempt 1 (normalisation (a), torsion, ISO transfer (d)) are kept (Section 7).

## Statement (ledger wording, verbatim)

Let A = X_0(14) (Cremona 14a1) and S_14 the set of elliptic curves E/Q isogenous to A^(M) with
M = eps q_1...q_r squarefree, eps = +1 or -1, M = 1 mod 4, each q_i inert in Q(sqrt -7) and in
Q(sqrt 2) (the family of Choi-Li, J. Number Theory 224 (2021) 142-164, DOI
10.1016/j.jnt.2021.01.011, Theorem 1.1; where this wording and the theorem differ, S_14 is the set
satisfying both). For every E in S_14 with r_an(E) <= 1 and N(E) >= 10000: the 2-part of the BSD
formula for E, i.e. ord_2(L^(r)(E,1)/(r! Omega_E Reg(E/Q))) = ord_2(#Sha(E/Q) prod_l c_l /
#E(Q)_tors^2) with r = r_an(E).

## 1. Conventions and notation

* A^(M) is the quadratic twist of A by Q(sqrt M)/Q (M squarefree, M != 1; A^(1) = A). This is the
  convention of [choili2021, Section 1, p. 142].
* omega_E is the invariant differential of a global minimal model; Omega_E = int_{E(R)} |omega_E|;
  c_l(E) = [E(Q_l) : E_0(Q_l)]; T(E) = E(Q)_tors; Reg(E) = 1 if rk E(Q) = 0;
  Lambda(E) = L^(r)(E,1)/r!, r = r_an(E).
* P_2(E) ("the 2-part of the BSD formula holds for E") is the Definition of BSD.R01.FORM.ISO:
  Lambda(E)/(Omega_E Reg(E)) is a non-zero rational number and
  ord_2(Lambda(E)/(Omega_E Reg(E))) = ord_2(#Sha(E)(2) prod_l c_l(E) / #T(E)^2). When Sha(E/Q)
  is finite, ord_2 #Sha(E)(2) = ord_2 #Sha(E/Q) and P_2(E) is the identity of the leaf.
* L^alg(E,1) = L(E,1)/Omega_inf(E), Omega_inf(E) the fundamental real period of the Néron
  differential [choili2021, p. 143]; a rational number (loc. cit.; also BSD.R01.FORM.RAT).
* **The family F.** A prime l is *admissible* if l is inert in Q(sqrt -7) and in Q(sqrt 2), i.e.
  (-7/l) = -1 and (2/l) = -1; then l != 2, 7, l = +-3 mod 8. Admissible l = 1 mod 4 are the
  *q-primes* (l = 5 mod 8), admissible l = 3 mod 4 are the *p-primes* (l = 3 mod 8). For an
  admissible l put l* = (-1)^((l-1)/2) l, so l* = 1 mod 4. F is the set of squarefree M with
  M = 1 mod 4 all of whose prime factors are admissible (M = 1 allowed). For M in F with t
  p-primes, M = (-1)^t |M| (since |M| = 3^t mod 4), i.e. M = prod_{l | M} l*; conversely every
  product of l* over distinct admissible l lies in F. So F is exactly the set of M of the ledger
  statement (M = eps q_1...q_r with the q_i admissible and M = 1 mod 4), together with M = 1.
  omega(M) is the number of prime factors of M, t(M) the number of p-primes dividing M. For
  M, M' in F, "d is an F-divisor of M" means d in F and |d| divides |M|.
* "=_odd" between non-zero rationals means equality up to a factor of 2-adic valuation 0. All the
  L-value identities below are used only through ord_2.

Facts used repeatedly. (F1) 3 is a p-prime: 3 = 3 mod 8 and (3/7) = -1. (F2) For an admissible
l, by Lemma I3 below: a_l = 0 mod 4 if l is a q-prime, a_l = 2 mod 4 if l is a p-prime.

## 2. Cited inputs (written results of [choili2021]; none of them is one of the omitted cases)

* **I1** [choili2021, p. 143]: L^alg(A,1) = 1/6, A(Q) = Z/6, c_2(A) = 2, c_7(A) = 3, c_inf(A) = 1.
* **I2** [choili2021, Section 2, p. 145]: A has the model y^2 = x^3 + 13x^2 + 128x, A^(M) has the
  model y^2 = x^3 + 13M x^2 + 128M^2 x, and A'^(M): y^2 = x^3 - 26M x^2 - 343M^2 x is its quotient
  by <(0,0)>.
* **I3** [choili2021, Lemma 3.1, p. 148] (with proof): for an odd prime q != 7, a_q = 0 mod 4 if
  q = 5 mod 8 and q is inert in Q(sqrt -7); a_q = 2 mod 4 if q = 3 mod 8 and q is inert in
  Q(sqrt -7). (Other cases of the lemma are not used.)
* **I4** [choili2021, Proposition 4.1, pp. 151-152, and the last lines of the proof of
  Proposition 4.3, p. 155]: for B the definite quaternion algebra ramified at {inf, Q},
  {P, Q} = {2, 7}, and U = R^^x as in (4.4), X = B^x \ B^^x / U has two points g_1, g_2, and the
  basis f of pi^U is f(g_1) = 1, f(g_2) = -1; <f, f> = 6 if Q = 2 and <f, f> = 3 if Q = 7.
  Hence every value of f, of its right translates and of its pull-backs to K^x \ B^^x / U is +-1.
* **I5** [choili2021, Proposition 4.3, p. 154] (with proof, pp. 154-155): let p be a p-prime, M a
  product of distinct q-primes, d | M positive.
  (1) For K = Q(sqrt -p) and the test vector f_d of conductor d (Section 5.1, p. 156):
  L^alg(A^(d),1) L^alg(A^(-pd),1) = |P_d(f_d)|^2 / 6.
  (2) For K = Q(sqrt(-pM)) and the unramified genus character chi_d (Section 5.2, p. 159):
  L^alg(A^(d),1) L^alg(A^(-pM/d),1) = |P_d(f)|^2 / C, C = 6 or 3 as omega(M) is even or odd.
* **I6** [choili2021, Section 5.1, pp. 155-156, Definition 5.1 and Theorem 5.2 (the paper's
  proof: Nekovář, LMS Lecture Note Ser. 320 (2007), Proposition 4.8)]: for K = Q(sqrt -p) (p a p-prime) and B ramified at {inf, 2}, the Gross
  points x_m (m >= 1 coprime to 2*3*7*p, the l-component of x_m being diag(l^{ord_l m}, 1)) satisfy
  x_m U x_m^{-1} cap K^^x = O_m^^x, and for every prime l != 2, 3, 7, p and every such m with
  l not dividing m,
  u_m sum_{s in Gal(H_{ml}/H_m)} s.x_{ml} = T_l x_m (l inert in K),
  = (T_l - Frob_lambda - Frob_lambdabar) x_m (l = lambda lambdabar split in K),
  with u_m = 1 for m != 1 and u_1 = [O_K^x : Z^x] in {1, 3}. Here H_m is the ring class field of
  conductor m, Gal(H_m/K) = Pic(O_m) acts by left multiplication, and T_l acts on the right, so the
  two actions commute. f is a T_l-eigenvector with eigenvalue a_l for l not dividing 14
  [choili2021, Definition 4.2 (1)], so f(T_l xi) = a_l f(xi) for xi in Z[X].
* **I7** [choili2021, Section 5.3, in the proof of Theorem 5.6: p. 162 for t even, p. 163 for
  t odd]: for M as in Theorem 5.6 with t = t(M) >= 2, a p-prime p_1 | M, K = Q(sqrt -p_1) and chi
  the character of K(sqrt M)/K (of conductor |M|/p_1),
  L^alg(A^(M),1) L^alg(A^(-M/p_1),1) = |P(f)|^2 / 6, P(f) the period of the Gross-point test
  vector of conductor |M|/p_1 (the paper writes "As in Proposition 4.3, we have the explicit
  Waldspurger formula"). This is a statement of the paper (it is not one of the omitted cases; its
  proof is the proof of Proposition 4.3 for the character chi); the reviewer should note that the
  paper gives it with the words "As in Proposition 4.3". It is used here exactly as stated
  (see (W) below).
* **I8** [choili2021, Proposition 6.1, pp. 163-164] (with proof): for M squarefree odd non-zero:
  A^(M)(R) is connected; c_2(A^(M)) = 2, 6 for M = 1, 5 mod 8; c_7(A^(M)) in {1, 3} if 7 does not
  divide M; c_q(A^(M)) = 2 for q | M inert in Q(sqrt -7).
* **I9** [choili2021, proof of Proposition 5.5, p. 161]: for a p-prime p, the class number h_K of
  K = Q(sqrt -p) is odd (genus theory: -p has one prime factor).

**(W) The Waldspurger identity in the form used.** Let p_1 be a p-prime, K = Q(sqrt -p_1), and d
in F with p_1 not dividing d (so d = prod l* over the primes of d). Let f_d be the Gross-point
test vector of conductor |d| (I6), chi_d the character of K(sqrt d)/K, and
P_d(f_d) = sum_{s in Pic(O_{|d|})} f(s.x_{|d|}) chi_d(s) (an integer, by I4). Then
L^alg(A^(d),1) L^alg(A^(-p_1 d),1) =_odd |P_d(f_d)|^2 / 6.
Source: if t(d) = 0 this is I5 (1) (with "M" := d, p := p_1). If t(d) >= 1 put M_d = -p_1 d; then
M_d in F, t(M_d) = t(d) + 1 >= 2, and K(sqrt M_d) = K(sqrt d) because -p_1 is a square in K; so
chi_d is the chi of I7 for M_d, its conductor is |M_d|/p_1 = |d|, and -M_d/p_1 = d; I7 gives
L^alg(A^(M_d),1) L^alg(A^(d),1) = |P_d(f_d)|^2/6, which is (W). ("=_odd" only allows for the
normalising factor u_1^2 in {1, 9} when d = 1 and p_1 = 3, irrelevant 2-adically.)

## 3. Characters and indices (elementary)

**Lemma 1.** Let K be an imaginary quadratic field of discriminant D_K.
(a) Let c > 1 be a squarefree product of admissible primes coprime to D_K, and for d = prod_{l in
S} l* (S a set of primes dividing c) let chi_d be the quadratic character of Gal(K^ab/K)
cutting out K(sqrt d). Then chi_d factors through Gal(H_c/K) = Pic(O_c); the 2^{omega(c)}
characters chi_d (d | c in this sense) are pairwise distinct, so they are all the characters of
Gal(H_c^0/K), where H_c^0 is the fixed field of their common kernel and [H_c^0 : K] = 2^{omega(c)};
for l | c, l not dividing d, l split in K, lambda | l: chi_d(Frob_lambda) = chi_d(Frob_lambdabar) =
(d/l).
(b) #Pic(O_c) = h_K prod_{l | c} (l - e_l) / [O_K^x : {+-1}], with e_l = (D_K/l).
(c) If D_K = -pM with p a p-prime and M a product of q-primes, then for each positive d | M the
character chi_d of K(sqrt d)/K is unramified, and the 2^{omega(M)} characters chi_d are pairwise
distinct characters of Pic(O_K).

Proof. Class field theory: restriction gives Gal(K(sqrt d)/K) = Gal(Q(sqrt d)/Q) (d is not in
K^{x2}, see below) and Art_K(a)|_{Q(sqrt d)} = Art_Q(N_{K/Q} a), so chi_d = psi_d o N_{K/Q} on
ideles, psi_d the idele character of Q(sqrt d)/Q. Since d = 1 mod 4 is a fundamental
discriminant, psi_d is unramified outside |d|, trivial on R_{>0}, and at l | d its restriction
to Z_l^x is the Legendre symbol mod l.
(a) The ring class group of conductor c is K^x \ K^^x / C^x O_c^^x. psi_d o N is trivial on K^x
(N(K^x) in Q^x) and on C^x (N(C^x) = R_{>0}). For l not dividing d it is unramified at l, hence
trivial on N(O_{c,l}^x) in Z_l^x. For l | d: O_{c,l} = Z_l + l O_{K,l}, so every unit u = a + l b
(a in Z_l^x) has N(u) = a^2 mod l, a square mod l, killed by the Legendre symbol. So chi_d factors
through Pic(O_c). Distinctness: chi_d = chi_{d'} iff dd' in K^{x2} cap Q^x = Q^{x2} u D_K Q^{x2};
dd' is, up to squares, a product of l* with l | c, coprime to D_K, so this happens only for
d = d'. The d form a group (chi_d chi_{d'} = chi_{dd'/square}) of order 2^{omega(c)}, so by duality
the common kernel has index 2^{omega(c)}. For split l not dividing d:
chi_d(Frob_lambda) = psi_d(N lambda) = psi_d(l) = (d/l), and the same for lambdabar.
(b) The surjection K^x\K^^x/O_c^^x -> K^x\K^^x/O_K^^x has fibres
O_K^^x/(O_c^^x (O_K^x)); since O_K^x cap O_c^^x = O_c^x = {+-1} (c > 1), its order is
[O_K^^x : O_c^^x]/[O_K^x : {+-1}], and [O_K^^x : O_c^^x] = prod_{l|c} #(O_K/l)^x / #F_l^x =
prod_{l|c} (l - e_l) (inert: (l^2-1)/(l-1); split: (l-1)^2/(l-1)).
(c) chi_d = psi_d o N; at l | d, l ramifies in K and N(O_{K,l}^x) is the kernel in Z_l^x of the
local character of K_l/Q_l, which on Z_l^x is the Legendre symbol mod l (l odd, l | D_K); so
psi_d o N is trivial on O_{K,l}^x. At l | D_K, l not dividing d, at l not dividing D_K d and at
2 (d = 1 mod 4) psi_d is unramified, and it is trivial on C^x as before. Distinctness: dd' in
Q^{x2} u D_K Q^{x2} with dd' > 0 prime to p forces dd' in Q^{x2}, i.e. d = d'. QED

**Parity of the index.** In the situation of (a) with K = Q(sqrt -p_1), p_1 a p-prime not dividing
c, put m = omega(c) and u_1 = [O_K^x : {+-1}] in {1, 3}. By (a), (b),
[H_c : H_c^0] = #Pic(O_c)/2^m = h_K prod_{l | c} ((l - e_l)/2) / u_1, an integer, with h_K odd
(I9) and u_1 odd; so ord_2 [H_c : H_c^0] = sum_{l | c} ord_2((l - e_l)/2). For an admissible l,
(l - e_l)/2 is: q-prime inert in K: (q+1)/2, q + 1 = 6 mod 8, odd; q-prime split: (q-1)/2 =
2 mod 4, even; p-prime inert: (p+1)/2 = 2 mod 4, even; p-prime split: (p-1)/2 = 1 mod 4, odd.
Call l | c **good** if l is a q-prime split in K or a p-prime inert in K, **bad** otherwise. Then
[H_c : H_c^0] is odd iff c has no good prime factor.

## 4. The two congruences

**Lemma 2 (collapse of Gross points).** Let p_1 be a p-prime, K = Q(sqrt -p_1), B ramified at
{inf, 2}, f as in I4, c >= 1 a squarefree product of admissible primes != p_1 with 3 not dividing
c. For d = prod_{l in S} l* (S a set of primes of c) put
y_d^{(c)} = sum_{s in Gal(H_c/K)} chi_d(s) f(s.x_c).
Then y_d^{(c)} = u * prod_{l | c/|d|} lambda_l(d) * P_d(f_d), with u in {1, 1/3} and
lambda_l(d) = a_l if l is inert in K, lambda_l(d) = a_l - 2 (d/l) if l is split in K.
Consequently (F2): ord_2 lambda_l(d) = 1 if l is good, ord_2 lambda_l(d) >= 2 (possibly infinite)
if l is bad, and
ord_2 y_d^{(c)} = sum_{l | c/|d|} ord_2 lambda_l(d) + ord_2 P_d(f_d).

Proof. Induction on omega(c/|d|); for c = |d|, y_d^{(c)} = P_d(f_d) by definition. Let l | c/|d|,
c' = c/l. Every l | c is != 2, 3, 7, p_1 and c' is coprime to 2*3*7*p_1, so I6 applies with
m = c'. chi_d factors through Gal(H_{c'}/K) (Lemma 1 (a), |d| | c'). Writing Gal(H_c/K) as the
union of the cosets s~ Gal(H_c/H_{c'}), s~ a lift of s in Gal(H_{c'}/K),
u_{c'} y_d^{(c)} = sum_{s} chi_d(s) f(s~ . u_{c'} sum_{g in Gal(H_c/H_{c'})} g.x_c).
By I6 the inner element is T_l x_{c'} (inert) or (T_l - Frob_lambda - Frob_lambdabar) x_{c'}
(split). Left multiplication commutes with T_l and f(T_l xi) = a_l f(xi), so the inert case gives
a_l y_d^{(c')}. In the split case the extra terms are
- sum_s chi_d(s) f(s Frob_lambda . x_{c'}) - sum_s chi_d(s) f(s Frob_lambdabar . x_{c'})
= -(chi_d(Frob_lambda) + chi_d(Frob_lambdabar)) y_d^{(c')} (substitute s -> s Frob^{-1}; chi_d is
quadratic) = -2 (d/l) y_d^{(c')} by Lemma 1 (a). So y_d^{(c)} = u_{c'}^{-1} lambda_l(d) y_d^{(c')},
and u_{c'} = 1 unless c' = 1. Iterating gives the formula (u = product of the u_m^{-1}, in
{1, 1/3}). Valuations: a q-prime has a_q = 0 mod 4, so lambda = a_q has ord >= 2 (inert = bad) and
a_q -+ 2 = 2 mod 4 has ord 1 (split = good); a p-prime has a_p = 2 mod 4, so a_p has ord 1 (inert =
good) and a_p -+ 2 = 0 mod 4 has ord >= 2 (split = bad). QED

**Lemma 3 (Gross-point congruence).** In the setting of Lemma 2, let D' = prod_{l | c} l* (so
D' in F, |D'| = c, p_1 not dividing D') and m = omega(c). Assume
(H) ord_2 P_d(f_d) = omega(d) for every d = prod_{l in S} l* with S a proper subset of the primes of c.
Then ord_2 P_{D'}(f_{D'}) = m. (For c = 1 nothing is assumed: P_1(f_1) = sum over Pic(O_K) of
h_K values +-1, odd by I9, so ord_2 = 0.)

Proof. Let c > 1. For s in Gal(H_c/K), sum_{d} chi_d(s) = 2^m if s fixes H_c^0 and 0 otherwise
(Lemma 1 (a), orthogonality), the sum over the 2^m elements d = prod_{l in S} l*. Hence
(5.12')  sum_d y_d^{(c)} = 2^m y_0,  y_0 = sum_{s in Gal(H_c/H_c^0)} f(s.x_c),
and y_0 = [H_c : H_c^0] mod 2 because every f-value is +-1 (I4). Let g be the number of good
primes of c. By Section 3, 2^m y_0 = 2^m [g = 0] mod 2^{m+1} ([g = 0] = 1 if g = 0, else 0).
Let d != D', e = c/|d| > 1. By Lemma 2 and (H),
ord_2 y_d^{(c)} = sum_{l | e} ord_2 lambda_l(d) + omega(d) >= omega(e) + omega(d) = m,
with equality iff every prime of e is good; if e has a bad prime then ord_2 y_d^{(c)} >= m + 1.
The d != D' with e a product of good primes only are in bijection with the non-empty subsets of
the good primes: there are 2^g - 1 of them, each with y_d^{(c)} = 2^m mod 2^{m+1}. Therefore
y_{D'}^{(c)} = 2^m y_0 - sum_{d != D'} y_d^{(c)} = 2^m ([g = 0] - (2^g - 1)) mod 2^{m+1}.
If g = 0 the bracket is 1; if g >= 1 it is 1 - 2^g, odd. In both cases y_{D'}^{(c)} = 2^m
mod 2^{m+1}, and y_{D'}^{(c)} = P_{D'}(f_{D'}). QED

(This is the computation of [choili2021, (5.3)-(5.7), (5.12)] carried out once for all signs of
D' and all values of t; in particular nothing depends on the parity of t. Note that the index
[H_c : H_c^0] can be odd also when t(D') >= 1, e.g. p_1 = 3, c = 19, h = 1, (19-1)/(2*3) = 3,
which is why the general bracket [g = 0] - (2^g - 1) is used.)

**Lemma 4 (genus-period congruence).** Let p be a p-prime, M a product of r >= 1 distinct
q-primes, K = Q(sqrt(-pM)), and C, f, P_d(f) (d | M positive) as in I5 (2), ord_2 C = 1 if r is
even, 0 if r is odd. Put k = (r - 1 + ord_2 C)/2 (an integer: r/2 or (r-1)/2). Assume:
(i) for every d | M with d != 1, M: L^alg(A^(d),1) and L^alg(A^(-pM/d),1) are non-zero with
ord_2 = omega(d) - 1 and omega(M/d) respectively;
(ii) ord_2 L^alg(A^(-p),1) = 0;
(iii) x = ord_2 L^alg(A^(M),1) and y = ord_2 L^alg(A^(-pM),1) are finite with x + y = 2r - 1.
Then x = r - 1 (and y = r).

Proof. By Lemma 1 (c) and orthogonality, sum_{d | M, d > 0} P_d(f) = 2^r y_0 with y_0 in Z.
For d != 1, M, I5 (2) and (i) give 2 ord_2 P_d(f) = ord_2 C + (omega(d) - 1) + omega(M/d) = 2k, so
2^k | P_d(f); also 2^k | 2^r y_0 (k <= r). Hence P_1(f) + P_M(f) = 0 mod 2^k.
By I5 (2), I1 and (ii): 2 ord_2 P_1(f) = ord_2 C - 1 + y and 2 ord_2 P_M(f) = ord_2 C + x + 0; both
P's are non-zero integers by (iii). Their valuations a = ord_2 P_1(f), b = ord_2 P_M(f) satisfy
a + b = ord_2 C + (x + y - 1)/2 = ord_2 C + r - 1 = 2k. If a != b then min(a, b) < k and
ord_2(P_1(f) + P_M(f)) = min(a, b) < k, contradicting the congruence. So a = b = k and
x = 2k - ord_2 C = r - 1. QED

(For r even this is the written proof of [choili2021, Theorem 5.4, pp. 160-161]; for r odd it is
the omitted case, with C = 3: k = (r-1)/2, 2 ord P_1 = y - 1, 2 ord P_M = x. For r = 1 there are
no middle terms and k = 0.)

## 5. The 2-adic valuation of L^alg(A^(M),1) for all M in F

**Theorem 5.** For every M in F, L^alg(A^(M),1) is a non-zero rational number with
ord_2 L^alg(A^(M),1) = omega(M) - 1.

Proof. Strong induction on n = omega(M). n = 0: M = 1, L^alg(A,1) = 1/6 (I1). Let n >= 1 and
assume the theorem for all M in F with omega(M) < n ("level < n"). At level n we first treat
t(M) >= 1, then t(M) = 0.

(A) t(M) >= 1. Choose a p-prime p_1 | M, with p_1 = 3 if 3 | M. Put K = Q(sqrt -p_1),
D' = -M/p_1, c = |D'|. Then D' = prod_{l | c} l* in F, omega(D') = n - 1, 3 does not divide c,
and -p_1 D' = M. For every d = prod_{l in S} l*, S a proper subset of the primes of c: d and
-p_1 d lie in F with omega(d) <= n - 2 and omega(-p_1 d) = omega(d) + 1 <= n - 1, so by the
induction hypothesis and (W), 2 ord_2 P_d(f_d) - 1 = (omega(d) - 1) + omega(d), i.e. (H) holds.
Lemma 3 gives ord_2 P_{D'}(f_{D'}) = n - 1, so by (W) for D',
ord_2 (L^alg(A^(D'),1) L^alg(A^(M),1)) = 2(n - 1) - 1, both factors non-zero. By induction
(level n - 1) ord_2 L^alg(A^(D'),1) = n - 2, hence ord_2 L^alg(A^(M),1) = n - 1.

(B) t(M) = 0, M = q_1...q_n. Take p = 3 (F1); 3 does not divide M.
(B1) Lemma 3 with p_1 = 3, c = M, D' = M (all primes q-primes, != 3): for d | M positive, d != M,
(W) with the induction hypothesis for A^(d) (level < n) and for A^(-3d) (t = 1, level
omega(d) + 1 <= n, settled at level <= n by (A)) gives (H). So ord_2 P_M(f_M) = n and by (W)
x + y = 2n - 1 with x = ord_2 L^alg(A^(M),1), y = ord_2 L^alg(A^(-3M),1), both finite.
(B2) Lemma 4 with p = 3, r = n: (i) holds by induction for A^(d) (level < n) and by (A) for
A^(-3M/d) (t = 1, level omega(M/d) + 1 <= n); (ii) is (A) at level 1 (M = -3; equivalently
Lemma 3 with c = 1); (iii) is (B1). So x = n - 1. QED

Remarks. (1) (A) with t(M) = 1 is [choili2021, Theorem 5.3 and Theorem 5.4, second assertion];
(A) with t(M) >= 2 is [choili2021, Theorem 5.6] for both parities of t (the omitted case t odd is
literally the same computation: only the sign of D' changes, and Lemma 3 does not use it);
(B) is [choili2021, Theorem 5.4, first assertion] for both parities of r. (2) The
bookkeeping of [choili2021, p. 162] ("it suffices to show ord_2 P(f) = r + t",
"2^{r+t} y_0", "its index [H_M' : H^0_M'] is even") appears to be off by one against the
number r + t - 1 of prime factors of the conductor |M|/p_1, and the index can be odd (example
after Lemma 3). Lemma 3 uses m = omega(c) = n - 1 and both parities of the index; the numerical
checks of Section 8 confirm ord_2 L^alg(A^(M),1) = n - 1. None of this is used from the paper. (3) Proposition 5.5 of the
paper is the case n = 1, t = 1 of (A) (Lemma 3 with c = 1).

## 6. 2-descent: Sha(A^(M))[2] = 0 and rank 0 for M in F

Let M in F, B = A^(M): y^2 = x^3 + a x^2 + b x with a = 13M, b = 128M^2 (I2), B' = A'^(M):
y^2 = x^3 - 2a x^2 + (a^2 - 4b) x = x^3 - 26M x^2 - 343M^2 x, phi: B -> B' the 2-isogeny with
kernel {O, (0,0)}, phi': B' -> B its dual. S = {inf, 2, 7} u {l | M}; Q(S,2) the subgroup of
Q^x/Q^{x2} of classes with even valuation outside S. By [silverman1986, Chapter X, Proposition
4.9]: delta_phi: B'(Q) -> Q(S,2), (x,y) -> x, (0,0) -> a^2 - 4b = -343M^2 = -7 mod squares, and
S^(phi)(B) = {d in Q(S,2) : C_d(Q_v) != empty for all v in S}, C_d: d w^2 = d^2 - 26dM z^2 -
343M^2 z^4; symmetrically S^(phi')(B') = {d : C'_d(Q_v) != empty for v in S},
C'_d: d w^2 = d^2 + 52dM z^2 + 2048M^2 z^4, and delta_phi'((0,0)) = 2048M^2 = 2 mod squares.
C_d(Q_v) means the points of the smooth projective model: the affine points (z, w) and the two
points at infinity, which are Q_v-rational iff (leading coefficient)/d is a square in Q_v.
C_d and C_{d s^2} (s in Q_v^x) are isomorphic over Q_v (z -> s z, w -> s w), so local solubility
depends only on the class of d in Q_v^x/Q_v^{x2}; the same for M.

**Proposition 6.** (a) S^(phi)(B) is contained in {1, -7}. (b) S^(phi')(B') is contained in
{1, 2}. (c) #S^(2)(B) = 2, B(Q)/2B(Q) = Z/2 generated by (0,0), rk B(Q) = 0, Sha(B)[2] = 0 and
B(Q)[2^inf] = {O, (0,0)}.

Proof. (a) *Primes l | M.* Suppose l | d (ord_l d = 1), d = l d', M = l M'. Dividing by l,
C_d reads d' w^2 = l F(z), F(z) = d'^2 - 26d'M' z^2 - 343M'^2 z^4 = d'^2 (1 - 26u - 343u^2) with
u = M' z^2/d'. The quadratic 1 - 26u - 343u^2 has discriminant 676 + 1372 = 2048 = 2^11, a
non-square mod l since (2/l) = -1, and 343 is an l-unit; so for z in Z_l, F(z) is an l-unit and
ord_l(l F(z)) = 1 is odd, while ord_l(d' w^2) is even: no point. For ord_l z = -k < 0 the term
343M'^2 z^4 dominates, ord_l F(z) = -4k, ord_l(l F(z)) odd again: no point. At infinity one needs
-343M^2/d to be an l-adic square, but its valuation is 1: no point. So no prime of M divides an
element of S^(phi)(B), and S^(phi)(B) is in <-1, 2, 7>.
*The prime 2.* In Q_2, -7 = 1 mod 8 is a square, so the classes of +-1, +-2, +-7, +-14 are
1 -> 1, -7 -> 1, -1 and 7 -> -1, 2 and -14 -> 2, -2 and 14 -> -2. It suffices to show that
C_d(Q_2) is empty for d = -1, 2, -2 (M a 2-adic unit, M = 1 mod 4). Put t = M z^2, so the
right-hand side is R = d^2 - 26dt - 343t^2, and ord_2 t = 2 ord_2 z.
- z = 0: d w^2 = d^2 forces d to be a square: no.
- ord_2 z >= 1 (t in 4Z_2): for d = -1, R = 1 + 26t - 343t^2 = 1 mod 8, so w^2 = -R = -1 mod 8:
  no. For d = +-2, R = 4 -+ 52t - 343t^2 = 4(1 + 4s), s in Z_2 (52t, 343t^2 in 16Z_2), so
  w^2 = +-2(1 + 4s) has odd valuation: no.
- ord_2 z = 0: t = M z^2 = 1 mod 4, write t = 1 + 4s. For d = -1,
  R = 27 + 104s - 343(1 + 8s + 16s^2) = -4(79 + 660s + 1372s^2), so w^2 = 4(79 + 660s + 1372s^2)
  and 79 + 660s + 1372s^2 = 7 + 4s(s + 1) = 7 mod 8: not a square. For d = +-2, R = 4 -+ 52t -
  343t^2 is odd, while d w^2 has odd valuation: no.
- ord_2 z < 0, ord_2 t = 2k <= -2: R = -343t^2 (1 + eps), eps = 26d/(343t) - d^2/(343t^2) with
  ord_2 eps >= min(1 + ord_2 d - 2k, 2 ord_2 d - 4k) >= 3, so 1 + eps and -343 = -7*7^2 are
  2-adic squares, R is a square, and d w^2 = R forces d to be a square: no.
- Infinity: -343M^2/d is a square iff d is (since -343 is): no.
(A machine cross-check of these six local cases and of the full 2-adic table is
bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.UNIF.CL14/loc2.py, output loc2.out; it is not used.)
Hence every d in S^(phi)(B) has 2-adic class 1, and among <-1, 2, 7> these are d = 1, -7.
(b) *Infinity.* For d < 0: d^2 + 52dM Z + 2048M^2 Z^2 as a quadratic in Z = z^2 has discriminant
d^2 M^2 (2704 - 8192) < 0 and positive leading coefficient, so the right-hand side is > 0 for all
real z, while d w^2 <= 0; at infinity 2048M^2/d < 0 is not a real square. So d > 0.
*Primes l | M.* If l | d, d = l d', M = l M': d' w^2 = l G(z), G(z) = d'^2 (1 + 52u + 2048u^2),
u = M' z^2/d'; the discriminant 2704 - 8192 = -5488 = -7 * (28)^2 is a non-square mod l because
(-7/l) = -1, and 2048 is an l-unit; so as in (a) ord_l(l G(z)) is odd for every z in Q_l, and at
infinity ord_l(2048M^2/d) = 1: no point. So d in {1, 2, 7, 14} (positive, supported on {2, 7}).
*The prime 7.* Let d = 7 d_0 with d_0 in {1, 2}. The terms of d^2 + 52dM z^2 + 2048M^2 z^4 have
7-adic valuations 2, 1 + 2v, 4v (v = ord_7 z; M, 52, 2048 are 7-units). For v >= 1 the minimum
2 is attained only by d^2; for v = 0 only by the last term (valuation 0); for v < 0 only by the
last term (4v < 1 + 2v). So the right-hand side has even valuation, d w^2 odd: no affine point;
at infinity 2048M^2/d has valuation -1: no point. So 7, 14 are not in S^(phi')(B') and
S^(phi')(B') is in {1, 2}.
(c) The exact sequence 0 -> B[phi] -> B[2] -> B'[phi'] -> 0 (phi maps B[2] onto B'[phi']) gives
maps S^(phi)(B) -> S^(2)(B) -> S^(phi')(B') whose composite is 0 and which is exact in the
middle: if xi in S^(2)(B) maps to 0 in H^1(Q, B'[phi']), then xi = i_* eta with eta in
H^1(Q, B[phi]); for each v, xi_v = delta_2(P_v) with P_v in B(Q_v), and phi_* delta_2(P_v) =
delta_phi'(P_v) (if 2S = P_v then phi'(phi S) = P_v), so P_v = phi'(Q_v), Q_v in B'(Q_v), and
xi_v = delta_2(phi' Q_v) = i_* delta_phi(Q_v) (take R with phi R = Q_v; then 2R = phi' Q_v);
thus eta_v - delta_phi(Q_v) is in ker(i_*) = delta_phi(B'(Q_v)[phi']), and eta_v is in the image
of delta_phi: eta lies in S^(phi)(B). Moreover i_* delta_phi(T) = delta_2(phi' T) = 0 for
T = (0,0) in B'(Q)[phi'], and delta_phi((0,0)) = -7 is the non-trivial element of {1, -7}. By
(a) the image of S^(phi)(B) in S^(2)(B) is trivial, so S^(2)(B) injects into S^(phi')(B') and
#S^(2)(B) <= 2 by (b).
Torsion: x^2 + 13Mx + 128M^2 has discriminant -343M^2 < 0, so B(Q)[2] = {O, (0,0)}. If
2P = (0,0) with P in B(Q), the tangent at P passes through -(0,0) = (0,0), so it is y = lambda x
and x^3 + a x^2 + b x - lambda^2 x^2 = x (x - x(P))^2, giving b = x(P)^2 a square; but
b = 128M^2 = 2 (8M)^2 is not a square. So (0,0) is not in 2B(Q), B(Q) has no point of order 4,
B(Q)[2^inf] = {O, (0,0)}, and delta_2((0,0)) != 0 in S^(2)(B). Hence
#S^(2)(B) = 2 = #B(Q)/2B(Q). As B(Q)/2B(Q) = (Z/2)^{rk B(Q) + 1}, rk B(Q) = 0, and the exact
sequence 0 -> B(Q)/2B(Q) -> S^(2)(B) -> Sha(B)[2] -> 0 gives Sha(B)[2] = 0. QED

(For comparison: [choili2021, Proposition 2.1] gives S^(phi)(B) = {1, -7} and Proposition 2.2
gives S^(phi')(B') = {1, 2} for these M; Proposition 6 proves the two inclusions needed, and part
(c) avoids the parity theorem used in Corollary 2.3.)

## 7. Proof of the leaf

Fix E in S_14 with r_an(E) <= 1 and N(E) >= 10000, and M with E isogenous to A^(M). By the
"satisfying both" clause M is as in the ledger wording, so M in F (Section 1), and M != 1 because
N(A) = 14 and isogenous curves have the same conductor (N(E) = N(A^(M)) >= 10000). Write
B = A^(M), n = omega(M).

**Step 1 (L-value, rank, Sha, torsion, Tamagawa numbers of B).**
* Theorem 5: L(B,1) != 0, so r_an(B) = 0, and ord_2 L^alg(B,1) = n - 1.
* Proposition 6 (c): rk B(Q) = 0, so B(Q) = T(B) is finite and Reg(B) = 1; Sha(B)[2] = 0, hence
  Sha(B)(2) = 0. By BSD.R01.RANK (r_an(B) = 0) Sha(B/Q) is finite; with Sha(B)[2] = 0 its order is
  odd: ord_2 #Sha(B/Q) = 0.
* T(B)[2^inf] = Z/2 (Proposition 6 (c)), so ord_2 #T(B)^2 = 2.
* I8: c_inf(B) = 1; ord_2 c_2(B) = 1 (M = 1 mod 4); c_7(B) odd (7 does not divide M);
  c_l(B) = 2 for each of the n primes l | M (admissible, so inert in Q(sqrt -7)); c_l(B) = 1 at
  the other primes (good reduction; the bad primes of B are 2, 7 and the l | M). So
  ord_2 prod_l c_l(B) = n + 1.
Hence ord_2 L^alg(B,1) = n - 1 = 0 + (n + 1) - 2 = ord_2( c_inf(B) prod_l c_l(B) #Sha(B) / #B(Q)^2 ),
i.e. the equality of the 2-primary parts of the two sides of [choili2021, (1.1)] for B.

**Step 2 (normalisation check (a): (1.1) for B is the ledger identity)** (unchanged from
attempt 1, accepted). (i) By I8 (and directly: the discriminant of B has the sign of that of A,
negative, so the real cubic has one real root) B(R) is connected, c_inf(B) = 1. (ii) Hence the
real period lattice of the Néron differential meets R in Z Omega_inf(B), and
int_{B(R)} |omega_B| = Omega_inf(B): Omega_B (ledger) = Omega_inf(B) (source), with no power of 2
to track (the Néron differential is the invariant differential of a global minimal model, up to
sign). (iii) The source's c_q are the ledger's c_l, and (#B(Q))^2 = #T(B)^2 since B(Q) is finite.
(iv) r_an(B) = 0, so Lambda(B) = L(B,1), Reg(B) = 1, and L^alg(B,1) = Lambda(B)/(Omega_B Reg(B)),
a non-zero rational number (BSD.R01.FORM.RAT). Therefore Step 1 reads
ord_2( L(B,1)/Omega_B ) = ord_2( #Sha(B/Q) prod_l c_l(B) / #T(B)^2 ),
which, with Sha(B/Q) finite, is P_2(B) and the leaf identity for B (r = 0).

**Step 3 (isogeny transfer, check (d))** (unchanged, accepted). Let phi: B -> E be an isogeny.
By BSD.R01.FORM.ISO with p = 2: part (a) gives r_an(E) = r_an(B) = 0 and rk E(Q) = 0, so r = 0,
Lambda(E) = L(E,1), Reg(E) = 1, E(Q) = T(E); Sha(B)(2) is finite (it is 0), so by part (d)
P_2(B) implies P_2(E). Sha(E/Q) is finite (BSD.R01.RANK, r_an(E) = 0; alternatively the dual
isogeny phi^: E -> B induces Sha(E) -> Sha(B) with finite kernel, part (b) of
BSD.R01.FORM.ISO), so ord_2 #Sha(E)(2) = ord_2 #Sha(E/Q) and P_2(E) is the identity
ord_2(L(E,1)/Omega_E) = ord_2(#Sha(E/Q) prod_l c_l(E)/#T(E)^2), the leaf identity with
r = r_an(E) = 0. (For E = B take phi the identity.)

**Step 4 (restrictions of the leaf).** Every E in S_14 has r_an(E) = 0, so r_an(E) <= 1 removes
nothing; N(E) >= 10000 is used only to exclude M = 1. This proves the statement. QED

## 8. Cross-checks (consistency only; not used in the proof)

* **Bookkeeping of Theorem 1.1 of the source.** With Theorem 5, Proposition 6 and I8 the two
  sides of (1.1) have 2-adic valuation n - 1 for every M in F, M != 1, as [choili2021,
  Theorem 1.1] states. Caveat (as in attempt 1): the source's claim "A^(M)(Q) = Z/2Z" (after
  Corollary 2.4) is false for M = -3 (A^(-3)(Q) = Z/6, N = 126); only the 2-primary part is used
  here (Proposition 6 (c) proves it), and N(A^(-3)) < 10000.
* **PARI/GP 2.19.1, first script** (attempt 1): bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.UNIF.CL14/cl14check.gp,
  output cl14check.out: the 16 M in F with |M| <= 200 and N >= 10000: E(R) connected, #T = 2,
  analytic order of Sha odd (1 or 9), ord_2(L/Omega) = n - 1.
* **PARI/GP 2.19.1, second script**: bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.UNIF.CL14/cl14check2.gp,
  output cl14check2.out: (1) ord_2 L^alg(A^(M),1) = omega(M) - 1 for all 42 tested M in F
  (all |M| <= 400 in F, and M = -3363 = -3*19*59, -4731 = -3*19*83, 285 = 3*5*19,
  -16815 = -3*5*19*59, i.e. t = 2, 3 including t odd); (2) the consequence of (W) that
  6 L^alg(A^(d)) L^alg(A^(-p_1 d)) is a rational square (times 1/9 allowed when p_1 = 3) of
  2-adic valuation 2 omega(d), for 32 pairs (p_1, d), p_1 in {3, 19, 59}, d a product of at most
  two l* with t(d) in {0, 1, 2}: no failure.
* **2-adic local tables**: bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.UNIF.CL14/loc2.py, output
  loc2.out: C_d is 2-adically soluble exactly for the classes d = 1, -7 (for M = 1, 5, 13, 101,
  -3, -39, -195), in agreement with Proposition 6 (a).

## Dependencies

BSD.R01.FORM.ISO (Step 3); BSD.R01.FORM.RAT (Step 2 (iv)); BSD.R01.RANK (finiteness of Sha for
r_an = 0, Steps 1 and 3).

## References

* [choili2021] J. Choi, Y. Li, Quadratic twists of X_0(14), J. Number Theory 224 (2021) 142-164,
  DOI 10.1016/j.jnt.2021.01.011: p. 143 (formula (1.1), L^alg(A,1) = 1/6); Section 2, p. 145
  (models and 2-isogeny); Lemma 3.1 (p. 148); Proposition 4.1 (pp. 151-152); Proposition 4.3
  (p. 154, proof pp. 154-155); Definition 5.1, Theorem 5.2 and the test vectors f_d (pp. 155-156);
  Section 5.2 setting (p. 159); the explicit Waldspurger formulas of Section 5.3 (pp. 162-163);
  proof of Proposition 5.5 (odd class number, p. 161); Proposition 6.1 (pp. 163-164). Not used:
  Theorem 1.1, Theorems 5.3, 5.4, 5.6, Proposition 5.5 (statement), Propositions 2.1, 2.2,
  Corollaries 2.3, 2.4.
* [silverman1986] J. H. Silverman, The Arithmetic of Elliptic Curves: Chapter X, Proposition 4.9
  (2-isogeny descent: connecting map, homogeneous spaces C_d, description of S^(phi)).
