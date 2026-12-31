"""Worked examples for Lesson 8. Change one weight, then train the model."""


def slope_step():
    def loss(w):
        return (w + 1)**2

    w, h, eta = 2, 0.5, 0.25
    g = (loss(w + h) - loss(w - h)) / (2 * h)
    new = w - eta * g
    curve = [(k / 10, loss(k / 10)) for k in range(-25, 31)]
    return curve, (w, loss(w)), (new, loss(new)), g


def chain_trace():
    from math import exp, log
    logits, target, feature = [log(3), 0], 1, 2
    mass = [exp(z) for z in logits]
    dz = [m / sum(mass) - int(j == target) for j, m in enumerate(mass)]
    return dz, [feature * g for g in dz]


def train_scalar():
    from math import exp, log
    w, eta = 0.0, 1.0
    trace = []
    for step in range(7):
        p = 1 / (1 + exp(-w))
        trace.append((step, -log(p)))
        if step < 6:
            w -= eta * (p - 1)
    return trace


def context_cost():
    from math import log
    rows = []
    for probabilities in ([0.5, 0.5], [0.8, 0.9]):
        costs = [-log(p) for p in probabilities]
        rows.append(costs + [sum(costs) / len(costs)])
    return rows


CASES = {
    "A": (slope_step, (
        'slope',
        'A central difference guides one update',
        'Loss',
        'Weight w',
    )),
    "B": (chain_trace, (
        'pair',
        'The input scales the gradient passed to a weight',
        'Loss derivative',
        'ID 0,ID 1',
        'Logit,Weight',
    )),
    "C": (train_scalar, (
        'curve',
        'Recompute the loss after every update',
        'Loss (nats)',
        'Completed updates',
    )),
    "D": (context_cost, (
        'pair',
        'A controlled comparison uses the same targets',
        'Illustrative loss (nats)',
        'Oak–ash,Elm–ash,Mean',
        'Baseline,Context',
    )),
}


if __name__ == "__main__":
    from figures import main

    main(CASES)
