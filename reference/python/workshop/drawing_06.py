"""Read a signed prediction error
Interpretation  “Residual equals observed time minus predicted time, in milliseconds.”
OpenStax, Algebra and Trigonometry 2e, §4.3  Fitting linear models to data
https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-3-fitting-linear-models-to-data
https://matplotlib.org/stable/users/explain/quick_start.html
"""
# General notation  e_i=y_i-(mx_i+b)
# We say “e sub i is y sub i minus the quantity m times x sub i plus b.”
# This example      e_3=35-(10\cdot3+2)=35-32=3
# We say “The third residual equals 35 minus the quantity 10 times 3 plus 2. That is 35
# minus 32, or 3 milliseconds.”

import matplotlib.pyplot as plt
fig, ax = plt.subplots()
xs = [1, 2, 3, 4]
ys = [12, 21, 35, 42]
model = [10*x + 2 for x in xs]
errors = [y-p for y, p in zip(ys, model, strict=True)]
print(errors)
ax.plot(xs, model, "--")
ax.scatter(xs, ys, zorder=3)
i = 2
ax.vlines(xs[i], model[i], ys[i], color="darkorange", linewidth=3)
ax.set(xlabel="File size (MB)", ylabel="Latency (ms)", xticks=xs)
plt.show()
