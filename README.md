# bsd-research

Computations, formal statements and a literature map for the Birch and Swinnerton-Dyer
conjecture over Q.

**Status of the conjecture: open.** This repository does not prove or disprove it. See
`paper/main.pdf` and `frontier/gap_map.md` for exactly what is and is not established here.

## Contents

| Path | Content |
|---|---|
| `paper/` | The paper (`main.tex`, `main.pdf`), figures and generated tables/numbers |
| `frontier/what_is_proven.md` | Known theorems toward BSD, with hypotheses, references and gaps |
| `frontier/gap_map.md` | Ranked list of open steps between the known results and full BSD |
| `data/bsd_verification.csv` | One row per curve of conductor < 10000: every BSD invariant and check |
| `data/summary.json` | Summary of the verification |
| `data/crosscheck_*.{csv,json}` | Comparison with Cremona's independently computed tables |
| `data/modsym_classes.csv` | Exact modular symbols deciding L(E,1) = 0 or != 0, per isogeny class of analytic rank 0 or 2 |
| `data/MANIFEST.sha256` | Hashes and sources of external inputs |
| `scripts/` | All computation, cross-check, figure and table scripts |
| `formal/` | Lean 4 + Mathlib project: rank part of BSD stated, curve certificates |
| `bib/refs.bib` | Bibliography; each entry records where it was checked |

## Rebuild everything

Requirements: PARI/GP 2.19.1 with the Python interface `cypari2`, Python 3 with `numpy`,
`matplotlib`, `requests`; Lean via `elan`; `tectonic` for LaTeX.

```bash
scripts/fetch_data.sh
scripts/run_sweep.sh 1 10000 250 4
python3 scripts/crosscheck_cremona.py
for i in 0 1 2; do python3 scripts/modsym_classes.py $i 3 1500 & done; wait; for i in 0 1 2; do python3 scripts/modsym_classes.py $i 3 6000; done; python3 scripts/merge_modsym.py
python3 scripts/make_figures.py && python3 scripts/make_numbers.py
(cd paper && tectonic main.tex)
(cd formal && lake exe cache get && lake build) && scripts/check_axioms.sh
```

## Labels

Every statement carries one of: KNOWN-THEOREM, PROVEN-HERE, FORMALLY-VERIFIED,
NUMERICALLY-VERIFIED, CONDITIONAL, CONJECTURAL, REFUTED.
