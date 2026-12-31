"""09   Binomial theorem

General notation
We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n choose k times a to the power n minus k times b to the k.”

This example
We say “Two plus 1, all cubed, expands to 8 plus 12 plus 6 plus 1, which equals 27.”

OpenStax, Algebra and Trigonometry 2e, §13.6  Binomial theorem
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/13-6-binomial-theorem"

CARD_NOTATION = (
    r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
    r"(2+1)^3=8+12+6+1=27",
)


# %% 09.01  Square of a sum
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (2+1)^{2}=4+4+1=9
# We say “The quantity 2 plus 1, raised to 2, equals 4 plus 4 plus 1 equals 9.”
def example_01():
    """Expand (2 + 1) to power 2."""
    import math
    a, b, n = 2, 1, 2
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# %% 09.02  Cube of a sum
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (1+2)^{3}=1+6+12+8=27
# We say “The quantity 1 plus 2, raised to 3, equals 1 plus 6 plus 12 plus 8 equals 27.”
def example_02():
    """Expand (1 + 2) to power 3."""
    import math
    a, b, n = 1, 2, 3
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# %% 09.03  Subtract inside a square
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (3+(-1))^{2}=9+(-6)+1=4
# We say “The quantity 3 plus negative 1, raised to 2, equals 9 plus negative 6 plus 1
# equals 4.”
def example_03():
    """Expand (3 + (-1)) to power 2."""
    import math
    a, b, n = 3, -1, 2
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# %% 09.04  Fourth power
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (1+1)^{4}=1+4+6+4+1=16
# We say “The quantity 1 plus 1, raised to 4, equals 1 plus 4 plus 6 plus 4 plus 1 equals
# 16.”
def example_04():
    """Expand (1 + 1) to power 4."""
    import math
    a, b, n = 1, 1, 4
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# %% 09.05  Zeroth power
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (5+2)^{0}=1=1
# We say “The quantity 5 plus 2, raised to 0, equals 1.”
def example_05():
    """Expand (5 + 2) to power 0."""
    import math
    a, b, n = 5, 2, 0
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# %% 09.06  A vanishing term
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (4+0)^{3}=64+0+0+0=64
# We say “The quantity 4 plus 0, raised to 3, equals 64 plus 0 plus 0 plus 0 equals 64.”
def example_06():
    """Expand (4 + 0) to power 3."""
    import math
    a, b, n = 4, 0, 3
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# %% 09.07  A signed cube
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (-2+1)^{3}=(-8)+12+(-6)+1=-1
# We say “The quantity negative 2 plus 1, raised to 3, equals negative 8 plus 12 plus
# negative 6 plus 1 equals negative 1.”
def example_07():
    """Expand (-2 + 1) to power 3."""
    import math
    a, b, n = -2, 1, 3
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# %% 09.08  Fractional parts
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (0.5+0.5)^{2}=0.25+0.5+0.25=1
# We say “The quantity 0.5 plus 0.5, raised to 2, equals 0.25 plus 0.5 plus 0.25 equals 1.”
def example_08():
    """Expand (0.5 + 0.5) to power 2."""
    import math
    a, b, n = 0.5, 0.5, 2
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# %% 09.09  Exact cancellation
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (1+(-1))^{4}=1+(-4)+6+(-4)+1=0
# We say “The quantity 1 plus negative 1, raised to 4, equals 1 plus negative 4 plus 6 plus
# negative 4 plus 1 equals 0.”
def example_09():
    """Expand (1 + (-1)) to power 4."""
    import math
    a, b, n = 1, -1, 4
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# %% 09.10  Unequal terms
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (2+3)^{4}=16+96+216+216+81=625
# We say “The quantity 2 plus 3, raised to 4, equals 16 plus 96 plus 216 plus 216 plus 81
# equals 625.”
def example_10():
    """Expand (2 + 3) to power 4."""
    import math
    a, b, n = 2, 3, 4
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# %% 09.11  Three menu choices
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (2+1)^{3}=8+12+6+1=27
# We say “The quantity 2 plus 1, raised to 3, equals 8 plus 12 plus 6 plus 1 equals 27.”
def example_11():
    """For each of three independent course slots, choose one of two regular items or one special. Expand (2 + 1) to power 3."""
    import math
    a, b, n = 2, 1, 3
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# %% 09.12  Extend a square
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (3+2)^{2}=9+12+4=25
# We say “The quantity 3 plus 2, raised to 2, equals 9 plus 12 plus 4 equals 25.”
def example_12():
    """Increase a square’s side from 3 m to 5 m by adding 2 m. Find its new area. Expand (3 + 2) to power 2."""
    import math
    a, b, n = 3, 2, 2
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# %% 09.13  Switch states
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (1+1)^{5}=1+5+10+10+5+1=32
# We say “The quantity 1 plus 1, raised to 5, equals 1 plus 5 plus 10 plus 10 plus 5 plus 1
# equals 32.”
def example_13():
    """Five labeled switches each have one on state and one off state. Expand (1 + 1) to power 5."""
    import math
    a, b, n = 1, 1, 5
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# %% 09.14  Three annual increases
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (1+0.1)^{3}=1+0.3+0.03+0.001=1.331
# We say “The quantity 1 plus 0.1, raised to 3, equals 1 plus 0.3 plus 0.03 plus 0.001
# equals 1.331.”
def example_14():
    """A subscription cost rises by 10% for three consecutive years. Find the total multiplier. Expand (1 + 0.1) to power 3."""
    import math
    a, b, n = 1, 0.1, 3
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# %% 09.15  Three-character labels
# General notation  (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero through n of n
# choose k times a to the power n minus k times b to the k.”
# This example      (4+1)^{3}=64+48+12+1=125
# We say “The quantity 4 plus 1, raised to 3, equals 64 plus 48 plus 12 plus 1 equals 125.”
def example_15():
    """At each position choose one of four letters or one separator. Repetition is allowed. Expand (4 + 1) to power 3."""
    import math
    a, b, n = 4, 1, 3
    result = 0
    for k in range(n + 1):
        result += math.comb(n, k) * a**(n-k) * b**k
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Square of a sum',
     'question': 'Expand (2 + 1) to power 2.',
     'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
     'substitution': r"(2+1)^{2}=4+4+1=9",
     'reading': 'Raise the entire sum of 2 and 1 to the power 2.',
     'steps': ['Use k to count how often we select b. The possible counts run from 0 to 2, so '
               'there are 3 terms.',
               'For k = 0, take only a factors. This gives 4. An exponent of zero contributes a '
               'factor of one in this expansion.',
               'For k = 1, choose one of 2 slots for b. The term is 2 × 2^1 × 1 = 4.',
               'The coefficients in order are [1, 2, 1]. For each k multiply its coefficient by a '
               'raised to 2 − k and b raised to k.',
               'The signed terms are [4, 4, 1]. Add them in order. The running sums are [4, 8, 9].',
               'At k = 0 the term has height 4. Read each signed height once. Terms below zero '
               'subtract from the running total. A zero term has no visible height.'],
     'answer': 'The expansion gives 9.',
     'check': 'Add inside the parentheses first. Raising 3 to power 2 gives 9.'},
 2: {'title': 'Cube of a sum',
     'question': 'Expand (1 + 2) to power 3.',
     'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
     'substitution': r"(1+2)^{3}=1+6+12+8=27",
     'reading': 'Raise the entire sum of 1 and 2 to the power 3.',
     'steps': ['Use k to count how often we select b. The possible counts run from 0 to 3, so '
               'there are 4 terms.',
               'For k = 0, take only a factors. This gives 1. An exponent of zero contributes a '
               'factor of one in this expansion.',
               'For k = 1, choose one of 3 slots for b. The term is 3 × 1^2 × 2 = 6.',
               'The coefficients in order are [1, 3, 3, 1]. For each k multiply its coefficient by '
               'a raised to 3 − k and b raised to k.',
               'The signed terms are [1, 6, 12, 8]. Add them in order. The running sums are [1, 7, '
               '19, 27].',
               'At k = 0 the term has height 1. Read each signed height once. Terms below zero '
               'subtract from the running total. A zero term has no visible height.'],
     'answer': 'The expansion gives 27.',
     'check': 'Add inside the parentheses first. Raising 3 to power 3 gives 27.'},
 3: {'title': 'Subtract inside a square',
     'question': 'Expand (3 + (-1)) to power 2.',
     'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
     'substitution': r"(3+(-1))^{2}=9+(-6)+1=4",
     'reading': 'Raise the entire sum of 3 and -1 to the power 2.',
     'steps': ['Use k to count how often we select b. The possible counts run from 0 to 2, so '
               'there are 3 terms.',
               'For k = 0, take only a factors. This gives 9. An exponent of zero contributes a '
               'factor of one in this expansion.',
               'For k = 1, choose one of 2 slots for b. The term is 2 × 3^1 × (-1) = -6.',
               'The coefficients in order are [1, 2, 1]. For each k multiply its coefficient by a '
               'raised to 2 − k and b raised to k.',
               'The signed terms are [9, -6, 1]. Add them in order. The running sums are [9, 3, '
               '4].',
               'At k = 0 the term has height 9. Read each signed height once. Terms below zero '
               'subtract from the running total. A zero term has no visible height.'],
     'answer': 'The expansion gives 4.',
     'check': 'Add inside the parentheses first. Raising 2 to power 2 gives 4.'},
 4: {'title': 'Fourth power',
     'question': 'Expand (1 + 1) to power 4.',
     'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
     'substitution': r"(1+1)^{4}=1+4+6+4+1=16",
     'reading': 'Raise the entire sum of 1 and 1 to the power 4.',
     'steps': ['Use k to count how often we select b. The possible counts run from 0 to 4, so '
               'there are 5 terms.',
               'For k = 0, take only a factors. This gives 1. An exponent of zero contributes a '
               'factor of one in this expansion.',
               'For k = 1, choose one of 4 slots for b. The term is 4 × 1^3 × 1 = 4.',
               'The coefficients in order are [1, 4, 6, 4, 1]. For each k multiply its coefficient '
               'by a raised to 4 − k and b raised to k.',
               'The signed terms are [1, 4, 6, 4, 1]. Add them in order. The running sums are [1, '
               '5, 11, 15, 16].',
               'At k = 0 the term has height 1. Read each signed height once. Terms below zero '
               'subtract from the running total. A zero term has no visible height.'],
     'answer': 'The expansion gives 16.',
     'check': 'Add inside the parentheses first. Raising 2 to power 4 gives 16.'},
 5: {'title': 'Zeroth power',
     'question': 'Expand (5 + 2) to power 0.',
     'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
     'substitution': r"(5+2)^{0}=1=1",
     'reading': 'Raise the entire sum of 5 and 2 to the power 0.',
     'steps': ['Use k to count how often we select b. The possible counts run from 0 to 0, so '
               'there is one term.',
               'For k = 0, take only a factors. This gives 1. An exponent of zero contributes a '
               'factor of one in this expansion.',
               'There are no slots to fill. Exactly one empty selection is possible. Its product '
               'is one.',
               'The coefficients in order are [1]. For each k multiply its coefficient by a raised '
               'to 0 − k and b raised to k.',
               'The signed terms are [1]. Add them in order. The running sums are [1].',
               'At k = 0 the term has height 1. Read each signed height once. Terms below zero '
               'subtract from the running total. A zero term has no visible height.'],
     'answer': 'The expansion gives 1.',
     'check': 'Add inside the parentheses first. Raising 7 to power 0 gives 1.'},
 6: {'title': 'A vanishing term',
     'question': 'Expand (4 + 0) to power 3.',
     'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
     'substitution': r"(4+0)^{3}=64+0+0+0=64",
     'reading': 'Raise the entire sum of 4 and 0 to the power 3.',
     'steps': ['Use k to count how often we select b. The possible counts run from 0 to 3, so '
               'there are 4 terms.',
               'For k = 0, take only a factors. This gives 64. An exponent of zero contributes a '
               'factor of one in this expansion.',
               'For k = 1, choose one of 3 slots for b. The term is 3 × 4^2 × 0 = 0.',
               'The coefficients in order are [1, 3, 3, 1]. For each k multiply its coefficient by '
               'a raised to 3 − k and b raised to k.',
               'The signed terms are [64, 0, 0, 0]. Add them in order. The running sums are [64, '
               '64, 64, 64].',
               'At k = 0 the term has height 64. Read each signed height once. Terms below zero '
               'subtract from the running total. A zero term has no visible height.'],
     'answer': 'The expansion gives 64.',
     'check': 'Add inside the parentheses first. Raising 4 to power 3 gives 64.'},
 7: {'title': 'A signed cube',
     'question': 'Expand (-2 + 1) to power 3.',
     'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
     'substitution': r"(-2+1)^{3}=(-8)+12+(-6)+1=-1",
     'reading': 'Raise the entire sum of -2 and 1 to the power 3.',
     'steps': ['Use k to count how often we select b. The possible counts run from 0 to 3, so '
               'there are 4 terms.',
               'For k = 0, take only a factors. This gives -8. An exponent of zero contributes a '
               'factor of one in this expansion.',
               'For k = 1, choose one of 3 slots for b. The term is 3 × (-2)^2 × 1 = 12.',
               'The coefficients in order are [1, 3, 3, 1]. For each k multiply its coefficient by '
               'a raised to 3 − k and b raised to k.',
               'The signed terms are [-8, 12, -6, 1]. Add them in order. The running sums are [-8, '
               '4, -2, -1].',
               'At k = 0 the term has height -8. Read each signed height once. Terms below zero '
               'subtract from the running total. A zero term has no visible height.'],
     'answer': 'The expansion gives -1.',
     'check': 'Add inside the parentheses first. Raising -1 to power 3 gives -1.'},
 8: {'title': 'Fractional parts',
     'question': 'Expand (0.5 + 0.5) to power 2.',
     'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
     'substitution': r"(0.5+0.5)^{2}=0.25+0.5+0.25=1",
     'reading': 'Raise the entire sum of 0.5 and 0.5 to the power 2.',
     'steps': ['Use k to count how often we select b. The possible counts run from 0 to 2, so '
               'there are 3 terms.',
               'For k = 0, take only a factors. This gives 0.25. An exponent of zero contributes a '
               'factor of one in this expansion.',
               'For k = 1, choose one of 2 slots for b. The term is 2 × 0.5^1 × 0.5 = 0.5.',
               'The coefficients in order are [1, 2, 1]. For each k multiply its coefficient by a '
               'raised to 2 − k and b raised to k.',
               'The signed terms are [0.25, 0.5, 0.25]. Add them in order. The running sums are '
               '[0.25, 0.75, 1].',
               'At k = 0 the term has height 0.25. Read each signed height once. Terms below zero '
               'subtract from the running total. A zero term has no visible height.'],
     'answer': 'The expansion gives 1.',
     'check': 'Add inside the parentheses first. Raising 1 to power 2 gives 1.'},
 9: {'title': 'Exact cancellation',
     'question': 'Expand (1 + (-1)) to power 4.',
     'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
     'substitution': r"(1+(-1))^{4}=1+(-4)+6+(-4)+1=0",
     'reading': 'Raise the entire sum of 1 and -1 to the power 4.',
     'steps': ['Use k to count how often we select b. The possible counts run from 0 to 4, so '
               'there are 5 terms.',
               'For k = 0, take only a factors. This gives 1. An exponent of zero contributes a '
               'factor of one in this expansion.',
               'For k = 1, choose one of 4 slots for b. The term is 4 × 1^3 × (-1) = -4.',
               'The coefficients in order are [1, 4, 6, 4, 1]. For each k multiply its coefficient '
               'by a raised to 4 − k and b raised to k.',
               'The signed terms are [1, -4, 6, -4, 1]. Add them in order. The running sums are '
               '[1, -3, 3, -1, 0].',
               'At k = 0 the term has height 1. Read each signed height once. Terms below zero '
               'subtract from the running total. A zero term has no visible height.'],
     'answer': 'The expansion gives 0.',
     'check': 'Add inside the parentheses first. Raising 0 to power 4 gives 0.'},
 10: {'title': 'Unequal terms',
      'question': 'Expand (2 + 3) to power 4.',
      'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
      'substitution': r"(2+3)^{4}=16+96+216+216+81=625",
      'reading': 'Raise the entire sum of 2 and 3 to the power 4.',
      'steps': ['Use k to count how often we select b. The possible counts run from 0 to 4, so '
                'there are 5 terms.',
                'For k = 0, take only a factors. This gives 16. An exponent of zero contributes a '
                'factor of one in this expansion.',
                'For k = 1, choose one of 4 slots for b. The term is 4 × 2^3 × 3 = 96.',
                'The coefficients in order are [1, 4, 6, 4, 1]. For each k multiply its '
                'coefficient by a raised to 4 − k and b raised to k.',
                'The signed terms are [16, 96, 216, 216, 81]. Add them in order. The running sums '
                'are [16, 112, 328, 544, 625].',
                'At k = 0 the term has height 16. Read each signed height once. Terms below zero '
                'subtract from the running total. A zero term has no visible height.'],
      'answer': 'The expansion gives 625.',
      'check': 'Add inside the parentheses first. Raising 5 to power 4 gives 625.'},
 11: {'title': 'Three menu choices',
      'question': 'For each of three independent course slots, choose one of two regular items or '
                  'one special. Expand (2 + 1) to power 3.',
      'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
      'substitution': r"(2+1)^{3}=8+12+6+1=27",
      'reading': 'Raise the entire sum of 2 and 1 to the power 3.',
      'steps': ['Use k to count how often we select b. The possible counts run from 0 to 3, so '
                'there are 4 terms.',
                'For k = 0, take only a factors. This gives 8. An exponent of zero contributes a '
                'factor of one in this expansion.',
                'For k = 1, choose one of 3 slots for b. The term is 3 × 2^2 × 1 = 12.',
                'The coefficients in order are [1, 3, 3, 1]. For each k multiply its coefficient '
                'by a raised to 3 − k and b raised to k.',
                'The signed terms are [8, 12, 6, 1]. Add them in order. The running sums are [8, '
                '20, 26, 27].',
                'At k = 0 the term has height 8. Read each signed height once. Terms below zero '
                'subtract from the running total. A zero term has no visible height.'],
      'answer': 'The expansion gives 27 menus.',
      'check': 'Add inside the parentheses first. Raising 3 to power 3 gives 27.'},
 12: {'title': 'Extend a square',
      'question': 'Increase a square’s side from 3 m to 5 m by adding 2 m. Find its new area. '
                  'Expand (3 + 2) to power 2.',
      'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
      'substitution': r"(3+2)^{2}=9+12+4=25",
      'reading': 'Raise the entire sum of 3 and 2 to the power 2.',
      'steps': ['Use k to count how often we select b. The possible counts run from 0 to 2, so '
                'there are 3 terms.',
                'For k = 0, take only a factors. This gives 9. An exponent of zero contributes a '
                'factor of one in this expansion.',
                'For k = 1, choose one of 2 slots for b. The term is 2 × 3^1 × 2 = 12.',
                'The coefficients in order are [1, 2, 1]. For each k multiply its coefficient by a '
                'raised to 2 − k and b raised to k.',
                'The signed terms are [9, 12, 4]. Add them in order. The running sums are [9, 21, '
                '25].',
                'At k = 0 the term has height 9. Read each signed height once. Terms below zero '
                'subtract from the running total. A zero term has no visible height.'],
      'answer': 'The expansion gives 25 m².',
      'check': 'Add inside the parentheses first. Raising 5 to power 2 gives 25.'},
 13: {'title': 'Switch states',
      'question': 'Five labeled switches each have one on state and one off state. Expand (1 + 1) '
                  'to power 5.',
      'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
      'substitution': r"(1+1)^{5}=1+5+10+10+5+1=32",
      'reading': 'Raise the entire sum of 1 and 1 to the power 5.',
      'steps': ['Use k to count how often we select b. The possible counts run from 0 to 5, so '
                'there are 6 terms.',
                'For k = 0, take only a factors. This gives 1. An exponent of zero contributes a '
                'factor of one in this expansion.',
                'For k = 1, choose one of 5 slots for b. The term is 5 × 1^4 × 1 = 5.',
                'The coefficients in order are [1, 5, 10, 10, 5, 1]. For each k multiply its '
                'coefficient by a raised to 5 − k and b raised to k.',
                'The signed terms are [1, 5, 10, 10, 5, 1]. Add them in order. The running sums '
                'are [1, 6, 16, 26, 31, 32].',
                'At k = 0 the term has height 1. Read each signed height once. Terms below zero '
                'subtract from the running total. A zero term has no visible height.'],
      'answer': 'The expansion gives 32 states.',
      'check': 'Add inside the parentheses first. Raising 2 to power 5 gives 32.'},
 14: {'title': 'Three annual increases',
      'question': 'A subscription cost rises by 10% for three consecutive years. Find the total '
                  'multiplier. Expand (1 + 0.1) to power 3.',
      'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
      'substitution': r"(1+0.1)^{3}=1+0.3+0.03+0.001=1.331",
      'reading': 'Raise the entire sum of 1 and 0.1 to the power 3.',
      'steps': ['Use k to count how often we select b. The possible counts run from 0 to 3, so '
                'there are 4 terms.',
                'For k = 0, take only a factors. This gives 1. An exponent of zero contributes a '
                'factor of one in this expansion.',
                'For k = 1, choose one of 3 slots for b. The term is 3 × 1^2 × 0.1 = 0.3.',
                'The coefficients in order are [1, 3, 3, 1]. For each k multiply its coefficient '
                'by a raised to 3 − k and b raised to k.',
                'The signed terms are [1, 0.3, 0.03, 0.001]. Add them in order. The running sums '
                'are [1, 1.3, 1.33, 1.331].',
                'At k = 0 the term has height 1. Read each signed height once. Terms below zero '
                'subtract from the running total. A zero term has no visible height.'],
      'answer': 'The expansion gives 1.331 times the original cost.',
      'check': 'Add inside the parentheses first. Raising 1.1 to power 3 gives 1.331.'},
 15: {'title': 'Three-character labels',
      'question': 'At each position choose one of four letters or one separator. Repetition is '
                  'allowed. Expand (4 + 1) to power 3.',
      'notation': r"(a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k",
      'substitution': r"(4+1)^{3}=64+48+12+1=125",
      'reading': 'Raise the entire sum of 4 and 1 to the power 3.',
      'steps': ['Use k to count how often we select b. The possible counts run from 0 to 3, so '
                'there are 4 terms.',
                'For k = 0, take only a factors. This gives 64. An exponent of zero contributes a '
                'factor of one in this expansion.',
                'For k = 1, choose one of 3 slots for b. The term is 3 × 4^2 × 1 = 48.',
                'The coefficients in order are [1, 3, 3, 1]. For each k multiply its coefficient '
                'by a raised to 3 − k and b raised to k.',
                'The signed terms are [64, 48, 12, 1]. Add them in order. The running sums are '
                '[64, 112, 124, 125].',
                'At k = 0 the term has height 64. Read each signed height once. Terms below zero '
                'subtract from the running total. A zero term has no visible height.'],
      'answer': 'The expansion gives 125 labels.',
      'check': 'Add inside the parentheses first. Raising 5 to power 3 gives 125.'}}
