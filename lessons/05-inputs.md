# 5 · Make the input rows

[Previous](04-head.md) · [Notation](../NOTATION.md)

**One stop at a time.** Predict the result and try the task first. Then open the worked example for that stop. Trace a labeled term to the graph and the Python code. [How to run one example](examples/README.md)

## Stop A · Which number is an address?

Use a vocabulary of exactly three tokens. Split on spaces. Reject unknown words while learning.

| Token | ID | Example embedding |
| --- | ---: | --- |
| red | 0 | [1, 0] |
| blue | 1 | [0, 1] |
| green | 2 | [1, 1] |

An ID selects a row in a table called $E$. The vector in that row is an embedding. The ID tells you where to look. Only the vector enters the arithmetic.

Encode **red blue red**. Look up the three rows. Compare them with $X$ in Lesson 4. If you swap two IDs and swap their embedding rows to match, what changes in $X$?

<details>
<summary>After your attempt · Worked example · Distinguish an ID from a position</summary>

In a separate vocabulary, oak has ID 0 and ash has ID 1. The table stores $[1,3]$ for oak and $[4,-2]$ for ash. The sequence is ash, oak, ash. Which table row does the first token select?

**General notation**

$$
\underbrace{e_i}_{\text{embedding}}= \overbrace{E}^{\text{token table}}[\underbrace{t_i}_{\text{token ID}}]
$$

**We say** “Lowercase e sub i equals the row of table E addressed by token ID t sub i.”

**This example**

$$
\underbrace{e_1}_{\text{first position}}= \overbrace{E[1]}^{\text{ID one}}=\underbrace{[4,-2]}_{\text{two features}}
$$

**We say** “The embedding at position one comes from table entry with ID one. Its two coordinates are four and negative two.”

**Trace the calculation**

1. Assign $E[0]=[1,3]$ and $E[1]=[4,-2]$. The brackets on $E$ take zero-based IDs in this lesson.
2. The first word is ash. Its ID is 1, so select the second stored row. At math position 1, Python reads `ids[0]` and then `table[1]`.
3. Repeat at the next two positions. Integer IDs have no magnitude in the calculation. They select vectors whose entries can have any sign.

**Read the graph**

![Repeated IDs retrieve identical features. The first and third rows match because both lookups use ID 1.](figures/05-a.svg)

The first and third rows match because both lookups use ID 1. No information about position has been added.

**Python implementation**

```python
def lookup_rows():
    table = [[1, 3], [4, -2]]
    ids = [1, 0, 1]
    return [table[token_id].copy() for token_id in ids]


print(lookup_rows())
```

From the repository root, `python lessons/examples/inputs.py A` prints the result. Add `--plot` to draw the graph. [Example source](examples/inputs.py) · [Plotting guide](examples/README.md)

**Predict one change.** The first and third rows both read `table[1]`. Which cells change if you edit only the second feature of ash?

</details>

## Stop B · Give a position its own vector

The input row is $x_i=E[t_i]+P[i]$.

At position $i$, fetch the embedding for token ID $t_i$. Add the vector for that position coordinate by coordinate. Use position rows $[0,0]$, $[0,0.1]$ and $[0.2,0]$ for this experiment. How do $x_1$ and $x_3$ differ now?

Compare two reasons the outputs for red can differ. The causal mask controls which sources are visible. A position vector changes the input itself. In Lesson 4 only the first effect was present.

<details>
<summary>After your attempt · Worked example · Add a positional offset</summary>

Use the ash embedding $[4,-2]$ at positions 1 and 3. Add zero at position 1 and $[-1,2]$ at position 3. Which coordinates differ?

**General notation**

$$
\underbrace{x_i}_{\text{input row}}= \overbrace{E[t_i]}^{\text{token lookup}} + \underbrace{P[i]}_{\text{position lookup}}
$$

**We say** “X sub i equals E at token ID t sub i plus P at position i.”

**This example**

$$
\underbrace{x_3}_{\text{third input}}= \overbrace{[4,-2]}^{\text{ash}} + \underbrace{[-1,2]}_{\text{third offset}}= \overbrace{[3,0]}^{\text{new row}}
$$

**We say** “X sub three equals the pair four and negative two plus the pair negative one and two. That gives three and zero.”

**Trace the calculation**

1. The ID stays 1 at both positions. The row number for $P$ changes. This course uses one-based positions in the formula.
2. Add 4 and negative 1 to get 3. Add negative 2 and 2 to get zero. The row keeps its original width.
3. Subtract one from the position when indexing `offsets`. The paper also studies sinusoidal position signals. These small offsets illustrate the addition only.

**Read the graph**

![One token can enter the model in two different rows. Compare the two bars for each feature.](figures/05-b.svg)

Compare the two bars for each feature. Their differences reproduce the chosen offset before any attention occurs.

**Python implementation**

```python
def add_position():
    ash = [4, -2]
    offsets = [[0, 0], [0, 1], [-1, 2]]
    return [[v + p for v, p in zip(ash, offsets[i - 1], strict=True)]
            for i in (1, 3)]


print(add_position())
```

From the repository root, `python lessons/examples/inputs.py B` prints the result. Add `--plot` to draw the graph. [Example source](examples/inputs.py) · [Plotting guide](examples/README.md)

**Predict one change.** The last teal bar uses `offsets[2][1]`. If you replace this offset by zero, where does that bar end?

</details>

## Stop C · Test order

Use **red blue green** and **blue red green**. Set all position vectors to zero. In one head, the final query sees the same key and value pairs in a different order. Predict whether the last mixture changes. Then turn the position vectors back on and test. Explain why multiple causal blocks need a separate argument.

<details>
<summary>After your attempt · Worked example · Swap content while the last query stays fixed</summary>

Use values $[2,6,4]$ and swap the first two. A toy head reads content as its value and uses only position for its score. Try equal masses and then give position two three times the mass. Which choice makes the swap visible?

**General notation**

$$
\underbrace{y}_{\text{final mixture}}= \frac{\overbrace{\sum_{j=1}^3 m_j v_j}^{\text{weighted content}}}{\underbrace{\sum_{j=1}^3 m_j}_{\text{total mass}}}
$$

**We say** “Y equals the sum from j equals one to three of m sub j times v sub j, divided by the sum of the three masses.”

**This example**

$$
\underbrace{y}_{\text{original order}}= \frac{\overbrace{1(2)+3(6)+1(4)}^{\text{three terms}}}{\underbrace{1+3+1}_{\text{total mass}}}=\frac{24}{5}=4.8
$$

**We say** “Y equals one times two plus three times six plus one times four, all divided by one plus three plus one. Twenty-four fifths is four point eight.”

**Trace the calculation**

1. The masses $m_j$ are exponentials of scores. Equal scores give equal masses. Both orders then sum to 12 before division by 3.
2. Scores $[0,\ln3,0]$ give masses $[1,3,1]$. After the swap, the numerator is 6 plus 6 plus 4, so the result is 16 divided by 5, or 3.2.
3. Here the values move while position scores stay put. Reordering complete key and value pairs together would preserve the sum for a fixed query and unchanged visible set. Earlier causal blocks can already encode order.

**Read the graph**

![A position preference makes the swap visible. The two bars coincide in height for equal masses.](figures/05-c.svg)

The two bars coincide in height for equal masses. The gap in the other pair isolates the effect of assigning extra mass to position two.

**Python implementation**

```python
def order_test():
    outputs = []
    for values in ([2, 6, 4], [6, 2, 4]):
        row = []
        for masses in ([1, 1, 1], [1, 3, 1]):
            terms = [m * v for m, v in zip(masses, values, strict=True)]
            row.append(sum(terms) / sum(masses))
        outputs.append(row)
    return outputs


print(order_test())
```

From the repository root, `python lessons/examples/inputs.py C` prints the result. Add `--plot` to draw the graph. [Example source](examples/inputs.py) · [Plotting guide](examples/README.md)

**Predict one change.** The right-hand pair compares `outputs[0][1]` with `outputs[1][1]`. What if the extra mass goes to position one instead?

</details>

## Stop D · Prepare the trainable model

Write `encode`, `decode` and `input_rows`. Test a repeated token, a bad ID and a round trip. Check that negative IDs cannot silently select a row from the end of a Python list.

Keep the two-coordinate example as a fixed test. For the next build use four features per token and a maximum context of eight. Learn a 3 × 4 token table and an 8 × 4 position table. Begin with short sequences. Python position zero corresponds to math position one.

<details>
<summary>After your attempt · Worked example · Guard both ends of a lookup</summary>

Use a table with four entries. Test addresses from negative one through four. Why can a list lookup succeed for an invalid ID?

**General notation**

$$
\underbrace{b(t)}_{\text{valid flag}}= \overbrace{\mathbf1}^{\text{indicator}}[\underbrace{0\le t<C}_{\text{legal IDs}}]
$$

**We say** “B of t is one if t is at least zero and less than the vocabulary size C. Otherwise it is zero.”

**This example**

$$
\underbrace{b(-1)}_{\text{test ID}}= \overbrace{\mathbf1[0\le -1<4]}^{\text{lower bound fails}}=0
$$

**We say** “B of negative one is the indicator of zero less than or equal to negative one and negative one less than four. The first comparison fails, so the flag is zero.”

**Trace the calculation**

1. Assume $t$ is an integer. With four tokens the last legal address is 3. Four equals the size, so it fails the strict upper bound.
2. Python accepts negative list indices. In particular, negative one selects the last item. Reject it before reading a token table.
3. The code returns flags for inspection. A decoder should raise a clear error for any invalid ID. Check the position table's capacity separately.

**Read the graph**

![Four entries admit exactly four integer IDs. Only the four middle bars reach one.](figures/05-d.svg)

Only the four middle bars reach one. This tests the address range. A valid address can still map to the wrong word.

**Python implementation**

```python
def valid_ids():
    size = 4
    return [int(0 <= token_id < size) for token_id in range(-1, 5)]


print(valid_ids())
```

From the repository root, `python lessons/examples/inputs.py D` prints the result. Add `--plot` to draw the graph. [Example source](examples/inputs.py) · [Plotting guide](examples/README.md)

**Predict one change.** The leftmost flag tests `token_id = -1`. Which flag would become valid if `size` rose to 5?

</details>

**Sources for the worked examples**

[Vaswani et al., *Attention Is All You Need*, §3.2.1, Eq. (1)](https://arxiv.org/pdf/1706.03762#page=4) · [Python sequence indexing](https://docs.python.org/3/library/stdtypes.html#common-sequence-operations)

[Next · Build the block](06-block.md) · [Paper, sections 3.4–3.5](https://arxiv.org/pdf/1706.03762#page=5)
