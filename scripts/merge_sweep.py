#!/usr/bin/env python3
"""Merge data/sweep/*.csv into data/bsd_verification.csv and write data/summary.json."""
import csv, glob, json, hashlib, collections
rows = []
for f in sorted(glob.glob("data/sweep/n*.csv")):
    with open(f) as fh:
        rows.extend(csv.DictReader(fh))
fields = list(rows[0].keys()) if rows else []
with open("data/bsd_verification.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(rows)
st = collections.Counter(r["status"].split(":")[0] for r in rows)
ok = [r for r in rows if r["status"] == "ok"]
by_rank = collections.Counter(int(r["r_an"]) for r in ok)
sha = collections.Counter(int(r["sha_round"]) for r in ok)
summary = {
    "curves": len(rows),
    "conductor_max": max((int(r["conductor"]) for r in rows if r.get("conductor")), default=0),
    "status": dict(st),
    "ok_by_analytic_rank": dict(sorted(by_rank.items())),
    "sha_an_distribution_ok": dict(sorted(sha.items())),
    "max_sha_err_ok": max((float(r["sha_err"]) for r in ok), default=0.0),
    "min_precision_agreement_digits_ok": min((int(r["prec_agree_digits"]) for r in ok), default=0),
    # parity: (-1)^r must equal the root number (r = analytic rank = rank here)
    "parity_mismatches_ok": sum(1 for r in ok if (-1) ** int(r["r_an"]) != int(r["root_number"])),
    "sha256_csv": hashlib.sha256(open("data/bsd_verification.csv", "rb").read()).hexdigest(),
}
json.dump(summary, open("data/summary.json", "w"), indent=1)
print(json.dumps(summary))
