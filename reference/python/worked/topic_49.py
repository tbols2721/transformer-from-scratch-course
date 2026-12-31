"""49   Holes and asymptotes

General notation
We say “Y equals a divided by the quantity x minus h, plus b. The input x cannot equal h.”

This example
We say “y equals 1 over x. At negative 1 the output is negative 1. At 1 the output is 1. Zero is excluded.”

OpenStax, Algebra and Trigonometry 2e, §5.6  Rational functions
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/5-6-rational-functions"

CARD_NOTATION = (
    r"y=\frac{a}{x-h}+b,\quad x\ne h",
    r"y=1/x,\quad f(-1)=-1,\quad f(1)=1,\quad x\ne0",
)


# %% 49.01  Remove one point
# General notation  y=\frac{(x-h)(ax+b)}{x-h},\quad x\ne h
# We say “y equals the product of x minus h and a x plus b, divided by x minus h. The input
# x cannot equal h.”
# This example      y=\frac{(x-1)(x+1)}{x-1}=x+1,\quad x\ne 1
# We say “Cancel the common factor x minus 1. This leaves y equals x plus 1. The input must
# differ from 1.”
def example_01():
    """Graph ((x − 1) × (x + 1)) / (x − 1)."""
    h, a, b = 1, 1, 1
    xs = [h - 1, h, h + 1]
    result = [None if x == h else a*x+b for x in xs]
    return result


# %% 49.02  An exclusion left of zero
# General notation  y=\frac{(x-h)(ax+b)}{x-h},\quad x\ne h
# We say “y equals the product of x minus h and a x plus b, divided by x minus h. The input
# x cannot equal h.”
# This example      y=\frac{(x-(-2))(x-1)}{x-(-2)}=x-1,\quad x\ne -2
# We say “Cancel the common factor x minus negative 2. This leaves y equals x minus 1. The
# input must differ from negative 2.”
def example_02():
    """Graph ((x − (-2)) × (x − 1)) / (x − (-2))."""
    h, a, b = -2, 1, -1
    xs = [h - 1, h, h + 1]
    result = [None if x == h else a*x+b for x in xs]
    return result


# %% 49.03  A missing intercept
# General notation  y=\frac{(x-h)(ax+b)}{x-h},\quad x\ne h
# We say “y equals the product of x minus h and a x plus b, divided by x minus h. The input
# x cannot equal h.”
# This example      y=\frac{(x-0)(2x+3)}{x-0}=2x+3,\quad x\ne 0
# We say “Cancel the common factor x minus 0. This leaves y equals 2 x plus 3. The input
# must differ from 0.”
def example_03():
    """Graph ((x − 0) × (2x + 3)) / (x − 0)."""
    h, a, b = 0, 2, 3
    xs = [h - 1, h, h + 1]
    result = [None if x == h else a*x+b for x in xs]
    return result


# %% 49.04  A hole on a falling line
# General notation  y=\frac{(x-h)(ax+b)}{x-h},\quad x\ne h
# We say “y equals the product of x minus h and a x plus b, divided by x minus h. The input
# x cannot equal h.”
# This example      y=\frac{(x-3)(-x+5)}{x-3}=-x+5,\quad x\ne 3
# We say “Cancel the common factor x minus 3. This leaves y equals negative x plus 5. The
# input must differ from 3.”
def example_04():
    """Graph ((x − 3) × (−x + 5)) / (x − 3)."""
    h, a, b = 3, -1, 5
    xs = [h - 1, h, h + 1]
    result = [None if x == h else a*x+b for x in xs]
    return result


# %% 49.05  A hole on a constant line
# General notation  y=\frac{(x-h)(ax+b)}{x-h},\quad x\ne h
# We say “y equals the product of x minus h and a x plus b, divided by x minus h. The input
# x cannot equal h.”
# This example      y=\frac{(x-(-1))(2)}{x-(-1)}=2,\quad x\ne -1
# We say “Cancel the common factor x minus negative 1. This leaves y equals 2. The input
# must differ from negative 1.”
def example_05():
    """Graph ((x − (-1)) × (2)) / (x − (-1))."""
    h, a, b = -1, 0, 2
    xs = [h - 1, h, h + 1]
    result = [None if x == h else a*x+b for x in xs]
    return result


# %% 49.06  The reciprocal
# General notation  y=\frac{a}{x-h}+b,\quad x\ne h
# We say “Y equals a divided by the quantity x minus h, plus b. The input x cannot equal h.”
# This example      y=\frac{1}{x-0},\quad x\ne 0
# We say “y equals 1 divided by (x minus 0). The input must differ from 0.”
def example_06():
    """Graph y = 1 / (x − 0) + 0."""
    h, a, b = 0, 1, 0
    xs = [h + 1, h + 2, h + 4]
    result = [a/(x-h) + b for x in xs]
    return result


# %% 49.07  Shift the pole right
# General notation  y=\frac{a}{x-h}+b,\quad x\ne h
# We say “Y equals a divided by the quantity x minus h, plus b. The input x cannot equal h.”
# This example      y=\frac{1}{x-2},\quad x\ne 2
# We say “y equals 1 divided by (x minus 2). The input must differ from 2.”
def example_07():
    """Graph y = 1 / (x − 2) + 0."""
    h, a, b = 2, 1, 0
    xs = [h + 1, h + 2, h + 4]
    result = [a/(x-h) + b for x in xs]
    return result


# %% 49.08  Reflect and shift
# General notation  y=\frac{a}{x-h}+b,\quad x\ne h
# We say “Y equals a divided by the quantity x minus h, plus b. The input x cannot equal h.”
# This example      y=\frac{-2}{x-(-1)}+1,\quad x\ne -1
# We say “y equals negative 2 divided by (x minus negative 1) plus 1. The input must differ
# from negative 1.”
def example_08():
    """Graph y = -2 / (x − (-1)) + 1."""
    h, a, b = -1, -2, 1
    xs = [h + 1, h + 2, h + 4]
    result = [a/(x-h) + b for x in xs]
    return result


# %% 49.09  Nonzero horizontal asymptote
# General notation  y=\frac{a}{x-h}+b,\quad x\ne h
# We say “Y equals a divided by the quantity x minus h, plus b. The input x cannot equal h.”
# This example      y=\frac{0.5}{x-0}+3,\quad x\ne 0
# We say “y equals 0.5 divided by (x minus 0) plus 3. The input must differ from 0.”
def example_09():
    """Graph y = 0.5 / (x − 0) + 3."""
    h, a, b = 0, 0.5, 3
    xs = [h + 1, h + 2, h + 4]
    result = [a/(x-h) + b for x in xs]
    return result


# %% 49.10  A negative baseline
# General notation  y=\frac{a}{x-h}+b,\quad x\ne h
# We say “Y equals a divided by the quantity x minus h, plus b. The input x cannot equal h.”
# This example      y=\frac{3}{x-1}-1,\quad x\ne 1
# We say “y equals 3 divided by (x minus 1) minus 1. The input must differ from 1.”
def example_10():
    """Graph y = 3 / (x − 1) + (-1)."""
    h, a, b = 1, 3, -1
    xs = [h + 1, h + 2, h + 4]
    result = [a/(x-h) + b for x in xs]
    return result


# %% 49.11  Divide a job
# General notation  y=\frac{a}{x-h}+b,\quad x\ne h
# We say “Y equals a divided by the quantity x minus h, plus b. The input x cannot equal h.”
# This example      y=\frac{12}{x-0},\quad x>0
# We say “y equals 12 divided by (x minus 0). The input must exceed 0.”
def example_11():
    """A task requires 12 worker-hours, split evenly across x workers. Graph y = 12 / (x − 0) + 0."""
    h, a, b = 0, 12, 0
    xs = [h + 1, h + 2, h + 4]
    result = [a/(x-h) + b for x in xs]
    return result


# %% 49.12  Travel time
# General notation  y=\frac{a}{x-h}+b,\quad x\ne h
# We say “Y equals a divided by the quantity x minus h, plus b. The input x cannot equal h.”
# This example      y=\frac{60}{x-0},\quad x>0
# We say “y equals 60 divided by (x minus 0). The input must exceed 0.”
def example_12():
    """Cover 60 km at x km/h. Use positive speeds. Graph y = 60 / (x − 0) + 0."""
    h, a, b = 0, 60, 0
    xs = [h + 1, h + 2, h + 4]
    result = [a/(x-h) + b for x in xs]
    return result


# %% 49.13  Background traffic
# General notation  y=\frac{a}{x-h}+b,\quad x\ne h
# We say “Y equals a divided by the quantity x minus h, plus b. The input x cannot equal h.”
# This example      y=\frac{8}{x-2}+1,\quad x>2
# We say “y equals 8 divided by (x minus 2) plus 1. The input must exceed 2.”
def example_13():
    """A stream uses 2 MB/s. Transfer 8 MB with the remaining rate, then add 1 second. Graph y = 8 / (x − 2) + 1."""
    h, a, b = 2, 8, 1
    xs = [h + 1, h + 2, h + 4]
    result = [a/(x-h) + b for x in xs]
    return result


# %% 49.14  Area per change in side
# General notation  y=\frac{(x-h)(ax+b)}{x-h},\quad x\ne h
# We say “y equals the product of x minus h and a x plus b, divided by x minus h. The input
# x cannot equal h.”
# This example      y=\frac{(x-2)(x+2)}{x-2}=x+2,\quad x\ne 2
# We say “Cancel the common factor x minus 2. This leaves y equals x plus 2. The input must
# differ from 2.”
def example_14():
    """Compare square areas at sides x and 2 m. Divide the area difference by the side difference. Graph ((x − 2) × (x + 2)) / (x − 2)."""
    h, a, b = 2, 1, 2
    xs = [h - 1, h, h + 1]
    result = [None if x == h else a*x+b for x in xs]
    return result


# %% 49.15  Average speed
# General notation  y=\frac{(x-h)(ax+b)}{x-h},\quad x\ne h
# We say “y equals the product of x minus h and a x plus b, divided by x minus h. The input
# x cannot equal h.”
# This example      y=\frac{(x-1)(2x+4)}{x-1}=2x+4,\quad x\ne 1
# We say “Cancel the common factor x minus 1. This leaves y equals 2 x plus 4. The input
# must differ from 1.”
def example_15():
    """Position is 2x² + 2x meters at time x. Take the average rate from time 1 to x. Graph ((x − 1) × (2x + 4)) / (x − 1)."""
    h, a, b = 1, 2, 4
    xs = [h - 1, h, h + 1]
    result = [None if x == h else a*x+b for x in xs]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Remove one point',
     'question': 'Graph ((x − 1) × (x + 1)) / (x − 1).',
     'notation': r"y=\frac{(x-h)(ax+b)}{x-h},\quad x\ne h",
     'substitution': r"y=\frac{(x-1)(x+1)}{x-1}=x+1,\quad x\ne 1",
     'reading': 'The factor x minus 1 occurs above and below the fraction bar.',
     'steps': ['Solve x − 1 = 0 first. The denominator vanishes at 1, so the original function has '
               'no value there. ',
               'At every allowed input, divide out the common nonzero factor. This leaves x + 1. '
               'Carry the exclusion x ≠ 1 forward.',
               'Put x on the horizontal axis and y on the vertical axis. Mark (0, 1) and (2, 3) '
               'using the simplified rule.',
               'The line would pass through (1, 2). Draw it in two pieces. Use an open circle at '
               'the excluded point to show that it is missing.'],
     'answer': 'The graph has a hole at (1, 2). The limiting height is 2.',
     'check': 'At x = 0.9 and 1.1, the outputs are 1.9 and 2.1. The linear rule gives the exact '
              'limiting height.'},
 2: {'title': 'An exclusion left of zero',
     'question': 'Graph ((x − (-2)) × (x − 1)) / (x − (-2)).',
     'notation': r"y=\frac{(x-h)(ax+b)}{x-h},\quad x\ne h",
     'substitution': r"y=\frac{(x-(-2))(x-1)}{x-(-2)}=x-1,\quad x\ne -2",
     'reading': 'The factor x minus -2 occurs above and below the fraction bar.',
     'steps': ['Solve x − (-2) = 0 first. The denominator vanishes at -2, so the original function '
               'has no value there. ',
               'At every allowed input, divide out the common nonzero factor. This leaves x − 1. '
               'Carry the exclusion x ≠ -2 forward.',
               'Put x on the horizontal axis and y on the vertical axis. Mark (-3, -4) and (-1, '
               '-2) using the simplified rule.',
               'The line would pass through (-2, -3). Draw it in two pieces. Use an open circle at '
               'the excluded point to show that it is missing.'],
     'answer': 'The graph has a hole at (-2, -3). The limiting height is -3.',
     'check': 'At x = -2.1 and -1.9, the outputs are -3.1 and -2.9. The linear rule gives the '
              'exact limiting height.'},
 3: {'title': 'A missing intercept',
     'question': 'Graph ((x − 0) × (2x + 3)) / (x − 0).',
     'notation': r"y=\frac{(x-h)(ax+b)}{x-h},\quad x\ne h",
     'substitution': r"y=\frac{(x-0)(2x+3)}{x-0}=2x+3,\quad x\ne 0",
     'reading': 'The factor x minus 0 occurs above and below the fraction bar.',
     'steps': ['Solve x − 0 = 0 first. The denominator vanishes at 0, so the original function has '
               'no value there. ',
               'At every allowed input, divide out the common nonzero factor. This leaves 2x + 3. '
               'Carry the exclusion x ≠ 0 forward.',
               'Put x on the horizontal axis and y on the vertical axis. Mark (-1, 1) and (1, 5) '
               'using the simplified rule.',
               'The line would pass through (0, 3). Draw it in two pieces. Use an open circle at '
               'the excluded point to show that it is missing.'],
     'answer': 'The graph has a hole at (0, 3). The limiting height is 3.',
     'check': 'At x = -0.1 and 0.1, the outputs are 2.8 and 3.2. The linear rule gives the exact '
              'limiting height.'},
 4: {'title': 'A hole on a falling line',
     'question': 'Graph ((x − 3) × (−x + 5)) / (x − 3).',
     'notation': r"y=\frac{(x-h)(ax+b)}{x-h},\quad x\ne h",
     'substitution': r"y=\frac{(x-3)(-x+5)}{x-3}=-x+5,\quad x\ne 3",
     'reading': 'The factor x minus 3 occurs above and below the fraction bar.',
     'steps': ['Solve x − 3 = 0 first. The denominator vanishes at 3, so the original function has '
               'no value there. ',
               'At every allowed input, divide out the common nonzero factor. This leaves −x + 5. '
               'Carry the exclusion x ≠ 3 forward.',
               'Put x on the horizontal axis and y on the vertical axis. Mark (2, 3) and (4, 1) '
               'using the simplified rule.',
               'The line would pass through (3, 2). Draw it in two pieces. Use an open circle at '
               'the excluded point to show that it is missing.'],
     'answer': 'The graph has a hole at (3, 2). The limiting height is 2.',
     'check': 'At x = 2.9 and 3.1, the outputs are 2.1 and 1.9. The linear rule gives the exact '
              'limiting height.'},
 5: {'title': 'A hole on a constant line',
     'question': 'Graph ((x − (-1)) × (2)) / (x − (-1)).',
     'notation': r"y=\frac{(x-h)(ax+b)}{x-h},\quad x\ne h",
     'substitution': r"y=\frac{(x-(-1))(2)}{x-(-1)}=2,\quad x\ne -1",
     'reading': 'The factor x minus -1 occurs above and below the fraction bar.',
     'steps': ['Solve x − (-1) = 0 first. The denominator vanishes at -1, so the original function '
               'has no value there. ',
               'At every allowed input, divide out the common nonzero factor. This leaves 2. Carry '
               'the exclusion x ≠ -1 forward.',
               'Put x on the horizontal axis and y on the vertical axis. Mark (-2, 2) and (0, 2) '
               'using the simplified rule.',
               'The line would pass through (-1, 2). Draw it in two pieces. Use an open circle at '
               'the excluded point to show that it is missing.'],
     'answer': 'The graph has a hole at (-1, 2). The limiting height is 2.',
     'check': 'At x = -1.1 and -0.9, the outputs are 2 and 2. The linear rule gives the exact '
              'limiting height.'},
 6: {'title': 'The reciprocal',
     'question': 'Graph y = 1 / (x − 0) + 0.',
     'notation': r"y=\frac{a}{x-h}+b,\quad x\ne h",
     'substitution': r"y=\frac{1}{x-0},\quad x\ne 0",
     'reading': 'Divide 1 by the difference between x and 0, then add 0.',
     'steps': ['The denominator is zero at x = 0. The numerator 1 stays nonzero, so the quotient '
               'grows without bound in magnitude nearby.',
               'Put x on the horizontal axis and y on the vertical axis. Draw a dashed vertical '
               'guide at x = 0. Leave a gap there. ',
               'On the right, x = 1 gives 1 / 1 + 0 = 1. At x = 2, the denominator doubles and the '
               'output is 0.5.',
               'On the left, x = -1 gives -1. Plot each branch separately. Joining points across x '
               '= 0 would create a false vertical stroke.',
               'As x increases without bound, the fraction tends to zero. The curve therefore '
               'approaches the horizontal guide y = 0.'],
     'answer': 'The continuous curve has asymptotes x = 0 and y = 0.',
     'check': 'Subtract the baseline at x = 2. Multiply the remainder by 2 to recover the '
              'numerator 1.'},
 7: {'title': 'Shift the pole right',
     'question': 'Graph y = 1 / (x − 2) + 0.',
     'notation': r"y=\frac{a}{x-h}+b,\quad x\ne h",
     'substitution': r"y=\frac{1}{x-2},\quad x\ne 2",
     'reading': 'Divide 1 by the difference between x and 2, then add 0.',
     'steps': ['The denominator is zero at x = 2. The numerator 1 stays nonzero, so the quotient '
               'grows without bound in magnitude nearby.',
               'Put x on the horizontal axis and y on the vertical axis. Draw a dashed vertical '
               'guide at x = 2. Leave a gap there. ',
               'On the right, x = 3 gives 1 / 1 + 0 = 1. At x = 4, the denominator doubles and the '
               'output is 0.5.',
               'On the left, x = 1 gives -1. Plot each branch separately. Joining points across x '
               '= 2 would create a false vertical stroke.',
               'As x increases without bound, the fraction tends to zero. The curve therefore '
               'approaches the horizontal guide y = 0.'],
     'answer': 'The continuous curve has asymptotes x = 2 and y = 0.',
     'check': 'Subtract the baseline at x = 4. Multiply the remainder by 2 to recover the '
              'numerator 1.'},
 8: {'title': 'Reflect and shift',
     'question': 'Graph y = -2 / (x − (-1)) + 1.',
     'notation': r"y=\frac{a}{x-h}+b,\quad x\ne h",
     'substitution': r"y=\frac{-2}{x-(-1)}+1,\quad x\ne -1",
     'reading': 'Divide -2 by the difference between x and -1, then add 1.',
     'steps': ['The denominator is zero at x = -1. The numerator -2 stays nonzero, so the quotient '
               'grows without bound in magnitude nearby.',
               'Put x on the horizontal axis and y on the vertical axis. Draw a dashed vertical '
               'guide at x = -1. Leave a gap there. ',
               'On the right, x = 0 gives -2 / 1 + 1 = -1. At x = 1, the denominator doubles and '
               'the output is 0.',
               'On the left, x = -2 gives 3. Plot each branch separately. Joining points across x '
               '= -1 would create a false vertical stroke.',
               'As x increases without bound, the fraction tends to zero. The curve therefore '
               'approaches the horizontal guide y = 1.'],
     'answer': 'The continuous curve has asymptotes x = -1 and y = 1.',
     'check': 'Subtract the baseline at x = 1. Multiply the remainder by 2 to recover the '
              'numerator -2.'},
 9: {'title': 'Nonzero horizontal asymptote',
     'question': 'Graph y = 0.5 / (x − 0) + 3.',
     'notation': r"y=\frac{a}{x-h}+b,\quad x\ne h",
     'substitution': r"y=\frac{0.5}{x-0}+3,\quad x\ne 0",
     'reading': 'Divide 0.5 by the difference between x and 0, then add 3.',
     'steps': ['The denominator is zero at x = 0. The numerator 0.5 stays nonzero, so the quotient '
               'grows without bound in magnitude nearby.',
               'Put x on the horizontal axis and y on the vertical axis. Draw a dashed vertical '
               'guide at x = 0. Leave a gap there. ',
               'On the right, x = 1 gives 0.5 / 1 + 3 = 3.5. At x = 2, the denominator doubles and '
               'the output is 3.25.',
               'On the left, x = -1 gives 2.5. Plot each branch separately. Joining points across '
               'x = 0 would create a false vertical stroke.',
               'As x increases without bound, the fraction tends to zero. The curve therefore '
               'approaches the horizontal guide y = 3.'],
     'answer': 'The continuous curve has asymptotes x = 0 and y = 3.',
     'check': 'Subtract the baseline at x = 2. Multiply the remainder by 2 to recover the '
              'numerator 0.5.'},
 10: {'title': 'A negative baseline',
      'question': 'Graph y = 3 / (x − 1) + (-1).',
      'notation': r"y=\frac{a}{x-h}+b,\quad x\ne h",
      'substitution': r"y=\frac{3}{x-1}-1,\quad x\ne 1",
      'reading': 'Divide 3 by the difference between x and 1, then add -1.',
      'steps': ['The denominator is zero at x = 1. The numerator 3 stays nonzero, so the quotient '
                'grows without bound in magnitude nearby.',
                'Put x on the horizontal axis and y on the vertical axis. Draw a dashed vertical '
                'guide at x = 1. Leave a gap there. ',
                'On the right, x = 2 gives 3 / 1 + (-1) = 2. At x = 3, the denominator doubles and '
                'the output is 0.5.',
                'On the left, x = 0 gives -4. Plot each branch separately. Joining points across x '
                '= 1 would create a false vertical stroke.',
                'As x increases without bound, the fraction tends to zero. The curve therefore '
                'approaches the horizontal guide y = -1.'],
      'answer': 'The continuous curve has asymptotes x = 1 and y = -1.',
      'check': 'Subtract the baseline at x = 3. Multiply the remainder by 2 to recover the '
               'numerator 3.'},
 11: {'title': 'Divide a job',
      'question': 'A task requires 12 worker-hours, split evenly across x workers. Graph y = 12 / '
                  '(x − 0) + 0.',
      'notation': r"y=\frac{a}{x-h}+b,\quad x\ne h",
      'substitution': r"y=\frac{12}{x-0},\quad x>0",
      'reading': 'Divide 12 by the difference between x and 0, then add 0.',
      'steps': ['The denominator is zero at x = 0. The numerator 12 stays nonzero, so the quotient '
                'grows without bound in magnitude nearby.',
                'Put workers on the horizontal axis and time (h) on the vertical axis. Draw a '
                'dashed vertical guide at x = 0. Leave a gap there. Only whole worker counts are '
                'valid. The curve shows a continuous extension.',
                'On the right, x = 1 gives 12 / 1 + 0 = 12. At x = 2, the denominator doubles and '
                'the output is 6.',
                'At x = 4, the output is 3. Keep the graph to the right of the excluded input.',
                'As x increases without bound, the fraction tends to zero. The curve therefore '
                'approaches the horizontal guide y = 0.'],
      'answer': 'The continuous curve has asymptotes x = 0 and y = 0.',
      'check': 'Subtract the baseline at x = 2. Multiply the remainder by 2 to recover the '
               'numerator 12.'},
 12: {'title': 'Travel time',
      'question': 'Cover 60 km at x km/h. Use positive speeds. Graph y = 60 / (x − 0) + 0.',
      'notation': r"y=\frac{a}{x-h}+b,\quad x\ne h",
      'substitution': r"y=\frac{60}{x-0},\quad x>0",
      'reading': 'Divide 60 by the difference between x and 0, then add 0.',
      'steps': ['The denominator is zero at x = 0. The numerator 60 stays nonzero, so the quotient '
                'grows without bound in magnitude nearby.',
                'Put speed (km/h) on the horizontal axis and time (h) on the vertical axis. Draw a '
                'dashed vertical guide at x = 0. Leave a gap there. Only positive speeds describe '
                'this journey.',
                'On the right, x = 1 gives 60 / 1 + 0 = 60. At x = 2, the denominator doubles and '
                'the output is 30.',
                'At x = 4, the output is 15. Keep the graph to the right of the excluded input.',
                'As x increases without bound, the fraction tends to zero. The curve therefore '
                'approaches the horizontal guide y = 0.'],
      'answer': 'The continuous curve has asymptotes x = 0 and y = 0.',
      'check': 'Subtract the baseline at x = 2. Multiply the remainder by 2 to recover the '
               'numerator 60.'},
 13: {'title': 'Background traffic',
      'question': 'A stream uses 2 MB/s. Transfer 8 MB with the remaining rate, then add 1 second. '
                  'Graph y = 8 / (x − 2) + 1.',
      'notation': r"y=\frac{a}{x-h}+b,\quad x\ne h",
      'substitution': r"y=\frac{8}{x-2}+1,\quad x>2",
      'reading': 'Divide 8 by the difference between x and 2, then add 1.',
      'steps': ['The denominator is zero at x = 2. The numerator 8 stays nonzero, so the quotient '
                'grows without bound in magnitude nearby.',
                'Put rate (MB/s) on the horizontal axis and time (s) on the vertical axis. Draw a '
                'dashed vertical guide at x = 2. Leave a gap there. The transfer requires more '
                'than 2 MB/s of total capacity.',
                'On the right, x = 3 gives 8 / 1 + 1 = 9. At x = 4, the denominator doubles and '
                'the output is 5.',
                'At x = 6, the output is 3. Keep the graph to the right of the excluded input.',
                'As x increases without bound, the fraction tends to zero. The curve therefore '
                'approaches the horizontal guide y = 1.'],
      'answer': 'The continuous curve has asymptotes x = 2 and y = 1.',
      'check': 'Subtract the baseline at x = 4. Multiply the remainder by 2 to recover the '
               'numerator 8.'},
 14: {'title': 'Area per change in side',
      'question': 'Compare square areas at sides x and 2 m. Divide the area difference by the side '
                  'difference. Graph ((x − 2) × (x + 2)) / (x − 2).',
      'notation': r"y=\frac{(x-h)(ax+b)}{x-h},\quad x\ne h",
      'substitution': r"y=\frac{(x-2)(x+2)}{x-2}=x+2,\quad x\ne 2",
      'reading': 'The factor x minus 2 occurs above and below the fraction bar.',
      'steps': ['Solve x − 2 = 0 first. The denominator vanishes at 2, so the original function '
                'has no value there. The numerator factors because x² − 4 = (x − 2)(x + 2).',
                'At every allowed input, divide out the common nonzero factor. This leaves x + 2. '
                'Carry the exclusion x ≠ 2 forward.',
                'Put side (m) on the horizontal axis and slope (m) on the vertical axis. Mark (1, '
                '3) and (3, 5) using the simplified rule.',
                'The line would pass through (2, 4). Draw it in two pieces. Use an open circle at '
                'the excluded point to show that it is missing.'],
      'answer': 'The graph has a hole at (2, 4). The limiting height is 4.',
      'check': 'At x = 1.9 and 2.1, the outputs are 3.9 and 4.1. The linear rule gives the exact '
               'limiting height.'},
 15: {'title': 'Average speed',
      'question': 'Position is 2x² + 2x meters at time x. Take the average rate from time 1 to x. '
                  'Graph ((x − 1) × (2x + 4)) / (x − 1).',
      'notation': r"y=\frac{(x-h)(ax+b)}{x-h},\quad x\ne h",
      'substitution': r"y=\frac{(x-1)(2x+4)}{x-1}=2x+4,\quad x\ne 1",
      'reading': 'The factor x minus 1 occurs above and below the fraction bar.',
      'steps': ['Solve x − 1 = 0 first. The denominator vanishes at 1, so the original function '
                'has no value there. The position change is 2x² + 2x − 4 = (x − 1)(2x + 4).',
                'At every allowed input, divide out the common nonzero factor. This leaves 2x + 4. '
                'Carry the exclusion x ≠ 1 forward.',
                'Put time (s) on the horizontal axis and speed (m/s) on the vertical axis. Mark '
                '(0, 4) and (2, 8) using the simplified rule.',
                'The line would pass through (1, 6). Draw it in two pieces. Use an open circle at '
                'the excluded point to show that it is missing.'],
      'answer': 'The graph has a hole at (1, 6). The limiting height is 6.',
      'check': 'At x = 0.9 and 1.1, the outputs are 5.8 and 6.2. The linear rule gives the exact '
               'limiting height.'}}
