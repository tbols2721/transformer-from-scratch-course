"""Worked examples for Lesson 7. Predict a color."""


def target_shift():
    stream = [2, 0, 1, 1]
    return [stream[:-1], stream[1:]]


def token_scores():
    from math import exp
    row = [1, -1]
    columns = [[2, 1], [1, 1], [0, 1]]
    logits = [sum(x * w for x, w in zip(row, col, strict=True))
              for col in columns]
    masses = [exp(z - max(logits)) for z in logits]
    return [m / sum(masses) for m in masses]


def loss_trace():
    from math import exp, log
    costs = []
    for row in ([2, 1], [1, 2]):
        m = max(row)
        log_mass = log(sum(exp(z - m) for z in row))
        costs.append((m - row[0]) + log_mass)
    return costs + [sum(costs) / len(costs)]


def greedy_step():
    prefix = [2, 0, 2]
    logits = [1, 4, 4]
    token_id = logits.index(max(logits))
    window = (prefix + [token_id])[-3:]
    return logits, token_id, window


CASES = {
    "A": (target_shift, (
        'grid',
        'Each target is one observed token ahead',
        'Token ID',
        'Position 1,Position 2,Position 3',
        'Input,Target',
    )),
    "B": (token_scores, (
        'bars',
        'The model assigns mass to vocabulary items',
        'Probability',
        'Red · ID 0,Blue · ID 1,Green · ID 2',
    )),
    "C": (loss_trace, (
        'bars',
        'The target logit changes the cost',
        'Loss (nats)',
        'Position 1,Position 2,Mean',
    )),
    "D": (greedy_step, (
        'choice',
        'A tie needs a deterministic rule',
        'Final logit',
        'Red · ID 0,Blue · ID 1,Green · ID 2',
    )),
}


if __name__ == "__main__":
    from figures import main

    main(CASES)
