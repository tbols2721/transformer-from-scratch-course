"""Worked examples for Lesson 5. Make the input rows."""


def lookup_rows():
    table = [[1, 3], [4, -2]]
    ids = [1, 0, 1]
    return [table[token_id].copy() for token_id in ids]


def add_position():
    ash = [4, -2]
    offsets = [[0, 0], [0, 1], [-1, 2]]
    return [[v + p for v, p in zip(ash, offsets[i - 1], strict=True)]
            for i in (1, 3)]


def order_test():
    outputs = []
    for values in ([2, 6, 4], [6, 2, 4]):
        row = []
        for masses in ([1, 1, 1], [1, 3, 1]):
            terms = [m * v for m, v in zip(masses, values, strict=True)]
            row.append(sum(terms) / sum(masses))
        outputs.append(row)
    return outputs


def valid_ids():
    size = 4
    return [int(0 <= token_id < size) for token_id in range(-1, 5)]


CASES = {
    "A": (lookup_rows, (
        'grid',
        'Repeated IDs retrieve identical features',
        'Embedding value',
        'Feature 1,Feature 2',
        '1 · ash,2 · oak,3 · ash',
    )),
    "B": (add_position, (
        'pair',
        'One token can enter the model in two different rows',
        'Input feature value',
        'Feature 1,Feature 2',
        'Position 1,Position 3',
    )),
    "C": (order_test, (
        'pair',
        'A position preference makes the swap visible',
        'Final output',
        'Equal masses,Position 2 favored',
        'Original,Swapped',
    )),
    "D": (valid_ids, (
        'bars',
        'Four entries admit exactly four integer IDs',
        'Valid flag (0 or 1)',
        '−1,0,1,2,3,4',
    )),
}


if __name__ == "__main__":
    from figures import main

    main(CASES)
