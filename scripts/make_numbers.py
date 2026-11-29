#!/usr/bin/env python3
"""Write paper/numbers.tex: every number quoted in the paper, read from data/*.json and
data/*.csv, so that no figure in the text is typed by hand. Run from the repository root."""
import csv, json, collections
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "paper"   # output directory
s = json.load(open("data/summary.json"))
x = json.load(open("data/crosscheck_summary.json"))
m = json.load(open("data/modsym_summary.json"))
rows = [r for r in csv.DictReader(open("data/bsd_verification.csv")) if r["status"] == "ok"]
rp = collections.Counter(r["rank_proof"] for r in rows)
fmt = lambda n: f"{n:,}".replace(",", "\\,")
def sci(v):
    a, b = f"{v:.1e}".split("e"); return f"{a}\\times 10^{{{int(b)}}}"
minL = {k: min(float(r["lstar"]) for r in rows if int(r["r_an"]) == k) for k in (0, 1, 2)}
# Refuse to write numbers for claims the data does not fully support.
m0, m2, m3 = m["rank0"], m["rank2"], m["rank3"]
assert m["errors"] == 0, "modular-symbol run has errors"
assert m0["curves"] == s["ok_by_analytic_rank"]["0"], "rank-0 classes do not cover all rank-0 curves"
assert m2["curves"] == s["ok_by_analytic_rank"]["2"], "rank-2 classes do not cover all rank-2 curves"
assert m0["nonvanishing"] == m0["classes"], "some rank-0 class has a vanishing symbol"
assert m2["vanishing"] == m2["classes"], "some rank-2 class has a non-vanishing symbol"
assert s.get("parity_mismatches_ok", 1) == 0, "parity mismatch"
d = {
 "NCurves": fmt(s["curves"]), "NOk": fmt(s["status"].get("ok", 0)),
 "NRankZero": fmt(s["ok_by_analytic_rank"]["0"]), "NRankOne": fmt(s["ok_by_analytic_rank"]["1"]),
 "NRankTwo": fmt(s["ok_by_analytic_rank"]["2"]), "NRankThree": fmt(s["ok_by_analytic_rank"].get("3", 0)),
 "NRankLeOne": fmt(s["ok_by_analytic_rank"]["0"] + s["ok_by_analytic_rank"]["1"]),
 "NDescent": fmt(rp["descent"]), "NGZK": fmt(rp["GZK"]),
 "MaxShaErr": sci(s["max_sha_err_ok"]), "MinPrecAgree": str(s["min_precision_agreement_digits_ok"]),
 "MaxSha": str(max(int(k) for k in s["sha_an_distribution_ok"])),
 "NShaNontrivial": fmt(sum(v for k, v in s["sha_an_distribution_ok"].items() if k != "1")),
 "XCurves": fmt(x["curves_in_source"]), "XDisagree": fmt(x["disagreements"]),
 "XMaxRelOmega": sci(x["max_relative_difference"]["omega"]), "XMaxRelL": sci(x["max_relative_difference"]["lstar"]),
 "XMaxRelReg": sci(x["max_relative_difference"]["regulator"]),
 "MSClassesZero": fmt(m0["classes"]), "MSCurvesZero": fmt(m0["curves"]),
 "MSClassesTwo": fmt(m2["classes"]), "MSCurvesTwo": fmt(m2["curves"]),
 "MSClassesAll": fmt(m["classes"]), "MSErrors": fmt(m["errors"]),
 "MinLZero": f"{minL[0]:.4f}", "MinLOne": f"{minL[1]:.4f}", "MinLTwo": f"{minL[2]:.4f}",
 "CsvHash": s["sha256_csv"][:16], "XSourceHash": x["source_sha256"][:16],
}
with open(f"{OUT}/numbers.tex", "w") as fh:
    for k, v in d.items():
        fh.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
print(d)
