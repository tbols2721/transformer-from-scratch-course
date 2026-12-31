"""Worked examples for Lesson 1. Build one output from three rows."""


def one_cup():
    row = [8, 12]
    weight = 1 / 4
    blue = row[1]
    return [blue, weight * blue]


def scale_pair():
    row, weight = [8, 12], 0.25
    taken = []
    for amount in row:
        taken.append(weight * amount)
    return row, taken


def one_channel():
    rows = [[8, 12], [4, 0]]
    weights = [0.25, 0.75]
    c = 1
    total = 0
    trace = [total]
    for weight, row in zip(weights, rows, strict=True):
        total += weight * row[c - 1]
        trace.append(total)
    return trace


def locate():
    rows = [[5, 8, 9], [7, 6, 1]]
    return [[rows[j - 1][c - 1] for c in (1, 2, 3)]
            for j in (1, 2)]


CASES = {
    "A": (one_cup, (
        'bars',
        'One source supplies a quarter of its blue paint',
        'Blue paint (units)',
        'Available,Taken',
    )),
    "B": (scale_pair, (
        'pair',
        'One weight acts on every coordinate',
        'Paint (units)',
        'Red,Blue',
        'Input,Taken',
    )),
    "C": (one_channel, (
        'bars',
        'Running total for coordinate 1',
        'Red paint (units)',
        'Start,After source 1,After source 2',
    )),
    "D": (locate, (
        'grid',
        'Follow the row first and the column second',
        'Entry value',
        'c = 1,c = 2,c = 3',
        'j = 1,j = 2',
    )),
}


if __name__ == "__main__":
    from figures import main

    main(CASES)
