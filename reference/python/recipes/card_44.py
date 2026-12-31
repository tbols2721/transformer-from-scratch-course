"""Function tables
We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
OpenStax, Algebra and Trigonometry 2e, §3.1  Functions and function notation
https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-1-functions-and-function-notation
"""
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
xs = [-2, -1, 0, 1, 2]
ys = [x*x for x in xs]
ax.scatter(xs, ys, color="darkorange")
grid = [r/50 for r in range(-100, 101)]
ax.plot(grid, [x*x for x in grid])
plt.show()
