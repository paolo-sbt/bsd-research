# BSD.R01.FORM.CM — CM curves, r_an <= 1, odd good primes: the p-part of the BSD formula

Method: integration of the PROVEN children BSD.R01.FORM.RUBDESC, BSD.R01.FORM.CM0RES and
BSD.R01.FORM.CM1 by a case split on r_an(E) and on whether p divides w_K. The children
BSD.R01.FORM.ISO and BSD.R01.FORM.RUBIN3 (part (c) only) enter only through BSD.R01.FORM.RUBDESC,
which uses ISO to pass from CM by a non-maximal order to CM by O_K and RUBIN3(c) for the formula over K.
No other ledger result and no computation is added at this level.

## Statement

**Theorem.** Let E/Q be an elliptic curve with complex multiplication and r_an(E) <= 1, and let p
be an odd prime of good reduction for E. Then Sha(E/Q) is finite, the quotient
L^(r)(E,1)/(r! Omega_E Reg(E/Q)) is a non-zero rational number, and

  ord_p( L^(r)(E,1) / (r! Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l / #E(Q)_tors^2 ),
  with r = r_an(E).

## Conventions (the same in the parent and in all three children used)

- "E has complex multiplication" means End_{Qbar}(E) != Z. Over a field of characteristic 0 the
  endomorphism ring of an elliptic curve is Z or an order O in an imaginary quadratic field K
  [silverman2009, Corollary III.9.4] (locator not re-read; classical). So E has CM by an order O of a
  uniquely determined imaginary quadratic field K = O (x) Q. O need not be maximal. (End_Q(E) = Z for
  every E/Q, so no other reading of "CM" gives a non-empty class; see BSD.R01.FORM.CM0RES, "Reading of
  CM by an order of K".)
- w_K = #O_K^x is attached to the maximal order O_K of K, also when O is not maximal. This is the
  convention in the statements of both BSD.R01.FORM.RUBDESC ("p not dividing w_K = #O_K^x", for E
  with CM by an order of K) and BSD.R01.FORM.CM0RES ("p dividing w_K = #O_K^x", for E with CM by an
  order of K).
- L(E,s) is entire (BSD.MOD), r_an(E) = ord_{s=1} L(E,s) >= 0. Omega_E = int_{E(R)} |omega_E| with
  omega_E the invariant differential of a global minimal model over Q; c_l = [E(Q_l) : E_0(Q_l)]
  (= 1 at good l); Reg(E/Q) is the Néron–Tate regulator (= 1 if rank E(Q) = 0); E(Q)_tors the
  torsion subgroup. These are the conventions of BSD.R01.FORM.ISO (used by BSD.R01.FORM.RUBDESC) and
  of BSD.R01.FORM.CM1. The only normalisation not fixed by them, the factor 1 or 2 in the canonical
  height, changes Reg(E/Q) by a power of 2 and therefore no ord_p for p odd; it plays no role when
  rank E(Q) = 0, and BSD.R01.FORM.CM1 (Step 2) handles it for rank 1.

## Children used (statements as PROVEN)

- **BSD.R01.FORM.RUBDESC.** E/Q with CM by an order of K, L(E,1) != 0, p an odd prime of good
  reduction with p not dividing w_K = #O_K^x. Conclusion: r_an(E) = 0, E(Q) and Sha(E/Q) are finite,
  L(E,1)/Omega_E is a non-zero rational number and
  ord_p(L(E,1)/Omega_E) = ord_p(#Sha(E/Q) prod_l c_l(E) / #E(Q)_tors^2), i.e. the parent's identity with
  r = 0 and Reg(E/Q) = 1. (Its Step 0 reduces CM by an order O = Z + f O_K to CM by O_K by a
  Q-isogeny and BSD.R01.FORM.ISO(c),(d); its Step 3 uses BSD.R01.FORM.RUBIN3(c).)
- **BSD.R01.FORM.CM0RES.** Theorem: if End_{Qbar}(E) is an order of K, E has bad reduction at every
  prime ramified in K. Corollary: there is no pair (E,p) with E/Q CM by an order of K, p odd, p good
  for E, p | w_K (an odd p divides w_K only for p = 3, K = Q(sqrt -3), and 3 ramifies in that K). The
  corollary uses no hypothesis on L(E,1).
- **BSD.R01.FORM.CM1.** E/Q with CM (any order), r_an(E) = 1, p odd prime of good reduction.
  Conclusion: Sha(E/Q) finite, L'(E,1)/(Omega_E Reg(E/Q)) a non-zero rational number, and the parent's
  identity with r = 1 (in Step 1 and Step 3 of that proof).

## Proof

Let (E, p) satisfy the hypotheses of the Theorem. By the first convention, End_{Qbar}(E) is an order
O of a unique imaginary quadratic field K; put w_K = #O_K^x. Since L(E,s) is entire, r = r_an(E) is
an integer >= 0, so r_an(E) <= 1 means r in {0, 1}; and r = 0 holds if and only if L(E,1) != 0.
Exactly one of the following three cases occurs.

**Case 1: r = 0 and p does not divide w_K.** Then L(E,1) != 0, E has CM by the order O of K, p is
odd, of good reduction and prime to w_K: these are exactly the hypotheses of BSD.R01.FORM.RUBDESC.
It gives that E(Q) and Sha(E/Q) are finite, L(E,1)/Omega_E is in Q^x and
ord_p(L(E,1)/Omega_E) = ord_p(#Sha(E/Q) prod_l c_l / #E(Q)_tors^2). As E(Q) is finite,
rank E(Q) = 0, Reg(E/Q) = 1 and E(Q)_tors = E(Q); with r = 0, L^(r)(E,1)/r! = L(E,1). So the
left-hand side of the parent is L(E,1)/Omega_E and the conclusion of RUBDESC is the parent's identity
in the parent's normalisation.

**Case 2: r = 0 and p divides w_K.** Then (E, p) is a pair with E/Q CM by an order of K,
L(E,1) != 0, p odd, p of good reduction for E and p | w_K. By the Corollary of BSD.R01.FORM.CM0RES no
such pair exists: p | w_K with p odd forces p = 3 and K = Q(sqrt -3), and then E has bad reduction at
3 (CM0RES, Theorem, since 3 ramifies in Q(sqrt -3)), contradicting the good reduction of E at p.
So Case 2 is empty and the Theorem holds in it vacuously.

**Case 3: r = 1.** E/Q has CM (by an arbitrary order), r_an(E) = 1 and p is an odd prime of good
reduction: these are exactly the hypotheses of BSD.R01.FORM.CM1, whose conclusion is the parent's
identity with r = r_an(E) = 1, together with the finiteness of Sha(E/Q) and the rationality and
non-vanishing of L'(E,1)/(Omega_E Reg(E/Q)), in the same normalisation (CM1, "Conventions" and
Step 2). No condition relating p to w_K or to the splitting of p in K is needed in this case.

**Exhaustiveness.** r in {0, 1}; for r = 0, either p | w_K or not. So Cases 1–3 cover every pair
(E, p) of the Theorem, with no condition on the order O (Case 1 through RUBDESC Step 0 and ISO,
Cases 2 and 3 directly), on the field K, on the splitting of p in K, or on a_p. In each case the
conclusion is the parent's identity with r = r_an(E), with Sha(E/Q) finite and the left-hand quotient
in Q^x, so both ord_p are defined. QED

**Remark.** The Theorem of BSD.R01.FORM.CM0RES shows in fact that for every E/Q with CM and every odd
prime p of good reduction, p does not divide w_K (whatever r_an(E) is); so in Case 1 the hypothesis
p not dividing w_K is automatic. The case split is kept as in the plan.

## Hypotheses and dependencies

- Ledger (children, PROVEN, non-superseded): BSD.R01.FORM.RUBDESC, BSD.R01.FORM.CM0RES,
  BSD.R01.FORM.CM1; through RUBDESC also BSD.R01.FORM.ISO and BSD.R01.FORM.RUBIN3 (part (c) only).
- Ledger (other): BSD.MOD, only for "L(E,s) entire, so r_an(E) is an integer >= 0 and r_an(E) = 0
  iff L(E,1) != 0".
- Further ledger steps are used inside the children (their own declared dependencies) and are not
  invoked directly here.

## References

- silverman2009, Corollary III.9.4 (endomorphism ring in characteristic 0 is Z or an order in an
  imaginary quadratic field; locator not re-read, classical). All other citations are those of the
  children.

## Gaps

None at the level of this integration. The open points declared by the children (in particular the
citation points 1–3 of BSD.R01.FORM.CM1 on kobayashi2012rims / kobayashi2013, and the unre-read
textbook locators of BSD.R01.FORM.RUBDESC and BSD.R01.FORM.CM0RES) are inherited unchanged; the children were
made PROVEN by their reviews with these points declared.
