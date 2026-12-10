"""Data of the figures of Chapter 12 (Fourier Series).

Writes, in book/figures/:
  fourier-sawtooth-<N>.dat, N = 3, 10, 40
      the partial sums S_N(x) = 2 sum_{n <= N} (-1)^(n+1) sin(nx)/n of the
      sawtooth at x = -pi + 2 pi k/500 (Figure fourier:fig:sawtooth);
  fourier-dirichlet.dat, fourier-fejer.dat
      the kernels D_8(t) = 1/2 + sum_{n <= 8} cos nt and
      F_8 = (D_0 + ... + D_8)/9 at t = -pi + 2 pi k/400
      (Figure fourier:fig:kernels);
  fourier-values.tex
      the overshoot (max S_N - pi)/(2 pi) of S_N on (0, pi), in percent of
      the jump 2 pi, for N = 10, 40, 160 (computed on a grid of step
      pi/(400 N) near pi, where the maximum lies).

Run from the repository root:  python3 tools/fourier_data.py
"""
from math import cos, pi, sin

from figlib import write_table, write_values


def S(N, x):
    return 2 * sum((-1) ** (n + 1) * sin(n * x) / n for n in range(1, N + 1))


def D(N, t):
    return 0.5 + sum(cos(n * t) for n in range(1, N + 1))


xs = [-pi + 2 * pi * k / 500 for k in range(501)]
for N in (3, 10, 40):
    write_table("fourier-sawtooth-%d.dat" % N, ["x", "y"],
                [(x, S(N, x)) for x in xs], "%.3f")
ts = [-pi + 2 * pi * k / 400 for k in range(401)]
write_table("fourier-dirichlet.dat", ["t", "y"], [(t, D(8, t)) for t in ts],
            "%.3f")
write_table("fourier-fejer.dat", ["t", "y"],
            [(t, sum(D(k, t) for k in range(9)) / 9) for t in ts], "%.3f")


def overshoot(N):
    # the maximum of S_N on (0, pi) is near pi - pi/N; search pi(1-4/N, 1)
    m = 400 * N
    best = max(S(N, pi - pi * k / m) for k in range(1, 4 * 400 + 1))
    return 100 * (best - pi) / (2 * pi)


write_values("fourier", "fourier_data.py",
             {"gibbs%d" % N: "%.1f" % overshoot(N) for N in (10, 40, 160)})
