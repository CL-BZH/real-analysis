"""Data of the figures of Chapter 3 (Sequences).

Writes, in book/figures/:
  sequences-adjacent-a.dat, sequences-adjacent-b.dat
      the adjacent sequences a_n = sum_{k<=n} 1/k! and
      b_n = a_n + 1/(n n!), for n = 1, ..., 6
      (Example sequences:ex:adjacent-e);
  sequences-cobweb-down.dat, sequences-cobweb-up.dat
      the staircases of x_{n+1} = f(x_n), f(x) = (x^2+2)/3, from
      x_1 = 1.8 and x_1 = 0.1, ten steps each
      (Example sequences:ex:recursive): the vertices (x_n, x_n),
      (x_n, x_{n+1}), (x_{n+1}, x_{n+1}), ...

Run from the repository root:  python3 tools/sequences_data.py
"""
from math import factorial

OUT = "book/figures/"


def write_table(name, header, rows):
    lines = [" ".join(header)]
    for r in rows:
        lines.append(" ".join("%.4f" % x for x in r))
    open(OUT + name, "w").write("\n".join(lines) + "\n")


def adjacent():
    a_rows, b_rows = [], []
    for n in range(1, 7):
        a = sum(1 / factorial(k) for k in range(n + 1))
        b = a + 1 / (n * factorial(n))
        a_rows.append((n, a))
        b_rows.append((n, b))
    write_table("sequences-adjacent-a.dat", ["n", "a"], a_rows)
    write_table("sequences-adjacent-b.dat", ["n", "b"], b_rows)


def cobweb(name, x1, steps=10):
    f = lambda x: (x * x + 2) / 3
    rows = [(x1, x1)]
    x = x1
    for _ in range(steps):
        y = f(x)
        rows.append((x, y))
        rows.append((y, y))
        x = y
    write_table(name, ["x", "y"], rows)


adjacent()
cobweb("sequences-cobweb-down.dat", 1.8)
cobweb("sequences-cobweb-up.dat", 0.1)
