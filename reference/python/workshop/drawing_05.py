"""Leave a break in the curve
Interpretation  “Y equals one divided by x. Zero is excluded from the domain.”
OpenStax, Algebra and Trigonometry 2e, §5.6  Rational functions
https://openstax.org/books/algebra-and-trigonometry-2e/pages/5-6-rational-functions
https://matplotlib.org/stable/users/explain/quick_start.html
"""
# General notation  f(x)=\frac{1}{x},\quad x\ne0
# We say “f of x equals one over x, with x different from zero.”
# This example      f(-0.1)=-10,\quad f(0.1)=10,\quad 0\notin D_f
# We say “f of negative 0.1 equals negative 10. f of 0.1 equals 10. Zero does not belong to
# the domain of f.”

import matplotlib.pyplot as plt
fig, ax = plt.subplots()
for side in (-1, 1):
    xs = [side*k/100 for k in range(10, 301)]
    ys = [1/x for x in xs]
    ax.plot(xs, ys, color="teal")
ax.axvline(0, linestyle="--", color="gray")
ax.axhline(0, linestyle=":", color="gray")
ax.set(xlabel="Input x", ylabel="Reciprocal 1/x")
plt.show()
