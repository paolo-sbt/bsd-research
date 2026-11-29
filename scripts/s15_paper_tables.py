#!/usr/bin/env python3
"""s15_paper_tables.py - counts, tables and figures of the paper from the coverage outputs.

  python3 scripts/s15_paper_tables.py [--src DIR] [--out DIR]
  run from bsd-research/ or from the folder that contains it. One thread, no multiprocessing.

Inputs
  --src (default data/s15): coverage_K.csv and generic_K.csv, K = 0..3 (s15_coverage.py)
  data/bsd_verification.csv: analytic rank, curves per class, #Sha_an (curve 1 of each class)
Outputs, in --out (default paper/generated), each written as .part and renamed:
  counts.tex                   macros NcurvesAll ... NpairsClosed
  table_rank.tex, table_sha.tex, table_conductor.tex, table_exceptions_summary.tex, table_methods.tex
  fig_sha.pdf, fig_methods.pdf
and, in --src, exceptions_list.csv (curve, class, p, code, reason) for every pair that is not closed.
If an input is missing the affected macros and table cells are \\textbf{??} and a warning is printed.

Definitions
  All, Rzero, Rone: classes (curves) with conductor below 10000 and analytic rank 0, 1, from the
                    verification table; New: the same with 5000 <= N < 10000.
  Class status (New only): exception if some pair of the class is an exception, or the generic row
  (primes outside P_C) is not closed or conditional, or the class has no interval certificate for
  its rank; else conditional if some pair or the generic row is conditional; else closed.
  Closed pairs include rows whose gaps are all listed in accepted_gaps.txt (see s15_coverage.py).
  fig_methods: for each prime group the curve-weighted share of classes by the method that closes
  the pair; with several pairs in the group (p >= 11) the class takes the weakest status and, if all
  are closed, the rule of highest cost (C1, B2, tier A, CM, generic); a prime outside P_C uses the
  generic rule of the class.
"""
import argparse, collections, csv, os, re, sys

CODE_REASON = {
    "E-ADD0": "rank 0, odd additive prime, no certified index of a rank 1 twist",
    "E-IDX": "prime divides the Heegner index for every discriminant tried",
    "E-LB": "ord$_p$ of the analytic Sha order is at least 2 and no lower bound is available",
    "E-TORS": "E[p] reducible with a rational p-torsion point in the isogeny class",
    "E-REDUC": "E[p] reducible without rational torsion, no rule applies",
    "E-SS3": "p = 3 supersingular with a_3 = $\\pm 3$",
    "E-NORAM": "ordinary prime with unramified E[p], no rule applies",
    "E-CM": "CM class: p = 3 with field Q($\\sqrt{-3}$), or bad or ramified prime",
    "E-P2": "2-part not established",
    "E-INPUT": "a required input is missing",
    "anomaly": "analytic Sha order inconsistent with the proved bound",
}
P2_REASON = {
    "r1_open": "rank 1 class, no 2-part lemma",
    "r1_nopair": "rank 1, no discriminant with pinned index k and j (rule P2r1 not applicable)",
    "r1_nosat": "rank 1, saturation certificate not obtained",
    "sel_gt": "2-Selmer bound beyond torsion is positive",
    "sha2_even": "ord$_2$ of the analytic Sha order is positive",
    "anomaly": "descent exact but ord$_2$ of the analytic Sha order is positive (contradicts the conjecture)",
    "curve_mismatch": "descent, period and L-value rows are not for the same curve",
    "zero_n": "pinned numerator is zero",
    "nopin": "period not pinned",
    "nodescent": "no exact 2-descent row",
}
warned = set()


def warn(msg):
    if msg not in warned:
        warned.add(msg)
        print("warning: " + msg, file=sys.stderr)


def read_csv(path):
    if not os.path.exists(path):
        return None
    with open(path) as f:
        return list(csv.DictReader(l for l in f if not l.startswith("#")))


def fmt(n):
    if n is None:
        return "\\textbf{??}"
    n = int(n)
    return str(n) if n < 10000 else f"{n // 1000}\\,{n % 1000:03d}"


def write_atomic(path, text):
    with open(path + ".part", "w") as f:
        f.write(text)
    os.rename(path + ".part", path)


def class_split(label):
    m = re.match(r"(\d+[a-z]+)(\d+)$", label)
    return m.group(1), int(m.group(2))


def esc(s):
    return s.replace("|", "\\textbar{}").replace("_", "\\_")


# ------------------------------------------------------------------ loading
def load_ver():
    rows = read_csv("bsd-research/data/bsd_verification.csv")
    if rows is None:
        warn("data/bsd_verification.csv missing")
        return None
    cls = {}
    for r in rows:
        N = int(r["conductor"])
        if N >= 10000 or int(r["r_an"]) > 1:
            continue
        c, k = class_split(r["label"])
        d = cls.setdefault(c, {"N": N, "r": int(r["r_an"]), "curves": [], "sha": None})
        d["curves"].append((k, r["label"]))
        if k == 1:
            try:
                if r["sha_is_square"] == "1" and float(r["sha_err"]) < 1e-6:
                    d["sha"] = int(r["sha_round"])
            except Exception:
                pass
    for d in cls.values():
        d["curves"] = [l for _, l in sorted(d["curves"])]
    return cls


def load_cov(src):
    cov, gen = [], []
    for k in range(4):
        a = read_csv(os.path.join(src, f"coverage_{k}.csv"))
        b = read_csv(os.path.join(src, f"generic_{k}.csv"))
        if a is None or b is None:
            warn(f"coverage outputs missing in {src}")
            return None, None
        cov += a
        gen += b
    return cov, {r["class"]: r for r in gen}


def class_status(c, pairs, g):
    """closed / conditional / exception for a class of the new range"""
    if g is None or g["generic_status"] in ("rank_uncertified", "E-INPUT"):
        return "exception"
    if not pairs:
        return "exception"
    sts = {r["status"] for r in pairs} | {g["generic_status"]}
    if "exception" in sts or not sts <= {"closed", "conditional"}:
        res = "exception"
    else:
        res = "conditional" if "conditional" in sts else "closed"
    if g.get("class_status") and g["class_status"] != res:
        warn(f"class_status column disagrees with the pair rows for class {c}")
    return res


# ------------------------------------------------------------------ tables
def tab(cols, header, rows, extra=""):
    out = ["\\begin{tabular}{" + cols + "}", "\\toprule", " & ".join(header) + " \\\\", "\\midrule"]
    for r in rows:
        out.append(r)
    out += ["\\bottomrule", "\\end{tabular}", ""]
    return "\n".join(out)


def rowtex(cells):
    return " & ".join(cells) + " \\\\"


def main():
    start = os.getcwd()
    if not os.path.isdir("bsd-research") and os.path.isdir("data/lbcert"):
        os.chdir("..")
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="bsd-research/data/s15")
    ap.add_argument("--out", default="bsd-research/paper/generated")
    a = ap.parse_args()
    if os.getcwd() != start:
        for k in ("src", "out"):
            v = getattr(a, k)
            if not os.path.isabs(v) and not v.startswith("bsd-research/"):
                setattr(a, k, os.path.relpath(os.path.join(start, v), os.getcwd()))
    os.makedirs(a.out, exist_ok=True)
    ver = load_ver()
    cov, gen = load_cov(a.src)
    Q = "\\textbf{??}"

    # ---------------------------------------------------------- per class
    ranks = {0: [], 1: []}
    new = {}
    if ver is not None:
        for c, d in ver.items():
            ranks[d["r"]].append(c)
            if d["N"] >= 5000:
                new[c] = d
    pairs_by = collections.defaultdict(list)
    status = {}
    if cov is not None:
        for r in cov:
            pairs_by[r["class"]].append(r)
        for c in new:
            status[c] = class_status(c, pairs_by.get(c, []), gen.get(c))
    ncur = lambda cl: sum(len(ver[c]["curves"]) for c in cl) if ver is not None else None
    ncls = lambda cl: len(cl) if ver is not None else None
    allc = list(ver) if ver is not None else []
    newr = {r: [c for c in ranks[r] if c in new] for r in (0, 1)}
    cnt = collections.Counter(status.values()) if cov is not None else None
    cur = collections.Counter()
    if cov is not None:
        for c, s in status.items():
            cur[s] += len(ver[c]["curves"])
    pc = collections.Counter(r["status"] for r in cov) if cov is not None else None
    M = {
        "NcurvesAll": ncur(allc), "NclassesAll": ncls(allc),
        "NcurvesRzero": ncur(ranks[0]), "NclassesRzero": ncls(ranks[0]),
        "NcurvesRone": ncur(ranks[1]), "NclassesRone": ncls(ranks[1]),
        "NclassesNew": ncls(list(new)), "NcurvesNew": ncur(list(new)),
        "NclassesClosed": cnt["closed"] if cnt is not None else None,
        "NcurvesClosed": cur["closed"] if cnt is not None else None,
        "NclassesConditional": cnt["conditional"] if cnt is not None else None,
        "NcurvesConditional": cur["conditional"] if cnt is not None else None,
        "NclassesException": cnt["exception"] if cnt is not None else None,
        "NcurvesException": cur["exception"] if cnt is not None else None,
        "NpairsExc": pc["exception"] if pc is not None else None,
        "NpairsCond": pc["conditional"] if pc is not None else None,
        "NpairsClosed": pc["closed"] if pc is not None else None,
    }
    txt = "% generated by scripts/s15_paper_tables.py from data; do not edit\n"
    txt += "".join("\\newcommand{\\%s}{%s}\n" % (k, fmt(v)) for k, v in M.items())
    write_atomic(os.path.join(a.out, "counts.tex"), txt)

    # ---------------------------------------------------------- table_rank
    rows = []
    for r in (0, 1):
        cl = ranks[r]
        nc = newr[r]
        cells = [str(r), fmt(ncls(cl)), fmt(ncur(cl)), fmt(ncls(nc))]
        for s in ("closed", "conditional", "exception"):
            cells.append(fmt(sum(1 for c in nc if status.get(c) == s)) if cov is not None else Q)
        rows.append(rowtex(cells))
    tot = [("total"), fmt(ncls(allc)), fmt(ncur(allc)), fmt(ncls(list(new)))]
    for s in ("closed", "conditional", "exception"):
        tot.append(fmt(cnt[s]) if cnt is not None else Q)
    rows += ["\\midrule", rowtex(tot)]
    write_atomic(os.path.join(a.out, "table_rank.tex"),
                 tab("rrrrrrr", ["$r_{\\mathrm{an}}$", "classes $N<10^4$", "curves $N<10^4$",
                                 "classes $N\\ge 5000$", "closed", "conditional", "exception"], rows))

    # ---------------------------------------------------------- table_sha
    def bucket(v):
        if v is None:
            return "n/a"
        return v if v < 100 else 100
    buckets = collections.defaultdict(lambda: [0, 0, 0])      # [r0, r1, exception classes]
    for c, d in new.items():
        b = bucket(d["sha"])
        buckets[b][d["r"]] += 1
        if status.get(c) == "exception":
            buckets[b][2] += 1
    order = sorted(k for k in buckets if isinstance(k, int)) + (["n/a"] if "n/a" in buckets else [])
    rows = []
    for k in order:
        lab = "$\\ge 100$" if k == 100 else ("not reliable" if k == "n/a" else str(k))
        v = buckets[k]
        rows.append(rowtex([lab, fmt(v[0]), fmt(v[1]), fmt(v[0] + v[1]),
                            fmt(v[2]) if cov is not None else Q]))
    if ver is None:
        rows = [rowtex([Q] * 5)]
    write_atomic(os.path.join(a.out, "table_sha.tex"),
                 tab("lrrrr", ["$\\#\\mathrm{Sha}_{\\mathrm{an}}$", "$r=0$", "$r=1$", "classes", "exception classes"], rows))

    # ---------------------------------------------------------- table_conductor
    rows = []
    for lo in range(5000, 10000, 1000):
        cl = [c for c, d in new.items() if lo <= d["N"] < lo + 1000]
        cells = [f"{lo}--{lo + 999}", fmt(ncls(cl)), fmt(ncur(cl))]
        for s in ("closed", "conditional", "exception"):
            cells.append(fmt(sum(1 for c in cl if status.get(c) == s)) if cov is not None else Q)
        rows.append(rowtex(cells))
    write_atomic(os.path.join(a.out, "table_conductor.tex"),
                 tab("lrrrrr", ["conductor", "classes", "curves", "closed", "conditional", "exception"], rows))

    # ---------------------------------------------------------- exceptions summary
    if cov is not None:
        bycode = collections.defaultdict(lambda: [0, set()])
        for r in cov:
            if r["status"] != "exception":
                continue
            code = r["code"]
            if code == "E-P2":
                m = re.search(r"reason=(\w+)", r["note"])
                if not m and r["r"] == "1":
                    code = "E-P2:r1_" + ("nopair" if "no_pair" in (r["note"] + r.get("hyp", "")) else "nosat")
                else:
                    code = "E-P2:" + (m.group(1) if m else "?")
            bycode[code][0] += 1
            bycode[code][1].add(r["class"])
        gcodes = collections.Counter(("E-RANK" if g["generic_status"] == "rank_uncertified" else g["generic_status"])
                                     for c, g in gen.items() if g["generic_status"] not in ("closed", "conditional"))
        rows = []
        for code in sorted(bycode):
            base = code.split(":")[0]
            if ":" in code:
                reason = P2_REASON.get(code.split(":")[1], code.split(":")[1])
                lab = "\\quad\\texttt{" + base + "} (" + code.split(":")[1].replace("_", "\\_") + ")"
            else:
                reason, lab = CODE_REASON.get(code, ""), "\\texttt{" + esc(code) + "}"
            rows.append(rowtex([lab, fmt(bycode[code][0]), fmt(len(bycode[code][1])), reason]))
        for code, n in sorted(gcodes.items()):
            reason = "no interval certificate for the analytic rank" if code == "E-RANK" \
                else "generic rule: a required input is missing"
            rows.append(rowtex(["\\texttt{" + esc(code) + "} (generic row)", "--", fmt(n), reason]))
        if not rows:
            rows = [rowtex(["none", "0", "0", ""])]
    else:
        rows = [rowtex([Q, Q, Q, Q])]
    write_atomic(os.path.join(a.out, "table_exceptions_summary.tex"),
                 tab("lrrp{7.5cm}", ["code", "pairs", "classes", "reason"], rows))

    # ---------------------------------------------------------- methods
    groups = ["2", "3", "5", "7", ">=11"]
    gl = {"2": "$2$", "3": "$3$", "5": "$5$", "7": "$7$", ">=11": "$\\ge 11$"}
    gof = lambda p: str(p) if p in (2, 3, 5, 7) else ">=11"
    if cov is not None:
        tabl = collections.defaultdict(lambda: collections.Counter())
        for r in cov:
            if not r["p"]:
                continue
            g = gof(int(r["p"]))
            if r["status"] == "closed":
                tabl[r["rule"]][g] += 1
            else:
                tabl["~" + r["status"]][g] += 1
        rules = sorted(k for k in tabl if not k.startswith("~"))
        rows = [rowtex([esc(k)] + [fmt(tabl[k][g]) for g in groups]) for k in rules]
        rows.append("\\midrule")
        rows.append(rowtex(["conditional"] + [fmt(tabl["~conditional"][g]) for g in groups]))
        rows.append(rowtex(["exception"] + [fmt(tabl["~exception"][g]) for g in groups]))
    else:
        rows = [rowtex([Q] * 6)]
    write_atomic(os.path.join(a.out, "table_methods.tex"),
                 tab("lrrrrr", ["rule"] + [gl[g] for g in groups], rows))

    # ---------------------------------------------------------- figures
    figures(a.out, ver, new, cov, gen, pairs_by, status)

    # ---------------------------------------------------------- exceptions_list.csv
    if cov is not None and ver is not None:
        p = os.path.join(a.src, "exceptions_list.csv")
        with open(p + ".part", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["curve", "class", "p", "code", "reason"])
            n = 0
            for r in cov:
                if r["status"] == "closed" or r["class"] not in ver:
                    continue
                code = r["code"] or "conditional"
                reason = r["note"] if r["code"] else f"rule {r['rule']} applies; unresolved: {r['gaps']}"
                for lab in ver[r["class"]]["curves"]:
                    w.writerow([lab, r["class"], r["p"], code, reason])
                    n += 1
            for c, g in gen.items():
                if g["generic_status"] == "closed" or c not in ver:
                    continue
                code = {"rank_uncertified": "E-RANK", "conditional": "conditional"}.get(g["generic_status"], g["generic_status"])
                reason = g["inputs"] if g["generic_status"] != "conditional" else \
                    f"generic rule {g['generic_rule']} applies; unresolved: {g['gaps']}"
                for lab in ver[c]["curves"]:
                    w.writerow([lab, c, "generic", code, reason])
                    n += 1
            f.write(f"#complete 5000 9999\n")
        os.rename(p + ".part", p)
        print("exceptions_list.csv:", n, "rows")
    else:
        warn("exceptions_list.csv not written (inputs missing)")
    print("macros:", {k: v for k, v in M.items()})


# ------------------------------------------------------------------ figures
def figures(out, ver, new, cov, gen, pairs_by, status):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                         "pdf.fonttype": 42})
    # ---- fig_sha: classes by #Sha_an (curve 1), new range
    fig, ax = plt.subplots(figsize=(5.2, 3.0))
    if ver is not None:
        vals = collections.Counter()
        for c, d in new.items():
            if d["sha"] is not None:
                vals[(d["sha"], d["r"])] += 1
        xs = sorted({v for v, _ in vals})
        pos = {v: i for i, v in enumerate(xs)}
        wd = 0.4
        for r, col, lab in ((0, "#0072B2", "$r=0$"), (1, "#D55E00", "$r=1$")):
            ax.bar([pos[v] + (r - 0.5) * wd for v in xs], [vals[(v, r)] for v in xs], wd, color=col, label=lab)
        ax.set_yscale("log")
        ax.set_xticks(range(len(xs)))
        ax.set_xticklabels([str(v) for v in xs], rotation=90, fontsize=7)
        ax.set_xlabel("analytic order of Sha (curve 1 of the class)")
        ax.set_ylabel("classes")
        ax.legend(frameon=False)
    else:
        ax.text(0.5, 0.5, "data pending", ha="center", va="center", transform=ax.transAxes)
        ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(os.path.join(out, "fig_sha.pdf.part"), format="pdf")
    plt.close(fig)
    os.rename(os.path.join(out, "fig_sha.pdf.part"), os.path.join(out, "fig_sha.pdf"))
    # ---- fig_methods
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    if cov is not None and ver is not None:
        cats = ["2-part rule", "tier A", "B2", "C1 / CM1i", "CM rules", "generic rule", "conditional",
                "exception"]
        colors = ["#009E73", "#0072B2", "#56B4E9", "#E69F00", "#CC79A7", "#999999", "#F0E442", "#D55E00"]
        cost = {"P2r0": 0, "A": 1, "B2": 2, "C": 4, "CM": 3, "G": -1}

        def meth(rule):
            for k in rule.split("|"):
                if k in ("P2r0", "P2r0e"):
                    return "P2r0"
                if k.startswith("A"):
                    return "A"
                if k == "B2":
                    return "B2"
                if k in ("C1", "C10", "CM1i"):
                    return "C"
                if k.startswith("CM"):
                    return "CM"
            return "A"
        label = {"P2r0": cats[0], "A": cats[1], "B2": cats[2], "C": cats[3], "CM": cats[4], "G": cats[5]}
        groups = ["2", "3", "5", "7", ">=11"]
        tot = {g: collections.Counter() for g in groups}
        for c, d in new.items():
            ps = pairs_by.get(c, [])
            g = gen.get(c)
            w = len(d["curves"])
            per = {gr: [] for gr in groups}
            for r in ps:
                if r["p"]:
                    pi = int(r["p"])
                    per["2" if pi == 2 else "3" if pi == 3 else "5" if pi == 5 else "7" if pi == 7 else ">=11"].append(r)
            for gr in groups:
                rs = per[gr]
                if not rs:
                    if gr == "2":
                        cat = cats[7]
                    elif g is None or g["generic_status"] not in ("closed", "conditional"):
                        cat = cats[7]
                    else:
                        cat = cats[5] if g["generic_status"] == "closed" else cats[6]
                else:
                    sts = {r["status"] for r in rs}
                    if "exception" in sts:
                        cat = cats[7]
                    elif "conditional" in sts:
                        cat = cats[6]
                    else:
                        m = max((meth(r["rule"]) for r in rs), key=lambda k: cost[k])
                        cat = label[m]
                tot[gr][cat] += w
        bottom = [0.0] * len(groups)
        for cat, col in zip(cats, colors):
            vals = []
            for gr in groups:
                s = sum(tot[gr].values())
                vals.append(tot[gr][cat] / s if s else 0.0)
            ax.bar(range(len(groups)), vals, 0.7, bottom=bottom, color=col, label=cat)
            bottom = [b + v for b, v in zip(bottom, vals)]
        ax.set_xticks(range(len(groups)))
        ax.set_xticklabels(["$p=2$", "$p=3$", "$p=5$", "$p=7$", "$p\\geq 11$"])
        ax.set_ylabel("proportion of curves")
        ax.set_ylim(0, 1)
        ax.legend(frameon=False, loc="center left", bbox_to_anchor=(1.0, 0.5), fontsize=8)
    else:
        ax.text(0.5, 0.5, "data pending", ha="center", va="center", transform=ax.transAxes)
        ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(os.path.join(out, "fig_methods.pdf.part"), format="pdf")
    plt.close(fig)
    os.rename(os.path.join(out, "fig_methods.pdf.part"), os.path.join(out, "fig_methods.pdf"))


if __name__ == "__main__":
    main()
