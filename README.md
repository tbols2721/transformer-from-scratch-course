# Build a Transformer from scratch

**[Start with one number](lessons/01-mix.md)** · [See the model diagram](MAP.md) · [Learning method](LEARNING.md) · [Read a symbol](NOTATION.md) · [Open the blank workbook](workbook.ipynb) · [Math and graphing](#math-and-graphing)

You see three tokens, **red blue red**. The first and last words are identical. Can a Transformer produce a different result for each one?

You will answer that question with three rows of numbers. First, calculate one number. Then write the loop that calculates it. Keep the same example until you can explain what every number does. No installation, GPU or previous calculus is needed to begin.

## What you will build

A small decoder that predicts the next color in a sequence. You will build the operations from arithmetic, then combine them into a trainable model. Use a pencil and plain Python first. Use NumPy to check the loops. Use PyTorch for gradients and training after the forward pass makes sense.

| Stop | Question | Your own code | [Math cards](#math-and-graphing) |
| --- | --- | --- | --- |
| [1 · Mix](lessons/01-mix.md) | If I tell you how much to take from each row, what comes out? | Weighted sum | 11–12 scalars and vectors, 14 scaling, 7 and 15 sums |
| [2 · Compare](lessons/02-compare.md) | How does the model score a pair? | Dot product and score table | 16 dot product, 18 matrix, 26 scaling |
| [3 · Weigh](lessons/03-weights.md) | How do scores become fractions? | Mask and stable softmax | 25 masking, 6 exponentials, 24 softmax |
| [4 · Connect](lessons/04-head.md) | Where do queries, keys and values come from? | Matrix product and one attention head | 19–20 matrix operations, 27 attention |
| [5 · Locate](lessons/05-inputs.md) | How can the model distinguish two occurrences of red? | Token IDs, embeddings and positions | 2 functions, 12–13 vectors and axes |
| [6 · Combine](lessons/06-block.md) | What does a block do beyond attention? | Multiple heads, residuals, normalization and feed-forward layers | 13 axes, 22–23 mean and variance, 51 piecewise functions |
| [7 · Predict](lessons/07-predict.md) | What makes a next-token guess good? | Vocabulary scores, loss and generation | 21 and 24 probabilities, 28 cross-entropy |
| [8 · Learn](lessons/08-learn.md) | Which numbers change during training? | Gradient check, training loop and tests | 29–33 derivatives, 34 gradient descent, 52 residuals |
| [9 · Read the paper](lessons/09-paper.md) | How does this decoder differ from the original Transformer? | A cross-attention experiment and a reconstruction from memory | 26–27 attention alongside [§3.2.1, Eq. (1)](https://arxiv.org/pdf/1706.03762#page=4) |

Each of the 35 stops has a separate **After your attempt** example. Predict first. Use the assigned inputs and write your own code. Then open the example to compare the labeled **General notation** with **This example**. Each has its own **We say** reading. Follow one calculation into the graph and the plain Python implementation. [Run a single stop or redraw its graph](lessons/examples/README.md).

Each page has several stopping points. One question can take a whole session. If a symbol stops making sense, put a number in its place. If a loop is confusing, trace a single iteration. If the numbers work but the meaning is unclear, change one input and predict the effect.

## Math and graphing

Follow the lessons in order. Use the card numbers above when you need a specific operation. For example, in **Mix**, start with one scalar times one vector in chapter 14. Move to chapter 15 when you are ready to add contributions across sources.

| Resource | How to use it |
| --- | --- |
| [Mathematics for Transformers](reference/python/README.md) | 55 chapters of executable material: 825 worked examples and 50 concept lessons. Each numbered chapter includes ten mathematical examples and five applications with invented data. This edition includes the browsable and runnable source, not the separate PDF. |
| [Python companion](reference/python/README.md) · [Python ZIP](reference/Transformer_Math_Python.zip) | Use the scripts in the repository or extract the ZIP. Both contain the [example selector](reference/python/study.py), [worked implementations](reference/python/worked/) and [plotting code](reference/python/plotbook.py). The ZIP also includes the notebook. |
| [Graphing workshop](reference/Graphing_Workshop.ipynb) | The notebook contains ten worked drawings that you can generate yourself. Keep your attempts in the [blank workbook](workbook.ipynb) or your own script. |

### Find a prerequisite

Choose a chapter by the question you need to answer. Use the Python index to browse each numbered chapter and the concept lessons. The 54 original card numbers stay the same. Chapter **F** introduces fractions.

| Question | Chapter |
| --- | --- |
| How do I combine shares measured in different units? | F · Fractions and equal parts |
| Can one input have two outputs? | 02 · Functions and their notation |
| How do I measure a change per unit? | 03 · Slope and intercept |
| What do zero and negative exponents mean? | 04 · Powers and exponents |
| When does a root recover the original input? | 05 · Roots and fractional powers |
| Which exponent gives a particular value? | 06 · Exponentials and logarithms |
| How do I choose a graph and check what it shows? | Workshop and chapters 43–54 |

A letter after the dot identifies a concept lesson. A number identifies a worked example. For all 50 concept lessons and all 15 fraction examples, use [foundations.py](reference/python/foundations.py) from `reference/python`. For example, `python foundations.py 06.B --predict` shows the introduction to sketching a logarithm. After your attempt, `python foundations.py 06.B --annotate` draws both equations and `python foundations.py 06.B --plot` shows the curve. For numbered examples in chapters 01–54, keep using `study.py`.

### Match a symbol to a value

Each card, worked example and workshop drawing has two annotated equations. Read **General notation** first. Follow its labels and read the first **We say** line aloud. In **This example**, match each number to its symbol. Read the second **We say** line with the numbers in place. Then connect one term to a Python operation and a mark on the graph. The sign ≈ marks an approximation.

[Example 15.02](reference/python/worked/topic_15.py) holds the output coordinate $c=2$ fixed. Track the source index $j$ as it moves from 1 to 2. The two bars show the two contributions before the loop adds them. Python reads each row at index $c-1$.

<details>
<summary>Show the annotated weighted sum from example 15.02</summary>

![Annotated weighted sum example 15.02](reference/Weighted_Sum_15_02.png)

Draw the annotated figure after your attempt: from the repository root run `python3 reference/python/study.py 15 2 --annotate --save weighted-sum.png`. The second coordinate uses 0.25 times 4 and 0.75 times 8. The contributions 1 and 6 sum to 7.

[Read the two equations as text](reference/python/README.md#read-the-two-equations)

</details>

### Try one example without revealing the answer

Use Python 3.10 or later for the companion. The arithmetic uses the standard library. Graphs and annotated figures need Matplotlib in the same Python environment. In a VS Code terminal at the repository root, open the companion folder and request just the question and spoken reading for example 44.02. If you extracted the ZIP, start in the folder containing `study.py` and skip the first command.

```bash
cd reference/python
python study.py 44 2 --predict
```

Predict the shape. Compute one point by hand, label the axes and write your own Python function. **After your attempt**, compare your point with the worked steps and plot. The following command prints both equations in LaTeX, shows the calculation and opens the plot.

```bash
python study.py 44 2 --steps --plot
```

To see just the two labeled equations and their readings in a figure, use `python study.py 44 2 --annotate`. Add `--save equations.png` to save the figure.

For a remote terminal without a display, use `python study.py 44 2 --steps --save table.png` instead. Open the new image in VS Code. Choose a fresh filename for each run.

### Connect the drawings to the decoder

- **To learn graphing**, start in the graphing workshop. Pair notebook drawings 1–4 with cards 43–45. Move from a point to a function table, then use two points to find a rate of change.
- **During Weigh and Connect**, use drawing 10 with cards 25 and 27. Trace one cell in the “red blue red” attention map. Which position supplies the value, and which position receives it?
- **During Learn**, use drawing 9 with cards 32 and 34. Predict how a small change in one input moves you across the contour lines. Hold the other input fixed.

## Working with a tutor

Use [the learning method](LEARNING.md) for hints and independent practice. The exercises are blank and do not record anyone's personal progress.

[Learning method](LEARNING.md) · [Practice and checks](PRACTICE.md) · [Public sources and optional readings](SOURCES.md)

The main build is a causal, decoder-only teaching model. The [original paper](https://arxiv.org/abs/1706.03762) uses an encoder and a decoder. The last lesson connects the two designs. This course stands on its own.
