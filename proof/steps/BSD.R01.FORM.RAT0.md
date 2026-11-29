# BSD.R01.FORM.RAT0 — Rationality of L(E,1)/Omega_E

Method: modular symbols and the Manin–Drinfeld (Hecke operator) argument, plus the Eichler–Shimura curve attached to the newform and Faltings' isogeny theorem for the comparison of periods.

## Statement

**Theorem.** Let $E/\mathbb{Q}$ be an elliptic curve of conductor $N$, let $\omega_E$ be the invariant differential $dx/(2y+a_1x+a_3)$ of a Weierstrass model of $E$ over $\mathbb{Q}$ (for the BSD formula: a global minimal model, so $\omega_E$ is a Néron differential), and let
$$\Omega_E=\int_{E(\mathbb{R})}|\omega_E| .$$
Then $L(E,1)/\Omega_E\in\mathbb{Q}$. Here $L(E,1)$ is the value at $s=1$ of the analytic continuation of $L(E,s)$, which exists by BSD.MOD.

The same holds with $\Omega_E$ replaced by the least positive real period of $\omega_E$, or by $\int_{E(\mathbb{R})^0}|\omega_E|$: Step 7 shows that the three numbers are positive integer multiples of one another. Changing the Weierstrass model over $\mathbb{Q}$ multiplies $\omega_E$ by some $\mu\in\mathbb{Q}^\times$ and so multiplies $\Omega_E$ by $|\mu|$, so the statement does not depend on the model.

## Conventions

$L(E,s)=\prod_{p\nmid N}(1-a_pp^{-s}+p^{1-2s})^{-1}\prod_{p\mid N}(1-a_pp^{-s})^{-1}=\sum_{n\ge1}a_n(E)n^{-s}$, with $a_p=p+1-\#\tilde E(\mathbb{F}_p)$ for $p\nmid N$ and $a_p\in\{0,\pm1\}$ for $p\mid N$. In particular every $a_n(E)$ is a rational integer.

For a cusp form $f$ and points $\alpha,\beta\in\mathfrak{H}\cup\mathbb{P}^1(\mathbb{Q})$ write $I(\alpha,\beta)=2\pi i\int_\alpha^\beta f(z)\,dz$. This is Cremona's pairing $\langle\{\alpha,\beta\},f\rangle$ [cremona1997, Sections 2.1 and 2.8]. Paths are chosen as in Step 3.

## Results used

* **(MOD)** BSD.MOD (PROVEN; source bcdt2001). There is a weight-2 newform $f=\sum a_n(f)q^n\in S_2(\Gamma_0(N))$, normalised by $a_1(f)=1$, with $L(E,s)=L(f,s)$.
* **(ES)** [cremona1997, Section 2.6, and Section 2.8, formula (2.8.4)]. Let $f$ be a newform in $S_2(\Gamma_0(N))$ with rational Fourier coefficients (a "rational newform"). Then $\Lambda_f=\{\langle\{\alpha,\gamma\alpha\},f\rangle:\gamma\in\Gamma_0(N)\}$ is a discrete rank-2 subgroup of $\mathbb{C}$. The curve $E_f=\mathbb{C}/\Lambda_f$ is an elliptic curve defined over $\mathbb{Q}$, of conductor $N$, with $L(E_f,s)=\sum a(n,f)n^{-s}$. Cremona attributes this to Shimura and to Swinnerton-Dyer–Birch, and attributes (2.8.4) to Carayol.
* **(RAT)** [cremona1997, Section 2.14]. The lattice invariants $c_4=12g_2(\Lambda_f)$ and $c_6=216g_3(\Lambda_f)$ of $\Lambda_f$ (formula (2.14.1)) are rational. They are even integers by Edixhoven's theorem [edixhoven1991], as quoted there, but only rationality is used here.
  * This is the rationality of the Manin constant. Agashe–Ribet–Stein [agasheribetstein2006, Section 2] give the equivalent statement for the optimal quotient $\phi:X_0(N)\to J_0(N)/I_fJ_0(N)$: $\phi^*\omega=c\cdot2\pi i f(z)\,dz$ with $c\in\mathbb{Q}^*$. They attribute the integrality $c\in\mathbb{Z}$ to Edixhoven in their Theorem 2.2.
* **(F)** Faltings' isogeny theorem [faltings1983], in the form used in [diamondshurman2005, Section 8.8, deduction of Theorem 8.8.4 from Theorem 8.8.3]: two elliptic curves over $\mathbb{Q}$ whose $L$-functions have the same Euler factors at all but finitely many primes are isogenous over $\mathbb{Q}$. Diamond–Shurman cite it as Corollary 5.2 in Chapter II of the English translation in Cornell–Silverman. Faltings' original paper was not read.
* **(W)** Weierstrass theory [silverman2009, Proposition VI.3.6 and Theorem VI.5.1].
  * Proposition VI.3.6: for a lattice $\Lambda\subset\mathbb{C}$, the curve $y^2=4x^3-g_2(\Lambda)x-g_3(\Lambda)$ is an elliptic curve, and $w\mapsto(\wp_\Lambda(w),\wp'_\Lambda(w))$, $0\mapsto O$, is a complex-analytic group isomorphism $\mathbb{C}/\Lambda\to E_\Lambda(\mathbb{C})$.
  * Theorem VI.5.1 (uniformisation): for all $A,B\in\mathbb{C}$ with $A^3-27B^2\ne0$ there is a lattice $\Lambda$ with $g_2(\Lambda)=A$ and $g_3(\Lambda)=B$.
  * These numbers were checked only through secondary sources that cite them. Both statements are classical.

The Manin–Drinfeld theorem [cremona1997, Theorem 2.1.3; manin1972; drinfeld1973] says that $\{\alpha,\beta\}\in H_1(X_0(N),\mathbb{Q})$ for all cusps $\alpha,\beta$. The proof below does not cite it. The only case needed is $\{0,\infty\}$, and Step 4 proves that case completely by the Hecke-operator argument that proves Manin–Drinfeld for $\Gamma_0(N)$ [cremona1997, Section 2.8, (2.8.8)–(2.8.9), and Remark in Section 2.9].

## Proof

**Step 1 (the newform has integer coefficients).** By (MOD), $L(E,s)=L(f,s)$. Both sides are Dirichlet series that converge absolutely for $\operatorname{Re}s>2$.

* For $E$: $1\le\#\tilde E(\mathbb{F}_p)\le 2p+1$, so $|a_p|\le p$ for $p\nmid N$.
* From the recurrence $a_{p^{r+1}}=a_pa_{p^r}-pa_{p^{r-1}}$, induction gives $|a_{p^r}|\le (r+1)p^r$. For $p\mid N$, $|a_{p^r}|\le1$.
* Hence $|a_n(E)|\le d(n)\,n$.

By uniqueness of the coefficients of an absolutely convergent Dirichlet series, $a_n(f)=a_n(E)\in\mathbb{Z}$ for all $n\ge1$. In particular $f$ is a rational newform in the sense of (ES), and $|a_n(f)|\le d(n)n$.

**Step 2 (Hecke relation at a good prime).** Fix a prime $p\nmid N$ and write $a_m=a_m(f)=a_m(E)$, with $a_{m/p}=0$ if $p\nmid m$. Claim: for all $m\ge1$,
$$a_{mp}+p\,a_{m/p}=a_p a_m. \tag{2.1}$$
The Euler product defining $L(E,s)$ gives $a_{m_1m_2}=a_{m_1}a_{m_2}$ for coprime $m_1,m_2$, and $a_{p^{r+1}}=a_pa_{p^r}-pa_{p^{r-1}}$ for $r\ge1$, with $a_{p^0}=1$. Write $m=p^rm'$ with $p\nmid m'$.

* If $r=0$: (2.1) reads $a_{m'p}=a_pa_{m'}$, which is multiplicativity.
* If $r\ge1$: $a_{mp}+pa_{m/p}=a_{m'}(a_{p^{r+1}}+pa_{p^{r-1}})=a_{m'}a_pa_{p^r}=a_pa_m$.

Put $g(z)=p\,f(pz)+\frac1p\sum_{j=0}^{p-1}f\!\left(\frac{z+j}{p}\right)$ for $z\in\mathfrak{H}$. With $q=e^{2\pi iz}$ and absolutely convergent series:

* $\sum_{j=0}^{p-1}f((z+j)/p)=\sum_n a_n e^{2\pi i nz/p}\sum_j e^{2\pi i nj/p}=p\sum_{m}a_{mp}q^m$;
* $pf(pz)=\sum_m p\,a_{m/p}q^m$.

So $g=\sum_m(a_{mp}+pa_{m/p})q^m=a_pf$ by (2.1).

**Step 3 (integrals between cusps).** Call a path *admissible* if it is piecewise $C^1$, lies in $\mathfrak{H}$ apart from its endpoints, and near each endpoint $\rho\in\mathbb{P}^1(\mathbb{Q})$ is of the form $t\mapsto\sigma(x_0+it)$, $t\ge t_0$, for some $\sigma\in SL_2(\mathbb{Z})$ with $\sigma(\infty)=\rho$. Every hyperbolic geodesic joining two cusps is admissible. Indeed, if $\sigma(\infty)=\rho$, then $\sigma^{-1}$ maps a geodesic ending at $\rho$ to a geodesic ending at $\infty$, which is a vertical half-line.

(a) *Convergence.* Let $\sigma=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in SL_2(\mathbb{Z})$. Then $f(\sigma w)\,d(\sigma w)=(cw+d)^{-2}f(\sigma w)\,dw=(f|\sigma)(w)\,dw$. Since $f$ is a cusp form, $(f|\sigma)(w)=\sum_{n\ge1}b_ne^{2\pi i nw/h}$ for some $h\ge1$. Hence $|(f|\sigma)(x+it)|\le Ce^{-2\pi t/h}$ for $t\ge t_0$, uniformly for $x$ in compact sets. So $\int f(z)\,dz$ converges absolutely along admissible paths. Moreover, $\sigma$-images of horizontal segments $[x_0,x_1]+iT$ contribute $O(e^{-2\pi T/h})\to0$.

(b) *Path independence and additivity.* $f(z)\,dz$ is holomorphic on the simply connected domain $\mathfrak{H}$. Take two admissible paths with the same endpoints. Truncate them near each cusp endpoint at height $T$ in the coordinate $\sigma^{-1}z$ and close up with the $\sigma$-images of horizontal segments. Cauchy's theorem and (a) give equal integrals as $T\to\infty$. So $I(\alpha,\beta)$ is well defined and $I(\alpha,\beta)+I(\beta,\delta)=I(\alpha,\delta)$.

(c) *Invariance.* For $\gamma=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\Gamma_0(N)$ we have $f(\gamma z)=(cz+d)^2f(z)$ and $d(\gamma z)=(cz+d)^{-2}dz$, so $f(\gamma z)\,d(\gamma z)=f(z)\,dz$. Also $\gamma$ maps admissible paths to admissible paths (replace $\sigma$ by $\gamma\sigma$). Hence $I(\gamma\alpha,\gamma\beta)=I(\alpha,\beta)$.

(d) *Periods.* For $\tau\in\mathfrak{H}$ and any $\alpha\in\mathfrak{H}\cup\mathbb{P}^1(\mathbb{Q})$, (b) and (c) give
$$I(\alpha,\gamma\alpha)=I(\alpha,\tau)+I(\tau,\gamma\tau)+I(\gamma\tau,\gamma\alpha)=I(\tau,\gamma\tau).$$
Further, $I(\tau,\gamma\delta\tau)=I(\tau,\gamma\tau)+I(\gamma\tau,\gamma\delta\tau)=I(\tau,\gamma\tau)+I(\tau,\delta\tau)$. So $\gamma\mapsto I(\tau,\gamma\tau)$ is a homomorphism $\Gamma_0(N)\to\mathbb{C}$, independent of $\tau$. Its image is the group $\Lambda_f$ of (ES), and $I(\alpha,\gamma\alpha)\in\Lambda_f$ for every cusp $\alpha$.

**Step 4 (closing the path; the Manin–Drinfeld argument for $\{0,\infty\}$).** Let $p\nmid N$ be prime and $n_p:=p+1-a_p=\#\tilde E(\mathbb{F}_p)\ge1$, since $\tilde E(\mathbb{F}_p)$ contains the origin. Claim:
$$n_p\,I(0,\infty)=\sum_{j=1}^{p-1}I(0,j/p)\in\Lambda_f. \tag{4.1}$$
Integrate $2\pi i\,g(z)\,dz$ along the imaginary axis from $0$ to $i\infty$; this is the geodesic $\{0,\infty\}$.

* The substitution $w=pz$ gives $2\pi i\int_0^{i\infty}p f(pz)\,dz=I(0,\infty)$.
* For $0\le j\le p-1$, the substitution $w=(z+j)/p$, $dz=p\,dw$, gives $2\pi i\int_0^{i\infty}\frac1p f(\frac{z+j}p)\,dz=I(j/p,\infty)$, taken along the vertical geodesic $\{j/p,\infty\}$.

All these integrals converge by Step 3(a). By Step 2 the integrals sum to $a_pI(0,\infty)$. By Step 3(b), $I(j/p,\infty)=I(j/p,0)+I(0,\infty)$. Hence
$$a_pI(0,\infty)=(1+p)I(0,\infty)+\sum_{j=1}^{p-1}I(j/p,0),$$
which is the equality in (4.1).

For $1\le j\le p-1$ we have $\gcd(p,jN)=1$, so there are integers $a_j,c_j$ with $a_jp-c_jjN=1$. Then $\gamma_j=\begin{pmatrix}a_j&j\\Nc_j&p\end{pmatrix}\in\Gamma_0(N)$ and $\gamma_j(0)=j/p$. By Step 3(d), $I(0,j/p)=I(0,\gamma_j0)\in\Lambda_f$. This is [cremona1997, (2.8.8)–(2.8.9)].

**Step 5 ($L(E,1)=-I(0,\infty)$, a real number).** For $\operatorname{Re}s>2$, termwise integration is justified by $\sum_n|a_n|(2\pi n)^{-\sigma}\Gamma(\sigma)<\infty$ (Step 1). It gives
$$(2\pi)^{-s}\Gamma(s)L(f,s)=\int_0^\infty f(iy)y^{s-1}\,dy.$$
By Step 3(a) applied at the cusps $\infty$ and $0$, $f(iy)$ decays exponentially as $y\to\infty$ and as $y\to0$. So the right side converges locally uniformly for all $s\in\mathbb{C}$ and defines an entire function. By uniqueness of analytic continuation, the continuation of $L(E,s)=L(f,s)$ satisfies $L(E,1)=2\pi\int_0^\infty f(iy)\,dy$. On the other hand, with $z=iy$, $I(0,\infty)=2\pi i\cdot i\int_0^\infty f(iy)\,dy=-L(E,1)$; this is [cremona1997, (2.8.7)]. Finally, $f(iy)=\sum a_ne^{-2\pi ny}$ is real because $a_n\in\mathbb{Z}$, so $L(E,1)\in\mathbb{R}$. With (4.1):
$$n_p\,L(E,1)\in\Lambda_f\cap\mathbb{R}. \tag{5.1}$$

**Step 6 (from $\Lambda_f$ to the periods of $\omega_E$).**

*The curve $W_f$.* By Step 1, (ES) and (RAT), $\Lambda_f$ is a lattice with $g_2(\Lambda_f),g_3(\Lambda_f)\in\mathbb{Q}$. Let $W_f:y^2=4x^3-g_2(\Lambda_f)x-g_3(\Lambda_f)$. This is an elliptic curve over $\mathbb{Q}$ by (W), and it is the model of $E_f$ used in (ES), (RAT). By (W), $\Phi_f:w\mapsto(\wp(w),\wp'(w))$ is an analytic group isomorphism $\mathbb{C}/\Lambda_f\to W_f(\mathbb{C})$, and $\Phi_f^*(dx/y)=\wp'(w)\,dw/\wp'(w)=dw$. A closed loop in $W_f(\mathbb{C})$ lifts to a path from $w_0$ to $w_0+\lambda$ with $\lambda\in\Lambda_f$, and every $\lambda$ arises. So the period group $\{\int_\gamma dx/y:\gamma\in H_1(W_f(\mathbb{C}),\mathbb{Z})\}$ equals $\Lambda_f$.

*The period lattice of $E$.* Write $y'=2y+a_1x+a_3$ and $x'=x+b_2/12$. The Weierstrass equation of $E$ becomes $y'^2=4x'^3-\frac{c_4}{12}x'-\frac{c_6}{216}$, and $\omega_E=dx'/y'$; the polynomial identity was checked symbolically. By (W), Theorem VI.5.1, there is a lattice $\Lambda_E$ with $g_2(\Lambda_E)=c_4/12$ and $g_3(\Lambda_E)=c_6/216$. As above, there is an analytic group isomorphism $\Phi_E:\mathbb{C}/\Lambda_E\to E(\mathbb{C})$ with $\Phi_E^*\omega_E=dw$, and the period group of $\omega_E$ is $\Lambda_E$.

*Isogeny.* By (ES), $a_p(W_f)=a(p,f)$ for all $p$, and $W_f$ has good reduction at every $p\nmid N$. By Step 1, $a(p,f)=a_p(E)$. So the Euler factors $(1-a_pp^{-s}+p^{1-2s})^{-1}$ of $L(W_f,s)$ and $L(E,s)$ agree for all $p\nmid N$. By (F) there is an isogeny $\psi:W_f\to E$ defined over $\mathbb{Q}$.

*The rational constant $u$.* Since $\psi$ is defined over $\mathbb{Q}$, $\psi^*\omega_E$ is a rational differential on $W_f$ with coefficients in $\mathbb{Q}$, so $\psi^*\omega_E=h\cdot dx/y$ with $h\in\mathbb{Q}(W_f)$. Over $\mathbb{C}$, $\psi^*\omega_E$ is holomorphic and the holomorphic differentials on the genus-1 curve $W_f$ form the line $\mathbb{C}\,dx/y$. So $h$ is a constant $u\in\mathbb{C}$. Write $h=A(x)+B(x)y$ with $A,B\in\mathbb{Q}(x)$; $h=u$ forces $B=0$ and $A=u$, so $u\in\mathbb{Q}$. Also $u\ne0$: at a point where the nonconstant holomorphic map $\psi$ is unramified, $\psi$ is a local biholomorphism and $\omega_E$ does not vanish, so $\psi^*\omega_E\ne0$.

*Comparison.* For a loop $\gamma$ in $W_f(\mathbb{C})$, $\int_{\psi\circ\gamma}\omega_E=\int_\gamma\psi^*\omega_E=u\int_\gamma dx/y$. Hence $u\Lambda_f\subset\Lambda_E$. Since $u\in\mathbb{Q}^\times$ is real, (5.1) gives
$$u\,n_p\,L(E,1)\in\Lambda_E\cap\mathbb{R}. \tag{6.1}$$

**Step 7 (the real period).**

*Structure of $\Lambda_E\cap\mathbb{R}$.* Since $\Lambda_E$ is discrete, $\Lambda_E\cap\mathbb{R}$ is a discrete subgroup of $\mathbb{R}$, hence equal to $\mathbb{Z}x_0$ for some $x_0\ge0$.

*$E(\mathbb{R})$ and its identity component.* Complex conjugation $c$ acts on $E(\mathbb{C})$ by conjugating coordinates. It is a continuous group automorphism, because the group law is given by rational functions over $\mathbb{Q}$. So $E(\mathbb{R})=E(\mathbb{C})^c$ is a compact subgroup. It is a smooth real 1-manifold, by the implicit function theorem applied to the nonsingular real Weierstrass equation, and hence a compact 1-dimensional Lie group. Its identity component $E(\mathbb{R})^0$ is a compact connected 1-dimensional Lie group, so there is a Lie group isomorphism $\theta:\mathbb{R}/\mathbb{Z}\to E(\mathbb{R})^0$. The index $k=[E(\mathbb{R}):E(\mathbb{R})^0]$ is finite, since $E(\mathbb{R})^0$ is open in the compact group $E(\mathbb{R})$.

*$\omega_E$ is real on $E(\mathbb{R})$.* Since the $a_i$ are real, $c^*\omega_E=\overline{\omega_E}$. For a tangent vector $v$ to $E(\mathbb{R})$ we have $dc(v)=v$, so $\omega_E(v)=(c^*\omega_E)(v)=\overline{\omega_E(v)}$. Thus $\omega_E$ restricts to a real 1-form on $E(\mathbb{R})$.

*The constant $\kappa$.* Under $\Phi_E$, $\omega_E$ is $dw$, which is invariant under all translations. So $\theta^*\omega_E$ is a translation-invariant real 1-form on $\mathbb{R}/\mathbb{Z}$, i.e. $\theta^*\omega_E=\kappa\,dt$ with $\kappa\in\mathbb{R}$. Then $\kappa\ne0$, because $\omega_E$ is nowhere zero and $\theta$ is an immersion. Moreover $\kappa=\int_\theta\omega_E\in\Lambda_E$, because $\theta$ is a loop in $E(\mathbb{C})$. Hence $\int_{E(\mathbb{R})^0}|\omega_E|=|\kappa|\in(\Lambda_E\cap\mathbb{R})\setminus\{0\}$. In particular $x_0>0$ and $|\kappa|=m'x_0$ with $m'\in\mathbb{Z}_{\ge1}$.

*$\Omega_E$.* Translation by $P\in E(\mathbb{R})$ preserves $\omega_E$ and maps $E(\mathbb{R})^0$ onto the coset $P+E(\mathbb{R})^0$. So $\Omega_E=\int_{E(\mathbb{R})}|\omega_E|=k|\kappa|=km'x_0$.

**Conclusion.** By (6.1), $u\,n_p\,L(E,1)=mx_0$ for some $m\in\mathbb{Z}$. Therefore
$$\frac{L(E,1)}{\Omega_E}=\frac{m}{u\,n_p\,k\,m'}\in\mathbb{Q},$$
where $u\in\mathbb{Q}^\times$, $n_p,k,m'\in\mathbb{Z}_{\ge1}$, and $m\in\mathbb{Z}$. The same computation shows that $L(E,1)$ divided by $x_0$ (the least positive real period) or by $|\kappa|$ is rational. $\blacksquare$

## Remarks on what is cited and what is proved

* Proved here in full: Steps 1–5 and 7. These use only the definition of $L(E,s)$, (MOD), the definition of a weight-2 cusp form on $\Gamma_0(N)$, and Cauchy's theorem. Step 6 is proved here from (ES), (RAT), (F) and (W).
* Cited without proof:
  * (ES): lattice property of $\Lambda_f$, $E_f$ defined over $\mathbb{Q}$, $L(E_f,s)=L(f,s)$;
  * (RAT): rationality of $g_2(\Lambda_f),g_3(\Lambda_f)$, i.e. rationality of the Manin constant;
  * (F): Faltings' isogeny theorem;
  * (W): Weierstrass uniformisation.
* Verification status of the locators:
  * The locators of (ES), (RAT) and the Manin–Drinfeld statement were checked in the text of [cremona1997, Chapter II].
  * Those of [agasheribetstein2006, Section 2, Theorem 2.2] were checked in the authors' online version.
  * The form of (F) was checked in [diamondshurman2005, Section 8.8]. The paper [faltings1983] itself was not read.
  * The numbers Proposition VI.3.6 and Theorem VI.5.1 of [silverman2009] were taken from secondary citations.
* No computation is used. The symbolic check of the change of variables in Step 6 is an identity in $\mathbb{Z}[a_1,\dots,a_6]$, with $c_4=b_2^2-24b_4$ and $c_6=-b_2^3+36b_2b_4-216b_6$.
