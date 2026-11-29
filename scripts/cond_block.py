#!/usr/bin/env python3
"""One conductor block of the extended sweep: bsd_verify.py over [NMIN,NMAX], then comparison of
every curve with Cremona's allbsd file (independent eclib computation), per-block summary.

Usage: python3 scripts/cond_block.py NMIN NMAX OUTDIR      (repository root)
Writes OUTDIR/nNNNNNN_NNNNNN.csv.gz (all rows) and .json (counts, anomalies); both only at the end
(each written as .part and moved into place), so an interrupted block is recomputed; stale .part files are overwritten. The block must lie inside one 10000-wide allbsd file.
"""
import csv, gzip, io, json, os, re, subprocess, sys, collections
nmin, nmax, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
base = os.path.join(out, "n%06d_%06d" % (nmin, nmax))
raw = base + ".csv"
if os.path.exists(base + ".json"):
    sys.exit(0)
child = subprocess.run([sys.executable, "scripts/bsd_verify.py", str(nmin), str(nmax), raw],
                       stderr=subprocess.PIPE, text=True, errors="replace")
child_err = child.stderr or ""
if child.returncode != 0:
    # record the failure (stderr tail) next to the block output, then fail the block
    with open(base + ".error.txt", "w") as fe:
        fe.write("exit %d\n%s\n" % (child.returncode, child_err[-20000:]))
    sys.stderr.write(child_err[-4000:])
    sys.exit(child.returncode)
k = nmin // 10000 * 10000
src = "data/external/ecdata/allbsd.%d-%d" % (k, k + 9999)
theirs = {}
pat = re.compile(r"(\d+) (\w+) (\d+) (\[[^\]]*\]) (\d+) (\d+) (\d+) (\S+) (\S+) (\S+) (\S+)")
for line in open(src):
    m = pat.match(line)
    if m and nmin <= int(m.group(1)) <= nmax:
        N, cls, num, ainv, r, T, cp, om, l1, reg, sha = m.groups()
        theirs[f"{N}{cls}{num}"] = (ainv.replace(" ", ""), int(r), int(T), int(cp), float(om), float(l1), float(reg), float(sha))
rows = list(csv.DictReader(open(raw)))
rel = lambda a, b: abs(a - b) / max(1e-300, abs(b))
st = collections.Counter(r["status"].split(":")[0] for r in rows)
rk = collections.Counter(int(r["r_an"]) for r in rows if r["status"] == "ok")
proof = collections.Counter(r["rank_proof"] for r in rows if r["status"] == "ok")
shas = collections.Counter(int(r["sha_round"]) for r in rows if r["status"] == "ok")
bad, maxrel, seen = [], {"omega": 0.0, "lstar": 0.0, "regulator": 0.0, "sha": 0.0}, set()
for r in rows:
    t = theirs.get(r["label"]); seen.add(r["label"])
    if t is None:
        bad.append((r["label"], "not in allbsd")); continue
    if r["status"] != "ok":
        bad.append((r["label"], "status " + r["status"][:60])); continue
    iss = []
    if t[0] != r["ainvs"].replace(" ", ""): iss.append("ainvs")
    if t[1] != int(r["r_an"]): iss.append("rank")
    if t[2] != int(r["torsion"]): iss.append("torsion")
    if t[3] != int(r["tamagawa_prod"]): iss.append("tamagawa")
    if round(t[7]) != int(r["sha_round"]): iss.append("sha_int")
    for key, a, b in (("omega", r["omega"], t[4]), ("lstar", r["lstar"], t[5]),
                      ("regulator", r["regulator"], t[6]), ("sha", r["sha_an"], t[7])):
        d = rel(float(a), b); maxrel[key] = max(maxrel[key], d)
        if d > 1e-12: iss.append(f"{key}:{d:.1e}")
    if iss: bad.append((r["label"], ";".join(iss)))
missing = sorted(set(theirs) - seen)
# F1/F2 candidates: curves for which the verification did not close (rank_proof open) or Sha_an not a square integer
undetermined = [r["label"] for r in rows if r["status"] == "ok" and r["rank_proof"] == "open"]
nonsquare = [r["label"] for r in rows if r["status"] == "ok" and not int(r["sha_is_square"])]
summ = {"nmin": nmin, "nmax": nmax, "curves": len(rows), "curves_allbsd": len(theirs),
        "missing_from_ours": missing, "status": dict(st), "ok_by_rank": dict(sorted(rk.items())),
        "rank_proof": dict(proof), "sha_round": dict(sorted(shas.items())),
        "disagreements": bad, "max_rel_diff": maxrel, "undetermined": undetermined,
        "sha_not_square": nonsquare,
        "child_stderr": child_err[-4000:]}
with open(raw, "rb") as fi, gzip.open(base + ".csv.gz.part", "wb") as fo:
    fo.write(fi.read())
os.replace(base + ".csv.gz.part", base + ".csv.gz")
os.remove(raw)
json.dump(summ, open(base + ".json.part", "w"))
os.replace(base + ".json.part", base + ".json")
print(f"[{nmin},{nmax}] curves={len(rows)} disagreements={len(bad)} undetermined={len(undetermined)} nonsquare={len(nonsquare)}")
