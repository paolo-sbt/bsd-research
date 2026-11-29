# BSD.R2.RAT.POSDEF — Positivity of the real period and of the regulator

Method: the Neron-Tate height is a quadratic form vanishing exactly on torsion; together with
Northcott finiteness (points of bounded height) and an elementary lattice argument this gives
positive definiteness of the height pairing on E(Q) tensor R. The positivity of Omega_E is
proved directly from its definition as the integral of |omega| over E(R).

## Statement

**Theorem.** Let E/Q be an elliptic curve.
(1) Omega_E := int_{E(R)} |omega|, with omega a Neron differential of E, is a real number with
Omega_E > 0.
(2) Suppose E(Q) has rank r >= 1, and let P_1, ..., P_r in E(Q) be points whose images form a
Z-basis of E(Q)/E(Q)_tors. Then Reg(E/Q) := det(<P_i,P_j>)_{1<=i,j<=r} > 0, where <,> is the
Neron-Tate pairing.

Normalisation. We use the canonical height hhat of [silverman2009, Section VIII.9] and the
pairing <P,Q> = hhat(P+Q) - hhat(P) - hhat(Q). If the regulator is written with a pairing
c<,> for a constant c > 0 (any other normalisation of the canonical height or of the pairing
in use is of this form), its Gram determinant is c^r det(<P_i,P_j>), so (2) holds for it as
well. Likewise (1) holds for omega replaced by any c*omega with c in R^x, since
int |c omega| = |c| int |omega|.

## Hypotheses and dependencies

No ledger dependencies. Cited results (all from [silverman2009]):

- (C1) [silverman2009, Theorem VIII.9.3 (Neron, Tate)], for E over a number field K and all
  P, Q in E(Kbar):
  (a) parallelogram law hhat(P+Q) + hhat(P-Q) = 2 hhat(P) + 2 hhat(Q);
  (c) the pairing <P,Q> = hhat(P+Q) - hhat(P) - hhat(Q) is bilinear;
  (d) hhat(P) >= 0, and hhat(P) = 0 if and only if P is a torsion point;
  (e) for an even function f in K(E), hhat = (1/deg f) h_f + O(1), where
  h_f(P) = h(f(P)) with h the absolute logarithmic height on P^1, and the O(1) depends on E
  and f.
  Locator check: the book was not re-read. Parts (c), (d) with this numbering are quoted in
  course notes on Silverman's Chapter VIII (math.hkust.edu.hk, Math 6170 notes, "April 29"),
  part (e) with this numbering and this wording is quoted as [Silverman 2009, Section VIII.9,
  Theorem 9.3(e)] in Lemma 2.1 of arXiv:2108.10953 (A. Zhao, Heights of rational points on
  Mordell curves). Part (a) is the first part of the same theorem (the parallelogram law);
  it is used only to deduce hhat(O) = 0 and <P,P> = 2 hhat(P).
- (C2) Mordell-Weil: E(Q) is finitely generated [silverman2009, Section VIII.6]. This is
  presupposed by the statement (the rank and the Z-basis are defined through it).
- (C3) Definition of Omega_E: omega is the invariant differential dx/(2y + a1 x + a3) of a
  minimal Weierstrass equation of E over Z (unique up to sign; see [silverman2009,
  Section VIII.8] for minimal equations). Only the fact that it is of the form
  c dx/(2y + a1 x + a3) for a Weierstrass equation with real coefficients and c in R^x is used.

Everything else (Northcott finiteness over Q, the lattice lemma, the analysis of omega on
E(R)) is proved below.

No computation is used.

## Proof of (1): Omega_E > 0

Fix a Weierstrass equation
F(x,y) := y^2 + a1 x y + a3 y - x^3 - a2 x^2 - a4 x - a6 = 0, a_i in R,
for E, and omega = dx/(2y + a1 x + a3) (by (C3) and the normalisation remark it suffices to
treat this omega). Write F_x = a1 y - 3x^2 - 2 a2 x - a4 and F_y = 2y + a1 x + a3, so
omega = dx/F_y.

**Step 1: E(R) is a nonempty compact real-analytic manifold of dimension 1.**
E(R) is the zero set in P^2(R) of the homogenised cubic, hence closed in the compact space
P^2(R), hence compact; it contains O = [0:1:0], so it is nonempty. Its only point on the line
Z = 0 is O (Z = 0 forces X^3 = 0). At an affine real point (x0,y0), nonsingularity of E gives
(F_x, F_y)(x0,y0) != (0,0); by the real-analytic implicit function theorem, near (x0,y0) the
real zero set of F is the graph y = y(x) of a real-analytic function (if F_y(x0,y0) != 0) or
x = x(y) (if F_x(x0,y0) != 0). Near O use the coordinates z = -X/Y, w = -Z/Y on the chart
Y != 0; there the equation becomes G(z,w) = 0 with
G(z,w) = w - z^3 - a1 z w - a2 z^2 w - a3 w^2 - a4 z w^2 - a6 w^3,
and O corresponds to (0,0). Since dG/dw(0,0) = 1 != 0, near (0,0) the real zero set of G is
the graph w = phi(z) of a real-analytic function phi with phi(0) = 0. Thus E(R) is a compact
1-dimensional real-analytic manifold, with local coordinate x, y or z on the charts above.

**Step 2: omega restricts to a nowhere-vanishing real 1-form on E(R).**
Since F(x,y) = 0 on the curve, F_x dx + F_y dy = 0 there, so on the affine part
omega = dx/F_y where F_y != 0 and omega = -dy/F_x where F_x != 0 (these agree where both are
nonzero). On a chart with coordinate x (F_y != 0) we have omega = g(x) dx with
g(x) = 1/F_y(x, y(x)), a real-analytic, real-valued, nowhere-zero function; similarly on a
chart with coordinate y, omega = -dy/F_x(x(y), y). Near O: from G(z, phi(z)) = 0,
phi(z) (1 - a1 z - a2 z^2 - a3 phi(z) - a4 z phi(z) - a6 phi(z)^2) = z^3, and the bracket is 1
at z = 0, so phi(z) = z^3 u(z) with u real-analytic near 0 and u(0) = 1. In particular
w = phi(z) != 0 for small z != 0, and these points are the affine points with x = z/w,
y = -1/w. Then dx = (w dz - z dw)/w^2 and 2y + a1 x + a3 = (-2 + a1 z + a3 w)/w, so
omega = (w dz - z dw) / (w (-2 + a1 z + a3 w)).
With w = z^3 u we get w dz - z dw = z^3 (-2u - z u') dz, hence for small z != 0
omega = g0(z) dz, g0(z) = (2u(z) + z u'(z)) / (u(z) (2 - a1 z - a3 z^3 u(z))).
g0 is real-analytic and real-valued near z = 0 with g0(0) = 2/2 = 1; so omega extends across O
as g0(z) dz, nonvanishing on a neighbourhood of O. Hence, on every chart of a finite atlas
of E(R) built from Step 1 (finite by compactness), omega = g dt with t the chart coordinate
and g continuous, real-valued and nowhere zero.

**Step 3: the integral.** |omega| is the density given on a chart with coordinate t by
|g(t)| dt; it is well defined (|g| transforms by |dt/dt'| under change of coordinates) and
continuous and strictly positive. Choose a finite atlas (U_i, t_i) as in Step 2 with each
t_i(U_i) a bounded interval and |g_i| bounded on it (shrink charts to relatively compact
ones inside larger charts and use compactness), and a continuous partition of unity
rho_i >= 0, sum rho_i = 1, subordinate to it. Then
Omega_E = int_{E(R)} |omega| = sum_i int_{t_i(U_i)} rho_i |g_i| dt
is a finite real number (each integrand is continuous, bounded, on a bounded interval) and
it is > 0: each term is >= 0, and for an index i with rho_i(O) > 0 the integrand rho_i |g_i|
is continuous, >= 0 and > 0 at t_i(O), so that term is > 0. Hence 0 < Omega_E < infinity.
This proves (1).

## Proof of (2): Reg(E/Q) > 0

**Step 4: consequences of (C1).** Taking P = Q = O in (a) gives 2 hhat(O) = 4 hhat(O), so
hhat(O) = 0; taking P = Q gives hhat(2P) = 4 hhat(P). Hence
<P,P> = hhat(2P) - 2 hhat(P) = 2 hhat(P) for all P.
<,> is symmetric (its defining formula is symmetric in P, Q) and bilinear by (c). If T is a
torsion point with nT = O (n >= 1), then n <T,Q> = <nT,Q> = <O,Q> = 0 (bilinearity), so
<T,Q> = 0; hence <,> descends to E(Q)/E(Q)_tors, and det(<P_i,P_j>) depends only on the
images of the P_i.

**Step 5: Northcott finiteness over Q.** Claim: for every real C, the set
{P in E(Q) : hhat(P) <= C} is finite.
Take f = x in Q(E); it is even (x(-P) = x(P)) of degree 2. By (C1)(e) there is C0 with
hhat(P) >= (1/2) h(x(P)) - C0 for all P in E(Q) (with x(O) = [1:0] in P^1). For t in
P^1(Q), write t = [a:b] with a, b coprime integers; then h(t) = log max(|a|,|b|) (the
absolute logarithmic height over Q). So {t in P^1(Q) : h(t) <= B} has at most
(2 e^B + 1)^2 elements, finite. Each t in P^1(Q) is x(P) for at most two P in E(Q): for
t = [1:0] only P = O; for t in Q the equation F(t,y) = 0 is a monic quadratic in y. Hence
{P in E(Q) : hhat(P) <= C} is contained in the finite set {P : h(x(P)) <= 2(C + C0)}.

**Step 6: the quadratic form on Z^r.** Let G = (<P_i,P_j>), a real symmetric r x r matrix,
and q(v) = v^T G v for v in R^r. For x in Z^r put Q_x = sum_i x_i P_i in E(Q). By
bilinearity and Step 4, q(x) = <Q_x,Q_x> = 2 hhat(Q_x). The map x -> Q_x is injective,
indeed x -> image of Q_x in E(Q)/E(Q)_tors is injective because the images of the P_i form a
Z-basis of that free group. Consequently:
(i) for x in Z^r \ {0}, Q_x is not torsion (its image in E(Q)/E(Q)_tors is nonzero), so
q(x) = 2 hhat(Q_x) > 0 by (C1)(d);
(ii) for every C, {x in Z^r : q(x) <= C} injects into {P in E(Q) : hhat(P) <= C/2}, finite
by Step 5.
From (i) and (ii): the set S = {x in Z^r \ {0} : q(x) <= 1} is finite and q > 0 on it, so
delta := min(1, min_{x in S} q(x)) > 0 (delta = 1 if S is empty), and q(x) >= delta for all
x in Z^r \ {0}.

**Step 7 (lattice lemma).** *Let G be a real symmetric r x r matrix, r >= 1, q(v) = v^T G v,
and suppose there is delta > 0 with q(x) >= delta for all x in Z^r \ {0}. Then all
eigenvalues of G are positive; in particular G is positive definite and det G > 0.*

Proof. By the spectral theorem there is an orthonormal basis u_1, ..., u_r of R^r with
G u_k = lambda_k u_k, lambda_k real, and q(v) = sum_k lambda_k (u_k . v)^2. Let
I = {k : lambda_k > 0} and s = #I. Suppose s <= r - 1.
If s = 0, then q(e_1) <= 0 < delta for the first standard basis vector e_1, a contradiction.
If s >= 1, let Lambda = max_k lambda_k > 0 and fix eps > 0 with s Lambda eps^2 < delta. Put
A = 2 sqrt(r)/eps + 1 and fix an integer M > A^(r-1) (M >= 1). Consider the (M+1)^r points
x in {0,1,...,M}^r. For each k in I, |u_k . x| <= |x| <= sqrt(r) M, so
u_k . x lies in [-sqrt(r) M, sqrt(r) M]; divide this interval into N = ceil(2 sqrt(r) M/eps)
consecutive intervals, each of length 2 sqrt(r) M/N <= eps. This gives N^s cells for the
vector (u_k . x)_{k in I}, and N <= 2 sqrt(r) M/eps + 1 <= A M, so
N^s <= A^s M^s <= A^(r-1) M^(r-1) < M^r < (M+1)^r (using A >= 1, M >= 1, s <= r-1).
By the pigeonhole principle there are x != x' in {0,...,M}^r in the same cell; then
d = x - x' is in Z^r \ {0} and |u_k . d| <= eps for every k in I. Hence
q(d) = sum_{k in I} lambda_k (u_k . d)^2 + sum_{k not in I} lambda_k (u_k . d)^2
     <= s Lambda eps^2 + 0 < delta,
contradicting the hypothesis. So s = r, i.e. lambda_k > 0 for all k; then
v^T G v = sum_k lambda_k (u_k . v)^2 > 0 for v != 0, and det G = prod_k lambda_k > 0. QED.

**Step 8: conclusion.** By Step 6 the hypothesis of Step 7 holds for G = (<P_i,P_j>), so
Reg(E/Q) = det G > 0, and <,> extended R-bilinearly to E(Q) tensor R = R P_1 + ... + R P_r is
positive definite. By the normalisation remark the same holds for any positive constant
multiple of <,>. This proves (2).

## Remarks

- (2) is the statement that the Neron-Tate pairing is positive definite on E(Q) tensor R;
  no locator for a direct statement of it in [silverman2009] could be verified, so none is
  cited; Steps 6-7 prove it from (C1)(d),(e).
  Positivity of hhat on nonzero lattice points alone would not suffice (a real quadratic
  form can be positive on Z^r \ {0} without being positive definite, for example
  (x1 - sqrt(2) x2)^2 on Z^2); the finiteness of Step 5 is what yields the uniform lower bound
  delta used in Step 7.
- Nothing in this proof is conditional; no gap remains.
