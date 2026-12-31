# Follow the last red

[Start with a single number](lessons/01-mix.md) · [Symbol guide](NOTATION.md) · [Course home](README.md)

Read the diagram from top to bottom once. Then return to the line that puzzles you. This is the four-feature trainable model from the second half of the course. The first four lessons zoom in on **one head** using only two features.

```mermaid
flowchart TD
    words["red · blue · red"] --> ids["IDs 0, 1, 0"]
    ids --> lookup["Look up token vectors"]
    positions["Look up position vectors"] --> x["Add the vectors · 3 × 4"]
    lookup --> x
    x --> n1["Normalize each row"]
    n1 --> att["Two causal heads and output projection"]
    att --> u["Add · 3 × 4"]
    x --> u
    u --> n2["Normalize each row"]
    n2 --> ff["Feed-forward network per row"]
    ff --> b["Add · 3 × 4"]
    u --> b
    b --> endnorm["Final row normalization"]
    endnorm --> scores["Vocabulary scores · 3 × 3"]
    scores --> last["Select the last row to generate"]
    scores --> loss["Compare all rows with shifted targets to train"]
```

The two short routes around the branches carry the old representation forward. Each branch contributes an update of the same shape. Training uses the loss to adjust the model's weights. Generation uses the current weights to select a token, append it and repeat.

## Zoom in on one head

```mermaid
flowchart TD
    x["Same input rows"] --> q["Q · what each row looks for"]
    x --> k["K · what each row can match"]
    x --> v["V · what each row can contribute"]
    q --> s["Pair scores"]
    k --> s
    s --> mask["Scale scores and hide future positions"]
    mask --> a["Softmax across sources"]
    a --> y["Mix value rows"]
    v --> y
```

## Four ways to think about it

| View | Question about the last red | What to inspect |
| --- | --- | --- |
| Information flow | Which earlier positions can contribute? | The last row of the causal mask |
| Geometry | How does the query align with each key? | Three dot products, including the match with itself |
| Arithmetic | How much of each value reaches the output? | A row of fractions multiplied by a column of values |
| Programming | Which loop changes the source while keeping the destination fixed? | One accumulator for one output coordinate |

**A useful distinction.** Suppose blue receives the most attention. That says its value gets the largest mixing coefficient in this head. The next predicted color still depends on the values, other heads, residual connections, feed-forward network and final vocabulary scores.

Cover the diagram. Say which operation moves information between positions and which operates on one row at a time. Then open [Lesson 1](lessons/01-mix.md) and do only stop A.

[Architecture sources](SOURCES.md) · [Pre-normalization and residuals](lessons/06-block.md)
