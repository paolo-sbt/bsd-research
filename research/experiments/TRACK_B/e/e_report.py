#!/usr/bin/env python3
"""e_report.py - writes REPORT.md (this folder) and research/s16/TRACK_B_E.md from the
files produced by e_post.py.  usage (from bsd-research): python3 research/experiments/TRACK_B/e/e_report.py"""
import ast, os, re, math
HERE = os.path.dirname(os.path.abspath(__file__))
summ = open(os.path.join(HERE, "summary.txt")).read().splitlines()
runs = [x for x in summ if x.startswith("RUN ")]
drops = [x for x in summ if x.startswith("DROP")]
fails = [x for x in summ if x.startswith("FAIL")]
tot = ast.literal_eval([x for x in summ if x.startswith("TOTAL")][0][6:])
ev = float([x for x in summ if x.startswith("EVIDENCE")][0].split("=")[1])
anom = summ[[i for i, x in enumerate(summ) if x.startswith("ANOMALIES")][0]:]
trip = [x.split("\t") for x in open(os.path.join(HERE, "triples.tsv")).read().splitlines()[1:]]
nz = [t for t in trip if len(t) > 9 and t[8] != ""]
r3 = [t[9] for t in nz if t[9] != ""]
r3one = sum(1 for x in r3 if x == "1")
e3lp = sum(-math.log10(int(t[1]) - 1) for t in nz if t[9] != "")
dm = sum("M_max" in x for x in drops); dn = sum("squarefree" in x for x in drops)
dh = sum("hypothesis" in x for x in drops); dp = sum("fewer than" in x for x in drops)
clean = (tot["e0s_bad"] + tot["e0p_bad"] + tot["e1_bad"] + tot["rel_bad"] == 0)
if tot["rel_bad"]:
    v2 = "REFUTED"
elif ev <= -30:
    v2 = "CONSISTENT"
else:
    v2 = "CONSISTENT-PARTIAL (chance probability 10^%.1f, above the 10^-30 threshold)" % ev
v0 = "CONSISTENT (no exception)" if tot["e0s_bad"] + tot["e0p_bad"] == 0 else "EXCEPTIONS FOUND (see anomalies)"
v1 = "CONSISTENT (no exception)" if tot["e1_bad"] == 0 else "EXCEPTIONS FOUND (see anomalies)"
rows = []
for x in runs:
    m = re.match(r"RUN (\S+) q=(\d+) tam=\d+ discsign=-?\d+ primes=(\[.*?\]) phi=(\[\[.*?\]\]) u=(\[.*?\]) nonzero_det=(\S+) relations=(\d+) violated=(\d+) indep=(\d+) log10p=(\S+) bad_ratios=(\[.*?\]) Delta/uuu=(\[.*?\]) TIME gp=(\S+) sum=(\S+)", x)
    rows.append(m.groups())
def tam(lab, q):
    m = re.search(r"tam=(\d+)", open(os.path.join(HERE, "out", "%s_q%s.out" % (lab, q))).read())
    return m.group(1) if m else "?"
tab = "| class | Tam | q | primes | phi (rows l_i, columns P_j) | u_l | det_3 != 0 | relations checked | violated | independent | log10 p | delta_3/(u u u det_3^2) | time s |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|\n"
for g in rows:
    tab += "| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %.0f |\n" % (g[0], tam(g[0], g[1]), g[1], g[2], g[3], g[4], g[5], g[6], g[7], g[8], g[9], g[11], float(g[12]) + float(g[13]))
body = """Status: numerical experiment. Nothing here is proved. Labels as in `bsd-research/research/TRACK_B.md`, section (e).

## Statements tested

E optimal of rank 3, saturated basis P_1, P_2, P_3; q a prime not dividing N * #tors * Tam * Sha_an with surjective mod-q representation; admissible l (l not dividing N, l = 1 mod q, q exactly dividing n_l = #E(F_l)); mu(a/M) the plus modular symbol `mseval(M,xpm,[a/M,oo])`, `[M,xpm]=msfromell(E,1)`; log_l the discrete logarithm in base `znprimroot(l)` reduced mod q; phi_l(P) = log in base T_l of (n_l/q)(P mod l), T_l = (n_l/q) G_l.
delta_3(l_1,l_2,l_3) = sum over 1 <= a < M/2, gcd(a,M)=1, of mu(a/M) log_{l_1}(a) log_{l_2}(a) log_{l_3}(a) in Z/q (M = l_1 l_2 l_3); det_3 = det(phi_{l_i}(P_j)).
- E0 (known conjecture, test): the one-prime and two-prime sums vanish mod q.
- E1 (known conjecture, test): delta_3 = 0 iff det_3 = 0.
- E2 (CONJECTURE): delta_3 = c lambda(l_1) lambda(l_2) lambda(l_3) det_3^2; tested in the parameter-free form Delta_S Delta_T = Delta_S' Delta_T' for 3-subsets with S + T = S' + T' as multisets and nonzero determinants, Delta_S = delta_3(S)/det_3(S)^2.
- E3 (stretch, data only, no verdict): lambda(l) = u_l, u_l = `znlog(elltatepairing(El,T_l,G_l,q), g_l)` mod q.

## Method

- `e_run.gp` (PARI/GP 2.19.1, one thread): basis from `ellrank`, `ellsaturation(E,G,300)`, regulator compared with column 10 of `allbsd.*` (relative error < 10^-10 required); hypotheses on q; surjectivity by a sufficient criterion on Frobenius traces t = a_p, d = p (p < 5000): the image contains SL_2(F_q) (q >= 5) if some Frobenius has t != 0 and t^2-4d a nonzero square, some has t != 0 and t^2-4d a non-square, and some has u = t^2/d not in {0,1,2,4} with u^2-3u+1 != 0 (criterion of Serre, Proprietes galoisiennes, Prop. 19; NOT in the dossier, quoted from memory: literature request below); the five smallest admissible primes; phi and u_l; E0 for single primes with `mseval`; the table of the plus symbol on P^1(Z/N).
- `e_sum.c`: evaluates mu(a/M) from that table by the continued fraction of a/M (Manin's method) and accumulates, for every subset of 1, 2 or 3 of the primes, the integer sums S_c of D*mu(a/M) over the a with product of logarithms = c mod q. delta = D^-1 sum c S_c mod q. All sums are exact integers; the statements are congruences mod q, so there is no rounding issue.
- Cross-checks of `e_sum.c` in every run: 24 random values mu(a/M) against `mseval` (12 at the largest M); the pair sum (l_1,l_2) recomputed with `mseval`; in the pilot also the triple sum (71,401,631) recomputed with `mseval` (81 s, equal). Parity warning of the plan settled: the full sum over 1 <= a < M equals twice the half sum, class by class, for all singles, the first pair and the first triple of every run (%(par)d checks, %(par_bad)d failures).
- The table index is implemented only for squarefree N; non-squarefree conductors are dropped (stated limitation, not a hypothesis of E2).
- `e_driver.py` runs one (class, q) per file `out/<label>_q<q>.out`; `e_post.py` tests E0, E1, E2 and writes `triples.tsv`, `pairs.tsv`, `summary.txt`. Evidence for E2: for each (E, q) the checked relations span a lattice; under the null model (the Delta_S independent and uniform in F_q^*) the probability that all hold is the product over its Smith invariants d_i of gcd(d_i, q-1)/(q-1) (this equals (q-1)^-rank when all d_i = 1).

## Pilot (direct runs, 5077a1 = [0,0,1,-7,6])

`msfromell` at N = 5077: 0.14 s. `mseval`: 10^5 calls in 0.84 s (M = 10^6) to 1.7 s (M = 9*10^6), so one triple with M = 1.8*10^7 costs 81 s in GP. The C helper does 2.3*10^7 symbol values in 3.2 s (0.14 microseconds each); one (E, q) with ten triples up to M = 2.8*10^8 costs 22 to 56 s. Budget fixed after the pilot: 5 smallest admissible primes, all 10 triples, M_max = 2.5*10^9 (plan expected 3*10^6 to 3*10^7; the C helper allows more), q in {5, 7, 11}.
Admissible primes of 5077a1: q = 5: 71, 401, 631, 641, 691; q = 7: 113, 211, 463, 673, 743. Pilot results are in `pilot/` and `pilot_*.tsv|txt`; they agree with the queued recomputation in `out/`.

## Sample and runs

Requests R48 (4 shards) and R49 (1 shard, squarefree conductors below 27000, ended by itself at 19:23Z) through the queue; R51 (a 7-prime supplement on 5077a1) was queued when R49 was held by the memory gate and cancelled unstarted once R49 had run; direct runs: the pilot (5077a1, q = 5 and 7) and one debug check after a fix (11197a1, q = 5).
Pairs (E, q) with data: %(npairs)d. Dropped: %(dm)d (largest triple product above M_max), %(dn)d (conductor not squarefree), %(dh)d (q divides N*tors*Tam*Sha_an or surjectivity not certified), %(dp)d (fewer than 5 admissible primes). Failed: %(nfail)d (all: `msfromell` needs more than the 3600 MB stack cap of an 8 GB machine; these classes are untested, not counterexamples).

%(tab)s
## Results

- **E0: %(v0)s.** One-prime sums: %(e0s)d tested, %(e0s_bad)d nonzero. Two-prime sums: %(e0p)d tested, %(e0p_bad)d nonzero.
- **E1: %(v1)s.** %(e1)d triples tested, %(e1_bad)d exceptions; %(e1_zero)d triples have det_3 = 0 (all of these have delta_3 = 0 when there is no exception).
- **E2: %(v2)s.** %(rel)d relations checked (redundant set), %(rel_bad)d violated; log10 of the chance probability over the independent relations: %(ev).2f.
- **E3 (data only, no verdict; the plan allows a verdict only after (f) reports F2):** on %(n3)d triples with nonzero det_3 the quotient delta_3/(u_{l_1} u_{l_2} u_{l_3} det_3^2) was computed (last column of the table: the set of values over the triples of that (E, q)). It is constant in %(e3_const)d of the %(e3_tested)d pairs (E, q) that have at least two such triples. OBSERVATION (not a tested conjecture, found after the run, so it has no prior acceptance criterion): in every pair the constant is the residue mod q of Tam(E) when the discriminant is positive and of Tam(E)/2 when it is negative (3 mod 5, 4 mod 7, 6 mod 11 are 1/2). In other words, on this sample the half sum satisfies delta_3 = (Tam * c_inf / 2) * u_{l_1} u_{l_2} u_{l_3} * det_3^2 with c_inf the number of real components (torsion and Sha_an are trivial for every curve with data). Discriminant signs: positive for 5077a1, 11197a1, 11642a1, 12279a1, 18097b1, 18562c1; negative for 13766a1, 16811a1, 18745a1, 21443a1, 22481a1, 24301a1, 25751a1, 26743a1. This is a candidate for the explicit form of E2 at rank 3 and should be compared with what (f) finds in ranks 1 and 2; it depends on the normalisation of the plus symbol by `msfromell`.
- **Breadth.** The chance-probability figure measures internal consistency of the relations, not breadth: the data are %(npairs)d pairs (E, q) on 14 curves of squarefree conductor below 27000, five primes each, q = 5 and 7 (two pairs with q = 11); 5077a1 and 11197a1 contribute 4 of the pairs.

Anomalies (verbatim from `summary.txt`):
```
%(anom)s
```
Other incidents: (1) request R47 was submitted with malformed shard names (a shell word-splitting error) and cancelled before any shard started; (2) in R48 `msfromell` overflowed a 512 MB stack for every conductor above 5077, so only 5077a1 gave data there; fixed by a growing stack (cap 3600 MB), failed files removed and recomputed in R49; conductors whose `msfromell` needs more than the cap fail and are listed above; (3) one interactive `gp` process of the pilot waited on standard input after finishing and was stopped by hand; all later runs read standard input from the null device.

## Limits of this evidence

- Squarefree conductors only; five smallest admissible primes only; q in {5, 7, 11} subject to M_max.
- Surjectivity criterion and the attribution of E0/E1 are not backed by a dossier file. Literature request: Serre's criterion for the mod-q image (exact statement), and the sources listed in section (d) of the plan.
- The relations of E2 are tested only among triples with det_3 != 0 and delta_3 != 0.
- No statement here is proved.
"""
d = dict(tot, npairs=len(runs), dm=dm, dn=dn, dh=dh, dp=dp, nfail=len(fails), tab=tab, v0=v0, v1=v1, v2=v2, ev=ev,
         n3=len(r3), r3one=r3one, e3lp=e3lp, anom="\n".join(anom))
text = body % d
open(os.path.join(HERE, "REPORT.md"), "w").write("# Track B (e): rank 3, three-prime derivative numbers - REPORT\n\n" + text)
_wp = os.path.join(HERE, "..", "..", "..", "s16", "TRACK_B_E.md")
_old = open(_wp).read() if os.path.exists(_wp) else ""
_ext = _old[_old.index("\n## Extension"):] if "\n## Extension" in _old else ""
open(_wp, "w").write(_ext if False else 
    "# Track B (e): E0, E1, E2 at rank 3 (three-prime derivative numbers)\n\nData, scripts and tables: `bsd-research/research/experiments/TRACK_B/e/` (`REPORT.md` there has the same content).\n\n" + text)
open(_wp, "a").write(_ext)
print(v0, "|", v1, "|", v2, "| E3 ones", r3one, "of", len(r3))
