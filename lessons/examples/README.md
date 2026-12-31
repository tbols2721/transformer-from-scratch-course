# Worked examples by stop

Try the lesson first. Open **After your attempt · Worked example** at the stop you just tried. Each example uses a separate calculation. Keep your own code in your workbook or implementation files.

## Follow one term

1. Read the labels above and below the general rule. Say the first **We say** line aloud. Choose one index to change and hold the others fixed.
2. Cover the result in **This example**. Substitute the displayed values yourself. Read the second **We say** line and check each step of the trace.
3. Predict one bar, point or cell. Locate the same quantity in the graph and in the return value. A slot in a mathematical row starts at 1. A Python list starts at 0. A token ID already starts at 0.
4. Change one input in a scratch copy. Predict which plotted values can move. A match checks that case only.

## Run one example

Use Python 3.10 or later from the repository root. The first command prints the values for Lesson 1, Stop A. The calculation uses only the standard library. The other commands use Matplotlib. One opens a window. The other creates a new SVG file without a display and refuses to overwrite an existing file.

```bash
python lessons/examples/mix.py A
python lessons/examples/mix.py A --plot
python lessons/examples/mix.py A --save cup.svg
```

Replace `mix.py` with a filename below and `A` with a stop letter. In each file, `CASES` connects a letter to a function and the chart labels. Every function in a lesson also runs on its own with the imports shown there.

| Lesson | Python file | Stops |
| --- | --- | --- |
| [1 · Build one output from three rows](../01-mix.md) | [`mix.py`](mix.py) | A–D |
| [2 · Give each pair a score](../02-compare.md) | [`compare.py`](compare.py) | A–D |
| [3 · Turn scores into fractions](../03-weights.md) | [`weights.py`](weights.py) | A–D |
| [4 · Put one attention head together](../04-head.md) | [`head.py`](head.py) | A–D |
| [5 · Make the input rows](../05-inputs.md) | [`inputs.py`](inputs.py) | A–D |
| [6 · Build one decoder block](../06-block.md) | [`block.py`](block.py) | A–D |
| [7 · Predict a color](../07-predict.md) | [`predict.py`](predict.py) | A–D |
| [8 · Change one weight, then train the model](../08-learn.md) | [`learn.py`](learn.py) | A–D |
| [9 · Read the original architecture](../09-paper.md) | [`paper.py`](paper.py) | A–C |

## Read and reproduce a graph

The [plotting code](figures.py) uses the values returned by the example. The values printed at the terminal keep Python’s precision. The graph rounds labels to four significant digits where needed. The axes use linear scales.

- **Bars** compare discrete slots or steps. Read the height from zero. Negative values extend downward. For paired bars the first group is on the left and the second on the right. Read the legend before comparing heights.
- **Grids** show the first row at the top. Follow the row label, then the column label. The number inside a cell gives its value. Each grid sets its own color scale. Token IDs identify categories.
- **Lines** connect samples in order. For a training run, only the integer update counts are observations. In the slope example, the smooth loss is sampled at intervals of 0.1. The two marked points show the weight before and after the update.
- **Additional results** appear after the plotted data in Block D (projected output), Predict D (chosen ID and window) and Learn A (start, end and slope). All examples use small, specified inputs. The learning examples illustrate arithmetic and do not report a trained model’s performance.

## Check the reference files

From the repository root, `python lessons/examples/check_examples.py` compares the results with expected values and checks the equation pairs, readings, embedded Python and graph titles. It reads only the lesson references. It does not run your workbook or assess your work.

## Sources

See the method links in each lesson. For attention, use [Vaswani et al., *Attention Is All You Need*, §3.2.1, Eq. (1)](https://arxiv.org/pdf/1706.03762#page=4). For plotting, see Matplotlib’s [bar plots](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.bar.html), [colored grids](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.pcolormesh.html) and [line plots](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.plot.html). Python documents [strict pairing with zip](https://docs.python.org/3/library/functions.html#zip).

[Back to the course](../../README.md)
