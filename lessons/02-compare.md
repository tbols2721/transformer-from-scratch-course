# 2 · Give each pair a score

[Previous](01-mix.md) · [Notation](../NOTATION.md)

**One stop at a time.** Predict the result and try the task first. Then open the worked example for that stop. Trace a labeled term to the graph and the Python code. [How to run one example](examples/README.md)

## Stop A · What counts as a match?

Each position makes a **query**. Each source position offers a **key**. A score measures how strongly this particular query and key line up. A separate **value** supplies the content to mix. You already used the values in Lesson 1.

For now, use the following prepared numbers. The last query is $q_3=[1,0]$.

| Source $j$ | Key $k_j$ | Value $v_j$ |
| --- | --- | --- |
| 1 · red | [1, 0] | [2, 0] |
| 2 · blue | [0, 1] | [0, 4] |
| 3 · red | [1, 0] | [2, 0] |

Which coordinate of a key can affect the result when the query multiplies its second coordinate by zero?

<details>
<summary>After your attempt · Worked example · Which slot survives?</summary>

Use a query $[0,-2]$ and a key $[7,3]$. Predict the sign of each contribution.

**General notation**

$$
\underbrace{p_c}_{\text{one product}}= \overbrace{q_{i,c}}^{\text{query entry}}\,\underbrace{k_{j,c}}_{\text{key entry}}
$$

**We say** “P sub c equals q sub i comma c times k sub j comma c.”

**This example**

$$
\underbrace{[p_1,p_2]}_{\text{products}}= [\overbrace{0(7)}^{\text{first slot}},\underbrace{(-2)(3)}_{\text{second slot}}]=[0,-6]
$$

**We say** “The first product is zero times seven. The second is negative two times three. The products are zero and negative six.”

**Trace the calculation**

1. Freeze query position $i$ and source position $j$. Move only the coordinate $c$. The query's first entry multiplies any first key entry by zero.
2. At the next coordinate the negative sign comes from the query. Multiplying two by three gives six, so this contribution is negative six.
3. The list keeps the products separate. A value vector would enter later, when you use weights to mix content.

**Read the graph**

![A query can ignore one key coordinate. The first bar sits at zero.](figures/02-a.svg)

The first bar sits at zero. Moving the key's first entry from 7 to 70 would leave both heights unchanged.

**Python implementation**

```python
def score_parts():
    query, key = [0, -2], [7, 3]
    return [q * k for q, k in zip(query, key, strict=True)]


print(score_parts())
```

From the repository root, `python lessons/examples/compare.py A` prints the result. Add `--plot` to draw the graph. [Example source](examples/compare.py) · [Plotting guide](examples/README.md)

**Predict one change.** The right bar comes from the second pair in `zip`. If `key[1]` becomes negative, how does that bar change?

</details>

## Stop B · The dot product

For a warm-up, predict the sign of $[2,3]\cdot[4,1]$. Pair up matching slots. Multiply the pairs. Add the products. You get one number.

For keys of width two, use $r_{ij}=q_i\cdot k_j=\sum_{c=1}^{2}q_{ic}k_{jc}$.

Read $r_{32}$ as “the raw score from query three to key two.” Hold $i=3$ fixed. Move $j$ through the three keys. Inside each pair, move $c$ through the two coordinates. Write each product on paper.

<details>
<summary>After your attempt · Check the last row</summary>

The three scores are $[1,0,1]$. Position 2 still has a value. A zero raw score does not remove it from the mixture. Test that idea in Lesson 3.

</details>

<details>
<summary>After your attempt · Worked example · One dot product from two products</summary>

Compare query $[3,2]$ with key $[4,-1]$. Should the final score exceed the first product?

**General notation**

$$
\underbrace{r_{i,j}}_{\text{raw score}}= \overbrace{\sum_{c=1}^{d_k}}^{\text{all key coordinates}} \underbrace{q_{i,c}}_{\text{query}} \overbrace{k_{j,c}}^{\text{key}}
$$

**We say** “R sub i comma j equals the sum from c equals one through d sub k of q sub i comma c times k sub j comma c.”

**This example**

$$
\underbrace{r_{1,2}}_{\text{one pair}}= \overbrace{3(4)}^{\text{slot one}} + \underbrace{2(-1)}_{\text{slot two}} = \overbrace{12-2}^{\text{add}} = 10
$$

**We say** “R sub one comma two equals three times four plus two times negative one. Twelve minus two equals ten.”

**Trace the calculation**

1. The width $d_k=2$ counts coordinates. The subscripts 1 and 2 in $r_{1,2}$ select the query and the key, respectively.
2. The first pair adds 12 to zero. The second pair adds negative 2. This leaves the scalar 10.
3. The last list entry below is the score. The other two entries show the intermediate products. Strict pairing detects unequal lengths.

**Read the graph**

![Matching coordinates give one raw score. The negative contribution points down.](figures/02-b.svg)

The negative contribution points down. Its magnitude explains why the score ends two units below the first product.

**Python implementation**

```python
def dot_trace():
    q, k = [3, 2], [4, -1]
    parts = [x * y for x, y in zip(q, k, strict=True)]
    return parts + [sum(parts)]


print(dot_trace())
```

From the repository root, `python lessons/examples/compare.py B` prints the result. Add `--plot` to draw the graph. [Example source](examples/compare.py) · [Plotting guide](examples/README.md)

**Predict one change.** The final bar is `sum(parts)`. What would a zero first feature in `q` do to its sign?

</details>

## Stop C · Draw the same calculation

Draw an arrow one unit to the right for red. Draw an arrow one unit up for blue. The rightward query measures the horizontal component of each arrow. In general $q\cdot k=\lVert q\rVert\lVert k\rVert\cos\theta$ for nonzero vectors. Both length and angle matter.

Double only the first key. Predict which score changes. Does its angle change? Does its value change?

<details>
<summary>After your attempt · Worked example · Hold direction fixed</summary>

Choose a query of length 2. Set the angle to 60 degrees. Vary the key length from 1 through 4. Should doubling length double the score?

**General notation**

$$
\underbrace{q\cdot k}_{\text{score}}= \overbrace{\lVert q\rVert}^{\text{query length}} \underbrace{\lVert k\rVert}_{\text{key length}} \overbrace{\cos\theta}^{\text{angle factor}}
$$

**We say** “Q dot k equals the length of q times the length of k times the cosine of theta.”

**This example**

$$
\underbrace{r}_{\text{score}}= \overbrace{2}^{\text{query length}} \times \underbrace{3}_{\text{key length}} \times \overbrace{\cos(60^\circ)}^{\text{one half}} =3
$$

**We say** “The score is two times three times the cosine of sixty degrees. Two times three times one half equals three.”

**Trace the calculation**

1. The geometric formula applies to two nonzero vectors in Euclidean space. Project 3 units of key onto the query direction. The projection is $3/2$ units.
2. Multiply that projection by the query length 2. You obtain 3. Here the fixed factors multiply to one.
3. Python's cosine uses radians. Convert 60 degrees before evaluating it. Small floating-point differences can remain.

**Read the graph**

![A fixed angle gives a constant slope. Follow the line to key length 3.](figures/02-c.svg)

Follow the line to key length 3. The slope would become zero for a right angle, even as length increases.

**Python implementation**

```python
def length_sweep():
    from math import cos, radians
    factor = 2 * cos(radians(60))
    return [(length, factor * length) for length in range(1, 5)]


print(length_sweep())
```

From the repository root, `python lessons/examples/compare.py C` prints the result. Add `--plot` to draw the graph. [Example source](examples/compare.py) · [Plotting guide](examples/README.md)

**Predict one change.** The third point comes from `length = 3`. What slope would `radians(120)` give?

</details>

## Stop D · Turn a row into a table

Use queries $[1,0]$, $[0,1]$, $[1,0]$ in that order. On paper, reserve a three-by-three grid. Row $i$ always asks the question. Column $j$ always supplies the key.

Write `dot(left, right)` yourself. Check [2, 3] against [4, 1], reject unequal lengths and try a negative component. Then write `scores(queries, keys)` that calls your dot product for each pair. This function returns **raw** scores. Scaling comes later.

**Test your mental model.** How many scores would two queries and five keys give you? Which loop determines the row count?

<details>
<summary>After your attempt · Worked example · Read a rectangular score table</summary>

Use query rows $[2,0]$ and $[1,-1]$. The key rows are $[1,1]$, $[0,2]$ and $[2,3]$. Which dimension counts comparisons for one query?

**General notation**

$$
\begin{gathered}
\underbrace{R}_{\text{score table}}= \overbrace{Q}^{\text{query rows}}\,\underbrace{K^\top}_{\text{keys as columns}}\\[8pt]
\underbrace{R_{i,j}}_{\text{one cell}}= \overbrace{q_i}^{\text{query row}}\cdot \underbrace{k_j}_{\text{key row}}
\end{gathered}
$$

**We say** “R equals Q times K transpose. Entry i comma j equals the dot product of query i and key j.”

**This example**

$$
\underbrace{R_{2,3}}_{\text{row two, column three}}= \overbrace{[1,-1]}^{\text{second query}}\cdot \underbrace{[2,3]}_{\text{third key}} =2-3=-1
$$

**We say** “R sub two comma three is the pair one and negative one dotted with two and three. Two minus three equals negative one.”

**Trace the calculation**

1. The two-by-two query table meets a two-by-three transposed key table. The shared width disappears because the dot product sums over it.
2. Read the second query and the third key. Multiply 1 by 2, then negative 1 by 3. Their sum goes into one cell.
3. The outside loop visits queries. The inside loop selects whole key rows, which is why the code needs no explicit transpose.

**Read the graph**

![Two queries compare with three sources. Locate the bottom right cell.](figures/02-d.svg)

Locate the bottom right cell. It can be negative because this table contains scores before softmax.

**Python implementation**

```python
def score_grid():
    queries = [[2, 0], [1, -1]]
    keys = [[1, 1], [0, 2], [2, 3]]
    table = []
    for q in queries:
        row = []
        for k in keys:
            row.append(sum(a * b for a, b in zip(q, k, strict=True)))
        table.append(row)
    return table


print(score_grid())
```

From the repository root, `python lessons/examples/compare.py D` prints the result. Add `--plot` to draw the graph. [Example source](examples/compare.py) · [Plotting guide](examples/README.md)

**Predict one change.** The lower right cell is `table[1][2]`. If you change only `keys[2]`, which column could move?

</details>

**Sources for the worked examples**

[Vaswani et al., *Attention Is All You Need*, §3.2.1, Eq. (1)](https://arxiv.org/pdf/1706.03762#page=4) · [Python angles in radians](https://docs.python.org/3/library/math.html#math.radians)

[Next · Turn scores into fractions](03-weights.md) · [Source · Mathematics for Machine Learning, chapter 3](https://mml-book.github.io/)
