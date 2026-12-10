"""Numbers of the figures of Chapter 7 (The Derivative).

Writes book/figures/derivative-values.tex with:
  for f(x) = 0.35x^2 + 0.5 and c = 1 (Figure derivative:fig:tangent):
      f(c), f'(c) and, for x = 2.6, 2, 1.5, the point f(x) and the secant
      slope (f(x) - f(c))/(x - c);
  for f(x) = 1 + 0.9 sin(x - 0.5) + 0.15(x - 0.5) on [0.5, 4]
  (Figure derivative:fig:mvt): f(4), the chord slope m, the point
      c = 0.5 + arccos((m - 0.15)/0.9) of (0.5, 4) where f'(c) = m, and f(c);
  for f(x) = 0.28(x - 1.2)^2 + 0.6 and x, y, z = 0.5, 2, 3.7
  (Figure derivative:fig:convex): f at the three points and the chord
      slopes s(x,y), s(y,z), s(x,z).

Run from the repository root:  python3 tools/derivative_data.py
"""
from math import acos, cos, sin

from figlib import write_values

vals = {}

# tangent
f = lambda x: 0.35 * x * x + 0.5
vals["tanfc"] = "%.2f" % f(1)
vals["tanslope"] = "%.2f" % 0.7
for name, x in (("a", 2.6), ("b", 2.0), ("c", 1.5)):
    vals["tanfx%s" % name] = "%.4f" % f(x)
    vals["tansx%s" % name] = "%.4f" % ((f(x) - f(1)) / (x - 1))

# mean value theorem
g = lambda x: 1 + 0.9 * sin(x - 0.5) + 0.15 * (x - 0.5)
dg = lambda x: 0.9 * cos(x - 0.5) + 0.15
m = (g(4) - g(0.5)) / 3.5
c = 0.5 + acos((m - 0.15) / 0.9)
assert 0.5 < c < 4 and abs(dg(c) - m) < 1e-12
vals.update({"mvtfb": "%.4f" % g(4), "mvtm": "%.4f" % m,
             "mvtc": "%.4f" % c, "mvtfc": "%.4f" % g(c)})

# convexity
h = lambda x: 0.28 * (x - 1.2) ** 2 + 0.6
x, y, z = 0.5, 2.0, 3.7
s = lambda u, v: (h(v) - h(u)) / (v - u)
vals.update({"cvxfx": "%.4f" % h(x), "cvxfy": "%.4f" % h(y),
             "cvxfz": "%.4f" % h(z), "cvxsxy": "%.4f" % s(x, y),
             "cvxsyz": "%.4f" % s(y, z), "cvxsxz": "%.4f" % s(x, z)})

write_values("derivative", "derivative_data.py", vals)
