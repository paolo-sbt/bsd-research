# Track B, target (d): two-prime modular-symbol sums on rank-2 curves

Status: numerical test of a conjecture. Nothing in this file is proved. Labels as in
`research/TRACK_B.md`: KNOWN-CONJECTURE-TEST (D0, D1), CONJECTURE (D2, D2*).
Scripts: `experiments/s16_b_d/`. Data: `data/s16_b_d/`. All arithmetic is exact (rational
numbers reduced modulo q); there is no floating-point step in any tested identity (the only
real-number computation is the check of the basis against the tabulated regulator).

## 1. Setting and normalisations

- E: an elliptic curve over Q of rank 2, curve number 1 of its isogeny class in
  `data/external/ecdata/allbsd.*` (the optimal curve in that table's convention), given by the
  minimal a-invariants of the table; N its conductor; Tam = product of the Tamagawa numbers,
  tors = #E(Q)_tors, Sha_an = the analytic order of Sha (columns 7, 6, 11 of the table).
- Basis: P_1, P_2 from `ellrank`, saturated with `ellsaturation(E,G,200)`, accepted only if
  det(height matrix) agrees with the tabulated regulator to relative error < 10^-10
  (observed errors: below 10^-14).
- Modular symbol: `[M,xpm] = msfromell(E,1)`; mu(a/m) := `mseval(M,xpm,[a/m,oo])`, the plus
  symbol of the path from a/m to infinity, a rational number, even in a. Its normalisation
  by a real period is PARI's; D0, D1, D2 are insensitive to a rescaling of mu by a q-unit, D2*
  is not (see Section 3).
- q: an odd prime, here q in {5, 7, 11, 13}. Hypotheses H(E,q): q does not divide
  N * tors * Tam * Sha_an, and the mod-q representation is surjective. Surjectivity is
  verified by a sufficient test on Frobenius elements at primes l < 3000 not dividing qN:
  (i) some a_l != 0 mod q with a_l^2 - 4l a nonzero square mod q, (ii) some a_l != 0 mod q with
  a_l^2 - 4l a non-square mod q, (iii) some u = a_l^2/l mod q outside {0, 1, 2, 4} and not a
  root of x^2 - 3x + 1. In the dossier this three-item criterion is recorded for q = 13 only
  (zywina2015surj: Proposition 6.3(ii), quoting Serre); for q = 5, 7, 11 it is used here as
  the same group-theoretic test and is NOT covered by a dossier statement (literature gap,
  listed in Section 7). A pair (E,q) for which the test does not succeed is treated as a
  control, not as part of the main sample.
- Admissible primes for (E,q): primes l not dividing N with l = 1 mod q and q exactly dividing
  n_l := #E(F_l). For such l: g_l := `znprimroot(l)`, log_l(a) := the discrete logarithm of a
  in base g_l, reduced modulo q; T_l := a generator of the cyclic group E(F_l)[q] (the script
  takes (order of g)/q times the first generator returned by `ellgenerators`);
  phi_l(P) := the discrete logarithm in base T_l of (n_l/q) * (P mod l), in Z/q (0 if P reduces
  to the origin).
- For admissible l_1 != l_2, M = l_1 l_2:
  delta(l_1,l_2) := sum over 1 <= a < M/2, gcd(a,M) = 1 of mu(a/M) log_{l_1}(a) log_{l_2}(a), in Z/q;
  det(l_1,l_2) := phi_{l_1}(P_1) phi_{l_2}(P_2) - phi_{l_1}(P_2) phi_{l_2}(P_1), in Z/q;
  Delta(l_1,l_2) := delta(l_1,l_2) / det(l_1,l_2)^2 when det != 0.
  The rational sum is reduced modulo q only at the end; an item is discarded (status `den`) if
  a denominator is divisible by q (this never happened).

## 2. Statements

- **D0. KNOWN-CONJECTURE-TEST (order of vanishing at prime level).** For every admissible l:
  sum over 1 <= a <= (l-1)/2 of mu(a/l) log_l(a) = 0 in Z/q.
- **D1. KNOWN-CONJECTURE-TEST (vanishing criterion).** Under H(E,q), for admissible
  l_1 != l_2: delta(l_1,l_2) = 0 if and only if det(l_1,l_2) = 0.
- **D2. CONJECTURE.** Under H(E,q) there are c in F_q^* (depending on E, q) and
  lambda(l) in F_q^* (depending on E, q, l, g_l, T_l) such that for all admissible pairs
  delta(l_1,l_2) = c * lambda(l_1) * lambda(l_2) * det(l_1,l_2)^2 in F_q.
  Parameter-free form (the tested form): for any four admissible primes whose six
  determinants are nonzero, Delta_12 Delta_34 = Delta_13 Delta_24 = Delta_14 Delta_23 in F_q^*.
  The identity is invariant under every choice: g_l -> g_l^u multiplies delta(l,l') by u^-1,
  T_l -> v T_l multiplies det(l,l') by v^-1, a change of basis multiplies every det by the same
  unit; each index occurs once in each of the three products.
- **D2*. CONJECTURE (explicit form; found during this step, see Section 3).** Let
  t(T_l) in F_q^* be defined by <T_l,T_l>^((l-1)/q) = g_l^(t(T_l) (l-1)/q), where <,> is the Tate
  pairing E(F_l)[q] x E(F_l)/q -> F_l^*/(F_l^*)^q as computed by `elltatepairing` (self-pairing
  evaluated as <T,T+R>/<T,R> for a random R), and let comp in {1, 2} be the number of connected
  components of E(R). Under H(E,q), for all admissible pairs,
  delta(l_1,l_2) = - (comp/2) * (Sha_an * Tam / tors^2) * [t(T_{l_1}) / (n_{l_1}/q)] * [t(T_{l_2}) / (n_{l_2}/q)] * det(l_1,l_2)^2 in F_q.
  Both sides are independent of the choices of g_l and T_l (T -> vT multiplies t by v^2 and
  phi by v^-1; g -> g^u multiplies t and log_l by u^-1) and of the basis. D2* implies D1 and
  D2 with lambda(l) = t(T_l)/(n_l/q) and c = -(comp/2) Sha_an Tam/tors^2; unlike D2 it has no
  free parameter, so every pair with det != 0 is one test with chance probability 1/q.
  The sign and the factor comp/2 are tied to the conventions of PARI for `msfromell`,
  `elltatepairing`, `elllog` (with the symbol normalised by one half of the integral of the
  Neron differential over E(R), the factor comp/2 would be 1; this remark is a normalisation
  bookkeeping, not a tested statement).

## 3. How D2* was found (heuristic, not a proof)

The sum delta(l_1,l_2) is the mixed second-order coefficient (in the directions log_{l_1},
log_{l_2}) of the element theta_M = sum mu(a/M)[a] of level M = l_1 l_2. The restated
conjecture of Mazur and Tate at squarefree level S (mazurtate1987: secondary source B,
Conjecture 2.4) predicts that the image of theta_S in I^2/I^3 is, for rank 2, a constant
times #Sha times the determinant of the 2 x 2 matrix of the tame height pairing <P_i,P_j>_S
with values in I_S/I_S^2. If the component at l of that pairing, reduced modulo q, has the
rank-one shape h_l(P,Q) = lambda(l) phi_l(P) phi_l(Q) (it must factor through
E(F_l)/q, which is cyclic of order q for admissible l), then the coefficient of the mixed
term of the determinant is lambda(l_1) lambda(l_2) det(l_1,l_2)^2: this is D2. Guessing that
h_l is the Tate pairing of (n_l/q)P with P gives lambda(l) = t(T_l)/(n_l/q): this is D2*.
The exponent of n_l/q and the constant were then fixed on the 8 items (E,q) with N < 600
(search over lambda = t * (n_l/q)^-a * ((l-1)/q)^-b, -2 <= a, b <= 2: only (a,b) = (1,0) makes
Delta/(lambda lambda) constant in every item; `experiments/s16_b_d/d3_explore.py`), frozen,
and tested on all other classes. None of the steps of this paragraph is proved here, and the
shape of the tame height is not taken from a dossier file.

## 4. What is new, and what is not

- In the dossier: the order statement (D0-type) and the leading-term conjecture of
  Mazur-Tate in the abstract form "leading term = constant * Sha * regulator of the tame
  height pairing * local factors" (mazurtate1987, restatements only, primary text NOT
  accessed, the local factor J_S lost in the secondary text); numerical work at prime level
  and for the order of vanishing (Llerena-Cordova as quoted there; Portillo-Bobadilla cited,
  not read); Darmon's refined conjecture for Heegner points (darmon_refined: Conjecture 3.3,
  not a statement about modular symbols over Q in rank 2).
- NOT in the dossier (explicitly): any formula for the tame height pairing at a prime l in
  terms of phi_l or the Tate pairing; any statement about the VALUE of the two-prime sums
  delta(l_1,l_2) in rank 2; any file on Kolyvagin systems, on Kurihara's numbers built from
  modular symbols, or on results of Kurihara, C.-H. Kim, Ota, Burns-Kurihara-Sano type. The
  dossier contains no file with the words Kurihara or "Kolyvagin system" (checked by grep).
  D1 is expected to be covered by that literature under hypotheses; this is an expectation,
  not a citation.
- Honest novelty statement. D2 and D2* are, by Section 3, what one expects from the
  Mazur-Tate conjecture at level l_1 l_2 once the tame height is made explicit modulo q; so
  they are probably not new mathematics but an explicit, parameter-free, cheaply testable
  special case, and the systematic rank-2 test below is, to our knowledge within the dossier,
  new. Whether the explicit formula D2* (with its constant) is printed in the primary texts
  is NOT known here: the status "new" is provisional until the literature request of
  `research/TRACK_B.md` (target (d)) is answered.

## 5. Method

- `experiments/s16_b_d/d2_test.gp` (one gp process, one thread, exact arithmetic). For each
  class and each q: flags of H(E,q); admissible primes below 3000; the first k <= 6 of them,
  k maximal with l_(k-1) l_(k) <= 10^6 and sum over the pairs of l_i l_j <= 1.5 * 10^6 (cost
  bound fixed before the run); if k < 4 the pair (E,q) is dropped; then D0 for each prime,
  delta and det for each of the k(k-1)/2 pairs, every quadruple identity, and the
  solvability over Z/(q-1) of log Delta_ij = gamma + x_i + x_j on the graph of pairs with
  det != 0 (this is D2 itself; on a complete graph it is equivalent to the quadruple
  identities). The chance probability of an item is (size of the image of the linear map
  (gamma,x) -> (gamma + x_i + x_j)) / (q-1)^(number of pairs with det != 0), computed from the
  Smith normal form; for k primes with all determinants nonzero this is (q-1)^-(k(k-3)/2).
- `experiments/s16_b_d/analyse.py` recomputes everything from the printed residues
  (determinants, D1, Delta, quadruples, model solvability by an independent propagation
  algorithm) and compares with the flags of the gp script; it also tests D2* outside the
  calibration range N < 600 and runs a scrambling control (Section 6).
- `experiments/s16_b_d/run_range.sh` runs one conductor range; the systematic run was
  submitted as request R40 in 10 conductor ranges.
- Validation done directly before the run: 389a1 (q = 5: primes 41, 61, 131, 211, 251, 271;
  the only vanishing determinant and the only vanishing delta are both at (131,211), as in
  the pilot of `research/TRACK_B.md`; q = 7 with the primes 113, 673, 1429, 2423 and raised
  cost bounds: one quadruple, satisfied), 433a1 (q = 5 and 7), and the classes up to 1324a
  (`data/s16_b_d/validate_*.txt`).
