"""Data of the figures of Chapter 13 (The Gamma Function and Stirling).

Writes, in book/figures/:
  gamma-gamma.dat
      Gamma(x) at x = 0.18, 0.21, ..., 4.59 (Figure gamma:fig:gamma);
  gamma-stirling.dat
      columns n, r_n = n!/(sqrt(2 pi n) (n/e)^n) and e^(1/(12n)),
      n = 1, ..., 15 (Figure gamma:fig:stirling);
  gamma-values.tex
      the point x_min of [1, 2] where Gamma is smallest and Gamma(x_min)
      (golden-section search on the convex function log Gamma), and r_1.

Run from the repository root:  python3 tools/gamma_data.py
"""
from math import e, exp, factorial, gamma, lgamma, pi, sqrt

from figlib import write_table, write_values

write_table("gamma-gamma.dat", ["x", "y"],
            [(x, gamma(x)) for x in (0.18 + 0.03 * k for k in range(148))],
            ("%.2f", "%.4f"))


def r(n):
    return factorial(n) / (sqrt(2 * pi * n) * (n / e) ** n)


write_table("gamma-stirling.dat", ["n", "r", "bound"],
            [(n, r(n), exp(1 / (12 * n))) for n in range(1, 16)],
            ("%d", "%.5f", "%.5f"))

a, b = 1.0, 2.0
g = (sqrt(5) - 1) / 2
while b - a > 1e-10:
    c, d = b - g * (b - a), a + g * (b - a)
    if lgamma(c) < lgamma(d):
        b = d
    else:
        a = c
xmin = (a + b) / 2
write_values("gamma", "gamma_data.py", {
    "xmin": "%.4f" % xmin, "gmin": "%.4f" % gamma(xmin),
    "xminshort": "%.2f" % xmin, "rone": "%.3f" % r(1)})
