# Referee verdict: gap C5 (AGM period formulas of `bsd-research/scripts/s15_period.py`)

Question: defect R1 of `bsd-research/research/s15/REFEREE_COVERAGE.md` (period formulas without a lit
locator, CITE-GAP C5 of `bsd-research/research/s15/REFEREE_LEMMAS.md`). Inputs: the librarian's
transcription in `bsd-research/research/lit/cremona1997.md` (addendum s16:lit, Section 3.7, printed
pp. 97-98, and Section 2.8, p. 31), `bsd-research/scripts/s15_period.py` (function `periods`, `ivagm`,
`bracket`), `bsd-research/proof/s15/LEMMAS_S15.md` Section 1 and Lemma N (accepted).

## Verdict

| quantity | sign of disc | verdict |
|---|---|---|
| w1 (least positive real period Omega_1), n_inf, Omega_E = n_inf w1 | disc > 0 | ACCEPT |
| w1, n_inf, Omega_E = w1 | disc < 0 | ACCEPT |
| Im w2 and area = w1 Im w2 | disc > 0 | ACCEPT |
| Im w2 and area = w1 Im w2 | disc < 0 | REPAIR: formula not in the source; a written derivation must be recorded (below) |
| AGM enclosure, root brackets (interval part of the script) | both | ACCEPT |

Scope of the ACCEPT: every quantity that rank-0 rows use (x = L(E0,1)/Omega_E0 and its pin, rules
B2, P2r0, M1 for x). Rank-1 rows with disc < 0 (area, Omega_2 = 2 area/Omega_E0, q_1, Q_D) keep C5
until the repair is done. C5 may therefore be listed as accepted for Omega (all rows) and for the area
of disc > 0 rows only.

## Checks

1. disc > 0. With the script's labels e1 > e2 > e3 (Cremona's e3 > e2 > e1), the script's
   w1 = pi/AGM(sqrt(e1-e3), sqrt(e1-e2)) and Im w2 = pi/AGM(sqrt(e1-e3), sqrt(e2-e3)) are the two
   formulas (3.7.1), p. 97, with the positive square roots of p. 98; there w1 is a positive real and
   w2 a pure imaginary element of a Z-basis of the lattice. A real element m w1 + n w2 has n = 0, so
   w1 is the least positive real period Omega_1, and Lambda is rectangular: n_inf = 2, iota = 1,
   Omega_E = 2 w1, area = w1 |w2| (Lemma N(a), (b)). Matches the script (`nc = 2`).
2. disc < 0. Cremona p. 98: omega_1 = pi/AGM(z, conj z) = pi/AGM(|z|, s), z = sqrt(e - e_c) = s + it,
   s > 0, e the real root. Re-derived: the first AGM step of (z, conj z) is (s, |z|); with
   g(x) = (x - e)(x - u - iv)(x - u + iv) = f(x)/4, |z|^4 = |e - e_c|^2 = g'(e) = 3e^2 + b2 e/2 + b4/2,
   so b = |z|^2; Re z^2 = e - u = (3e + b2/4)/2 = a/2 (sum of the roots is -b2/4); s^2 = (|z|^2 +
   Re z^2)/2 = (2b + a)/4 > 0 (z is not purely imaginary since v != 0); by homogeneity
   pi/AGM(|z|, s) = 2 pi/AGM(2 sqrt b, sqrt(2b + a)). This is the script's w1, as the lit file says.
   Real elements of the basis lattice are Z w1, so w1 = Omega_1; one real component, n_inf = 1,
   Omega_E = w1 (Lemma N(a)). Matches (`nc = 1`).
3. Differential. Section 3.7 does not name the differential (lit file). The setting of p. 97 is the
   equation in Y = y + (a1 x + a3)/2, for which dx/(2y + a1 x + a3) = dx/(2Y), the differential of
   LEMMAS_S15 Section 1. Independent check of the constant (not through PARI's `E.omega`): the integral
   over E(R)^0 of |dx/(2Y)| equals the integral from e_max to infinity of dx/sqrt(g(x)) (two branches
   Y = +-sqrt g); numerical quadrature of this integral agrees with the script's w1 to 40 digits on
   9 curves (5 with disc > 0, 4 with disc < 0, including 5002a1 and 5124c1) and with `E.omega[1]` on
   all 9; a factor 2 would be visible. Together with RAT1 Lemma 4 (E(R)^0 = xi(R/Z Omega_1)) this fixes
   the differential. Editorial note (non-blocking): the librarian should add the locator where the
   book defines the period lattice of E through dx/(2y + a1 x + a3).
4. Enclosures. `bracket` certifies each real root by an exact rational sign change of the integer
   cubic; the disc > 0 branch checks that the three brackets are disjoint (three distinct roots, hence
   all roots). `ivagm` iterates 16 times on outward-rounded intervals and returns the hull of both
   sequences; by the AM-GM argument recorded in cremona1997.md, b_n <= AGM <= a_n for n >= 1 and every
   starting pair in the input intervals, so the hull contains the AGM. iv.pi is an enclosure. Correct.
   (The docstring says "for every n >= 0"; true only for a0 >= b0, irrelevant since n = 16 is used.)

## Repair for disc < 0, Im w2 and area (rank-1 rows only)

The script's Im w2 = pi/AGM(2 sqrt b, sqrt(2b - a)) is not printed in the source (lit file: "NOT in
the book"). A derivation exists from recorded statements and must be written by the author and
recorded, not supplied by the referee as a proof: apply the p. 98 formula to the real curve
Y'^2 = -g(-x') (the twist by -1; its real root is -e, and its a, b are -a, b), note that
(x, Y) -> (-x, iY) multiplies the differential by i, so Lambda_E cap iR = i Z w1(twist), i.e.
Omega_2 = 2 pi/AGM(2 sqrt b, sqrt(2b - a)); then Lemma N(a) (n_inf = 1) gives Im w2 = Omega_2/2 and
area = w1 Omega_2/2 = w1 Im w2. Numerical quadrature of the imaginary period agrees with the script on
the 4 disc < 0 curves above to 8-20 digits (quadrature accuracy), evidence only. Until this is
recorded, rows that use area with disc < 0 keep C5.

Final: REVIEWED C5 ACCEPT (Omega both signs; area disc > 0) / REPAIR (Im w2, area for disc < 0).
