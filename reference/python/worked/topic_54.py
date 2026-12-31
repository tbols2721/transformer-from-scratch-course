"""54   Parametric curves

General notation
We say “X equals h plus a times cosine t. Y equals k plus b times sine t.”

This example
We say “P of t is the pair (3 times cosine t, sine t). At pi over 2 the point is (0, 1).”

OpenStax, Algebra and Trigonometry 2e, §10.7  Parametric equations graphs
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/10-7-parametric-equations-graphs"

CARD_NOTATION = (
    r"x=h+a\cos t,\quad y=k+b\sin t",
    r"P(t)=(3\cos t,\sin t),\quad P(\pi/2)=(0,1)",
)


# %% 54.01  A quarter of a unit circle
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(\pi/2)=(0+1\cos(\pi/2),0+1\sin(\pi/2))=(0,1)
# We say “At pi over 2, x equals 0 plus 1 times the cosine of pi over 2. The y coordinate
# equals 0 plus 1 times the sine of pi over 2. The point is (0, 1).”
def example_01():
    """Plot x = 0 + 1 cos(t), y = 0 + 1 sin(t). Locate t = 1π/2."""
    import math
    h, k, a, b = 0, 0, 1, 1
    t = 1 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + 1 * b * math.sin(t)
    result = (x, y)
    return result


# %% 54.02  Half a circle
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(\pi)=(0+2\cos(\pi),0+2\sin(\pi))=(-2,0)
# We say “At pi, x equals 0 plus 2 times the cosine of pi. The y coordinate equals 0 plus 2
# times the sine of pi. The point is (negative 2, 0).”
def example_02():
    """Plot x = 0 + 2 cos(t), y = 0 + 2 sin(t). Locate t = 2π/2."""
    import math
    h, k, a, b = 0, 0, 2, 2
    t = 2 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + 1 * b * math.sin(t)
    result = (x, y)
    return result


# %% 54.03  Horizontal ellipse
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(\pi/2)=(0+3\cos(\pi/2),0+1\sin(\pi/2))=(0,1)
# We say “At pi over 2, x equals 0 plus 3 times the cosine of pi over 2. The y coordinate
# equals 0 plus 1 times the sine of pi over 2. The point is (0, 1).”
def example_03():
    """Plot x = 0 + 3 cos(t), y = 0 + 1 sin(t). Locate t = 1π/2."""
    import math
    h, k, a, b = 0, 0, 3, 1
    t = 1 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + 1 * b * math.sin(t)
    result = (x, y)
    return result


# %% 54.04  Vertical ellipse
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(3\pi/2)=(0+1\cos(3\pi/2),0+2\sin(3\pi/2))=(0,-2)
# We say “At 3 pi over 2, x equals 0 plus 1 times the cosine of 3 pi over 2. The y
# coordinate equals 0 plus 2 times the sine of 3 pi over 2. The point is (0, negative 2).”
def example_04():
    """Plot x = 0 + 1 cos(t), y = 0 + 2 sin(t). Locate t = 3π/2."""
    import math
    h, k, a, b = 0, 0, 1, 2
    t = 3 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + 1 * b * math.sin(t)
    result = (x, y)
    return result


# %% 54.05  A shifted starting point
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(0)=(2+2\cos(0),1+1\sin(0))=(4,1)
# We say “At 0, x equals 2 plus 2 times the cosine of 0. The y coordinate equals 1 plus 1
# times the sine of 0. The point is (4, 1).”
def example_05():
    """Plot x = 2 + 2 cos(t), y = 1 + 1 sin(t). Locate t = 0π/2."""
    import math
    h, k, a, b = 2, 1, 2, 1
    t = 0 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + 1 * b * math.sin(t)
    result = (x, y)
    return result


# %% 54.06  Clockwise travel
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(\pi/2)=(-1+2\cos(\pi/2),0+(-1)\sin(\pi/2))=(-1,-1)
# We say “At pi over 2, x equals negative 1 plus 2 times the cosine of pi over 2. The y
# coordinate equals 0 plus negative 1 times the sine of pi over 2. The point is (negative 1,
# negative 1).”
def example_06():
    """Plot x = -1 + 2 cos(t), y = 0 + (-1) sin(t). Locate t = 1π/2."""
    import math
    h, k, a, b = -1, 0, 2, 1
    t = 1 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + -1 * b * math.sin(t)
    result = (x, y)
    return result


# %% 54.07  Return to the start
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(2\pi)=(1+3\cos(2\pi),-1+2\sin(2\pi))=(4,-1)
# We say “At 2 pi, x equals 1 plus 3 times the cosine of 2 pi. The y coordinate equals
# negative 1 plus 2 times the sine of 2 pi. The point is (4, negative 1).”
def example_07():
    """Plot x = 1 + 3 cos(t), y = -1 + 2 sin(t). Locate t = 4π/2."""
    import math
    h, k, a, b = 1, -1, 3, 2
    t = 4 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + 1 * b * math.sin(t)
    result = (x, y)
    return result


# %% 54.08  An eighth-turn
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(\pi/4)=(0+2\cos(\pi/4),0+1\sin(\pi/4))\approx (1.41421,0.707107)
# We say “At pi over 4, x equals 0 plus 2 times the cosine of pi over 4. The y coordinate
# equals 0 plus 1 times the sine of pi over 4. The point is approximately (1.41421,
# 0.707107).”
def example_08():
    """Plot x = 0 + 2 cos(t), y = 0 + 1 sin(t). Locate t = 0.5π/2."""
    import math
    h, k, a, b = 0, 0, 2, 1
    t = 0.5 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + 1 * b * math.sin(t)
    result = (x, y)
    return result


# %% 54.09  Three eighths of a turn
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(3\pi/4)=(0+2\cos(3\pi/4),1+2\sin(3\pi/4))\approx (-1.41421,2.41421)
# We say “At 3 pi over 4, x equals 0 plus 2 times the cosine of 3 pi over 4. The y
# coordinate equals 1 plus 2 times the sine of 3 pi over 4. The point is approximately
# (negative 1.41421, 2.41421).”
def example_09():
    """Plot x = 0 + 2 cos(t), y = 1 + 2 sin(t). Locate t = 1.5π/2."""
    import math
    h, k, a, b = 0, 1, 2, 2
    t = 1.5 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + 1 * b * math.sin(t)
    result = (x, y)
    return result


# %% 54.10  Clockwise past halfway
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(3\pi/2)=(0+1\cos(3\pi/2),0+(-0.5)\sin(3\pi/2))=(0,0.5)
# We say “At 3 pi over 2, x equals 0 plus 1 times the cosine of 3 pi over 2. The y
# coordinate equals 0 plus negative 0.5 times the sine of 3 pi over 2. The point is (0,
# 0.5).”
def example_10():
    """Plot x = 0 + 1 cos(t), y = 0 + (-0.5) sin(t). Locate t = 3π/2."""
    import math
    h, k, a, b = 0, 0, 1, 0.5
    t = 3 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + -1 * b * math.sin(t)
    result = (x, y)
    return result


# %% 54.11  Observation wheel
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(\pi/2)=(10+8\cos(\pi/2),10+8\sin(\pi/2))=(10,18)
# We say “At pi over 2, x equals 10 plus 8 times the cosine of pi over 2. The y coordinate
# equals 10 plus 8 times the sine of pi over 2. The point is (10, 18).”
def example_11():
    """A cabin circles a center at (10, 10) m with radius 8 m. Plot x = 10 + 8 cos(t), y = 10 + 8 sin(t). Locate t = 1π/2."""
    import math
    h, k, a, b = 10, 10, 8, 8
    t = 1 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + 1 * b * math.sin(t)
    result = (x, y)
    return result


# %% 54.12  Test track
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(\pi)=(0+4\cos(\pi),0+2\sin(\pi))=(-4,0)
# We say “At pi, x equals 0 plus 4 times the cosine of pi. The y coordinate equals 0 plus 2
# times the sine of pi. The point is (negative 4, 0).”
def example_12():
    """A cart follows an oval centered at the origin. Both axes use meters. Plot x = 0 + 4 cos(t), y = 0 + 2 sin(t). Locate t = 2π/2."""
    import math
    h, k, a, b = 0, 0, 4, 2
    t = 2 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + 1 * b * math.sin(t)
    result = (x, y)
    return result


# %% 54.13  Pen plotter
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(\pi/2)=(5+3\cos(\pi/2),4+(-2)\sin(\pi/2))=(5,2)
# We say “At pi over 2, x equals 5 plus 3 times the cosine of pi over 2. The y coordinate
# equals 4 plus negative 2 times the sine of pi over 2. The point is (5, 2).”
def example_13():
    """A pen traces an oval in centimeters around (5, 4). Plot x = 5 + 3 cos(t), y = 4 + (-2) sin(t). Locate t = 1π/2."""
    import math
    h, k, a, b = 5, 4, 3, 2
    t = 1 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + -1 * b * math.sin(t)
    result = (x, y)
    return result


# %% 54.14  Circular stage
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(\pi/4)=(3+2\cos(\pi/4),3+2\sin(\pi/4))\approx (4.41421,4.41421)
# We say “At pi over 4, x equals 3 plus 2 times the cosine of pi over 4. The y coordinate
# equals 3 plus 2 times the sine of pi over 4. The point is approximately (4.41421,
# 4.41421).”
def example_14():
    """A light travels around a stage centered at (3, 3) m. Plot x = 3 + 2 cos(t), y = 3 + 2 sin(t). Locate t = 0.5π/2."""
    import math
    h, k, a, b = 3, 3, 2, 2
    t = 0.5 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + 1 * b * math.sin(t)
    result = (x, y)
    return result


# %% 54.15  Survey route
# General notation  P(t)=(h+a\cos t,k+b\sin t)
# We say “Point P of t has coordinates h plus a times cosine of t, and k plus b times sine
# of t.”
# This example      P(3\pi/2)=(0+5\cos(3\pi/2),0+3\sin(3\pi/2))=(0,-3)
# We say “At 3 pi over 2, x equals 0 plus 5 times the cosine of 3 pi over 2. The y
# coordinate equals 0 plus 3 times the sine of 3 pi over 2. The point is (0, negative 3).”
def example_15():
    """Track a survey vehicle on an elliptical route in kilometers. Plot x = 0 + 5 cos(t), y = 0 + 3 sin(t). Locate t = 3π/2."""
    import math
    h, k, a, b = 0, 0, 5, 3
    t = 3 * math.pi / 2
    x = h + a * math.cos(t)
    y = k + 1 * b * math.sin(t)
    result = (x, y)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'A quarter of a unit circle',
     'question': 'Plot x = 0 + 1 cos(t), y = 0 + 1 sin(t). Locate t = 1π/2.',
     'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
     'substitution': r"P(\pi/2)=(0+1\cos(\pi/2),0+1\sin(\pi/2))=(0,1)",
     'reading': 'Use the same angle t for both coordinates. Travel counterclockwise through 1 '
                'quarter turns.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use equal physical scale '
               'per unit. Mark the center (0, 0) and allow x from -1 to 1, y from -1 to 1.',
               'At t = 0, cosine is 1 and sine is 0. Start at (1, 0). The sign of the sine term '
               'sends the point up first.',
               'At t = 1π/2 radians, cosine is approximately 0. Multiply by 1 and add 0 to obtain '
               'x ≈ 0.',
               'At that same angle, sine is approximately 1. Multiply by 1 and add 0 to obtain y ≈ '
               '1.',
               'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
               'Connect in parameter order. Sorting by x would mix the two halves.'],
     'answer': 'The selected point is approximately (0, 1). The path is a circle.',
     'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
              'to 0 + 1 ≈ 1.'},
 2: {'title': 'Half a circle',
     'question': 'Plot x = 0 + 2 cos(t), y = 0 + 2 sin(t). Locate t = 2π/2.',
     'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
     'substitution': r"P(\pi)=(0+2\cos(\pi),0+2\sin(\pi))=(-2,0)",
     'reading': 'Use the same angle t for both coordinates. Travel counterclockwise through 2 '
                'quarter turns.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use equal physical scale '
               'per unit. Mark the center (0, 0) and allow x from -2 to 2, y from -2 to 2.',
               'At t = 0, cosine is 1 and sine is 0. Start at (2, 0). The sign of the sine term '
               'sends the point up first.',
               'At t = 2π/2 radians, cosine is approximately -1. Multiply by 2 and add 0 to obtain '
               'x ≈ -2.',
               'At that same angle, sine is approximately 0. Multiply by 2 and add 0 to obtain y ≈ '
               '0.',
               'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
               'Connect in parameter order. Sorting by x would mix the two halves.'],
     'answer': 'The selected point is approximately (-2, 0). The path is a circle.',
     'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
              'to 1 + 0 ≈ 1.'},
 3: {'title': 'Horizontal ellipse',
     'question': 'Plot x = 0 + 3 cos(t), y = 0 + 1 sin(t). Locate t = 1π/2.',
     'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
     'substitution': r"P(\pi/2)=(0+3\cos(\pi/2),0+1\sin(\pi/2))=(0,1)",
     'reading': 'Use the same angle t for both coordinates. Travel counterclockwise through 1 '
                'quarter turns.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use equal physical scale '
               'per unit. Mark the center (0, 0) and allow x from -3 to 3, y from -1 to 1.',
               'At t = 0, cosine is 1 and sine is 0. Start at (3, 0). The sign of the sine term '
               'sends the point up first.',
               'At t = 1π/2 radians, cosine is approximately 0. Multiply by 3 and add 0 to obtain '
               'x ≈ 0.',
               'At that same angle, sine is approximately 1. Multiply by 1 and add 0 to obtain y ≈ '
               '1.',
               'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
               'Connect in parameter order. Sorting by x would mix the two halves.'],
     'answer': 'The selected point is approximately (0, 1). The path is a noncircular ellipse.',
     'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
              'to 0 + 1 ≈ 1.'},
 4: {'title': 'Vertical ellipse',
     'question': 'Plot x = 0 + 1 cos(t), y = 0 + 2 sin(t). Locate t = 3π/2.',
     'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
     'substitution': r"P(3\pi/2)=(0+1\cos(3\pi/2),0+2\sin(3\pi/2))=(0,-2)",
     'reading': 'Use the same angle t for both coordinates. Travel counterclockwise through 3 '
                'quarter turns.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use equal physical scale '
               'per unit. Mark the center (0, 0) and allow x from -1 to 1, y from -2 to 2.',
               'At t = 0, cosine is 1 and sine is 0. Start at (1, 0). The sign of the sine term '
               'sends the point up first.',
               'At t = 3π/2 radians, cosine is approximately 0. Multiply by 1 and add 0 to obtain '
               'x ≈ 0.',
               'At that same angle, sine is approximately -1. Multiply by 2 and add 0 to obtain y '
               '≈ -2.',
               'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
               'Connect in parameter order. Sorting by x would mix the two halves.'],
     'answer': 'The selected point is approximately (0, -2). The path is a noncircular ellipse.',
     'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
              'to 0 + 1 ≈ 1.'},
 5: {'title': 'A shifted starting point',
     'question': 'Plot x = 2 + 2 cos(t), y = 1 + 1 sin(t). Locate t = 0π/2.',
     'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
     'substitution': r"P(0)=(2+2\cos(0),1+1\sin(0))=(4,1)",
     'reading': 'Use the same angle t for both coordinates. Travel counterclockwise through 0 '
                'quarter turns.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use equal physical scale '
               'per unit. Mark the center (2, 1) and allow x from 0 to 4, y from 0 to 2.',
               'At t = 0, cosine is 1 and sine is 0. Start at (4, 1). The sign of the sine term '
               'sends the point up first.',
               'At t = 0π/2 radians, cosine is approximately 1. Multiply by 2 and add 2 to obtain '
               'x ≈ 4.',
               'At that same angle, sine is approximately 0. Multiply by 1 and add 1 to obtain y ≈ '
               '1.',
               'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
               'Connect in parameter order. Sorting by x would mix the two halves.'],
     'answer': 'The selected point is approximately (4, 1). The path is a noncircular ellipse.',
     'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
              'to 1 + 0 ≈ 1.'},
 6: {'title': 'Clockwise travel',
     'question': 'Plot x = -1 + 2 cos(t), y = 0 + (-1) sin(t). Locate t = 1π/2.',
     'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
     'substitution': r"P(\pi/2)=(-1+2\cos(\pi/2),0+(-1)\sin(\pi/2))=(-1,-1)",
     'reading': 'Use the same angle t for both coordinates. Travel clockwise through 1 quarter '
                'turns.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use equal physical scale '
               'per unit. Mark the center (-1, 0) and allow x from -3 to 1, y from -1 to 1.',
               'At t = 0, cosine is 1 and sine is 0. Start at (1, 0). The sign of the sine term '
               'sends the point down first.',
               'At t = 1π/2 radians, cosine is approximately 0. Multiply by 2 and add -1 to obtain '
               'x ≈ -1.',
               'At that same angle, sine is approximately 1. Multiply by -1 and add 0 to obtain y '
               '≈ -1.',
               'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
               'Connect in parameter order. Sorting by x would mix the two halves.'],
     'answer': 'The selected point is approximately (-1, -1). The path is a noncircular ellipse.',
     'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
              'to 0 + 1 ≈ 1.'},
 7: {'title': 'Return to the start',
     'question': 'Plot x = 1 + 3 cos(t), y = -1 + 2 sin(t). Locate t = 4π/2.',
     'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
     'substitution': r"P(2\pi)=(1+3\cos(2\pi),-1+2\sin(2\pi))=(4,-1)",
     'reading': 'Use the same angle t for both coordinates. Travel counterclockwise through 4 '
                'quarter turns.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use equal physical scale '
               'per unit. Mark the center (1, -1) and allow x from -2 to 4, y from -3 to 1.',
               'At t = 0, cosine is 1 and sine is 0. Start at (4, -1). The sign of the sine term '
               'sends the point up first.',
               'At t = 4π/2 radians, cosine is approximately 1. Multiply by 3 and add 1 to obtain '
               'x ≈ 4.',
               'At that same angle, sine is approximately 0. Multiply by 2 and add -1 to obtain y '
               '≈ -1.',
               'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
               'Connect in parameter order. Sorting by x would mix the two halves.'],
     'answer': 'The selected point is approximately (4, -1). The path is a noncircular ellipse.',
     'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
              'to 1 + 0 ≈ 1.'},
 8: {'title': 'An eighth-turn',
     'question': 'Plot x = 0 + 2 cos(t), y = 0 + 1 sin(t). Locate t = 0.5π/2.',
     'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
     'substitution': r"P(\pi/4)=(0+2\cos(\pi/4),0+1\sin(\pi/4))\approx (1.41421,0.707107)",
     'reading': 'Use the same angle t for both coordinates. Travel counterclockwise through 0.5 '
                'quarter turns.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use equal physical scale '
               'per unit. Mark the center (0, 0) and allow x from -2 to 2, y from -1 to 1.',
               'At t = 0, cosine is 1 and sine is 0. Start at (2, 0). The sign of the sine term '
               'sends the point up first.',
               'At t = 0.5π/2 radians, cosine is approximately 0.707107. Multiply by 2 and add 0 '
               'to obtain x ≈ 1.41421.',
               'At that same angle, sine is approximately 0.707107. Multiply by 1 and add 0 to '
               'obtain y ≈ 0.707107.',
               'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
               'Connect in parameter order. Sorting by x would mix the two halves.'],
     'answer': 'The selected point is approximately (1.41421, 0.707107). The path is a noncircular '
               'ellipse.',
     'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
              'to 0.5 + 0.5 ≈ 1.'},
 9: {'title': 'Three eighths of a turn',
     'question': 'Plot x = 0 + 2 cos(t), y = 1 + 2 sin(t). Locate t = 1.5π/2.',
     'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
     'substitution': r"P(3\pi/4)=(0+2\cos(3\pi/4),1+2\sin(3\pi/4))\approx (-1.41421,2.41421)",
     'reading': 'Use the same angle t for both coordinates. Travel counterclockwise through 1.5 '
                'quarter turns.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use equal physical scale '
               'per unit. Mark the center (0, 1) and allow x from -2 to 2, y from -1 to 3.',
               'At t = 0, cosine is 1 and sine is 0. Start at (2, 1). The sign of the sine term '
               'sends the point up first.',
               'At t = 1.5π/2 radians, cosine is approximately -0.707107. Multiply by 2 and add 0 '
               'to obtain x ≈ -1.41421.',
               'At that same angle, sine is approximately 0.707107. Multiply by 2 and add 1 to '
               'obtain y ≈ 2.41421.',
               'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
               'Connect in parameter order. Sorting by x would mix the two halves.'],
     'answer': 'The selected point is approximately (-1.41421, 2.41421). The path is a circle.',
     'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
              'to 0.5 + 0.5 ≈ 1.'},
 10: {'title': 'Clockwise past halfway',
      'question': 'Plot x = 0 + 1 cos(t), y = 0 + (-0.5) sin(t). Locate t = 3π/2.',
      'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
      'substitution': r"P(3\pi/2)=(0+1\cos(3\pi/2),0+(-0.5)\sin(3\pi/2))=(0,0.5)",
      'reading': 'Use the same angle t for both coordinates. Travel clockwise through 3 quarter '
                 'turns.',
      'steps': ['Put x on the horizontal axis and y on the vertical axis. Use equal physical scale '
                'per unit. Mark the center (0, 0) and allow x from -1 to 1, y from -0.5 to 0.5.',
                'At t = 0, cosine is 1 and sine is 0. Start at (1, 0). The sign of the sine term '
                'sends the point down first.',
                'At t = 3π/2 radians, cosine is approximately 0. Multiply by 1 and add 0 to obtain '
                'x ≈ 0.',
                'At that same angle, sine is approximately -1. Multiply by -0.5 and add 0 to '
                'obtain y ≈ 0.5.',
                'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
                'Connect in parameter order. Sorting by x would mix the two halves.'],
      'answer': 'The selected point is approximately (0, 0.5). The path is a noncircular ellipse.',
      'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
               'to 0 + 1 ≈ 1.'},
 11: {'title': 'Observation wheel',
      'question': 'A cabin circles a center at (10, 10) m with radius 8 m. Plot x = 10 + 8 cos(t), '
                  'y = 10 + 8 sin(t). Locate t = 1π/2.',
      'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
      'substitution': r"P(\pi/2)=(10+8\cos(\pi/2),10+8\sin(\pi/2))=(10,18)",
      'reading': 'Use the same angle t for both coordinates. Travel counterclockwise through 1 '
                 'quarter turns.',
      'steps': ['Put east (m) on the horizontal axis and height (m) on the vertical axis. Use '
                'equal physical scale per unit. Mark the center (10, 10) and allow x from 2 to 18, '
                'y from 2 to 18.',
                'At t = 0, cosine is 1 and sine is 0. Start at (18, 10). The sign of the sine term '
                'sends the point up first.',
                'At t = 1π/2 radians, cosine is approximately 0. Multiply by 8 and add 10 to '
                'obtain x ≈ 10.',
                'At that same angle, sine is approximately 1. Multiply by 8 and add 10 to obtain y '
                '≈ 18.',
                'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
                'Connect in parameter order. Sorting by x would mix the two halves.'],
      'answer': 'The selected point is approximately (10, 18). The path is a circle.',
      'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
               'to 0 + 1 ≈ 1.'},
 12: {'title': 'Test track',
      'question': 'A cart follows an oval centered at the origin. Both axes use meters. Plot x = 0 '
                  '+ 4 cos(t), y = 0 + 2 sin(t). Locate t = 2π/2.',
      'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
      'substitution': r"P(\pi)=(0+4\cos(\pi),0+2\sin(\pi))=(-4,0)",
      'reading': 'Use the same angle t for both coordinates. Travel counterclockwise through 2 '
                 'quarter turns.',
      'steps': ['Put east (m) on the horizontal axis and north (m) on the vertical axis. Use equal '
                'physical scale per unit. Mark the center (0, 0) and allow x from -4 to 4, y from '
                '-2 to 2.',
                'At t = 0, cosine is 1 and sine is 0. Start at (4, 0). The sign of the sine term '
                'sends the point up first.',
                'At t = 2π/2 radians, cosine is approximately -1. Multiply by 4 and add 0 to '
                'obtain x ≈ -4.',
                'At that same angle, sine is approximately 0. Multiply by 2 and add 0 to obtain y '
                '≈ 0.',
                'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
                'Connect in parameter order. Sorting by x would mix the two halves.'],
      'answer': 'The selected point is approximately (-4, 0). The path is a noncircular ellipse.',
      'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
               'to 1 + 0 ≈ 1.'},
 13: {'title': 'Pen plotter',
      'question': 'A pen traces an oval in centimeters around (5, 4). Plot x = 5 + 3 cos(t), y = 4 '
                  '+ (-2) sin(t). Locate t = 1π/2.',
      'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
      'substitution': r"P(\pi/2)=(5+3\cos(\pi/2),4+(-2)\sin(\pi/2))=(5,2)",
      'reading': 'Use the same angle t for both coordinates. Travel clockwise through 1 quarter '
                 'turns.',
      'steps': ['Put x (cm) on the horizontal axis and y (cm) on the vertical axis. Use equal '
                'physical scale per unit. Mark the center (5, 4) and allow x from 2 to 8, y from 2 '
                'to 6.',
                'At t = 0, cosine is 1 and sine is 0. Start at (8, 4). The sign of the sine term '
                'sends the point down first.',
                'At t = 1π/2 radians, cosine is approximately 0. Multiply by 3 and add 5 to obtain '
                'x ≈ 5.',
                'At that same angle, sine is approximately 1. Multiply by -2 and add 4 to obtain y '
                '≈ 2.',
                'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
                'Connect in parameter order. Sorting by x would mix the two halves.'],
      'answer': 'The selected point is approximately (5, 2). The path is a noncircular ellipse.',
      'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
               'to 0 + 1 ≈ 1.'},
 14: {'title': 'Circular stage',
      'question': 'A light travels around a stage centered at (3, 3) m. Plot x = 3 + 2 cos(t), y = '
                  '3 + 2 sin(t). Locate t = 0.5π/2.',
      'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
      'substitution': r"P(\pi/4)=(3+2\cos(\pi/4),3+2\sin(\pi/4))\approx (4.41421,4.41421)",
      'reading': 'Use the same angle t for both coordinates. Travel counterclockwise through 0.5 '
                 'quarter turns.',
      'steps': ['Put x (m) on the horizontal axis and y (m) on the vertical axis. Use equal '
                'physical scale per unit. Mark the center (3, 3) and allow x from 1 to 5, y from 1 '
                'to 5.',
                'At t = 0, cosine is 1 and sine is 0. Start at (5, 3). The sign of the sine term '
                'sends the point up first.',
                'At t = 0.5π/2 radians, cosine is approximately 0.707107. Multiply by 2 and add 3 '
                'to obtain x ≈ 4.41421.',
                'At that same angle, sine is approximately 0.707107. Multiply by 2 and add 3 to '
                'obtain y ≈ 4.41421.',
                'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
                'Connect in parameter order. Sorting by x would mix the two halves.'],
      'answer': 'The selected point is approximately (4.41421, 4.41421). The path is a circle.',
      'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
               'to 0.5 + 0.5 ≈ 1.'},
 15: {'title': 'Survey route',
      'question': 'Track a survey vehicle on an elliptical route in kilometers. Plot x = 0 + 5 '
                  'cos(t), y = 0 + 3 sin(t). Locate t = 3π/2.',
      'notation': r"P(t)=(h+a\cos t,k+b\sin t)",
      'substitution': r"P(3\pi/2)=(0+5\cos(3\pi/2),0+3\sin(3\pi/2))=(0,-3)",
      'reading': 'Use the same angle t for both coordinates. Travel counterclockwise through 3 '
                 'quarter turns.',
      'steps': ['Put east (km) on the horizontal axis and north (km) on the vertical axis. Use '
                'equal physical scale per unit. Mark the center (0, 0) and allow x from -5 to 5, y '
                'from -3 to 3.',
                'At t = 0, cosine is 1 and sine is 0. Start at (5, 0). The sign of the sine term '
                'sends the point up first.',
                'At t = 3π/2 radians, cosine is approximately 0. Multiply by 5 and add 0 to obtain '
                'x ≈ 0.',
                'At that same angle, sine is approximately -1. Multiply by 3 and add 0 to obtain y '
                '≈ -3.',
                'Plot the pair as one point. Draw the full path by increasing t from 0 to 2π. '
                'Connect in parameter order. Sorting by x would mix the two halves.'],
      'answer': 'The selected point is approximately (0, -3). The path is a noncircular ellipse.',
      'check': 'Subtract the center and divide by each radius. The squared normalized offsets sum '
               'to 0 + 1 ≈ 1.'}}
