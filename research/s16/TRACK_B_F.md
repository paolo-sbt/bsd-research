# Track B, target (f): the value of one- and two-prime modular-symbol sums via the Tate pairing (ranks 1 and 2)

Status: numerical test of conjectures. Nothing in this file is proved. Labels as in
`bsd-research/research/TRACK_B.md`: CONJECTURE (F1, F2, F3). Section 4 is a heuristic
derivation, marked UNPROVED. Scripts, tables and `REPORT.md`:
`bsd-research/research/experiments/TRACK_B/f/`. All tested identities are exact (rational sums
reduced modulo q); the only floating-point step is the check of the Mordell-Weil basis against
the tabulated regulator. (This file was rewritten at 20:15Z from `REPORT.md` and the tables,
after the first version was found empty; the numbers are those of `REPORT.md`.)

## 1. Setting and normalisations

- E: curve number 1 of an isogeny class in `bsd-research/data/external/ecdata/allbsd.*`
  (optimal curve in that table's convention), rank r in {1, 2}, minimal a-invariants `ainvs`
  of the table; N, tors, Tam, Sha_an from columns 1, 6, 7, 11; comp in {1, 2} := number of
  connected components of E(R) (2 iff the discriminant is positive).
- Basis: `ellrank` followed by `ellsaturation(E,G,200)`; accepted only if the determinant of
  the height matrix agrees with column 10 to relative error < 10^-10 (observed: < 10^-13).
  No class of the samples was rejected.
- mu(a/m) := `mseval(M,xpm,[a/m,oo])`, `[M,xpm] = msfromell(E,1)` (PARI/GP 2.19.1).
- q: prime, q in {5, 7, 11, 13}. Hypotheses H(E,q): q does not divide N * tors * Tam * Sha_an
  and the mod-q representation is surjective. Surjectivity: sufficient three-witness test on
  Frobenius traces at good primes p < 3000 (a_p != 0 with a_p^2 - 4p a nonzero square; a_p != 0
  with a_p^2 - 4p a non-square; a_p^2/p outside {0, 1, 2, 4} and not a root of x^2 - 3x + 1).
  Dossier status: recorded only for q = 13 (zywina2015surj: Proposition 6.3(ii)); its use for
  q = 5, 7, 11 is the same subgroup-classification argument and is NOT covered by a dossier
  statement (literature gap). Pairs failing a hypothesis are computed anyway and reported as
  controls.
- Admissible l for (E,q): prime, l does not divide N, l = 1 mod q, q exactly divides
  n_l := #E(F_l). g_l := `znprimroot(l)`; log_l := discrete logarithm in base g_l reduced mod q.
- Local term. For P, P' in E(Q):
  B_l(P,P') := `znlog(elltatepairing(El,(n_l/q)P,P',q), g_l)` mod q, in Z/q
  (El = E over F_l; value 0 if (n_l/q)P or P' reduces to the origin). `elltatepairing` is the
  non-reduced Tate pairing; its class modulo q-th powers is well defined and log_l maps
  F_l^*/(F_l^*)^q isomorphically to Z/q. With G_l in E(F_l) such that T_l := (n_l/q)G_l != O,
  u_l := B-value of (T_l, G_l) and phi_l(P) := discrete logarithm of (n_l/q)P in base T_l, one
  has B_l(P,P') = u_l phi_l(P) phi_l(P') (bilinearity; checked numerically on every prime of
  the rank-2 run, with the symmetry B_l(P_1,P_2) = B_l(P_2,P_1) and u_l != 0).
- delta(l) := sum over 1 <= a <= (l-1)/2 of mu(a/l) log_l(a), in Z/q.
  delta(l_1,l_2) := sum over 1 <= a < l_1 l_2/2, gcd(a, l_1 l_2) = 1, of
  mu(a/(l_1 l_2)) log_{l_1}(a) log_{l_2}(a), in Z/q.
  det(l_1,l_2) := phi_{l_1}(P_1) phi_{l_2}(P_2) - phi_{l_1}(P_2) phi_{l_2}(P_1).

## 2. Statements tested

- **F1. CONJECTURE (rank 1).** Under H(E,q), with P a generator of E(Q) modulo torsion, for
  every admissible l: delta(l) = c_1(E,q) * B_l(P,P), with c_1(E,q) in F_q^* independent of l.
  Both sides scale by 1/t under g_l -> g_l^t; nothing else is chosen.
- **F2. CONJECTURE (rank 2).** Under H(E,q), with a saturated basis P_1, P_2, for all
  admissible pairs: delta(l_1,l_2) = c_2(E,q) * u_{l_1} u_{l_2} det(l_1,l_2)^2, with c_2(E,q)
  in F_q^* independent of the pair. Basis-free right-hand side (also computed):
  B_{l_1}(P_1,P_1) B_{l_2}(P_2,P_2) - 2 B_{l_1}(P_1,P_2) B_{l_2}(P_1,P_2) + B_{l_1}(P_2,P_2) B_{l_2}(P_1,P_1).
- **F3. CONJECTURE (the constant).** c_r(E,q) = C_r(E) mod q for every q, with
  C_1(E) = (comp/2) * Sha_an * Tam / tors^2 and C_2(E) = -(comp/2) * Sha_an * Tam / tors^2.
  How the candidate was fixed: C_1 was read off the first six classes of the pilot (37a, 43a,
  53a, 57a, 58a, 61a; four primes q each) and checked on the calibration set (first 100
  classes); C_2 was written down from 389a (q = 5, 7) and the shape of C_1, then checked on
  the calibration set (first 30 rank-2 classes, q up to 13). Both were frozen before the
  remaining classes were analysed. In the samples of this target Sha_an = 1 throughout, so the
  factor Sha_an is not tested here; it is the subject of target (g)
  (`bsd-research/research/s16/TRACK_B_G.md`). The sign of C_2 and the factor comp/2 depend on
  the conventions of `msfromell`, `elltatepairing`, `znlog` in PARI.
- **F0 (stratum).** Admissible l with q^2 | l - 1, reported inside F1 and F2.
- Relation to target (d): D2 of (d) is F2 with u_l replaced by an unknown lambda(l). The
  explicit form D2* of `bsd-research/research/s16/TRACK_B_D.md` uses lambda(l) = t(T_l)/(n_l/q)
  with t the logarithm of the self-pairing of T_l. Since T_l = (n_l/q) G_l, bilinearity gives
  t(T_l) = (n_l/q) u_l, so the two candidates are the same element of F_q and the constants
  coincide. The code of (f) shares nothing with the code of (d).

## 3. Is F1 a consequence of known results? (dossier check, state at 18:47Z)

In `bsd-research/research/lit/` at that time: mazurtate1987.md (primary text NOT accessed; two
secondary restatements: the element theta_M in R[G_M], G_M = (Z/M)^*/{+-1}, with the symbol
normalised by Omega_E = (1/2) * integral of |omega| over E(R); the order conjecture; a
leading-term conjecture restated from a survey: image of theta_S in I^r/I^(r+1) equal to
c(phi) * #Sha * R_S * J_S, R_S the regulator of a height pairing with values in I_S/I_S^2 on
E(Q) x E_S(Q)); darmon_refined.md (Heegner analogue, not used); cassels1962.md and
creutzmiller2012.md (not the local pairing used here).
Not in the dossier at that time: the definition of that pairing, of E_S(Q), J_S, c(phi); any
statement identifying its local term at a good prime l with a Tate pairing on E(F_l); any
proved case of the order or leading-term conjecture; any formula for delta(l) or
delta(l_1,l_2) at primes with q | n_l.
Conclusion: F1 is not a consequence of a theorem recorded in the dossier. By Section 4 it is,
up to two identifications that the dossier does not contain, the projection to
I/I^2 tensor Z/q of the rank-1 leading-term CONJECTURE of Mazur-Tate at prime level l:
expected status "special case of a published conjecture, made explicit". The same holds for
F2 at level l_1 l_2 except for the sign of C_2. Later dossier entries and the novelty
assessment are in `bsd-research/research/s16/REFEREE_TRACK_B.md`; they are not re-examined here.

## 4. Heuristic derivation (UNPROVED; no step below is claimed as proved)

(a) Normalisation. If PARI's symbol is the integral divided by the least positive real period
Omega^+ and the Mazur-Tate symbol divides by Omega_E = comp * Omega^+ / 2 (dossier:
mazurtate1987.md, Setting; the PARI side is read from the data), then mu = (comp/2) * mu^MT,
which would account for the factor comp/2.
(b) Rank 1, level l. The map [a] -> log_l(a) mod q is well defined on G_l because
log_l(-1) = (l-1)/2 = 0 mod q; on the augmentation ideal I it factors through
I/I^2 = G_l -> Z/q. Hence delta(l) = (comp/2) * log_l(image of theta_l in I/I^2), and the
restated leading-term conjecture gives delta(l) = (comp/2) * (rational constant) *
log_l <P,P>_l. F1 + F3 then say: constant = Sha_an Tam/tors^2 and log_l <P,P>_l = B_l(P,P)
mod q. GAP 1: definition of <,>_l and bookkeeping of E_l(Q), J_l. GAP 2: identification of the
local height at a good prime l with the Tate pairing of ((n_l/q)P, P) modulo q-th powers.
(c) Rank 2, level M = l_1 l_2 (elementary algebra, checked by hand and numerically on every
computed pair). Let Lambda([a]) := log_{l_1}(a) log_{l_2}(a). Lambda is quadratic in a, so it
kills I^3, and Lambda((x-1)(y-1)) = log_{l_1}(x) log_{l_2}(y) + log_{l_1}(y) log_{l_2}(x). If
the pairing matrix is h_ij = h_ij^(1) + h_ij^(2) with h_ij^(k) of logarithm B_{l_k}(P_i,P_j),
then Lambda(h_11 h_22 - h_12^2) = B_{l_1}(P_1,P_1) B_{l_2}(P_2,P_2) + B_{l_1}(P_2,P_2) B_{l_2}(P_1,P_1)
- 2 B_{l_1}(P_1,P_2) B_{l_2}(P_1,P_2) = u_{l_1} u_{l_2} det(l_1,l_2)^2. So the shape
"c * lambda lambda * det^2" with lambda(l) = u_l is what a 2x2 regulator of a pairing that is a
sum of two rank-one local forms gives under Lambda; at rank 3 the same computation gives
u u u det_3^2 (target (e)).
GAP 3 (sign): with the local sign fixed by the rank-1 data this predicts a positive constant
at rank 2; the data give a negative one. A convention (-1)^r for theta or for the pairing
cannot produce (+, -) at r = (1, 2). The sign is unexplained here.

## 5. Results (details and verbatim summaries: `bsd-research/research/experiments/TRACK_B/f/REPORT.md`)

| statement | sample under H(E,q) | outcome |
|---|---|---|
| F1 | all 2861 rank-1 classes with N < 2000, q in {5,7,11,13}, first 12 admissible l < 20000: 8755 pairs (E,q), 91123 nonzero items, 11621 zero items | constant ratio in every pair, zeros match exactly, 0 failures; chance probability 10^-73736 |
| F0 in F1 | 12659 items with q^2 dividing l-1 | 0 failures |
| F2 | 243 rank-2 classes with N < 3000 (largest N = 2996), q in {5,7}, first 6 admissible primes, pairs with l_1 l_2 <= 10^6; first 30 classes also with q in {11,13}: 466 pairs (E,q), 417 with >= 3 nonzero prime pairs, 4014 nonzero prime pairs, 851 zero pairs | constant ratio in every pair (E,q), zeros match exactly, 0 failures; chance probability 10^-2443 |
| F3, r = 1 | calibration on the first 100 classes, then frozen: 8419 residues on 2726 classes | 0 failures (Sha_an = 1 throughout) |
| F3, r = 2 | calibration on the first 30 classes (q up to 13), then frozen: 339 residues on 206 classes | 0 failures (Sha_an = 1 throughout) |
| D0, D1, D2 of (d), recomputed with independent code | 3156 primes, 4865 prime pairs, 1101 quadruples | 0 failures |

Controls (not part of the verdicts): with q | N the identities and the constants hold unchanged
(2017 rank-1 pairs); with q | Tam the sums vanish identically, in agreement with C_r = 0 mod q
(502 rank-1 pairs; in rank 2 this makes D1 fail, as it must); with q | tors the ratio is not
constant (18 of 18 rank-1 pairs), so that hypothesis is needed; q | Sha_an was not tested in
this target. With the local term multiplied by n_l/q or by (l-1)/q the rank-1 ratio is constant
in 0 of 8755 pairs, so the test discriminates between normalisations.

## 6. Verdicts and kill rule

F1: CONSISTENT. F2: CONSISTENT. F3: CONSISTENT for r = 1 and r = 2 as far as the factors comp,
Tam, tors (and the sign at r = 2) are concerned; the factor Sha_an is untested in this target.
The kill rules of TRACK_B.md (f) were applied to every pair (E,q): no pair under the hypotheses
has two different nonzero ratios or a zero mismatch, and no residue contradicts a frozen
constant. The acceptance thresholds (F1: >= 300 pairs and >= 3000 nonzero items; F2: >= 60
pairs with >= 3 usable prime pairs; chance probability below 10^-30) are met.

## 7. Limitations and open points

- Sha_an = 1 in every class of the samples above (see target (g) for the Sha factor).
- Surjectivity criterion for q = 5, 7, 11: dossier statement missing (same gap as in (d)).
- "Optimal" means curve number 1 of the class in `allbsd.*`.
- Execution: T1, the calibration run and lines 1-119 of the rank-2 input were run as
  self-ending single-thread processes of under 2 minutes each because the queue was saturated;
  lines 120-243 of the rank-2 input ran in the queue (request R46).
- Sign at rank 2 (GAP 3) and the identifications GAP 1, GAP 2 of Section 4 are open.
- No Lean statement: Mathlib has no modular symbols and no Tate pairing on E(F_l).

## Out-of-sample extension (20:10Z)

Task: F1 and F3 (r = 1) with the constants frozen as above, C_1 = (comp/2) Sha_an Tam/tors^2,
hypothesis q does not divide N * tors * Tam * Sha_an plus certified surjectivity, on rank-1
classes with 2000 <= N < 10^4, which were not used to find or calibrate anything.
- Design. Stratified sample: every 20th class of the 16761 rank-1 classes with
  2000 <= N < 10^4 in the order of `allbsd.*` (839 classes), listed in bit-reversed order so
  that every prefix of the list is spread over the whole conductor range; two halves
  `in_oos_a.txt`, `in_oos_b.txt`; script `f_oos.gp` (same code as T1, one class at a time, an
  error in one class is recorded and skipped); q in {5, 7, 11, 13}; first 12 admissible
  l < 20000. Every class of this range has Sha_an = 1, so the Sha factor is again not exercised.
- Execution. Request R54 (two shards, priority 98) was queued at 20:10Z and had NOT started
  when this section was written: both heavy slots were held by requests of priority 99 or
  higher (26 such jobs still queued at 21:13Z), and the shard marked for the light slot was
  not started although the light-slot gates evaluated as satisfied (reported to operations).
  At 21:50Z both shards were still queued and were cancelled, so R54 produced no data.
  What exists is ONE direct run of
  95 seconds on the first 12 classes of `in_oos_b.txt` (table `t1_oos_direct.txt`, summary
  `summary_oos.txt`); no chain of direct runs was used.
- Result of that run. 12 classes (N = 2700, 3036, 3990, 5210, 5520, 6342, 6906, 7185, 8106,
  8400, 9334, 9660); 2 of them gave a PARI stack overflow in `msfromell` at a 2500 MB limit and
  have no data; the other 10 give 25 pairs (E,q) under the hypotheses with 259 nonzero items
  and 29 zero items: constant ratio in all 25 pairs, zeros match exactly, 0 failures
  (chance probability 10^-216 for F1). F3: the frozen C_1 reproduces all 25 residues
  (chance probability 10^-24), with tors in {1, 2, 3, 4} and Tam up to 96 among these classes.
  Controls: q | N: 10 pairs, constant ratio equal to C_1 mod q in the 9 with data; q | Tam:
  2 pairs, all sums zero; surjectivity not certified: 3 pairs, all items zero on both sides.
- Verdict for the extension: CONSISTENT on a sample far below the planned size (10 classes
  instead of several hundred). It adds no failure and no new information on the Sha factor.
  Cost observed: about 8 seconds per class at these conductors, so the planned sample needs
  about 2 hours of one core, and some classes (here N = 8106 and N = 9660) need more than
  2500 MB of PARI stack in `msfromell`.
