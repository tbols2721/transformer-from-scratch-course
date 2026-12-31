"""24   Stable softmax

General notation
We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of those exponentials over all classes. Here m is the largest score.”

This example
We say “The maximum is 1001. Divide the vector (e to the negative 1, 1, e to the negative 1) by 1 plus twice e to the negative 1.”

Goodfellow, Bengio & Courville, Deep Learning, §4.1
"""

SOURCE = "https://www.deeplearningbook.org/contents/numerical.html"

CARD_NOTATION = (
    r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
    r"m=1001,\quad \mathbf{p}=(e^{-1},1,e^{-1})/(1+2e^{-1})",
)


# %% 24.01  Two equal scores
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=2,\quad \mathbf{p}=\frac{(e^{0},e^{0})}{e^{0}+e^{0}}
# We say “The maximum is 2. Raise e to each of the powers 0, 0. Divide each exponential by
# the sum of all of them to get the probability vector.”
def example_01():
    """Apply softmax to [2, 2]."""
    import math
    z = [2, 2]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# %% 24.02  Increase the second score
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=1,\quad \mathbf{p}=\frac{(e^{-1},e^{0})}{e^{-1}+e^{0}}
# We say “The maximum is 1. Raise e to each of the powers negative 1, 0. Divide each
# exponential by the sum of all of them to get the probability vector.”
def example_02():
    """Apply softmax to [0, 1]."""
    import math
    z = [0, 1]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# %% 24.03  A large positive shift
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=1001,\quad \mathbf{p}=\frac{(e^{-1},e^{0})}{e^{-1}+e^{0}}
# We say “The maximum is 1001. Raise e to each of the powers negative 1, 0. Divide each
# exponential by the sum of all of them to get the probability vector.”
def example_03():
    """Apply softmax to [1000, 1001]."""
    import math
    z = [1000, 1001]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# %% 24.04  A large negative shift
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=-999,\quad \mathbf{p}=\frac{(e^{-1},e^{0})}{e^{-1}+e^{0}}
# We say “The maximum is negative 999. Raise e to each of the powers negative 1, 0. Divide
# each exponential by the sum of all of them to get the probability vector.”
def example_04():
    """Apply softmax to [-1000, -999]."""
    import math
    z = [-1000, -999]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# %% 24.05  Mixed signs
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=3,\quad \mathbf{p}=\frac{(e^{0},e^{-3},e^{-6})}{e^{0}+e^{-3}+e^{-6}}
# We say “The maximum is 3. Raise e to each of the powers 0, negative 3, negative 6. Divide
# each exponential by the sum of all of them to get the probability vector.”
def example_05():
    """Apply softmax to [3, 0, -3]."""
    import math
    z = [3, 0, -3]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# %% 24.06  A tie for first
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=1,\quad \mathbf{p}=\frac{(e^{0},e^{-3},e^{0})}{e^{0}+e^{-3}+e^{0}}
# We say “The maximum is 1. Raise e to each of the powers 0, negative 3, 0. Divide each
# exponential by the sum of all of them to get the probability vector.”
def example_06():
    """Apply softmax to [1, -2, 1]."""
    import math
    z = [1, -2, 1]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# %% 24.07  One available class
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=4,\quad \mathbf{p}=\frac{(e^{0})}{e^{0}}
# We say “The maximum is 4. Raise e to each of the powers 0. Divide each exponential by the
# sum of all of them to get the probability vector.”
def example_07():
    """Apply softmax to [4]."""
    import math
    z = [4]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# %% 24.08  A near tie
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=0.2,\quad \mathbf{p}=\frac{(e^{-0.2},e^{-0.1},e^{0})}{e^{-0.2}+e^{-0.1}+e^{0}}
# We say “The maximum is 0.2. Raise e to each of the powers negative 0.2, negative 0.1, 0.
# Divide each exponential by the sum of all of them to get the probability vector.”
def example_08():
    """Apply softmax to [0, 0.1, 0.2]."""
    import math
    z = [0, 0.1, 0.2]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# %% 24.09  One dominant score
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=4,\quad \mathbf{p}=\frac{(e^{-8},e^{-4},e^{0})}{e^{-8}+e^{-4}+e^{0}}
# We say “The maximum is 4. Raise e to each of the powers negative 8, negative 4, 0. Divide
# each exponential by the sum of all of them to get the probability vector.”
def example_09():
    """Apply softmax to [-4, 0, 4]."""
    import math
    z = [-4, 0, 4]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# %% 24.10  Four descending scores
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=2,\quad \mathbf{p}=\frac{(e^{0},e^{-1},e^{-2},e^{-3})}{e^{0}+e^{-1}+e^{-2}+e^{-3}}
# We say “The maximum is 2. Raise e to each of the powers 0, negative 1, negative 2,
# negative 3. Divide each exponential by the sum of all of them to get the probability
# vector.”
def example_10():
    """Apply softmax to [2, 1, 0, -1]."""
    import math
    z = [2, 1, 0, -1]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# %% 24.11  Ranking files
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=5,\quad \mathbf{p}=\frac{(e^{0},e^{-2},e^{-1})}{e^{0}+e^{-2}+e^{-1}}
# We say “The maximum is 5. Raise e to each of the powers 0, negative 2, negative 1. Divide
# each exponential by the sum of all of them to get the probability vector.”
def example_11():
    """A toy search engine scores files A, B and C. Convert the scores into sampling weights. Apply softmax to [5, 3, 4]."""
    import math
    z = [5, 3, 4]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# %% 24.12  Word candidates
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=1,\quad \mathbf{p}=\frac{(e^{-2},e^{0},e^{-1})}{e^{-2}+e^{0}+e^{-1}}
# We say “The maximum is 1. Raise e to each of the powers negative 2, 0, negative 1. Divide
# each exponential by the sum of all of them to get the probability vector.”
def example_12():
    """A decoder scores three candidate words. Find their relative mass before sampling. Apply softmax to [-1, 1, 0]."""
    import math
    z = [-1, 1, 0]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# %% 24.13  Choosing a route
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=2,\quad \mathbf{p}=\frac{(e^{-2},e^{0})}{e^{-2}+e^{0}}
# We say “The maximum is 2. Raise e to each of the powers negative 2, 0. Divide each
# exponential by the sum of all of them to get the probability vector.”
def example_13():
    """A simulation assigns scores to two routes. Convert the scores to random-selection weights. Apply softmax to [0, 2]."""
    import math
    z = [0, 2]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# %% 24.14  Three similar photos
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=2.2,\quad \mathbf{p}=\frac{(e^{0},e^{-0.2},e^{-0.4})}{e^{0}+e^{-0.2}+e^{-0.4}}
# We say “The maximum is 2.2. Raise e to each of the powers 0, negative 0.2, negative 0.4.
# Divide each exponential by the sum of all of them to get the probability vector.”
def example_14():
    """A mock classifier scores three candidate image labels. Find the probability vector. Apply softmax to [2.2, 2, 1.8]."""
    import math
    z = [2.2, 2, 1.8]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# %% 24.15  Balancing queues
# General notation  p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by the sum of
# those exponentials over all classes. Here m is the largest score.”
# This example      m=51,\quad \mathbf{p}=\frac{(e^{-1},e^{0},e^{-2})}{e^{-1}+e^{0}+e^{-2}}
# We say “The maximum is 51. Raise e to each of the powers negative 1, 0, negative 2. Divide
# each exponential by the sum of all of them to get the probability vector.”
def example_15():
    """A scheduling model scores three queues. Use softmax to allocate a unit of weight. Apply softmax to [50, 51, 49]."""
    import math
    z = [50, 51, 49]
    m = max(z)
    e = [math.exp(x-m) for x in z]
    total = sum(e)
    result = [x/total for x in e]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Two equal scores',
     'question': 'Apply softmax to [2, 2].',
     'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
     'substitution': r"m=2,\quad \mathbf{p}=\frac{(e^{0},e^{0})}{e^{0}+e^{0}}",
     'reading': 'Subtract 2 from each score, exponentiate each difference, then divide each '
                'exponential by their sum.',
     'steps': ['The largest score is 2. Subtracting it from every score rescales every exponential '
               'by the same factor, which cancels in the ratio.',
               'The first shifted score is 2 − 2 = 0. The whole shifted row is [0, 0].',
               'Apply the exponential to each entry. Rounded values are [1, 1]. A shifted score of '
               'zero gives exactly one.',
               'Add the exponentials to get about 2. Divide the first term by this total to get '
               '0.5. Repeat with the same denominator.',
               'Plot one bar for each original score, in order. The equal inputs must receive '
               'equal shares.'],
     'answer': 'The weights are approximately [0.5, 0.5]. Their unrounded sum is one.',
     'check': 'The first-to-last weight ratio is about 1. It equals exp(0), using the score gap.'},
 2: {'title': 'Increase the second score',
     'question': 'Apply softmax to [0, 1].',
     'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
     'substitution': r"m=1,\quad \mathbf{p}=\frac{(e^{-1},e^{0})}{e^{-1}+e^{0}}",
     'reading': 'Subtract 1 from each score, exponentiate each difference, then divide each '
                'exponential by their sum.',
     'steps': ['The largest score is 1. Subtracting it from every score rescales every exponential '
               'by the same factor, which cancels in the ratio.',
               'The first shifted score is 0 − 1 = -1. The whole shifted row is [-1, 0].',
               'Apply the exponential to each entry. Rounded values are [0.367879, 1]. A shifted '
               'score of zero gives exactly one.',
               'Add the exponentials to get about 1.36788. Divide the first term by this total to '
               'get 0.268941. Repeat with the same denominator.',
               'Plot one bar for each original score, in order. The second score is larger by '
               'one.'],
     'answer': 'The weights are approximately [0.268941, 0.731059]. Their unrounded sum is one.',
     'check': 'The first-to-last weight ratio is about 0.367879. It equals exp(-1), using the '
              'score gap.'},
 3: {'title': 'A large positive shift',
     'question': 'Apply softmax to [1000, 1001].',
     'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
     'substitution': r"m=1001,\quad \mathbf{p}=\frac{(e^{-1},e^{0})}{e^{-1}+e^{0}}",
     'reading': 'Subtract 1001 from each score, exponentiate each difference, then divide each '
                'exponential by their sum.',
     'steps': ['The largest score is 1001. Subtracting it from every score rescales every '
               'exponential by the same factor, which cancels in the ratio.',
               'The first shifted score is 1000 − 1001 = -1. The whole shifted row is [-1, 0].',
               'Apply the exponential to each entry. Rounded values are [0.367879, 1]. A shifted '
               'score of zero gives exactly one.',
               'Add the exponentials to get about 1.36788. Divide the first term by this total to '
               'get 0.268941. Repeat with the same denominator.',
               'Plot one bar for each original score, in order. Directly taking exp(1001) can '
               'overflow. Compare case 2.'],
     'answer': 'The weights are approximately [0.268941, 0.731059]. Their unrounded sum is one.',
     'check': 'The first-to-last weight ratio is about 0.367879. It equals exp(-1), using the '
              'score gap.'},
 4: {'title': 'A large negative shift',
     'question': 'Apply softmax to [-1000, -999].',
     'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
     'substitution': r"m=-999,\quad \mathbf{p}=\frac{(e^{-1},e^{0})}{e^{-1}+e^{0}}",
     'reading': 'Subtract -999 from each score, exponentiate each difference, then divide each '
                'exponential by their sum.',
     'steps': ['The largest score is -999. Subtracting it from every score rescales every '
               'exponential by the same factor, which cancels in the ratio.',
               'The first shifted score is -1000 − (-999) = -1. The whole shifted row is [-1, 0].',
               'Apply the exponential to each entry. Rounded values are [0.367879, 1]. A shifted '
               'score of zero gives exactly one.',
               'Add the exponentials to get about 1.36788. Divide the first term by this total to '
               'get 0.268941. Repeat with the same denominator.',
               'Plot one bar for each original score, in order. Both raw exponentials could round '
               'to zero. Compare case 2.'],
     'answer': 'The weights are approximately [0.268941, 0.731059]. Their unrounded sum is one.',
     'check': 'The first-to-last weight ratio is about 0.367879. It equals exp(-1), using the '
              'score gap.'},
 5: {'title': 'Mixed signs',
     'question': 'Apply softmax to [3, 0, -3].',
     'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
     'substitution': r"m=3,\quad \mathbf{p}=\frac{(e^{0},e^{-3},e^{-6})}{e^{0}+e^{-3}+e^{-6}}",
     'reading': 'Subtract 3 from each score, exponentiate each difference, then divide each '
                'exponential by their sum.',
     'steps': ['The largest score is 3. Subtracting it from every score rescales every exponential '
               'by the same factor, which cancels in the ratio.',
               'The first shifted score is 3 − 3 = 0. The whole shifted row is [0, -3, -6].',
               'Apply the exponential to each entry. Rounded values are [1, 0.0497871, '
               '0.00247875]. A shifted score of zero gives exactly one.',
               'Add the exponentials to get about 1.05227. Divide the first term by this total to '
               'get 0.95033. Repeat with the same denominator.',
               'Plot one bar for each original score, in order. The last score lies six units '
               'below the maximum.'],
     'answer': 'The weights are approximately [0.95033, 0.0473142, 0.00235563]. Their unrounded '
               'sum is one.',
     'check': 'The first-to-last weight ratio is about 403.429. It equals exp(6), using the score '
              'gap.'},
 6: {'title': 'A tie for first',
     'question': 'Apply softmax to [1, -2, 1].',
     'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
     'substitution': r"m=1,\quad \mathbf{p}=\frac{(e^{0},e^{-3},e^{0})}{e^{0}+e^{-3}+e^{0}}",
     'reading': 'Subtract 1 from each score, exponentiate each difference, then divide each '
                'exponential by their sum.',
     'steps': ['The largest score is 1. Subtracting it from every score rescales every exponential '
               'by the same factor, which cancels in the ratio.',
               'The first shifted score is 1 − 1 = 0. The whole shifted row is [0, -3, 0].',
               'Apply the exponential to each entry. Rounded values are [1, 0.0497871, 1]. A '
               'shifted score of zero gives exactly one.',
               'Add the exponentials to get about 2.04979. Divide the first term by this total to '
               'get 0.487856. Repeat with the same denominator.',
               'Plot one bar for each original score, in order. The two winners keep equal '
               'shares.'],
     'answer': 'The weights are approximately [0.487856, 0.0242889, 0.487856]. Their unrounded sum '
               'is one.',
     'check': 'The first-to-last weight ratio is about 1. It equals exp(0), using the score gap.'},
 7: {'title': 'One available class',
     'question': 'Apply softmax to [4].',
     'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
     'substitution': r"m=4,\quad \mathbf{p}=\frac{(e^{0})}{e^{0}}",
     'reading': 'Subtract 4 from each score, exponentiate each difference, then divide each '
                'exponential by their sum.',
     'steps': ['The largest score is 4. Subtracting it from every score rescales every exponential '
               'by the same factor, which cancels in the ratio.',
               'The first shifted score is 4 − 4 = 0. The whole shifted row is [0].',
               'Apply the exponential to each entry. Rounded values are [1]. A shifted score of '
               'zero gives exactly one.',
               'Add the exponentials to get about 1. Divide the first term by this total to get 1. '
               'Repeat with the same denominator.',
               'Plot one bar for each original score, in order. The sole exponential is also its '
               'denominator.'],
     'answer': 'The weights are approximately [1]. Their unrounded sum is one.',
     'check': 'The only possible outcome must have probability one.'},
 8: {'title': 'A near tie',
     'question': 'Apply softmax to [0, 0.1, 0.2].',
     'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
     'substitution': r"m=0.2,\quad \mathbf{p}=\frac{(e^{-0.2},e^{-0.1},e^{0})}{e^{-0.2}+e^{-0.1}+e^{0}}",
     'reading': 'Subtract 0.2 from each score, exponentiate each difference, then divide each '
                'exponential by their sum.',
     'steps': ['The largest score is 0.2. Subtracting it from every score rescales every '
               'exponential by the same factor, which cancels in the ratio.',
               'The first shifted score is 0 − 0.2 = -0.2. The whole shifted row is [-0.2, -0.1, '
               '0].',
               'Apply the exponential to each entry. Rounded values are [0.818731, 0.904837, 1]. A '
               'shifted score of zero gives exactly one.',
               'Add the exponentials to get about 2.72357. Divide the first term by this total to '
               'get 0.30061. Repeat with the same denominator.',
               'Plot one bar for each original score, in order. Small gaps yield weights close '
               'together.'],
     'answer': 'The weights are approximately [0.30061, 0.332225, 0.367165]. Their unrounded sum '
               'is one.',
     'check': 'The first-to-last weight ratio is about 0.818731. It equals exp(-0.2), using the '
              'score gap.'},
 9: {'title': 'One dominant score',
     'question': 'Apply softmax to [-4, 0, 4].',
     'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
     'substitution': r"m=4,\quad \mathbf{p}=\frac{(e^{-8},e^{-4},e^{0})}{e^{-8}+e^{-4}+e^{0}}",
     'reading': 'Subtract 4 from each score, exponentiate each difference, then divide each '
                'exponential by their sum.',
     'steps': ['The largest score is 4. Subtracting it from every score rescales every exponential '
               'by the same factor, which cancels in the ratio.',
               'The first shifted score is -4 − 4 = -8. The whole shifted row is [-8, -4, 0].',
               'Apply the exponential to each entry. Rounded values are [0.000335463, 0.0183156, '
               '1]. A shifted score of zero gives exactly one.',
               'Add the exponentials to get about 1.01865. Divide the first term by this total to '
               'get 0.00032932. Repeat with the same denominator.',
               'Plot one bar for each original score, in order. The top score is four above the '
               'runner-up.'],
     'answer': 'The weights are approximately [0.00032932, 0.0179803, 0.98169]. Their unrounded '
               'sum is one.',
     'check': 'The first-to-last weight ratio is about 0.000335463. It equals exp(-8), using the '
              'score gap.'},
 10: {'title': 'Four descending scores',
      'question': 'Apply softmax to [2, 1, 0, -1].',
      'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
      'substitution': r"m=2,\quad \mathbf{p}=\frac{(e^{0},e^{-1},e^{-2},e^{-3})}{e^{0}+e^{-1}+e^{-2}+e^{-3}}",
      'reading': 'Subtract 2 from each score, exponentiate each difference, then divide each '
                 'exponential by their sum.',
      'steps': ['The largest score is 2. Subtracting it from every score rescales every '
                'exponential by the same factor, which cancels in the ratio.',
                'The first shifted score is 2 − 2 = 0. The whole shifted row is [0, -1, -2, -3].',
                'Apply the exponential to each entry. Rounded values are [1, 0.367879, 0.135335, '
                '0.0497871]. A shifted score of zero gives exactly one.',
                'Add the exponentials to get about 1.553. Divide the first term by this total to '
                'get 0.643914. Repeat with the same denominator.',
                'Plot one bar for each original score, in order. Adjacent scores differ by one.'],
      'answer': 'The weights are approximately [0.643914, 0.236883, 0.0871443, 0.0320586]. Their '
                'unrounded sum is one.',
      'check': 'The first-to-last weight ratio is about 20.0855. It equals exp(3), using the score '
               'gap.'},
 11: {'title': 'Ranking files',
      'question': 'A toy search engine scores files A, B and C. Convert the scores into sampling '
                  'weights. Apply softmax to [5, 3, 4].',
      'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
      'substitution': r"m=5,\quad \mathbf{p}=\frac{(e^{0},e^{-2},e^{-1})}{e^{0}+e^{-2}+e^{-1}}",
      'reading': 'Subtract 5 from each score, exponentiate each difference, then divide each '
                 'exponential by their sum.',
      'steps': ['The largest score is 5. Subtracting it from every score rescales every '
                'exponential by the same factor, which cancels in the ratio.',
                'The first shifted score is 5 − 5 = 0. The whole shifted row is [0, -2, -1].',
                'Apply the exponential to each entry. Rounded values are [1, 0.135335, 0.367879]. '
                'A shifted score of zero gives exactly one.',
                'Add the exponentials to get about 1.50321. Divide the first term by this total to '
                'get 0.665241. Repeat with the same denominator.',
                'Plot one bar for each original score, in order. The first file has the largest '
                'share.'],
      'answer': 'The weights are approximately [0.665241, 0.0900306, 0.244728]. Their unrounded '
                'sum is one.',
      'check': 'The first-to-last weight ratio is about 2.71828. It equals exp(1), using the score '
               'gap.'},
 12: {'title': 'Word candidates',
      'question': 'A decoder scores three candidate words. Find their relative mass before '
                  'sampling. Apply softmax to [-1, 1, 0].',
      'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
      'substitution': r"m=1,\quad \mathbf{p}=\frac{(e^{-2},e^{0},e^{-1})}{e^{-2}+e^{0}+e^{-1}}",
      'reading': 'Subtract 1 from each score, exponentiate each difference, then divide each '
                 'exponential by their sum.',
      'steps': ['The largest score is 1. Subtracting it from every score rescales every '
                'exponential by the same factor, which cancels in the ratio.',
                'The first shifted score is -1 − 1 = -2. The whole shifted row is [-2, 0, -1].',
                'Apply the exponential to each entry. Rounded values are [0.135335, 1, 0.367879]. '
                'A shifted score of zero gives exactly one.',
                'Add the exponentials to get about 1.50321. Divide the first term by this total to '
                'get 0.0900306. Repeat with the same denominator.',
                'Plot one bar for each original score, in order. The middle word has the largest '
                'share.'],
      'answer': 'The weights are approximately [0.0900306, 0.665241, 0.244728]. Their unrounded '
                'sum is one.',
      'check': 'The first-to-last weight ratio is about 0.367879. It equals exp(-1), using the '
               'score gap.'},
 13: {'title': 'Choosing a route',
      'question': 'A simulation assigns scores to two routes. Convert the scores to '
                  'random-selection weights. Apply softmax to [0, 2].',
      'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
      'substitution': r"m=2,\quad \mathbf{p}=\frac{(e^{-2},e^{0})}{e^{-2}+e^{0}}",
      'reading': 'Subtract 2 from each score, exponentiate each difference, then divide each '
                 'exponential by their sum.',
      'steps': ['The largest score is 2. Subtracting it from every score rescales every '
                'exponential by the same factor, which cancels in the ratio.',
                'The first shifted score is 0 − 2 = -2. The whole shifted row is [-2, 0].',
                'Apply the exponential to each entry. Rounded values are [0.135335, 1]. A shifted '
                'score of zero gives exactly one.',
                'Add the exponentials to get about 1.13534. Divide the first term by this total to '
                'get 0.119203. Repeat with the same denominator.',
                'Plot one bar for each original score, in order. The second route receives more '
                'weight.'],
      'answer': 'The weights are approximately [0.119203, 0.880797]. Their unrounded sum is one.',
      'check': 'The first-to-last weight ratio is about 0.135335. It equals exp(-2), using the '
               'score gap.'},
 14: {'title': 'Three similar photos',
      'question': 'A mock classifier scores three candidate image labels. Find the probability '
                  'vector. Apply softmax to [2.2, 2, 1.8].',
      'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
      'substitution': r"m=2.2,\quad \mathbf{p}=\frac{(e^{0},e^{-0.2},e^{-0.4})}{e^{0}+e^{-0.2}+e^{-0.4}}",
      'reading': 'Subtract 2.2 from each score, exponentiate each difference, then divide each '
                 'exponential by their sum.',
      'steps': ['The largest score is 2.2. Subtracting it from every score rescales every '
                'exponential by the same factor, which cancels in the ratio.',
                'The first shifted score is 2.2 − 2.2 = 0. The whole shifted row is [0, -0.2, '
                '-0.4].',
                'Apply the exponential to each entry. Rounded values are [1, 0.818731, 0.67032]. A '
                'shifted score of zero gives exactly one.',
                'Add the exponentials to get about 2.48905. Divide the first term by this total to '
                'get 0.40176. Repeat with the same denominator.',
                'Plot one bar for each original score, in order. The first label leads by a small '
                'margin.'],
      'answer': 'The weights are approximately [0.40176, 0.328933, 0.269307]. Their unrounded sum '
                'is one.',
      'check': 'The first-to-last weight ratio is about 1.49182. It equals exp(0.4), using the '
               'score gap.'},
 15: {'title': 'Balancing queues',
      'question': 'A scheduling model scores three queues. Use softmax to allocate a unit of '
                  'weight. Apply softmax to [50, 51, 49].',
      'notation': r"p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j",
      'substitution': r"m=51,\quad \mathbf{p}=\frac{(e^{-1},e^{0},e^{-2})}{e^{-1}+e^{0}+e^{-2}}",
      'reading': 'Subtract 51 from each score, exponentiate each difference, then divide each '
                 'exponential by their sum.',
      'steps': ['The largest score is 51. Subtracting it from every score rescales every '
                'exponential by the same factor, which cancels in the ratio.',
                'The first shifted score is 50 − 51 = -1. The whole shifted row is [-1, 0, -2].',
                'Apply the exponential to each entry. Rounded values are [0.367879, 1, 0.135335]. '
                'A shifted score of zero gives exactly one.',
                'Add the exponentials to get about 1.50321. Divide the first term by this total to '
                'get 0.244728. Repeat with the same denominator.',
                'Plot one bar for each original score, in order. Only the score gaps affect the '
                'shares.'],
      'answer': 'The weights are approximately [0.244728, 0.665241, 0.0900306]. Their unrounded '
                'sum is one.',
      'check': 'The first-to-last weight ratio is about 2.71828. It equals exp(1), using the score '
               'gap.'}}
