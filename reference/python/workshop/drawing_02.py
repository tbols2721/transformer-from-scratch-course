"""Build a function from a table
Interpretation  “F of x is twice the input plus one. The pair x, f of x gives a point.”
OpenStax, Algebra and Trigonometry 2e, §3.1  Functions and function notation
https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-1-functions-and-function-notation
https://matplotlib.org/stable/users/explain/quick_start.html
"""
# General notation  f(x)=mx+b
# We say “f of x equals m times x plus b.”
# This example      f(-1)=2(-1)+1=-1,\quad f(0)=2(0)+1=1
# We say “f of negative 1 equals 2 times negative 1 plus 1, or negative 1. f of zero equals
# 2 times zero plus 1, or 1.”

import matplotlib.pyplot as plt
fig, ax = plt.subplots()
def f(x):
    return 2*x + 1

xs = [-1, 0, 1, 2]
ys = []
for x in xs:
    ys.append(f(x))
print(list(zip(xs, ys, strict=True)))
ax.plot(xs, ys)
ax.scatter(xs, ys, zorder=3)
ax.set(xlabel="Input x", ylabel="Output f(x)", xticks=xs)
ax.grid(alpha=0.25)
plt.show()
