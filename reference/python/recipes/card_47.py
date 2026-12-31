"""Parabolas and the vertex
We say “Y equals a times the square of the quantity x minus h, plus k.”
OpenStax, Algebra and Trigonometry 2e, §5.1  Quadratic functions
https://openstax.org/books/algebra-and-trigonometry-2e/pages/5-1-quadratic-functions
"""
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
a, h, k = -1, 0, 4
xs = [r/20 for r in range(-40, 41)]
ys = [a*(x-h)**2+k for x in xs]
ax.plot(xs, ys)
ax.scatter([h], [k])
ax.axhline(0, color="gray")
plt.show()
