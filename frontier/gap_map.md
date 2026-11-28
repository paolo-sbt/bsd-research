# Gap map: from the known results to the full Birch and Swinnerton-Dyer conjecture over $\mathbb{Q}$

This file lists the open steps between what is proven (see `what_is_proven.md`, whose statement
numbers are cited as [§n.m]) and the full conjecture, ranked by how far each lies from current
methods. For each step it records what this repository contributes, if anything. Labels as in
`what_is_proven.md`; computational labels refer to `data/` and to Section 5 of the paper.

Notation: $r_{\mathrm{an}}=\operatorname{ord}_{s=1}L(E,s)$, $r=\operatorname{rank}E(\mathbb{Q})$.

## Ranked open steps

| # | Open step | What is known | Distance from current methods | Contribution here |
|---|---|---|---|---|
| G1 | Finiteness of Sha for some (any) curve with $r_{\mathrm{an}}\ge 2$ | Nothing unconditional [§14.2] | Requires a new idea: no Euler system or Heegner-point construction bounds Selmer groups of corank $\ge 2$ | None |
| G2 | $r = r_{\mathrm{an}}$ for all $E$ with $r_{\mathrm{an}}\ge2$ | Open in general; holds for a density $>66\%$ of curves overall [§10.2], and can be checked curve by curve when descent closes | No general construction of $r_{\mathrm{an}}$ independent points (higher Gross–Zagier over $\mathbb{Q}$ unknown; function-field analogue only [§13.1]) | Curve-by-curve verification for every curve of conductor $<10^4$ (G2-c below) |
| G3 | $r_{\mathrm{an}}\le1 \Rightarrow$ full BSD formula at **every** prime | Formula known at most primes: $p\ge11$ good ordinary semistable in rank 0 [§7.1], $p\ge5$ (and $p=3$ with a condition) good reduction, $E[p]$ irreducible, semistable in rank 1 [§9.1], CM cases [§5.1, §12] | Remaining primes: $p=2$; $p=3$ in general; primes of additive or multiplicative reduction; reducible $E[p]$; non-semistable curves. Active research area; incremental progress each year | Numerical agreement of the formula for all 62 298 curves of conductor $<10^4$ with $r_{\mathrm{an}}\le1$ (no new prime covered) |
| G4 | $r_{\mathrm{an}}\le 1$: finiteness of Sha | **Known** [§4.1] | Closed | — |
| G5 | Parity: $(-1)^{r}=w(E)$ | $p$-parity (Selmer corank) known (Dokchitser–Dokchitser); full parity implied by finiteness of Sha | Equivalent to G1-type input | Root number vs rank checked for every curve in the table |
| G6 | Counterexample | None known; the formula has been checked numerically for all curves in Cremona's tables [§Computations] | A counterexample would need $r\ne r_{\mathrm{an}}$ or a leading-term mismatch. In the computed range every curve satisfies the formula with $\#$Sha$_{\mathrm{an}}$ a perfect square | Independent re-verification for conductor $<10^4$: no anomaly (G6-c) |

### G2-c and G6-c: what the computations establish

For every one of the 64 687 curves of conductor $<10\,000$:

* **Rank** $r$ (KNOWN-THEOREM / unconditional computation): equal to the number of independent
  generators, with the upper bound from 2-descent closing (64 504 curves), or from
  Gross–Zagier–Kolyvagin when $r_{\mathrm{an}}\le1$ (183 curves where 2-descent does not close
  because of 2-torsion in Sha).
* **Analytic rank**: for $r_{\mathrm{an}}\in\{0,1\}$ the order is determined by the root
  number together with a numerically non-zero value; for $r_{\mathrm{an}}=2$ the vanishing of
  $L(E,1)$ is decided exactly by modular symbols (`data/modsym_rank_ge2.csv`) and $L'(E,1)=0$
  by the functional equation, so $r_{\mathrm{an}}=2$ holds provided the numerically computed
  $L''(E,1)\neq0$ (NUMERICALLY-VERIFIED). For the single curve with $r_{\mathrm{an}}=3$
  (5077a1), $L'(E,1)=0$ is a theorem of Buhler–Gross–Zagier, not re-proved here.
* **Weak BSD** therefore holds for each of these curves, with the rank-2 and rank-3 analytic
  ranks resting on a numerical non-vanishing of the leading derivative (NUMERICALLY-VERIFIED).
* **Strong BSD**: the quantity $\#\text{Ш}_{\mathrm{an}}$ computed from the formula is within
  $2\times10^{-34}$ of a perfect square integer for every curve (NUMERICALLY-VERIFIED). For
  $r_{\mathrm{an}}\le1$ this is consistent with, but does not by itself prove, the formula; for
  $r_{\mathrm{an}}\ge2$ it is evidence only, since finiteness of Sha is unknown (G1).

## What would settle BSD, and why this repository does not

* A **proof** needs G1–G3 in full generality. G1 and G2 for $r_{\mathrm{an}}\ge2$ have no known
  line of attack over $\mathbb{Q}$; this is the core difficulty of the problem and no step of it
  is closed here.
* A **counterexample** would have to lie outside every table computed so far. The searches
  here (G6-c) found none, which is consistent with all previous large-scale verifications.

Status of the conjecture after this work: **open** (CONJECTURAL), exactly as before. The
contribution is an independently reproduced, fully scripted verification in a stated range,
a cross-check against an independent implementation, a machine-checked formal statement of the
rank part, and an audited map of the literature.
