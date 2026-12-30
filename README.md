# Real Analysis

A course in the real analysis of one variable, from the axioms of the real
numbers to Fourier series and the Gamma function, written to be read
alongside two textbooks:

- **Sasane**, *The How and Why of One Variable Calculus* (Wiley, 2015) — a
  careful first course from the real numbers to series, with complete
  solutions to its exercises;
- **Abbott**, *Understanding Analysis* (2nd edition, Springer, 2015) — the
  standard rigorous text on sequences, topology of the line, continuity,
  derivatives, uniform convergence and the Riemann integral, with no
  solutions.

Tao, *Analysis I*, is the reference for the construction of the number
systems; Laczkovich & Sós, *Real Analysis: Foundations and Functions of One
Variable*, and Zorich, *Mathematical Analysis I*, for the elementary
functions and many examples; Ross, *Elementary Analysis*, for the
Riemann–Stieltjes integral.

The repository holds the same two kinds of documents as the other books
of the series.

- **The book** (`book/`) explains each topic once, with step-by-step
  proofs and a figure for every result that has a picture. Each chapter
  ends with a box giving the matching sections of the textbooks, and with
  exercises; the solutions are in a separate volume.
- **The reading guides** (`guides/`), one to Sasane and one to Abbott. A
  guide does not explain the theory again. For each chapter of its
  textbook it says where the material is in the book, what the author does
  differently and what to watch for, and it deals with the textbook's
  exercises. Sasane solves all his exercises, so that guide points to his
  solutions; Abbott gives none, so that guide solves his exercises in full.
- **The Essentials** (`book/essentials.tex`), a revision volume: for each
  chapter of the book, the definitions, statements, methods, proofs worth
  knowing, classic examples, pitfalls and typical exercises, ranked by
  stars (0 to 3), without the full proofs. Every box can be read on its
  own; its corner gives the number and page of the result in the book.
  Appendix A has no Essentials.

**Prerequisites.** None beyond school algebra and the language of sets and
functions. This is the foundation of the series: the other books
([*Topology*](https://github.com/CL-BZH/topology),
[*Measure Theory*](https://github.com/CL-BZH/measure-theory),
[*Functional Analysis*](https://github.com/CL-BZH/functional-analysis),
[*Complex Analysis*](https://github.com/CL-BZH/complex-analysis),
[*Advanced Calculus for Machine Learning*](https://github.com/CL-BZH/advanced-calculus-for-ml))
build on it.

The PDFs are rebuilt by GitHub Actions on every push to `main`:

- [the book](https://github.com/CL-BZH/real-analysis/releases/download/latest/Real_Analysis.pdf)
- [solutions to the exercises](https://github.com/CL-BZH/real-analysis/releases/download/latest/Real_Analysis_Solutions.pdf)
- [the Essentials](https://github.com/CL-BZH/real-analysis/releases/download/latest/Real_Analysis_Essentials.pdf) (revision volume)
- [reading guide to Sasane](https://github.com/CL-BZH/real-analysis/releases/download/latest/Guide_Sasane.pdf)
- [reading guide to Abbott](https://github.com/CL-BZH/real-analysis/releases/download/latest/Guide_Abbott.pdf)

## Contents and concordance

Sections of Sasane and of Abbott, and chapters of Tao (II.n is *Analysis II*), Laczkovich & Sós,
Ross and Zorich (II.n is *Mathematical Analysis II*). A dash means that the textbook does not treat the topic.

| | Chapter | Sasane | Abbott | Tao | Laczkovich & Sós | Ross | Zorich |
|---|---|---|---|---|---|---|---|
| | **Part I — Numbers** | | | | | | |
| 1 | The Real Numbers | 1.1–1.7, 1.9–1.10 | 1.1–1.6 | 3, 4.4, 5.4–5.6, 8 | 2, 3, 8 | 1–5 | 1, 2 |
| 2 | Constructing the Real Numbers | 1.8 | 8.6 | 2, 4, 5 | 3.1 | 6 | 2.1, 2.2.4 |
| | **Part II — Limits** | | | | | | |
| 3 | Sequences | 2.1–2.6 | 2.2–2.6 | 6 | 4–6 | 7–12 | 3.1 |
| 4 | Series | 6.1–6.2 | 2.1, 2.7–2.8 | 7, 8.2 | 7 | 14–16 | 3.1.4 |
| 5 | The Topology of the Real Line | 1.6, 2.5 | 3 | 9.1 | — | 13 | 2.3 |
| | **Part III — The Calculus of One Variable** | | | | | | |
| 6 | Limits of Functions and Continuity | 3 | 4 | 9 | 9, 10 | 17–20 | 3.2, 4 |
| 7 | The Derivative | 4, 5.3 | 5, 6.6 | 10 | 12, 13 | 28–31 | 5.1–5.4 |
| 8 | The Riemann Integral | 5.1–5.5 | 7 | 11 | 14, 15, 19 | 32–34, 36 | 6 |
| 9 | Sequences and Series of Functions | 2.7, 3.5, 6.3 | 5.4, 6 | II.3–4 | — | 23–27, 38 | II.16, II.17.4 |
| 10 | The Elementary Functions | 5.6, Ex. 4.59, 5.51, 5.59 | 6.6, 8.4 | II.4.5–4.7 | 5.4, 10.3, 11, 13.2 | 31, 37 | 3.2.4, 5.3.3, 5.5–5.6 |
| | **Part IV — Further Topics** | | | | | | |
| 11 | Bounded Variation and the Riemann–Stieltjes Integral | 5.7 | Ex. 7.5.9 | 11.8 | 16.4, 17, 18 | 35 | 6.4 |
| 12 | Fourier Series | Ex. 5.71, 6.19 | 8.5 | II.5 | — | — | II.18.1–18.2 |
| 13 | The Gamma Function and Stirling's Formula | Ex. 5.23, 5.50 | 8.3–8.4 | — | 15, Ex. 19.38–19.46 | — | II.17.3, II.19.2 |
| | **Appendix** | | | | | | |
| A | Logic, Sets and Functions | 1.9 | 1.2 | 2.1–2.2, 3, 8.4, A | 2 | — | 1 |

## Layout

```
book/
  main.tex            the book
  chapters.tex        one \include per chapter (generated)
  chapters/           one file per chapter
  solutions.tex       the solutions volume
  solutions/          one file of solutions per chapter
  essentials.tex      the Essentials (revision volume)
  essentials/         one file per chapter
  figures/            figure data written by the scripts in tools/
guides/               the reading guides
tex/                  packages and macros shared by all documents
tools/                scripts that compute the data of figures
STYLE.md              conventions
```

Build with `make` in `book/` (`make solutions` for the solutions volume,
`make essentials` for the Essentials; both read their numbers from
`book/main.aux`). The figure data in `book/figures/` are produced by the
scripts in `tools/` (`python3 tools/sequences_data.py`, run from the
repository root) and committed; CI checks that they are up to date.

## Conventions

The same as the other books of the series: LaTeX with the shared macro
files, chapters ending with a sources box, a summary and exercises, full
solutions in a separate volume, and boxes linking the mathematics to
machine learning. See [`STYLE.md`](STYLE.md).
