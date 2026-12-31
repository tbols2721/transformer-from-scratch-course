"""Shifts, stretches and reflections
We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
OpenStax, Algebra and Trigonometry 2e, §3.5  Transformation of functions
https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-5-transformation-of-functions
"""
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
a, h, k = -2, 1, 3
xs = [h-2, h, h+2]
ys = [a*abs(x-h)+k for x in xs]
ax.plot(xs, ys)
ax.scatter([h], [k], color="darkorange")
ax.axvline(h, linestyle=":")
plt.show()
