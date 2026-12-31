"""Test whether a graph gives a function
Interpretation  “X squared plus y squared equals four. At x equal to zero, y can be two or negative two.”
OpenStax, Algebra and Trigonometry 2e, §10.7  Parametric equations graphs
https://openstax.org/books/algebra-and-trigonometry-2e/pages/10-7-parametric-equations-graphs
https://matplotlib.org/stable/users/explain/quick_start.html
"""
# General notation  x^2+y^2=r^2
# We say “x squared plus y squared equals the square of the radius r.”
# This example      0^2+y^2=2^2\quad\Longrightarrow\quad y=\pm2
# We say “Zero squared plus y squared equals 2 squared. The two possible values of y are
# positive 2 and negative 2.”

import matplotlib.pyplot as plt
fig, ax = plt.subplots()
from math import sqrt
xs = [k/100 for k in range(-200, 201)]
upper = [sqrt(4 - x*x) for x in xs]
lower = [-y for y in upper]
ax.plot(xs, upper, label="Upper")
ax.plot(xs, lower, "--", label="Lower")
ax.axvline(0, color="gray", linewidth=1)
ax.scatter([0, 0], [2, -2], zorder=3)
ax.set_aspect("equal")
ax.set(xlabel="x", ylabel="y", xlim=(-3, 3), ylim=(-2.4, 2.4))
plt.show()
