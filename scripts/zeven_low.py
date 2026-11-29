#!/usr/bin/env python3
"""Certified r_an <= 1 for the curves of conductor <= 9999 that zeven_cert.py does not treat.

Companion of scripts/zeven_cert.py (same notation, same interval routines, imported unchanged).
Scope: every isogeny class (Cremona label) of data/sweep/n*.csv with N <= 9999 that contains a
curve which is NOT a row of data/zeven/cert_0of1.csv.  For each such class:
  * representative E1 = the curve of the class with the smallest curve number;
  * root-number certificate from S0(t) = sum_n a_n exp(-c n t)/(c n):
        D- = S0(6/5) - S0(5/6) != 0  excludes w = -1  (then w = +1),
        D+ = 2 S0(1) - S0(6/5) - S0(5/6) != 0  excludes w = +1  (then w = -1);
  * w = +1: certify Lambda_E1(1) = 2 S0(1) != 0, so r_an(E1) = 0;
    w = -1: certify Lambda_E1'(1) = 2 sum_n a_n G_1(c n) != 0, so r_an(E1) = 1;
  * isogeny check: every curve of the class (a-invariants of the table) is isomorphic over Q
    (PARI ellisisom) to one of the curves returned by ellisomat(E1, 0, 1), which are
    Q-isogenous to E1.
Cross-checks recorded, not used: PARI ellrootno(E1) and the table's r_an.

Usage (from bsd-research/):
    python3 scripts/zeven_low.py 0 1      -> data/zeven/low_0of1.csv (.part until done)
    python3 scripts/zeven_low.py --summary -> data/zeven/low_summary.json, low_failures.csv
    python3 scripts/zeven_low.py --classes C1,C2,...   (direct test, prints rows, writes nothing)
"""
import csv, glob, json, os, re, sys, time
from mpmath import iv
import zeven_cert as zc

CERT_FILE = os.path.join(zc.OUTDIR, "cert_0of1.csv")
FIELDS = ["cls", "rep", "conductor", "ncurves", "mode", "M", "J", "Mw", "lam_lo", "lam_hi",
          "dminus_lo", "dminus_hi", "dplus_lo", "dplus_hi", "ran_cert", "isog_ok",
          "w_pari", "table_r_an", "seconds"]
LAB = re.compile(r"^(\d+)([a-z]+)(\d+)$")


def load_classes(nmax=9999):
    """-> ordered dict class -> list of sweep rows (sorted by curve number), for the scope."""
    with open(CERT_FILE) as fh:
        done = {r["label"] for r in csv.DictReader(fh)}
    cls = {}
    for f in sorted(glob.glob(zc.SWEEP)):
        with open(f) as fh:
            for r in csv.DictReader(fh):
                if int(r["conductor"]) > nmax:
                    continue
                m = LAB.match(r["label"])
                cls.setdefault(m.group(1) + m.group(2), []).append((int(m.group(3)), r))
    out = {}
    for c, v in cls.items():
        v.sort(key=lambda x: x[0])
        rows = [r for _, r in v]
        if any(r["label"] not in done for r in rows):
            out[c] = rows
    return out


def run_class(pari, cert, c, rows):
    t0 = time.time()
    r1 = rows[0]
    N = int(r1["conductor"])
    ainvs = [int(x) for x in r1["ainvs"].strip("[]").split(",")]
    E = pari.ellinit(ainvs)
    assert int(pari.ellglobalred(E)[0]) == N, (r1["label"], "conductor mismatch")
    out = {"cls": c, "rep": r1["label"], "conductor": N, "ncurves": len(rows),
           "w_pari": int(pari.ellrootno(E)), "table_r_an": r1["r_an"]}
    Mw = zc.choose_Mw(N, 5 / 6)
    M1 = zc.choose_M(N, 1)
    an = [int(x) for x in pari.ellan(E, max(M1, Mw))]
    s1 = cert.s0(N, (1, 1), an, Mw)
    s65 = cert.s0(N, (6, 5), an, Mw)
    s56 = cert.s0(N, (5, 6), an, Mw)
    dminus = s65 - s56
    dplus = 2 * s1 - s65 - s56
    out.update({"Mw": Mw, "dminus_lo": zc.lo_f(dminus), "dminus_hi": zc.hi_f(dminus),
                "dplus_lo": zc.lo_f(dplus), "dplus_hi": zc.hi_f(dplus)})
    if zc.nonzero(dminus):
        lam = 2 * s1
        out.update({"mode": "w+", "M": Mw, "J": 0})
        ok = zc.nonzero(lam)
    elif zc.nonzero(dplus):
        val, M, J = cert.lam_sum(N, 1, an)
        lam = 2 * val
        out.update({"mode": "w-", "M": M, "J": J})
        ok = zc.nonzero(lam)
    else:
        lam = iv.mpf(0)
        out.update({"mode": "none", "M": 0, "J": 0})
        ok = False
    out.update({"lam_lo": zc.lo_f(lam), "lam_hi": zc.hi_f(lam), "ran_cert": int(bool(ok))})
    iso = [pari.ellinit(x) for x in pari.ellisomat(E, 0, 1)[0]]
    isog = True
    for r in rows:
        F = pari.ellinit([int(x) for x in r["ainvs"].strip("[]").split(",")])
        if not any(pari.ellisisom(G, F) != 0 for G in iso):
            isog = False
    out["isog_ok"] = int(isog)
    out["seconds"] = f"{time.time() - t0:.2f}"
    return out


def summary_mode():
    files = sorted(glob.glob(os.path.join(zc.OUTDIR, "low_*of*.csv")))
    rows = []
    for f in files:
        with open(f) as fh:
            rows += list(csv.DictReader(fh))
    expect = load_classes()
    names = [r["cls"] for r in rows]
    fails = [r for r in rows if r["ran_cert"] != "1" or r["isog_ok"] != "1"]
    wbad = [r["cls"] for r in rows if (r["mode"] == "w+" and r["w_pari"] != "1") or
            (r["mode"] == "w-" and r["w_pari"] != "-1")]
    rbad = [r["cls"] for r in rows if (r["mode"] == "w+" and r["table_r_an"] != "0") or
            (r["mode"] == "w-" and r["table_r_an"] != "1")]
    nonc = [float(min(abs(float(r["lam_lo"])), abs(float(r["lam_hi"])))) for r in rows if r["ran_cert"] == "1"]
    summ = {
        "files": files,
        "classes": len(rows),
        "expected_classes": len(expect),
        "same_class_set": sorted(names) == sorted(expect),
        "duplicates": len(names) - len(set(names)),
        "curves_covered": sum(int(r["ncurves"]) for r in rows),
        "expected_curves": sum(len(v) for v in expect.values()),
        "mode_counts": {m: sum(1 for r in rows if r["mode"] == m) for m in ("w+", "w-", "none")},
        "certified": sum(1 for r in rows if r["ran_cert"] == "1"),
        "isog_ok": sum(1 for r in rows if r["isog_ok"] == "1"),
        "failures": len(fails),
        "min_abs_lam": min(nonc) if nonc else None,
        "w_pari_disagrees": wbad,
        "table_r_an_disagrees": rbad,
        "max_M": max(int(r["M"]) for r in rows) if rows else None,
        "max_seconds": max(float(r["seconds"]) for r in rows) if rows else None,
    }
    path = os.path.join(zc.OUTDIR, "low_summary.json")
    with open(path + ".part", "w") as fh:
        json.dump(summ, fh, indent=1)
    os.replace(path + ".part", path)
    fpath = os.path.join(zc.OUTDIR, "low_failures.csv")
    with open(fpath + ".part", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=FIELDS)
        wr.writeheader()
        for r in fails:
            wr.writerow(r)
    os.replace(fpath + ".part", fpath)
    print(json.dumps(summ, indent=1), flush=True)


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--summary":
        summary_mode()
        return
    if len(sys.argv) >= 3 and sys.argv[1] == "--classes":
        want = sys.argv[2].split(",")
        cls = load_classes()
        pari = zc.make_pari()
        cert = zc.Cert()
        for c in want:
            if c in cls:
                print(run_class(pari, cert, c, cls[c]), flush=True)
            else:
                print(c, "not in scope", flush=True)
        return
    W, K = int(sys.argv[1]), int(sys.argv[2])
    os.makedirs(zc.OUTDIR, exist_ok=True)
    final = os.path.join(zc.OUTDIR, f"low_{W}of{K}.csv")
    part = final + ".part"
    if os.path.exists(final):
        print(f"{final} exists, nothing to do", flush=True)
        return
    done = set()
    if os.path.exists(part):
        with open(part) as fh:
            done = {r["cls"] for r in csv.DictReader(fh)}
    cls = load_classes()
    todo = [c for c in cls if int(cls[c][0]["conductor"]) % K == W]
    pari = zc.make_pari()
    cert = zc.Cert()
    print(f"start shard {W}/{K}: {len(todo)} classes, {len(done)} already done", flush=True)
    new = not os.path.exists(part)
    with open(part, "a", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=FIELDS)
        if new:
            wr.writeheader()
        for i, c in enumerate(todo):
            if c in done:
                continue
            out = run_class(pari, cert, c, cls[c])
            wr.writerow(out)
            fh.flush()
            print(f"{i + 1}/{len(todo)} {c} mode={out['mode']} cert={out['ran_cert']} "
                  f"isog={out['isog_ok']} {out['seconds']}s", flush=True)
    os.replace(part, final)
    print(f"done shard {W}/{K} -> {final}", flush=True)


if __name__ == "__main__":
    main()
