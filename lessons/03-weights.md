# 3 · Turn scores into fractions

[Previous](02-compare.md) · [Notation](../NOTATION.md)

**One stop at a time.** Predict the result and try the task first. Then open the worked example for that stop. Trace a labeled term to the graph and the Python code. [How to run one example](examples/README.md)

## Stop A · Who can see whom?

A decoder predicts the next token from the prefix it has already seen. During training we may give it a whole sequence at once. We must hide future positions from each query.

| Query | Key 1 | Key 2 | Key 3 |
| --- | --- | --- | --- |
| 1 | Allow | Hide | Hide |
| 2 | Allow | Allow | Hide |
| 3 | Allow | Allow | Allow |

Read across row two. Which key would leak a future token? Draw the corresponding grid for four positions.

<details>
<summary>After your attempt · Worked example · Make the visibility test explicit</summary>

Use a five-token prefix. A query can read itself and earlier tokens. Predict where the visible region ends in row three.

**General notation**

$$
\underbrace{B_{i,j}}_{\text{permission}}= \overbrace{\mathbf{1}}^{\text{indicator}} [\underbrace{j\le i}_{\text{source at or before query}}]
$$

**We say** “B sub i comma j is the indicator that j is less than or equal to i.”

**This example**

$$
\underbrace{B_{3,4}}_{\text{query three, key four}}= \overbrace{\mathbf{1}[4\le3]}^{\text{false comparison}} = \underbrace{0}_{\text{hidden}}
$$

**We say** “B sub three comma four equals the indicator of four less than or equal to three. The comparison is false, so the result is zero.”

**Trace the calculation**

1. Here $B$ is a table of permissions. One means allowed and zero means hidden. These are flags, separate from the scores.
2. Compare key 4 with query 3. At query 3, key 4 is in the future, so the test returns false. The diagonal passes because equality is allowed.
3. Both loop indices start at zero. Subtracting one on both sides preserves their order. The displayed axes start at one.

**Read the graph**

![The visible prefix grows by one key per row. The last visible cell in each row sits on the diagonal.](figures/03-a.svg)

The last visible cell in each row sits on the diagonal. For an additive mask, replace an allowed flag by zero and a blocked flag by negative infinity.

**Python implementation**

```python
def visibility():
    return [[int(j <= i) for j in range(5)] for i in range(5)]


print(visibility())
```

From the repository root, `python lessons/examples/weights.py A` prints the result. Add `--plot` to draw the graph. [Example source](examples/weights.py) · [Plotting guide](examples/README.md)

**Predict one change.** The hidden cell in row 3, column 4 uses `i = 2` and `j = 3`. Which cells change if the comparison becomes strictly less than?

</details>

## Stop B · Scale the visible scores

For each allowed pair, divide the raw score by $\sqrt{d_k}$. Here $d_k=2$, the number of coordinates per key. For independent, zero-mean query and key entries with unit variance, adding more products increases score variance. Scaling helps control the spread that reaches softmax.

The last raw row was $[1,0,1]$. Write the scaled row. Use the table to decide which, if any, of those three scores to hide.

<details>
<summary>After your attempt · Worked example · Divide by the width scale</summary>

Suppose three visible raw scores are $[6,-2,4]$. The query and each key have four coordinates. Which count determines the divisor?

**General notation**

$$
\underbrace{s_{i,j}}_{\text{scaled score}}= \frac{\overbrace{r_{i,j}}^{\text{raw dot product}}}{\underbrace{\sqrt{d_k}}_{\text{root of key width}}}
$$

**We say** “S sub i comma j equals r sub i comma j divided by the square root of d sub k.”

**This example**

$$
\underbrace{s_{3,1}}_{\text{first score}}= \frac{\overbrace{6}^{\text{raw score}}}{\underbrace{\sqrt{4}}_{\text{two}}}=3
$$

**We say** “S sub three comma one equals six divided by the square root of four. Six divided by two equals three.”

**Trace the calculation**

1. There are three comparisons but four products inside each comparison. Use 4 for $d_k$. Its square root is 2.
2. Divide each score by 2. The signs and ranking stay fixed. The gaps shrink, which changes the softmax weights.
3. If coordinate products are independent with mean zero and variance one, their sum has variance $d_k$. Dividing the sum by the square root of the width makes that variance one. Learned features need not satisfy those assumptions.

**Read the graph**

![Scaling changes score gaps before softmax. Compare the bars at source two.](figures/03-b.svg)

Compare the bars at source two. The scaled score is closer to zero even though the key stays visible.

**Python implementation**

```python
def scale_row():
    from math import sqrt
    raw = [6, -2, 4]
    width = 4
    return raw, [score / sqrt(width) for score in raw]


print(scale_row())
```

From the repository root, `python lessons/examples/weights.py B` prints the result. Add `--plot` to draw the graph. [Example source](examples/weights.py) · [Plotting guide](examples/README.md)

**Predict one change.** The first scaled bar uses `raw[0] / sqrt(width)`. Holding the raw scores fixed, how would width 16 affect the heights?

</details>

## Stop C · Make the fractions

In exact arithmetic, softmax gives positive mass to each finite visible score and makes the row sum to one. For visible indices $j$ in a row $s$, take $m$ as the largest visible score.

For each visible source, compute $a_j=\frac{\exp(s_j-m)}{\sum_{\ell\ \mathrm{visible}}\exp(s_\ell-m)}$.

Here $\exp(x)=e^x$. Subtracting the same largest value from every score keeps the ratios and avoids very large exponentials. A hidden position gets zero weight. Skip it in both numerator and denominator. Reject a row with no visible keys in this exercise.

Try visible scores $[0,0]$ first. What is each exponential? How much of the total does each get? Now compute the final query's three fractions with a calculator. Use the original values from Lesson 1 to find the mixture.

<details>
<summary>After your attempt · Compare with the hand-picked weights</summary>

The model gives about $[0.4011,0.1978,0.4011]$, producing $[1.6044,0.7911]$ to four decimal places. The middle score was zero. Its exponential before shifting was one. The middle value therefore still contributed. Lesson 1 used a different set of fractions on purpose.

</details>

<details>
<summary>After your attempt · Worked example · Normalize only the visible sources</summary>

At query two, use scores $[\ln 2,0,8]$. Only the first two positions are visible. Which score sets the shift?

**General notation**

$$
\underbrace{a_j}_{\text{visible weight}}= \frac{\overbrace{e^{s_j-m}}^{\text{one shifted mass}}}{\underbrace{\sum_{\ell\in S} e^{s_\ell-m}}_{\text{sum of visible masses}}}
$$

**We say** “A sub j equals e raised to s sub j minus m, divided by the sum over ell in S of e raised to s sub ell minus m.”

**This example**

$$
\underbrace{a_2}_{\text{source two}}= \frac{\overbrace{e^{0-\ln 2}}^{\text{one half}}}{\underbrace{e^0+e^{-\ln 2}}_{\text{one plus one half}}}= \frac{1/2}{3/2}=\frac13
$$

**We say** “A sub two equals e to the power zero minus log two, divided by the sum of e to zero and e to negative log two. One half divided by three halves equals one third.”

**Trace the calculation**

1. Take $S=\{1,2\}$ and $m=\ln 2$, the largest score in that set. Subtraction gives 0 and negative log two. Multiplying every original mass by $e^{-m}$ leaves their ratios unchanged.
2. Exponentiate to get 1 and one half. The denominator is three halves. Divide each mass by it, then assign zero to the hidden key.
3. This version requires a nonempty set of finite visible scores. A zero score still gives a positive mass in exact arithmetic.

**Read the graph**

![A hidden key receives no share. The third key has the largest score but receives no weight.](figures/03-c.svg)

The third key has the largest score but receives no weight. The other two bars sum to one.

**Python implementation**

```python
def visible_shares():
    from math import exp, log
    scores = [log(2), 0, 8]
    visible = scores[:2]
    shift = max(visible)
    mass = [exp(s - shift) for s in visible]
    return [x / sum(mass) for x in mass] + [0.0]


print(visible_shares())
```

From the repository root, `python lessons/examples/weights.py C` prints the result. Add `--plot` to draw the graph. [Example source](examples/weights.py) · [Plotting guide](examples/README.md)

**Predict one change.** The last bar is the zero appended after normalization. If the hidden score rose from 8 to 80, which bar would move?

</details>

## Stop D · Implement the rule

Write `masked_softmax(scores, allowed)` for one already scaled row. Use the standard library's `math.exp`. Check equal scores, a single visible key, and inputs $[1000,1001]$ versus $[0,1]$. Hide a very large positive score and make sure it gets zero.

**Common mistake.** Replacing a hidden score with zero before exponentiation gives it mass. Explain why dropping positions after softmax also fails unless you normalize again.

<details>
<summary>After your attempt · Worked example · Test a large common offset</summary>

Start with scores $[5,3]$. Add 900 to both visible scores. Will the first share change? Work first with the score gap.

**General notation**

$$
\underbrace{a_1}_{\text{first share}}= \frac{1}{1+\overbrace{e^{s_2-s_1}}^{\text{relative mass}}}
$$

**We say** “For two visible scores, a sub one equals one divided by the quantity one plus e raised to s sub two minus s sub one.”

**This example**

$$
\underbrace{a_1}_{\text{first share}}= \frac{1}{1+\overbrace{e^{903-905}}^{\text{same gap as 3 minus 5}}} = \frac{1}{1+e^{-2}}\approx0.8808
$$

**We say** “A sub one equals one over the quantity one plus e raised to nine hundred three minus nine hundred five. This is approximately zero point eight eight zero eight.”

**Trace the calculation**

1. Divide both terms of the two-score softmax denominator and its numerator by $e^{s_1}$. The first mass becomes 1. The second becomes the exponential of the gap.
2. Both pairs give the same gap of negative 2. In code, subtract the larger score so neither exponent is positive, even if the second score wins.
3. The graph compares two calculations, with both keys visible. A common shift preserves the distribution in exact arithmetic. Rounding can erase a very small gap.

**Read the graph**

![Adding 900 leaves these weights unchanged. The paired bars match at both keys.](figures/03-d.svg)

The paired bars match at both keys. A shift test cannot reveal a faulty visibility mask, so keep the mask test separate.

**Python implementation**

```python
def shift_test():
    from math import exp
    rows = []
    for scores in ([5, 3], [905, 903]):
        m = max(scores)
        mass = [exp(s - m) for s in scores]
        rows.append([v / sum(mass) for v in mass])
    return rows


print(shift_test())
```

From the repository root, `python lessons/examples/weights.py D` prints the result. Add `--plot` to draw the graph. [Example source](examples/weights.py) · [Plotting guide](examples/README.md)

**Predict one change.** The first shifted bar is `rows[1][0]`. What if you add 900 only to the second score?

</details>

**Sources for the worked examples**

[Vaswani et al., *Attention Is All You Need*, §3.2.1, Eq. (1)](https://arxiv.org/pdf/1706.03762#page=4) · [Masking in the decoder, §3.2.3](https://arxiv.org/pdf/1706.03762#page=5)

[Next · Build one head](04-head.md) · [Python math](https://docs.python.org/3/library/math.html#math.exp)
