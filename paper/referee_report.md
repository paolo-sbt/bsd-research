# Referee report on `bsd-research/paper/main.tex` (arXiv readiness)

Material checked: `bsd-research/paper/main.tex` (all 720 lines), `bsd-research/paper/generated/*.tex`, a rebuild of the
paper from a copy of the sources (bibliography, log), the figure files, the data files `bsd-research/data/s15/coverage_K.csv`,
`generic_K.csv`, `exceptions_list.csv`, `bsd-research/data/lbcert/`, `bsd-research/data/s15_inputs/accepted_gaps.txt`; the
reports `bsd-research/research/s15/REFEREE_COVERAGE.md`, `REFEREE_C5.md`, `REFEREE_LEMMAS.md`, `VERIFY_NUMERICS.md`,
`INPUTS_RUN.md`; `bsd-research/proof/s15/LEMMAS_S15.md`; the rank-2 reports `bsd-research/research/s16/REFEREE_TRACK_B.md`,
`TRACK_B_A.md`, `TRACK_B_B.md`, `TRACK_B_D.md`, `TRACK_B_E.md`, `bsd-research/research/experiments/TRACK_B/f/REPORT.md`;
and the literature records in `bsd-research/research/lit/`.

## What was verified and found correct

- Every count macro of `generated/counts.tex` agrees with the data files: 3884 closed classes (all rank 0; 3740 close at 2
  by P2r0, 144 by P2r0e), 20 conditional, 15443 exception; pairs 33479 closed, 60130 conditional, 24049 exception; the
  row and column sums of Tables 2-5 and 7 are consistent (methods, exceptions, rank, Sha, conductor). Analytic rank is certified
  for all 19347 classes of the range (8536 with j = 0, 10811 with j = 1).
- The closed classes use only the rules A1, B2, P2r0, P2r0e, with empty residual gap lists; no preprint, no CM rule, no
  rank-1 rule enters Theorem A. The 57 closed pairs with v_an = 2 at an odd prime are all A1 (an equality theorem), so
  they are correct.
- The cited theorem statements used by Theorem A (Skinner Theorem C, JSW Theorem 7.2.1(i) on the printed p. 422, Kato
  Theorem 14.2(2), Miller Theorem 4.4, Lemma S2 including part (e), Lemmas N, P, R0, ISO, the AGM formulas of
  Cremona Section 3.7 for Omega) match the literature records and the accepted reviews.
- The appendix proofs agree with `bsd-research/proof/s15/LEMMAS_S15.md` (Lemma S2(e) is there and was accepted); I
  rechecked the algebra of Lemmas N, T, GZ1(c)-(g), R1b, the formulas for Q_D and q_1 in Section 6.3 in terms of
  Lambda, Lemma ms(e) (cusp equivalence) and Steps 1-7 of Lemma ISO: no error.
- Rank-2 section (Section 9): the binding wording of `REFEREE_TRACK_B.md` is respected ("we propose and test", the factor #Sha is
  untested, (A2) is reported as refuted, (A2') is tested on 8636 out-of-sample items, the p-adic test is inconclusive,
  no combined chance figure, novelty unsettled). All other numbers of Section 9 agree with the reports, including the
  three flagged by the author: 14200 items for t_0 = t_1 = 0 (TRACK_B_A Section 4.2), 9129 nonzero items and 7625
  failures (but see item 9), primes 7 <= l < 600 (TRACK_B_A Section 3, item 5).
- No absolute path, no personal data, no mention of the means used to organise the work in the PDF text (but see
  item 16 for wording and for the data files).

## Items

### MUST (correctness, honesty)

1. **Abstract, sentence "For the remaining classes we prove the p-part of the formula for every prime p except an explicit
   list of 24049 pairs ... and we identify 60130 further pairs whose p-part holds under an explicitly named hypothesis".**
   This says that the p-part is proved at every non-exception prime, including the conditional ones, and it ignores the
   generic pseudo-pairs. In the data the generic row (all primes outside P_C) is not closed for any rank-1 class
   (9697 conditional, 1114 E-INPUT) and for 17 rank-0 classes. Fix: "For the remaining classes we prove the p-part for
   every pair (class, p) of status closed (33479 pairs, and all primes outside a finite set when the generic rule is
   closed); 60130 further pairs, and the primes outside the finite set for every rank-1 class, are proved under
   explicitly named hypotheses; 24049 pairs are open, each tagged with its obstruction."

2. **Title and first sentence of the abstract overclaim.** "The Birch and Swinnerton-Dyer formula for elliptic curves
   over Q of conductor below 10^4 and analytic rank at most one" and "We extend the computer-assisted verification ...
   to the range 5000 <= N < 10000" suggest the full formula for all such curves; it is proved for 3884 of the 19347
   classes (6479 of 31916 curves), all of rank 0. Fix: a title such as "The Birch and Swinnerton-Dyer formula for 3884
   isogeny classes of elliptic curves of conductor between 5000 and 10000" (or "... : partial results for conductor
   below 10^4"), and in the abstract "We extend ... to 3884 isogeny classes of conductor 5000 <= N < 10000, and prove
   the p-part ... for many further pairs".

3. **Introduction, "What is new", last paragraph (line 91): "For the odd primes in rank 1 the pairs are at best
   conditional, on the hypotheses C1, M4 and M4s".** False: 5171 rank-1 pairs are closed by rule A4 (JSW Theorem 1.2.1)
   and 2 by CM1s (Table 2, rows A4|A3 and CM1s; checked in `coverage_K.csv`). Fix: "For the odd primes in rank 1, the
   pairs closed by the equality theorems A4 (and CM1s) are proved; every pair that needs the Heegner index bound C1 is
   at best conditional, on C1, M4 and M4s."

4. **Section 6.7 (Verification), scope of the two checks.** (a) The first sentence says both checks "were made on the
   data of the final run"; the next paragraph says the recomputation used "the data of an interim run". (b) The last
   sentence says that for the P2r0e classes and the classes with N = 3 mod 4 "the guarantee is the independent
   recomputation above together with ... Lemma S2(e)". This is not so: the recomputation (`VERIFY_NUMERICS.md`) was made
   on a run in which no class with N = 3 mod 4 could close and no P2r0e row existed; every closed class of its sample
   has N not = 3 mod 4 and `ellrank` output (0,0,0); it also did not check the flag ram(p). Of the 3884 classes of
   Theorem A, 570 (446 with N = 3 mod 4, and 124 further P2r0e classes; 144 P2r0e classes in all) are covered by
   neither check. Fix (preferred, before posting): rerun the class-by-class recheck on all 3884 classes (the earlier
   run took seconds) including the rule P2r0e (s = 2, ord_2 S_an = s, certified fields) and store its code; then state
   "all 3884 classes were rechecked". Otherwise state the numbers above exactly, delete "on the data of the final run",
   and say that these 570 classes rest on the rules and lemmas without an independent recheck.

5. **Section 10 (Data and code), "All data and scripts needed to reproduce every statement are in the repository".**
   The code of the class-by-class recheck of Section 6.7 is not in the repository, and the recomputation scripts
   (`bsd-research/experiments/s15_verify/`) are not listed. Fix: add both to the repository and to the list, or weaken
   the sentence.

6. **Theorem B(iii): "the hypotheses listed for that pair in data/s15/exceptions_list.csv (a subset of those in
   Table 1)".** The reason strings of the conditional rows also list the identifiers M2 and GZ1, which are not in
   Table 1 (e.g. row `5004a1,5004a,3,conditional,"rule C1 applies; unresolved: C1+GZ1+M1+M2+M3+M4+M4s+Q1PIN"`; M2
   occurs on 54739 rows, GZ1 on 54773). Fix: either remove the identifiers M2, S2LEM, GZ1, C5 from the reason strings
   when the file is written, or write in (iii) "the hypotheses listed for that pair in ..., other than M2, S2LEM, GZ1,
   C5 (which are proved in Appendix A); these are among those of Table 1".

7. **Section 4.3 (p = 2), rule P2r0, last paragraph: "The method follows [miller2011, Theorem 7.1] and
   [creutzmiller2012, Section 7.1] for N < 5000".** Section 7.1 of Creutz-Miller concerns second l-isogeny descents for
   l = 5, 7 and contains no 2-primary descent (`research/lit/creutzmiller2012.md`). Fix: delete the Creutz-Miller
   reference here (Miller Theorem 7.1 is the right one).

8. **Section 9.5, "in Darmon's form \cite{bks2025,darmon1992}".** `darmon1992` (Invent. Math. 110, Heegner points) is
   not the source of the modular-symbol form with J_S R_S; that form is Conjecture 2.4 of Darmon's survey "Euler systems
   and refined conjectures of Birch-Swinnerton-Dyer type", as recorded in bks2025 Remark 2.7
   (`research/lit/bks2025.md`, `mazurtate1987.md`). Fix: cite bks2025 Remark 2.7 alone, or add the survey to the
   bibliography with verified data; remove `darmon1992` from this sentence.

9. **Section 9.4, prime-level test: "(A2) ... fails on 7625 of the 9129 items with nonzero right-hand side".** The count
   7625 is for kappa = 1 only (`TRACK_B_A.md` Section 4.2: "A2 as stated (no factor n_l, kappa = 1) fails on 7625");
   (A2) allows one constant among ten. Fix: "with kappa = 1 it fails on 7625 of the 9129 items; the item 389a1, l = 53,
   q = 13 excludes all ten admissible constants +-1, +-2, +-1/2, +-4, +-1/4", and list the ten constants where (A2) is
   stated ("kappa one constant" is too vague for a refutation).

10. **Section 9.4, p-adic formula: "to 10-36 decimal digits".** 13 of the 193 items (split primes 3 and 5) reached only
    9.1-9.8 digits (`TRACK_B_B.md` Section 4.2). Fix: "to at least 9 decimal digits (180 of the 193 to at least 10,
    17 to at least 30)"; the same in Table 8 if a precision is added there.

11. **Introduction, "What is new": "a certified computational pipeline in which every real quantity read as a rational
    number is enclosed in interval arithmetic".** Contradicted by the flags Q1PIN, M1, M3 (Table 1, Section 6.8):
    floating-point values are used on conditional rows. Fix: "... in which every real quantity used by a closed pair is
    enclosed in interval arithmetic; the rows that use floating-point values are flagged".

### SHOULD (presentation)

12. **Abstract, list of methods.** "Kolyvagin in the corrected form of Lawson-Wuthrich": Lawson-Wuthrich correct the
    Heegner index bound of GJPST Theorem 3.5 / Miller Theorem 5.3, not Kolyvagin's theorem. "Kato's bound in the form of
    Jetchev-Skinner-Wan for semistable curves of rank zero": rule B2 is used for all rank-0 curves with good or
    multiplicative reduction at p (1166 closed B2 rows in closed classes, many of type NS). Skinner-Urban is not used by
    any closed pair (Section 4.4, note (i)). Rewrite the sentence after the actual rule profile of the closed pairs.

13. **Theorem A label "[unconditional]".** Theorem A rests on the software contract (D1)-(D4), including the documented
    but unverified unconditionality of the Selmer computation of `ellrank` (Section 6.5: which fields it uses was not
    verified), and on the computational theorem of Agashe-Ribet-Stein. The Remark explains the word, but a reader of the
    statement takes it literally. Drop the label, or write "(no hypothesis of Table 1)", and name the computational
    assumptions once in the abstract.

14. **Prior work (Section 1).** (a) The introduction says the proof of GJPST Theorem 3.5 "contains an error", Section 4.6
    says the theorem "is not correct as printed"; use one formulation (the proof contains an error in Lemma 5.4; Lawson-
    Wuthrich prove a corrected statement with additional exclusions). (b) "Miller proved: ..." should say that Miller's
    Theorem 1.2 depends on his Theorem 5.3 and was repaired for N < 5000 by Lawson-Wuthrich Section 5. (c) The theorem
    numbers of GJPST (1.4, 1.5, 2.1, 3.5, Lemma 5.4) come from the authors' draft (`research/lit/gjpst2009.md`); check
    them against the Math. Comp. version before posting.

15. **Bibliography.** The style drops `eprint`, so the preprints print without any identifier: bstw2024 (add
    arXiv:2409.01350v2), wan2014withdrawn (arXiv:1411.6352, and say "withdrawn"), zywina2015surj (arXiv:1508.07661),
    sakamoto2022 (check for a journal version). lawsonwuthrich2015 should be the published chapter (Springer Proc. Math.
    Stat. 188 (2016), 373-399, DOI 10.1007/978-3-319-45032-2_11, as recorded in `research/lit/lawsonwuthrich2015.md`),
    with the arXiv number. bks2025 lacks volume and pages; kolyvagin1990 lacks the publisher (BibTeX warning).
    silverman1990 is cited only to say it is not used: remove it. silverman1986 is the first edition, while the record
    `research/lit/silverman_aec.md` concerns the second (2009) and the locators are unverified: choose one edition and
    verify the locators (VIII.5.6, VIII.9). Uncited names: "Bruin" (Section 6.4), "Burns-Macias Castillo", "Mazur-Rubin"
    (Section 9.5): cite or drop. bcdt2001 has no literature record; add one.

16. **Wording that describes how the work was organised, not the mathematics.** Line 203 "taken from the accepted proof
    file"; line 241 "It is time-boxed."; line 445 "not completed in the allotted time"; line 537 "written from memory of
    the primary text" (write "our candidate, not checked against the primary text"); line 691 "supplied and refereed";
    lines 91 and 208 "work in progress"; line 254 "are no longer forced"; line 390 "Referee-style recheck", "an earlier
    run", "the repairs that the final run incorporates"; line 582 "now including". The "accepted identifiers" and the
    file `accepted_gaps.txt` (lines 109, 137) are bookkeeping; say instead that the hypotheses M2, S2LEM, GZ1, C5 are
    discharged by the lemmas of Appendix A and the formulas of Cremona. In the data files the reason strings contain
    internal job numbers ("R30 row missing", 8686 rows of `exceptions_list.csv`, also `coverage_K.csv`, `generic_K.csv`):
    replace by "Heegner index row missing".

17. **Name collisions.** "C1" is a rule, a flag (Lawson-Wuthrich reading) and, in Section 4.6 and in (G5) of Lemma 10,
    "gap C1 of Section 4.3" for the height normalisation theta. Replace the last by "(H1) of Section 4.3".

18. **Introduction, line 91.** The paragraph says three times that no rank-1 class is closed; keep one sentence and the
    reason, and move the list of missing inputs to Section 4.3.

19. **Section 4.5, "the closed rows use only A1, A4, B2, CM0-3, CM1s, P2r0 and P2r0e".** Correct for closed pairs; for the
    closed classes of Theorem A the rules are only A1, B2, P2r0, P2r0e. State both.

20. **Tables and figures.** All eight tables float to the last pages of the PDF (pp. 36-38), far from their first
    reference (Table 1 is cited on p. 3); use [htbp] with \FloatBarrier or \clearpage at section ends. Table 3 (tab:rank)
    caption "of S" but the first two columns are for all N < 10^4; Table 4
    counts classes, say so in the caption; Figure 1 caption says "over the curves of S" while the table it summarises
    counts classes: check which and align. Neither figure has axis labels (only tick labels are present in the PDF
    files). In the list of exception codes, mark the codes that do not occur in the final run (E-SS3, E-NORAM, E-RANK,
    anomaly). Overfull boxes in the build: lines 141 (Table 1), 502 (formula after Conjecture 15), 559-563 (Table 8,
    71.8 pt), 662, 703.

21. **Section 9, further precision.** (a) Line 529: the sentence "Let l ... and for t_j(l) = ..." is incomplete. (b) t_0 =
    (a_l - 2) mu(0)/2 vanishes identically in positive rank, so only t_1 is a test (`TRACK_B_A.md` Section 1); say so.
    (c) Give the definition of the tame height h_l (from `TRACK_B_A.md` Section 1: R = (alpha/D^2, beta/D^3), lambda_l(R) =
    log_l(alpha/beta mod l), h_l(P) = (c o)^-2 lambda_l(o c P)); without it the test is not reproducible from the paper.
    (d) "Only 243 of the 1969 rank-2 classes with N < 10^4": add "(all those with N < 3000)". (e) The `ellpadicbsd`
    sentence should also record the rank-0 curves y^2 = x^3 +- 4x (factor 2) and y^2 = x^3 + x (factor 4), as in
    `REFEREE_TRACK_B.md` Section 2.8. (f) The opening of Section 9 says the statements describe "finite computations in
    exact arithmetic"; the p-adic test is a finite-precision p-adic computation: say so. (g) Section 9.5: "the
    observations ... matches" (grammar). (h) Section 9.3: add the cost bound (sum of l_i l_j at most 1.5 * 10^6).
    (i) Rank-3 remark: the reviewed figures (two curves, 29 triples) are now superseded in `TRACK_B_E.md` by a run on 14
    curves (205 triples with nonzero determinant), which has not been reviewed; either write "on the first two curves
    tested" or update after a review; replace "consistent with, but does not support, any claim" by "no claim is made".

22. **Statements of non-access.** Section 4.1 (Mazur's theorem "taken from a secondary source", flag M5a), Section 6.8
    and Table 1 list sources whose printed text was not read (Mazur 1978 Theorem 1, the published page of Lawson-Wuthrich
    Theorem 14, the journal versions of GJPST, Miller, Creutz-Miller, Kolyvagin 1990, Cassels 1965). Before posting, check
    at least Mazur 1978 Theorem 1 and Lawson-Wuthrich Theorem 14 on the printed page (this would remove M5a and part of
    C1); collect the remaining ones in one paragraph of Section 6.8 instead of repeating them in the text.

23. **`bsd-research/paper/README.md` is out of date.** It describes `% PENDING:` and `% TODO-LEMMAS` markers that no
    longer exist and says that "No count is written anywhere else in main.tex", while 14, 3, 66, 3030, 49 and all the
    numbers of Section 9 are written in the text. Update it.

24. **Front matter and availability.** The author line "Millennium Research Lab" names no person; arXiv requires named
    authors who take responsibility for the content. Section 10 gives repository paths but no URL or archive identifier;
    add a permanent location (with the checksum file `data/MANIFEST.sha256`).

## Summary

The mathematics of Theorem A is sound as far as checked: every closed class has a complete chain through published
theorems and the accepted lemmas, and the counts are those of the data. The paper is not ready for posting because the
abstract and title overstate the result (items 1, 2), one statement about rank 1 is false (item 3), the verification
section claims a coverage it does not have for 570 of the 3884 classes (item 4), and four citations or numbers are wrong
(items 7-10). All of these are wording fixes except item 4, which is best settled by rerunning the class-by-class recheck
on all closed classes.

MUST: 11 (items 1-11). SHOULD: 13 (items 12-24).


## Response

All items were applied to `main.tex` unless stated otherwise.

MUST
1. Abstract rewritten: proved pairs, conditional pairs and open pairs are stated separately; rank-1 classes are said to depend on named hypotheses for the generic primes and to be open at 2.
2. Title now names the 3884 classes with 5000 <= N < 10^4; abstract opens with Theorem A (rank 0 only) and treats Theorem B separately.
3. Introduction: pairs closed by A4 (5171) and CM1s (2) are stated as proved; only C1-pairs are conditional.
4. Section 6.7 rewritten: (a) the 66-class sample, with its scope (earlier data, no P2r0e, no N = 3 mod 4, ram(p) unchecked); (b) the recheck of all 3884 closed classes (15879 pair rows, 0 disagreements) with its stated limits, taken from `research/s15/RECHECK_ALL.md`. Wording "data of the final run" removed.
5. Section 10: scripts of the recomputation and of the full recheck added to the list; the opening sentence narrowed.
6. Theorem B(iii): M2, S2LEM, GZ1, C5 are excluded from the hypotheses, with the reason.
7. Creutz-Miller Section 7.1 removed from rule P2r0; Simon's paper and the PARI function are cited.
8. Section 9.5: the modular-symbol form is cited to bks2025 Remark 2.7; darmon1992 is cited only for the Heegner-point analogue (Conjecture 2.3, as transcribed in the literature record).
9. 7625 is stated for kappa = 1; the ten constants are listed in (A2); 389a1, l = 53, q = 13 excludes all ten.
10. "at least 9 decimal digits (180 of 193 to at least 10, 17 to at least 30)".
11. "every real quantity used by a closed pair"; flagged floating-point rows mentioned.

SHOULD
12. Abstract method list rewritten after the rule profile (Skinner, JSW Theorem 7.2.1(i), 2-descent, Cassels pairing).
13. Theorem A label is now "no hypothesis of Table 1"; computational assumptions named in the abstract and Remark.
14. Prior work: one formulation of the GJPST error (Lemma 5.4), Miller Theorem 1.2 dependence, note that GJPST numbers come from the authors' draft.
15. Bibliography: eprint printed by the style; bstw2024 v2, wan2014 (withdrawn), zywina2015surj with arXiv ids; lawsonwuthrich2015 is now the published chapter (vol. 188, pp. 373-399, 2016) with the arXiv id; bks2025 number and pages; silverman1990 and the names Bruin, Burns-Macias Castillo, Mazur-Rubin removed from the text. NOT done (no data in lit/bib): DOI of Lawson-Wuthrich, publisher of kolyvagin1990 (BibTeX warning remains), journal version of sakamoto2022, edition and locators of silverman1986, literature record for bcdt2001, volume of bks2025.
16. Process wording removed (accepted proof file, time-boxed, allotted time, from memory, supplied and refereed, work in progress, no longer, referee-style, earlier/final run, now including); identifiers M2, S2LEM, GZ1, C5 described as discharged by Appendix A and Cremona's formulas. In `data/s15/*.csv` and `scripts/s15_coverage.py`, the internal job-number strings in the reason fields are replaced by "Heegner index row missing" and "floating-point Heegner index".
17. "gap C1 of Section 4.3" replaced by (H1) of Section 4.3 (two places).
18. Introduction paragraph on rank 1 condensed to one statement; the list of missing inputs stays in Section 4.3.
19. Section 4.5 states the rules of the closed pairs and of the closed classes separately.
20. Tables and figures: [htbp] and \FloatBarrier at section ends (Table 1 on p. 5, results tables on pp. 19-21); captions of Tables 3, 4, 5 and both figures corrected; unoccurring codes marked; overfull boxes removed (largest remaining 2.8 pt, Table 1). The figure files already carry axis labels (y-label in both, x-label in the first; the second has prime-group tick labels); they were not regenerated.
21. Section 9: incomplete sentence fixed; t_0 vanishes identically; tame height defined; "all those with N < 3000"; ellpadicbsd factors 2 and 4 recorded; finite-precision p-adic computation stated; grammar; cost bound 1.5*10^6; rank-3 remark rewritten with the numbers of TRACK_B_E.md (14 curves, 25 pairs, 250 triples, 157 relations, 205 triples with nonzero determinant), labelled as a first run not independently recomputed, no claim.
22. Non-access statements collected in the bullet list of Section 6.8, including Mazur Theorem 1 and Lawson-Wuthrich Theorem 14; repetitions in Section 4.1 shortened. The printed pages themselves were not checked (no access).
23. README updated.
24. Author line unchanged (author policy). Permanent archive location: placeholder comment `% PENDING:archive-id` in Section 10; the checksum file is named.

Not applied: the p-adic result stays INCONCLUSIVE and the Sha-factor test (target G) is not included, as required by `research/s16/REFEREE_TRACK_B.md`.
