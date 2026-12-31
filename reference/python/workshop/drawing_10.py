"""Read a causal attention map
Interpretation  “Row i contains the weights used at query position i. Column j names a source. A future source has weight zero.”
Vaswani et al., Attention Is All You Need (2017), §3.2.1, Eq. (1) and §3.2.3
https://arxiv.org/pdf/1706.03762#page=5
https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.imshow.html
"""
# General notation  y_i=\sum_{j=1}^i a_{ij}v_j
# We say “Y sub i equals the sum from j equals 1 through i of attention weight a sub i j
# times value v sub j.”
# This example      y_1=1\cdot2=2,\quad y_3=\frac{2+8+2}{3}=4
# We say “Y sub 1 equals 1 times 2, or 2. Y sub 3 equals the sum of 2, 8 and 2 divided by 3,
# or 4.”

import matplotlib.pyplot as plt
fig, ax = plt.subplots()
labels = ["1 red", "2 blue", "3 red"]
values = [2, 8, 2]
weights = [[1/(i+1) if j <= i else 0 for j in range(3)]
           for i in range(3)]
print([sum(a*v for a, v in zip(row, values)) for row in weights])
ax.imshow(weights, vmin=0, vmax=1, cmap="Blues", interpolation="nearest")
for i, row in enumerate(weights):
    for j, a in enumerate(row):
        ax.text(j, i, f"{a:.2f}", ha="center", va="center",
                color="white" if a > 0.6 else "black")
ax.set_xticks(range(3), labels=labels)
ax.set_yticks(range(3), labels=labels)
ax.set(xlabel="Source", ylabel="Query")
plt.show()
