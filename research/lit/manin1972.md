# manin1972 -- Yu. I. Manin, Parabolic points and zeta-functions of modular curves

## Bibliographic data and access
- Yu. I. Manin, "Parabolic points and zeta-functions of modular curves", Izv. Akad. Nauk SSSR Ser. Mat. 36 (1972), no. 1; English translation Math. USSR Izvestija 6 (1972), no. 1, 19-64 (the translation's printed pages are used below). DOI 10.1070/IM1972v006n01ABEH001867.
- READ: the translation as an open scan from the Math-Net.Ru portal, copy hosted on an academic web page (47-page PDF); the statements below were read from page images of printed pp. 33, 34, 35 (the PDF text layer is corrupted for formulas). Printed page numbers as in the translation.

## Setting (p. 33)
- N fixed. {alpha, beta}_N denotes the class in H_1(X_N(C), R) defined in Section 1.2 (Section 1.2 not transcribed here). "{a+m, b+n}_N = {a, b}_N for all m, n in Z" because the parabolic element ((1,1),(0,1)) belongs to Gamma_0(N) (by Proposition 1.4).
- Section 3.1 (pp. 32-33): Hecke operators T_m on functions on the upper half-plane H with period 1, with relations T_m T_n = T_{mn} for (m,n)=1 and T_p T_{p^r} = T_{p^{r+1}} + p T_{p^{r-1}}. A function Phi(z) on H is a G-parabolic form if there is a differential of the first kind omega on X_G(C) with phi^*(omega) = Phi(z) dz, phi: H -> X_G(C) the canonical projection (p. 33).
- 3.2 Proposition (p. 33): "If (m, N) = 1, then T_m takes the space of Gamma_0(N)-parabolic forms P_N into itself."

## 3.3 Theorem (p. 33), as printed
"Let the Gamma_0(N)-parabolic form Phi = phi^*(omega)/dz be an eigenfunction for the Hecke operator T_m, (m, N) = 1: Phi | T_m = c_m Phi. Then
 (sum_{d | m} d - c_m) * integral_0^{i infinity} Phi dz  =  sum_{d | m} sum_{b mod d} integral_{ {0, b/d} } omega.   (20)"
Comment (p. 33): "Since (m, N) = 1, we have b/d in Gamma_0(N)(0) for all d | m by Proposition 2.2. Hence {0, b/d} in H_1(X_N(C), Z), so that the right side of (20) consists of integral linear combinations of the fundamental periods of the differential omega with respect to some integral homology basis."
Proof (3.4, p. 34): the formula integral_alpha^beta (Phi|g) dz = integral_{g(alpha)}^{g(beta)} Phi(z) dz and the action (21) of the Hecke operators, "closing the path of integration"; for m = prime l, sum_{d|l} d = 1 + l.

## 3.5 Theorem (pp. 34-35), as printed
"Under the conditions of Theorem 3.3, let alpha in Q. Then
 (sum_{d | m} d - c_m) * integral_alpha^{i infinity} Phi dz = sum_{d | m} sum_{b mod d} integral_{ {alpha, m alpha/d^2 + b/d}_N } omega.   (22)
For every N there exist infinitely many values of m, (m, N) = 1, such that {alpha, m alpha/d^2 + b/d}_N in H_1(X_N(C), Z) for all b. Hence if Phi is an eigenfunction for all the Hecke operators T_m, (m, N) = 1, then m can be chosen so that the right side of (22) contains the periods of omega over integral homology classes."
Proof (p. 35), second assertion: put alpha = u/(v delta) with delta | N, (u, v delta) = (v, N delta^{-1}) = 1 and take for m "any prime number l with the conditions l does not divide N and l = 1 mod (delta, N delta^{-1})". Then d = 1 or l, and integrality of {alpha, l alpha/d^2 + b/d} is checked via Section 1.3 c) and Proposition 2.2. "We note that all l not dividing N are suitable for square-free N, and that all l = 1 mod N."
Corollary 3.6 (p. 35) and Special case 3.7 a) follow (rational Hecke eigenvalues => arguments of parabolic points are rational combinations of fundamental periods); 3.7 b) (p. 36) not transcribed (it uses the maximal period t of a point of finite order in X(Q) and a generator y_+ of the real classes).

## Use for BSD.R01.FORM.RAT1 Lemma 3 (p prime, p = 1 mod N, r in Q: #Etilde(F_p) I(r) in c^{-1} Lambda)
- Matches: take m = l = p, T_p eigenvalue c_p = a_p; sum_{d|p} d - a_p = p + 1 - a_p = #Etilde(F_p) for p not dividing N. Theorem 3.5 then gives (p+1-a_p) times the integral of Phi from alpha to i infinity as a sum of periods of omega over integral classes, for every alpha in Q, for primes l with l not dividing N and l = 1 mod (delta, N/delta) (in particular p = 1 mod N).
- Differences to check in the lemma: Manin's omega is a first-kind differential on X_N, the lemma's Lambda is the period lattice of the Neron differential of E; passing between them involves the Manin constant c, which Manin's Theorem 3.5 does not mention (the factor c^{-1} in the lemma is not in the text read). Manin's statement is for T_m-eigenfunctions Phi (here a newform with rational eigenvalue a_p) and uses the class notation of his Section 1.2.
- Cremona's book (cremona1997.md, Section 2.8) gives the same argument for alpha = 0 only.
