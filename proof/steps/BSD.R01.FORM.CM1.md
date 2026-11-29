# BSD.R01.FORM.CM1 — CM, analytic rank one, odd good primes

Method: Iwasawa main conjectures for CM elliptic curves (Rubin at ordinary primes, Pollack–Rubin at
supersingular primes), transferred to the complex BSD formula by Kobayashi's p-adic Gross–Zagier
formula at supersingular primes and Perrin-Riou's at ordinary primes. The combination is the published
theorem kobayashi2012rims Theorem 1.1 (proof in kobayashi2013, Corollary 1.4). This draft checks that
its hypotheses and conventions match the leaf, and derives the leaf from it.

## Statement

**Leaf statement (as recorded).** For every elliptic curve E/Q with complex multiplication,
r_an(E) = 1, and every odd prime p of good reduction for E: the p-part of the BSD formula for E, i.e.

  ord_p( L^(r)(E,1) / (r! Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l / #E(Q)_tors^2 ),  r = r_an(E).

**Hypotheses.**
- (H1) E/Q is an elliptic curve with complex multiplication: End_{Qbar}(E) is an order in an imaginary
  quadratic field K. The order need not be maximal.
- (H2) r_an(E) = ord_{s=1} L(E,s) = 1.
- (H3) p is an odd prime and E has good reduction at p (p does not divide the conductor N of E).

No hypothesis on how p splits in K, on a_p, or on p >= 5 is needed. Both p split in K (good ordinary)
and p inert in K (good supersingular), including p = 3, are covered.

**Conventions** (the same as in the parent leaf): omega_E is the Néron differential of a
global minimal model of E over Q; Omega_E = int_{E(R)} |omega_E|; Reg(E/Q) is the regulator of the
Néron–Tate height pairing on E(Q); c_l = [E(Q_l) : E_0(Q_l)]; E(Q)_tors is the torsion subgroup.

## Results used

**(K) [kobayashi2012rims, Theorem 1.1, p. 63].** The article is in Japanese. Translation of the
statement as read:

> Theorem 1.1. Assume that E/Q has complex multiplication and that its analytic rank is 1. Then the
> full BSD conjecture is true up to 2, bad prime factors and sign. That is, the only prime factors that
> appear in the quotient of the left-hand side by the right-hand side of (ii) of the conjecture are 2
> and the bad primes of E/Q.

Here (ii) is the conjecture as stated on p. 62 of the same article: Sha(E/Q) is finite and, with
r = ord_{s=1} L(E/Q,s),

  Reg_infty(E/Q)^{-1} (Omega_E^+)^{-1} (r!)^{-1} (d^r/ds^r) L(E/Q,s)|_{s=1}
      = #Sha(E/Q) prod_l Tam(E/Q_l) / #E(Q)_tors^2,

where Reg_infty(E/Q) is the regulator of the Néron–Tate height pairing, Omega_E^+ = int_{E(R)} |omega_E|
with omega_E the Néron differential of the minimal model, l runs over the bad primes of E/Q, and
Tam(E/Q_l) is the Tamagawa number at l. The article defines "analytic rank" as ord_{s=1} L(E/Q,s)
(p. 62).

Hypothesis check of (K) against the leaf:

| Hypothesis of (K) | Where the leaf has it |
|---|---|
| E is an elliptic curve over Q | (H1) |
| E has complex multiplication (no condition on the order) | (H1) |
| analytic rank ord_{s=1} L(E/Q,s) = 1 | (H2) |

(K) has no condition on p, since it is a statement at all primes at once. Its conclusion excludes only
the prime 2 and the bad primes. The leaf asks for one prime p that is odd (so p != 2) and good
(so p is not a bad prime), so the leaf's conclusion is weaker than that of (K) and lies inside it.

Where (K) is proved: kobayashi2012rims is the author's expository article of kobayashi2013
(abstract, p. 61). The CM consequence is stated in kobayashi2013 as Corollary 1.4. This locator comes
from jsw2017, Introduction, Section 1.2: "If E has complex multiplication ... see [Kob13, Cor. 1.4]". The
zbMATH review of kobayashi2013 (Zbl 1300.11053) gives the same content: for CM elliptic curves of analytic
rank 1, the full BSD conjecture holds up to an element of Z[1/(2N)]^x, using the main conjecture proved
by rubin1991 and pollackrubin2004.

**Supporting statements in the same article.** These were read and explain why (K) covers both
splitting types. They are not needed for the deduction below.
- [kobayashi2012rims, p. 63, paragraph after Theorem 1.1]: complex multiplication is assumed in
  Theorem 1.1 because in that case the Iwasawa main conjecture and the non-triviality of the p-adic
  height are known.
- [kobayashi2012rims, Theorem 2.2 and Remark 2, p. 66]: the p-adic Gross–Zagier formula is proved for
  an auxiliary field in which p splits. When p is supersingular, or when E has CM, p may also be
  inert in that field.
- [kobayashi2012rims, Corollary 2.3, p. 66]: let E/Q have analytic rank 1, and let it have CM or good
  supersingular reduction at p. Then the p-adic regulator Reg_{p,alpha}(E/Q) is nonzero, and
  L'(E/Q,1)/(Reg_infty(E/Q) Omega_E^+) = (1 - 1/alpha)^{-2} L_p'(E/Q,alpha,1)/Reg_{p,alpha}(E/Q).
- [kobayashi2012rims, Remark, p. 67]: the p-adic height is non-trivial at good supersingular p
  (because alpha is not in Q_p). At ordinary primes of CM curves it is non-trivial by Bertrand.
- The main conjecture inputs have these hypotheses. At split p: rubin1991 Theorem 4.1(i) and
  Theorem 12.3, with p not dividing w_K and p > 2. At inert p:
  pollackrubin2004, Theorem of the Introduction, restated in Section 7 as the main result (label
  mainthm in the arXiv TeX source, which gives the number 7.8 from the shared counter; the number was
  not checked in the Annals PDF). Its hypotheses, read in the TeX source: E/Q has CM and p > 2 is a
  prime where E has good supersingular reduction. So p = 3 is included. An odd good p never divides
  w_K: w_K = 6 only for K = Q(sqrt -3), and 3 ramifies there, so 3 is a bad prime for every curve with
  CM by an order of Q(sqrt -3) (this is proved in the sibling leaf for rank zero).

## Proof

Let E and p satisfy (H1)–(H3). By (H2), r = r_an(E) = 1, so r! = 1 and the left-hand side of the leaf is
A := L'(E,1)/(Omega_E Reg(E/Q)).

*Step 1: both sides are non-zero rational numbers.* By BSD.R01.RANK, rank E(Q) = 1 and Sha(E/Q) is
finite. So B := #Sha(E/Q) prod_l c_l / #E(Q)_tors^2 is a positive rational number. By
BSD.R01.FORM.RAT1, A is a non-zero rational number. So ord_p A and ord_p B are defined.

*Step 2: the conventions of (K) match the leaf up to powers of 2.* Omega_E^+ in (K) is
int_{E(R)} |omega_E| for the Néron differential of the minimal model. This is Omega_E of the leaf.
Tam(E/Q_l) = c_l. For good l, c_l = 1, so the product over bad l in (K) equals prod_l c_l. The
torsion and Sha terms are the same. Reg_infty(E/Q) is the Néron–Tate regulator. Two normalizations of
the canonical height (h_hat or 2 h_hat) are in use. Since rank E(Q) = 1, the two regulators differ by
a factor 2^{+-1}. Let A' be the left-hand side of (ii) in the normalization of kobayashi2012rims, with
r = 1. Then A'/A is in {1, 2, 1/2}, so ord_p A' = ord_p A for odd p.

*Step 3: apply (K).* By (H1) and (H2), (K) applies to E. Its conclusion says that the rational number
A'/B is, up to sign, a product of integer powers of 2 and of primes of bad reduction of E. So A'/B is in
Z[1/(2N)]^x. By (H3), p is odd and p does not divide N. Hence ord_p(A'/B) = 0. By Step 2,

  ord_p A = ord_p A' = ord_p B,

which is the leaf's equality for r = r_an(E) = 1. QED

## Dependencies (ledger)

- BSD.R01.RANK (PROVEN): rank E(Q) = r_an(E) and Sha(E/Q) is finite when r_an(E) <= 1.
- BSD.R01.FORM.RAT1 (PROVEN): L'(E,1)/(Omega_E Reg(E/Q)) is in Q^x when r_an(E) = 1.

## Citations

- kobayashi2012rims: Theorem 1.1 (p. 63). This is the only result the deduction uses. Also read:
  BSD conjecture (i), (ii) on p. 62; Theorem 2.2, Remark 2 and Corollary 2.3 (p. 66); Remark (p. 67).
- kobayashi2013: Corollary 1.4. This is where (K) is proved. The locator comes from jsw2017, and the
  content is confirmed by the zbMATH review. The text of kobayashi2013 was not read (closed access).
- jsw2017: Introduction, Section 1.2 (arXiv:1512.06894v1, TeX source). Used only for the locator
  of kobayashi2013 Corollary 1.4.
- pollackrubin2004: Theorem of the Introduction (= Section 7, label mainthm). rubin1991: Theorem 4.1,
  Theorem 12.3. These are context for the reviewer and are not used in the
  deduction.

## Declared gaps and points for the citation review

1. The deduction rests on one cited theorem, kobayashi2012rims Theorem 1.1. That article is
   expository: it states Theorem 1.1 as a consequence of kobayashi2013 combined with known results
   (main conjectures, non-triviality of p-adic heights, the results of Schneider and Perrin-Riou on
   p-adic BSD up to a p-adic unit), and it does not give a full proof. The primary statement
   kobayashi2013 Corollary 1.4 was not read. Its hypotheses are assumed to be those of Theorem 1.1 of
   the expository article and of the zbMATH review (CM, analytic rank 1). The review should check
   Corollary 1.4 of kobayashi2013 if it can access the text.
2. Translation: the theorem is quoted from the Japanese text layer of the repository PDF. Some
   characters are lost in the layer before the word for "left-hand side" in the second sentence. The
   meaning ("the quotient of the two sides of (ii)") is clear from the context and from the slides of
   the same author's talk (CM, analytic rank 1: full BSD true up to a power of bad primes and 2).
3. Conflicting signal for the reviewer: arXiv 2611.29641 (Wan, Xiang, Xu, November 2026, not refereed)
   presents the BSD formula for CM curves of analytic rank one at primes non-split in K as new. In its
   introduction it credits earlier work only for split p (Li–Tian–Yan–Zhu), and it does not cite
   kobayashi2013. No error in kobayashi2013 is claimed there or in any source read. Two other sources
   use Kobayashi's result at inert primes: jsw2017 (Section 1.2) and Li–Liu–Tian, arXiv 1605.01481
   (proof of Theorem 1.2, for y^2 = x^3 - n^2 x at every p not dividing 2n, which includes inert
   p = 3).
