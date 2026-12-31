"""Mark a point on labeled axes
Interpretation  “Fifteen minutes across and sixty liters up specify one observation.”
OpenStax, Algebra and Trigonometry 2e, §2.1  The rectangular coordinate systems and graphs
https://openstax.org/books/algebra-and-trigonometry-2e/pages/2-1-the-rectangular-coordinate-systems-and-graphs
https://matplotlib.org/stable/users/explain/quick_start.html
"""
# General notation  (n_x,n_y)=(x/s_x,y/s_y)
# We say “The two tick counts equal x divided by the horizontal scale and y divided by the
# vertical scale.”
# This example      P=(15,60),\quad (15/5,60/20)=(3,3)
# We say “The point is (15, 60). Fifteen divided by 5 is 3. Sixty divided by 20 is 3. Move
# three intervals on each axis.”

import matplotlib.pyplot as plt
fig, ax = plt.subplots()
x, y = 15, 60
ax.set(xlabel="Time (min)", ylabel="Volume (L)")
ax.set_xticks(range(0, 21, 5))
ax.set_yticks(range(0, 81, 20))
ax.plot([0, x, x], [0, 0, y], "--")
ax.scatter([x], [y], zorder=3)
ax.set(xlim=(0, 20), ylim=(0, 80))
ax.grid(alpha=0.25)
plt.show()
