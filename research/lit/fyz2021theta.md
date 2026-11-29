# fyz2021theta -- Feng, Yun, Zhang: Higher theta series for unitary groups over function fields

## Bibliographic data
- Tony Feng, Zhiwei Yun, Wei Zhang. Higher theta series for unitary groups over function fields. arXiv:2110.07001 (version 3). Journal publication not verified; the existing entry in the bibliography records the arXiv comment "to appear in Ann. Sci. Ecole Norm. Sup." (not independently checked).
- URL read: https://arxiv.org/abs/2110.07001 via HTML rendering https://ar5iv.org/abs/2110.07001. Section/theorem numbers only.

## Abstract (quoted)
"In previous work, we defined certain virtual fundamental classes for special cycles on the moduli stack of Hermitian shtukas, and related them to the higher derivatives of non-singular Fourier coefficients of Siegel-Eisenstein series. In the present article, we construct virtual fundamental classes in greater generality, including those expected to relate to the higher derivatives of singular Fourier coefficients. We assemble these classes into "higher" theta series, which we conjecture to be modular. Two types of evidence are presented: structural properties affirming that the cycle classes behave as conjectured under certain natural operations such as intersection products, and verification of modularity in several special situations. One innovation underlying these results is a new approach to special cycles in terms of derived algebraic geometry."

## Setup and Conjecture 1.1 (quoted, Section 1.1)
$X\to\mathbf F_q$ smooth proper geometrically connected curve, $p\ne2$, $\nu:X'\to X$ connected etale double cover; $\operatorname{Sht}^r_{U(n)}$; special cycles $\mathcal Z^r_{\mathcal E}(a)$ for $\mathcal E$ of rank $m$, $1\le m\le n$, $a\in\mathcal A_{\mathcal E}(k)$ Hermitian maps. A virtual fundamental class $[\mathcal Z^r_{\mathcal E}(a)]\in\operatorname{Ch}_{r(n-m)}(\mathcal Z^r_{\mathcal E}(a))$ is constructed for every $a$ (singular or not). Generating function on $U(2m)(\mathbb A)$ (quoted):
"$\widetilde{Z}^{r}_{m}(\mathcal{G},\mathcal{E})=\chi(\det\mathcal{E})q^{n(\deg\mathcal{E}-\deg\omega_{X})/2}\sum_{a\in\mathcal{A}_{\mathcal{E}}(k)}\psi_{0}(\langle{e_{\mathcal{G},\mathcal{E}},a}\rangle)\zeta_{*}[\mathcal{Z}^{r}_{\mathcal{E}}(a)]$ (1.1)", valued in $\operatorname{Ch}_{r(n-m)}(\operatorname{Sht}^r_{U(n)})$, left $P_m(F)$-invariant and right $K$-invariant.
"Conjecture 1.1 (Modularity conjecture). The function $\widetilde{Z}^{r}_{m}$ descends to a function [on $U(2m)(F)\backslash U(2m)(\mathbb A)/K$], i.e., $\widetilde{Z}^{r}_{m}$ is left $U(2m)(F)$-invariant. In other words, the class $\widetilde{Z}^{r}_{m}(\mathcal{G},\mathcal{E})\in\operatorname{Ch}_{r(n-m)}(\operatorname{Sht}^{r}_{U(n)})$ should depend only on the Hermitian bundle $\mathcal{G}$ and not on its Lagrangian sub-bundle $\mathcal{E}$." (Cited in later papers as [FYZ21b, Conjecture 4.15], the similitude version.)
"When $r=0$ ... we obtain the classical theta function and the modularity conjecture essentially follows from the Poisson summation formula."

## Results (quoted)
- Theorem 1.3 (linear invariance, = Theorem 7.1): for $\mathcal E\approx\mathcal E_1\oplus\dots\oplus\mathcal E_j$ and $a_i\in\mathcal A_{\mathcal E_i}(k)$, the intersection product $[\mathcal Z^r_{\mathcal E_1}(a_1)]\cdot\ldots\cdot[\mathcal Z^r_{\mathcal E_j}(a_j)]$ in $\operatorname{Sht}^r_{U(n)}$ "coincides with the sum of $[\mathcal{Z}_{\mathcal{E}}^{r}(a)]$ over all $a\colon\mathcal{E}\rightarrow\sigma^{*}\mathcal{E}^{\vee}$ satisfying the condition that the composition $\mathcal{E}_{i}\rightarrow\mathcal{E}\xrightarrow{a}\sigma^{*}\mathcal{E}^{\vee}\rightarrow\sigma^{*}\mathcal{E}_{i}^{\vee}$ is $a_{i}$ for each $1\leq i\leq j$." Quoted: "our proof relies on the derived algebraic geometry interpretation of the special cycle classes and we do not know a proof without derived methods."
- Theorem 1.4: "The modularity conjecture holds when $n=m=1$." (degrees are higher derivatives of a normalised Eisenstein series; singular term = Chern class of a tautological bundle; analogous number-field results for $r=1$ attributed to Kudla-Rapoport-Yang).
- Theorem 1.5: for any $n$ and a degree-$n$ cover $Y\to X$ with CM cycle $\Theta_*[\operatorname{Sht}^r_{U(1)_Y}]$, the function $g\mapsto\langle\widetilde Z^r_{m=1}(g),\Theta_*[\operatorname{Sht}^r_{U(1)_Y}]\rangle$ on $U(2)(\mathbb A)$ "is left invariant under $U(2)(F)$"; identified with the $r$-th derivative of an explicit Eisenstein series. Limited to corank $m=1$.
- Theorem 9.5: refinement of fyz2021: the non-singular classes restricted to each of the two open-closed substacks of $\operatorname{Sht}^r_{U(n)}$ have equal degree.

## Statements on number fields (quoted)
- "A novel feature of the function field version is that cycle classes can be defined for each non-negative integer $r$ , and related to the $r^{\mathrm{th}}$ derivative of the Fourier coefficients of Siegel-Eisenstein series, whereas only the cases $r=0$ and $r=1$ seem to be witnessed over number fields (at least for the time being)."
- "the definition of the singular terms, and therefore also the full arithmetic theta series, remains open (except in some lower dimensional case, see [KRY06])" (number field case, at the time of writing).
- "the methods we use to construct the derived special cycles do not have an obvious analogue in the number field situation."

## Not accessed / not checked
Journal status; proofs; Sections 9-11 beyond the statements above.
