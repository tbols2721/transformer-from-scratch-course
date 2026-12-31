# 7 · Predict a color

[Previous](06-block.md) · [Notation](../NOTATION.md)

**One stop at a time.** Predict the result and try the task first. Then open the worked example for that stop. Trace a labeled term to the graph and the Python code. [How to run one example](examples/README.md)

## Stop A · Shift the targets

Use the repeating cycle **red blue red green**. Take four successive tokens from the stream. The first three are inputs. The last three are training targets.

| Position | Visible prefix | Target |
| --- | --- | --- |
| 1 | red | blue |
| 2 | red blue | red |
| 3 | red blue red | green |

Why is the final target green even though the first red was followed by blue? What information was missing at the first position? Repeat with a window starting at the second red in the cycle.

<details>
<summary>After your attempt · Worked example · Shift by one place</summary>

For this example only, read the four IDs $[2,0,1,1]$. Keep three input positions. How far ahead does each target lie?

**General notation**

$$
\begin{gathered}
\underbrace{t_i}_{\text{input}}= \overbrace{s_i}^{\text{current ID}}\\[8pt]
\underbrace{u_i}_{\text{target}}= \overbrace{s_{i+1}}^{\text{next ID}}
\end{gathered}
$$

**We say** “Input t sub i equals s sub i. Target u sub i equals s sub i plus one, where the addition is in the index.”

**This example**

$$
\underbrace{(t_2,u_2)}_{\text{training pair}}= \overbrace{(s_2,s_3)}^{\text{neighboring positions}}=\underbrace{(0,1)}_{\text{two IDs}}
$$

**We say** “At position two, the input and target are sequence entries two and three. Their IDs are zero and one.”

**Trace the calculation**

1. Use the first three IDs for input. For the target, start one place later and keep the same length. Four observed tokens give three next-token pairs.
2. The second input is 0. The next observed ID is 1. The final input and target both happen to be 1. Shifting changes an address, never the ID itself.
3. The two Python slices omit opposite ends. The training loss compares the prediction at each column with the target directly below.

**Read the graph**

![Each target is one observed token ahead. Follow the first two target cells diagonally to the next input column.](figures/07-a.svg)

Follow the first two target cells diagonally to the next input column. The last target comes from the extra observed ID. Shading identifies IDs and conveys no distance between words.

**Python implementation**

```python
def target_shift():
    stream = [2, 0, 1, 1]
    return [stream[:-1], stream[1:]]


print(target_shift())
```

From the repository root, `python lessons/examples/predict.py A` prints the result. Add `--plot` to draw the graph. [Example source](examples/predict.py) · [Plotting guide](examples/README.md)

**Predict one change.** The target below position 2 comes from `stream[2]`. If only the fourth ID changes, which cell moves?

</details>

## Stop B · Turn four features into three scores

Normalize the block output once more. Give each vocabulary item a column in a learned 4 × 3 matrix $W_U$.

First compute the logits and then the probabilities. Use $Z=\operatorname{LN}_f(B)W_U,\qquad p_i=\operatorname{softmax}(Z_{i,:})$.

$Z$ holds raw vocabulary scores called logits. $Z_{i,:}$ selects every column in row $i$. A softmax here distributes mass over **tokens in the vocabulary**. In attention it distributed mass over **visible positions**. The two counts can both be three by accident. Try five positions and say how the shapes differ.

<details>
<summary>After your attempt · Worked example · Score a vocabulary</summary>

Start after final normalization with feature row $[1,-1]$. Use columns $[2,1]$, $[1,1]$ and $[0,1]$, one per token. Which entries will compete?

**General notation**

$$
\begin{gathered}
\underbrace{z_{i,j}}_{\text{token score}}= \overbrace{\sum_{c=1}^{D} r_{i,c} W_{U,cj}}^{\text{project one row}}\\[8pt]
\underbrace{p_i}_{\text{probabilities}}= \overbrace{\operatorname{softmax}(z_{i,:})}^{\text{over vocabulary}}
\end{gathered}
$$

**We say** “Z sub i comma j sums r sub i comma c times entry c comma j of W sub U from c equals one through D. P sub i is softmax over that entire logit row.”

**This example**

$$
\begin{gathered}
\underbrace{z_{1,0}}_{\text{red logit}}= \overbrace{[1,-1]}^{\text{features}}\cdot\underbrace{[2,1]}_{\text{red column}}=1\\[8pt]
\underbrace{p_1[0]}_{\text{red chance}}= \frac{\overbrace{e^1}^{\text{red mass}}}{e^1+e^0+e^{-1}}\approx0.6652
\end{gathered}
$$

**We say** “The first red logit is one times two plus negative one times one, or one. Red gets e to the first power divided by e to the first plus one plus e to the negative first, about zero point six six five two.”

**Trace the calculation**

1. Let $r$ denote the final normalized row. Here $j$ is a zero-based token ID. In $W_{U,cj}$, U names the output matrix. Its column at ID zero is the first column.
2. Blue uses column $[1,1]$ and green uses $[0,1]$. Their dot products give 0 and negative 1. The three logits are dimensionless scores.
3. Subtract the largest logit before exponentiating. The common scale cancels. Divide each mass by their sum to get the three probabilities.

**Read the graph**

![The model assigns mass to vocabulary items. Red has the highest bar.](figures/07-b.svg)

Red has the highest bar. This plot has one bar per vocabulary ID even when the input sequence has a different length.

**Python implementation**

```python
def token_scores():
    from math import exp
    row = [1, -1]
    columns = [[2, 1], [1, 1], [0, 1]]
    logits = [sum(x * w for x, w in zip(row, col, strict=True))
              for col in columns]
    masses = [exp(z - max(logits)) for z in logits]
    return [m / sum(masses) for m in masses]


print(token_scores())
```

From the repository root, `python lessons/examples/predict.py B` prints the result. Add `--plot` to draw the graph. [Example source](examples/predict.py) · [Plotting guide](examples/README.md)

**Predict one change.** Red gets `masses[0] / sum(masses)`. If only the green logit increases, which probabilities change?

</details>

## Stop C · Measure a mistake

Let $u_i$ be the correct next token ID. Use the natural logarithm. Each position costs $-\ln p_i[u_i]$. Average those costs.

The mean loss is $L=-\frac{1}{T}\sum_{i=1}^T\ln p_i[u_i]$.

Compute the cost for a correct-token probability of one half. Predict whether a probability of one quarter costs more or less. Test equal logits, then add the same number to every logit. The probabilities must stay fixed.

Write a stable loss from logits. Use the largest logit $m$ in that row to evaluate $\ln\sum_j e^{z_j}=m+\ln\sum_j e^{z_j-m}$. Subtract the target logit. Compare your value with PyTorch cross-entropy using raw logits and integer target IDs.

<details>
<summary>After your attempt · Worked example · Compute a stable mean loss</summary>

Use two positions and two vocabulary items. Both targets have ID 0. The logit rows are $[2,1]$ and $[1,2]$. Which position costs more?

**General notation**

$$
\begin{gathered}
\underbrace{L}_{\text{mean loss}}= -\frac1T \overbrace{\sum_{i=1}^{T}\ln p_i[u_i]}^{\text{target log probabilities}}\\[8pt]
\underbrace{-\ln p_i[u_i]}_{\text{one cost}}= \overbrace{m_i+\ln\sum_j e^{z_{i,j}-m_i}}^{\text{log normalizer}} - z_{i,u_i}
\end{gathered}
$$

**We say** “L equals negative one over T times the sum from i equals one through T of log p sub i at target u sub i. Each cost is the row maximum plus the log of the sum of shifted exponentials, minus the target logit.”

**This example**

$$
\underbrace{L}_{\text{nats per token}}= \frac{\overbrace{\ln(1+e^{-1})}^{\text{first cost}}+\underbrace{(1+\ln(1+e^{-1}))}_{\text{second cost}}}{2}\approx 0.8133
$$

**We say** “The mean loss equals log of one plus e to negative one, plus the quantity one plus that same log, all divided by two. This is about zero point eight one three three nats per token.”

**Trace the calculation**

1. Each maximum $m_i$ is 2. Factor $e^{m_i}$ out of the exponential sum. Taking its natural log adds $m_i$ back. Both shifted rows have mass sum $1+e^{-1}$.
2. Subtract the target logit. At position one the maximum and the target cancel. At position two their difference is 1. The costs are about 0.3133 and 1.3133 nats.
3. Add both costs and divide by two. A nat is a unit of information based on natural logarithms. The code subtracts the target logit from the maximum first. This helps retain the small log term when both logits are large.

**Read the graph**

![The target logit changes the cost. The higher cost exceeds the lower by one nat.](figures/07-c.svg)

The higher cost exceeds the lower by one nat. The mean lies halfway between them.

**Python implementation**

```python
def loss_trace():
    from math import exp, log
    costs = []
    for row in ([2, 1], [1, 2]):
        m = max(row)
        log_mass = log(sum(exp(z - m) for z in row))
        costs.append((m - row[0]) + log_mass)
    return costs + [sum(costs) / len(costs)]


print(loss_trace())
```

From the repository root, `python lessons/examples/predict.py C` prints the result. Add `--plot` to draw the graph. [Example source](examples/predict.py) · [Plotting guide](examples/README.md)

**Predict one change.** The middle bar is `costs[1]`. If the second target were ID 1, where would the mean lie?

</details>

## Stop D · Generate one token

Run your own decoder on a prefix. Choose the largest logit in the final row. Append that ID, keep at most the last eight IDs and compute again. Restart position indices at zero for each cropped window in this exercise. Define how you break ties. A randomly initialized model has no reason to know the cycle yet.

<details>
<summary>After your attempt · Worked example · Choose one ID and crop the prefix</summary>

Start with prefix $[2,0,2]$. Use the last logit row $[1,4,4]$ and a three-token window. Break a tie by choosing the lowest ID. How many tokens will fit after appending?

**General notation**

$$
\underbrace{t_{\mathrm{next}}}_{\text{chosen ID}}= \overbrace{\min}^{\text{first ID}}\,\underbrace{\operatorname*{arg\,max}_{0\le j<C} z_{T,j}}_{\text{IDs with the largest score}}
$$

**We say** “The next token is the smallest ID among the IDs j from zero through C minus one with the largest final-row score.”

**This example**

$$
\begin{gathered}
\underbrace{t_{\mathrm{next}}}_{\text{prediction}}= \overbrace{\min\left(\operatorname*{arg\,max}_{0\le j<3}[1,4,4]_j\right)}^{\text{final logits by ID}}=\min\{1,2\}=1\\[8pt]
\underbrace{[2,0,2,1]}_{\text{after append}}\longrightarrow \overbrace{[0,2,1]}^{\text{last three}}
\end{gathered}
$$

**We say** “The largest score in one, four, four occurs at IDs one and two. The next ID is the smaller of one and two, so choose one. Append it to two, zero, two. Keep the last three IDs, zero, two, one.”

**Trace the calculation**

1. Logits are scores. Greedy generation needs only their ranking. Exponentiation is increasing, and division by a shared positive sum preserves ties.
2. The two scores of 4 tie. Python's `index` finds the first occurrence. The winning ID is already zero-based.
3. The example demonstrates one update with supplied logits. For the next prediction, run the decoder again on the retained prefix, restarting position indices as specified in this course.

**Read the graph**

![A tie needs a deterministic rule. The two tallest bars have equal height.](figures/07-d.svg)

The two tallest bars have equal height. The tie rule selects blue, although both IDs have the same model score.

**Python implementation**

```python
def greedy_step():
    prefix = [2, 0, 2]
    logits = [1, 4, 4]
    token_id = logits.index(max(logits))
    window = (prefix + [token_id])[-3:]
    return logits, token_id, window


print(greedy_step())
```

From the repository root, `python lessons/examples/predict.py D` prints the result. Add `--plot` to draw the graph. [Example source](examples/predict.py) · [Plotting guide](examples/README.md)

**Predict one change.** The two tallest bars match `max(logits)`. How would a last-ID tie rule change `window` without moving either bar?

</details>

**Sources for the worked examples**

[Vocabulary projection, §3.4](https://arxiv.org/pdf/1706.03762#page=5) · [Python sequence.index](https://docs.python.org/3/library/stdtypes.html#common-sequence-operations)

[Next · Learn from error](08-learn.md) · [Cross-entropy reference](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html)
