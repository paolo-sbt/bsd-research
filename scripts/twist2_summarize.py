#!/usr/bin/env python3
"""Merge the shard outputs of twist2_run.sh into per-curve CSV files and a JSON summary.
usage: python3 -I bsd-research/scripts/twist2_summarize.py   (from the session folder)"""
import csv, glob, gzip, json, re, collections, os
base = "bsd-research/data/twist2"
NS = 240
summary = {}
cand = []
for N in (11, 37, 389, 5077):
    rows = []; missing = []
    for k in range(NS):
        f = f"{base}/shards/P_{N}_{k}.txt"
        if not os.path.exists(f): missing.append(k); continue
        for line in open(f):
            t = line.split()
            d, S, w, status, sha = int(t[0]), int(t[1]), int(t[2]), t[3], t[4]
            r = {kv.split("=")[0]: kv.split("=")[1] for kv in t[5:9]}
            flag = r.get("flag", "-")
            fl = " ".join(x for x in t[8:] if not x.startswith(("LO=", "tors=", "cp="))).replace("flag=", "") or "-"
            tors = re.search(r"tors=(\d+)", line); cp = re.search(r"cp=(\d+)", line)
            rows.append(dict(d=d, S_scaled=S, root_number=w, status=status, sha_an=sha, rank_lower=r["r"],
                             rank_upper=r["R"], sha2_dim=r["s"], flag=fl,
                             tors=tors.group(1) if tors else "", tamagawa_prod=cp.group(1) if cp else ""))
    rows.sort(key=lambda x: x["d"])
    with gzip.open(f"{base}/twists_{N}.csv.gz", "wt", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)
    st = collections.Counter(r["status"] for r in rows)
    fl = collections.Counter(r["flag"] for r in rows if r["flag"] != "-")
    sha = collections.Counter(int(r["sha_an"]) for r in rows if r["status"] == "r0_ok_square")
    ge2 = [r for r in rows if r["status"] == "RAN_GE2_w+1"]
    ub = collections.Counter(int(r["rank_upper"]) for r in ge2)
    lb = collections.Counter(int(r["rank_lower"]) for r in ge2)
    summary[N] = dict(twists=len(rows), missing_shards=missing, status=dict(st), flags=dict(fl),
                      ran_ge2_exact=len(ge2), ran_ge2_ellrank_upper_hist=dict(ub), ran_ge2_ellrank_lower_hist=dict(lb),
                      ran0=st.get("r0_ok_square", 0), sha_an_max=max(sha) if sha else None,
                      sha_an_hist={str(k): v for k, v in sorted(sha.items())},
                      sha_an_even_with_dimSha2_zero=sum(1 for r in rows if r["status"] == "r0_ok_square" and int(r["sha_an"]) % 2 == 0 and r["sha2_dim"] == "0"),
                      sha_an_odd_with_dimSha2_pos=sum(1 for r in rows if r["status"] == "r0_ok_square" and int(r["sha_an"]) % 2 == 1 and r["sha2_dim"] != "0"))
    cand += [dict(N=N, **r) for r in rows if r["flag"] != "-" or r["status"] not in ("w-1_L0_ok", "RAN_GE2_w+1", "r0_ok_square")]
json.dump(summary, open(f"{base}/summary.json", "w"), indent=1)
json.dump(cand, open(f"{base}/anomalies.json", "w"), indent=1)
print(json.dumps(summary, indent=1)); print("anomalies:", len(cand))
