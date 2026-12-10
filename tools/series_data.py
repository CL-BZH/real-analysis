"""Data of the figures of Chapter 4 (Series).

Writes, in book/figures/:
  series-alternating.dat
      the partial sums s_n of 1 - 1/2 + 1/3 - ..., n = 1, ..., 12
      (Figure series:fig:alternating);
  series-riemann.dat
      the partial sums of the rearrangement of 1 - 1/2 + 1/3 - ...
      towards T = 1.5 of Theorem series:thm:riemann: odd reciprocals are
      added until the total exceeds T, then one even reciprocal is
      subtracted, and so on; 60 terms (Figure series:fig:riemann);
  series-values.tex
      log 2, the sum of the alternating harmonic series, to 4 decimals
      (the tick S of Figure series:fig:alternating).

Run from the repository root:  python3 tools/series_data.py
"""
from math import log

from figlib import write_table, write_values


def alternating():
    s, rows = 0.0, []
    for n in range(1, 13):
        s += (-1) ** (n + 1) / n
        rows.append((n, s))
    write_table("series-alternating.dat", ["n", "s"], rows, ("%d", "%.4f"))


def riemann(T=1.5, terms=60):
    s, odd, even, rows = 0.0, 1, 2, []
    for n in range(1, terms + 1):
        if s <= T:
            s += 1 / odd
            odd += 2
        else:
            s -= 1 / even
            even += 2
        rows.append((n, s))
    write_table("series-riemann.dat", ["n", "s"], rows, ("%d", "%.3f"))


alternating()
riemann()
write_values("series", "series_data.py", {"log2": "%.4f" % log(2)})
