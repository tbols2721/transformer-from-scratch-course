"""Shared plotting and command-line tools for the lesson references."""

import argparse
from pathlib import Path
import re


INK, TEAL, BLUE = "#163047", "#00756C", "#55759F"


def label(value):
    """Round the text only. Keep the full value for the picture."""
    return f"{value:.4g}".replace("-", "−")


def draw(data, spec):
    """Plot the same values as the worked example. Return a Matplotlib Figure."""
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    from matplotlib.ticker import MaxNLocator

    style, title, unit, x, *extras = spec
    fig, ax = plt.subplots(figsize=(8.2, 3.55), layout="constrained", facecolor="white")
    fig.get_layout_engine().set(w_pad=0.14, h_pad=0.12)
    ax.set_facecolor("white")
    ax.set_title(title, loc="left", fontsize=14, fontweight="bold", pad=16, color=INK)
    ax.tick_params(colors=INK, length=0, pad=7)
    for spine in ax.spines.values():
        spine.set_visible(False)

    if style == "grid":
        # Row zero belongs at the top, as in a table printed by Python.
        rows = extras[0].split(",")
        cols = x.split(",")
        palette = LinearSegmentedColormap.from_list("values", ["#EEF8F8", "#B5DAD7", "#00665D", "#004D46"])
        cells = ax.pcolormesh(data, cmap=palette, edgecolors="white", linewidth=2)
        ax.set_xticks([c + 0.5 for c in range(len(cols))], cols)
        ax.set_yticks([r + 0.5 for r in range(len(rows))], rows)
        ax.invert_yaxis()
        for r, row in enumerate(data):
            for c, value in enumerate(row):
                color = "white" if cells.norm(value) > 0.59 else INK
                ax.text(c + 0.5, r + 0.5, label(value), ha="center", va="center",
                        color=color, fontsize=12, weight="bold")
        xlabel, ylabel = extras[1].split(",") if len(extras) > 1 else ("", "")
        ax.set_xlabel(f"{xlabel}   ·   {unit}" if xlabel else unit, color=INK, labelpad=8)
        ax.set_ylabel(ylabel, color=INK, labelpad=8)
        return fig

    ax.set_ylabel(unit, color=INK, labelpad=9)
    ax.set_axisbelow(True)
    ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax.grid(axis="y", color="#DFE7EB", linewidth=0.8)
    if style in ("curve", "slope"):
        samples = data if style == "curve" else data[0]
        xs, ys = zip(*samples)
        ax.plot(xs, ys, color=TEAL, linewidth=2.6, marker="o" if style == "curve" else "")
        ax.set_xlabel(x, labelpad=7, color=INK)
        ax.set_ylim(bottom=0)
        if style == "curve":
            ax.set_xticks(xs)
            ax.set_ylim(0, max(ys) * 1.19)
            for a, b in samples:
                ax.annotate(label(b), (a, b), xytext=(0, 10), textcoords="offset points",
                            bbox=dict(facecolor="white", edgecolor="none", pad=0.8),
                            ha="center", color=INK, fontsize=10)
        else:
            for tag, (a, b) in zip(["Start", "Updated"], data[1:3], strict=True):
                ax.scatter(a, b, s=65, color=BLUE, zorder=4)
                ax.annotate(f"{tag} ({a}, {b})", (a, b), xytext=(-10, 8),
                            textcoords="offset points", ha="right", color=INK, weight="bold")
        return fig

    ticks = x.split(",")
    ax.set_xticks(range(len(ticks)), ticks)
    ax.axhline(0, color="#78909E", linewidth=1)
    paired = style in ("pair", "hidden")
    if paired:
        groups = data[:2]  # The hidden-layer example also returns the projected result.
        names = extras[0].split(",")
    else:
        groups = [data[0] if style == "choice" else data]
        names = [None]
    for k, (values, name) in enumerate(zip(groups, names, strict=True)):
        offset = (-0.18 if k == 0 else 0.18) if paired else 0
        positions = [i + offset for i in range(len(ticks))]
        bars = ax.bar(positions, values, width=0.34 if paired else 0.52,
                      color=BLUE if paired and k == 0 else TEAL, label=name)
        ax.bar_label(bars, labels=[label(v) for v in values], padding=4,
                     color=INK, weight="bold", fontsize=10)
    if paired:
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13),
                  ncol=2, frameon=False, labelcolor=INK)
    low = min(0, *(min(group) for group in groups))
    high = max(0, *(max(group) for group in groups))
    margin = (high - low or 1) * 0.18
    ax.set_ylim(low - margin if low < 0 else 0, high + margin)
    return fig


def svg(fig):
    """Export text and shapes with stable IDs so a graph can be reproduced."""
    from io import StringIO
    from matplotlib import rc_context

    stream = StringIO()
    with rc_context({"svg.hashsalt": "color-decoder", "svg.fonttype": "none"}):
        fig.savefig(stream, format="svg", metadata={"Date": None})
    return re.sub(r"<!DOCTYPE[^>]*>\s*", "", stream.getvalue())


def main(cases):
    parser = argparse.ArgumentParser(description="Inspect one worked example.")
    parser.add_argument("stop", choices=cases, type=str.upper)
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--plot", action="store_true", help="open the graph")
    output.add_argument("--save", type=Path, metavar="FILE.svg", help="create an SVG graph")
    args = parser.parse_args()
    function, spec = cases[args.stop]
    data = function()
    print(data)
    if args.plot or args.save:
        if args.save:
            if args.save.suffix.lower() != ".svg":
                parser.error("Choose an .svg file.")
            import matplotlib
            matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig = draw(data, spec)
        if args.save:
            picture = svg(fig)
            try:
                with args.save.open("x", encoding="utf-8") as out:
                    out.write(picture)
            except FileExistsError:
                parser.error(f"{args.save} already exists. Choose a new filename.")
        else:
            plt.show()
        plt.close(fig)
