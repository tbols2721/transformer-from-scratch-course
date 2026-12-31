"""Parametric curves
We say “X equals h plus a times cosine t. Y equals k plus b times sine t.”
OpenStax, Algebra and Trigonometry 2e, §10.7  Parametric equations graphs
https://openstax.org/books/algebra-and-trigonometry-2e/pages/10-7-parametric-equations-graphs
"""
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
from math import pi, sin, cos
ts = [2*pi*r/160 for r in range(161)]
xs = [3*cos(t) for t in ts]
ys = [sin(t) for t in ts]
ax.plot(xs, ys)
ax.set_aspect("equal")
plt.show()
