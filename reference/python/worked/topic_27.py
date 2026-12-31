"""27   Scaled dot-product attention

General notation
We say “Y equals the row-wise softmax of Q times K transpose divided by the square root of d sub k, all multiplied by V.”

This example
We say “Y sub 1 comma 1 is the softmax of (1 over the square root of 2, 0) dotted with (6, 1). The result is about 4.34881.”

Vaswani et al., Attention Is All You Need (2017), §3.2.1, Eq. (1)
"""

SOURCE = "https://arxiv.org/pdf/1706.03762#page=4"

CARD_NOTATION = (
    r"Y=\mathrm{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V",
    r"Y_{1,1}=\mathrm{softmax}(1/\sqrt{2},0)\cdot(6,1)\approx4.34881",
)


# %% 27.01  A single source
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(2)}{\sqrt{1}}\right)\cdot (7)=7
# We say “Divide the scores (2) by the square root of 1. Take the softmax, then the dot
# product with (7). The output equals 7.”
def example_01():
    """Query [1], key rows [[2]], values [7]. Find one output coordinate. All sources are visible."""
    import math
    q, K, v = [1], [[2]], [7]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# %% 27.02  A zero query
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(0,0)}{\sqrt{1}}\right)\cdot (3,9)=6
# We say “Divide the scores (0, 0) by the square root of 1. Take the softmax, then the dot
# product with (3, 9). The output equals 6.”
def example_02():
    """Query [0], key rows [[2], [-1]], values [3, 9]. Find one output coordinate. All sources are visible."""
    import math
    q, K, v = [0], [[2], [-1]], [3, 9]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# %% 27.03  Favor the second source
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(0,1)}{\sqrt{1}}\right)\cdot (3,9)\approx 7.38635
# We say “Divide the scores (0, 1) by the square root of 1. Take the softmax, then the dot
# product with (3, 9). The output is about 7.38635.”
def example_03():
    """Query [1], key rows [[0], [1]], values [3, 9]. Find one output coordinate. All sources are visible."""
    import math
    q, K, v = [1], [[0], [1]], [3, 9]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# %% 27.04  Reverse the query
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(0,-1)}{\sqrt{1}}\right)\cdot (3,9)\approx 4.61365
# We say “Divide the scores (0, negative 1) by the square root of 1. Take the softmax, then
# the dot product with (3, 9). The output is about 4.61365.”
def example_04():
    """Query [-1], key rows [[0], [1]], values [3, 9]. Find one output coordinate. All sources are visible."""
    import math
    q, K, v = [-1], [[0], [1]], [3, 9]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# %% 27.05  Two keys with equal scores
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(1,1)}{\sqrt{2}}\right)\cdot (-3,5)=1
# We say “Divide the scores (1, 1) by the square root of 2. Take the softmax, then the dot
# product with (negative 3, 5). The output equals 1.”
def example_05():
    """Query [1, 0], key rows [[1, 2], [1, -2]], values [-3, 5]. Find one output coordinate. All sources are visible."""
    import math
    q, K, v = [1, 0], [[1, 2], [1, -2]], [-3, 5]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# %% 27.06  Identical values
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(1,2)}{\sqrt{2}}\right)\cdot (4,4)=4
# We say “Divide the scores (1, 2) by the square root of 2. Take the softmax, then the dot
# product with (4, 4). The output equals 4.”
def example_06():
    """Query [1, 2], key rows [[1, 0], [0, 1]], values [4, 4]. Find one output coordinate. All sources are visible."""
    import math
    q, K, v = [1, 2], [[1, 0], [0, 1]], [4, 4]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# %% 27.07  Repeated outer values
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(0,1,0)}{\sqrt{1}}\right)\cdot (2,8,2)\approx 5.4567
# We say “Divide the scores (0, 1, 0) by the square root of 1. Take the softmax, then the
# dot product with (2, 8, 2). The output is about 5.4567.”
def example_07():
    """Query [1], key rows [[0], [1], [0]], values [2, 8, 2]. Find one output coordinate. All sources are visible."""
    import math
    q, K, v = [1], [[0], [1], [0]], [2, 8, 2]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# %% 27.08  Signed values
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(0,3,-1)}{\sqrt{2}}\right)\cdot (2,-1,5)\approx -0.394176
# We say “Divide the scores (0, 3, negative 1) by the square root of 2. Take the softmax,
# then the dot product with (2, negative 1, 5). The output is about negative 0.394176.”
def example_08():
    """Query [1, 1], key rows [[1, -1], [2, 1], [-1, 0]], values [2, -1, 5]. Find one output coordinate. All sources are visible."""
    import math
    q = [1, 1]
    K = [[1, -1], [2, 1], [-1, 0]]
    v = [2, -1, 5]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# %% 27.09  Large raw scores
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(1000,1001)}{\sqrt{1}}\right)\cdot (1,0)\approx 0.268941
# We say “Divide the scores (1000, 1001) by the square root of 1. Take the softmax, then the
# dot product with (1, 0). The output is about 0.268941.”
def example_09():
    """Query [1], key rows [[1000], [1001]], values [1, 0]. Find one output coordinate. All sources are visible."""
    import math
    q, K, v = [1], [[1000], [1001]], [1, 0]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# %% 27.10  A four-feature query
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(4,2)}{\sqrt{4}}\right)\cdot (6,2)\approx 4.92423
# We say “Divide the scores (4, 2) by the square root of 4. Take the softmax, then the dot
# product with (6, 2). The output is about 4.92423.”
def example_10():
    """Query [1, 0, 1, 0], key rows [[2, 1, 2, 0], [1, 0, 1, 2]], values [6, 2]. Find one output coordinate. All sources are visible."""
    import math
    q = [1, 0, 1, 0]
    K = [[2, 1, 2, 0], [1, 0, 1, 2]]
    v = [6, 2]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# %% 27.11  Local temperature estimate
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(0,2,1)}{\sqrt{1}}\right)\cdot (12,20,16)\approx 18.3008
# We say “Divide the scores (0, 2, 1) by the square root of 1. Take the softmax, then the
# dot product with (12, 20, 16). The output is about 18.3008.”
def example_11():
    """A toy attention head mixes three station temperatures in °C. The keys encode relevance. Query [1], key rows [[0], [2], [1]], values [12, 20, 16]. Find one output coordinate. All sources are visible."""
    import math
    q, K, v = [1], [[0], [2], [1]], [12, 20, 16]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# %% 27.12  Job duration estimate
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(1,0)}{\sqrt{2}}\right)\cdot (8,16)\approx 10.6419
# We say “Divide the scores (1, 0) by the square root of 2. Take the softmax, then the dot
# product with (8, 16). The output is about 10.6419.”
def example_12():
    """Two reference jobs supply execution times in seconds. Use their keys to mix those times. Query [1, 0], key rows [[1, 0], [0, 1]], values [8, 16]. Find one output coordinate. All sources are visible."""
    import math
    q, K, v = [1, 0], [[1, 0], [0, 1]], [8, 16]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# %% 27.13  Delivery estimate
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(-1,0,1)}{\sqrt{1}}\right)\cdot (3,4,9)\approx 7.23617
# We say “Divide the scores (negative 1, 0, 1) by the square root of 1. Take the softmax,
# then the dot product with (3, 4, 9). The output is about 7.23617.”
def example_13():
    """An order model mixes durations in days from three past shipments. Query [1], key rows [[-1], [0], [1]], values [3, 4, 9]. Find one output coordinate. All sources are visible."""
    import math
    q, K, v = [1], [[-1], [0], [1]], [3, 4, 9]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# %% 27.14  Traffic model
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(1,2)}{\sqrt{2}}\right)\cdot (30,45)\approx 40.0464
# We say “Divide the scores (1, 2) by the square root of 2. Take the softmax, then the dot
# product with (30, 45). The output is about 40.0464.”
def example_14():
    """A model uses two historical commute durations in minutes as values. Query [1, 1], key rows [[0, 1], [1, 1]], values [30, 45]. Find one output coordinate. All sources are visible."""
    import math
    q, K, v = [1, 1], [[0, 1], [1, 1]], [30, 45]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# %% 27.15  Document tagging
# General notation  y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}
# We say “y equals the dot product of the softmax weights and v. To get the weights, apply
# softmax to q times K transpose divided by the square root of d sub k.”
# This example      y=\mathrm{softmax}\!\left(\frac{(0,2,0)}{\sqrt{1}}\right)\cdot (1,0,1)\approx 0.213014
# We say “Divide the scores (0, 2, 0) by the square root of 1. Take the softmax, then the
# dot product with (1, 0, 1). The output is about 0.213014.”
def example_15():
    """Three document excerpts carry binary indicators of a topic. Find the weighted share that supports it. Query [2], key rows [[0], [1], [0]], values [1, 0, 1]. Find one output coordinate. All sources are visible."""
    import math
    q, K, v = [2], [[0], [1], [0]], [1, 0, 1]
    dots = [sum(a*b for a, b in zip(q, k)) for k in K]
    s = [a/math.sqrt(len(q)) for a in dots]
    e = [math.exp(a-max(s)) for a in s]
    w = [a/sum(e) for a in e]
    result = sum(a*b for a, b in zip(w, v))
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'A single source',
     'question': 'Query [1], key rows [[2]], values [7]. Find one output coordinate. All sources '
                 'are visible.',
     'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
     'substitution': r"y=\mathrm{softmax}\!\left(\frac{(2)}{\sqrt{1}}\right)\cdot (7)=7",
     'reading': 'Score each key against this query. Sum the weighted values from source one '
                'through source 1.',
     'steps': ['Keep the query fixed. The first dot product is 1 × 2 = 2. The full row of dot '
               'products is [2].',
               'Each key contains one feature. Divide every dot product by the square root of 1. '
               'The scaled scores are about [2].',
               'Subtract the row maximum, 2. Exponentiate each difference. The exponentials add to '
               'about 1.',
               'Divide each exponential by their sum. The source weights are [1]. Keep this order '
               'when matching values.',
               'The first weighted value is 1 × 7, about 7. The plotted contributions are [7]. Add '
               'them to obtain the output.'],
     'answer': 'The output coordinate is approximately 7.',
     'check': 'The weights are nonnegative and sum to one. The output must stay between 7 and 7 '
              'inclusive. Equal values force that exact result.'},
 2: {'title': 'A zero query',
     'question': 'Query [0], key rows [[2], [-1]], values [3, 9]. Find one output coordinate. All '
                 'sources are visible.',
     'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
     'substitution': r"y=\mathrm{softmax}\!\left(\frac{(0,0)}{\sqrt{1}}\right)\cdot (3,9)=6",
     'reading': 'Score each key against this query. Sum the weighted values from source one '
                'through source 2.',
     'steps': ['Keep the query fixed. The first dot product is 0 × 2 = 0. The full row of dot '
               'products is [0, 0].',
               'Each key contains one feature. Divide every dot product by the square root of 1. '
               'The scaled scores are about [0, 0].',
               'Subtract the row maximum, 0. Exponentiate each difference. The exponentials add to '
               'about 2.',
               'Divide each exponential by their sum. The source weights are [0.5, 0.5]. Keep this '
               'order when matching values.',
               'The first weighted value is 0.5 × 3, about 1.5. The plotted contributions are '
               '[1.5, 4.5]. Add them to obtain the output.'],
     'answer': 'The output coordinate is approximately 6.',
     'check': 'The weights are nonnegative and sum to one. The output must stay between 3 and 9 '
              'inclusive.'},
 3: {'title': 'Favor the second source',
     'question': 'Query [1], key rows [[0], [1]], values [3, 9]. Find one output coordinate. All '
                 'sources are visible.',
     'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
     'substitution': r"y=\mathrm{softmax}\!\left(\frac{(0,1)}{\sqrt{1}}\right)\cdot (3,9)\approx 7.38635",
     'reading': 'Score each key against this query. Sum the weighted values from source one '
                'through source 2.',
     'steps': ['Keep the query fixed. The first dot product is 1 × 0 = 0. The full row of dot '
               'products is [0, 1].',
               'Each key contains one feature. Divide every dot product by the square root of 1. '
               'The scaled scores are about [0, 1].',
               'Subtract the row maximum, 1. Exponentiate each difference. The exponentials add to '
               'about 1.36788.',
               'Divide each exponential by their sum. The source weights are [0.268941, 0.731059]. '
               'Keep this order when matching values.',
               'The first weighted value is 0.268941 × 3, about 0.806824. The plotted '
               'contributions are [0.806824, 6.57953]. Add them to obtain the output.'],
     'answer': 'The output coordinate is approximately 7.38635.',
     'check': 'The weights are nonnegative and sum to one. The output must stay between 3 and 9 '
              'inclusive.'},
 4: {'title': 'Reverse the query',
     'question': 'Query [-1], key rows [[0], [1]], values [3, 9]. Find one output coordinate. All '
                 'sources are visible.',
     'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
     'substitution': r"y=\mathrm{softmax}\!\left(\frac{(0,-1)}{\sqrt{1}}\right)\cdot (3,9)\approx 4.61365",
     'reading': 'Score each key against this query. Sum the weighted values from source one '
                'through source 2.',
     'steps': ['Keep the query fixed. The first dot product is (-1) × 0 = 0. The full row of dot '
               'products is [0, -1].',
               'Each key contains one feature. Divide every dot product by the square root of 1. '
               'The scaled scores are about [0, -1].',
               'Subtract the row maximum, 0. Exponentiate each difference. The exponentials add to '
               'about 1.36788.',
               'Divide each exponential by their sum. The source weights are [0.731059, 0.268941]. '
               'Keep this order when matching values.',
               'The first weighted value is 0.731059 × 3, about 2.19318. The plotted contributions '
               'are [2.19318, 2.42047]. Add them to obtain the output.'],
     'answer': 'The output coordinate is approximately 4.61365.',
     'check': 'The weights are nonnegative and sum to one. The output must stay between 3 and 9 '
              'inclusive.'},
 5: {'title': 'Two keys with equal scores',
     'question': 'Query [1, 0], key rows [[1, 2], [1, -2]], values [-3, 5]. Find one output '
                 'coordinate. All sources are visible.',
     'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
     'substitution': r"y=\mathrm{softmax}\!\left(\frac{(1,1)}{\sqrt{2}}\right)\cdot (-3,5)=1",
     'reading': 'Score each key against this query. Sum the weighted values from source one '
                'through source 2.',
     'steps': ['Keep the query fixed. The first dot product is 1 × 1 + 0 × 2 = 1. The full row of '
               'dot products is [1, 1].',
               'Each key contains 2 features. Divide every dot product by the square root of 2. '
               'The scaled scores are about [0.707107, 0.707107].',
               'Subtract the row maximum, 0.707107. Exponentiate each difference. The exponentials '
               'add to about 2.',
               'Divide each exponential by their sum. The source weights are [0.5, 0.5]. Keep this '
               'order when matching values.',
               'The first weighted value is 0.5 × (-3), about -1.5. The plotted contributions are '
               '[-1.5, 2.5]. Add them to obtain the output.'],
     'answer': 'The output coordinate is approximately 1.',
     'check': 'The weights are nonnegative and sum to one. The output must stay between -3 and 5 '
              'inclusive.'},
 6: {'title': 'Identical values',
     'question': 'Query [1, 2], key rows [[1, 0], [0, 1]], values [4, 4]. Find one output '
                 'coordinate. All sources are visible.',
     'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
     'substitution': r"y=\mathrm{softmax}\!\left(\frac{(1,2)}{\sqrt{2}}\right)\cdot (4,4)=4",
     'reading': 'Score each key against this query. Sum the weighted values from source one '
                'through source 2.',
     'steps': ['Keep the query fixed. The first dot product is 1 × 1 + 2 × 0 = 1. The full row of '
               'dot products is [1, 2].',
               'Each key contains 2 features. Divide every dot product by the square root of 2. '
               'The scaled scores are about [0.707107, 1.41421].',
               'Subtract the row maximum, 1.41421. Exponentiate each difference. The exponentials '
               'add to about 1.49307.',
               'Divide each exponential by their sum. The source weights are [0.330238, 0.669762]. '
               'Keep this order when matching values.',
               'The first weighted value is 0.330238 × 4, about 1.32095. The plotted contributions '
               'are [1.32095, 2.67905]. Add them to obtain the output.'],
     'answer': 'The output coordinate is approximately 4.',
     'check': 'The weights are nonnegative and sum to one. The output must stay between 4 and 4 '
              'inclusive. Equal values force that exact result.'},
 7: {'title': 'Repeated outer values',
     'question': 'Query [1], key rows [[0], [1], [0]], values [2, 8, 2]. Find one output '
                 'coordinate. All sources are visible.',
     'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
     'substitution': r"y=\mathrm{softmax}\!\left(\frac{(0,1,0)}{\sqrt{1}}\right)\cdot (2,8,2)\approx 5.4567",
     'reading': 'Score each key against this query. Sum the weighted values from source one '
                'through source 3.',
     'steps': ['Keep the query fixed. The first dot product is 1 × 0 = 0. The full row of dot '
               'products is [0, 1, 0].',
               'Each key contains one feature. Divide every dot product by the square root of 1. '
               'The scaled scores are about [0, 1, 0].',
               'Subtract the row maximum, 1. Exponentiate each difference. The exponentials add to '
               'about 1.73576.',
               'Divide each exponential by their sum. The source weights are [0.211942, 0.576117, '
               '0.211942]. Keep this order when matching values.',
               'The first weighted value is 0.211942 × 2, about 0.423883. The plotted '
               'contributions are [0.423883, 4.60894, 0.423883]. Add them to obtain the output.'],
     'answer': 'The output coordinate is approximately 5.4567.',
     'check': 'The weights are nonnegative and sum to one. The output must stay between 2 and 8 '
              'inclusive.'},
 8: {'title': 'Signed values',
     'question': 'Query [1, 1], key rows [[1, -1], [2, 1], [-1, 0]], values [2, -1, 5]. Find one '
                 'output coordinate. All sources are visible.',
     'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
     'substitution': r"y=\mathrm{softmax}\!\left(\frac{(0,3,-1)}{\sqrt{2}}\right)\cdot (2,-1,5)\approx -0.394176",
     'reading': 'Score each key against this query. Sum the weighted values from source one '
                'through source 3.',
     'steps': ['Keep the query fixed. The first dot product is 1 × 1 + 1 × (-1) = 0. The full row '
               'of dot products is [0, 3, -1].',
               'Each key contains 2 features. Divide every dot product by the square root of 2. '
               'The scaled scores are about [0, 2.12132, -0.707107].',
               'Subtract the row maximum, 2.12132. Exponentiate each difference. The exponentials '
               'add to about 1.17898.',
               'Divide each exponential by their sum. The source weights are [0.101675, 0.848192, '
               '0.050133]. Keep this order when matching values.',
               'The first weighted value is 0.101675 × 2, about 0.203351. The plotted '
               'contributions are [0.203351, -0.848192, 0.250665]. Add them to obtain the output.'],
     'answer': 'The output coordinate is approximately -0.394176.',
     'check': 'The weights are nonnegative and sum to one. The output must stay between -1 and 5 '
              'inclusive.'},
 9: {'title': 'Large raw scores',
     'question': 'Query [1], key rows [[1000], [1001]], values [1, 0]. Find one output coordinate. '
                 'All sources are visible.',
     'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
     'substitution': r"y=\mathrm{softmax}\!\left(\frac{(1000,1001)}{\sqrt{1}}\right)\cdot (1,0)\approx 0.268941",
     'reading': 'Score each key against this query. Sum the weighted values from source one '
                'through source 2.',
     'steps': ['Keep the query fixed. The first dot product is 1 × 1000 = 1000. The full row of '
               'dot products is [1000, 1001].',
               'Each key contains one feature. Divide every dot product by the square root of 1. '
               'The scaled scores are about [1000, 1001].',
               'Subtract the row maximum, 1001. Exponentiate each difference. The exponentials add '
               'to about 1.36788.',
               'Divide each exponential by their sum. The source weights are [0.268941, 0.731059]. '
               'Keep this order when matching values.',
               'The first weighted value is 0.268941 × 1, about 0.268941. The plotted '
               'contributions are [0.268941, 0]. Add them to obtain the output.'],
     'answer': 'The output coordinate is approximately 0.268941.',
     'check': 'The weights are nonnegative and sum to one. The output must stay between 0 and 1 '
              'inclusive.'},
 10: {'title': 'A four-feature query',
      'question': 'Query [1, 0, 1, 0], key rows [[2, 1, 2, 0], [1, 0, 1, 2]], values [6, 2]. Find '
                  'one output coordinate. All sources are visible.',
      'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
      'substitution': r"y=\mathrm{softmax}\!\left(\frac{(4,2)}{\sqrt{4}}\right)\cdot (6,2)\approx 4.92423",
      'reading': 'Score each key against this query. Sum the weighted values from source one '
                 'through source 2.',
      'steps': ['Keep the query fixed. The first dot product is 1 × 2 + 0 × 1 + 1 × 2 + 0 × 0 = 4. '
                'The full row of dot products is [4, 2].',
                'Each key contains 4 features. Divide every dot product by the square root of 4. '
                'The scaled scores are about [2, 1].',
                'Subtract the row maximum, 2. Exponentiate each difference. The exponentials add '
                'to about 1.36788.',
                'Divide each exponential by their sum. The source weights are [0.731059, '
                '0.268941]. Keep this order when matching values.',
                'The first weighted value is 0.731059 × 6, about 4.38635. The plotted '
                'contributions are [4.38635, 0.537883]. Add them to obtain the output.'],
      'answer': 'The output coordinate is approximately 4.92423.',
      'check': 'The weights are nonnegative and sum to one. The output must stay between 2 and 6 '
               'inclusive.'},
 11: {'title': 'Local temperature estimate',
      'question': 'A toy attention head mixes three station temperatures in °C. The keys encode '
                  'relevance. Query [1], key rows [[0], [2], [1]], values [12, 20, 16]. Find one '
                  'output coordinate. All sources are visible.',
      'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
      'substitution': r"y=\mathrm{softmax}\!\left(\frac{(0,2,1)}{\sqrt{1}}\right)\cdot (12,20,16)\approx 18.3008",
      'reading': 'Score each key against this query. Sum the weighted values from source one '
                 'through source 3.',
      'steps': ['Keep the query fixed. The first dot product is 1 × 0 = 0. The full row of dot '
                'products is [0, 2, 1].',
                'Each key contains one feature. Divide every dot product by the square root of 1. '
                'The scaled scores are about [0, 2, 1].',
                'Subtract the row maximum, 2. Exponentiate each difference. The exponentials add '
                'to about 1.50321.',
                'Divide each exponential by their sum. The source weights are [0.0900306, '
                '0.665241, 0.244728]. Keep this order when matching values.',
                'The first weighted value is 0.0900306 × 12, about 1.08037. The plotted '
                'contributions are [1.08037, 13.3048, 3.91566]. Add them to obtain the output.'],
      'answer': 'The output coordinate is approximately 18.3008 °C.',
      'check': 'The weights are nonnegative and sum to one. The output must stay between 12 and 20 '
               'inclusive.'},
 12: {'title': 'Job duration estimate',
      'question': 'Two reference jobs supply execution times in seconds. Use their keys to mix '
                  'those times. Query [1, 0], key rows [[1, 0], [0, 1]], values [8, 16]. Find one '
                  'output coordinate. All sources are visible.',
      'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
      'substitution': r"y=\mathrm{softmax}\!\left(\frac{(1,0)}{\sqrt{2}}\right)\cdot (8,16)\approx 10.6419",
      'reading': 'Score each key against this query. Sum the weighted values from source one '
                 'through source 2.',
      'steps': ['Keep the query fixed. The first dot product is 1 × 1 + 0 × 0 = 1. The full row of '
                'dot products is [1, 0].',
                'Each key contains 2 features. Divide every dot product by the square root of 2. '
                'The scaled scores are about [0.707107, 0].',
                'Subtract the row maximum, 0.707107. Exponentiate each difference. The '
                'exponentials add to about 1.49307.',
                'Divide each exponential by their sum. The source weights are [0.669762, '
                '0.330238]. Keep this order when matching values.',
                'The first weighted value is 0.669762 × 8, about 5.35809. The plotted '
                'contributions are [5.35809, 5.28382]. Add them to obtain the output.'],
      'answer': 'The output coordinate is approximately 10.6419 seconds.',
      'check': 'The weights are nonnegative and sum to one. The output must stay between 8 and 16 '
               'inclusive.'},
 13: {'title': 'Delivery estimate',
      'question': 'An order model mixes durations in days from three past shipments. Query [1], '
                  'key rows [[-1], [0], [1]], values [3, 4, 9]. Find one output coordinate. All '
                  'sources are visible.',
      'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
      'substitution': r"y=\mathrm{softmax}\!\left(\frac{(-1,0,1)}{\sqrt{1}}\right)\cdot (3,4,9)\approx 7.23617",
      'reading': 'Score each key against this query. Sum the weighted values from source one '
                 'through source 3.',
      'steps': ['Keep the query fixed. The first dot product is 1 × (-1) = -1. The full row of dot '
                'products is [-1, 0, 1].',
                'Each key contains one feature. Divide every dot product by the square root of 1. '
                'The scaled scores are about [-1, 0, 1].',
                'Subtract the row maximum, 1. Exponentiate each difference. The exponentials add '
                'to about 1.50321.',
                'Divide each exponential by their sum. The source weights are [0.0900306, '
                '0.244728, 0.665241]. Keep this order when matching values.',
                'The first weighted value is 0.0900306 × 3, about 0.270092. The plotted '
                'contributions are [0.270092, 0.978914, 5.98717]. Add them to obtain the output.'],
      'answer': 'The output coordinate is approximately 7.23617 days.',
      'check': 'The weights are nonnegative and sum to one. The output must stay between 3 and 9 '
               'inclusive.'},
 14: {'title': 'Traffic model',
      'question': 'A model uses two historical commute durations in minutes as values. Query [1, '
                  '1], key rows [[0, 1], [1, 1]], values [30, 45]. Find one output coordinate. All '
                  'sources are visible.',
      'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
      'substitution': r"y=\mathrm{softmax}\!\left(\frac{(1,2)}{\sqrt{2}}\right)\cdot (30,45)\approx 40.0464",
      'reading': 'Score each key against this query. Sum the weighted values from source one '
                 'through source 2.',
      'steps': ['Keep the query fixed. The first dot product is 1 × 0 + 1 × 1 = 1. The full row of '
                'dot products is [1, 2].',
                'Each key contains 2 features. Divide every dot product by the square root of 2. '
                'The scaled scores are about [0.707107, 1.41421].',
                'Subtract the row maximum, 1.41421. Exponentiate each difference. The exponentials '
                'add to about 1.49307.',
                'Divide each exponential by their sum. The source weights are [0.330238, '
                '0.669762]. Keep this order when matching values.',
                'The first weighted value is 0.330238 × 30, about 9.90715. The plotted '
                'contributions are [9.90715, 30.1393]. Add them to obtain the output.'],
      'answer': 'The output coordinate is approximately 40.0464 minutes.',
      'check': 'The weights are nonnegative and sum to one. The output must stay between 30 and 45 '
               'inclusive.'},
 15: {'title': 'Document tagging',
      'question': 'Three document excerpts carry binary indicators of a topic. Find the weighted '
                  'share that supports it. Query [2], key rows [[0], [1], [0]], values [1, 0, 1]. '
                  'Find one output coordinate. All sources are visible.',
      'notation': r"y=\mathrm{softmax}\!\left(\frac{\mathbf{q}K^\top}{\sqrt{d_k}}\right)\cdot\mathbf{v}",
      'substitution': r"y=\mathrm{softmax}\!\left(\frac{(0,2,0)}{\sqrt{1}}\right)\cdot (1,0,1)\approx 0.213014",
      'reading': 'Score each key against this query. Sum the weighted values from source one '
                 'through source 3.',
      'steps': ['Keep the query fixed. The first dot product is 2 × 0 = 0. The full row of dot '
                'products is [0, 2, 0].',
                'Each key contains one feature. Divide every dot product by the square root of 1. '
                'The scaled scores are about [0, 2, 0].',
                'Subtract the row maximum, 2. Exponentiate each difference. The exponentials add '
                'to about 1.27067.',
                'Divide each exponential by their sum. The source weights are [0.106507, 0.786986, '
                '0.106507]. Keep this order when matching values.',
                'The first weighted value is 0.106507 × 1, about 0.106507. The plotted '
                'contributions are [0.106507, 0, 0.106507]. Add them to obtain the output.'],
      'answer': 'The output coordinate is approximately 0.213014 of the weight.',
      'check': 'The weights are nonnegative and sum to one. The output must stay between 0 and 1 '
               'inclusive.'}}
