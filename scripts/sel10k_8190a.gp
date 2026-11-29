\\ sel10k_8190a.gp -- class 8190a for BSD.R01.FORM.P2.SEL10K (PARI/GP 2.19.1).
\\ In the run of scripts/sel10k_2part.py both curves 8190a1 and 8190a2 stopped
\\ in s2_twist ("no twist"): no admissible D with -2000 <= D <= -7 has
\\ L(E^D,1) != 0. This file reruns s2_curve unchanged except that the twist
\\ search bound Dmax is raised from 2000 to 5000; every check of s2_curve and
\\ s2_twist is kept. Run from bsd-research:
\\   gp -q -s 1000M scripts/sel10k_8190a.gp > data/sel10k/sel10k_8190a.out.part
\\ then rename the output to data/sel10k/sel10k_8190a.out.
default(nbthreads, 1);
default(realprecision, 38);
read("scripts/sel10k_2part.gp");
s2_twist_2000 = s2_twist;
s2_twist(E, N, M0, g, dig, Dmax) = s2_twist_2000(E, N, M0, g, dig, 5000);
{
  my(avec = [1, -1, 0, 30, 0], t0 = getabstime(), res);
  print("curve 8190a1 ", avec, " r_an 1");
  res = s2_curve(avec, 1);
  for (i = 1, #res, print(res[i][1], " = ", res[i][2]));
  print("gp_version = ", version());
  print("wall_ms = ", getabstime() - t0);
}
quit;
