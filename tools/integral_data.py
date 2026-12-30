"""Data of the figures of Chapter 8 (The Riemann Integral).

Writes, in book/figures/:
  integral-steps.dat
      the step function f = a_n on [n, n+1), a_n = (-1)^n/(n+1), as the
      points (n, a_n), n = 0, ..., 7, and (8, a_7) to close the last step
      (Figure integral:fig:series-integral);
  integral-F.dat
      its integral function F(n) = a_0 + ... + a_{n-1} at n = 0, ..., 8;
  integral-values.tex
      log 2 to 4 decimals (the tick log 2 of the same figure); for
      f(x) = 0.9 + 1.5 sin(0.9(x - 0.5)) and the partition 0.5, 1.2, ...,
      4 of Figure integral:fig:darboux, the infimum m_k and the supremum
      M_k of f on each subinterval (f increases up to 0.5 + pi/1.8, where
      it equals 2.4, and decreases after);
      the values of the same f at the tags 0.9, 1.4, 2.4, 2.9, 3.8 of
      Figure integral:fig:riemann-sum;
  integral-spikes.dat
      F(c) = integral of f over [1, c] for the f of Example
      integral:ex:spikes, equal to 1 on [n, n + 2^-n) and to 0 elsewhere:
      F is affine between the points n, where F = 1 - 2^-(n-1), and
      n + 2^-n, where F = 1 - 2^-n, n = 1, ..., 6 (Figure
      integral:fig:spikes).

Run from the repository root:  python3 tools/integral_data.py
"""
from math import log, pi, sin

from figlib import write_table, write_values

a = [(-1) ** n / (n + 1) for n in range(8)]
write_table("integral-steps.dat", ["x", "y"],
            [(n, a[n]) for n in range(8)] + [(8, a[7])], ("%d", "%.4f"))
write_table("integral-F.dat", ["x", "y"],
            [(n, sum(a[:n])) for n in range(9)], ("%d", "%.4f"))
vals = {"log2": "%.4f" % log(2)}
g = lambda x: 0.9 + 1.5 * sin(0.9 * (x - 0.5))
top = 0.5 + pi / 1.8
P = [0.5, 1.2, 1.9, 2.6, 3.3, 4.0]
for k in range(1, 6):
    a, b = P[k - 1], P[k]
    lo = min(g(a), g(b))
    hi = g(top) if a <= top <= b else max(g(a), g(b))
    vals["darbm%d" % k] = "%.4f" % lo
    vals["darbM%d" % k] = "%.4f" % hi
for name, x in zip("abcde", (0.9, 1.4, 2.4, 2.9, 3.8)):
    vals["rsf%s" % name] = "%.4f" % g(x)
write_values("integral", "integral_data.py", vals)
pts = []
for n in range(1, 7):
    pts += [(n, 1 - 2.0 ** (1 - n)), (n + 2.0 ** -n, 1 - 2.0 ** -n)]
write_table("integral-spikes.dat", ["x", "y"],
            pts + [(6.4, pts[-1][1])], ("%.6f", "%.6f"))
