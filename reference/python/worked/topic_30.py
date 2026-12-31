"""30   Derivative

General notation
We say “F prime of x is the limit as h goes to zero of the change in f divided by h.”

This example
We say “f prime at 2 is approximately (2.01 squared minus 2 squared) divided by 0.01. The estimate is 4.01.”

OpenStax, Calculus 1, §3.1  Defining the derivative
"""

SOURCE = "https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative"

CARD_NOTATION = (
    r"f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}",
    r"f'(2)\approx(2.01^2-2^2)/0.01=4.01",
)


# %% 30.01  Positive slope
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(2)=2\cdot 1\cdot 2+0=4
# We say “f prime of 2 equals 2 times 1 times 2 plus 0 equals 4.”
def example_01():
    """For f(x) = x², find the instantaneous rate at x = 2."""
    a, b, c, x = 1, 0, 0, 2
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 30.02  Negative slope
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(-2)=2\cdot 1\cdot (-2)+0=-4
# We say “f prime of negative 2 equals 2 times 1 times negative 2 plus 0 equals negative 4.”
def example_02():
    """For f(x) = x², find the instantaneous rate at x = -2."""
    a, b, c, x = 1, 0, 0, -2
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 30.03  Tangent at a minimum
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(0)=2\cdot 1\cdot 0+0=0
# We say “f prime of 0 equals 2 times 1 times 0 plus 0 equals 0.”
def example_03():
    """For f(x) = x², find the instantaneous rate at x = 0."""
    a, b, c, x = 1, 0, 0, 0
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 30.04  A linear function
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(2)=2\cdot 0\cdot 2+3=3
# We say “f prime of 2 equals 2 times 0 times 2 plus 3 equals 3.”
def example_04():
    """For f(x) = 3x − 5, find the instantaneous rate at x = 2."""
    a, b, c, x = 0, 3, -5, 2
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 30.05  A flat line
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(1)=2\cdot 0\cdot 1+0=0
# We say “f prime of 1 equals 2 times 0 times 1 plus 0 equals 0.”
def example_05():
    """For f(x) = 8, find the instantaneous rate at x = 1."""
    a, b, c, x = 0, 0, 8, 1
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 30.06  Concave curve
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(1)=2\cdot (-1)\cdot 1+4=2
# We say “f prime of 1 equals 2 times negative 1 times 1 plus 4 equals 2.”
def example_06():
    """For f(x) = −x² + 4x + 3, find the instantaneous rate at x = 1."""
    a, b, c, x = -1, 4, 3, 1
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 30.07  Halfway input
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(0.5)=2\cdot 2\cdot 0.5+3=5
# We say “f prime of 0.5 equals 2 times 2 times 0.5 plus 3 equals 5.”
def example_07():
    """For f(x) = 2x² + 3x + 1, find the instantaneous rate at x = 0.5."""
    a, b, c, x = 2, 3, 1, 0.5
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 30.08  A shifted minimum
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(1)=2\cdot 0.5\cdot 1+(-1)=0
# We say “f prime of 1 equals 2 times 0.5 times 1 plus negative 1 equals 0.”
def example_08():
    """For f(x) = 0.5x² − x + 2, find the instantaneous rate at x = 1."""
    a, b, c, x = 0.5, -1, 2, 1
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 30.09  A negative input
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(-1)=2\cdot 3\cdot (-1)+(-4)=-10
# We say “f prime of negative 1 equals 2 times 3 times negative 1 plus negative 4 equals
# negative 10.”
def example_09():
    """For f(x) = 3x² − 4x − 2, find the instantaneous rate at x = -1."""
    a, b, c, x = 3, -4, -2, -1
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 30.10  A falling curve
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(2)=2\cdot (-2)\cdot 2+2=-6
# We say “f prime of 2 equals 2 times negative 2 times 2 plus 2 equals negative 6.”
def example_10():
    """For f(x) = −2x² + 2x + 4, find the instantaneous rate at x = 2."""
    a, b, c, x = -2, 2, 4, 2
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 30.11  Cart velocity
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(4)=2\cdot 2\cdot 4+3=19
# We say “f prime of 4 equals 2 times 2 times 4 plus 3 equals 19.”
def example_11():
    """Position is in meters and x is time in seconds. For f(x) = 2x² + 3x, find the instantaneous rate at x = 4."""
    a, b, c, x = 2, 3, 0, 4
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 30.12  Garden area
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(5)=2\cdot 1\cdot 5+0=10
# We say “f prime of 5 equals 2 times 1 times 5 plus 0 equals 10.”
def example_12():
    """Area is in m² and x is a square’s side in meters. For f(x) = x², find the instantaneous rate at x = 5."""
    a, b, c, x = 1, 0, 0, 5
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 30.13  Transfer speed
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(6)=2\cdot 0.5\cdot 6+2=8
# We say “f prime of 6 equals 2 times 0.5 times 6 plus 2 equals 8.”
def example_13():
    """Downloaded volume is in MB after x seconds. For f(x) = 0.5x² + 2x + 10, find the instantaneous rate at x = 6."""
    a, b, c, x = 0.5, 2, 10, 6
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 30.14  Changing height
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(3)=2\cdot (-1)\cdot 3+10=4
# We say “f prime of 3 equals 2 times negative 1 times 3 plus 10 equals 4.”
def example_14():
    """A model gives height in meters after x seconds. For f(x) = −x² + 10x, find the instantaneous rate at x = 3."""
    a, b, c, x = -1, 10, 0, 3
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 30.15  Marginal cost
# General notation  f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b
# We say “If f of x equals a x squared plus b x plus c, then f prime of x equals two a x
# plus b.”
# This example      f^{\prime}(2)=2\cdot 2\cdot 2+5=13
# We say “f prime of 2 equals 2 times 2 times 2 plus 5 equals 13.”
def example_15():
    """Cost is in dollars at a continuous production level x in kg. For f(x) = 2x² + 5x + 6, find the instantaneous rate at x = 2."""
    a, b, c, x = 2, 5, 6, 2
    def f(t):
        return a*t*t + b*t + c
    h = 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Positive slope',
     'question': 'For f(x) = x², find the instantaneous rate at x = 2.',
     'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
     'substitution': r"f^{\prime}(2)=2\cdot 1\cdot 2+0=4",
     'reading': 'F prime at 2 is the slope of the tangent at that input.',
     'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
               'slope. Our starting height is 4.',
               'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
               'old linear term and constant cancel.',
               'Every remaining term contains h. Divide by h to obtain 2 × 1 × 2 + 1h + 0.',
               'Let h approach zero. The term 1h tends to zero. What remains is 4 + 0 = 4.',
               'The dashed tangent meets the curve at this input. A small positive input change '
               'has a rising first-order trend.'],
     'answer': 'The local slope is 4.',
     'check': 'With h = 0.1, the forward slope is 4.1 and the backward slope is 3.9. Their average '
              'equals the derivative for this quadratic or line.'},
 2: {'title': 'Negative slope',
     'question': 'For f(x) = x², find the instantaneous rate at x = -2.',
     'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
     'substitution': r"f^{\prime}(-2)=2\cdot 1\cdot (-2)+0=-4",
     'reading': 'F prime at -2 is the slope of the tangent at that input.',
     'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
               'slope. Our starting height is 4.',
               'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
               'old linear term and constant cancel.',
               'Every remaining term contains h. Divide by h to obtain 2 × 1 × (-2) + 1h + 0.',
               'Let h approach zero. The term 1h tends to zero. What remains is -4 + 0 = -4.',
               'The dashed tangent meets the curve at this input. A small positive input change '
               'has a falling first-order trend.'],
     'answer': 'The local slope is -4.',
     'check': 'With h = 0.1, the forward slope is -3.9 and the backward slope is -4.1. Their '
              'average equals the derivative for this quadratic or line.'},
 3: {'title': 'Tangent at a minimum',
     'question': 'For f(x) = x², find the instantaneous rate at x = 0.',
     'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
     'substitution': r"f^{\prime}(0)=2\cdot 1\cdot 0+0=0",
     'reading': 'F prime at 0 is the slope of the tangent at that input.',
     'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
               'slope. Our starting height is 0.',
               'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
               'old linear term and constant cancel.',
               'Every remaining term contains h. Divide by h to obtain 2 × 1 × 0 + 1h + 0.',
               'Let h approach zero. The term 1h tends to zero. What remains is 0 + 0 = 0.',
               'The dashed tangent meets the curve at this input. A small positive input change '
               'has a flat first-order trend.'],
     'answer': 'The local slope is 0.',
     'check': 'With h = 0.1, the forward slope is 0.1 and the backward slope is -0.1. Their '
              'average equals the derivative for this quadratic or line.'},
 4: {'title': 'A linear function',
     'question': 'For f(x) = 3x − 5, find the instantaneous rate at x = 2.',
     'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
     'substitution': r"f^{\prime}(2)=2\cdot 0\cdot 2+3=3",
     'reading': 'F prime at 2 is the slope of the tangent at that input.',
     'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
               'slope. Our starting height is 1.',
               'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
               'old linear term and constant cancel.',
               'Every remaining term contains h. Divide by h to obtain 2 × 0 × 2 + 0h + 3.',
               'Let h approach zero. The term 0h tends to zero. What remains is 0 + 3 = 3.',
               'The dashed tangent meets the curve at this input. A small positive input change '
               'has a rising first-order trend.'],
     'answer': 'The local slope is 3.',
     'check': 'With h = 0.1, the forward slope is 3 and the backward slope is 3. Their average '
              'equals the derivative for this quadratic or line.'},
 5: {'title': 'A flat line',
     'question': 'For f(x) = 8, find the instantaneous rate at x = 1.',
     'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
     'substitution': r"f^{\prime}(1)=2\cdot 0\cdot 1+0=0",
     'reading': 'F prime at 1 is the slope of the tangent at that input.',
     'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
               'slope. Our starting height is 8.',
               'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
               'old linear term and constant cancel.',
               'Every remaining term contains h. Divide by h to obtain 2 × 0 × 1 + 0h + 0.',
               'Let h approach zero. The term 0h tends to zero. What remains is 0 + 0 = 0.',
               'The dashed tangent meets the curve at this input. A small positive input change '
               'has a flat first-order trend.'],
     'answer': 'The local slope is 0.',
     'check': 'With h = 0.1, the forward slope is 0 and the backward slope is 0. Their average '
              'equals the derivative for this quadratic or line.'},
 6: {'title': 'Concave curve',
     'question': 'For f(x) = −x² + 4x + 3, find the instantaneous rate at x = 1.',
     'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
     'substitution': r"f^{\prime}(1)=2\cdot (-1)\cdot 1+4=2",
     'reading': 'F prime at 1 is the slope of the tangent at that input.',
     'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
               'slope. Our starting height is 6.',
               'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
               'old linear term and constant cancel.',
               'Every remaining term contains h. Divide by h to obtain 2 × (-1) × 1 + (-1)h + 4.',
               'Let h approach zero. The term (-1)h tends to zero. What remains is -2 + 4 = 2.',
               'The dashed tangent meets the curve at this input. A small positive input change '
               'has a rising first-order trend.'],
     'answer': 'The local slope is 2.',
     'check': 'With h = 0.1, the forward slope is 1.9 and the backward slope is 2.1. Their average '
              'equals the derivative for this quadratic or line.'},
 7: {'title': 'Halfway input',
     'question': 'For f(x) = 2x² + 3x + 1, find the instantaneous rate at x = 0.5.',
     'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
     'substitution': r"f^{\prime}(0.5)=2\cdot 2\cdot 0.5+3=5",
     'reading': 'F prime at 0.5 is the slope of the tangent at that input.',
     'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
               'slope. Our starting height is 3.',
               'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
               'old linear term and constant cancel.',
               'Every remaining term contains h. Divide by h to obtain 2 × 2 × 0.5 + 2h + 3.',
               'Let h approach zero. The term 2h tends to zero. What remains is 2 + 3 = 5.',
               'The dashed tangent meets the curve at this input. A small positive input change '
               'has a rising first-order trend.'],
     'answer': 'The local slope is 5.',
     'check': 'With h = 0.1, the forward slope is 5.2 and the backward slope is 4.8. Their average '
              'equals the derivative for this quadratic or line.'},
 8: {'title': 'A shifted minimum',
     'question': 'For f(x) = 0.5x² − x + 2, find the instantaneous rate at x = 1.',
     'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
     'substitution': r"f^{\prime}(1)=2\cdot 0.5\cdot 1+(-1)=0",
     'reading': 'F prime at 1 is the slope of the tangent at that input.',
     'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
               'slope. Our starting height is 1.5.',
               'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
               'old linear term and constant cancel.',
               'Every remaining term contains h. Divide by h to obtain 2 × 0.5 × 1 + 0.5h + (-1).',
               'Let h approach zero. The term 0.5h tends to zero. What remains is 1 + (-1) = 0.',
               'The dashed tangent meets the curve at this input. A small positive input change '
               'has a flat first-order trend.'],
     'answer': 'The local slope is 0.',
     'check': 'With h = 0.1, the forward slope is 0.05 and the backward slope is -0.05. Their '
              'average equals the derivative for this quadratic or line.'},
 9: {'title': 'A negative input',
     'question': 'For f(x) = 3x² − 4x − 2, find the instantaneous rate at x = -1.',
     'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
     'substitution': r"f^{\prime}(-1)=2\cdot 3\cdot (-1)+(-4)=-10",
     'reading': 'F prime at -1 is the slope of the tangent at that input.',
     'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
               'slope. Our starting height is 5.',
               'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
               'old linear term and constant cancel.',
               'Every remaining term contains h. Divide by h to obtain 2 × 3 × (-1) + 3h + (-4).',
               'Let h approach zero. The term 3h tends to zero. What remains is -6 + (-4) = -10.',
               'The dashed tangent meets the curve at this input. A small positive input change '
               'has a falling first-order trend.'],
     'answer': 'The local slope is -10.',
     'check': 'With h = 0.1, the forward slope is -9.7 and the backward slope is -10.3. Their '
              'average equals the derivative for this quadratic or line.'},
 10: {'title': 'A falling curve',
      'question': 'For f(x) = −2x² + 2x + 4, find the instantaneous rate at x = 2.',
      'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
      'substitution': r"f^{\prime}(2)=2\cdot (-2)\cdot 2+2=-6",
      'reading': 'F prime at 2 is the slope of the tangent at that input.',
      'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
                'slope. Our starting height is 0.',
                'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
                'old linear term and constant cancel.',
                'Every remaining term contains h. Divide by h to obtain 2 × (-2) × 2 + (-2)h + 2.',
                'Let h approach zero. The term (-2)h tends to zero. What remains is -8 + 2 = -6.',
                'The dashed tangent meets the curve at this input. A small positive input change '
                'has a falling first-order trend.'],
      'answer': 'The local slope is -6.',
      'check': 'With h = 0.1, the forward slope is -6.2 and the backward slope is -5.8. Their '
               'average equals the derivative for this quadratic or line.'},
 11: {'title': 'Cart velocity',
      'question': 'Position is in meters and x is time in seconds. For f(x) = 2x² + 3x, find the '
                  'instantaneous rate at x = 4.',
      'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
      'substitution': r"f^{\prime}(4)=2\cdot 2\cdot 4+3=19",
      'reading': 'F prime at 4 is the slope of the tangent at that input.',
      'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
                'slope. Our starting height is 44.',
                'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
                'old linear term and constant cancel.',
                'Every remaining term contains h. Divide by h to obtain 2 × 2 × 4 + 2h + 3.',
                'Let h approach zero. The term 2h tends to zero. What remains is 16 + 3 = 19.',
                'The dashed tangent meets the curve at this input. A small positive input change '
                'has a rising first-order trend.'],
      'answer': 'The local slope is 19 m/s.',
      'check': 'With h = 0.1, the forward slope is 19.2 and the backward slope is 18.8. Their '
               'average equals the derivative for this quadratic or line.'},
 12: {'title': 'Garden area',
      'question': 'Area is in m² and x is a square’s side in meters. For f(x) = x², find the '
                  'instantaneous rate at x = 5.',
      'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
      'substitution': r"f^{\prime}(5)=2\cdot 1\cdot 5+0=10",
      'reading': 'F prime at 5 is the slope of the tangent at that input.',
      'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
                'slope. Our starting height is 25.',
                'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
                'old linear term and constant cancel.',
                'Every remaining term contains h. Divide by h to obtain 2 × 1 × 5 + 1h + 0.',
                'Let h approach zero. The term 1h tends to zero. What remains is 10 + 0 = 10.',
                'The dashed tangent meets the curve at this input. A small positive input change '
                'has a rising first-order trend.'],
      'answer': 'The local slope is 10 m² per m.',
      'check': 'With h = 0.1, the forward slope is 10.1 and the backward slope is 9.9. Their '
               'average equals the derivative for this quadratic or line.'},
 13: {'title': 'Transfer speed',
      'question': 'Downloaded volume is in MB after x seconds. For f(x) = 0.5x² + 2x + 10, find '
                  'the instantaneous rate at x = 6.',
      'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
      'substitution': r"f^{\prime}(6)=2\cdot 0.5\cdot 6+2=8",
      'reading': 'F prime at 6 is the slope of the tangent at that input.',
      'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
                'slope. Our starting height is 40.',
                'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
                'old linear term and constant cancel.',
                'Every remaining term contains h. Divide by h to obtain 2 × 0.5 × 6 + 0.5h + 2.',
                'Let h approach zero. The term 0.5h tends to zero. What remains is 6 + 2 = 8.',
                'The dashed tangent meets the curve at this input. A small positive input change '
                'has a rising first-order trend.'],
      'answer': 'The local slope is 8 MB/s.',
      'check': 'With h = 0.1, the forward slope is 8.05 and the backward slope is 7.95. Their '
               'average equals the derivative for this quadratic or line.'},
 14: {'title': 'Changing height',
      'question': 'A model gives height in meters after x seconds. For f(x) = −x² + 10x, find the '
                  'instantaneous rate at x = 3.',
      'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
      'substitution': r"f^{\prime}(3)=2\cdot (-1)\cdot 3+10=4",
      'reading': 'F prime at 3 is the slope of the tangent at that input.',
      'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
                'slope. Our starting height is 21.',
                'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
                'old linear term and constant cancel.',
                'Every remaining term contains h. Divide by h to obtain 2 × (-1) × 3 + (-1)h + 10.',
                'Let h approach zero. The term (-1)h tends to zero. What remains is -6 + 10 = 4.',
                'The dashed tangent meets the curve at this input. A small positive input change '
                'has a rising first-order trend.'],
      'answer': 'The local slope is 4 m/s.',
      'check': 'With h = 0.1, the forward slope is 3.9 and the backward slope is 4.1. Their '
               'average equals the derivative for this quadratic or line.'},
 15: {'title': 'Marginal cost',
      'question': 'Cost is in dollars at a continuous production level x in kg. For f(x) = 2x² + '
                  '5x + 6, find the instantaneous rate at x = 2.',
      'notation': r"f(x)=ax^2+bx+c,\quad f^{\prime}(x)=2ax+b",
      'substitution': r"f^{\prime}(2)=2\cdot 2\cdot 2+5=13",
      'reading': 'F prime at 2 is the slope of the tangent at that input.',
      'steps': ['Choose a nonzero step h. Divide the difference in heights by h to get the step '
                'slope. Our starting height is 24.',
                'Expand (x + h)² as x² + 2xh + h². Subtract the original height. The old square, '
                'old linear term and constant cancel.',
                'Every remaining term contains h. Divide by h to obtain 2 × 2 × 2 + 2h + 5.',
                'Let h approach zero. The term 2h tends to zero. What remains is 8 + 5 = 13.',
                'The dashed tangent meets the curve at this input. A small positive input change '
                'has a rising first-order trend.'],
      'answer': 'The local slope is 13 dollars per kg.',
      'check': 'With h = 0.1, the forward slope is 13.2 and the backward slope is 12.8. Their '
               'average equals the derivative for this quadratic or line.'}}
