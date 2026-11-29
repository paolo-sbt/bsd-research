# BSD.R2.SEL.CMCMP.PAR — Parity of the order of vanishing of the ordinary p-adic L-function of a CM curve

Method: functional equation of the Mazur-Tate-Teitelbaum p-adic L-function (Atkin-Lehner
involution on modular symbols, [mazurtateteitelbaum1986, Chapter I, Section 17, Corollary 2]),
compared with the classical root number. This is the proof of BSD.R2.SEL.SSCMP.PAR
(bsd-research/proof/steps/BSD.R2.SEL.SSCMP.PAR.md, PROVEN) with the root of X^2 + p replaced by
the unit root alpha; every step that changes is redone below, and the whole argument is written
out so that the draft is self-contained.

## Statement

**Theorem.** Let E/Q be an elliptic curve with CM by the maximal order O_K of an imaginary
quadratic field K, and p >= 5 a prime of good ordinary reduction for E. Let alpha be the unit
root of X^2 - a_p(E) X + p in Z_p and L_p(E,T) the Mazur-Swinnerton-Dyer p-adic L-function of
the newform of E, i.e. the Mazur-Tate-Teitelbaum p-adic L-function attached to alpha on the
trivial tame branch, normalised as in [steinwuthrich2013, Section 3] (Section 1.4 below). If
L_p(E,T) != 0, then

  ord_{T=0} L_p(E,T) == r_an(E) (mod 2),   r_an(E) = ord_{s=1} L(E,s).

More precisely, with N the conductor of E, f the newform of BSD.MOD and c_N in {+1,-1} its
eigenvalue under the Atkin-Lehner (Fricke) involution w_N (Section 1.2):

  (-1)^{ord_{T=0} L_p(E,T)} = -c_N = w(E) = (-1)^{r_an(E)},

where w(E) is the root number of L(E,s) (the sign of its functional equation, Lemma 4).

The proof uses only: p odd, p not dividing N, ord_p(alpha) = 0 < 1, and modularity (BSD.MOD).
It does not use the CM hypothesis, the maximality of the order, p >= 5 beyond p odd, or any
property of a_p other than p not dividing a_p. No bound on the order is claimed.

## Hypotheses and dependencies

- BSD.MOD (PROVEN; bcdt2001): there is a weight-2 newform f on Gamma_0(N), N the conductor of
  E, with L(E,s) = L(f,s); L(E,s) is entire. Used in Sections 1.1 and 3.4.
- The non-vanishing L_p(E,T) != 0 is a hypothesis of the statement; no other ledger step is
  used.
- No computation is used.

## 1. Notation and normalisations

### 1.1 The newform and the unit root

f(z) = sum_{n>=1} a_n e^{2 pi i n z} is the newform of weight 2 on Gamma_0(N) with trivial
character attached to E by BSD.MOD; its coefficients are rational integers (a_n = a_n(E)).
Since E has good reduction at p, p does not divide N. Good ordinary reduction means p does not
divide a_p. The Hecke polynomial of [mazurtateteitelbaum1986, (10.1)] (k = 2, trivial
character) is P(X) = X^2 - a_p X + p. Modulo p it is X (X - a_p) with a_p != 0 mod p, two
distinct simple roots, so by Hensel's lemma P has exactly one root alpha in Z_p^* (the unit
root, alpha == a_p mod p) and the other root is beta = p/alpha with ord_p(beta) = 1. The
roots of P are algebraic numbers (P has integer coefficients), and we regard alpha in C_p via
the embedding Qbar -> C_p fixed in [mazurtateteitelbaum1986, Section 11]; the root of P that
is a p-adic unit is the same element of C_p for any such embedding, since the set of roots of
P in C_p does not depend on the embedding. Thus

  ord_p(alpha) = 0,   |alpha| = |alpha|^{-1} = 1.                              (1.1.1)

(Changing from the supersingular case: there ord_p(alpha) = 1/2. Nothing else in Section 1
depends on a_p.)

### 1.2 The Atkin-Lehner eigenvalue

We use the notation of [mazurtateteitelbaum1986, Introduction (Notation)]: for
A in GL_2(R)^+, rho(A)(z) = det(A)^{1/2}/(cz+d) and (f|A)(z) = rho(A)^k f(Az), here k = 2.
With M = 1 (Section 1.3), the factorisation N = Q Q' of [mazurtateteitelbaum1986, Section 17]
is Q = N (the largest divisor of N prime to pM, as p does not divide N), Q' = 1. By
[mazurtateteitelbaum1986, (5.1)] (trivial character), w_N(f) = f|W_N with
W_N = [[Nx, y], [Nz, Nt]], where x, y, z, t in Z and Nxt - yz = 1. Since
W_N = [[0, -1], [N, 0]] gamma with gamma = [[z, t], [-Nx, -y]] in Gamma_0(N) (det gamma =
Nxt - yz = 1), and f|[[0,-1],[N,0]] is again on Gamma_0(N), w_N(f) = f|[[0,-1],[N,0]], i.e.

  (w_N f)(z) = N^{-1} z^{-2} f(-1/(Nz)).                                      (1.2.1)

By [mazurtateteitelbaum1986, Section 18, first paragraph] (hypothesis (18.1): trivial
character, f a newform of even weight), f is an eigenform for w_N:

  f* := w_N(f) = c_N f,   c_N in {+1, -1}.                                     (1.2.2)

(The same is [atkinlehner1970, Theorem 3].) Since epsilon_Q is trivial,
alpha* := epsilon_Q^{-1}(p) alpha = alpha ([mazurtateteitelbaum1986, Section 17]). Since
f* = c_N f has the same eigenvalue a_p, alpha is also a root of the Hecke polynomial of f*.

### 1.3 The Mazur-Tate-Teitelbaum integral

All of the following is [mazurtateteitelbaum1986, Chapter I] with k = 2, trivial character
epsilon, M = 1 and the modular integral Phi = phi of (1.2) there,
phi(f,P,r) = 2 pi i int_{i infty}^{r} f(z) P(z) dz:

- Modular symbol ([mazurtateteitelbaum1986, Section 3, (i)]): for a, m in Z, m > 0,
  lambda(f; a, m) := lambda(f, 1; a, m) = phi(f, 1, -a/m). Its values lie in the finitely
  generated Z-module L_f subset C ([mazurtateteitelbaum1986, Section 3, Proposition]), and it
  is C-linear in f.
- Distribution ([mazurtateteitelbaum1986, (10.2)], k = 2, epsilon(p) = 1): for v >= 1 and
  a in Z prime to p,
    mu_{f,alpha}(1; a, p^v) = alpha^{-v} lambda(f; a, p^v) - alpha^{-v-1} lambda(f; a, p^{v-1}).
- V_f := C_p (x)_{Qbar} L_f Qbar, a finite-dimensional C_p-vector space, and Omega_f the
  O_p-submodule of V_f generated by L_f ([mazurtateteitelbaum1986, Section 11]); Omega_f is
  finitely generated over O_p, hence bounded for any norm on V_f.
- D(a, v) = a + p^v Z_p subset Z_p^* (M = 1).
- **[MTT11] Theorem (Vishik, Amice-Velu)** [mazurtateteitelbaum1986, Section 11, Theorem]:
  fix an integer h with 1 <= h <= k - 1 and a root alpha of X^2 - a_p X + epsilon(p) p^{k-1}
  in C_p with ord_p(alpha) < h. Then there is a unique V_f-valued integral
  (U, F) -> int_U F (U compact open in Z_{p,M}^*, F locally analytic on U) such that, for
  v >= 1 and a in Z:
    I.  it is C_p-linear in F and finitely additive in U;
    II. int_{D(a,v)} x_p^j = mu_{f,alpha}(z^j; a, p^v M) for 0 <= j < h;
    III. int_{D(a,v)} (x - a)_p^n in (p^n/alpha)^v alpha^{-1} Omega_f for every n >= 0;
    IV. if F(x) = sum_{n>=0} c_n (x - a)_p^n converges on D(a,v), then
        int_{D(a,v)} F = sum_{n>=0} c_n int_{D(a,v)} (x - a)_p^n.
  Here k = 2 forces h = 1, and ord_p(alpha) = 0 < 1 by (1.1.1), so the theorem applies to the
  unit root alpha. We write int_U F d mu_{f,alpha} for this integral.
- p-adic characters ([mazurtateteitelbaum1986, Section 13]): for x in Z_p^*,
  x = omega(x) <x> with omega(x) a root of unity and <x> in 1 + pZ_p; for s in Z_p,
  chi_s(x) = <x>^s := exp(s log <x>). The p'-conductor of chi_s is 1.
- **p-adic L-function** ([mazurtateteitelbaum1986, Section 13]):
  L_p(f, alpha, chi) := int_{Z_{p,M}^*} chi d mu_{f,alpha}, M the p'-conductor of chi, and
  L_p(f, alpha, chi, s) := L_p(f, alpha, chi chi_s). For the trivial character chi = 1 we write

    L_p^{MTT}(f, alpha, s) := L_p(f, alpha, 1, s) = int_{Z_p^*} <x>^s d mu_{f,alpha}  in V_f,
                                                                       s in Z_p.

  The point s = 0 is the central point (k = 2, j = (k-2)/2 = 0).

### 1.4 The scalar normalisation (the statement's L_p(E,T))

The statement normalises L_p(E,T) "as in [steinwuthrich2013, Section 3]". That section gives,
for good reduction and any root alpha of X^2 - a_p X + p with ord_p(alpha) < 1 (in the good
ordinary case this is exactly the unit root alpha of Section 1.1, the other root having
ord_p = 1), the following definitions (author version, text read by the prover of
BSD.R2.SEL.SSCMP.PAR; see Section 5):

- lambda^+(r) := -pi i ( int_r^{i infty} f(tau) d tau + int_{-r}^{i infty} f(tau) d tau ) for
  r in Q, and, by a theorem of Manin quoted there ([manin1972]), lambda^+(r) in Q Omega_E; the
  modular symbol is [r]^+ := lambda^+(r)/Omega_E in Q (Omega_E the Neron period as normalised
  there).
- the measure, "as in [MTT86, Section I.10]": for v >= 1 and a in Z prime to p,
    mu_alpha(a + p^v Z_p) = alpha^{-v} [a/p^v]^+ - alpha^{-v-1} [a/p^{v-1}]^+   (values in Q(alpha)).
- the analytic p-adic L-function L_alpha(E, s) = int_{Z_p^*} <x>^{s-1} d mu_alpha, the integral
  being given by Riemann sums (proof of Lemma 3.2 there), and the power series L_alpha(E,T)
  with L_alpha(E, kappa(gamma)^{s-1} - 1) = L_alpha(E, s), given by (3.1) there,
  L_alpha(E,T) = int_{Z_p^*} (1+T)^{log_p<x>/log_p kappa(gamma)} d mu_alpha, where
  kappa(gamma) is a topological generator of 1 + pZ_p.

*Applicability to CM curves.* [steinwuthrich2013, Section 3] opens with the standing assumption
that E has no CM (this assumption serves the algorithmic and Iwasawa-theoretic results of that
paper). The four definitions above are formulas in f, Omega_E, alpha and kappa(gamma) only; they
make sense verbatim for the CM curve E (f exists by BSD.MOD; Omega_E is defined for every E/Q;
the rationality [r]^+ in Q is Manin's theorem, which concerns weight-2 newforms on Gamma_0(N)
with rational coefficients and has no CM restriction, and in any case is part of the definition
of the object the statement names). The statement explicitly asks for this normalisation for the
CM curve E, so the object is G below. No result of [steinwuthrich2013] that depends on the
no-CM assumption is used.

*Mazur-Swinnerton-Dyer.* The statement identifies "the Mazur-Swinnerton-Dyer p-adic
L-function of the newform of E" with this unit-root MTT function by its own parenthetical; the
proof works with the parenthetical definition. (Any other normalisation that differs from G by
a nonzero constant factor or by a change of topological generator has the same order at T = 0,
by the invariance remark below.)

Throughout, gamma_0 := kappa(gamma) in 1 + pZ_p denotes this fixed topological generator, and
we use the MTT variable s (SW's s - 1). Thus the statement's L_p(E,T) is the power series
G(T) := L_alpha(E,T), a power series converging on the open unit disc |T| < 1 (this is part of
the definition of the object named in the statement; the source displays it as a power series
over Q_p(alpha) = Q_p given by (3.1)); it satisfies

  G(gamma_0^s - 1) = Lambda_alpha(s) := lim_{v -> infty} sum_{a in R_v} <a>^s mu_alpha(a + p^v Z_p),
                                                                  for all s in Z_p,     (1.4.1)

where R_v is any set of representatives in Z of (Z/p^v Z)^*; Lemma 2 below proves that the
limit exists, is independent of the choice of R_v, and is a fixed linear coordinate of
L_p^{MTT}(f, alpha, s). Only (1.4.1) and the convergence of G on |T| <= 1/p are used.

*The Euler factor (1 - 1/alpha)^2.* In the ordinary (as in every good) case,
[steinwuthrich2013, Sections 3.1-3.2] attach the p-adic multiplier eps_p = (1 - 1/alpha)^2 to
the interpolation formula L_alpha(E, s=1) = eps_p L(E,1)/Omega_E (SW variable). This factor
enters only through the interpolation property of G at the trivial character. The proof below
never uses the interpolation property: the functional equation [C1] is a statement about the
measure mu_{f,alpha}, proved in [mazurtateteitelbaum1986, Section 17] from the action of W_Q on
modular symbols, and the parity argument only uses the functional equation near T = 0. So the
Euler factor does not enter the functional equation or the parity. (For completeness:
alpha != 1, since alpha = 1 would give a_p = 1 + p, contradicting |a_p| <= 2 sqrt(p) < 1 + p;
so eps_p != 0 and there is no exceptional zero. This is not used.)

*Invariance remark* (not used in the proof): replacing Omega_E by another nonzero period, or G
by any nonzero constant multiple, or gamma_0 by another topological generator gamma_0^u
(u in Z_p^*), which replaces T by (1+T)^{u'} - 1 with u' = 1/u in Z_p^* (a series with linear
coefficient u' != 0), does not change ord_{T=0} G.

## 2. Cited results (exact locators; all hypotheses checked)

**[C1] Functional equation** [mazurtateteitelbaum1986, Chapter I, Section 17, Corollary 2].
Setting of Section 17: an integer M >= 1 prime to p is fixed; Q is the largest positive divisor
of N prime to pM, N = Q Q', epsilon = epsilon_Q epsilon_{Q'}; hypothesis: Q' divides p^v M for
large v; f* = w_Q(f), alpha* = epsilon_Q^{-1}(p) alpha; alpha an allowable p-root for f
(ord_p(alpha) < k - 1, [mazurtateteitelbaum1986, Section 11, Remark]). Statement: if chi and
epsilon_{Q'}^{-1} chi are primitive on Z_{p,M}^*, then

  L_p(f, alpha, chi, s)
    = - epsilon_Q(-M) epsilon_{Q'}(Q) Q^{(k-2)/2} chi^{-1}(-Q) <Q>^{-s}
        L_p(f*, alpha*, epsilon_{Q'} x_p^{k-2} chi^{-1}, -s).

Hypothesis check in our case: M = 1 (prime to p); Q = N, Q' = 1, so "Q' divides p^v M" holds;
epsilon trivial, so epsilon_Q, epsilon_{Q'} trivial; k = 2 and ord_p(alpha) = 0 < 1 by (1.1.1),
so the unit root alpha is allowable; chi = 1 is primitive on Z_{p,1}^* = Z_p^* (its p'-conductor
is 1, and 1 has no proper divisor; [mazurtateteitelbaum1986, Section 13, definition of
primitive]); likewise epsilon_{Q'}^{-1} chi = 1. The corollary is stated for any allowable alpha
and so covers the ordinary unit root (the classical bounded-measure case, ord_p(alpha) = 0) as
well as the supersingular roots.

**[C2] Atkin-Lehner eigenvalue** [mazurtateteitelbaum1986, Section 18, first paragraph]: under
(18.1) (trivial character, f a newform of even weight k) f* = c_Q f with c_Q = +-1. Also
[atkinlehner1970, Theorem 3]. Hypotheses: trivial character, weight 2, f a newform (BSD.MOD).

**[C3] Classical functional equation** [mazurtateteitelbaum1986, Section 18, Remark on p. 26]:
for psi = 1 (m = 1, q = N, q' = 1, epsilon trivial, phi = 1, tau = 1, g = w_N(f) = c_N f) it
reads

  xi(f, s) = - c_N N^{1-s} xi(f, 2 - s),   xi(f, s) = Gamma(s) (2 pi)^{-s} L(f, s).   (2.1)

Section 3.4 (proof of Lemma 4) gives a self-contained derivation of (2.1) from (1.2.1) and
(1.2.2), so the proof does not depend on this citation.

**[C4] Scalar normalisation** [steinwuthrich2013, Section 3] as quoted in Section 1.4.

## 3. Proof

### 3.1 Lemma 1 (Riemann sums for the MTT integral)

**Lemma 1.** Fix a norm || || on V_f with ||Omega_f|| <= B (Section 1.3), ultrametric (the sup
norm of coordinates in a C_p-basis). For s in Z_p, v >= 1 and any set R_v subset Z of
representatives of (Z/p^v Z)^*,

  || L_p^{MTT}(f, alpha, s) - sum_{a in R_v} <a>^s mu_{f,alpha}(1; a, p^v) || <= p^{-v} B.

In particular S_v(s) := sum_{a in R_v} <a>^s mu_{f,alpha}(1; a, p^v) tends to
L_p^{MTT}(f, alpha, s) as v -> infinity, whatever the R_v.

*Proof.* By I, int_{Z_p^*} = sum_{a in R_v} int_{D(a,v)}. Fix a in R_v and x in D(a,v). Then
x/a in 1 + p^v Z_p subset 1 + pZ_p, so omega(x) = omega(a) and <x> = <a> (x/a). Hence
<x>^s = exp(s log <a>) exp(s log(x/a)) = <a>^s (1 + u)^s with u = (x - a)/a in p^v Z_p, and
(1+u)^s = exp(s log(1+u)) = sum_{n>=0} binom(s,n) u^n for u in pZ_p, s in Z_p (both sides are
continuous in s and agree for s in N, which is dense in Z_p). Therefore on D(a,v)

  <x>^s = sum_{n>=0} c_n (x - a)^n,   c_n = <a>^s binom(s,n) a^{-n},   |c_n| <= 1,

because binom(s,n) in Z_p and a in Z_p^*. Since |c_n| <= 1, p^{nv} c_n -> 0, so the series
converges on D(a,v). By IV and II (h = 1, j = 0, M = 1),

  int_{D(a,v)} <x>^s = <a>^s mu_{f,alpha}(1; a, p^v) + sum_{n>=1} c_n int_{D(a,v)} (x - a)^n.

By III, for n >= 1, int_{D(a,v)} (x - a)^n in (p^n/alpha)^v alpha^{-1} Omega_f
subset (p/alpha)^v alpha^{-1} Omega_f (as p^{(n-1)v} in O_p), whose elements have norm
<= |p/alpha|^v |alpha|^{-1} B = p^{-v} B by (1.1.1). Since |c_n| <= 1 and the norm is
ultrametric, every partial sum of sum_{n>=1} has norm <= p^{-v} B, hence so does the
(convergent, by IV) sum. Summing over the finitely many a in R_v (ultrametric) gives the bound.
QED.

(This is the only place where the value of ord_p(alpha) enters quantitatively; in the
supersingular case the bound was p^{(1-v)/2} B. Any bound tending to 0 suffices.)

### 3.2 Lemma 2 (the scalar function is a coordinate of the MTT function)

**Lemma 2.** Suppose [r]^+ != 0 for some r in Q. Then Omega_E in L_f Q, the vector
e := 1 (x) Omega_E in V_f is nonzero, and for every C_p-linear map l: V_f -> C_p with
l(e) = 1 and every s in Z_p:

  (a) for every set R_v of representatives,
      S_v^{sc}(s) := sum_{a in R_v} <a>^s mu_alpha(a + p^v Z_p) converges, as v -> infinity,
      to l(L_p^{MTT}(f, alpha, s)); in particular Lambda_alpha(s) of (1.4.1) exists, is
      independent of the R_v, and Lambda_alpha(s) = l(L_p^{MTT}(f, alpha, s));
  (b) L_p^{MTT}(f, alpha, s) = Lambda_alpha(s) e.

If [r]^+ = 0 for all r in Q, then mu_alpha = 0, every Riemann sum vanishes, and G = 0.

*Proof.* Relation between the two modular symbols: with r = a/m,
phi(f,1,r) = 2 pi i int_{i infty}^r f = -2 pi i int_r^{i infty} f, so
lambda^+(a/m) = (1/2)(phi(f,1,a/m) + phi(f,1,-a/m)) = (1/2)(lambda(f; -a, m) + lambda(f; a, m)),
using lambda(f; a, m) = phi(f, 1, -a/m) (Section 1.3). Hence lambda^+(r) in (1/2) L_f, and if
[r]^+ != 0 then Omega_E = lambda^+(r)/[r]^+ in L_f Q subset L_f Qbar, a nonzero vector of the
Qbar-vector space L_f Qbar; so e = 1 (x) Omega_E != 0 in V_f = C_p (x)_{Qbar} L_f Qbar (a
nonzero vector of a vector space over the field Qbar extends to a basis). In V_f, for every
r in Q, 1 (x) lambda^+(r) = [r]^+ e ([r]^+ in Q).

(a), (b): by [mazurtateteitelbaum1986, Section 3, Proposition], lambda(f; a, m) depends only
on a mod m, so mu_{f,alpha}(1; a, p^v) depends only on a mod p^v; the same holds for
mu_alpha(a + p^v Z_p) (the same formula with [.]^+). For a in Z prime to p, the formulas of
Sections 1.3 and 1.4 and the relation between the two modular symbols give, in V_f,

  (1/2)( mu_{f,alpha}(1; a, p^v) + mu_{f,alpha}(1; -a, p^v) )
    = alpha^{-v} (1 (x) lambda^+(a/p^v)) - alpha^{-v-1} (1 (x) lambda^+(a/p^{v-1}))
    = ( alpha^{-v} [a/p^v]^+ - alpha^{-v-1} [a/p^{v-1}]^+ ) e = mu_alpha(a + p^v Z_p) e.   (3.2.1)

(The same alpha in C_p is used on both sides: alpha is the unit root in both the MTT and the SW
construction, Section 1.1.) Let R_v be any set of representatives in Z of (Z/p^v Z)^*; then
-R_v is one as well. Since p is odd, -1 = omega(-1), so <-a> = <a> and <a>^s = <-a>^s, and by
(3.2.1)

  S_v^{sc}(s; R_v) e = sum_{a in R_v} <a>^s mu_alpha(a + p^v Z_p) e
    = (1/2) sum_{a in R_v} <a>^s mu_{f,alpha}(1; a, p^v)
      + (1/2) sum_{b in -R_v} <b>^s mu_{f,alpha}(1; b, p^v)
    = (1/2) ( S_v(s; R_v) + S_v(s; -R_v) ),

where S_v(s; R) := sum_{a in R} <a>^s mu_{f,alpha}(1; a, p^v). By Lemma 1 both S_v(s; R_v) and
S_v(s; -R_v) tend to L_p^{MTT}(f, alpha, s) as v -> infinity. Hence
S_v^{sc}(s; R_v) e -> L_p^{MTT}(f, alpha, s), and applying the continuous linear map l (V_f is
finite-dimensional), S_v^{sc}(s; R_v) = l(S_v^{sc}(s; R_v) e) -> l(L_p^{MTT}(f, alpha, s)),
whatever the choice of the R_v. This is (a), and (b) follows:
Lambda_alpha(s) e = lim S_v^{sc}(s; R_v) e = L_p^{MTT}(f, alpha, s). The last sentence of the
lemma is clear from the definitions (all values of mu_alpha are 0, so every Riemann sum, hence
the integral defining G, vanishes). QED.

### 3.3 Lemma 3 (the p-adic functional equation for G)

**Lemma 3.** For every s in Z_p,

  L_p^{MTT}(f, alpha, s) = - c_N <N>^{-s} L_p^{MTT}(f, alpha, -s),            (3.3.1)

and, if G != 0,

  G(gamma_0^s - 1) = - c_N <N>^{-s} G(gamma_0^{-s} - 1).                      (3.3.2)

*Proof.* [C1] with M = 1, Q = N, Q' = 1, k = 2, epsilon trivial, chi = 1 (hypotheses checked
in Section 2): epsilon_Q(-M) = epsilon_{Q'}(Q) = 1, Q^{(k-2)/2} = 1, chi^{-1}(-Q) = 1,
epsilon_{Q'} x_p^{k-2} chi^{-1} = 1, alpha* = alpha, so

  L_p^{MTT}(f, alpha, s) = - <N>^{-s} L_p(f*, alpha, 1, -s).

Now f* = c_N f by (1.2.2). Since lambda is C-linear in f, mu_{f*,alpha} = c_N mu_{f,alpha} on
all D(a,v) (formula (10.2)), L_{f*} = c_N L_f = L_f (c_N = +-1), so V_{f*} = V_f and
Omega_{f*} = Omega_f. The integral (U,F) -> c_N int_U F d mu_{f,alpha} satisfies axioms I-IV of
[MTT11] for (f*, alpha) (II by the previous sentence; III since c_N Omega_f = Omega_f; alpha is
a root of the Hecke polynomial of f* with ord_p(alpha) = 0 < 1 = h, Section 1.2), so by the
uniqueness in [MTT11] it is the integral attached to (f*, alpha). Hence
L_p(f*, alpha, 1, -s) = c_N L_p^{MTT}(f, alpha, -s), which gives (3.3.1).

If G != 0, then by Lemma 2 (last sentence) some [r]^+ != 0, so Lemma 2 applies; fix l as there.
Apply l to (3.3.1) and use (1.4.1) and Lemma 2(a) at s and at -s:
G(gamma_0^s - 1) = Lambda_alpha(s) = -c_N <N>^{-s} Lambda_alpha(-s)
= -c_N <N>^{-s} G(gamma_0^{-s} - 1). QED.

### 3.4 Lemma 4 (sign of the complex functional equation)

**Lemma 4.** (-1)^{r_an(E)} = -c_N. In particular the root number of L(E,s) is w(E) = -c_N.

*Proof.* Put Lambda(s) := N^{s/2} (2 pi)^{-s} Gamma(s) L(f, s) = N^{s/2} xi(f, s).

Hecke's argument, using only (1.2.1), (1.2.2) and that f is a cusp form: for Re s large (the
Dirichlet series L(f,s) converges absolutely for Re s > 2 since a_n = O(n) for a weight-2 cusp
form), termwise integration gives (2 pi)^{-s} Gamma(s) L(f,s) = int_0^infty f(iy) y^{s-1} dy.
Evaluating (1.2.1)-(1.2.2) at z = iu (u > 0): N^{-1} (iu)^{-2} f(i/(Nu)) = c_N f(iu), i.e.
f(i/(Nu)) = -c_N N u^2 f(iu). Put y_0 = N^{-1/2} and substitute y = 1/(Nu) on (0, y_0):
int_0^{y_0} f(iy) y^{s-1} dy = int_{y_0}^infty (-c_N N u^2 f(iu)) (Nu)^{1-s} N^{-1} u^{-2} du
= -c_N N^{1-s} int_{y_0}^infty f(iu) u^{1-s} du. Hence
Lambda(s) = int_{y_0}^infty f(iy) ( N^{s/2} y^{s-1} - c_N N^{1-s/2} y^{1-s} ) dy,
which is entire (f(iy) decays exponentially as y -> infty, a_0 = 0); replacing s by 2 - s and
using c_N^2 = 1 gives Lambda(2 - s) = -c_N Lambda(s). This agrees with (2.1) ([C3]).

Now N^{s/2} (2 pi)^{-s} Gamma(s) is holomorphic and non-zero near s = 1, so
ord_{s=1} Lambda = ord_{s=1} L(f,s) = ord_{s=1} L(E,s) = r_an(E) (BSD.MOD: L(E,s) = L(f,s),
entire; L(f,s) is not identically zero since a_1 = 1, so r_an(E) is finite). Write
Lambda(1 + t) = A t^r + O(t^{r+1}) with r = r_an(E), A != 0. From Lambda(1+t) = -c_N Lambda(1-t):
A t^r + O(t^{r+1}) = -c_N A (-t)^r + O(t^{r+1}), so A = -c_N (-1)^r A and (-1)^r = -c_N.
QED.

### 3.5 Proof of the Theorem

Assume L_p(E,T) = G(T) != 0, and write G(T) = sum_{n>=0} g_n T^n, convergent for |T| < 1, with
m := ord_{T=0} G = min{n : g_n != 0} finite. Put H(T) := sum_{n>=m} g_n T^{n-m}; it converges on
|T| < 1 (same radius of convergence), G(T) = T^m H(T) there, and H is continuous at T = 0 with
H(0) = g_m != 0.

For s in Z_p put t(s) := gamma_0^s - 1 and t'(s) := gamma_0^{-s} - 1. Since gamma_0 in 1 + pZ_p,
t(s), t'(s) in pZ_p, so |t|, |t'| <= 1/p < 1, and

  t'(s) = (1 + t(s))^{-1} - 1 = - t(s)/(1 + t(s)).

For s != 0, t(s) != 0: log_p(gamma_0^s) = s log_p(gamma_0), and log_p(gamma_0) != 0 because
gamma_0 is a topological generator of 1 + pZ_p, hence not a root of unity (1 + pZ_p is
torsion-free for p odd), and log_p is injective on 1 + pZ_p for p odd. Then t'(s) != 0 too.

By Lemma 3, (3.3.2), for every s in Z_p \ {0}:

  t^m H(t) = -c_N <N>^{-s} (-t)^m (1 + t)^{-m} H(t'),   t = t(s), t' = t'(s),

and dividing by t^m != 0:

  H(t(s)) = -c_N (-1)^m <N>^{-s} (1 + t(s))^{-m} H(t'(s)).                      (3.5.1)

Let s = p^j with j -> infinity. Then |t(s)| = |exp(p^j log_p gamma_0) - 1| -> 0, hence
t'(s) = -t(s)/(1+t(s)) -> 0, (1 + t(s))^{-m} -> 1, and <N>^{-s} = exp(-p^j log_p <N>) -> 1
(continuity of exp_p at 0). By continuity of H at 0, (3.5.1) gives in the limit

  g_m = -c_N (-1)^m g_m,

and since g_m != 0, (-1)^m = -c_N. By Lemma 4, -c_N = (-1)^{r_an(E)} = w(E). Hence
(-1)^m = (-1)^{r_an(E)}, i.e. ord_{T=0} L_p(E,T) == r_an(E) (mod 2). QED.

## 4. Remarks

1. **What changed from BSD.R2.SEL.SSCMP.PAR.** Only Section 1.1 (alpha is now the unit root,
   ord_p(alpha) = 0, alpha in Z_p) and the numerical bound in Lemma 1 (p^{-v} B instead of
   p^{(1-v)/2} B). The supersingular proof used a_p = 0 only to get alpha^2 = -p and
   ord_p(alpha) = 1/2; here a_p is arbitrary with p not dividing a_p. No step uses the absence
   of CM: the newform f of a CM curve is a weight-2 newform on Gamma_0(N) with trivial character
   and rational coefficients, which is all that [C1]-[C3] and Lemmas 1-4 require. The CM
   hypothesis, the maximality of O_K and the splitting of p in K are not used.
2. **Euler factor.** See Section 1.4: (1 - 1/alpha)^2 belongs to the interpolation formula at
   s = 0, which is not used; it affects neither (3.3.1) nor the parity. Consistency check (not
   used): if L(E,1) != 0, then r_an = 0, so by Lemma 4 c_N = -1 and the theorem predicts m even;
   indeed the interpolation formula gives G(0) = eps_p L(E,1)/Omega_E != 0 (eps_p != 0 as
   alpha != 1), i.e. m = 0.
3. **Sign conventions.** The p-adic sign is -c_N (MTT Corollary 2 with the factor
   -epsilon_Q(-M) ... = -1 and f* = c_N f), and the complex sign is also -c_N (Lemma 4); for p
   not dividing N they coincide. The involution t -> (1+t)^{-1} - 1 = -t + O(t^2) multiplies
   the leading coefficient by (-1)^m. The unit factor <N>^{-s} tends to 1 as s -> 0; only this
   limit is used.
4. **No power series identity is needed.** The argument uses the functional equation only on
   the points T = gamma_0^s - 1, s in Z_p, accumulating at T = 0, and continuity of convergent
   power series.
5. **Same function as in the parent.** The parent BSD.R2.SEL.CMCMP refers to the cyclotomic
   p-adic L-function "as in BSD.R2.RUBINUB (the Mazur-Swinnerton-Dyer p-adic L-function of the
   newform of E)". This leaf fixes that function as the unit-root MTT function with the
   Stein-Wuthrich normalisation. If an integrator uses a function that differs from G by a
   nonzero constant or a change of topological generator, the order at T = 0, hence the
   theorem, is unchanged (Section 1.4, invariance remark). Any identification beyond that (for
   instance with a Katz-type or Rubin-type normalisation used in BSD.R2.RUBINUB) is not proved
   here and is the integrator's responsibility.

## 5. Verification status of the citations

- [mazurtateteitelbaum1986]: the locators (Notation; Sections 3, 5 (5.1), 10 (10.1), (10.2),
  11 Theorem with axioms I-IV and Remark, 13, 17 Corollary 2, 18 first paragraph and Remark on
  p. 26) are those of the accepted draft BSD.R2.SEL.SSCMP.PAR, whose prover read the journal
  scan (bib note in bsd-research/bib/refs.bib); I did not re-read the scan in this dispatch.
  The hypotheses of [C1] and [MTT11] used here (allowable alpha: ord_p(alpha) < k - 1 = 1, and
  ord_p(alpha) < h = 1) are the same inequalities, now satisfied with ord_p(alpha) = 0.
- [steinwuthrich2013]: Section 3 of the author version as recorded in the bib note (definitions
  of lambda^+(r), [r]^+ with rationality quoted from Manin, the measure mu_alpha for any root
  with ord_p(alpha) < 1, L_alpha(E,s), (3.1), Lemma 3.2; Sections 3.1-3.2 for eps_p and the
  interpolation, mentioned only in Section 1.4 and Remark 2). The bib note also records the
  standing no-CM assumption of Section 3, addressed in Section 1.4.
- [manin1972]: only as quoted in [steinwuthrich2013, Section 3] for the rationality of [r]^+;
  no theorem number of manin1972 is used.
- [atkinlehner1970, Theorem 3]: second source for c_N = +-1.
- bcdt2001: through BSD.MOD.

## Bibliography keys used

mazurtateteitelbaum1986, steinwuthrich2013, manin1972 (as quoted in steinwuthrich2013),
atkinlehner1970, bcdt2001 (through BSD.MOD).
