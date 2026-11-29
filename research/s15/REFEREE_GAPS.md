# Referee report: open gaps of the coverage specification (amendment 15)

Scope: the gaps M2 (Lemma R0, R1a), GZ1, M4s, PREPRINT and P2 / ISO of `bsd-research/research/s15/COVERAGE_SPEC.md`, as used by `bsd-research/research/s15/COVERAGE_RUN.md` and `bsd-research/research/s15/INPUTS_RUN.md`. Read: those three files, `bsd-research/research/lit/S15_INDEX.md` (Section 6 in full), `bsd-research/research/lit/grosszagier1986.md`, `bsd-research/research/lit/grosszagier1986ch4.md` (Chapter V, pp. 310-312), `bsd-research/research/lit/bstw2024.md`, `bsd-research/proof/steps/BSD.R01.FORM.ISO.md`, `bsd-research/proof/steps/BSD.R01.FORM.RAT1.md` (Lemma 3), `bsd-research/proof/steps/BSD.R01.FORM.P2.SHA4.AN.md`, `bsd-research/proof/steps/BSD.R01.FORM.P2.SHA4.LB.md`, the ledger record and the reviews of BSD.R01.FORM.ISO, BSD.R01.FORM.P2.SEL10K, BSD.R01.FORM.P2.SHA4 and its four children, the draft of BSD.R01.FORM.P2.SEL10K (attempt 2) and `bsd-research/scripts/s15_index.py`, `bsd-research/scripts/s15_index.gp` (header). The arXiv abstract page of 2409.01350 was consulted on 2026-11-29.

Summary of verdicts:

| gap | verdict |
|---|---|
| M2 (Lemma R0, R1a) | REPAIR: the mathematics is correct; the cited proof file does not exist and the lemmas sit in an unreviewed draft |
| GZ1 | REPAIR: correct at odd p after four corrections (integrality of Q_D, the object whose index is taken, the period identity, the factor 4) |
| M4s | REPAIR: not citable as used; a librarian must transcribe Silverman 1990 Thm 1.1, or the proved window must come from the duplication lemma |
| PREPRINT | stays open: BSTW 2024 is still an unpublished preprint; every pair that relies only on A2 or A3 stays conditional |
| P2 (SEL10K) | REJECT as a citation: the step was never proven |
| P2 (SHA4, 14 classes) | REJECT as a citation: only the lower bound is proven |
| ISO | ACCEPT: proven and usable |

## 1. M2: Lemma R0 (and R1a), the denominator bound for x = L(E0,1)/Omega_E0

Verdict: **REPAIR.** The statement is a correct theorem with a complete proof, but the citation in the specification is wrong. The repair is administrative, plus one locator.

What the lemma says. Lemma R0: M0 g L(E0,1)/Omega_1 is an integer, where Omega_1 generates Lambda_0 cap R, Lambda_0 is the period lattice of the Neron differential of the minimal model of E0, M0 = lcm of the column of E0 in `ellisomat(E0)`, and g = gcd of p + 1 - a_p over the first 20 primes p = 1 mod N. Hence x = L(E0,1)/Omega_E0 = n/(n_inf M0 g) with n an integer and Omega_E0 = n_inf Omega_1.

Check of the proof (draft of BSD.R01.FORM.P2.SEL10K, attempt 2, "Lemma P" and "Lemma R0"):
1. Manin's argument: `bsd-research/proof/steps/BSD.R01.FORM.RAT1.md` Lemma 3 says that #E~(F_p) I(r) is in c^{-1} Lambda for every r in Q, every prime p = 1 mod N, and every covering pi: X_0(N) -> E with pi^* omega = c 2 pi i f dz, c a non-zero integer. This was proven in the ledger (verify-proofs ACCEPT). Restricting to p = 1 mod N is harmless: it is a subset of the primes the classical argument allows.
2. Lemma P: c_0 divides M0. The argument is: psi: E_opt -> E0 of degree n = M_{i,1}; psi^* omega_0 = a omega_opt with a in Z by the Neron mapping property; ab = n; and c_opt = +-1. I re-checked it and it is correct. The r1 review of SEL10K also checked it ("Checked and correct").
3. An integral combination of the 20 values gives g I(0) in c_0^{-1} Lambda_0. Since I(0) is real, c_0 g L(E0,1) is in Z Omega_1. Correct.
4. The use in `scripts/s15_period.py` is correct: there is a certified interval for x, and n is accepted only when exactly one integer n has n/(n_inf M0 g) inside it, which needs an interval width below 1/(n_inf M0 g). M0 and g are exact integer computations (`ellisomat`, `ellap`). Any common divisor of values p + 1 - a_p is a valid g, so the "first 20 primes" choice is only a choice. For E0 = curve 1 = the optimal curve, c_0 = 1 directly, so M0 could even be replaced by 1. The bound used is weaker and remains valid.
5. Lemma R1a (the twist datum sqrt|D| L(E0^D,1) M0 g/Omega_2 in Z) follows by the same argument with Lambda_0 cap iR = Z i Omega_2. It is correct.

Hidden hypotheses. The lemma needs (i) c_opt = +-1, (ii) E_opt in the class, and (iii) the generators of Lambda_0 cap R and Lambda_0 cap iR to be the ones the period script computes.
- (i) is agasheribetstein2006 Theorem 2.6 (p. 619; Cremona: c_E = 1 for optimal E with N <= 130000), recorded in S15_INDEX Section 6, M2. Its proof for N < 60000 is the computer verification of the Appendix, Theorem 5.2 (p. 633). Under the ledger's standard that is citable as a numbered theorem of a refereed paper, but the paper must say it is computational.
- (ii) is miller2011 Section 1, or directly ARS Theorem 5.2 (curve 1 is optimal for N < 60000 except 990h).
- (iii) is checked by `scripts/s15_period.py` for both signs of the discriminant.

What is wrong with the citation:
- The specification cites `bsd-research/proof/steps/BSD.R01.FORM.P2.SEL10K.md`. That file does not exist. The lemmas are only in the ledger draft of attempt 2.
- That draft was never reviewed. Attempt 1 was REJECTED by verify-proofs, but only for the floating-point readings: the review lists Lemma R0 and R1a under "Checked and correct (subject to the gap)". The step was then SUPERSEDED while attempt 2 waited for R16, and R16 produced no output (`bsd-research/data/sel10k/cert/` is empty).

Required repair:
- Move Lemma P, Lemma R0 and Lemma R1a, together with the dependence on RAT1 Lemma 3 and ARS Theorem 2.6, into a proof file under `bsd-research/proof/` (or into the paper), and have it refereed there. These lemmas do not depend on any computation.
- Give the classical locator for the attribution. The ledger already names manin1972 (refs.bib) for the argument in RAT1 Lemma 3. The exact theorem number in Manin 1972 was not read here, so the librarian must supply it, or cite cremona1997 Section 2.8 after it has been read. Agashe-Stein is not needed: the proof above is self-contained.
- With that repair, M2 does not block. Status "closed" still requires the interval certificate (R33 `pin = pinned`).

## 2. GZ1: the Gross-Zagier constant in Q_D = L'(E0,1) L(E0^D,1) sqrt|D| / (4 area hhat(G))

Verdict: **REPAIR.** The identity used at odd p is right, but four points of the stated lemma must be corrected and written out before it is cited.

Source. Gross-Zagier, Chap. V, Theorem (2.1), p. 311, read from the page image (`bsd-research/research/lit/grosszagier1986ch4.md`):

L'(E/K,1) = ||omega||^2 hhat(P_K) / (c^2 u_K^2 |D|^{1/2})

- omega is the Neron differential with pi^* omega = c omega_f, c > 0 an integer.
- ||omega||^2 = integral over E(C) of |omega ^ omega-bar|.
- hhat = hhat_K is the canonical height over K, and hhat_K = 2 hhat_Q on E(Q) by Chap. I (6.4), p. 230.
- L(E/K,s) = L(E,s) L(E^D,s).
- Hypotheses (Chap. I, p. 227): D odd, (D, 2N) = 1, D a square mod 4N. The script's D satisfies them: D < -4 fundamental, gcd(D, 2N) = 1, every p | N split. For odd D, "all p | N split" implies "D is a square mod 4N" (Hensel at odd p; D = 1 mod 8 when 2 | N).

Derivation at odd p, with these four inputs:
- c = 1: E0 is optimal (ARS Thm 5.2), and its Manin constant is 1 (ARS Thm 2.6). GZ allow any parametrisation with pi(infinity) = 0, so the optimal one may be used.
- u_K = 1: D < -4.
- ||omega||^2 = 2 area: for omega = dz on C/Lambda, |dz ^ dz-bar| = 2 dx dy, and area is the covolume w1 Im(w2) of Lambda. This is elementary but is not written anywhere in lit or in the proof files.
- hhat_Q = the height of `ellheight` (the BSD normalisation <P,P>, twice Silverman's hhat). This is the normalisation of the ledger (BSD.R01.FORM.RAT1, "Normalisations", accepted). The absolute normalisation of GZ's local symbols, Chap. I (4.1)-(4.2), was not re-read in lit.

Write y_K = P_K. Since rank E0^D(Q) = 0, we have 2 E0(K) inside E0(Q) + E0^D(Q) + torsion. So in E0(K) tensor Q, y_K = m G with m in (1/2)Z. Then GZ (2.1) gives:

L'(E0,1) L(E0^D,1) = 2 area * 2 m^2 hhat_Q(G) / sqrt|D|

that is, Q_D = m^2. The factor 4 of `scripts/heegner_index.gp` and `scripts/s15_index.py` is therefore right in this normalisation. If GZ's hhat_Q were Silverman's, the constant would be 2 instead of 4. Either way the difference is a power of 2 and does not affect odd p. The validation recorded in INPUTS_RUN (1254 pairs, N < 1000, every Q interval contains an integer square) is consistent only with the constant 4.

Corrections required:
1. **Q_D need not be an integer.** The specification says "Q_D ... is a positive integer" (Section 5, "Certified index"). The proof gives only 4 Q_D = (2m)^2, a square of an integer. INPUTS_RUN already observed Q = 1/4 in the C1-0 tests. A pinned integer I is therefore valid, but an unpinned interval must not be read as an input error. The lemma must say "Q_D = m^2 with 2m in Z".
2. **The index.** The specification calls it "[E0(Q)/tors : Z y_K]", but y_K is in E0(K), not E0(Q). The correct statement is: ord_p I_K = ord_p m for odd p, where I_K = [E0(K)/tors : Z y_K] (the index of Gross 1991 Thm 1.3 and of Kolyvagin's bound). This holds because E0(K)/tors contains Z G with index 1 or 2. It also needs G to be indivisible by p in E0(Q)/tors, which is the p-saturation of M4. Without that, ord_p I_K = ord_p m + ord_p [E0(Q)/tors : Z G].
3. **The period identity.** The specification uses "Omega_{E0^D} sqrt|D| = 2^k Omega_2(E0)" without a source. Replace it by the printed identity of GZ Chap. V, p. 312 (`bsd-research/research/lit/grosszagier1986ch4.md`, the paragraph "Passage to Theorem (7.3)"):

   ||omega||^2 / |D|^{1/2} = [E(R):E(R)^0] Omega Omega'

   where Omega' is the fundamental real period of the Neron differential omega' = omega/sqrt|D| of the twist. Combining it with (2.1) gives, with no choice of normalisation:

   S_an(E0) = 2 m^2 #T^2 / (alpha' prod_q c_q(E0)), with alpha' = L(E0^D,1)/Omega'

   Omega_{E0^D} (n_inf times the real period of the minimal model of `elltwist(E0,D)`) differs from Omega' only by a power of 2 (n_inf of the twist), provided the minimal-model Neron differential of the twist is +-omega/sqrt D. GZ assert this on p. 312 for D odd prime to N. Hence ord_p x_D = ord_p alpha' for odd p.
4. **The identity (GZ1) in its correct form.** For odd p not dividing #E0(Q)_tors:

   ord_p S_an(E0) = 2 ord_p m - ord_p x_D - ord_p prod_q c_q(E0), with 2 ord_p m = ord_p Q_D

   The spec's ord_p J_D with J_D := Q_D is this, provided J_D is never confused with I. Rule C1 uses ord_p I = ord_p m, which is consistent.

With 1-4 written as a lemma (all inputs are now in lit or elementary), GZ1 closes for odd p. Nothing here fixes the 2-part: the ||omega||^2 factor and the [E0(K) : E0(Q) + E0^D(Q)] factor are both 2-powers.

## 3. M4s: the Silverman 1990 bound on hhat - h

Verdict: **REPAIR (not citable as used; needs the librarian).**

`scripts/s15_index.gp` (lines 56-57) uses -2(h(j)/8 + h(Delta)/12 + 0.973) <= hhat - h_x <= 2(h(j)/12 + h(Delta)/12 + 1.07) "as recalled". Silverman's paper is not in `bsd-research/research/lit/` and has no entry in `bsd-research/bib/refs.bib`.

The published Theorem 1.1 is, to my knowledge, stated with an auxiliary quantity mu(E). That quantity involves h_inf(j), h_inf(b2/12) and a term log(2*) with 2* in {1, 2} depending on b2. I could not check this against the text, and that is precisely the problem. If such a term is present, the recalled upper constant can be too small by up to about log 2 before scaling, so the window would not be proved as stated. After the 2^9 doubling the effect on hhat is below 3e-6, inside the 1e-4 window width, but that is a numerical argument, not a proof.

Two ways to close it:
- (a) Librarian: transcribe Theorem 1.1 of J. H. Silverman, "The difference between the Weil height and the canonical height on elliptic curves", Math. Comp. 55 (1990), no. 192, 723-743. Record: the exact constants; the definition of mu(E) and 2*; the normalisation of hhat (Silverman's, half of `ellheight`) and of h(x); and the hypothesis on the model (integral Weierstrass equation, number field K = Q). Then re-derive the window in `scripts/s15_index.gp` from the transcribed form.
- (b) Avoid the citation. Use the self-contained duplication bound: Lemma C4 (i)-(iii) and Lemma C5 of the SEL10K attempt-2 draft. This gives hhat = h + sum 4^{-(n+1)} log rho(x(2^n Q)) on E_0(Q), with a proved two-sided tail bound. The r1 review checked the lower-bound half of the attempt-1 version. The lemma must be moved to a proof file and refereed, and it applies to points of E_0(Q). For a generator G outside E_0(Q), apply it to c G, with c the lcm of the c_q.

Until (a) or (b) is done, M4 stays open on every rank-1 row, as COVERAGE_RUN already lists it.

## 4. PREPRINT: BSTW 2024 (rules A2, A3)

Verdict: **gap stays open.**

The arXiv page of 2409.01350 (checked 2026-11-29) shows v2 of 11 Sep 2024 as the latest version, no journal reference and no journal DOI. Its only comment is that a main result supersedes arXiv:1411.6352. The paper is unrefereed as far as any source shows; `bsd-research/research/lit/bstw2024.md` and `bsd-research/bib/refs.bib` agree.

Consequences:
- Every pair whose only closing rule is A2 (Theorem 1.5) or A3 (Theorem 1.9) must stay `conditional` with gap PREPRINT, and the paper must count those pairs separately.
- Where `A4|A3` is written, A4 (JSW 2017 Thm 1.2.1, published) closes the pair alone, but only for ordinary p. Its supersingular input depends on the withdrawn Wan 2014.
- For supersingular p in rank 0 or 1 no published, unconditional alternative is recorded in lit (S15_INDEX Section 0, items 1 and 3). Those pairs stay conditional.
- If a later check finds a journal version, the librarian must re-read Theorems 1.5 and 1.9 in it: the numbering and hypotheses may change.

## 5. Ledger steps the specification leans on (all now SUPERSEDED)

SUPERSEDED in this ledger records a cascade from an exhausted parent or sibling. It is not a defect of the step. What matters is the verdict reached before the cascade.

**BSD.R01.FORM.ISO: ACCEPT (proven, usable).**
- Verdict PROVEN (2026-11-29T01:12:39Z): verify-proofs ACCEPT, with every Milne ADT I locator (6.6, 6.9, 6.10(a), 6.13(a), 7.1-7.3, (7.3.1)) checked against the source; verify-formal N/A.
- It was superseded at 09:59:41Z only because "child BSD.R01.FORM.P exhausted".
- `bsd-research/proof/steps/BSD.R01.FORM.ISO.md` is identical to the reviewed draft.
- Its hypothesis, finiteness of Sha(E)[p^infty] for one curve, is supplied in the range by Section 1 of the specification (r_an <= 1).
- It depends on BSD.R01.FORM.RAT0 and BSD.MOD, both PROVEN before the cascade.
- The paper should cite the proof file and Milne ADT I Theorem 7.3 with Remark 7.4, not "Cassels 1965", whose primary text was not accessed.

**BSD.R01.FORM.P2.SEL10K: REJECT as a citation (never proven).**
- Attempt 1 was REJECTED (2026-11-29T08:23Z, verify-proofs: L-values, periods and heights were read as integers with no rigorous error bound; verify-numerics INCONCLUSIVE).
- Attempt 2 (the current draft, with interval certificates) was never reviewed. The step was superseded at 09:56:03Z while waiting for R16, and R16 left no output (`bsd-research/data/sel10k/cert/` is empty).
- No proof file exists under `bsd-research/proof/steps/`.
- The `certified` status in `bsd-research/data/sel10k/sel10k_2part.csv` belongs to the attempt-1 run and is not a proof.
- What is sound:
  - the descent side, i.e. ellrank with bnfcertify for the cubic fields. Step 2 was checked by the r1 reviewer.
  - Lemmas P, R0 and R1a (Section 1 above).
  - For r = 0, ord_2 x can now be fixed by the R33 period certificate (`pin = pinned`) together with Lemma R0.
- What is missing:
  - for r = 1, the 2-adic value of the BSD quotient needs Lemma R1b/R1c and a certified generator and height. The odd-only index certificate of Section 2 does not give it.
- So rule P2 must not mark any class `closed` on the strength of SEL10K. At best:
  - rank-0 classes with `pin = pinned` and an exact ellrank row can be written up anew as a short proof file and refereed;
  - all other classes stay E-P2.

**BSD.R01.FORM.P2.SHA4.\* (14 classes): REJECT as a citation for the 2-part.**
- SHA4.AN is PROVEN: ord_2 sha_an = 4. Verify-proofs and verify-numerics ACCEPT on revision r2; the proof file is identical to the draft.
- SHA4.LB is PROVEN: Sha(E0)[2^inf] = (Z/2^k)^2 with k >= 2. Verify-proofs and verify-numerics ACCEPT; the proof file is identical.
- These give #Sha(E0)[2^inf] >= 16 = 2^{ord_2 sha_an}. They do not give equality.
- The upper bound needs k = 2, i.e. the Cassels-Tate steps SHA4.CT11 (11 classes) and SHA4.CT3 (5335a, 9024bd, 9266a). Both were never submitted (DEADENDs: 4-descent tooling incomplete) and were superseded while open.
- The composite BSD.R01.FORM.P2.SHA4 was never proven.
- So all 14 classes are E-P2 at p = 2.

## 6. Effect on the coverage table

- No pair may be `closed` through P2 until a refereed proof of the 2-part exists for its class (Section 5).
- M2: closes once Lemmas P, R0, R1a are placed in a proof file and refereed (no new mathematics).
- GZ1: closes once the four corrections of Section 2 are written as a lemma.
- M4s: closes after the librarian's transcription of Silverman 1990 Thm 1.1, or after the duplication lemma is refereed.
- PREPRINT: A2-only and A3-only pairs stay conditional.
- ISO: may be used freely.
