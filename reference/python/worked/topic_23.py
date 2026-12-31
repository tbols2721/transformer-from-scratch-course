"""23   Variance

General notation
We say “The variance of X is the sum of p sub i times the square of the difference between x sub i and mu.”

This example
We say “The variance equals 0.75 times the square of (0 minus 2) plus 0.25 times the square of (8 minus 2). This gives 12.”

Goodfellow, Bengio & Courville, Deep Learning, §3.8
"""

SOURCE = "https://www.deeplearningbook.org/contents/prob.html"

CARD_NOTATION = (
    r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
    r"\mathrm{Var}(X)=0.75(0-2)^2+0.25(8-2)^2=12",
)


# %% 23.01  No spread
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=1(3-3)^2=0
# We say “The variance is 1 times the square of (3 minus 3). This equals 0.”
def example_01():
    """Use values [3] and matching probabilities [1]. Compute population variance."""
    xs, p = [3], [1]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# %% 23.02  A fair binary outcome
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=0.5(0-0.5)^2+0.5(1-0.5)^2=0.25
# We say “The variance is 0.5 times the square of (0 minus 0.5) plus 0.5 times the square of
# (1 minus 0.5). This equals 0.25.”
def example_02():
    """Use values [0, 1] and matching probabilities [0.5, 0.5]. Compute population variance."""
    xs, p = [0, 1], [0.5, 0.5]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# %% 23.03  A skewed binary outcome
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=0.9(0-0.1)^2+0.1(1-0.1)^2=0.09
# We say “The variance is 0.9 times the square of (0 minus 0.1) plus 0.1 times the square of
# (1 minus 0.1). This equals 0.09.”
def example_03():
    """Use values [0, 1] and matching probabilities [0.9, 0.1]. Compute population variance."""
    xs, p = [0, 1], [0.9, 0.1]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# %% 23.04  Two equal deviations
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=0.5(-2-0)^2+0.5(2-0)^2=4
# We say “The variance is 0.5 times the square of (negative 2 minus 0) plus 0.5 times the
# square of (2 minus 0). This equals 4.”
def example_04():
    """Use values [-2, 2] and matching probabilities [0.5, 0.5]. Compute population variance."""
    xs, p = [-2, 2], [0.5, 0.5]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# %% 23.05  A shift by ten
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=0.5(8-10)^2+0.5(12-10)^2=4
# We say “The variance is 0.5 times the square of (8 minus 10) plus 0.5 times the square of
# (12 minus 10). This equals 4.”
def example_05():
    """Use values [8, 12] and matching probabilities [0.5, 0.5]. Compute population variance."""
    xs, p = [8, 12], [0.5, 0.5]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# %% 23.06  Double the scale
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=0.5(-4-0)^2+0.5(4-0)^2=16
# We say “The variance is 0.5 times the square of (negative 4 minus 0) plus 0.5 times the
# square of (4 minus 0). This equals 16.”
def example_06():
    """Use values [-4, 4] and matching probabilities [0.5, 0.5]. Compute population variance."""
    xs, p = [-4, 4], [0.5, 0.5]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# %% 23.07  Mass at the center
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=0.25(-1-0)^2+0.5(0-0)^2+0.25(1-0)^2=0.5
# We say “The variance is 0.25 times the square of (negative 1 minus 0) plus 0.5 times the
# square of (0 minus 0) plus 0.25 times the square of (1 minus 0). This equals 0.5.”
def example_07():
    """Use values [-1, 0, 1] and matching probabilities [0.25, 0.5, 0.25]. Compute population variance."""
    xs, p = [-1, 0, 1], [0.25, 0.5, 0.25]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# %% 23.08  Asymmetric spread
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=0.6(1-1.5)^2+0.3(2-1.5)^2+0.1(3-1.5)^2=0.45
# We say “The variance is 0.6 times the square of (1 minus 1.5) plus 0.3 times the square of
# (2 minus 1.5) plus 0.1 times the square of (3 minus 1.5). This equals 0.45.”
def example_08():
    """Use values [1, 2, 3] and matching probabilities [0.6, 0.3, 0.1]. Compute population variance."""
    xs, p = [1, 2, 3], [0.6, 0.3, 0.1]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# %% 23.09  A zero-weight extreme
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=0.25(0-7.5)^2+0.75(10-7.5)^2+0(100-7.5)^2=18.75
# We say “The variance is 0.25 times the square of (0 minus 7.5) plus 0.75 times the square
# of (10 minus 7.5) plus 0 times the square of (100 minus 7.5). This equals 18.75.”
def example_09():
    """Use values [0, 10, 100] and matching probabilities [0.25, 0.75, 0]. Compute population variance."""
    xs, p = [0, 10, 100], [0.25, 0.75, 0]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# %% 23.10  A rare large deviation
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=0.99(0-0.2)^2+0.01(20-0.2)^2=3.96
# We say “The variance is 0.99 times the square of (0 minus 0.2) plus 0.01 times the square
# of (20 minus 0.2). This equals 3.96.”
def example_10():
    """Use values [0, 20] and matching probabilities [0.99, 0.01]. Compute population variance."""
    xs, p = [0, 20], [0.99, 0.01]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# %% 23.11  Wait-time variation
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=0.75(3-4)^2+0.25(7-4)^2=3
# We say “The variance is 0.75 times the square of (3 minus 4) plus 0.25 times the square of
# (7 minus 4). This equals 3.”
def example_11():
    """A queue has two modeled wait times. Measure how much the waits vary. Use values [3, 7] and matching probabilities [0.75, 0.25]. Compute population variance."""
    xs, p = [3, 7], [0.75, 0.25]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# %% 23.12  Packet-size variation
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=0.1(90-100)^2+0.8(100-100)^2+0.1(110-100)^2=20
# We say “The variance is 0.1 times the square of (90 minus 100) plus 0.8 times the square
# of (100 minus 100) plus 0.1 times the square of (110 minus 100). This equals 20.”
def example_12():
    """Three packet sizes occur in a test stream. Compute their population variance. Use values [90, 100, 110] and matching probabilities [0.1, 0.8, 0.1]. Compute population variance."""
    xs, p = [90, 100, 110], [0.1, 0.8, 0.1]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# %% 23.13  Calibration error
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=0.2(-1-0)^2+0.7(0-0)^2+0.1(2-0)^2=0.6
# We say “The variance is 0.2 times the square of (negative 1 minus 0) plus 0.7 times the
# square of (0 minus 0) plus 0.1 times the square of (2 minus 0). This equals 0.6.”
def example_13():
    """A gauge has three possible signed offsets from its reference value. Use values [-1, 0, 2] and matching probabilities [0.2, 0.7, 0.1]. Compute population variance."""
    xs, p = [-1, 0, 2], [0.2, 0.7, 0.1]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# %% 23.14  Delivery variation
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=0.5(1-3)^2+0.5(5-3)^2=4
# We say “The variance is 0.5 times the square of (1 minus 3) plus 0.5 times the square of
# (5 minus 3). This equals 4.”
def example_14():
    """Two routes give equally likely delivery durations. Compare spread to the mean. Use values [1, 5] and matching probabilities [0.5, 0.5]. Compute population variance."""
    xs, p = [1, 5], [0.5, 0.5]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# %% 23.15  Processing time
# General notation  \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum from i equals 1 through n of p sub i times the square
# of the difference between x sub i and mu.”
# This example      \mathrm{Var}(X)=0.5(10-12)^2+0.25(12-12)^2+0.25(16-12)^2=6
# We say “The variance is 0.5 times the square of (10 minus 12) plus 0.25 times the square
# of (12 minus 12) plus 0.25 times the square of (16 minus 12). This equals 6.”
def example_15():
    """A job has three durations depending on input size. Use values [10, 12, 16] and matching probabilities [0.5, 0.25, 0.25]. Compute population variance."""
    xs, p = [10, 12, 16], [0.5, 0.25, 0.25]
    mu = sum(w*x for x, w in zip(xs, p))
    result = sum(w*(x-mu)**2 for x, w in zip(xs, p))
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'No spread',
     'question': 'Use values [3] and matching probabilities [1]. Compute population variance.',
     'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
     'substitution': r"\mathrm{Var}(X)=1(3-3)^2=0",
     'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 3.',
     'steps': ['Find the center first. Multiply each value by its probability. Adding [3] gives a '
               'mean of 3.',
               'Subtract 3 from each value. For example, 3 − 3 = 0. The offsets are [0].',
               'Square each offset separately. This gives [0]. Squaring the sum instead would '
               'permit cancellation before squaring.',
               'Multiply the squares by their original probabilities. The plotted terms are [0]. '
               'Add them to get 0.',
               'Every draw lands at the mean. Taking the square root restores the original units.'],
     'answer': 'Variance is 0. Standard deviation is about 0.',
     'check': 'The mean of the squared values is 9. Subtract the squared mean, 9, to get 0 again.'},
 2: {'title': 'A fair binary outcome',
     'question': 'Use values [0, 1] and matching probabilities [0.5, 0.5]. Compute population '
                 'variance.',
     'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
     'substitution': r"\mathrm{Var}(X)=0.5(0-0.5)^2+0.5(1-0.5)^2=0.25",
     'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 0.5.',
     'steps': ['Find the center first. Multiply each value by its probability. Adding [0, 0.5] '
               'gives a mean of 0.5.',
               'Subtract 0.5 from each value. For example, 0 − 0.5 = -0.5. The offsets are [-0.5, '
               '0.5].',
               'Square each offset separately. This gives [0.25, 0.25]. Squaring the sum instead '
               'would permit cancellation before squaring.',
               'Multiply the squares by their original probabilities. The plotted terms are '
               '[0.125, 0.125]. Add them to get 0.25.',
               'Both outcomes are equally far from the mean. Taking the square root restores the '
               'original units.'],
     'answer': 'Variance is 0.25. Standard deviation is about 0.5.',
     'check': 'The mean of the squared values is 0.5. Subtract the squared mean, 0.25, to get 0.25 '
              'again.'},
 3: {'title': 'A skewed binary outcome',
     'question': 'Use values [0, 1] and matching probabilities [0.9, 0.1]. Compute population '
                 'variance.',
     'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
     'substitution': r"\mathrm{Var}(X)=0.9(0-0.1)^2+0.1(1-0.1)^2=0.09",
     'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 0.1.',
     'steps': ['Find the center first. Multiply each value by its probability. Adding [0, 0.1] '
               'gives a mean of 0.1.',
               'Subtract 0.1 from each value. For example, 0 − 0.1 = -0.1. The offsets are [-0.1, '
               '0.9].',
               'Square each offset separately. This gives [0.01, 0.81]. Squaring the sum instead '
               'would permit cancellation before squaring.',
               'Multiply the squares by their original probabilities. The plotted terms are '
               '[0.009, 0.081]. Add them to get 0.09.',
               'The rarer outcome has the larger deviation. Taking the square root restores the '
               'original units.'],
     'answer': 'Variance is 0.09. Standard deviation is about 0.3.',
     'check': 'The mean of the squared values is 0.1. Subtract the squared mean, 0.01, to get 0.09 '
              'again.'},
 4: {'title': 'Two equal deviations',
     'question': 'Use values [-2, 2] and matching probabilities [0.5, 0.5]. Compute population '
                 'variance.',
     'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
     'substitution': r"\mathrm{Var}(X)=0.5(-2-0)^2+0.5(2-0)^2=4",
     'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 0.',
     'steps': ['Find the center first. Multiply each value by its probability. Adding [-1, 1] '
               'gives a mean of 0.',
               'Subtract 0 from each value. For example, -2 − 0 = -2. The offsets are [-2, 2].',
               'Square each offset separately. This gives [4, 4]. Squaring the sum instead would '
               'permit cancellation before squaring.',
               'Multiply the squares by their original probabilities. The plotted terms are [2, '
               '2]. Add them to get 4.',
               'Squaring removes the sign but preserves the magnitude of the discrepancy. Taking '
               'the square root restores the original units.'],
     'answer': 'Variance is 4. Standard deviation is about 2.',
     'check': 'The mean of the squared values is 4. Subtract the squared mean, 0, to get 4 again.'},
 5: {'title': 'A shift by ten',
     'question': 'Use values [8, 12] and matching probabilities [0.5, 0.5]. Compute population '
                 'variance.',
     'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
     'substitution': r"\mathrm{Var}(X)=0.5(8-10)^2+0.5(12-10)^2=4",
     'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 10.',
     'steps': ['Find the center first. Multiply each value by its probability. Adding [4, 6] gives '
               'a mean of 10.',
               'Subtract 10 from each value. For example, 8 − 10 = -2. The offsets are [-2, 2].',
               'Square each offset separately. This gives [4, 4]. Squaring the sum instead would '
               'permit cancellation before squaring.',
               'Multiply the squares by their original probabilities. The plotted terms are [2, '
               '2]. Add them to get 4.',
               'Compare case 4. Adding ten changed the mean only. Taking the square root restores '
               'the original units.'],
     'answer': 'Variance is 4. Standard deviation is about 2.',
     'check': 'The mean of the squared values is 104. Subtract the squared mean, 100, to get 4 '
              'again.'},
 6: {'title': 'Double the scale',
     'question': 'Use values [-4, 4] and matching probabilities [0.5, 0.5]. Compute population '
                 'variance.',
     'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
     'substitution': r"\mathrm{Var}(X)=0.5(-4-0)^2+0.5(4-0)^2=16",
     'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 0.',
     'steps': ['Find the center first. Multiply each value by its probability. Adding [-2, 2] '
               'gives a mean of 0.',
               'Subtract 0 from each value. For example, -4 − 0 = -4. The offsets are [-4, 4].',
               'Square each offset separately. This gives [16, 16]. Squaring the sum instead would '
               'permit cancellation before squaring.',
               'Multiply the squares by their original probabilities. The plotted terms are [8, '
               '8]. Add them to get 16.',
               'Compare case 4. Doubling every deviation multiplies variance by four. Taking the '
               'square root restores the original units.'],
     'answer': 'Variance is 16. Standard deviation is about 4.',
     'check': 'The mean of the squared values is 16. Subtract the squared mean, 0, to get 16 '
              'again.'},
 7: {'title': 'Mass at the center',
     'question': 'Use values [-1, 0, 1] and matching probabilities [0.25, 0.5, 0.25]. Compute '
                 'population variance.',
     'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
     'substitution': r"\mathrm{Var}(X)=0.25(-1-0)^2+0.5(0-0)^2+0.25(1-0)^2=0.5",
     'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 0.',
     'steps': ['Find the center first. Multiply each value by its probability. Adding [-0.25, 0, '
               '0.25] gives a mean of 0.',
               'Subtract 0 from each value. For example, -1 − 0 = -1. The offsets are [-1, 0, 1].',
               'Square each offset separately. This gives [1, 0, 1]. Squaring the sum instead '
               'would permit cancellation before squaring.',
               'Multiply the squares by their original probabilities. The plotted terms are [0.25, '
               '0, 0.25]. Add them to get 0.5.',
               'The central outcome contributes zero. Taking the square root restores the original '
               'units.'],
     'answer': 'Variance is 0.5. Standard deviation is about 0.707107.',
     'check': 'The mean of the squared values is 0.5. Subtract the squared mean, 0, to get 0.5 '
              'again.'},
 8: {'title': 'Asymmetric spread',
     'question': 'Use values [1, 2, 3] and matching probabilities [0.6, 0.3, 0.1]. Compute '
                 'population variance.',
     'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
     'substitution': r"\mathrm{Var}(X)=0.6(1-1.5)^2+0.3(2-1.5)^2+0.1(3-1.5)^2=0.45",
     'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 1.5.',
     'steps': ['Find the center first. Multiply each value by its probability. Adding [0.6, 0.6, '
               '0.3] gives a mean of 1.5.',
               'Subtract 1.5 from each value. For example, 1 − 1.5 = -0.5. The offsets are [-0.5, '
               '0.5, 1.5].',
               'Square each offset separately. This gives [0.25, 0.25, 2.25]. Squaring the sum '
               'instead would permit cancellation before squaring.',
               'Multiply the squares by their original probabilities. The plotted terms are [0.15, '
               '0.075, 0.225]. Add them to get 0.45.',
               'The largest probability need not yield the largest term. Taking the square root '
               'restores the original units.'],
     'answer': 'Variance is 0.45. Standard deviation is about 0.67082.',
     'check': 'The mean of the squared values is 2.7. Subtract the squared mean, 2.25, to get 0.45 '
              'again.'},
 9: {'title': 'A zero-weight extreme',
     'question': 'Use values [0, 10, 100] and matching probabilities [0.25, 0.75, 0]. Compute '
                 'population variance.',
     'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
     'substitution': r"\mathrm{Var}(X)=0.25(0-7.5)^2+0.75(10-7.5)^2+0(100-7.5)^2=18.75",
     'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 7.5.',
     'steps': ['Find the center first. Multiply each value by its probability. Adding [0, 7.5, 0] '
               'gives a mean of 7.5.',
               'Subtract 7.5 from each value. For example, 0 − 7.5 = -7.5. The offsets are [-7.5, '
               '2.5, 92.5].',
               'Square each offset separately. This gives [56.25, 6.25, 8556.25]. Squaring the sum '
               'instead would permit cancellation before squaring.',
               'Multiply the squares by their original probabilities. The plotted terms are '
               '[14.0625, 4.6875, 0]. Add them to get 18.75.',
               'A large deviation with no mass contributes zero. Taking the square root restores '
               'the original units.'],
     'answer': 'Variance is 18.75. Standard deviation is about 4.33013.',
     'check': 'The mean of the squared values is 75. Subtract the squared mean, 56.25, to get '
              '18.75 again.'},
 10: {'title': 'A rare large deviation',
      'question': 'Use values [0, 20] and matching probabilities [0.99, 0.01]. Compute population '
                  'variance.',
      'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
      'substitution': r"\mathrm{Var}(X)=0.99(0-0.2)^2+0.01(20-0.2)^2=3.96",
      'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 0.2.',
      'steps': ['Find the center first. Multiply each value by its probability. Adding [0, 0.2] '
                'gives a mean of 0.2.',
                'Subtract 0.2 from each value. For example, 0 − 0.2 = -0.2. The offsets are [-0.2, '
                '19.8].',
                'Square each offset separately. This gives [0.04, 392.04]. Squaring the sum '
                'instead would permit cancellation before squaring.',
                'Multiply the squares by their original probabilities. The plotted terms are '
                '[0.0396, 3.9204]. Add them to get 3.96.',
                'The 1% tail supplies most of the variance. Taking the square root restores the '
                'original units.'],
      'answer': 'Variance is 3.96. Standard deviation is about 1.98997.',
      'check': 'The mean of the squared values is 4. Subtract the squared mean, 0.04, to get 3.96 '
               'again.'},
 11: {'title': 'Wait-time variation',
      'question': 'A queue has two modeled wait times. Measure how much the waits vary. Use values '
                  '[3, 7] and matching probabilities [0.75, 0.25]. Compute population variance.',
      'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
      'substitution': r"\mathrm{Var}(X)=0.75(3-4)^2+0.25(7-4)^2=3",
      'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 4.',
      'steps': ['Find the center first. Multiply each value by its probability. Adding [2.25, '
                '1.75] gives a mean of 4 minutes.',
                'Subtract 4 from each value. For example, 3 − 4 = -1. The offsets are [-1, 3].',
                'Square each offset separately. This gives [1, 9]. Squaring the sum instead would '
                'permit cancellation before squaring.',
                'Multiply the squares by their original probabilities. The plotted terms are '
                '[0.75, 2.25]. Add them to get 3.',
                'The longer wait supplies the larger weighted square. Taking the square root '
                'restores the original units.'],
      'answer': 'Variance is 3 in squared minutes. Standard deviation is about 1.73205 minutes.',
      'check': 'The mean of the squared values is 19. Subtract the squared mean, 16, to get 3 '
               'again.'},
 12: {'title': 'Packet-size variation',
      'question': 'Three packet sizes occur in a test stream. Compute their population variance. '
                  'Use values [90, 100, 110] and matching probabilities [0.1, 0.8, 0.1]. Compute '
                  'population variance.',
      'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
      'substitution': r"\mathrm{Var}(X)=0.1(90-100)^2+0.8(100-100)^2+0.1(110-100)^2=20",
      'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 100.',
      'steps': ['Find the center first. Multiply each value by its probability. Adding [9, 80, 11] '
                'gives a mean of 100 bytes.',
                'Subtract 100 from each value. For example, 90 − 100 = -10. The offsets are [-10, '
                '0, 10].',
                'Square each offset separately. This gives [100, 0, 100]. Squaring the sum instead '
                'would permit cancellation before squaring.',
                'Multiply the squares by their original probabilities. The plotted terms are [10, '
                '0, 10]. Add them to get 20.',
                'Symmetric tails make identical contributions. Taking the square root restores the '
                'original units.'],
      'answer': 'Variance is 20 in squared bytes. Standard deviation is about 4.47214 bytes.',
      'check': 'The mean of the squared values is 10020. Subtract the squared mean, 10000, to get '
               '20 again.'},
 13: {'title': 'Calibration error',
      'question': 'A gauge has three possible signed offsets from its reference value. Use values '
                  '[-1, 0, 2] and matching probabilities [0.2, 0.7, 0.1]. Compute population '
                  'variance.',
      'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
      'substitution': r"\mathrm{Var}(X)=0.2(-1-0)^2+0.7(0-0)^2+0.1(2-0)^2=0.6",
      'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 0.',
      'steps': ['Find the center first. Multiply each value by its probability. Adding [-0.2, 0, '
                '0.2] gives a mean of 0 mm.',
                'Subtract 0 from each value. For example, -1 − 0 = -1. The offsets are [-1, 0, 2].',
                'Square each offset separately. This gives [1, 0, 4]. Squaring the sum instead '
                'would permit cancellation before squaring.',
                'Multiply the squares by their original probabilities. The plotted terms are [0.2, '
                '0, 0.4]. Add them to get 0.6.',
                'The positive offset has twice the magnitude of the negative offset. Taking the '
                'square root restores the original units.'],
      'answer': 'Variance is 0.6 in squared mm. Standard deviation is about 0.774597 mm.',
      'check': 'The mean of the squared values is 0.6. Subtract the squared mean, 0, to get 0.6 '
               'again.'},
 14: {'title': 'Delivery variation',
      'question': 'Two routes give equally likely delivery durations. Compare spread to the mean. '
                  'Use values [1, 5] and matching probabilities [0.5, 0.5]. Compute population '
                  'variance.',
      'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
      'substitution': r"\mathrm{Var}(X)=0.5(1-3)^2+0.5(5-3)^2=4",
      'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 3.',
      'steps': ['Find the center first. Multiply each value by its probability. Adding [0.5, 2.5] '
                'gives a mean of 3 days.',
                'Subtract 3 from each value. For example, 1 − 3 = -2. The offsets are [-2, 2].',
                'Square each offset separately. This gives [4, 4]. Squaring the sum instead would '
                'permit cancellation before squaring.',
                'Multiply the squares by their original probabilities. The plotted terms are [2, '
                '2]. Add them to get 4.',
                'Neither route has the mean duration. Taking the square root restores the original '
                'units.'],
      'answer': 'Variance is 4 in squared days. Standard deviation is about 2 days.',
      'check': 'The mean of the squared values is 13. Subtract the squared mean, 9, to get 4 '
               'again.'},
 15: {'title': 'Processing time',
      'question': 'A job has three durations depending on input size. Use values [10, 12, 16] and '
                  'matching probabilities [0.5, 0.25, 0.25]. Compute population variance.',
      'notation': r"\mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2",
      'substitution': r"\mathrm{Var}(X)=0.5(10-12)^2+0.25(12-12)^2+0.25(16-12)^2=6",
      'reading': 'Variance is the weighted mean of squared distances from mu, where mu equals 12.',
      'steps': ['Find the center first. Multiply each value by its probability. Adding [5, 3, 4] '
                'gives a mean of 12 seconds.',
                'Subtract 12 from each value. For example, 10 − 12 = -2. The offsets are [-2, 0, '
                '4].',
                'Square each offset separately. This gives [4, 0, 16]. Squaring the sum instead '
                'would permit cancellation before squaring.',
                'Multiply the squares by their original probabilities. The plotted terms are [2, '
                '0, 4]. Add them to get 6.',
                'The slowest duration has the largest weighted square. Taking the square root '
                'restores the original units.'],
      'answer': 'Variance is 6 in squared seconds. Standard deviation is about 2.44949 seconds.',
      'check': 'The mean of the squared values is 150. Subtract the squared mean, 144, to get 6 '
               'again.'}}
