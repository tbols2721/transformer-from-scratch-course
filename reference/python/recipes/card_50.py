"""Intersections of two lines
We say “M one times x plus b one equals m two times x plus b two.”
OpenStax, Algebra and Trigonometry 2e, §11.1  Systems of linear equations two variables
https://openstax.org/books/algebra-and-trigonometry-2e/pages/11-1-systems-of-linear-equations-two-variables
"""
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
xs = [-2, 4]
ax.plot(xs, xs, label="y = x")
ax.plot(xs, [4-x for x in xs], label="y = 4 - x")
ax.scatter([2], [2])
ax.legend()
plt.show()
