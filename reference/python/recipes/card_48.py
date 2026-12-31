"""Exponential growth and decay
We say “Y sub t equals the starting amount A times r raised to t.”
OpenStax, Algebra and Trigonometry 2e, §6.1  Exponential functions
https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-1-exponential-functions
"""
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
A, r = 2, 0.5
ts = list(range(5))
ys = [A * r**t for t in ts]
ax.scatter(ts, ys)
ax.vlines(ts, 0, ys, linewidth=1)
ax.set_xlabel("period t")
plt.show()
