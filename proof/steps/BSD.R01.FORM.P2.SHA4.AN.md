# BSD.R01.FORM.P2.SHA4.AN — Exact 2-adic valuation of L(E0,1)/Omega for the 14 classes

Method: computation (PARI/GP 2.19.1), one curve at a time. The Manin constant is handled by a
published theorem read with its locator ([agasheribetstein2006, Theorem 2.6], proved in Cremona's
appendix). The exact rational number L(E0,1)/Omega_E0 is obtained from a proven denominator bound
(Step 4) and a rigorous interval enclosure of L(E0,1)/Omega_E0 (Steps 3 and 5), computed with
outward-rounded interval arithmetic over the exact Fourier coefficients. The plus modular symbols
from msfromell(E0, 1), computed one class at a time, are a cross-check only (12 of the 14 classes).

Revision note. The previous version was rejected because Steps 3 and 5 rested on floating-point
values without error bounds. In this version:

* Steps 3 and 5 use only the certified enclosures of vn_iv.py / vn_iv.out (interval arithmetic,
  certified cubic roots by interval Newton, AGM hull, closed-form tail bound). The floating-point
  values of an_exact.out are no longer used for any inequality.
* The AGM period formula is cited with its locator ([cremona1997, Section 3.7, (3.7.1) and p. 98]).
* The normalisation phi^* omega_{E1v} = omega_E of the 2-isogeny is proved by an exact algebraic
  identity in the function field (velu_exact.gp / velu_exact.out), so no external source is
  needed for it.
* The locators and the nature of the proof of [agasheribetstein2006, Theorem 2.6] are stated.

## Statement

For each of the 14 isogeny classes X in {5117c, 5302j, 5335a, 5854a, 6124a, 6358f, 8092j, 8954e,
9024bd, 9266a, 9386j, 9585c, 9747d, 9882g} (Cremona labels), let E0 = X1 be its Cremona curve
number 1. Then

* r_an(E0) = 0, and
* ord_2(L(E0,1)/Omega_E0) = 4 + ord_2(prod_l c_l(E0)) - 2 ord_2(#E0(Q)_tors).

Here Omega_E0 is the real period of a global minimal model times the number of connected
components of E0(R) (the normalisation of BSD.R01.FORM.P2). The c_l(E0) are the Tamagawa numbers
and E0(Q)_tors is the torsion subgroup, all computed exactly. Equivalently,
ord_2(sha_an(E0)) = 4. In fact sha_an(E0) = 16 exactly for all 14 curves (Table).

## Notation

* E = E0, given by the a-invariants of Cremona's table allbsd.00000-09999 (listed in an_exact.gp
  and vn_dump.gp), and N = its conductor.
* omega = omega_E = dx/(2y + a_1 x + a_3), and Lambda_E = its period lattice.
* k = 2 if disc(E) > 0, else k = 1, so k is the number of connected components of E(R).
* e_1, e_2, e_3 are the complex roots of 4x^3 + b_2 x^2 + 2 b_4 x + b_6.
* AGM(a, b) for reals a, b > 0 is the common limit of a_0 = a, b_0 = b,
  a_{n+1} = (a_n + b_n)/2, b_{n+1} = sqrt(a_n b_n).
* f is the newform with L(E,s) = L(f,s) (BSD.MOD), and Lambda_f = {2 pi i ∫_gamma f(z) dz}.
* n_p = #E~(F_p) for p ∤ N.
* d(n) is the number of positive divisors of n.

## Results used

* **BSD.R01.FORM.RAT0** (PROVEN):
  * Step 1: a_n(f) = a_n(E) ∈ Z and |a_n| <= d(n) n for all n >= 1;
  * Steps 3–5: L(E,1) = -I(0, oo), where I(alpha, beta) = 2 pi i ∫_alpha^beta f(z) dz;
    n_p I(0, oo) ∈ Lambda_f for every prime p ∤ N (formula (4.1)); and
    Lambda_f = {I(tau, gamma tau) : gamma ∈ Gamma_0(N)} (Step 3(d));
  * Step 6: the period group of omega_E is Lambda_E, and there is an analytic group isomorphism
    Phi_E : C/Lambda_E -> E(C) with Phi_E^* omega_E = dw;
  * Step 7: translations preserve omega_E, and Omega_E = k · ∫_{E(R)^0} |omega_E|.
  BSD.MOD (PROVEN) supplies f.
* **(H)** [cremona1997, Section 2.1, subsection 2.1.1]. Every class in H_1(X_0(N), Z) is
  represented by a modular symbol {alpha, M alpha} with M ∈ Gamma_0(N). The path from alpha to
  M alpha projects to a closed path. Hence Lambda_f is exactly the set of periods of
  2 pi i f(z) dz over H_1(X_0(N), Z).
* **(FE)** [cremona1997, Section 2.13, first paragraph, with (2.8.5)]:
  Lambda(f,s) = N^{s/2} (2 pi)^{-s} Gamma(s) L(f,s) = ∫_0^oo f(iy/sqrt N) y^{s-1} dy.
  If epsilon ∈ {±1} is the W_N-eigenvalue of f, then f(-1/(Nz)) = epsilon N z^2 f(z).
* **(AGM)** [cremona1997, Section 3.7 "The period lattice", formula (3.7.1) on p. 97 and the
  paragraph on curves defined over R on p. 98]. Read in the author's online edition,
  chapter3.pdf. Write the equation as (y + (a_1 x + a_3)/2)^2 = (x - e_1)(x - e_2)(x - e_3).
  Formula (3.7.1) gives periods w_1, w_2 which are a Z-basis of the period lattice of E (the
  text attributes the basis property, for every choice of square roots, to Cox). For a curve
  over R the text says:
  * if Delta > 0, order the roots e_3 > e_2 > e_1 (Cremona's labels) and take positive square
    roots; then w_1 = pi/AGM(sqrt(e_3 - e_1), sqrt(e_3 - e_2)) is real and positive and w_2 is
    purely imaginary;
  * if Delta < 0, let e_3 be the real root and z = sqrt(e_3 - e_1) = s + it with s > 0; then
    w_1 = pi/AGM(z, z-bar) = pi/AGM(|z|, s), which is real and positive.
* **(MC)** [agasheribetstein2006, Section 1 and Section 2 (definition of the optimal quotient
  and of c_E), Theorem 2.6; proved in the Appendix by J. Cremona, Section 5, Proposition 5.1 and
  Theorem 5.2]. Read in the authors' online version, node2 (Section 2) and node13 (Appendix).
  * Definition: let E' be an optimal quotient of J_0(N), i.e. J_0(N) -> E' has connected kernel,
    attached to the newform f, with phi: X_0(N) -> J_0(N) -> E'. Let omega' be the Neron
    differential of a minimal model. Then phi^* omega' = c · 2 pi i f(z) dz with c ∈ Q, and
    c_{E'} = |c|.
  * Theorem 2.6 (Cremona): "If E is an optimal elliptic curve over Q with conductor at most
    130000, then c_E = 1."
  * Nature of the proof. Theorem 2.6 is proved in the Appendix. Proposition 5.1 is a rigorous
    reduction: if a lattice-closeness condition (*) holds with epsilon = 1/B, then the curve
    numbered 1 is the optimal quotient and c = 1. Theorem 5.2 covers N < 60000, hence all 14
    levels here (N <= 9882). Its proof reports that (*) was verified for every class, with
    periods computed numerically to a stated precision. The appendix states no rigorous or
    interval error bounds. So Theorem 2.6 is a published, refereed theorem
    (Pure Appl. Math. Q. 2 (2006)), whose proof for these levels is a reported computation
    without certified error bounds. We use it as a published theorem and record this here.
* **(F)** Faltings' isogeny theorem, as stated and used in BSD.R01.FORM.RAT0, Step 6. Two
  elliptic curves over Q with the same L-function are Q-isogenous.
* **(P)** [pari2026], PARI/GP 2.19.1, documented functions, used only for exact (integer or
  rational) output: ellan, ellcard, ellglobalred (conductor and product of Tamagawa numbers, by
  Tate's algorithm), elltors, ellorder, ellmul, ellminimalmodel (with the change of variables
  [u, r, s, t]), ellisomat (representatives of all isomorphism classes of curves Q-isogenous
  to E, with the matrix of degrees), ellisisom (a Q-isomorphism or 0), ellisogeny (the
  quotient curve and the rational map), sign(E.disc).
* **(IV)** mpmath 1.3.0, interval context mpmath.iv (outward-rounded interval arithmetic at a
  set working precision; iv.pi, iv.exp, iv.sqrt return intervals containing the exact value).
  We assume the correctness of this library implementation, as we assume that of the exact
  PARI routines in (P).

## Proof

Fix one of the 14 curves E = E0. The artifacts are in
`bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.SHA4.AN/`:

| file | role | sha256 |
|---|---|---|
| an_exact.gp | exact data: minimality, N, g, k, class size, a_cand (Step 1, 4, 6) | 2e6627ef503bef9db642f1ea085cafe934d60358c3dbd6c84fede371c0289bcf |
| an_exact.out | its output | d702c297b9f6cf31e8a37a20f49e24dbf74884c618d3779c2fecc649c65a9a71 |
| vn_dump.gp | exports exact data (N, a-invariants, g, class size, prod c_l, #tors, sign of disc, a_1..a_7000) | 5fab2952c7fe5e9f38b5afc8b76ab051d960efc477d5979236a35c03c1c3fc7b |
| vn_iv.py | interval certification (Steps 2, 3, 5) | e7e38c5156cac3aadb2ef04aedc99cfb6b3ed749b5799a236b8fa7b97765514e |
| vn_iv.out | its output | 01a741b12923b22410eb5395430a8d99e31e8f3cba9c2902699cf59d7da06613 |
| velu_exact.gp | exact isogeny normalisation (Step 4(c)) | 35a5f2526b539173df6f9c92486684ea47767e5e8a148584ad14685d54484f23 |
| velu_exact.out | its output | d79411976e241593f464f981e0f5696fbb6ee832debb1f0f4538402612065bc0 |

Reproduction of vn_iv.out: replace the placeholder WORKDIR in vn_dump.gp by a directory DIR,
run `gp -q` on it, then `python3 -I vn_iv.py DIR 60`. This was re-run for this revision in a
fresh directory; the new output is byte-identical to vn_iv.out (same sha256). The run takes a
few seconds.

All the numbers quoted in Steps 2, 3 and 5 come from vn_iv.out. The floating-point values in
an_exact.out (L(E,1), omega_1, |V(-1,1) - V(-1,6/5)|, frac_err) are not used in any inequality.

### Step 1 (model, periods and Omega_E)

an_exact.gp checks that ellminimalmodel(E) returns E itself, so the table model is a global
minimal model. It also checks that ellglobalred gives the conductor N of the label.

Let w_1, w_2 be the periods of (AGM) for this model. They are a Z-basis of Lambda_E with
w_1 > 0 real. Call omega_1 = w_1.

* w_2 is not real: w_1, w_2 is a basis of a lattice in C, hence R-linearly independent, and
  w_1 ∈ R. So m w_1 + n w_2 is real iff n = 0, and Lambda_E ∩ R = Z omega_1.
* By RAT0 Step 7, Omega_E = k · ∫_{E(R)^0} |omega_E|. We show ∫_{E(R)^0} |omega_E| = omega_1.
  Let theta : R/Z -> E(R)^0 be a Lie group isomorphism (RAT0 Step 7) and theta^* omega_E =
  kappa dt. Lift t -> theta(t), t ∈ [0,1], through Phi_E to a path w(t) in C with w(0) = 0.
  Since Phi_E^* omega_E = dw, w'(t) = kappa, so w(t) = t kappa. Then w(1) = kappa ∈ Lambda_E ∩ R.
  For 0 < t < 1, theta(t) ≠ theta(0) = O, so t kappa ∉ Lambda_E. Hence kappa is a generator of
  Lambda_E ∩ R = Z omega_1, and ∫_{E(R)^0} |omega_E| = |kappa| = omega_1.

So Omega_E = k omega_1, which is the normalisation of the statement.

### Step 2 (an exact formula for L(E,1) with a free parameter, and the tail bound)

Fix t > 0 and split Lambda(f,1) = ∫_0^oo f(iy/sqrt N) dy at y = t.

* Put z = iy/sqrt N. Then -1/(Nz) = i/(sqrt N y), and (FE) gives
  f(i/(sqrt N y)) = -epsilon y^2 f(iy/sqrt N).
* Substituting u = 1/y in ∫_0^t gives ∫_0^t f(iu/sqrt N) du = -epsilon ∫_{1/t}^oo f(iy/sqrt N) dy.
* f(iy/sqrt N) = sum_n a_n exp(-2 pi n y/sqrt N), with termwise integration justified as in
  BSD.R01.FORM.RAT0, Step 5. Also Lambda(f,1) = (sqrt N/(2 pi)) L(f,1).

Together:

  L(E,1) = V_epsilon(t) := S(t) - epsilon S(1/t),   S(t) = sum_{n>=1} (a_n/n) exp(-2 pi n t/sqrt N),

for every t > 0. For t = 1 this is Cremona's (1 - epsilon) sum a_n/n exp(-2 pi n/sqrt N)
[cremona1997, Section 2.13].

*Coefficient bound.* RAT0, Step 1 proves |a_n| <= d(n) n. Also d(n) <= 2 sqrt n. Proof: the map
d -> n/d is an involution of the set of divisors of n, and it exchanges divisors d < sqrt n with
divisors d > sqrt n. So d(n) <= 2 #{d | n : d <= sqrt n} <= 2 floor(sqrt n) <= 2 sqrt n.
Hence |a_n/n| <= 2 sqrt n for all n >= 1.

*Tail bound.* Let M = 7000, alpha = 2 pi t/sqrt N, X = M + 1 and h(x) = sqrt(x) e^{-alpha x}.
Then h'(x) = e^{-alpha x}(1/(2 sqrt x) - alpha sqrt x) < 0 for x > 1/(2 alpha). vn_iv.py
asserts 1/(2 alpha) < M, so h decreases on [M, oo). Hence

  |sum_{n>M} (a_n/n) e^{-alpha n}| <= 2 sum_{n>=X} h(n) <= 2 (h(X) + ∫_X^oo h(x) dx).

Integration by parts gives
∫_X^oo h = e^{-alpha X} sqrt(X)/alpha + (1/(2 alpha)) ∫_X^oo x^{-1/2} e^{-alpha x} dx, and
∫_X^oo x^{-1/2} e^{-alpha x} dx <= X^{-1/2} e^{-alpha X}/alpha. So

  tail(t) <= T(t) := 2 e^{-alpha X} (sqrt X + sqrt(X)/alpha + 1/(2 alpha^2 sqrt X)).

This closed form is what vn_iv.py evaluates (upper end of an interval evaluation). The largest
value, for the slowest series t = 5/6, is T(5/6) <= 2.4e-157 over the 14 curves (column tail;
the maximum is 2.38e-157 for 9882g1). The a_n are the exact integers of ellan, exported by
vn_dump.gp.

*Interval sum.* vn_iv.py computes, at 60 decimal digits, an interval S^(t) ⊃ S(t) for
t ∈ {1, 6/5, 5/6}. It forms q = iv.exp(-alpha), the powers z_n = z_{n-1} q, the sum of
a_n/n · z_n for n <= M in interval arithmetic, and adds [-T(t), T(t)]. By (IV), each operation
returns an interval containing the exact value, so S(t) ∈ S^(t).

### Step 3 (epsilon = -1, certified)

The true epsilon satisfies V_epsilon(1) = V_epsilon(6/5) = L(E,1) by Step 2.

* If epsilon = +1, then V_{+1}(1) = S(1) - S(1) = 0 and V_{+1}(6/5) = S(6/5) - S(5/6). So
  epsilon = +1 forces S(6/5) = S(5/6).
* vn_iv.out certifies that the interval S^(6/5) - S^(5/6) does not contain 0, for all 14
  curves (column "V+1 excl 0: True"). Its distance from 0 is at least 9.46e-3 (the smallest
  value of column |dp|, for 6124a1).

So epsilon = +1 is impossible, and epsilon = -1. Then L(E,1) = V_{-1}(1) = 2 S(1), and
L(E,1) ∈ 2 S^(1). (As a consistency check, vn_iv.out also reports that the interval for
V_{-1}(1) - V_{-1}(6/5) contains 0; this is not used.)

L(E,1) ≠ 0, and so r_an(E) = 0, follows in Step 5 from m ≠ 0.

### Step 4 (denominator bound, using the Manin constant)

Let E' be the optimal quotient of J_0(N) attached to f.

**(a) E' is in the class of E.** L(E',s) = L(f,s) = L(E,s), so E' is Q-isogenous to E by (F).
ellisomat(E) lists all curves Q-isogenous to E up to Q-isomorphism:

* 11 classes give one curve (class_size = 1): E' ≅ E.
* 5335a, 9024bd and 9266a give two curves, E and a curve E1 joined to E by a 2-isogeny
  (degree matrix [1,2;2,1]). There, E' ≅ E or E' ≅ E1.

Identify E' with that curve, so omega' is its minimal-model Neron differential, unique up to
sign.

**(b) Lambda_{E'} = Lambda_f.** By (MC), c_{E'} = 1 since N < 10^4 <= 130000. So
phi^* omega' = ± 2 pi i f(z) dz.

* Optimality: the kernel B of J_0(N) -> E' is connected. The homotopy sequence of the fibration
  B -> J_0(N) -> E' then makes H_1(J_0(N), Z) -> H_1(E', Z) surjective.
* H_1(X_0(N), Z) = H_1(J_0(N), Z) (Abel–Jacobi). So phi_* : H_1(X_0(N), Z) -> H_1(E', Z) is
  onto.
* By (H), Lambda_{E'} = {∫_{phi_* gamma} omega'} = {± ∫_gamma 2 pi i f dz} = Lambda_f.

**(c) A rational a with a Lambda_f ⊂ Lambda_E.**

* If E' ≅ E, take a = 1.
* If E' ≅ E1 (three classes only), proceed as follows. All of the following facts about the
  explicit curves are checked exactly by velu_exact.gp (output velu_exact.out, all flags 1).
  * Let T be the rational 2-torsion point of E (elltors, ellmul, ellorder(T) = 2). Let
    E1v and phi_T = (X, Y) = (Xn/Z^2, Yn/Z^3) be the curve and rational map returned by
    ellisogeny(E, T).
  * eqn_ok: the numerator of the Weierstrass equation of E1v evaluated at (X, Y) lies in the
    ideal (F) of Q[x, y], where F = y^2 + a_1 xy + a_3 y - x^3 - a_2 x^2 - a_4 x - a_6. So phi_T is
    a rational map E -> E1v, hence a morphism, since E is a smooth curve.
  * deg2_ok: X is a rational function of x alone, of degree 2 in x, with numerator degree 2 and
    denominator degree 1 (for example X = (x^2 - 2970x + 19487171)/(x - 2970) for 5335a1).
    So X has a pole at O and phi_T(O) = O, and phi_T is an isogeny. Its degree is
    [Q(E) : phi_T^* Q(E1v)] = [Q(E) : Q(X)]/[Q(E1v) : Q(x')] = (2 · 2)/2 = 2.
  * pullback_omega_ok: phi_T^* omega_{E1v} = omega_E. On E, dy = -(F_x/F_y) dx, so
    phi_T^* omega_{E1v} = dX/(2Y + a_1' X + a_3') = ((X_x F_y - X_y F_x)/F_y) dx/(2Y + a_1' X + a_3').
    The script checks that the numerator of (X_x F_y - X_y F_x) - (2Y + a_1' X + a_3') lies in
    (F), and that 2Y + a_1' X + a_3' does not. In Q[y][x] the polynomial F has leading
    coefficient -1 in x, so the remainder test of Mod(·, F) decides membership in (F). Hence
    phi_T^* omega_{E1v} = dx/F_y = omega_E exactly. (A negative control, with the right side
    doubled, gives a nonzero remainder.) This is the normalisation of Vélu's formulas, here
    proved by an exact identity rather than cited.
  * u_is_1: E1m = ellminimalmodel(E1v) has change of variables [u, r, s, t] with u = 1. Under
    x = u^2 x' + r, y = u^3 y' + s u^2 x' + t one has omega_{E1v} = u^{-1} omega_{E1m}, so
    omega_{E1m} = omega_{E1v} and phi_T^* omega_{E1m} = lambda omega_E with lambda = u = 1.
  * iso_ok: ellisisom(E1m, E1) ≠ 0 and ellisisom(E1m, E) = 0, where E1 is the second curve of
    ellisomat(E). So E1m is a global minimal model of E1.
  * Let psi : E1m -> E be the dual isogeny. psi o phi_T = [2] gives
    phi_T^* psi^* omega_E = 2 omega_E, so psi^* omega_E = (2/lambda) omega_{E1m} = 2 omega_{E1m}.
  * Integrating omega_E over psi_*(loops) gives 2 Lambda_{E1m} ⊂ Lambda_E. Take a = 2.

  Not knowing which curve is optimal, we use a_max = lcm of the numerators of the candidates.
  This is 2 for these three classes and 1 otherwise. (By [agasheribetstein2006, Theorem 5.2],
  the optimal curve is in fact the curve numbered 1 for all these levels, so a = 1 would do;
  we do not use this.)

**(d) The bound.** Let p ∤ N. BSD.R01.FORM.RAT0 gives n_p L(E,1) = -n_p I(0,oo) ∈ Lambda_f ∩ R.
Then by (c):

  a n_p L(E,1) ∈ Lambda_E ∩ R = Z omega_1   (Step 1).

Let g = gcd of n_p over primes p < 400, p ∤ N (ellcard; column g of an_exact.out, recomputed
by vn_dump.gp). Bezout gives a_max g L(E,1)/omega_1 ∈ Z. Dividing by k:

  L(E,1)/Omega_E ∈ (1/D) Z,   D = k · g · a_max.

vn_iv.py recomputes D = k g a_max from the exported exact data (k from the sign of disc(E),
a_max = 2 iff the class has two curves). It agrees with an_exact.out for all 14 curves.

### Step 5 (the exact value, certified)

*Enclosure of omega_1.* vn_iv.py encloses omega_1 = w_1 of (AGM) as follows.

* Roots. It takes approximations of the roots of 4x^3 + b_2 x^2 + 2 b_4 x + b_6 (same roots as
  Cremona's monic cubic) from mpmath.polyroots, and certifies each real root by interval Newton:
  on an interval R around the approximation, f' (interval) excludes 0 and the Newton image
  N(R) = m - f(m)/f'(R) lies in the interior of R. By the interval Newton theorem, R contains
  exactly one root, and each later iterate N(R) ∩ R still contains it. The script asserts that
  the number of certified real roots is 3 iff sign(disc(E)) > 0 (PARI, exact), and in that
  case that the three intervals are disjoint. Since a real cubic with positive (negative)
  discriminant has three (one) real roots, the certified intervals enclose all real roots.
* Delta > 0. With the certified roots e_1 > e_2 > e_3 (script labels; Cremona's labels are
  reversed), it computes pi/AGM(sqrt(e_1 - e_3), sqrt(e_1 - e_2)), which is w_1 of (AGM).
* Delta < 0. With the real root e_1 (script label), put a = 3 e_1 + b_2/4 and
  b = sqrt(3 e_1^2 + b_2 e_1/2 + b_4/2). The script computes 2 pi/AGM(2 sqrt b, sqrt(2b + a)).
  This equals Cremona's w_1 = pi/AGM(|z|, s), where z = sqrt(e_1 - e_c) = s + it, s > 0, and e_c
  is a complex root. Proof: let P(x) = x^3 + (b_2/4)x^2 + (b_4/2)x + b_6/4 = (x - e_1)(x - e_c)(x - e_c-bar).
  Then |e_1 - e_c|^2 = P'(e_1) = 3 e_1^2 + b_2 e_1/2 + b_4/2 = b^2, so |z| = sqrt b. Write
  e_1 - e_c = u + iv. Then s = Re sqrt(u + iv) = sqrt((b + u)/2). From e_1 + 2 Re(e_c) = -b_2/4
  we get u = e_1 - Re(e_c) = (3 e_1 + b_2/4)/2 = a/2, so 2s = sqrt(2b + a). Since
  AGM(2|z|, 2s) = 2 AGM(|z|, s) (homogeneity), 2 pi/AGM(2 sqrt b, sqrt(2b + a)) = pi/AGM(|z|, s).
* AGM hull. For positive reals, b_n <= AGM(a, b) <= a_n for n >= 1, because
  b_{n} <= b_{n+1} <= a_{n+1} <= a_n (AM-GM). The script runs 14 AGM steps in interval
  arithmetic and takes the hull of the final intervals for a_14 and b_14. This hull contains
  the AGM of every pair of positive inputs in the input intervals, in particular the exact one.

The resulting interval for omega_1 has width at most 6.5e-55 (column "omega1 width"; the
largest is 6.42e-55, for 9585c1).

*Enclosure of x.* Let x = D L(E,1)/Omega_E = D · 2 S(1)/(k omega_1). The script evaluates this
in interval arithmetic on the enclosures of Step 2 and above, obtaining an interval I_x ∋ x.
It sets m = nearest integer to the midpoint of I_x, and reports maxdev = max |endpoint - m|.
vn_iv.out gives, for all 14 curves:

* maxdev <= 9.6e-52 (the largest is 9.572e-52, for 9585c1; all others are <= 8e-56). So
  I_x ⊂ (m - 1/2, m + 1/2) rigorously (column ok = True for all 14).
* m = 32, 32, 128, 16, 48, 32, 224, 96, 128, 64, 224, 128, 16, 32, in the order of the Table.

By Step 4, x is an integer. The only integer in (m - 1/2, m + 1/2) is m. So x = m exactly, and

  L(E,1)/Omega_E = m/D.

Since m >= 16 > 0 and Omega_E > 0, L(E,1) = m Omega_E/D > 0. In particular L(E,1) ≠ 0, so
r_an(E) = 0.

### Step 6 (Tamagawa numbers, torsion and the valuation)

ellglobalred(E)[3] = prod_l c_l(E) (Tate's algorithm, exact), and elltors(E) gives
#E(Q)_tors (exact). With the rational number m/D of Step 5,

  sha_an(E) = (L(E,1)/Omega_E) · #E(Q)_tors^2 / prod_l c_l(E) = (m/D) · #tors^2 / prod c_l.

vn_iv.py computes this from the certified m and the exported exact data: sha = 16 for all 14
curves ("ALL True"). an_exact.gp checks ord_2(L(E,1)/Omega_E) = 4 + ord_2(prod c_l) -
2 ord_2(#tors) on the same rational numbers (column ok = 1). The Table repeats both checks
by hand.

**Table** (rational value of L/Omega = m/D from Step 5; L(E,1) = midpoint of the certified
interval, 12 digits, for information):

| E0 | N | k | g | a_max | D | m | L(E0,1)/Omega_E0 | prod c_l | #tors | sha_an | ord_2(L/Omega) | 4 + ord_2(c) - 2 ord_2(tors) | L(E0,1) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5117c1 | 5117 | 1 | 1 | 1 | 1 | 32 | 32 | 2 | 1 | 16 | 5 | 5 | 5.69733336844 |
| 5302j1 | 5302 | 2 | 1 | 1 | 2 | 32 | 16 | 1 | 1 | 16 | 4 | 4 | 7.11846272283 |
| 5335a1 | 5335 | 2 | 2 | 2 | 8 | 128 | 16 | 4 | 2 | 16 | 4 | 4 | 1.51136479860 |
| 5854a1 | 5854 | 1 | 1 | 1 | 1 | 16 | 16 | 1 | 1 | 16 | 4 | 4 | 5.57930916537 |
| 6124a1 | 6124 | 1 | 1 | 1 | 1 | 48 | 48 | 3 | 1 | 16 | 4 | 4 | 2.08821909548 |
| 6358f1 | 6358 | 1 | 1 | 1 | 1 | 32 | 32 | 2 | 1 | 16 | 5 | 5 | 2.40183813469 |
| 8092j1 | 8092 | 2 | 1 | 1 | 2 | 224 | 112 | 7 | 1 | 16 | 4 | 4 | 5.61800687930 |
| 8954e1 | 8954 | 1 | 1 | 1 | 1 | 96 | 96 | 6 | 1 | 16 | 5 | 5 | 7.18091484087 |
| 9024bd1 | 9024 | 1 | 2 | 2 | 4 | 128 | 32 | 8 | 2 | 16 | 5 | 5 | 2.06266807118 |
| 9266a1 | 9266 | 2 | 2 | 2 | 8 | 64 | 8 | 2 | 2 | 16 | 3 | 3 | 0.660438411096 |
| 9386j1 | 9386 | 1 | 1 | 1 | 1 | 224 | 224 | 14 | 1 | 16 | 5 | 5 | 6.84328392205 |
| 9585c1 | 9585 | 2 | 1 | 1 | 2 | 128 | 64 | 4 | 1 | 16 | 6 | 6 | 5.99010115923 |
| 9747d1 | 9747 | 1 | 1 | 1 | 1 | 16 | 16 | 1 | 1 | 16 | 4 | 4 | 8.02322353724 |
| 9882g1 | 9882 | 2 | 1 | 1 | 2 | 32 | 16 | 1 | 1 | 16 | 4 | 4 | 3.38732748105 |

So for all 14 curves, r_an(E0) = 0, ord_2(L(E0,1)/Omega_E0) = 4 + ord_2(prod_l c_l(E0)) -
2 ord_2(#E0(Q)_tors), and sha_an(E0) = 16, so ord_2(sha_an(E0)) = 4. ∎

## What is certified, and what is assumed

* Exact (integer/rational arithmetic): the a_n, N, minimality, g, k, class sizes, Tamagawa
  product, torsion, D, and the isogeny facts of Step 4(c) (velu_exact.out).
* Certified by interval arithmetic (vn_iv.out): S(6/5) - S(5/6) ≠ 0 (|·| >= 9.46e-3), hence
  epsilon = -1; the truncation tails (<= 2.4e-157, closed form); the real roots of the cubic
  (interval Newton); omega_1 (AGM hull, width <= 6.5e-55); and I_x ⊂ (m - 1/2, m + 1/2) with
  |x - m| <= 9.6e-52.
* Mathematical inputs proved here: |a_n/n| <= d(n) <= 2 sqrt n (RAT0 Step 1 and the divisor
  pairing above), the tail inequality, the identification of the script's Delta < 0 formula
  with Cremona's, the AGM hull, and Omega_E = k omega_1.
* Assumed: correctness of the PARI exact routines (P) and of mpmath's interval arithmetic (IV),
  and the cited results (H), (FE), (AGM), (MC), (F). (MC) is a published theorem whose proof is
  a reported computation without certified error bounds (see (MC) above).

## Cross-checks (not used in the proof)

* **Floating point.** an_exact.out (PARI floating point at 60 and 100 digits) gives the same m
  for all 14 curves, and its L(E,1) and omega_1 agree with the midpoints of the certified
  intervals (vn_iv.out) to at least 28 significant digits.
* **Exact plus modular symbols.** bsd-research/data/modsym/c_0.csv, c_1.csv and c_2.csv hold
  mseval(M, x, [0, oo]) for x from msfromell(E0, 1), one class per call (never the vector form,
  K1). PARI normalises x by x^+ Omega^+ with Omega^+ = E.omega[1]. With the path convention used
  there the value is -L(E0,1)/omega_1 (for example 11a1 gives -1/5).
  * The recorded values are -32 (5117c), -32 (5302j), -32 (5335a), -16 (5854a), -48 (6124a),
    -32 (6358f), -224 (8092j), -96 (8954e), -32 (9024bd), -16 (9266a), -224 (9386j) and
    -128 (9585c).
  * Step 5 gives L/omega_1 = k · (L/Omega): 32, 32, 32, 16, 48, 32, 224, 96, 32, 16, 224, 128.
    These agree in all 12 cases.
  * For 9747d and 9882g, msfromell overflowed the stack in the recorded runs. For 9747d the F_l
    kernel run (k_r0_*.csv) records a nonzero symbol mod 2^61 - 1, consistent with
    L(E0,1) ≠ 0.
* **lfun.** bsd-research/data/bsd_verification.csv gives sha_an = 16.000... to 38 digits for all
  14 curves (sha_err <= 1.41e-37), with the same tamagawa_prod and torsion.
* **Lattice.** vn_lattice.gp (floating point) finds that 2 omega_1, 2 omega_2 of the minimal
  model of the other curve of each two-curve class have integer coordinates in a basis of
  Lambda_E, consistent with a = 2 in Step 4(c).

## Remarks

* **Optimality of X1 is not assumed.** Step 4(c) covers both possible optimal curves in the
  three two-curve classes. For the other 11 classes the class has one curve, so E0 is optimal.
* **No other ledger step is used** besides BSD.R01.FORM.RAT0 and BSD.MOD (through it).

## Citations (BibTeX keys)

* cremona1997: Section 2.1 (2.1.1, representation of integral homology by modular symbols),
  Section 2.8 (formula (2.8.5)), Section 2.13 (W_N-eigenvalue relation and the series for
  L(f,1)), read in the author's online edition, chapter2.pdf; Section 3.7 "The period lattice",
  formula (3.7.1) (p. 97) and the paragraph on curves over R (p. 98), read in chapter3.pdf.
* agasheribetstein2006: Section 1 and Section 2 (definition of the optimal quotient and of
  c_E), Theorem 2.6 (Cremona: c_E = 1 for optimal E with N <= 130000), proved in the Appendix by
  J. Cremona, Section 5 "Verifying that c = 1": Proposition 5.1 (reduction to the
  lattice-closeness condition (*)) and Theorem 5.2 (N < 60000; a reported numerical
  verification of (*) without certified error bounds). Read in the authors' online version,
  node2 and node13.
* pari2026: PARI/GP 2.19.1 documented functions listed in (P).
* faltings1983: as used in BSD.R01.FORM.RAT0, Step 6.
* mpmath 1.3.0 (software, interval context mpmath.iv), as in (IV).
