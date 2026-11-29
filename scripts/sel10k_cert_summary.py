#!/usr/bin/env python3
"""sel10k_cert_summary.py -- merge check of the shards of sel10k_cert.py.

Reads data/sel10k/cert/sel10k_cert_<W>of<K>.csv for W = 0..K-1, checks that the
union of the rows is exactly the expected row set (19332 certified classes of
data/sel10k/sel10k_2part.csv, 8190a1, and the 38 classes of the r_an >= 2 list),
each row once, and writes data/sel10k/cert/summary.json (as .part, then renamed).
Usage (from bsd-research): python3 scripts/sel10k_cert_summary.py K
"""
import sys, csv, json, os, collections

K = int(sys.argv[1])
rows = []
for w in range(K):
    rows += list(csv.DictReader(open("data/sel10k/cert/sel10k_cert_%dof%d.csv" % (w, K))))
exp = set()
for r in csv.DictReader(open("data/sel10k/sel10k_2part.csv")):
    if r["status"] == "certified":
        exp.add(r["curve"])
exp.add("8190a1")
V38 = ["8160c1", "8370d1", "8490d1", "8520f1", "8526d1", "8568d1", "8694b1", "8904a1", "8946b1",
       "8946l1", "8976f1", "8988d1", "9048n1", "9072j1", "9156b1", "9198j1", "9306a1", "9372b1",
       "9504d1", "9520c1", "9520l1", "9594e1", "9594j1", "9798a1", "9798k1", "9800h1", "9864c1",
       "9876b1", "9882e1", "9882i1", "9888d1", "9888j1", "9936bb1", "9936bw1", "9936f1", "9942d1",
       "9942e1", "9978a1"]
exp |= set(V38)
labs = [r["label"] for r in rows]
cnt = collections.Counter(labs)
dup = sorted(l for l, c in cnt.items() if c > 1)
missing = sorted(exp - set(labs))
extra = sorted(set(labs) - exp)
bymode = collections.Counter((r["mode"], r["ok"]) for r in rows)
failed = [[r["label"], r["mode"], r["detail"]] for r in rows if r["ok"] != "1"]
qs = collections.Counter()
for r in rows:
    for kv in r["detail"].split(";"):
        if kv.startswith("q0="):
            qs[kv[3:]] += 1
out = {"rows": len(rows), "expected": len(exp), "duplicates": dup, "missing": missing,
       "extra": extra, "by_mode_ok": {"%s:%s" % k: v for k, v in sorted(bymode.items())},
       "q0_used": dict(qs), "failed": failed,
       "ALL_OK": not dup and not missing and not extra and not failed}
tmp = "data/sel10k/cert/summary.json.part"
json.dump(out, open(tmp, "w"), indent=1)
os.replace(tmp, "data/sel10k/cert/summary.json")
print(json.dumps({k: v for k, v in out.items() if k != "failed"}), "failed:", len(failed))
