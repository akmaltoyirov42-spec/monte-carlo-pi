"""
estimate pi by throwing random darts at a square.

the idea: a circle of radius 1 sits inside a 2x2 square.
area of circle / area of square = pi/4.
so throw random points and: pi ~ 4 * (fraction that landed inside).
"""
import numpy as np

rng = np.random.default_rng()

for n in [100, 10_000, 1_000_000, 10_000_000]:
    x = rng.uniform(-1, 1, n)
    y = rng.uniform(-1, 1, n)
    inside = (x**2 + y**2 <= 1).mean()
    estimate = 4 * inside
    print(f"{n:>12,} darts -> pi = {estimate:.6f}   (off by {abs(estimate - np.pi):.6f})")
