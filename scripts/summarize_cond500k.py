#!/usr/bin/env python3
"""Aggregate data/sweep_hi/*.json into data/summary_cond500k.json (counts, anomalies, candidate lists)."""
import glob, json, collections
tot = collections.Counter(); rk = collections.Counter(); sha = collections.Counter(); pr = collections.Counter()
st = collections.Counter(); dis = []; und = []; nsq = []; miss = []; mr = {}
blocks = sorted(glob.glob("data/sweep_hi/n*.json")); curves = ca = 0; hi = 0
for f in blocks:
    s = json.load(open(f)); curves += s["curves"]; ca += s["curves_allbsd"]; hi = max(hi, s["nmax"])
    rk.update({int(k): v for k, v in s["ok_by_rank"].items()}); sha.update({int(k): v for k, v in s["sha_round"].items()})
    pr.update(s["rank_proof"]); st.update(s["status"])
    dis += s["disagreements"]; und += s["undetermined"]; nsq += s["sha_not_square"]; miss += s["missing_from_ours"]
    for k, v in s["max_rel_diff"].items(): mr[k] = max(mr.get(k, 0.0), v)
out = {"blocks": len(blocks), "blocks_expected": 490, "conductor_max_done": hi, "curves": curves,
       "curves_in_allbsd": ca, "missing_from_ours": miss, "status": dict(st),
       "ok_by_analytic_rank": dict(sorted(rk.items())), "rank_proof": dict(pr),
       "sha_an_distribution_ok": dict(sorted(sha.items())), "max_relative_difference_vs_allbsd": mr,
       "disagreements": dis, "undetermined_labels": und, "sha_not_square_labels": nsq,
       "note": "numerical evidence; an entry in undetermined_labels or sha_not_square_labels is NOT a counterexample until certified by two independent implementations"}
json.dump(out, open("data/summary_cond500k.json.part", "w"), indent=1)
import os; os.replace("data/summary_cond500k.json.part", "data/summary_cond500k.json")
print(json.dumps({k: v for k, v in out.items() if not k.endswith("labels") and k != "disagreements"}), "disagreements", len(dis))
