# yunzhang2019 -- Yun, Zhang: Shtukas and the Taylor expansion of L-functions (II)

## Bibliographic data
- Zhiwei Yun, Wei Zhang. Shtukas and the Taylor expansion of L-functions (II). Ann. of Math. (2) 189 (2019), no. 2, 393-526 (journal reference as given in the arXiv listing).
- URL read: https://arxiv.org/abs/1712.08026 (arXiv:1712.08026, version 2), via HTML rendering https://ar5iv.org/abs/1712.08026. Pages: section/theorem numbers only.

## Setup (Section 1.1; quoted)
"Let $X$ be a smooth projective and geometrically connected curve over a finite field $k=\mathbb{F}_{q}$ of characteristic $p\neq 2$ . Let $F=k(X)$ ... Let $G={\mathrm{PGL}}_{2}$ ... Let $X^{\prime}$ be another smooth projective and geometrically connected curve over $k$ together with a double cover $\nu:X^{\prime}\rightarrow X$." (ramification of $\nu$ now allowed; $R$ = ramification locus, $\rho=\deg R$, $g'-1=2(g-1)+\rho/2$.)
Level data: $\Sigma$ finite set of closed points; "$\pi$ ... isomorphic to an unramified twist of the Steinberg representation at each $x\in\Sigma$ , and unramified away from $\Sigma$"; $N=\deg\Sigma$; assumption "The sets $R$ and $\Sigma$ are disjoint."
Normalised L-functions: $\mathscr{L}(\pi,s+\frac12)=q^{(2g-2+N/2)s}L(\pi,s+\frac12)$, $\mathscr{L}(\pi\otimes\eta,s+\frac12)=q^{(2g-2+\rho+N/2)s}L(\pi\otimes\eta,s+\frac12)$; two-variable $\mathscr{L}_{F'/F}(\pi,s_1,s_2):=\mathscr{L}(\pi,s_1+s_2+\frac12)\mathscr{L}(\pi\otimes\eta,s_1-s_2+\frac12)$ with functional equation $\mathscr{L}_{F'/F}(\pi,s_1,s_2)=(-1)^{r(\pi_{F'})}\mathscr{L}_{F'/F}(\pi,-s_1,-s_2)$, $r(\pi_{F'})=\#\{x\in\Sigma\mid x\text{ is inert in }X'\}$. Hence $\mathscr{L}^{(r_+,r_-)}_{F'/F}(\pi)=0$ unless $r_++r_-\equiv r(\pi_{F'}) \bmod 2$.
Heegner hypothesis: "All places in $\Sigma_{f}$ are split in $X^{\prime}$ (1.4); All places in $\Sigma_{\infty}$ are inert in $X^{\prime}$ (1.5)." $r\equiv\#\Sigma_\infty \bmod 2$. Stacks ${\mathrm{Sht}}^{r}_{G}(\Sigma;\Sigma_{\infty})$ with Iwahori level, smooth DM of dimension $2r$.

## Theorem 1.1 (quoted, spectral decomposition)
"There is a canonical decomposition of $\mathscr{H}^{\Sigma}_{G}$-modules $\mathrm{H}_{c}^{2r}({\mathrm{Sht}}^{\prime r}_{G}(\Sigma;\xi),\overline{\mathbb{Q}}_{\ell})=\big(\bigoplus_{\mathfrak{m}}V^{\prime}(\xi)_{\mathfrak{m}}\big)\oplus V^{\prime}(\xi)_{\operatorname{Eis}}$, where $\mathfrak m$ runs over a finite set of maximal ideals ... which do not contain the Eisenstein ideal, and $V'(\xi)_{\mathfrak m}$ ... is finite-dimensional over $\overline{\mathbb Q}_\ell$."

## Theorem 1.2 (main result, first formulation; quoted)
"Let $\pi$ be a cuspidal automorphic representation of $G(\mathbb{A}_{F})$ ramified at a finite set of places $\Sigma$ . Assume: For each $x\in\Sigma$ , $\pi_{x}$ is isomorphic to an unramified twist of the Steinberg representation; The ramification locus $R$ of the double cover $\nu:X^{\prime}\rightarrow X$ is disjoint from $\Sigma$ . We decompose $\Sigma$ as $\Sigma_{f}\sqcup\Sigma_{\infty}$ in a unique way so that the conditions (1.4) and (1.5) hold. Let $r$ be a non-negative integer such that $r\equiv\#\Sigma_{\infty}\mod 2.$ Let $\mu,\mu^{\prime}\in\mathfrak{T}_{r,\Sigma}$ . Let $r_{+}=\{1\leq i\leq r\mid\mu_{i}=\mu_{i}^{\prime}\},\ r_{-}=\{1\leq i\leq r\mid\mu_{i}\neq\mu_{i}^{\prime}\}.$ Then
$\frac{|\omega_{X}|q^{\rho/2-N}\varepsilon_{-}(\pi\otimes\eta)}{2(-\log q)^{r}L(\pi,{\mathrm{Ad}},1)}\mathscr{L}^{(r_{+},r_{-})}_{F^{\prime}/F}(\pi)=\big(Z^{\mu}_{\pi}(\xi),Z^{\mu^{\prime}}_{\pi}(\xi)\big)_{{\mathrm{Sht}}^{\prime r}_{G}(\Sigma;\xi)}.$"
(Here (r_+, r_-) in the displayed formula are the cardinalities; $|\omega_X|=q^{-(2g-2)}$; $\varepsilon_-(\pi\otimes\eta)\in\{\pm1\}$ product of Atkin-Lehner eigenvalues; $Z^\mu(\xi)$ cycle class of the Heegner-Drinfeld cycle $\theta'^\mu_{\xi,*}[{\rm Sht}_T^{\underline\mu}(\mu_\infty\cdot\xi)]$ in $\mathrm H_c^{2r}$.)

## Theorem 1.3 (second formulation; quoted)
Same assumptions, $0\le r_1\le r$, $\mu\in\mathfrak T_{r,\Sigma}$:
$\frac{|\omega_{X}|q^{\rho/2-N}}{2(-\log q)^{r}L(\pi,{\mathrm{Ad}},1)}\mathscr{L}^{(r_{1})}(\pi,\frac{1}{2})\mathscr{L}^{(r-r_{1})}(\pi\otimes\eta,\frac{1}{2})=\big(\varepsilon_{r_{1}}Z^{\mu}_{\pi}(\xi),\varepsilon_{r_{1}}Z^{\mu}_{\pi}(\xi)\big)_{{\mathrm{Sht}}^{\prime r}_{G}(\Sigma;\xi)}$, with $\varepsilon_{r_1}$ the idempotent in $\mathbb Q[(\mathbb Z/2)^r]$ built from the Galois involution acting on the legs.
Corollary 1.4: $\frac{2^{r-1}|\omega_{X}|q^{\rho/2-N}}{(-\log q)^{r}L(\pi,{\mathrm{Ad}},1)}\mathscr{L}^{(r)}(\pi,\frac{1}{2})\mathscr{L}(\pi\otimes\eta,\frac{1}{2})=\big(Y^{\mu}_{\pi}(\xi),Y^{\mu}_{\pi}(\xi)\big)_{{\mathrm{Sht}}^{r}_{G}(\Sigma;\xi)}$.

## Remark 1.5 (r = 1; quoted)
"Consider the case where $\Sigma_{\infty}$ consists of a single place $\infty$ , $r=1$ , and $\mu=\mu^{\prime}$ ... Theorem 1.2 reads $-\frac{|\omega_{X}|q^{\rho/2-N}}{2\log q\cdot L(\pi,{\mathrm{Ad}},1)}\mathscr{L}^{\prime}(\pi_{F^{\prime}},\frac{1}{2})=\left(Z^{\mu}_{\pi}(\xi),Z^{\mu}_{\pi}(\xi)\right)$. This is a direct analogue of the Gross-Zagier formula for modular curves [4]."

## Section 1.2.1 (quoted, scope for elliptic curves)
"for a non-isotrivial elliptic curve $E$ over $F$ with semistable reductions, its $L$-function $L(E,s)$ is the automorphic $L$-function $L(\pi,s+1/2)$ for some $\pi$ satisfying the conditions of our theorems."

## Section 1.3 (potential arithmetic applications; statements only)
Conjecture 1.6 (quoted in outline): for $r=\operatorname{ord}_{s=1/2}L(\pi_{F'},s)$ the class $Z^\mu_\pi(\xi)$ lies in $\pi^K\otimes\wedge^r(W'^{\mathrm{Fr}=q}_\pi)\otimes\ell_{\pi,\xi}$. This is a conjecture, not a theorem. The text also notes that Theorem 1.2 with super-positivity [part I, Thm B.2] shows $Z^\mu_\pi(\xi)\ne0$ when $r\ge\operatorname{ord}_{s=1/2}L(\pi_{F'},s)$, provided $L(\pi_{F'},s)$ is not constant.

## Proof method statement (Section 1.2.2, paraphrase flagged)
Relative trace formula comparison as in part I; new difficulty is the test function at ramified places $x\in R$ (formula for $h_x^\square$ in Section 2.4.1 via a moduli stack $\mathcal N_d$); cohomological spectral decomposition proved via "almost isomorphisms" of ind-perverse sheaves (Section 3.5).

## Not accessed / not checked
Journal pagination; proofs not read. Definition (4.5)-(4.6) of $\Sigma_\pm(\mu,\mu')$ and $\mathfrak T_{r,\Sigma}$ (1.6) used only by name.
