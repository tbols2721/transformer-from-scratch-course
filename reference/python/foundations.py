"""Print a textbook lesson or draw its figure. See README.md for page codes."""

from argparse import ArgumentParser
from inspect import getsource
from pathlib import Path
from textwrap import dedent, fill

from worked.textbook import LESSONS


def graph(plot):
    """Draw a published data set. Change these inputs to explore another case."""
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    from matplotlib.ticker import MaxNLocator

    ink, teal, copper = "#15283a", "#00766e", "#ae491b"
    fig, ax = plt.subplots(figsize=(4.1, 2.38), layout="constrained")
    ax.tick_params(colors=ink, labelsize=10, length=0, pad=4)
    for edge in ax.spines.values():
        edge.set_visible(False)
    kind = plot[0]
    if kind == "parts":
        strips = plot[1]
        ax.axis("off")
        ax.set_xlim(-0.31, 1.20)
        ax.set_ylim(-0.75, len(strips) - 0.25)
        for i, (selected, pieces, name) in enumerate(strips):
            y = len(strips) - i - 1
            ax.text(-0.035, y, name, ha="right", va="center", color=ink, size=10)
            ax.text(1.04, y, f"{selected}/{pieces}", va="center", color=ink, size=10)
            for cell in range(pieces):
                color = teal if cell < selected else "#dee8e9"
                rect = Rectangle((cell / pieces, y - .26), 1 / pieces, .52,
                                 facecolor=color, edgecolor="white", linewidth=1.2)
                ax.add_patch(rect)
        return fig

    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#d8e4e5", linewidth=0.8)
    ax.yaxis.set_major_locator(MaxNLocator(nbins=4))
    if kind == "bars":
        _, label, names, heights = plot
        bars = ax.bar(names, heights, width=.6, color=[teal if v >= 0 else copper for v in heights])
        ax.axhline(0, color=ink, linewidth=0.9)
        def number(v):
            if v and abs(v) < 0.001:
                return f"{v:.2g}"
            return f"{v:.4g}"
        ax.bar_label(bars, labels=[number(h) for h in heights], padding=4, color=ink, fontsize=10)
        low, high = min(0, min(heights)), max(0, max(heights))
        margin = (high - low or 1) * 0.25
        ax.set_ylim(low - margin if low < 0 else 0, high + margin)
        if 0 < high < .005:
            ax.yaxis.set_major_formatter(lambda value, _: f"{value:.2g}")
    else:
        _, xlabel, label, xs, ys = plot
        if min(xs) <= 0 <= max(xs):
            ax.axvline(0, color="#789294", linewidth=.9)
        if min(ys) <= 0 <= max(ys):
            ax.axhline(0, color="#789294", linewidth=.9)
        if kind == "line":
            ax.plot(xs, ys, color=teal, linewidth=2.2)
        if kind == "dots" or len(xs) <= 12:
            ax.scatter(xs, ys, color=teal, edgecolors="white", s=60, zorder=3)
        ax.set_xlabel(xlabel, color=ink, fontsize=11, labelpad=6)
        if len(set(xs)) <= 7 and max(xs) > min(xs):
            ticks = sorted(set(xs))
            if min(b-a for a, b in zip(ticks, ticks[1:])) >= (ticks[-1]-ticks[0])*.11:
                ax.set_xticks(ticks)
        if min(xs) == max(xs):
            ax.set_xlim(min(xs)-2, max(xs)+2)
            ax.set_xticks(range(int(xs[0])-2, int(xs[0])+3))
        ax.margins(.08, .11)
        if all(float(v).is_integer() for v in ys):
            ax.yaxis.set_major_locator(MaxNLocator(nbins=4, integer=True))
        if xlabel == "East (m)":
            ax.set_aspect("equal")
            ax.set_xticks(range(-4, 1))
            ax.set_yticks([0, 1, 2])
            ax.plot(xs, ys, "--", color=copper, linewidth=1.5, zorder=2)
            ax.plot([-4, 0], [2, 2], ":", color=ink, linewidth=1)
        if label == "Squared displacement":
            ax.plot([-4, 4], [16, 16], "--", color=copper)
            ax.scatter([-4, 4], [16, 16], color=copper, zorder=3)
            ax.set_xticks([-4, -2, 0, 2, 4])
        if label == "Log base 2 of x":
            ax.set_yticks([-2, -1, 0, 1, 2])
            ax.set_xticks([0, 0.5, 1, 2, 3, 4])
            ax.scatter(xs[::16], ys[::16], color=copper, edgecolors="white", zorder=3)
        if label == "Loss (nats)":
            ax.set_xticks([.125, .25, .5, .75, 1], ["⅛", "¼", "½", "¾", "1"])
            ax.scatter([xs[j] for j in (0, 16, 48, 112)],
                       [ys[j] for j in (0, 16, 48, 112)], color=copper, zorder=3)
    ax.set_title(label, loc="left", fontsize=11.4, color=ink, weight="bold", pad=9)
    return fig


def annotated_pair(page):
    """Return the equation, spoken reading and label positions for each band."""
    from worked.textbook import PINS
    page = page.upper()
    item = LESSONS[page]
    pairs = [("rule", "say"), ("numeric", "read")]
    return [(" ".join(t for t, _ in item[key]), item[reading], PINS[page][i])
            for i, (key, reading) in enumerate(pairs)]


def present(fig, destination):
    import matplotlib.pyplot as plt
    try:
        if destination is None:
            plt.show()
        else:
            with destination.open("xb") as stream:
                fig.savefig(stream, dpi=180, format="png")
    finally:
        plt.close(fig)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("page", nargs="?", type=str.upper, help="page ID such as F.01 or 06.A")
    flags = parser.add_mutually_exclusive_group()
    flags.add_argument("--predict", action="store_true", help="show the introduction alone")
    flags.add_argument("--plot", action="store_true", help="show the graph")
    flags.add_argument("--annotate", action="store_true", help="draw both equations and readings")
    parser.add_argument("--save", type=Path, help="write the graph or equations to a new PNG")
    args = parser.parse_args()
    if args.predict and args.save:
        parser.error("Use --predict on its own.")
    if not args.page:
        for key, item in LESSONS.items():
            print(f"{key:6} {item['title']}")
        return
    if args.page not in LESSONS:
        parser.error("Use a page ID from the list printed by python foundations.py")
    if args.save:
        if args.save.suffix.lower() != ".png":
            parser.error("Use a .png filename.")
        if args.save.exists():
            parser.error("That path already exists. Choose a new filename.")
        import matplotlib
        matplotlib.use("Agg")
    item = LESSONS[args.page]
    print(item["title"])
    print(fill(item["intro"], 80))
    if args.predict:
        return
    if args.annotate:
        from annotate import notation_figure
        present(notation_figure(annotated_pair(args.page)), args.save)
        return
    for title, parts, reading in [("General notation", "rule", "say"),
                                  ("This example", "numeric", "read")]:
        print("\n" + title)
        print(" ".join(part for part, _ in item[parts]))
        print(fill("We say “" + item[reading] + "”", 80))
        for part, tag in item[parts]:
            if tag:
                print("   ", part, "→", tag)
    for i, step in enumerate(item["steps"], 1):
        print(fill(f"{i}. {step}", 80))
    calculate = item["function"]
    print("\nPython implementation")
    print(dedent(getsource(calculate).split("\n", 1)[1]))
    if (args.plot or args.save) and args.page in ("43.D", "44.D"):
        # These two examples open their own figure. Use the published figure below.
        import matplotlib.pyplot as plt
        with plt.ioff():
            from unittest.mock import patch
            with patch.object(plt, "show"):
                calculate()
            plt.close()
    else:
        calculate()
    print(fill(item["caption"], 80))
    print(fill(item["check"], 80))
    print(*item["source"], sep="\n")
    if args.plot or args.save:
        present(graph(item["plot"]), args.save)


if __name__ == "__main__":
    main()
