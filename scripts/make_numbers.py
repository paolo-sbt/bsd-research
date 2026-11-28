#!/usr/bin/env python3
"""Write paper/numbers.tex: every number quoted in the paper, read from data/*.json and
data/*.csv, so that no figure in the text is typed by hand. Run from the repository root."""
import csv, json, collections
s = json.load(open("data/summary.json"))
x = json.load(open("data/crosscheck_summary.json"))
m = json.load(open("data/modsym_summary.json"))
rows = [r for r in csv.DictReader(open("data/bsd_verification.csv")) if r["status"] == "ok"]
rp = collections.Counter(r["rank_proof"] for r in rows)
fmt = lambda n: f"{n:,}".replace(",", "\\,")
def sci(v):
    a, b = f"{v:.1e}".split("e"); return f"{a}\\times 10^{{{int(b)}}}"
minL = {k: min(float(r["lstar"]) for r in rows if int(r["r_an"]) == k) for k in (0, 1, 2)}
ms = m["by_(r_an,vanishes)"]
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
 "MSCurves": fmt(m["curves"]), "MSVanishTwo": fmt(ms.get("2,1", 0)), "MSNonVanishTwo": fmt(ms.get("2,0", 0)),
 "MSErrors": fmt(m["errors"]),
 "MinLZero": f"{minL[0]:.4f}", "MinLOne": f"{minL[1]:.4f}", "MinLTwo": f"{minL[2]:.4f}",
 "CsvHash": s["sha256_csv"][:16], "XSourceHash": x["source_sha256"][:16],
}
with open("paper/numbers.tex", "w") as fh:
    for k, v in d.items():
        fh.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
print(d)
