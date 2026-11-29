# BSD.R2.SEL.ORDCMP.PAR — Non-vanishing and parity of the order of the ordinary p-adic L-function

Method: functional equation of the Mazur-Tate-Teitelbaum p-adic L-function from the Atkin-Lehner
involution ([mazurtateteitelbaum1986, Chapter I, Section 17, Corollary 2]), following the proof
of BSD.R2.SEL.SSCMP.PAR with the unit root alpha (ord_p(alpha) = 0 < 1) in place of a root of
X^2 + p; non-vanishing from Rohrlich's theorem [rohrlich1984] together with an interpolation
formula at characters of p-power conductor, proved here from Birch's formula for modular symbols.

## Statement

**Theorem.** Let E/Q be an elliptic curve of conductor N and p an odd prime of good ordinary
reduction for E. Let alpha be the unit root of X^2 - a_p(E) X + p and L_p(E,T) the
Mazur-Tate-Teitelbaum p-adic L-function attached to alpha on the trivial tame branch, in the
normalisation of [steinwuthrich2013, Section 3] (Section 1.4 below). Then:

1. L_p(E,T) != 0;
2. (-1)^{ord_{T=0} L_p(E,T)} = w(E) = (-1)^{r_an(E)}, where w(E) is the root number and
   r_an(E) = ord_{s=1} L(E,s); in particular ord_{T=0} L_p(E,T) == r_an(E) (mod 2);
3. (exceptional factor) alpha != 1, and L_p(E,0) = (1 - 1/alpha)^2 L(E,1)/Omega_E with
   (1 - 1/alpha)^2 != 0; in particular ord_{T=0} L_p(E,T) = 0 if and only if r_an(E) = 0.

No bound on the order is claimed. Neither a CM hypothesis nor a hypothesis on the image of
rho_{E,p} is used; what is used is: p odd, p does not divide N, p does not divide a_p, and
modularity (BSD.MOD).

## Hypotheses and dependencies

- BSD.MOD (PROVEN; bcdt2001): there is a weight-2 newform f on Gamma_0(N) with L(E,s) = L(f,s)
  and a_n(f) = a_n(E) for all n >= 1; L(E,s) is entire.
- No other ledger step is used. The proof of claim 2 repeats, with the changes required by
  ord_p(alpha) = 0, the argument of BSD.R2.SEL.SSCMP.PAR (PROVEN); every step is written out
  below, and every place where that proof used a_p = 0 is marked "(re-checked)".
- No computation is used.

## 1. Notation and normalisations

### 1.1 The unit root

f(z) = sum_{n>=1} a_n e^{2 pi i n z}, a_n = a_n(E) in Z. p does not divide N (good reduction).
Ordinary means p does not divide a_p. The polynomial h(X) = X^2 - a_p X + p in Z_p[X] reduces
mod p to X (X - a_p), which has the two distinct roots 0 and a_p mod p in F_p. By Hensel's
lemma h has a root alpha in Z_p with alpha == a_p (mod p), so alpha in Z_p^*, and the other
root is beta = p/alpha with ord_p(beta) = 1. Thus alpha is the unit root, ord_p(alpha) = 0,
|alpha| = 1 (we write |.| for |.|_p, |p| = 1/p, extended to C_p).

**Lemma 0 (alpha != 1).** a_p != p + 1, hence h(1) = 1 - a_p + p != 0 and alpha != 1 (and
beta != 1).
*Proof.* a_p = p + 1 - #Ẽ(F_p), where Ẽ is the reduction of E mod p (definition of a_p for
good p, [silverman1986, Chapter V, Section 1 and Appendix C, Section 16]); #Ẽ(F_p) >= 1 since
Ẽ(F_p) contains the origin. So a_p <= p < p + 1. QED.

### 1.2 Hecke relation (coefficients)

By BSD.MOD, L(f,s) = L(E,s) = prod_{l not dividing N} (1 - a_l l^{-s} + l^{1-2s})^{-1}
prod_{l | N} (1 - a_l l^{-s})^{-1} ([silverman1986, Appendix C, Section 16]). Hence n -> a_n is
multiplicative and a_{p^{k+1}} = a_p a_{p^k} - p a_{p^{k-1}} (k >= 1). Writing n = p^k m with
p not dividing m, this gives, with the convention a_x = 0 for x not in Z,

  a_{pn} = a_p a_n - p a_{n/p}   for all n >= 1.                                   (1.2.1)

Also a_n = O(n) (|a_n| <= d(n) n^{1/2} from Hasse's bound |a_l| <= 2 l^{1/2},
[silverman1986, Chapter V, Theorem 1.1], |a_l| <= 1 for l | N, and the Euler product).

### 1.3 Modular integrals and the plus modular symbol

For r in Q put I(r) := int_r^{i infty} f(tau) d tau along the vertical half-line
{r + iy : y > 0}. (Absolute convergence: Lemma B1 below.) Following [steinwuthrich2013,
Section 3],

  lambda^+(r) := -pi i ( I(r) + I(-r) ),   [r]^+ := lambda^+(r)/Omega_E in Q,

with Omega_E the Neron period of [steinwuthrich2013, Section 2] (a non-zero real number) and the
rationality lambda^+(r) in Q Omega_E quoted there from Manin. In the notation of
[mazurtateteitelbaum1986, (1.2), Section 3 (i)], phi(f,1,r) = 2 pi i int_{i infty}^r f
= -2 pi i I(r) and lambda(f; a, m) = phi(f, 1, -a/m); hence

  lambda^+(r) = (1/2) ( phi(f,1,r) + phi(f,1,-r) ).                                 (1.3.1)

Since f(tau + 1) = f(tau), I(r + 1) = I(r), so [r]^+ depends only on r mod Z.

### 1.4 The measure and the statement's L_p(E,T)

[steinwuthrich2013, Section 3] (for good reduction and any root alpha of X^2 - a_p X + p with
ord_p(alpha) < 1, in particular the unit root): for v >= 1 and a in Z prime to p,

  mu_alpha(a + p^v Z_p) := alpha^{-v} [a/p^v]^+ - alpha^{-v-1} [a/p^{v-1}]^+   (in Q_p, as alpha in Z_p),

which depends only on a mod p^v (Section 1.3); L_alpha(E,s) = int_{Z_p^*} <x>^{s-1} d mu_alpha
(integral given by Riemann sums, proof of [steinwuthrich2013, Lemma 3.2]); and the series
L_alpha(E,T) of [steinwuthrich2013, (3.1)],
L_alpha(E,T) = int_{Z_p^*} (1+T)^{log_p<x>/log_p gamma_0} d mu_alpha, with
L_alpha(E, gamma_0^{s-1} - 1) = L_alpha(E,s), gamma_0 = kappa(gamma) a fixed topological
generator of 1 + pZ_p. Here x = omega(x) <x> for x in Z_p^*, omega(x) a (p-1)-th root of unity,
<x> in 1 + pZ_p, and <x>^s = exp_p(s log_p <x>) for s in Z_p.

As in BSD.R2.SEL.SSCMP.PAR, Section 1.4, we use the MTT variable s (SW's s - 1). The statement's
L_p(E,T) is G(T) := L_alpha(E,T); we use only the following two properties of it, which are
part of the definition of the object in [steinwuthrich2013, Section 3]:

  (G1) G(T) = sum_{n>=0} g_n T^n converges on the open unit disc |T| < 1 of C_p;
  (G2) G(gamma_0^s - 1) = Lambda_alpha(s) := lim_{v -> infty} sum_{a in R_v} <a>^s mu_alpha(a + p^v Z_p)
       for all s in Z_p, R_v any set of representatives in Z of (Z/p^v Z)^*.

Lemma B3 below proves that the limit in (G2) exists and is independent of the R_v, and
Lemma B4 identifies G with the Amice transform of mu_alpha. Changing Omega_E, multiplying G by
a non-zero constant, or changing gamma_0 does not change ord_{T=0} G or the non-vanishing of G
(BSD.R2.SEL.SSCMP.PAR, Section 1.4, invariance remark: gamma_0 -> gamma_0^u, u in Z_p^*,
replaces T by (1+T)^{1/u} - 1, whose linear coefficient 1/u is non-zero).

## 2. Cited results (exact locators; hypotheses checked)

**[C1] Functional equation** [mazurtateteitelbaum1986, Chapter I, Section 17, Corollary 2], as
quoted and checked in BSD.R2.SEL.SSCMP.PAR, Section 2: with M = 1, Q = N, Q' = 1 (p does not
divide N), k = 2, epsilon trivial, chi = 1 (primitive on Z_{p,1}^* = Z_p^*), and alpha an
allowable root (ord_p(alpha) < k - 1 = 1, [mazurtateteitelbaum1986, Section 11, Remark]):
  L_p(f, alpha, 1, s) = - <N>^{-s} L_p(f*, alpha*, 1, -s),  f* = w_N(f), alpha* = alpha.
Hypothesis check (re-checked): ord_p(alpha) = 0 < 1, so the unit root is allowable. Nothing in
the corollary or in its proof (from the Proposition of Section 17 and Corollary 1) assumes
a_p = 0 or supersingularity; it is stated for every allowable alpha.

**[C2] Atkin-Lehner eigenvalue** [mazurtateteitelbaum1986, Section 18, first paragraph] (under
(18.1): trivial character, newform of even weight) and [atkinlehner1970, Theorem 3]:
w_N(f) = c_N f with c_N in {+1, -1}, where (w_N f)(z) = N^{-1} z^{-2} f(-1/(Nz))
(BSD.R2.SEL.SSCMP.PAR, (1.2.1)-(1.2.2); the matrix identity
[[0,-1],[N,0]] [[z,t],[-Nx,-y]] = [[Nx,y],[Nz,Nt]] identifies MTT's W_N with the Fricke matrix
up to Gamma_0(N)).

**[MTT11] Theorem (Vishik, Amice-Velu)** [mazurtateteitelbaum1986, Section 11, Theorem], as
quoted in BSD.R2.SEL.SSCMP.PAR, Section 1.3: for k = 2, h = 1 and a root alpha of
X^2 - a_p X + p with ord_p(alpha) < 1, there is a unique V_f-valued integral with axioms
I (linearity, finite additivity), II (int_{D(a,v)} 1 = mu_{f,alpha}(1; a, p^v)),
III (int_{D(a,v)} (x-a)_p^n in (p^n/alpha)^v alpha^{-1} Omega_f) and IV (termwise integration
of convergent expansions), where
mu_{f,alpha}(1; a, p^v) = alpha^{-v} lambda(f; a, p^v) - alpha^{-v-1} lambda(f; a, p^{v-1})
([mazurtateteitelbaum1986, (10.2)], k = 2, epsilon(p) = 1; this formula does not involve a_p),
V_f = C_p (x)_{Qbar} L_f Qbar, Omega_f the O_p-module generated by L_f, and L_f the finitely
generated Z-module containing all lambda(f; a, m) ([mazurtateteitelbaum1986, Section 3,
Proposition]). L_p^{MTT}(f, alpha, s) := int_{Z_p^*} <x>^s d mu_{f,alpha}
([mazurtateteitelbaum1986, Section 13]). Hypothesis check (re-checked): ord_p(alpha) = 0 < 1 = h.

**[R] Rohrlich** [rohrlich1984], in the form used (and accepted) in BSD.R2.SEL.SSCMP.SIGN,
Section 2, [R]: for a modular elliptic curve E/Q, L(E,psi,1) != 0 for all but finitely many
Dirichlet characters psi of p-power conductor. Here L(E,psi,s) is the twisted L-function; for
psi of conductor p^n with p not dividing N its Dirichlet series is sum_{n>=1} psi(n) a_n n^{-s}
(Re s > 2), and L(E,psi,1) is the value of its analytic continuation (Lemma B6). E is modular by
BSD.MOD. Only the following consequence is used: there is n_0 such that L(E,psi,1) != 0 for
every Dirichlet character psi of conductor exactly p^n with n >= n_0 (the exceptions are
finitely many, so their conductors are bounded).

**[C4] Scalar normalisation** [steinwuthrich2013, Sections 2-3] as quoted in Sections 1.3-1.4
(definitions of lambda^+, [r]^+ in Q, mu_alpha, (3.1)).

## 3. Part A: the parity (claim 2), assuming G != 0

### Lemma A1 (Riemann sums for the MTT integral) (re-checked)

Fix an ultrametric norm on V_f (sup norm of coordinates in a C_p-basis) with ||Omega_f|| <= B.
For s in Z_p, v >= 1 and any set R_v subset Z of representatives of (Z/p^v Z)^*,

  || L_p^{MTT}(f, alpha, s) - sum_{a in R_v} <a>^s mu_{f,alpha}(1; a, p^v) || <= p^{-v} B.

*Proof.* As in BSD.R2.SEL.SSCMP.PAR, Lemma 1: on D(a,v) = a + p^v Z_p,
<x>^s = sum_{n>=0} c_n (x-a)^n with c_n = <a>^s binom(s,n) a^{-n}, |c_n| <= 1 (since x/a in
1 + p^v Z_p, <x> = <a>(1+u), u = (x-a)/a, and (1+u)^s = sum binom(s,n) u^n for u in pZ_p,
s in Z_p). By IV and II,
int_{D(a,v)} <x>^s = <a>^s mu_{f,alpha}(1; a, p^v) + sum_{n>=1} c_n int_{D(a,v)} (x-a)^n.
By III and |alpha| = 1 (here is the only change: ord_p(alpha) = 0 instead of 1/2), for n >= 1,
int_{D(a,v)} (x-a)^n in p^{nv} alpha^{-v-1} Omega_f = p^{nv} Omega_f subset p^v Omega_f
(alpha^{-v-1} is a unit of O_p and Omega_f is an O_p-module), of norm <= p^{-v} B. With
|c_n| <= 1 and the ultrametric inequality, the tail has norm <= p^{-v} B; sum over a in R_v and
use I. QED.

### Lemma A2 (the scalar function is a coordinate) (re-checked)

If [r]^+ != 0 for some r, then e := 1 (x) Omega_E in V_f is non-zero, and for every linear
l: V_f -> C_p with l(e) = 1 and every s in Z_p, the limit Lambda_alpha(s) of (G2) exists for
every choice of the R_v and L_p^{MTT}(f, alpha, s) = Lambda_alpha(s) e. If [r]^+ = 0 for all
r, then mu_alpha = 0 and G = 0.

*Proof.* Word for word BSD.R2.SEL.SSCMP.PAR, Lemma 2. By (1.3.1) and
lambda(f; a, m) = phi(f,1,-a/m), lambda^+(a/m) = (1/2)(lambda(f;-a,m) + lambda(f;a,m)) in
(1/2) L_f; if [r]^+ != 0, Omega_E = lambda^+(r)/[r]^+ in L_f Q is non-zero, so e != 0. From
the two formulas for the measures (Sections 1.4 and [MTT11]; neither uses a_p),

  (1/2)(mu_{f,alpha}(1; a, p^v) + mu_{f,alpha}(1; -a, p^v)) = mu_alpha(a + p^v Z_p) e.   (A2.1)

As p is odd, <-a> = <a>, and -R_v is again a set of representatives; so
(sum_{a in R_v} <a>^s mu_alpha(a + p^v Z_p)) e = (1/2)(S_v(s; R_v) + S_v(s; -R_v)) with
S_v(s; R) = sum_{a in R} <a>^s mu_{f,alpha}(1; a, p^v). By Lemma A1 both terms tend to
L_p^{MTT}(f, alpha, s); apply the continuous map l. The last sentence is clear (and G = 0 then
follows from Lemma B4, or directly from (G1), (G2) and the identity principle of Lemma B4). QED.

### Lemma A3 (p-adic functional equation)

For every s in Z_p, L_p^{MTT}(f, alpha, s) = -c_N <N>^{-s} L_p^{MTT}(f, alpha, -s), and, if
G != 0,

  G(gamma_0^s - 1) = -c_N <N>^{-s} G(gamma_0^{-s} - 1).                                (A3.1)

*Proof.* [C1] gives L_p^{MTT}(f, alpha, s) = -<N>^{-s} L_p(f*, alpha, 1, -s). By [C2] f* = c_N f;
lambda is C-linear in f, so mu_{f*,alpha} = c_N mu_{f,alpha}, L_{f*} = L_f, Omega_{f*} = Omega_f,
and c_N times the integral for f satisfies I-IV for f*; by uniqueness in [MTT11],
L_p(f*, alpha, 1, -s) = c_N L_p^{MTT}(f, alpha, -s). If G != 0, some [r]^+ != 0 (Lemma A2), and
applying l of Lemma A2 together with (G2) at s and -s gives (A3.1). QED.

### Lemma A4 (complex sign)

(-1)^{r_an(E)} = -c_N = w(E).

*Proof.* BSD.R2.SEL.SSCMP.PAR, Lemma 4, uses only (w_N f)(z) = N^{-1} z^{-2} f(-1/(Nz)),
w_N f = c_N f, a_n = O(n) and BSD.MOD (no hypothesis on a_p). Briefly: Lambda(s) :=
N^{s/2} (2 pi)^{-s} Gamma(s) L(f,s) = int_0^infty f(iy) N^{s/2} y^{s-1} dy for Re s > 2; from
f(i/(Nu)) = -c_N N u^2 f(iu) (evaluate w_N f = c_N f at z = iu) and the substitution
y = 1/(Nu) on (0, N^{-1/2}) one gets
Lambda(s) = int_{N^{-1/2}}^infty f(iy) (N^{s/2} y^{s-1} - c_N N^{1-s/2} y^{1-s}) dy, entire,
with Lambda(2-s) = -c_N Lambda(s). Since N^{s/2}(2 pi)^{-s} Gamma(s) is holomorphic and non-zero
at s = 1, Lambda has order r = r_an(E) at s = 1 (finite since a_1 = 1); writing
Lambda(1+t) = A t^r + O(t^{r+1}), A != 0, the functional equation gives (-1)^r = -c_N. The root
number w(E) is by definition the sign of this functional equation. QED.

### Proof of claim 2 (given claim 1)

This is BSD.R2.SEL.SSCMP.PAR, Section 3.5, which uses only (G1), (A3.1) and Lemma A4. Let
m := ord_{T=0} G (finite by claim 1), G = T^m H with H(T) = sum_{n>=m} g_n T^{n-m} convergent on
|T| < 1, H(0) = g_m != 0, H continuous at 0. For s in Z_p put t = gamma_0^s - 1,
t' = gamma_0^{-s} - 1 = -t/(1+t); both lie in pZ_p. For s != 0, t != 0 (log_p gamma_0 != 0 and
log_p is injective on 1 + pZ_p for p odd), so (A3.1) divided by t^m gives
H(t) = -c_N (-1)^m <N>^{-s} (1+t)^{-m} H(t'). Along s = p^j, j -> infinity: t, t' -> 0,
(1+t)^{-m} -> 1, <N>^{-s} = exp_p(-p^j log_p<N>) -> 1. By continuity of H at 0,
g_m = -c_N (-1)^m g_m, so (-1)^m = -c_N = (-1)^{r_an(E)} by Lemma A4. QED.

## 4. Part B: non-vanishing (claim 1)

### Lemma B1 (decay of f at cusps)

For r in Q there are K, c_0 > 0 with |f(r + iy)| <= K y^{-2} e^{-c_0/y} for 0 < y <= 1, and
|f(r + iy)| <= K e^{-2 pi y} for y >= 1. Hence all I(r) converge absolutely, and so does
int_0^infty f(r + iy) y^{sigma - 1} dy for every real sigma.

*Proof.* y >= 1: |f(r+iy)| <= sum |a_n| e^{-2 pi n y} <= e^{-2 pi y} sum |a_n| e^{-2 pi (n-1)}
(a_n = O(n)). y small: write r = a/c in lowest terms with c >= 1, choose b, d in Z with
ad - bc = 1 and gamma = [[a,b],[c,d]] in SL_2(Z), so gamma(infty) = r. Since f is a cusp form of
weight 2 on Gamma_0(N) ([diamondshurman2005, Definition 1.2.3]),
(f|gamma)(w) := (cw+d)^{-2} f(gamma w) = sum_{n>=1} b_n e^{2 pi i n w / h} for some integer
h >= 1, hence |(f|gamma)(w)| <= K_1 e^{-2 pi Im(w)/h} for Im w >= 1. For z = r + iy put
w = gamma^{-1} z, gamma^{-1} = [[d,-b],[-c,a]]: -cz + a = -icy, so Im w = y/|{-cz+a}|^2 =
1/(c^2 y), and cw + d = 1/(-cz + a) = 1/(-icy) (cocycle relation). So
|f(z)| = |cw+d|^2 |(f|gamma)(w)| <= K_1 (cy)^{-2} e^{-2 pi/(h c^2 y)} for y <= 1/c^2; on
[1/c^2, 1] f(r + iy) is bounded. QED.

### Lemma B2 (bounded distribution)

(a) There is an integer d >= 1 with [r]^+ in (1/d) Z for all r in Q; hence
mu_alpha(a + p^v Z_p) in (1/d) Z_p, so |mu_alpha(U)| <= C := |1/d| for all such U.
(b) (Hecke relation) a_p [r]^+ = sum_{j=0}^{p-1} [(r+j)/p]^+ + [pr]^+ for r in Q.
(c) (distribution relation) for v >= 1 and a prime to p,
    sum_{j=0}^{p-1} mu_alpha(a + j p^v + p^{v+1} Z_p) = mu_alpha(a + p^v Z_p).

*Proof.* (a) By (1.3.1) and [mazurtateteitelbaum1986, Section 3, Proposition], lambda^+(r) lies
in the finitely generated Z-module (1/2) L_f, and in Q Omega_E ([C4]). So
{lambda^+(r) : r in Q} generates a finitely generated subgroup of Q Omega_E, which is isomorphic
to a finitely generated subgroup of Q, hence cyclic, = Z q Omega_E with q in Q (or 0). Take d a
denominator of q. Since alpha in Z_p^*, the values of mu_alpha are in (1/d) Z_p.
(b) By the computation of q-expansions, p^{-1} sum_{j=0}^{p-1} f((z+j)/p) = sum_m a_{pm} q^m and
p f(pz) = sum_m p a_{m/p} q^m (q = e^{2 pi i z}); by (1.2.1) their sum is a_p f(z). Integrate
along {r + iy}: the substitutions w = (tau + j)/p and w = p tau map vertical half-lines to
vertical half-lines, so a_p I(r) = sum_j I((r+j)/p) + I(pr) (absolute convergence by
Lemma B1). The same with -r: the points (-r+j)/p, j = 0..p-1, are congruent mod Z to
-(r+j')/p, j' = 0..p-1 (j' = 0 for j = 0, j' = p - j otherwise), and I is 1-periodic; so
a_p I(-r) = sum_j I(-(r+j)/p) + I(-pr). Add, multiply by -pi i, divide by Omega_E.
(c) Put r = a/p^v. Then (a + j p^v)/p^{v+1} = (r + j)/p, (a + j p^v)/p^v == r (mod Z), and
pr = a/p^{v-1}. By the definition and (b),
sum_j mu_alpha(a + j p^v + p^{v+1} Z_p) = alpha^{-v-1} sum_j [(r+j)/p]^+ - alpha^{-v-2} p [r]^+
= alpha^{-v-1} (a_p [r]^+ - [pr]^+) - p alpha^{-v-2} [r]^+
= alpha^{-v-2} (a_p alpha - p) [r]^+ - alpha^{-v-1} [pr]^+ = alpha^{-v} [r]^+ - alpha^{-v-1} [pr]^+,
using alpha^2 = a_p alpha - p. This is mu_alpha(a + p^v Z_p). QED.

### Lemma B3 (integration of continuous functions)

For F: Z_p^* -> C_p continuous, v >= 1 and R_v as above put
S_v(F; R_v) = sum_{a in R_v} F(a) mu_alpha(a + p^v Z_p). Then lim_{v->infty} S_v(F; R_v) =: int F d mu_alpha
exists and is independent of the R_v; F -> int F d mu_alpha is C_p-linear with
|int F d mu_alpha| <= C sup |F|; if F is constant on the cosets a + p^n Z_p (n >= 1), then
int F d mu_alpha = S_n(F; R_n). In particular the limit Lambda_alpha(s) in (G2) exists and
equals int <x>^s d mu_alpha.

*Proof.* Let eps_v := sup{|F(x) - F(y)| : x == y mod p^v} -> 0 (uniform continuity on the
compact Z_p^*). For v' >= v, iterating Lemma B2 (c) and using that mu_alpha(b + p^{v'} Z_p)
depends only on b mod p^{v'}, S_v(F; R_v) = sum_{b in R_{v'}} F(a_b) mu_alpha(b + p^{v'} Z_p),
a_b the element of R_v congruent to b mod p^v. Hence
|S_v(F; R_v) - S_{v'}(F; R_{v'})| <= C eps_v by Lemma B2 (a) and the ultrametric inequality;
the same bound holds for two choices of representatives at the same level. So the sequence is
Cauchy, the limit exists and does not depend on the R_v. Linearity and the bound are clear. If
F is constant on cosets mod p^n, S_{v}(F; R_v) = S_n(F; R_n) for all v >= n by Lemma B2 (c).
The last sentence is the case F(x) = <x>^s (continuous). QED.

### Lemma B4 (G is the Amice transform of mu_alpha)

Let u(x) := log_p<x>/log_p gamma_0 for x in Z_p^*; u: Z_p^* -> Z_p is a continuous homomorphism
(Z_p^*, x) -> (Z_p, +) with exp_p(u(x) log_p gamma_0) = <x>. Put
c_n := int binom(u(x), n) d mu_alpha and A(T) := sum_{n>=0} c_n T^n. Then:
(a) |c_n| <= C, so A converges on |T| < 1; and for t in C_p with |t| < 1,
    A(t) = int F_t d mu_alpha, where F_t(x) := sum_{n>=0} binom(u(x), n) t^n (uniformly
    convergent on Z_p^*);
(b) A(gamma_0^s - 1) = Lambda_alpha(s) for all s in Z_p;
(c) G = A (equality of power series).

*Proof.* u is well defined: for p odd log_p maps 1 + pZ_p isomorphically onto pZ_p (with inverse
exp_p), and gamma_0, a topological generator, lies in 1 + pZ_p \ 1 + p^2 Z_p, so
|log_p gamma_0| = 1/p >= |log_p<x>|; u is continuous and additive since <xy> = <x><y>.
(a) binom(u, n) maps Z_p to Z_p continuously, so binom(u(x), n) is continuous with sup <= 1 and
|c_n| <= C by Lemma B3. The series F_t converges uniformly (terms <= |t|^n), so F_t is
continuous, and |int F_t - sum_{n<=M} c_n t^n| <= C |t|^{M+1} -> 0 by Lemma B3.
(b) For y in 1 + pZ_p and w in Z_p, sum_n binom(w,n)(y-1)^n = exp_p(w log_p y): both sides are
continuous in w and agree on w in N (binomial theorem; exp_p(w log_p y) = y^w), which is dense.
With y = gamma_0^s, w = u(x): F_t(x) = exp_p(u(x) s log_p gamma_0) = exp_p(s log_p<x>) = <x>^s
for t = gamma_0^s - 1. So A(gamma_0^s - 1) = int <x>^s d mu_alpha = Lambda_alpha(s) (Lemma B3).
(c) D := G - A converges on |T| < 1 (by (G1) and (a)) and vanishes at t_j := gamma_0^{p^j} - 1
for all j >= 0 (by (G2) and (b)). t_j != 0 (log_p injective, log_p gamma_0 != 0) and t_j -> 0.
If D != 0, write D = T^k D_1 with D_1 convergent on |T| < 1 and D_1(0) != 0; then D_1(t_j) = 0
for all j and D_1 is continuous at 0, so D_1(0) = 0, a contradiction. So D = 0. QED.

### Lemma B5 (finite-order characters)

Let n >= 2 and zeta in C_p a primitive p^{n-1}-th root of unity; t = zeta - 1 (|t| < 1). Then
chi(x) := F_t(x) = zeta^{u(x)} (zeta^w := zeta^{w mod p^{n-1}} for w in Z_p) is a character of
Z_p^*, trivial on the (p-1)-th roots of unity (so chi(-1) = 1) and on 1 + p^n Z_p, and
non-trivial on 1 + p^{n-1} Z_p. Hence, for a in Z prime to p, chi(a) depends only on a mod p^n,
and a -> chi(a) is a character of (Z/p^n Z)^* of conductor exactly p^n, with values in the
subfield Q(zeta) of C_p.

*Proof.* w -> sum_n binom(w,n) t^n is continuous on Z_p (uniform convergence) and equals
zeta^w for w in N (binomial theorem); w -> zeta^{w mod p^{n-1}} is locally constant; both agree on
the dense set N, so F_t(x) = zeta^{u(x)}. chi is multiplicative because u is additive. u vanishes
on roots of unity (<omega> = 1). u restricts to an isomorphism 1 + p^k Z_p -> p^{k-1} Z_p for
k >= 1 (log_p: 1 + p^k Z_p -> p^k Z_p is an isomorphism for p odd, and |log_p gamma_0| = 1/p,
so log_p gamma_0 = p eta with eta in Z_p^*). Hence u(1 + p^n Z_p) = p^{n-1} Z_p (chi trivial), and
there is x in 1 + p^{n-1} Z_p with u(x) = p^{n-2}, chi(x) = zeta^{p^{n-2}} != 1. Since
Z_p^* -> (Z/p^n)^* is surjective with kernel 1 + p^n Z_p, chi factors through (Z/p^n)^*; it does
not factor through (Z/p^{n-1})^* because it is non-trivial on the kernel (1 + p^{n-1} Z)/(1 + p^n Z)
of the reduction map; so its conductor is p^n. QED.

### Lemma B6 (Birch's formula)

Let psi be a complex Dirichlet character of conductor exactly m = p^n, n >= 1 (psi(b) = 0 for
p | b), and tau(psibar) := sum_{a mod m} psibar(a) e^{2 pi i a/m}. Then:
(a) sum_{a mod m} psibar(a) e^{2 pi i a b/m} = psi(b) tau(psibar) for every b in Z, and
    |tau(psibar)|^2 = m; in particular tau(psibar) != 0;
(b) L(E,psi,s) := sum psi(k) a_k k^{-s} (Re s > 2) has an entire continuation, and
    L(E,psi,1) = tau(psibar)^{-1} sum_{a mod m} psibar(a) phi(f,1,a/m).

*Proof.* (a) For b prime to p substitute a -> a b^{-1}. For b = 0 the sum is
sum_a psibar(a) = 0 (psibar non-trivial). For b = p^j b', 1 <= j <= n-1, b' a unit: the kernel
U of (Z/p^n)^* -> (Z/p^{n-j})^* contains c with psibar(c) != 1 (otherwise psibar, hence psi,
would factor through (Z/p^{n-j})^*, contradicting conductor p^n); since cab == ab mod p^n, the
substitution a -> ca multiplies the sum by psibar(c), so it is 0 = psi(b) tau(psibar). For
p^n | b the case b = 0 applies. For the absolute value: by (a),
sum_{b mod m} |sum_a psibar(a) e^{2 pi i ab/m}|^2 = phi(m) |tau(psibar)|^2, while expanding the
left side and using orthogonality of b -> e^{2 pi i b(a - a')/m} gives m phi(m).
(b) Put f_psi(z) := sum_k psi(k) a_k e^{2 pi i k z}. By (a),
sum_{a mod m} psibar(a) f(z + a/m) = sum_k a_k e^{2 pi i k z} psi(k) tau(psibar), so
f_psi(z) = tau(psibar)^{-1} sum_a psibar(a) f(z + a/m). By Lemma B1 (applied at the finitely many
cusps a/m) |f_psi(iy)| decays faster than any power of y as y -> 0+, and |f_psi(iy)| = O(e^{-2 pi y})
as y -> infinity; so int_0^infty f_psi(iy) y^{s-1} dy is entire in s. For Re s > 2, termwise
integration (absolutely convergent, a_k = O(k)) gives
int_0^infty f_psi(iy) y^{s-1} dy = (2 pi)^{-s} Gamma(s) L(E,psi,s); this is the continuation.
At s = 1: L(E,psi,1) = 2 pi int_0^infty f_psi(iy) dy
= 2 pi tau(psibar)^{-1} sum_a psibar(a) int_0^infty f(a/m + iy) dy, and
int_0^infty f(a/m + iy) dy = -i I(a/m) = phi(f,1,a/m)/(2 pi) (tau = a/m + iy, d tau = i dy;
phi(f,1,r) = -2 pi i I(r)). QED.

### Lemma B7 (interpolation at characters of conductor p^n)

Let n >= 2, zeta, chi as in Lemma B5, iota: Q(zeta) -> C any field embedding, and
chi_C := iota o chi, a complex Dirichlet character of conductor exactly p^n with chi_C(-1) = 1.
Then

  G(zeta - 1) = alpha^{-n} S_chi,   S_chi := sum_{a in R_n} chi(a) [a/p^n]^+ in Q(zeta),
  iota(S_chi) = Omega_E^{-1} tau(chi_C) L(E, chibar_C, 1).

*Proof.* By Lemma B4 (c), (a) and Lemma B5, G(zeta - 1) = A(zeta - 1) = int chi d mu_alpha, and chi
is constant on cosets mod p^n, so by Lemma B3
G(zeta - 1) = sum_{a in R_n} chi(a) (alpha^{-n} [a/p^n]^+ - alpha^{-n-1} [a/p^{n-1}]^+).
The second sum vanishes: [a/p^{n-1}]^+ depends only on a mod p^{n-1} (Section 1.3; n - 1 >= 1);
the reduction (Z/p^n)^* -> (Z/p^{n-1})^* is surjective with kernel K, each fibre is a coset a_0 K,
and sum_{k in K} chi(a_0 k) = chi(a_0) sum_K chi = 0 since chi is non-trivial on K (Lemma B5). So
G(zeta - 1) = alpha^{-n} S_chi. chi_C is a homomorphism with the same kernel as chi (iota is
injective), so it has conductor p^n and chi_C(-1) = 1. Since [a/p^n]^+ in Q,
iota(S_chi) Omega_E = sum_a chi_C(a) lambda^+(a/p^n) = sum_a chi_C(a) phi(f,1,a/p^n), using
(1.3.1) and chi_C(-a) = chi_C(a). By Lemma B6 (b) with psi = chibar_C (conductor p^n,
psibar = chi_C), this equals tau(chi_C) L(E, chibar_C, 1). QED.

### Proof of claim 1

Let n_0 be as in [R] and n := max(n_0, 2). Choose a primitive p^{n-1}-th root of unity zeta in C_p
and any embedding iota: Q(zeta) -> C (Q(zeta) is a number field). By Lemma B7, chibar_C has
conductor exactly p^n with n >= n_0, so L(E, chibar_C, 1) != 0 by [R]; tau(chi_C) != 0
(Lemma B6 (a)) and Omega_E != 0, so iota(S_chi) != 0, hence S_chi != 0, hence
G(zeta - 1) = alpha^{-n} S_chi != 0 (alpha != 0). A power series all of whose coefficients vanish
takes the value 0 at zeta - 1, so G != 0. QED.

## 5. Part C: the exceptional factor (claim 3)

**Proposition C.** G(0) = (1 - 1/alpha)^2 L(E,1)/Omega_E, and (1 - 1/alpha)^2 != 0.

*Proof.* By Lemma B4 (c), (a) (t = 0, F_0 = 1) and Lemma B3 (F = 1 is constant on cosets mod p),
G(0) = sum_{a=1}^{p-1} mu_alpha(a + pZ_p) = alpha^{-1} sum_{a=1}^{p-1} [a/p]^+ - alpha^{-2} (p-1) [0]^+
([a/1]^+ = [0]^+ by 1-periodicity). Lemma B2 (b) at r = 0: a_p [0]^+ = sum_{j=0}^{p-1} [j/p]^+ + [0]^+,
so sum_{a=1}^{p-1} [a/p]^+ = (a_p - 2) [0]^+. Hence
G(0) = [0]^+ alpha^{-2} (alpha a_p - 2 alpha - p + 1) = [0]^+ alpha^{-2} (alpha^2 - 2 alpha + 1)
= (1 - 1/alpha)^2 [0]^+, using alpha a_p - p = alpha^2. Finally
lambda^+(0) = -2 pi i I(0) = -2 pi i * i int_0^infty f(iy) dy = 2 pi int_0^infty f(iy) dy = L(f,1)
(Mellin transform at s = 1, Lemma B6 (b) with m = 1, or BSD.R2.SEL.SSCMP.PAR, Lemma 4), and
L(f,1) = L(E,1) by BSD.MOD; so [0]^+ = L(E,1)/Omega_E. By Lemma 0, alpha != 1, so
(1 - 1/alpha)^2 != 0. QED.

This agrees with [steinwuthrich2013, Sections 3.1-3.2] (eps_p = (1 - 1/alpha)^2 for good p,
L_p(E,0) = eps_p L(E,1)/Omega_E). Consequence: ord_{T=0} G = 0 iff G(0) != 0 iff L(E,1) != 0 iff
r_an(E) = 0. **Effect on parity: none.** The proof of claim 2 never evaluates G at T = 0 through an
interpolation formula; it only uses the leading coefficient g_m of G, whatever m is. The factor
(1 - 1/alpha)^2 could only matter if it vanished (alpha = 1), in which case G(0) = 0 although
L(E,1) might be non-zero, and the order could exceed r_an; Lemma 0 excludes this. Claim 3 is
consistent with claim 2: if r_an = 0 then w = +1, and G(0) != 0 gives m = 0, even.

## 6. Remarks

1. **Re-check of the steps of BSD.R2.SEL.SSCMP.PAR that used a_p = 0.** (i) ord_p(alpha) = 1/2
   was used for allowability in [C1] and [MTT11]: now ord_p(alpha) = 0 < 1, still allowable.
   (ii) The bound in Lemma 1 there, p^{(1-v)/2} B, becomes p^{-v} B (Lemma A1); it still tends
   to 0. (iii) The identity alpha* = alpha and the measure formula (10.2) do not involve a_p.
   (iv) Lemma 4 (complex sign) and Section 3.5 never used a_p. No other use of a_p = 0 occurs.
2. **The unit root is in Z_p.** So mu_alpha takes values in (1/d) Z_p and is a bounded measure;
   this is why non-vanishing can be proved by evaluating G at zeta - 1 through the Amice
   transform (Lemma B4) without the growth estimates needed in the supersingular case.
3. **Normalisation.** Claims 1-2 are invariant under the changes listed at the end of
   Section 1.4. Claim 3 is stated in the normalisation of Section 1.4 (Omega_E of
   [steinwuthrich2013]); under a change Omega_E -> c Omega_E both sides scale by 1/c.
4. **CM.** [steinwuthrich2013, Section 3] states the standing assumption that E has no CM, but the
   definitions quoted in Sections 1.3-1.4 (modular symbols, mu_alpha, (3.1)) make sense verbatim
   for every E with good ordinary p, and the proof uses nothing else. Only (G1) and (G2) are used.
5. **Kato's route** (non-vanishing via Kato's Euler system) is not needed; Rohrlich suffices.

## 7. Verification status of the citations

- [mazurtateteitelbaum1986]: used exactly at the locators already verified (journal scan read) in
  BSD.R2.SEL.SSCMP.PAR, Section 5: (1.2), Section 3 (i) and Proposition, (10.2), Section 11
  (Theorem, Remark on allowable roots), Section 13, Section 17 Corollary 2, Section 18 first
  paragraph. Not re-read in this session; the hypotheses were re-checked for ord_p(alpha) = 0.
- [steinwuthrich2013]: Sections 2-3 of the author version, as recorded in refs.bib
  (lambda^+, [r]^+ in Q from Manin, mu_alpha for any root with ord_p(alpha) < 1, (3.1), Lemma 3.2,
  Sections 3.1-3.2 for the comparison after Proposition C). Not re-read in this session.
- [rohrlich1984]: not read; used in the form [R] accepted in BSD.R2.SEL.SSCMP.SIGN (as quoted by
  kobayashi2002preprint), see the refs.bib note. Only "finitely many exceptions" is used.
- [atkinlehner1970, Theorem 3]: second source for c_N = +-1.
- [silverman1986]: Chapter V, Theorem 1.1 (Hasse bound) and Appendix C, Section 16 (definition of
  a_p and of L(E,s)); standard, not re-read.
- [diamondshurman2005, Definition 1.2.3]: definition of a cusp form (holomorphic at all cusps with
  vanishing constant terms); not re-read.
- Lemmas 0, A1-A4, B1-B7 and Proposition C are proved in this draft (A1-A4 adapted from
  BSD.R2.SEL.SSCMP.PAR).

## Bibliography keys used

mazurtateteitelbaum1986, steinwuthrich2013, rohrlich1984, atkinlehner1970, silverman1986,
diamondshurman2005, bcdt2001 (through BSD.MOD).
