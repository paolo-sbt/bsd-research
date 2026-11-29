#!/usr/bin/env python3
"""Figures and LaTeX tables for the paper from data/bsd_verification.csv (repository root)."""
import csv, collections, json
import matplotlib
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "paper"   # output directory
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rows = [r for r in csv.DictReader(open("data/bsd_verification.csv")) if r["status"] == "ok"]
plt.rcParams.update({"font.size": 9, "figure.dpi": 150})

# Figure 1: proportion of curves by analytic rank, in conductor bins of width 500
bins = collections.defaultdict(collections.Counter)
for r in rows:
    bins[int(r["conductor"]) // 500][min(int(r["r_an"]), 2)] += 1
xs = sorted(bins)
fig, ax = plt.subplots(figsize=(5.5, 2.8))
bottom = [0.0] * len(xs)
for rk, col, lab in [(0, "#4C72B0", "rank 0"), (1, "#DD8452", "rank 1"), (2, "#55A868", "rank $\\geq 2$")]:
    vals = [bins[x][rk] / sum(bins[x].values()) for x in xs]
    ax.bar([500 * x + 250 for x in xs], vals, width=480, bottom=bottom, color=col, label=lab)
    bottom = [b + v for b, v in zip(bottom, vals)]
ax.set_xlabel("conductor $N$ (bins of width 500)"); ax.set_ylabel("proportion of curves")
ax.set_xlim(0, 10000); ax.set_ylim(0, 1); ax.legend(loc="lower right", fontsize=8, frameon=False)
fig.tight_layout(); fig.savefig(f"{OUT}/fig_rank_proportions.pdf")

# Figure 2: distance of #Sha_an from the nearest integer (log scale)
errs = [float(r["sha_err"]) for r in rows if float(r["sha_err"]) > 0]
zeros = sum(1 for r in rows if float(r["sha_err"]) == 0)
import math
fig, ax = plt.subplots(figsize=(5.5, 2.6))
ax.hist([math.log10(e) for e in errs], bins=40, color="#4C72B0")
ax.set_xlabel("$\\log_{10}\\,|\\#\\mathrm{Sha}_{\\mathrm{an}} - \\mathrm{nearest\\ integer}|$")
ax.set_ylabel("number of curves")
ax.set_title(f"{len(errs)} curves shown; {zeros} with difference exactly 0 at working precision", fontsize=8)
fig.tight_layout(); fig.savefig(f"{OUT}/fig_sha_error.pdf")

# Tables
s = json.load(open("data/summary.json"))
with open(f"{OUT}/table_sha.tex", "w") as fh:
    fh.write("\\begin{tabular}{l" + "r" * len(s["sha_an_distribution_ok"]) + "}\\toprule\n")
    fh.write("$\\#\\Sha_{\\mathrm{an}}$ & " + " & ".join(s["sha_an_distribution_ok"]) + "\\\\\\midrule\n")
    fh.write("curves & " + " & ".join(str(v) for v in s["sha_an_distribution_ok"].values()) + "\\\\\\bottomrule\n\\end{tabular}\n")
rp = collections.Counter(r["rank_proof"] for r in rows)
with open(f"{OUT}/table_rank.tex", "w") as fh:
    fh.write("\\begin{tabular}{lrrrr}\\toprule\n$r_{\\mathrm{an}}$ & 0 & 1 & 2 & 3\\\\\\midrule\n")
    fh.write("curves & " + " & ".join(str(s["ok_by_analytic_rank"].get(k, 0)) for k in "0123") + "\\\\\n")
    for how in ["descent", "GZK"]:
        c = collections.Counter(int(r["r_an"]) for r in rows if r["rank_proof"] == how)
        fh.write(f"rank via {how} & " + " & ".join(str(c.get(k, 0)) for k in range(4)) + "\\\\\n")
    fh.write("\\bottomrule\n\\end{tabular}\n")
print("figures and tables written")
