"""39   Geometric series

General notation
We say “A plus a times r plus a times r squared and so on equals a divided by one minus r, for absolute r less than one.”

This example
We say “S sub 6 adds 1, 0.5 and the remaining powers through 0.5 to the fifth power. The sum is 1.96875. The infinite sum is 2.”

OpenStax, Calculus 2, §5.2  Infinite series
"""

SOURCE = "https://openstax.org/books/calculus-volume-2/pages/5-2-infinite-series"

CARD_NOTATION = (
    r"a+ar+ar^2+\cdots=\frac{a}{1-r}",
    r"S_6=1+0.5+\cdots+0.5^5=1.96875,\quad S_\infty=2",
)


# %% 39.01  Halving terms
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_{5}=\sum_{k=0}^{4}1(0.5)^k=1.9375,\quad S_\infty=2
# We say “S sub 5 is the sum from k equals 0 through 4 of 1 times 0.5 to the power k. The
# partial sum equals 1.9375. The infinite sum equals 2.”
def example_01():
    """Use a = 1, r = 0.5. Sum 5 terms, then assess the infinite series."""
    a, r, count = 1, 0.5, 5
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# %% 39.02  Alternating signs
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_{4}=\sum_{k=0}^{3}2(-0.5)^k=1.25,\quad S_\infty\approx 1.33333
# We say “S sub 4 is the sum from k equals 0 through 3 of 2 times negative 0.5 to the power
# k. The partial sum equals 1.25. The infinite sum is about 1.33333.”
def example_02():
    """Use a = 2, r = -0.5. Sum 4 terms, then assess the infinite series."""
    a, r, count = 2, -0.5, 4
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# %% 39.03  A zero ratio
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_4=3+0+0+0=3,\quad S_\infty=3
# We say “Three plus zero plus zero plus zero equals 3. The infinite sum equals 3.”
def example_03():
    """Use a = 3, r = 0. Sum 4 terms, then assess the infinite series."""
    a, r, count = 3, 0, 4
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# %% 39.04  Negative starting term
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_{4}=\sum_{k=0}^{3}-2(0.25)^k=-2.65625,\quad S_\infty\approx -2.66667
# We say “S sub 4 is the sum from k equals 0 through 3 of negative 2 times 0.25 to the power
# k. The partial sum equals negative 2.65625. The infinite sum is about negative 2.66667.”
def example_04():
    """Use a = -2, r = 0.25. Sum 4 terms, then assess the infinite series."""
    a, r, count = -2, 0.25, 4
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# %% 39.05  Slow approach
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_{6}=\sum_{k=0}^{5}1(0.9)^k=4.68559,\quad S_\infty=10
# We say “S sub 6 is the sum from k equals 0 through 5 of 1 times 0.9 to the power k. The
# partial sum equals 4.68559. The infinite sum equals 10.”
def example_05():
    """Use a = 1, r = 0.9. Sum 6 terms, then assess the infinite series."""
    a, r, count = 1, 0.9, 6
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# %% 39.06  Slow oscillation
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_{5}=\sum_{k=0}^{4}1(-0.9)^k=0.8371,\quad S_\infty\approx 0.526316
# We say “S sub 5 is the sum from k equals 0 through 4 of 1 times negative 0.9 to the power
# k. The partial sum equals 0.8371. The infinite sum is about 0.526316.”
def example_06():
    """Use a = 1, r = -0.9. Sum 5 terms, then assess the infinite series."""
    a, r, count = 1, -0.9, 5
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# %% 39.07  No decay
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_{4}=\sum_{k=0}^{3}2(1)^k=8,\quad S_N\ \mathrm{diverges}
# We say “S sub 4 is the sum from k equals 0 through 3 of 2 times 1 to the power k. The
# partial sum equals 8. The infinite series diverges.”
def example_07():
    """Use a = 2, r = 1. Sum 4 terms, then assess the infinite series."""
    a, r, count = 2, 1, 4
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# %% 39.08  Alternating without decay
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_{5}=\sum_{k=0}^{4}1(-1)^k=1,\quad S_N\ \mathrm{diverges}
# We say “S sub 5 is the sum from k equals 0 through 4 of 1 times negative 1 to the power k.
# The partial sum equals 1. The infinite series diverges.”
def example_08():
    """Use a = 1, r = -1. Sum 5 terms, then assess the infinite series."""
    a, r, count = 1, -1, 5
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# %% 39.09  Growth
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_{4}=\sum_{k=0}^{3}1(2)^k=15,\quad S_N\ \mathrm{diverges}
# We say “S sub 4 is the sum from k equals 0 through 3 of 1 times 2 to the power k. The
# partial sum equals 15. The infinite series diverges.”
def example_09():
    """Use a = 1, r = 2. Sum 4 terms, then assess the infinite series."""
    a, r, count = 1, 2, 4
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# %% 39.10  All terms zero
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_{4}=\sum_{k=0}^{3}0(1)^k=0,\quad S_\infty=0
# We say “S sub 4 is the sum from k equals 0 through 3 of 0 times 1 to the power k. The
# partial sum equals 0. The infinite sum equals 0.”
def example_10():
    """Use a = 0, r = 1. Sum 4 terms, then assess the infinite series."""
    a, r, count = 0, 1, 4
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# %% 39.11  Repeated compression
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_{5}=\sum_{k=0}^{4}100(0.5)^k=193.75,\quad S_\infty=200
# We say “S sub 5 is the sum from k equals 0 through 4 of 100 times 0.5 to the power k. The
# partial sum equals 193.75. The infinite sum equals 200.”
def example_11():
    """An initial 100 MB layer is followed by layers half the size of the preceding layer. Use a = 100, r = 0.5. Sum 5 terms, then assess the infinite series."""
    a, r, count = 100, 0.5, 5
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# %% 39.12  Training schedule
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_{6}=\sum_{k=0}^{5}10(0.8)^k=36.8928,\quad S_\infty=50
# We say “S sub 6 is the sum from k equals 0 through 5 of 10 times 0.8 to the power k. The
# partial sum equals 36.8928. The infinite sum equals 50.”
def example_12():
    """The first training round lasts 10 minutes. Each later round takes 80% as long. Assume this pattern continues. Use a = 10, r = 0.8. Sum 6 terms, then assess the infinite series."""
    a, r, count = 10, 0.8, 6
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# %% 39.13  Diminishing retries
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_{4}=\sum_{k=0}^{3}40(0.25)^k=53.125,\quad S_\infty\approx 53.3333
# We say “S sub 4 is the sum from k equals 0 through 3 of 40 times 0.25 to the power k. The
# partial sum equals 53.125. The infinite sum is about 53.3333.”
def example_13():
    """A model predicts 40 retry jobs at first, with a quarter as many expected in each later round. Use a = 40, r = 0.25. Sum 4 terms, then assess the infinite series."""
    a, r, count = 40, 0.25, 4
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# %% 39.14  Layer thickness
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_{5}=\sum_{k=0}^{4}4(0.75)^k\approx 12.2031,\quad S_\infty=16
# We say “S sub 5 is the sum from k equals 0 through 4 of 4 times 0.75 to the power k. The
# partial sum is about 12.2031. The infinite sum equals 16.”
def example_14():
    """Start with a 4 mm layer. Each new layer has 75% of the last thickness. Use a = 4, r = 0.75. Sum 5 terms, then assess the infinite series."""
    a, r, count = 4, 0.75, 5
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# %% 39.15  Shorter intervals
# General notation  S_N=\sum_{k=0}^{N-1} ar^k
# We say “S sub N equals the sum from k equals zero through N minus one of a times r to the
# power k.”
# This example      S_{6}=\sum_{k=0}^{5}60(0.5)^k=118.125,\quad S_\infty=120
# We say “S sub 6 is the sum from k equals 0 through 5 of 60 times 0.5 to the power k. The
# partial sum equals 118.125. The infinite sum equals 120.”
def example_15():
    """Run for 60 seconds, then halve the duration on every later run. Use a = 60, r = 0.5. Sum 6 terms, then assess the infinite series."""
    a, r, count = 60, 0.5, 6
    partial = sum(a*r**k for k in range(count))
    limit = (a/(1-r) if abs(r) < 1
             else (0 if a == 0 else None))
    result = [partial, limit]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Halving terms',
     'question': 'Use a = 1, r = 0.5. Sum 5 terms, then assess the infinite series.',
     'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
     'substitution': r"S_{5}=\sum_{k=0}^{4}1(0.5)^k=1.9375,\quad S_\infty=2",
     'reading': 'Start at 1. Each later term is 0.5 times the previous one.',
     'steps': ['The first term uses exponent 0. Start at 1. Multiply by 0.5 to get 0.5. The next '
               'multiplication gives 0.25.',
               'Keep 5 terms, ending at exponent 4. Their values are [1, 0.5, 0.25, 0.125, '
               '0.0625]. The bars show cumulative sums at each count.',
               'Adding just those terms gives 1.9375. A claim about the full series needs an '
               'additional convergence argument.',
               'Multiply the sum by 0.5 and subtract. All shared terms cancel. The last correction '
               'after 5 terms is 0.03125 and tends to zero as the count grows.',
               'The absolute ratio is 0.5, below one. Divide 1 by 1 − 0.5 = 0.5. This gives a '
               'limiting sum of about 2.'],
     'answer': 'The first 5 terms give 1.9375. The limit is 2.',
     'check': 'The remaining signed tail starts at 0.03125. Its sum is about 0.0625, equal to the '
              'limit minus the partial sum.'},
 2: {'title': 'Alternating signs',
     'question': 'Use a = 2, r = -0.5. Sum 4 terms, then assess the infinite series.',
     'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
     'substitution': r"S_{4}=\sum_{k=0}^{3}2(-0.5)^k=1.25,\quad S_\infty\approx 1.33333",
     'reading': 'Start at 2. Each later term is -0.5 times the previous one.',
     'steps': ['The first term uses exponent 0. Start at 2. Multiply by -0.5 to get -1. The next '
               'multiplication gives 0.5.',
               'Keep 4 terms, ending at exponent 3. Their values are [2, -1, 0.5, -0.25]. The bars '
               'show cumulative sums at each count.',
               'Adding just those terms gives 1.25. A claim about the full series needs an '
               'additional convergence argument.',
               'Multiply the sum by -0.5 and subtract. All shared terms cancel. The last '
               'correction after 4 terms is 0.125 and tends to zero as the count grows.',
               'The absolute ratio is 0.5, below one. Divide 2 by 1 − (-0.5) = 1.5. This gives a '
               'limiting sum of about 1.33333.'],
     'answer': 'The first 4 terms give 1.25. The limit is 1.33333.',
     'check': 'The remaining signed tail starts at 0.125. Its sum is about 0.0833333, equal to the '
              'limit minus the partial sum.'},
 3: {'title': 'A zero ratio',
     'question': 'Use a = 3, r = 0. Sum 4 terms, then assess the infinite series.',
     'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
     'substitution': r"S_4=3+0+0+0=3,\quad S_\infty=3",
     'reading': 'Start at 3. Each later term is 0 times the previous one.',
     'steps': ['The first term uses exponent 0. Start at 3. Multiply by 0 to get 0. The next '
               'multiplication gives 0.',
               'Keep 4 terms, ending at exponent 3. Their values are [3, 0, 0, 0]. The bars show '
               'cumulative sums at each count.',
               'Adding just those terms gives 3. A claim about the full series needs an additional '
               'convergence argument.',
               'Multiply the sum by 0 and subtract. All shared terms cancel. The last correction '
               'after 4 terms is 0 and tends to zero as the count grows.',
               'The absolute ratio is 0, below one. Divide 3 by 1 − 0 = 1. This gives a limiting '
               'sum of about 3.'],
     'answer': 'The first 4 terms give 3. The limit is 3.',
     'check': 'The remaining signed tail starts at 0. Its sum is about 0, equal to the limit minus '
              'the partial sum.'},
 4: {'title': 'Negative starting term',
     'question': 'Use a = -2, r = 0.25. Sum 4 terms, then assess the infinite series.',
     'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
     'substitution': r"S_{4}=\sum_{k=0}^{3}-2(0.25)^k=-2.65625,\quad S_\infty\approx -2.66667",
     'reading': 'Start at -2. Each later term is 0.25 times the previous one.',
     'steps': ['The first term uses exponent 0. Start at -2. Multiply by 0.25 to get -0.5. The '
               'next multiplication gives -0.125.',
               'Keep 4 terms, ending at exponent 3. Their values are [-2, -0.5, -0.125, -0.03125]. '
               'The bars show cumulative sums at each count.',
               'Adding just those terms gives -2.65625. A claim about the full series needs an '
               'additional convergence argument.',
               'Multiply the sum by 0.25 and subtract. All shared terms cancel. The last '
               'correction after 4 terms is -0.0078125 and tends to zero as the count grows.',
               'The absolute ratio is 0.25, below one. Divide -2 by 1 − 0.25 = 0.75. This gives a '
               'limiting sum of about -2.66667.'],
     'answer': 'The first 4 terms give -2.65625. The limit is -2.66667.',
     'check': 'The remaining signed tail starts at -0.0078125. Its sum is about -0.0104167, equal '
              'to the limit minus the partial sum.'},
 5: {'title': 'Slow approach',
     'question': 'Use a = 1, r = 0.9. Sum 6 terms, then assess the infinite series.',
     'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
     'substitution': r"S_{6}=\sum_{k=0}^{5}1(0.9)^k=4.68559,\quad S_\infty=10",
     'reading': 'Start at 1. Each later term is 0.9 times the previous one.',
     'steps': ['The first term uses exponent 0. Start at 1. Multiply by 0.9 to get 0.9. The next '
               'multiplication gives 0.81.',
               'Keep 6 terms, ending at exponent 5. Their values are [1, 0.9, 0.81, 0.729, 0.6561, '
               '0.59049]. The bars show cumulative sums at each count.',
               'Adding just those terms gives 4.68559. A claim about the full series needs an '
               'additional convergence argument.',
               'Multiply the sum by 0.9 and subtract. All shared terms cancel. The last correction '
               'after 6 terms is 0.531441 and tends to zero as the count grows.',
               'The absolute ratio is 0.9, below one. Divide 1 by 1 − 0.9 = 0.1. This gives a '
               'limiting sum of about 10.'],
     'answer': 'The first 6 terms give 4.68559. The limit is 10.',
     'check': 'The remaining signed tail starts at 0.531441. Its sum is about 5.31441, equal to '
              'the limit minus the partial sum.'},
 6: {'title': 'Slow oscillation',
     'question': 'Use a = 1, r = -0.9. Sum 5 terms, then assess the infinite series.',
     'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
     'substitution': r"S_{5}=\sum_{k=0}^{4}1(-0.9)^k=0.8371,\quad S_\infty\approx 0.526316",
     'reading': 'Start at 1. Each later term is -0.9 times the previous one.',
     'steps': ['The first term uses exponent 0. Start at 1. Multiply by -0.9 to get -0.9. The next '
               'multiplication gives 0.81.',
               'Keep 5 terms, ending at exponent 4. Their values are [1, -0.9, 0.81, -0.729, '
               '0.6561]. The bars show cumulative sums at each count.',
               'Adding just those terms gives 0.8371. A claim about the full series needs an '
               'additional convergence argument.',
               'Multiply the sum by -0.9 and subtract. All shared terms cancel. The last '
               'correction after 5 terms is -0.59049 and tends to zero as the count grows.',
               'The absolute ratio is 0.9, below one. Divide 1 by 1 − (-0.9) = 1.9. This gives a '
               'limiting sum of about 0.526316.'],
     'answer': 'The first 5 terms give 0.8371. The limit is 0.526316.',
     'check': 'The remaining signed tail starts at -0.59049. Its sum is about -0.310784, equal to '
              'the limit minus the partial sum.'},
 7: {'title': 'No decay',
     'question': 'Use a = 2, r = 1. Sum 4 terms, then assess the infinite series.',
     'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
     'substitution': r"S_{4}=\sum_{k=0}^{3}2(1)^k=8,\quad S_N\ \mathrm{diverges}",
     'reading': 'Start at 2. Each later term is 1 times the previous one.',
     'steps': ['The first term uses exponent 0. Start at 2. Multiply by 1 to get 2. The next '
               'multiplication gives 2.',
               'Keep 4 terms, ending at exponent 3. Their values are [2, 2, 2, 2]. The bars show '
               'cumulative sums at each count.',
               'Adding just those terms gives 8. A claim about the full series needs an additional '
               'convergence argument.',
               'Convergence requires the terms themselves to approach zero. Their magnitudes here '
               'stay fixed or grow. The partial sums cannot have a finite limit.'],
     'answer': 'The finite sum is 8. The infinite series diverges.',
     'check': 'The next term is 2. Its magnitude is at least the magnitude of the first term.'},
 8: {'title': 'Alternating without decay',
     'question': 'Use a = 1, r = -1. Sum 5 terms, then assess the infinite series.',
     'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
     'substitution': r"S_{5}=\sum_{k=0}^{4}1(-1)^k=1,\quad S_N\ \mathrm{diverges}",
     'reading': 'Start at 1. Each later term is -1 times the previous one.',
     'steps': ['The first term uses exponent 0. Start at 1. Multiply by -1 to get -1. The next '
               'multiplication gives 1.',
               'Keep 5 terms, ending at exponent 4. Their values are [1, -1, 1, -1, 1]. The bars '
               'show cumulative sums at each count.',
               'Adding just those terms gives 1. A claim about the full series needs an additional '
               'convergence argument.',
               'Convergence requires the terms themselves to approach zero. Their magnitudes here '
               'stay fixed or grow. The partial sums cannot have a finite limit.'],
     'answer': 'The finite sum is 1. The infinite series diverges.',
     'check': 'The next term is -1. Its magnitude is at least the magnitude of the first term.'},
 9: {'title': 'Growth',
     'question': 'Use a = 1, r = 2. Sum 4 terms, then assess the infinite series.',
     'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
     'substitution': r"S_{4}=\sum_{k=0}^{3}1(2)^k=15,\quad S_N\ \mathrm{diverges}",
     'reading': 'Start at 1. Each later term is 2 times the previous one.',
     'steps': ['The first term uses exponent 0. Start at 1. Multiply by 2 to get 2. The next '
               'multiplication gives 4.',
               'Keep 4 terms, ending at exponent 3. Their values are [1, 2, 4, 8]. The bars show '
               'cumulative sums at each count.',
               'Adding just those terms gives 15. A claim about the full series needs an '
               'additional convergence argument.',
               'Convergence requires the terms themselves to approach zero. Their magnitudes here '
               'stay fixed or grow. The partial sums cannot have a finite limit.'],
     'answer': 'The finite sum is 15. The infinite series diverges.',
     'check': 'The next term is 16. Its magnitude is at least the magnitude of the first term.'},
 10: {'title': 'All terms zero',
      'question': 'Use a = 0, r = 1. Sum 4 terms, then assess the infinite series.',
      'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
      'substitution': r"S_{4}=\sum_{k=0}^{3}0(1)^k=0,\quad S_\infty=0",
      'reading': 'Start at 0. Each later term is 1 times the previous one.',
      'steps': ['The first term uses exponent 0. Start at 0. Multiply by 1 to get 0. The next '
                'multiplication gives 0.',
                'Keep 4 terms, ending at exponent 3. Their values are [0, 0, 0, 0]. The bars show '
                'cumulative sums at each count.',
                'Adding just those terms gives 0. A claim about the full series needs an '
                'additional convergence argument.',
                'Every term is zero. Every partial sum is therefore zero. The usual fraction has a '
                'zero denominator here, so reason directly from the terms.'],
      'answer': 'The finite and infinite sums are both zero.',
      'check': 'Multiplying zero by 1 gives zero again. This verifies every step by induction.'},
 11: {'title': 'Repeated compression',
      'question': 'An initial 100 MB layer is followed by layers half the size of the preceding '
                  'layer. Use a = 100, r = 0.5. Sum 5 terms, then assess the infinite series.',
      'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
      'substitution': r"S_{5}=\sum_{k=0}^{4}100(0.5)^k=193.75,\quad S_\infty=200",
      'reading': 'Start at 100. Each later term is 0.5 times the previous one.',
      'steps': ['The first term uses exponent 0. Start at 100. Multiply by 0.5 to get 50. The next '
                'multiplication gives 25.',
                'Keep 5 terms, ending at exponent 4. Their values are [100, 50, 25, 12.5, 6.25]. '
                'The bars show cumulative sums at each count.',
                'Adding just those terms gives 193.75. A claim about the full series needs an '
                'additional convergence argument.',
                'Multiply the sum by 0.5 and subtract. All shared terms cancel. The last '
                'correction after 5 terms is 3.125 and tends to zero as the count grows.',
                'The absolute ratio is 0.5, below one. Divide 100 by 1 − 0.5 = 0.5. This gives a '
                'limiting sum of about 200.'],
      'answer': 'The first 5 terms give 193.75 MB. The limit is 200 MB.',
      'check': 'The remaining signed tail starts at 3.125. Its sum is about 6.25, equal to the '
               'limit minus the partial sum.'},
 12: {'title': 'Training schedule',
      'question': 'The first training round lasts 10 minutes. Each later round takes 80% as long. '
                  'Assume this pattern continues. Use a = 10, r = 0.8. Sum 6 terms, then assess '
                  'the infinite series.',
      'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
      'substitution': r"S_{6}=\sum_{k=0}^{5}10(0.8)^k=36.8928,\quad S_\infty=50",
      'reading': 'Start at 10. Each later term is 0.8 times the previous one.',
      'steps': ['The first term uses exponent 0. Start at 10. Multiply by 0.8 to get 8. The next '
                'multiplication gives 6.4.',
                'Keep 6 terms, ending at exponent 5. Their values are [10, 8, 6.4, 5.12, 4.096, '
                '3.2768]. The bars show cumulative sums at each count.',
                'Adding just those terms gives 36.8928. A claim about the full series needs an '
                'additional convergence argument.',
                'Multiply the sum by 0.8 and subtract. All shared terms cancel. The last '
                'correction after 6 terms is 2.62144 and tends to zero as the count grows.',
                'The absolute ratio is 0.8, below one. Divide 10 by 1 − 0.8 = 0.2. This gives a '
                'limiting sum of about 50.'],
      'answer': 'The first 6 terms give 36.8928 minutes. The limit is 50 minutes.',
      'check': 'The remaining signed tail starts at 2.62144. Its sum is about 13.1072, equal to '
               'the limit minus the partial sum.'},
 13: {'title': 'Diminishing retries',
      'question': 'A model predicts 40 retry jobs at first, with a quarter as many expected in '
                  'each later round. Use a = 40, r = 0.25. Sum 4 terms, then assess the infinite '
                  'series.',
      'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
      'substitution': r"S_{4}=\sum_{k=0}^{3}40(0.25)^k=53.125,\quad S_\infty\approx 53.3333",
      'reading': 'Start at 40. Each later term is 0.25 times the previous one.',
      'steps': ['The first term uses exponent 0. Start at 40. Multiply by 0.25 to get 10. The next '
                'multiplication gives 2.5.',
                'Keep 4 terms, ending at exponent 3. Their values are [40, 10, 2.5, 0.625]. The '
                'bars show cumulative sums at each count.',
                'Adding just those terms gives 53.125. A claim about the full series needs an '
                'additional convergence argument.',
                'Multiply the sum by 0.25 and subtract. All shared terms cancel. The last '
                'correction after 4 terms is 0.15625 and tends to zero as the count grows.',
                'The absolute ratio is 0.25, below one. Divide 40 by 1 − 0.25 = 0.75. This gives a '
                'limiting sum of about 53.3333.'],
      'answer': 'The first 4 terms give 53.125 expected jobs. The limit is 53.3333 expected jobs.',
      'check': 'The remaining signed tail starts at 0.15625. Its sum is about 0.208333, equal to '
               'the limit minus the partial sum.'},
 14: {'title': 'Layer thickness',
      'question': 'Start with a 4 mm layer. Each new layer has 75% of the last thickness. Use a = '
                  '4, r = 0.75. Sum 5 terms, then assess the infinite series.',
      'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
      'substitution': r"S_{5}=\sum_{k=0}^{4}4(0.75)^k\approx 12.2031,\quad S_\infty=16",
      'reading': 'Start at 4. Each later term is 0.75 times the previous one.',
      'steps': ['The first term uses exponent 0. Start at 4. Multiply by 0.75 to get 3. The next '
                'multiplication gives 2.25.',
                'Keep 5 terms, ending at exponent 4. Their values are [4, 3, 2.25, 1.6875, '
                '1.26562]. The bars show cumulative sums at each count.',
                'Adding just those terms gives 12.2031. A claim about the full series needs an '
                'additional convergence argument.',
                'Multiply the sum by 0.75 and subtract. All shared terms cancel. The last '
                'correction after 5 terms is 0.949219 and tends to zero as the count grows.',
                'The absolute ratio is 0.75, below one. Divide 4 by 1 − 0.75 = 0.25. This gives a '
                'limiting sum of about 16.'],
      'answer': 'The first 5 terms give 12.2031 mm. The limit is 16 mm.',
      'check': 'The remaining signed tail starts at 0.949219. Its sum is about 3.79688, equal to '
               'the limit minus the partial sum.'},
 15: {'title': 'Shorter intervals',
      'question': 'Run for 60 seconds, then halve the duration on every later run. Use a = 60, r = '
                  '0.5. Sum 6 terms, then assess the infinite series.',
      'notation': r"S_N=\sum_{k=0}^{N-1} ar^k",
      'substitution': r"S_{6}=\sum_{k=0}^{5}60(0.5)^k=118.125,\quad S_\infty=120",
      'reading': 'Start at 60. Each later term is 0.5 times the previous one.',
      'steps': ['The first term uses exponent 0. Start at 60. Multiply by 0.5 to get 30. The next '
                'multiplication gives 15.',
                'Keep 6 terms, ending at exponent 5. Their values are [60, 30, 15, 7.5, 3.75, '
                '1.875]. The bars show cumulative sums at each count.',
                'Adding just those terms gives 118.125. A claim about the full series needs an '
                'additional convergence argument.',
                'Multiply the sum by 0.5 and subtract. All shared terms cancel. The last '
                'correction after 6 terms is 0.9375 and tends to zero as the count grows.',
                'The absolute ratio is 0.5, below one. Divide 60 by 1 − 0.5 = 0.5. This gives a '
                'limiting sum of about 120.'],
      'answer': 'The first 6 terms give 118.125 seconds. The limit is 120 seconds.',
      'check': 'The remaining signed tail starts at 0.9375. Its sum is about 1.875, equal to the '
               'limit minus the partial sum.'}}
