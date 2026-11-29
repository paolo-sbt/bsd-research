# BSD.R01.FORM.P2.UNIF.CCL36 — Twists of X_0(36) (Cai-Chen-Liu, ranks 0 and 1)

Method: others: Cai-Chen-Liu, Trans. Amer. Math. Soc. 370 (2018) 3721-3743, arXiv:1601.04415 v1,
Theorems 1.2 and 1.3, with the common checks (a)-(d) of the family leaves. Attempt 2: the case
l = 23 mod 24 of Theorem 1.2, which the source omits as "similar", is written out in full (Part R,
with a 2-descent, Part D, and Tamagawa numbers, Part T), and the height normalisation is fixed from
Cai-Shu-Tian (Part H).

Source read: [caichenliu2018] (bsd-research/bib/refs.bib, added after reading). arXiv:1601.04415
v1 TeX source (the only arXiv version) read in full, Sections 1-3. Journal version (AMS PDF,
DOI 10.1090/tran/7053; header: Volume 370, Number 5, May 2018, Pages 3721-3743) read for
Section 1 (pp. 3721-3724), Section 2 (pp. 3724-3732) and Section 3 (pp. 3732-3741) and compared
with v1. Locators below are journal numbers. They coincide with the v1 numbers for Theorems
1.1-1.3 and for every Section 3 result cited (v1 counts thm, lem, prop, cor, defn and remark with
one counter per section; Section 3 of v1 has no active remark, so Lemma 3.1 ... Theorem 3.12 carry
the same numbers). Section 2 numbering differs: the journal rewrites the proof of Lemma 2.1 (new
Lemmas 2.7, 2.9). The journal also adds the displayed "i.e." formula in Theorem 1.2. All
statements and proofs used below are otherwise the same in both versions.

## Statement (ledger wording, verbatim)

Let E36 = X_0(36) (Cremona 36a1, CM by Q(sqrt -3)) and S_36 the set of elliptic curves E/Q
isogenous to one of: (i) the twist named in the conclusion of Cai-Chen-Liu, arXiv:1601.04415 v1,
Theorem 1.3, for M = q_1...q_r > 0 squarefree with q_i inert in Q(sqrt -3) and q_i = 1 mod 4
(expected E36^(M), rank 0); (ii) the twist named in the conclusion of Theorem 1.2 of the same paper,
for l prime with 3 split and 2 unramified in Q(sqrt -l) and M as in (i) with every q_i also inert in
Q(sqrt -l) (rank 1); in each case with exactly the hypotheses of the theorem (where this wording and
the theorem differ, S_36 is the set satisfying both). For every E in S_36 with r_an(E) <= 1 and
N(E) >= 10000: the 2-part of the BSD formula for E, i.e.
ord_2(L^(r)(E,1)/(r! Omega_E Reg(E/Q))) = ord_2(#Sha(E/Q) prod_l c_l / #E(Q)_tors^2) with
r = r_an(E).

## Conventions (the ledger's, as in BSD.R01.FORM.ISO)

* E^(d) (d squarefree, d != 1) is the quadratic twist of E by Q(sqrt d)/Q. This is the source's
  convention ([caichenliu2018, Section 1, p. 3723]: "we write E^(d) for the twist of an elliptic
  curve E/Q by the quadratic extension Q(sqrt d)/Q"; Section 3, p. 3732: "E^(m): y^2 = x^3 + m^3
  the quadratic twist of E by the field Q(sqrt m)").
* omega_E is the invariant differential of a global minimal Weierstrass model; Omega_E =
  int_{E(R)} |omega_E|; c_l(E) = [E(Q_l) : E_0(Q_l)] (= 1 at good l); T(E) = E(Q)_tors; Reg(E) is
  the determinant of the Néron-Tate pairing on E(Q)/T(E) in the BSD normalisation of
  BSD.R01.FORM.ISO (Reg = 1 in rank 0); Lambda(E) = L^(r)(E,1)/r!, r = r_an(E).
* P_2(E) ("the 2-part of the BSD formula holds for E") is the Definition of BSD.R01.FORM.ISO:
  Lambda(E)/(Omega_E Reg(E)) is a non-zero rational number and
  ord_2(Lambda(E)/(Omega_E Reg(E))) = ord_2(#Sha(E)(2) prod_l c_l(E) / #T(E)^2).
  When Sha(E/Q) is finite, ord_2 #Sha(E)(2) = ord_2 #Sha(E/Q) and P_2(E) is the identity of the
  leaf statement.

## Cited results

**[caichenliu2018, Theorem 1.3]** (p. 3724). "Let M = q_1 ... q_r be a positive square-free
integer with prime factors q_i all inert in Q(sqrt -3) and q_i = 1 (mod 4); then
(1) ord_{s=1} L(s,E^(M)) = 0 = rank E^(M)(Q);
(2) #Sha(E^(M)/Q) is odd, and the p-part of the full BSD conjecture of E^(-lM) holds for p != 3."
Here E = (X_0(36), [infinity]) with minimal Weierstrass equation y^2 = x^3 + 1 (p. 3732).

**[caichenliu2018, Theorem 1.2]** (p. 3723). "Let l be a prime such that 3 is split in
Q(sqrt -l) and 2 is unramified in Q(sqrt -l). Let M = q_1 ... q_r be a positive square-free integer
with prime factors q_i all inert in Q(sqrt -3), q_i = 1 (mod 4) and q_i inert in Q(sqrt -l). Then
(1) ord_{s=1} L(s,E^(-lM)) = 1 = rank E^(-lM)(Q);
(2) #Sha(E^(-lM)/Q) is odd, and the p-part of the full BSD conjecture of E^(-lM) holds for
p not dividing 3lM, i.e., [display]."
The display (journal only; v1 has no display) reads
ord_p( L'(E^(-lM)) / (Omega(E^(-lM)) Reg(E^(-lM))) ) =
ord_p( #Sha(E^(-lM)) / (prod_{q < infinity} c_q(E^(-lM)) (#E^(-lM)(Q)_tor)^2) ),
with the Tamagawa product in the denominator; this is a misprint, see Check (a)(iv) below.

Source normalisations: L(s,E) is the Hasse-Weil L-function of E (that of the newform phi of level
36, Section 1); "L^alg(s,E) = L(s,E)/Omega(E), where for any elliptic curve A over Q, Omega(A) is
the real period for the Neron differential of A" (p. 3736); in the proof of Theorem 1.2 (p. 3741)
R(-lM) = h^(P_{-lM}) for a generator P_{-lM} of A^(-lM)(Q)/A^(-lM)(Q)_tor and
L'^alg(s,A^(-lM)) = L'(s,A^(-lM))/(R(-lM) Omega(A^(-lM))), where A: y^2 = x^3 - 27 is
3-isogenous to E (p. 3738).

Ledger steps used: BSD.R01.FORM.ISO (PROVEN; isogeny transfer of P_2), BSD.R01.FORM.RAT (PROVEN;
Lambda(E)/(Omega_E Reg(E)) is a positive rational number for r_an(E) <= 1), BSD.R01.RANK (PROVEN;
for r_an(E) <= 1, rank E(Q) = r_an(E) and Sha(E/Q) is finite).

## Resolution of the twist named in Theorem 1.3 (E^(-lM) versus E^(M))

Both versions (v1, Theorem 1.3 in the introduction; journal p. 3724) write "the p-part of the full BSD conjecture
of E^(-lM)" in Theorem 1.3 (2). The twist meant is E^(M):
1. l is not bound in Theorem 1.3: its hypotheses involve only M, so "E^(-lM)" names no curve.
2. The introduction says so explicitly: "the part (2) of Theorem 1.2 depends on the similar
   assertion for E^(M), which is the part (2) of Theorem 1.3" (journal p. 3723; v1: "the proof of
   the 2-part of the BSD conjecture for E^(-lM) needs that for E^(M)").
3. "The Proof of Theorem 1.3" (pp. 3737-3738) proves v_2(L^alg(1,E^(M))) = r - 1 (Proposition
   3.5, Lemma 3.7), states the 2-part as an identity for E^(M) and computes the Tamagawa numbers,
   torsion and Sha[2] of E^(M); the p-parts for p not dividing 6 are quoted for E^(M) from
   [Rubin 1991, Theorem 11.1]. Nothing in the proof concerns a curve E^(-lM).
So the family (i) is: the twists E36^(M), M = q_1...q_r > 0 squarefree, every prime q_i inert in
Q(sqrt -3) and q_i = 1 mod 4, i.e. q_i = 5 mod 12 (q inert in Q(sqrt -3) iff q = 2 mod 3; 2 is
excluded by q = 1 mod 4 and 3 ramifies). The ledger's "expected E36^(M)" is confirmed.

## Hypothesis comparison (K5, K13)

Family (i), Theorem 1.3:

| Theorem 1.3 clause | Ledger wording |
|---|---|
| E = (X_0(36),[infinity]), y^2 = x^3 + 1 | "E36 = X_0(36) (Cremona 36a1)"; 36a1 has a-invariants [0,0,0,0,1], N = 36, E(Q) = Z/6, L(E,1)/Omega = 1/6 (source p. 3732; PARI check in the aux output) |
| M = q_1...q_r positive square-free | "M = q_1...q_r > 0 squarefree" |
| prime factors q_i of M | the q_i are the prime factors of M (read so by the "satisfying both" clause) |
| q_i inert in Q(sqrt -3) | "q_i inert in Q(sqrt -3)" |
| q_i = 1 (mod 4) | "q_i = 1 mod 4" |
| conclusion about E^(M) (resolved above) | "the twist named in the conclusion ... (expected E36^(M))" |

Family (ii), Theorem 1.2:

| Theorem 1.2 clause | Ledger wording |
|---|---|
| l prime | "l prime" |
| 3 split in Q(sqrt -l) | "3 split ... in Q(sqrt -l)" |
| 2 unramified in Q(sqrt -l) | "2 unramified in Q(sqrt -l)" |
| M = q_1...q_r positive square-free, q_i inert in Q(sqrt -3), q_i = 1 (mod 4) | "M as in (i)" |
| q_i inert in Q(sqrt -l) | "with every q_i also inert in Q(sqrt -l)" |
| conclusion about E^(-lM) | "the twist named in the conclusion of Theorem 1.2" (E36^(-lM)) |

Every clause of each theorem is stated in the ledger wording, and the "satisfying both" clause makes
S_36 a subset of the union of the theorems' families. Consequences of the hypotheses used below:
"3 split and 2 unramified in Q(sqrt -l)" means -l = 1 mod 3 and -l = 1 mod 4, i.e. l = 11 mod 12
(the source's form, p. 3738), so l is odd; M is odd (q_i = 1 mod 4); hence 2 does not divide 3lM
and p = 2 is covered by Theorem 1.2 (2); p = 2 != 3 is covered by Theorem 1.3 (2).
On r = 0: both theorems write M = q_1...q_r with no lower bound on r, and M = 1 is a positive
square-free integer with no prime factors. This draft reads r >= 0. The proof below applies each
theorem only to the M it covers, so if a reader takes r >= 1, the curves with M = 1 leave S_36 by
the "satisfying both" clause and nothing below changes. (For (i), M = 1 is E36 itself, N = 36,
excluded by N >= 10000 anyway.)
The conclusion used (r_an and rank of the named twist, P_2 for it) is not stronger than the
theorems' conclusions (see Check (a) for the reading of "p-part of the full BSD conjecture").

## Check (a): normalisations

Let B be the named twist: B = E36^(M) in case (i), B = E36^(-lM) in case (ii). In both cases B
has the model y^2 = x^3 + d^3 with d = M or d = -lM (source p. 3732).

(i) Real components. For y^2 = x^3 + k the discriminant is -432 k^2 < 0, so x^3 + k has exactly
one real root x_0 and B(R) = {(x,y): x >= x_0, y^2 = x^3 + k} u {O} is connected. Every model of B
has discriminant of the same sign (models differ by u^12). So c_infinity(B) = 1, and the integral
of |omega_B| over B(R) is the least positive real period of omega_B. Hence the ledger's Omega_B
equals the source's Omega(B) = "real period for the Neron differential" (the Néron differential is
the invariant differential of a global minimal model, up to sign). The same holds for A^(-lM),
model y^2 = x^3 - 27(-lM)^3. No power of 2 to track.
(Minimality, for the record: y^2 = x^3 + d^3 with d squarefree and prime to 6 has
Delta = -2^4 3^3 d^6, ord_q Delta = 6 < 12 for q | d and the same 2- and 3-adic orders as
y^2 = x^3 + 1, which is minimal; so the model is globally minimal. This is not used: the source's
Omega is defined from the Néron differential, whatever model is written.)

(ii) L-value. Both use the Hasse-Weil L-function; Lambda(B) = L(B,1) in case (i) and
Lambda(B) = L'(B,1) in case (ii) (r_an(B) = 0, resp. 1, by part (1) of the theorems).

(iii) Tamagawa numbers and torsion. The source's c_q (q finite) are the ledger's c_l (= 1 at good
l; the source sums v_2(c_p) over p | 6M, the bad primes, p. 3737), and its E(Q)_tor is T(E).

(iv) Regulator and the misprinted display. Theorem 1.2 (2) and Theorem 1.3 (2) assert "the p-part
of the full BSD conjecture": the equality of the p-adic orders of the two sides of
L^(r)(B,1)/r! = Omega_B Reg(B) #Sha(B) prod_l c_l(B) / #T(B)^2,
with Reg the regulator of the BSD conjecture, i.e. P_p(B) when Sha(B) is finite. The journal's
displayed "i.e." formula in Theorem 1.2 puts prod_q c_q in the denominator of the right side. This
is a misprint, not the assertion proved:
* the proof of Theorem 1.2 (p. 3741) establishes v_2(L'^alg(1,A^(-lM))) = r and then lists
  c_2(A^(-lM)) in {1,3}, c_3 = 2, c_q = 2 for q | lM (r + 1 primes), A^(-lM)(Q) = Z/2 and
  Sha(A^(-lM)/Q)[2] = 0, and concludes "it is clear that the 2-part of BSD conjecture for
  A^(-lM) holds". With the Tamagawa product in the numerator the right side has 2-adic order
  0 + 1 + (r+1) - 2 + 0 = r, which is the left side; with it in the denominator it would be
  -(r+2) - 2 = -r - 4 != r. So the proved assertion is the standard 2-part;
* the rank-zero analogue on p. 3737 is written with the standard sign:
  v_2(L^alg(1,E^(M))) = sum_{p | 6M} v_2(c_p(E^(M))) - 2 v_2(#E^(M)_tor) + v_2(#Sha(E^(M)/Q));
* v1 has no display, only the words "the p-part of the full BSD conjecture";
* numerically (Cross-check 3) the standard identity holds for every tested member, and the
  displayed one fails for every one (c_3 = 2 alone makes the two sides differ).
The height normalisation inside the source's proof is settled in Part H; the conclusion
is stated with the BSD regulator, which is the ledger's Reg.

Therefore, for p = 2, part (2) of the theorems says: Sha(B/Q)[2] = 0 (from "#Sha odd", proved in
the source by "classical 2-descent") and
ord_2( Lambda(B)/(Omega_B Reg(B)) ) = ord_2( #Sha(B/Q) prod_l c_l(B) / #T(B)^2 ),
which is P_2(B) as soon as Sha(B/Q) is finite and the left quotient is rational (Step 2).

## Changes in attempt 2 (repair of the review bsd-research-ops/ledger/reviews/BSD.R01.FORM.P2.UNIF.CCL36.verify-proofs.md)

* Gap 1 (l = 23 mod 24 omitted by the source as "similar"): this case is no longer taken from
  [caichenliu2018, Theorem 1.2]. Part R below writes it out in full for E = X_0(36), N = N_0 = 36,
  f = id: the norm step (R2), the analogue of Lemma 3.11 (R3, with the 2- and 3-adic part of the
  Galois element settled), the analogue of Theorem 3.12 (R4, with the 2-power torsion of E over
  H_M^0 and the constant f + f o w_36 of order 6), the height computation (R5) and the 2-adic count
  for E^(-lM) itself (R6), including an explicit 2-descent (Part D) and the Tamagawa numbers at 2
  and 3 (Part T).
* Gap 2 (height normalisation): Part H quotes the definition of h^_K from Cai-Shu-Tian and proves
  h^_K = 2 <,>_BSD on points of the twists; the exponent 2^{2r-1} is derived (R5 and H3), not
  taken from the source. A numerical test of the explicit Gross-Zagier formula in this
  normalisation (l = 23, c = 1) gives the ratio 1 to 60 digits (Cross-check 4).
* Case (i) (Theorem 1.3), the twist resolution, the hypothesis tables, Check (a), Steps 2-4 and
  the case l = 11 mod 24 of (ii) are kept from attempt 1, with Part H added to the last.

## Proof

Fix E in S_36 with r_an(E) <= 1 and N(E) >= 10000. By definition of S_36 there are either
(i) M as in Theorem 1.3 with E isogenous to B = E36^(M), or (ii) l, M as in Theorem 1.2 with E
isogenous to B = E36^(-lM); in both cases the data satisfy every hypothesis of the theorem
(hypothesis tables above). In case (ii), l = 11 mod 12 (hypothesis section), so l = 11 mod 24 or
l = 23 mod 24.

**Step 1 (r_an(B) <= 1 and P_2(B)).**
* Case (i): [caichenliu2018, Theorem 1.3] with the twist resolved above gives
  ord_{s=1} L(B,s) = 0 = rank B(Q), #Sha(B/Q) odd, and the 2-part of the full BSD conjecture for B
  (p = 2 != 3). With Check (a) and Step 2 this is P_2(B).
* Case (ii), l = 11 mod 24: [caichenliu2018, Theorem 1.2], whose proof (pp. 3739-3741) is written
  for exactly this case, gives ord_{s=1} L(B,s) = 1 = rank B(Q), #Sha(B/Q) odd and the 2-part of
  the full BSD conjecture for B (2 does not divide 3lM). The one power of 2 in that proof that
  depends on a normalisation, h^_K(y_M) = 2^{2r-1} R(-lM), is derived in Part H (H3) from the
  source's Theorem 3.12 and the definition of h^_K in Cai-Shu-Tian. With Check (a) and Step 2 this
  is P_2(B).
* Case (ii), l = 23 mod 24: Part R below proves, without using the proof of Theorem 1.2 for this
  case, r_an(B) = 1 = rank B(Q), Sha(B/Q)[2] = 0 and
  ord_2( L'(B,1)/(Omega_B Reg(B)) ) = ord_2( #Sha(B/Q) prod_l c_l(B) / #T(B)^2 ) (= r).
  (Part D and Part T also hold for l = 11 mod 24 and give an independent check there.)

**Step 2 (P_2(B)).** By BSD.R01.RANK (r_an(B) <= 1), Sha(B/Q) is finite and rank B(Q) = r_an(B).
By BSD.R01.FORM.RAT (r_an(B) <= 1), Lambda(B)/(Omega_B Reg(B)) is a positive rational number. By
Step 1 and Check (a) (i)-(iv), with Omega_B, Reg(B), c_l(B), T(B) and Lambda(B) as in the ledger,
ord_2( Lambda(B)/(Omega_B Reg(B)) ) = ord_2( #Sha(B/Q) prod_l c_l(B) / #T(B)^2 ).
Since Sha(B/Q) is finite, ord_2 #Sha(B/Q) = ord_2 #Sha(B)(2) (= 0 here). So P_2(B) holds, and
Sha(B)(2) is finite.

**Step 3 (isogeny transfer, check (d)).** Let phi: B -> E be an isogeny over Q (isogeny is an
equivalence relation over Q; for E = B take the identity). By BSD.R01.FORM.ISO with p = 2:
* part (a): r_an(E) = r_an(B) and rk E(Q) = rk B(Q), so r = r_an(E) = r_an(B) in {0, 1};
* part (d): Sha(B)(2) is finite (Step 2), so P_2(B) implies P_2(E) (and Sha(E)(2) is finite by
  part (c)).
By BSD.R01.RANK applied to E (r_an(E) <= 1), Sha(E/Q) is finite, so
ord_2 #Sha(E)(2) = ord_2 #Sha(E/Q). Hence P_2(E) is the identity
ord_2( L^(r)(E,1)/(r! Omega_E Reg(E/Q)) ) = ord_2( #Sha(E/Q) prod_l c_l(E) / #E(Q)_tors^2 ),
r = r_an(E), which is the leaf identity for E.

**Step 4 (restrictions of the leaf).** Every E in S_36 has r_an(E) in {0, 1} by Steps 1 and 3, so
the restriction r_an(E) <= 1 removes nothing; N(E) >= 10000 is not used in the argument (it only
selects the curves the parent needs: B = E36^(M) has conductor 36 M^2, so M >= 17 in case (i), and
B = E36^(-lM) has conductor 36 l^2 M^2, so lM >= 17 in case (ii); conductors from the PARI output
below). This proves the statement for every E in S_36 with r_an(E) <= 1 and N(E) >= 10000. QED
(modulo Parts H, R, D, T below, which are part of the proof).

## Part H: the height normalisation (Gap 2)

**H1. The source's h^_K is the height of Cai-Shu-Tian.** [caichenliu2018, Theorem 2.12 of v1
(Explicit Gross-Zagier formula, attributed to [CST]); Theorem 2.14 in the journal per attempt 1]
reads L'(1,E,chi) = 2^{-mu(N,D)} 8 pi^2 (phi,phi)_{Gamma_0(N)} / (u^2 c sqrt|D|) *
h^_K(P_chi(f))/deg f, "h^_K is the Neron-Tate height pairing over K". This is the formula of
[caishutian2014, Theorem 1.1 (second display)], read in the arXiv TeX source arXiv:1408.1733
(Section 1.1, the theorem labelled A): "where h^_K is the Neron-Tate height on E over K and deg f
is the degree of the morphism f" (and, for J_0(N), "h^_K is the Neron-Tate height on J_0(N) over
K"). The paper states that for c = 1 this is the theorem of Gross-Zagier, and that "comparing the
above Gross-Zagier formula with the conjecture of Birch and Swinnerton-Dyer for L(E/K,s)" gives its
conjecture on #Sha(E/K) (the conjecture displayed right after the theorem), whose form
sqrt #Sha(E/K) = ... [E(K) : Z P_K(f)] ... is the BSD formula over K with regulator h^_K(P_K(f))
times the index squared. In Section 2 (reduction to local theory, before Proposition A1) the
pairing is introduced as "the Neron-Tate height pairing over K", and the remark there says "we use
height over K and the one used in [YZZ] is over F" (F = Q here).

**H2. What "Néron-Tate height over K" is, in the ledger's normalisation.** For a number field F
and P in E(Fbar), the Néron-Tate height over F is <P,P>_F = lim_n 4^{-n} h_F(x(2^n P)), with
h_F(t) = sum_{w of F} n_w log max(1,|t|_w) (normalised absolute values, n_w = [F_w:Q_v]) for any
finite extension containing the coordinates, extended so that it does not depend on that
extension; it is the height in the BSD conjecture over F (regulator det <P_i,P_j>_F), which is
the reading H1 records. Since sum_{w | v} n_w log|t|_w = [F:Q] log|t|_v for t in Q_v, one has
h_F = [F:Q] h_abs with h_abs the absolute logarithmic height, hence
<P,P>_F = [F:Q] <P,P>, where <P,P> = lim 4^{-n} h_abs(x(2^n P)) is the ledger's (BSD) pairing of
BSD.R01.FORM.ISO (for a rational point, h_abs(x) = log max(|a|,|b|), x = a/b in lowest terms).
So h^_K = 2 <,> on E(Kbar) for K imaginary quadratic. (The same relation h^_K = 2 h^_Q for rational
points is [grosszagier1986, Ch. I, (6.4)], as cited in BSD.R01.FORM.RAT1.)

Twists. Let d be squarefree, B_d: y^2 = x^3 + d^3, and psi: B_d -> E, psi(x,y) = (x/d, y/(d sqrt d)),
an isomorphism over Q(sqrt d) (E: y^2 = x^3 + 1). psi commutes with [2] and h_abs(x/d) =
h_abs(x) + O(1), so <psi P, psi P> = <P,P> (the argument of BSD.R2.RAT.TWIST, Step 2). For
P in B_d(Q), psi(P) lies in E(Q(sqrt d))^- := {Q : sigma Q = -Q} (sigma the generator of
Gal(Q(sqrt d)/Q)), and psi: B_d(Q) -> E(Q(sqrt d))^- is a group isomorphism. Hence, for every
imaginary quadratic K and every P in B_d(Q),
h^_K(psi P) = 2 <P,P>; in rank one, h^_K(psi P) = 2 Reg(B_d) for a generator P mod torsion. (H2)

Numerical confirmation (not used): Cross-check 4 evaluates both sides of the explicit
Gross-Zagier formula for E = X_0(36), K = Q(sqrt -23), c = 1, with h^_K := 2 <,> (PARI ellheight,
which is <,>, checked against 4^{-5} log H(x(32P)) in the same output); the ratio is 1 to 60
digits. Any other power of 2 in the normalisation would give a ratio 2^k, k != 0.

**H3. The exponent in the case l = 11 mod 24.** [caichenliu2018, Theorem 3.12] (written for this
case) gives y_M = 2^{r-1} z + t with z in A(Q(sqrt -lM))^- = psi(A^(-lM)(Q)) and t in A(Q)[2], and
the 2-index of y_M is exactly r - 1. For r >= 1 write z = n P^- + t' with P^- = psi(P), P a
generator of A^(-lM)(Q) mod torsion (rank one: [caichenliu2018, Theorem 1.2 (1)] in this case),
t' torsion. If n were even, y_M = 2^r ((n/2) P^-) + (2^{r-1} t' + t) would have 2-index >= r; so n
is odd. Torsion does not change heights, so by (H2) (A^(-lM) is the curve B_d for A, with the same
psi computation: A: y^2 = x^3 - 27 and its twist y^2 = x^3 - 27 d^3, psi(x,y) = (x/d, y/(d sqrt d)))
h^_K(y_M) = 4^{r-1} n^2 h^_K(P^-) = 2^{2r-1} n^2 Reg(A^(-lM)), n odd.
This is the v1 identity h^_K(y_M) = 2^{2r-1} R(-lM) with R(-lM) = Reg(A^(-lM)) in the ledger's
(BSD) normalisation, up to the odd square n^2 (which does not affect 2-adic orders). With
v_2(L^alg(1,A^(M))) = r - 1 (rank-zero case; A^(M) and E^(M) are 3-isogenous, so their L-values
agree and the ratio of their real periods is a power of 3, as for any isogeny of degree 3 between
curves with one real component) and [caichenliu2018, Proposition 3.10] it gives
v_2( L'(A^(-lM),1)/(Omega(A^(-lM)) Reg(A^(-lM))) ) = (2r - 1) - (r - 1) = r, the source's
conclusion. For r = 0 the same holds by the supplement recorded in Cross-check 2 of attempt 1
(accepted by the review): h^_K(y_0) = h^_K(z)/4 with z = n P^-, n odd, so
h^_K(y_0) = 2^{-1} n^2 Reg and v_2 = -1 - (-1) = 0 = r.
The intermediate exponent printed in the journal (2^{2(r-1)} according to attempt 1) is not used:
the derivation above fixes it at 2^{2r-1} for the BSD regulator, in agreement with v1 and with the
right side 0 + 1 + (r + 1) - 2 + 0 = r of the source's count; 2^{2(r-1)} is the value of
h^_K(y_M)/h^_K(P^-), i.e. it is correct only if R(-lM) is read as the height of P^- over K, and
then the source's next line would have to read r - 1. I could not open the journal PDF to see
whether another factor compensates; nothing here depends on it.

## Part R: the case l = 23 mod 24 written out (Gap 1)

Notation. l = 23 mod 24 prime, K = Q(sqrt -l), D = -l = 1 mod 24, so 2 and 3 split in K and
h_K = #Pic(O_K) is odd (genus theory: D has one prime factor). M = q_1...q_r (r >= 0), q_i distinct
primes, q_i = 5 mod 12 (inert in Q(sqrt -3) and = 1 mod 4) and inert in K. E = X_0(36) with origin
[infinity], y^2 = x^3 + 1, E(Q) = Z/6, T = (-1,0) its point of order 2. N = 36 = N_0 (Heegner
hypothesis: every prime of N splits in K), X_K(N) = X_0(36), f = id: X_0(36) -> E, deg f = 1
([caichenliu2018, Section 3.3, case (1)]). For m | M put O_m = Z + m O_K, H_m the ring class field
of conductor m, A_m = Gal(H_m/K) = Pic(O_m) (Artin map), A := A_M. rho is complex conjugation (a
fixed embedding H_M -> C); H_M/Q is Galois and rho sigma rho = sigma^{-1} on A.

**R0. Heegner points.** Fix an ideal n of O_K with O_K/n = Z/36 (n = p_2^2 p_3^2 for primes
p_2 | 2, p_3 | 3 of degree one; N(n) = 36). For m | M let n_m = n cap O_m (invertible, O_m/n_m =
Z/36) and x_m in X_0(36)(H_m) the point of the isogeny C/O_m -> C/n_m^{-1}. These are the points
of [caichenliu2018, Section 2.3] (P_{m q} built from P_m by intersecting with O_{mq}) and of
[caishutian2014, Section 1.1]. Facts from CM theory used (the description recalled in
[caichenliu2018, Section 1] and [caishutian2014, Section 1.1]): for an invertible O_m-ideal b with
Artin symbol sigma_b in A_m, sigma_b (C/a -> C/a c^{-1}) = (C/b^{-1}a -> C/b^{-1}a c^{-1}); complex
conjugation sends (C/a -> C/a c^{-1}) to (C/abar -> C/abar cbar^{-1}).

**R1. Genus part.** H_M^0 := K(sqrt q_1, ..., sqrt q_r) is contained in H_M and Gal(H_M/H_M^0) = 2A;
[A : 2A] = 2^r; [H_M : H_M^0] is odd. Proof. H_m is the class field of I_K(m)/P_{K,Z}(m) (ideals of
O_K prime to m modulo principal ideals (alpha) with alpha = a mod m O_K, a in Z prime to m), which is
Pic(O_m) [cox1989, Proposition 7.22 and Section 9.A] (locators not re-read; this is the description
used in [caichenliu2018, Sections 1-2]). Consequences: H_m/K is unramified outside m; rho sigma_b rho
= sigma_{bbar} = sigma_b^{-1} (b bbar = (N b), generated by an integer); and, for q | m, the
character b -> chi_q(N b) (chi_q(n) = (n/q), the character of Q(sqrt q), q = 1 mod 4) is trivial on
P_{K,Z}(m) (N(alpha) = a^2 mod q) and is the Artin character of K(sqrt q)/K (Frobenius at a prime p
of K prime to 2q acts on sqrt q by chi_q(N p)), so K(sqrt q) is in H_q, inside H_M. The sqrt q_i are
independent over K (no product of distinct q_i is a square or -l times a square), so
[H_M^0 : K] = 2^r. Conversely let K(sqrt delta)/K be a quadratic subextension of H_M/K. Since rho
acts on A by inversion, it acts trivially on the quotient of order 2, so K(sqrt delta)/Q is Galois
of degree 4 with rho of order 2 commuting with Gal(K(sqrt delta)/K): biquadratic, so
K(sqrt delta) = K(sqrt d) with d in Q, d squarefree, and d may be replaced by -l d / l^2 (that is,
d -> -l d up to squares) to make l not divide d. K(sqrt d)/K is unramified outside M: an odd prime
p not dividing lM with p | d would ramify (p is unramified in K, ramified in Q(sqrt d)); at 2,
which splits in K (K_p = Q_2), d must be odd and = 1 mod 4. So d = +- prod_{i in I} q_i = 1 mod 4,
i.e. d = prod_{i in I} q_i. Hence every quadratic subextension lies in H_M^0, the fixed field of 2A
(the compositum of the quadratic subextensions) is H_M^0, [A : 2A] = 2^r, and Gal(H_M/H_M^0) = 2A.
Finally #A = h_K prod_{q|M} (q + 1) (q inert, [O_K^x : O_M^x] = 1 as l > 3; [cox1989, Theorem
7.24], and [caichenliu2018, proof of Lemma 3.11]), so [H_M : H_M^0] = h_K prod (q + 1)/2 is odd
(q = 1 mod 4, h_K odd). The characters of A/2A are the chi_d, d | M (chi_d the character of
K(sqrt d)/K), and chi_M is the character of [caichenliu2018, Section 3.3] (K(sqrt M) = K(sqrt -lM)).

**R2. The norm step: y_M = 2^r y_0.** Put y_M = sum_{sigma in A} chi_M(sigma) f(x_M)^sigma in E(H_M)
(the point P_{chi_M}(f) of [caichenliu2018, Proposition 3.10]) and
y_0 = sum_{sigma in 2A} f(x_M)^sigma in E(H_M^0). Then y_M = 2^r y_0. Proof. For d | M, d != M,
choose q | M/d. chi_d factors through Gal(H_{M/q}/K) (K(sqrt d) is in H_d, inside H_{M/q} by R1
applied to d). Grouping A into cosets of Gal(H_M/H_{M/q}):
P_{chi_d} = sum over sigma' in Gal(H_{M/q}/K) of chi_d(sigma') sigma'~( f( sum_{tau in
Gal(H_M/H_{M/q})} x_M^tau ) ), and by the norm relation [caichenliu2018, Theorem 2.13 of v1,
Section 2.3] (q inert in K, q prime to 6 l N, u_{M/q} = 1 as O_K^x = {+-1}),
sum_tau x_M^tau = T_q x_{M/q} as divisors. On X_0(36) = E = J_0(36) (Abel-Jacobi P -> [P - inf] is
f), T_q acts as the endomorphism a_q(E) (Eichler-Shimura; End_Q(E) = Z) and T_q(inf) = (q+1) inf,
so f(T_q P) = a_q f(P) = 0: a_q(E) = 0 because q = 2 mod 3 (x -> x^3 is a bijection of F_q, so
#E(F_q) = q + 1, as in Cross-check 1). So P_{chi_d} = 0 for d != M, and
sum_{chi in (A/2A)^} P_chi = [A:2A] sum_{sigma in 2A} f(x_M)^sigma = 2^r y_0 gives y_M = 2^r y_0.
(This is [caichenliu2018, Proposition 3.6]'s argument, which the source says carries over, p. 3739.)

**R3. Analogue of Lemma 3.11: y_0 + rho(y_0) = [H_M:H_M^0] c, c := f(w_36(inf)).**
(a) w_36 on E. The Atkin-Lehner involution w_36 of X_0(36) is defined over Q. As an automorphism
of the genus-one curve E it is P -> beta(P) + c with c = w_36([inf]) = [0] (the cusp 0) in E(Q) and
beta in Aut_Q(E,O) = {+-1} (j = 0, the other automorphisms are not defined over Q). w_36^* acts on
H^0(Omega^1) = C phi(q) dq/q by the Atkin-Lehner eigenvalue eps, and the root number of E is -eps;
the root number is +1 since L(E,1) != 0 (L(E,1)/Omega_E = 1/6, source p. 3732), so eps = -1 and
beta = -1: f(P) + f(w_36 P) = c for all P. The cusp [0] is (2,3), a generator of E(Q) = Z/6
([caichenliu2018, Section 3, first paragraph, and the Heegner case of Lemma 3.8: f^w = -f,
f^w([inf]) = [0], "the generator of E(Q) = Z/6"]; Cross-check C: the point at z = L(E,1) =
phi(cusp 0) in C/Lambda is (2,-3), of order 6). So c has order 6.
(b) Complex conjugation. From R0: w_36 x_M = (C/n_M^{-1} -> C/n_M^{-1} nbar_M^{-1}) (the image of
E[36] in C/n_M^{-1} is 36^{-1}O_M / n_M^{-1} and 36 O_M = n_M nbar_M), and rho(x_M) =
(C/O_M -> C/nbar_M^{-1}); hence w_36(x_M) = sigma_{n_M}(rho x_M), with sigma_{n_M} the Artin symbol
of n_M in A. (If the reciprocity convention is the inverse one, sigma_b(C/a -> ...) =
(C/b a -> ...), the same computation gives sigma_{n_M}^{-1}; (c) and (d) below are unchanged, since
2A is a subgroup.)
(c) sigma_{n_M} lies in 2A: by R1 it suffices that it fixes each sqrt q, q | M. The restriction of
sigma_{n_M} to K(sqrt q) is the Artin symbol of n (an O_K-ideal prime to q) in K(sqrt q)/K =
K Q(sqrt q)/K, which acts on sqrt q as the Kronecker symbol (q / N(n)) = (q/36) = (q/2)^2 (q/3)^2 = 1
(q odd and prime to 3). [This is the step the review asked to redo at 2: here the 2- and 3-parts of
the Galois element are p_2^2 and p_3^2, of square norms 4 and 9, so they fix every sqrt q.]
(d) Since w_36 and f are defined over Q,
sum_{sigma in 2A} f(w_36 x_M)^sigma = sum_{sigma in 2A} sigma sigma_{n_M} rho f(x_M)
= sum_{sigma in 2A} sigma rho f(x_M) (reindex, by (c)) = rho( sum_{sigma in 2A} sigma^{-1} f(x_M) )
= rho(y_0). Adding sum_{sigma in 2A} f(x_M)^sigma = y_0 and using (a) termwise:
y_0 + rho(y_0) = #(2A) c = [H_M:H_M^0] c =: T*. Since [H_M:H_M^0] is odd and c has order 6, T* has
order 2 or 6, and 3 T* = T (the unique point of order 2 of E(Q)).
(This replaces the adelic proof of Lemma 3.11 by the classical formula; it is the Heegner case of
[caichenliu2018, Lemma 3.8] combined with (b), (c).)

**R4. Analogue of Theorem 3.12.** Put L = K(sqrt M), F = Q(sqrt -lM) (the fixed field of
sigma rho in L, where sigma generates Gal(L/K)), Y = 3 y_M, Y_0 = 3 y_0. Then Y = 2^r Y_0 (R2) and
Y_0 + rho Y_0 = 3T* = T (R3).
(a) 2-power torsion: E(H_M^0)[2^infinity] = E(Q)[2] = {O, T}. If Q in E(H_M^0)[2^infinity], Q(Q)/Q
is unramified outside 2 and 3 (Néron-Ogg-Shafarevich; E has good reduction outside 6), and every
subfield of H_M^0 = Q(sqrt -l, sqrt q_1, ..., sqrt q_r) other than Q is ramified at l or at some q_i
(it contains some Q(sqrt d), d a nontrivial product of -l, q_i). So Q in E(Q)[2^infinity], which is
Z/2 (E(Q) = Z/6). (The source's argument for A, verbatim.)
(b) y_M lies in E(L) and sigma y_M = -y_M: for g in A, g(y_M) = chi_M(g) y_M (chi_M quadratic) and
L is the fixed field of ker chi_M.
(c) Case r >= 1. The Kummer map E(L)/2^r E(L) -> H^1(L, E[2^r]) is injective; the image of Y is
trivial in H^1(H_M^0, E[2^r]) because Y = 2^r Y_0 with Y_0 in E(H_M^0); by inflation-restriction it
lies in H^1(Gal(H_M^0/L), E(H_M^0)[2^r]) = Hom(Gal(H_M^0/L), {O,T}), killed by 2. So 2Y = 2^r z'
with z' in E(L), hence Y = 2^{r-1} z' + t with t in E(L)[2] = {O,T}, and 2^{r-1}(2Y_0 - z') = t
gives z' = 2 Y_0 + s with s in E(H_M^0)[2^r] = {O,T}. Let sigma~ in Gal(H_M^0/K) restrict to sigma.
From (b), 2^r (Y_0 + sigma~ Y_0) = 0, so Y_0 + sigma~ Y_0 in {O,T}, hence sigma z' = -2Y_0 + s = -z'.
From R3, rho z' = 2(T - Y_0) + s = -2Y_0 + s = -z'. So sigma rho z' = z', i.e. z' in E(F), and
rho z' = -z': z' in E(F)^- = psi(E^(-lM)(Q)) (notation of H2, d = -lM).
(d) Exact index. Suppose Y = 2^r z + t with z in E(F)^- and t in E(F)_tors. Then
2^r (z - Y_0) = -t, so z - Y_0 is torsion in E(H_M^0); with C the odd part of #E(H_M^0)_tors (finite
by Mordell-Weil), C (z - Y_0) in E(H_M^0)[2] = {O, T} by (a). Applying 1 + rho, and using
rho z = -z and that O, T are rational: -C(Y_0 + rho Y_0) = 2u = O for some u in {O,T}, i.e.
C T = O, impossible as C is odd. So Y is not in 2^r E(F)^- + E(F)_tors; in particular Y (hence y_M)
has infinite order (else Y = 2^r O + Y with Y in E(F)_tors, Y in E(F) by (c)).
(e) Case r = 0 (M = 1, H_M^0 = K, L = K, F = K): Y = Y_0 in E(K), Y + rho Y = T. If Y = W + t with
W in E(K)^- and t torsion, then t + rho t = T; but E(K)[2^infinity] = {O,T} by (a), so t + rho t =
2 t_2 + (odd order) has odd order, while T has order 2: impossible. Put Z = Y - rho Y in E(K)^-;
2Y = Z + T. If Z = 2W + t (W in E(K)^-, t torsion), then 2(Y - W) is torsion, so Y is in
E(K)^- + torsion: excluded. So Z is not in 2E(K)^- + torsion, and Y has infinite order.

**R5. Heights.** By R4, Y has infinite order, so h^_K(y_M) != 0. By [caichenliu2018, Proposition
3.10] (written for both cases; for l = 23 mod 24: N = 36, D = -l, mu(36,-l) = 0, u = 1, c = M,
deg f = 1, phi the newform of E) and L(1,E^(M)) != 0 (Theorem 1.3 (1)), up to sign
L^alg(1,E^(M)) L'(1,E^(-lM)) / Omega(E^(-lM)) = h^_K(y_M). So L'(E^(-lM),1) != 0. The sign of the
functional equation of E^(-lM) is -1 ([caichenliu2018, Lemma 3.1], -lM a fundamental discriminant,
-lM = 1 mod 4, prime to 6, negative), so r_an(E^(-lM)) = 1, and rank E^(-lM)(Q) = 1 and
Sha(E^(-lM)/Q) is finite by BSD.R01.RANK. This is part (1) of Theorem 1.2 for this case.
Let P generate E^(-lM)(Q) mod torsion, P^- = psi(P) in E(F)^-, Reg := Reg(E^(-lM)) = <P,P>.
* r >= 1: by R4(c), z' = n P^- + t' (t' torsion in E(F)^-); n is odd, otherwise
  Y = 2^r ((n/2)P^-) + (2^{r-1} t' + t) contradicts R4(d). So, by (H2),
  h^_K(y_M) = h^_K(Y)/9 = 4^{r-1} n^2 h^_K(P^-)/9 = 2^{2r-1} (n^2/9) Reg.
* r = 0: by R4(e), Z = n P^- + torsion with n odd, and 2Y = Z + T, so
  h^_K(y_0) = h^_K(Y)/9 = h^_K(Z)/36 = 2^{-1} (n^2/9) Reg.
In both cases v_2( h^_K(y_M)/Reg ) = 2r - 1. With v_2(L^alg(1,E^(M))) = r - 1 ([caichenliu2018,
proof of Theorem 1.3, first line: Proposition 3.5 and Lemma 3.7]):
v_2( L'(E^(-lM),1) / (Omega(E^(-lM)) Reg(E^(-lM))) ) = (2r - 1) - (r - 1) = r.
By Check (a)(i) Omega(E^(-lM)) is the ledger's Omega_B (one real component, Néron differential), and
Reg is the ledger's Reg (H2). So ord_2( Lambda(B)/(Omega_B Reg(B)) ) = r for B = E36^(-lM).

**R6. The right side for B = E36^(-lM) = y^2 = x^3 + d^3, d = -lM.**
* Bad primes: the minimal discriminant is -2^4 3^3 d^6 (Check (a)(i)), so the bad primes are 2, 3,
  l and the q_i.
* c_q(B) = 2 for q in {l, q_1, ..., q_r} (q = 2 mod 3, q > 3; type I0*, Cross-check 1).
* c_2(B) is odd and c_3(B) = 2 (Part T).
* T(B)[2^infinity] = Z/2 (Cross-check 1), so ord_2 #T(B)^2 = 2.
* Sha(B/Q)[2] = 0 (Part D), and Sha(B/Q) is finite (R5), so ord_2 #Sha(B/Q) = 0.
Hence ord_2( #Sha(B) prod_l c_l(B) / #T(B)^2 ) = 0 + 0 + 1 + (r + 1) - 2 = r, which equals the left
side (R5). This is P_2(B) for l = 23 mod 24 (with Step 2). It also shows #Sha(B/Q) odd, the
remaining assertion of Theorem 1.2 (2) for p = 2 in this case.

## Part T: Tamagawa numbers at 2 and 3 (finite computation)

For a prime p and u in Q_p^x, y^2 = x^3 + d^3 and y^2 = x^3 + (u^2 d)^3 are isomorphic over Q_p
((x,y) -> (u^2 x, u^3 y)), so c_p(E36^(d)) depends only on the class of d in Q_p^x/Q_p^x2. For
d = -lM or d = M as above: d is odd with d = 1 or 5 mod 8 (-l = 1 mod 8 when l = 23 mod 24, -l = 5
mod 8 when l = 11 mod 24; q_i = 1 or 5 mod 8), so d is in the square class of 1 or of 5 in Q_2; and
d is prime to 3, in the square class of 1 or of 5 (= 2 mod 3) in Q_3. Tate's algorithm (PARI
elllocalred, script bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.UNIF.CCL36/ccl36local.gp, Part A,
output ccl36local.out) gives for d = 1: c_2 = 3, c_3 = 2; for d = 5: c_2 = 1, c_3 = 2 (PARI Kodaira codes 4 and 3, i.e.
type IV at 2 and type III at 3, in both cases). Hence c_2(E36^(d)) in {1,3} is odd and
c_3(E36^(d)) = 2 for every d in the families (the source's values, now derived). The output also
lists d = -23, -115, -47, -1207 directly (c_2 = 3, 1, 3, 3; c_3 = 2).

## Part D: 2-descent, Sha(B/Q)[2] = 0 for B = E36^(-lM), any l = 11 mod 12 as in Theorem 1.2

Let d = -lM, B: y^2 = x^3 + d^3 = (x + d)(x + d zeta)(x + d zeta^2), zeta a primitive cube root of
unity, Phi = Q(zeta) = Q(sqrt -3) (class number 1, units mu_6, O_Phi^x/squares = <-1>).
B[2] = {O, T_B = (-d,0), (-d zeta,0), (-d zeta^2,0)}, B(Q)[2] = {O, T_B}. The 2-Selmer group is
computed with the standard full 2-descent: H^1(Q, B[2]) = ker( N: (Q x Phi)^x/squares -> Q^x/squares ),
which projects isomorphically onto Phi^x/Phi^x2 (beta -> (N beta, beta)); the Kummer map is
P -> x(P) + d zeta (Phi-component; for T_B it is d(zeta - 1)). Sel_2(B/Q) is the set of beta in
Phi(S,2) = {beta : v_P(beta) even for P outside S}, S = {2, 3, l, q_i}, whose image in
Phi_v^x/Phi_v^x2 lies in the local image Im_v for v in S (at the other finite v, B has good reduction
and v is odd, so the condition is "unramified", already built into Phi(S,2); at infinity
Phi_inf = C, no condition). Phi(S,2) has the F_2-basis -1, 2, sqrt -3, l, q_1, ..., q_r (2, l, q_i are
inert in Phi as they are = 2 mod 3; 3 = -(sqrt -3)^2). Write
beta = (-1)^{e0} 2^{e1} (sqrt -3)^{e2} l^{e3} prod q_i^{f_i}.
delta(T_B) = d(zeta - 1) = l M sqrt -3 mod squares, since zeta - 1 = sqrt -3 * (1 + sqrt -3)/2 and
(1 + sqrt -3)/2 = -zeta^2 = -1 mod squares.
#(B(Q_v)/2B(Q_v)) = #B(Q_v)[2] * (2 if v = 2) = 2 for v in {3, l, q_i} and 4 for v = 2, because
zeta is not in Q_v for v = 2, 3 and for v = 2 mod 3. So Im_v = {1, delta_v(T_B)} for v in {3, l, q_i}
once delta_v(T_B) is non-trivial.
* v = q_j: Phi_v is the unramified quadratic extension of Q_qj; every element of Z_q^x is a square
  there, and sqrt -3 is a non-square unit there: s = sqrt -3 has s^{(q^2-1)/2} =
  ((-3)^{(q-1)/2})^{(q+1)/2} = (-1)^{(q+1)/2} = -1 since q = 2 mod 3 and q = 1 mod 4. So
  beta = (sqrt -3)^{e2} q_j^{f_j} and delta(T_B) = q_j sqrt -3 mod squares; condition: f_j = e2.
* v = l: l = 3 mod 4, so (l+1)/2 is even and sqrt -3 is a square in Phi_l; beta = l^{e3} and
  delta(T_B) = l mod squares; Im_l = {1, l}: no condition.
* v = 3: Phi_3 = Q_3(sqrt -3), uniformizer pi = sqrt -3, residue field F_3; -1, 2, l, q_i are all
  = 2 mod 3, non-squares; beta = pi^{e2} (-1)^{e0+e1+e3+sum f_i}, delta(T_B) = pi (-1)^{1+r}; with
  f_i = e2 the condition is e0 + e1 + e3 = e2 mod 2.
* v = 2: Phi_2 = Q_2(zeta) unramified quadratic; -lM: l = 7 or 3 mod 8 is -1 times a square of
  Q_2^x up to the class of 5 = -3 = (sqrt -3)^2, and M = 1 or 5 mod 8 is a square in Phi_2 (Part
  B output: "7 ~ -1", "5 square"; 3 = -1 * 5 mod squares of Q_2). So beta = (-1)^{e0+e3} 2^{e1}
  (sqrt -3)^{e2} mod Phi_2^x2. Im_2 depends only on the class of d in Q_2^x/Q_2^x2 (x -> u^2 x
  multiplies x + d zeta by u^2), and d = 1 or 5 mod 8. Part B of ccl36local.gp computes Im_2 exactly
  for d = 1 and d = 5 from explicit 2-adic points (x = X/4^k, |X| <= 200, k <= 2, with x^3 + d^3 a
  square in Q_2; square classes of units of the unramified extension tested modulo 8 by Hensel):
  in both cases dim Im_2 = 2 = log_2 4, so the points found span Im_2; -sqrt -3 (= delta(T_B)) is in
  Im_2, while 2 sqrt -3 and -2 are not.
Solving: put a = e0 + e3. The conditions are f_i = e2, a + e1 = e2, and (-1)^a 2^{e1} (sqrt -3)^{e2}
in Im_2. The pairs (e0, e3) with given a give the free factor <-l> (e0 = e3 = 1, a = 0, which
passes every condition). For (a, e1, e2) with a + e1 = e2 the 2-adic classes are 1, -sqrt -3,
2 sqrt -3, -2 for (0,0,0), (1,0,1), (0,1,1), (1,1,0); only the first two are in Im_2. So
dim_F2 Sel_2(B/Q) = 1 + 1 = 2, spanned by -l and delta(T_B) = l M sqrt -3 (the solution
(e0,e1,e2,e3) = (0,0,1,1), f_i = 1).
Since rank B(Q) = 1 (R5 for l = 23 mod 24; [caichenliu2018, Theorem 1.2 (1)] for l = 11 mod 24)
and dim B(Q)[2] = 1, the exact sequence 0 -> B(Q)/2B(Q) -> Sel_2(B/Q) -> Sha(B/Q)[2] -> 0 gives
dim Sha(B/Q)[2] = 2 - 2 = 0.

## Cross-checks of the cited theorems (not used in the proof; for the citation review)

1. **Bookkeeping of the 2-part (case (i), source pp. 3736-3738).** Proposition 3.5:
   L^alg(1,E^(M)) = +-2^{-1} P_{chi_M}(f_M) (explicit Waldspurger formula, Theorem 2.16, with
   Omega(E^(M)) = Omega/sqrt M and L(s,E,chi_M) = L(s,E^(M))^2 because E^(M) and E^(-3M) are
   3-isogenous); Proposition 3.6 and Lemma 3.7: P_{chi_M}(f_M) = 2^r y_0 with y_0 odd. So
   v_2(L^alg(1,E^(M))) = r - 1. Right side: c_2 in {1, 3} (odd), c_3 = 2, c_q = 2 for the r primes
   q | M, T = Z/2, Sha[2] = 0: 0 + 1 + r - 2 + 0 = r - 1. Equal.
   Parts of this that can be checked by hand:
   * c_q(E^(d)) = 2 for a prime q | d with q = 2 mod 3, q > 3 (this covers q | M and q = l):
     y^2 = x^3 + d^3 has ord_q(c_4) = infinity, ord_q(Delta) = 6, so Tate's algorithm gives type
     I0* with auxiliary cubic T^3 + (d/q)^3 over F_q; cubing is a bijection of F_q when q = 2 mod 3,
     so the cubic has exactly one root in F_q and c_q = 1 + 1 = 2.
   * ord_2 #T(E^(d)) = 1 for every squarefree d prime to 6, d != 1: x^3 + d^3 =
     (x + d)(x^2 - dx + d^2) and the quadratic has discriminant -3d^2 < 0, so E^(d)(Q)[2] = Z/2
     generated by (-d, 0). For a prime p = 5 mod 12 not dividing d (infinitely many by Dirichlet),
     E^(d) has good reduction at p and y^2 = x^3 + d^3 has exactly p + 1 points over F_p (x -> x^3
     is bijective on F_p since p = 2 mod 3, so each y gives one x), and p + 1 = 2 mod 4; 2-power
     torsion injects into the reduction at an odd prime of good reduction [silverman1986,
     Chapter VII, Proposition 3.1(b)], so #E^(d)(Q)[2^infinity] <= 2. Hence E^(d)(Q)[2^infinity]
     = Z/2.
   * c_2, c_3 and Sha[2] = 0 are not re-derived here; they agree with PARI in every case of
     Cross-check 3.
2. **Case (ii) and the height normalisation (source pp. 3738-3741).** Proposition 3.10 (explicit
   Gross-Zagier, Theorem 2.14, with h^_K "the Néron-Tate height over K"):
   L^alg(1,E^(M)) L'(1,E^(-lM))/Omega(E^(-lM)) = +-h^_K(y_M). Theorem 3.12: y_M lies in
   2^{r-1} A(Q(sqrt -lM))^- + A(Q)[2] and its 2-index is exactly r - 1. The step
   "h^_K(y_M) = 2^{?} R(-lM)" is written 2^{2r-1} R(-lM) in v1 and 2^{2(r-1)} R(-lM) in the
   journal (p. 3741); the source does not restate the normalisation of h^ or h^_K. With
   v_2(L^alg(1,E^(M))) = r - 1, the conclusion v_2(L'^alg(1,A^(-lM))) = r stated in both versions
   follows from the v1 exponent 2r - 1, which is what one gets with h^_K = 2 h^ on points over Q of
   the twist (relative height over a quadratic field) and an odd index factor; the journal
   exponent would give r - 1 under the same reading. So one of the two intermediate formulas is a
   misprint or uses a different normalisation. [Attempt 2: this is now settled in the proof, Part H
   (H1-H3): h^_K = 2 <,> on points of the twists, and the exponent is 2^{2r-1} for the BSD
   regulator; the case l = 23 mod 24 is no longer taken from the source, Part R.]
   On r = 0 in case (ii): Theorem 3.12 then reads "2-index -1"; its proof still gives what is
   needed: with H_M^0 = K, y_M = y_0 and y_0 + conj(y_0) = T != 0 (Lemma 3.11), z = y_0 - conj(y_0)
   lies in A(K)^- = A^(-l)(Q), 2 y_0 = z + T, and z is not in 2 A^(-l)(Q) + torsion (otherwise
   y_0 would lie in A(K)^- + torsion, contradicting the last paragraph of the proof of Theorem
   3.12); so h^_K(y_0) = h^_K(z)/4 and the 2-adic count is the case r = 0 of the general one.
   Numerically checked for l = 11, 23, 47, 59, 71 with M = 1.
3. **Numerical consistency (PARI/GP 2.19.1).** Script
   bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.UNIF.CCL36/ccl36check.gp, output
   bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.UNIF.CCL36/ccl36check.out. Omega is the integral
   over E(R) of the Néron differential, Reg from ellheight (BSD normalisation), Lr = L^(r)(1)/r!
   from ellanalyticrank, generators from ellrank / ellheegner, saturated.
   * Case (i), d = M in {5, 17, 29, 41, 53, 85, 145, 493, 2465} (N from 900 to 218744100):
     r_an = 0, 2-descent rank bounds [0,0] (so Sha[2] = 0), T = Z/2, c_2 = 3 iff M = 1 mod 8 else 1,
     c_3 = 2, c_q = 2 for q | M, analytic Sha = 1, and ord_2(L/Omega) = r - 1 = ord_2 of the right
     side (L/Omega = 1, 3, 1, 3, 1, 2, 6, 2, 12).
   * Case (ii), d = -lM for (l, M) in {(11,1), (23,1), (47,1), (59,1), (71,1), (23,5), (11,17)}
     (l = 11, 59 are 11 mod 24; l = 23, 47, 71 are 23 mod 24; membership checked in the script;
     N from 4356 to 1258884): r_an = 1, 2-descent rank bounds [1,1] (Sha[2] = 0), T = Z/2,
     c_3 = 2, c_q = 2 for q | lM, analytic Sha = 1, ord_2(L'/(Omega Reg)) = r = ord_2 of the right
     side.
   Members of the leaf range with N < 50000 among these: E36^(17) (N = 10404), E36^(29)
   (N = 30276), E36^(-23) (N = 19044). The planned cross-check against
   sibling leaf SEL50K is not available (no output yet); the PARI run above covers these
   three conductors directly. Consistency only; floating point (analytic Sha within 1e-30 of 1).

4. **Local computations and the Gross-Zagier normalisation (PARI/GP 2.19.1).** Script
   bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.UNIF.CCL36/ccl36local.gp, output
   bsd-research-ops/ledger/aux/BSD.R01.FORM.P2.UNIF.CCL36/ccl36local.out. Parts A and B are the
   finite computations used in Part T and Part D (exact integer arithmetic). Part C (not used):
   the point of E at z = L(E,1) (= image of the cusp 0 under the modular parametrisation) is
   (2,-3), of order 6; C2: for K = Q(sqrt -23), c = 1, the three Heegner points of discriminant -23
   on X_0(36) (forms [36,-61,.], [72,-61,.], [108,-133,.], b = 11 mod 72) give y_K with
   y_K + conj(y_K) = T = (-1,0) (= h_K c = 3c, as in R3), z = y_K - conj(y_K) = psi((71,-588)) on
   E^(-23), and L(E,1) L'(E^(-23),1) = 4.163535484552... equals
   8 pi^2 (phi,phi)/sqrt 23 * h^_K(y_K) with h^_K = 2 ellheight and 8 pi^2 (phi,phi) = 2 Area(C/Lambda)
   = Omega^2/sqrt 3, ratio 1.000... (60 digits); C3: ellheight((71,-588)) = 3.90899..., and
   4^{-5} log H(x(32 P)) = 3.90846... (BSD normalisation).

## Dependencies

BSD.R01.FORM.ISO (isogeny transfer, Step 3); BSD.R01.FORM.RAT (rationality of the L-quotient,
Step 2); BSD.R01.RANK (finiteness of Sha and rank = r_an for r_an <= 1, Steps 2 and 3 and Part R5).

## References

* [caichenliu2018] L. Cai, Y. Chen, Y. Liu, Heegner points on modular curves, Trans. Amer. Math.
  Soc. 370 (2018), no. 5, 3721-3743, DOI 10.1090/tran/7053, arXiv:1601.04415 (v1): Theorem 1.2
  (p. 3723), Theorem 1.3 (p. 3724), Theorems 2.14, 2.16 (explicit Gross-Zagier and Waldspurger
  formulas of Cai-Shu-Tian, pp. 3730-3731), Propositions 3.5, 3.6, Lemma 3.7 and the proof of
  Theorem 1.3 (pp. 3736-3738), Proposition 3.10, Lemma 3.11, Theorem 3.12 and the proof of
  Theorem 1.2 (pp. 3739-3741); also (v1 numbering) Lemma 3.1 (root numbers), Lemma 3.8 (the
  Atkin-Lehner lemma, Heegner case), Theorem 2.13 (norm relation of Heegner points, Section 2.3).
* [caishutian2014] L. Cai, J. Shu, Y. Tian, Explicit Gross-Zagier and Waldspurger formulae, Algebra
  Number Theory 8 (2014), no. 10, 2523-2572, arXiv:1408.1733 (TeX source read): Section 1.1,
  Theorem 1.1 (the explicit Gross-Zagier formula over Q, labelled A in the TeX; "h^_K is the
  Neron-Tate height on E over K"), the conjecture stated after it, and the remark in Section 2
  before Proposition A1 ("we use height over K"). Used in Part H only for the definition of h^_K.
* [grosszagier1986] B. Gross, D. Zagier, Heegner points and derivatives of L-series, Invent. Math.
  84 (1986): Ch. I, (6.4) (h_K = 2 h_Q on rational points), as cited in BSD.R01.FORM.RAT1; a remark
  in Part H, H2, not needed for the argument there.
* [cox1989] D. A. Cox, Primes of the form x^2 + ny^2, Wiley, 1989: Proposition 7.22 (Pic(O_m) as
  I_K(m)/P_{K,Z}(m)), Theorem 7.24 (class number of an order), Section 9.A (ring class fields).
  Standard facts; locators not re-read. Used in Part R1.
* [silverman1986] J. H. Silverman, The Arithmetic of Elliptic Curves: Chapter VII, Proposition
  3.1(b) (used only in Cross-check 1).
* Rubin 1991 ([15] of the source, Invent. Math. 103) is quoted by the source for p not dividing 6
  only; not used here.
