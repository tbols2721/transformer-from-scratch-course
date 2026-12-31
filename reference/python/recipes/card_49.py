"""Holes and asymptotes
We say “Y equals a divided by the quantity x minus h, plus b. The input x cannot equal h.”
OpenStax, Algebra and Trigonometry 2e, §5.6  Rational functions
https://openstax.org/books/algebra-and-trigonometry-2e/pages/5-6-rational-functions
"""
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
for side in (-1, 1):
    xs = [side*r/20 for r in range(5, 81)]
    ax.plot(xs, [1/x for x in xs], color="teal")
ax.axvline(0, linestyle=":", color="gray")
ax.axhline(0, linestyle=":", color="gray")
plt.show()
