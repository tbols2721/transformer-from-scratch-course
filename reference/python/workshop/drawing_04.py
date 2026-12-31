"""Find a rate between measurements
Interpretation  “Position equals initial position plus speed times elapsed time.”
OpenStax, Algebra and Trigonometry 2e, §4.1  Linear functions
https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-1-linear-functions
https://matplotlib.org/stable/users/explain/quick_start.html
"""
# General notation  v=\frac{p_2-p_1}{t_2-t_1},\quad p(t)=p_1+v(t-t_1)
# We say “Speed equals the change in position divided by the change in time. At time t, add
# speed times elapsed time to the first position.”
# This example      v=\frac{26-10}{6-2}=4,\quad p(4)=10+4(4-2)=18
# We say “Speed is (26 minus 10) over (6 minus 2), or 4 meters per second. At 4 seconds the
# position is 10 plus 4 times (4 minus 2), or 18 meters.”

import matplotlib.pyplot as plt
fig, ax = plt.subplots()
t1, p1 = 2, 10
t2, p2 = 6, 26
speed = (p2 - p1) / (t2 - t1)
start = p1 - speed*t1
ts = [t1, 4, t2]
ps = [start + speed*t for t in ts]
ax.plot(ts, ps)
ax.plot([t1, t2, t2], [p1, p1, p2], "--")
ax.scatter([t1, t2], [p1, p2], zorder=3)
ax.scatter([ts[1]], [ps[1]], marker="x", s=65, zorder=4)
ax.set(xlabel="Time (s)", ylabel="Position (m)", xticks=ts)
plt.show()
