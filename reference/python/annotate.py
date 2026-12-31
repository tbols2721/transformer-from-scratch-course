"""Draw two annotated equations using the same terms as the reference examples."""
from textwrap import fill


def _place(groups, width):
    """Move text away from neighbors while keeping each anchor fixed."""
    size = 12
    while True:
        widths = [width(label, size) for _, _, label in groups]
        if sum(widths) + 12 * (len(groups) - 1) <= 640:
            break
        size -= 0.25
    xs = []
    edge = 40
    for i, (left, right, _) in enumerate(groups):
        slot = 40 + (i + 0.5) * 640 / len(groups)
        center = 0.6 * (left + right) / 2 + 0.4 * slot
        xs.append(max(center, edge + widths[i] / 2))
        edge = xs[-1] + widths[i] / 2 + 12
    edge = 680
    for i in reversed(range(len(groups))):
        xs[i] = min(xs[i], edge - widths[i] / 2)
        edge = xs[i] - widths[i] / 2 - 12
    return size, xs


def notation_figure(pair):
    """Pass study.annotated_pair(topic, number). The caller owns the figure."""
    import matplotlib.pyplot as plt
    from matplotlib.font_manager import FontProperties
    from matplotlib.mathtext import MathTextParser
    from matplotlib.patches import Rectangle
    from matplotlib.textpath import TextToPath

    fig = plt.figure(figsize=(10, 7.5), facecolor="white")
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, 720), ylim=(540, 0))
    ax.set_axis_off()
    ink = "#172c40"
    pen = "#46617a"
    measure = TextToPath()
    parser = MathTextParser("path")
    font = FontProperties(size=20, math_fontfamily="stix")

    def width(label, size):
        prop = FontProperties(family="DejaVu Sans", size=size, weight="bold")
        return measure.get_text_width_height_descent(label, prop, False)[0]

    def write(x, y, text, size, color=ink, align="center", weight="bold", va="center"):
        ax.text(x, y, text, fontsize=size, color=color, family="DejaVu Sans",
                ha=align, va=va, weight=weight, math_fontfamily="stix")

    for index, (tex, reading, pins) in enumerate(pair):
        title = ("General notation", "This example")[index]
        color = ("#355873", "#006c63")[index]
        bg = ("#f1f4f7", "#eaf5f3")[index]
        y = 117 + 260 * index
        write(360, y - 90, title, 16, color)
        formula = "$" + tex + "$"
        shape = parser.parse(formula, dpi=72, prop=font)
        scale = min(1.7, 610 / shape.width, 69 / shape.height)
        ax.add_patch(Rectangle((40, y - 40), 640, 80, fc=bg, ec="none"))
        write(360, y, formula, 20 * scale, weight="normal")

        # Each pin covers the horizontal extent of a term in the STIX equation.
        def position(fraction):
            return 360 + (fraction - 0.5) * shape.width * scale

        for upper, direction in [(1, -1), (0, 1)]:
            groups = sorted((position(a), position(b), name)
                            for top, a, b, name in pins if top == upper)
            size, centers = _place(groups, width)
            for (a, b, name), center in zip(groups, centers):
                anchor = (a + b) / 2
                near, far = y + direction * 40, y + direction * 56
                if b - a >= 30:
                    end = near - direction * 5
                    ax.plot([a + 1, a + 1, b - 1, b - 1],
                            [end, near, near, end], color=pen, lw=0.9)
                else:
                    near -= direction * 3
                    ax.plot(anchor, near, marker="o", ms=3, color=color)
                ax.plot([anchor, center], [near, far], lw=0.9, color=pen)
                write(center, y + direction * 66, name, size)

        write(40, y + 85, "We say", 12, color, "left", va="top")
        write(116, y + 85, fill(f"“{reading}”", 91), 11.4,
              align="left", weight="normal", va="top")
    ax.plot([40, 680], [266, 266], color="#c9d5dc", lw=1)
    return fig
