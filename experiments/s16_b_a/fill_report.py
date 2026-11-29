#!/usr/bin/env python3
"""fill_report.py: (re)writes the tier-1 paragraph and the verdict of research/s16/TRACK_B_A.md from
data/s16_b_a/summary.json.  Run from bsd-research, after
    python3 experiments/s16_b_a/analyse.py data/s16_b_a/raw/r_*.txt --write"""
import json, glob, re
d = json.load(open("data/s16_b_a/summary.json")); c = d["counts"]
g = lambda k: c.get(k, 0)
blocks = sorted(glob.glob("data/s16_b_a/raw/r_*.txt"))
txt = {b: open(b).read() for b in blocks}
done = [b for b in blocks if "\nEND|" in "\n" + txt[b]]
xbad = sum(t.count("XBAD|") for t in txt.values())
los = sorted(int(re.search(r"r_(\d+)\.txt", b).group(1)) for b in done)
ranges = []
for lo in los:
    if ranges and ranges[-1][1] == lo: ranges[-1][1] = lo + 200
    else: ranges.append([lo, lo + 200])
rtxt = ", ".join("%d <= N < %d" % (a, b) for a, b in ranges)
complete = len(done) == 50
cur = d["curves"]; bad = {k: v for k, v in cur.items() if k not in ("ok", "otherline")}
bm = d["by_modulus"]
def lab(k):
    q, e = k[1:].split("^"); return int(q), int(e)
tab = "\n".join("| %d | %d | %d | %d | %d |" % (lab(k)[0] ** lab(k)[1], v.get("tested", 0), v.get("rhs_nonzero", 0),
                v.get("pass_rhs_nonzero", 0), v.get("fail", 0)) for k, v in sorted(bm.items(), key=lambda kv: lab(kv[0])))
ctrl = "; ".join("flag %s: %d tested (%d nonzero), %d failures" % (k[8:-7], v, g(k[:-7] + "_rhs_nonzero"), g(k[:-7] + "_fail"))
                 for k, v in sorted(c.items()) if k.startswith("control_") and k.endswith("_tested"))
fail_a2 = g("A2n_fail"); nz = g("A2_rhs_nonzero")
t1 = f"""Completed blocks: {len(done)} of 50 ({rtxt}{'' if complete else '; the remaining blocks (requests R43, R52) were not complete when this file was written'}).
Files `data/s16_b_a/raw/r_*.txt`; `items.csv`, `curves.csv`, `summary.json` are computed from these blocks
(they contain the pilot curves again).

Classes processed with verified inputs: {cur.get('ok', 0)}{'' if not bad else '; not processed: ' + json.dumps(bad) + ' (see `curves.csv`)'}.
Items (E, l, q): {g('items') + g('den')}; with a q-divisible denominator in t_j: {g('den')}.

| check | items tested | failures |
|---|---|---|
| A1: t_0 = t_1 = 0 mod q^k (q not dividing torsion) | {g('A1_tested')} | {g('A1_fail')} |
| G0: parallelogram law | {g('G0_tested')} | {g('G0_fail')} |
| A2': all hypotheses | {g('A2_tested')} | {fail_a2} |
| ... right-hand side nonzero (unit: {g('A2_rhs_unit')}) | {nz} | {nz - g('A2n_pass_rhs_nonzero')} |
| recurrence vs exact multiple (o <= 12) | all such points | {xbad} |

Classes with at least one nonzero item: {d['curves_with_nonzero_item']}. Nonzero items with c_inf = 2: {g('A2_rhs_nonzero_sg+1')}, with c_inf = 1: {g('A2_rhs_nonzero_sg-1')}. By modulus:

| q^k | tested | rhs nonzero | passed (rhs nonzero) | failed |
|---|---|---|---|---|
{tab}

Controls outside the hypotheses with heights defined (N: q | N, L: q | n_l, S: q | Sha_an): {ctrl or 'none'}.
Items without heights (q divides c*o for one of the four points, mostly q | n_l): {g('height_undefined(q|c*o)')}.
A2 as stated (no factor n_l, kappa = 1) fails on {g('A2_as_stated_fail_rhs_nonzero(k=1)')} of the {nz} nonzero items.
Chance level of A2' over the nonzero items: 10^{d['evidence_log10_chance']:.0f} (product of q^-k)."""
ok = g('G0_fail') == 0 and g('A1_fail') == 0 and fail_a2 == 0 and xbad == 0
if ok and nz >= 2000:
    v = (f"G0: passed ({g('G0_tested')} items). A1: no failure ({g('A1_tested')} items). A2' with the frozen constant: no failure, "
         f"{nz} items with nonzero right-hand side (threshold 2000). **Verdict for A1 and A2': CONSISTENT**"
         + ("" if complete else f" on the completed part of the sample ({cur.get('ok', 0)} of 1969 classes; the sample-size condition of the criterion is met, the coverage condition \"all 1969 classes\" is not: the remaining blocks are produced by requests R43 and R52 and are analysed by rerunning `analyse.py` and `fill_report.py`)")
         + ".\n**Verdict for A2 as literally stated in `research/TRACK_B.md`: REFUTED** (kill rule; Section 4.1), the missing factor being n_l (and the period normalisation c_inf/2).")
elif ok:
    v = f"No failure, but only {nz} nonzero items (threshold 2000). **Verdict: INCONCLUSIVE** (sample too small)."
else:
    v = f"Failures present (G0 {g('G0_fail')}, A1 {g('A1_fail')}, A2' {fail_a2}, XBAD {xbad}): see `summary.json`. **Verdict: REFUTED or INCONCLUSIVE, to be examined.**"
p = "../bsd-research/research/s16/TRACK_B_A.md"; s = open(p).read()
s = re.sub(r"(<!-- T1 -->\n).*?(\n<!-- /T1 -->)", lambda m: m.group(1) + t1 + m.group(2), s, flags=re.S)
s = re.sub(r"(<!-- V -->\n).*?(\n<!-- /V -->)", lambda m: m.group(1) + v + m.group(2), s, flags=re.S)
open(p, "w").write(s)
print(v)
