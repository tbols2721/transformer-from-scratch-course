"""Worked examples for Lesson 2. Give each pair a score."""


def score_parts():
    query, key = [0, -2], [7, 3]
    return [q * k for q, k in zip(query, key, strict=True)]


def dot_trace():
    q, k = [3, 2], [4, -1]
    parts = [x * y for x, y in zip(q, k, strict=True)]
    return parts + [sum(parts)]


def length_sweep():
    from math import cos, radians
    factor = 2 * cos(radians(60))
    return [(length, factor * length) for length in range(1, 5)]


def score_grid():
    queries = [[2, 0], [1, -1]]
    keys = [[1, 1], [0, 2], [2, 3]]
    table = []
    for q in queries:
        row = []
        for k in keys:
            row.append(sum(a * b for a, b in zip(q, k, strict=True)))
        table.append(row)
    return table


CASES = {
    "A": (score_parts, (
        'bars',
        'A query can ignore one key coordinate',
        'Contribution to raw score',
        'Coordinate 1,Coordinate 2',
    )),
    "B": (dot_trace, (
        'bars',
        'Matching coordinates give one raw score',
        'Raw score units',
        'Slot 1,Slot 2,Sum',
    )),
    "C": (length_sweep, (
        'curve',
        'A fixed angle gives a constant slope',
        'Raw score',
        'Key length',
    )),
    "D": (score_grid, (
        'grid',
        'Two queries compare with three sources',
        'Raw score',
        'Key 1,Key 2,Key 3',
        'Query 1,Query 2',
    )),
}


if __name__ == "__main__":
    from figures import main

    main(CASES)
