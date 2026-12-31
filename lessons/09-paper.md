# 9 · Read the original architecture

[Previous](08-learn.md) · [Course home](../README.md)

**One stop at a time.** Predict the result and try the task first. Then open the worked example for that stop. Trace a labeled term to the graph and the Python code. [How to run one example](examples/README.md)

Open [Attention Is All You Need](https://arxiv.org/pdf/1706.03762#page=3) to Figure 1. Trace the decoder upward from its shifted inputs. Cover the labels and name the parts you built. Uncover the labels and mark three differences.

| Question | Our decoder | Original 2017 model |
| --- | --- | --- |
| Where does context come from? | The visible prefix | An encoder reads a source sequence. A decoder reads a target prefix and the encoder output. |
| Which attention operations appear? | Causal self-attention | Encoder self-attention, masked decoder self-attention and encoder–decoder attention |
| Where does normalization occur? | Before each branch, plus a final normalization | After each residual addition |
| How do positions enter? | A learned table | The paper describes sinusoidal positions and compares learned ones. |
| What did we simplify? | One block, two heads and no dropout | The base model uses six layers on each side, eight heads and dropout. |

## Stop A · Read one equation

Find equation 1. Explain why the transpose is on the keys. Point to where the mask would enter. Explain why $V$ appears outside the softmax. Reconstruct the formula on a blank sheet before checking the [notation guide](../NOTATION.md).

<details>
<summary>After your attempt · Worked example · Read a single score in equation (1)</summary>

Take one query $[2,1,-1,0]$ and keys $[1,0,0,0]$ and $[1,0,4,2]$. Each key has width four. Why can a key share some coordinates with a query and still have a small score?

**General notation**

$$
\begin{gathered}
\underbrace{S}_{\text{score table}}= \frac{\overbrace{QK^\top}^{\text{pair rows}}}{\underbrace{\sqrt{d_k}}_{\text{scale}}}\\[8pt]
\overbrace{S_{i,j}}^{\text{one cell}}=\frac{q_i\cdot k_j}{\sqrt{d_k}}
\end{gathered}
$$

**We say** “S equals Q times K transpose divided by the square root of d sub k. Its entry i comma j is query i dotted with key j divided by that same scale.”

**This example**

$$
\underbrace{S_{1,2}}_{\text{second key}}= \frac{\overbrace{2(1)+1(0)+(-1)(4)+0(2)}^{\text{four products}}}{\underbrace{\sqrt4}_{\text{two}}}=\frac{-2}{2}=-1
$$

**We say** “Row one, column two equals two times one plus one times zero plus negative one times four plus zero times two, all over the square root of four. The score is negative one.”

**Trace the calculation**

1. Transpose turns each key row into a column. The inner feature dimensions then meet. One query row times two key columns gives a one-by-two score table.
2. The third product subtracts four. This outweighs the positive first product of two. Divide the raw sum by two to get negative one.
3. This is the inner score calculation in equation (1). For a causal head add the mask before normalizing each row. Values enter after normalization.

**Read the graph**

![Read the numerator before applying the scale. Scaling halves both signed scores.](figures/09-a.svg)

Scaling halves both signed scores. The chart stops before softmax so you can still see the negative score.

**Python implementation**

```python
def inside_score():
    from math import sqrt
    q = [2, 1, -1, 0]
    keys = [[1, 0, 0, 0], [1, 0, 4, 2]]
    raw = [sum(x * y for x, y in zip(q, k, strict=True)) for k in keys]
    return raw, [r / sqrt(len(q)) for r in raw]


print(inside_score())
```

From the repository root, `python lessons/examples/paper.py A` prints the result. Add `--plot` to draw the graph. [Example source](examples/paper.py) · [Plotting guide](examples/README.md)

**Predict one change.** The second raw score is `raw[1]`. Why would changing the fourth coordinate of the second key leave this score fixed?

</details>

## Stop B · Change the source of information

Cross-attention gets queries from the decoder. Keys and values come from encoder states. Suppose you have two target positions and three source positions. Each query and key has width two. Values have width four.

Draw the rectangular score table. Label the source and target axes. Predict the output shape. Modify your head to accept separate query and source inputs. Change one source value while leaving keys fixed. Which output rows can change? In ordinary translation the entire source is available. The target's causal mask belongs in its self-attention.

<details>
<summary>After your attempt · Worked example · Move one encoder value</summary>

Use three decoder queries and two encoder sources, all with width one. Leave keys and queries fixed. Increase only the second scalar value from 2 to 6. Can a row with a zero query still change?

**General notation**

$$
\underbrace{\Delta y_i}_{\text{change in output}}= \overbrace{A_{i,j}}^{\text{source share}}\,\underbrace{\Delta v_j}_{\text{change in value}}
$$

**We say** “The change in output i equals the attention weight at row i and column j times the change in source value j, with all weights fixed.”

**This example**

$$
\underbrace{\Delta y_3}_{\text{third query}}= \overbrace{\tfrac34}^{\text{share for source two}}\,\underbrace{(6-2)}_{\text{value increase}}=3
$$

**We say** “The third output changes by three quarters times six minus two in parentheses. Three quarters of four equals three.”

**Trace the calculation**

1. Set the keys to zero and $\ln3$. Use queries negative one, zero and one. The last query produces masses 1 and 3, so source two gets three quarters.
2. Subtract the old weighted sum from the new one. The term for source one cancels. The second value increases by 4, so the change is 4 times its weight in each row.
3. The code uses unit key width, so the divisor is one. Both encoder sources are available. Recomputing a key as well as its value could change the weights and invalidate this calculation.

**Read the graph**

![One encoder value influences three decoder rows. Read changes of 1, 2 and 3 across the three decoder queries.](figures/09-b.svg)

Read changes of 1, 2 and 3 across the three decoder queries. A fixed change to one source affects all three rows by different amounts.

**Python implementation**

```python
def cross_change():
    from math import exp, log
    keys = [0, log(3)]
    changes = []
    for query in [-1, 0, 1]:
        mass = [exp(query * k) for k in keys]
        weight = mass[1] / sum(mass)
        changes.append(weight * (6 - 2))
    return changes


print(cross_change())
```

From the repository root, `python lessons/examples/paper.py B` prints the result. Add `--plot` to draw the graph. [Example source](examples/paper.py) · [Plotting guide](examples/README.md)

**Predict one change.** The last bar is `changes[2]`. If the value fell from 6 to 2 instead, how would all three bars change?

</details>

## Stop C · Rebuild from memory

Start with a blank page. Trace one ID to an embedding, one query, one score, one weight, one mixed coordinate, a residual, a logit and a loss. Explain how a gradient flows back. Write your own single head in a fresh file without opening your earlier attempt.

Check it with a new input length. Demonstrate that a future token cannot change earlier outputs. Explain one counterexample to the claim that the largest attention weight must select the next word.

For a second build, implement an encoder block with unrestricted self-attention. Add a cross-attention branch to a decoder block. Match the paper's normalization order if you want a direct comparison. Test source padding and target causality independently.

<details>
<summary>After your attempt · Worked example · Audit one edge of the causal graph</summary>

Use a toy attention head with zero scores for all visible sources. Supply scalar values $[3,7,2,4]$. Replace only the last value by 12. Which outputs can detect the change?

**General notation**

$$
\underbrace{y_i}_{\text{prefix mean}}= \overbrace{\frac1i}^{\text{equal share}} \underbrace{\sum_{j=1}^{i}v_j}_{\text{visible values}}
$$

**We say** “Y sub i equals one over i times the sum of values v sub j from j equals one through i.”

**This example**

$$
\begin{gathered}
\underbrace{y_4}_{\text{before}}= \overbrace{\frac{3+7+2+4}{4}}^{\text{original prefix}}=4\\[8pt]
\underbrace{y'_4}_{\text{after}}= \overbrace{\frac{3+7+2+12}{4}}^{\text{changed prefix}}=6
\end{gathered}
$$

**We say** “The fourth output is three plus seven plus two plus four, all divided by four, or four. Replacing the last four by twelve gives twenty-four divided by four, or six.”

**Trace the calculation**

1. Equal scores give equal visible weights. Query $i$ sees exactly $i$ keys, so each weight is $1/i$. The largest permitted source index is the query position.
2. At position three both prefixes contain the same three entries. Their sum is 12. At position four the change of 8 gets weight one quarter, so the output rises by 2.
3. Python's slice ends before the stop index. A prefix of length four uses `values[:4]`. This test isolates visibility. It says nothing about projections, prediction quality or arbitrary inputs.

**Read the graph**

![A later value cannot change these earlier means. The first three pairs match.](figures/09-c.svg)

The first three pairs match. Only the fourth separates. Compare an earlier pair first when looking for a leak in your own code.

**Python implementation**

```python
def prefix_audit():
    outputs = []
    for values in ([3, 7, 2, 4], [3, 7, 2, 12]):
        row = []
        for length in range(1, len(values) + 1):
            row.append(sum(values[:length]) / length)
        outputs.append(row)
    return outputs


print(prefix_audit())
```

From the repository root, `python lessons/examples/paper.py C` prints the result. Add `--plot` to draw the graph. [Example source](examples/paper.py) · [Plotting guide](examples/README.md)

**Predict one change.** The third pair uses `values[:3]`. If you change source 3 instead of source 4, where can the first difference appear?

</details>

**Sources for the worked examples**

[Vaswani et al., *Attention Is All You Need*, §3.2.1, Eq. (1)](https://arxiv.org/pdf/1706.03762#page=4) · [Encoder and decoder attention, §3.2.3](https://arxiv.org/pdf/1706.03762#page=5)

[Sources and optional deeper exercises](../SOURCES.md) · [Record your own next question](../LEARNING.md#record-your-next-step)
