# BSD.R01.FORM.P2.UNIF.CLTZ49 -- Twists of X_0(49) (Coates-Li-Tian-Zhai, rank 0)

Method: others: Coates-Li-Tian-Zhai [coateslitianzhai2015], arXiv:1312.3884 v3, Theorem 1.2,
read in full (TeX source, Sections 1-6), with the normalisation checks (a)-(d) of the method,
and the isogeny transfer BSD.R01.FORM.ISO (p = 2).

## Statement (exactly as in the ledger)

Let A = X_0(49) (Cremona 49a1, CM by Q(sqrt -7)) and S_49 the set of elliptic curves E/Q
isogenous to A^(R) with R = q_1...q_r, r >= 1, distinct primes q_i = 1 mod 4 inert in
Q(sqrt -7) (the family of Coates-Li-Tian-Zhai, arXiv:1312.3884 v3, Theorem 1.2; where this
wording and the theorem differ, S_49 is the set satisfying both). For every E in S_49 with
r_an(E) <= 1 and N(E) >= 10000: the 2-part of the BSD formula for E, i.e.
ord_2(L^(r)(E,1)/(r! Omega_E Reg(E/Q))) = ord_2(#Sha(E/Q) prod_l c_l / #E(Q)_tors^2) with
r = r_an(E).

We prove the stronger statement without the restrictions r_an(E) <= 1 and N(E) >= 10000: for
every E in S_49, r_an(E) = 0, Sha(E/Q) is finite, L(E,1)/Omega_E is a non-zero rational number
and ord_2(L(E,1)/Omega_E) = ord_2(#Sha(E/Q) prod_l c_l(E) / #E(Q)_tors^2). (Reg(E/Q) = 1 since
E(Q) is finite.) The leaf statement is the special case of the members with N(E) >= 10000.

## Conventions (the ledger's, as fixed in BSD.R01.FORM.ISO)

For E/Q: omega_E is the invariant differential of a global minimal Weierstrass model;
Omega_E = int_{E(R)} |omega_E|; c_l(E) = [E(Q_l) : E_0(Q_l)]; Reg(E/Q) the Neron-Tate
regulator (1 if the rank is 0); r_an(E) = ord_{s=1} L(E,s); Lambda(E) = L^(r)(E,1)/r! with
r = r_an(E). "P_2(E)" (the 2-part of the BSD formula, BSD.R01.FORM.ISO, Definition): Sha(E)(2)
finite, Lambda(E)/(Omega_E Reg(E)) in Q^x and
ord_2(Lambda(E)/(Omega_E Reg(E))) = ord_2(#Sha(E)(2) prod_l c_l(E) / #E(Q)_tors^2).
E^(d) is the twist of E by Q(sqrt d)/Q.

## The cited theorem (locator re-checked in the version read)

[coateslitianzhai2015, Theorem 1.2] (arXiv v3; TeX label main3; numbering counted from the
\newtheorem counters: in Section 1 the theorem counter gives Theorem 1.1 = label bh,
Theorem 1.2 = main3, Theorem 1.3 = main4, Theorem 1.4 = main2). In the paper, A = X_0(49)
with minimal equation y^2 + xy = x^3 - x^2 - 2x - 1 (this is Cremona 49a1, a-invariants
[1,-1,0,-2,-1]), origin the cusp [infinity]; F = Q(sqrt -7); E^(d) is "the twist of E by the
quadratic extension Q(sqrt d)/Q" (first paragraph of Section 1).

> Theorem 1.2. Let R = q_1 ... q_r be a product of r >= 0 distinct primes, which are
> = 1 mod 4 and inert in the field F. Then L(A^(R), 1) != 0, A^(R)(Q) is finite, the
> Tate-Shafarevich group of A^(R) is finite of odd cardinality, and the full
> Birch-Swinnerton-Dyer conjecture is valid for A^(R).

"Full Birch-Swinnerton-Dyer conjecture" is defined in the paper by its formula (1.3)
(equation counter numbered within sections: (1.1) = the parametrization, (1.2) = the two
example equations, (1.3) = the formula):

  L(E,1)/omega(E) = c_infty(E) prod_{q | C} c_q(E) #Sha(E) / #E(Q)^2,

where omega(E) is "the least positive real period of a Neron differential on E", c_infty(E) the
number of connected components of E(R), c_q(E) = [E(Q_q) : E_0(Q_q)].

### Hypothesis table (K5, K13)

| hypothesis of Theorem 1.2 | where the family S_49 states it |
|---|---|
| A = X_0(49) with origin [infinity] | "A = X_0(49) (Cremona 49a1)": same curve (equation above) |
| R = q_1...q_r, r >= 0 | r >= 1 (a sub-case) |
| q_i distinct primes | "distinct primes q_i" |
| q_i = 1 mod 4 | "q_i = 1 mod 4" |
| q_i inert in F = Q(sqrt -7) | "inert in Q(sqrt -7)" |
| twist A^(R) by Q(sqrt R)/Q | A^(R), ledger convention E^(d) = twist by Q(sqrt d) |

The theorem has no further hypothesis. Its conclusion is not used beyond what it states: we use
L(A^(R),1) != 0, A^(R)(Q) finite, Sha(A^(R)) finite, and formula (1.3) for A^(R). The rank-one
Theorem 1.4 of the paper is not used (it gives no Sha order). The wording of the ledger family
and the theorem agree, so S_49 is exactly the set of curves isogenous to some A^(R) of
Theorem 1.2 with r >= 1.

## Proof

Fix R = q_1...q_r as in the statement (r >= 1) and write B = A^(R).

**Step 1 (BSD for B, translated to the ledger's normalisation; check (a)).** By Theorem 1.2,
L(B,1) != 0, B(Q) is finite, Sha(B) is finite, and (1.3) holds for B:
L(B,1)/omega(B) = c_infty(B) prod_q c_q(B) #Sha(B)/#B(Q)^2.
(i) L-value: the paper's L(E,s) is the usual complex L-series of E/Q (Section 1), the same
function as the ledger's; r_an(B) = 0 because L(B,1) != 0, so Lambda(B) = L(B,1).
(ii) Period: a Neron differential of E/Q is, up to sign, the invariant differential omega_E of a
global minimal model, and E(R) is a compact real Lie group with c_infty(E) connected components,
each a translate of the identity component; |omega_E| integrates to omega(E) (the least positive
real period) over the identity component, hence
Omega_E = int_{E(R)} |omega_E| = c_infty(E) omega(E).
So (1.3) is equivalent to L(B,1)/Omega_B = prod_q c_q(B) #Sha(B)/#B(Q)^2, i.e. the ledger
formula with no power of 2 to track. (For B itself the paper also proves c_infty(B) = 1:
[coateslitianzhai2015, Proposition 3.10(i)], because Q(A[2]) = F is imaginary; then
Omega_B = omega(B) = Omega_infty(A^(R)), the period in the paper's L^(alg).)
(iii) Regulator: B(Q) is finite, so Reg(B/Q) = 1 and #B(Q) = #B(Q)_tors.
(iv) Tamagawa numbers: c_q in (1.3) is [E(Q_q) : E_0(Q_q)], the ledger's c_l; primes of good
reduction contribute 1 to both products.
Hence L(B,1)/(Omega_B Reg(B)) is a non-zero rational number (it equals the right-hand side) and
ord_2(L(B,1)/(Omega_B Reg(B))) = ord_2(#Sha(B) prod_l c_l(B)/#B(Q)_tors^2). As Sha(B) is finite,
#Sha(B)(2) and #Sha(B) have the same 2-adic order, so P_2(B) holds.

Traceability of the 2-part inside the source (not needed for the logic above; it is the
paper's own deduction of the 2-part, printed after Theorem 4.4): Theorem 4.4 gives
ord_2(L(B,1)/Omega_infty(B)) = r - 1 (Section 4, Zhao's method; Theorem 5.7 gives a second proof
by Waldspurger's formula); Corollary 3.5 with M = R = R_+ (every q_i = 1 mod 4) gives
Sha(B)(2) = 0 and rank 0 (the reduced 2-Selmer group vanishes); Proposition 3.10 gives
c_infty = 1, c_2 = 1 (D_R = R is odd), c_7 = 2, c_{q_i} = 2, so ord_2(prod c_l) = r + 1; and
B(Q)[2^infty] = Z/2Z (paragraph before Corollary 3.5: for M = 1 mod 4 prime to 7 the 2-primary
subgroup of A^(M)(Q) has order 2, by good reduction at 2 and complex multiplication). The 2-part reads r - 1 = 0 + (r + 1) - 2.

**Step 2 (transfer along the isogeny class; check (d)).** Let E be in S_49, so there is an
isogeny phi: B -> E over Q for some B = A^(R) as in Step 1 (isogeny is a symmetric relation by
the dual isogeny, so the direction is immaterial). By BSD.R01.FORM.ISO (a), r_an(E) = r_an(B) = 0
and rk E(Q) = rk B(Q) = 0; so E(Q) is finite, Reg(E/Q) = 1 and Lambda(E) = L(E,1). By
BSD.R01.FORM.ISO (c) with p = 2, Sha(E)(2) is finite since Sha(B)(2) is, and by
BSD.R01.FORM.ISO (d) with p = 2, P_2(B) (Step 1) implies P_2(E):
L(E,1)/Omega_E is a non-zero rational number and
ord_2(L(E,1)/Omega_E) = ord_2(#Sha(E)(2) prod_l c_l(E)/#E(Q)_tors^2).

**Step 3 (finiteness of the whole of Sha(E)).** Let n = deg phi and phi^: E -> B the dual
isogeny, so phi o phi^ = [n] on E. Then [n] on Sha(E) factors as
Sha(E) --phi^_*--> Sha(B) --phi_*--> Sha(E), so n Sha(E) is contained in the image of the
finite group Sha(B), hence is finite. Sha(E)[n] is a quotient of the n-Selmer group
S^(n)(E/Q), which is finite [silverman1986, Chapter X, Theorem 4.2(b)] (exact sequence
0 -> E(Q)/nE(Q) -> S^(n)(E/Q) -> Sha(E)[n] -> 0, loc. cit. Theorem 4.2(a)). From
0 -> Sha(E)[n] -> Sha(E) --[n]--> n Sha(E) -> 0, Sha(E) is finite. Hence
ord_2 #Sha(E)(2) = ord_2 #Sha(E), and Step 2 is exactly
ord_2(L^(r)(E,1)/(r! Omega_E Reg(E/Q))) = ord_2(#Sha(E/Q) prod_l c_l / #E(Q)_tors^2) with
r = r_an(E) = 0.

**Step 4 (the restrictions of the leaf).** Every E in S_49 has r_an(E) = 0 <= 1, so the
hypothesis r_an(E) <= 1 removes nothing, and Steps 1-3 hold for every E in S_49, in particular
for those with N(E) >= 10000. This proves the leaf statement. QED.

Remark (size of the family, not used). N(A^(R)) = 49 R^2 (R = 1 mod 4 is coprime to 14; the
twist is unramified at 2 and 7 and A has good reduction at each q_i), and the conductor is an
isogeny invariant; so the condition N(E) >= 10000 means R >= 15, i.e. it excludes exactly the
classes R = 5 and R = 13 (the primes = 1 mod 4 inert in Q(sqrt -7) begin 5, 13, 17, 41, ...).

## Numerical consistency check (not part of the proof)

PARI/GP 2.19.1, a scratch run (not an artifact): for R in {17, 41, 65, 85, 205, 221, 1105}
(r = 1, 1, 2, 2, 2, 2, 3), for every curve E of the isogeny class of A^(R) (4 curves each,
via ellisomat), on the minimal model: N(A^(R)) = 49 R^2, L(E,1)/Omega_E (lfun, Omega_E =
E.omega[1] times the number of real components) is the rational 1, 1, 2, 2, 2, 2, 100
respectively, ord_2 of it equals r - 1, prod c_l = 2^(r+1), #E(Q)_tors = 2, and the analytic
order of Sha is 1 (R < 1105) and 25 (R = 1105), odd, as Theorem 1.2 states; the 2-part identity
of the leaf holds numerically on all 28 curves. This is a consistency check only.

## Cited results

- [coateslitianzhai2015] J. Coates, Y. Li, Y. Tian, S. Zhai, Quadratic twists of elliptic
  curves, Proc. Lond. Math. Soc. (3) 110 (2015) 357-394, doi 10.1112/plms/pdu059,
  arXiv:1312.3884 v3 (read in full from the TeX source): Theorem 1.2, formula (1.3);
  for traceability only: Corollary 3.5 and the paragraph before it, Proposition 3.10, Theorem 4.4,
  Theorem 5.7.
  Numbering is that of arXiv v3; the journal numbering was not read (check (b)).
- [silverman1986] J. H. Silverman, The Arithmetic of Elliptic Curves, Chapter X, Theorem 4.2
  (the Selmer group S^(n)(E/Q) is finite and sits in 0 -> E(Q)/nE(Q) -> S^(n) -> Sha[n] -> 0).
- Ledger step used: BSD.R01.FORM.ISO (PROVEN): parts (a), (c), (d) with p = 2.

## Checks of the method

(a) Normalisations: L-value identical; the paper's period omega(E) times c_infty(E) is the
ledger's Omega_E, and (1.3) carries c_infty on its right-hand side, so the two formulas are
identical (no power of 2 to track); regulator 1 (rank 0); Tamagawa numbers identical; torsion
identical. (b) Hypotheses compared clause by clause in the table above; locator re-checked in
arXiv v3 (Theorem 1.2 = label main3). (c) Entry coateslitianzhai2015 added to
bsd-research/bib/refs.bib after reading, with doi and arXiv id. (d) BSD.R01.FORM.ISO (p = 2)
moves the 2-part from A^(R) to every curve of its isogeny class (Step 2), and Step 3 supplies
finiteness of the whole Sha(E), needed for ord_2 #Sha(E/Q) in the ledger wording.
