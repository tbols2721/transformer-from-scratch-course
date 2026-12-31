"""Data and plots for 21–28. Use one-based topic and example numbers."""
from math import exp, fsum, sqrt, log

# Each event uses one-based positions in an ordered sample space.
PROB_EVENTS = [
    ([1, 1], [2]), ([1, 1, 1, 1, 1, 1], [2, 4, 6]),
    ([2, 3, 5], [1, 3]), ([0, 3, 1], [1]), ([7], [1]),
    ([4, 1, 2], []), ([3, 1, 0], [1, 2, 3]), ([1, 2, 3, 4], [3, 4]),
    ([1, 2, 1], [2]), ([1, 98, 1], [1, 3]),
    ([80, 15, 5], [2, 3]), ([4, 9, 7], [1]),
    ([27, 2, 1], [3]), ([10, 35, 5], [1, 2]), ([35, 12, 3], [2, 3])
]
# Each pair holds outcomes followed by their masses in the same order.
PROB_MEAN = [
    ([0, 1], [.6, .4]), ([1, 2, 3, 4], [.25]*4),
    ([-4, 0, 4], [.25, .5, .25]), ([-2, 5], [.8, .2]),
    ([7], [1]), ([0, 10, 100], [.25, .75, 0]),
    ([1, 10, 100], [.9, .09, .01]), ([.1, .2, .5], [.5, .3, .2]),
    ([-5, -2, -1], [.1, .6, .3]), ([2, 4, 8], [.2, .3, .5]),
    ([2, 30], [.95, .05]), ([0, 1, 2], [.3, .5, .2]),
    ([8, 12, 20], [.6, .25, .15]), ([-4, 3], [.2, .8]),
    ([4, 16, 32], [.5, .25, .25])
]
PROB_VAR = [
    ([3], [1]), ([0, 1], [.5, .5]), ([0, 1], [.9, .1]),
    ([-2, 2], [.5, .5]), ([8, 12], [.5, .5]), ([-4, 4], [.5, .5]),
    ([-1, 0, 1], [.25, .5, .25]), ([1, 2, 3], [.6, .3, .1]),
    ([0, 10, 100], [.25, .75, 0]), ([0, 20], [.99, .01]),
    ([3, 7], [.75, .25]), ([90, 100, 110], [.1, .8, .1]),
    ([-1, 0, 2], [.2, .7, .1]), ([1, 5], [.5, .5]),
    ([10, 12, 16], [.5, .25, .25])
]
PROB_SCORES = [
    [2, 2], [0, 1], [1000, 1001], [-1000, -999], [3, 0, -3],
    [1, -2, 1], [4], [0, .1, .2], [-4, 0, 4], [2, 1, 0, -1],
    [5, 3, 4], [-1, 1, 0], [0, 2], [2.2, 2, 1.8], [50, 51, 49]
]
PROB_MASK = [
    ([5], 1), ([1, 9], 1), ([1, 9], 2), ([-3, -3, 20], 2),
    ([1, 2, 3], 3), ([0, 0, 0, 0], 2), ([-2, -3, -4, 0], 3),
    ([0, 7, -1, 2], 1), ([2, 1, 2, 4], 3), ([3, 2, 1, 0, -1], 4),
    ([1, 2, 9], 2), ([-1, 0, 1, 8], 3), ([4, 9, 2, 3], 1),
    ([0, 1, 0, 7, 4], 3), ([3, 2, 3, 5], 2)
]
PROB_DOT = [
    ([3], [2]), ([1, 0], [0, 1]), ([1, 1], [1, -1]), ([2, 1], [-2, -1]),
    ([0, 0, 0], [1, 2, 3]), ([1, 1, 1, 1], [1, 1, 1, 1]),
    ([2, -1, 3], [-1, 2, 2]), ([.5, .5], [2, -1]),
    ([2, 0, 0, 0], [2, 1, 1, 1]), ([2, 0], [2, 1]),
    ([1, 2], [3, 1]), ([1, 0, -1], [0, 1, 2]),
    ([1, 1, 0, 1], [1, -1, 2, 0]), ([.5, -1], [2, -2]),
    ([0, 2, 1], [3, 1, 2])
]
# One query, a list of keys, and one selected value coordinate per source.
PROB_HEAD = [
    ([1], [[2]], [7]), ([0], [[2], [-1]], [3, 9]),
    ([1], [[0], [1]], [3, 9]), ([-1], [[0], [1]], [3, 9]),
    ([1, 0], [[1, 2], [1, -2]], [-3, 5]),
    ([1, 2], [[1, 0], [0, 1]], [4, 4]),
    ([1], [[0], [1], [0]], [2, 8, 2]),
    ([1, 1], [[1, -1], [2, 1], [-1, 0]], [2, -1, 5]),
    ([1], [[1000], [1001]], [1, 0]),
    ([1, 0, 1, 0], [[2, 1, 2, 0], [1, 0, 1, 2]], [6, 2]),
    ([1], [[0], [2], [1]], [12, 20, 16]),
    ([1, 0], [[1, 0], [0, 1]], [8, 16]),
    ([1], [[-1], [0], [1]], [3, 4, 9]),
    ([1, 1], [[0, 1], [1, 1]], [30, 45]),
    ([2], [[0], [1], [0]], [1, 0, 1])
]
PROB_CE = [
    ([1, 0], [1, 0]), ([1, 0], [.5, .5]), ([1, 0], [.9, .1]),
    ([1, 0], [.1, .9]), ([0, 1, 0], [.1, .6, .3]),
    ([.5, .5], [.5, .5]), ([.5, .5], [.9, .1]),
    ([.75, .25], [.75, .25]), ([.75, .25], [.25, .75]),
    ([.2, .3, .5], [.4, .4, .2]),
    ([0, 0, 1], [.1, .2, .7]), ([.8, .2], [.6, .4]),
    ([0, 1], [.99, .01]), ([.6, .3, .1], [.5, .25, .25]),
    ([0, 1, 0], [.4, .45, .15])
]


def prob_weights(scores):
    """Compute a finite row of weights without exponentiating large scores."""
    m = max(scores)
    values = [exp(s - m) for s in scores]
    total = fsum(values)
    return [v / total for v in values]


def prob_head_scores(query, keys):
    """Calculate the scaled query-key score for each source."""
    return [fsum(a*b for a, b in zip(query, key)) / sqrt(len(query))
            for key in keys]


def graph_prob(ax, i, j):
    """Draw one chart. The two numbers are the topic and worked example."""
    teal, orange, blue = '#007A73', '#B44817', '#38586E'
    j0 = j - 1

    def bar(values, xlabel, ylabel, colors=teal, top=None):
        positions = list(range(1, len(values)+1))
        ax.bar(positions, values, color=colors, width=.57)
        ax.set_xticks(positions)
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)
        ax.axhline(0, color=blue, linewidth=.7)
        if top is not None:
            ax.set_ylim(0, top)
        elif min(values) == max(values) == 0:
            ax.set_ylim(0, 1)
        for t, v in zip(positions, values):
            # Give exact zeros a visible baseline mark even when the bar has no height.
            if v == 0:
                col = colors[t-1] if isinstance(colors, list) else colors
                ax.scatter(t, 0, color=col, s=15, zorder=4, clip_on=False)
                if min(values) == max(values) == 0:
                    ax.annotate("0", (t,0), xytext=(0,5), textcoords="offset points",
                                ha="center", color=col, fontsize=8)
        return positions

    if i == 21:
        counts, event = PROB_EVENTS[j0]
        mass = [c/sum(counts) for c in counts]
        colors = [orange if k in event else blue for k in range(1,len(mass)+1)]
        bar(mass, 'Class  (orange = event)', 'Probability', colors, 1.06)
    elif i in (22, 23):
        xs, mass = (PROB_MEAN if i == 22 else PROB_VAR)[j0]
        mu = fsum(x*w for x, w in zip(xs, mass))
        vals = mass if i == 22 else [w*(x-mu)**2 for x,w in zip(xs,mass)]
        if i == 22:
            ax.vlines(xs, 0, vals, color=teal, linewidth=2)
            ax.axvline(mu, linestyle='--', color=orange, linewidth=1.2)
            ax.scatter(xs, vals, color=teal, s=17, zorder=4)
            ax.set_xlabel('Outcome x  (dash = mean)')
            ax.set_ylabel('Probability')
            ax.set_ylim(-.035,1.06)
            ax.set_xlim(min(xs)-.08*(max(xs)-min(xs) or 1), max(xs)+.08*(max(xs)-min(xs) or 1))
        else:
            pos = bar(vals, 'Outcome x', 'Variance term')
            ax.set_xticks(pos, [str(x) for x in xs])
    elif i == 24:
        scores = PROB_SCORES[j0]
        positions = bar(prob_weights(scores), 'Score, in original order', 'Weight', teal, 1.06)
        ax.set_xticks(positions, [f'{v:g}' for v in scores])
    elif i == 25:
        scores, dest = PROB_MASK[j0]
        probs = prob_weights(scores[:dest]) + [0]*(len(scores)-dest)
        positions = bar(probs, 'Source position', 'Weight', teal, 1.06)
        if dest < len(scores):
            ax.axvspan(dest+.5, len(scores)+.5, color='#F8E2D9', zorder=0)
            for t in positions[dest:]:
                ax.text(t, .48, "hidden", rotation=90, color=orange,
                        ha="center", va="center", fontsize=7)
        ax.set_xlim(.5, len(scores)+.5)
    elif i == 26:
        q,k = PROB_DOT[j0]
        products = [a*b for a,b in zip(q,k)]
        bar(products, 'Coordinate', 'Product', [teal if p>=0 else orange for p in products])
    elif i == 27:
        query, keys, values = PROB_HEAD[j0]
        weights = prob_weights(prob_head_scores(query,keys))
        terms = [w*v for w,v in zip(weights,values)]
        bar(terms, 'Source position', 'Weighted value', [teal if t>=0 else orange for t in terms])
    elif i == 28:
        target, predicted = PROB_CE[j0]
        terms = [-w*log(q) if w else 0.0 for w,q in zip(target,predicted)]
        bar(terms, 'Class position', 'Loss term (nats)')
    else:
        raise ValueError('Expected a topic from 21 through 28')
