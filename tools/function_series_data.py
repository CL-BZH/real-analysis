"""Data of the figures of Chapter 9 (Sequences and Series of Functions).

Writes, in book/figures/:
  function-series-bernstein-<n>.dat, n = 3, 10, 40
      the Bernstein polynomial B_n f(x) = sum_k f(k/n) C(n,k) x^k (1-x)^(n-k)
      of f(x) = |x - 1/2| + 0.3 x at x = 0, 0.01, ..., 1
      (Figure function-series:fig:bernstein);
  function-series-nowhere-<m>.dat, m = 0, 1, 3
      the partial sum sum_{n <= m} (3/4)^n phi(4^n x), phi the distance to
      the nearest even integer, at x = 0, 1/600, ..., 1
      (Figure function-series:fig:nowhere);
  function-series-values.tex
      the errors B_n f(1/2) - f(1/2) at the corner, for n = 10 and 40.

Run from the repository root:  python3 tools/function_series_data.py
"""
from math import comb

from figlib import write_table, write_values


def f(x):
    return abs(x - 0.5) + 0.3 * x


def bernstein(n, x):
    return sum(f(k / n) * comb(n, k) * x ** k * (1 - x) ** (n - k)
               for k in range(n + 1))


def phi(x):
    r = x % 2
    return r if r <= 1 else 2 - r


xs = [k / 100 for k in range(101)]
for n, fmt in ((3, "%.4f"), (10, "%.3f"), (40, "%.3f")):
    write_table("function-series-bernstein-%d.dat" % n, ["x", "y"],
                [(x, bernstein(n, x)) for x in xs], ("%.2f", fmt))
err = {n: bernstein(n, 0.5) - f(0.5) for n in (10, 40)}

ys = [k / 600 for k in range(601)]
for m in (0, 1, 3):
    write_table("function-series-nowhere-%d.dat" % m, ["x", "y"],
                [(x, sum(0.75 ** n * phi(4 ** n * x) for n in range(m + 1)))
                 for x in ys])

write_values("function-series", "function_series_data.py",
             {"err10": "%.3f" % err[10], "err40": "%.3f" % err[40]})
