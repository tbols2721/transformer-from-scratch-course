"""Check worked references only. No workbook cells or learner modules are read."""

from importlib import import_module
from inspect import getsource
from math import isclose, log, sqrt
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parent.parent


def results(module):
    return [fn() for fn, _ in module.CASES.values()]


class WorkedExamples(unittest.TestCase):
    def close(self, actual, expected):
        if isinstance(expected, (list, tuple)):
            self.assertEqual(len(actual), len(expected))
            for a, e in zip(actual, expected, strict=True):
                self.close(a, e)
        else:
            self.assertTrue(isclose(actual, expected, abs_tol=1e-9), (actual, expected))

    def test_lesson_panels(self):
        files = sorted(ROOT.glob("[0-9][0-9]-*.md"))
        self.assertEqual(len(files), 9)
        for lesson in files:
            number, topic = lesson.stem.split("-", 1)
            cases = import_module(topic).CASES
            parts = re.split(r"(?m)^## Stop ", lesson.read_text(encoding="utf-8"))[1:]
            self.assertEqual("".join(cases), "ABC" if number == "09" else "ABCD")
            for section, stop in zip(parts, cases, strict=True):
                with self.subTest(lesson=topic, stop=stop):
                    self.assertTrue(section.startswith(stop + " "))
                    panel = section.split("<summary>After your attempt · Worked example · ")[1]
                    panel = panel.split("</details>")[0]
                    formulas = re.findall(
                        r"\*\*(General notation|This example)\*\*\n\n\$\$\n"
                        r"(.*?)\n\$\$\n\n\*\*We say\*\* “(.+?)”", panel, re.S
                    )
                    self.assertEqual([f[0] for f in formulas], ["General notation", "This example"])
                    for _, math, reading in formulas:
                        self.assertIn(r"\underbrace", math)
                        self.assertIn(r"\overbrace", math)
                        self.assertTrue(reading.strip())
                    self.assertNotEqual(formulas[0][2], formulas[1][2])
                    fn, spec = cases[stop]
                    self.assertIn(getsource(fn).strip(), panel)
                    self.assertIn(f"print({fn.__name__}())", panel)
                    image = f"figures/{number}-{stop.lower()}.svg"
                    self.assertIn(f"]({image})", panel)
                    chart = ElementTree.parse(ROOT / image)
                    self.assertIn(spec[1], "".join(chart.getroot().itertext()))

    def test_mix(self):
        self.close(results(import_module("mix")), [
            [12, 3], [[8, 12], [2, 3]], [0, 2, 5], [[5, 8, 9], [7, 6, 1]]
        ])

    def test_compare(self):
        self.close(results(import_module("compare")), [
            [0, -6], [12, -2, 10], [(1, 1), (2, 2), (3, 3), (4, 4)],
            [[2, 0, 4], [0, -2, -1]]
        ])

    def test_weights(self):
        mask, scores, visible, shifted = results(import_module("weights"))
        self.assertEqual(mask, [[1] * n + [0] * (5 - n) for n in range(1, 6)])
        self.close(scores, [[6, -2, 4], [3, -1, 2]])
        self.close(visible, [2/3, 1/3, 0])
        self.close(shifted, [[0.880797078, 0.119202922]] * 2)

    def test_head(self):
        self.close(results(import_module("head")), [
            [2, 5, 6], [1, 2, 0], [0.5, 4.5, 5], [[2, 8], [5, 5]]
        ])

    def test_inputs(self):
        self.close(results(import_module("inputs")), [
            [[4, -2], [1, 3], [4, -2]], [[4, -2], [3, 0]],
            [[4, 24/5], [4, 16/5]], [0, 1, 1, 1, 1, 0]
        ])

    def test_block(self):
        edge = 2 / sqrt(2.00001)
        self.close(results(import_module("block")), [
            [[2, -1, 3, 1], [5, -1, 3, 1]], [[1, 3, 3, 5], [-edge, 0, 0, edge]],
            [3, 2, 2.5], [[2, -3, 3], [2, 0, 3], 0]
        ])

    def test_predict(self):
        self.close(results(import_module("predict")), [
            [[2, 0, 1], [0, 1, 1]], [0.665240956, 0.244728471, 0.090030573],
            [0.313261688, 1.313261688, 0.813261688], [[1, 4, 4], 1, [0, 2, 1]]
        ])

    def test_learn(self):
        slope, chain, training, comparison = results(import_module("learn"))
        self.close(slope[1:], [(2, 9), (0.5, 2.25), 6])
        self.assertEqual(min(slope[0], key=lambda pair: pair[1]), (-1, 0))
        self.close(chain, [[0.75, -0.75], [1.5, -1.5]])
        self.close(training, list(enumerate([
            log(2), 0.474076984, 0.347697748, 0.270016404, 0.218867200,
            0.183157457, 0.157027132
        ])))
        self.close(comparison, [[log(2)] * 3, [log(5/4), log(10/9), -log(0.72)/2]])

    def test_paper(self):
        self.close(results(import_module("paper")), [
            [[2, -2], [1, -1]], [1, 2, 3], [[3, 5, 4, 4], [3, 5, 4, 6]]
        ])


if __name__ == "__main__":
    unittest.main()
