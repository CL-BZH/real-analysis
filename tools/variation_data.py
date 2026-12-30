"""Data of the figures of Chapter 11 (Bounded Variation and Stieltjes).

The running example is f(x) = sin 2x + 0.3x on [0, 4].  Its derivative
2 cos 2x + 0.3 vanishes where cos 2x = -0.15, at x1 = arccos(-0.15)/2 (a
maximum) and x2 = pi - x1 (a minimum) in [0, 4]; f increases on [0, x1],
decreases on [x1, x2] and increases on [x2, 4].

Writes, in book/figures/:
  variation-turning.dat
      the points (x, f(x)) for x = 0, x1, x2, 4
      (Figure variation:fig:variation);
  variation-xsin.dat
      x sin(1/x) at x = 0 (value 0) and at x = 1/u for u from 1 to 12
      with step 0.05, then to 250.8 with step 0.2
      (Figure variation:fig:xsin);
  variation-jordan.dat
      columns x, f, g, h at x = 0, 0.08, ..., 4, with g(x) the total
      variation of f on [0, x] and h = g - f (Figure variation:fig:jordan);
  variation-poly4.dat, variation-poly8.dat
      the points (x, f(x)) of the partitions of [0, 4] into 4 and 8 equal
      parts (Figure variation:fig:length);
  variation-values.tex
      the turning values used in Figure variation:fig:variation, the fall
      f(x1) - f(x2) and twice it, the polygon lengths for 4 and 8 parts,
      and the length of the graph (Simpson's rule, 20000 subintervals).

Run from the repository root:  python3 tools/variation_data.py
"""
from math import acos, cos, pi, sin, sqrt

from figlib import write_table, write_values


def f(x):
    return sin(2 * x) + 0.3 * x


x1 = acos(-0.15) / 2
x2 = pi - x1
assert 0 < x1 < x2 < 4 < x1 + pi


def g(x):
    """Total variation of f on [0, x], from the monotonicity intervals."""
    if x <= x1:
        return f(x) - f(0)
    if x <= x2:
        return (f(x1) - f(0)) + (f(x1) - f(x))
    return (f(x1) - f(0)) + (f(x1) - f(x2)) + (f(x) - f(x2))


def polygon(n):
    pts = [(4 * k / n, f(4 * k / n)) for k in range(n + 1)]
    return pts, sum(sqrt((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2)
                    for a, b in zip(pts, pts[1:]))


def arc_length(m=20000):
    df = lambda x: sqrt(1 + (2 * cos(2 * x) + 0.3) ** 2)
    h = 4 / m
    s = df(0) + df(4)
    s += sum((4 if k % 2 else 2) * df(k * h) for k in range(1, m))
    return s * h / 3


write_table("variation-turning.dat", ["x", "y"],
            [(x, f(x)) for x in (0, x1, x2, 4)])
write_table("variation-xsin.dat", ["x", "y"],
            [(0, 0)]
            + [(5 / m, 5 / m * sin(m / 5)) for m in range(1254, 60, -1)]
            + [(20 / m, 20 / m * sin(m / 20)) for m in range(240, 19, -1)],
            "%.5f")
write_table("variation-jordan.dat", ["x", "f", "g", "h"],
            [(x, f(x), g(x), g(x) - f(x))
             for x in (0.08 * k for k in range(51))],
            ("%.2f", "%.3f", "%.3f", "%.3f"))
p4, L4 = polygon(4)
p8, L8 = polygon(8)
write_table("variation-poly4.dat", ["x", "y"], p4, ("%.1f", "%.4f"))
write_table("variation-poly8.dat", ["x", "y"], p8, ("%.1f", "%.4f"))
fall = f(x1) - f(x2)
write_values("variation", "variation_data.py", {
    "xone": "%.4f" % x1, "fxone": "%.4f" % f(x1),
    "xtwo": "%.4f" % x2, "fxtwo": "%.4f" % f(x2),
    "fb": "%.4f" % f(4),
    "fall": "%.4f" % fall, "twofall": "%.4f" % (2 * fall),
    "lengthfour": "%.3f" % L4, "lengtheight": "%.3f" % L8,
    "length": "%.3f" % arc_length()})
