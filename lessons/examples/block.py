"""Worked examples for Lesson 6. Build one decoder block."""


def head_join():
    joined = [2, -1] + [3, 1]
    columns = [[1, 0, 1, 0], [0, 1, 0, 0],
               [0, 0, 1, 0], [0, 0, 0, 1]]
    projected = [sum(a * b for a, b in zip(joined, col, strict=True))
                 for col in columns]
    return joined, projected


def normalize_row():
    from math import sqrt
    row = [1, 3, 3, 5]
    mean = sum(row) / len(row)
    variance = sum((x - mean)**2 for x in row) / len(row)
    normalized = [(x - mean) / sqrt(variance + 1e-5) for x in row]
    return row, normalized


def residual_trace():
    x = 3
    attention_update = -1
    u = x + attention_update
    feed_forward_update = 0.5
    b = u + feed_forward_update
    return [x, u, b]


def feed_forward():
    z = 2
    first = [z * w + b for w, b in zip([1, -2, 1], [0, 1, 1], strict=True)]
    hidden = [max(0, h) for h in first]
    output = sum(h * w for h, w in zip(hidden, [1, 5, -1], strict=True)) + 1
    return first, hidden, output


CASES = {
    "A": (head_join, (
        'pair',
        'The output projection can mix both heads',
        'Feature value',
        'Slot 1,Slot 2,Slot 3,Slot 4',
        'Joined,Projected',
    )),
    "B": (normalize_row, (
        'pair',
        'Layer normalization uses one row at a time',
        'Feature value',
        'Slot 1,Slot 2,Slot 3,Slot 4',
        'Input,Normalized',
    )),
    "C": (residual_trace, (
        'bars',
        'Two branch outputs update the same feature',
        'Row 1, feature 2',
        'Input X,After attention U,Block output B',
    )),
    "D": (feed_forward, (
        'hidden',
        'ReLU changes the negative activation',
        'Hidden feature value',
        'Slot 1,Slot 2,Slot 3',
        'Before ReLU,After ReLU',
    )),
}


if __name__ == "__main__":
    from figures import main

    main(CASES)
