"""Sampling a periodic function
We say “Y of t equals m plus a times the sine of the quantity two pi times t divided by T plus phi.”
OpenStax, Algebra and Trigonometry 2e, §8.1  Graphs of the sine and cosine functions
https://openstax.org/books/algebra-and-trigonometry-2e/pages/8-1-graphs-of-the-sine-and-cosine-functions
"""
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
from math import pi, sin
T = 4
for intervals in (160, 2):
    ts = [T*k/intervals for k in range(intervals+1)]
    ys = [sin(2*pi*t/T) for t in ts]
    ax.plot(ts, ys, "-" if intervals == 160 else "o--")
plt.show()
