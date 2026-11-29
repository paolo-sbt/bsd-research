# Paper: build instructions

`main.tex` is a single-file article (English, standard `article` class, no special packages beyond the TeX Live basics) that compiles with Tectonic.

## Build

From the folder that contains `bsd-research/`:

    source bsd-research-ops/scripts/env.sh
    (cd bsd-research/paper && tectonic main.tex)

The bibliography is read from `../bib/refs.bib` with the style `bsdpaper.bst` (the standard `plain` style with the `note` field suppressed, so that internal verification notes are not printed).

## Generated inputs

The numbers, tables and figures come from `generated/`:

- `generated/counts.tex`: the count macros `\NcurvesAll`, `\NclassesAll`, `\NcurvesRzero`, `\NclassesRzero`, `\NcurvesRone`, `\NclassesRone`, `\NclassesNew`, `\NcurvesNew`, `\NclassesClosed`, `\NcurvesClosed`, `\NclassesConditional`, `\NcurvesConditional`, `\NclassesException`, `\NcurvesException`, `\NpairsExc`, `\NpairsCond`, `\NpairsClosed`. A stub with every macro equal to `??` is used until the computation writes the real file. No count is written anywhere else in `main.tex`.
- `generated/table_rank.tex`, `table_sha.tex`, `table_conductor.tex`, `table_methods.tex`, `table_exceptions_summary.tex`: tables (tabular environments), included if present.
- `generated/fig_sha.pdf`, `generated/fig_methods.pdf`: figures, included if present.

Each missing table or figure is replaced by a visible placeholder so that the paper always builds.

The count macros of `generated/counts.tex` are used for the counts of the computation (closed, conditional and exception classes, curves and pairs). A few numbers are written directly in `main.tex`: the counts of the independent recomputation and of the recheck of all closed classes (Section 6.7), the counts of rule A4 and CM1s in the introduction, and all numbers of Section 9 (rank-two tests), which come from the reports and data files of that section (`data/s16_b_*`, `research/experiments/TRACK_B/`).

## Open items

Remaining open inputs are marked in `main.tex` by a comment `% PENDING:`; list them with:

    grep -n "PENDING" bsd-research/paper/main.tex

The bibliography style `bsdpaper.bst` prints the `eprint` field as an arXiv identifier and does not print the `note` field.
