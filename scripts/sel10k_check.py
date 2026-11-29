#!/usr/bin/env python3
"""Read-back checks of the 2-part data for 5000 <= N < 10000 (BSD.R01.FORM.P2.SEL10K).

Inputs (all finished outputs):
  data/bsd_verification.csv            class list (Cremona's tables), r_an, root numbers
  data/sel10k/sel10k_2part.csv          per-class rows of scripts/sel10k_2part.py
  data/sel10k/sel10k_8190a.out          rerun of class 8190a (scripts/sel10k_8190a.gp)
  data/sel10k/sel10k_ran2.out           out-of-scope classes (scripts/sel10k_ran2.gp)
  data/modsym_classes.csv               exact plus modular symbol {0,oo} per class

Every certified row is re-checked against the certification rule of the draft:
cubic_certified = 1, r2 = r_an, s = ord2_L, ord2_L recomputed exactly from
n0/den * tors^2/tam, the denominator den equal to the proven bound, the numerical
error below the stated threshold, the twist datum admissible, odd index of the point.
Output: data/sel10k/sel10k_check.json (written as .part, then renamed).
Usage (from bsd-research): python3 scripts/sel10k_check.py
"""
import csv
import json
import os
import re
from fractions import Fraction
from math import gcd

NMIN, NMAX = 5000, 10000
EXCLUDED = set("5117c 5302j 5335a 5854a 6124a 6358f 8092j 8954e 9024bd 9266a "
               "9386j 9585c 9747d 9882g".split())
OUT = "data/sel10k/sel10k_check.json"


def class_of(label):
    return re.match(r"(\d+[a-z]+)", label).group(1)


def v2(q):
    q = Fraction(q)
    if q == 0:
        raise ValueError("v2 of 0")
    n, d, v = q.numerator, q.denominator, 0
    while n % 2 == 0:
        n //= 2; v += 1
    while d % 2 == 0:
        d //= 2; v -= 1
    return v


def squarefree(n):
    n = abs(n); p = 2
    while p * p <= n:
        if n % (p * p) == 0:
            return False
        p += 1
    return True


def is_square_mod(a, m):
    a %= m
    return any((x * x - a) % m == 0 for x in range(m))


def twist_ok(D, N):
    # D < -4, odd fundamental (D = 1 mod 4 squarefree), gcd(D, N) = 1, D square mod 4N
    return (D < -4 and D % 2 != 0 and D % 4 == 1 and squarefree(D) and gcd(D, N) == 1
            and is_square_mod(D, 4 * N))


def check_row(d, ran, N):
    """d: dict of string fields. Returns list of failures (empty = certified)."""
    f = []
    i = lambda k: int(d[k])
    if d["cubic_certified"] != "1": f.append("cubic")
    if i("r2") != ran: f.append("r2")
    if d["s"] != d["ord2_L"]: f.append("s")
    n0, den, T, tam = i("n0"), i("den"), i("tors"), i("tam")
    if n0 == 0: f.append("n0=0")
    if den <= 0: f.append("den")
    if v2(Fraction(n0, den) * T * T / tam) != i("ord2_L"): f.append("ord2 recompute")
    if ran == 0:
        if i("root") != 1: f.append("root")
        if den != i("ninf") * i("M0") * i("g"): f.append("den formula 0")
        if i("err_log10") > -31: f.append("err0")
    else:
        if i("root") != -1: f.append("root")
        j, D, L = i("twist_int"), i("twist_D"), i("log10M2")
        if j == 0: f.append("j=0")
        if not twist_ok(D, N): f.append("twist D")
        if den != 16 * i("M0") * abs(j): f.append("den formula 1")
        if i("err_log10") > -(L + 21): f.append("err1")
        if i("digits") < L + 40: f.append("digits")
        if d["odd_index"] != "1": f.append("odd index")
    return f


def main():
    table = {}
    classes = {}
    with open("data/bsd_verification.csv", newline="") as fh:
        for r in csv.DictReader(fh):
            n = int(r["conductor"])
            if NMIN <= n < NMAX:
                table[r["label"]] = r
                classes.setdefault(class_of(r["label"]), []).append(r)
    res = {"classes_in_range": len(classes), "curves_in_range": len(table)}
    ran_of = {}
    for c, rs in classes.items():
        s = {r["r_an"] for r in rs}
        assert len(s) == 1, c
        ran_of[c] = int(s.pop())
    low = {c for c in classes if ran_of[c] <= 1}
    high = {c for c in classes if ran_of[c] >= 2}
    res["classes_r_an_le_1"] = len(low)
    res["classes_r_an_ge_2"] = len(high)
    res["excluded_all_in_range_r_an_0"] = all(c in classes and ran_of[c] == 0 for c in EXCLUDED)
    scope = low - EXCLUDED
    res["classes_in_scope"] = len(scope)

    with open("data/sel10k/sel10k_2part.csv", newline="") as fh:
        rows = {r["class"]: r for r in csv.DictReader(fh)}
    res["rows"] = len(rows)
    res["rows_equal_scope"] = set(rows) == scope
    failures = {}
    certified = 0
    status = {}
    cross = {"tors": 0, "tam": 0, "sha_an_ord2": 0, "ainvs": 0}
    for c in sorted(scope):
        r = rows[c]
        status[r["status"]] = status.get(r["status"], 0) + 1
        if r["status"] != "certified":
            continue
        N = int(r["conductor"])
        f = check_row(r, ran_of[c], N)
        lab = r["curve"]
        if class_of(lab) != c or lab not in table: f.append("curve label")
        else:
            t = table[lab]
            if t["ainvs"] != r["ainvs"]: cross["ainvs"] += 1; f.append("ainvs")
            if int(t["torsion"]) != int(r["tors"]): cross["tors"] += 1
            if int(t["tamagawa_prod"]) != int(r["tam"]): cross["tam"] += 1
            if v2(Fraction(int(t["sha_round"]))) != int(r["ord2_L"]): cross["sha_an_ord2"] += 1
        if f:
            failures[c] = f
        else:
            certified += 1
    res["status_in_csv"] = status
    res["rows_certified_rechecked"] = certified
    res["row_check_failures"] = failures
    res["crosscheck_mismatches_vs_table"] = cross

    # class 8190a, rerun
    d = {}
    with open("data/sel10k/sel10k_8190a.out") as fh:
        for line in fh:
            m = re.match(r"(\w+) = (.*)$", line.strip())
            if m:
                d[m.group(1)] = m.group(2)
    f8 = check_row(d, 1, 8190)
    t = table["8190a1"]
    if t["ainvs"] != "[1, -1, 0, 30, 0]": f8.append("ainvs")
    res["8190a_rerun_failures"] = f8
    res["8190a_rerun"] = {k: d[k] for k in ("r2", "s", "ord2_L", "n0", "den", "twist_D",
                                            "twist_int", "point", "err_log10", "log10M2")}

    # out-of-scope classes
    ms = {}
    with open("data/modsym_classes.csv", newline="") as fh:
        for r in csv.DictReader(fh):
            ms[r["conductor"] + r["class"]] = r
    ran2 = {}
    with open("data/sel10k/sel10k_ran2.out") as fh:
        txt = fh.read()
    for m in re.finditer(r"^(\d+[a-z]+)1 N=\d+ root=1 .* L1_zero=(\d)$", txt, re.M):
        ran2[m.group(1)] = m.group(2) == "1"
    rank3 = "part_b_rank_ge_3 = 1" in txt
    ok_hi, how = {}, {"modsym_exact_zero": 0, "lemma_R0_numerical_zero": 0, "rank_ge_3": 0}
    for c in sorted(high):
        root = {r["root_number"] for r in classes[c]}
        assert len(root) == 1
        root = root.pop()
        if root == "1" and ms.get(c, {}).get("L1_vanishes_exactly") == "1":
            how["modsym_exact_zero"] += 1
        elif root == "1" and ran2.get(c):
            how["lemma_R0_numerical_zero"] += 1
        elif c == "5077a" and rank3:
            how["rank_ge_3"] += 1
        else:
            ok_hi[c] = "not justified"
    res["out_of_scope_justification"] = how
    res["out_of_scope_unjustified"] = ok_hi
    res["ALL_OK"] = (res["rows_equal_scope"] and res["excluded_all_in_range_r_an_0"]
                     and not failures and certified == len(scope) - 1
                     and status.get("certified", 0) == len(scope) - 1
                     and set(c for c in scope if rows[c]["status"] != "certified") == {"8190a"}
                     and not f8 and not ok_hi)
    tmp = OUT + ".part"
    with open(tmp, "w") as fh:
        json.dump(res, fh, indent=1)
    os.replace(tmp, OUT)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
