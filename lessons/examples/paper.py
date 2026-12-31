"""Worked examples for Lesson 9. Read the original architecture."""


def inside_score():
    from math import sqrt
    q = [2, 1, -1, 0]
    keys = [[1, 0, 0, 0], [1, 0, 4, 2]]
    raw = [sum(x * y for x, y in zip(q, k, strict=True)) for k in keys]
    return raw, [r / sqrt(len(q)) for r in raw]


def cross_change():
    from math import exp, log
    keys = [0, log(3)]
    changes = []
    for query in [-1, 0, 1]:
        mass = [exp(query * k) for k in keys]
        weight = mass[1] / sum(mass)
        changes.append(weight * (6 - 2))
    return changes


def prefix_audit():
    outputs = []
    for values in ([3, 7, 2, 4], [3, 7, 2, 12]):
        row = []
        for length in range(1, len(values) + 1):
            row.append(sum(values[:length]) / length)
        outputs.append(row)
    return outputs


CASES = {
    "A": (inside_score, (
        'pair',
        'Read the numerator before applying the scale',
        'Score',
        'Key 1,Key 2',
        'Dot product,Scaled',
    )),
    "B": (cross_change, (
        'bars',
        'One encoder value influences three decoder rows',
        'Change in output',
        'Query 1,Query 2,Query 3',
    )),
    "C": (prefix_audit, (
        'pair',
        'A later value cannot change these earlier means',
        'Output value',
        'Query 1,Query 2,Query 3,Query 4',
        'Before,After',
    )),
}


if __name__ == "__main__":
    from figures import main

    main(CASES)
