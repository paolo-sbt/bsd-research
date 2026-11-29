# What is proven toward the Birch and Swinnerton-Dyer conjecture for $E/\mathbb{Q}$

Each statement below carries exactly one label: **KNOWN-THEOREM** (proved, with the hypotheses stated), **CONDITIONAL** (proved only under an unproved hypothesis), or **CONJECTURAL**. Citation keys refer to `bib/refs.bib`. Where a hypothesis or theorem number could not be checked against a source page that was opened, this is said explicitly. Theorem numbers are mostly omitted for that reason.

**Notation.** $E/\mathbb{Q}$ is an elliptic curve of conductor $N$, $L(E,s)$ its Hasse–Weil $L$-function, $r_{\mathrm{an}}=\operatorname{ord}_{s=1}L(E,s)$, $r=\operatorname{rank}E(\mathbb{Q})$, $\text{Ш}=\text{Ш}(E/\mathbb{Q})$ the Tate–Shafarevich group, $\rho_{E,p}$ and $\bar\rho_{E,p}$ the $p$-adic and mod-$p$ Galois representations. The $p$-part of the BSD formula means
$$
\operatorname{ord}_p\!\left(\frac{L^{(r)}(E,1)}{r!\,\Omega_E\,\operatorname{Reg}(E/\mathbb{Q})}\right)=\operatorname{ord}_p\!\left(\frac{\#\text{Ш}\cdot\prod_{\ell}c_\ell}{\#E(\mathbb{Q})_{\mathrm{tors}}^{2}}\right).
$$

**Statement 0.** CONJECTURAL. (BSD.) $r=r_{\mathrm{an}}$, $\text{Ш}$ is finite, and the leading Taylor coefficient of $L(E,s)$ at $s=1$ is given by the formula above (with $\Omega_E$ the real period and $c_\ell$ the Tamagawa numbers, and the torsion factor $\#E(\mathbb{Q})_{\mathrm{tors}}^2$ in the denominator).

---

## 1. Modularity

**Statement 1.1.** KNOWN-THEOREM. Every semistable elliptic curve over $\mathbb{Q}$ is modular, i.e. $L(E,s)=L(f,s)$ for a weight-2 newform $f$ of level $N$.
- Reference: Wiles, *Modular elliptic curves and Fermat's Last Theorem*, Ann. of Math. (2) 141 (1995), 443–551 [wiles1995]; Taylor–Wiles, *Ring-theoretic properties of certain Hecke algebras*, Ann. of Math. (2) 141 (1995), 553–572 [taylorwiles1995].
- Gap: Modularity gives analytic continuation and the functional equation of $L(E,s)$ and makes Heegner point and Euler system methods available. It says nothing by itself about $r$ versus $r_{\mathrm{an}}$ or about $\text{Ш}$.

**Statement 1.2.** KNOWN-THEOREM. Every elliptic curve over $\mathbb{Q}$ is modular.
- Reference: Breuil–Conrad–Diamond–Taylor, *On the modularity of elliptic curves over $\mathbb{Q}$: wild 3-adic exercises*, J. Amer. Math. Soc. 14 (2001), 843–939 [bcdt2001].
- Gap: as in 1.1. This removes the semistability hypothesis from every later theorem that uses modularity only as an input.

## 2. CM curves: Coates–Wiles

**Statement 2.1.** KNOWN-THEOREM. Let $E/\mathbb{Q}$ have complex multiplication by the ring of integers of an imaginary quadratic field. If $L(E,1)\neq 0$, then $E(\mathbb{Q})$ is finite.
- Reference: Coates–Wiles, *On the conjecture of Birch and Swinnerton-Dyer*, Invent. Math. 39 (1977), 223–251 [coateswiles1977]. (The paper treats curves with CM over number fields containing the CM field; the statement above is the specialization to $\mathbb{Q}$.)
- Gap: only the rank inequality $r=0$ when $r_{\mathrm{an}}=0$; no statement on $\text{Ш}$ or on the leading coefficient. The converse direction ($r=0\Rightarrow L(E,1)\ne 0$) is not given.

## 3. Gross–Zagier

**Statement 3.1.** KNOWN-THEOREM. Let $E/\mathbb{Q}$ be modular of conductor $N$, $K$ an imaginary quadratic field satisfying the Heegner hypothesis for $N$ (every prime dividing $N$ splits in $K$), and $y_K\in E(K)$ the associated Heegner point. Then $L'(E/K,1)$ equals an explicit non-zero constant (involving the Petersson norm of the newform and $\sqrt{|D_K|}$) times the Néron–Tate height $\hat h(y_K)$. In particular $L'(E/K,1)\neq0$ if and only if $y_K$ has infinite order. (The original paper imposes mild additional conditions on the discriminant; the exact conditions were not re-verified here.)
- Reference: Gross–Zagier, *Heegner points and derivatives of $L$-series*, Invent. Math. 84 (1986), 225–320 [grosszagier1986].
- Gap: it relates analytic and arithmetic objects but does not by itself bound $E(K)$ or $\text{Ш}$ from above; that is done by Kolyvagin's theorem.

## 4. Kolyvagin and non-vanishing for twists

**Statement 4.1.** KNOWN-THEOREM. Let $E/\mathbb{Q}$ be modular and $K$ as in 3.1. If the Heegner point $y_K$ has infinite order, then $E(K)$ has rank one and $\text{Ш}(E/K)$ is finite. Combined with 3.1, 4.2 and modularity: if $r_{\mathrm{an}}\le 1$ then $r=r_{\mathrm{an}}$ and $\text{Ш}(E/\mathbb{Q})$ is finite.
- Reference: Kolyvagin, *Finiteness of $E(\mathbb{Q})$ and $\text{Ш}(E,\mathbb{Q})$ for a subclass of Weil curves*, Math. USSR Izv. 32 (1989), 523–541 [kolyvagin1989]; Kolyvagin, *Euler systems*, in The Grothendieck Festschrift II, Progr. Math. 87 (1990), 435–483 [kolyvagin1990]. The 1989 paper proves the result for a subclass of curves; removal of the extra hypotheses in full generality is the combined effect of the later literature (the statement for all modular $E/\mathbb{Q}$ with $r_{\mathrm{an}}\le1$ is the standard consequence; the precise attribution of each step was not re-verified here).
- Gap: nothing beyond analytic rank $1$. No information about the order of $\text{Ш}$ or the exact BSD formula (only finiteness), and the structure theorem of Kolyvagin gives only bounds, not equalities for individual primes, without further Iwasawa-theoretic input (see Sections 7–10).

**Statement 4.2.** KNOWN-THEOREM. (Non-vanishing for twists.) For a modular $E/\mathbb{Q}$ there exist imaginary quadratic fields $K$ satisfying the Heegner hypothesis for which $L(E,1)\neq 0$ (when $r_{\mathrm{an}}=0$ this is used for the quadratic twist) or $L'(E/K,1)\neq0$ (when $r_{\mathrm{an}}=1$), as needed to apply 3.1 and 4.1.
- References: Bump–Friedberg–Hoffstein, *Nonvanishing theorems for $L$-functions of modular forms and their derivatives*, Invent. Math. 102 (1990), 543–618 [bfh1990]; Murty–Murty, *Mean values of derivatives of modular $L$-series*, Ann. of Math. (2) 133 (1991), 447–475 [murtymurty1991]. (The exact form of the existence statement each paper proves, and any restrictions on $K$ or the twist, were not re-verified here.)
- Gap: these are existence statements for auxiliary fields; they say nothing directly about $E$.

## 5. Rubin: the CM case

**Statement 5.1.** KNOWN-THEOREM. For $E/\mathbb{Q}$ with CM by the ring of integers of an imaginary quadratic field $K$, Rubin proved the "main conjectures" of Iwasawa theory for $K$ (in the sense of his paper), and as a consequence: if $L(E,1)\neq 0$ then $\text{Ш}(E/\mathbb{Q})$ is finite and the $p$-part of the BSD formula holds for primes $p$ in a range depending on $K$ (primes not dividing the number of roots of unity of $K$; the precise range was not re-verified here).
- Reference: Rubin, *The "main conjectures" of Iwasawa theory for imaginary quadratic fields*, Invent. Math. 103 (1991), 25–68 [rubin1991].
- Gap: only $r_{\mathrm{an}}=0$ in this statement; for $r_{\mathrm{an}}=1$ in the CM case see Section 12 and 12.2. Primes outside Rubin's range are not covered by this theorem.

## 6. Kato

**Statement 6.1.** KNOWN-THEOREM. For $E/\mathbb{Q}$ and odd primes $p$ satisfying Kato's hypotheses (these include that the image of $\rho_{E,p}$ is large enough; the precise hypothesis was not re-verified here), Kato's Euler system yields one divisibility of the cyclotomic Iwasawa main conjecture: the characteristic ideal of the Pontryagin dual of the $p^\infty$-Selmer group over the cyclotomic $\mathbb{Z}_p$-extension divides the (algebraic) $p$-adic $L$-function. Consequences: if $L(E,1)\ne0$ then $\text{Ш}(E/\mathbb{Q})[p^\infty]$ is finite, with an upper bound for its order in terms of $L(E,1)/\Omega_E$.
- Reference: Kato, *$p$-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004), 117–290 [kato2004].
- Gap: Kato gives an inequality, not equality. It does not give the BSD formula without the opposite divisibility (Section 7) and it says nothing in rank $\ge 2$.

## 7. Skinner–Urban

**Statement 7.1.** KNOWN-THEOREM. The Iwasawa–Greenberg main conjectures (one-, two- and three-variable) hold for a large class of modular forms that are ordinary at an odd prime $p$. For elliptic curves, the zbMATH review (Wei Feng) summarises the outcome as: the cyclotomic main conjecture holds for semistable $E/\mathbb{Q}$ and primes $p\ge11$ of good ordinary reduction, hence the $p$-part of the BSD formula holds if $L(E,1)\ne0$, while if $L(E,1)=0$ the Selmer group has corank at least one. The exact hypotheses of the theorem as stated in the paper (additional conditions on $\bar\rho_{E,p}$ and on ramification at primes dividing $N$, and the weaker bound on $p$) were not verified here; the summary above is the only version checked.
- Reference: Skinner–Urban, *The Iwasawa main conjectures for $\mathrm{GL}_2$*, Invent. Math. 195 (2014), 1–277 [skinnerurban2014].
- Gap: for rank $0$ this is the source of the $p$-part of BSD for semistable curves at ordinary $p$ under the hypotheses of the paper. Primes that are supersingular, additive, or divide $2N$, and non-semistable curves, are outside it (see Section 11).

## 8. Skinner's converse and Zhang's Kolyvagin conjecture

**Statement 8.1.** KNOWN-THEOREM. (Skinner.) For $E/\mathbb{Q}$ semistable, with non-split multiplicative reduction at one odd prime or split multiplicative reduction at two odd primes: if $r=1$ and $\text{Ш}(E/\mathbb{Q})$ is finite, then $r_{\mathrm{an}}=1$. A similar result holds for abelian varieties attached to weight-2 newforms. The proof uses Iwasawa theory over an imaginary quadratic field and shows that a $p$-adic logarithm of a Heegner point is non-zero. (Hypotheses as given in the arXiv abstract; the published version's statement may be more detailed and was not compared.)
- Reference: Skinner, *A converse to a theorem of Gross, Zagier, and Kolyvagin*, Ann. of Math. (2) 191 (2020), 329–354 [skinner2020]; arXiv:1405.7294.
- Gap: the $p$-converse in this form assumes finiteness of $\text{Ш}$ (or at least a Selmer condition) and imposes reduction-type conditions. See Sections 12.1–12.3 for later $p$-converse theorems with weaker hypotheses.

**Statement 8.2.** KNOWN-THEOREM. (Kolyvagin's conjecture, W. Zhang.) For elliptic curves over $\mathbb{Q}$, certain derived Heegner classes are $p$-indivisible, as conjectured by Kolyvagin, for primes $p\ge5$ of good ordinary reduction with surjective $\bar\rho_{E,p}$, under mild ramification hypotheses at primes $\ell\,\|\,N$ with $\ell\equiv\pm1\pmod p$. (Hypotheses as quoted in the introduction of [jsw2017], which refers to Theorem 7.3 of Zhang's paper for an extra ramification condition; they were not checked in Zhang's paper directly.) Skinner–Zhang extend this to multiplicative reduction at $p\ge5$: $p$-indivisibility of derived Heegner classes for certain $E/\mathbb{Q}$, assuming $\bar\rho_{E,p}$ irreducible, $p$ split in $K$, and conditions on Tamagawa factors (hypotheses from the arXiv abstract).
- References: W. Zhang, *Selmer groups and the indivisibility of Heegner points*, Camb. J. Math. 2 (2014), 191–253 [zhang2014]; Skinner–Zhang, *Indivisibility of Heegner points in the multiplicative case*, arXiv:1407.1099 [skinnerzhang2014] (preprint).
- Gap: Kolyvagin's conjecture is open outside these hypotheses (for example for small primes, non-surjective $\bar\rho_{E,p}$, or other reduction types). **Statement 8.3.** CONJECTURAL. Kolyvagin's conjecture in full generality (all $E/\mathbb{Q}$, all $p$).

## 9. Jetchev–Skinner–Wan: BSD formula in analytic rank one

**Statement 9.1.** KNOWN-THEOREM. Let $E/\mathbb{Q}$ be semistable with $\operatorname{ord}_{s=1}L(E,s)=1$ and let $p\ge5$ be a prime of good reduction with $E[p]$ irreducible. Then the $p$-part of the BSD formula holds. The same holds for $p=3$ if $a_3(E)=0$ whenever $E$ has supersingular reduction at $3$.
- Reference: Jetchev–Skinner–Wan, *The Birch and Swinnerton-Dyer formula for elliptic curves of analytic rank one*, Camb. J. Math. 5 (2017), 369–434 [jsw2017]; arXiv:1512.06894. (The ar5iv text of the arXiv version records the main result as Theorem 1.2.1.)
- Gap: not covered are $p=2$, primes of bad (multiplicative or additive) reduction, reducible $E[p]$, and non-semistable curves; no case with $r_{\mathrm{an}}\ge 2$.

## 10. Bhargava–Shankar; Bhargava–Skinner; Bhargava–Skinner–Zhang

**Statement 10.1.** KNOWN-THEOREM. Ordering elliptic curves over $\mathbb{Q}$ by height, the average size of the $2$-Selmer group is $3$, so the limsup of the average rank is at most $3/2$; the average size of the $3$-Selmer group is $4$, giving average rank below $1.17$ (as stated in the arXiv abstract), and combined with results of Dokchitser–Dokchitser, a positive proportion of curves have rank $0$; with Skinner–Urban, a positive proportion of curves have analytic rank $0$ and satisfy BSD (arXiv abstract).
- References: Bhargava–Shankar, *Binary quartic forms having bounded invariants, and the boundedness of the average rank of elliptic curves*, Ann. of Math. (2) 181 (2015), 191–242 [bhargavashankar2015quartic]; *Ternary cubic forms having bounded invariants, and the existence of a positive proportion of elliptic curves having rank 0*, Ann. of Math. (2) 181 (2015), 587–621 [bhargavashankar2015cubic].
- Gap: these are statements about density, not about a specific curve. They give no information on any individual curve of rank $\ge2$.

**Statement 10.2.** KNOWN-THEOREM. A positive proportion of elliptic curves over $\mathbb{Q}$ (ordered by height) have both algebraic and analytic rank one. A majority (more than $66\%$) of all elliptic curves over $\mathbb{Q}$, ordered by height, satisfy the BSD rank conjecture ($r=r_{\mathrm{an}}$).
- References: Bhargava–Skinner, *A positive proportion of elliptic curves over $\mathbb{Q}$ have rank one*, J. Ramanujan Math. Soc. 29 (2014), 221–242 [bhargavaskinner2014]; Bhargava–Skinner–Zhang, *A majority of elliptic curves over $\mathbb{Q}$ satisfy the Birch and Swinnerton-Dyer conjecture*, arXiv:1407.1826 [bsz2014] (arXiv preprint; no journal publication is listed on the arXiv page).
- Gap: the proportion is not $100\%$ and a quantitative statement about curves of rank $\ge2$ is not obtained from this. Full BSD (including the formula and finiteness of $\text{Ш}$) for a majority is not claimed.

## 11. Primes $p=2,3$, additive reduction and supersingular primes

**Statement 11.1.** KNOWN-THEOREM. (Supersingular main conjectures: results verified.) Kobayashi's $\pm$-Selmer groups and Sprung's work give the formulation of the main conjecture at supersingular primes; Kobayashi and Sprung's papers establish the algebraic framework and the relation between the $\pm$ and the signed (or "sharp/flat") main conjectures. Burungale–Skinner–Tian–Wan prove the main conjecture for semistable $E/\mathbb{Q}$ at supersingular primes $p\nmid 2N$ (with an imaginary quadratic field in which $p$ splits used in the proof) and, in their abstract's words, give the first infinite families of non-CM curves for which BSD holds. Their preprint also states that it supersedes an earlier preprint that has since been withdrawn.
- References: Kobayashi, *Iwasawa theory for elliptic curves at supersingular primes*, Invent. Math. 152 (2003), 1–36 [kobayashi2003]; Sprung, *Iwasawa theory for elliptic curves at supersingular primes: a pair of main conjectures*, J. Number Theory 132 (2012), 1483–1506 [sprung2012]; Burungale–Skinner–Tian–Wan, *Zeta elements for elliptic curves and applications*, arXiv:2409.01350 [bstw2024] (preprint).
- Only the titles and abstracts were checked; the precise hypotheses of the individual theorems (in particular any restriction to $a_p=0$ versus $a_p\ne 0$) were not verified here for Kobayashi and Sprung, so the account of Kobayashi and Sprung is deliberately limited to their titles and the existence of the framework.
- Gap: the main conjecture is a statement about Selmer groups over the cyclotomic $\mathbb{Z}_p$-extension; deducing the full $p$-part of BSD requires further input, and for primes $p\mid 2N$ or additive reduction no comparable general theorem was verified.

**Statement 11.2.** CONJECTURAL. (What is not covered by anything verified above.) The $p$-part of the BSD formula for $p=2$, for primes of additive reduction, and for non-semistable curves with non-surjective $\bar\rho_{E,p}$ is not established in general. For $p=2,3$ and additive reduction no abstract of a general theorem was found and read, so none is asserted. Section 12.1 gives CM-case results of Burungale–Tian that have no restriction on $p$ in the rank zero statement.

## 12. Recent work (2020–2026)

All statements below are taken from abstract pages that were opened.

**Statement 12.1.** KNOWN-THEOREM. (Rank zero $p$-converse, CM case.) Let $E/\mathbb{Q}$ have CM and let $p$ be any prime. If the $\mathbb{Z}_p$-corank of the $p^\infty$-Selmer group of $E$ is zero, then $\operatorname{ord}_{s=1}L(E,s)=0$. Combined with known results on the distribution of $2^\infty$-Selmer groups, this gives the first case of the even-parity Goldfeld conjecture: for about $50\%$ of positive square-free $n$, the twist $E^{(n)}:ny^2=x^3-x$ of the congruent number curve has $L(E^{(n)},1)\neq0$.
- Reference: Burungale–Tian, *A rank zero $p$-converse to a theorem of Gross–Zagier, Kolyvagin and Rubin*, Ann. of Math. (2) 203 (2026), 1–13 [burungaletian2026]; arXiv:2506.03465.
- Gap: this is a converse to the implication "$L(E,1)\ne0\Rightarrow$ Selmer corank $0$", not a proof of the BSD formula for these curves; it concerns CM curves only.

**Statement 12.2.** KNOWN-THEOREM. ($p$-converse, rank one, CM case.) For $E/\mathbb{Q}$ with CM and $p>3$ a prime of good ordinary reduction, a corank-one $p^\infty$-Selmer group implies $r_{\mathrm{an}}=1$. (Taken from a search-result summary of the Inventiones abstract; the journal text was not read, so the hypotheses should be checked.)
- Reference: Burungale–Tian, *$p$-converse to a theorem of Gross–Zagier, Kolyvagin and Rubin*, Invent. Math. 220 (2020), 211–253 [burungaletian2020].
- Gap: CM only; $p>3$ ordinary only.

**Statement 12.3.** KNOWN-THEOREM. ($p$-converse, multiplicative reduction; soft $p$-converse.) Castella: a $p$-converse to the Gross–Zagier–Kolyvagin theorem for $E/\mathbb{Q}$ at primes $p>3$ of multiplicative reduction (using a $p$-adic formula of Bertolini–Darmon–Prasanna and an exceptional-zero formula for Heegner points; Skinner–Zhang and Venerucci obtained similar results independently under additional hypotheses, per his abstract). Kim: a soft $p$-converse for non-CM $E/\mathbb{Q}$ with good ordinary reduction at $p>3$ and irreducible $\bar\rho_{E,p}$, implying that for $E/\mathbb{Q}$, "rank one with $\text{Ш}$ finite" is equivalent to analytic rank one.
- References: Castella, arXiv:2409.01360 [castella2024] (preprint); Kim, arXiv:2109.12344 [kim2021] (preprint).
- Gap: preprints; the precise theorems and any further hypotheses were not read in full text.

**Statement 12.4.** KNOWN-THEOREM. (Zeta elements.) Burungale–Skinner–Tian–Wan construct $p$-adic zeta elements for $E/\mathbb{Q}$ (conductor $N$, $p\nmid 2N$, with an imaginary quadratic field $L$ in which $p$ splits), prove the main conjecture for semistable curves at supersingular primes, give the first infinite families of non-CM curves for which BSD holds, and prove a conjecture of Perrin-Riou relating Beilinson–Kato elements to rational points (all per the arXiv abstract) [bstw2024].
- Gap: preprint; the families are infinite but sparse. The theorem does not give BSD for general $E$ at $p\mid 2N$ or for $r_{\mathrm{an}}\ge2$. Their "full BSD" claims are for families that were not read in detail.

## 13. Function field analogue: Yun–Zhang

**Statement 13.1.** KNOWN-THEOREM. (Function fields; not a statement about $E/\mathbb{Q}$.) Over a global function field of odd characteristic, for a quadratic extension and an unramified (part I) or square-free-level ramified (part II) cuspidal automorphic representation of $\mathrm{PGL}_2$, the $r$-th central derivative of the quadratic base change $L$-function is expressed in terms of self-intersection numbers of Heegner–Drinfeld cycles on moduli stacks of shtukas with $r$ modifications ($r$ even in part I; odd vanishing orders become accessible in part II). This is the function-field analogue of the Waldspurger and Gross–Zagier formulas.
- References: Yun–Zhang, *Shtukas and the Taylor expansion of $L$-functions*, Ann. of Math. (2) 186 (2017), 767–911 [yunzhang2017]; part (II), Ann. of Math. (2) 189 (2019), 393–526 [yunzhang2019].
- Gap: there is no known transfer of these methods to $\mathbb{Q}$. They give higher-order analogues of Gross–Zagier formulas but no Kolyvagin-type bound on Selmer groups for $r_{\mathrm{an}}\ge2$.

## 14. Analytic rank $\ge 2$

**Statement 14.1.** CONJECTURAL. For $E/\mathbb{Q}$ with $r_{\mathrm{an}}\ge2$: $r=r_{\mathrm{an}}$, $\text{Ш}$ is finite, and the BSD formula holds.

**Statement 14.2.** KNOWN-THEOREM. The finiteness of $\text{Ш}(E/\mathbb{Q})$ is known for $r_{\mathrm{an}}\le1$ (Sections 4, 6).

**Remark 14.3** (state of knowledge; a report on the literature, not a mathematical statement, so it carries no label). Finiteness of $\text{Ш}$ is open for $r_{\mathrm{an}}\ge2$. The introduction of a 2026 preprint states that there is "not even a single known example" of an elliptic curve over $\mathbb{Q}$ of rank two for which the finiteness of $\text{Ш}$ is known unconditionally; it cites for the partial results only $p$-primary vanishing criteria (Stein–Wuthrich and Coates–Liang–Sujatha) and gives no further source for the open status. That preprint itself proves only a criterion for $p^\infty$-parts of $\text{Ш}$ for rank-two CM curves at individual good ordinary primes $p$ and does not establish finiteness of $\text{Ш}$.
- Reference: Banwait, *Second derivatives of $p$-adic $L$-functions and the Shafarevich–Tate group of rank-two CM elliptic curves*, arXiv:2609.08431 (2026) [banwait2026] (preprint).
- Gap: the folklore statement ("no curve of analytic rank $\ge2$ is known to have finite $\text{Ш}$") appears to be still accurate as of that preprint, but its support is one recent introduction rather than a survey; it could not be checked against an independent survey. Whether $r=r_{\mathrm{an}}$ is known for individual curves with $r_{\mathrm{an}}\ge2$ was not verified and is not asserted.

---

## Summary of the frontier

**Rank $0$ and $1$ (analytic rank $\le1$).**
- Known unconditionally for every $E/\mathbb{Q}$: $r=r_{\mathrm{an}}$ and $\text{Ш}$ finite (modularity [wiles1995, bcdt2001], Gross–Zagier [grosszagier1986], Kolyvagin [kolyvagin1989, kolyvagin1990], with non-vanishing input [bfh1990, murtymurty1991]).
- $p$-part of the BSD formula: in rank $0$, for semistable curves and ordinary primes under the Skinner–Urban hypotheses (summarised above: $p\ge11$ good ordinary per the review; exact hypotheses not verified) [skinnerurban2014], with Kato's divisibility [kato2004]; in rank $1$, for semistable curves and primes $p\ge5$ of good reduction with $E[p]$ irreducible, and $p=3$ with a condition at supersingular reduction [jsw2017]; for CM curves, Rubin's results in rank $0$ [rubin1991]. Supersingular primes: partial results via the main conjecture [bstw2024] (preprint). The formula is **not** known in general at $p=2$, at additive primes, or for reducible $E[p]$.
- Proportions: a positive proportion of curves have analytic rank $0$ and satisfy BSD; a positive proportion have rank $1$; more than $66\%$ satisfy the rank part of BSD [bhargavashankar2015cubic, bhargavashankar2015quartic, bhargavaskinner2014, bsz2014].
- Converse theorems: rank $1$ with finite $\text{Ш}$ implies $r_{\mathrm{an}}=1$ under reduction hypotheses [skinner2020]; further $p$-converses [burungaletian2020, burungaletian2026, castella2024, kim2021].

**Rank $\ge2$.** Nothing is known in general. In particular, the Heegner-point and Euler-system methods do not apply, and no unconditional finiteness result for $\text{Ш}$ is known for any rank-two (or higher) curve, according to the introduction of [banwait2026]. Function-field higher-derivative formulas exist [yunzhang2017, yunzhang2019] but have no analogue over $\mathbb{Q}$ yet.

**Finiteness of $\text{Ш}$.** Known for $r_{\mathrm{an}}\le1$; open for $r_{\mathrm{an}}\ge2$ (and open for any individual curve of rank $\ge2$).

**Computations.** Cremona's tables list ranks and BSD invariants (including the analytic order of $\text{Ш}$ predicted by BSD, exact only for rank $0$) for conductors up to $500000$ [cremonadata]. Full BSD formula has been verified for specific curves of analytic rank $0$ or $1$: Grigorov–Jorza–Patrikis–Stein–Tarniţă treat non-CM curves of conductor at most $1000$ and rank $\le1$, up to odd primes dividing certain Tamagawa numbers or the degree of a rational cyclic isogeny [gjpst2009]; Miller proved the formula for $16714$ of the $16725$ such curves of conductor below $5000$ [miller2011]; Creutz–Miller use second isogeny descents to complete the verification for rank $0$ or $1$ with conductor below $5000$ [creutzmiller2012]. (For these computations the stated scopes were confirmed from abstracts only; the possibility of erratum in individual lemmas of [gjpst2009] was reported in a search snippet and was not verified, so it is not asserted.)
