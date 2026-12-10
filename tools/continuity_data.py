"""Data of the figures of Chapter 6 (Continuity).

Writes, in book/figures/:
  continuity-thomae.dat
      the points (p/q, 1/q) of the graph of Thomae's function on [0, 1],
      p/q in lowest terms, q <= 25 (Figure continuity:fig:thomae);
  continuity-thomae-low.dat, continuity-thomae-high.dat
      the points (p/q, 1/q) with 0.55 <= p/q <= 0.87 and q <= 40, split
      into those with 1/q < eps and those with 1/q >= eps, eps = 0.18
      (Figure continuity:fig:thomae-continuity);
  continuity-ivt.dat
      the three solutions of f(x) = L, L = 1.5, on [0.5, 4] for
      f(x) = 0.4 + 0.5(x - 0.5) + 0.6 sin(4(x - 0.5))
      (Figure continuity:fig:ivt);
  continuity-values.tex
      c = 1/sqrt 2, its distance to 2/3, the band [c - delta, c + delta]
      with delta = 0.038, and 2/3 (Figure continuity:fig:thomae-continuity);
      f(4) for Figure continuity:fig:ivt;
      the end values, the maximum and the minimum of sin(1.6x) + 0.1x on
      [0.4, 4] and the points where they are attained
      (Figure continuity:fig:evt);
      for f(x) = 1/x and eps = 1/4, the largest admissible delta
      eps c^2/(1 + eps c) at c = 0.8, 0.4, 0.2 and the strips
      [c - delta, c + delta] (Figure continuity:fig:uniform).

Run from the repository root:  python3 tools/continuity_data.py
"""
from math import acos, cos, gcd, pi, sin, sqrt

from figlib import bisect, write_table, write_values


def fractions(qmax, lo, hi):
    """(p/q, 1/q) for p/q in lowest terms in [lo, hi], by increasing q,
    then increasing p."""
    pts = []
    for q in range(1, qmax + 1):
        for p in range(0, q + 1):
            if gcd(p, q) == 1 and lo <= p / q <= hi:
                pts.append((p / q, 1 / q))
    return pts


def thomae():
    write_table("continuity-thomae.dat", ["x", "y"], fractions(25, 0, 1))


EPS, DELTA = 0.18, 0.038


def thomae_continuity():
    pts = fractions(40, 0.55, 0.87)
    write_table("continuity-thomae-low.dat", ["x", "y"],
                [p for p in pts if p[1] < EPS])
    write_table("continuity-thomae-high.dat", ["x", "y"],
                [p for p in pts if p[1] >= EPS])
    c = 1 / sqrt(2)
    high = [p[0] for p in pts if p[1] >= EPS]
    nearest = min(high, key=lambda x: abs(x - c))
    assert abs(nearest - 2 / 3) < 1e-12
    dist = abs(c - nearest)
    assert DELTA < dist
    return {"c": "%.4f" % c, "dist": "%.4f" % dist,
            "cminus": "%.4f" % (c - DELTA), "cplus": "%.4f" % (c + DELTA),
            "twothirds": "%.4f" % (2 / 3)}


def ivt():
    f = lambda x: 0.4 + 0.5 * (x - 0.5) + 0.6 * sin(4 * (x - 0.5))
    L = 1.5
    # sign changes of f - L on a fine grid, then bisection
    n = 3500
    xs = [0.5 + 3.5 * k / n for k in range(n + 1)]
    roots = [bisect(lambda x: f(x) - L, xs[k], xs[k + 1])
             for k in range(n) if (f(xs[k]) - L) * (f(xs[k + 1]) - L) < 0]
    assert len(roots) == 3
    write_table("continuity-ivt.dat", ["x", "y"], [(r, L) for r in roots],
                ("%.3f", "%.1f"))
    return {"fb": "%.3f" % f(4), "clast": "%.3f" % roots[-1]}


def evt():
    f = lambda x: sin(1.6 * x) + 0.1 * x
    # f'(x) = 1.6 cos(1.6x) + 0.1 = 0: cos(1.6x) = -1/16
    u = acos(-1 / 16)
    xmax, xmin = u / 1.6, (2 * pi - u) / 1.6
    assert 0.4 < xmax < xmin < 4 < (2 * pi + u) / 1.6
    assert f(xmax) > max(f(0.4), f(4)) and f(xmin) < min(f(0.4), f(4))
    return {"evtfa": "%.4f" % f(0.4), "evtfb": "%.4f" % f(4),
            "evtxmax": "%.4f" % xmax, "evtmax": "%.4f" % f(xmax),
            "evtxmin": "%.4f" % xmin, "evtmin": "%.4f" % f(xmin)}


def uniform():
    eps, out = 0.25, {}
    for name, c in (("a", 0.8), ("b", 0.4), ("c", 0.2)):
        d = eps * c * c / (1 + eps * c)
        # delta is admissible: |1/x - 1/c| < eps for |x - c| < delta
        out["unif%sleft" % name] = "%.4f" % (c - d)
        out["unif%sright" % name] = "%.4f" % (c + d)
        out["unif%sdelta" % name] = ("%.3f" if d > 0.01 else "%.4f") % d
    return out


vals = thomae_continuity()
vals.update(evt())
vals.update(uniform())
thomae()
vals.update(ivt())
write_values("continuity", "continuity_data.py", vals)
