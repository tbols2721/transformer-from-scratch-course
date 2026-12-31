"""Read a logarithmic scale
Interpretation  “The base-two logarithm of the count is the number of doublings from one.”
OpenStax, Algebra and Trigonometry 2e, §6.1  Exponential functions
https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-1-exponential-functions
https://matplotlib.org/stable/gallery/scales/log_demo.html
"""
# General notation  N=2^s,\quad s=\log_2 N
# We say “N equals two raised to s. The stage s equals the base two logarithm of N.”
# This example      2^4=16,\quad \log_2 16=4,\quad \log_2 32=5
# We say “Two to the fourth power is 16. Log base 2 of 16 is 4. Log base 2 of 32 is 5.”

import matplotlib.pyplot as plt
fig, ax = plt.subplots()
stages = list(range(6))
counts = [2**s for s in stages]
ax.set_yscale("log", base=2)
ax.set_yticks(counts, labels=[str(c) for c in counts])
ax.plot(stages, counts, "o--")
ax.set(xlabel="Stage", ylabel="Item count (log scale)", xticks=stages)
ax.grid(alpha=0.25)
plt.show()
