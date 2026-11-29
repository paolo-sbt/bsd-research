# skinner2016 -- C. Skinner, multiplicative reduction

## Bibliographic data
- Christopher Skinner. Multiplicative reduction and the cyclotomic main conjecture for GL_2. Pacific J. Math. 283 (2016), no. 1, 171-200. arXiv:1407.1093v1 (4 Jul 2014), text read (Introduction, Theorems A, B, C). Theorem numbers are v1's.

## Theorem A (exact)
"Let p >= 3 be a prime. Let f in S_k(Gamma_0(N)) be a newform and L, O as above (L finite over Q_p containing the Hecke field, O its integers) and suppose f is ordinary at p with respect to L. If (i) k = 2 mod p-1; (ii) the reduction rhobar_f of rho_f: G_Q -> Aut_O(T_f) modulo the maximal ideal of O is irreducible; (iii) there exists a prime q != p such that q || N and rhobar_f is ramified at q, then Ch_{Q_infty,L}(f) = (L_f) in Lambda_O. That is, the Iwasawa-Greenberg Main Conjecture is true." (For p not dividing N this is Theorem 1 of Skinner-Urban; for p | N the ordinary hypothesis forces p || N and k = 2.)

## Theorem B (exact, weight 2 newform with p-adic Selmer group)
Under (i) rhobar_f irreducible, (ii) a prime q != p with q || N and rhobar_f ramified at q, (iii) if p | N and a_p = 1, the L-invariant L(V_f) in L is nonzero: #O/(L^alg(f,1)) = #Sel_L(f) * prod_l c_l(T_f), L^alg(f,1) = L(f,1)/Omega^+_f. In particular if L(f,1) = 0 then Sel_L(f) has O-corank at least one. (L-invariant is nonzero for f attached to an elliptic curve, per the paper.)

## Theorem C (exact, elliptic curves)
"Let E be an elliptic curve over Q with good ordinary or multiplicative reduction at a prime p >= 3. Suppose that (i) E[p] is an irreducible Gal(Qbar/Q)-representation; (ii) there exists a prime q != p at which E has multiplicative reduction and E[p] is ramified. If L(E,1) != 0 then |L(E,1)/Omega_E|_p^{-1} = |#Sha(E) prod_l c_l(E)|_p^{-1}; and if L(E,1) = 0 then Sel_{p^infty}(E) has Z_p-corank at least one." Omega_E = Neron period, c_l = Tamagawa numbers. [The text layer of the displayed formula lost parts; the statement is the p-part of the BSD formula in rank 0.]
- Note: no surjectivity hypothesis in Theorem C (compare Skinner-Urban Theorem 2(a)); the proof removes it as explained in Section 2.5 of the paper.

## Checkable conditions on (E,p), rank 0
p >= 3; p good ordinary or multiplicative (so p could divide N exactly, N having p || N); E[p] irreducible; some prime q != p of multiplicative reduction with rhobar_{E,p} ramified at q. This is JSW Theorem 7.2.1(ii) in disguise (good ordinary or multiplicative).

## Not accessed
- Journal version text and numbering; Section 2.5 (details of removing SL_2) not read in full.
