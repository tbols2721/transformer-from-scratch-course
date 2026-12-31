"""22   Expected value

General notation
We say “Mu equals the expected value of X. Sum p sub i times x sub i over all outcomes.”

This example
We say “Mu equals 0.75 times 0 plus 0.25 times 8, which is 2.”

Goodfellow, Bengio & Courville, Deep Learning, §3.8
"""

SOURCE = "https://www.deeplearningbook.org/contents/prob.html"

CARD_NOTATION = (
    r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
    r"\mu=0.75\cdot0+0.25\cdot8=2",
)


# %% 22.01  A binary variable
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=0.6\cdot 0+0.4\cdot 1=0.4
# We say “Mu equals 0.6 times 0 plus 0.4 times 1. The mean equals 0.4.”
def example_01():
    """Outcomes are [0, 1]. Their probabilities, in order, are [0.6, 0.4]. Find the expected value."""
    xs = [0, 1]
    weights = [0.6, 0.4]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# %% 22.02  Equally likely values
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=0.25\cdot 1+0.25\cdot 2+0.25\cdot 3+0.25\cdot 4=2.5
# We say “Mu equals 0.25 times 1 plus 0.25 times 2 plus 0.25 times 3 plus 0.25 times 4. The
# mean equals 2.5.”
def example_02():
    """Outcomes are [1, 2, 3, 4]. Their probabilities, in order, are [0.25, 0.25, 0.25, 0.25]. Find the expected value."""
    xs = [1, 2, 3, 4]
    weights = [0.25, 0.25, 0.25, 0.25]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# %% 22.03  Symmetry around zero
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=0.25\cdot (-4)+0.5\cdot 0+0.25\cdot 4=0
# We say “Mu equals 0.25 times negative 4 plus 0.5 times 0 plus 0.25 times 4. The mean
# equals 0.”
def example_03():
    """Outcomes are [-4, 0, 4]. Their probabilities, in order, are [0.25, 0.5, 0.25]. Find the expected value."""
    xs = [-4, 0, 4]
    weights = [0.25, 0.5, 0.25]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# %% 22.04  A negative average
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=0.8\cdot (-2)+0.2\cdot 5=-0.6
# We say “Mu equals 0.8 times negative 2 plus 0.2 times 5. The mean equals negative 0.6.”
def example_04():
    """Outcomes are [-2, 5]. Their probabilities, in order, are [0.8, 0.2]. Find the expected value."""
    xs = [-2, 5]
    weights = [0.8, 0.2]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# %% 22.05  A certain outcome
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=1\cdot 7=7
# We say “Mu equals 1 times 7. The mean equals 7.”
def example_05():
    """Outcomes are [7]. Their probabilities, in order, are [1]. Find the expected value."""
    xs = [7]
    weights = [1]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# %% 22.06  An impossible outlier
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=0.25\cdot 0+0.75\cdot 10+0\cdot 100=7.5
# We say “Mu equals 0.25 times 0 plus 0.75 times 10 plus 0 times 100. The mean equals 7.5.”
def example_06():
    """Outcomes are [0, 10, 100]. Their probabilities, in order, are [0.25, 0.75, 0]. Find the expected value."""
    xs = [0, 10, 100]
    weights = [0.25, 0.75, 0]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# %% 22.07  A rare large outcome
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=0.9\cdot 1+0.09\cdot 10+0.01\cdot 100=2.8
# We say “Mu equals 0.9 times 1 plus 0.09 times 10 plus 0.01 times 100. The mean equals
# 2.8.”
def example_07():
    """Outcomes are [1, 10, 100]. Their probabilities, in order, are [0.9, 0.09, 0.01]. Find the expected value."""
    xs = [1, 10, 100]
    weights = [0.9, 0.09, 0.01]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# %% 22.08  Fractional values
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=0.5\cdot 0.1+0.3\cdot 0.2+0.2\cdot 0.5=0.21
# We say “Mu equals 0.5 times 0.1 plus 0.3 times 0.2 plus 0.2 times 0.5. The mean equals
# 0.21.”
def example_08():
    """Outcomes are [0.1, 0.2, 0.5]. Their probabilities, in order, are [0.5, 0.3, 0.2]. Find the expected value."""
    xs = [0.1, 0.2, 0.5]
    weights = [0.5, 0.3, 0.2]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# %% 22.09  All outcomes negative
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=0.1\cdot (-5)+0.6\cdot (-2)+0.3\cdot (-1)=-2
# We say “Mu equals 0.1 times negative 5 plus 0.6 times negative 2 plus 0.3 times negative
# 1. The mean equals negative 2.”
def example_09():
    """Outcomes are [-5, -2, -1]. Their probabilities, in order, are [0.1, 0.6, 0.3]. Find the expected value."""
    xs = [-5, -2, -1]
    weights = [0.1, 0.6, 0.3]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# %% 22.10  Unequal weights
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=0.2\cdot 2+0.3\cdot 4+0.5\cdot 8=5.6
# We say “Mu equals 0.2 times 2 plus 0.3 times 4 plus 0.5 times 8. The mean equals 5.6.”
def example_10():
    """Outcomes are [2, 4, 8]. Their probabilities, in order, are [0.2, 0.3, 0.5]. Find the expected value."""
    xs = [2, 4, 8]
    weights = [0.2, 0.3, 0.5]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# %% 22.11  Average read latency
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=0.95\cdot 2+0.05\cdot 30=3.4
# We say “Mu equals 0.95 times 2 plus 0.05 times 30. The mean equals 3.4.”
def example_11():
    """A cached read takes 2 ms. A miss takes 30 ms. The cache hits 95% of the time. Outcomes are [2, 30]. Their probabilities, in order, are [0.95, 0.05]. Find the expected value."""
    xs = [2, 30]
    weights = [0.95, 0.05]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# %% 22.12  Returned packages
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=0.3\cdot 0+0.5\cdot 1+0.2\cdot 2=0.9
# We say “Mu equals 0.3 times 0 plus 0.5 times 1 plus 0.2 times 2. The mean equals 0.9.”
def example_12():
    """A pickup has zero, one or two returns. Find the mean number per pickup. Outcomes are [0, 1, 2]. Their probabilities, in order, are [0.3, 0.5, 0.2]. Find the expected value."""
    xs = [0, 1, 2]
    weights = [0.3, 0.5, 0.2]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# %% 22.13  Shipping time
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=0.6\cdot 8+0.25\cdot 12+0.15\cdot 20=10.8
# We say “Mu equals 0.6 times 8 plus 0.25 times 12 plus 0.15 times 20. The mean equals
# 10.8.”
def example_13():
    """Three routes take different numbers of hours. The weights describe their usage. Outcomes are [8, 12, 20]. Their probabilities, in order, are [0.6, 0.25, 0.15]. Find the expected value."""
    xs = [8, 12, 20]
    weights = [0.6, 0.25, 0.15]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# %% 22.14  Net ticket margin
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=0.2\cdot (-4)+0.8\cdot 3=1.6
# We say “Mu equals 0.2 times negative 4 plus 0.8 times 3. The mean equals 1.6.”
def example_14():
    """A service ticket loses $4 or earns $3. Find the modeled mean margin. Outcomes are [-4, 3]. Their probabilities, in order, are [0.2, 0.8]. Find the expected value."""
    xs = [-4, 3]
    weights = [0.2, 0.8]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# %% 22.15  Memory per job
# General notation  \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu, the expected value of X, equals the sum from i equals 1 through n of p sub i
# times x sub i.”
# This example      \mu=0.5\cdot 4+0.25\cdot 16+0.25\cdot 32=14
# We say “Mu equals 0.5 times 4 plus 0.25 times 16 plus 0.25 times 32. The mean equals 14.”
def example_15():
    """Each job needs 4, 16 or 32 GB. Use the proposed job mix. Outcomes are [4, 16, 32]. Their probabilities, in order, are [0.5, 0.25, 0.25]. Find the expected value."""
    xs = [4, 16, 32]
    weights = [0.5, 0.25, 0.25]
    terms = [x*w for x, w in zip(xs, weights)]
    result = sum(terms)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'A binary variable',
     'question': 'Outcomes are [0, 1]. Their probabilities, in order, are [0.6, 0.4]. Find the '
                 'expected value.',
     'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
     'substitution': r"\mu=0.6\cdot 0+0.4\cdot 1=0.4",
     'reading': 'Mu equals 0.6 times 0 plus 0.4 times 1.',
     'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
               'of total mass assigned to the matching outcome.',
               'At position 2, multiply 0.4 by 1. This contributes 0.4 to the mean. Python uses '
               'index 1.',
               'Keep the same pairing at every position. The contributions, in input order, are '
               '[0, 0.4].',
               'Accumulate from zero. The successive totals are [0, 0.4]. For 0 and 1 the mean '
               'equals the probability of 1.'],
     'answer': 'The mean is 0.4. Its location is the dashed line.',
     'check': 'With nonnegative weights summing to one, the mean must lie between 0 and 1 '
              'inclusive. Here it does.'},
 2: {'title': 'Equally likely values',
     'question': 'Outcomes are [1, 2, 3, 4]. Their probabilities, in order, are [0.25, 0.25, 0.25, '
                 '0.25]. Find the expected value.',
     'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
     'substitution': r"\mu=0.25\cdot 1+0.25\cdot 2+0.25\cdot 3+0.25\cdot 4=2.5",
     'reading': 'Mu equals 0.25 times 1 plus 0.25 times 2 plus 0.25 times 3 plus 0.25 times 4.',
     'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
               'of total mass assigned to the matching outcome.',
               'At position 1, multiply 0.25 by 1. This contributes 0.25 to the mean. Python uses '
               'index 0.',
               'Keep the same pairing at every position. The contributions, in input order, are '
               '[0.25, 0.5, 0.75, 1].',
               'Accumulate from zero. The successive totals are [0.25, 0.75, 1.5, 2.5]. Equal '
               'masses give the arithmetic mean.'],
     'answer': 'The mean is 2.5. Its location is the dashed line.',
     'check': 'With nonnegative weights summing to one, the mean must lie between 1 and 4 '
              'inclusive. Here it does.'},
 3: {'title': 'Symmetry around zero',
     'question': 'Outcomes are [-4, 0, 4]. Their probabilities, in order, are [0.25, 0.5, 0.25]. '
                 'Find the expected value.',
     'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
     'substitution': r"\mu=0.25\cdot (-4)+0.5\cdot 0+0.25\cdot 4=0",
     'reading': 'Mu equals 0.25 times (-4) plus 0.5 times 0 plus 0.25 times 4.',
     'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
               'of total mass assigned to the matching outcome.',
               'At position 1, multiply 0.25 by (-4). This contributes -1 to the mean. Python uses '
               'index 0.',
               'Keep the same pairing at every position. The contributions, in input order, are '
               '[-1, 0, 1].',
               'Accumulate from zero. The successive totals are [-1, -1, 0]. The two outer '
               'contributions cancel.'],
     'answer': 'The mean is 0. Its location is the dashed line.',
     'check': 'With nonnegative weights summing to one, the mean must lie between -4 and 4 '
              'inclusive. Here it does.'},
 4: {'title': 'A negative average',
     'question': 'Outcomes are [-2, 5]. Their probabilities, in order, are [0.8, 0.2]. Find the '
                 'expected value.',
     'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
     'substitution': r"\mu=0.8\cdot (-2)+0.2\cdot 5=-0.6",
     'reading': 'Mu equals 0.8 times (-2) plus 0.2 times 5.',
     'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
               'of total mass assigned to the matching outcome.',
               'At position 1, multiply 0.8 by (-2). This contributes -1.6 to the mean. Python '
               'uses index 0.',
               'Keep the same pairing at every position. The contributions, in input order, are '
               '[-1.6, 1].',
               'Accumulate from zero. The successive totals are [-1.6, -0.6]. The larger '
               'probability favors the negative outcome.'],
     'answer': 'The mean is -0.6. Its location is the dashed line.',
     'check': 'With nonnegative weights summing to one, the mean must lie between -2 and 5 '
              'inclusive. Here it does.'},
 5: {'title': 'A certain outcome',
     'question': 'Outcomes are [7]. Their probabilities, in order, are [1]. Find the expected '
                 'value.',
     'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
     'substitution': r"\mu=1\cdot 7=7",
     'reading': 'Mu equals 1 times 7.',
     'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
               'of total mass assigned to the matching outcome.',
               'At position 1, multiply 1 by 7. This contributes 7 to the mean. Python uses index '
               '0.',
               'Keep the same pairing at every position. The contributions, in input order, are '
               '[7].',
               'Accumulate from zero. The successive totals are [7]. A certain outcome is its own '
               'mean.'],
     'answer': 'The mean is 7. Its location is the dashed line.',
     'check': 'With nonnegative weights summing to one, the mean must lie between 7 and 7 '
              'inclusive. Here it does.'},
 6: {'title': 'An impossible outlier',
     'question': 'Outcomes are [0, 10, 100]. Their probabilities, in order, are [0.25, 0.75, 0]. '
                 'Find the expected value.',
     'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
     'substitution': r"\mu=0.25\cdot 0+0.75\cdot 10+0\cdot 100=7.5",
     'reading': 'Mu equals 0.25 times 0 plus 0.75 times 10 plus 0 times 100.',
     'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
               'of total mass assigned to the matching outcome.',
               'At position 2, multiply 0.75 by 10. This contributes 7.5 to the mean. Python uses '
               'index 1.',
               'Keep the same pairing at every position. The contributions, in input order, are '
               '[0, 7.5, 0].',
               'Accumulate from zero. The successive totals are [0, 7.5, 7.5]. The value 100 has '
               'zero probability, so it adds nothing.'],
     'answer': 'The mean is 7.5. Its location is the dashed line.',
     'check': 'With nonnegative weights summing to one, the mean must lie between 0 and 100 '
              'inclusive. Here it does.'},
 7: {'title': 'A rare large outcome',
     'question': 'Outcomes are [1, 10, 100]. Their probabilities, in order, are [0.9, 0.09, 0.01]. '
                 'Find the expected value.',
     'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
     'substitution': r"\mu=0.9\cdot 1+0.09\cdot 10+0.01\cdot 100=2.8",
     'reading': 'Mu equals 0.9 times 1 plus 0.09 times 10 plus 0.01 times 100.',
     'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
               'of total mass assigned to the matching outcome.',
               'At position 1, multiply 0.9 by 1. This contributes 0.9 to the mean. Python uses '
               'index 0.',
               'Keep the same pairing at every position. The contributions, in input order, are '
               '[0.9, 0.9, 1].',
               'Accumulate from zero. The successive totals are [0.9, 1.8, 2.8]. Even a 1% chance '
               'of 100 contributes one whole unit.'],
     'answer': 'The mean is 2.8. Its location is the dashed line.',
     'check': 'With nonnegative weights summing to one, the mean must lie between 1 and 100 '
              'inclusive. Here it does.'},
 8: {'title': 'Fractional values',
     'question': 'Outcomes are [0.1, 0.2, 0.5]. Their probabilities, in order, are [0.5, 0.3, '
                 '0.2]. Find the expected value.',
     'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
     'substitution': r"\mu=0.5\cdot 0.1+0.3\cdot 0.2+0.2\cdot 0.5=0.21",
     'reading': 'Mu equals 0.5 times 0.1 plus 0.3 times 0.2 plus 0.2 times 0.5.',
     'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
               'of total mass assigned to the matching outcome.',
               'At position 1, multiply 0.5 by 0.1. This contributes 0.05 to the mean. Python uses '
               'index 0.',
               'Keep the same pairing at every position. The contributions, in input order, are '
               '[0.05, 0.06, 0.1].',
               'Accumulate from zero. The successive totals are [0.05, 0.11, 0.21]. Use full '
               'precision until the final sum.'],
     'answer': 'The mean is 0.21. Its location is the dashed line.',
     'check': 'With nonnegative weights summing to one, the mean must lie between 0.1 and 0.5 '
              'inclusive. Here it does.'},
 9: {'title': 'All outcomes negative',
     'question': 'Outcomes are [-5, -2, -1]. Their probabilities, in order, are [0.1, 0.6, 0.3]. '
                 'Find the expected value.',
     'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
     'substitution': r"\mu=0.1\cdot (-5)+0.6\cdot (-2)+0.3\cdot (-1)=-2",
     'reading': 'Mu equals 0.1 times (-5) plus 0.6 times (-2) plus 0.3 times (-1).',
     'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
               'of total mass assigned to the matching outcome.',
               'At position 1, multiply 0.1 by (-5). This contributes -0.5 to the mean. Python '
               'uses index 0.',
               'Keep the same pairing at every position. The contributions, in input order, are '
               '[-0.5, -1.2, -0.3].',
               'Accumulate from zero. The successive totals are [-0.5, -1.7, -2]. Every '
               'contribution is negative.'],
     'answer': 'The mean is -2. Its location is the dashed line.',
     'check': 'With nonnegative weights summing to one, the mean must lie between -5 and -1 '
              'inclusive. Here it does.'},
 10: {'title': 'Unequal weights',
      'question': 'Outcomes are [2, 4, 8]. Their probabilities, in order, are [0.2, 0.3, 0.5]. '
                  'Find the expected value.',
      'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
      'substitution': r"\mu=0.2\cdot 2+0.3\cdot 4+0.5\cdot 8=5.6",
      'reading': 'Mu equals 0.2 times 2 plus 0.3 times 4 plus 0.5 times 8.',
      'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
                'of total mass assigned to the matching outcome.',
                'At position 1, multiply 0.2 by 2. This contributes 0.4 to the mean. Python uses '
                'index 0.',
                'Keep the same pairing at every position. The contributions, in input order, are '
                '[0.4, 1.2, 4].',
                'Accumulate from zero. The successive totals are [0.4, 1.6, 5.6]. The mean moves '
                'toward the more likely large value.'],
      'answer': 'The mean is 5.6. Its location is the dashed line.',
      'check': 'With nonnegative weights summing to one, the mean must lie between 2 and 8 '
               'inclusive. Here it does.'},
 11: {'title': 'Average read latency',
      'question': 'A cached read takes 2 ms. A miss takes 30 ms. The cache hits 95% of the time. '
                  'Outcomes are [2, 30]. Their probabilities, in order, are [0.95, 0.05]. Find the '
                  'expected value.',
      'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
      'substitution': r"\mu=0.95\cdot 2+0.05\cdot 30=3.4",
      'reading': 'Mu equals 0.95 times 2 plus 0.05 times 30.',
      'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
                'of total mass assigned to the matching outcome.',
                'At position 1, multiply 0.95 by 2. This contributes 1.9 ms to the mean. Python '
                'uses index 0.',
                'Keep the same pairing at every position. The contributions, in input order, are '
                '[1.9, 1.5].',
                'Accumulate from zero. The successive totals are [1.9, 3.4]. The miss adds 1.5 ms '
                'to the overall mean.'],
      'answer': 'The mean is 3.4 ms. Its location is the dashed line.',
      'check': 'With nonnegative weights summing to one, the mean must lie between 2 and 30 '
               'inclusive. Here it does.'},
 12: {'title': 'Returned packages',
      'question': 'A pickup has zero, one or two returns. Find the mean number per pickup. '
                  'Outcomes are [0, 1, 2]. Their probabilities, in order, are [0.3, 0.5, 0.2]. '
                  'Find the expected value.',
      'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
      'substitution': r"\mu=0.3\cdot 0+0.5\cdot 1+0.2\cdot 2=0.9",
      'reading': 'Mu equals 0.3 times 0 plus 0.5 times 1 plus 0.2 times 2.',
      'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
                'of total mass assigned to the matching outcome.',
                'At position 2, multiply 0.5 by 1. This contributes 0.5 packages to the mean. '
                'Python uses index 1.',
                'Keep the same pairing at every position. The contributions, in input order, are '
                '[0, 0.5, 0.4].',
                'Accumulate from zero. The successive totals are [0, 0.5, 0.9]. A fractional '
                'average can describe whole packages.'],
      'answer': 'The mean is 0.9 packages. Its location is the dashed line.',
      'check': 'With nonnegative weights summing to one, the mean must lie between 0 and 2 '
               'inclusive. Here it does.'},
 13: {'title': 'Shipping time',
      'question': 'Three routes take different numbers of hours. The weights describe their usage. '
                  'Outcomes are [8, 12, 20]. Their probabilities, in order, are [0.6, 0.25, 0.15]. '
                  'Find the expected value.',
      'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
      'substitution': r"\mu=0.6\cdot 8+0.25\cdot 12+0.15\cdot 20=10.8",
      'reading': 'Mu equals 0.6 times 8 plus 0.25 times 12 plus 0.15 times 20.',
      'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
                'of total mass assigned to the matching outcome.',
                'At position 1, multiply 0.6 by 8. This contributes 4.8 hours to the mean. Python '
                'uses index 0.',
                'Keep the same pairing at every position. The contributions, in input order, are '
                '[4.8, 3, 3].',
                'Accumulate from zero. The successive totals are [4.8, 7.8, 10.8]. Hours on each '
                'route must use the same time unit.'],
      'answer': 'The mean is 10.8 hours. Its location is the dashed line.',
      'check': 'With nonnegative weights summing to one, the mean must lie between 8 and 20 '
               'inclusive. Here it does.'},
 14: {'title': 'Net ticket margin',
      'question': 'A service ticket loses $4 or earns $3. Find the modeled mean margin. Outcomes '
                  'are [-4, 3]. Their probabilities, in order, are [0.2, 0.8]. Find the expected '
                  'value.',
      'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
      'substitution': r"\mu=0.2\cdot (-4)+0.8\cdot 3=1.6",
      'reading': 'Mu equals 0.2 times (-4) plus 0.8 times 3.',
      'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
                'of total mass assigned to the matching outcome.',
                'At position 1, multiply 0.2 by (-4). This contributes -0.8 dollars to the mean. '
                'Python uses index 0.',
                'Keep the same pairing at every position. The contributions, in input order, are '
                '[-0.8, 2.4].',
                'Accumulate from zero. The successive totals are [-0.8, 1.6]. The loss contributes '
                'a negative term.'],
      'answer': 'The mean is 1.6 dollars. Its location is the dashed line.',
      'check': 'With nonnegative weights summing to one, the mean must lie between -4 and 3 '
               'inclusive. Here it does.'},
 15: {'title': 'Memory per job',
      'question': 'Each job needs 4, 16 or 32 GB. Use the proposed job mix. Outcomes are [4, 16, '
                  '32]. Their probabilities, in order, are [0.5, 0.25, 0.25]. Find the expected '
                  'value.',
      'notation': r"\mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i",
      'substitution': r"\mu=0.5\cdot 4+0.25\cdot 16+0.25\cdot 32=14",
      'reading': 'Mu equals 0.5 times 4 plus 0.25 times 16 plus 0.25 times 32.',
      'steps': ['The probabilities are nonnegative and add to 1. Each probability is the fraction '
                'of total mass assigned to the matching outcome.',
                'At position 1, multiply 0.5 by 4. This contributes 2 GB to the mean. Python uses '
                'index 0.',
                'Keep the same pairing at every position. The contributions, in input order, are '
                '[2, 4, 8].',
                'Accumulate from zero. The successive totals are [2, 6, 14]. Peak demand may '
                'exceed the predicted average.'],
      'answer': 'The mean is 14 GB. Its location is the dashed line.',
      'check': 'With nonnegative weights summing to one, the mean must lie between 4 and 32 '
               'inclusive. Here it does.'}}
