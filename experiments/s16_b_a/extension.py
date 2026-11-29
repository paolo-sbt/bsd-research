#!/usr/bin/env python3
"""extension.py: (re)writes the section "Out-of-sample extension (20:10Z)" of research/s16/TRACK_B_A.md.
Run from bsd-research. Uses analyse.py on data/s16_b_a/raw/r_*.txt for N >= 3000 and for all N."""
import subprocess, json, glob, re, sys
files = sorted(glob.glob("data/s16_b_a/raw/r_*.txt"))
def run(extra):
    t = subprocess.run([sys.executable, "experiments/s16_b_a/analyse.py"] + files + extra, capture_output=True, text=True).stdout
    return json.JSONDecoder().raw_decode(t[t.index("{"):])[0]
new = run(["--nlo=3000"]); tot = run(["--write"])
done = sorted(int(re.search(r"r_(\d+)", f).group(1)) for f in files if "\nEND|" in "\n" + open(f).read())
rng = []
for lo in done:
    if rng and rng[-1][1] == lo: rng[-1][1] = lo + 200
    else: rng.append([lo, lo + 200])
xbad = sum(open(f).read().count("XBAD|") for f in files)
def row(name, key, failkey, d): return "| %s | %d | %d |" % (name, d["counts"].get(key, 0), d["counts"].get(failkey, 0))
def block(d):
    c = d["counts"]; g = lambda k: c.get(k, 0)
    cur = d["curves"]; bad = {k: v for k, v in cur.items() if k not in ("ok", "otherline")}
    return ("classes with verified inputs: %d%s; items (E, l, q): %d (q-divisible denominators: %d)\n\n"
            "| check | items tested | failures |\n|---|---|---|\n%s\n%s\n%s\n| A2': right-hand side nonzero | %d | %d |\n\n"
            "A1 outside its hypothesis (q divides torsion): %d items, %d with t_1 nonzero. "
            "Controls with q | N (heights defined): %d tested, %d failures. Chance level over the nonzero items: 10^%.0f."
            % (cur.get("ok", 0), "" if not bad else "; not processed: " + json.dumps(bad), g("items") + g("den"), g("den"),
               row("A1: t_0 = t_1 = 0 mod q^k", "A1_tested", "A1_fail", d), row("G0: parallelogram law", "G0_tested", "G0_fail", d),
               row("A2': all hypotheses, constant frozen on the pilot", "A2_tested", "A2n_fail", d),
               g("A2_rhs_nonzero"), g("A2_rhs_nonzero") - g("A2n_pass_rhs_nonzero"),
               g("A1_outside_hyp"), g("A1_fail_outside_hyp"), g("control_N_tested"), g("control_N_fail"), d["evidence_log10_chance"]))
ok = all(d["counts"].get(k, 0) == 0 for d in (new, tot) for k in ("A1_fail", "G0_fail", "A2n_fail")) and xbad == 0
allc = tot["curves"].get("ok", 0)
complete = len(done) == 50 and set(tot["curves"]) <= {"ok"} and allc == 1969
verdict = ("**Verdict: A1 and A2' CONSISTENT out of sample** (no failure; the constant c_inf/2 and the factor n_l were fixed on N < 720 "
           "and not changed)." if ok else "**Failures present: see `data/s16_b_a/summary.json`; verdict to be examined.**")
cov = ("Coverage: all 1969 rank-2 classes with N < 10^4; the acceptance criterion of `research/TRACK_B.md` is met in full for A1 and A2'."
       if complete else "Coverage: %d of 1969 classes; blocks complete for %s. The remaining blocks (request R52) were not finished when this "
       "section was written; rerun `analyse.py` and `extension.py` to include them." % (allc, ", ".join("%d <= N < %d" % (a, b) for a, b in rng)))
txt = ("## Out-of-sample extension (20:10Z)\n\nThe statement A2', its constant and the scripts were frozen before these blocks ran "
       "(Sections 1 and 3; first report at 19:13Z on N < 3000). Nothing was refitted.\n\n### New range only (N >= 3000)\n\n" + block(new)
       + "\n\n### Total (all completed blocks)\n\n" + block(tot) + "\n\nRecurrence vs exact multiple: %d XBAD lines in all blocks.\n\n" % xbad
       + cov + "\n" + verdict + "\nA2 as stated in `research/TRACK_B.md` (no factor n_l) stays REFUTED: it fails on %d of the %d nonzero items in total."
       % (tot["counts"].get("A2_as_stated_fail_rhs_nonzero(k=1)", 0), tot["counts"].get("A2_rhs_nonzero", 0))
       + "\nUnchanged limitations: primary source not read; Sha_an = 1 on every class (factor untested); l < 600, q in {5, 7, 11, 13}.\n")
p = "research/s16/TRACK_B_A.md"; s = open(p).read()
i = s.find("## Out-of-sample extension (20:10Z)")
if i >= 0: s = s[:i].rstrip("\n") + "\n\n"
else: s = s.rstrip("\n") + "\n\n"
open(p, "w").write(s + txt)
print(cov); print(verdict)
