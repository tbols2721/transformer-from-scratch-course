# Mathematics for Transformers

This folder provides the mathematics reference as runnable Python. It has 55 chapters, 825 numbered examples and 50 additional concept lessons. Example codes match the chapter and example. The separate PDF is not part of this edition. Cases 1–10 are mathematical. Cases 11–15 use invented data to illustrate practical situations.

## Start here

Use Python 3.10 or later. Run the commands in the folder that contains study.py. Arithmetic uses the standard library. Graphs, annotated equations and lessons 43.D and 44.D use Matplotlib. To work without a display, use the save option.

| Goal | Command |
| --- | --- |
| List all lettered lessons and fraction examples | `python foundations.py` |
| Read only the introduction to sketching a logarithm | `python foundations.py 06.B --predict` |
| Display both equations for adding quarters and sixths | `python foundations.py F.07 --annotate` |
| Save those labeled equations | `python foundations.py F.07 --annotate --save fractions.png` |
| Show the calculation and the graph of a logarithm | `python foundations.py 06.B --plot` |
| Save the graph of a logarithm | `python foundations.py 06.B --save log.png` |
| List the 54 numbered chapters | `python study.py` |
| Find the 15 examples for function tables | `python study.py 44` |
| Read one question before seeing the solution | `python study.py 44 2 --predict` |
| Show the rule, substitution, hand calculation, Python and graph | `python study.py 44 2 --steps --plot` |
| Draw both annotated equations and readings | `python study.py 15 2 --annotate` |
| Save the two equations in one image | `python study.py 15 2 --annotate --save equations.png` |
| Save the graph with a new filename | `python study.py 44 2 --save line.png` |
| Draw the original card inputs | `python plot_card.py 15` |
| Save the original card graph | `python plot_card.py 15 --save original.png` |
| Run the original weighted sum card | `python transformer_math.py 15` |
| Try the graphing recipe for absolute value | `python recipes/card_46.py` |
| Run the attention heat map | `python workshop/drawing_10.py` |

The original card 15 mixes 8 and 4 to get 5. Its graph shows terms 2 and 3. Example 15.02 uses different data. The plot_card.py file covers all 42 original calculations. Each graphing card from 43 to 54 has its own script under recipes.

For numbered examples in chapters 01–54, a worked function returns the numerical result. Use `study.py` with `--steps` to see the longer calculation. A result can include tiny floating-point errors. Displayed examples round some values. The link in each module identifies the reference for the method. The scenarios and numbers are original teaching examples.

## Fractions and concept lessons

Run `foundations.py` for the fraction chapter and concept lessons. These include F.A–F.E, F.01–F.15 and the concept lessons in chapters 02–06 and 43–45. For example, F.07 studies fraction addition and 06.B introduces logarithm sketching. Use `--predict` to read the introduction before calculating. With no flag, the program prints both readings and the Python example, then runs it. The two plotting lessons also open their own drawing.

In Python, the `LESSONS` dictionary stores the text, code reference, source and plotting data for each page. The functions in `worked/textbook.py` print their results. To inspect the data for a page without running its calculation, use the following commands.

```python
from foundations import LESSONS, annotated_pair

lesson = LESSONS["F.07"]
print(lesson["intro"])
```

After your attempt, `lesson["function"]()` runs the calculation. The call `annotated_pair("F.07")` returns both equations, their readings and the callout positions. The `PINS` dictionary stores these positions as fractions of the equation width. A changed formula may require new positions. To redraw a graph after changing the values, update the corresponding `plot` entry as well.

## Read the two equations

For the numbered examples in chapters 01–54, run `study.py` with the chapter number followed by the example number.

Use `--predict` for the question and a prompt before you calculate. **After your attempt**, use `--steps` for the two equations, their separate readings and the calculation. Use `--annotate` for a labeled figure. Each **We say** line goes with the equation directly above it. The symbol $\approx$ marks an approximation.

For example 15.02, track one output coordinate. The source row $j$ changes. The coordinate $c$ stays fixed.

**General notation**

$$
\underbrace{y_c}_{\text{output coordinate}}=\overbrace{\sum_{j=1}^{T}}^{\text{all sources}}\underbrace{a_j}_{\text{weight}}\overbrace{v_{j,c}}^{\text{value at coordinate }c}
$$

**We say** “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma c.”

**This example**

$$
\underbrace{y_2}_{\text{coordinate 2}}=\overbrace{0.25}^{\text{first weight}}\cdot\underbrace{4}_{\text{first value}}+\overbrace{0.75\cdot 8}^{\text{second product}}=\underbrace{1+6}_{\text{contributions}}=\overbrace{7}^{\text{output}}
$$

**We say** “Y sub 2 equals 0.25 times 4 plus 0.75 times 8. 1 plus 6 equals 7.”

The position $c=2$ corresponds to Python index $1$. Read the second entry in each row with `row[c - 1]`.

To display the pair in a separate notebook in this folder, import `annotated_pair`. Omit the second argument for the card itself. Use `study.notation(15, 2)` for the two LaTeX strings alone.

```python
from annotate import notation_figure
from study import annotated_pair
import matplotlib.pyplot as plt

fig = notation_figure(annotated_pair(15, 2))
plt.show()
```

## Use one example in IPython or a script

```python
from study import example
from plotbook import make_plot
import matplotlib.pyplot as plt

calculate = example(15, 2)
print(calculate())
fig = make_plot(15, 2)
plt.show()
```

In this example the first bar is 0.25 × 4 = 1. The second is 0.75 × 8 = 6. Adding the contributions gives 7. The graph shows the two terms separately.

## Change a graph

Start with the ten scripts in workshop. Each uses one set of data for its drawing. Change one value, predict the new point, and run the script. The separate Graphing_Workshop.ipynb has the same ten drawings with instructions.

The modules under worked contain one function per case followed by its teaching text. The gallery uses stored inputs, so editing a calculation alone does not change its published illustration. Use the matching data file below if you change a gallery plot. The gallery uses one-based case numbers. Python lists start at zero.

| Topics | Numerical examples | Drawing code | Plot inputs |
| --- | --- | --- | --- |
| F and lettered lessons | worked/textbook.py | foundations.py | LESSONS in worked/textbook.py |
| 1–20 | worked/topic_01.py through topic_20.py | graph_first.py | early_data.py |
| 21–28 | worked/topic_21.py through topic_28.py | graph_prob.py | graph_prob.py |
| 29–42 | worked/topic_29.py through topic_42.py | graph_calc.py | calc_inputs.py |
| 43–54 | worked/topic_43.py through topic_54.py | graph_new.py | graph_inputs.py |

Plotbook sets up the figure and the axes. The diagrams use colors, fonts and spacing intended for the screen. For a trace of one operation, open the matching function. For example, see example_02 in worked/topic_15.py. In each topic, CASES holds the question, notation, substitution, prediction prompt, steps and check. The file `worked/annotations.json` stores both readings and the callout positions used by `annotate.py`. Key `15.0` selects the card and `15.2` selects example 15.02. Each pair of formulas uses the published inputs. If you change the inputs, update the pair and graph to match.

## Sources

The source for each topic also appears on the card and in its module. See [Matplotlib quick start](https://matplotlib.org/stable/users/explain/quick_start.html), [Python sequences](https://docs.python.org/3/library/stdtypes.html#common-sequence-operations), and [Vaswani et al., §3.2.1, Equation (1)](https://arxiv.org/pdf/1706.03762#page=4). The workshop uses a deliberately simplified single-coordinate attention example.
