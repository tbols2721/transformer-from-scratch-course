"""Scatter plots and residuals
We say “E sub i equals the observed y sub i minus y hat sub i.”
OpenStax, Algebra and Trigonometry 2e, §4.3  Fitting linear models to data
https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-3-fitting-linear-models-to-data
"""
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
xs, ys = [0, 1, 2, 3], [0, 3, 4, 6]
predicted = [2*x for x in xs]
ax.scatter(xs, ys)
ax.plot(xs, predicted, "--")
ax.vlines(xs[1], predicted[1], ys[1],
          color="darkorange")
plt.show()
