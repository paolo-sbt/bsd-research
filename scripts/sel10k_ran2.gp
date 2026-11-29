\\ sel10k_ran2.gp -- out-of-scope classes for BSD.R01.FORM.P2.SEL10K (PARI/GP 2.19.1).
\\ (a) The 38 classes with 5000 <= N < 10000, root number +1 and r_an = 2 in
\\ data/bsd_verification.csv for which data/modsym_classes.csv has no exact value
\\ (msfromell stack overflow): for curve 1 of the class, Lemma R0 of the draft gives
\\ V := M0*g*L(E,1)/Omega_1 in Z; |V| < 10^-20 at two precisions gives V = 0, so
\\ L(E,1) = 0 and, the root number being +1, r_an(E) >= 2.
\\ (b) 5077a1: three points whose F_2-span meets 2E(Q) only in 0 (E(Q)_tors = 0),
\\ so rank E(Q) >= 3.
\\ Run from bsd-research:
\\   gp -q -s 1000M scripts/sel10k_ran2.gp > data/sel10k/sel10k_ran2.out.part
\\ then rename the output to data/sel10k/sel10k_ran2.out.
default(nbthreads, 1);
default(realprecision, 38);
read("scripts/sel10k_2part.gp");
r2_V(avec, M0, g, d) =
{ localprec(d); my(E = ellinit(avec)); lfun(E, 1) * M0 * g / s2_periods(E)[1]; }
{
  my(L = [["8160c1",[0, -1, 0, -2830, 58900]],["8370d1",[1, -1, 0, -2175, 38861]],["8490d1",[1, 1, 0, -42, 144]],["8520f1",[0, -1, 0, -145, 757]],["8526d1",[1, 1, 0, 24, 624]],["8568d1",[0, 0, 0, -804, 8836]],["8694b1",[1, -1, 0, -36, 76]],["8904a1",[0, -1, 0, 23, 301]],["8946b1",[1, -1, 0, 9, -7]],["8946l1",[1, -1, 0, -441, 9261]],["8976f1",[0, -1, 0, -184, 1024]],["8988d1",[0, 1, 0, -82, 161]],["9048n1",[0, 1, 0, -7779, -259434]],["9072j1",[0, 0, 0, -171, 954]],["9156b1",[0, -1, 0, -29, 54]],["9198j1",[1, -1, 1, -767, 7975]],["9306a1",[1, -1, 0, 147, -2395]],["9372b1",[0, -1, 0, -2197, 39601]],["9504d1",[0, 0, 0, -12, 160]],["9520c1",[0, 0, 0, -1867, 35674]],["9520l1",[0, -1, 0, -680, 25072]],["9594e1",[1, -1, 0, -21, 41]],["9594j1",[1, -1, 0, -585, -563]],["9798a1",[1, 1, 0, -90896, 11463936]],["9798k1",[1, 0, 0, -610, 4676]],["9800h1",[0, -1, 0, -3033, 65437]],["9864c1",[0, 0, 0, 21, 86]],["9876b1",[0, 1, 0, -70, 209]],["9882e1",[1, -1, 0, -1032, 13022]],["9882i1",[1, -1, 1, -47, 55]],["9888d1",[0, 1, 0, -3457, 78191]],["9888j1",[0, 1, 0, -17, 159]],["9936bb1",[0, 0, 0, -219, 1226]],["9936bw1",[0, 0, 0, -1899, -31846]],["9936f1",[0, 0, 0, -243, 1026]],["9942d1",[1, 0, 1, -197, -484]],["9942e1",[1, 0, 1, -27, -26]],["9978a1",[1, 1, 0, -536, 4560]]], ok = 1, t0 = getabstime());
  for (i = 1, #L,
    my(lab = L[i][1], avec = L[i][2], E = ellinit(avec), gr = ellglobalred(E), N, w,
       J, M0, g, v1, v2, good);
    N = gr[1]; w = ellrootno(E);
    J = ellisomat(E); M0 = lcm(Vec(J[2][, 1])); g = s2_gcd_card(E, N, 20);
    v1 = r2_V(avec, M0, g, 38); v2 = r2_V(avec, M0, g, 58);
    good = (gr[2] == [1, 0, 0, 0] && w == 1 && abs(v1) < 10^(-20) && abs(v2) < 10^(-20));
    if (!good, ok = 0);
    printf("%s N=%d root=%d M0=%d g=%d |V|38=%.3e |V|58=%.3e L1_zero=%d\n",
           lab, N, w, M0, g, abs(v1), abs(v2), good));
  print("part_a_all_zero = ", ok);
  my(E = ellinit([0, 0, 1, -7, 6]), P = [[0, 2], [1, 0], [2, 0]], ok3 = 1);
  print("5077a1 conductor = ", ellglobalred(E)[1], " minimal = ", ellglobalred(E)[2] == [1,0,0,0],
        " root = ", ellrootno(E), " torsion = ", elltors(E)[1]);
  for (k = 1, #P, if (!ellisoncurve(E, P[k]), ok3 = 0));
  forvec (e = vector(3, k, [0, 1]), if (e == [0, 0, 0], next);
    my(Q = [0]); for (k = 1, 3, if (e[k], Q = elladd(E, Q, P[k])));
    my(dv = (Q == [0]) || ellisdivisible(E, Q, 2));
    print("  combination ", e, " in 2E(Q): ", dv); if (dv, ok3 = 0));
  print("part_b_rank_ge_3 = ", ok3);
  print("gp_version = ", version());
  print("wall_ms = ", getabstime() - t0);
}
quit;
