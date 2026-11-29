#!/usr/bin/env python3
"""Certified 2-descent bounds b_1, b_2 for isogeny classes of conductor < 10^4.

For each isogeny class in scope (default: the classes of data/bsd_verification.csv whose
numerical r_an is >= 2; every class with --all; or the class labels listed in a file given
with --classes), the
curves of the class are tried in label order. For a curve E_0 (PARI/GP 2.19.1):

  - the model is checked minimal (ellglobalred(E_0)[2] == [1,0,0,0]) and of conductor N;
  - w = ellrootno(E_0), exact (product of local root numbers);
  - T = dim_F2 E_0(Q)[2] from elltors (number of even invariants of the torsion group);
  - Er = ellrankinit(E_0); every degree-3 entry of Er[3] (the bnf of a cubic factor of the
    2-division polynomial) is certified by bnfcertify (answer 1 = GRH removed);
  - [r1, r2, s, L] = ellrank(Er). By the manual (entry ellrank, "Technical explanation"),
    r2 = C - T - s with C = dim_F2 Sel_2(E_0/Q) and s the F_2-rank of Sha[2]/2Sha[4].
    Hence b_1 = C - T = r2 + s and b_2 = b_1 - s = r2.

Certificate for the class: bound = 2 if w = +1, bound = 3 if w = -1;
  k = 1 if b_1 <= bound (no Cassels-Tate input), else k = 2 if b_2 <= bound,
  both only for a curve whose cubic fields are all certified. The first curve with a
  k = 1 certificate is used; otherwise the first curve with a k = 2 certificate.
Also recorded per class: the ellisomat check (the curves of the class in the input are
exactly the Q-isomorphism classes of ellisomat(E_1)), and that w is the same for every curve
of the class.

Status per class: certified (k in {1,2}), not_certified, error.

Single process, nbthreads 1, no multiprocessing. Resumable: classes already in OUT.part
are skipped; one row per class is appended and flushed; a progress line is printed every
25 classes. When every class in scope has a row, OUT.part is renamed to OUT and the summary
OUT.summary.json is written (via a .part file as well).

Usage (from bsd-research):
  python3 scripts/sel2_bound10k.py OUT.csv [--all | --classes FILE] [--shard W K] [--limit M]
(--all: every class of the input, as a fallback for classes without an r_an <= 1 exclusion;
a certificate (ii) is valid for a class whatever its r_an, since it only bounds the corank
for the curves with r_an >= 2.)
Stack: PARI_STACK_MB or STACK_MB (default 1000), capped at 3686.
"""
import csv
import json
import os
import re
import sys
import time

INPUT = "data/bsd_verification.csv"
CURVE_TIMEOUT = 1800  # seconds per curve
FIELDS = ["class", "conductor", "r_an_num", "root_csv", "curves_in_class", "iso_ok",
          "root", "root_all_equal", "bound", "status", "k", "curve", "ainvs", "minimal",
          "N_ok", "T", "ncubic", "cubic_certified", "r1", "r2", "s", "b1", "b2",
          "attempts", "ms", "gp_version"]

GP_DEFS = [r"""
sb_curve(avec, N) =
{
  my(E = ellinit(avec), gr = ellglobalred(E), t = elltors(E)[2], T = 0, Er, vb,
     ncub = 0, cert = 1, rk, t0 = getabstime());
  for (i = 1, #t, if (t[i] % 2 == 0, T++));
  Er = ellrankinit(E); vb = Er[3];
  for (k = 1, #vb,
    if (poldegree(vb[k].pol) == 3, ncub++;
      if (bnfcertify(vb[k]) != 1, cert = 0)));
  rk = ellrank(Er);
  [gr[2] == [1, 0, 0, 0], gr[1] == N, ellrootno(E), T, ncub, cert,
   rk[1], rk[2], rk[3], getabstime() - t0];
}""", r"""
sb_iso(avecs) =
{
  my(E1 = ellinit(avecs[1]), L = ellisomat(E1, 0, 1)[1], used = vector(#L), ok = (#L == #avecs));
  if (!ok, return(0));
  for (i = 1, #avecs,
    my(E = ellinit(avecs[i]), hit = 0);
    for (j = 1, #L, if (!used[j] && ellisisom(E, ellinit(L[j])) != 0,
      used[j] = 1; hit = 1; break));
    if (!hit, return(0)));
  1;
}""",
    r"""sb_root(avecs) = vector(#avecs, i, ellrootno(ellinit(avecs[i])));"""]


def class_of(label):
    return re.match(r"(\d+[a-z]+)", label).group(1)


def curve_key(label):
    return int(re.match(r"\d+[a-z]+(\d+)$", label).group(1))


def cond_of(c):
    return int(re.match(r"\d+", c).group(0))


def load():
    classes = {}
    with open(INPUT, newline="") as fh:
        for r in csv.DictReader(fh):
            classes.setdefault(class_of(r["label"]), []).append(r)
    for c in classes:
        classes[c].sort(key=lambda r: curve_key(r["label"]))
    return classes


def main():
    args = sys.argv[1:]
    shard, listfile, limit, allc = None, None, None, False
    if "--all" in args:
        args.remove("--all"); allc = True
    if "--shard" in args:
        i = args.index("--shard"); shard = (int(args[i + 1]), int(args[i + 2])); del args[i:i + 3]
    if "--classes" in args:
        i = args.index("--classes"); listfile = args[i + 1]; del args[i:i + 2]
    if "--limit" in args:
        i = args.index("--limit"); limit = int(args[i + 1]); del args[i:i + 2]
    out = args[0]
    part = out + ".part"
    stack_mb = min(int(os.environ.get("PARI_STACK_MB", os.environ.get("STACK_MB", "1000"))), 3686)

    import cypari2
    from cysignals.signals import AlarmInterrupt, SignalError
    pari = cypari2.Pari()
    pari.allocatemem(256 * 10**6, stack_mb * 10**6)
    pari("default(nbthreads, 1)")
    pari("default(realprecision, 38)")
    for defn in GP_DEFS:
        pari(defn)
    version = str(pari("version()"))

    classes = load()
    if listfile:
        with open(listfile) as fh:
            keys = [ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")]
        missing = [c for c in keys if c not in classes]
        if missing:
            sys.exit(f"classes not in {INPUT}: {missing[:10]}")
    elif allc:
        keys = list(classes)
    else:
        keys = [c for c, rs in classes.items() if int(rs[0]["r_an"]) >= 2]
    keys = sorted(set(keys), key=lambda c: (cond_of(c), len(c), c))
    if shard:
        keys = [c for c in keys if cond_of(c) % shard[1] == shard[0]]
    if limit:
        keys = keys[:limit]

    if os.path.exists(out):
        print(f"{out} exists (complete); nothing to do", flush=True)
        return
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    done = set()
    if os.path.exists(part):
        with open(part, newline="") as fh:
            done = {r["class"] for r in csv.DictReader(fh)}
    new_file = not os.path.exists(part) or os.path.getsize(part) == 0
    fh = open(part, "a", newline="")
    w = csv.DictWriter(fh, fieldnames=FIELDS, restval="")
    if new_file:
        w.writeheader(); fh.flush()

    t_start = time.time()
    todo = [c for c in keys if c not in done]
    print(f"start: {len(keys)} classes in scope, {len(todo)} to do, stack {stack_mb} MB, "
          f"PARI {version}", flush=True)
    for n_done, c in enumerate(todo, 1):
        rs = classes[c]
        N = cond_of(c)
        avecs = [r["ainvs"] for r in rs]
        row = {"class": c, "conductor": N, "r_an_num": rs[0]["r_an"],
               "root_csv": rs[0]["root_number"], "curves_in_class": len(rs),
               "gp_version": version}
        t0 = time.time()
        try:
            row["iso_ok"] = int(pari(f"sb_iso([{','.join(avecs)}])"))
            roots = [int(x) for x in pari(f"sb_root([{','.join(avecs)}])")]
            row["root"] = roots[0]
            row["root_all_equal"] = int(len(set(roots)) == 1)
        except (Exception, SignalError) as exc:
            row["status"] = "error: " + re.sub(r"\s+", " ", str(exc))[:100]
            w.writerow(row); fh.flush(); continue
        bound = 2 if row["root"] == 1 else 3
        row["bound"] = bound
        attempts, best, best_k = [], None, None
        for r in rs:
            lab = r["label"]
            try:
                v = pari(f"alarm({CURVE_TIMEOUT}, sb_curve({r['ainvs']}, {N}))")
                d = dict(zip(["minimal", "N_ok", "root_c", "T", "ncubic", "cubic_certified",
                              "r1", "r2", "s", "ms"], [int(x) for x in v]))
            except AlarmInterrupt:
                attempts.append(f"{lab}:timeout:{CURVE_TIMEOUT}s"); continue
            except (Exception, SignalError) as exc:
                attempts.append(f"{lab}:error:" + re.sub(r"\s+", " ", str(exc))[:80]); continue
            d["b1"] = d["r2"] + d["s"]
            d["b2"] = d["r2"]
            valid = (d["minimal"] == 1 and d["N_ok"] == 1 and d["root_c"] == row["root"]
                     and d["cubic_certified"] == 1)
            attempts.append(f"{lab}:b1={d['b1']}:b2={d['b2']}:T={d['T']}:"
                            f"cert={d['cubic_certified']}:valid={int(valid)}")
            k = None
            if valid and d["b1"] <= bound:
                k = 1
            elif valid and d["b2"] <= bound:
                k = 2
            if k is not None and (best_k is None or k < best_k):
                best, best_k = (lab, r["ainvs"], d), k
            if best_k == 1:
                break
        row["attempts"] = ";".join(attempts)
        if best is not None and row["iso_ok"] == 1 and row["root_all_equal"] == 1:
            row["status"], row["k"] = "certified", best_k
        else:
            row["status"] = "not_certified"
        if best is not None:
            lab, avec, d = best
            row["curve"], row["ainvs"] = lab, avec
            for key in ("minimal", "N_ok", "T", "ncubic", "cubic_certified", "r1", "r2", "s",
                        "b1", "b2"):
                row[key] = d[key]
        row["ms"] = int(1000 * (time.time() - t0))
        w.writerow(row); fh.flush()
        if n_done % 25 == 0 or n_done == len(todo):
            print(f"progress: {n_done}/{len(todo)} classes this run, last {c}, "
                  f"{time.time() - t_start:.0f} s", flush=True)
    fh.close()

    with open(part, newline="") as fh:
        rows = list(csv.DictReader(fh))
    have = {r["class"] for r in rows}
    if not set(keys) <= have or len(rows) != len(have):
        print(f"incomplete: {len(have & set(keys))}/{len(keys)} classes; {part} kept", flush=True)
        return
    os.replace(part, out)
    summ = {"output": out, "classes_in_scope": len(keys), "rows": len(rows),
            "scope": listfile or ("all classes of " + INPUT if allc
                                  else "numerical r_an >= 2 in " + INPUT), "shard": shard,
            "scope_r_an_ge_2_certified": sum(1 for r in rows if int(r["r_an_num"]) >= 2
                                             and r["status"] == "certified"),
            "scope_r_an_ge_2_rows": sum(1 for r in rows if int(r["r_an_num"]) >= 2),
            "by_status": {}, "by_k": {}, "by_bound": {},
            "iso_ok_all": all(r["iso_ok"] == "1" for r in rows),
            "root_all_equal_all": all(r["root_all_equal"] == "1" for r in rows),
            "root_agrees_csv_all": all(r["root"] == r["root_csv"] for r in rows),
            "not_certified": [r["class"] for r in rows if r["status"] != "certified"],
            "ncubic_used": sum(1 for r in rows if r["ncubic"] not in ("", "0")),
            "seconds_last_run": round(time.time() - t_start, 1), "gp_version": version}
    for r in rows:
        summ["by_status"][r["status"]] = summ["by_status"].get(r["status"], 0) + 1
        summ["by_k"][r["k"] or "none"] = summ["by_k"].get(r["k"] or "none", 0) + 1
        summ["by_bound"][r["bound"]] = summ["by_bound"].get(r["bound"], 0) + 1
    with open(out + ".summary.json.part", "w") as fs:
        json.dump(summ, fs, indent=1)
    os.replace(out + ".summary.json.part", out + ".summary.json")
    print(json.dumps({k: summ[k] for k in ("rows", "by_status", "by_k", "not_certified")}),
          flush=True)


if __name__ == "__main__":
    main()
