#!/usr/bin/env python3
"""2-part of the BSD formula, rank 0 or 1, conductors NMIN <= N < NMAX, read from the
Cremona blocks data/external/ecdata/allbsd.<a>-<b> (cremonadata).

Same per-curve routine as the range 5000 <= N < 10000: s2_curve() of
scripts/sel10k_2part.gp, read unchanged (its sha256 is recorded in the summary).
Only the class list differs: every isogeny class with NMIN <= N < NMAX in the allbsd
blocks gets one row.

  - table rank r in {0, 1}: the curves of the class are tried in label order with
    s2_curve(avec, r) until one certifies (cubic fields certified, r2 = r, s = ord2_L)
    or gives a contradiction (r2 = r, s != ord2_L). s2_curve itself proves r_an = r
    (root number and n0 != 0). Status: certified, contradiction, not_certified, error.
  - table rank r >= 2: no computation; status out_of_scope_table_rank_ge2. That these
    classes have r_an >= 2 needs a separate certificate (independent points).

A curve that raises a PARI error or exceeds CURVE_TIMEOUT seconds is recorded in the
column attempts and the next curve of the class is tried; nothing is retried with a
larger stack. A PARI precision error alone is retried with a larger default
realprecision (PRECS; column realprec).

Output: OUT.part while running (one row per class, flushed), renamed to OUT when the
range is complete; then OUT.summary.json (written as .part and renamed). Resumable:
classes already in OUT.part are skipped; if OUT exists the run only rewrites the summary.
Run disjoint ranges as separate processes with separate OUT files.

Usage (from the repository root):
  python3 scripts/sel50k_2part.py NMIN NMAX OUT.csv
Stack: PARI_STACK_MB or STACK_MB (default 1000), capped at 3686.
"""
import csv
import glob
import hashlib
import json
import os
import re
import sys
import time

GP_FILE = "scripts/sel10k_2part.gp"
BLOCKS = "data/external/ecdata/allbsd.*"
CURVE_TIMEOUT = 1800  # seconds per curve
# default realprecision for a curve; the next value is tried only after a PARI
# precision error (the floor of the index bound K in s2_curve needs more than
# (2/3) log10 S digits); every certified quantity in s2_curve is exact or checked
# against an explicit error threshold, so the default precision only decides
# whether the routine completes.
PRECS = (38, 77, 154)
FIELDS = ["class", "conductor", "r_table", "status", "curve", "attempts", "ainvs",
          "sha_table", "ninf", "tors", "tam", "root", "M0", "g", "ncubic", "cubic_certified",
          "r1", "r2", "s", "ord2_L", "n0", "den", "err_log10", "twist_D", "twist_int",
          "log10S", "log10M2", "digits", "point", "odd_index", "ms", "realprec", "class_ms",
          "gp_version"]


def block_files(nmin, nmax):
    out = []
    for f in sorted(glob.glob(BLOCKS)):
        m = re.search(r"allbsd\.(\d+)-(\d+)$", f)
        if m and int(m.group(1)) < nmax and int(m.group(2)) >= nmin:
            out.append(f)
    return out


def load_classes(nmin, nmax):
    """class label -> list of (curve label, ainvs, table rank, table sha), label order."""
    classes = {}
    files = block_files(nmin, nmax)
    covered = set()
    for f in files:
        m = re.search(r"allbsd\.(\d+)-(\d+)$", f)
        covered.update(range(int(m.group(1)), int(m.group(2)) + 1))
        with open(f) as fh:
            for line in fh:
                t = line.split()
                if not t:
                    continue
                n = int(t[0])
                if not (nmin <= n < nmax):
                    continue
                c = t[0] + t[1]
                classes.setdefault(c, []).append((c + t[2], t[3], int(t[4]), t[10], int(t[2])))
    missing = [n for n in (nmin, nmax - 1) if n not in covered]
    if missing:
        sys.exit("no allbsd block covers conductor(s) %s" % missing)
    for c in classes:
        classes[c].sort(key=lambda u: u[4])
    return classes, files


def cond_of(c):
    return int(re.match(r"\d+", c).group(0))


def sort_key(c):
    return (cond_of(c), len(c), c)


def sha256(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def write_summary(out, nmin, nmax, files, keys, version, seconds):
    with open(out, newline="") as fh:
        rows = list(csv.DictReader(fh))
    summ = {"range": [nmin, nmax], "blocks": files, "classes_in_range": len(keys),
            "rows": len(rows), "by_status": {}, "gp_file": GP_FILE,
            "gp_file_sha256": sha256(GP_FILE), "seconds_last_run": round(seconds, 1),
            "class_seconds_total": round(sum(int(r["class_ms"] or 0) for r in rows) / 1000, 1),
            "gp_version": version}
    for r in rows:
        summ["by_status"][r["status"]] = summ["by_status"].get(r["status"], 0) + 1
    summ["rank_le1_not_certified"] = [r["class"] for r in rows
                                     if r["status"] not in ("certified", "out_of_scope_table_rank_ge2")]
    summ["table_rank_ge2"] = [r["class"] + ":" + r["r_table"] for r in rows
                              if r["status"] == "out_of_scope_table_rank_ge2"]
    summ["row_classes_equal_range_classes"] = sorted(r["class"] for r in rows) == sorted(keys)
    tmp = out + ".summary.json.part"
    with open(tmp, "w") as fs:
        json.dump(summ, fs, indent=1)
    os.replace(tmp, out + ".summary.json")
    return summ


def run_class(pari, c, curves, version, AlarmInterrupt, SignalError):
    t0 = time.time()
    rans = {u[2] for u in curves}
    row = {"class": c, "conductor": cond_of(c), "gp_version": version}
    if len(rans) != 1:
        row.update({"r_table": "/".join(map(str, sorted(rans))),
                    "status": "error: table rank differs in class"})
        return row
    ran = rans.pop()
    row["r_table"] = ran
    if ran >= 2:
        row["status"] = "out_of_scope_table_rank_ge2"
        row["class_ms"] = 0
        return row
    attempts = []
    status, best = "not_certified", None
    for label, avec, _, sha_t, _ in curves:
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
            status, best = "contradiction", (label, avec, sha_t, d)
            break
        if ok:
            status, best = "certified", (label, avec, sha_t, d)
            break
        if best is None:
            best = (label, avec, sha_t, d)
    if best is None and status == "not_certified":
        status = "error"
    row["status"] = status
    row["attempts"] = ";".join(attempts)
    if best:
        row["curve"], row["ainvs"], row["sha_table"] = best[0], best[1], best[2]
        for k, v in best[3].items():
            if k in FIELDS and k != "N":
                row[k] = v
    row["class_ms"] = int(round((time.time() - t0) * 1000))
    return row


def main():
    args = sys.argv[1:]
    if len(args) != 3:
        sys.exit(__doc__)
    nmin, nmax, out = int(args[0]), int(args[1]), args[2]
    classes, files = load_classes(nmin, nmax)
    keys = sorted(classes, key=sort_key)
    t_start = time.time()

    import cypari2
    from cysignals.signals import AlarmInterrupt, SignalError
    pari = cypari2.Pari()
    stack_mb = int(os.environ.get("PARI_STACK_MB", os.environ.get("STACK_MB", "1000")))
    stack_mb = min(stack_mb, 3686)
    pari.allocatemem(stack_mb * 10**6)
    pari(f'read("{GP_FILE}")')
    version = str(pari("version()"))

    if os.path.exists(out):
        summ = write_summary(out, nmin, nmax, files, keys, version, time.time() - t_start)
        print(json.dumps({k: summ[k] for k in ("rows", "by_status")}))
        return

    part = out + ".part"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    done = set()
    if os.path.exists(part):
        with open(part, "rb+") as fb:  # drop a partial last line left by a killed run
            data = fb.read()
            if data and not data.endswith(b"\n"):
                fb.truncate(data.rfind(b"\n") + 1)
        with open(part, newline="") as fh:
            done = {r["class"] for r in csv.DictReader(fh)}
    new_file = not os.path.exists(part) or os.path.getsize(part) == 0
    fh = open(part, "a", newline="")
    w = csv.DictWriter(fh, fieldnames=FIELDS, restval="")
    if new_file:
        w.writeheader()
        fh.flush()
    for c in keys:
        if c in done:
            continue
        w.writerow(run_class(pari, c, classes[c], version, AlarmInterrupt, SignalError))
        fh.flush()
    fh.close()
    with open(part, newline="") as fh:
        got = {r["class"] for r in csv.DictReader(fh)}
    if got != set(keys):
        sys.exit("row set differs from class set: %d rows, %d classes" % (len(got), len(keys)))
    os.replace(part, out)
    summ = write_summary(out, nmin, nmax, files, keys, version, time.time() - t_start)
    print(json.dumps({k: summ[k] for k in ("rows", "by_status")}))


if __name__ == "__main__":
    main()
