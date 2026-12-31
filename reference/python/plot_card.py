"""Draw the exact numerical demonstrations on the 42 original cards.

Run python plot_card.py 15 or python plot_card.py 15 --save weights.png.
The source for each method is in transformer_math.py next to its definition.
"""
import argparse
from itertools import accumulate
from math import comb, exp, isfinite, log, pi, sqrt
from operator import mul
from pathlib import Path
import transformer_math as tm

BLUE = "#006e6b"
ORANGE = "#b84c1a"


def grid(low, high, intervals=200):
    return [low + (high-low)*i/intervals for i in range(intervals+1)]


def make_card(number):
    """Return a Matplotlib figure for one original demonstration."""
    import matplotlib.pyplot as plt
    if number not in range(1, 43):
        raise ValueError("Choose a number from 1 through 42.")
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.grid(alpha=.22)
    ax.set_axisbelow(True)

    def line(xs, ys):
        ax.plot(xs, ys, color=BLUE, linewidth=2)

    def dot(x, y):
        ax.scatter([x], [y], color=ORANGE, zorder=4)

    def labels(x, y):
        ax.set(xlabel=x, ylabel=y)

    def bars(xs, heights, x, y):
        ax.bar(xs, heights, color=BLUE, width=.65)
        ax.set_xticks(xs)
        labels(x, y)

    def table(matrix, row_labels, columns, selected=None):
        ax.set_axis_off()
        cells = ax.table(cellText=matrix, rowLabels=row_labels, colLabels=columns,
                         loc="center", cellLoc="center", bbox=[.2, .12, .75, .75])
        for key, cell in cells.get_celld().items():
            cell.set_edgecolor("white")
            cell.set_facecolor("#dceee9")
            if key == selected:
                cell.set_facecolor(BLUE)
                cell.get_text().set_color("white")

    if number == 1:
        sample = [1, 2, 2.5, 3, 3]
        passed = sorted(tm.above_two(sample))
        ax.scatter(sample, [0]*len(sample), facecolors="white", edgecolors=BLUE)
        ax.scatter(passed, [0]*len(passed), color=BLUE, zorder=3)
        ax.set(xticks=sorted(set(sample)), yticks=[], xlabel="Candidate x  (filled when x > 2)")
    elif number == 2:
        xs = grid(-3.5, 3.5)
        line(xs, [tm.square(x) for x in xs])
        for x in [-3, 3]:
            dot(x, tm.square(x))
        labels("Input x", "Square")
    elif number == 3:
        xs = list(range(3))
        ys = [tm.affine(x, 2, 1) for x in xs]
        line(xs, ys)
        ax.scatter(xs, ys, color=ORANGE, zorder=3)
        labels("Input x", "2x + 1")
    elif number == 4:
        bars(range(5), [tm.power(2, n) for n in range(5)], "Exponent n", "Power of two")
    elif number == 5:
        xs = grid(0, 4)
        line(xs, [x**3 for x in xs])
        dot(tm.root(27, 3), 27)
        labels("Candidate cube root", "Cube")
    elif number == 6:
        xs = grid(-3, 1)
        line(xs, [exp(x) for x in xs])
        value, recovered = tm.round_trip(-2.)
        dot(recovered, value)
        labels("Input x", "exp(x)")
    elif number in [7, 8]:
        if number == 7:
            values = list(accumulate([3, 1, 4], initial=0))
        else:
            values = list(accumulate([2, 3, 4], mul, initial=1))
        ax.plot(range(4), values, "o--", color=BLUE)
        ax.set_xticks(range(4))
        labels("Items processed", "Running sum" if number == 7 else "Running product")
    elif number == 9:
        terms = [comb(3, k)*2**(3-k)*1**k for k in range(4)]
        bars(range(4), terms, "Exponent k of the second term", "Contribution to (2 + 1)³")
    elif number == 10:
        xs = list(range(25))
        ax.scatter(xs, [x % 12 for x in xs], color=BLUE)
        for x in [5, 17]:
            dot(x, x % 12)
        labels("Integer", "Remainder modulo 12")
    elif number == 11:
        ax.bar(["Before", "After"], [6.5, 4.0], color=[BLUE, ORANGE])
        ax.set_ylabel("Reading")
    elif number in [12, 14, 17, 41]:
        if number == 12:
            a = [1, 1]
            b = [2, 1]
            vectors = [a, tm.add(a, b)]
            ax.plot([1, 3], [1, 2], "k--")
        elif number == 14:
            vectors = [tm.scale(2, [2, 1]), [2, 1]]
        else:
            vectors = [[3, 4]]
            ax.plot([0, 3, 3], [0, 0, 4], "k--")
        for (x, y), color in zip(vectors, [BLUE, ORANGE]):
            ax.annotate("", xy=(x, y), xytext=(0, 0),
                        arrowprops=dict(arrowstyle="->", color=color, lw=2))
            ax.scatter([0, x], [0, y], color=color)
        ax.margins(.18)
        ax.set_aspect("equal", adjustable="datalim")
        labels("Real part", "Imaginary part") if number == 41 else labels("First coordinate", "Second coordinate")
    elif number == 13:
        batch = [[[5, 7], [8, 9]], [[1, 2], [3, 4]]]
        table(batch[1], ["Position 1", "Position 2"], ["Feature 1", "Feature 2"], (1, 1))
        ax.set_title("Sequence 2")
    elif number in [15, 16]:
        if number == 15:
            weights, rows = [.25, .75], [[8, 2], [4, 6]]
            terms = [w*row[0] for w, row in zip(weights, rows)]
            bars([1, 2], terms, "Source position", "Contribution to coordinate 1")
        else:
            terms = [x*y for x, y in zip([2, 1], [1, 2])]
            bars([1, 2], terms, "Coordinate", "Product")
    elif number in [18, 19, 20]:
        matrix = [[2, 5, 8], [3, 6, 9]]
        if number == 19:
            matrix = tm.transpose(matrix)
        if number == 20:
            matrix = tm.matmul([[2, 1], [0, 3]], [[1, 4], [2, 5]])
        selected = {18: (2, 0), 19: (1, 1), 20: (1, 0)}
        table(matrix, [f"Row {j+1}" for j in range(len(matrix))],
              [f"Column {j+1}" for j in range(len(matrix[0]))], selected[number])
    elif number == 21:
        bars([1, 2, 3], [.2, .5, .3], "Class position", "Probability")
    elif number in [22, 23]:
        xs, p = [0, 8], [.75, .25]
        mu = tm.mean(xs, p)
        if number == 22:
            bars(xs, p, "Value  (dashed line = mean)", "Probability")
            ax.axvline(mu, ls="--", color=ORANGE)
            ax.set_xticks([0, 2, 8])
        else:
            terms = [w*(x-mu)**2 for w, x in zip(p, xs)]
            bars(xs, terms, "Value", "Weighted squared deviation")
    elif number == 24:
        z = [1000, 1001, 1000]
        bars([1, 2, 3], tm.softmax(z), "Class position", "Softmax probability")
    elif number in [25, 27]:
        if number == 25:
            data = tm.mask([[3, 1], [2, 4]])
            cells = [[str(x) if isfinite(x) else "hidden" for x in row] for row in data]
            columns = ["Source 1", "Source 2"]
        else:
            q = k = [[1, 0], [0, 1]]
            data = tm.attention(q, k, [[6, 1], [1, 6]])
            cells = [[f"{x:.4f}" for x in row] for row in data]
            columns = ["Feature 1", "Feature 2"]
        table(cells, ["Query 1", "Query 2"], columns)
    elif number == 26:
        q, k = [1, 2], [3, 1]
        terms = [x*y/sqrt(len(q)) for x, y in zip(q, k)]
        bars([1, 2], terms, "Key coordinate", "Contribution after scaling")
    elif number == 28:
        ps = grid(.01, 1)
        line(ps, [-log(p) for p in ps])
        dot(tm.softmax([2, 4, 1])[1], tm.token_loss([2, 4, 1], 1))
        labels("Probability of the target token", "Loss (nats)")
    elif number == 29:
        for lo, hi in [(0, .999), (1.001, 2)]:
            xs = grid(lo, hi)
            line(xs, [tm.ratio(x) for x in xs])
        ax.scatter([1], [2], facecolors="white", edgecolors=ORANGE, zorder=4)
        labels("Input x", "Ratio")
    elif number in [30, 31, 33]:
        xs = grid(1, 3)
        if number == 30:
            f = lambda x: x*x
            slope = tm.forward_difference(f, 2, .01)
        elif number == 31:
            g = lambda x, y: x*x + 3*y
            f = lambda x: g(x, 5)
            slope = tm.partial_x(g, 2, 5, .01)
        else:
            f = lambda x: (3*x)**2
            slope = tm.composed_slope(2)
        line(xs, [f(x) for x in xs])
        ax.plot(xs, [f(2) + slope*(x-2) for x in xs], "--", color=ORANGE)
        dot(2, f(2))
        labels("Input x", "Height  (dashed slope = " + f"{slope:.3f})")
    elif number in [32, 34]:
        xs = grid(-3.5, 3.5, 80)
        ax.contour(xs, xs, [[x*x+y*y for x in xs] for y in xs], levels=[1, 2, 5, 9])
        if number == 32:
            gx, gy = tm.bowl_gradient(2, 1)
            end = (2+.25*gx, 1+.25*gy)
            ax.set_title("Gradient scaled to one quarter of its length")
        else:
            end = tm.descent(2, 1, .25)
            ax.set_title("One gradient descent step")
        dot(2, 1)
        ax.annotate("", xy=end, xytext=(2, 1), arrowprops=dict(arrowstyle="->", color=ORANGE, lw=2))
        labels("x", "y")
        ax.set_aspect("equal")
    elif number == 35:
        xs = grid(-2.5, 2.5)
        for c in [0, 3]:
            ax.plot(xs, [tm.antiderivative(x, c) for x in xs], label=f"C = {c}")
            dot(2, tm.antiderivative(2, c))
        ax.legend()
        labels("x", "Antiderivative")
    elif number == 36:
        xs = grid(-1, 1)
        line(xs, xs)
        ax.fill_between(xs, xs, 0, where=[x >= 0 for x in xs], color=BLUE, alpha=.3)
        ax.fill_between(xs, xs, 0, where=[x <= 0 for x in xs], color=ORANGE, alpha=.3)
        labels("x", "Signed height")
    elif number == 37:
        xs = grid(0, 1)
        right = [k/4 for k in range(1, 5)]
        ax.bar(right, [x*x for x in right], width=-.25, align="edge", color=BLUE, alpha=.35, edgecolor=BLUE)
        line(xs, [x*x for x in xs])
        labels("x", "Height at right endpoint")
    elif number == 38:
        xs = grid(1, 3)
        line(xs, [x*x for x in xs])
        ax.plot([1, 3, 3], [1, 1, 9], "--", color=ORANGE)
        labels("x", "Accumulated value F(x)")
    elif number == 39:
        terms = list(range(1, 7))
        bars(terms, [tm.geometric(1, .5, k)[0] for k in terms], "Term count", "Partial sum")
        ax.axhline(2, color=ORANGE, ls="--")
    elif number == 40:
        xs = grid(-2, 2)
        ax.plot(xs, [exp(x) for x in xs], label="Exponential")
        ax.plot(xs, [tm.exp_taylor(x, 5) for x in xs], "--", label="Taylor polynomial")
        dot(1, tm.exp_taylor(1, 5))
        ax.legend()
        labels("x", "Function value")
    elif number == 42:
        xs = grid(0, 2*pi)
        pairs = [(0, 1), (0, .5)]
        for n in [1, 2]:
            ax.plot(xs, [tm.fourier(x, 0, pairs[:n]) for x in xs], label=f"Harmonics through {n}")
        dot(pi/4, tm.fourier(pi/4, 0, pairs))
        ax.legend()
        labels("Angle in radians", "Sum")
    fig.tight_layout()
    return fig


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", type=int, choices=range(1, 43))
    parser.add_argument("--save", type=Path, help="New PNG filename for a remote session")
    args = parser.parse_args()
    if args.save:
        if args.save.exists() or args.save.suffix.lower() != ".png":
            parser.error("Use a new filename with the .png extension.")
        import matplotlib
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    figure = make_card(args.number)
    if args.save:
        with args.save.open("xb") as stream:
            figure.savefig(stream, format="png", dpi=170, bbox_inches="tight")
    else:
        plt.show()
