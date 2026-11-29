#!/usr/bin/env python3
"""d3_explore.py -- exploratory (no verdict): does the Tate self-pairing normalise lambda(l)?

For every tested (class, q) and every pair with nonzero determinant put
  c_ij(a,b) = Delta_ij / (lam_i lam_j),  lam_i = t_i * (n_l/q)^(-a) * ((l-1)/q)^(-b)  (l = l_i),
where t_i = t(T_{l_i}) is the logarithm (base g_l, modulo q) of the Tate self-pairing of the
generator T_l used for phi_l.  Every c_ij(a,b) is independent of the choices of T_l and g_l.
The script tabulates, for -2 <= a, b <= 2, how often c_ij(a,b) is constant inside an item and
which constant it is, relative to Sha*Tam/tors^2 mod q.  Run from the bsd-research directory.
"""
import ast, glob, sys, json, collections

def main():
    files = sorted(glob.glob("data/s16_b_d/out_*.txt")) if len(sys.argv) < 2 else sys.argv[1:]
    inv = {}
    for line in open("data/s16_b_d/input_rank2_N1e4.txt"):
        v = ast.literal_eval(line.strip())
        a1, a2, a3, a4, a6 = v[2]
        b2 = a1 * a1 + 4 * a2; b4 = 2 * a4 + a1 * a3; b6 = a3 * a3 + 4 * a6
        b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
        disc = -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
        inv[(v[0], v[1])] = (v[3], v[4], v[6], 2 if disc > 0 else 1)   # torsion, Tamagawa product, analytic Sha, real components
    exps = [(a, b) for a in range(-2, 3) for b in range(-2, 3)]
    stat = {e: collections.Counter() for e in exps}
    ratio = {e: collections.Counter() for e in exps}
    for fn in files:
        for line in open(fn):
            if not line.startswith("R|"): continue
            f = line.rstrip("\n").split("|")
            if f[4] != "ok" or f[5] != "": continue
            kv = dict(x.split("=", 1) for x in f[10:] if "=" in x)
            if "ncof" not in kv: continue
            N, cls, q = int(f[1]), f[2], int(f[3])
            t = ast.literal_eval(kv["tate"]); m = ast.literal_eval(kv["ncof"]); e = ast.literal_eval(kv["lcof"])
            pairs = ast.literal_eval(f[9])
            tors, tam, sha, comp = inv[(N, cls)]
            bsd = sha * tam * pow(tors * tors, -1, q) % q
            for (a, b) in exps:
                if any(x <= 0 for x in t) or (b != 0 and any(x == 0 for x in e)):
                    stat[(a, b)]["unusable"] += 1; continue
                lam = [pow(t[i], -1, q) * pow(m[i], a % (q - 1), q) * pow(e[i], b % (q - 1), q) % q for i in range(len(t))]
                vals = [dl * pow(dt * dt, -1, q) * lam[i - 1] * lam[j - 1] % q for (i, j, dl, dt) in pairs if dt and dl]
                if len(vals) < 2: stat[(a, b)]["too_few_pairs"] += 1; continue
                if len(set(vals)) == 1:
                    stat[(a, b)]["constant"] += 1
                    r0 = vals[0] * pow(bsd, -1, q) % q
                    name = {q - 1: '-1', (q - 1) * pow(2, -1, q) % q: '-1/2', 1: '+1', pow(2, -1, q): '+1/2', q - 2: '-2', 2: '+2'}.get(r0, str(r0))
                    ratio[(a, b)][(q, comp, name)] += 1
                else:
                    stat[(a, b)]["not_constant"] += 1
    res = {}
    for (a, b) in exps:
        st = stat[(a, b)]
        res["%d,%d" % (a, b)] = dict(stat=dict(st), c_over_bsd={"q=%d,components=%d,c/bsd=%s" % k: v for k, v in sorted(ratio[(a, b)].items())})
        if st["constant"] and st["constant"] >= 0.5 * (st["constant"] + st["not_constant"]):
            print("lambda = t^-1 * (n_l/q)^%d * ((l-1)/q)^%d :" % (a, b), dict(st), res["%d,%d" % (a, b)]["c_over_bsd"])
    print("best:", sorted(((stat[e]["constant"], stat[e]["not_constant"], e) for e in exps), reverse=True)[:4])
    json.dump(res, open("data/s16_b_d/d3_explore.json", "w"), indent=1)

if __name__ == "__main__":
    main()
