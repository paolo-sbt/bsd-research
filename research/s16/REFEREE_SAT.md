# Referee report: Lemmas DUP, LB, W, SAT, TH', TH, R1c and rule P2r0e (step s16:A-sat)

Object: `bsd-research/proof/s16/LEMMAS_S16_SAT.md` (claimed, unreviewed). Inputs read in full:
`bsd-research/proof/s15/LEMMAS_S15.md` (Sections 1, 3, 4, 5), `bsd-research/research/s15/REFEREE_LEMMAS.md`,
`bsd-research/research/s15/INPUTS_RUN.md` (referee repairs), `bsd-research/research/s15/COVERAGE_SPEC.md`
(gap ids), lit files cps2006, silverman1990, grosszagier1986 (incl. addendum s16:lit), simon2002 (incl.
addendum s16:lit), creutzmiller2012, cremona1997. Every algebraic step was redone by hand. Direct checks
(PARI/GP 2.19.1, one thread, each under 1 minute) are listed in Section 9; they are evidence, not
certificates.

## 1. Summary of verdicts

| item | verdict |
|---|---|
| DUP (i)-(iv) | ACCEPT |
| LB, variant (B) (E_0, self-contained) | ACCEPT (under contract P1) |
| LB, variant (A1) (Gross-Silverman Prop. 3(6)) | ACCEPT (quote matches silverman1990.md item 1; not needed) |
| LB, variant (A2) (cps2006 Theorem 1) | ACCEPT conditional on CITE-GAP S2 (preprint numbering) |
| LB, torsion test and E_0 test | ACCEPT; editorial REPAIR of the SF11 locator (item LB.3) |
| W | ACCEPT |
| SAT (a)-(d) | ACCEPT |
| TH' (theta = 1 from the text layer) | ACCEPT as a derivation from the recorded text; not a proof until CITE-GAP C1' is confirmed |
| TH (dichotomy test) | ACCEPT, conditional on (TH0) |
| R1c (a)-(e) | ACCEPT (conditional on (TH0), (P1), (D1)-(D4), lbcert, C5); editorial REPAIR of one locator (item R1c.4) |
| Section 7 compute spec, stage 2 coverage rule | REPAIR (items SPEC.1-SPEC.3) |
| P2r0e (Lemma S2(e) of LEMMAS_S15 as a rule) | ACCEPT as a deduction under (D2); REPAIR of the rule text and of the count (items P2r0e.1, P2r0e.2) |

Strategy verdict for the active strategy (rank-1 2-part by certified height, complete search and
Gross-Zagier pin): PROGRESS (Section 8).

## 2. Lemma DUP: ACCEPT

(i) Psi(a,b) = b^4 F_y(Q)^2 > 0 by (I1). For a common prime p of Phi(a,b), Psi(a,b): p | b forces p | a
(Phi(a,b) = a^4 mod b), impossible. Otherwise x, y are p-integral (y is a root of a monic quadratic with
p-integral coefficients) and Q~ is affine with F = Phi_1 = Psi_1 = 0. (I1) gives F_y(Q~) = 0. For p odd,
(I2) at x0 gives Psi_1'(x0)^2 = 0, and (I1') (the derivative in x of the polynomial identity (I1), valid
because the right side of (I1) is free of y as a polynomial) gives 4 F_x(Q~) = 0. For p = 2, (I3) gives
F_x(Q~)^2 = Phi_1(x0) - a1^2 F + F_y C = 0. So Q~ is singular, contradicting Q in E_0(Q). The criterion
"singular iff F_x = F_y = 0 on F = 0" is right in every characteristic, and the point at infinity of a
Weierstrass cubic is always non-singular, so "p | b" points lie in E^(p)(Q), as used. h_x(2Q) =
4 h_x(Q) + log rho(x(Q)) follows. Identities (I1), (I2), (I1'), (I3) and 4 b8 = b2 b6 - b4^2 were
re-verified symbolically (Section 9, check 1; for (I3): every coefficient of the difference is even).
Sanity test (check 3): on 120 multiples of the descent points of 10 curves, the 31 points in E_0(Q) all
have gcd(Phi, Psi) = 1, and 64 of the points outside E_0(Q) have an even gcd, so the hypothesis Q in
E_0(Q) is necessary and is the one that matters at p = 2.

(ii) 2^n Q lies in E_0(Q) because E_0(Q) is an intersection of subgroups (SF8); telescoping is correct.
The limit defining hhat does not depend on the integral model (x changes by an affine map with rational
coefficients, which changes h_x by a bounded amount), so (ii) is consistent with the minimal-model
definition of LEMMAS_S15 Section 1.

(iii) Correct: the weights 4^{-(n+1)} sum to 1/3; x(2^n Q) is a real abscissa; X_R = {Psi_1 >= 0} is
exactly the set of real abscissas (Psi_1 = F_y^2 on the curve). The 1-norm bound for M is correct (for
|x| >= 1 use t = 1/x). The comparison with cps2006 Theorem 2 (Remark 2) is correct: phi_inf of
cps2006.md is rho, alpha_inf^{-1} = inf, beta_inf^{-1} = sup.

(iv) (SF9), (SF10): c_p P lies in E_0(Q_p) because [E(Q_p) : E_0(Q_p)] = c_p for a minimal equation,
so c P with c = lcm c_p lies in E_0(Q). Correct.

Implementation note (not a defect of the lemma): the "interval steps" after the exact doublings must
enclose x(2^n Q) and log rho rigorously (outward rounding); an interval that becomes too wide may always
be replaced by [log mu, log M], which keeps the enclosure valid. The 3000-bit exact phase leaves ample
precision for the 30-digit target (the doubling map loses about log10 4 digits per step).

## 3. Lemma LB: ACCEPT

LB.1 Proof. If P in S is non-torsion with hhat(P) <= tau, then H(P) <= exp(tau + beta) < H, so P is in
L by (LB1) and hhat(P) > tau by (LB2). Correct; only the one-sided (LB0) is used. In (B), cP is in
E_0(Q) and non-torsion, so c^2 hhat(P) > tau. Correct. If tau + beta < 0 the search is empty and the
conclusion holds trivially (h_x >= 0); the spec handles this (H = 1).

LB.2 Variants. (A1): silverman1990.md item 1 quotes Gross-Silverman Prop. 3(6), p. 268, for integral
equations, |hhat_GS - h(x)/2| <= h(j)/6 + h(Delta)/6 + 1.07 with hhat_GS = (1/2) lim 4^{-n} h(x(2^n P));
doubling gives beta_GS = h(j)/3 + log|Delta|/3 + 2.14 in the ellheight normalisation. Matches. (A2):
cps2006.md Theorem 1 (preprint) gives h - hhat <= (1/3) log alpha_inf + sum a_p log p for a globally
minimal equation, hhat in the BSD/ellheight normalisation; alpha_inf = 1/inf rho <= 1/mu, so the bound
is beta_0 + sum a_p log p. Matches; Table 1 is covered for every (type, c_p) that occurs (c_p = 1 gives
a_p = 0 because then E(Q_p) = E_0(Q_p)). Conditional on S2 (only the fallback uses it). (B): uses only
Lemma DUP(iii) and SF9. Self-contained.

LB.3 Torsion and E_0 tests. g R = O iff R torsion: correct, given that T injects into E~(F_l) for
every odd prime l of good reduction. REPAIR (editorial, locator only): silverman1986 VII.3.1 gives
injectivity only on E(Q)[m] with m prime to l; the l-part needs in addition that E_1(Q_l) is
torsion-free when ord_l(l) = 1 < l - 1 (silverman1986 VII.3.4, or IV.6.4(b)). Record both in the SF11
locator (CITE-GAP C6). The E_0 membership test (p | den x, or not both F_x(R), F_y(R) divisible by p)
is the exact definition on the minimal equation. Correct.

LB.4 What ellratpoints guarantees (contract P1). The built-in help of PARI/GP 2.19.1 was re-read: the
quotation in Section 1 (P1) is verbatim. It promises "the affine rational points on the curve of naive
height less than h" and does not define the naive height. Observed behaviour (check 2): (a) the bound is
NOT strict: on 37a1, `ellratpoints(E,25)` returns the point with x = 21/25 and `ellratpoints(E,49)`
returns the point with x = -20/49, i.e. points with H(P) = h are included; (b) the height is
max(|n|, d) of the abscissa n/d with d the full (square) denominator (no extra points with large d and
small |n| appear at h = 10^5); (c) both points over each abscissa and the affine torsion points are
returned; (d) on 10 rank-1 rows of the descent table with a1 in {0, 1} and torsion orders 1-6 (curves
5002a1, 5004a1, 5006a1, 5010g1, 5022h1, 5028b1, 5034e1, 5040a1, 5124c1, 5208l1), the output at
h = 10^4 equals the set of all mG + t with |m| <= 40 and H <= h (no point missing, no extra point).
Consequences: the output is a superset of what the contract requires, so the choice h = floor(X) + 1
is safe under either reading; the help text is not a precise specification (it says "less than" and the
code returns "at most"), so (P1) is an assumption on the implementation (type (D4): correctness of an
exhaustive sieve search), not a documented theorem. This is how the lemma states it. The assumption
cannot be removed by any documentation; it can only be cited.

LB.5 Models. (LB1), beta, h_x and the E_0 test must all be on the same equation; for (B) and (A2) it
must be the global minimal one (c_p, Table 1). The lemma says so. ellratpoints on a model with
a1, a3 != 0 searches the abscissa of that model (observed in (d) above with a1 = 1), so no change of
model is hidden in the call.

## 4. Lemma W: ACCEPT

If P = qR then P~ = q R~ (SF8, l of good reduction for the minimal equation) and (m/q) P~ = m R~ = O.
The consequence is correct: q | n gives G - t0 = q (n/q) G0 in qE(Q), contradicting the witness for
the translate G + t with t = -t0; hence witnesses are needed for every t in T, as stated. l = 2 is
allowed when Delta is odd. Excluding l | den(G + t) in the spec is harmless (no witness can exist
there). The remark on `ellsaturation` is right: its help text (simon2002.md addendum) states the index
property without a certification statement; it is not used as a proof.

## 5. Lemma SAT: ACCEPT

(a) hhat(n G0 + t0) = n^2 hhat(G0) because <P, t> = 0 for torsion t (bilinearity) and SF10. The index
of Z G + T in E(Q) = Z G0 + T is n. (b) Correct. (c) By W, every prime factor of n is >= q0; if n > 1
then n >= q0 and hhat(G0) <= h^+/q0^2; LB(B) with tau = c^2 h^+/q0^2 (resp. LB(A) with tau = h^+/q0^2)
gives hhat(G0) > h^+/q0^2. Contradiction. q0 need not be prime; the q0 values of the spec are primes
anyway. (d) Correct: every non-torsion R = mG + t has hhat(R) >= hhat(G) >= h^- > tau when
q0 > c sqrt(h^+/h^-). So the index bound n^2 <= hhat(G)/lambda in rank 1 with torsion is proved
(through (a) and (b)), and (c) is a correct finite certificate for n = 1.

## 6. TH' and Lemma TH

TH': ACCEPT as a derivation. The chain is: (4.3) as recorded ("hhat(a) = (a,a) is the canonical
Neron-Tate height associated to the class of the divisor 2(Theta)", normalised absolute values with the
product formula); on E, Theta = (O) and the height attached to 2(O) over Q is lim 4^{-n} h_x(2^n P)
(SF12); (6.4) and Ch. V Section 2 (heights "taken on the abelian varieties E and Jac(X_0(N)) over K")
give the factor [K:Q] = 2 over K. Hence theta = 1. Each step matches `grosszagier1986.md` (addendum
s16:lit). Status as stated: text layer only; CITE-GAP C1' (page image of Ch. I (4.3)) stays open.

Is the dichotomy {1/2, 1} of (TH0) justified? Only by the reading of one coefficient. The s15 referee
accepted that theta is a power of 2 and that "the only remaining freedom is the divisor 2(O) versus
(O)" (REFEREE_LEMMAS.md, GZ1). (TH0) is exactly that freedom; it is an assumption, not a theorem, and
Consequence (2) of the file says so correctly: no numerical certificate can exclude theta = 4^{±b}
(Q_D = 4^{±b} m^2 is again of the form k^2/4 or k^2/16, ...). A pin with `theta_excl = 1` excludes all
theta = 2^a with a odd (those give Q_D in U2), not the even powers.

Lemma TH: ACCEPT under (TH0). U1 and U2 are disjoint (k'^2 = 2k^2 has no solution); theta = 1 gives
Q_D = (2|m|)^2/4 in U1, theta = 1/2 gives (2|m|)^2/8 in U2; if J meets U1 union U2 only in k^2/4, then
theta = 1/2 is impossible and Q_D = k^2/4. A row excludes theta = 1/2 only if G is a proved generator
(`sat_cert = 1`): for a non-generator, Q_D is divided by the square of the index and no exclusion is
possible.

Observation (not a required repair; it would reduce the weight of C1'). In R1c only part (b) needs
theta = 1. The first identity of Lemma GZ1(f), S_an(E0) = 2 Q_D #T^2/(q_1 prod c_q), is a rewriting
of the definitions (Lemma N(b), Reg = hhat(G)) and does not involve theta or Gross-Zagier; GZ1(e)
(g q_1 in Z) does not involve theta either. So (c), (d), (e) need only that the true Q_D lies in
U1 union U2, i.e. the pinned point is the true value. Every theta = 2^a with a >= -1 has this property
(a even: Q_D = (2^{a/2+1} m)^2/4; a odd: Q_D = (2^{(a+3)/2} m)^2/8). If the author restates R1b/R1c
with the hypothesis (TH0'): "theta = 2^a with a >= -1" (any positive integer coefficient of Theta in
(4.3) gives theta >= 1/2), then C1' would block only (b) (the exact index I_K at 2), not the BSD 2-part
in (d). This needs a written lemma and a referee before use.

## 7. Lemma R1c: ACCEPT (conditional), with one editorial repair

R1c.1 (a) rank 1 from GZ1(b); SAT(c). (b) TH with the generator. (c) Lemma R1b: (H1) by (b), (H2) by
(a), (H3) by (R1)+(R3)+(R4) (the U1-pin is stronger than R1b's), (H4) by the q_1 pin. The formula
S_an = k^2 g #T^2/(2 j prod c_q) was recomputed: from 2 Q_D/q_1 with Q_D = k^2/4, q_1 = j/g. Correct.

R1c.2 (d) Exact 2-adic formula: ord_2 S_an = 2 ord_2 k - 1 + ord_2 g - ord_2 j + 2 ord_2 #T -
ord_2 prod c_q. Correct. Descent: with R = 1 (GZ1(b)) and the contract C = T + R + S, r2 = C - T - s,
r2 = 1 gives S = s; then s = dim Sha[2]/2Sha[4] = dim Sha[2] forces 2Sha[4] = 0 and
Sha[2^infty] = Sha[2] = (Z/2)^s, finite, as in the accepted proof of S2(e). BSD(E0,2) iff
ord_2 S_an = s. Correct. Use of r2 = 1, s = 0 (all 10810 rank-1 rows, check 4): then C = 1 + t is read
off the output alone, S = 0, Sha[2^infty] = 0, and the criterion is ord_2 S_an = 0. With s = 0 the
conclusion uses only the correctness of C, not the meaning of s; so CITE-GAP S4 does not touch these
rows. The class statement is ISO (accepted).

R1c.3 (e) For odd p the valuation is read from (c), and ord_p I_K = ord_p(e k/2) = ord_p k. Correct.
(R5) is indeed not needed for (e); (TH0) is (through (b), (c); see Section 6 for the weaker (TH0')).

R1c.4 REPAIR (editorial): the sentence "the gaps M1, M3, M4, M4s and Q1PIN of
`bsd-research/research/s15/COVERAGE_SPEC.md`" mislocates Q1PIN: COVERAGE_SPEC defines M1, M3, M4; M4s
and Q1PIN are defined in `bsd-research/research/s15/INPUTS_RUN.md` (referee repairs, R-VAN and M4) and
in `bsd-research/paper/main.tex`. Correct the locator.

Remarks 1-3 of R1c are correct (r2 >= 3 needs a higher descent; the consistency checks are the right
ones; the status list of (H1)-(H4) is complete).

## 8. Compute specification (Section 7) and rule P2r0e

SPEC.1 REPAIR. The coverage rule for odd p ("rows with `sat_cert = 1` and `k_pin` drop M1, M3, M4, M4s,
Q1PIN") must also require `j_pin` (Q1PIN is exactly the q_1 pin) and must keep the gap id TH0 (or
R1CLEM + TH0) on these rows: Lemma R1c is proved under (TH0) in all its parts, including (e), because
the pinned k equals the true Q_D only under (TH0) (or (TH0') if that restatement is written and
refereed).

SPEC.2 REPAIR. `p2_rule = P2r1` must be defined as: R-SAME (curve = class + "1", ainvs of the descent
row = minimal ainvs of the period, lbcert and twist rows); (G1)-(G4) checked as in R-VAN of INPUTS_RUN;
`sat_cert = 1`; `k_pin` and `j_pin` set for at least one usable D, and `S_an_exact` equal for all
usable D; `cubic_certified = 1`, r1 = r2 = 1; ord2_San = s. Code `anomaly` only when all certificates
hold and ord2_San != s (or ord2_San < 0, or odd); a failing certificate keeps E-P2 with the reason.

SPEC.3 REPAIR (minor). `theta_excl = 1` counts towards Lemma TH only on rows with `sat_cert = 1` and a
certified J_Q (Section 6). With `k_pin` defined as "J_Q meets U1 union U2 only in k^2/4", `theta_excl`
is implied by `k_pin`; keep it as a separate column, but state the implication.

P2r0e. ACCEPT as a deduction: r2 = 0 gives R = 0 (and r_an = 0 with n0 != 0), C = t + s, S = s; with
s = dim Sha[2]/2Sha[4] (contract (D2), quoted verbatim in simon2002.md and accepted in s15 as a stated
assumption) Sha[2^infty] = (Z/2)^s and BSD(E0,2) iff ord_2 S_an = s. For s > 0 the meaning of s is
load-bearing (with only S = s one would not exclude Z/4-summands), so S4 is the one CITE-GAP of this
rule; it has the same status as (D2) itself, and the flag CASSELS is appropriate.
P2r0e.1 REPAIR (rule text): "else `anomaly`" must apply only to the last condition (all certificates
hold and ord_2 S_an != s); rows failing cubic_certified, pin, n != 0 or R-SAME keep E-P2.
P2r0e.2 REPAIR (count): of the 316 rank-0 rows with s = 2, three are on curve 2 (5525c2, 8320d2,
9690i2; check 4), so R-SAME fails and P2r0e can close at most 313 classes until those three are rerun
on curve 1. The table line "316 classes, rule P2r0e" must say "at most 313 (3 curve_mismatch)".
Also: class 8190a (r_an = 1) has an error row in the descent table and is outside the 10810.

Strategy verdict: PROGRESS. The three blocking items of the s15 "Open: rank-1 2-part" list (certified
height M4s, full saturation M4, the pin over k^2/4) are now proved by self-contained arguments (DUP, LB(B),
W, SAT) whose only external inputs are the stated software contract (P1) and the standard facts SF7-SF12.
What remains is a normalisation assumption (TH0) and documentation, not new mathematics; the floating
feasibility statistics make variant B practical on all 10810 rows.

## 9. Data conditions a compute script must certify

For a rank-1 class C with curve E0 = minimal model of Cremona curve 1 (all on that one equation):
1. R-SAME across the descent, period, lbcert and twist rows; w(E0) = -1 exact; certified interval for
   L'(E0,1) excluding 0 (G2); (G1) by ars2006 for N < 60000.
2. Exact: Delta, the c_p (elllocalred), c = lcm c_p, T (all points), g_t = gcd of #E~(F_l) over odd
   good l; c_P with c_P G in E_0(Q) by the exact E_0 test.
3. mu > 0 an exact rational lower bound of rho on R (or on {Psi_1 >= 0}); beta_0 rounded up.
4. [h^-, h^+] containing hhat(G) by Lemma DUP(ii)-(iv) on Q = c_P G: exact doublings with the gcd
   assertion, rigorous interval steps (outward rounding, clipping to [log mu, log M] allowed), tail
   4^{-n1} Lam/3 added on both sides; h^- > 0.
5. q0 with q0 > c sqrt(h^+/h^-) (variant B) and H = floor(exp(c^2 h^+/q0^2 + beta_0)) + 1 computed with
   upward rounding; Lemma W witnesses (l good, q | #E~(F_l), (#E~(F_l)/q)(G + t)~ != O) for every prime
   q < q0 and every t in T.
6. L = ellratpoints(E0, H) (contract P1); for every R in L with g_t R != O and R in E_0(Q): either
   R = +-mG + t exactly (m != 0, t in T), or a DUP lower bound for hhat(R) above tau = c^2 h^+/q0^2.
   Variant A2 instead: S = E(Q), tau = h^+/q0^2, beta = beta_0 + sum a_p log p (flag S2).
7. For each usable D: (G3) exact (D <= -7 fundamental, gcd(D, 2N) = 1, every prime of N split);
   certified interval for L(E0^D,1) excluding 0 (G4), from the lbcert routine at conductor N D^2 (not
   `lfun` at two precisions); certified Omega_{E0}, area (period rows; C5 is accepted for Omega and
   for the area when disc > 0, and still open for the area when disc < 0, see
   `bsd-research/research/s15/REFEREE_C5.md`); J_Q from
   [h^-, h^+]; J_Q meets U1 union U2 in exactly one point k^2/4 (exact rational comparison of the
   endpoints); exactly one j with j/g in J_q; S_an_exact identical over all usable D.
At p = 2 in addition: cubic_certified = 1, r1 = r2 = 1, s = 0 (all current rows) and
ord_2 S_an_exact = s; else E-P2 (or `anomaly` per SPEC.2).
At odd p: items 1-7 give v_an = ord_p S_an_exact exactly and ord_p I_K = ord_p k; the row keeps C1
(Lawson-Wuthrich Theorem 14, unchanged) and TH0 (SPEC.1).

## 10. Effect per gap

| gap | effect |
|---|---|
| M4s (height window) | closes on rows with certificate 4 (DUP); no external height constant |
| M4 (full saturation) | closes on rows with `sat_cert = 1` (LB(B), W, SAT), modulo contract P1 |
| Q1PIN | closes on rows with `j_pin` (unchanged mechanism, R-VAN) |
| rank-1 2-part (E-P2) | closes for classes with `p2_rule = P2r1` (SPEC.2), modulo TH0, P1, (D1)-(D4), lbcert, C5 |
| theta / C1' | not closed. TH reduces (H1) to (TH0); C1' (page image of Ch. I (4.3)) removes TH0. A restatement with (TH0') (Section 6) would leave C1' blocking only R1c(b) |
| M1, M3 at odd p | close where periods and both L-values are interval-certified (item 7) |

## 11. CITE-GAPs: which block a verdict

- S1 (ellratpoints manual): does not block the verdicts (the help text is verbatim as quoted, check 2).
  It blocks citing M4 as closed until the librarian records the entry in lit and corrects the false
  sentence of simon2002.md ("there is NO function of this name"). Record also the observed non-strict
  bound (Section 3, LB.4).
- S2 (cps2006 published numbering): blocks only variant A2; variant B does not use it.
- S3 (ellsaturation index): not needed.
- S4 (method behind s in ellrank): does not block R1c (all rank-1 rows have s = 0, where only C
  matters). It is the one residual citation of P2r0e (s > 0), with the status of (D2).
- C1': blocks the removal of TH0 (theta = 1 unconditionally); with TH0 stated as an assumption it does
  not block R1c.
- C6 (SF7-SF12 locators): editorial; add silverman1986 VII.3.4 to SF11 (LB.3).

Facts used without a lit locator (K29): SF7-SF12 (textbook, CITE-GAP C6); the ellratpoints contract
(P1, implementation assumption); the bound VII.3.4 for SF11. No re-derivation of a recorded result
(K30), except Lemma DUP(iii), which re-proves cps2006 Theorem 2 for K = Q on purpose (Remark 2), which is
acceptable because it removes the dependence on the preprint.

## 12. Direct checks run (evidence only)

1. GP symbolic: F_x as stated, (I1), (I2), (I1'), 4 b8 = b2 b6 - b4^2 hold identically; (I3): the
   difference Phi_1 - F_x^2 + a1^2 F - F_y C has content 2 (zero modulo 2).
2. `?ellratpoints` in GP 2.19.1: text as quoted in (P1). On 37a1: `ellratpoints(E,25)` and
   `ellratpoints(E,49)` include points of height exactly 25 and 49; at h = 26, 50, 10^5 the output
   equals the set of multiples (and torsion) of height at most h. On the 10 rows listed in LB.4: no
   missing and no extra point at h = 10^4 against all mG + t, |m| <= 40.
3. gcd(Phi(a,b), Psi(a,b)) on mG, 1 <= m <= 12, for the same 10 curves: 0 failures among the 31 points
   in E_0(Q); 64 points outside E_0(Q) have an even gcd; Phi/Psi = x(2P) in all 120 cases.
4. `bsd-research/data/sel10k/sel10k_2part.csv`: 10810 rank-1 rows with r1 = r2 = 1, s = 0,
   cubic_certified = 1, curve = class + "1"; 1 rank-1 error row (8190a); 316 rank-0 rows with s = 2,
   r2 = 0, of which 3 on curve 2.
