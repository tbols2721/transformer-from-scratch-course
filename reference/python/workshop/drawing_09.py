"""See two inputs on a contour map
Interpretation  “A contour joins points with the same loss. The gradient points toward the steepest increase when it is nonzero.”
OpenStax, Calculus 3, §4.6  Directional derivatives and the gradient
https://openstax.org/books/calculus-volume-3/pages/4-6-directional-derivatives-and-the-gradient
https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.contour.html
"""
# General notation  \nabla L(x,y)=(2x,2y)
# We say “The gradient of L at (x, y) is the vector (two x, two y).”
# This example      L(2,1)=2^2+1^2=5,\quad \nabla L(2,1)=(4,2)
# We say “L at (2, 1) equals 2 squared plus 1 squared, or 5. The gradient there is (4, 2).”

import matplotlib.pyplot as plt
fig, ax = plt.subplots()
grid = [k/20 for k in range(-60, 61)]
loss = [[x*x + y*y for x in grid] for y in grid]
cs = ax.contour(grid, grid, loss, levels=[1, 5, 9], colors="teal")
ax.clabel(cs)
ax.scatter([2], [1], color="darkorange")
ax.annotate("", xy=(2.8, 1.4), xytext=(2, 1),
            arrowprops=dict(arrowstyle="->", color="darkorange"))
ax.set_aspect("equal")
ax.set(xlabel="Parameter x", ylabel="Parameter y")
plt.show()
