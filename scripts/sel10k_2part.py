#!/usr/bin/env python3
"""2-part of the BSD formula, analytic rank 0 or 1, conductors NMIN <= N < NMAX.

For every isogeny class of data/bsd_verification.csv with NMIN <= N < NMAX and
r_an in {0, 1}, outside the classes listed in EXCLUDED, the curves of the class are
tried in label order with s2_curve() of scripts/sel10k_2part.gp:

  - ellrank on ellrankinit data, after bnfcertify of every cubic field used;
  - ord_2 of the exact L-ratio sha_an(E0), read from numerics only through an
    explicit integral denominator bound (rank 0: n_inf*M0*g; rank 1: 16*M0*|j|,
    with the index of the Mordell-Weil point bounded by duplication heights).

A curve certifies its class when the cubic fields are certified, r2 = r_an and
s = ord_2(sha_an). Status per class: certified, contradiction (r2 = r_an but
s != ord_2(sha_an) for some curve), not_certified, error.

Single process, resumable: classes already in OUT are skipped; one row is appended
and flushed per class. Optional sharding by a stable key: --shard W K processes the
classes with conductor % K == W.

Usage (from the repository root):
  python3 scripts/sel10k_2part.py NMIN NMAX OUT.csv [--shard W K]
A curve that raises a PARI error or exceeds CURVE_TIMEOUT seconds is recorded in the
column attempts and the next curve is tried; only a PARI precision error is retried,
at a larger default realprecision (PRECS; column realprec).
Stack: PARI_STACK_MB or STACK_MB (default 1000), capped at 3686.
"""
import csv
import json
import os
import re
import sys
import time

GP_FILE = "scripts/sel10k_2part.gp"
INPUT = "data/bsd_verification.csv"
EXCLUDED = set("5117c 5302j 5335a 5854a 6124a 6358f 8092j 8954e 9024bd 9266a "
               "9386j 9585c 9747d 9882g".split())
CURVE_TIMEOUT = 1800  # seconds per curve
# default realprecision for a curve; the next value is tried only after a PARI
# precision error (the floor of the index bound K in s2_curve needs more than
# (2/3) log10 S digits); every certified quantity in s2_curve is exact or checked
# against an explicit error threshold, so the precision only decides whether the
# routine completes.
PRECS = (38, 77, 154)
FIELDS = ["class", "conductor", "r_an", "status", "curve", "attempts", "ainvs",
          "ninf", "tors", "tam", "root", "M0", "g", "ncubic", "cubic_certified",
          "r1", "r2", "s", "ord2_L", "n0", "den", "err_log10", "twist_D", "twist_int",
          "log10S", "log10M2", "digits", "point", "odd_index", "ms", "realprec", "gp_version"]


def class_of(label):
    return re.match(r"(\d+[a-z]+)", label).group(1)


def load_classes(nmin, nmax):
    classes = {}
    other = {}
    with open(INPUT, newline="") as fh:
        for r in csv.DictReader(fh):
            n = int(r["conductor"])
            if not (nmin <= n < nmax):
                continue
            c = class_of(r["label"])
            if r["r_an"] in ("0", "1"):
                classes.setdefault(c, []).append((r["label"], r["ainvs"], int(r["r_an"])))
            else:
                other.setdefault(c, set()).add((r["r_an"], r["root_number"]))
    return classes, other


def curve_key(label):
    m = re.match(r"\d+[a-z]+(\d+)$", label)
    return int(m.group(1))


def main():
    args = sys.argv[1:]
    shard = None
    if "--shard" in args:
        i = args.index("--shard")
        shard = (int(args[i + 1]), int(args[i + 2]))
        del args[i:i + 3]
    nmin, nmax, out = int(args[0]), int(args[1]), args[2]
    stack_mb = int(os.environ.get("PARI_STACK_MB", os.environ.get("STACK_MB", "1000")))
    stack_mb = min(stack_mb, 3686)

    import cypari2
    from cysignals.signals import AlarmInterrupt, SignalError
    pari = cypari2.Pari()
    pari.allocatemem(stack_mb * 10**6)
    pari(f'read("{GP_FILE}")')
    version = str(pari("version()"))

    classes, other = load_classes(nmin, nmax)
    keys = sorted(classes, key=lambda c: (int(re.match(r"\d+", c).group(0)), len(c), c))
    keys = [c for c in keys if c not in EXCLUDED]
    if shard:
        keys = [c for c in keys if int(re.match(r"\d+", c).group(0)) % shard[1] == shard[0]]

    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    done = set()
    if os.path.exists(out):
        with open(out, newline="") as fh:
            done = {r["class"] for r in csv.DictReader(fh)}
    new_file = not os.path.exists(out) or os.path.getsize(out) == 0
    fh = open(out, "a", newline="")
    w = csv.DictWriter(fh, fieldnames=FIELDS, restval="")
    if new_file:
        w.writeheader()
        fh.flush()

    t_start = time.time()
    for c in keys:
        if c in done:
            continue
        curves = sorted(classes[c], key=lambda t: curve_key(t[0]))
        rans = {t[2] for t in curves}
        row = {"class": c, "conductor": re.match(r"\d+", c).group(0), "gp_version": version}
        if len(rans) != 1:
            row.update({"r_an": "/".join(map(str, sorted(rans))), "status": "error: r_an differs in class"})
            w.writerow(row); fh.flush(); continue
        ran = rans.pop()
        row["r_an"] = ran
        attempts = []
        status, best = "not_certified", None
        for label, avec, _ in curves:
            d = None
            for prec in PRECS:
                pari(f"default(realprecision, {prec})")
                try:
                    res = pari(f"alarm({CURVE_TIMEOUT}, s2_curve({avec}, {ran}))")
                    d = {str(x[0]): str(x[1]) for x in res}
                    if not all(k in d for k in ("cubic_certified", "r2", "s", "ord2_L")):
                        raise ValueError("incomplete result")
                    d["realprec"] = str(prec)
                    break
                except AlarmInterrupt:
                    attempts.append(f"{label}:prec={prec}:timeout:{CURVE_TIMEOUT}s")
                    d = None
                    break
                except (Exception, SignalError) as exc:
                    msg = re.sub(r"\s+", " ", str(exc))[:100]
                    attempts.append(f"{label}:prec={prec}:error:{msg}")
                    d = None
                    if "precision" not in msg:
                        break
            pari(f"default(realprecision, {PRECS[0]})")
            if d is None:
                continue
            ok = (d["cubic_certified"] == "1" and d["r2"] == str(ran) and d["s"] == d["ord2_L"])
            contra = (d["r2"] == str(ran) and d["s"] != d["ord2_L"])
            attempts.append(f"{label}:r2={d['r2']}:s={d['s']}:ord2={d['ord2_L']}:cert={d['cubic_certified']}")
            if contra:
                status, best = "contradiction", (label, avec, d)
                break
            if ok:
                status, best = "certified", (label, avec, d)
                break
            if best is None:
                best = (label, avec, d)
        if best is None and status == "not_certified":
            status = "error"
        row["status"] = status
        row["attempts"] = ";".join(attempts)
        if best:
            row["curve"], row["ainvs"] = best[0], best[1]
            for k, v in best[2].items():
                if k in FIELDS and k not in ("N",):
                    row[k] = v
        w.writerow(row)
        fh.flush()
    fh.close()

    # summary (read back the whole output)
    with open(out, newline="") as fh:
        rows = list(csv.DictReader(fh))
    summ = {"range": [nmin, nmax], "shard": shard, "classes_in_scope": len(keys),
            "rows": len(rows), "by_status": {}, "excluded_sha4": sorted(EXCLUDED),
            "classes_r_an_ge_2": {c: sorted(map(list, v)) for c, v in sorted(other.items())},
            "seconds_this_run": round(time.time() - t_start, 1), "gp_version": version}
    for r in rows:
        summ["by_status"][r["status"]] = summ["by_status"].get(r["status"], 0) + 1
    summ["not_certified_or_contradiction"] = [r["class"] for r in rows
                                             if r["status"] != "certified"]
    with open(out + ".summary.json", "w") as fs:
        json.dump(summ, fs, indent=1)
    print(json.dumps({k: summ[k] for k in ("rows", "by_status")}))


if __name__ == "__main__":
    main()
