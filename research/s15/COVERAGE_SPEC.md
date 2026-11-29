# Coverage specification: full BSD for 5000 <= N < 10000, analytic rank 0 or 1

Status: SPECIFICATION. Nothing in this file is a proof. Every rule quotes a statement recorded in `bsd-research/research/lit/` (file and theorem number given); every place where the recorded statement is not enough is marked **GAP**. The script that implements this file must not close a pair (class, p) through a rule whose GAP list is not empty unless the row is flagged as such (Section 4).

Range already covered and not recomputed: N < 5000 (`bsd-research/research/lit/creutzmiller2012.md` Theorem 1.1, with `bsd-research/research/lit/miller2011.md` Theorem 1.2 and the repair in `bsd-research/research/lit/lawsonwuthrich2015.md` Section 5).

## 0. Objects, notation, outputs

Unit of work: a pair (C, p), C an isogeny class over Q with 5000 <= N < 10000 and r = r_an(C) in {0,1}, p a prime. 19347 classes are in scope (`bsd-research/data/sel10k/sel10k_check.json`, field `classes_r_an_le_1`).

BSD(C,p) means, for one (hence every, rule ISO) curve E in C: rank E(Q) = r, Sha(E)[p^infty] finite, S_an(E) rational, and ord_p #Sha(E)[p^infty] = ord_p S_an(E), where S_an(E) = L^(r)(E,1) #E(Q)_tors^2 / (r! Omega_E Reg(E) prod_q c_q(E)) (`bsd-research/research/lit/miller2011.md`, Definition 1.1).

Per class the script fixes E0 = the optimal curve (curve number 1 of the Cremona class; **GAP M11**: confirm with `ellweilcurve` or Cremona's optimality table that number 1 is optimal for every class in range) and computes, all exact:

| name | definition | PARI |
|---|---|---|
| `N`, `fa` | conductor and factorisation | `ellglobalred` |
| `red(q)` | good / mult-split / mult-nonsplit / additive, Kodaira symbol, c_q, v_q(Delta_min) | `elllocalred`, `ellglobalred` |
| `semistable` | N squarefree | |
| `cm` | CM discriminant or 0 | `elliscm` |
| `iso` | curves of C and matrix of cyclic isogeny degrees | `ellisomat(E0,,1)` |
| `irr(p)` | no entry of the isogeny matrix is divisible by p | from `iso` |
| `tors(p)` | p divides #E'(Q)_tors for some E' in C | `elltors` on each curve |
| `ap` | a_p(E0); for p not dividing N: ordinary iff p does not divide a_p | `ellap` |
| `ram(p)` | 1 if there is q != p with q exactly dividing N and p not dividing v_q(Delta_min(E0)); else 0 | from `red` |
| `surj(p)` | 1 if the mod p image is proved to be GL_2(F_p); else 0 (unknown) | Section 5, M5 |
| `w` | root number | `ellrootno` |

`irr(p)` is decided by `ellisomat`, whose completeness rests on Mazur's classification of rational isogenies of prime degree; that theorem is NOT recorded in lit (S15_INDEX Section 2 preamble) -> **GAP M5a**.
For odd p, `irr(p)` implies absolute irreducibility (complex conjugation acts on E[p] with the distinct eigenvalues 1 and -1, both in F_p, so a stable line over the algebraic closure is one of its two F_p-rational eigenlines). This elementary remark is what links `irr(p)` to hypothesis (irrQ) of `bsd-research/research/lit/bstw2024.md` Theorem 1.9.
`ram(p) = 1` implies that E[p] is ramified at q (criterion "p does not divide ord_q(Delta)" as recorded in `bsd-research/research/lit/steinwuthrich2013.md` Theorem 7.5 note and `bsd-research/research/lit/skinnerurban2014.md` (SU-c)). `ram(p) = 0` is treated as "hypothesis not verified".

Output files (all under `bsd-research/data/s15/`; every path in this file is relative to the folder that contains `bsd-research/`):
- `coverage.csv`: one row per (C, p) with p in the finite set P_C of Section 3: `class,N,r,p,type,flags,v_an,ub,ub_rule,rule,status,inputs,note`.
- `generic.csv`: one row per class: `class,N,r,type,P_C,generic_rule,inputs,status`.
- `exceptions.csv`: Section 4.
- last line of each file `#complete <N1> <N2>`; rows that fail or time out are written with a status text, never dropped.

Class types: `S` = semistable (then non-CM); `NS` = not semistable and non-CM; `CM`.

## 1. Rank and finiteness (all classes, no per-curve Heegner computation)

1. Certify r_an: `w` exact; r_an = 0 iff the interval for Lambda(E,1) from `bsd-research/scripts/lbcert.gp` (request R31, j = 0) excludes 0; r_an = 1 iff w = -1 and the j = 1 interval excludes 0. A class with neither certificate is outside the theorem and is listed in `generic.csv` with status `rank_uncertified`.
2. Conclusion rank E(Q) = r_an and Sha(E/Q) finite: `bsd-research/research/lit/miller2011.md` Theorem 4.4 (r_an <= 1 implies a Heegner field K with y_K non-torsion exists, hence r = r_an and Sha finite), which combines `bsd-research/research/lit/grosszagier1986.md` Theorem (6.3), `bsd-research/research/lit/gross1991.md` Theorem 1.3 (Kolyvagin, K with D != -3,-4) and the non-vanishing theorems quoted in S15_INDEX T-GZ. For r = 0 also `bsd-research/research/lit/kato2004.md` Theorem 14.2(2) / Corollary 14.3.
3. Rationality of S_an: r = 0 by Lemma R0 of `bsd-research/proof/steps/BSD.R01.FORM.P2.SEL10K.md` (L(E,1)/Omega_E = n/(ninf M0 g), n integer); r = 1 by `bsd-research/research/lit/grosszagier1986.md` Theorem (7.3). **GAP M2**: Lemma R0/R1a are in a proof step whose review status must be confirmed by the referee before they are cited.

## 2. Rules for p in P_C, in order of cost

For each (C, p) apply the first rule that closes the pair. "Closes" for an equality rule (tier A, CM split) means BSD(C,p) is proved with no numerical input. For an upper-bound rule with bound `ub` on ord_p #Sha(E0)[p^infty]: put ub' = 2*floor(ub/2) (the order is a square: `bsd-research/research/lit/gjpst2009.md` Theorem 1.5); the pair closes iff ub' = v_an = 0, where v_an = ord_p S_an(E0) is exact (Section 5, M1-M4). If v_an is odd or negative, or v_an > ub', write status `anomaly` and stop the class (this would contradict BSD or reveal an input error). If 2 <= v_an <= ub' the pair needs a lower bound: rule LB.

### ISO (free). Isogeny invariance
`bsd-research/research/lit/cassels1965.md` (statement via `bsd-research/research/lit/gjpst2009.md` Theorem 1.4; proof text `bsd-research/proof/steps/BSD.R01.FORM.ISO.md`, Milne ADT I Theorem 7.3 and Remark 7.4): BSD(E,p) iff BSD(E',p) for Q-isogenous E, E'. Use: every rule is checked on one curve. The flags `irr`, `red`, `ap`, `semistable`, `cm` are class invariants; when `irr(p)` holds all isogenies in C have degree prime to p, so `ram(p)`, ord_p S_an and ord_p prod c_q are class invariants too. Curve-dependent hypotheses: "optimal" in B1, the Heegner index in tier C (always E0), the cases (a), (b) of LW Theorem 1.

### P2. p = 2 (data already computed)
`bsd-research/data/sel10k/sel10k_2part.csv` (19333 classes, status `certified`, including the rerun of 8190a recorded in `sel10k_check.json`) with proof text `bsd-research/proof/steps/BSD.R01.FORM.P2.SEL10K.md`; the 14 classes 5117c, 5302j, 5335a, 5854a, 6124a, 6358f, 8092j, 8954e, 9024bd, 9266a, 9386j, 9585c, 9747d, 9882g by `bsd-research/proof/steps/BSD.R01.FORM.P2.SHA4.*` (2-descent with Cassels pairing, and a 2-isogeny for 5335a, 9024bd, 9266a). Method as in `bsd-research/research/lit/miller2011.md` Theorem 7.1 and `bsd-research/research/lit/creutzmiller2012.md` Section 7.1. The script only joins these tables: status `closed` iff the class row is `certified` or the class is one of the 14 and its SHA4 step is accepted. **GAP P2**: the ledger status of these steps must be reconfirmed; if not accepted, the row is an exception with code `E-P2`. No theorem of tiers A-C applies to p = 2.

### Tier A. Equality theorems: flags only, no L-value, no index
| id | hypotheses (all computable) | conclusion | source |
|---|---|---|---|
| A1 | r = 0; p >= 3; red(p) good ordinary or multiplicative; irr(p); ram(p) = 1 | BSD(C,p) | `bsd-research/research/lit/skinner2016.md` Theorem C (for p not dividing N and surj(p) = 1 also `bsd-research/research/lit/skinnerurban2014.md` Theorem 2(a)) |
| A2 | r <= 1; semistable; p > 2; p not dividing N; p divides a_p; if p = 3 then a_3 = 0 | BSD(C,p) | `bsd-research/research/lit/bstw2024.md` Theorem 1.5 |
| A3 | r = 1; p not dividing 2N; p not dividing a_p; irr(p); ram(p) = 1 | BSD(C,p) | `bsd-research/research/lit/bstw2024.md` Theorem 1.9 |
| A4 | r = 1; semistable; p >= 3; p not dividing N; p not dividing a_p; irr(p) | BSD(C,p) | `bsd-research/research/lit/jsw2017.md` Theorem 1.2.1 |

Notes. (i) A4 is used only for ordinary p: its supersingular case depends on a withdrawn preprint (`bsd-research/research/lit/wan2014.md`); supersingular p goes through A2. (ii) A2 and A3 rest on an unrefereed preprint (S15_INDEX Section 5 item 5); the `rule` column must keep the id so that the paper can count the pairs that depend on it. When both A3 and A4 apply write `A4|A3`. (iii) A1-A4 state the p-part of the formula with the true Sha and regulator; they need neither S_an nor saturation. (iv) p = 3 supersingular with a_3 = +-3 is not covered by any tier A rule (`bsd-research/research/lit/sprung.md`).

### Tier B. Kato upper bound, r = 0 (needs the exact ratio x = L(E0,1)/Omega_E0)
| id | hypotheses | bound | source |
|---|---|---|---|
| B1 | r = 0; E0 optimal, non-CM; p not dividing 6N; surj(p) = 1 | ub = ord_p(x) | `bsd-research/research/lit/miller2011.md` Theorem 5.1 = `bsd-research/research/lit/gjpst2009.md` Theorem 4.1 (Kato 2004 Theorems 12.5, 17.4 with Matsuno) |
| B2 | r = 0; p odd; red(p) good or multiplicative; irr(p) | ub = ord_p(x / prod_q c_q) = v_an | `bsd-research/research/lit/jsw2017.md` Theorem 7.2.1(i) |

B1 closes iff ord_p(x) <= 1 and v_an = 0. B2 closes iff v_an = 0. **GAP B2**: the placement of the Tamagawa product and the absence of a surjectivity hypothesis in JSW 7.2.1(i) must be compared with the printed page (S15_INDEX Section 5 item 4); for p = 3 Kato's condition (12.5.2) is a separate condition (`bsd-research/research/lit/kato2004.md`). Rows closed only by B2 carry the flag `jsw721i`; rows at p = 3 also `p3`.

### Tier C. Heegner index bounds (needs the certified index, Section 5 M3-M4)
K = Q(sqrt D), D < -4 a fundamental discriminant, gcd(D, 2N) = 1, every prime of N split in K, and L(E0^D,1) != 0 if r = 1, L'(E0^D,1) != 0 if r = 0. J_D denotes the certified integer of Section 5 with ord_p J_D = 2 ord_p [E0(K)/tors : Z y_K] for odd p. Up to 5 discriminants per class (request R30 for r = 1); for a given p only D with p not dividing D are used.

| id | hypotheses | bound | source |
|---|---|---|---|
| C1 | r <= 1; p odd; p not dividing D; tors(p) = 0 (no curve of C has a rational point of order p); (E0, p) not in cases (a), (b), (c) of LW Theorem 1 | ub = ord_p J_D | `bsd-research/research/lit/lawsonwuthrich2015.md` Theorem 14 |
| C2 | hypotheses of C1 and p not dividing N and surj(p) = 1 | ub = ord_p J_D - 2 max_q ord_p c_q(E0) | `bsd-research/research/lit/jetchev2008.md` Corollary 1.5 (bound for Sha(E0/K); Sha(E0/Q)[p^infty] injects for odd p) |

Checks for C1. tors(p) = 0 is the conservative reading of "E is not isogenous to a curve such that the dual isogeny contains a rational p-torsion point" (**GAP C1**: confirm the reading on the printed page; confirm that the bound is for Sha(E/Q) and that the index is taken modulo torsion; under tors(p) = 0 and p not dividing D the group E0(K) has no p-torsion, so both readings of the index agree). Case (a): p = 3, E0 has a rational 3-torsion point and no other 3-isogeny: excluded already by tors(3). Case (b): p = 5, `elltors(elltwist(E0,5))` has order divisible by 5 and E0 has exactly one 5-isogeny (count the 5-power entries of row E0 in `ellisomat(E0,5,1)`). Case (c): 121c2, not in range. When irr(p) holds, tors(p) = 0 and (a), (b) cannot occur.
Alternative citations when their hypotheses hold (record in `note`, do not use as the only source): Cha via `bsd-research/research/lit/gjpst2009.md` Theorem 3.3 (irr(p), p^2 not dividing N, p not dividing 2D; primary source not accessed); `bsd-research/research/lit/gross1991.md` Proposition 2.1 (surj(p) = 1, ord_p J_D = 0).
C1/C2 close iff ub' = v_an = 0. Cost: r = 1 about 1.2 s per class (R30). r = 0 needs a generator of E0^D(Q) (conductor N D^2): run only on the residual list, smallest |D| first, 120 s limit per pair (rule name `C1-0`). In `C1-0` any non-torsion point P of E0^D(Q) may replace a generator provided P is proved not divisible by p modulo torsion (`ellisdivisible(E0^D, P + T, p)` false for every torsion point T) and the certified value of h(y_K)/h(P) is the square of a rational with numerator prime to p.

### LB. Lower bound when v_an >= 2
No odd p-descent is available in PARI. Order: (1) a tier A rule (already tried); (2) another curve E' of C with ord_p S_an(E') = 0 and an upper-bound rule valid for E' giving 0 (possible only if irr(p) fails, as in `bsd-research/research/lit/creutzmiller2012.md` Section 7.1); (3) exception `E-LB`.

### CM classes (type CM; list them with `elliscm`; all have additive reduction at every bad prime)
| id | hypotheses | conclusion | source |
|---|---|---|---|
| CM0 | r = 0; p >= 5 | BSD(C,p) | `bsd-research/research/lit/miller2011.md` Corollary 3.2 (Rubin) |
| CM0-3 | r = 0; p = 3; CM field != Q(sqrt -3) | BSD(C,3) | `bsd-research/research/lit/miller2011.md` Proposition 3.3 (N < 130000) |
| CM1s | r = 1; p odd; p split in the CM field | BSD(C,p) | `bsd-research/research/lit/miller2011.md` Theorem 3.1(3) |
| CM1i | r = 1; p >= 5 inert, good reduction; D < -4 Heegner | ub = ord_p J_D | `bsd-research/research/lit/miller2011.md` Theorem 4.5(2b) |
| C1 | any other odd p (ramified in the CM field, p = 3 inert, bad inert p; r = 0 with p = 3 and field Q(sqrt -3)) | ub = ord_p J_D | LW Theorem 14 (its proof does not use the non-CM hypothesis, `bsd-research/research/lit/lawsonwuthrich2015.md`) |
**GAP CM**: CM1s is recorded without a restriction to good p; apply it to bad p only after the librarian confirms the printed hypothesis, otherwise use C1. Existing data: `bsd-research/data/cm_fin10k/`.

### Residual: no rule
If no rule closes (C, p): exception (Section 4). Known in advance to be residual unless C1 succeeds: r = 0 with additive odd p (only C1-0 applies); p = 3 good supersingular with a_3 = +-3 when B2/C1 fail; reducible E[p] with tors(p) = 1 (rational p-torsion in the class: p in {3,5,7}; descents of `bsd-research/research/lit/creutzmiller2012.md` are not available here); r = 1 with multiplicative p and ord_p J_D > 0; pairs with v_an >= 2 outside tier A.

## 3. Primes outside P_C (the generic rule)

P_C is finite and written to `generic.csv`. For every p outside P_C the stated theorem gives BSD(C,p) with Sha(E)[p^infty] = 0.

**Type S, r = 0, x pinned (Amendment 15:30Z, below).** P_C = {2, 3} union {p | N} union {p : irr(p) fails} union {p | num(x) den(x)} union {p | prod_q c_q(E0)} union {p | #E(Q)_tors}, exactly as for type NS, r = 0; for p outside P_C rule B2 gives Sha(E0)[p^infty] = 0 and v_an = 0, with no numerical input beyond the exact x (gaps M1, M2 resolved as for NS). The text below applies to type S when r = 1, or r = 0 with x not pinned (then the generic rule stays `SU2a|BSTW15`).

**Type S (r = 1, or r = 0 with x not pinned).** P_C = {2, 3, 5, 7} union {p | N}. For p >= 11 not dividing N, E semistable gives surj(p) (`bsd-research/research/lit/gjpst2009.md` Theorem 2.1, Mazur) and ramification of E[p] at some q || N (statement quoted in `bsd-research/research/lit/skinnerurban2014.md` after Theorem 2). Then: r = 0 ordinary: `bsd-research/research/lit/skinnerurban2014.md` Theorem 2(a); r = 1 ordinary: `bsd-research/research/lit/jsw2017.md` Theorem 1.2.1; supersingular (a_p = 0), r <= 1: `bsd-research/research/lit/bstw2024.md` Theorem 1.5. No numerical input. Sha(E)[p^infty] = 0 then follows only together with ord_p S_an = 0; the paper may state "p-part of BSD holds" without the value, or use the exact S_an when M1-M4 are available.

**Type NS, r = 0.** P_C = {2, 3} union {p | N} union {p : irr(p) fails} union {p | num(x) den(x)} union {p | prod_q c_q(E0)} union Z_C, where Z_C = {} if rule B2 is accepted, and Z_C = {p : surj(p) not proved} if only B1 is accepted (then **GAP M5b**: an explicit bound beyond which surj(p) holds for non-CM E, `bsd-research/research/lit/gjpst2009.md` Theorem 2.3, statement not transcribed). For p outside P_C: p not dividing 6N, irr(p), ord_p(x) = 0 = ord_p prod c_q, p not dividing #E(Q)_tors, so B2 (or B1) gives Sha(E0)[p^infty] = 0 and v_an = 0. (When p is ordinary and ram(p) = 1, A1 gives the same without x.)

**Type NS, r = 1.** Fix one D as in tier C with exact x_D = L(E0^D,1)/Omega_{E0^D}. P_C = {2} union {p | N D} union {p : irr(p) fails} union {p | J_D} union {p | num(x_D) den(x_D)} union {p | prod_q c_q(E0)}. For p outside P_C: C1 gives Sha(E0)[p^infty] = 0, and v_an = ord_p J_D - ord_p x_D - ord_p prod_q c_q(E0) = 0 by identity (GZ1) of Section 5. (When p is ordinary and ram(p) = 1, A3 gives BSD(C,p) without J_D.)

**Type CM.** r = 0: P_C = {2, 3} (CM0). r = 1: P_C = {2, 3} union {p | N} union {p ramified in the CM field} union {inert p dividing J_D} union {p | num/den of the exact S_an}; split p by CM1s, inert p >= 5 by CM1i with ord_p J_D = 0 and v_an = 0.

Every p in P_C is then processed by Section 2 and gets a row in `coverage.csv`.

## 4. Exceptions

A pair (C, p) is an exception iff no rule closes it by the deadline, or it is closed only through inputs that are not rigorous. Two levels, both excluded from the theorem unless upgraded:
- `open`: no applicable rule (codes below);
- `numeric`: a rule applies but one of its inputs is a floating-point value without a certified interval (M1, M3, M4) or a GAP of its rule is unresolved. The `inputs` column lists the missing items.

`exceptions.csv` columns: `class,N,r,p,curves,type,red_p,ap,irr,tors,ram,surj,v_an,ub,ub_rule,code,level,obstruction`. One row per (C, p); `curves` lists all curves of C (the exception applies to each, by ISO). Codes:

| code | obstruction |
|---|---|
| E-ADD0 | r = 0, p odd, additive at p, no certified Heegner index of the rank-1 twist |
| E-IDX | ord_p J_D > 0 for every D tried and no sharper rule (includes p dividing two or more Tamagawa numbers, multiplicative p in rank 1) |
| E-LB | v_an >= 2, upper bound equals v_an, no lower bound for Sha[p] (needs a p-descent) |
| E-TORS | E[p] reducible with rational p-torsion in the class, or LW Theorem 1 case (a)/(b) |
| E-SS3 | p = 3 good supersingular, a_3 = +-3, and B2/C1 do not close |
| E-NORAM | ordinary p, ram(p) = 0, and B/C rules do not close |
| E-CM | CM class, p = 3 with field Q(sqrt -3), or bad/ramified p not closed by C1 |
| E-P2 | 2-part not certified |
| E-INPUT | certified input missing (which one, from Section 5) |
| anomaly | v_an odd, negative, or above the proved bound: stop and report |

The theorem is stated for all E with N < 10^4 and r_an <= 1 minus the curves of the classes appearing in `exceptions.csv`; the paper prints (class, p, code).

## 5. Rigorous inputs still missing, and the rules that need them

Tier A, CM0, CM0-3, CM1s and the type S generic rule need none of M1-M4. Everything else does.

- **M1. Interval for the periods.** Omega_E0 (real period times number of real components) and the area omega_1 Im(omega_2), by interval AGM (not written). Needed for x (B1, B2, type NS r = 0 generic), x_D and J_D (C1, C2, CM1i, type NS r = 1 generic, type CM r = 1), and any printed value of S_an.
- **M2. Denominator bounds and Manin constant.** x = n/(ninf M0 g) with n an integer and sqrt|D| L(E0^D,1) M0 g / Omega_2 an integer (Lemmas R0, R1a of `bsd-research/proof/steps/BSD.R01.FORM.P2.SEL10K.md`; columns `M0`, `g`, `n0`, `den`, `twist_D`, `twist_int` of `bsd-research/data/sel10k/sel10k_2part.csv`). With these an interval of width below 1/(2 ninf M0 g) identifies x and x_D exactly. Required: the referee's acceptance of the two lemmas, and a lit entry with exact locator for "Manin constant 1 for optimal curves in the range" (only mentioned in S15_INDEX T-KOL; `bsd-research/research/lit/jetchev2008.md` Remark 1.2 gives only that p not dividing N does not divide c). The denominator "dividing #T^2" in `bsd-research/research/s15/INVENTORY.md` Section 2 presupposes the formula and must not be used.
- **M3. Certified L-values.** L(E,1), L'(E,1): intervals from `bsd-research/scripts/lbcert.gp` (R31), relative width 1e-8 is enough. L(E0^D,1) (and L'(E0^D,1) for C1-0): the same method at conductor N D^2 is not yet run; `lfun` at two precisions (current scripts) is not a certificate. Needed for x_D, J_D.
- **M4. Height and saturation.** (a) A certified interval for h(G), G the generator used (`ellheight` is floating point). (b) G generates E0(Q)/tors: p-saturation for every p up to sqrt(h(G)/lambda) with lambda a proved lower bound for the canonical height of non-torsion points (the duplication constant `s2_dupS` and columns `log10S`, `log10M2`, `odd_index` of the 2-part pipeline are a starting point; `sat_ok` in `bsd-research/data/bsd_verification.csv` records only the primes actually tested). For a single pair (C, p) in tier C it is enough that G is not divisible by p modulo torsion (`ellisdivisible`), plus the certified value below. For the generic rule of type NS r = 1 and for S_an itself full saturation is required.
- **Certified index.** With M1, M3, M4 and Manin constant 1: Q_D = L'(E0,1) L(E0^D,1) sqrt|D| / (4 area h(G)) is a positive integer (normalisation of `bsd-research/scripts/heegner_index.gp`; `bsd-research/research/lit/grosszagier1986.md` Theorem (6.3), (6.4), with u = 1 and (D, 2N) = 1); an interval of width below 1 fixes it; J_D := Q_D. **GAP GZ1**: write and referee the lemma (GZ1): Q_D is the square of [E0(Q)/tors : Z y_K] up to a power of 2, and for odd p not dividing #E0(Q)_tors, ord_p S_an(E0) = ord_p J_D - ord_p x_D - ord_p prod_{q|N} c_q(E0) (Gross-Zagier, the factorisation L(E/K,s) = L(E,s) L(E^D,s) of `bsd-research/research/lit/gjpst2009.md` Proposition 3.15, and Omega_{E0^D} sqrt|D| = 2^k Omega_2(E0) for D odd, prime to N). The factor 4 against 1 in the two normalisations reported in the inventory is a power of 2 and does not affect odd p, but must be fixed before any statement at p = 2.
- **M5. Image of Galois.** (a) Mazur's isogeny theorem as a lit entry (for `irr`). (b) An explicit bound for surjectivity (`bsd-research/research/lit/gjpst2009.md` Theorem 2.3) and the exact sufficient test for surj(p) at a given p (`bsd-research/research/lit/gjpst2009.md` Proposition 2.5, Serre): neither statement is transcribed in lit, so `surj(p)` is 0 everywhere until they are, except p >= 11 for type S (`bsd-research/research/lit/gjpst2009.md` Theorem 2.1). Needed only for B1, C2 and the alternative citations; A1-A4, B2, C1 use `irr` only.
- **M6. Lower bounds.** No odd descent: pairs with v_an >= 2 close only through tier A (Section 2, LB).
- **M7. Sources to re-read on the printed page before the paper cites them**: JSW 7.2.1(i) (GAP B2), LW Theorem 14 (GAP C1), Miller Theorem 3.1(3) for bad p (GAP CM), Cha (not accessed), BSTW (preprint).

## 6. Order of execution for the script

Pass 1 (flags only, all 19347 classes, seconds per block): Section 0 table, rank certificate join (R31), P2 join, tier A, CM0/CM0-3/CM1s, type and P_C skeleton. Write `coverage.csv` rows closed here with `inputs` empty.
Pass 2 (r = 0 residual): x from `sel10k_2part.csv` (`n0`, `den`) or modular symbols; rules B1, B2. Level `numeric` until M1-M3 are certified.
Pass 3 (r = 1 residual and type NS/CM generic): join R30 (`bsd-research/data/heegner_idx/`), compute x_D, v_an by (GZ1), rules C1, C2, CM1i; p-saturation check of G for each p used.
Pass 4 (time-boxed, residual r = 0 pairs only): C1-0.
Pass 5: everything left goes to `exceptions.csv`; print counts by rule id, by code and by level.
All runs: `default(nbthreads,1)`, per-item `alarm`, no input from the terminal, block files with a final `#complete` line.

## Amendment 15:30Z: B2 for type S rank 0
Rule B2 needs only odd p of good or multiplicative reduction, irr(p) and L(E,1) != 0: JSW Theorem 7.2.1(i), printed p. 422 (`bsd-research/research/lit/jsw2017.md`); it needs no surjectivity, no ordinarity and no semistability, so it applies to semistable curves. Consequences, implemented in `bsd-research/scripts/s15_coverage.py`. (1) Generic rule: for type S, r = 0 with pin = pinned (x exact, Lemma R0), the generic rule is B2 with the P_C of type NS, r = 0 (Section 3); `SU2a|BSTW15` is kept only when x is not pinned. (2) Per pair: for type S, r = 0, a pair whose only closing rule is A2 (preprint) is closed through B2 when p is odd, red(p) good or multiplicative, irr(p) holds, x is available and v_an = 0 (ub = ord_p(x / prod c_q)); A2 stays as the fallback. A1 is still preferred when it applies. Rows at p = 3 are handled as the existing B2 code handles them (no separate code; GAP B2 on Kato's condition (12.5.2) as in Section 2). No other rule changes. Rule A3 has r = 1 and is unaffected.
