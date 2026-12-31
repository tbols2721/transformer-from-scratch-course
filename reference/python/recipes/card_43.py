"""Coordinates and axis scales
We say “Point P has x-coordinate x and y-coordinate y. Read the horizontal coordinate first.”
OpenStax, Algebra and Trigonometry 2e, §2.1  The rectangular coordinate systems and graphs
https://openstax.org/books/algebra-and-trigonometry-2e/pages/2-1-the-rectangular-coordinate-systems-and-graphs
"""
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.axhline(0, color="gray")
ax.axvline(0, color="gray")
ax.plot([0, 3, 3], [0, 0, 2], "--")
ax.scatter([3], [2])
ax.set(xlim=(-1, 4), ylim=(-1, 3))
ax.set_aspect("equal")
plt.show()
