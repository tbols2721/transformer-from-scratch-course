"""15   Weighted sums

General notation
We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma c.”

This example
We say “Y sub 1 equals 0.25 times 8 plus 0.75 times 4. Two plus 3 equals 5.”

Vaswani et al., Attention Is All You Need (2017), §3.2.1, Eq. (1)
"""

SOURCE = "https://arxiv.org/pdf/1706.03762#page=4"

CARD_NOTATION = (
    r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
    r"y_1=0.25\cdot8+0.75\cdot4=2+3=5",
)


# %% 15.01  An equal blend
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{1}=0.5\cdot 2+0.5\cdot 6=1+3=4
# We say “Y sub 1 equals 0.5 times 2 plus 0.5 times 6. 1 plus 3 equals 4.”
def example_01():
    """Use rows [[2, 5], [6, 1]] and weights [0.5, 0.5]. Find output coordinate 1."""
    rows = [[2, 5], [6, 1]]
    w, c = [0.5, 0.5], 1
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# %% 15.02  Favor the second row
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{2}=0.25\cdot 4+0.75\cdot 8=1+6=7
# We say “Y sub 2 equals 0.25 times 4 plus 0.75 times 8. 1 plus 6 equals 7.”
def example_02():
    """Use rows [[3, 4], [5, 8]] and weights [0.25, 0.75]. Find output coordinate 2."""
    rows = [[3, 4], [5, 8]]
    w, c = [0.25, 0.75], 2
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# %% 15.03  Keep the first source
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{1}=1\cdot 7+0\cdot 9=7+0=7
# We say “Y sub 1 equals 1 times 7 plus 0 times 9. 7 plus 0 equals 7.”
def example_03():
    """Use rows [[7], [9]] and weights [1, 0]. Find output coordinate 1."""
    rows = [[7], [9]]
    w, c = [1, 0], 1
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# %% 15.04  Keep the last source
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{2}=0\cdot 2+1\cdot 6=0+6=6
# We say “Y sub 2 equals 0 times 2 plus 1 times 6. 0 plus 6 equals 6.”
def example_04():
    """Use rows [[0, 2], [8, 6]] and weights [0, 1]. Find output coordinate 2."""
    rows = [[0, 2], [8, 6]]
    w, c = [0, 1], 2
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# %% 15.05  Three distinct sources
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{2}=0.2\cdot 2+0.3\cdot 8+0.5\cdot 6=0.4+2.4+3=5.8
# We say “Y sub 2 equals 0.2 times 2 plus 0.3 times 8 plus 0.5 times 6. 0.4 plus 2.4 plus 3
# equals 5.8.”
def example_05():
    """Use rows [[1, 2], [4, 8], [3, 6]] and weights [0.2, 0.3, 0.5]. Find output coordinate 2."""
    rows = [[1, 2], [4, 8], [3, 6]]
    w, c = [0.2, 0.3, 0.5], 2
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# %% 15.06  Subtraction by weighting
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{1}=1\cdot 4+(-1)\cdot 2=4+(-2)=2
# We say “Y sub 1 equals 1 times 4 plus negative 1 times 2. 4 plus negative 2 equals 2.”
def example_06():
    """Use rows [[4, 5], [2, 1]] and weights [1, -1]. Find output coordinate 1."""
    rows = [[4, 5], [2, 1]]
    w, c = [1, -1], 1
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# %% 15.07  Weights above one
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{1}=2\cdot 3+1\cdot 5=6+5=11
# We say “Y sub 1 equals 2 times 3 plus 1 times 5. 6 plus 5 equals 11.”
def example_07():
    """Use rows [[3], [5]] and weights [2, 1]. Find output coordinate 1."""
    rows = [[3], [5]]
    w, c = [2, 1], 1
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# %% 15.08  Zero weights
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{1}=0\cdot 3+0\cdot 2=0+0=0
# We say “Y sub 1 equals 0 times 3 plus 0 times 2. 0 plus 0 equals 0.”
def example_08():
    """Use rows [[3], [2]] and weights [0, 0]. Find output coordinate 1."""
    rows = [[3], [2]]
    w, c = [0, 0], 1
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# %% 15.09  A single source
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{3}=1\cdot 7=7
# We say “Y sub 3 equals 1 times 7 equals 7.”
def example_09():
    """Use rows [[1, 5, 7]] and weights [1]. Find output coordinate 3."""
    rows = [[1, 5, 7]]
    w, c = [1], 3
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# %% 15.10  Two identical rows
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{2}=0.4\cdot 7+0.6\cdot 7=2.8+4.2=7
# We say “Y sub 2 equals 0.4 times 7 plus 0.6 times 7. 2.8 plus 4.2 equals 7.”
def example_10():
    """Use rows [[2, 7], [2, 7]] and weights [0.4, 0.6]. Find output coordinate 2."""
    rows = [[2, 7], [2, 7]]
    w, c = [0.4, 0.6], 2
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# %% 15.11  Grade by subject
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{2}=0.3\cdot 80+0.7\cdot 90=24+63=87
# We say “Y sub 2 equals 0.3 times 80 plus 0.7 times 90. 24 plus 63 equals 87.”
def example_11():
    """Rows are quiz and exam scores. Columns are math and science. Use 30% quiz and 70% exam for science. Use rows [[60, 80], [80, 90]] and weights [0.3, 0.7]. Find output coordinate 2."""
    rows = [[60, 80], [80, 90]]
    w, c = [0.3, 0.7], 2
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# %% 15.12  Blended price
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{1}=0.5\cdot 10+0.25\cdot 20+0.25\cdot 30=5+5+7.5=17.5
# We say “Y sub 1 equals 0.5 times 10 plus 0.25 times 20 plus 0.25 times 30. 5 plus 5 plus
# 7.5 equals 17.5.”
def example_12():
    """Three goods make up 50%, 25% and 25% by mass. Each row gives dollars per kilogram. Use rows [[10], [20], [30]] and weights [0.5, 0.25, 0.25]. Find output coordinate 1."""
    rows = [[10], [20], [30]]
    w, c = [0.5, 0.25, 0.25], 1
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# %% 15.13  Sensor fusion
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{1}=0.8\cdot 24+0.2\cdot 26=19.2+5.2=24.4
# We say “Y sub 1 equals 0.8 times 24 plus 0.2 times 26. 19.2 plus 5.2 equals 24.4.”
def example_13():
    """Rows are sensors. Columns are temperature and flow. Estimate temperature with reliability weights. Use rows [[24, 11], [26, 12]] and weights [0.8, 0.2]. Find output coordinate 1."""
    rows = [[24, 11], [26, 12]]
    w, c = [0.8, 0.2], 1
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# %% 15.14  Moving average
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{1}=0.1\cdot 12+0.9\cdot 20=1.2+18=19.2
# We say “Y sub 1 equals 0.1 times 12 plus 0.9 times 20. 1.2 plus 18 equals 19.2.”
def example_14():
    """The older delay gets 10% of the weight. The new delay gets 90%. Use rows [[12], [20]] and weights [0.1, 0.9]. Find output coordinate 1."""
    rows = [[12], [20]]
    w, c = [0.1, 0.9], 1
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# %% 15.15  Context from two tokens
# General notation  y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma
# c.”
# This example      y_{2}=0.6\cdot 2+0.4\cdot 5=1.2+2=3.2
# We say “Y sub 2 equals 0.6 times 2 plus 0.4 times 5. 1.2 plus 2 equals 3.2.”
def example_15():
    """A model averages two feature rows with fixed attention weights. Read feature two. Use rows [[4, 2], [1, 5]] and weights [0.6, 0.4]. Find output coordinate 2."""
    rows = [[4, 2], [1, 5]]
    w, c = [0.6, 0.4], 2
    result = 0
    for weight, row in zip(w, rows, strict=True):
        result += weight * row[c - 1]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'An equal blend',
     'question': 'Use rows [[2, 5], [6, 1]] and weights [0.5, 0.5]. Find output coordinate 1.',
     'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
     'substitution': r"y_{1}=0.5\cdot 2+0.5\cdot 6=1+3=4",
     'reading': 'Hold coordinate 1 fixed. Sum weight times value over 2 sources.',
     'steps': ['Column 1 has Python index 0. Read only that column down the rows. This gives [2, '
               '6].',
               'Pair weights and entries in source order. The first product is 0.5 × 2 = 1.',
               'The other contributions are 0.5 × 6 = 3.',
               'Begin at zero and add each product. The successive totals are [1, 4]. These belong '
               'to one output coordinate.',
               'Bar 1 shows a contribution of 1 from the first source. Sum the signed bar heights '
               'to recover the selected output. The horizontal labels identify sources.'],
     'answer': 'Coordinate 1 is 4.',
     'check': 'All weights are nonnegative and total one. The result must lie between 2 and 6.'},
 2: {'title': 'Favor the second row',
     'question': 'Use rows [[3, 4], [5, 8]] and weights [0.25, 0.75]. Find output coordinate 2.',
     'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
     'substitution': r"y_{2}=0.25\cdot 4+0.75\cdot 8=1+6=7",
     'reading': 'Hold coordinate 2 fixed. Sum weight times value over 2 sources.',
     'steps': ['Column 2 has Python index 1. Read only that column down the rows. This gives [4, '
               '8].',
               'Pair weights and entries in source order. The first product is 0.25 × 4 = 1.',
               'The other contributions are 0.75 × 8 = 6.',
               'Begin at zero and add each product. The successive totals are [1, 7]. These belong '
               'to one output coordinate.',
               'Bar 1 shows a contribution of 1 from the first source. Sum the signed bar heights '
               'to recover the selected output. The horizontal labels identify sources.'],
     'answer': 'Coordinate 2 is 7.',
     'check': 'All weights are nonnegative and total one. The result must lie between 4 and 8.'},
 3: {'title': 'Keep the first source',
     'question': 'Use rows [[7], [9]] and weights [1, 0]. Find output coordinate 1.',
     'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
     'substitution': r"y_{1}=1\cdot 7+0\cdot 9=7+0=7",
     'reading': 'Hold coordinate 1 fixed. Sum weight times value over 2 sources.',
     'steps': ['Column 1 has Python index 0. Read only that column down the rows. This gives [7, '
               '9].',
               'Pair weights and entries in source order. The first product is 1 × 7 = 7.',
               'The other contributions are 0 × 9 = 0.',
               'Begin at zero and add each product. The successive totals are [7, 7]. These belong '
               'to one output coordinate.',
               'Bar 1 shows a contribution of 7 from the first source. Sum the signed bar heights '
               'to recover the selected output. The horizontal labels identify sources.'],
     'answer': 'Coordinate 1 is 7.',
     'check': 'All weights are nonnegative and total one. The result must lie between 7 and 9.'},
 4: {'title': 'Keep the last source',
     'question': 'Use rows [[0, 2], [8, 6]] and weights [0, 1]. Find output coordinate 2.',
     'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
     'substitution': r"y_{2}=0\cdot 2+1\cdot 6=0+6=6",
     'reading': 'Hold coordinate 2 fixed. Sum weight times value over 2 sources.',
     'steps': ['Column 2 has Python index 1. Read only that column down the rows. This gives [2, '
               '6].',
               'Pair weights and entries in source order. The first product is 0 × 2 = 0.',
               'The other contributions are 1 × 6 = 6.',
               'Begin at zero and add each product. The successive totals are [0, 6]. These belong '
               'to one output coordinate.',
               'Bar 1 shows a contribution of 0 from the first source. Sum the signed bar heights '
               'to recover the selected output. The horizontal labels identify sources.'],
     'answer': 'Coordinate 2 is 6.',
     'check': 'All weights are nonnegative and total one. The result must lie between 2 and 6.'},
 5: {'title': 'Three distinct sources',
     'question': 'Use rows [[1, 2], [4, 8], [3, 6]] and weights [0.2, 0.3, 0.5]. Find output '
                 'coordinate 2.',
     'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
     'substitution': r"y_{2}=0.2\cdot 2+0.3\cdot 8+0.5\cdot 6=0.4+2.4+3=5.8",
     'reading': 'Hold coordinate 2 fixed. Sum weight times value over 3 sources.',
     'steps': ['Column 2 has Python index 1. Read only that column down the rows. This gives [2, '
               '8, 6].',
               'Pair weights and entries in source order. The first product is 0.2 × 2 = 0.4.',
               'The other contributions are 0.3 × 8 = 2.4, 0.5 × 6 = 3.',
               'Begin at zero and add each product. The successive totals are [0.4, 2.8, 5.8]. '
               'These belong to one output coordinate.',
               'Bar 1 shows a contribution of 0.4 from the first source. Sum the signed bar '
               'heights to recover the selected output. The horizontal labels identify sources.'],
     'answer': 'Coordinate 2 is 5.8.',
     'check': 'All weights are nonnegative and total one. The result must lie between 2 and 8.'},
 6: {'title': 'Subtraction by weighting',
     'question': 'Use rows [[4, 5], [2, 1]] and weights [1, -1]. Find output coordinate 1.',
     'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
     'substitution': r"y_{1}=1\cdot 4+(-1)\cdot 2=4+(-2)=2",
     'reading': 'Hold coordinate 1 fixed. Sum weight times value over 2 sources.',
     'steps': ['Column 1 has Python index 0. Read only that column down the rows. This gives [4, '
               '2].',
               'Pair weights and entries in source order. The first product is 1 × 4 = 4.',
               'The other contributions are -1 × 2 = -2.',
               'Begin at zero and add each product. The successive totals are [4, 2]. These belong '
               'to one output coordinate.',
               'Bar 1 shows a contribution of 4 from the first source. Sum the signed bar heights '
               'to recover the selected output. The horizontal labels identify sources.'],
     'answer': 'Coordinate 1 is 2.',
     'check': 'The weights sum to 0. This is a general linear combination. The range bound for a '
              'probability mixture does not apply.'},
 7: {'title': 'Weights above one',
     'question': 'Use rows [[3], [5]] and weights [2, 1]. Find output coordinate 1.',
     'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
     'substitution': r"y_{1}=2\cdot 3+1\cdot 5=6+5=11",
     'reading': 'Hold coordinate 1 fixed. Sum weight times value over 2 sources.',
     'steps': ['Column 1 has Python index 0. Read only that column down the rows. This gives [3, '
               '5].',
               'Pair weights and entries in source order. The first product is 2 × 3 = 6.',
               'The other contributions are 1 × 5 = 5.',
               'Begin at zero and add each product. The successive totals are [6, 11]. These '
               'belong to one output coordinate.',
               'Bar 1 shows a contribution of 6 from the first source. Sum the signed bar heights '
               'to recover the selected output. The horizontal labels identify sources.'],
     'answer': 'Coordinate 1 is 11.',
     'check': 'The weights sum to 3. This is a general linear combination. The range bound for a '
              'probability mixture does not apply.'},
 8: {'title': 'Zero weights',
     'question': 'Use rows [[3], [2]] and weights [0, 0]. Find output coordinate 1.',
     'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
     'substitution': r"y_{1}=0\cdot 3+0\cdot 2=0+0=0",
     'reading': 'Hold coordinate 1 fixed. Sum weight times value over 2 sources.',
     'steps': ['Column 1 has Python index 0. Read only that column down the rows. This gives [3, '
               '2].',
               'Pair weights and entries in source order. The first product is 0 × 3 = 0.',
               'The other contributions are 0 × 2 = 0.',
               'Begin at zero and add each product. The successive totals are [0, 0]. These belong '
               'to one output coordinate.',
               'Bar 1 shows a contribution of 0 from the first source. Sum the signed bar heights '
               'to recover the selected output. The horizontal labels identify sources.'],
     'answer': 'Coordinate 1 is 0.',
     'check': 'The weights sum to 0. This is a general linear combination. The range bound for a '
              'probability mixture does not apply.'},
 9: {'title': 'A single source',
     'question': 'Use rows [[1, 5, 7]] and weights [1]. Find output coordinate 3.',
     'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
     'substitution': r"y_{3}=1\cdot 7=7",
     'reading': 'Hold coordinate 3 fixed. Sum weight times value over one source.',
     'steps': ['Column 3 has Python index 2. Read only that column down the rows. This gives [7].',
               'Pair weights and entries in source order. The first product is 1 × 7 = 7.',
               'There is one source. The first product already accounts for all available rows.',
               'Begin at zero and add each product. The successive totals are [7]. These belong to '
               'one output coordinate.',
               'Bar 1 shows a contribution of 7 from the first source. Sum the signed bar heights '
               'to recover the selected output. The horizontal labels identify sources.'],
     'answer': 'Coordinate 3 is 7.',
     'check': 'All weights are nonnegative and total one. The result must lie between 7 and 7.'},
 10: {'title': 'Two identical rows',
      'question': 'Use rows [[2, 7], [2, 7]] and weights [0.4, 0.6]. Find output coordinate 2.',
      'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
      'substitution': r"y_{2}=0.4\cdot 7+0.6\cdot 7=2.8+4.2=7",
      'reading': 'Hold coordinate 2 fixed. Sum weight times value over 2 sources.',
      'steps': ['Column 2 has Python index 1. Read only that column down the rows. This gives [7, '
                '7].',
                'Pair weights and entries in source order. The first product is 0.4 × 7 = 2.8.',
                'The other contributions are 0.6 × 7 = 4.2.',
                'Begin at zero and add each product. The successive totals are [2.8, 7]. These '
                'belong to one output coordinate.',
                'Bar 1 shows a contribution of 2.8 from the first source. Sum the signed bar '
                'heights to recover the selected output. The horizontal labels identify sources.'],
      'answer': 'Coordinate 2 is 7.',
      'check': 'All weights are nonnegative and total one. The result must lie between 7 and 7.'},
 11: {'title': 'Grade by subject',
      'question': 'Rows are quiz and exam scores. Columns are math and science. Use 30% quiz and '
                  '70% exam for science. Use rows [[60, 80], [80, 90]] and weights [0.3, 0.7]. '
                  'Find output coordinate 2.',
      'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
      'substitution': r"y_{2}=0.3\cdot 80+0.7\cdot 90=24+63=87",
      'reading': 'Hold coordinate 2 fixed. Sum weight times value over 2 sources.',
      'steps': ['Column 2 has Python index 1. Read only that column down the rows. This gives [80, '
                '90].',
                'Pair weights and entries in source order. The first product is 0.3 × 80 = 24.',
                'The other contributions are 0.7 × 90 = 63.',
                'Begin at zero and add each product. The successive totals are [24, 87]. These '
                'belong to one output coordinate.',
                'Bar 1 shows a contribution of 24 from the first source. Sum the signed bar '
                'heights to recover the selected output. The horizontal labels identify sources.'],
      'answer': 'Coordinate 2 is 87 points.',
      'check': 'All weights are nonnegative and total one. The result must lie between 80 and 90.'},
 12: {'title': 'Blended price',
      'question': 'Three goods make up 50%, 25% and 25% by mass. Each row gives dollars per '
                  'kilogram. Use rows [[10], [20], [30]] and weights [0.5, 0.25, 0.25]. Find '
                  'output coordinate 1.',
      'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
      'substitution': r"y_{1}=0.5\cdot 10+0.25\cdot 20+0.25\cdot 30=5+5+7.5=17.5",
      'reading': 'Hold coordinate 1 fixed. Sum weight times value over 3 sources.',
      'steps': ['Column 1 has Python index 0. Read only that column down the rows. This gives [10, '
                '20, 30].',
                'Pair weights and entries in source order. The first product is 0.5 × 10 = 5.',
                'The other contributions are 0.25 × 20 = 5, 0.25 × 30 = 7.5.',
                'Begin at zero and add each product. The successive totals are [5, 10, 17.5]. '
                'These belong to one output coordinate.',
                'Bar 1 shows a contribution of 5 from the first source. Sum the signed bar heights '
                'to recover the selected output. The horizontal labels identify sources.'],
      'answer': 'Coordinate 1 is 17.5 dollars per kg.',
      'check': 'All weights are nonnegative and total one. The result must lie between 10 and 30.'},
 13: {'title': 'Sensor fusion',
      'question': 'Rows are sensors. Columns are temperature and flow. Estimate temperature with '
                  'reliability weights. Use rows [[24, 11], [26, 12]] and weights [0.8, 0.2]. Find '
                  'output coordinate 1.',
      'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
      'substitution': r"y_{1}=0.8\cdot 24+0.2\cdot 26=19.2+5.2=24.4",
      'reading': 'Hold coordinate 1 fixed. Sum weight times value over 2 sources.',
      'steps': ['Column 1 has Python index 0. Read only that column down the rows. This gives [24, '
                '26].',
                'Pair weights and entries in source order. The first product is 0.8 × 24 = 19.2.',
                'The other contributions are 0.2 × 26 = 5.2.',
                'Begin at zero and add each product. The successive totals are [19.2, 24.4]. These '
                'belong to one output coordinate.',
                'Bar 1 shows a contribution of 19.2 from the first source. Sum the signed bar '
                'heights to recover the selected output. The horizontal labels identify sources.'],
      'answer': 'Coordinate 1 is 24.4 °C.',
      'check': 'All weights are nonnegative and total one. The result must lie between 24 and 26.'},
 14: {'title': 'Moving average',
      'question': 'The older delay gets 10% of the weight. The new delay gets 90%. Use rows [[12], '
                  '[20]] and weights [0.1, 0.9]. Find output coordinate 1.',
      'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
      'substitution': r"y_{1}=0.1\cdot 12+0.9\cdot 20=1.2+18=19.2",
      'reading': 'Hold coordinate 1 fixed. Sum weight times value over 2 sources.',
      'steps': ['Column 1 has Python index 0. Read only that column down the rows. This gives [12, '
                '20].',
                'Pair weights and entries in source order. The first product is 0.1 × 12 = 1.2.',
                'The other contributions are 0.9 × 20 = 18.',
                'Begin at zero and add each product. The successive totals are [1.2, 19.2]. These '
                'belong to one output coordinate.',
                'Bar 1 shows a contribution of 1.2 from the first source. Sum the signed bar '
                'heights to recover the selected output. The horizontal labels identify sources.'],
      'answer': 'Coordinate 1 is 19.2 ms.',
      'check': 'All weights are nonnegative and total one. The result must lie between 12 and 20.'},
 15: {'title': 'Context from two tokens',
      'question': 'A model averages two feature rows with fixed attention weights. Read feature '
                  'two. Use rows [[4, 2], [1, 5]] and weights [0.6, 0.4]. Find output coordinate '
                  '2.',
      'notation': r"y_c=\sum_{j=1}^{T}a_j\,v_{j,c}",
      'substitution': r"y_{2}=0.6\cdot 2+0.4\cdot 5=1.2+2=3.2",
      'reading': 'Hold coordinate 2 fixed. Sum weight times value over 2 sources.',
      'steps': ['Column 2 has Python index 1. Read only that column down the rows. This gives [2, '
                '5].',
                'Pair weights and entries in source order. The first product is 0.6 × 2 = 1.2.',
                'The other contributions are 0.4 × 5 = 2.',
                'Begin at zero and add each product. The successive totals are [1.2, 3.2]. These '
                'belong to one output coordinate.',
                'Bar 1 shows a contribution of 1.2 from the first source. Sum the signed bar '
                'heights to recover the selected output. The horizontal labels identify sources.'],
      'answer': 'Coordinate 2 is 3.2 feature units.',
      'check': 'All weights are nonnegative and total one. The result must lie between 2 and 5.'}}
