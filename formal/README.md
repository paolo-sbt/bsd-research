# BSDFormal

Lean 4 formalization accompanying the paper. Pinned toolchain: `lean-toolchain`
(Lean v4.37.0-rc1); Mathlib tag `v4.37.0-rc1` (see `lake-manifest.json`).

## Build

```bash
lake exe cache get     # download prebuilt Mathlib (never build Mathlib from source)
lake build             # builds only the files of this project
```

## Contents

| File | Content | Status |
|---|---|---|
| `BSDFormal/Statement.lean` | `mwRank`, `IsEntireExtension`, `WeakBSD` (rank part of BSD stated with Mathlib's `WeierstrassCurve.LSeries`); `analyticOrder_unique` (the analytic rank is well defined) | definitions + one theorem, no `sorry` |
| `BSDFormal/Curves.lean` | Weierstrass models of 11a1, 11a3, 37a1, 389a1, 5077a1, 571a1; their discriminants; the database generators of 37a1, 389a1, 5077a1 are nonsingular rational points | theorems, no `sorry` |

Nothing in this project asserts the conjecture. `#print axioms` for every theorem reports only
`propext`, `Classical.choice`, `Quot.sound` (checked by `scripts/check_axioms.sh`).

## What Mathlib does not yet provide

Analytic continuation of `L(E,s)`; the Mordell–Weil theorem (weak Mordell–Weil); the
canonical height and regulator; the real period; Tamagawa numbers; the conductor; Selmer and
Tate–Shafarevich groups of elliptic curves. The strong form of the conjecture cannot be stated
without these.
