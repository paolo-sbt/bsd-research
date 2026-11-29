# Referee report: coverage table, step s15:coverage (closed classes, Theorem A)

Question. Does every class marked fully closed in `bsd-research/data/s15/coverage_K.csv` and
`bsd-research/data/s15/generic_K.csv` (K = 0..3; 3330 classes, all r_an = 0, 5549 curves) have a complete,
cited chain for every prime p, so that Theorem A ("full BSD for every curve in these classes") is proved?

Read in full: `bsd-research/research/s15/COVERAGE_SPEC.md` (including "Amendment 15:30Z: B2 for type S rank
0"), `bsd-research/research/s15/INPUTS_RUN.md`, `bsd-research/research/s15/COVERAGE_RUN.md`,
`bsd-research/research/s15/REFEREE_LEMMAS.md`, `bsd-research/research/s15/REFEREE_GAPS.md` Sections 4-6,
`bsd-research/data/s15_inputs/accepted_gaps.txt`, `bsd-research/scripts/s15_coverage.py` (all 900 lines),
`bsd-research/scripts/s15_p2.py`, `bsd-research/scripts/s15_period.py` (lines 1-135, the certified part),
`bsd-research/scripts/lbcert.gp` (header, interval arithmetic, constants, `lbc_cond`, `lbc_lambda`,
`lbc_coef`, `lbc_K`, `lbc_fmt`, `lbc_class`, `lbc_run`), the ledger notes
`bsd-research-ops/ledger/aux/BSD.R2.LB.FIN500K/notes-n-bsd-r2-lb-fin500k-e0a7a2.md` Section 2, and the lit
files jsw2017, skinnerurban2014, skinner2016, kato2004, miller2011, cassels1965, mazur1978, cremona1997
(searched), steinwuthrich2013, zywina2015surj.

Class status is the one of `bsd-research/scripts/s15_paper_tables.py` (`class_status`): closed iff the generic
row and every pair row are `closed`. Recomputed from the shard files: 3330 closed classes (1686 type S,
1628 type NS, 16 CM), all r = 0. Output files are newer than the last change of `s15_coverage.py`, so they
reflect the current code.

## Summary of verdicts

| item | verdict |
|---|---|
| (1) completeness of P_C plus generic rule, all primes | ACCEPT |
| (2) hypotheses tested by data, certified inputs | ACCEPT for the data; REPAIR R1 (citation for the period formulas) |
| (3) B2 for type S rank 0 (generic rule and per-pair A2 -> B2) | ACCEPT; hardening H1, H2 (latent, no row affected) |
| (3') p = 3 | ACCEPT (JSW 7.2.1(i) and Skinner Theorem C, both allow p = 3); note N1 |
| (4) rank and finiteness; certified Lambda(1) | ACCEPT (lbcert j = 0 path checked here, item 4); editorial E1 |
| (5) ISO transfer to every curve of the class | ACCEPT |
| (6) preprint or unaccepted gap closing a pair | ACCEPT (none) |
| CM0 / CM0-3 at primes dividing N (16 CM classes) | REPAIR R2 |
| Theorem A | REPAIR R1, R2 (details at the end) |

## Rule profile of the closed classes

Pair rows of the 3330 closed classes (all `closed`, column `gaps` empty):

| p | rule | rows | accepted gap ids used |
|---|---|---|---|
| 2 | P2r0 | 3330 | S2LEM |
| 3 | A1 | 2590 | none |
| 3 | B2 | 724 | M2 |
| 3 | CM0-3 | 16 | none |
| > 3 | A1 | 6553 | none |
| > 3 | B2 | 267 | M2 |
| > 3 | CM0 | 18 | none |

Generic rows: B2 for 1686 type S and 1628 type NS classes (accepted gap M2, M1 and M3 removed because x is
certified), CM0 for 16 CM classes. No row of a closed class uses A2, A3, A4, C1, C10, CM1s, CM1i, P2 or the
generic rule `SU2a|BSTW15`. Of the 991 B2 rows, 269 are the type S replacement of A2 (hyp text "type S, B2
instead of A2"); all 991 have "x certified".
B2 rows by local type: 735 good supersingular (691 of them at p = 3), 248 multiplicative, 7 good ordinary
with ram(p) = 0. 900 classes contain at least one B2 pair.

## Item (1): completeness. ACCEPT

Required set, from COVERAGE_SPEC Section 3 (type NS rule, used for type S when x is pinned):
P = {2, 3} union {p | N} union {p : some isogeny in the class has degree divisible by p} union
{p | num(x) den(x)} union {p | prod_q c_q(E0)} union {p | #E'(Q)_tors for some E' in the class}; for CM,
P = {2, 3} union {p | N}. In `s15_coverage.py` `prime_set` builds this set (`s_b2` branch for type S with
`xcert`; `typ == "NS"` branch; CM branch), and adds the primes of the numeric Sha (harmless).
For p outside P (non-CM): p odd, p not dividing N (good), E[p] irreducible, ord_p x = 0 = ord_p prod c_q,
p not dividing #T; JSW Theorem 7.2.1(i) gives ord_p #Sha(E0)[p^infty] <= ord_p(x / prod c_q) = 0, and
ord_p S_an(E0) = ord_p x + 2 ord_p #T - ord_p prod c_q = 0, so BSD(E0,p). For CM, p >= 5 outside P is CM0.
Independent check (all 3330 closed classes, not only the sample; method under "Independent audit"): the
required set was recomputed with PARI from the minimal model of the lbcert curve and was contained in the set
of primes with a row in every class; every such row is `closed`. Special primes:
- p = 2: P2r0 in all 3330 classes (`bsd-research/data/s15_inputs/p2_r0.csv` rule P2r0; recomputed: r1 = r2
  = s = 0, `cubic_certified` = 1, ord_2 S_an = 0 for the pinned x and PARI #T, prod c_q).
- p = 3: in P_C for every r = 0 class; closed by A1 (2590), B2 (724), CM0-3 (16).
- p | N: never additive at an odd prime outside the 16 CM classes (rows with odd additive p: 23, all CM0 or
  CM0-3); multiplicative p closed by A1 (Skinner Theorem C) or B2 (JSW 7.2.1(i) allows multiplicative p,
  with c_p in the product).
- torsion primes: #E0(Q)_tors in {1, 2, 4, 8} for the closed classes; no odd p divides the torsion of any
  curve of a closed class (such p would have E[p] reducible and no closing rule).
- Tamagawa primes: in P_C; closed by A1 (needs no L-value) or by B2 only with v_an = 0.

## Item (2): hypotheses tested by data columns; certified inputs. ACCEPT (data), REPAIR R1 (citation)

Per rule, what the code tests and where the input comes from:
- A1 (`decide`, tier A): r = 0 from lbcert j = 0 with `certified_nonzero` = 1; p >= 3; red(p) from
  `elllocalred` on the minimal model, split/non-split by `ellap`; ordinary: a_p not 0 mod p (good) or
  multiplicative; irr(p): p not a prime of an isogeny degree (`ellisomat`); ram(p): some q != p, q || N,
  p not dividing ord_q(Delta_min). These are exactly the hypotheses of skinner2016 Theorem C (good ordinary
  or multiplicative p >= 3, E[p] irreducible, a prime q != p of multiplicative reduction with E[p] ramified;
  L(E,1) != 0) and of jsw2017 Theorem 7.2.1(ii). The criterion for ramification is the Tate-curve criterion
  recorded in skinnerurban2014 (SU-c). All inputs exact. Note: the card names skinnerurban2014 for A1;
  SU Theorem 2(a) needs surjectivity, and the rule is (correctly) sourced to skinner2016 Theorem C, which does
  not.
- B2: p odd; red(p) good or multiplicative; irr(p); L(E,1) != 0 (lbcert); ub = ord_p(x) - ord_p prod c_q;
  closes iff v_an = 0. x is used only through `xcert`: descent row, period row and lbcert row are the minimal
  model of Cremona curve 1 (`sel_ok`, `per_ok`), `pin = pinned`, x = n0/den, x != 0 (repairs R-SAME, R-N0 of
  REFEREE_LEMMAS are in the code). For irr(p) and p not dividing #T (forced by irr(p)) ub = v_an.
- CM0 / CM0-3: CM discriminant from `elliscm`; CM0-3 excluded for discriminants -3, -12, -27 (the orders of
  Q(sqrt -3)); r = 0 certified.
- P2r0: `s15_p2.py` checks the same-curve condition, the pin (recomputed from `x_lo`, `x_hi`, den_bound),
  n != 0, #T and prod c_q recomputed, r1 = 0, r2 + s = 0, `cubic_certified` = 1, ord_2 S_an = 0. Rule as
  accepted in REFEREE_LEMMAS (Lemma S2 with contract (D1)-(D4)).
No closed row uses a floating-point value: the numeric `sha_round` of `bsd-research/data/bsd_verification.csv` only enlarges
P_C and serves as a cross-check (`anomaly` if it disagrees at an odd p).

Irreducibility. `ellisomat` decides irr(p); its completeness rests on Mazur 1978 Theorem 1 and Kenku
(mazur1978.md, secondary source, tag `sec` = M5a on 10134 rows). Independent certificate computed here: for
every closed non-CM class and every odd p in {3,5,7,11,13,17,19,37,43,67,163} there is a prime l < 400, l not
dividing pN, with a_l^2 - 4l a non-square mod p; then the characteristic polynomial of Frob_l has no root in
F_p, so E[p] is irreducible. This holds for all 3314 non-CM closed classes and all 11 primes. Hence irr(p)
for the closed classes does not depend on `ellisomat` or Kenku; Mazur's Theorem 1 (as quoted from the
exposition arXiv:2209.03153) is still needed for the primes outside that list, i.e. for the generic rule.
Non-blocking; see H3.

Period certificate (M1). `s15_period.py` brackets the real roots of 4x^3 + b2 x^2 + 2 b4 x + b6 by exact
sign changes and runs the AGM on outward-rounded intervals; the enclosure b_n <= AGM <= a_n (n >= 1) is
correct, and the code takes the hull of both sequences, so the order of the starting values does not matter.
The period formulas themselves (w1 = pi/AGM(sqrt(e1-e3), sqrt(e1-e2)) for disc > 0; the formulas with
a = 3e1 + b2/4, b = sqrt(3e1^2 + b2 e1/2 + b4/2) for disc < 0) have no lit locator: `cremona1997.md` contains
no AGM or Section 3.7 entry. REFEREE_LEMMAS (CITE-GAP C5) required the librarian to record them "before M1 is
treated as resolved by certificate"; `s15_coverage.py` line `RESOLVED_BY_CERT = {"M1", "M3"}` already treats
M1 as resolved. Defect R1. Numerical corroboration (not a proof): for every closed class the pinned x agrees
with PARI `lfun(E,1)`/(n_inf `E.omega[1]`) to relative 1e-8, and the x interval of the period file contains
2 pi Lambda(1)/(sqrt(N) Omega) recomputed from the lbcert and period endpoints.

## Item (3): B2 for type S rank 0, and the A2 -> B2 replacement. ACCEPT

Citation. jsw2017.md records the printed text of Theorem 7.2.1 (published version, p. 422, page image read):
odd p, good or multiplicative reduction at p, rho-bar irreducible, L(E,1) != 0, and (7.2.a)
ord_p #Sha(E/Q)[p^infty] <= ord_p(L(E/Q,1)/(Omega_E prod_l c_l(E))), Omega_E the Neron period. No
surjectivity, ordinarity or semistability; p = 3 allowed. The code's ub is exactly this right side
(x = L(E0,1)/Omega_E0 with Omega_E0 = n_inf w1 of the minimal model). Part (i) does not depend on Wan 2014b or
BSTW (those enter only (iii)), so the replacement removes the preprint dependence.
Generic rule (type S, r = 0, `xcert`): `generic_row` returns B2 and `prime_set` uses the NS set (`s_b2`);
5 and 7 are no longer forced into P_C and are covered by the generic argument above when they are outside it.
Correct.
Per pair (`decide`, block after tier A): applied only when the best tier A candidate carries PREPRINT (A2),
r = 0, type S, p >= 3, red(p) good or multiplicative, irr(p), x available, v_an = 0. Correct; A1 keeps
precedence (sorted by number of gaps), A2 stays as fallback when v_an != 0 or x is missing.
Latent defects (no current row affected):
- H1. The closing test of both B2 branches is `v_an == 0`; ub is not tested. The two agree only because
  irr(p) implies p does not divide #T. Fix: in `decide`, in the A2 -> B2 block and in the tier B block, close
  only if `v_an == 0 and ub == 0`, and write `anomaly` if `ub != v_an - 2*val(I["T0"], p)`.
- H2. `generic_row` drops M1 and M3 for the B2 rule when `I.get("ixc") or I.get("xcert")`. For a rank 0 class
  only `xcert` certifies x; `ixc` (rank 1 index rows) is irrelevant. Today `index_*.csv` and `c10_*.csv` do
  not exist, so no class is affected. Fix: in `generic_row`, use
  `[g for g in GAPS["B2"] if not (g in ("M1", "M3") and I["xcert"])]` for every B2 return, and keep the
  `ixc` test only for the C1 and CM1i returns.

## Item (3'): p = 3. ACCEPT, note N1

A1 at p = 3: skinner2016 Theorem C allows p >= 3 with no surjectivity. B2 at p = 3: JSW 7.2.1(i) allows every
odd p. Kato's condition (12.5.2) (image containing SL_2(Z_p)) is a hypothesis of Kato 2004 Theorem 12.5(4),
not of the cited JSW statement, so it need not be tested. 691 of the 724 B2 rows at p = 3 are supersingular
at 3 (a_3 in {0, 3, -3}); for these the inequality (i), not the equality (iii), is used, which is correct
because v_an = 0.
N1 (robustness, non-blocking). JSW attributes (i) to Kato's Euler system via its reference [39, Thm. 4.8]
(Perrin-Riou 2003 per the arXiv note), which was not opened. The recorded Stein-Wuthrich Theorem 8.1
(steinwuthrich2013.md) states the same divisibility only up to a factor supported on primes where rho-bar is
not surjective. Theorem A uses the stronger published form for every prime with irreducible but
non-surjective image (including the generic rule and p = 3). The citation is exact and published, so this
is not a defect; the librarian should open [39] and record its hypotheses.

## Item (4): rank, finiteness, certified Lambda(1). ACCEPT, editorial E1

- r_an = 0: lbcert row with j = 0, w = +1, `certified_nonzero` = 1, status ok, curve = class + "1", for all
  3330 classes; the lower endpoint `lo` of Lambda(1) is positive in every case, so L(E,1) > 0 and S_an > 0.
- lbcert has no review record (the ledger steps BSD.R2.LB.FIN10K and FIN500K were superseded without
  reviews). The j = 0 path, the only one used by Theorem A, was checked here against the notes (Section 2)
  and the code: Lambda(1) = (1 + w) sum a_n I_0(n h), h = 2 pi/sqrt(N), I_0(x) = e^-x/x obtained from the
  general formula as 1/x - (1 - e^-x)/x (only Gamma(1) = 1 enters; Euler's constant and the Euler-Maclaurin
  remainder are not used for j = 0); |a_n| <= d(n) sqrt(n) <= 2n; tail over n > M bounded by
  4 h^-2 e^-24 using (M+1)h > 24 and 1 - e^-h >= h/2 (h <= 1 since N >= 40); series in k cut at K with
  K + 2 >= 2 x_max and error 2 x_max^(K+1)/(K+1)! times sum |a_n|; exact power sums S_k; coefficient columns
  rounded outward with the sign split of s_k; pi by Machin with alternating brackets; output rounded outward
  to 12 decimals. No defect found. Software contract: `ellan`, `ellrootno` (the factor 1 + w is correct only
  for the true root number), `ellglobalred`, as in contract (D4) of the lemma file.
- rank E(Q) = 0 and Sha(E/Q) finite: kato2004.md Theorem 14.2(2), Corollary 14.3 (with modularity, ledger
  BSD.MOD, cited bcdt2001, PROVEN), and miller2011.md Theorem 4.4 as recorded in COVERAGE_SPEC Section 1.
  Within the closed classes finiteness also follows from the rows: Sha[p^infty] finite for p in P_C and 0 for
  p outside it.
- E1 (editorial, K29). No lit file for bcdt2001 (only the ledger review via zbMATH). The paper should cite the
  lbcert derivation (ledger notes Section 2) as part of the proof, since no proof file contains it.

## Item (5): ISO. ACCEPT

`bsd-research/proof/steps/BSD.R01.FORM.ISO.md` (verdict PROVEN before the cascade, REFEREE_GAPS Section 5):
if Sha(E)[p^infty] is finite, BSD(E,p) iff BSD(E',p) for E' Q-isogenous to E. All rules are applied to
E0 = curve 1; finiteness holds by item (4). The transfer applies to every curve Q-isogenous to E0, so the
truth of Theorem A does not depend on the completeness of the class list from `ellisomat`; only the printed
curve count (5549, equal to the count of `bsd-research/data/bsd_verification.csv` for these classes) does.
Full BSD for E': for every p, ord_p #Sha(E') = ord_p S_an(E') and Sha(E') is finite; S_an(E') > 0 (it is
S_an(E0) up to the isogeny factors, and S_an(E0) > 0); hence #Sha(E') = S_an(E').

## Item (6): preprints and unaccepted gaps. ACCEPT

Closed rows use only P2r0 (accepted id S2LEM), B2 (accepted id M2), A1, CM0, CM0-3 (no gap ids). S2LEM and M2
were accepted in REFEREE_LEMMAS subject to repairs R-SAME and R-N0, which are implemented
(`invariants`: `sel_ok`, `per_ok`, `xcert` requires x != 0; `s15_p2.py`: `curve_mismatch`, `zero_n`) and
re-verified here class by class. GZ1 is accepted but used by no closed row (all r = 0). No row of a closed
class uses BSTW 2024 (A2, A3, `SU2a|BSTW15`) or Wan 2014b. `accept_gaps` cannot close a P2 row other than
P2r0. The `sec` = M5a tag is not a gap id of the scripts; see item (2).

## CM0 and CM0-3 at primes dividing N. REPAIR R2

All 16 closed CM classes have a CM0 or CM0-3 row at an odd prime of (additive) bad reduction, 23 rows:
5408e (13), 5776g (19), 6400g (5), 6400h (5), 6400m (5), 6400r (5), 7056bq (3, 7), 7200d (3, 5),
7200e (3, 5), 7200ba (3, 5), 7200br (3, 5), 7744o (11), 7744p (11), 7744s (11), 5929a (7, 11),
8281g (7, 13). Several are primes ramified in the CM field (5776g at 19, 7744s and 5929a at 11, 7056bq and
8281g at 7). The rule is miller2011.md Corollary 3.2 (Rubin; "BSD(E,p) for all p >= 5") and
Proposition 3.3 (p = 3, field not Q(sqrt -3)). The specification put GAP CM on CM1s at bad p because Miller's
Theorem 3.1(3) is "recorded without a restriction to good p"; Corollary 3.2 is recorded in the same way and
rests on the same source (Rubin), but carries no gap. The treatment must be the same. Fix: the librarian
checks on the printed page of Miller (and, if possible, Rubin 1991) that Corollary 3.2 and Proposition 3.3
include primes of bad reduction, including primes ramified in K; otherwise in `decide` (CM, r = 0 branch)
give rule CM0 / CM0-3 the gap id CM when p divides N (`GAPS["CM0_bad"] = ["CM"]`), which leaves these 16 classes
conditional.

## Independent audit and traced sample

Method (one thread, 7 s for all 3330 classes; script not stored in the repository): for each closed class,
from the lbcert a-invariants, minimal model with PARI: conductor, root number, CM discriminant, `elllocalred`
for c_q and Kodaira data, ord_q Delta_min, split/non-split by a_q, Tamagawa product (compared with
`ellglobalred`), isogeny primes and torsion of every curve (`ellisomat`, `elltors`); the period row
(`ainvs_min` equal to the minimal model, den_bound = n_inf M0 g of the descent row), the unique n with n/den
in [x_lo, x_hi], x = n0/den, x > 0, S_an = x #T^2/prod c_q compared with `sha_round`; the required P of item
(1); the Frobenius irreducibility certificate of item (2); and for every row the hypotheses of its rule
(A1: good ordinary or multiplicative, irreducible, ram; B2: odd, good or multiplicative, irreducible,
v_an = 0; CM0: p >= 5; CM0-3: p = 3, field not Q(sqrt -3); P2r0: descent row r1 = r2 = s = 0, cubic certified,
ord_2 S_an = 0); and the generic rule. Result: 0 failures in 3330 classes.

Sample: 30 classes drawn with `random.Random(20261129).sample` from the closed classes sorted by
(conductor, label length, label). Reduction at bad primes: s split, n non-split, a additive. x = L(E0,1)/Omega
(pinned), S_an = analytic order of Sha (all 1). Every row of every class is listed.

| class | type | bad primes | #T | x | S_an | curves | rows (p: rule) | defects |
|---|---|---|---|---|---|---|---|---|
| 5024a | NS | 2a, 157n | 1 | 2 | 1 | 1 | 2:P2r0 3:A1 157:B2 | none |
| 5178j | S | 2s, 3n, 863n | 2 | 11 | 1 | 2 | 2:P2r0 3:A1 11:A1 863:A1 | none |
| 5190h | S | 2n, 3s, 5s, 173s | 2 | 5 | 1 | 2 | 2:P2r0 3:A1 5:A1 173:A1 | none |
| 5312l | NS | 2a, 83n | 1 | 2 | 1 | 1 | 2:P2r0 3:B2 83:B2 | none |
| 5376d | NS | 2a, 3s, 7n | 2 | 2 | 1 | 2 | 2:P2r0 3:A1 7:A1 | none |
| 5565e | S | 3n, 5s, 7s, 53s | 1 | 2 | 1 | 1 | 2:P2r0 3:A1 5:A1 7:A1 53:A1 | none |
| 5610w | S | 2s, 3n, 5n, 11n, 17n | 1 | 2 | 1 | 1 | 2:P2r0 3:A1 5:A1 11:A1 17:A1 | none |
| 5954g | S | 2s, 13n, 229n | 1 | 5 | 1 | 1 | 2:P2r0 3:B2 5:A1 13:A1 229:A1 | none |
| 6032b | NS | 2a, 13s, 29n | 1 | 4 | 1 | 1 | 2:P2r0 3:B2 13:A1 29:A1 | none |
| 6040c | NS | 2a, 5n, 151s | 2 | 1 | 1 | 2 | 2:P2r0 3:A1 5:A1 151:A1 | none |
| 6252a | NS | 2a, 3n, 521n | 1 | 1 | 1 | 1 | 2:P2r0 3:A1 521:A1 | none |
| 6510q | S | 2s, 3n, 5s, 7s, 31n | 2 | 10 | 1 | 2 | 2:P2r0 3:A1 5:A1 7:A1 31:A1 | none |
| 6834j | S | 2s, 3n, 17n, 67n | 1 | 40 | 1 | 1 | 2:P2r0 3:A1 5:A1 17:A1 67:A1 | none |
| 6888b | NS | 2a, 3s, 7s, 41n | 1 | 35 | 1 | 1 | 2:P2r0 3:A1 5:B2 7:A1 41:A1 | none |
| 7296e | NS | 2a, 3s, 19n | 2 | 9/2 | 1 | 2 | 2:P2r0 3:B2 19:A1 | none |
| 7392g | NS | 2a, 3s, 7s, 11s | 4 | 2 | 1 | 4 | 2:P2r0 3:A1 7:A1 11:A1 | none |
| 7568d | NS | 2a, 11n, 43s | 1 | 1 | 1 | 1 | 2:P2r0 3:A1 11:A1 43:A1 | none |
| 7568e | NS | 2a, 11s, 43n | 2 | 1 | 1 | 2 | 2:P2r0 3:B2 11:A1 43:A1 | none |
| 7964a | NS | 2a, 11n, 181n | 2 | 1/2 | 1 | 2 | 2:P2r0 3:B2 11:A1 181:A1 | none |
| 8174c | S | 2n, 61s, 67n | 1 | 2 | 1 | 1 | 2:P2r0 3:B2 61:A1 67:A1 | none |
| 8256br | NS | 2a, 3s, 43s | 1 | 2 | 1 | 1 | 2:P2r0 3:A1 43:A1 | none |
| 8482b | S | 2s, 4241n | 2 | 13/2 | 1 | 2 | 2:P2r0 3:A1 13:A1 4241:A1 | none |
| 8778q | S | 2s, 3s, 7n, 11n, 19s | 4 | 16 | 1 | 6 | 2:P2r0 3:A1 7:A1 11:A1 19:A1 | none |
| 8780a | NS | 2a, 5n, 439n | 1 | 2 | 1 | 1 | 2:P2r0 3:A1 5:A1 439:A1 | none |
| 8848b | NS | 2a, 7n, 79n | 2 | 1 | 1 | 2 | 2:P2r0 3:B2 7:A1 79:A1 | none |
| 8960t | NS | 2a, 5s, 7s | 2 | 3 | 1 | 2 | 2:P2r0 3:A1 5:A1 7:A1 | none |
| 9106b | S | 2n, 29n, 157s | 1 | 4 | 1 | 1 | 2:P2r0 3:A1 29:A1 157:A1 | none |
| 9376c | NS | 2a, 293n | 1 | 1 | 1 | 1 | 2:P2r0 3:A1 293:B2 | none |
| 9714b | S | 2n, 3n, 1619s | 2 | 1/2 | 1 | 2 | 2:P2r0 3:A1 1619:A1 | none |
| 9830a | S | 2n, 5n, 983s | 1 | 1 | 1 | 1 | 2:P2r0 3:A1 5:A1 983:A1 | none |

In every sampled class the generic rule is B2 (closed, accepted gap M2) and the Frobenius certificate exists
for all 11 odd Mazur primes. The sample contains no CM class; the 16 CM classes are covered by the full audit
and listed under R2.

## Defects and fixes

Blocking for Theorem A as stated:
- R1 (all 3330 classes; no row is expected to change). Period formulas without a locator (CITE-GAP C5 of
  REFEREE_LEMMAS), while `s15_coverage.py` (`RESOLVED_BY_CERT = {"M1", "M3"}`) and `s15_p2.py` (pin) already
  rely on them. Fix: the librarian records the AGM formulas for the real period and Im w2 in both sign cases
  with an exact locator (cremona1997 Section 3.7, or another printed source) in
  `bsd-research/research/lit/cremona1997.md` and states that they are the formulas of `s15_period.py`
  lines 100-101 and 117-118. Until then add a gap id `C5` to every row whose x or pin comes from the period
  file: in `s15_coverage.py`, B2 rows and the generic B2 row when `xcert` (append "C5" where M1 is removed),
  and `GAPS["P2r0"] = ["S2LEM", "C5"]`.
- R2 (16 CM classes). CM0 / CM0-3 at primes dividing N: printed-page check, or gap id CM, as above.

Hardening (latent, no current row affected): H1 and H2 (item 3); H3: add the Frobenius irreducibility
certificate to `pdata` in `s15_coverage.py` (for odd p in Mazur's list, irr(p) = 1 only with a prime l,
l not dividing pN, with a_l^2 - 4l a non-square mod p; otherwise irr(p) = 0), so that irr no longer rests on
`ellisomat` and Kenku.
Notes: N1 (JSW reference [39]); E1 (bcdt2001 lit file, lbcert derivation in a proof file). Counts: the period
shard for N = 3 mod 4 (`period_3.csv`) does not exist, so no class with N = 3 mod 4 can close; this lowers the
count (closed classes by N mod 4: 1642, 351, 1337, 0), it does not affect correctness. The software contracts
(PARI `ellrank`/`bnfcertify` (D1)-(D4), `ellan`, `ellrootno`, `elllocalred`, `elltors`, `ellap`; mpmath
interval arithmetic) must be listed in the paper as computational assumptions.

K29 list (facts used without a research/lit locator): AGM period formulas (R1); modularity (bcdt2001, ledger
citation only); Hasse bound and d(n) <= 2 sqrt(n) (textbook, lbcert); Tate-curve ramification criterion is
recorded only as quoted in skinnerurban2014.md and steinwuthrich2013.md. K30: no re-derivation of a recorded
result was found.

## Final verdict on Theorem A

REPAIR R1, R2. Every closed class has a complete chain for every prime: p = 2 by P2r0 (Lemma S2, accepted),
p = 3 and the other primes of P_C by A1 (Skinner Theorem C), B2 (JSW Theorem 7.2.1(i), printed p. 422) or
CM0/CM0-3 (Miller), the primes outside P_C by the generic rule B2 (or CM0), rank 0 and finiteness by Kato,
and the transfer to the class by ISO. The data agree with an independent recomputation in all 3330 classes.
After R1 (a locator, no new mathematics) the statement holds for the 3314 non-CM classes; after R2 it holds
for the 16 CM classes too, or they move to `conditional`.

## Strategy verdict: PROGRESS

The rank 0 part of the coverage now closes 3330 classes through published theorems only (Skinner Theorem C,
JSW Theorem 7.2.1(i), Miller/Rubin for CM, Kato for finiteness) plus two refereed lemmas (S2, R0) and
interval certificates whose j = 0 and period paths were checked; the switch from A2 to B2 for type S removed
the preprint dependence without adding a hypothesis that the data do not test. What is left for these classes
is a locator (R1) and one printed-page check (R2); neither needs new mathematics or new computation.
