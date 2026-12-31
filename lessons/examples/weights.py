"""Worked examples for Lesson 3. Turn scores into fractions."""


def visibility():
    return [[int(j <= i) for j in range(5)] for i in range(5)]


def scale_row():
    from math import sqrt
    raw = [6, -2, 4]
    width = 4
    return raw, [score / sqrt(width) for score in raw]


def visible_shares():
    from math import exp, log
    scores = [log(2), 0, 8]
    visible = scores[:2]
    shift = max(visible)
    mass = [exp(s - shift) for s in visible]
    return [x / sum(mass) for x in mass] + [0.0]


def shift_test():
    from math import exp
    rows = []
    for scores in ([5, 3], [905, 903]):
        m = max(scores)
        mass = [exp(s - m) for s in scores]
        rows.append([v / sum(mass) for v in mass])
    return rows


CASES = {
    "A": (visibility, (
        'grid',
        'The visible prefix grows by one key per row',
        'Allowed (1) or hidden (0)',
        '1,2,3,4,5',
        '1,2,3,4,5',
        'Source position,Query position',
    )),
    "B": (scale_row, (
        'pair',
        'Scaling changes score gaps before softmax',
        'Score',
        'Source 1,Source 2,Source 3',
        'Raw,Scaled',
    )),
    "C": (visible_shares, (
        'bars',
        'A hidden key receives no share',
        'Attention weight',
        'Key 1,Key 2,Key 3',
    )),
    "D": (shift_test, (
        'pair',
        'Adding 900 leaves these weights unchanged',
        'Softmax weight',
        'Key 1,Key 2',
        'Original,Shifted',
    )),
}


if __name__ == "__main__":
    from figures import main

    main(CASES)
