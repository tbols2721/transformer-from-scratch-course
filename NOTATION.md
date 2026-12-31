# Read the math one symbol at a time

[Course home](README.md) · [First calculation](lessons/01-mix.md) · [Sources](SOURCES.md)

Start with one line of a formula. Name the object, its shape, the row you want and the coordinate that changes. Cover the rest of this page until you need another symbol.

## From a number to a table

| Written form | Read it aloud | What to picture |
| --- | --- | --- |
| $4$ | Four | A scalar, one number |
| $v=[0,4]$ | Vector v | Two ordered slots |
| $V$ | Matrix V | A table with a row for each value vector |
| $V\in\mathbb{R}^{3\times2}$ | V belongs to the real three-by-two matrices | Three rows of two numbers. The superscript describes shape. |
| $V_{2,1}$ | Row two, coordinate one | `values[1][0]` in nested Python lists |
| $V_{2,:}$ | Row two, all coordinates | `values[1]` in Python or `V[1, :]` in NumPy |
| $v_j$ | Value vector at position j | One whole row. In this course $v_j=V_{j,:}$. |
| $v_{jc}$ | Coordinate c of value j | A single number. The letters are separate indices. |
| $K^\top$ | K transpose | Interchange rows and columns. A 3 × 2 table becomes 2 × 3. |

The lessons number positions and coordinates starting at **one**. Python begins at **zero**. Token IDs are already zero-based labels. Never subtract one from a token ID to look it up.

## What do the operators ask me to do?

| Symbol | Meaning | Translation |
| --- | --- | --- |
| $\sum_{c=1}^D$ | Sum over c from 1 through D | Start with zero. Add one term per coordinate. Python `range(D)` visits 0 through D−1. |
| $a_jv_j$ | Scalar times vector | Multiply every slot by the same weight. Python list repetition is different. |
| $q\cdot k$ | Dot product | Pair matching slots, multiply, then add to one number. |
| $QK^\top$ | Matrix multiplication | Pair each query row with every original key row. `@` on arrays computes the matrix product. |
| $x^2,\sqrt{x}$ | Square, square root | In Python `x**2` squares x. The caret is a different operation. |
| $\lVert x\rVert$ | Vector length | Square each coordinate, sum, take the square root. |
| $\exp(x),\ln(x)$ | Exponential, natural log | Inverse operations for positive log inputs. $\exp(0)=1$ and $\ln(1)=0$. |
| $\approx$ | Approximately equal | A rounded or numerical comparison |
| $-\infty$ | Negative infinity | In a softmax mask this gives a hidden position zero mass when some score is finite. |
| $\mathbf{1}[j=u]$ | Indicator | One for a true condition, zero otherwise |
| $\partial L/\partial w$ | Partial derivative of loss with respect to w | Sensitivity to a small change in one weight |
| $\nabla_W L$ | Gradient with respect to W | One partial derivative for each entry of W |
| $\eta,\epsilon,\mu,\sigma^2$ | Eta, epsilon, mu, sigma squared | Step size, small positive constant, mean, variance |
| $\gamma,\beta$ | Gamma, beta | Learned scale and offset in normalization |

## Which axis is which?

| Letter | Meaning in this course | Small example | Trainable build |
| --- | --- | ---: | ---: |
| $T$ | Number of positions | 3 | 1 to 8 |
| $D$ | Features in a model row | 2 | 4 |
| $H$ | Number of heads | 1 | 2 |
| $d_k$ | Features per key and query in one head | 2 | 2 |
| $d_v$ | Features per value in one head | 2 | 2 |
| $C$ | Vocabulary size | 3 when looking up colors | 3 |

$X$ holds input rows. $Q$, $K$ and $V$ hold query, key and value rows. $M$ is the mask. $A$ contains attention weights. $Y$ holds mixtures from one head. $W$ denotes a learned matrix. Its subscript names its job. For example, $W_Q$ projects a row into a query. In contrast, $Q_{ij}$ selects an entry. Read the definition before interpreting a subscript.

## Three readings of one cell

$$
Y_{i,c}=\sum_{j=1}^{T}A_{i,j}V_{j,c}
$$

- **In words.** For destination $i$, take some of coordinate $c$ from every source $j$.
- **On paper.** Slide your finger across row $i$ of $A$ and down column $c$ of $V$. Multiply matching entries and sum.
- **In a program.** Hold the destination and coordinate fixed. A running total changes as the source index moves. Reset the total before a new output cell.

For a fourth reading, draw an arrow from each source to the destination. Write the weight on that arrow. If you double a single value coordinate while holding weights fixed, which outputs see the change?

[Return to one head](lessons/04-head.md) · [Mathematics for Machine Learning, chapters 2–5](https://mml-book.github.io/)
