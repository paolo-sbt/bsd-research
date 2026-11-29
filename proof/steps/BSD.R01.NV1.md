# BSD.R01.NV1: auxiliary imaginary quadratic field in analytic rank one

Method: non-vanishing of twisted central values (Waldspurger; Friedberg-Hoffstein), applied
through a precise published theorem plus a root-number computation.

## Statement

Let E/Q be an elliptic curve of conductor N with r_an(E) = ord_{s=1} L(E,s) = 1. Then there is
a fundamental discriminant D < 0 such that

1. (D, 2N) = 1, and D is congruent to a square modulo 4N (in fact D = 1 mod 8 and D is a square
   in Q_p for every prime p | N);
2. L(E^D, 1) != 0.

Consequently, for K = Q(sqrt D): every prime p | N splits in K, and ord_{s=1} L(E/K, s) = 1.

Conventions. f = sum a_n q^n is the weight-2 newform of level N attached to E (BSD.MOD). For a
fundamental discriminant D with (D, N) = 1, chi_D is the Kronecker character of Q(sqrt D), and
L(E^D, s) := L(f_D, s) = sum chi_D(n) a_n n^{-s}, where f_D = sum chi_D(n) a_n q^n. (This is the
twisted series L(f, chi_D, s) used by Gross-Zagier; it is the Hasse-Weil L-function of the
quadratic twist E^D, and L(E/K, s) = L(E, s) L(E^D, s), exactly as in the parent step
BSD.R01.RANK.) For a newform g of weight 2, w(g) in {+1, -1} denotes the sign of its functional
equation Lambda(g, s) = w(g) Lambda(g, 2 - s), Lambda(g, s) = (sqrt(M)/(2 pi))^s Gamma(s) L(g, s),
M the level of g; w(E) := w(f).

## Cited results

(A) BSD.MOD (PROVEN step; source bcdt2001): E is modular, L(E, s) = L(f, s) is entire with the
functional equation above, and (-1)^{r_an(E)} = w(E).

(B) [friedberghoffstein1995, Theorem B], in the form restated as [suzukiwakatsuki2026,
Theorem 1.5] (arXiv:2005.02017v2, Section 1): Let F be a number field. Fix a finite set S of
places of F and a quadratic character chi_0 of A_F^x/F^x, and let Psi(S; chi_0) be the set of
quadratic characters chi of A_F^x/F^x with chi_v = chi_{0,v} for all v in S. Let pi' be an
irreducible cuspidal automorphic representation of GL_2(A_F) which is self-dual. If
epsilon(1/2, pi' (x) chi) = 1 for some chi in Psi(S; chi_0), then there are infinitely many chi
in Psi(S; chi_0) with L(1/2, pi' (x) chi) != 0.
Verification status: the theorem label and wording come from the published restatement; the
zbMATH review of the original (Zbl 0847.11026) agrees in substance (local components of chi
prescribed at finitely many places; self-dual case). The original full text was not opened.
Independent corroboration: [waldspurger1991] (Zbl 0724.11026; cited as Theorem 4 by
suzukiwakatsuki2026): if epsilon(pi, 1/2) = 1 for cuspidal pi on PGL_2, there are infinitely
many quadratic chi with specified behaviour at finitely many places and L(pi (x) chi, 1/2) != 0.

(C) [iwaniekowalski2004, Proposition 14.20] (twist of a primitive form by a primitive character
chi of modulus r prime to the level N: f (x) chi is primitive of level N r^2, and its Fricke
pseudo-eigenvalue is eta(f (x) chi) = psi(r) chi(N) tau(chi)^2 r^{-1} eta(f), psi the nebentypus;
the sign of the functional equation in weight k is i^k eta). For psi trivial and chi = chi_D
real primitive, tau(chi_D)^2 = chi_D(-1) |D|, which gives

    (C')  for D fundamental with (D, N) = 1: f_D is a newform of level N D^2 and
          w(f_D) = chi_D(-N) w(f).

Verification status: the book was not opened. (C') is used in exactly this form, with this
citation, in [petrowyoung2019, Section 8.1] ("eta(f (x) chi_q) = chi_q(-r) eta_r(f)" for real
chi_q of modulus prime to the level r), and stated for elliptic curves in
[radziwillsound2015, Section 1]: for (d, N) = 1, E_d has conductor N d^2 and root number
epsilon_E chi_d(-N). The small computation in item (E) below agrees with (C') in every case
tested.

(D) Standard dictionary between newforms and automorphic representations
([jacquetlanglands1970], [casselman1973]; theorem numbers not checked). For a weight-2
newform g of level M with trivial character there is an irreducible cuspidal automorphic
representation pi_g of GL_2(A_Q) with trivial central character, such that the finite part of
its standard L-function is L(s, pi_g) = L(g, s + 1/2), its archimedean factor is
Gamma_C(s + 1/2) = 2 (2 pi)^{-(s+1/2)} Gamma(s + 1/2), and the completed L-function satisfies
Lambda(s, pi_g) = epsilon(1/2, pi_g) C^{1/2 - s} Lambda(1 - s, pi_g~) with C > 0. A cuspidal
representation of GL_2 with trivial central character is self-dual (pi~ = pi (x) omega^{-1}).
For a quadratic idele class character chi corresponding to chi_D with (D, M) = 1,
pi_g (x) chi = pi_{g_D} (both cuspidal with the same Hecke eigenvalues chi_D(p) a_p(g) at
p not dividing MD; strong multiplicity one).

(E) Class field theory for Q: nontrivial quadratic characters of A_Q^x/Q^x correspond
bijectively to fundamental discriminants D (quadratic fields Q(sqrt D)); chi_v is trivial iff v
splits in Q(sqrt D); chi_infinity = sign iff D < 0; for p not dividing D the Dirichlet character
satisfies chi_D(p) = chi_p(p) (= 1 if p splits); chi_D(-1) = sign(D).

Dirichlet's theorem on primes in arithmetic progressions; Hensel's lemma.

## Proof

Step 1 (w(E) = -1). By (A), w(E) = (-1)^{r_an(E)} = -1.

Step 2 (the local conditions). Let S = {infinity, 2} together with the primes dividing N. Let
M_0 = 8 * prod_{p | N, p odd} p. By Dirichlet's theorem choose a prime q = -1 (mod M_0); then
q does not divide 2N. Put D_0 = -q. Then D_0 = 1 (mod 8), so D_0 is squarefree and = 1 mod 4,
hence a fundamental discriminant, and D_0 is a square in Q_2 (a 2-adic unit = 1 mod 8). For odd
p | N, D_0 = 1 (mod p), so D_0 is a square in Q_p by Hensel's lemma. Let chi_0 be the quadratic
idele class character of Q(sqrt D_0)/Q. By (E): chi_{0,infinity} = sign (D_0 < 0) and
chi_{0,p} = 1 for every p | 2N (p splits in Q(sqrt D_0)).

Step 3 (every chi in Psi(S; chi_0) corresponds to an admissible D). Let chi in Psi(S; chi_0).
Since chi_infinity = sign is nontrivial, chi is nontrivial, so chi corresponds to a
fundamental discriminant D by (E). Then D < 0 (chi_infinity = sign), and for p | 2N, chi_p = 1,
so p splits in Q(sqrt D): p does not divide D and D is a square in Q_p. Hence (D, 2N) = 1; D is
odd and a square in Q_2, i.e. D = 1 (mod 8). Write N = prod p^{e_p}. For odd p | N, D is a
p-adic unit square, so D = x_p^2 (mod p^{e_p}); since D is a square in Z_2,
D = x_2^2 (mod 2^{e_2 + 2}). By the Chinese remainder theorem D is a square modulo
4N = 2^{e_2 + 2} prod_{p odd} p^{e_p}. So D satisfies condition 1, and also chi_D(p) = 1 for all
p | N and chi_D(-1) = -1 by (E).

Step 4 (root number of the twists in Psi(S; chi_0)). Let chi in Psi(S; chi_0), with D as in
Step 3. By (C'), w(f_D) = chi_D(-N) w(f) = chi_D(-1) prod_{p | N} chi_D(p)^{e_p} w(E)
= (-1)(1)(-1) = +1.
Now identify w(f_D) with epsilon(1/2, pi_f (x) chi). By (D), pi_f (x) chi = pi_{f_D}, and
Lambda(s, pi_{f_D}) = Gamma_C(s + 1/2) L(f_D, s + 1/2) = 2 (N D^2)^{-(s+1/2)/2}
* Lambda(f_D, s + 1/2), with pi_{f_D} self-dual. Combining the automorphic functional equation
with Lambda(f_D, u) = w(f_D) Lambda(f_D, 2 - u) gives, for all s,
    epsilon(1/2, pi_{f_D}) C^{1/2 - s} = w(f_D) (N D^2)^{1/2 - s}
wherever Lambda(1 - s, pi_{f_D}) != 0. For real s large, L(f_D, s + 1/2) != 0 (absolutely
convergent Euler product), so Lambda(s, pi_{f_D}) != 0 and, by the functional equation,
Lambda(1 - s, pi_{f_D}) != 0. The identity on a half-line forces C = N D^2 and
epsilon(1/2, pi_f (x) chi) = w(f_D) = +1. In particular the hypothesis of (B) holds (take chi =
chi_0, which lies in Psi(S; chi_0)).

Step 5 (apply (B)). Take F = Q, pi' = pi_f: irreducible cuspidal with trivial central character,
hence self-dual by (D). By (B) and Step 4 there are infinitely many chi in Psi(S; chi_0) with
L(1/2, pi_f (x) chi) != 0. Fix one, and let D be its discriminant (Step 3). By (D),
L(1/2, pi_f (x) chi) = L(1/2, pi_{f_D}) = L(f_D, 1) = L(E^D, 1). Hence L(E^D, 1) != 0.

Robustness of Step 5 to the normalisation of L in (B). If L(1/2, pi' (x) chi) in (B) denotes a
partial L-function (Euler factors at S removed) or the completed L-function, the conclusion is
the same, because every omitted factor is finite and non-zero at the centre: the archimedean
factor is Gamma_C(1) = 1/pi; at p not dividing ND the factor of L(f_D, s) at s = 1 is
(1 - chi_D(p) a_p p^{-1} + p^{-1})^{-1}, and 1 - |a_p|/p + 1/p >= (1 - p^{-1/2})^2 > 0 by the
Hasse bound |a_p| <= 2 sqrt p; at p | N it is (1 - chi_D(p) a_p p^{-1})^{-1} with a_p in
{0, 1, -1}; at p | D it is 1. Likewise, if the original Theorem B requires S to contain the
archimedean places, the places above 2 and the places where pi' ramifies, our S does.

Step 6 (conclusion). D < 0 is a fundamental discriminant with (D, 2N) = 1 and D a square modulo
4N (Step 3), and L(E^D, 1) != 0 (Step 5). Every p | N splits in K = Q(sqrt D) (Step 3). Since
L(E/K, s) = L(E, s) L(E^D, s) with both factors entire,
ord_{s=1} L(E/K, s) = r_an(E) + ord_{s=1} L(E^D, s) = 1 + 0 = 1. QED.

## Gaps and verification notes (explicit)

- (B) is used as stated in the published restatement suzukiwakatsuki2026, Theorem 1.5, which
  identifies it as [FH95, Theorem B]; the original paper was not opened. The deduction above
  only needs the weakest reading (S may be required to contain infinity, 2 and the ramified
  places; L may be partial or complete).
- (C') is taken from iwaniekowalski2004, Proposition 14.20, through its use in
  petrowyoung2019, Section 8.1, and the statement in radziwillsound2015, Section 1; the book
  was not opened.
- (D) and (E) are standard facts cited without theorem numbers (not checked).
- No computation is part of the proof.

## Sanity computation (not part of the proof)

bsd-research-ops/ledger/aux/BSD.R01.NV1/check_twists.gp (PARI/GP, seconds; output in
bsd-research-ops/ledger/aux/BSD.R01.NV1/check_twists.out): for 13 curves of root number -1
(conductors 37 to 101 and 5077), every negative fundamental D with |D| <= 200, (D, 2N) = 1 and
D a square mod 4N has ellrootno(E^D) = kronecker(D, -N) * ellrootno(E) = +1 (0 mismatches), and
a D with analytic rank 0 for E^D is found for each curve (e.g. D = -3 for 37a1). These checks
use floating-point L-values and are evidence only.
