"""31   Partial derivative

General notation
We say “The partial derivative of f with respect to x at x comma y is the limit of the change in f divided by h as h approaches zero, with y fixed.”

This example
We say “The x slope at (2, 5) is estimated by subtracting 1.99 squared plus 15 from 2.01 squared plus 15, then dividing by 0.02. This gives 4.”

OpenStax, Calculus 3, §4.3  Partial derivatives
"""

SOURCE = "https://openstax.org/books/calculus-volume-3/pages/4-3-partial-derivatives"

CARD_NOTATION = (
    r"\frac{\partial f}{\partial x}(x,y)=\lim_{h\to0}\frac{f(x+h,y)-f(x,y)}{h}",
    r"f_x(2,5)\approx[(2.01^2+15)-(1.99^2+15)]/0.02=4",
)


# %% 31.01  A circular bowl
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(2,3)=2\cdot 2+0\cdot 3=4
# We say “At (2, 3), the x slope equals 2 times 2 plus 0 times 3 equals 4.”
def example_01():
    """Find the partial derivative in x of f(x, y) = x² + y² at (2, 3)."""
    a, b, c, y = 1, 0, 1, 3
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = 2, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 31.02  Two factors
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(3,4)=0\cdot 3+1\cdot 4=4
# We say “At (3, 4), the x slope equals 0 times 3 plus 1 times 4 equals 4.”
def example_02():
    """Find the partial derivative in x of f(x, y) = xy at (3, 4)."""
    a, b, c, y = 0, 1, 0, 4
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = 3, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 31.03  No x dependence
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(-1,3)=0\cdot (-1)+0\cdot 3=0
# We say “At (negative 1, 3), the x slope equals 0 times negative 1 plus 0 times 3 equals
# 0.”
def example_03():
    """Find the partial derivative in x of f(x, y) = y² at (-1, 3)."""
    a, b, c, y = 0, 0, 1, 3
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = -1, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 31.04  A mixed term
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(-2,4)=4\cdot (-2)+1\cdot 4=-4
# We say “At (negative 2, 4), the x slope equals 4 times negative 2 plus 1 times 4 equals
# negative 4.”
def example_04():
    """Find the partial derivative in x of f(x, y) = 2x² + xy + y² at (-2, 4)."""
    a, b, c, y = 2, 1, 1, 4
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = -2, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 31.05  Equal inputs
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(3,3)=2\cdot 3+(-2)\cdot 3=0
# We say “At (3, 3), the x slope equals 2 times 3 plus negative 2 times 3 equals 0.”
def example_05():
    """Find the partial derivative in x of f(x, y) = x² − 2xy + y² at (3, 3)."""
    a, b, c, y = 1, -2, 1, 3
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = 3, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 31.06  A signed interaction
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(1,-2)=(-2)\cdot 1+3\cdot (-2)=-8
# We say “At (1, negative 2), the x slope equals negative 2 times 1 plus 3 times negative 2
# equals negative 8.”
def example_06():
    """Find the partial derivative in x of f(x, y) = −x² + 3xy − 2y² at (1, -2)."""
    a, b, c, y = -1, 3, -2, -2
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = 1, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 31.07  Half a square
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(-3,2)=1\cdot (-3)+0\cdot 2=-3
# We say “At (negative 3, 2), the x slope equals 1 times negative 3 plus 0 times 2 equals
# negative 3.”
def example_07():
    """Find the partial derivative in x of f(x, y) = 0.5x² − y² at (-3, 2)."""
    a, b, c, y = 0.5, 0, -1, 2
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = -3, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 31.08  Both inputs zero
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(0,0)=2\cdot 0+1\cdot 0=0
# We say “At (0, 0), the x slope equals 2 times 0 plus 1 times 0 equals 0.”
def example_08():
    """Find the partial derivative in x of f(x, y) = x² + xy + y² at (0, 0)."""
    a, b, c, y = 1, 1, 1, 0
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = 0, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 31.09  A negative y
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(3,-1)=4\cdot 3+1\cdot (-1)=11
# We say “At (3, negative 1), the x slope equals 4 times 3 plus 1 times negative 1 equals
# 11.”
def example_09():
    """Find the partial derivative in x of f(x, y) = 2x² + xy at (3, -1)."""
    a, b, c, y = 2, 1, 0, -1
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = 3, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 31.10  A fractional y
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(1,0.5)=2\cdot 1+4\cdot 0.5=4
# We say “At (1, 0.5), the x slope equals 2 times 1 plus 4 times 0.5 equals 4.”
def example_10():
    """Find the partial derivative in x of f(x, y) = x² + 4xy − y² at (1, 0.5)."""
    a, b, c, y = 1, 4, -1, 0.5
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = 1, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 31.11  Banner area
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(6,4)=0\cdot 6+1\cdot 4=4
# We say “At (6, 4), the x slope equals 0 times 6 plus 1 times 4 equals 4.”
def example_11():
    """The width x and height y are in meters. Change only the width. Find the partial derivative in x of f(x, y) = xy at (6, 4)."""
    a, b, c, y = 0, 1, 0, 4
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = 6, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 31.12  Tracking error
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(3,2)=2\cdot 3+0\cdot 2=6
# We say “At (3, 2), the x slope equals 2 times 3 plus 0 times 2 equals 6.”
def example_12():
    """A position loss uses two offsets in meters. Vary only the horizontal error. Find the partial derivative in x of f(x, y) = x² + y² at (3, 2)."""
    a, b, c, y = 1, 0, 1, 2
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = 3, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 31.13  Calibration loss
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(5,3)=2\cdot 5+(-2)\cdot 3=4
# We say “At (5, 3), the x slope equals 2 times 5 plus negative 2 times 3 equals 4.”
def example_13():
    """A prediction x is compared with a fixed reading y. The loss is squared error. Find the partial derivative in x of f(x, y) = x² − 2xy + y² at (5, 3)."""
    a, b, c, y = 1, -2, 1, 3
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = 5, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 31.14  Workload model
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(4,3)=4\cdot 4+1\cdot 3=19
# We say “At (4, 3), the x slope equals 4 times 4 plus 1 times 3 equals 19.”
def example_14():
    """Estimated time in seconds depends on continuous load x and a fixed background index y. Find the partial derivative in x of f(x, y) = 2x² + xy at (4, 3)."""
    a, b, c, y = 2, 1, 0, 3
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = 4, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# %% 31.15  Material cost
# General notation  f=ax^2+bxy+cy^2,\quad f_x=2ax+by
# We say “For f equal to a x squared plus b x y plus c y squared, the partial derivative
# with respect to x is two a x plus b y.”
# This example      f_x(2,6)=1\cdot 2+1\cdot 6=8
# We say “At (2, 6), the x slope equals 1 times 2 plus 1 times 6 equals 8.”
def example_15():
    """A simplified cost in dollars depends on order mass x in kg and a fixed supplier factor y. Find the partial derivative in x of f(x, y) = 0.5x² + xy at (2, 6)."""
    a, b, c, y = 0.5, 1, 0, 6
    def f(x):
        return a*x*x + b*x*y + c*y*y
    x, h = 2, 0.1
    result = (f(x+h) - f(x-h)) / (2*h)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'A circular bowl',
     'question': 'Find the partial derivative in x of f(x, y) = x² + y² at (2, 3).',
     'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
     'substitution': r"f_x(2,3)=2\cdot 2+0\cdot 3=4",
     'reading': 'Partial f with respect to x, evaluated at x equals 2, y equals 3.',
     'steps': ['Fix y = 3. The x² term contributes 2 × 1 × 2 = 4 by the power rule.',
               'The mixed term is linear in x with coefficient 0 × 3 = 0. The y² term is constant '
               'in this slice, so its x slope is zero.',
               'Add the two x contributions. 4 + 0 = 4.',
               'The plot shows the slice at y = 3. Its tangent at x = 2 has this slope. Letting y '
               'change would answer a different question.'],
     'answer': 'The x slope is 4.',
     'check': 'The two samples at x = 1.9 and 2.1 are 0.2 apart. Divide their height difference '
              '0.8 by 0.2 to recover 4.'},
 2: {'title': 'Two factors',
     'question': 'Find the partial derivative in x of f(x, y) = xy at (3, 4).',
     'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
     'substitution': r"f_x(3,4)=0\cdot 3+1\cdot 4=4",
     'reading': 'Partial f with respect to x, evaluated at x equals 3, y equals 4.',
     'steps': ['Fix y = 4. The x² term contributes 2 × 0 × 3 = 0 by the power rule.',
               'The mixed term is linear in x with coefficient 1 × 4 = 4. The y² term is constant '
               'in this slice, so its x slope is zero.',
               'Add the two x contributions. 0 + 4 = 4.',
               'The plot shows the slice at y = 4. Its tangent at x = 3 has this slope. Letting y '
               'change would answer a different question.'],
     'answer': 'The x slope is 4.',
     'check': 'The two samples at x = 2.9 and 3.1 are 0.2 apart. Divide their height difference '
              '0.8 by 0.2 to recover 4.'},
 3: {'title': 'No x dependence',
     'question': 'Find the partial derivative in x of f(x, y) = y² at (-1, 3).',
     'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
     'substitution': r"f_x(-1,3)=0\cdot (-1)+0\cdot 3=0",
     'reading': 'Partial f with respect to x, evaluated at x equals -1, y equals 3.',
     'steps': ['Fix y = 3. The x² term contributes 2 × 0 × (-1) = 0 by the power rule.',
               'The mixed term is linear in x with coefficient 0 × 3 = 0. The y² term is constant '
               'in this slice, so its x slope is zero.',
               'Add the two x contributions. 0 + 0 = 0.',
               'The plot shows the slice at y = 3. Its tangent at x = -1 has this slope. Letting y '
               'change would answer a different question.'],
     'answer': 'The x slope is 0.',
     'check': 'The two samples at x = -1.1 and -0.9 are 0.2 apart. Divide their height difference '
              '0 by 0.2 to recover 0.'},
 4: {'title': 'A mixed term',
     'question': 'Find the partial derivative in x of f(x, y) = 2x² + xy + y² at (-2, 4).',
     'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
     'substitution': r"f_x(-2,4)=4\cdot (-2)+1\cdot 4=-4",
     'reading': 'Partial f with respect to x, evaluated at x equals -2, y equals 4.',
     'steps': ['Fix y = 4. The x² term contributes 2 × 2 × (-2) = -8 by the power rule.',
               'The mixed term is linear in x with coefficient 1 × 4 = 4. The y² term is constant '
               'in this slice, so its x slope is zero.',
               'Add the two x contributions. -8 + 4 = -4.',
               'The plot shows the slice at y = 4. Its tangent at x = -2 has this slope. Letting y '
               'change would answer a different question.'],
     'answer': 'The x slope is -4.',
     'check': 'The two samples at x = -2.1 and -1.9 are 0.2 apart. Divide their height difference '
              '-0.8 by 0.2 to recover -4.'},
 5: {'title': 'Equal inputs',
     'question': 'Find the partial derivative in x of f(x, y) = x² − 2xy + y² at (3, 3).',
     'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
     'substitution': r"f_x(3,3)=2\cdot 3+(-2)\cdot 3=0",
     'reading': 'Partial f with respect to x, evaluated at x equals 3, y equals 3.',
     'steps': ['Fix y = 3. The x² term contributes 2 × 1 × 3 = 6 by the power rule.',
               'The mixed term is linear in x with coefficient -2 × 3 = -6. The y² term is '
               'constant in this slice, so its x slope is zero.',
               'Add the two x contributions. 6 + (-6) = 0.',
               'The plot shows the slice at y = 3. Its tangent at x = 3 has this slope. Letting y '
               'change would answer a different question.'],
     'answer': 'The x slope is 0.',
     'check': 'The two samples at x = 2.9 and 3.1 are 0.2 apart. Divide their height difference 0 '
              'by 0.2 to recover 0.'},
 6: {'title': 'A signed interaction',
     'question': 'Find the partial derivative in x of f(x, y) = −x² + 3xy − 2y² at (1, -2).',
     'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
     'substitution': r"f_x(1,-2)=(-2)\cdot 1+3\cdot (-2)=-8",
     'reading': 'Partial f with respect to x, evaluated at x equals 1, y equals -2.',
     'steps': ['Fix y = -2. The x² term contributes 2 × (-1) × 1 = -2 by the power rule.',
               'The mixed term is linear in x with coefficient 3 × (-2) = -6. The y² term is '
               'constant in this slice, so its x slope is zero.',
               'Add the two x contributions. -2 + (-6) = -8.',
               'The plot shows the slice at y = -2. Its tangent at x = 1 has this slope. Letting y '
               'change would answer a different question.'],
     'answer': 'The x slope is -8.',
     'check': 'The two samples at x = 0.9 and 1.1 are 0.2 apart. Divide their height difference '
              '-1.6 by 0.2 to recover -8.'},
 7: {'title': 'Half a square',
     'question': 'Find the partial derivative in x of f(x, y) = 0.5x² − y² at (-3, 2).',
     'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
     'substitution': r"f_x(-3,2)=1\cdot (-3)+0\cdot 2=-3",
     'reading': 'Partial f with respect to x, evaluated at x equals -3, y equals 2.',
     'steps': ['Fix y = 2. The x² term contributes 2 × 0.5 × (-3) = -3 by the power rule.',
               'The mixed term is linear in x with coefficient 0 × 2 = 0. The y² term is constant '
               'in this slice, so its x slope is zero.',
               'Add the two x contributions. -3 + 0 = -3.',
               'The plot shows the slice at y = 2. Its tangent at x = -3 has this slope. Letting y '
               'change would answer a different question.'],
     'answer': 'The x slope is -3.',
     'check': 'The two samples at x = -3.1 and -2.9 are 0.2 apart. Divide their height difference '
              '-0.6 by 0.2 to recover -3.'},
 8: {'title': 'Both inputs zero',
     'question': 'Find the partial derivative in x of f(x, y) = x² + xy + y² at (0, 0).',
     'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
     'substitution': r"f_x(0,0)=2\cdot 0+1\cdot 0=0",
     'reading': 'Partial f with respect to x, evaluated at x equals 0, y equals 0.',
     'steps': ['Fix y = 0. The x² term contributes 2 × 1 × 0 = 0 by the power rule.',
               'The mixed term is linear in x with coefficient 1 × 0 = 0. The y² term is constant '
               'in this slice, so its x slope is zero.',
               'Add the two x contributions. 0 + 0 = 0.',
               'The plot shows the slice at y = 0. Its tangent at x = 0 has this slope. Letting y '
               'change would answer a different question.'],
     'answer': 'The x slope is 0.',
     'check': 'The two samples at x = -0.1 and 0.1 are 0.2 apart. Divide their height difference 0 '
              'by 0.2 to recover 0.'},
 9: {'title': 'A negative y',
     'question': 'Find the partial derivative in x of f(x, y) = 2x² + xy at (3, -1).',
     'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
     'substitution': r"f_x(3,-1)=4\cdot 3+1\cdot (-1)=11",
     'reading': 'Partial f with respect to x, evaluated at x equals 3, y equals -1.',
     'steps': ['Fix y = -1. The x² term contributes 2 × 2 × 3 = 12 by the power rule.',
               'The mixed term is linear in x with coefficient 1 × (-1) = -1. The y² term is '
               'constant in this slice, so its x slope is zero.',
               'Add the two x contributions. 12 + (-1) = 11.',
               'The plot shows the slice at y = -1. Its tangent at x = 3 has this slope. Letting y '
               'change would answer a different question.'],
     'answer': 'The x slope is 11.',
     'check': 'The two samples at x = 2.9 and 3.1 are 0.2 apart. Divide their height difference '
              '2.2 by 0.2 to recover 11.'},
 10: {'title': 'A fractional y',
      'question': 'Find the partial derivative in x of f(x, y) = x² + 4xy − y² at (1, 0.5).',
      'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
      'substitution': r"f_x(1,0.5)=2\cdot 1+4\cdot 0.5=4",
      'reading': 'Partial f with respect to x, evaluated at x equals 1, y equals 0.5.',
      'steps': ['Fix y = 0.5. The x² term contributes 2 × 1 × 1 = 2 by the power rule.',
                'The mixed term is linear in x with coefficient 4 × 0.5 = 2. The y² term is '
                'constant in this slice, so its x slope is zero.',
                'Add the two x contributions. 2 + 2 = 4.',
                'The plot shows the slice at y = 0.5. Its tangent at x = 1 has this slope. Letting '
                'y change would answer a different question.'],
      'answer': 'The x slope is 4.',
      'check': 'The two samples at x = 0.9 and 1.1 are 0.2 apart. Divide their height difference '
               '0.8 by 0.2 to recover 4.'},
 11: {'title': 'Banner area',
      'question': 'The width x and height y are in meters. Change only the width. Find the partial '
                  'derivative in x of f(x, y) = xy at (6, 4).',
      'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
      'substitution': r"f_x(6,4)=0\cdot 6+1\cdot 4=4",
      'reading': 'Partial f with respect to x, evaluated at x equals 6, y equals 4.',
      'steps': ['Fix y = 4. The x² term contributes 2 × 0 × 6 = 0 by the power rule.',
                'The mixed term is linear in x with coefficient 1 × 4 = 4. The y² term is constant '
                'in this slice, so its x slope is zero.',
                'Add the two x contributions. 0 + 4 = 4.',
                'The plot shows the slice at y = 4. Its tangent at x = 6 has this slope. Letting y '
                'change would answer a different question.'],
      'answer': 'The x slope is 4 m² per m.',
      'check': 'The two samples at x = 5.9 and 6.1 are 0.2 apart. Divide their height difference '
               '0.8 by 0.2 to recover 4.'},
 12: {'title': 'Tracking error',
      'question': 'A position loss uses two offsets in meters. Vary only the horizontal error. '
                  'Find the partial derivative in x of f(x, y) = x² + y² at (3, 2).',
      'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
      'substitution': r"f_x(3,2)=2\cdot 3+0\cdot 2=6",
      'reading': 'Partial f with respect to x, evaluated at x equals 3, y equals 2.',
      'steps': ['Fix y = 2. The x² term contributes 2 × 1 × 3 = 6 by the power rule.',
                'The mixed term is linear in x with coefficient 0 × 2 = 0. The y² term is constant '
                'in this slice, so its x slope is zero.',
                'Add the two x contributions. 6 + 0 = 6.',
                'The plot shows the slice at y = 2. Its tangent at x = 3 has this slope. Letting y '
                'change would answer a different question.'],
      'answer': 'The x slope is 6 m² per m.',
      'check': 'The two samples at x = 2.9 and 3.1 are 0.2 apart. Divide their height difference '
               '1.2 by 0.2 to recover 6.'},
 13: {'title': 'Calibration loss',
      'question': 'A prediction x is compared with a fixed reading y. The loss is squared error. '
                  'Find the partial derivative in x of f(x, y) = x² − 2xy + y² at (5, 3).',
      'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
      'substitution': r"f_x(5,3)=2\cdot 5+(-2)\cdot 3=4",
      'reading': 'Partial f with respect to x, evaluated at x equals 5, y equals 3.',
      'steps': ['Fix y = 3. The x² term contributes 2 × 1 × 5 = 10 by the power rule.',
                'The mixed term is linear in x with coefficient -2 × 3 = -6. The y² term is '
                'constant in this slice, so its x slope is zero.',
                'Add the two x contributions. 10 + (-6) = 4.',
                'The plot shows the slice at y = 3. Its tangent at x = 5 has this slope. Letting y '
                'change would answer a different question.'],
      'answer': 'The x slope is 4 per prediction unit.',
      'check': 'The two samples at x = 4.9 and 5.1 are 0.2 apart. Divide their height difference '
               '0.8 by 0.2 to recover 4.'},
 14: {'title': 'Workload model',
      'question': 'Estimated time in seconds depends on continuous load x and a fixed background '
                  'index y. Find the partial derivative in x of f(x, y) = 2x² + xy at (4, 3).',
      'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
      'substitution': r"f_x(4,3)=4\cdot 4+1\cdot 3=19",
      'reading': 'Partial f with respect to x, evaluated at x equals 4, y equals 3.',
      'steps': ['Fix y = 3. The x² term contributes 2 × 2 × 4 = 16 by the power rule.',
                'The mixed term is linear in x with coefficient 1 × 3 = 3. The y² term is constant '
                'in this slice, so its x slope is zero.',
                'Add the two x contributions. 16 + 3 = 19.',
                'The plot shows the slice at y = 3. Its tangent at x = 4 has this slope. Letting y '
                'change would answer a different question.'],
      'answer': 'The x slope is 19 seconds per load unit.',
      'check': 'The two samples at x = 3.9 and 4.1 are 0.2 apart. Divide their height difference '
               '3.8 by 0.2 to recover 19.'},
 15: {'title': 'Material cost',
      'question': 'A simplified cost in dollars depends on order mass x in kg and a fixed supplier '
                  'factor y. Find the partial derivative in x of f(x, y) = 0.5x² + xy at (2, 6).',
      'notation': r"f=ax^2+bxy+cy^2,\quad f_x=2ax+by",
      'substitution': r"f_x(2,6)=1\cdot 2+1\cdot 6=8",
      'reading': 'Partial f with respect to x, evaluated at x equals 2, y equals 6.',
      'steps': ['Fix y = 6. The x² term contributes 2 × 0.5 × 2 = 2 by the power rule.',
                'The mixed term is linear in x with coefficient 1 × 6 = 6. The y² term is constant '
                'in this slice, so its x slope is zero.',
                'Add the two x contributions. 2 + 6 = 8.',
                'The plot shows the slice at y = 6. Its tangent at x = 2 has this slope. Letting y '
                'change would answer a different question.'],
      'answer': 'The x slope is 8 dollars per kg.',
      'check': 'The two samples at x = 1.9 and 2.1 are 0.2 apart. Divide their height difference '
               '1.6 by 0.2 to recover 8.'}}
