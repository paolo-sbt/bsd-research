# compares the I lines of calib*.txt (numerical symbols) with the exact tables of TRACK_B/f; run from bsd-research
import sys, glob
ref = {}
for fn in ("research/experiments/TRACK_B/f/t1.txt", "research/experiments/TRACK_B/f/t1_b.txt"):
    for ln in open(fn):
        p = ln.split()
        if p and p[0] == "I":
            ref[(p[1], p[2], p[3], p[4])] = (p[6], p[7])
n = bad = miss = 0
classes = set()
for fn in sorted(glob.glob("research/experiments/TRACK_B/g/calib*.txt")):
    for ln in open(fn):
        p = ln.split()
        if p and p[0] == "I":
            k = (p[1], p[2], p[3], p[4])
            if k not in ref:
                miss += 1
                continue
            n += 1
            classes.add((p[1], p[2]))
            if ref[k][0] != p[6]:
                bad += 1
                print("MISMATCH", k, "exact", ref[k], "numerical", p[6], p[7])
print("items compared", n, "classes", len(classes), "delta mismatches", bad, "items not in the exact tables", miss)
