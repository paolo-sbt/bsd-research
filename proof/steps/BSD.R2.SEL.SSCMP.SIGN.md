# BSD.R2.SEL.SSCMP.SIGN — Minimum of the signed orders equals the order of the Mazur-Tate-Teitelbaum p-adic L-function

Method: direct algebraic manipulation of Pollack's decomposition, Galois conjugation
alpha -> -alpha, and Rohrlich's non-vanishing of twisted L-values L(E,chi,1).

## Statement

**Theorem.** Let E/Q be an elliptic curve without CM and p >= 5 a prime of good supersingular
reduction for E such that the image of rho_{E,p} contains SL_2(Z_p). Then a_p(E) = 0. Let
alpha be either root of X^2 + p, L_p(E,alpha,T) the Mazur-Tate-Teitelbaum (Amice-Velu,
Visik) p-adic L-function attached to alpha on the trivial tame branch, and L_p^+(E,T),
L_p^-(E,T) in Lambda (x) Q_p Pollack's signed p-adic L-functions, characterised by

  L_p(E,alpha',T) = L_p^+(E,T) log_p^+(1+T) + alpha' L_p^-(E,T) log_p^-(1+T)
  for both roots alpha' in {alpha, -alpha},                                             (D)

with log_p^+(1+T) = (1/p) prod_{n>=1} Phi_{2n}(1+T)/p and
log_p^-(1+T) = (1/p) prod_{n>=1} Phi_{2n-1}(1+T)/p, Phi_m the p^m-th cyclotomic polynomial.
Then:

1. L_p(E,alpha,T) != 0;
2. L_p^+(E,T) != 0 and L_p^-(E,T) != 0;
3. ord_{T=0} L_p(E,alpha,T) = ord_{T=0} L_p(E,-alpha,T); in fact the coefficients of
   L_p(E,-alpha,T) are the images of those of L_p(E,alpha,T) under the non-trivial
   automorphism sigma of Q_p(alpha)/Q_p;
4. min( ord_{T=0} L_p^+(E,T), ord_{T=0} L_p^-(E,T) ) = ord_{T=0} L_p(E,alpha,T).

Moreover the identity in 4 (with the convention ord(0) = +infinity) and the identity in 3
hold without using 2, i.e. they are pure algebra once (D) holds with L_p^{+-} having
coefficients in Q_p; claims 1 and 2 are the only place where Rohrlich's theorem enters.

## Hypotheses and dependencies

- BSD.MOD (PROVEN; bcdt2001): E is modular. Used only so that the p-adic L-functions
  L_p(E,alpha',T) and the twisted L-values L(E,psi,1) of Section 2 exist and Rohrlich's
  theorem [R] applies (it is stated for modular elliptic curves).
- No other ledger step is used. No computation is used.
- Of the hypotheses, only "p odd, good reduction at p, a_p(E) = 0" is used (through Lemma 1);
  the no-CM and image hypotheses are not used.

## 1. Conventions and normalisations

- p >= 5. ord_p and |.|_p are normalised by |p|_p = 1/p and extended uniquely to a fixed
  algebraic closure of Q_p.
- Gamma = Gal(Q_infty/Q) for the cyclotomic Z_p-extension Q_infty; gamma is a fixed
  topological generator and Lambda = Z_p[[Gamma]] = Z_p[[T]] with gamma <-> 1 + T. All
  statements below are proved for an arbitrary but fixed gamma (Kobayashi's theory is set up
  for an arbitrary fixed topological generator, [kobayashi2002preprint, Chapter 2,
  Section 1]); in Kobayashi's notation gamma is a generator of G^1_infty, which restricts
  isomorphically to Gamma, and his variable X is our T. We write X for T in what follows.
  Lambda (x) Q_p = Z_p[[X]][1/p] is a subring of Q_p[[X]].
- For a field F of characteristic 0 and 0 != G = sum_k g_k X^k in F[[X]],
  ord_{X=0} G = min{k : g_k != 0}; ord_{X=0} 0 = +infinity. F[[X]] is an integral domain and
  ord_{X=0}(G H) = ord_{X=0} G + ord_{X=0} H (if G = X^a G_1, H = X^b H_1 with
  G_1(0) H_1(0) != 0, then GH = X^{a+b} G_1 H_1 and (G_1 H_1)(0) = G_1(0) H_1(0) != 0).
  ord_{X=0} of a power series converging on the open unit disc, viewed as a function, is the
  same as its ord as a formal power series.
- **The p-adic L-function** ([kobayashi2002preprint, Theorem 2.3.1], Amice-Velu, Visik).
  Hypotheses there: E/Q with good reduction at p, alpha a root of X^2 - a_p X + p with
  ord_p(alpha) < 1 (any root in the supersingular case), L = Q_p(alpha), fixed real and
  imaginary Neron periods Omega_E^{+-}. Conclusion: there is a unique L_p(E,alpha,X) in
  H_{1,L}, a subring of L[Delta][[X]] (Delta = Gal(Q(zeta_p)/Q)), with the interpolation
  properties (2.3.1), (2.3.2) there. Its trivial-character component (the "trivial tame
  branch") is denoted L_p(E,alpha,X); it lies in L[[X]]. This is the Mazur-Tate-Teitelbaum
  p-adic L-function of the ledger statement. Any other normalisation of the periods
  (replacing Omega_E^{+-} by c Omega_E^{+-}, c in Q^x) multiplies L_p(E,alpha',X) for both
  roots alpha' by the same c^{-1} in Q^x (by the uniqueness in Theorem 2.3.1); it then
  multiplies L_p^{+-} by c^{-1} (uniqueness in Lemma 4 (a) below), and none of the claims
  1-4 is affected.
- **Pollack's decomposition.** [kobayashi2002preprint, Theorem 3.1.1] (Pollack), stated for
  p odd and a_p = 0 (standing assumption of Chapter 3 there), with alpha, alpha-bar = -alpha
  the two roots of x^2 + p: the power series L_p^+(E,eta,X), L_p^-(E,eta,X) in Q_p[[X]]
  satisfying L_p(E,alpha,eta,X) = L_p^+(E,eta,X) Phi^+(X) + L_p^-(E,eta,X) Phi^-(X) alpha
  are elements of Z_p[[X]]; and (proof there)
  L_p(E,alpha,eta,X) + L_p(E,alpha-bar,eta,X) = 2 L_p^+(E,eta,X) Phi^+(X),
  L_p(E,alpha,eta,X) - L_p(E,alpha-bar,eta,X) = 2 L_p^-(E,eta,X) Phi^-(X) alpha.
  There Phi^+(X) = (1/p) prod_{m>=1} Phi_{2m}(X+1)/p, Phi^-(X) = (1/p) prod_{m>=1}
  Phi_{2m-1}(X+1)/p, with Phi_n(X) = sum_{i=0}^{p-1} X^{p^{n-1} i} the p^n-th cyclotomic
  polynomial ([kobayashi2002preprint, Chapter 3, Section 1]); so Phi^{+-}(X) is the
  log_p^{+-}(1+X) of the ledger, symbol by symbol. Kobayashi's proof refers to Pollack's
  preprint (Theorems 7.1 and 7.8 of the preprint). In the published paper the decomposition
  is [pollack2003, Theorem 5.1], as cited (with that number) in
  [kuriharapollack2007, Introduction and Section 1.3, equations (3), (4)], where it is stated
  for both roots: L_{p,alpha}(T) = f(T) log^+(T) + alpha g(T) log^-(T) and
  L_{p,beta}(T) = f(T) log^+(T) + beta g(T) log^-(T), beta = -alpha, with the same Iwasawa
  functions f, g in Z_p[[T]].
  Thus the pair (L_p^+, L_p^-) of the ledger exists and has coefficients in Z_p, a fortiori
  in Q_p; by Lemma 4 (a) it is unique, so the ledger's L_p^{+-} are Kobayashi's L_p^{+-}(E,X)
  (eta trivial) and Pollack's f, g. **The only properties of L_p^{+-} used in claims 3 and 4
  are: (D) holds for both roots and L_p^{+-} lie in Q_p[[X]].** Both are part of the
  ledger's characterisation (L_p^{+-} in Lambda (x) Q_p), and both are guaranteed by the
  results just quoted.

## 2. Cited results

**[K0] (a_p = 0)** [kobayashi2002preprint, Chapter 1, Section 1]: for E/Q with good
reduction at p, "If p >= 5, this assumption [a_p := 1 + p - #E~(F_p) = 0] is equivalent to
that E has supersingular reduction at p."

**[K1] = [kobayashi2002preprint, Theorem 3.1.1]**, as quoted in Section 1.

**[K2] (interpolation of L_p^{+-})** [kobayashi2002preprint, Chapter 3, Section 1,
(3.1.1), (3.1.2)] (p odd, a_p = 0, Neron periods fixed as in Theorem 2.3.1). Let
chi: G_n -> mu_{p^infty} be a character of conductor p^n != 1, where G_n = Gal(Q(zeta_{p^n})/Q)
= (Z/p^n Z)^x; put psi = eta chi, zeta = chi(gamma), psi-bar = psi^{-1}, delta = eta(-1), and
tau(psi-bar) the Gauss sum sum_{a in G_n} psi-bar(a) zeta_{p^n}^a. Then

  L_p^+(E,eta,zeta - 1) = eps_n (p^n / tau(psi-bar)) prod_{1<=k<=n-1, k even} Phi_k(zeta)^{-1}
                          L(E,psi-bar,1)/Omega_E^delta                   for even n,   (3.1.1)
  L_p^-(E,eta,zeta - 1) = eps_n (p^n / tau(psi-bar)) prod_{1<=k<=n-1, k odd} Phi_k(zeta)^{-1}
                          L(E,psi-bar,1)/Omega_E^delta                   for odd n,    (3.1.2)

with eps_n in {+1, -1} an explicit sign ((-1)^{n/2}, resp. (-1)^{(n+1)/2}). Only the shape
"non-zero factor times L(E,psi-bar,1)/Omega_E^delta" is used below; for this the sign, and
whether the Gauss sum is of psi or of psi-bar, are irrelevant (both are non-zero, Lemma 3).
We use only eta = 1 (so psi = chi, delta = 1, Omega_E^1 = Omega_E^+ the real Neron period).

**[R] (Rohrlich)** [rohrlich1984]: for a modular elliptic curve E/Q,
L(E,psi,1) != 0 for all but finitely many Dirichlet characters psi of p-power conductor.
This is the form quoted in [kobayashi2002preprint, Chapter 2, Section 3] ("the value
L(E,psi,1) is not zero for almost all psi", psi running over the characters of the G_n) and
used in [kobayashi2002preprint, proof of Theorem 5.2.6] ("L_p^{+-}(E,eta,X) != 0 by
Rohrlich's theorem", citing rohrlich1984). E is modular by BSD.MOD.

## 3. Proof

**Lemma 1 (a_p = 0; the field Q_p(alpha)).** (a) a_p(E) = 0. (b) X^2 + p is irreducible over
Q_p, so alpha is not in Q_p, L = Q_p(alpha) is a quadratic extension, {1, alpha} is a
Q_p-basis of L, and Gal(L/Q_p) = {1, sigma} with sigma(alpha) = -alpha. (c) sigma is an
isometry: |sigma(x)|_p = |x|_p for x in L.

Proof. (a) By [K0] (p >= 5, good supersingular reduction). (Equivalently: supersingular
means p | a_p, and the Hasse bound |a_p| <= 2 sqrt(p) < p for p >= 5 forces a_p = 0.)
(b) X^2 + p is Eisenstein at p, hence irreducible over Q_p. Its roots are alpha and -alpha
(the sum of the roots is 0), so the non-trivial Q_p-automorphism of L sends alpha to -alpha.
(c) x -> |sigma(x)|_p is an absolute value on L extending |.|_p on Q_p; by uniqueness of the
extension to the finite extension L it equals |.|_p. QED.

For G = sum_k g_k X^k in L[[X]] put G^sigma = sum_k sigma(g_k) X^k. Since sigma is a field
automorphism and every coefficient of a sum or product of two power series is a finite sum
of sums or products of coefficients, (G + H)^sigma = G^sigma + H^sigma and
(G H)^sigma = G^sigma H^sigma. G^sigma = G iff G is in Q_p[[X]] (Q_p is the fixed field of
sigma). Since sigma(g) = 0 iff g = 0, G and G^sigma have the same support, so
ord_{X=0} G^sigma = ord_{X=0} G and G^sigma = 0 iff G = 0.

**Lemma 2 (log_p^{+-}).** For every set S of positive integers, the product
prod_{m in S} Phi_m(1+X)/p converges coefficientwise in Q_p[[X]] (each coefficient of the
partial products converges p-adically); its constant term is 1. Hence
Phi^+(X) = log_p^+(1+X) and Phi^-(X) = log_p^-(1+X) (S = even, resp. odd, positive
integers) are elements of Q_p[[X]] with constant term 1/p; in particular they are non-zero
and ord_{X=0} log_p^{+-}(1+X) = 0.

Proof. For m >= 1, Phi_m(Y) = sum_{i=0}^{p-1} Y^{i p^{m-1}}, so Phi_m(1) = p. Put
u_m(X) = Phi_m(1+X)/p in Q_p[X] and w_m = u_m - 1. Then w_m(0) = Phi_m(1)/p - 1 = 0, and for
j >= 1 the coefficient of X^j in w_m is c_{m,j} = p^{-1} sum_{i=1}^{p-1} binom(i p^{m-1}, j)
(binom(N, j) = 0 for j > N). For 1 <= j <= N, j binom(N,j) = N binom(N-1, j-1) gives
ord_p binom(N,j) >= ord_p N - ord_p j; with N = i p^{m-1}, 1 <= i <= p-1, this is
>= m - 1 - ord_p j. Hence ord_p c_{m,j} >= m - 2 - ord_p j.
Fix k >= 1 and let R_k = Q_p[X]/(X^{k+1}) with the norm ||sum_{j<=k} a_j X^j|| = max_j |a_j|_p.
R_k is a finite-dimensional Q_p-vector space with a norm, hence complete, and
||G H|| <= ||G|| ||H|| (each coefficient of G H is a finite sum of products, and |.|_p is
ultrametric). In R_k, ||w_m|| <= p^{-(m - 2 - e_k)} with e_k = max_{j<=k} ord_p j, so
||w_m|| -> 0 as m -> infinity, and ||u_m|| = 1 once ||w_m|| < 1 (constant term 1, all other
coefficients of absolute value < 1), i.e. for m >= m_0 := e_k + 3. Let Q_M be the image in
R_k of prod_{m in S, m <= M} u_m. For M >= m_0: if M+1 is not in S then Q_{M+1} = Q_M;
otherwise ||Q_{M+1} - Q_M|| = ||Q_M w_{M+1}|| <= ||Q_{m_0 - 1}|| ||w_{M+1}|| (using
||u_m|| = 1 for m >= m_0), which tends to 0. By the ultrametric inequality (Q_M) is Cauchy,
hence converges in R_k. The projections R_{k+1} -> R_k are continuous ring homomorphisms,
so the limits are compatible and define a unique element of Q_p[[X]] whose coefficients of
degree <= k are the limits of those of the partial products, for every k. The constant term
of every partial product is prod u_m(0) = 1, so the limit has constant term 1, and
multiplying by 1/p gives constant term 1/p. (If the product is read as a limit of functions
on the open unit disc, uniformly on each closed disc |X| <= r < 1 with r in |C_p^x|, as in
[kobayashi2002preprint, Chapter 3, Section 1], the limit is the same power series: the
coefficient of X^j of a power series converging on |X| <= r is bounded by r^{-j} times its
sup norm there, so uniform convergence on |X| <= r implies coefficientwise convergence.)
QED.

**Lemma 3 (Gauss sums).** Let psi be a Dirichlet character of conductor exactly p^n, n >= 1,
with values in a field F of characteristic 0 containing a primitive p^n-th root of unity
z, and tau(psi) = sum_{a in (Z/p^nZ)^x} psi(a) z^a. Then tau(psi) tau(psi-bar) =
psi(-1) p^n; in particular tau(psi) != 0 and tau(psi-bar) != 0.

Proof. Extend psi by 0 to non-units of Z/p^nZ and put G_psi(b) = sum_{a in (Z/p^n)^x}
psi(a) z^{ab} for b in Z/p^nZ. If b is a unit, substituting a -> a b^{-1} gives
G_psi(b) = psi-bar(b) tau(psi). If b = 0, G_psi(0) = sum_a psi(a) = 0, since psi is
non-trivial (conductor p^n != 1). If b = p^j b' with 1 <= j <= n-1 and b' a unit: the
reduction map (Z/p^n)^x -> (Z/p^{n-j})^x is surjective with kernel
U = {c : c == 1 mod p^{n-j}}; if psi were trivial on U it would factor through
(Z/p^{n-j})^x, contradicting conductor p^n; pick c in U with psi(c) != 1. Since
c a b == a b mod p^n (c a == a mod p^{n-j} and p^j | b), substituting a -> c a gives
G_psi(b) = psi(c) G_psi(b), so G_psi(b) = 0 = psi-bar(b) tau(psi). Thus
G_psi(b) = psi-bar(b) tau(psi) for all b, and likewise G_{psi-bar}(b) = psi(b) tau(psi-bar).
Now compute S = sum_{b in Z/p^n} G_psi(b) G_{psi-bar}(-b) in two ways. Expanding,
S = sum_{a, a'} psi(a) psi-bar(a') sum_b z^{b(a - a')}; the inner sum is p^n if a = a' and 0
otherwise (z^{a-a'} is then a p^n-th root of unity != 1), so S = p^n phi(p^n). On the other
hand S = sum_{b unit} psi-bar(b) psi(-b) tau(psi) tau(psi-bar) = phi(p^n) psi(-1) tau(psi)
tau(psi-bar). Comparing (phi(p^n) != 0 in F) gives the claim. QED.

**Lemma 4 (conjugation and the minimum formula; claims 3 and 4).** Let L_p^{+-} be in
Q_p[[X]] and satisfy (D) for both roots. Put A = L_p^+ Phi^+ and B = L_p^- Phi^-; these are
in Q_p[[X]] (Lemma 2). Then:
(a) (uniqueness) L_p^{+-} are determined by L_p(E,alpha,X) alone;
(b) L_p(E,-alpha,X) = L_p(E,alpha,X)^sigma; hence
    ord_{X=0} L_p(E,-alpha,X) = ord_{X=0} L_p(E,alpha,X), and L_p(E,-alpha,X) = 0 iff
    L_p(E,alpha,X) = 0;
(c) ord_{X=0} L_p(E,alpha',X) = min(ord_{X=0} A, ord_{X=0} B) for alpha' in {alpha, -alpha};
(d) ord_{X=0} A = ord_{X=0} L_p^+ and ord_{X=0} B = ord_{X=0} L_p^-; hence
    ord_{X=0} L_p(E,alpha',X) = min(ord_{X=0} L_p^+, ord_{X=0} L_p^-) for both roots
    (in Z_{>=0} union {+infinity}).

Proof. Write A = sum a_k X^k, B = sum b_k X^k with a_k, b_k in Q_p. By (D),
L_p(E,alpha,X) = A + alpha B and L_p(E,-alpha,X) = A - alpha B, so the coefficient of X^k is
a_k + alpha b_k, resp. a_k - alpha b_k.
(a) Since {1, alpha} is a Q_p-basis of L (Lemma 1 (b)), the coefficients a_k, b_k are
determined by a_k + alpha b_k, so A and B are determined by L_p(E,alpha,X); since Q_p[[X]] is
a domain and Phi^{+-} != 0 (Lemma 2), L_p^+ and L_p^- are determined by A and B.
(b) sigma(a_k + alpha b_k) = a_k + sigma(alpha) b_k = a_k - alpha b_k (a_k, b_k in Q_p,
Lemma 1 (b)). So L_p(E,-alpha,X) = L_p(E,alpha,X)^sigma coefficientwise, and the rest follows
from the properties of G -> G^sigma stated after Lemma 1.
(c) By Lemma 1 (b), a_k +- alpha b_k = 0 iff a_k = b_k = 0. Hence the support of
L_p(E,alpha',X) is the union of the supports of A and B, and its minimum (ord, with
min of the empty set = +infinity) is min(ord A, ord B).
(d) ord_{X=0} is additive on the domain Q_p[[X]] (Section 1) and ord_{X=0} Phi^{+-} = 0
(Lemma 2), so ord A = ord L_p^+ + 0 if L_p^+ != 0, and A = 0, ord A = +infinity = ord L_p^+
if L_p^+ = 0; likewise for B. Combine with (c). QED.

*No cancellation of leading terms.* Suppose ord L_p^+ = ord L_p^- = m < infinity. Then a_m
= (1/p) (leading coefficient of L_p^+) and b_m = (1/p) (leading coefficient of L_p^-) are
non-zero elements of Q_p (constant terms of Phi^{+-} are 1/p, Lemma 2), and the coefficient
of X^m of L_p(E,alpha',X) is a_m +- alpha b_m, which is non-zero for both signs because alpha
is not in Q_p. So no cancellation can occur for either choice of alpha; this is exactly the
content of (c).

**Lemma 5 (non-vanishing of L_p^{+-}; claim 2).** L_p^+(E,X) != 0 and L_p^-(E,X) != 0.

Proof. Take eta = 1 in [K2]. Let n >= 2. G_n = (Z/p^nZ)^x is the direct product of the
subgroup Delta of order p - 1 and the cyclic p-Sylow subgroup P_n = (1+pZ)/(1+p^nZ) of order
p^{n-1}. Characters chi: G_n -> mu_{p^infty} are trivial on Delta (orders coprime) and are
the characters of P_n. Let chi be one of exact order p^{n-1} (there are phi(p^{n-1}) >= 1
of them). Then chi is non-trivial on the unique subgroup of order p of P_n, which is the
kernel of (Z/p^n)^x -> (Z/p^{n-1})^x; so chi does not factor through (Z/p^{n-1})^x, and
its conductor (a power of p dividing p^n) is exactly p^n. The image of gamma in G_n
generates the image of G^1_infty, which is P_n, so zeta = chi(gamma) is a primitive
p^{n-1}-th root of unity. Also psi-bar = chi^{-1} has conductor p^n.

Non-vanishing of the factor in [K2]: p^n != 0; tau(psi-bar) != 0 by Lemma 3 (and so is
tau(psi)); for 1 <= k <= n-1, Phi_k(zeta) = 0 iff zeta is a primitive p^k-th root of unity
(Phi_k is the minimal polynomial over Q of the primitive p^k-th roots of unity) iff
k = n - 1. In (3.1.1) (n even) the product runs over even k <= n-1, so k = n-1 (odd) does
not occur; in (3.1.2) (n odd) it runs over odd k <= n-1, so k = n-1 (even) does not occur.
Hence the factor in front of L(E,chi^{-1},1)/Omega_E^+ is non-zero in both cases.

Sign +. The characters chi^{-1} for chi as above with n even, n >= 2, are infinitely many
distinct Dirichlet characters of p-power conductor (their conductors p^n are distinct for
distinct n). By [R] all but finitely many of them have L(E,chi^{-1},1) != 0; pick one. By
(3.1.1), L_p^+(E, zeta - 1) != 0. Since L_p^+(E,X) is in Z_p[[X]] ([K1]) and
|zeta - 1|_p < 1, evaluation G -> G(zeta - 1) is a well-defined ring homomorphism
Z_p[[X]] -> Z_p[zeta] (the series converges since its terms tend to 0) sending 0 to 0.
Hence L_p^+(E,X) != 0.
Sign -. The same argument with n odd, n >= 3, and (3.1.2) gives L_p^-(E,X) != 0.
By Lemma 4 (a) and Section 1 these are the ledger's L_p^{+-}(E,T). (This agrees with
[kobayashi2002preprint, proof of Theorem 5.2.6]: "L_p^{+-}(E,eta,X) != 0 by Rohrlich's
theorem".) QED.

**Proof of the Theorem.**
- a_p(E) = 0: Lemma 1 (a).
- Claim 2: Lemma 5.
- Claim 4: by Lemma 4 (d), ord_{X=0} L_p(E,alpha,X) = min(ord L_p^+, ord L_p^-), for either
  root alpha.
- Claim 1: by claim 2, min(ord L_p^+, ord L_p^-) <= ord L_p^+ < infinity, so by claim 4
  ord L_p(E,alpha,X) < infinity, i.e. L_p(E,alpha,X) != 0. (Kobayashi states the same:
  "The p-adic L-function L_p(E,alpha,X) is not identically zero by Rohrlich's theorem",
  [kobayashi2002preprint, Chapter 2, Section 3].)
- Claim 3: Lemma 4 (b); the common value is the finite number
  min(ord L_p^+, ord L_p^-) of Lemma 4 (d).
With X = T (Section 1), these are the assertions of the ledger statement. QED.

## 4. Answers to the specific checks

1. L_p(E,alpha,T) != 0: proved (claim 1), via L_p^{+-} != 0 and Lemma 4; the interpolation
   of L_p^{+-} at zeta - 1 ([K2]) plus Rohrlich [R] gives L_p^{+-} != 0.
2. L_p^{+-} != 0: proved (Lemma 5). For L_p^+ one uses characters of conductor p^n with n
   even (log_p^- vanishes at zeta - 1 for zeta a primitive p^{n-1}-th root of unity, n - 1 odd,
   which is why L_p(E,alpha,zeta-1) isolates L_p^+ there); for L_p^- n odd >= 3.
3. Galois conjugation: yes, coefficientwise L_p(E,-alpha,T) = sigma(L_p(E,alpha,T)), because
   L_p^{+-} have coefficients in Q_p (even Z_p, [K1]; Q_p is part of the ledger's
   characterisation) and log_p^{+-}(1+T) have coefficients in Q_p (Lemma 2: products of
   polynomials with rational coefficients, limit taken in the closed subfield Q_p).
4. Minimum formula: true for both roots. The leading terms cannot cancel: if
   ord L_p^+ = ord L_p^- = m, the X^m-coefficient is a_m +- alpha b_m with a_m, b_m in
   Q_p^x, non-zero since alpha is not in Q_p. The value log_p^{+-}(1) = 1/p (constant term)
   is what makes ord A = ord L_p^+ and ord B = ord L_p^-.
No claim of the statement is false; no claim needed an open result.

## 5. Verification status of the citations (explicit)

- [kobayashi2002preprint] (UTMS 2002-4, the PDF at the url in refs.bib): read directly for
  this proof: Chapter 1, Section 1 ([K0]); Chapter 2, Section 3 (Theorem 2.3.1, the
  remark after it on Rohrlich's theorem); Chapter 3, Section 1 (definition of Phi^{+-} and
  Phi_n, Theorem 3.1.1 with the remark in its proof, (3.1.1)-(3.1.4)); proof of Theorem
  5.2.6 (non-vanishing by Rohrlich). In the extracted text the exponent of the sign and the
  bar on the Gauss sum in (3.1.1), (3.1.2) are not legible; as stated in [K2], neither is
  used. Note: in Chapter 2, Section 3 Kobayashi attributes the non-vanishing to his
  reference [23] (Rohrlich, L-functions and division towers, Math. Ann. 281 (1988)), and in
  the proof of Theorem 5.2.6 to his reference [22] (= rohrlich1984); his Theorem 3.1.1 cites
  Pollack's preprint (Theorems 7.1 and 7.8 of the preprint).
- [pollack2003]: the published text was not accessible in this session. The published
  theorem number of the decomposition, Theorem 5.1, is taken from
  [kuriharapollack2007, Introduction: "([20] Theorem 5.1)", [20] = Pollack's Duke paper],
  whose Section 1.3, equations (3), (4), state the decomposition for both roots with
  f, g in Z_p[[T]] and log^{+-}(T) = p^{-1} prod_{n>0} (1/p) Phi_{2n}(T), resp. Phi_{2n-1}(T)
  (Phi_n(T) there being the p^n-th cyclotomic polynomial evaluated at 1 + T, as the zeros of
  log^{+-} show). Only existence, the Q_p-rationality of the coefficients and (D) for both
  roots are used, each of which is in [kobayashi2002preprint, Theorem 3.1.1] read directly.
- [kuriharapollack2007]: author preprint at kurihara.math.keio.ac.jp/RationalPt.pdf read
  (Introduction, Sections 1.1-1.3); bibliographic data checked on the publisher page.
- [rohrlich1984]: not read; used in the form [R], as quoted by Kobayashi (above) and
  consistently in later literature (twisted values L(E,chi,1) non-zero for all but finitely
  many Dirichlet characters chi of p-power conductor). Its hypothesis (E modular) holds by
  BSD.MOD.
- Lemmas 1-4 are self-contained (Eisenstein criterion, uniqueness of the extension of
  |.|_p, elementary power-series and Gauss-sum computations).

## Bibliography keys used

kobayashi2002preprint, pollack2003, kuriharapollack2007, rohrlich1984, bcdt2001
(entry kuriharapollack2007 added to bsd-research/bib/refs.bib).
