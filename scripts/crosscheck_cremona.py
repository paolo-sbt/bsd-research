#!/usr/bin/env python3
"""Independent cross-check of data/bsd_verification.csv against Cremona's tables.

Cremona's file allbsd.00000-09999 (ecdata repository, pinned commit below) lists, for every
curve of conductor < 10000, the rank r, torsion order T, Tamagawa product CP, real period OM
(including the number of real components), leading coefficient L1 = L^(r)(E,1)/r!, regulator
REG and analytic order of Sha. These were computed with eclib, independently of PARI/GP.

We compare every curve: exact equality for r, T, CP, rounded Sha; relative difference for
OM, L1, REG, Sha (the file prints 15 significant digits, so agreement to ~1e-13 is expected).

Output: data/crosscheck_cremona.csv (only rows with any disagreement, plus a header) and
data/crosscheck_summary.json. Usage: python3 scripts/crosscheck_cremona.py  (repo root)
"""
import csv, hashlib, json, os, re, subprocess

COMMIT = "6fedd3ab463a70e52061ebc0b04832ad19fd2e01"
URL = f"https://raw.githubusercontent.com/JohnCremona/ecdata/{COMMIT}/allbsd/allbsd.00000-09999"
PATH = "data/external/ecdata/allbsd.00000-09999"
TOL = 1e-12


def fetch():
    if not os.path.exists(PATH):
        os.makedirs(os.path.dirname(PATH), exist_ok=True)
        subprocess.run(["curl", "-fsSL", URL, "-o", PATH], check=True)
    return hashlib.sha256(open(PATH, "rb").read()).hexdigest()


def rel(a, b):
    return abs(a - b) / max(1e-300, abs(b))


def main():
    h = fetch()
    ours = {r["label"]: r for r in csv.DictReader(open("data/bsd_verification.csv"))}
    seen, bad, maxrel = 0, [], {"omega": 0.0, "lstar": 0.0, "regulator": 0.0, "sha": 0.0}
    exact = {"rank": 0, "torsion": 0, "tamagawa": 0, "sha_int": 0, "ainvs": 0}
    for line in open(PATH):
        m = re.match(r"(\d+) (\w+) (\d+) (\[[^\]]*\]) (\d+) (\d+) (\d+) (\S+) (\S+) (\S+) (\S+)", line)
        if not m:
            continue
        N, cls, num, ainv, r, T, cp, om, l1, reg, sha = m.groups()
        lab = f"{N}{cls}{num}"
        o = ours.get(lab)
        seen += 1
        if o is None or o["status"] != "ok":
            bad.append({"label": lab, "issue": "missing or not ok in our data"}); continue
        issues = []
        if ainv.replace(" ", "") != o["ainvs"].replace(" ", ""): issues.append("ainvs"); exact["ainvs"] += 1
        if int(r) != int(o["r_an"]): issues.append("rank"); exact["rank"] += 1
        if int(T) != int(o["torsion"]): issues.append("torsion"); exact["torsion"] += 1
        if int(cp) != int(o["tamagawa_prod"]): issues.append("tamagawa"); exact["tamagawa"] += 1
        if round(float(sha)) != int(o["sha_round"]): issues.append("sha_int"); exact["sha_int"] += 1
        for k, theirs, mine in [("omega", om, o["omega"]), ("lstar", l1, o["lstar"]),
                                ("regulator", reg, o["regulator"]), ("sha", sha, o["sha_an"])]:
            d = rel(float(mine), float(theirs))
            maxrel[k] = max(maxrel[k], d)
            if d > TOL:
                issues.append(f"{k}:{d:.1e}")
        if issues:
            bad.append({"label": lab, "issue": ";".join(issues)})
    with open("data/crosscheck_cremona.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["label", "issue"]); w.writeheader(); w.writerows(bad)
    summ = {"source": URL, "source_sha256": h, "curves_in_source": seen,
            "curves_in_ours": len(ours), "disagreements": len(bad),
            "exact_field_mismatches": exact, "max_relative_difference": maxrel, "tolerance": TOL}
    json.dump(summ, open("data/crosscheck_summary.json", "w"), indent=1)
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main()
