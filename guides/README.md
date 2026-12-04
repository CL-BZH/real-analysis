# Reading guides

One guide per main textbook. A guide follows its textbook chapter by chapter
and does not explain the theory again (that is the job of the book in
`book/`). For each chapter it gives:

1. **Where it is in the book** — a table matching sections to chapters and
   results of the book;
2. **What the author does differently** — definitions, proof strategies,
   notation, order of results;
3. **Points to watch** — conventions, misprints, missing hypotheses;
4. **Exercises** — each exercise restated in our own words and referred to
   by its number in the textbook.

| Guide | Textbook | Exercises | Status |
| --- | --- | --- | --- |
| `sasane/` | Amol Sasane, *The How and Why of One Variable Calculus*, Wiley, 2015 | Sasane solves all his exercises at the end of his book; the guide lists every exercise, says what it asks and where the material is in the book, and points to his solutions | Chapters 1–6, drafted |
| `abbott/` | Stephen Abbott, *Understanding Analysis*, 2nd edition, Springer, 2015 | Abbott gives no solutions; the guide solves every exercise in full | Chapters 1–5 drafted; Chapters 6–8 in progress |

A guide reads the chapter and result numbers of the book from
`book/main.aux`; its Makefile builds the book first.
