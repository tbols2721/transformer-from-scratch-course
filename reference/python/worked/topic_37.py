"""37   Riemann sums

General notation
We say “The integral from a to b of f of x with respect to x is the limit, as n goes to infinity, of the sum of f of x sub i times delta x.”

This example
We say “R sub 4 is the sum of the squares of 0.25, 0.5, 0.75 and 1 divided by 4. This equals 0.46875.”

OpenStax, Calculus 1, §5.2  The definite integral
"""

SOURCE = "https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral"

CARD_NOTATION = (
    r"\int_a^b f(x)\,dx=\lim_{n\to\infty}\sum_{i=1}^n f(x_i)\,\Delta x",
    r"R_4=(0.25^2+0.5^2+0.75^2+1^2)/4=0.46875",
)


# %% 37.01  Two rectangles
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{2}=0.5(0.25+1)=0.625
# We say “R sub 2 equals 0.5 times the sum of 0.25 plus 1. The rectangle sum equals 0.625.”
def example_01():
    """For f(x) = x² on [0, 1], use 2 equal rectangles and the right endpoint rule."""
    k, d, b = 1, 2, 0
    lo, hi, count = 0, 1, 2
    dx = (hi-lo)/count
    xs = [lo + (r + 1)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# %% 37.02  Double the resolution
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{4}=0.25(0.0625+0.25+0.5625+1)=0.46875
# We say “R sub 4 equals 0.25 times the sum of 0.0625 plus 0.25 plus 0.5625 plus 1. The
# rectangle sum equals 0.46875.”
def example_02():
    """For f(x) = x² on [0, 1], use 4 equal rectangles and the right endpoint rule."""
    k, d, b = 1, 2, 0
    lo, hi, count = 0, 1, 4
    dx = (hi-lo)/count
    xs = [lo + (r + 1)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# %% 37.03  Left samples
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{4}=0.25(0+0.0625+0.25+0.5625)=0.21875
# We say “R sub 4 equals 0.25 times the sum of 0 plus 0.0625 plus 0.25 plus 0.5625. The
# rectangle sum equals 0.21875.”
def example_03():
    """For f(x) = x² on [0, 1], use 4 equal rectangles and the left endpoint rule."""
    k, d, b = 1, 2, 0
    lo, hi, count = 0, 1, 4
    dx = (hi-lo)/count
    xs = [lo + (r + 0)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# %% 37.04  Midpoint samples
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{4}=0.25(0.015625+0.140625+0.390625+0.765625)=0.328125
# We say “R sub 4 equals 0.25 times the sum of 0.015625 plus 0.140625 plus 0.390625 plus
# 0.765625. The rectangle sum equals 0.328125.”
def example_04():
    """For f(x) = x² on [0, 1], use 4 equal rectangles and the midpoint rule."""
    k, d, b = 1, 2, 0
    lo, hi, count = 0, 1, 4
    dx = (hi-lo)/count
    xs = [lo + (r + 0.5)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# %% 37.05  Negative and positive heights
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{4}=0.5((-0.5)+0+0.5+1)=0.5
# We say “R sub 4 equals 0.5 times the sum of negative 0.5 plus 0 plus 0.5 plus 1. The
# rectangle sum equals 0.5.”
def example_05():
    """For f(x) = x − 1 on [0, 2], use 4 equal rectangles and the right endpoint rule."""
    k, d, b = 1, 1, -1
    lo, hi, count = 0, 2, 4
    dx = (hi-lo)/count
    xs = [lo + (r + 1)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# %% 37.06  Falling heights
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{3}=1(2+1+0)=3
# We say “R sub 3 equals 1 times the sum of 2 plus 1 plus 0. The rectangle sum equals 3.”
def example_06():
    """For f(x) = −x + 3 on [0, 3], use 3 equal rectangles and the right endpoint rule."""
    k, d, b = -1, 1, 3
    lo, hi, count = 0, 3, 3
    dx = (hi-lo)/count
    xs = [lo + (r + 1)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# %% 37.07  A constant function
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{4}=0.5(3+3+3+3)=6
# We say “R sub 4 equals 0.5 times the sum of 3 plus 3 plus 3 plus 3. The rectangle sum
# equals 6.”
def example_07():
    """For f(x) = 3 on [0, 2], use 4 equal rectangles and the left endpoint rule."""
    k, d, b = 0, 1, 3
    lo, hi, count = 0, 2, 4
    dx = (hi-lo)/count
    xs = [lo + (r + 0)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# %% 37.08  Odd function symmetry
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{4}=0.5((-0.421875)+(-0.015625)+0.015625+0.421875)=0
# We say “R sub 4 equals 0.5 times the sum of negative 0.421875 plus negative 0.015625 plus
# 0.015625 plus 0.421875. The rectangle sum equals 0.”
def example_08():
    """For f(x) = x³ on [-1, 1], use 4 equal rectangles and the midpoint rule."""
    k, d, b = 1, 3, 0
    lo, hi, count = -1, 1, 4
    dx = (hi-lo)/count
    xs = [lo + (r + 0.5)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# %% 37.09  Below the axis
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{4}=0.5((-0.25)+(-1)+(-2.25)+(-4))=-3.75
# We say “R sub 4 equals 0.5 times the sum of negative 0.25 plus negative 1 plus negative
# 2.25 plus negative 4. The rectangle sum equals negative 3.75.”
def example_09():
    """For f(x) = −x² on [0, 2], use 4 equal rectangles and the right endpoint rule."""
    k, d, b = -1, 2, 0
    lo, hi, count = 0, 2, 4
    dx = (hi-lo)/count
    xs = [lo + (r + 1)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# %% 37.10  A shifted interval
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{4}=0.5(4.125+7.125+11.125+16.125)=19.25
# We say “R sub 4 equals 0.5 times the sum of 4.125 plus 7.125 plus 11.125 plus 16.125. The
# rectangle sum equals 19.25.”
def example_10():
    """For f(x) = 2x² + 1 on [1, 3], use 4 equal rectangles and the midpoint rule."""
    k, d, b = 2, 2, 1
    lo, hi, count = 1, 3, 4
    dx = (hi-lo)/count
    xs = [lo + (r + 0.5)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# %% 37.11  Sampling network speed
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{4}=1(5+7+9+11)=32
# We say “R sub 4 equals 1 times the sum of 5 plus 7 plus 9 plus 11. The rectangle sum
# equals 32.”
def example_11():
    """Transfer speed is f(x) MB/s after x seconds. Estimate transferred volume. For f(x) = 2x + 3 on [0, 4], use 4 equal rectangles and the right endpoint rule."""
    k, d, b = 2, 1, 3
    lo, hi, count = 0, 4, 4
    dx = (hi-lo)/count
    xs = [lo + (r + 1)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# %% 37.12  Flow meter
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{3}=1(1+2+5)=8
# We say “R sub 3 equals 1 times the sum of 1 plus 2 plus 5. The rectangle sum equals 8.”
def example_12():
    """Flow increases at f(x) L/min, with x in minutes. Estimate delivered water. For f(x) = x² + 1 on [0, 3], use 3 equal rectangles and the left endpoint rule."""
    k, d, b = 1, 2, 1
    lo, hi, count = 0, 3, 3
    dx = (hi-lo)/count
    xs = [lo + (r + 0)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# %% 37.13  Power trace
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{4}=1(7.5+6.5+5.5+4.5)=24
# We say “R sub 4 equals 1 times the sum of 7.5 plus 6.5 plus 5.5 plus 4.5. The rectangle
# sum equals 24.”
def example_13():
    """Power is f(x) watts at second x. Estimate energy use. For f(x) = −x + 8 on [0, 4], use 4 equal rectangles and the midpoint rule."""
    k, d, b = -1, 1, 8
    lo, hi, count = 0, 4, 4
    dx = (hi-lo)/count
    xs = [lo + (r + 0.5)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# %% 37.14  Garden bed
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{4}=0.5(2.25+3+4.25+6)=7.75
# We say “R sub 4 equals 0.5 times the sum of 2.25 plus 3 plus 4.25 plus 6. The rectangle
# sum equals 7.75.”
def example_14():
    """A strip has width f(x) meters at distance x meters. Estimate its area. For f(x) = x² + 2 on [0, 2], use 4 equal rectangles and the right endpoint rule."""
    k, d, b = 1, 2, 2
    lo, hi, count = 0, 2, 4
    dx = (hi-lo)/count
    xs = [lo + (r + 1)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# %% 37.15  Distance log
# General notation  R_n=\Delta x\sum_{i=1}^{n} f(x_i)
# We say “R sub n equals delta x times the sum from i equals 1 through n of f of x sub i.”
# This example      R_{4}=0.5(2+3.5+5+6.5)=8.5
# We say “R sub 4 equals 0.5 times the sum of 2 plus 3.5 plus 5 plus 6.5. The rectangle sum
# equals 8.5.”
def example_15():
    """A cart moves at f(x) m/s at x seconds. Estimate displacement. For f(x) = 3x + 2 on [0, 2], use 4 equal rectangles and the left endpoint rule."""
    k, d, b = 3, 1, 2
    lo, hi, count = 0, 2, 4
    dx = (hi-lo)/count
    xs = [lo + (r + 0)*dx for r in range(count)]
    result = sum((k*x**d + b)*dx for x in xs)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Two rectangles',
     'question': 'For f(x) = x² on [0, 1], use 2 equal rectangles and the right endpoint rule.',
     'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
     'substitution': r"R_{2}=0.5(0.25+1)=0.625",
     'reading': 'For each of 2 intervals, take the height at its right endpoint, multiply by the '
                'width, and add.',
     'steps': ['The whole interval has length 1 − 0 = 1. Divide by 2 to get the common width 0.5.',
               'The first interval runs from 0 to 0.5. Use its right endpoint, 0.5. The full list '
               'of samples is [0.5, 1].',
               'Apply f to each sample. The signed heights in order are [0.25, 1]. The first '
               'rectangle contributes 0.25 × 0.5 = 0.125.',
               'All widths are equal. Add the heights to get 1.25. Multiply this sum by 0.5 once '
               'to count every width exactly once.'],
     'answer': 'The finite estimate is 0.625.',
     'check': 'The exact integral is 1/3 by the power rule. The estimate minus that value is about '
              '0.291667. A zero error in one example does not prove a general rule.'},
 2: {'title': 'Double the resolution',
     'question': 'For f(x) = x² on [0, 1], use 4 equal rectangles and the right endpoint rule.',
     'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
     'substitution': r"R_{4}=0.25(0.0625+0.25+0.5625+1)=0.46875",
     'reading': 'For each of 4 intervals, take the height at its right endpoint, multiply by the '
                'width, and add.',
     'steps': ['The whole interval has length 1 − 0 = 1. Divide by 4 to get the common width 0.25.',
               'The first interval runs from 0 to 0.25. Use its right endpoint, 0.25. The full '
               'list of samples is [0.25, 0.5, 0.75, 1].',
               'Apply f to each sample. The signed heights in order are [0.0625, 0.25, 0.5625, 1]. '
               'The first rectangle contributes 0.0625 × 0.25 = 0.015625.',
               'All widths are equal. Add the heights to get 1.875. Multiply this sum by 0.25 once '
               'to count every width exactly once.'],
     'answer': 'The finite estimate is 0.46875.',
     'check': 'The exact integral is 1/3 by the power rule. The estimate minus that value is about '
              '0.135417. A zero error in one example does not prove a general rule.'},
 3: {'title': 'Left samples',
     'question': 'For f(x) = x² on [0, 1], use 4 equal rectangles and the left endpoint rule.',
     'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
     'substitution': r"R_{4}=0.25(0+0.0625+0.25+0.5625)=0.21875",
     'reading': 'For each of 4 intervals, take the height at its left endpoint, multiply by the '
                'width, and add.',
     'steps': ['The whole interval has length 1 − 0 = 1. Divide by 4 to get the common width 0.25.',
               'The first interval runs from 0 to 0.25. Use its left endpoint, 0. The full list of '
               'samples is [0, 0.25, 0.5, 0.75].',
               'Apply f to each sample. The signed heights in order are [0, 0.0625, 0.25, 0.5625]. '
               'The first rectangle contributes 0 × 0.25 = 0.',
               'All widths are equal. Add the heights to get 0.875. Multiply this sum by 0.25 once '
               'to count every width exactly once.'],
     'answer': 'The finite estimate is 0.21875.',
     'check': 'The exact integral is 1/3 by the power rule. The estimate minus that value is about '
              '-0.114583. A zero error in one example does not prove a general rule.'},
 4: {'title': 'Midpoint samples',
     'question': 'For f(x) = x² on [0, 1], use 4 equal rectangles and the midpoint rule.',
     'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
     'substitution': r"R_{4}=0.25(0.015625+0.140625+0.390625+0.765625)=0.328125",
     'reading': 'For each of 4 intervals, take the height at its midpoint, multiply by the width, '
                'and add.',
     'steps': ['The whole interval has length 1 − 0 = 1. Divide by 4 to get the common width 0.25.',
               'The first interval runs from 0 to 0.25. Use its midpoint, 0.125. The full list of '
               'samples is [0.125, 0.375, 0.625, 0.875].',
               'Apply f to each sample. The signed heights in order are [0.015625, 0.140625, '
               '0.390625, 0.765625]. The first rectangle contributes 0.015625 × 0.25 = 0.00390625.',
               'All widths are equal. Add the heights to get 1.3125. Multiply this sum by 0.25 '
               'once to count every width exactly once.'],
     'answer': 'The finite estimate is 0.328125.',
     'check': 'The exact integral is 1/3 by the power rule. The estimate minus that value is about '
              '-0.00520833. A zero error in one example does not prove a general rule.'},
 5: {'title': 'Negative and positive heights',
     'question': 'For f(x) = x − 1 on [0, 2], use 4 equal rectangles and the right endpoint rule.',
     'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
     'substitution': r"R_{4}=0.5((-0.5)+0+0.5+1)=0.5",
     'reading': 'For each of 4 intervals, take the height at its right endpoint, multiply by the '
                'width, and add.',
     'steps': ['The whole interval has length 2 − 0 = 2. Divide by 4 to get the common width 0.5.',
               'The first interval runs from 0 to 0.5. Use its right endpoint, 0.5. The full list '
               'of samples is [0.5, 1, 1.5, 2].',
               'Apply f to each sample. The signed heights in order are [-0.5, 0, 0.5, 1]. The '
               'first rectangle contributes -0.5 × 0.5 = -0.25.',
               'All widths are equal. Add the heights to get 1. Multiply this sum by 0.5 once to '
               'count every width exactly once.'],
     'answer': 'The finite estimate is 0.5.',
     'check': 'The exact integral is 0 by the power rule. The estimate minus that value is about '
              '0.5. A zero error in one example does not prove a general rule.'},
 6: {'title': 'Falling heights',
     'question': 'For f(x) = −x + 3 on [0, 3], use 3 equal rectangles and the right endpoint rule.',
     'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
     'substitution': r"R_{3}=1(2+1+0)=3",
     'reading': 'For each of 3 intervals, take the height at its right endpoint, multiply by the '
                'width, and add.',
     'steps': ['The whole interval has length 3 − 0 = 3. Divide by 3 to get the common width 1.',
               'The first interval runs from 0 to 1. Use its right endpoint, 1. The full list of '
               'samples is [1, 2, 3].',
               'Apply f to each sample. The signed heights in order are [2, 1, 0]. The first '
               'rectangle contributes 2 × 1 = 2.',
               'All widths are equal. Add the heights to get 3. Multiply this sum by 1 once to '
               'count every width exactly once.'],
     'answer': 'The finite estimate is 3.',
     'check': 'The exact integral is 9/2 by the power rule. The estimate minus that value is about '
              '-1.5. A zero error in one example does not prove a general rule.'},
 7: {'title': 'A constant function',
     'question': 'For f(x) = 3 on [0, 2], use 4 equal rectangles and the left endpoint rule.',
     'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
     'substitution': r"R_{4}=0.5(3+3+3+3)=6",
     'reading': 'For each of 4 intervals, take the height at its left endpoint, multiply by the '
                'width, and add.',
     'steps': ['The whole interval has length 2 − 0 = 2. Divide by 4 to get the common width 0.5.',
               'The first interval runs from 0 to 0.5. Use its left endpoint, 0. The full list of '
               'samples is [0, 0.5, 1, 1.5].',
               'Apply f to each sample. The signed heights in order are [3, 3, 3, 3]. The first '
               'rectangle contributes 3 × 0.5 = 1.5.',
               'All widths are equal. Add the heights to get 12. Multiply this sum by 0.5 once to '
               'count every width exactly once.'],
     'answer': 'The finite estimate is 6.',
     'check': 'The exact integral is 6 by the power rule. The estimate minus that value is about '
              '0. A zero error in one example does not prove a general rule.'},
 8: {'title': 'Odd function symmetry',
     'question': 'For f(x) = x³ on [-1, 1], use 4 equal rectangles and the midpoint rule.',
     'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
     'substitution': r"R_{4}=0.5((-0.421875)+(-0.015625)+0.015625+0.421875)=0",
     'reading': 'For each of 4 intervals, take the height at its midpoint, multiply by the width, '
                'and add.',
     'steps': ['The whole interval has length 1 − (-1) = 2. Divide by 4 to get the common width '
               '0.5.',
               'The first interval runs from -1 to -0.5. Use its midpoint, -0.75. The full list of '
               'samples is [-0.75, -0.25, 0.25, 0.75].',
               'Apply f to each sample. The signed heights in order are [-0.421875, -0.015625, '
               '0.015625, 0.421875]. The first rectangle contributes -0.421875 × 0.5 = -0.210938.',
               'All widths are equal. Add the heights to get 0. Multiply this sum by 0.5 once to '
               'count every width exactly once.'],
     'answer': 'The finite estimate is 0.',
     'check': 'The exact integral is 0 by the power rule. The estimate minus that value is about '
              '0. A zero error in one example does not prove a general rule.'},
 9: {'title': 'Below the axis',
     'question': 'For f(x) = −x² on [0, 2], use 4 equal rectangles and the right endpoint rule.',
     'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
     'substitution': r"R_{4}=0.5((-0.25)+(-1)+(-2.25)+(-4))=-3.75",
     'reading': 'For each of 4 intervals, take the height at its right endpoint, multiply by the '
                'width, and add.',
     'steps': ['The whole interval has length 2 − 0 = 2. Divide by 4 to get the common width 0.5.',
               'The first interval runs from 0 to 0.5. Use its right endpoint, 0.5. The full list '
               'of samples is [0.5, 1, 1.5, 2].',
               'Apply f to each sample. The signed heights in order are [-0.25, -1, -2.25, -4]. '
               'The first rectangle contributes -0.25 × 0.5 = -0.125.',
               'All widths are equal. Add the heights to get -7.5. Multiply this sum by 0.5 once '
               'to count every width exactly once.'],
     'answer': 'The finite estimate is -3.75.',
     'check': 'The exact integral is -8/3 by the power rule. The estimate minus that value is '
              'about -1.08333. A zero error in one example does not prove a general rule.'},
 10: {'title': 'A shifted interval',
      'question': 'For f(x) = 2x² + 1 on [1, 3], use 4 equal rectangles and the midpoint rule.',
      'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
      'substitution': r"R_{4}=0.5(4.125+7.125+11.125+16.125)=19.25",
      'reading': 'For each of 4 intervals, take the height at its midpoint, multiply by the width, '
                 'and add.',
      'steps': ['The whole interval has length 3 − 1 = 2. Divide by 4 to get the common width 0.5.',
                'The first interval runs from 1 to 1.5. Use its midpoint, 1.25. The full list of '
                'samples is [1.25, 1.75, 2.25, 2.75].',
                'Apply f to each sample. The signed heights in order are [4.125, 7.125, 11.125, '
                '16.125]. The first rectangle contributes 4.125 × 0.5 = 2.0625.',
                'All widths are equal. Add the heights to get 38.5. Multiply this sum by 0.5 once '
                'to count every width exactly once.'],
      'answer': 'The finite estimate is 19.25.',
      'check': 'The exact integral is 58/3 by the power rule. The estimate minus that value is '
               'about -0.0833333. A zero error in one example does not prove a general rule.'},
 11: {'title': 'Sampling network speed',
      'question': 'Transfer speed is f(x) MB/s after x seconds. Estimate transferred volume. For '
                  'f(x) = 2x + 3 on [0, 4], use 4 equal rectangles and the right endpoint rule.',
      'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
      'substitution': r"R_{4}=1(5+7+9+11)=32",
      'reading': 'For each of 4 intervals, take the height at its right endpoint, multiply by the '
                 'width, and add.',
      'steps': ['The whole interval has length 4 − 0 = 4. Divide by 4 to get the common width 1.',
                'The first interval runs from 0 to 1. Use its right endpoint, 1. The full list of '
                'samples is [1, 2, 3, 4].',
                'Apply f to each sample. The signed heights in order are [5, 7, 9, 11]. The first '
                'rectangle contributes 5 × 1 = 5.',
                'All widths are equal. Add the heights to get 32. Multiply this sum by 1 once to '
                'count every width exactly once.'],
      'answer': 'The finite estimate is 32 MB.',
      'check': 'The exact integral is 28 by the power rule. The estimate minus that value is about '
               '4. A zero error in one example does not prove a general rule.'},
 12: {'title': 'Flow meter',
      'question': 'Flow increases at f(x) L/min, with x in minutes. Estimate delivered water. For '
                  'f(x) = x² + 1 on [0, 3], use 3 equal rectangles and the left endpoint rule.',
      'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
      'substitution': r"R_{3}=1(1+2+5)=8",
      'reading': 'For each of 3 intervals, take the height at its left endpoint, multiply by the '
                 'width, and add.',
      'steps': ['The whole interval has length 3 − 0 = 3. Divide by 3 to get the common width 1.',
                'The first interval runs from 0 to 1. Use its left endpoint, 0. The full list of '
                'samples is [0, 1, 2].',
                'Apply f to each sample. The signed heights in order are [1, 2, 5]. The first '
                'rectangle contributes 1 × 1 = 1.',
                'All widths are equal. Add the heights to get 8. Multiply this sum by 1 once to '
                'count every width exactly once.'],
      'answer': 'The finite estimate is 8 L.',
      'check': 'The exact integral is 12 by the power rule. The estimate minus that value is about '
               '-4. A zero error in one example does not prove a general rule.'},
 13: {'title': 'Power trace',
      'question': 'Power is f(x) watts at second x. Estimate energy use. For f(x) = −x + 8 on [0, '
                  '4], use 4 equal rectangles and the midpoint rule.',
      'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
      'substitution': r"R_{4}=1(7.5+6.5+5.5+4.5)=24",
      'reading': 'For each of 4 intervals, take the height at its midpoint, multiply by the width, '
                 'and add.',
      'steps': ['The whole interval has length 4 − 0 = 4. Divide by 4 to get the common width 1.',
                'The first interval runs from 0 to 1. Use its midpoint, 0.5. The full list of '
                'samples is [0.5, 1.5, 2.5, 3.5].',
                'Apply f to each sample. The signed heights in order are [7.5, 6.5, 5.5, 4.5]. The '
                'first rectangle contributes 7.5 × 1 = 7.5.',
                'All widths are equal. Add the heights to get 24. Multiply this sum by 1 once to '
                'count every width exactly once.'],
      'answer': 'The finite estimate is 24 J.',
      'check': 'The exact integral is 24 by the power rule. The estimate minus that value is about '
               '0. A zero error in one example does not prove a general rule.'},
 14: {'title': 'Garden bed',
      'question': 'A strip has width f(x) meters at distance x meters. Estimate its area. For f(x) '
                  '= x² + 2 on [0, 2], use 4 equal rectangles and the right endpoint rule.',
      'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
      'substitution': r"R_{4}=0.5(2.25+3+4.25+6)=7.75",
      'reading': 'For each of 4 intervals, take the height at its right endpoint, multiply by the '
                 'width, and add.',
      'steps': ['The whole interval has length 2 − 0 = 2. Divide by 4 to get the common width 0.5.',
                'The first interval runs from 0 to 0.5. Use its right endpoint, 0.5. The full list '
                'of samples is [0.5, 1, 1.5, 2].',
                'Apply f to each sample. The signed heights in order are [2.25, 3, 4.25, 6]. The '
                'first rectangle contributes 2.25 × 0.5 = 1.125.',
                'All widths are equal. Add the heights to get 15.5. Multiply this sum by 0.5 once '
                'to count every width exactly once.'],
      'answer': 'The finite estimate is 7.75 m².',
      'check': 'The exact integral is 20/3 by the power rule. The estimate minus that value is '
               'about 1.08333. A zero error in one example does not prove a general rule.'},
 15: {'title': 'Distance log',
      'question': 'A cart moves at f(x) m/s at x seconds. Estimate displacement. For f(x) = 3x + 2 '
                  'on [0, 2], use 4 equal rectangles and the left endpoint rule.',
      'notation': r"R_n=\Delta x\sum_{i=1}^{n} f(x_i)",
      'substitution': r"R_{4}=0.5(2+3.5+5+6.5)=8.5",
      'reading': 'For each of 4 intervals, take the height at its left endpoint, multiply by the '
                 'width, and add.',
      'steps': ['The whole interval has length 2 − 0 = 2. Divide by 4 to get the common width 0.5.',
                'The first interval runs from 0 to 0.5. Use its left endpoint, 0. The full list of '
                'samples is [0, 0.5, 1, 1.5].',
                'Apply f to each sample. The signed heights in order are [2, 3.5, 5, 6.5]. The '
                'first rectangle contributes 2 × 0.5 = 1.',
                'All widths are equal. Add the heights to get 17. Multiply this sum by 0.5 once to '
                'count every width exactly once.'],
      'answer': 'The finite estimate is 8.5 m.',
      'check': 'The exact integral is 10 by the power rule. The estimate minus that value is about '
               '-1.5. A zero error in one example does not prove a general rule.'}}
