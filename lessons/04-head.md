# 4 · Put one attention head together

[Previous](03-weights.md) · [Notation](../NOTATION.md)

**One stop at a time.** Predict the result and try the task first. Then open the worked example for that stop. Trace a labeled term to the graph and the Python code. [How to run one example](examples/README.md)

## Stop A · Read a matrix as a rule

Use a row for each token. The two columns hold features. For this small example we choose the weights by hand.

| Matrix | Row 1 | Row 2 | Row 3 |
| --- | --- | --- | --- |
| $X$ | $[1,0]$ | $[0,1]$ | $[1,0]$ |
| $W_Q$ and $W_K$ | $[1,0]$ | $[0,1]$ | — |
| $W_V$ | $[2,0]$ | $[0,4]$ | — |

A row times a matrix takes one dot product with each **column**. Predict $[3,5]W_V$. Then use the second row of $X$ instead. Why does this recover the middle pair in Lesson 1?

<details>
<summary>After your attempt · Worked example · Turn a column into one feature</summary>

Project $[2,3]$ into three features. The second column is $[4,-1]$ read vertically. Will its negative entry outweigh the positive one?

**General notation**

$$
\underbrace{z_c}_{\text{output slot}}= \overbrace{\sum_{r=1}^{D}}^{\text{input features}} \underbrace{x_r}_{\text{row entry}} \overbrace{W_{r,c}}^{\text{column entry}}
$$

**We say** “Z sub c equals the sum from r equals one through D of x sub r times W sub r comma c.”

**This example**

$$
\underbrace{z_2}_{\text{second feature}}= \overbrace{[2,3]}^{\text{input}}\cdot \underbrace{[4,-1]}_{\text{column two}}=8-3=5
$$

**We say** “Z sub two is the dot product of two and three with four and negative one. Eight minus three equals five.”

**Trace the calculation**

1. The two rows of $W$ are $[1,4,0]$ and $[0,-1,2]$. A two-entry input can multiply this matrix because it has two rows.
2. Read down column two. The first product is eight. The second subtracts three. Their sum gives one of the three outputs.
3. `zip(*weights, strict=True)` groups matching positions across rows. Each group is a column, so the loop returns one number per column.

**Read the graph**

![One dot product per output column. The middle bar has height 5.](figures/04-a.svg)

The middle bar has height 5. The number of bars follows the output width, even though the input has only two entries.

**Python implementation**

```python
def project_row():
    x = [2, 3]
    weights = [[1, 4, 0], [0, -1, 2]]
    return [sum(a * b for a, b in zip(x, column, strict=True))
            for column in zip(*weights, strict=True)]


print(project_row())
```

From the repository root, `python lessons/examples/head.py A` prints the result. Add `--plot` to draw the graph. [Example source](examples/head.py) · [Plotting guide](examples/README.md)

**Predict one change.** The second bar uses the second column from `zip(*weights, strict=True)`. What if you zero only that column?

</details>

## Stop B · Three jobs from one input

Use three projections, $Q=XW_Q,\qquad K=XW_K,\qquad V=XW_V$.

Each projection uses the same rule at every position. The three jobs can learn different rules. We made the first two rules identical to simplify the arithmetic. Change only $W_V$. Predict whether the scores, fractions or output values can change in this head.

<details>
<summary>After your attempt · Worked example · Three projections from one row</summary>

Reduce each projection to a single column. Use the same input $[1,2]$ for all three jobs. Which projection supplies the content?

**General notation**

$$
[\underbrace{q_i}_{\text{query}}, \overbrace{k_i}^{\text{key}}, \underbrace{v_i}_{\text{value}}]=\overbrace{x_i}^{\text{one row}}[W_Q\;W_K\;W_V]
$$

**We say** “Query i, key i and value i come from multiplying row x sub i by the query, key and value columns side by side.”

**This example**

$$
\overbrace{[1,2]}^{\text{input}} \underbrace{\begin{bmatrix}1&0&2\\0&1&-1\end{bmatrix}}_{\text{three columns}} = \overbrace{[1,2,0]}^{\text{query, key, value}}
$$

**We say** “Multiply the row one and two by the matrix with rows one, zero, two and zero, one, negative one. The result is one, two, zero.”

**Trace the calculation**

1. The first column copies the first feature into the query. The second copies the second feature into the key.
2. The value column gives twice one minus two, or zero. A row can have a nonzero key and supply zero content.
3. A single matrix product groups three separate linear maps. Real heads can give each job more than one column.

**Read the graph**

![One input can serve three different jobs. The value bar has height zero.](figures/04-b.svg)

The value bar has height zero. Changing only the last column leaves the query and key unchanged.

**Python implementation**

```python
def three_jobs():
    x = [1, 2]
    columns = [[1, 0], [0, 1], [2, -1]]
    return [sum(a * b for a, b in zip(x, w, strict=True))
            for w in columns]


print(three_jobs())
```

From the repository root, `python lessons/examples/head.py B` prints the result. Add `--plot` to draw the graph. [Example source](examples/head.py) · [Plotting guide](examples/README.md)

**Predict one change.** The last bar comes from the third projection. If its column changes to `[2, 1]`, which bars can change?

</details>

## Stop C · Decode the equation from the inside out

Read this rule one factor at a time. Start inside the parentheses in $Y=\operatorname{softmax}_{\mathrm{row}}\left(\frac{QK^\top}{\sqrt{d_k}}+M\right)V$.

| Piece | Say it | Shape here |
| --- | --- | --- |
| $K^\top$ | Turn each key row into a column | 2 × 3 |
| $QK^\top$ | Compare every query with every key | 3 × 3 |
| $M$ | Add zero to allowed scores and negative infinity to hidden scores | 3 × 3 |
| $A$ | Scale the raw scores, apply the mask, then normalize each row with softmax | 3 × 3 |
| $Y=AV$ | Use each row of fractions to mix the values | 3 × 2 |

The additive mask in the formula is equivalent to skipping hidden positions in Lesson 3. Use one mask convention throughout your code.

Pick just one number, $Y_{3,2}$. Which row of $A$ meets which column of $V$? Write the three products before you look back at the earlier result.

<details>
<summary>After your attempt · Worked example · Follow one query all the way through</summary>

Take a query equal to 1 with key width 1. The two values are 2 and 6. Which value should receive more weight if the keys are 0 and $\ln 3$?

**General notation**

$$
\underbrace{Y}_{\text{mixtures}}= \overbrace{\operatorname{softmax}_{\mathrm{row}}}^{\text{normalize each row}}\!\left(\frac{QK^\top}{\sqrt{d_k}}+\underbrace{M}_{\text{mask}}\right) \overbrace{V}^{\text{values}}
$$

**We say** “Y equals row-wise softmax of Q times K transpose divided by the square root of d sub k, plus M inside the softmax, all multiplied by V.”

**This example**

$$
\underbrace{y}_{\text{one output}}= \operatorname{softmax}\!\left(\overbrace{\tfrac{1[0,\ln3]}{\sqrt{1}}+[0,0]}^{\text{two allowed scores}}\right)\underbrace{\begin{bmatrix}2\\6\end{bmatrix}}_{\text{values}}= \overbrace{\tfrac14(2)+\tfrac34(6)}^{\text{mix}} =5
$$

**We say** “Multiply the query value of one by zero and by the natural log of three. Divide by the square root of one and add two zeros. Softmax gives one quarter and three quarters. One quarter of two plus three quarters of six is five.”

**Trace the calculation**

1. The scaled scores stay $[0,\ln 3]$. A zero mask entry leaves a score alone. Exponentiating gives relative masses 1 and 3. Divide by 4.
2. The first value contributes 0.5. The second contributes 4.5. Add once across sources to get 5. The code shifts both scores for stability.
3. This is one row of equation (1). We write the causal mask explicitly. The original equation shows the unmasked operation.

**Read the graph**

![Two sources contribute to one output. The first two bars are weighted values.](figures/04-c.svg)

The first two bars are weighted values. Their sum has the same units as the values. The weights alone would sum to one.

**Python implementation**

```python
def read_head():
    from math import exp, log, sqrt
    q, keys, values = 1, [0, log(3)], [2, 6]
    scores = [q * key / sqrt(1) + mask
              for key, mask in zip(keys, [0, 0], strict=True)]
    masses = [exp(s - max(scores)) for s in scores]
    parts = [m * v / sum(masses)
             for m, v in zip(masses, values, strict=True)]
    return parts + [sum(parts)]


print(read_head())
```

From the repository root, `python lessons/examples/head.py C` prints the result. Add `--plot` to draw the graph. [Example source](examples/head.py) · [Plotting guide](examples/README.md)

**Predict one change.** The second bar is `parts[1]`. How would the final bar move if the second value doubled and both keys stayed fixed?

</details>

## Stop D · Code the connections

Write `matmul(left, right)` with loops. Check the inner dimensions. Multiply a 2 × 3 table by a 3 × 1 table before trying a square matrix. Then connect the projections, scores, scaling, masking, softmax and value mixing in `head`. Return intermediate tables during debugging.

<details>
<summary>After your trace · Three checks</summary>

- The first output is $[2,0]$. It sees only itself.
- The last output is approximately $[1.6044,0.7911]$. The first and last queries match but their visible sets differ.
- Replace the third input row with $[9,9]$. Outputs one and two must stay fixed. A change suggests a mask or axis error.

</details>

Check each table against a second calculation using NumPy. Keep the loop version for debugging. An array product uses `@`. Elementwise multiplication uses `*`.

<details>
<summary>After your attempt · Worked example · Check the axis of the value product</summary>

The weight rows are $[1,0]$ and $[0.25,0.75]$. The value rows are $[2,8]$ and $[6,4]$. How many sums give a two-row output?

**General notation**

$$
\underbrace{Y_{i,c}}_{\text{one cell}}= \overbrace{\sum_{j=1}^{T}}^{\text{source axis}} \underbrace{A_{i,j}}_{\text{row entry}} \overbrace{V_{j,c}}^{\text{column entry}}
$$

**We say** “Y sub i comma c equals the sum over j from one through T of A sub i comma j times V sub j comma c.”

**This example**

$$
\underbrace{Y_{2,1}}_{\text{destination two}}= \overbrace{[0.25,0.75]}^{\text{weight row}}\cdot \underbrace{[2,6]}_{\text{value column}}=0.5+4.5=5
$$

**We say** “Y sub two comma one is the dot product of one quarter and three quarters with two and six. One half plus four and one half equals five.”

**Trace the calculation**

1. Fix row $i=2$ and column $c=1$. Read the first entry of each value row. You recover the same two contributions as in the preceding example.
2. Reset the total before moving to column two. Multiply 0.25 by 8 and 0.75 by 4, then add 2 and 3.
3. The first destination sees only its own row because its second weight is zero. A test with a changed second value can detect a leak at that destination.

**Read the graph**

![Each output cell reduces the source axis. The bottom row contains two equal numbers.](figures/04-d.svg)

The bottom row contains two equal numbers. They come from different value columns. Equality on one input does not prove that the code chose the right column.

**Python implementation**

```python
def mix_table():
    weights = [[1, 0], [0.25, 0.75]]
    values = [[2, 8], [6, 4]]
    table = []
    for row in weights:
        output = []
        for column in zip(*values, strict=True):
            output.append(sum(w * v for w, v in zip(row, column, strict=True)))
        table.append(output)
    return table


print(mix_table())
```

From the repository root, `python lessons/examples/head.py D` prints the result. Add `--plot` to draw the graph. [Example source](examples/head.py) · [Plotting guide](examples/README.md)

**Predict one change.** The bottom right cell is `table[1][1]`. If the last value row becomes `[6, 8]`, which output cells change?

</details>

**Sources for the worked examples**

[Vaswani et al., *Attention Is All You Need*, §3.2.1, Eq. (1)](https://arxiv.org/pdf/1706.03762#page=4) · [Projection matrices, §3.2.2](https://arxiv.org/pdf/1706.03762#page=4)

[Next · Tokens and positions](05-inputs.md) · [NumPy matrix product](https://numpy.org/doc/stable/reference/generated/numpy.matmul.html)
