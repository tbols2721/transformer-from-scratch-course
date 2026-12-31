"""Lines through two points
We say “M equals y two minus y one, divided by x two minus x one.”
OpenStax, Algebra and Trigonometry 2e, §4.1  Linear functions
https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-1-linear-functions
"""
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
x1, y1 = 0, 0
x2, y2 = 3, 6
m = (y2-y1) / (x2-x1)
b = y1 - m*x1
xs = [-1, 4]
ax.plot(xs, [m*x+b for x in xs])
ax.scatter([x1, x2], [y1, y2])
plt.show()
