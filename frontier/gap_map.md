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

For every one of the 64 687 curves of conductor $<10\,000$ (`data/summary.json`; labels as in
the paper, Section 3):

* **Rank** (NUMERICALLY-VERIFIED). The listed generators give the lower bound. The upper
  bound comes from 2-descent (64 504 curves), or, for 183 curves of analytic rank 0 with
  $\#\text{Ш}_{\mathrm{an}}\in\{16,64\}$, from the next item. The non-singularity of the
  height matrix is tested in floating point.
* **Analytic rank 0** (PROVEN-HERE, computer-assisted). $L(E,1)\neq0$ is decided exactly by
  modular symbols for every isogeny class (`data/modsym_classes.csv`). With Gross–Zagier–
  Kolyvagin this gives, for each of the 30 427 curves, $E(\mathbb{Q})$ finite and Sha finite.
* **Analytic rank 1** (CONDITIONAL on a numerical value). $L(E,1)=0$ by the root number.
  $L'(E,1)\neq0$ is numerical only, with every value $\ge 0.306$.
* **Analytic rank 2**. $L(E,1)=0$ exactly by modular symbols and $L'(E,1)=0$ by the root
  number (PROVEN-HERE). $L''(E,1)\neq0$ is numerical, with every value $\ge 0.759$
  (NUMERICALLY-VERIFIED).
* **Analytic rank 3**. For 5077a1, $L'(E,1)=0$ is the theorem of Buhler–Gross–Zagier, not
  re-proved here.
* **Leading term** (NUMERICALLY-VERIFIED). $\#\text{Ш}_{\mathrm{an}}$ is within
  $2\times10^{-34}$ of a perfect square for every curve. For $r_{\mathrm{an}}\le1$ this is
  consistent with the formula but does not prove it. For $r_{\mathrm{an}}\ge2$ it is evidence
  only, since finiteness of Sha is unknown (G1).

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
