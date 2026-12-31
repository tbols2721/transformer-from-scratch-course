"""Piecewise functions
We say “Use the first rule when x is less than h. Use the second rule when x is greater than or equal to h.”
OpenStax, Algebra and Trigonometry 2e, §3.2  Domain and range
https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-2-domain-and-range
"""
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.plot([-2, 0], [-1, -1])
ax.plot([0, 2], [1, 1])
ax.scatter([0], [-1], facecolors="white",
           edgecolors="teal", zorder=3)
ax.scatter([0], [1], color="teal", zorder=3)
plt.show()
