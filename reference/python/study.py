"""Read and run one worked reference example. See README.md for commands."""
import argparse
from importlib import import_module
import inspect
import json
from functools import lru_cache
from pathlib import Path
import textwrap

from worked import TOPICS


def example(topic, number):
    """Return a case function. Calling it performs the calculation."""
    if topic not in TOPICS or number not in range(1, 16):
        raise ValueError("Use a topic from 1 to 54 and an example from 1 to 15.")
    module = import_module(f"worked.topic_{topic:02}")
    return getattr(module, f"example_{number:02}")


def notation(topic, number=0):
    """Return two LaTeX strings, the rule and its substitution. Zero selects the card."""
    if topic not in TOPICS or number not in range(16):
        raise ValueError("Use a topic from 1 to 54, and 0 for the card or 1 to 15 for an example.")
    module = import_module(f"worked.topic_{topic:02}")
    if number == 0:
        return module.CARD_NOTATION
    case = module.CASES[number]
    return case["notation"], case["substitution"]


@lru_cache(maxsize=1)
def _labels():
    path = Path(__file__).with_name("worked") / "annotations.json"
    return json.loads(path.read_text(encoding="utf-8"))


def annotated_pair(topic, number=0):
    """Return (LaTeX, reading, pins) for the rule and the numerical example.

    For each label, a pin gives the side (1 above, 0 below), the left and
    right positions as fractions of the equation width, and the label text.
    """
    formulas = notation(topic, number)
    notes = _labels()[f"{topic}.{number}"]
    return [(tex, reading, pins) for tex, (reading, pins) in zip(formulas, notes, strict=True)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topic", nargs="?", type=int, help="card number, 1 to 54")
    parser.add_argument("number", nargs="?", type=int, help="example number, 1 to 15")
    parser.add_argument("--steps", action="store_true", help="show both equations in LaTeX, the worked calculation and the check")
    parser.add_argument("--predict", action="store_true", help="show only the question and reading")
    parser.add_argument("--annotate", action="store_true", help="draw both labeled equations and their readings")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--plot", action="store_true", help="display the published graph")
    mode.add_argument("--save", type=Path, metavar="FILE.png", help="write a new image")
    args = parser.parse_args()
    i, j = args.topic, args.number
    if i is not None and i not in TOPICS:
        parser.error("Use a topic from 1 to 54.")
    if j is not None and j not in range(1, 16):
        parser.error("Use an example from 1 to 15.")
    if args.predict and (args.steps or args.annotate or args.plot or args.save is not None):
        parser.error("--predict cannot be combined with --steps, --annotate, --plot or --save. Run the solution command after your attempt.")
    if args.annotate and args.plot:
        parser.error("Select either --annotate for the equations or --plot for the graph.")
    if j is None and (args.annotate or args.plot or args.save or args.predict or args.steps):
        parser.error("Select a topic and an example first.")
    if i is None:
        for number, title in TOPICS.items():
            print(f"{number:02}  {title}")
        return
    module = import_module(f"worked.topic_{i:02}")
    if j is None:
        print(TOPICS[i])
        for number, case in module.CASES.items():
            kind = "math" if number <= 10 else "applied"
            print(f"{number:02}  {kind:8}  {case['title']}")
        return
    if args.save is not None:
        if args.save.suffix.lower() != ".png":
            parser.error("Choose a filename ending in .png.")
        if args.save.exists():
            parser.error("File already exists. Choose a new name.")
    case = module.CASES[j]
    print(f"{i:02}.{j:02}  {TOPICS[i]}  /  {case['title']}")
    print(textwrap.fill(case["question"], 80))
    if args.predict:
        print(textwrap.fill("We say “" + case["reading"] + "”", 80))
        return
    pair = annotated_pair(i, j)
    for title, (formula, reading, _) in zip(("General notation", "This example"), pair):
        print("\n" + title)
        print(formula)
        print(textwrap.fill("We say “" + reading + "”", 80))
    print()
    if args.steps:
        for k, step in enumerate(case["steps"], 1):
            print(textwrap.fill(step, 80, initial_indent=f"{k}. ", subsequent_indent="   "))
    fn = example(i, j)
    print("\nPython implementation")
    print(inspect.getsource(fn))
    print("Result")
    print(fn())
    if args.steps:
        print(case["answer"])
        print(textwrap.fill("Check  " + case["check"], 80))
    print("\nSource  " + module.SOURCE)
    if not args.plot and args.save is None and not args.annotate:
        return
    try:
        if args.save:
            import matplotlib
            matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ModuleNotFoundError:
        parser.error("Drawing requires Matplotlib in this Python interpreter.")
    if args.annotate:
        from annotate import notation_figure
        fig = notation_figure(pair)
    else:
        from plotbook import make_plot
        fig = make_plot(i, j)
    if args.save:
        with args.save.open("xb") as stream:
            fig.savefig(stream, dpi=170, format="png", bbox_inches="tight")
        plt.close(fig)
        print(f"Saved {args.save}")
    else:
        plt.show()


if __name__ == "__main__":
    main()
