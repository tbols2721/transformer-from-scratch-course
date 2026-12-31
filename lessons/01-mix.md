# 1 · Build one output from three rows

[Learning method](../LEARNING.md) · [Notation](../NOTATION.md) · [Workbook](../workbook.ipynb)

**One stop at a time.** Predict the result and try the task first. Then open the worked example for that stop. Trace a labeled term to the graph and the Python code. [How to run one example](examples/README.md)

## Stop A · One contribution

Imagine two measuring cups beside each token. The first holds red paint. The second holds blue paint. The numbers tell you how much is in each cup. You take the same fraction of both cups in a row.

| Position | Token | Red cup | Blue cup | Fraction to take |
| --- | --- | ---: | ---: | ---: |
| 1 | red | 2 | 0 | ¼ |
| 2 | blue | 0 | 4 | ½ |
| 3 | red | 2 | 0 | ¼ |

Cover the first and last rows. **How much blue do you take from the middle row?** Say the multiplication aloud. Stop here.

<details>
<summary>Hint if the fraction is the hard part</summary>

Imagine a different cup with 6 units. A half means splitting it into two equal portions and taking one. How much is in one portion? Now try your cup.

</details>

<details>
<summary>After your attempt · Worked example · One cup, one fraction</summary>

Here $V$ is the table of paint amounts. Its row $j$ is the vector $v_j$. One row holds 8 units of red and 12 of blue. Take a quarter. Focus on the second cup. What unit should the result have?

**General notation**

$$
\underbrace{u_{j,c}}_{\text{contribution}}= \overbrace{a_j}^{\text{row weight}}\,\underbrace{V_{j,c}}_{\text{one entry}}
$$

**We say** “The contribution u sub j comma c equals a sub j times V sub j comma c.”

**This example**

$$
\underbrace{u_{1,2}}_{\text{blue taken}}= \overbrace{\tfrac14}^{\text{fraction}} \times \underbrace{12}_{\text{blue available}}= \overbrace{3}^{\text{blue units}}
$$

**We say** “The contribution u sub one comma two equals one quarter times twelve, which is three.”

**Trace the calculation**

1. Fix source $j=1$ and coordinate $c=2$. The second slot of row one contains 12 blue units. The other slot plays no part.
2. Split 12 into four equal portions. One portion holds 3. The fraction has no units, so the result retains the units of paint.
3. `row[1]` selects the second cup. The function returns both heights so you can see the scale change.

**Read the graph**

![One source supplies a quarter of its blue paint. The second bar is a quarter of the first.](figures/01-a.svg)

The second bar is a quarter of the first. It measures one source's contribution before other rows enter.

**Python implementation**

```python
def one_cup():
    row = [8, 12]
    weight = 1 / 4
    blue = row[1]
    return [blue, weight * blue]


print(one_cup())
```

From the repository root, `python lessons/examples/mix.py A` prints the result. Add `--plot` to draw the graph. [Example source](examples/mix.py) · [Plotting guide](examples/README.md)

**Predict one change.** The bar labeled Taken comes from `weight * blue`. If you double `row[0]`, which blue bar moves?

</details>

## Stop B · Two coordinates

A pair such as $[0,4]$ is a vector here. A coordinate is one numbered slot in that vector. For each row, multiply each coordinate by the fraction at the right. Add the three red contributions together. Separately add the three blue contributions.

| Position | Red contribution | Blue contribution |
| --- | --- | --- |
| 1 | ¼ × 2 | ¼ × 0 |
| 2 | ½ × 0 | ½ × 4 |
| 3 | ¼ × 2 | ¼ × 0 |
| Total | Your first coordinate | Your second coordinate |

Write your two totals inside brackets. Predict what happens if you exchange the fractions for positions 1 and 3.

<details>
<summary>After your attempt · Check the pair</summary>

The red total is $0.5+0+0.5=1$. The blue total is $0+2+0=2$. The result is $[1,2]$. The two fractions you exchanged were equal. Try moving the whole first fraction to the third row. Their values are identical, so this also preserves the mixture.

</details>

<details>
<summary>After your attempt · Worked example · Scale both slots together</summary>

Take a quarter of each amount in $[8,12]$. Will the ratio of red to blue change?

**General notation**

$$
\underbrace{\mathbf u_j}_{\text{scaled row}}= \overbrace{a_j}^{\text{one scalar}}\,\underbrace{[V_{j,1},V_{j,2}]}_{\text{two coordinates}}
$$

**We say** “Vector u sub j equals the scalar a sub j times the pair V sub j comma one and V sub j comma two.”

**This example**

$$
\underbrace{\mathbf u_1}_{\text{one contribution}}= \overbrace{0.25}^{\text{shared weight}}\,\underbrace{[8,12]}_{\text{input row}}= \overbrace{[2,3]}^{\text{scaled row}}
$$

**We say** “Vector u sub one equals zero point two five times the pair eight and twelve. The scaled pair is two and three.”

**Trace the calculation**

1. A scalar is a single number. Multiply the first entry by one quarter to get 2. Restart with 12 to get 3.
2. Keep the products in different slots. Adding 2 to 3 would discard which color each number describes.
3. The loop visits each coordinate once. In Python, multiplying a list by an integer repeats it. Multiply the entries individually to scale the vector.

**Read the graph**

![One weight acts on every coordinate. Both coordinates shrink by the same factor.](figures/01-b.svg)

Both coordinates shrink by the same factor. The pair still has two parts red for every three parts blue.

**Python implementation**

```python
def scale_pair():
    row, weight = [8, 12], 0.25
    taken = []
    for amount in row:
        taken.append(weight * amount)
    return row, taken


print(scale_pair())
```

From the repository root, `python lessons/examples/mix.py B` prints the result. Add `--plot` to draw the graph. [Example source](examples/mix.py) · [Plotting guide](examples/README.md)

**Predict one change.** The blue bar for Taken comes from `taken[1]`. What would happen to both Taken bars if you changed `weight` to 0.5?

</details>

## Stop C · Read the same operation in math

Let $v_j$ mean the pair at position $j$. Let $a_j$ be its fraction. Call the output pair $y$.

For the three rows, use $y=a_1v_1+a_2v_2+a_3v_3=\sum_{j=1}^{3}a_jv_j$.

Read the last part as “for each row from one through three, multiply its weight by its pair and add the results.” The big $\sum$ shortens a list of additions. It does no new arithmetic.

Pick out just the blue total. Read $v_{2,2}$ as “row two, coordinate two.” Point to that cell in the original table. Write the other two terms for this coordinate.

<details>
<summary>After your attempt · Worked example · Trace one accumulator</summary>

Take a quarter from $[8,12]$ and three quarters from $[4,0]$. Follow red only. Which row contributes more red?

**General notation**

$$
\underbrace{y_c}_{\text{one output}}= \overbrace{\sum_{j=1}^{T}}^{\text{visit each source}} \underbrace{a_j}_{\text{weight}} \overbrace{V_{j,c}}^{\text{fixed coordinate}}
$$

**We say** “Output y sub c equals the sum from j equals one through T of a sub j times V sub j comma c.”

**This example**

$$
\underbrace{y_1}_{\text{red total}}= \overbrace{0.25(8)}^{\text{row one}}+\underbrace{0.75(4)}_{\text{row two}}= \overbrace{2+3}^{\text{contributions}}=5
$$

**We say** “Y sub one equals one quarter times eight plus three quarters times four. Two plus three equals five.”

**Trace the calculation**

1. Fix $c=1$ and set the source count $T=2$. The summation sign tells you to repeat the multiplication, increasing $j$ by one.
2. Start the total at 0. Row one adds 2. Row two adds 3 to the previous 2, so the total becomes 5.
3. The Python trace includes the initial zero. Its index counts completed additions. The loop visits the first weight and first row together. Python selects the red slot with `c - 1`.

**Read the graph**

![Running total for coordinate 1. Read the rise between bars.](figures/01-c.svg)

Read the rise between bars. The rise from 2 to 5 is the second contribution. The final height is the mixture's red coordinate.

**Python implementation**

```python
def one_channel():
    rows = [[8, 12], [4, 0]]
    weights = [0.25, 0.75]
    c = 1
    total = 0
    trace = [total]
    for weight, row in zip(weights, rows, strict=True):
        total += weight * row[c - 1]
        trace.append(total)
    return trace


print(one_channel())
```

From the repository root, `python lessons/examples/mix.py C` prints the result. Add `--plot` to draw the graph. [Example source](examples/mix.py) · [Plotting guide](examples/README.md)

**Predict one change.** The last bar is `trace[2]`. Predict how the trace changes if you reverse the two rows and their weights together.

</details>

## Stop D · Tell Python which cell you mean

Python counts list positions from zero. Given `cups = [[5, 8], [9, 6]]`, predict which number `cups[0][1]` selects. The first bracket selects a row. The second selects a coordinate in it.

In the [workbook](../workbook.ipynb), enter the three original pairs yourself in a list named `values`. Write the expression that selects $v_{2,2}$. Predict its result before running the cell.

Next, write `mix(weights, values)`. Begin with one coordinate and a running total. Generalize to both coordinates. Give each output slot a fresh total. Check the original table, then try weights $[0,1,0]$. Explain the result before checking it.

**Why this belongs in a Transformer.** You just computed one row of the product $AV$. Each row of $A$ contains a set of weights. Each row of $V$ supplies a value. Paint is just a way to see the arithmetic. Real coordinates can be negative. We chose the fractions here. Next you will learn where they come from.

<details>
<summary>After your attempt · Worked example · Find a value by address</summary>

A new table has rows $[5,8,9]$ and $[7,6,1]$. You want the last entry of the first row. Which Python index must change to move down one row?

**General notation**

$$
\underbrace{V_{j,c}}_{\text{math entry}}= \overbrace{\mathrm{rows}[j-1]}^{\text{select row}} \underbrace{[c-1]}_{\text{select slot}}
$$

**We say** “V sub j comma c is rows at index j minus one, then at index c minus one.”

**This example**

$$
\underbrace{V_{1,3}}_{\text{first row, third slot}}= \overbrace{\mathrm{rows}[0]}^{\text{first list}} \underbrace{[2]}_{\text{third entry}}=9
$$

**We say** “V sub one comma three is rows at zero, then at two. The value is nine.”

**Trace the calculation**

1. Number the rows from 1 through 2 and the columns from 1 through 3. Python uses row indices 0 and 1 and column indices 0, 1 and 2.
2. The first lookup returns the list $[5,8,9]$. The next lookup selects 9. Subtract one from each position exactly once.
3. The loop below fetches every cell with this rule so you can check both axes. A token ID used as an address already starts at zero.

**Read the graph**

![Follow the row first and the column second. Find the 9 in the top right.](figures/01-d.svg)

Find the 9 in the top right. Compare it with the 1 directly below. Only the row address changes.

**Python implementation**

```python
def locate():
    rows = [[5, 8, 9], [7, 6, 1]]
    return [[rows[j - 1][c - 1] for c in (1, 2, 3)]
            for j in (1, 2)]


print(locate())
```

From the repository root, `python lessons/examples/mix.py D` prints the result. Add `--plot` to draw the graph. [Example source](examples/mix.py) · [Plotting guide](examples/README.md)

**Predict one change.** The top right cell is `rows[0][2]`. To move one column left, which index would you decrement?

</details>

**Sources for the worked examples**

[Vaswani et al., *Attention Is All You Need*, §3.2.1, Eq. (1)](https://arxiv.org/pdf/1706.03762#page=4) · [Python sequence indexing](https://docs.python.org/3/library/stdtypes.html#common-sequence-operations)

[Next · Compare two rows](02-compare.md)
