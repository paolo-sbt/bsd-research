# Track B, target (b): the p-adic leading term at rank 2 (KNOWN-CONJECTURE-TEST)

Step s16:B-b. Status of every statement below: numerical test of a published conjecture; nothing is proved.
Scripts: `bsd-research/experiments/s16_b_b/` (README there). Data: `bsd-research/data/s16_b_b/`
(`items.csv`, `summary.json`, raw shard files `t1.txt`, `t3.txt`, `t2l.txt`, `t2m.txt`, `t2s.txt`,
direct validation files `val_direct_t2.txt`, `val_direct_t3.txt`, `pilot_ss.txt`, and `norm_recheck.txt`).

## 1. Statement tested, with normalisations

Setting. E/Q an elliptic curve of rank 2 (curve number 1 of its class in the tables), conductor N, P_1, P_2 a basis of
E(Q) modulo torsion, p >= 3 a prime with p^2 not dividing N. Tam = product of the Tamagawa numbers, t = #E(Q)_tors,
c_inf = number of connected components of E(R), Omega^+ = the least positive real period (`E.omega[1]`), so that the
period of the Birch and Swinnerton-Dyer formula is c_inf * Omega^+.

Objects (PARI/GP 2.19.1; definitions quoted from its documentation, which is the only source used for them).
- L_p: the p-adic L-function as a function on characters chi^s of Z_p^*, with derivatives
  L_p^(r)(E, chi^0) = integral over Z_p^* of log_p(a)^r d mu(a); `ellpadicL(E,p,n,,r)`. At an ordinary prime it is the
  projection on the unit-root eigenspace and (1 - 1/alpha)^(-2) L_p(E, chi^0) = L(E,1)/Omega^+ (alpha the unit root of
  x^2 - a_p x + p). At a supersingular prime it has values in D = H^1_dR(E/Q) tensor Q_p, with
  (1 - F/p)^(-2) L_p(E, chi^0) = (L(E,1)/Omega^+) omega, and is returned in the basis (omega, F omega).
- Heights: the cyclotomic p-adic height h of `ellpadicheight`, with pairing <P,Q> = (h(P+Q) - h(P-Q))/4; in the good
  ordinary and nonsplit cases h = [f,g].[1,-s_2] with s_2 = `ellpadics2`; in the split multiplicative case
  h = [f,g].[1, -s_2 + 1/(u^2 log_p q_E)] with (u^2, u, q_E) the Tate parameters of E over Q_p.
  R_p := det(<P_i,P_j>) = `ellpadicregulator(E,p,n,[P_1,P_2])` (a vector of D in the supersingular case).
- [r_p, B_p] := `ellpadicbsd(E,p,n)`.

Conjecture as restated in `research/lit/mtt1986.md` (secondary source; primary text not accessed), written in the
variable s: since T = kappa(gamma)^s - 1 and Reg_gamma = Reg/(log_p kappa(gamma))^r, the leading-term formula there is
equivalent to the generator-free form
  (1/r!) (d/ds)^r L_p = eps_p * #Sha * Reg_p * Tam / t^2   (good ordinary, eps_p = (1-1/alpha)^2; nonsplit, eps_p = 2),
  (1/(r+1)!) (d/ds)^(r+1) L_p = S_p * #Sha * Reg_p * Tam / t^2   (split, S_p = log_p(q_E)/ord_p(q_E)),
with the L-function normalised by the Birch and Swinnerton-Dyer period.

Statement B1 (what is tested). For E of rank 2, a saturated basis, and p >= 3 good or multiplicative:
 (i) r_p = 2, and r_p = 3 when the reduction at p is split multiplicative;
 (ii) R_p != 0 and rho_p := B_p / R_p equals Sha_an(E) (componentwise in the supersingular case).
Because `ellpadicbsd` turned out to carry a wrong rational constant for some curves (Section 5), the statement that
the verdict refers to is (i) together with the explicit form (ii') below, in which every constant is taken from the
tables: rho_p = Sha_an is used where it holds, and where rho_p = 2 the explicit form is recomputed at full precision.

Second computation, explicit form (ii') (used to fix what `ellpadicbsd` returns). With the raw derivatives:
 - good ordinary:  L_p^(2)/2 = c_inf * (1-1/alpha)^2 * R_p * Sha_an * Tam / t^2;
 - nonsplit:       L_p^(2)/2 = c_inf * 2 * R_p * Sha_an * Tam / t^2;
 - split:          L_p^(3)/6 = c_inf * S_p * R_p * Sha_an * Tam / t^2, R_p computed with the Tate-curve height above;
 - supersingular:  (1 - F/p)^(-2) L_p^(2)/2 = c_inf * R_p * Sha_an * Tam / t^2 in D, F = [0,-p; 1,a_p].
The script records c := left side / right side; c = 1 means agreement. In each case the height matrix is recomputed
from `ellpadicheight` and its determinant compared with `ellpadicregulator` (field detH/R).

Correction to the remark in `research/TRACK_B.md` ("a fixed factor 2 at r = 2, height normalisation"): the factor is
c_inf, not a height normalisation. `ellpadicL` is normalised by Omega^+; 389a1 has two real components (factor 2),
433a1 has one (factor 1). With c_inf inserted the constant is 1 for every item where the second computation ran
(Section 4). No factor 2^r between the two sides was observed.

Not checked: whether the height of `ellpadicheight` is the height of the original paper (sign and factor per height);
the primary text is not in the dossier. The test establishes the identity for the PARI objects, which the PARI
documentation presents as the conjecture of Mazur, Tate and Teitelbaum (Bernardi and Perrin-Riou at supersingular p).

## 2. What is new (checked against `research/lit/mtt1986.md` and `research/lit/steinwuthrich2013.md`)

- `lit/mtt1986.md` records: numerical evidence in the original paper (its Section II.12, range not known to us); a
  test of the analogous conjecture for 16 Jacobians of genus 2 curves of rank 2 (Balakrishnan, Mueller, Stein), which
  are not elliptic curves; one worked rank-2 example in course notes (446d1, p = 5, the p-adic regulator); a preprint
  on rank-two CM curves that was not read. The file states that no other published test of equality (ii) for elliptic
  curves of rank 2 was located, and explicitly does not claim that none exists. That is also our claim: "not located",
  not "does not exist".
- `lit/steinwuthrich2013.md`: 1,534,422 pairs (E,p), rank >= 2, N <= 30000, good ordinary 5 <= p < 1000, surjective
  mod p representation, used to prove Sha[p] = 0. That computation compares the p-adic valuation of the leading
  coefficient with that of the regulator (an upper bound for Sha[p^infinity]); it is a test of (ii) up to a p-adic
  unit, at good ordinary p >= 5 only. (`lit/mtt1986.md` notes that the relation of this count to rank >= 2 should be
  rechecked against the paper; we did not recheck it.)
- New here, stated narrowly: the equality of the full p-adic numbers (not only valuations) for rank-2 elliptic curves,
  with rho_p recognised as a rational number without using Sha; the prime p = 3; anomalous primes; multiplicative
  primes, including the split case with order of vanishing 3 and the L-invariant; supersingular primes (vector form);
  no hypothesis on the mod p representation; the explicit normalisation (c_inf). Range and precision: Section 4.
  No new mathematics.

## 3. Method

- Curves: the 1969 rank-2 curves numbered 1 with N < 10^4 (`allbsd`); Sha_an = 1 for all of them (there is no rank-2
  curve with Sha_an > 1 in the files, so the predicted value is always 1: the test cannot distinguish "rho_p = Sha_an"
  from "rho_p = 1").
- Basis: `ellrank`, then `ellsaturation(E,G,200)`, then the real regulator is compared with column 10 of `allbsd`
  (relative error < 10^-10 required; otherwise status BASIS). For 389a1 `ellrank` returns the index-3 points
  (-2,0), (4,8); saturation gives (0,-1), (1,0), regulator 0.15246017794314375 (table: 0.152460177943144). With the
  index-3 points the same computation gives rho_p = 1/9 (observed in the plan), so a wrong basis is detected.
- Precision. Requested precision n(p) = ceil(d log 10 / log p) + margin (margin 8 at p = 3, 6 otherwise), d = 30, 20
  or 10. Observed loss: B_p is returned modulo p^(n-2) (p^(n-6) at anomalous p = 3) and rho_p loses the valuation of
  R_p. The recorded agreement is the integer k with rho_p = Sha_an modulo p^k (k is the absolute precision of rho_p
  when the difference vanishes); decimal digits = k log10(p). rho_p is also passed to `bestappr` and must be returned
  as the rational number Sha_an.
- Cost. `ellpadicbsd` uses overconvergent modular symbols of level N p (level N when p | N). Measured: memory about
  w/10 GB and time about 0.7 w seconds with w = psi(level) * p * n^2 / 10^6 (psi = index of Gamma_0). The machine has
  8 GB shared with other jobs, so items were restricted to w <= 22 (w <= 24 on the 30-digit tier). This, not time, is
  what limits the range: 30 digits at a good prime needs w > 22 for every curve except 389a1 at p = 3 (w = 23.6).
- Tiers (all run through the job queue, request R44; direct runs only for the validation items of Section 4.1 and
  for the rechecks of Section 5):
  T1 = 30 digits; T3 = 20 digits (added because T1 is out of reach at good primes); T2 = 10 digits.
  Per-item time limit 600 s; shards stop by themselves at 19:45Z.

## 4. Results

### 4.1 Validation (direct runs)
389a1 and 433a1 at p = 3, 5, 7 (10 digits) and p = 3, 5 (20 digits); 446d1 at p = 3 (supersingular, 11.5 digits);
split items 1141a1 at p = 7 and 1001c1 at p = 11 (20 digits, r_p = 3). In all of them rho_p = 1 and c = 1.
These two split items fix the PARI expression used in the split case: R_p = `ellpadicregulator` (Tate-curve height),
B_p = second component of `ellpadicbsd`, and (ii') with S_p = log_p(q_E)/ord_p(q_E).

### 4.2 Tiers (queue request R44; all numbers from `data/s16_b_b/summary.json`)

| tier | digits required | items computed | (i) holds | (ii') holds | at required precision | curves | largest N | by type (at required precision) |
|---|---|---|---|---|---|---|---|---|
| T1 | 30 | 17 | 17 | 17 | 17 (30.1 to 35.9 digits) | 13 | 1477 | anomalous 1, nonsplit 13, split 3 |
| T3 | 20 | 83 | 83 | 83 | 76 (others 18.9 to 19.6) | 60 | 2785 | ordinary 6, anomalous 6, nonsplit 49, split 15 |
| T2 | 10 | 262 | 262 | 262 | 249 (others 9.1 to 9.8) | 176 | 4655 | ordinary 27, anomalous 19, supersingular 8, nonsplit 138, split 57 |

- Distinct pairs (E, p) over the three tiers: 262 (every T1 and T3 pair is also a T2 pair or a validation pair);
  186 curves. Primes: 3, 5, 7, 11, 13 (good or multiplicative) and multiplicative primes 17 to 83. Good-reduction
  items by prime: p = 3 (25), 5 (17), 7 (9), 11 (2), 13 (1).
- (i): r_p = 2 in all 192 good (ordinary, anomalous, supersingular) and nonsplit items of T2 and r_p = 3 in all 70
  split items.
- R_p != 0 in every item (evidence for the nonvanishing of the p-adic regulator, itself a conjecture). Valuation of
  R_p on T2: 0 (17 items), 1 (18), 2 (196), 3 (17), 4 (6); in the 8 supersingular items the two components have
  valuations between 1 and 5 and neither vanishes.
- rho_p was recognised by `bestappr` as the rational number 1 (the pair (1,1) at supersingular p) in 254 of the
  262 T2 items, as 2 in 7 items, and as no small rational in 1 supersingular item (Section 5); in these 8 the
  explicit form (ii') holds, recomputed at the full precision of the tier (`norm_recheck.txt`: 10.0 to 16.0 decimal
  digits on T2, 23.4 and 24.6 on T3).
- Second computation (ii') at reduced precision (p^6 to p^10) on every item: c = 1 and detH/R = 1 in 262 of 262 (T2),
  83 of 83 (T3), 17 of 17 (T1).
- Items below the required precision: split items at p = 3 and p = 5, where B_p loses more digits than the margin
  allowed for (12 items at 9.1 digits and 1 at 9.8 on T2; 7 items on T3). They agree to the stated precision and are
  not counted "at required precision".
- Not computed: 92 T2 pairs of the window w <= 16 ended with a stack overflow (1024 MB shard `t2m`; the 2500 MB
  shard `t2s2` redid part of that window and stopped at its deadline). None of these is a failure of the statement.

The 17 items of T1 (agreement in p-adic digits k and decimal digits; c from the second computation):

| curve | p | type | n | r_p | v(R_p) | rho_p | k | decimal digits | c |
|---|---|---|---|---|---|---|---|---|---|
| 389a1 | 3 | anomalous | 71 | 2 | 0 | 1 | 63 | 30.1 | 1 |
| 655a1 | 5 | nonsplit | 49 | 2 | 2 | 1 | 44 | 30.8 | 1 |
| 681c1 | 3 | nonsplit | 71 | 2 | 2 | 1 | 63 | 30.1 | 1 |
| 707a1 | 7 | nonsplit | 42 | 2 | 2 | 1 | 38 | 32.1 | 1 |
| 817a1 | 19 | nonsplit | 30 | 2 | 2 | 1 | 27 | 34.5 | 1 |
| 817a1 | 43 | split | 25 | 3 | 2 | 1 | 22 | 35.9 | 1 |
| 1001c1 | 7 | nonsplit | 42 | 2 | 2 | 1 | 38 | 32.1 | 1 |
| 1001c1 | 11 | split | 35 | 3 | 2 | 1 | 29 | 30.2 | 1 |
| 1001c1 | 13 | nonsplit | 33 | 2 | 3 | 1 | 28 | 31.2 | 1 |
| 1034a1 | 11 | nonsplit | 35 | 2 | 2 | 1 | 31 | 32.3 | 1 |
| 1070a1 | 5 | nonsplit | 49 | 2 | 2 | 1 | 44 | 30.8 | 1 |
| 1077a1 | 3 | nonsplit | 71 | 2 | 2 | 1 | 63 | 30.1 | 1 |
| 1137a1 | 3 | nonsplit | 71 | 2 | 2 | 1 | 63 | 30.1 | 1 |
| 1141a1 | 7 | split | 42 | 3 | 2 | 1 | 36 | 30.4 | 1 |
| 1309b1 | 7 | nonsplit | 42 | 2 | 2 | 1 | 38 | 32.1 | 1 |
| 1309b1 | 11 | nonsplit | 35 | 2 | 2 | 1 | 31 | 32.3 | 1 |
| 1477a1 | 7 | nonsplit | 42 | 2 | 2 | 1 | 38 | 32.1 | 1 |

Good-reduction items at 20 digits (T3 and validation): 389a1 (p = 3, 5), 433a1 (p = 3, 5) and the other 8 good items
of T3 in `items.csv` (ordinary 6, anomalous 6 in total). Full table of all items: `data/s16_b_b/items.csv`.

## 5. The items with rho_p = 2: a constant in `ellpadicbsd`, not a failure of the conjecture

Kill rule applied as written: an item with a saturated basis and rho_p != Sha_an must be isolated by a second
computation before any claim. Seven pairs gave rho_p = 2 to full precision: 944e1 (p = 59), 1088j1 (17), 1664n1 (13),
1856d1 (29), 2432d1 (19), 2544a1 (3), 3280e1 (5); for 1088j1 also at p = 3, 5, 7, 11 (direct check), so the factor
belongs to the curve, not to the prime. One supersingular pair, 944e1 at p = 3, gave a vector B_p that is not a
rational multiple of R_p componentwise (B_1/R_1 = 2 + O(3^3), B_2/R_2 = 3 + O(3^4)).
- Second computation: with Tam, t from the tables and c_inf from the sign of the discriminant, the explicit form (ii')
  holds for all eight (c = 1 to p^9 ... p^24, `norm_recheck.txt`; 944e1 at p = 3: both components to 3^24). Hence `ellpadicL`, `ellpadicregulator` and the table
  constants are mutually consistent, and the rational constant by which `ellpadicbsd` divides is too small by 2.
- Independent of rank 2: the same defect appears in rank 0, where the value is known unconditionally from the
  interpolation property. `ellpadicbsd` returns 2 for y^2 = x^3 - 4x (N = 64) and y^2 = x^3 + 4x (N = 32), and 4 for
  y^2 = x^3 + x (N = 64), at p = 5, while L(E,1)/(Omega Tam/t^2) = 1 and the explicit p-adic value from `ellpadicL`
  is 1 (lines R0 of `norm_recheck.txt`).
- Pattern (observation only): all seven affected rank-2 curves have 16 | N; three curves with 16 | N (2080d1,
  2480j1, 2576k1; 4 items) and all 250 items with 16 not dividing N give rho_p = 1. The cause inside PARI 2.19.1 was not identified (no
  source at hand). It should be reported upstream after an independent confirmation.
Conclusion of the kill rule: no item refutes (i) or (ii'); the deviation is a normalisation issue of one PARI function.

## 6. Acceptance criterion of `research/TRACK_B.md`: NOT MET in size; verdict INCONCLUSIVE

- Required: (i) and (ii) on every item, at least 20 T1 items (30 digits) including at least 5 split, 5 supersingular
  and 5 anomalous pairs, at least 1000 T2 items (10 digits), every reduction type represented.
- Obtained: no failure of (i) or (ii') on any computed item; T1 17 items (3 split, 0 supersingular, 1 anomalous);
  T2 262 items computed, 249 at >= 10 digits (ordinary 27, anomalous 19, supersingular 8, nonsplit 138, split 57);
  every reduction type is represented on T2 only.
- Reason: memory. Overconvergent modular symbols at level N p need about w/10 GB (Section 3); on the 8 GB machine
  shared with other jobs only w <= 10 ran reliably (1024 MB slot), plus the short runs with larger stacks for T1, T3 and the
  window 8 < w <= 16 (`t2s2`, stopped at its 19:45Z deadline). The shards for w <= 22 (`t2h0`, `t2h1`) and the next
  30-digit window (`t1b`) were queued but never started (no slot with 3.4 to 3.6 GB before the deadline); about 300
  further T2 items live there. Even with them the count stays below 1000: for N < 10^4 and w <= 24 the list holds
  about 680 pairs. Thirty digits at a good prime is reachable only for 389a1 at p = 3.
- Verdict: INCONCLUSIVE with respect to the criterion as written. Every computed item is consistent with the
  conjecture (explicit form). Not REFUTED: the kill rule produced no surviving item.

## 7. Limitations

1. Sha_an = 1 for all rank-2 curves available, so the test is "rho_p = 1"; it does not probe the Sha factor.
2. The sample is dominated by multiplicative primes (208 of 262 T2 items), because level N is much cheaper than
   level N p. Good ordinary: 46 items (19 anomalous); supersingular: 8 items, all at p = 3.
3. Both sides come from one system (PARI/GP 2.19.1). The analytic side (overconvergent modular symbols) and the
   arithmetic side (heights through the sigma function and Frobenius) are separate computations, but no second
   implementation was used, and the height normalisation was not compared with the primary text.
4. The p-adic numbers are compared to finite precision; "equal" always means "equal modulo p^k" with the k recorded.
5. The basis is saturated at primes up to 200 and confirmed by the real regulator of the tables to 10^-10 relative
   error; the tables themselves are taken as given.
6. The constant issue of Section 5 means that the raw output of `ellpadicbsd` must not be used as "R_p * Sha" without
   the explicit check; within this run every item has that check (at low precision, and at full precision for the
   eight affected items).
7. Curve number 1 of each class was used; optimality of that curve is the convention of the tables and was not
   rechecked.
