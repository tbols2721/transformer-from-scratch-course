# 6 · Build one decoder block

[Previous](05-inputs.md) · [Notation](../NOTATION.md)

**One stop at a time.** Predict the result and try the task first. Then open the worked example for that stop. Trace a labeled term to the graph and the Python code. [How to run one example](examples/README.md)

## Stop A · Two views of each row

Use $T$ rows of width 4. Give each of two heads its own three projection matrices of shape 4 × 2. Each head reads **all four** input coordinates. Each returns two coordinates per row.

Write the shapes before multiplying. Join the two outputs side by side, then apply a 4 × 4 output projection $W_O$.

Call the input table $Z$ and the two head outputs $H_1$ and $H_2$. For two heads, the result is $\operatorname{MHA}(Z)=\operatorname{Concat}(H_1,H_2)W_O$.

If a row from head one is $[1,3]$ and head two gives $[2,4]$, what does concatenation produce? How would addition differ? Implement two calls to your previous head and test with an identity output projection.

<details>
<summary>After your attempt · Worked example · Join first, project second</summary>

Use two head outputs $[2,-1]$ and $[3,1]$ at one position. Let the output projection add the first feature of each head into slot one and copy the other slots. Which head supplies the third slot?

**General notation**

$$
\underbrace{\operatorname{MHA}(Z)}_{\text{multi-head output}}= \overbrace{\operatorname{Concat}(H_1,H_2)}^{\text{join columns}}\,\underbrace{W_O}_{\text{project}}
$$

**We say** “Multi-head attention of Z equals the concatenation of heads one and two multiplied by W sub O.”

**This example**

$$
\underbrace{y_1}_{\text{output slot one}}= \overbrace{[2,-1,3,1]}^{\text{joined row}}\cdot \underbrace{[1,0,1,0]}_{\text{first column}}=2+3=5
$$

**We say** “Output slot one is the dot product of two, negative one, three, one with one, zero, one, zero. Two plus three equals five.”

**Trace the calculation**

1. Join rows for the same token. The first head supplies slots 1 and 2. The second supplies slots 3 and 4. No addition occurs during the join.
2. The first column of $W_O$ keeps slots 1 and 3 and adds them. The other columns are columns 2 through 4 of the identity matrix.
3. Here `+` joins two Python lists. Elementwise array addition would give a different shape. The loop then projects the four-entry list.

**Read the graph**

![The output projection can mix both heads. Only slot one changes after projection.](figures/06-a.svg)

Only slot one changes after projection. The other pairs match because the remaining projection columns copy their slots.

**Python implementation**

```python
def head_join():
    joined = [2, -1] + [3, 1]
    columns = [[1, 0, 1, 0], [0, 1, 0, 0],
               [0, 0, 1, 0], [0, 0, 0, 1]]
    projected = [sum(a * b for a, b in zip(joined, col, strict=True))
                 for col in columns]
    return joined, projected


print(head_join())
```

From the repository root, `python lessons/examples/block.py A` prints the result. Add `--plot` to draw the graph. [Example source](examples/block.py) · [Plotting guide](examples/README.md)

**Predict one change.** The first projected bar uses `columns[0]`. What would `[1, 0, -1, 0]` do to that bar?

</details>

## Stop B · Normalize one row

For a single row $x$ of width $D$, compute its mean $\mu$ and its population variance $\sigma^2$. Divide the sum of squared deviations by $D$.

For coordinate $c$, use $\operatorname{LN}(x)_c=\gamma_c\frac{x_c-\mu}{\sqrt{\sigma^2+\epsilon}}+\beta_c$.

Subtracting the mean centers the row. Dividing rescales it. A small positive $\epsilon$ prevents division by zero. Start with $\epsilon=10^{-5}$, scale $\gamma$ all ones and offset $\beta$ all zeros. Learn the last two vectors during training.

Trace $[1,1,3,3]$. Which coordinates become negative? Then try a constant row. Change only the next token's row. The first normalized row must stay fixed.

<details>
<summary>After your attempt · Worked example · Normalize across features</summary>

Take the row $[1,3,3,5]$. Use scale 1, offset 0 and $\epsilon=10^{-5}$. Where does the center land?

**General notation**

$$
\underbrace{\operatorname{LN}(x)_c}_{\text{normalized slot}}= \overbrace{\gamma_c}^{\text{scale}} \frac{\underbrace{x_c-\mu}_{\text{center}}}{\overbrace{\sqrt{\sigma^2+\epsilon}}^{\text{stabilized spread}}}+\underbrace{\beta_c}_{\text{offset}}
$$

**We say** “Layer normalization of x at c equals gamma sub c times x sub c minus mu in parentheses, divided by the square root of variance plus epsilon, then plus beta sub c.”

**This example**

$$
\underbrace{\operatorname{LN}(x)_1}_{\text{first slot}}= \overbrace{1}^{\text{scale}}\frac{\underbrace{1-3}_{\text{deviation}}}{\overbrace{\sqrt{2+10^{-5}}}^{\text{divisor}}}+0\approx-1.4142
$$

**We say** “The first slot equals one times the difference one minus three divided by the square root of two plus ten to the negative fifth, plus zero. This is about negative one point four one four two.”

**Trace the calculation**

1. Add the four entries to get 12. Divide by 4 for the mean 3. Subtract 3 from each entry to get deviations $[-2,0,0,2]$.
2. Square the deviations and add them to get 8. Divide by all four features for population variance 2. The small positive epsilon also keeps a constant row finite.
3. Each slot uses the same mean and variance from this row. The optional learned scale and offset act after division. A batch of other tokens plays no role here.

**Read the graph**

![Layer normalization uses one row at a time. The two entries equal to the mean land at zero.](figures/06-b.svg)

The two entries equal to the mean land at zero. The other entries lie on opposite sides of zero at equal distances.

**Python implementation**

```python
def normalize_row():
    from math import sqrt
    row = [1, 3, 3, 5]
    mean = sum(row) / len(row)
    variance = sum((x - mean)**2 for x in row) / len(row)
    normalized = [(x - mean) / sqrt(variance + 1e-5) for x in row]
    return row, normalized


print(normalize_row())
```

From the repository root, `python lessons/examples/block.py B` prints the result. Add `--plot` to draw the graph. [Example source](examples/block.py) · [Plotting guide](examples/README.md)

**Predict one change.** The first normalized bar is `normalized[0]`. If every input rises by 10, what happens to that height?

</details>

## Stop C · Keep the input and add an update

We use normalization **before** each sublayer. Each addition is a residual connection.

The first addition gives $U=X+\operatorname{MHA}(\operatorname{LN}_1(X))$.

The second gives $B=U+\operatorname{FFN}(\operatorname{LN}_2(U))$.

Draw a line carrying $X$ straight to the first plus sign. Draw another line through normalization and attention to that same sign. If the attention branch returns zeros, what reaches $U$?

<details>
<summary>After your attempt · Worked example · Trace two residual additions</summary>

Watch one feature in a pre-normalized block. Suppose the attention branch returns negative 1 in this slot, and the feed-forward branch then returns 0.5. Start at 3. Will the final result exceed the starting value?

**General notation**

$$
\begin{gathered}
\underbrace{U}_{\text{first result}}=X+\overbrace{\operatorname{MHA}(\operatorname{LN}_1(X))}^{\text{attention update}}\\[8pt]
\underbrace{B}_{\text{block result}}=U+\overbrace{\operatorname{FFN}(\operatorname{LN}_2(U))}^{\text{row update}}
\end{gathered}
$$

**We say** “U equals X plus multi-head attention of the first normalization of X. B equals U plus the feed-forward network of the second normalization of U.”

**This example**

$$
\begin{gathered}
\underbrace{U_{1,2}}_{\text{first sum}}= \overbrace{3+(-1)}^{\text{skip plus update}}=2\\[8pt]
\underbrace{B_{1,2}}_{\text{second sum}}= \overbrace{2+0.5}^{\text{new skip plus update}}=2.5
\end{gathered}
$$

**We say** “U sub one comma two equals three plus negative one, or two. B sub one comma two equals two plus one half, or two and a half.”

**Trace the calculation**

1. A residual connection carries the incoming row to an addition. Each update needs the same shape as its input to make the addition valid.
2. The first residual connection carries 3 around the attention branch. The next connection carries 2 around the feed-forward branch. Using the original 3 twice would give the wrong second result.
3. We supply both branch outputs to isolate addition. A full block computes the second update from the new row with its own normalization parameters.

**Read the graph**

![Two branch outputs update the same feature. The first change is down one unit.](figures/06-c.svg)

The first change is down one unit. The second is up half a unit. Read each height as a state and each difference as a branch output.

**Python implementation**

```python
def residual_trace():
    x = 3
    attention_update = -1
    u = x + attention_update
    feed_forward_update = 0.5
    b = u + feed_forward_update
    return [x, u, b]


print(residual_trace())
```

From the repository root, `python lessons/examples/block.py C` prints the result. Add `--plot` to draw the graph. [Example source](examples/block.py) · [Plotting guide](examples/README.md)

**Predict one change.** The last bar comes from `u + feed_forward_update`. What would a zero feed-forward update do to the gap between the last two bars?

</details>

## Stop D · Transform one position at a time

The feed-forward rule is $\operatorname{FFN}(z)=\operatorname{ReLU}(zW_1+b_1)W_2+b_2$.

For each row, expand 4 features to 8, replace each negative number by zero, then return to 4 features. Use the same weights at each position. The first bias has 8 entries and the second has 4. Which part of the block lets one token read another?

Write and test each piece separately. Use two independent normalization layers. Omit dropout and attention biases in this build. Set both sublayer outputs to zero and verify the whole block returns its input. Restore nonzero weights before training. Check the future-token test again.

<details>
<summary>After your attempt · Worked example · Open one feed-forward layer</summary>

Shrink the dimensions for hand calculation. One input feature expands to three hidden features, then returns to one. The rectified linear unit (ReLU) applies a floor of zero. With input 2, first weights $[1,-2,1]$ and biases $[0,1,1]$, which hidden slot will it change?

**General notation**

$$
\underbrace{\operatorname{FFN}(z)}_{\text{one row}}= \overbrace{\operatorname{ReLU}(zW_1+b_1)}^{\text{expand and clip}}\,\underbrace{W_2}_{\text{project back}}+\overbrace{b_2}^{\text{bias}}
$$

**We say** “The feed-forward network of z equals the rectified linear unit of z times W one plus b one, multiplied by W two, then plus b two.”

**This example**

$$
\underbrace{f(2)}_{\text{one output}}= \overbrace{\operatorname{ReLU}(2[1,-2,1]+[0,1,1])}^{\text{hidden layer}} \underbrace{\begin{bmatrix}1\\5\\-1\end{bmatrix}}_{\text{return weights}}+1=0
$$

**We say** “At two, double the row one, negative two, one and add zero, one, one. Apply ReLU, multiply by the column one, five, negative one, then add one. The result is zero.”

**Trace the calculation**

1. Multiply the input 2 by each first-layer weight. Add its bias to get $[2,-3,3]$. ReLU replaces negative three with zero.
2. Multiply the hidden outputs by 1, 5 and negative 1. The sum is 2 plus 0 minus 3, or negative 1. The last bias adds 1.
3. The function returns the hidden rows and the final scalar. A full block reuses the same parameters at every position. No source index enters this operation.

**Read the graph**

![ReLU changes the negative activation. Only hidden slot 2 changes when ReLU acts.](figures/06-d.svg)

Only hidden slot 2 changes when ReLU acts. Its return weight of 5 multiplies zero, so that path contributes nothing.

**Python implementation**

```python
def feed_forward():
    z = 2
    first = [z * w + b for w, b in zip([1, -2, 1], [0, 1, 1], strict=True)]
    hidden = [max(0, h) for h in first]
    output = sum(h * w for h, w in zip(hidden, [1, 5, -1], strict=True)) + 1
    return first, hidden, output


print(feed_forward())
```

From the repository root, `python lessons/examples/block.py D` prints the result. Add `--plot` to draw the graph. [Example source](examples/block.py) · [Plotting guide](examples/README.md)

**Predict one change.** Slot 2 compares `first[1]` and `hidden[1]`. What would changing its return weight from 5 to 50 do to the output?

</details>

**Sources for the worked examples**

[Vaswani et al., *Attention Is All You Need*, §3.2.1, Eq. (1)](https://arxiv.org/pdf/1706.03762#page=4) · [Multiple heads, §3.2.2](https://arxiv.org/pdf/1706.03762#page=4) · [Feed-forward layers, §3.3, Eq. (2)](https://arxiv.org/pdf/1706.03762#page=5)

[Next · Make a prediction](07-predict.md) · [Layer normalization](https://docs.pytorch.org/docs/stable/generated/torch.nn.LayerNorm.html) · [Pre-normalization study](https://arxiv.org/abs/2002.04745)
