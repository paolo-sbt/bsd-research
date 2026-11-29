# lizhang2022kr -- Li, W. Zhang: Kudla-Rapoport cycles and derivatives of local densities

## Bibliographic data
- Chao Li, Wei Zhang. Kudla-Rapoport cycles and derivatives of local densities. J. Amer. Math. Soc. 35 (2022), no. 3 (listing from an institutional repository record; the record's issue date reads 2021; page range not verified). The user brief called this "Li-Zhang Kudla-Rapoport conjecture (Inventiones 2022)": the unitary paper is in JAMS; the Inventiones 228 (2022) paper is the GSpin one (see lizhang2022gspin).
- URL read: https://arxiv.org/abs/1908.01701 (arXiv:1908.01701, version 3) via HTML rendering https://ar5iv.org/abs/1908.01701. Numbering from the arXiv text.

## Abstract (quoted)
"We prove the local Kudla-Rapoport conjecture, which is a precise identity between the arithmetic intersection numbers of special cycles on unitary Rapoport-Zink spaces and the derivatives of local representation densities of hermitian forms. As a first application, we prove the global Kudla-Rapoport conjecture, which relates the arithmetic intersection numbers of special cycles on unitary Shimura varieties and the central derivatives of the Fourier coefficients of incoherent Eisenstein series. Combining previous results of Liu and Garcia-Sankaran, we also prove cases of the arithmetic Siegel-Weil formula in any dimension."

## Theorem 1.2.1 (local Kudla-Rapoport conjecture; quoted)
Setting: $p$ odd, $F_0/\mathbb Q_p$ finite, $F/F_0$ the unramified quadratic extension, $\mathcal N=\mathcal N_n$ the unitary Rapoport-Zink space (hermitian formal $O_F$-modules of signature $(1,n-1)$, supersingular), $\mathbb V$ the nonsplit hermitian space of dimension $n$, $L\subseteq\mathbb V$ an $O_F$-lattice of full rank. $\operatorname{Int}(L)=\chi(\mathcal N,\mathcal O_{\mathcal Z(x_1)}\otimes^{\mathbb L}\cdots\otimes^{\mathbb L}\mathcal O_{\mathcal Z(x_n)})$; $\partial\mathrm{Den}(L)=-\frac{d}{dX}\big|_{X=1}\mathrm{Den}(X,L)$ (the local Siegel series polynomial, with functional equation $\mathrm{Den}(X,L)=(-X)^{\mathrm{val}(L)}\mathrm{Den}(1/X,L)$ and $\mathrm{val}(L)$ odd).
"Theorem 1.2.1 (Theorem 3.4.1, local Kudla-Rapoport conjecture). Let $L\subseteq\mathbb V$ be an $O_F$-lattice of full rank $n$. Then $\operatorname{Int}(L)=\partial\mathrm{Den}(L)$."

## Theorem 1.3.1 (global Kudla-Rapoport conjecture; quoted)
Global setting: $F$ a CM number field with totally real $F_0$; $V$ an $F/F_0$-hermitian space of dimension $n$ of signatures $\{(n-1,1)_{\phi_0},(n,0)_{\phi\ne\phi_0}\}$; Shimura variety $\mathrm{Sh}_K$ of dimension $n-1$ with a regular integral model $\mathcal M_K$ (following Rapoport-Smithling-Zhang); level at inert places the stabiliser of a self-dual or almost self-dual lattice, at ramified places a self-dual lattice stabiliser, at split places a principal congruence subgroup.
"Let $\mathrm{Diff}(T,\mathbb V)$ be the set of places $v$ such that $\mathbb V_v$ does not represent $T$. Let $T\in\mathrm{Herm}_n(F)$ be nonsingular such that $\mathrm{Diff}(T,\mathbb V)=\{v\}$ where $v$ is inert in $F$ and not above 2. Then $\widehat{\deg}_T(\mathsf y,\varphi_K)q^T=c_K\cdot\partial\mathrm{Eis}_T(\mathsf z,\varphi_K)$, where $q^T:=\psi_\infty(\operatorname{tr}T\mathsf z)$, $c_K=\frac{(-1)^n}{\operatorname{vol}(K)}$ ..." ($\partial\mathrm{Eis}_T$ = $T$-th Fourier coefficient of $\frac{d}{ds}\big|_{s=0}E(\mathsf z,s,\varphi_K)$, an incoherent Eisenstein series for which $E(\mathsf z,0,\varphi_K)=0$.)

## Theorem 1.3.2 (arithmetic Siegel-Weil formula; quoted)
"Assume that $F/F_0$ is unramified at all finite places and split at all places above 2. Further assume that $\varphi_K$ is nonsingular (Section 12.3) at two places split in $F$. Then $\widehat{\deg}(\mathsf z,\varphi_K)=c_K\cdot\partial\mathrm{Eis}(\mathsf z,\varphi_K)$. In particular, $\widehat{\deg}(\mathsf z,\varphi_K)$ is a nonholomorphic hermitian modular form of genus $n$." Remark 1.3.3: "The unramifiedness assumption on $F/F_0$ forces $F_0\ne\mathbb Q$."

## Method statements (quoted)
Induction on $n$ using an "uncertainty principle" for Fourier transforms (Proposition 8.1.6) and the Cho-Yamauchi local density formula; "our proof of the local Kudla-Rapoport conjecture does not involve global arguments".

## What it reaches
Central FIRST derivative of Siegel-Eisenstein / incoherent Eisenstein series Fourier coefficients (non-singular $T$, in any genus $n$), equal to arithmetic degrees on integral models. No second derivative.

## Not accessed / not checked
Proofs; journal page range.
