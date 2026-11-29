# Track B, target (b): the p-adic leading term at rank 2 (KNOWN-CONJECTURE-TEST)

Step s16:B-b. Status of every statement below: numerical test of a published conjecture; nothing is proved.
Scripts: `bsd-research/experiments/s16_b_b/` (README there). Data: `bsd-research/data/s16_b_b/`
(`items.csv`, `summary.json`, raw shard files `t1.txt`, `t3.txt`, `t2l.txt`, `t2h0.txt`, `t2h1.txt`,
direct validation files `val_direct_t2.txt`, `val_direct_t3.txt`, `pilot_ss.txt`).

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

Second computation (explicit form of (ii), used to fix what `ellpadicbsd` returns). With the raw derivatives:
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
- Tiers (all run through the job queue, request R44; direct runs only for the validation items of Section 4.1):
  T1 = 30 digits; T3 = 20 digits (added because T1 is out of reach at good primes); T2 = 10 digits.
  Per-item time limit 600 s; shards stop by themselves at 19:45Z.
