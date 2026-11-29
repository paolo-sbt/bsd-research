# BSD.R2.RAT.SIGN — Sign of the leading Taylor coefficient via real zeros in (1,3/2]

Method: others: real-variable sign count (reality of L(E,s) on the real axis, positivity in the
region of absolute convergence, isolated zeros, factorisation of a real-analytic function and the
intermediate value theorem).

## Statement

**Theorem.** Let E/Q be an elliptic curve and r = r_an(E) = ord_{s=1} L(E,s). Let z(E) be the
number of zeros of L(E,s) in the real interval (1,3/2], counted with multiplicity. Then:
(i) r is a finite non-negative integer and L^(r)(E,1) is a non-zero real number;
(ii) z(E) is finite;
(iii) sign L^(r)(E,1) = (-1)^{z(E)}.

## Ledger dependencies

depends: BSD.MOD (PROVEN; bcdt2001). Nothing else from the ledger is used.

## Hypotheses and inputs

- **Definition of L(E,s)** [silverman1986, Appendix C, Section 16]. Fix a global minimal
  Weierstrass model of E, of conductor N. For a prime p put a_p = p + 1 - #E~(F_p), where E~ is
  the reduction mod p. Define the local polynomial
  P_p(T) = 1 - a_p T + p T^2 if p does not divide N, and P_p(T) = 1 - a_p T if p | N,
  where for p | N one has a_p = 1, -1, 0 according as the reduction is split multiplicative,
  non-split multiplicative, additive. Then L(E,s) = prod_p P_p(p^{-s})^{-1}. Only the following
  consequences of the definition are used: every a_p is an integer, and |a_p| <= 1 for p | N.
- **Hasse bound** [silverman1986, Theorem V.1.1]: for an elliptic curve over a finite field
  F_q, |#E(F_q) - q - 1| <= 2 sqrt(q). Hence |a_p| <= 2 sqrt(p) for p not dividing N.
- **BSD.MOD** (PROVEN): E is modular, L(E,s) = L(f,s) for a weight-2 newform f of level N, and
  (via Hecke theory, as recorded in the PROVEN statement of BSD.MOD) L(E,s) extends to an entire
  function of s. "Extends" means: there is an entire function, again written L(E,s), which
  coincides with the Euler product on the half-plane Re s > 3/2 where the latter converges
  (Lemma 1). By the identity theorem this entire function is unique.
- Standard complex analysis only: identity theorem, zeros of a non-zero holomorphic function on
  a connected open set are isolated and of finite order, Weierstrass M-test, intermediate value
  theorem.

No hypothesis on E (rank, conductor, reduction type) is needed.

## Proof

Write s = sigma + i t. Throughout, for |w| < 1, Log(1 - w) = - sum_{k>=1} w^k / k denotes the
principal branch; it satisfies exp(-Log(1 - w)) = (1 - w)^{-1}.

### Lemma 1 (Euler product). For each prime p and Re s > 3/2 define
l_p(s) = sum_{k>=1} c_{p,k} p^{-ks} / k, where, for p not dividing N, c_{p,k} = alpha_p^k + beta_p^k
with alpha_p, beta_p the roots of X^2 - a_p X + p, and, for p | N, c_{p,k} = a_p^k. Then:
(a) every c_{p,k} is a rational integer;
(b) |l_p(s)| <= 4 p^{1/2 - sigma} for Re s = sigma > 3/2;
(c) exp(l_p(s)) = P_p(p^{-s})^{-1};
(d) the series S(s) = sum_p l_p(s) converges absolutely and uniformly on every half-plane
Re s >= sigma_0 with sigma_0 > 3/2; hence the Euler product converges there to the holomorphic,
nowhere vanishing function exp(S(s)), and this is L(E,s) on Re s > 3/2.

*Proof.* (a) For p | N, c_{p,k} = a_p^k is an integer. For p not dividing N,
alpha_p + beta_p = a_p and alpha_p beta_p = p are integers, so the power sums
c_{p,k} = alpha_p^k + beta_p^k are integers (Newton's identity
c_{p,k} = a_p c_{p,k-1} - p c_{p,k-2}, with c_{p,0} = 2, c_{p,1} = a_p, and induction).

(b) For p not dividing N, the discriminant a_p^2 - 4p is <= 0 by the Hasse bound, so either the
roots are complex conjugate, or a_p^2 = 4p; the latter is impossible because 4p is not the
square of an integer (p is prime). Hence alpha_p, beta_p are complex conjugates with
|alpha_p|^2 = alpha_p beta_p = p, i.e. |alpha_p| = |beta_p| = p^{1/2}. So |c_{p,k}| <= 2 p^{k/2},
and for p | N, |c_{p,k}| <= 1 <= 2 p^{k/2}. With x = p^{1/2 - sigma}, sigma > 3/2, we have
x < p^{-1} <= 1/2, so |l_p(s)| <= sum_k 2 x^k / k <= 2x / (1 - x) <= 4x.

(c) For p not dividing N, l_p(s) = -Log(1 - alpha_p p^{-s}) - Log(1 - beta_p p^{-s}), the two
arguments having modulus p^{1/2 - sigma} < 1; exponentiating gives
((1 - alpha_p p^{-s})(1 - beta_p p^{-s}))^{-1} = (1 - a_p p^{-s} + p^{1-2s})^{-1} = P_p(p^{-s})^{-1}.
For p | N, l_p(s) = -Log(1 - a_p p^{-s}) with |a_p p^{-s}| <= p^{-sigma} < 1, and
exp(l_p(s)) = (1 - a_p p^{-s})^{-1} = P_p(p^{-s})^{-1}.

(d) By (b), |l_p(s)| <= 4 p^{1/2 - sigma_0} on Re s >= sigma_0, and sum_p p^{1/2 - sigma_0}
<= sum_{n>=1} n^{1/2 - sigma_0} < infinity since sigma_0 - 1/2 > 1. By the M-test S(s) converges
absolutely and uniformly there; each l_p is holomorphic (a uniformly convergent power series in
p^{-s}), so S is holomorphic on Re s > 3/2. By (c) and continuity of exp, the partial Euler
products prod_{p <= X} P_p(p^{-s})^{-1} = exp(sum_{p <= X} l_p(s)) converge to exp(S(s)), which
never vanishes. By definition this limit is L(E,s). QED

### Lemma 2 (positivity for sigma > 3/2). For real sigma > 3/2, L(E,sigma) is real and > 0.

*Proof.* For real sigma, l_p(sigma) = sum_k c_{p,k} p^{-k sigma} / k is a convergent series of
real numbers by Lemma 1(a), so S(sigma) is real and L(E,sigma) = exp(S(sigma)) > 0. QED

(Equivalently, each local factor P_p(p^{-sigma}) is positive: for p not dividing N,
P_p(x) = 1 - a_p x + p x^2 is a real quadratic with positive leading coefficient and negative
discriminant a_p^2 - 4p < 0 (Hasse bound plus 4p not a square), so P_p(x) > 0 for all real x;
for p | N, P_p(p^{-sigma}) >= 1 - p^{-sigma} > 0. This remark is not needed beyond Lemma 2.)

### Lemma 3 (reality on the real axis). For every real sigma, L(E,sigma) is real; hence every
derivative L^(k)(E,sigma) (k >= 0) is real.

*Proof.* Let L* (s) = conj(L(E, conj(s))). L* is entire (if L(E,s) = sum b_n (s - s_0)^n near s_0,
then L*(s) = sum conj(b_n) (s - conj(s_0))^n near conj(s_0)). By Lemma 2, L*(sigma) = L(E,sigma)
for all real sigma > 3/2, a set with accumulation points in C. By the identity theorem L* = L(E,.)
on C; for real sigma this says L(E,sigma) = conj(L(E,sigma)). The function sigma -> L(E,sigma)
is then a real-valued function on R whose derivatives (as a function of the real variable) are
the complex derivatives L^(k)(E,sigma); these are limits of real difference quotients, hence
real. QED

### Proof of (i).
L(E,s) is entire (BSD.MOD) and not identically zero (Lemma 2). Hence its zero at s = 1, if any,
has finite order: r = ord_{s=1} L(E,s) is a finite integer >= 0, and the Taylor expansion at 1 is
L(E,s) = sum_{k >= r} (L^(k)(E,1)/k!) (s-1)^k with L^(r)(E,1) != 0. By Lemma 3, L^(r)(E,1) is real.

### Proof of (ii).
The zeros of the non-zero entire function L(E,s) form a discrete closed subset of C, so the
compact interval [1, 3/2] contains only finitely many of them, each of finite multiplicity.
Hence the zeros of L(E,s) in (1, 3/2] are finitely many points rho_1 < ... < rho_k
(k >= 0), with multiplicities m_1, ..., m_k >= 1, and z(E) = m_1 + ... + m_k is a finite integer
>= 0. (The endpoint 3/2 is included in the count; whether L(E,3/2) = 0 or not plays no role
below. Zeros with sigma > 3/2 do not exist by Lemma 2; zeros with sigma < 1 are not involved.)

### Proof of (iii).
Put Q(s) = (s - 1)^r prod_{j=1}^k (s - rho_j)^{m_j}, a real polynomial, and h(s) = L(E,s)/Q(s).
Since L(E,s) vanishes to order exactly r at 1 and exactly m_j at rho_j (and 1 differs from every
rho_j, as rho_j > 1), every singularity of h is removable, so h extends to an entire function,
still written h, with L(E,s) = Q(s) h(s) on C, h(1) = L^(r)(E,1) / (r! prod_j (1 - rho_j)^{m_j}),
and h(rho_j) != 0 for each j.

*h has no zero on [1, 2].* Let sigma in [1, 2]. If sigma = 1 or sigma = rho_j, then h(sigma) != 0
by construction (at 1: h(1) is a non-zero multiple of L^(r)(E,1) != 0). If sigma lies in
(1, 3/2] and is not some rho_j, then L(E,sigma) != 0 by the definition of the rho_j and
Q(sigma) != 0, so h(sigma) = L(E,sigma)/Q(sigma) != 0. If sigma in (3/2, 2], then
L(E,sigma) > 0 by Lemma 2 and again h(sigma) != 0.

*h is real on [1, 2].* For sigma in [1,2] different from 1 and the rho_j, h(sigma) is the
quotient of two real numbers (Lemma 3 and Q real), hence real; at the finitely many remaining
points h is real by continuity.

*Sign of h.* The function sigma -> h(sigma) is continuous, real-valued and has no zero on
[1, 2]; by the intermediate value theorem it has constant sign there. At sigma = 2:
L(E,2) > 0 (Lemma 2), (2 - 1)^r = 1 and (2 - rho_j)^{m_j} > 0 because rho_j <= 3/2 < 2, so
Q(2) > 0 and h(2) = L(E,2)/Q(2) > 0. Hence h(1) > 0.

*Conclusion.* Dividing L(E,s) = Q(s) h(s) by (s - 1)^r and letting s -> 1 gives
L^(r)(E,1) / r! = prod_{j=1}^k (1 - rho_j)^{m_j} h(1).
Each factor 1 - rho_j is negative (rho_j > 1), so prod_j (1 - rho_j)^{m_j} has sign
(-1)^{m_1 + ... + m_k} = (-1)^{z(E)}, and h(1) > 0, r! > 0. Therefore
sign L^(r)(E,1) = (-1)^{z(E)}. QED

## Remarks (not part of the proof)

- Corollary used by the parent BSD.R2.RAT: L^(r)(E,1) > 0 if and only if z(E) is even; in
  particular L^(r)(E,1) > 0 whenever L(E,s) has no real zero in (1, 3/2] (for instance under the
  Riemann hypothesis for L(E,s), which puts all non-trivial zeros on Re s = 1). This
  hypothesis is NOT proved here and is not used in the theorem.

## Computation (sanity check only, not load-bearing)

No computation is used in the proof. A direct check (seconds, run directly, no request id):
script bsd-research-ops/ledger/aux/BSD.R2.RAT.SIGN/sanity-n-bsd-r2-rat-sign-a0f792.gp, output
bsd-research-ops/ledger/aux/BSD.R2.RAT.SIGN/sanity-n-bsd-r2-rat-sign-a0f792.out. For the curves
11a1, 37a1, 389a1, 5077a1 (r = 0, 1, 2, 3) PARI/GP [pari2026] gives L^(r)(E,1) > 0 and
L(E,3/2) > 0, L(E,2) > 0, consistent with z(E) = 0 for these curves; this numerical
observation is not claimed as a proof of z(E) = 0.

## Citations

- [silverman1986, Appendix C, Section 16]: definition of L(E,s) and of the local factors,
  including a_p in {0, 1, -1} for p | N.
- [silverman1986, Theorem V.1.1] (Hasse): |#E(F_q) - q - 1| <= 2 sqrt(q).
- BSD.MOD (PROVEN, cited leaf bcdt2001): modularity; L(E,s) extends to an entire function.
- [pari2026]: sanity check only.
