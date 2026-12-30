# Style guide

Conventions shared by the book and its solutions volume. All environments
and macros are defined in `tex/style.tex`; the visual language is the one
of the companion books of the series (*Topology*, *Measure Theory*,
*Functional Analysis*, *Complex Analysis*). Documents use only the
environments
listed here.

## Structure of a chapter of the book

```latex
\chapter{Title}
\label{ch:slug}
\chaptersubtitle{One-line subtitle}

\begin{chapterintro}
  One paragraph of motivation, then "You will learn" + itemize.
  \prerequisites{...}
\end{chapterintro}

\section{...}   % motivation, definitions, results with proofs, examples

\begin{sources} matching sections of the textbooks \end{sources}
\begin{chaptersummary} itemize of the key results \end{chaptersummary}

\section*{Exercises}
\addcontentsline{toc}{section}{Exercises}
\begin{exercise} ... \hint{...} \end{exercise}
```

Labels are prefixed with the chapter slug: `slug:sec:...`, `slug:def:...`,
`slug:thm:...`, `slug:ex:...`, `slug:fig:...`, `slug:exr:N`. Cross
references use `\cref`.

Each exercise has a solution in `book/solutions/NN-slug.tex`, introduced by
`\solution{slug:exr:name}`; the solutions volume reads the numbers from
`book/main.aux` (package `xr-hyper`, prefix `book-`).

## Structure of a chapter of the Essentials

One file per chapter of the book in `book/essentials/` (Appendix A has
none), opened by `\esschapter{chapter label}{title}{what to retain, in
one or two sentences}`, in one column. The boxes (defined in
`tex/essentials.tex`) take the stars and the label of the book result
they restate: `\begin{essthm}[stars]{Title}{label}`. `essdef`, `essthm`,
`essex`, `essproof` (the idea of a proof worth knowing, a few sentences)
and `essmethod[stars]{what it does}` (numbered `steps`) are followed by
one `essexercises` box per chapter (two if the list is long and would not
fit on a page); `esspitfall` boxes sit next to the
results they concern. Rules:

- Every box is readable on its own, in full sentences: it states its
  setting ("Let $f$ be continuous on $[a,b]$ and \dots") and all its
  hypotheses. The book reference in the corner is a pointer, never a
  prerequisite.
- A definition box only defines; a result it needs is cited with `\bk`
  or given its own box.
- A proof box follows the book's proof, cut into `\emph{Step k.}` when
  it is longer.
- A pitfall gives the counterexample itself; an exercise line says what
  the exercise shows.
- Stars: 3 core (statement by heart, and the proof idea if a box gives
  it), 2 working knowledge, 1 recognise, 0 reference. They are proposed
  from how often a result is cited later in the book and the solutions,
  then adjusted by hand and against the weight the result has in standard
  textbooks of the same level, English and French.
- Nothing that is not in the book or its solutions.

## The textbooks

| Short name | Book |
|---|---|
| Sasane | A. Sasane, *The How and Why of One Variable Calculus*, Wiley, 2015 |
| Abbott | S. Abbott, *Understanding Analysis*, 2nd edition, Springer (UTM), 2015 |
| Tao | T. Tao, *Analysis I*, 3rd edition, Hindustan Book Agency / Springer, 2016 |
| Tao, *Analysis II* | T. Tao, *Analysis II*, 3rd edition, Hindustan Book Agency / Springer, 2016 (cited for uniform convergence) |
| Laczkovich & Sós | M. Laczkovich and V. T. Sós, *Real Analysis: Foundations and Functions of One Variable*, Springer (UTM), 2015 |
| Ross | K. A. Ross, *Elementary Analysis*, 2nd edition, Springer (UTM), 2013 |
| Zorich | V. A. Zorich, *Mathematical Analysis I*, 2nd edition, Springer, 2015 |
| Zorich, *Mathematical Analysis II* | V. A. Zorich, *Mathematical Analysis II*, 2nd edition, Springer, 2016 (cited for series of functions, Fourier series and the Gamma function) |
| Apostol | T. M. Apostol, *Mathematical Analysis*, 2nd edition, Addison-Wesley, 1974 (cited for bounded variation, the Riemann–Stieltjes integral and Fourier series) |
| Candelpergher | B. Candelpergher, *Calcul intégral*, Cassini (Enseignement des mathématiques), Paris, 2009 (cited for summable families and series as integrals) |

The `sources` box at the end of a chapter gives section numbers for Sasane
and Abbott, and chapter (or section) numbers for the others.

## Cross-references to the other books of the series

This book is the foundation of the series: it assumes nothing beyond
school algebra and the language of sets and functions. Later books
(*Topology*, *Measure Theory*, *Functional Analysis*, *Complex Analysis*,
*Advanced Calculus for Machine Learning*) may cite its results by name and
number. Where a topic continues in another book (general metric spaces,
the Lebesgue integral, several variables), a remark points there.

## Environments

| Environment | Use | Look |
|---|---|---|
| `theorem`, `proposition`, `lemma`, `corollary` | results that are proved | blue left bar |
| `definition` | definitions | green left bar |
| `axiom` | assumptions taken without proof (only the existence of $\R$) | green left bar |
| `example` | worked examples with numbers | orange left bar |
| `remark` | side comments | unboxed |
| `intuition` | what a definition or result says, in words | blue box "In words" |
| `keyidea` | the one thing to remember from a section | purple box |
| `pitfall` | common mistakes; misprints in a textbook | red box |
| `mlthread` | where the mathematics shows up in machine learning | teal box |
| `sources` | matching sections of the textbooks | brown box |
| `chapterintro`, `chaptersummary`, `chapterplan` | chapter frame | shaded / grey |
| `exercise` (+ `\hint`) | exercises of the book, numbered per chapter | plain |

## Notation

| Symbol | Macro | Meaning |
|---|---|---|
| $\mathbb N=\{1,2,3,\dots\}$ | `\N` | the natural numbers start at $1$ |
| $\overline{\mathbb R}$ | `\Rext` | extended real line $[-\infty,\infty]$ |
| $\lfloor x\rfloor$, $\lceil x\rceil$ | `\floor`, `\ceil` | integer parts |
| $\operatorname{sgn}$, $\operatorname{osc}$ | `\sgn`, `\osc` | sign, oscillation |
| $\mathcal R[a,b]$ | `\Riem[a,b]` | Riemann integrable functions on $[a,b]$ |
| $L(f,P)$, $U(f,P)$ | `\Lsum`, `\Usum` | lower and upper Darboux sums |
| $V_a^b(f)$ | `\TV{a}{b}{f}` | total variation |
| $B(x;r)$ | `\ball{x}{r}` | open interval $(x-r,x+r)$ |

Series and their sums are kept apart (Definition `series:def:series`). The
series is written $\sum a_n$ or $\sum_{n\ge1}a_n$: it is the sequence of
partial sums, and it is the series that "converges" or "diverges". The sum
is written $\sum_{n=1}^\infty a_n$, and only once the series is known to
converge; never "$\sum_{n=1}^\infty a_n$ converges". For non-negative terms
$\sum_{n=1}^\infty a_n$ is always defined, in $[0,\infty]$, and
$\sum_{n=1}^\infty a_n<\infty$ means that the series converges. A sum over an
index set ($\sum_{i\in I}u_i$) is a family sum, Section `series:sec:summable`.
Improper integrals follow the same rule (Definition `integral:def:improper`):
"the improper integral of $f$ on $[a,\infty)$
converges" (the object is $c\mapsto\int_a^cf$), and only then
$\int_a^\infty f$; for $f\ge0$, $\int_a^\infty f\in[0,\infty]$ always.

Where the textbooks use other symbols, the chapter that introduces a notion
gives the translation once.

## Proofs and figures

- Proofs are written step by step. A proof longer than a few lines is cut
  into labelled steps (\emph{Step 1}, \emph{Step 2}, \dots), each saying
  what it proves before proving it, and an $\varepsilon$-argument names the
  $\varepsilon$, the $N$ or $\delta$ chosen, and why the choice works.
- A figure accompanies every definition or result that has a picture: a
  limit, a supremum, a continuity or uniform-continuity argument, a mean
  value theorem, Darboux sums, a counterexample. Figures are drawn with
  TikZ or pgfplots in the source, and are labelled `slug:fig:...`.

## Writing

- Explain before formalizing: motivation, then definition, then result
  and proof, then a worked example with numbers.
- Clarity before elegance, in the book and its solutions: every step of a
  proof or computation is written out, including the ones a specialist
  would skip; a reader should never have to guess a detail. When a short,
  elegant argument and a longer, explicit one are both available, use the
  explicit one (the short one may follow, as a remark). Rigour is never
  traded for brevity or for readability: the explicit argument is a
  complete proof.
- A definition only defines. When a definition relies on a fact (the
  defined object is a topology, a quantity does not depend on a choice, a
  supremum is finite), the fact gets its own statement and proof, before
  the definition or right after it, and the definition refers to it.
- Every result that is stated is proved; a result that is only quoted is
  attributed.
- After a definition or a proof, say in words what it means.
- Computations are written first as an expression, then with the numbers;
  solutions restate the values they use.
- Each figure and caption stands on its own: what is needed is redrawn,
  and the caption says which earlier figure or example it relates to.
- Data of figures that are read quantitatively are computed by a script in
  `tools/`, not sketched by hand.
- A figure sits on the page of the text that uses it. It is placed with
  `\begin{figure}[H]` (package `float`) right after the paragraph or the
  proof step that cites it, and `\Needspace{<n>\baselineskip}` (package
  `needspace`) before that text keeps the two together; `\Needspace` goes
  before a section heading or a box, never inside a box, where the
  environment `keeptogether` does the same. After a change
  that moves text, check the pages again (figure and citing text on the
  same page, no page more than about a quarter empty).
- An unnumbered box, example or titled paragraph that later text cites
  gets a title and `\pagelabel{slug:box:name}` (or `slug:par:name`); it is
  cited as "*title* (p.~`\pageref{...}`)", never by its position ("the
  box after Theorem ...").
- Results used by the other books of the series keep stable labels, so
  that those books can cite them instead of proving them again.
- Prose over bullet lists; lists only for genuinely parallel items.
- In a titled list, the first item starts on the line after the title.
- Nothing is copied from the textbooks: statements, proofs and exercises
  are written in our own words, exercises are referred to by number, and a
  textbook is cited where it is followed.
- A prime denotes a derivative. A second point, partition, set or index gets
  another letter or an index, not a prime. (The set $A'$ of the limit points
  of $A$ keeps its usual name.)
- One idea per paragraph; the steps of a proof and the parts of a computation
  start a paragraph; a formula that carries the argument is displayed. The
  space between paragraphs is set in `tex/`, never by hand.
- "If and only if" is written in full; "endpoint" is one word.
- LaTeX sources are wrapped at 80 columns.
