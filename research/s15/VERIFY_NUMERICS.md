# Independent numerical check, step s15:numerics

Data under test: interim run of 15:30Z (files in `bsd-research/data/s15/`, `bsd-research/data/s15_inputs/`, `bsd-research/data/sel10k/sel10k_2part.csv`). Nothing was recomputed with the project scripts.

## Method
- Scripts: `bsd-research/experiments/s15_verify/` (`sample.py` draws the sample with seed 20261129, `mkinput.py` writes the PARI input, `verify.gp` recomputes, `bnf.gp` certifies class groups, `compare.py` compares with the data; raw recomputed output in `out.txt`, `out_bnf.txt`). PARI/GP, one thread, each run well under 2 minutes.
- For curve 1 of each class (the Cremona-labelled curve `<class>1`), starting from the integral model stored in the data: `ellminimalmodel`, conductor `ellglobalred`, `ellrootno`, `ellanalyticrank`, `lfun(E,1)` at 45 digits, Omega = (number of real components) x `E.omega[1]`, x = L(E,1)/Omega recognised as a rational with `bestappr` (residual below 1e-57 for every rank 0 curve), `elltors`, local Tamagawa numbers `elllocalred`, Sha_an = x #T^2 / prod c_p, `ellrank` (2-Selmer bound r1, r2, s), `ellisomat` (E[p] irreducible iff no isogeny degree from E divisible by p), `ellap`, `elliscm`. Reduction type: good if p does not divide N, multiplicative split/nonsplit if p || N and a_p = 1/-1, additive otherwise.
- `bnfcertify` (unconditional) on every irreducible factor of degree at least 2 of the 2-division polynomial, for each sampled curve whose p = 2 row is rule P2r0 (49 curves).
- Compared against: `generic.csv`, `coverage_*.csv` (every p in P_C: flags red, ap, ord, irr, tors, cp, T, cm and v_an), `exceptions.csv` (the sampled (class,p) row), `p2_r0.csv` (x, T, cprod, r1, r2, s, ord2_San, cubic_certified), `period_*.csv` (ainvs_min, omega_lo, x_claim), `sel10k_2part.csv` (ainvs, root, tors, tam, r1, r2, s, n0/(ninf M0 g)).
- Prime completeness for closed classes: every p with ord_p Sha_an > 0, p | prod c_p, p | #T or p | N must be in P_C or have a pair row.
- Not checked: flags `ram` and `surj` (meaning not stated in the data files). The label-to-curve identification (is `<class>1` really this model) could not be verified, because the PARI elldata package is not installed; conductor and minimal model were checked, the label was taken from the data.

## Sample (seed 20261129)
66 classes: closed 20 NS + 15 S + 5 CM (drawn only among classes whose generic status is closed AND whose pair rows are all closed; see finding F1 for why), 2 per exception code (E-P2, E-IDX, E-ADD0, E-TORS, E-REDUC, E-INPUT, E-CM, E-LB), 10 conditional. The list is the `class` column of the table below (also `bsd-research/experiments/s15_verify/sample.csv`). The first draw (generic status only) is kept in `sampleA_generic_status_only.csv`.

## Results
About 3030 individual field comparisons on the 66 curves: **0 numerical mismatches**. Specifically all of these agree with the data: conductor, minimal model, root number (also equal to (-1)^r), analytic rank, L(E,1)/Omega (against `x_claim`, `p2_r0.x`, and `n0/(ninf M0 g)`), Omega (against `omega_lo`), #T, prod c_p and each local c_p, a_p, reduction type, irreducibility of E[p], CM discriminant, ord_p Sha_an at every listed prime (including ord_3 = 2 for the E-LB curves 9800i and 8112h), ord_2 Sha_an of `p2_r0.csv`, and (r1, r2, s) of `ellrank` against `sel10k_2part.csv` and `p2_r0.csv`. Every recomputed Sha_an is an integer square. `bnfcertify` succeeded on all 49 P2r0 curves, matching `cubic_certified = 1`. No prime was silently skipped in the 40 closed classes (every p dividing N, #T, prod c_p or Sha_an numerator is in P_C and has a pair row).

| kind | class | r_an | N | root | L/Omega | T | prod c_p | ellrank (r1,r2,s) | primes with ord_p Sha_an>0 |
|---|---|---|---|---|---|---|---|---|---|
| closed-NS | 5180e | 0 | 5180 | 1 | 2 | 2 | 8 | [0,0,0] | - |
| closed-NS | 7636f | 0 | 7636 | 1 | 2 | 1 | 2 | [0,0,0] | - |
| closed-NS | 9204b | 0 | 9204 | 1 | 3 | 1 | 3 | [0,0,0] | - |
| closed-NS | 6880d | 0 | 6880 | 1 | 2 | 1 | 2 | [0,0,0] | - |
| closed-NS | 6040b | 0 | 6040 | 1 | 2 | 1 | 2 | [0,0,0] | - |
| closed-NS | 5320g | 0 | 5320 | 1 | 2 | 2 | 8 | [0,0,0] | - |
| closed-NS | 7444a | 0 | 7444 | 1 | 3 | 1 | 3 | [0,0,0] | - |
| closed-NS | 6960bf | 0 | 6960 | 1 | 2 | 2 | 8 | [0,0,0] | - |
| closed-NS | 9492c | 0 | 9492 | 1 | 2 | 1 | 2 | [0,0,0] | - |
| closed-NS | 9856a | 0 | 9856 | 1 | 0.5 | 2 | 2 | [0,0,0] | - |
| closed-NS | 6060d | 0 | 6060 | 1 | 2 | 2 | 8 | [0,0,0] | - |
| closed-NS | 6252a | 0 | 6252 | 1 | 1 | 1 | 1 | [0,0,0] | - |
| closed-NS | 8976be | 0 | 8976 | 1 | 12 | 1 | 12 | [0,0,0] | - |
| closed-NS | 5232b | 0 | 5232 | 1 | 0.5 | 2 | 2 | [0,0,0] | - |
| closed-NS | 5568bh | 0 | 5568 | 1 | 2 | 1 | 2 | [0,0,0] | - |
| closed-NS | 8040l | 0 | 8040 | 1 | 3 | 2 | 12 | [0,0,0] | - |
| closed-NS | 5952u | 0 | 5952 | 1 | 2 | 1 | 2 | [0,0,0] | - |
| closed-NS | 5380b | 0 | 5380 | 1 | 1 | 1 | 1 | [0,0,0] | - |
| closed-NS | 6536c | 0 | 6536 | 1 | 2 | 1 | 2 | [0,0,0] | - |
| closed-NS | 7360bb | 0 | 7360 | 1 | 10 | 1 | 10 | [0,0,0] | - |
| closed-S | 8201b | 0 | 8201 | 1 | 2 | 1 | 2 | [0,0,0] | - |
| closed-S | 8130b | 0 | 8130 | 1 | 1 | 1 | 1 | [0,0,0] | - |
| closed-S | 5610f | 0 | 5610 | 1 | 2 | 2 | 8 | [0,0,0] | - |
| closed-S | 9741b | 0 | 9741 | 1 | 3 | 2 | 12 | [0,0,0] | - |
| closed-S | 8854b | 0 | 8854 | 1 | 2 | 1 | 2 | [0,0,0] | - |
| closed-S | 7554d | 0 | 7554 | 1 | 2.5 | 2 | 10 | [0,0,0] | - |
| closed-S | 8710l | 0 | 8710 | 1 | 2 | 1 | 2 | [0,0,0] | - |
| closed-S | 5014b | 0 | 5014 | 1 | 3 | 1 | 3 | [0,0,0] | - |
| closed-S | 8710n | 0 | 8710 | 1 | 2 | 1 | 2 | [0,0,0] | - |
| closed-S | 8430a | 0 | 8430 | 1 | 2 | 1 | 2 | [0,0,0] | - |
| closed-S | 8742l | 0 | 8742 | 1 | 3 | 1 | 3 | [0,0,0] | - |
| closed-S | 9710b | 0 | 9710 | 1 | 2.5 | 2 | 10 | [0,0,0] | - |
| closed-S | 5370a | 0 | 5370 | 1 | 4 | 1 | 4 | [0,0,0] | - |
| closed-S | 6510q | 0 | 6510 | 1 | 10 | 2 | 40 | [0,0,0] | - |
| closed-S | 8682c | 0 | 8682 | 1 | 1 | 1 | 1 | [0,0,0] | - |
| closed-CM | 7744s | 0 | 7744 | 1 | 2 | 1 | 2 | [0,0,0] | - |
| closed-CM | 5408e | 0 | 5408 | 1 | 1 | 2 | 4 | [0,0,0] | - |
| closed-CM | 6400g | 0 | 6400 | 1 | 1 | 2 | 4 | [0,0,0] | - |
| closed-CM | 7056bq | 0 | 7056 | 1 | 4 | 2 | 16 | [0,0,0] | - |
| closed-CM | 7200e | 0 | 7200 | 1 | 2 | 2 | 8 | [0,0,0] | - |
| exc-E-P2 | 7604b | 1 | 7604 | -1 | - | 1 | 1 | [1,1,0] | - |
| exc-E-P2 | 5400t | 1 | 5400 | -1 | - | 1 | 4 | [1,1,0] | - |
| exc-E-IDX | 5085j | 1 | 5085 | -1 | - | 1 | 6 | [1,1,0] | - |
| exc-E-IDX | 8172a | 1 | 8172 | -1 | - | 1 | 12 | [1,1,0] | - |
| exc-E-ADD0 | 9360bg | 0 | 9360 | 1 | 6 | 1 | 6 | [0,0,0] | - |
| exc-E-ADD0 | 9850c | 0 | 9850 | 1 | 0.6666666666 | 3 | 6 | [0,0,0] | - |
| exc-E-TORS | 5010h | 0 | 5010 | 1 | 7 | 7 | 343 | [0,0,0] | - |
| exc-E-TORS | 7770j | 0 | 7770 | 1 | 2 | 3 | 18 | [0,0,0] | - |
| exc-E-REDUC | 9200v | 0 | 9200 | 1 | 1 | 1 | 1 | [0,0,0] | - |
| exc-E-REDUC | 7260n | 0 | 7260 | 1 | 6 | 2 | 24 | [0,0,0] | - |
| exc-E-INPUT | 9926c | 1 | 9926 | -1 | - | 1 | 1 | [1,1,0] | - |
| exc-E-INPUT | 5795c | 1 | 5795 | -1 | - | 2 | 4 | [1,1,0] | - |
| exc-E-CM | 6075u | 0 | 6075 | 1 | 2 | 1 | 2 | [0,0,0] | - |
| exc-E-CM | 5292j | 0 | 5292 | 1 | 3 | 1 | 3 | [0,0,0] | - |
| exc-E-LB | 9800i | 0 | 9800 | 1 | 18 | 2 | 8 | [0,0,0] | 2 |
| exc-E-LB | 8112h | 0 | 8112 | 1 | 9 | 2 | 4 | [0,0,0] | 2 |
| conditional | 9290c | 1 | 9290 | -1 | - | 2 | 8 | [1,1,0] | - |
| conditional | 9018h | 1 | 9018 | -1 | - | 1 | 5 | [1,1,0] | - |
| conditional | 6790a | 1 | 6790 | -1 | - | 2 | 4 | [1,1,0] | - |
| conditional | 5274f | 1 | 5274 | -1 | - | 1 | 6 | [1,1,0] | - |
| conditional | 5175x | 0 | 5175 | 1 | 18 | 1 | 18 | [0,0,0] | - |
| conditional | 9555i | 0 | 9555 | 1 | 7 | 1 | 7 | [0,0,0] | - |
| conditional | 6216j | 1 | 6216 | -1 | - | 2 | 120 | [1,1,0] | - |
| conditional | 8981a | 1 | 8981 | -1 | - | 1 | 3 | [1,1,0] | - |
| conditional | 7994b | 1 | 7994 | -1 | - | 1 | 3 | [1,1,0] | - |
| conditional | 5643d | 1 | 5643 | -1 | - | 3 | 3 | [1,1,0] | - |

## Findings
**F1 (status inconsistency, not numerical).** In `generic.csv` 7536 classes have status `closed` (all r = 0), but 4206 of them have at least one pair row in `coverage_*.csv` with status other than closed: E-ADD0 4296 rows, E-TORS 302, E-REDUC 294, E-P2 261, E-LB 23, E-CM 18, and 2 conditional A2 rows. By type: NS 3902 of 5530, S 284 of 1970, CM 20 of 36. Of the 40 classes first drawn using generic status only, 24 were affected. Example: class 5184v, generic status closed (rule B2, P_C = 2 3), pair row p = 3 is `exception E-ADD0` ("odd additive p: no certified C1-0 index"), also present in `exceptions.csv`. So `closed` in `generic.csv` cannot be read as "all primes closed" for these classes. Numerical content of those rows (reduction type, c_p, T, v_an) is correct; the label is what disagrees. Only the 3330 classes closed at every prime (NS 1628, S 1686, CM 16) satisfy the task definition.

## Verdict
INCONSISTENT: the numerical content is consistent (0 mismatches), but the class-level status `closed` in `generic.csv` contradicts the pair-row status for 4206 of 7536 closed classes (F1; full list = classes with `generic.csv` status closed and any `coverage_*.csv` row not closed).
