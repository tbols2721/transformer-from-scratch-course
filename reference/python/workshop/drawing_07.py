"""Catch a missed peak
Interpretation  “One cycle takes four seconds. Two equal sampling intervals are two seconds apart.”
OpenStax, Algebra and Trigonometry 2e, §8.1  Graphs of the sine and cosine functions
https://openstax.org/books/algebra-and-trigonometry-2e/pages/8-1-graphs-of-the-sine-and-cosine-functions
https://matplotlib.org/stable/users/explain/quick_start.html
"""
# General notation  y(t)=\sin(2\pi t/T)
# We say “y of t equals the sine of two pi times t divided by the period T.”
# This example      y(1)=\sin(2\pi/4)=1,\quad y(2)=\sin(\pi)=0
# We say “y of 1 is sine of two pi over 4, or 1. y of 2 is sine of pi, or zero.”

import matplotlib.pyplot as plt
fig, ax = plt.subplots()
from math import pi, sin
def signal(t):
    return sin(2*pi*t/4)

dense = [k/50 for k in range(201)]
sparse = [0, 2, 4]
ax.plot(dense, [signal(t) for t in dense])
ax.plot(sparse, [signal(t) for t in sparse], "o--")
ax.set(xlabel="Time (s)", ylabel="Amplitude", xticks=range(5))
ax.grid(alpha=0.25)
plt.show()
