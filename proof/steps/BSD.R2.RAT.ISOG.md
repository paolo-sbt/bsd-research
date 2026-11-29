# BSD.R2.RAT.ISOG — Isogeny invariance of the BSD quotient up to positive rationals

Method: isogeny argument. Pull-back of invariant differentials and a covering argument on the
real points (periods); scaling of canonical heights under an isogeny and a lattice-index
computation (regulators); Tate modules, the degree formula for Frobenius, and a
functional-equation argument that removes the finitely many remaining Euler factors
(L-functions). Faltings' theorem is not used.

## Statement

**Theorem.** Let $E,E'$ be elliptic curves over $\mathbb{Q}$ and $\varphi:E\to E'$ a
nonconstant isogeny defined over $\mathbb{Q}$, of degree $m$. Then:

1. $\operatorname{rank}E(\mathbb{Q})=\operatorname{rank}E'(\mathbb{Q})=:r$.
2. $L(E,s)=L(E',s)$ (as Dirichlet series for $\operatorname{Re}s>2$, hence as entire
   functions). As a by-product, $E$ and $E'$ have the same conductor.
3. $\Omega_{E'}/\Omega_E\in\mathbb{Q}_{>0}$.
4. $\mathrm{Reg}(E'/\mathbb{Q})/\mathrm{Reg}(E/\mathbb{Q})\in\mathbb{Q}_{>0}$; more precisely
   $\mathrm{Reg}(E'/\mathbb{Q})/\mathrm{Reg}(E/\mathbb{Q})=m^r/d^2$ for a positive integer $d$.
5. Consequently, if $r=r_{\mathrm{an}}(E)$, then also $r=r_{\mathrm{an}}(E')$ and
   $Q(E')/Q(E)\in\mathbb{Q}_{>0}$, where
   $Q(E)=L^{(r)}(E,1)/(r!\,\Omega_E\,\mathrm{Reg}(E/\mathbb{Q}))$.

(The ledger statement says "related by an isogeny defined over Q"; a nonconstant isogeny in
either direction is meant, and the statement is symmetric in $E,E'$ because (3)–(5) assert
membership of a ratio in the group $\mathbb{Q}_{>0}$.)

**Conventions** (the same as in BSD.R01.FORM.RAT0, BSD.R2.RAT.POSDEF and the plan note of
BSD.R2.RAT).

- $\omega_E$ is a Néron differential, i.e. the invariant differential
  $dx/(2y+a_1x+a_3)$ of a global minimal Weierstrass model of $E$ over $\mathbb{Z}$ (unique up
  to sign), and $\Omega_E=\int_{E(\mathbb{R})}|\omega_E|$.
- $\hat h_E$ is the canonical height of [silverman2009, Section VIII.9], and
  $\langle P,Q\rangle_E=\hat h_E(P+Q)-\hat h_E(P)-\hat h_E(Q)$. $\mathrm{Reg}(E/\mathbb{Q})$ is
  the Gram determinant $\det(\langle P_i,P_j\rangle_E)$ of points $P_1,\dots,P_r$ whose images
  form a $\mathbb{Z}$-basis of $E(\mathbb{Q})/E(\mathbb{Q})_{\rm tors}$ ($=1$ if $r=0$). It does
  not depend on the basis (a change of basis has determinant $\pm1$, and the pairing vanishes
  on torsion, BSD.R2.RAT.POSDEF Step 4).
- $L(E,s)=\prod_{p\nmid N}(1-a_pp^{-s}+p^{1-2s})^{-1}\prod_{p\mid N}(1-a_pp^{-s})^{-1}$,
  $N$ the conductor (the primes $p\mid N$ are exactly the primes of bad reduction), with
  $a_p=p+1-\#\tilde E(\mathbb{F}_p)$ for $p\nmid N$ ($\tilde E$ the reduction of a model with
  good reduction at $p$) and $a_p\in\{0,1,-1\}$ for $p\mid N$ [silverman2009, Appendix C,
  Section 16].

Normalisations. If $\Omega$ is normalised with $|c\,\omega_E|$ for a fixed rule giving
$c\in\mathbb{Q}^\times$, or the height/pairing is multiplied by a constant $\lambda>0$ common
to all curves, the ratios in (3)–(5) change by factors in $\mathbb{Q}_{>0}$ or by
$\lambda^r/\lambda^r=1$; the statement is unaffected.

## Dependencies and cited results

Ledger results used (all PROVEN):

- **BSD.MOD** (bcdt2001): for $E/\mathbb{Q}$ of conductor $N$ there is a weight-2 newform $f$
  of level $N$ with $L(E,s)=L(f,s)$.
- **BSD.R01.CONJ, Step 1** (from [gross1991, Section 5, (5.2) and the sentence after it,
  p. 243], with a complete derivation there): with
  $\Lambda(E,s)=N^{s/2}(2\pi)^{-s}\Gamma(s)L(E,s)$, $\Lambda(E,s)$ extends to an entire
  function and $\Lambda(E,s)=w(E)\Lambda(E,2-s)$ with $w(E)\in\{\pm1\}$; moreover
  $\Lambda(E,s)\ne0$ for real $s>2$.
- **BSD.R2.RAT.POSDEF**: $\Omega_E>0$, and $\mathrm{Reg}(E/\mathbb{Q})>0$ when $r\ge1$. Its
  cited form (C1) of [silverman2009, Theorem VIII.9.3] is used below exactly as stated there:
  (a) parallelogram law; (c) bilinearity of $\langle,\rangle$; (d) $\hat h\ge0$, $=0$ exactly
  on torsion; (e) for an even nonconstant $f\in K(E)$, $\hat h=(1/\deg f)\,h_f+O(1)$ on
  $E(\bar K)$, $h_f(P)=h(f(P))$ with $h$ the absolute logarithmic height on
  $\mathbb{P}^1(\bar{\mathbb{Q}})$. Its Steps 1–2 (real-analytic structure of $E(\mathbb{R})$;
  $\omega$ restricts to a nowhere-vanishing real 1-form on $E(\mathbb{R})$) are also used.

Cited results from [silverman2009] (standard numbering of the second edition; the book was not
re-read in this session, see the note of the BibTeX entry; every statement below is
elementary and textbook-standard, and its exact hypotheses are given):

- (S1) Theorem II.2.3: a nonconstant morphism of smooth projective curves (over an
  algebraically closed field) is surjective.
- (S2) Proposition II.4.2: (a) the space of differential forms on a curve $C/\bar K$ is a
  1-dimensional $\bar K(C)$-vector space; (c) a nonconstant map $\psi:C_1\to C_2$ is
  separable iff $\psi^*:\Omega_{C_2}\to\Omega_{C_1}$ is injective (equivalently nonzero).
- (S3) Theorem III.4.8: an isogeny is a group homomorphism.
- (S4) Theorem III.4.10(c): a separable isogeny $\psi$ satisfies $\#\ker\psi=\deg\psi$.
- (S5) Proposition III.5.1: the invariant differential $\omega=dx/(2y+a_1x+a_3)$ of a
  Weierstrass equation satisfies $\tau_Q^*\omega=\omega$ for every translation $\tau_Q$.
- (S6) Theorem III.5.2: for isogenies $\psi_1,\psi_2:E_1\to E_2$ and an invariant
  differential $\omega$ on $E_2$, $(\psi_1+\psi_2)^*\omega=\psi_1^*\omega+\psi_2^*\omega$.
- (S7) Theorem III.6.1(a): a nonconstant isogeny $\psi:E_1\to E_2$ of degree $m$ has a dual
  isogeny $\hat\psi:E_2\to E_1$ with $\hat\psi\circ\psi=[m]$.
- (S8) Corollary III.6.4(b): if the characteristic of the field does not divide $n$, then
  $E[n]\cong(\mathbb{Z}/n\mathbb{Z})^2$.
- (S9) Proposition III.8.6: for $\psi\in\operatorname{End}(E)$ and $\ell$ a prime different
  from the characteristic, $\det(\psi_\ell)=\deg\psi$, where $\psi_\ell$ is the action of
  $\psi$ on the Tate module $T_\ell(E)$.
- (S10) Proposition VII.2.1 and Proposition VII.3.1(b): for $K/\mathbb{Q}_p$ finite with
  residue field $k$ and $E/K$ given by a Weierstrass equation with good reduction, reduction
  $E(K)\to\tilde E(k)$ is a group homomorphism (VII.2.1, where $E_0(K)=E(K)$ and
  $\tilde E_{\rm ns}=\tilde E$ for good reduction), and for $n\ge1$ prime to $p$ its
  restriction to $E(K)[n]$ is injective (VII.3.1(b)). (These two numbers are also cited with
  these meanings in M. Melistas, Reduction and isogenies of elliptic curves,
  arXiv:2310.15914, checked in this session.)
- (S11) Mordell–Weil: $E(\mathbb{Q})$ is finitely generated [silverman2009, Section VIII.6]
  (as in BSD.R2.RAT.POSDEF (C2)).
- (S12) Hasse: for $\tilde E/\mathbb{F}_p$, $|p+1-\#\tilde E(\mathbb{F}_p)|\le2\sqrt p$
  [silverman1986, Theorem V.1.1] (number confirmed in the BibTeX note; same number in
  [silverman2009]).

No computation is used.

## Proof

Throughout, $\varphi:E\to E'$ is defined over $\mathbb{Q}$, of degree $m\ge1$, and
$\hat\varphi:E'\to E$ is its dual (S7), an isogeny over $\bar{\mathbb{Q}}$ (whether it is
defined over $\mathbb{Q}$ is never used). By (S3) $\varphi$ is a homomorphism, so
$\varphi\circ\tau_P=\tau_{\varphi(P)}\circ\varphi$ and $\varphi\circ[-1]=[-1]\circ\varphi$.
By (S7), $\ker\varphi\subset E[m]$, a finite group (S8). Since $\varphi$ is given by rational
functions with rational coefficients, $\varphi(P^\sigma)=\varphi(P)^\sigma$ for every
$P\in E(\bar F)$ and every automorphism $\sigma$ of a field $\bar F\supset\mathbb{Q}$.

### Step 1: $mE'(\mathbb{Q})\subset\varphi(E(\mathbb{Q}))$, and equality of ranks

Let $Q'\in E'(\mathbb{Q})$. By (S1) pick $P\in E(\bar{\mathbb{Q}})$ with $\varphi(P)=Q'$. For
$\sigma\in\operatorname{Gal}(\bar{\mathbb{Q}}/\mathbb{Q})$, $\varphi(P^\sigma)=Q'^\sigma=Q'$,
so $P^\sigma-P\in\ker\varphi\subset E[m]$ and $(mP)^\sigma=mP^\sigma=mP$. Hence
$mP\in E(\mathbb{Q})$ and $\varphi(mP)=mQ'$.

So $\varphi:E(\mathbb{Q})\to E'(\mathbb{Q})$ has finite kernel and its image contains
$mE'(\mathbb{Q})$. Tensoring with $\mathbb{Q}$ (exact), $\varphi\otimes\mathbb{Q}$ is injective
and surjective (its image contains $m\cdot(E'(\mathbb{Q})\otimes\mathbb{Q})=
E'(\mathbb{Q})\otimes\mathbb{Q}$). By (S11) both ranks are finite, and they are equal. This is
(1).

### Step 2: the periods

**2a. $\varphi^*\omega_{E'}=c\,\omega_E$ with $c\in\mathbb{Q}^\times$.** Write
$\omega=\omega_E$, $\omega'=\omega_{E'}$. By (S2)(a), $\varphi^*\omega'=g\,\omega$ with
$g\in\bar{\mathbb{Q}}(E)$; since $\varphi$, $\omega$, $\omega'$ are defined over $\mathbb{Q}$,
$g\in\mathbb{Q}(E)$ (the quotient of two differentials over $\mathbb{Q}$). In characteristic
0 every nonconstant map is separable, so $\varphi^*\omega'\ne0$ by (S2)(c), i.e. $g\ne0$. For
$P\in E(\bar{\mathbb{Q}})$, using (S5) on $E$ and $E'$:
$$(g\circ\tau_P)\,\omega=\tau_P^*(g\omega)=\tau_P^*\varphi^*\omega'
=(\varphi\circ\tau_P)^*\omega'=(\tau_{\varphi(P)}\circ\varphi)^*\omega'
=\varphi^*\tau_{\varphi(P)}^*\omega'=\varphi^*\omega'=g\,\omega .$$
So $g(P+Q)=g(Q)$ for all $P$ and all $Q$ outside the poles of $g$; fixing such a $Q$, the
function $g-g(Q)$ vanishes at every point of $E(\bar{\mathbb{Q}})$ outside finitely many,
hence is $0$. So $g$ is a constant $c\in\bar{\mathbb{Q}}^\times$. Writing
$g=A(x)+B(x)y$ with $A,B\in\mathbb{Q}(x)$ (possible since $\mathbb{Q}(E)=\mathbb{Q}(x)\oplus
\mathbb{Q}(x)y$), $g=c$ forces $B=0$, $A=c$, so $c\in\mathbb{Q}(x)\cap\bar{\mathbb{Q}}=
\mathbb{Q}$. (The same argument is used in BSD.R01.FORM.RAT0, Step 6.)

**2b. Real points.** By BSD.R2.RAT.POSDEF Steps 1–2, $E(\mathbb{R})$ and $E'(\mathbb{R})$ are
compact 1-dimensional real-analytic manifolds on which $\omega$, $\omega'$ restrict to
nowhere-vanishing real 1-forms. The group laws and $\varphi$ are given near every point by
rational functions with real coefficients regular at that point, so $E(\mathbb{R})$,
$E'(\mathbb{R})$ are compact real-analytic groups and $\varphi$ restricts to a real-analytic
homomorphism $\varphi_{\mathbb{R}}:E(\mathbb{R})\to E'(\mathbb{R})$ (real points go to real
points as $\varphi$ is defined over $\mathbb{Q}$). From 2a, $\varphi_{\mathbb{R}}^*\omega'=
c\,\omega$ is nowhere zero, so the differential of $\varphi_{\mathbb{R}}$ is nonzero at every
point: $\varphi_{\mathbb{R}}$ is a local diffeomorphism.

Put $\kappa=\ker\varphi_{\mathbb{R}}=\ker\varphi\cap E(\mathbb{R})$, a finite group of order
$k\ge1$, and $H=\varphi(E(\mathbb{R}))$.

- $H$ is a subgroup, compact (image of a compact set), and open (a local diffeomorphism is an
  open map). Its cosets form an open cover of the compact group $E'(\mathbb{R})$ by disjoint
  sets, so $j:=[E'(\mathbb{R}):H]$ is finite.
- $\varphi_{\mathbb{R}}:E(\mathbb{R})\to H$ is a $k$-sheeted covering. Let $u\in H$,
  $u=\varphi(P)$. By the inverse function theorem there are open $V\ni P$ and $U\ni u$ with
  $\varphi:V\to U$ a diffeomorphism; shrinking $V$ (and $U=\varphi(V)$) we may assume the $k$
  translates $t+V$ ($t\in\kappa$) are pairwise disjoint (finitely many distinct points
  $t+P$ in a Hausdorff space). Then $\varphi^{-1}(U)=\bigsqcup_{t\in\kappa}(t+V)$: "$\supset$"
  since $\varphi(t+v)=\varphi(v)$; "$\subset$" since $\varphi(R)=\varphi(v)$ with $v\in V$ gives
  $R-v\in\kappa$. Each $t+V$ maps diffeomorphically onto $U$ (it is $\varphi|_V\circ\tau_{-t}$).
- Integration. $|\varphi_{\mathbb{R}}^*\omega'|=|c|\,|\omega|$ as densities. Cover $H$ by
  finitely many evenly covered open sets $U_1,\dots,U_n$ as above and let
  $B_i=U_i\setminus(U_1\cup\dots\cup U_{i-1})$ (Borel, disjoint, union $H$). By the change of
  variables formula on each sheet,
  $\int_{\varphi^{-1}(B_i)}|\varphi^*\omega'|=\sum_{t\in\kappa}\int_{(t+V_i)\cap
  \varphi^{-1}(B_i)}|\varphi^*\omega'|=k\int_{B_i}|\omega'|$. Summing over $i$:
  $$|c|\,\Omega_E=\int_{E(\mathbb{R})}|\varphi^*\omega'|=k\int_H|\omega'| .$$
- Translation. For $Q\in E'(\mathbb{R})$, $\tau_Q:H\to Q+H$ is a diffeomorphism with
  $\tau_Q^*\omega'=\omega'$ (S5), so $\int_{Q+H}|\omega'|=\int_H|\omega'|$. Summing over the
  $j$ cosets: $\Omega_{E'}=j\int_H|\omega'|$.

Hence
$$\frac{\Omega_{E'}}{\Omega_E}=\frac{j\,|c|}{k}\in\mathbb{Q}_{>0}$$
($\Omega_E>0$ by BSD.R2.RAT.POSDEF). This is (3).

### Step 3: the regulators

**3a. $\hat h_{E'}(\varphi(P))=m\,\hat h_E(P)$ for all $P\in E(\bar{\mathbb{Q}})$.** Let $x'$ be
the $x$-coordinate of the Weierstrass model of $E'$ and $f=x'\circ\varphi\in\mathbb{Q}(E)$.

- $f$ is even: $f\circ[-1]=x'\circ[-1]\circ\varphi=x'\circ\varphi$.
- $\deg f=2m$: by the tower law for function-field degrees,
  $\deg f=[\bar{\mathbb{Q}}(E):\varphi^*\bar{\mathbb{Q}}(E')]\cdot[\bar{\mathbb{Q}}(E'):
  \bar{\mathbb{Q}}(x')]=m\cdot2$; here $[\bar{\mathbb{Q}}(E'):\bar{\mathbb{Q}}(x')]=2$ because
  $\bar{\mathbb{Q}}(E')=\bar{\mathbb{Q}}(x')(y')$ with $y'$ a root of the Weierstrass quadratic
  and $y'\notin\bar{\mathbb{Q}}(x')$ (the function $x'$ has a double pole at $O$ and no other
  pole, while an element of $\bar{\mathbb{Q}}(x')$ with poles only at $O$ is a polynomial in
  $x'$ and has a pole of even order there, whereas $y'$ has a pole of order 3).
- $h_f(P)=h(x'(\varphi(P)))=h_{x'}(\varphi(P))$.

By (C1)(e) on $E$ with $f$ and on $E'$ with $x'$ (even, degree 2), there are constants with
$\hat h_E(P)=\frac1{2m}h_{x'}(\varphi P)+O(1)$ and $\hat h_{E'}(\varphi P)=\frac12h_{x'}(\varphi P)
+O(1)$ for all $P\in E(\bar{\mathbb{Q}})$. Hence $\delta(P):=\hat h_{E'}(\varphi P)-m\hat h_E(P)$
is bounded on $E(\bar{\mathbb{Q}})$. By (C1)(a) with $P=Q$ (and $\hat h(O)=0$, POSDEF Step 4),
$\hat h(2P)=4\hat h(P)$ on both curves; with $\varphi(2P)=2\varphi(P)$ this gives
$\delta(2P)=4\delta(P)$. So $|\delta(P)|=4^{-n}|\delta(2^nP)|\le4^{-n}\sup|\delta|\to0$, i.e.
$\delta\equiv0$. Consequently, for all $P,Q\in E(\bar{\mathbb{Q}})$,
$$\langle\varphi P,\varphi Q\rangle_{E'}=\hat h_{E'}(\varphi(P+Q))-\hat h_{E'}(\varphi P)-
\hat h_{E'}(\varphi Q)=m\,\langle P,Q\rangle_E .$$

**3b. Lattice computation.** If $r=0$ both regulators are 1. Let $r\ge1$, let
$P_1,\dots,P_r$ (resp. $Q_1,\dots,Q_r$) give a $\mathbb{Z}$-basis of
$E(\mathbb{Q})/E(\mathbb{Q})_{\rm tors}$ (resp. of $E'(\mathbb{Q})/E'(\mathbb{Q})_{\rm tors}$;
same $r$ by Step 1). Write $\varphi(P_i)=\sum_jA_{ij}Q_j+T_i$ with $A\in M_r(\mathbb{Z})$ and
$T_i$ torsion. The pairing is bilinear and vanishes on torsion (POSDEF Step 4), so with
$G=(\langle P_i,P_j\rangle_E)$ and $G'=(\langle Q_i,Q_j\rangle_{E'})$:
$$mG=(\langle\varphi P_i,\varphi P_j\rangle_{E'})=AG'A^{T},\qquad
m^r\,\mathrm{Reg}(E/\mathbb{Q})=(\det A)^2\,\mathrm{Reg}(E'/\mathbb{Q}).$$
Both regulators are $>0$ (BSD.R2.RAT.POSDEF), so $d:=|\det A|$ is a positive integer and
$$\frac{\mathrm{Reg}(E'/\mathbb{Q})}{\mathrm{Reg}(E/\mathbb{Q})}=\frac{m^r}{d^2}\in\mathbb{Q}_{>0}.$$
($d$ is the index of the image of $\varphi(E(\mathbb{Q}))$ in
$E'(\mathbb{Q})/E'(\mathbb{Q})_{\rm tors}$; this is not needed.) This is (4).

### Step 4: equal Euler factors at the common good primes

**Lemma G.** Let $p$ be a prime of good reduction for both $E$ and $E'$. Then
$\#\tilde E(\mathbb{F}_p)=\#\tilde E'(\mathbb{F}_p)$, so $a_p(E)=a_p(E')$.

*Proof.* Fix a prime $\ell\ne p$, an embedding $\bar{\mathbb{Q}}\subset\bar{\mathbb{Q}}_p$, and
Weierstrass models of $E$, $E'$ over $\mathbb{Z}_{(p)}$ with discriminants prime to $p$ (the
global minimal models). Fix $\sigma\in\operatorname{Gal}(\bar{\mathbb{Q}}_p/\mathbb{Q}_p)$
inducing $z\mapsto z^p$ on the residue field $\bar{\mathbb{F}}_p$ (the map
$\operatorname{Gal}(\bar{\mathbb{Q}}_p/\mathbb{Q}_p)\to\operatorname{Gal}(\bar{\mathbb{F}}_p/
\mathbb{F}_p)$ is surjective).

(i) *Reduction of torsion.* $E[\ell^n]\subset E(\bar{\mathbb{Q}})\subset E(\bar{\mathbb{Q}}_p)$
has order $\ell^{2n}$ (S8). Let $K_n=\mathbb{Q}_p(E[\ell^n])$, a finite Galois extension of
$\mathbb{Q}_p$ (its generators form a $\operatorname{Gal}(\bar{\mathbb{Q}}_p/\mathbb{Q}_p)$-stable
finite set). The model has good reduction over $K_n$ (its discriminant is a unit), so by
(S10) reduction $\rho_n:E[\ell^n]\to\tilde E(\bar{\mathbb{F}}_p)$ is an injective
homomorphism into $\tilde E[\ell^n]$, which has order $\ell^{2n}$ (S8, $\ell\ne p$); hence
$\rho_n$ is an isomorphism $E[\ell^n]\cong\tilde E[\ell^n]$. Reduction is compatible with the
inclusions $K_n\subset K_{n+1}$ and is a homomorphism, so the $\rho_n$ commute with the
transition maps $[\ell]$ and give a $\mathbb{Z}_\ell$-isomorphism
$\rho:T_\ell(E)\to T_\ell(\tilde E)$.

(ii) *Frobenius.* For $P=[X:Y:Z]\in E(K_n)$ with $X,Y,Z\in\mathcal O_{K_n}$ not all in the
maximal ideal, $P^\sigma=[\sigma X:\sigma Y:\sigma Z]$ is normalised in the same way and its
reduction is $[\tilde X^p:\tilde Y^p:\tilde Z^p]=\pi(\tilde P)$, where $\pi:\tilde E\to\tilde E$
is the $p$-power Frobenius endomorphism ($\tilde E$ is defined over $\mathbb{F}_p$). So
$\rho\circ\sigma=\pi_\ell\circ\rho$ on $T_\ell(E)$, and
$$\det(1-\sigma\mid T_\ell(E))=\det(1-\pi_\ell)=\det((1-\pi)_\ell)=\deg(1-\pi)$$
by (S9) applied to $1-\pi\in\operatorname{End}(\tilde E)$ (the map
$\psi\mapsto\psi_\ell$ is additive, being the action on torsion points).

(iii) *Point count.* $\ker(1-\pi)=\{Q\in\tilde E(\bar{\mathbb{F}}_p):\pi Q=Q\}=
\tilde E(\mathbb{F}_p)$. The isogeny $1-\pi$ is separable: by (S6),
$(1-\pi)^*\tilde\omega=\tilde\omega-\pi^*\tilde\omega$, and $\pi^*\tilde\omega=0$ because
$\pi^*(d\tilde x)=d(\tilde x^p)=p\,\tilde x^{p-1}d\tilde x=0$ in characteristic $p$; so
$(1-\pi)^*\tilde\omega=\tilde\omega\ne0$ and (S2)(c) applies. By (S4),
$\#\tilde E(\mathbb{F}_p)=\deg(1-\pi)=\det(1-\sigma\mid T_\ell(E))$.

(iv) *Comparison.* The same holds for $E'$ with the same $\sigma$ and $\ell$. Now
$\varphi$ maps $E[\ell^n]$ to $E'[\ell^n]$ compatibly with $[\ell]$, giving a $\mathbb{Z}_\ell$-linear
$\varphi_\ell:T_\ell(E)\to T_\ell(E')$ with $\varphi_\ell\circ\sigma=\sigma\circ\varphi_\ell$
($\varphi$ has rational coefficients), and $\hat\varphi_\ell\circ\varphi_\ell=[m]_\ell=m$ (S7).
So $\varphi_\ell\otimes\mathbb{Q}_\ell:V_\ell(E)\to V_\ell(E')$ is injective, hence an
isomorphism (both have dimension 2 by (S8)), and it intertwines $\sigma$. Therefore
$\#\tilde E(\mathbb{F}_p)=\det(1-\sigma\mid V_\ell(E))=\det(1-\sigma\mid V_\ell(E'))=
\#\tilde E'(\mathbb{F}_p)$. $\square$

### Step 5: $L(E,s)=L(E',s)$

Let $N,N'$ be the conductors and $S$ the finite set of primes dividing $NN'$. For each prime
$p$ write $L(E,s)=\prod_pP_p(p^{-s})^{-1}$, $L(E',s)=\prod_pP'_p(p^{-s})^{-1}$ for
$\operatorname{Re}s>2$ (absolutely convergent; see BSD.R01.FORM.RAT0 Step 1), with $P_p,P'_p\in
\mathbb{Z}[T]$. Each of $P_p,P'_p$ is of one of two types:

- type G (good prime): $1-aT+pT^2$ with $a\in\mathbb{Z}$, $|a|\le2\sqrt p$ (S12); since
  $a^2=4p$ is impossible for a prime $p$, $a^2<4p$, the two roots are complex conjugate with
  product $1/p$, so both have absolute value $p^{-1/2}$;
- type B (bad prime): $1-aT$ with $a\in\{0,\pm1\}$: no root ($a=0$) or one root of absolute
  value 1.

By Lemma G, $P_p=P'_p$ for $p\notin S$. Hence for $\operatorname{Re}s>2$
$$G(s):=\frac{\Lambda(E',s)}{\Lambda(E,s)}=\Big(\frac{N'}{N}\Big)^{s/2}\prod_{p\in S}
\frac{P_p(p^{-s})}{P'_p(p^{-s})} .$$
The right-hand side is meromorphic on $\mathbb{C}$; the left-hand side is a quotient of entire
functions, the denominator not identically 0 (BSD.R01.CONJ Step 1). By uniqueness of
meromorphic continuation the identity holds on $\mathbb{C}$, and the two functional equations
give $G(s)=\frac{w(E')}{w(E)}G(2-s)$, hence $G(s)^2=G(2-s)^2$.

Write $N'/N=\prod_{p\in S}p^{e_p}$ ($e_p\in\mathbb{Z}$) and, for $p\in S$,
$F_p(T)=T^{-e_p}P_p(T)^2/P'_p(T)^2\in\mathbb{C}(T)$. Since $p^{s e_p}=(p^{-s})^{-e_p}$ and
$p^{-(2-s)}=p^{-2}/p^{-s}$,
$$\prod_{p\in S}F_p(t_p)=\prod_{p\in S}F_p(p^{-2}/t_p),\qquad t_p:=p^{-s},\tag{5.1}$$
for all $s$ off a discrete set.

*(5.1) holds as an identity of rational functions in independent variables $(T_p)_{p\in S}$.*
Multiply both sides of $\prod F_p(T_p)-\prod F_p(p^{-2}/T_p)$ by
$\prod_{p\in S}T_p^{\,|e_p|+2}\,P'_p(T_p)^2\,\big(T_p^2P'_p(p^{-2}/T_p)\big)^2$ (each factor
$T^2P'_p(p^{-2}/T)$ is a polynomial since $\deg P'_p\le2$) to get a polynomial
$A=\sum_\alpha c_\alpha\prod_pT_p^{\alpha_p}\in\mathbb{C}[T_p:p\in S]$ with
$A((p^{-s})_p)=0$ for all $s$ off a discrete set, hence for all $s$ (continuity). Now
$A((p^{-s})_p)=\sum_\alpha c_\alpha n_\alpha^{-s}$ with $n_\alpha=\prod_pp^{\alpha_p}$, and
distinct multi-indices give distinct integers $n_\alpha$ (unique factorisation). A finite sum
$\sum_nc_nn^{-s}$ that vanishes for all real $s$ has all $c_n=0$: if $n_0$ is the least $n$
with $c_n\ne0$, then $n_0^{s}\sum_nc_nn^{-s}\to c_{n_0}$ as $s\to+\infty$. So $A=0$. The
multiplier is a nonzero polynomial, so (5.1) holds in $\mathbb{C}(T_p:p\in S)$.

*Separation of variables.* Fix $q\in S$ and specialise $T_p$ ($p\ne q$) to complex numbers
where all $F_p(T_p)$, $F_p(p^{-2}/T_p)$ are defined and nonzero. Then
$F_q(T)=\kappa_q\,F_q(q^{-2}/T)$ in $\mathbb{C}(T)$ for a constant $\kappa_q\ne0$.

*Each factor is trivial.* Fix $p\in S$ and put $\iota(T)=p^{-2}/T$, an automorphism of
$\mathbb{C}^\times$. On $\mathbb{C}^\times$ the divisor of $F_p$ is
$2(\operatorname{div}P_p-\operatorname{div}P'_p)$ (the monomial has no zeros or poles there,
and $P_p(0)=P'_p(0)=1$). The relation $F_p=\kappa_pF_p\circ\iota$ shows that this divisor is
$\iota$-invariant. Its support lies in $\{|T|=p^{-1/2}\}\cup\{|T|=1\}$ (roots of type G and B),
while $\iota$ maps these circles to $\{|T|=p^{-3/2}\}$ and $\{|T|=p^{-2}\}$, which are disjoint
from both. So the divisor is 0: $P_p$ and $P'_p$ have the same roots with multiplicities, and
since both have constant term 1, $P_p=P'_p$. (Then $F_p=T^{-e_p}$ and $T^{-e_p}=\kappa_p
p^{2e_p}T^{e_p}$ forces $e_p=0$; so $N=N'$.)

Hence all Euler factors agree, $L(E,s)=L(E',s)$ for $\operatorname{Re}s>2$, and by uniqueness
of analytic continuation as entire functions. This is (2).

### Step 6: the BSD quotients

Assume $r=r_{\mathrm{an}}(E)$, i.e. $L(E,s)$ vanishes to order exactly $r$ at $s=1$, where
$r=\operatorname{rank}E(\mathbb{Q})$. By Step 5 $r_{\mathrm{an}}(E')=r_{\mathrm{an}}(E)=r$ and
$L^{(r)}(E',1)=L^{(r)}(E,1)\ne0$; by Step 1 $r=\operatorname{rank}E'(\mathbb{Q})$. So $Q(E')$
is the BSD quotient of $E'$ in rank $r$, and by Steps 2–3
$$\frac{Q(E')}{Q(E)}=\frac{\Omega_E}{\Omega_{E'}}\cdot\frac{\mathrm{Reg}(E/\mathbb{Q})}
{\mathrm{Reg}(E'/\mathbb{Q})}=\frac{k}{j\,|c|}\cdot\frac{d^2}{m^r}\in\mathbb{Q}_{>0}.$$
This is (5). $\blacksquare$

## Remarks on gaps and scope

- No gap is known to the author of this draft. The external inputs are exactly: BSD.MOD,
  BSD.R01.CONJ Step 1 (functional equation), BSD.R2.RAT.POSDEF (positivity and its form (C1)
  of the Néron–Tate theorem), and the textbook facts (S1)–(S12). The numbering of (S1)–(S11)
  in [silverman2009] was not re-checked against the book in this session (only (S10) was
  confirmed through a secondary source); a reviewer should treat those numbers as locators
  to verify, not as part of the mathematics. Each statement is quoted with its hypotheses.
- Faltings' isogeny theorem and the theory of bad-reduction Galois representations (Tate
  curves, Néron models) are not used: the bad Euler factors are matched by Step 5 using only
  the functional equations and the shape of the local factors.
