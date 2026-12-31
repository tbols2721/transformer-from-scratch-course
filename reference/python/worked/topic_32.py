"""32   Gradient

General notation
We say “Del f, or the gradient of f, is the vector of partial derivatives of f with respect to x and y, in that order.”

This example
We say “The gradient at (2, 1) is the vector with entries 2 times 2 and 2 times 1. That is (4, 2).”

OpenStax, Calculus 3, §4.6  Directional derivatives and the gradient
"""

SOURCE = "https://openstax.org/books/calculus-volume-3/pages/4-6-directional-derivatives-and-the-gradient"

CARD_NOTATION = (
    r"\nabla f=\left(\frac{\partial f}{\partial x},\frac{\partial f}{\partial y}\right)",
    r"\nabla f(2,1)=(2\cdot2,2\cdot1)=(4,2)",
)


# %% 32.01  Unequal slopes
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(2,1)=(2\cdot 2+0\cdot 1,0\cdot 2+2\cdot 1)=(4,2)
# We say “At (2, 1), the x slope equals 2 times 2 plus 0 times 1 equals 4. The y slope
# equals 0 times 2 plus 2 times 1 equals 2. The gradient is (4, 2).”
def example_01():
    """Find the gradient of f(x, y) = x² + y² at (2, 1)."""
    a, b, c = 1, 0, 1
    x, y = 2, 1
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# %% 32.02  A stationary point
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(0,0)=(2\cdot 0+0\cdot 0,0\cdot 0+2\cdot 0)=(0,0)
# We say “At (0, 0), the x slope equals 2 times 0 plus 0 times 0 equals 0. The y slope
# equals 0 times 0 plus 2 times 0 equals 0. The gradient is (0, 0).”
def example_02():
    """Find the gradient of f(x, y) = x² + y² at (0, 0)."""
    a, b, c = 1, 0, 1
    x, y = 0, 0
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# %% 32.03  A saddle surface
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(2,-1)=(2\cdot 2+0\cdot (-1),0\cdot 2+(-2)\cdot (-1))=(4,2)
# We say “At (2, negative 1), the x slope equals 2 times 2 plus 0 times negative 1 equals 4.
# The y slope equals 0 times 2 plus negative 2 times negative 1 equals 2. The gradient is
# (4, 2).”
def example_03():
    """Find the gradient of f(x, y) = x² − y² at (2, -1)."""
    a, b, c = 1, 0, -1
    x, y = 2, -1
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# %% 32.04  Coupled inputs
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(1,4)=(0\cdot 1+1\cdot 4,1\cdot 1+0\cdot 4)=(4,1)
# We say “At (1, 4), the x slope equals 0 times 1 plus 1 times 4 equals 4. The y slope
# equals 1 times 1 plus 0 times 4 equals 1. The gradient is (4, 1).”
def example_04():
    """Find the gradient of f(x, y) = xy at (1, 4)."""
    a, b, c = 0, 1, 0
    x, y = 1, 4
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# %% 32.05  A valley of minima
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(2,2)=(2\cdot 2+(-2)\cdot 2,(-2)\cdot 2+2\cdot 2)=(0,0)
# We say “At (2, 2), the x slope equals 2 times 2 plus negative 2 times 2 equals 0. The y
# slope equals negative 2 times 2 plus 2 times 2 equals 0. The gradient is (0, 0).”
def example_05():
    """Find the gradient of f(x, y) = x² − 2xy + y² at (2, 2)."""
    a, b, c = 1, -2, 1
    x, y = 2, 2
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# %% 32.06  A shared direction
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(-3,1)=(2\cdot (-3)+2\cdot 1,2\cdot (-3)+2\cdot 1)=(-4,-4)
# We say “At (negative 3, 1), the x slope equals 2 times negative 3 plus 2 times 1 equals
# negative 4. The y slope equals 2 times negative 3 plus 2 times 1 equals negative 4. The
# gradient is (negative 4, negative 4).”
def example_06():
    """Find the gradient of f(x, y) = x² + 2xy + y² at (-3, 1)."""
    a, b, c = 1, 2, 1
    x, y = -3, 1
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# %% 32.07  Unequal curvature
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(-1,1)=(4\cdot (-1)+0\cdot 1,0\cdot (-1)+2\cdot 1)=(-4,2)
# We say “At (negative 1, 1), the x slope equals 4 times negative 1 plus 0 times 1 equals
# negative 4. The y slope equals 0 times negative 1 plus 2 times 1 equals 2. The gradient is
# (negative 4, 2).”
def example_07():
    """Find the gradient of f(x, y) = 2x² + y² at (-1, 1)."""
    a, b, c = 2, 0, 1
    x, y = -1, 1
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# %% 32.08  Only y varies the output
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(2,-3)=(0\cdot 2+0\cdot (-3),0\cdot 2+4\cdot (-3))=(0,-12)
# We say “At (2, negative 3), the x slope equals 0 times 2 plus 0 times negative 3 equals 0.
# The y slope equals 0 times 2 plus 4 times negative 3 equals negative 12. The gradient is
# (0, negative 12).”
def example_08():
    """Find the gradient of f(x, y) = 2y² at (2, -3)."""
    a, b, c = 0, 0, 2
    x, y = 2, -3
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# %% 32.09  A downward bowl
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(3,2)=((-2)\cdot 3+0\cdot 2,0\cdot 3+(-2)\cdot 2)=(-6,-4)
# We say “At (3, 2), the x slope equals negative 2 times 3 plus 0 times 2 equals negative 6.
# The y slope equals 0 times 3 plus negative 2 times 2 equals negative 4. The gradient is
# (negative 6, negative 4).”
def example_09():
    """Find the gradient of f(x, y) = −x² − y² at (3, 2)."""
    a, b, c = -1, 0, -1
    x, y = 3, 2
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# %% 32.10  Only x varies the output
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(0.5,1)=(2\cdot 0.5+0\cdot 1,0\cdot 0.5+0\cdot 1)=(1,0)
# We say “At (0.5, 1), the x slope equals 2 times 0.5 plus 0 times 1 equals 1. The y slope
# equals 0 times 0.5 plus 0 times 1 equals 0. The gradient is (1, 0).”
def example_10():
    """Find the gradient of f(x, y) = x² at (0.5, 1)."""
    a, b, c = 1, 0, 0
    x, y = 0.5, 1
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# %% 32.11  Position penalty
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(3,4)=(2\cdot 3+0\cdot 4,0\cdot 3+2\cdot 4)=(6,8)
# We say “At (3, 4), the x slope equals 2 times 3 plus 0 times 4 equals 6. The y slope
# equals 0 times 3 plus 2 times 4 equals 8. The gradient is (6, 8).”
def example_11():
    """A tracker penalizes offsets x and y in meters. Find the local change in its squared distance. Find the gradient of f(x, y) = x² + y² at (3, 4)."""
    a, b, c = 1, 0, 1
    x, y = 3, 4
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# %% 32.12  Area sensitivity
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(5,2)=(0\cdot 5+1\cdot 2,1\cdot 5+0\cdot 2)=(2,5)
# We say “At (5, 2), the x slope equals 0 times 5 plus 1 times 2 equals 2. The y slope
# equals 1 times 5 plus 0 times 2 equals 5. The gradient is (2, 5).”
def example_12():
    """A rectangle has dimensions x and y in meters. Study its area. Find the gradient of f(x, y) = xy at (5, 2)."""
    a, b, c = 0, 1, 0
    x, y = 5, 2
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# %% 32.13  Prediction error
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(7,4)=(2\cdot 7+(-2)\cdot 4,(-2)\cdot 7+2\cdot 4)=(6,-6)
# We say “At (7, 4), the x slope equals 2 times 7 plus negative 2 times 4 equals 6. The y
# slope equals negative 2 times 7 plus 2 times 4 equals negative 6. The gradient is (6,
# negative 6).”
def example_13():
    """A model predicts x against target y. Both are dimensionless. Study the squared error. Find the gradient of f(x, y) = x² − 2xy + y² at (7, 4)."""
    a, b, c = 1, -2, 1
    x, y = 7, 4
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# %% 32.14  Hill profile
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(2,1)=((-2)\cdot 2+0\cdot 1,0\cdot 2+(-4)\cdot 1)=(-4,-4)
# We say “At (2, 1), the x slope equals negative 2 times 2 plus 0 times 1 equals negative 4.
# The y slope equals 0 times 2 plus negative 4 times 1 equals negative 4. The gradient is
# (negative 4, negative 4).”
def example_14():
    """An elevation model measures height relative to a summit. The map axes and height are in meters. Find the gradient of f(x, y) = −x² − 2y² at (2, 1)."""
    a, b, c = -1, 0, -2
    x, y = 2, 1
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# %% 32.15  Training loss
# General notation  f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)
# We say “For f equal to a x squared plus b x y plus c y squared, the gradient has
# components two a x plus b y and b x plus two c y.”
# This example      \nabla f(-2,1)=(2\cdot (-2)+1\cdot 1,1\cdot (-2)+2\cdot 1)=(-3,0)
# We say “At (negative 2, 1), the x slope equals 2 times negative 2 plus 1 times 1 equals
# negative 3. The y slope equals 1 times negative 2 plus 2 times 1 equals 0. The gradient is
# (negative 3, 0).”
def example_15():
    """Two signed model weights affect a toy loss. Find the sensitivities. Find the gradient of f(x, y) = x² + xy + y² at (-2, 1)."""
    a, b, c = 1, 1, 1
    x, y = -2, 1
    result = [2*a*x + b*y, b*x + 2*c*y]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Unequal slopes',
     'question': 'Find the gradient of f(x, y) = x² + y² at (2, 1).',
     'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
     'substitution': r"\nabla f(2,1)=(2\cdot 2+0\cdot 1,0\cdot 2+2\cdot 1)=(4,2)",
     'reading': 'Del f, the vector of partial slopes, evaluated at x equals 2, y equals 1.',
     'steps': ['Fix y = 1. The x² term contributes 2 × 1 × 2 = 4 by the power rule.',
               'The mixed term is linear in x with coefficient 0 × 1 = 0. The y² term is constant '
               'in this slice, so its x slope is zero.',
               'Add the two x contributions. 4 + 0 = 4.',
               'Now hold x = 2 fixed. Differentiate xy and y² in y. The weighted contributions are '
               '0 and 2. Together they give 2.',
               'Keep the slopes in x, y order. The arrow crosses a level curve toward larger '
               'values. Its display length is scaled.'],
     'answer': 'The gradient is [4, 2].',
     'check': 'The squared length of this vector is 20. A step along (1, 1) has rate 6 per step '
              'parameter, the sum of the two components.'},
 2: {'title': 'A stationary point',
     'question': 'Find the gradient of f(x, y) = x² + y² at (0, 0).',
     'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
     'substitution': r"\nabla f(0,0)=(2\cdot 0+0\cdot 0,0\cdot 0+2\cdot 0)=(0,0)",
     'reading': 'Del f, the vector of partial slopes, evaluated at x equals 0, y equals 0.',
     'steps': ['Fix y = 0. The x² term contributes 2 × 1 × 0 = 0 by the power rule.',
               'The mixed term is linear in x with coefficient 0 × 0 = 0. The y² term is constant '
               'in this slice, so its x slope is zero.',
               'Add the two x contributions. 0 + 0 = 0.',
               'Now hold x = 0 fixed. Differentiate xy and y² in y. The weighted contributions are '
               '0 and 0. Together they give 0.',
               'Keep the slopes in x, y order. At this point both slopes vanish. The gradient has '
               'no direction.'],
     'answer': 'The gradient is [0, 0].',
     'check': 'The squared length of this vector is 0. A step along (1, 1) has rate 0 per step '
              'parameter, the sum of the two components.'},
 3: {'title': 'A saddle surface',
     'question': 'Find the gradient of f(x, y) = x² − y² at (2, -1).',
     'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
     'substitution': r"\nabla f(2,-1)=(2\cdot 2+0\cdot (-1),0\cdot 2+(-2)\cdot (-1))=(4,2)",
     'reading': 'Del f, the vector of partial slopes, evaluated at x equals 2, y equals -1.',
     'steps': ['Fix y = -1. The x² term contributes 2 × 1 × 2 = 4 by the power rule.',
               'The mixed term is linear in x with coefficient 0 × (-1) = 0. The y² term is '
               'constant in this slice, so its x slope is zero.',
               'Add the two x contributions. 4 + 0 = 4.',
               'Now hold x = 2 fixed. Differentiate xy and y² in y. The weighted contributions are '
               '0 and 2. Together they give 2.',
               'Keep the slopes in x, y order. The arrow crosses a level curve toward larger '
               'values. Its display length is scaled.'],
     'answer': 'The gradient is [4, 2].',
     'check': 'The squared length of this vector is 20. A step along (1, 1) has rate 6 per step '
              'parameter, the sum of the two components.'},
 4: {'title': 'Coupled inputs',
     'question': 'Find the gradient of f(x, y) = xy at (1, 4).',
     'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
     'substitution': r"\nabla f(1,4)=(0\cdot 1+1\cdot 4,1\cdot 1+0\cdot 4)=(4,1)",
     'reading': 'Del f, the vector of partial slopes, evaluated at x equals 1, y equals 4.',
     'steps': ['Fix y = 4. The x² term contributes 2 × 0 × 1 = 0 by the power rule.',
               'The mixed term is linear in x with coefficient 1 × 4 = 4. The y² term is constant '
               'in this slice, so its x slope is zero.',
               'Add the two x contributions. 0 + 4 = 4.',
               'Now hold x = 1 fixed. Differentiate xy and y² in y. The weighted contributions are '
               '1 and 0. Together they give 1.',
               'Keep the slopes in x, y order. The arrow crosses a level curve toward larger '
               'values. Its display length is scaled.'],
     'answer': 'The gradient is [4, 1].',
     'check': 'The squared length of this vector is 17. A step along (1, 1) has rate 5 per step '
              'parameter, the sum of the two components.'},
 5: {'title': 'A valley of minima',
     'question': 'Find the gradient of f(x, y) = x² − 2xy + y² at (2, 2).',
     'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
     'substitution': r"\nabla f(2,2)=(2\cdot 2+(-2)\cdot 2,(-2)\cdot 2+2\cdot 2)=(0,0)",
     'reading': 'Del f, the vector of partial slopes, evaluated at x equals 2, y equals 2.',
     'steps': ['Fix y = 2. The x² term contributes 2 × 1 × 2 = 4 by the power rule.',
               'The mixed term is linear in x with coefficient -2 × 2 = -4. The y² term is '
               'constant in this slice, so its x slope is zero.',
               'Add the two x contributions. 4 + (-4) = 0.',
               'Now hold x = 2 fixed. Differentiate xy and y² in y. The weighted contributions are '
               '-4 and 4. Together they give 0.',
               'Keep the slopes in x, y order. At this point both slopes vanish. The gradient has '
               'no direction.'],
     'answer': 'The gradient is [0, 0].',
     'check': 'The squared length of this vector is 0. A step along (1, 1) has rate 0 per step '
              'parameter, the sum of the two components.'},
 6: {'title': 'A shared direction',
     'question': 'Find the gradient of f(x, y) = x² + 2xy + y² at (-3, 1).',
     'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
     'substitution': r"\nabla f(-3,1)=(2\cdot (-3)+2\cdot 1,2\cdot (-3)+2\cdot 1)=(-4,-4)",
     'reading': 'Del f, the vector of partial slopes, evaluated at x equals -3, y equals 1.',
     'steps': ['Fix y = 1. The x² term contributes 2 × 1 × (-3) = -6 by the power rule.',
               'The mixed term is linear in x with coefficient 2 × 1 = 2. The y² term is constant '
               'in this slice, so its x slope is zero.',
               'Add the two x contributions. -6 + 2 = -4.',
               'Now hold x = -3 fixed. Differentiate xy and y² in y. The weighted contributions '
               'are -6 and 2. Together they give -4.',
               'Keep the slopes in x, y order. The arrow crosses a level curve toward larger '
               'values. Its display length is scaled.'],
     'answer': 'The gradient is [-4, -4].',
     'check': 'The squared length of this vector is 32. A step along (1, 1) has rate -8 per step '
              'parameter, the sum of the two components.'},
 7: {'title': 'Unequal curvature',
     'question': 'Find the gradient of f(x, y) = 2x² + y² at (-1, 1).',
     'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
     'substitution': r"\nabla f(-1,1)=(4\cdot (-1)+0\cdot 1,0\cdot (-1)+2\cdot 1)=(-4,2)",
     'reading': 'Del f, the vector of partial slopes, evaluated at x equals -1, y equals 1.',
     'steps': ['Fix y = 1. The x² term contributes 2 × 2 × (-1) = -4 by the power rule.',
               'The mixed term is linear in x with coefficient 0 × 1 = 0. The y² term is constant '
               'in this slice, so its x slope is zero.',
               'Add the two x contributions. -4 + 0 = -4.',
               'Now hold x = -1 fixed. Differentiate xy and y² in y. The weighted contributions '
               'are 0 and 2. Together they give 2.',
               'Keep the slopes in x, y order. The arrow crosses a level curve toward larger '
               'values. Its display length is scaled.'],
     'answer': 'The gradient is [-4, 2].',
     'check': 'The squared length of this vector is 20. A step along (1, 1) has rate -2 per step '
              'parameter, the sum of the two components.'},
 8: {'title': 'Only y varies the output',
     'question': 'Find the gradient of f(x, y) = 2y² at (2, -3).',
     'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
     'substitution': r"\nabla f(2,-3)=(0\cdot 2+0\cdot (-3),0\cdot 2+4\cdot (-3))=(0,-12)",
     'reading': 'Del f, the vector of partial slopes, evaluated at x equals 2, y equals -3.',
     'steps': ['Fix y = -3. The x² term contributes 2 × 0 × 2 = 0 by the power rule.',
               'The mixed term is linear in x with coefficient 0 × (-3) = 0. The y² term is '
               'constant in this slice, so its x slope is zero.',
               'Add the two x contributions. 0 + 0 = 0.',
               'Now hold x = 2 fixed. Differentiate xy and y² in y. The weighted contributions are '
               '0 and -12. Together they give -12.',
               'Keep the slopes in x, y order. The arrow crosses a level curve toward larger '
               'values. Its display length is scaled.'],
     'answer': 'The gradient is [0, -12].',
     'check': 'The squared length of this vector is 144. A step along (1, 1) has rate -12 per step '
              'parameter, the sum of the two components.'},
 9: {'title': 'A downward bowl',
     'question': 'Find the gradient of f(x, y) = −x² − y² at (3, 2).',
     'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
     'substitution': r"\nabla f(3,2)=((-2)\cdot 3+0\cdot 2,0\cdot 3+(-2)\cdot 2)=(-6,-4)",
     'reading': 'Del f, the vector of partial slopes, evaluated at x equals 3, y equals 2.',
     'steps': ['Fix y = 2. The x² term contributes 2 × (-1) × 3 = -6 by the power rule.',
               'The mixed term is linear in x with coefficient 0 × 2 = 0. The y² term is constant '
               'in this slice, so its x slope is zero.',
               'Add the two x contributions. -6 + 0 = -6.',
               'Now hold x = 3 fixed. Differentiate xy and y² in y. The weighted contributions are '
               '0 and -4. Together they give -4.',
               'Keep the slopes in x, y order. The arrow crosses a level curve toward larger '
               'values. Its display length is scaled.'],
     'answer': 'The gradient is [-6, -4].',
     'check': 'The squared length of this vector is 52. A step along (1, 1) has rate -10 per step '
              'parameter, the sum of the two components.'},
 10: {'title': 'Only x varies the output',
      'question': 'Find the gradient of f(x, y) = x² at (0.5, 1).',
      'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
      'substitution': r"\nabla f(0.5,1)=(2\cdot 0.5+0\cdot 1,0\cdot 0.5+0\cdot 1)=(1,0)",
      'reading': 'Del f, the vector of partial slopes, evaluated at x equals 0.5, y equals 1.',
      'steps': ['Fix y = 1. The x² term contributes 2 × 1 × 0.5 = 1 by the power rule.',
                'The mixed term is linear in x with coefficient 0 × 1 = 0. The y² term is constant '
                'in this slice, so its x slope is zero.',
                'Add the two x contributions. 1 + 0 = 1.',
                'Now hold x = 0.5 fixed. Differentiate xy and y² in y. The weighted contributions '
                'are 0 and 0. Together they give 0.',
                'Keep the slopes in x, y order. The arrow crosses a level curve toward larger '
                'values. Its display length is scaled.'],
      'answer': 'The gradient is [1, 0].',
      'check': 'The squared length of this vector is 1. A step along (1, 1) has rate 1 per step '
               'parameter, the sum of the two components.'},
 11: {'title': 'Position penalty',
      'question': 'A tracker penalizes offsets x and y in meters. Find the local change in its '
                  'squared distance. Find the gradient of f(x, y) = x² + y² at (3, 4).',
      'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
      'substitution': r"\nabla f(3,4)=(2\cdot 3+0\cdot 4,0\cdot 3+2\cdot 4)=(6,8)",
      'reading': 'Del f, the vector of partial slopes, evaluated at x equals 3, y equals 4.',
      'steps': ['Fix y = 4. The x² term contributes 2 × 1 × 3 = 6 by the power rule.',
                'The mixed term is linear in x with coefficient 0 × 4 = 0. The y² term is constant '
                'in this slice, so its x slope is zero.',
                'Add the two x contributions. 6 + 0 = 6.',
                'Now hold x = 3 fixed. Differentiate xy and y² in y. The weighted contributions '
                'are 0 and 8. Together they give 8.',
                'Keep the slopes in x, y order. The arrow crosses a level curve toward larger '
                'values. Its display length is scaled.'],
      'answer': 'The gradient is [6, 8] m² per m.',
      'check': 'The squared length of this vector is 100. A step along (1, 1) has rate 14 per step '
               'parameter, the sum of the two components.'},
 12: {'title': 'Area sensitivity',
      'question': 'A rectangle has dimensions x and y in meters. Study its area. Find the gradient '
                  'of f(x, y) = xy at (5, 2).',
      'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
      'substitution': r"\nabla f(5,2)=(0\cdot 5+1\cdot 2,1\cdot 5+0\cdot 2)=(2,5)",
      'reading': 'Del f, the vector of partial slopes, evaluated at x equals 5, y equals 2.',
      'steps': ['Fix y = 2. The x² term contributes 2 × 0 × 5 = 0 by the power rule.',
                'The mixed term is linear in x with coefficient 1 × 2 = 2. The y² term is constant '
                'in this slice, so its x slope is zero.',
                'Add the two x contributions. 0 + 2 = 2.',
                'Now hold x = 5 fixed. Differentiate xy and y² in y. The weighted contributions '
                'are 5 and 0. Together they give 5.',
                'Keep the slopes in x, y order. The arrow crosses a level curve toward larger '
                'values. Its display length is scaled.'],
      'answer': 'The gradient is [2, 5] m² per m.',
      'check': 'The squared length of this vector is 29. A step along (1, 1) has rate 7 per step '
               'parameter, the sum of the two components.'},
 13: {'title': 'Prediction error',
      'question': 'A model predicts x against target y. Both are dimensionless. Study the squared '
                  'error. Find the gradient of f(x, y) = x² − 2xy + y² at (7, 4).',
      'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
      'substitution': r"\nabla f(7,4)=(2\cdot 7+(-2)\cdot 4,(-2)\cdot 7+2\cdot 4)=(6,-6)",
      'reading': 'Del f, the vector of partial slopes, evaluated at x equals 7, y equals 4.',
      'steps': ['Fix y = 4. The x² term contributes 2 × 1 × 7 = 14 by the power rule.',
                'The mixed term is linear in x with coefficient -2 × 4 = -8. The y² term is '
                'constant in this slice, so its x slope is zero.',
                'Add the two x contributions. 14 + (-8) = 6.',
                'Now hold x = 7 fixed. Differentiate xy and y² in y. The weighted contributions '
                'are -14 and 8. Together they give -6.',
                'Keep the slopes in x, y order. The arrow crosses a level curve toward larger '
                'values. Its display length is scaled.'],
      'answer': 'The gradient is [6, -6] per unit.',
      'check': 'The squared length of this vector is 72. A step along (1, 1) has rate 0 per step '
               'parameter, the sum of the two components.'},
 14: {'title': 'Hill profile',
      'question': 'An elevation model measures height relative to a summit. The map axes and '
                  'height are in meters. Find the gradient of f(x, y) = −x² − 2y² at (2, 1).',
      'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
      'substitution': r"\nabla f(2,1)=((-2)\cdot 2+0\cdot 1,0\cdot 2+(-4)\cdot 1)=(-4,-4)",
      'reading': 'Del f, the vector of partial slopes, evaluated at x equals 2, y equals 1.',
      'steps': ['Fix y = 1. The x² term contributes 2 × (-1) × 2 = -4 by the power rule.',
                'The mixed term is linear in x with coefficient 0 × 1 = 0. The y² term is constant '
                'in this slice, so its x slope is zero.',
                'Add the two x contributions. -4 + 0 = -4.',
                'Now hold x = 2 fixed. Differentiate xy and y² in y. The weighted contributions '
                'are 0 and -4. Together they give -4.',
                'Keep the slopes in x, y order. The arrow crosses a level curve toward larger '
                'values. Its display length is scaled.'],
      'answer': 'The gradient is [-4, -4] m per m.',
      'check': 'The squared length of this vector is 32. A step along (1, 1) has rate -8 per step '
               'parameter, the sum of the two components.'},
 15: {'title': 'Training loss',
      'question': 'Two signed model weights affect a toy loss. Find the sensitivities. Find the '
                  'gradient of f(x, y) = x² + xy + y² at (-2, 1).',
      'notation': r"f=ax^2+bxy+cy^2,\quad \nabla f=(2ax+by,bx+2cy)",
      'substitution': r"\nabla f(-2,1)=(2\cdot (-2)+1\cdot 1,1\cdot (-2)+2\cdot 1)=(-3,0)",
      'reading': 'Del f, the vector of partial slopes, evaluated at x equals -2, y equals 1.',
      'steps': ['Fix y = 1. The x² term contributes 2 × 1 × (-2) = -4 by the power rule.',
                'The mixed term is linear in x with coefficient 1 × 1 = 1. The y² term is constant '
                'in this slice, so its x slope is zero.',
                'Add the two x contributions. -4 + 1 = -3.',
                'Now hold x = -2 fixed. Differentiate xy and y² in y. The weighted contributions '
                'are -2 and 2. Together they give 0.',
                'Keep the slopes in x, y order. The arrow crosses a level curve toward larger '
                'values. Its display length is scaled.'],
      'answer': 'The gradient is [-3, 0] per weight unit.',
      'check': 'The squared length of this vector is 9. A step along (1, 1) has rate -3 per step '
               'parameter, the sum of the two components.'}}
