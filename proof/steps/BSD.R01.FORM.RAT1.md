# BSD.R01.FORM.RAT1 — Rationality of the BSD quotient in analytic rank one

Method: Gross–Zagier formula combined with Manin's rationality argument (modular symbols) for the quadratic twist.

## Statement

For every elliptic curve $E/\mathbb{Q}$ with $r_{\mathrm{an}}(E)=1$:
$$\frac{L'(E,1)}{\Omega_E\,\mathrm{Reg}(E/\mathbb{Q})}\in\mathbb{Q}^\times .$$
Here $\Omega_E=\int_{E(\mathbb{R})}|\omega|$ for a Néron differential $\omega$ (differential of a global minimal Weierstrass model; unique up to sign), and $\mathrm{Reg}(E/\mathbb{Q})$ is the regulator of the Néron–Tate height pairing on $E(\mathbb{Q})/E(\mathbb{Q})_{\rm tors}$; in rank one, $\mathrm{Reg}=\hat h_{\mathbb{Q}}(P_0)$ for a generator $P_0$ modulo torsion. (Part of the conclusion is that $\operatorname{rank}E(\mathbb{Q})=1$, so this makes sense.)

Normalisations. $\hat h_{\mathbb{Q}}$ is the canonical height on $E$ over $\mathbb{Q}$ attached to the divisor class $2(O)$, defined with the absolute values of grosszagier1986, Ch. I, (4.1)–(4.3) (p. 228). Any other normalisation of the height or of $\Omega_E$ in use differs from these by a positive rational factor (a power of 2, or the number $[E(\mathbb{R}):E(\mathbb{R})^0]\in\{1,2\}$ of real components). So the statement does not depend on these choices.

## Dependencies (used as hypotheses)

- **BSD.MOD** (PROVEN, bcdt2001). There is a weight-2 newform $f=\sum a_nq^n$ on $\Gamma_0(N)$, $N$ the conductor, with $L(E,s)=L(f,s)$. The functional equation has sign $w(E)=\pm1$ and $(-1)^{r_{\mathrm{an}}}=w(E)$.
- **BSD.R01.GZ** (Gross–Zagier), in the form grosszagier1986, Ch. V, Theorem (2.1), p. 311. This theorem is deduced on pp. 310–311 of the source from Ch. I, Theorem (6.3) (the form recorded in the ledger statement of BSD.R01.GZ). Its setting (p. 310) is as follows.
  - $E/\mathbb{Q}$ with $L(E,s)=L(f,s)$.
  - A covering $\pi:X_0(N)\to E$ defined over $\mathbb{Q}$ with $\pi(\infty)=0$. The source says this exists by Shimura's construction of the strong Weil curve and Faltings' isogeny theorem.
  - $\omega$ a Néron differential, and $\pi^*\omega=c\,\omega_f$ with $\omega_f=2\pi i f(z)\,dz$ and $c$ a non-zero integer.
  - $K=\mathbb{Q}(\sqrt D)$ with $D<0$ odd (hence square-free and $\equiv1\bmod4$; p. 227), $(D,N)=1$ and $D$ a square mod $4N$.
  - $u=u_K=\#(\mathcal{O}_K^\times/\{\pm1\})$.
  - $y_K=P_K=\sum_{\sigma\in\mathrm{Gal}(H/K)}\pi(x^\sigma)\in E(K)$ for a Heegner point $x$ of discriminant $D$.

  Then
  $$L'(E/K,1)=\frac{\|\omega\|^2\,\hat h_K(y_K)}{c^2u^2|D|^{1/2}},\qquad \|\omega\|^2=\iint_{E(\mathbb{C})}|\omega\wedge\bar\omega|,$$
  where $\hat h_K$ is the canonical height over $K$ (p. 310). In the source, $L(E/K,s)=L(f,\mathbf 1,s)=L(f,s)L_\varepsilon(f,s)$ with $L_\varepsilon(f,s)=\sum\varepsilon(n)a_nn^{-s}$ and $\varepsilon(n)=(D/n)$ (pp. 309–310).
  - Explicit input: the existence of $\pi$ is part of the setting of BSD.R01.GZ. It is taken from the source (p. 310) exactly as BSD.R01.GZ takes it. It is not a literal consequence of the ledger statement of BSD.MOD.
- **BSD.R01.NV1** (OPEN). Gives $K$ as above with $L(E^D,1)\neq0$.
- **BSD.R01.KOL** (PROVEN, kolyvagin1990). If $y_K$ has infinite order, then $\operatorname{rank}E(K)=1$.
- **BSD.R01.CONJ** (CLAIMED). Complex conjugation acts on the image of $y_K$ in $E(K)\otimes\mathbb{Q}$ by $-w(E)$.

BSD.R01.FORM.RAT0 is **not** used. The rationality needed for the twist is proved directly in Lemma 3 below. So the declared ledger dependency on RAT0 is unnecessary for this proof. BSD.R01.KOL is used and is not in the declared list.

## Proof

Fix $E$ with $r_{\mathrm{an}}(E)=1$. By BSD.MOD, $w(E)=-1$, $L(E,1)=0$ and $L'(E,1)\ne0$. Choose $K=\mathbb{Q}(\sqrt D)$ by BSD.R01.NV1. Put $m=|D|$ and $\varepsilon(n)=(D/n)$. This is the primitive quadratic Dirichlet character of conductor $m$, with $\varepsilon(-1)=-1$ since $D<0$. Fix $\pi,\omega,c,u,y_K$ as in the setting of BSD.R01.GZ.

### Lemma 1 (the twisted $L$-value)
$L_\varepsilon(f,s)=L(E^D,s)$. Hence $L_\varepsilon(f,1)\ne0$ by BSD.R01.NV1, and
$$L'(E/K,1)=L'(E,1)\,L_\varepsilon(f,1).$$

*Proof.*
- The quadratic twist $E^D$ becomes isomorphic to $E$ over $\mathbb{Q}(\sqrt D)$ via an isomorphism $\psi$ with $\psi^\sigma=[\varepsilon(\sigma)]\circ\psi$, where $\varepsilon$ is viewed as a Galois character. So $V_\ell(E^D)\cong V_\ell(E)\otimes\varepsilon$ as $\mathrm{Gal}(\bar{\mathbb{Q}}/\mathbb{Q})$-modules.
- For $p\nmid D$, $\varepsilon$ is unramified at $p$. The inertia invariants are unchanged and Frobenius is multiplied by $\varepsilon(p)$. So the Euler factor at $p$ of $L(E^D,s)$ is $1-\varepsilon(p)a_pp^{-s}+\varepsilon(p)^2\mathbf 1_{p\nmid N}p^{1-2s}$. This is the Euler factor of $L_\varepsilon(f,s)$, because $L(f,s)=L(E,s)$ has these factors with $\varepsilon\equiv1$.
- For $p\mid D$ ($p$ odd and $p\nmid N$), $V_\ell(E)$ is unramified at $p$ and $\varepsilon|_{I_p}\ne1$. So $(V_\ell(E)\otimes\varepsilon)^{I_p}=0$ and the factor is $1=$ the factor of $L_\varepsilon(f,s)$ (since $\varepsilon(p)=0$).
- So $L(E^D,s)=L_\varepsilon(f,s)$. The source states the same identification on p. 312.
- By the source (pp. 309–310), $L(E/K,s)=L(f,s)L_\varepsilon(f,s)$. Both factors are holomorphic at $s=1$ (Lemma 2(c) below for $L_\varepsilon$). With $L(f,1)=L(E,1)=0$:
  $$L'(E/K,1)=L'(E,1)L_\varepsilon(f,1)+L(E,1)L_\varepsilon'(f,1)=L'(E,1)L_\varepsilon(f,1).$$
- Remark: this agrees with a direct check of Euler factors under the Heegner hypothesis. Every $p\mid N$ splits in $K$. For odd $p\mid N$: $D\equiv b^2\pmod p$ and $p\nmid D$. For $p=2\mid N$: $D\equiv b^2\pmod 8$ with $D$ odd, so $D\equiv1\pmod8$. Inert primes are therefore primes of good reduction, where $(1-\alpha^2p^{-2s})(1-\beta^2p^{-2s})=\prod(1\mp\alpha p^{-s})(1\mp\beta p^{-s})$. Ramified primes divide $D$, are good, and have $\varepsilon(p)=0$. $\square$

### Lemma 2 (modular symbols at cusps)

Put $G(z)=2\pi i\int_z^{i\infty}f(w)\,dw$ for $z\in\mathfrak H$, a holomorphic function with $G'=-2\pi i f$.

**(a) Values at cusps.** For each $r\in\mathbb{Q}\cup\{\infty\}$, the limit $I(r)=\lim G(z)$ exists as $z\to r$ with $\operatorname{Im}(\delta_r^{-1}z)\to\infty$. Here $\delta_r\in SL_2(\mathbb{Z})$ is any matrix with $\delta_r\infty=r$; set $I(\infty)=0$.
- Write $r=a/c$ in lowest terms with $c\ge1$, and $\delta=\delta_r=\begin{pmatrix}a&b\\c&d\end{pmatrix}$.
- The function $(f|\delta)(w)=(cw+d)^{-2}f(\delta w)$ is invariant under $\Gamma(N)\subset\delta^{-1}\Gamma_0(N)\delta$. Since $f$ is a cusp form, $(f|\delta)(w)=\sum_{n\ge1}b_ne^{2\pi i nw/N}$.
- Since $\frac{d}{dw}G(\delta w)=-2\pi i(f|\delta)(w)$, we get $G(\delta w)=I(r)-N\sum_{n\ge1}\frac{b_n}{n}e^{2\pi inw/N}$ for a constant $I(r)$. The sum tends to $0$ uniformly as $\operatorname{Im}w\to\infty$.
- Vertical approach: for $z=r+iy$ we have $\operatorname{Im}\delta^{-1}z=1/(c^2y)\to\infty$, so $I(r)=\lim_{y\to0^+}G(r+iy)$.
- Integrability: $|cw+d|^2=\operatorname{Im}w/\operatorname{Im}z=1/(c^2y^2)$, so $|f(r+iy)|\le C\,c^{-2}y^{-2}e^{-2\pi/(Nc^2y)}$ for small $y$. Hence $I(r)=2\pi i\int_r^{i\infty}f(w)\,dw$ along the vertical ray, and the integral converges absolutely.

**(b) Periods.** For $\gamma\in\Gamma_0(N)$ put $\Pi(\gamma)=G(z)-G(\gamma z)=2\pi i\int_z^{\gamma z}f(w)\,dw$.
- This is independent of $z$: $\frac{d}{dz}G(\gamma z)=-2\pi i f(\gamma z)\gamma'(z)=-2\pi i f(z)$ by weight-2 invariance.
- $I(\gamma r)=I(r)-\Pi(\gamma)$ for every cusp $r$. Indeed, $\delta_{\gamma r}^{-1}\gamma\delta_r\in SL_2(\mathbb{Z})$ fixes $\infty$, so it is $\pm\begin{pmatrix}1&k\\0&1\end{pmatrix}$ and preserves imaginary parts. Hence $G(\gamma(r+iy))\to I(\gamma r)$ as $y\to0^+$, while $G(\gamma(r+iy))=G(r+iy)-\Pi(\gamma)\to I(r)-\Pi(\gamma)$.
- $\Pi(\gamma)\in c^{-1}\Lambda$, where $\Lambda=\{\int_\sigma\omega:\sigma\in H_1(E(\mathbb{C}),\mathbb{Z})\}$ is the period lattice of $\omega$. The pull-back of $\pi^*\omega$ to $\mathfrak H$ is $c\cdot2\pi i f(z)\,dz$. A path from $z$ to $\gamma z$ in $\mathfrak H$ maps to a closed loop $\ell$ in $Y_0(N)(\mathbb{C})$, so $c\,\Pi(\gamma)=\int_\ell\pi^*\omega=\int_{\pi\circ\ell}\omega\in\Lambda$.

**(c) The twisted value.** $L_\varepsilon(f,1)=-g^{-1}\sum_{a\bmod m}\varepsilon(a)\,I(a/m)$, where $g=\sum_{a\bmod m}\varepsilon(a)e^{2\pi i a/m}$, and $L_\varepsilon(f,s)$ is entire.
- Gauss sum facts for the primitive real character $\varepsilon$:
  - For every $n$: $\sum_a\varepsilon(a)e^{2\pi i an/m}=\varepsilon(n)g$. If $(n,m)=1$, substitute $a\mapsto an^{-1}$. If $d=(n,m)>1$, set $m'=m/d$. By primitivity there is $k\equiv1\bmod m'$, $(k,m)=1$, with $\varepsilon(k)\ne1$. Multiplication by $k$ permutes each residue class mod $m'$, so each partial sum over $a\equiv b\bmod m'$ equals $\varepsilon(k)$ times itself, hence vanishes.
  - $|g|^2=m$, by Parseval over $n\bmod m$.
  - $\bar g=\varepsilon(-1)g=-g$, so $g^2=-m$ and $g=\eta\, i\sqrt m$ with $\eta=\pm1$.
- Hence $f_\varepsilon(z):=\sum\varepsilon(n)a_nq^n=g^{-1}\sum_{a\bmod m}\varepsilon(a)f(z+a/m)$.
- By (a), each $f(iy+a/m)$ decays exponentially as $y\to0^+$, and trivially as $y\to\infty$. So $\int_0^\infty f_\varepsilon(iy)y^{s-1}dy$ is entire. For $\operatorname{Re}s>2$ it equals $(2\pi)^{-s}\Gamma(s)L_\varepsilon(f,s)$ (termwise integration, $a_n=O(n)$). This gives the continuation.
- At $s=1$: $L_\varepsilon(f,1)=2\pi\int_0^\infty f_\varepsilon(iy)\,dy=-2\pi i\int_0^{i\infty}f_\varepsilon(z)\,dz=-g^{-1}\sum_a\varepsilon(a)I(a/m)$, using $\int_0^{i\infty}f(z+a/m)\,dz=\int_{a/m}^{i\infty}f$ along the vertical ray.
- $L_\varepsilon(f,1)\in\mathbb{R}$, because $f_\varepsilon(iy)=\sum\varepsilon(n)a_ne^{-2\pi ny}$ is real. $\square$

### Lemma 3 (Manin's argument: rationality of modular symbols)
Let $p$ be a prime with $p\equiv1\pmod N$ (Dirichlet's theorem). Then $p\nmid N$, and for every $r\in\mathbb{Q}$:
$$\#\tilde E(\mathbb{F}_p)\cdot I(r)\in c^{-1}\Lambda .$$

*Proof.*
1. **Hecke relation.** For $p\nmid N$, the Euler factor of $L(E,s)=L(f,s)$ at $p$ gives $a_{p^{k+1}}=a_pa_{p^k}-p\,a_{p^{k-1}}$, and the $a_n$ are multiplicative. Hence $a_pa_n=a_{np}+p\,a_{n/p}$ (with $a_{n/p}=0$ if $p\nmid n$). Comparing $q$-expansions,
   $$a_pf(z)=p f(pz)+\tfrac1p\textstyle\sum_{j=0}^{p-1}f\big(\tfrac{z+j}p\big).$$
2. **Integrated form.** Integrating from $z$ to $i\infty$ (substitutions $w=pu$ and $w=(u+j)/p$ map paths ending at $i\infty$ to such paths):
   $$a_pG(z)=G(pz)+\textstyle\sum_jG((z+j)/p).$$
   Put $z=r+iy$ and let $y\to0^+$. The points $pr+ipy$ and $(r+j)/p+iy/p$ approach their limits vertically, so by Lemma 2(a)
   $$a_pI(r)=I(pr)+\textstyle\sum_{j=0}^{p-1}I((r+j)/p).$$
3. **Cusp equivalence lemma.** If $(a',c')$ and $(a,c)$ are primitive integer vectors with $(a',c')\equiv(a,c)\pmod N$, then some $\gamma\in\Gamma(N)$ has $\gamma(a,c)^T=(a',c')^T$.
   - Take $\sigma\in SL_2(\mathbb{Z})$ with first column $(a,c)$. Then $(x,y)^T:=\sigma^{-1}(a',c')^T$ is primitive and $\equiv(1,0)\bmod N$.
   - Choose $(u_0,v_0)$ with $xv_0-yu_0=1$; then $v_0\equiv1\bmod N$. Put $u=u_0+tx$, $v=v_0+ty$ with $t\equiv-u_0\pmod N$. Then $\gamma'=\begin{pmatrix}x&u\\y&v\end{pmatrix}\in\Gamma(N)$ and $\gamma'(1,0)^T=(x,y)^T$.
   - $\gamma=\sigma\gamma'\sigma^{-1}\in\Gamma(N)$ works, since $\Gamma(N)$ is normal.
4. **Each of the $p+1$ cusps $pr$, $(r+j)/p$ is $\Gamma_0(N)$-equivalent to $r$.** Write $r=a/c$ in lowest terms, use $p\equiv1\pmod N$ and $T=\begin{pmatrix}1&1\\0&1\end{pmatrix}\in\Gamma_0(N)$.
   - $(r+j)/p$ has vector $(a+jc,pc)$, whose gcd is $\gcd(a+jc,p)\in\{1,p\}$ because $\gcd(a+jc,c)=1$.
     - If the gcd is $1$: $T^{-j}(a+jc,pc)^T=(a+jc(1-p),pc)\equiv(a,c)$.
     - If it is $p$: the vector is $((a+jc)/p,c)$, and $(a+jc)/p\equiv p\cdot\frac{a+jc}p=a+jc\pmod N$, so $T^{-j}$ of it is $\equiv(a,c)$.
   - $pr$ has vector $(pa,c)\equiv(a,c)$, or $(a,c/p)$ with $c/p\equiv c\pmod N$.
   - By step 3, in every case there is $\gamma_\beta=T^{j}\gamma\in\Gamma_0(N)$ (or $\gamma\in\Gamma(N)$) with $\gamma_\beta r$ equal to the cusp in question.
5. **Conclusion.** By Lemma 2(b), steps 2 and 4 give $a_pI(r)=(p+1)I(r)-\sum_\beta\Pi(\gamma_\beta)$, that is,
   $$(p+1-a_p)I(r)\in\textstyle\sum\Pi(\Gamma_0(N))\subset c^{-1}\Lambda.$$
   Since $p\nmid N$, $p+1-a_p=\#\tilde E(\mathbb{F}_p)\ge1$. $\square$

(This is Manin's argument behind the Manin–Drinfeld theorem, cf. manin1972. It is proved here in full, so no locator in manin1972 is used.)

### Lemma 4 (real structure of $\Lambda$)
- $\bar\Lambda=\Lambda$. Complex conjugation $\kappa$ on $E(\mathbb{C})$ satisfies $\kappa^*\omega=\bar\omega$, as $\omega$ is defined over $\mathbb{Q}$, and preserves $H_1(E(\mathbb{C}),\mathbb{Z})$.
- Hence $2\Lambda\subset(\Lambda\cap\mathbb{R})\oplus(\Lambda\cap i\mathbb{R})\subset\Lambda$, using $2\lambda=(\lambda+\bar\lambda)+(\lambda-\bar\lambda)$. So $\Lambda\cap\mathbb{R}=\mathbb{Z}\Omega_1$ and $\Lambda\cap i\mathbb{R}=\mathbb{Z}i\Omega_2$ with $\Omega_1,\Omega_2>0$, and $\iota:=[\Lambda:\mathbb{Z}\Omega_1\oplus\mathbb{Z}i\Omega_2]$ is finite (it divides 4).
- $\mathbb{Q}\Lambda\cap i\mathbb{R}=\mathbb{Q}\,i\Omega_2$.
- The Abel–Jacobi isomorphism $\xi:\mathbb{C}/\Lambda\to E(\mathbb{C})$ has $\xi^*\omega=dz$ and intertwines $z\mapsto\bar z$ with $\kappa$. So $\xi(\mathbb{R}/\mathbb{Z}\Omega_1)$ is a compact connected one-dimensional subgroup of $E(\mathbb{R})$, hence equal to $E(\mathbb{R})^0$.
- $\Omega_E=\int_{E(\mathbb{R})}|\omega|=n_\infty\Omega_1$ with $n_\infty=[E(\mathbb{R}):E(\mathbb{R})^0]\in\{1,2\}$, since $|\omega|$ is translation invariant.
- With $|dz\wedge d\bar z|=2\,dx\,dy$: $\|\omega\|^2=2\,\mathrm{area}(\mathbb{C}/\Lambda)=2\Omega_1\Omega_2/\iota$. (If $|\omega\wedge\bar\omega|$ is read as $\tfrac i2\omega\wedge\bar\omega$, replace $2$ by $1$; this does not affect rationality.) $\square$

### Step 5 (period of the twist)
- By Lemma 2(c) and Lemma 3, $g\,L_\varepsilon(f,1)=-\sum_a\varepsilon(a)I(a/m)\in (c\,\#\tilde E(\mathbb{F}_p))^{-1}\Lambda\subset\mathbb{Q}\Lambda$.
- Since $g=\eta i\sqrt{|D|}$ and $L_\varepsilon(f,1)\in\mathbb{R}$, we get $i\sqrt{|D|}L_\varepsilon(f,1)\in\mathbb{Q}\Lambda\cap i\mathbb{R}=\mathbb{Q}\,i\Omega_2$ (Lemma 4).
- So $\sqrt{|D|}\,L_\varepsilon(f,1)=q_1\Omega_2$ with $q_1\in\mathbb{Q}$, and $q_1\ne0$ by Lemma 1.

### Step 6 (the point and the rank)
- By Lemma 1 and BSD.R01.GZ, $\hat h_K(y_K)=c^2u^2|D|^{1/2}L'(E,1)L_\varepsilon(f,1)/\|\omega\|^2\ne0$. As $\hat h_K(ny)=n^2\hat h_K(y)$, $y_K$ is not torsion.
- By BSD.R01.KOL, $\operatorname{rank}E(K)=1$.
- By BSD.R01.CONJ with $w(E)=-1$, $\bar y_K\otimes1=y_K\otimes1$, i.e. $t:=\bar y_K-y_K\in E(K)_{\rm tors}$.
- Put $P:=y_K+\bar y_K=\mathrm{Tr}_{K/\mathbb{Q}}y_K\in E(\mathbb{Q})$. Then $P=2y_K+t$.
- The canonical height is a quadratic form vanishing on torsion, and $\langle t,x\rangle=0$ for torsion $t$. So $\hat h_K(P)=4\hat h_K(y_K)\neq0$, and $P$ has infinite order.
- Hence $1\le\operatorname{rank}E(\mathbb{Q})\le\operatorname{rank}E(K)=1$. Write $P=kP_0+t'$ with $P_0$ a generator of $E(\mathbb{Q})$ modulo torsion, $k\in\mathbb{Z}\setminus\{0\}$, $t'$ torsion.
- By grosszagier1986, Ch. I, (6.4), p. 230, heights over $K$ and over $\mathbb{Q}$ of rational points satisfy $\hat h_K=2\hat h_{\mathbb{Q}}$. This also follows from the definition (4.1)–(4.2): for $x\in\mathbb{Q}_v$, $\sum_{w\mid v}\log|x|_w=[K:\mathbb{Q}]\log|x|_v$.
- Therefore $\hat h_K(y_K)=\tfrac14\hat h_K(P)=\tfrac12\hat h_{\mathbb{Q}}(P)=\tfrac{k^2}2\,\mathrm{Reg}(E/\mathbb{Q})$. In particular $\mathrm{Reg}(E/\mathbb{Q})\ne0$.

### Step 7 (conclusion)
Combine BSD.R01.GZ with Lemma 1, Lemma 4, Step 5 and Step 6:
$$L'(E,1)=\frac{\|\omega\|^2\hat h_K(y_K)}{c^2u^2\sqrt{|D|}\,L_\varepsilon(f,1)}
=\frac{(2\Omega_1\Omega_2/\iota)\cdot(k^2/2)\,\mathrm{Reg}}{c^2u^2\,q_1\Omega_2}
=\frac{k^2}{n_\infty\,\iota\,c^2u^2\,q_1}\;\Omega_E\,\mathrm{Reg}(E/\mathbb{Q}).$$
Here $k,c\in\mathbb{Z}\setminus\{0\}$, $u\in\{1,3\}$, $n_\infty\in\{1,2\}$, $\iota\in\{1,2,4\}$ and $q_1\in\mathbb{Q}^\times$. Hence $L'(E,1)/(\Omega_E\mathrm{Reg}(E/\mathbb{Q}))\in\mathbb{Q}^\times$. $\blacksquare$

## Remarks
- The source states the same conclusion as Ch. I, Theorem (7.3)(2), p. 231, and sketches it on p. 312. That sketch cites modular symbols for the twist and uses $P=P_K+\bar P_K$. The proof above makes each ingredient explicit; the twist part is fully proved rather than cited.
- Status of the inputs. BSD.R01.NV1 is OPEN and BSD.R01.CONJ is CLAIMED. The step is complete as a deduction from the listed dependencies, and unconditional only once they are PROVEN.
- No computation is used.

## Citations
- grosszagier1986: Ch. I §3 (p. 227: D odd, prime to N, a square mod 4N; $u$); (4.1)–(4.3) (p. 228); (6.3)–(6.4) (p. 230); Ch. V §1 (p. 309: $L(f,s)L_\varepsilon(f,s)=L(f,\mathbf 1,s)$); Ch. V §2 (p. 310: setting, $\pi$, $c$, $\|\omega\|^2$; p. 311: Theorem (2.1); p. 312: identification of $L_\varepsilon(f,s)$ with the $L$-series of the twist). Locators read from the scan of the published article.
- kolyvagin1990 (via BSD.R01.KOL); bcdt2001 (via BSD.MOD); manin1972 (attribution of the argument in Lemma 3 only).
