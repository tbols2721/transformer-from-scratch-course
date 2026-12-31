"""Worked examples for Lesson 4. Put one attention head together."""


def project_row():
    x = [2, 3]
    weights = [[1, 4, 0], [0, -1, 2]]
    return [sum(a * b for a, b in zip(x, column, strict=True))
            for column in zip(*weights, strict=True)]


def three_jobs():
    x = [1, 2]
    columns = [[1, 0], [0, 1], [2, -1]]
    return [sum(a * b for a, b in zip(x, w, strict=True))
            for w in columns]


def read_head():
    from math import exp, log, sqrt
    q, keys, values = 1, [0, log(3)], [2, 6]
    scores = [q * key / sqrt(1) + mask
              for key, mask in zip(keys, [0, 0], strict=True)]
    masses = [exp(s - max(scores)) for s in scores]
    parts = [m * v / sum(masses)
             for m, v in zip(masses, values, strict=True)]
    return parts + [sum(parts)]


def mix_table():
    weights = [[1, 0], [0.25, 0.75]]
    values = [[2, 8], [6, 4]]
    table = []
    for row in weights:
        output = []
        for column in zip(*values, strict=True):
            output.append(sum(w * v for w, v in zip(row, column, strict=True)))
        table.append(output)
    return table


CASES = {
    "A": (project_row, (
        'bars',
        'One dot product per output column',
        'Projected value',
        'Column 1,Column 2,Column 3',
    )),
    "B": (three_jobs, (
        'bars',
        'One input can serve three different jobs',
        'Projection value',
        'Query,Key,Value',
    )),
    "C": (read_head, (
        'bars',
        'Two sources contribute to one output',
        'Weighted value',
        'Source 1,Source 2,Output',
    )),
    "D": (mix_table, (
        'grid',
        'Each output cell reduces the source axis',
        'Output value',
        'Feature 1,Feature 2',
        'Query 1,Query 2',
    )),
}


if __name__ == "__main__":
    from figures import main

    main(CASES)
