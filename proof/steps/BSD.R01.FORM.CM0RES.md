# BSD.R01.FORM.CM0RES — CM, rank zero, odd good p dividing w_K

Method: direct check of the reduction type at 3 of curves with CM by orders of Q(sqrt -3).

## Statement

**Leaf statement (as recorded).** For every elliptic curve $E/\mathbb{Q}$ with CM by an order of $K$, $L(E,1)\neq0$, and every odd prime $p$ of good reduction dividing $w_K=\#\mathcal{O}_K^\times$ (so $p=3$ and $K=\mathbb{Q}(\sqrt{-3})$): the $p$-part of the BSD formula holds for $E$.

**Theorem (proved below).** Let $E/\mathbb{Q}$ be an elliptic curve whose geometric endomorphism ring $\operatorname{End}(E):=\operatorname{End}_{\overline{\mathbb{Q}}}(E)$ is an order $\mathcal{O}$ in an imaginary quadratic field $K$. Then $E$ has bad reduction at every prime that ramifies in $K$. In particular, if $K=\mathbb{Q}(\sqrt{-3})$, then $E$ has bad reduction at $3$, whatever the order $\mathcal{O}\subseteq\mathcal{O}_K$.

**Corollary (the leaf).** There is no pair $(E,p)$ satisfying the hypotheses of the leaf statement. Hence the leaf statement holds vacuously.

*Proof of the corollary from the theorem.* Let $(E,p)$ satisfy the hypotheses. Write $K=\mathbb{Q}(\sqrt D)$ with $D$ the discriminant of $\mathcal{O}_K$. A unit of $\mathcal{O}_K$ has the form $u=(a+b\sqrt D)/2$ with $a,b\in\mathbb{Z}$ and norm $(a^2-Db^2)/4=1$. If $|D|>4$, this forces $b=0$ and $u=\pm1$, so $w_K=2$. For $D=-4$, $w_K=4$; for $D=-3$, $w_K=6$. So an odd prime $p$ divides $w_K$ only if $p=3$ and $K=\mathbb{Q}(\sqrt{-3})$. The theorem then says that $E$ has bad reduction at $3=p$, contradicting the hypothesis that $p$ is a prime of good reduction. No hypothesis on $L(E,1)$ is used. $\square$

*Reading of "CM by an order of K".* The theorem uses the geometric reading ($\operatorname{End}_{\overline{\mathbb{Q}}}(E)\cong\mathcal{O}$). The reading $\operatorname{End}_{\mathbb{Q}}(E)\cong\mathcal{O}$ gives an empty class directly: Step 2 below shows $\theta(\operatorname{End}_{\mathbb{Q}}(E))\subseteq\overline{\mathbb{Q}}^{G_{\mathbb{Q}}}=\mathbb{Q}$, and $\theta$ is injective (Step 1), so $\operatorname{End}_{\mathbb{Q}}(E)$ is a subring of $\mathbb{Q}$ that is finitely generated as a group, i.e. $\mathbb{Z}$. Under both readings the class of pairs is empty.

## Results used

All from [silverman2009]. The locators follow the standard numbering of the second edition. As recorded in the bibliography note, the book was not re-read for this ledger, so the locators should be checked by the reviewer. Every statement used is classical.

* **(S1)** [silverman2009, Proposition II.4.2(a),(c)]. For a nonconstant morphism $\phi:C_1\to C_2$ of smooth curves: $\Omega_{C}$ is a one-dimensional vector space over the function field $\overline{k}(C)$, and $\phi$ is separable if and only if $\phi^*:\Omega_{C_2}\to\Omega_{C_1}$ is injective (equivalently nonzero).
* **(S2)** [silverman2009, Proposition III.5.1]. For a Weierstrass equation, $\omega=dx/(2y+a_1x+a_3)$ is holomorphic and nonvanishing, i.e. $\operatorname{div}(\omega)=0$.
* **(S3)** [silverman2009, Theorem III.5.2]. For isogenies $\phi,\psi:E'\to E$ and an invariant differential $\omega$ on $E$, $(\phi+\psi)^*\omega=\phi^*\omega+\psi^*\omega$.
* **(S4)** [silverman2009, Corollary III.6.4(b)]. In characteristic $0$, $E[m]\cong(\mathbb{Z}/m\mathbb{Z})^2$ for every $m\ge1$.
* **(S5)** [silverman2009, Theorem III.4.10(a)]. A nonzero isogeny $\phi$ has finite kernel, of order $\deg_s\phi$.
* **(S6)** [silverman2009, Theorem VII.7.1] (criterion of Néron–Ogg–Shafarevich). Let $E$ be an elliptic curve over a local field $F$ with residue characteristic $q$, and let $\ell\ne q$ be a prime. If $E$ has good reduction over $F$, then the inertia group $I_F\subseteq\operatorname{Gal}(\overline F/F)$ acts trivially on $E[m]$ for every $m$ prime to $q$, in particular on $E[\ell^n]$ for all $n\ge1$.

Also used: a regular function on a smooth projective curve is constant [silverman2009, Proposition II.1.2]; a nonconstant morphism of smooth curves over a field of characteristic $0$ is separable (every finite extension of fields of characteristic $0$ is separable).

## Proof of the theorem

Notation. Fix a Weierstrass model of $E$ over $\mathbb{Q}$ and put $\omega=dx/(2y+a_1x+a_3)$. $\omega$ is defined over $\mathbb{Q}$. Write $G_{\mathbb{Q}}=\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$. Every endomorphism is an isogeny $E\to E$ defined over $\overline{\mathbb{Q}}$.

**Step 1 (the normalised embedding $\theta$).** Let $\phi\in\operatorname{End}(E)$.

* If $\phi=0$, set $\theta(\phi)=0$.
* If $\phi\ne0$, then $\phi^*\omega\in\Omega_E$, so $\phi^*\omega=h\,\omega$ for some $h\in\overline{\mathbb{Q}}(E)$ by (S1)(a). Pullback of a holomorphic differential under a morphism is holomorphic, and $\operatorname{div}(\omega)=0$ by (S2). Hence $\operatorname{div}(h)=\operatorname{div}(\phi^*\omega)\ge0$, and $h$ is a constant by [silverman2009, Proposition II.1.2]. Set $\theta(\phi)=h\in\overline{\mathbb{Q}}$.

So $\phi^*\omega=\theta(\phi)\,\omega$ for all $\phi$. The map $\theta:\operatorname{End}(E)\to\overline{\mathbb{Q}}$ is a ring homomorphism:

* it is additive by (S3);
* $(\phi\circ\psi)^*=\psi^*\circ\phi^*$ gives $\theta(\phi\psi)=\theta(\phi)\theta(\psi)$;
* $\theta(1)=1$.

It is injective: if $\phi\ne0$, then $\phi$ is nonconstant, hence separable (characteristic $0$), hence $\phi^*\omega\ne0$ by (S1)(c), i.e. $\theta(\phi)\ne0$.

Consequently $\theta(\operatorname{End}(E))\cong\mathcal{O}$ is a subring of $\overline{\mathbb{Q}}$ that is free of rank $2$ over $\mathbb{Z}$. Its $\mathbb{Q}$-span $L\subseteq\overline{\mathbb{Q}}$ is a field isomorphic to $\mathcal{O}\otimes\mathbb{Q}=K$. A quadratic subfield of $\overline{\mathbb{Q}}$ is determined by its discriminant, so we may and do identify $K$ with $L$. Then $\theta(\operatorname{End}(E))$ generates $K$ as a field over $\mathbb{Q}$.

**Step 2 (Galois compatibility).** For $\sigma\in G_{\mathbb{Q}}$ and $\phi\in\operatorname{End}(E)$, let $\phi^\sigma$ be the morphism obtained by applying $\sigma$ to the coefficients of the rational functions that define $\phi$. Since $E$ is defined over $\mathbb{Q}$, $\phi^\sigma\in\operatorname{End}(E)$, and
$$\phi^\sigma(P)=\sigma\big(\phi(\sigma^{-1}P)\big)\qquad(P\in E(\overline{\mathbb{Q}})). \tag{2.1}$$
Claim: $\theta(\phi^\sigma)=\sigma(\theta(\phi))$.

Write $\phi=(f,g)$ with $f,g\in\overline{\mathbb{Q}}(E)=\overline{\mathbb{Q}}(x,y)$. The identity $\phi^*\omega=\theta(\phi)\omega$ reads
$$\frac{df}{2g+a_1f+a_3}=\theta(\phi)\,\frac{dx}{2y+a_1x+a_3}$$
in $\Omega_E$. Let $\sigma$ act on $\overline{\mathbb{Q}}(E)$ and on $\Omega_E$ through the coefficients, fixing $x$, $y$ and $dx$. This action commutes with $d$, because $d$ is defined over $\mathbb{Q}$. The $a_i$ are rational, so applying $\sigma$ gives
$$\frac{df^\sigma}{2g^\sigma+a_1f^\sigma+a_3}=\sigma(\theta(\phi))\,\frac{dx}{2y+a_1x+a_3},$$
i.e. $(\phi^\sigma)^*\omega=\sigma(\theta(\phi))\,\omega$. This proves the claim.

**Step 3 (good reduction makes inertia act trivially on $\operatorname{End}(E)$).** Let $q$ be a prime that ramifies in $K$, and suppose that $E$ has good reduction at $q$. Fix a place $v$ of $\overline{\mathbb{Q}}$ above $q$. Let $D_v\subseteq G_{\mathbb{Q}}$ be its decomposition group, identified with $\operatorname{Gal}(\overline{\mathbb{Q}}_q/\mathbb{Q}_q)$, and let $I_v\subseteq D_v$ be the inertia subgroup. Fix a prime $\ell\ne q$.

* $E/\mathbb{Q}_q$ has good reduction, so by (S6) every $\sigma\in I_v$ fixes $E[\ell^n]$ pointwise for all $n$.
* Let $\sigma\in I_v$, $\phi\in\operatorname{End}(E)$ and $P\in E[\ell^\infty]=\bigcup_nE[\ell^n]$. Then $\sigma^{-1}P=P$, and $\phi(P)\in E[\ell^\infty]$, so $\sigma(\phi(P))=\phi(P)$. By (2.1), $\phi^\sigma(P)=\phi(P)$.
* So the isogeny $\phi^\sigma-\phi$ vanishes on $E[\ell^\infty]$, which is infinite by (S4). By (S5), $\phi^\sigma=\phi$.

By Step 2, $\sigma(\theta(\phi))=\theta(\phi)$ for every $\phi\in\operatorname{End}(E)$ and every $\sigma\in I_v$. By Step 1 these values generate $K$, so every $\sigma\in I_v$ fixes $K$ pointwise.

**Step 4 (contradiction with ramification).** Let $M\subseteq\overline{\mathbb{Q}}$ be the fixed field of $I_v$. Step 3 gives $K\subseteq M$.

Let $w$ be the restriction of $v$ to $M$. The decomposition group of $v$ over $M$ is $D_v\cap G_M$, and its inertia group is $I_v\cap G_M=I_v$, because $I_v\subseteq G_M$. So the compositum $M\mathbb{Q}_q$ inside $\overline{\mathbb{Q}}_q$ satisfies $\operatorname{Gal}(\overline{\mathbb{Q}}_q/M\mathbb{Q}_q)\supseteq I_v$. Hence $M\mathbb{Q}_q$ lies in the fixed field of $I_v$ in $\overline{\mathbb{Q}}_q$, which is the maximal unramified extension $\mathbb{Q}_q^{\mathrm{ur}}$. Therefore the completion $K_{w'}$ of $K$ at the place $w'=v|_K$ satisfies $K_{w'}\subseteq\mathbb{Q}_q^{\mathrm{ur}}$, i.e. $K_{w'}/\mathbb{Q}_q$ is unramified.

But $q$ ramifies in $K$, so the unique place of $K$ above $q$ has ramification index $2$, and $K_{w'}/\mathbb{Q}_q$ is ramified. This is a contradiction. Hence $E$ has bad reduction at $q$.

For $K=\mathbb{Q}(\sqrt{-3})$, take $q=3$. The discriminant of $\mathcal{O}_K=\mathbb{Z}[(1+\sqrt{-3})/2]$ is $-3$, so $3$ ramifies. Explicitly, $3=-(\sqrt{-3})^2$, and in $K_{w'}=\mathbb{Q}_3(\sqrt{-3})$ the element $\sqrt{-3}$ has normalised $3$-adic valuation $1/2$, which is impossible in an unramified extension of $\mathbb{Q}_3$. This proves the theorem. $\square$

The argument uses neither the conductor of the order $\mathcal{O}$ nor the list of possible $j$-invariants. It covers $\mathcal{O}=\mathcal{O}_K$, $\mathbb{Z}[\sqrt{-3}]$ and $\mathbb{Z}[3\cdot\frac{1+\sqrt{-3}}{2}]$, and every twist over $\mathbb{Q}$.

## Second, elementary proof for the three rational CM $j$-invariants of $\mathbb{Q}(\sqrt{-3})$

This is an independent check of the case needed. It is not needed for the corollary above.

**Proposition.** Let $E/\mathbb{Q}_3$ be an elliptic curve with $j(E)\in\{0,\ 54000,\ -12288000\}$. Then every Weierstrass model of $E$ over $\mathbb{Q}_3$ has $v_3(\Delta)$ odd. In particular $v_3(\Delta)\ne0$ for a minimal model, so $E$ has bad reduction at $3$.

These three values are the rational $j$-invariants of elliptic curves with CM by the orders of discriminant $-3,-12,-27$ of $\mathbb{Q}(\sqrt{-3})$. This classical list is not used in the proof of the theorem above; it is only what makes the proposition relevant.

*Proof.* For any Weierstrass model, the standard quantities $c_4,c_6,\Delta$ satisfy the formal identities $1728\Delta=c_4^3-c_6^2$ and $j=c_4^3/\Delta$ [silverman2009, Section III.1]. Hence
$$j-1728=\frac{c_4^3-1728\Delta}{\Delta}=\frac{c_6^2}{\Delta}.$$
In each of the three cases $j\ne1728$, so $c_6\ne0$, and
$$v_3(\Delta)=2\,v_3(c_6)-v_3(j-1728).$$
Now:

* $0-1728=-2^6\cdot3^3$, so $v_3=3$;
* $54000-1728=52272=2^4\cdot3^3\cdot11^2$, so $v_3=3$;
* $-12288000-1728=-12289728=-2^6\cdot3\cdot11^2\cdot23^2$, so $v_3=1$.

All three valuations are odd, so $v_3(\Delta)$ is odd for every model over $\mathbb{Q}_3$. Good reduction at $3$ means that some model over $\mathbb{Z}_3$ has $v_3(\Delta)=0$ [silverman2009, Section VII.5]. This is impossible. $\square$

(Arithmetic check: $52272/27=1936=44^2$; $12289728=64\cdot192027$, $192027=3\cdot64009$, $64009=253^2=(11\cdot23)^2$.)

## Computation (sanity check only, not part of the proof)

Script `bsd-research-ops/ledger/aux/BSD.R01.FORM.CM0RES/sanity.gp`, output `bsd-research-ops/ledger/aux/BSD.R01.FORM.CM0RES/sanity.out` (PARI/GP, run directly, under one second; no request id). The script checked 13296 curves:

* $y^2=x^3+k$ for $0<|k|\le3000$;
* the quadratic twists $y^2=x^3-27c_4d^2x-54c_6d^3$, for squarefree $0<|d|\le3000$, of the curves given by `ellfromj(54000)` and `ellfromj(-12288000)`.

For every curve, the conductor is divisible by $3$ and $v_3(\Delta_{\min})$ is odd. There were no exceptions.

## Gaps

None in the mathematics. The Silverman locators were not re-read (see "Results used"). The statements cited are classical and standard.
