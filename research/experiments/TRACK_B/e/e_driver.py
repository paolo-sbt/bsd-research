#!/usr/bin/env python3
"""e_driver.py - Track B (e): runs e_run.gp and e_sum for rank-3 classes (curve number 1).

usage (from the folder bsd-research):
  python3 research/experiments/TRACK_B/e/e_driver.py --nlo A --nhi B --qs 5,7 [--mmax M]
          [--np 5] [--outdir data/s16_b_e] [--reftri M0] [--maxclasses K]
One output file per (class, q): <outdir>/<label>_q<q>.out (lines of e_run.gp, lines of
e_sum, a final END line).  A finished file is never recomputed.  One thread.
"""
import argparse, glob, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))

def classes(nlo, nhi):
    out = []
    for fn in sorted(glob.glob("data/external/ecdata/allbsd.*"),
                     key=lambda s: int(s.split(".")[-1].split("-")[0])):
        lo, hi = [int(x) for x in fn.split(".")[-1].split("-")]
        if hi < nlo or lo >= nhi:
            continue
        for line in open(fn):
            w = line.split()
            if len(w) < 11 or w[2] != "1" or w[4] != "3":
                continue
            n = int(w[0])
            if nlo <= n < nhi:
                out.append(dict(label=w[0] + w[1] + w[2], N=n, ainvs=w[3], tors=w[5],
                                tam=w[6], reg=w[9], sha=w[10]))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nlo", type=int, default=0)
    ap.add_argument("--nhi", type=int, default=10**5)
    ap.add_argument("--qs", default="5,7")
    ap.add_argument("--mmax", type=int, default=1500000000)
    ap.add_argument("--np", type=int, default=5)
    ap.add_argument("--outdir", default="data/s16_b_e")
    ap.add_argument("--reftri", type=int, default=0)
    ap.add_argument("--maxclasses", type=int, default=10**9)
    ap.add_argument("--skip-run-in", default="", help="skip (class, q) that already has triple sums in this folder")
    ap.add_argument("--retry-fail", action="store_true", help="recompute files that contain a FAIL line")
    ap.add_argument("--deadline", default="", help="UTC HHMM; no new (class, q) is started after it")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    exe = os.path.join(HERE, "e_sum")
    if not os.path.exists(exe):
        subprocess.run(["cc", "-O2", "-o", exe, os.path.join(HERE, "e_sum.c")], check=True)
    cl = classes(a.nlo, a.nhi)[:a.maxclasses]
    for c in cl:
        stackfail = False
        for q in [int(x) for x in a.qs.split(",")]:
            if stackfail:
                break
            out = os.path.join(a.outdir, "%s_q%d.out" % (c["label"], q))
            if os.path.exists(out) and open(out).read().rstrip().endswith("END"):
                if not (a.retry_fail and "\nFAIL " in open(out).read()):
                    continue
            if a.deadline and time.strftime("%H%M", time.gmtime()) >= a.deadline:
                print("deadline reached", flush=True)
                return
            if a.skip_run_in:
                old = os.path.join(a.skip_run_in, os.path.basename(out))
                if os.path.exists(old) and "\nSUM 3 " in open(old).read():
                    continue
            tab = out[:-4] + ".tab"
            if os.path.exists(tab):
                os.remove(tab)
            env = dict(os.environ, E_LABEL=c["label"], E_AINVS=c["ainvs"], E_Q=str(q),
                       E_MMAX=str(a.mmax), E_REG=c["reg"], E_TORS=c["tors"], E_TAM=c["tam"],
                       E_SHA=c["sha"], E_OUT=tab, E_REFTRI=str(a.reftri), E_NP=str(a.np))
            t0 = time.time()
            mb = os.environ.get("PARI_STACK_MB") or os.environ.get("STACK_MB") or "3600"
            r = subprocess.run(["gp", "-q", "-D", "parisize=512M", "-D", "parisizemax=%sM" % mb,
                                os.path.join(HERE, "e_run.gp")], env=env,
                               stdin=subprocess.DEVNULL, capture_output=True, text=True)
            lines = [x for x in r.stdout.splitlines() if x.strip()]
            err = [x for x in r.stderr.splitlines() if x.strip() and "new stack size" not in x
                   and "increasing stack size" not in x]
            lines += ["GPERR " + x.replace(HERE, ".") for x in err]
            t1 = time.time()
            if err:
                lines.append("FAIL %s %d gp error (see GPERR lines)" % (c["label"], q))
            elif any(x.startswith("SETUP ") for x in lines) and os.path.exists(tab):
                r2 = subprocess.run([exe, tab, "full"], capture_output=True, text=True)
                lines += [x for x in r2.stdout.splitlines() if x.strip()]
                if r2.returncode != 0:
                    lines.append("SUMERR exit %d %s" % (r2.returncode, r2.stderr.strip()))
            if os.path.exists(tab):
                os.remove(tab)
            stackfail = any("stack overflows" in x for x in lines)
            lines.append("TIME gp=%.1f sum=%.1f" % (t1 - t0, time.time() - t1))
            lines.append("END")
            with open(out + ".tmp", "w") as f:
                f.write("\n".join(lines) + "\n")
            os.replace(out + ".tmp", out)
            print(c["label"], q, lines[-2], flush=True)

if __name__ == "__main__":
    main()
