"""47   Parabolas and the vertex

General notation
We say “Y equals a times the square of the quantity x minus h, plus k.”

This example
We say “y is the negative of x squared plus 4. At 2, negative 4 plus 4 equals zero.”

OpenStax, Algebra and Trigonometry 2e, §5.1  Quadratic functions
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/5-1-quadratic-functions"

CARD_NOTATION = (
    r"y=a(x-h)^2+k",
    r"y=-x^2+4,\quad f(2)=-2^2+4=0",
)


# %% 47.01  The parent parabola
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=1(x-0)^2+0,\quad V=(0,0)
# We say “y equals 1 times the square of (x minus 0) plus 0. The vertex is (0, 0).”
def example_01():
    """Graph y = 1 × (x − 0)² + 0 around the vertex."""
    a, h, k, d = 1, 0, 0, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# %% 47.02  A translated minimum
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=1(x-2)^2+0,\quad V=(2,0)
# We say “y equals 1 times the square of (x minus 2) plus 0. The vertex is (2, 0).”
def example_02():
    """Graph y = 1 × (x − 2)² + 0 around the vertex."""
    a, h, k, d = 1, 2, 0, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# %% 47.03  Left and up
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=1(x-(-2))^2+1,\quad V=(-2,1)
# We say “y equals 1 times the square of (x minus negative 2) plus 1. The vertex is
# (negative 2, 1).”
def example_03():
    """Graph y = 1 × (x − (-2))² + 1 around the vertex."""
    a, h, k, d = 1, -2, 1, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# %% 47.04  Downward-opening arc
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=-1(x-0)^2+4,\quad V=(0,4)
# We say “y equals negative 1 times the square of (x minus 0) plus 4. The vertex is (0, 4).”
def example_04():
    """Graph y = -1 × (x − 0)² + 4 around the vertex."""
    a, h, k, d = -1, 0, 4, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# %% 47.05  A narrower curve
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=2(x-1)^2+(-2),\quad V=(1,-2)
# We say “y equals 2 times the square of (x minus 1) plus negative 2. The vertex is (1,
# negative 2).”
def example_05():
    """Graph y = 2 × (x − 1)² + (-2) around the vertex."""
    a, h, k, d = 2, 1, -2, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# %% 47.06  A wider curve
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=0.25(x-0)^2+0,\quad V=(0,0)
# We say “y equals 0.25 times the square of (x minus 0) plus 0. The vertex is (0, 0).”
def example_06():
    """Graph y = 0.25 × (x − 0)² + 0 around the vertex."""
    a, h, k, d = 0.25, 0, 0, 2
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# %% 47.07  Concave down
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=-0.5(x-2)^2+2,\quad V=(2,2)
# We say “y equals negative 0.5 times the square of (x minus 2) plus 2. The vertex is (2,
# 2).”
def example_07():
    """Graph y = -0.5 × (x − 2)² + 2 around the vertex."""
    a, h, k, d = -0.5, 2, 2, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# %% 47.08  A pair of roots
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=1(x-1)^2+(-1),\quad V=(1,-1)
# We say “y equals 1 times the square of (x minus 1) plus negative 1. The vertex is (1,
# negative 1).”
def example_08():
    """Graph y = 1 × (x − 1)² + (-1) around the vertex."""
    a, h, k, d = 1, 1, -1, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# %% 47.09  Below the axis
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=-2(x-(-1))^2+(-1),\quad V=(-1,-1)
# We say “y equals negative 2 times the square of (x minus negative 1) plus negative 1. The
# vertex is (negative 1, negative 1).”
def example_09():
    """Graph y = -2 × (x − (-1))² + (-1) around the vertex."""
    a, h, k, d = -2, -1, -1, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# %% 47.10  A half-step grid
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=0.5(x-0.5)^2+1,\quad V=(0.5,1)
# We say “y equals 0.5 times the square of (x minus 0.5) plus 1. The vertex is (0.5, 1).”
def example_10():
    """Graph y = 0.5 × (x − 0.5)² + 1 around the vertex."""
    a, h, k, d = 0.5, 0.5, 1, 0.5
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# %% 47.11  An idealized arc
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=-1(x-3)^2+9,\quad V=(3,9)
# We say “y equals negative 1 times the square of (x minus 3) plus 9. The vertex is (3, 9).”
def example_11():
    """A toy height model uses seconds and meters on 0 ≤ x ≤ 6. Graph y = -1 × (x − 3)² + 9 around the vertex."""
    a, h, k, d = -1, 3, 9, 1.5
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# %% 47.12  Calibration loss
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=1(x-4)^2+0,\quad V=(4,0)
# We say “y equals 1 times the square of (x minus 4) plus 0. The vertex is (4, 0).”
def example_12():
    """Offset from setting 4 incurs a squared penalty. Graph y = 1 × (x − 4)² + 0 around the vertex."""
    a, h, k, d = 1, 4, 0, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# %% 47.13  Cable profile
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=0.5(x-0)^2+2,\quad V=(0,2)
# We say “y equals 0.5 times the square of (x minus 0) plus 2. The vertex is (0, 2).”
def example_13():
    """Model the height of a hanging cable near its lowest point. Use meters. Graph y = 0.5 × (x − 0)² + 2 around the vertex."""
    a, h, k, d = 0.5, 0, 2, 2
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# %% 47.14  Operating cost
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=2(x-5)^2+10,\quad V=(5,10)
# We say “y equals 2 times the square of (x minus 5) plus 10. The vertex is (5, 10).”
def example_14():
    """A shop models cost in dollars near setting 5. Graph y = 2 × (x − 5)² + 10 around the vertex."""
    a, h, k, d = 2, 5, 10, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# %% 47.15  A curved canopy
# General notation  y=a(x-h)^2+k
# We say “Y equals a times the square of the quantity x minus h, plus k.”
# This example      y=-0.25(x-4)^2+4,\quad V=(4,4)
# We say “y equals negative 0.25 times the square of (x minus 4) plus 4. The vertex is (4,
# 4).”
def example_15():
    """Model the height of a span from 0 to 8 m. Graph y = -0.25 × (x − 4)² + 4 around the vertex."""
    a, h, k, d = -0.25, 4, 4, 2
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*(x-h)**2 + k for x in xs]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'The parent parabola',
     'question': 'Graph y = 1 × (x − 0)² + 0 around the vertex.',
     'notation': r"y=a(x-h)^2+k",
     'substitution': r"y=1(x-0)^2+0,\quad V=(0,0)",
     'reading': 'Subtract 0 from x, square the difference, multiply by 1, then add 0.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 0. The inner '
               'difference vanishes, leaving y = 0. Mark (0, 0).',
               'Move a distance of 1 to either side of 0. The offsets have opposite signs. '
               'Squaring gives 1 on both sides.',
               'Multiply that value by 1 to get 1. Add 0. The points (-1, 1) and (1, 1) have equal '
               'heights.',
               'Double the distance to 2. The vertical change from the vertex quadruples to 4. '
               'Both outer heights are 4.',
               'Draw a smooth curve through the points. The scale 1 is positive, so the vertex '
               'gives a minimum.',
               'At x = 0 the tangent is horizontal. The graph bends smoothly there.'],
     'answer': 'The minimum is 0 at x = 0. The axis of symmetry is x = 0.',
     'check': 'Compare the output list [4, 1, 0, 1, 4] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 2: {'title': 'A translated minimum',
     'question': 'Graph y = 1 × (x − 2)² + 0 around the vertex.',
     'notation': r"y=a(x-h)^2+k",
     'substitution': r"y=1(x-2)^2+0,\quad V=(2,0)",
     'reading': 'Subtract 2 from x, square the difference, multiply by 1, then add 0.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 2. The inner '
               'difference vanishes, leaving y = 0. Mark (2, 0).',
               'Move a distance of 1 to either side of 2. The offsets have opposite signs. '
               'Squaring gives 1 on both sides.',
               'Multiply that value by 1 to get 1. Add 0. The points (1, 1) and (3, 1) have equal '
               'heights.',
               'Double the distance to 2. The vertical change from the vertex quadruples to 4. '
               'Both outer heights are 4.',
               'Draw a smooth curve through the points. The scale 1 is positive, so the vertex '
               'gives a minimum.',
               'At x = 0 the height is 4, even though the vertex is on the horizontal axis.'],
     'answer': 'The minimum is 0 at x = 2. The axis of symmetry is x = 2.',
     'check': 'Compare the output list [4, 1, 0, 1, 4] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 3: {'title': 'Left and up',
     'question': 'Graph y = 1 × (x − (-2))² + 1 around the vertex.',
     'notation': r"y=a(x-h)^2+k",
     'substitution': r"y=1(x-(-2))^2+1,\quad V=(-2,1)",
     'reading': 'Subtract -2 from x, square the difference, multiply by 1, then add 1.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = -2. The inner '
               'difference vanishes, leaving y = 1. Mark (-2, 1).',
               'Move a distance of 1 to either side of -2. The offsets have opposite signs. '
               'Squaring gives 1 on both sides.',
               'Multiply that value by 1 to get 1. Add 1. The points (-3, 2) and (-1, 2) have '
               'equal heights.',
               'Double the distance to 2. The vertical change from the vertex quadruples to 4. '
               'Both outer heights are 5.',
               'Draw a smooth curve through the points. The scale 1 is positive, so the vertex '
               'gives a minimum.',
               'Subtracting −2 adds 2. The square vanishes at x = −2.'],
     'answer': 'The minimum is 1 at x = -2. The axis of symmetry is x = -2.',
     'check': 'Compare the output list [5, 2, 1, 2, 5] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 4: {'title': 'Downward-opening arc',
     'question': 'Graph y = -1 × (x − 0)² + 4 around the vertex.',
     'notation': r"y=a(x-h)^2+k",
     'substitution': r"y=-1(x-0)^2+4,\quad V=(0,4)",
     'reading': 'Subtract 0 from x, square the difference, multiply by -1, then add 4.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 0. The inner '
               'difference vanishes, leaving y = 4. Mark (0, 4).',
               'Move a distance of 1 to either side of 0. The offsets have opposite signs. '
               'Squaring gives 1 on both sides.',
               'Multiply that value by -1 to get -1. Add 4. The points (-1, 3) and (1, 3) have '
               'equal heights.',
               'Double the distance to 2. The vertical change from the vertex quadruples to -4. '
               'Both outer heights are 0.',
               'Draw a smooth curve through the points. The scale -1 is negative, so the vertex '
               'gives a maximum.',
               'The graph meets y = 0 at x = −2 and x = 2.'],
     'answer': 'The maximum is 4 at x = 0. The axis of symmetry is x = 0.',
     'check': 'Compare the output list [0, 3, 4, 3, 0] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 5: {'title': 'A narrower curve',
     'question': 'Graph y = 2 × (x − 1)² + (-2) around the vertex.',
     'notation': r"y=a(x-h)^2+k",
     'substitution': r"y=2(x-1)^2+(-2),\quad V=(1,-2)",
     'reading': 'Subtract 1 from x, square the difference, multiply by 2, then add -2.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 1. The inner '
               'difference vanishes, leaving y = -2. Mark (1, -2).',
               'Move a distance of 1 to either side of 1. The offsets have opposite signs. '
               'Squaring gives 1 on both sides.',
               'Multiply that value by 2 to get 2. Add -2. The points (0, 0) and (2, 0) have equal '
               'heights.',
               'Double the distance to 2. The vertical change from the vertex quadruples to 8. '
               'Both outer heights are 6.',
               'Draw a smooth curve through the points. The scale 2 is positive, so the vertex '
               'gives a minimum.',
               'Both one-step heights are zero. These two points mark the roots.'],
     'answer': 'The minimum is -2 at x = 1. The axis of symmetry is x = 1.',
     'check': 'Compare the output list [6, 0, -2, 0, 6] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 6: {'title': 'A wider curve',
     'question': 'Graph y = 0.25 × (x − 0)² + 0 around the vertex.',
     'notation': r"y=a(x-h)^2+k",
     'substitution': r"y=0.25(x-0)^2+0,\quad V=(0,0)",
     'reading': 'Subtract 0 from x, square the difference, multiply by 0.25, then add 0.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 0. The inner '
               'difference vanishes, leaving y = 0. Mark (0, 0).',
               'Move a distance of 2 to either side of 0. The offsets have opposite signs. '
               'Squaring gives 4 on both sides.',
               'Multiply that value by 0.25 to get 1. Add 0. The points (-2, 1) and (2, 1) have '
               'equal heights.',
               'Double the distance to 4. The vertical change from the vertex quadruples to 4. '
               'Both outer heights are 4.',
               'Draw a smooth curve through the points. The scale 0.25 is positive, so the vertex '
               'gives a minimum.',
               'At x = 2 the unscaled height would be 4. The factor of one quarter reduces it to '
               '1.'],
     'answer': 'The minimum is 0 at x = 0. The axis of symmetry is x = 0.',
     'check': 'Compare the output list [4, 1, 0, 1, 4] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 7: {'title': 'Concave down',
     'question': 'Graph y = -0.5 × (x − 2)² + 2 around the vertex.',
     'notation': r"y=a(x-h)^2+k",
     'substitution': r"y=-0.5(x-2)^2+2,\quad V=(2,2)",
     'reading': 'Subtract 2 from x, square the difference, multiply by -0.5, then add 2.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 2. The inner '
               'difference vanishes, leaving y = 2. Mark (2, 2).',
               'Move a distance of 1 to either side of 2. The offsets have opposite signs. '
               'Squaring gives 1 on both sides.',
               'Multiply that value by -0.5 to get -0.5. Add 2. The points (1, 1.5) and (3, 1.5) '
               'have equal heights.',
               'Double the distance to 2. The vertical change from the vertex quadruples to -2. '
               'Both outer heights are 0.',
               'Draw a smooth curve through the points. The scale -0.5 is negative, so the vertex '
               'gives a maximum.',
               'The end heights at 0 and 4 are zero. Between them the graph stays above the axis.'],
     'answer': 'The maximum is 2 at x = 2. The axis of symmetry is x = 2.',
     'check': 'Compare the output list [0, 1.5, 2, 1.5, 0] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 8: {'title': 'A pair of roots',
     'question': 'Graph y = 1 × (x − 1)² + (-1) around the vertex.',
     'notation': r"y=a(x-h)^2+k",
     'substitution': r"y=1(x-1)^2+(-1),\quad V=(1,-1)",
     'reading': 'Subtract 1 from x, square the difference, multiply by 1, then add -1.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 1. The inner '
               'difference vanishes, leaving y = -1. Mark (1, -1).',
               'Move a distance of 1 to either side of 1. The offsets have opposite signs. '
               'Squaring gives 1 on both sides.',
               'Multiply that value by 1 to get 1. Add -1. The points (0, 0) and (2, 0) have equal '
               'heights.',
               'Double the distance to 2. The vertical change from the vertex quadruples to 4. '
               'Both outer heights are 3.',
               'Draw a smooth curve through the points. The scale 1 is positive, so the vertex '
               'gives a minimum.',
               'The points at x = 0 and 2 lie directly on the horizontal axis.'],
     'answer': 'The minimum is -1 at x = 1. The axis of symmetry is x = 1.',
     'check': 'Compare the output list [3, 0, -1, 0, 3] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 9: {'title': 'Below the axis',
     'question': 'Graph y = -2 × (x − (-1))² + (-1) around the vertex.',
     'notation': r"y=a(x-h)^2+k",
     'substitution': r"y=-2(x-(-1))^2+(-1),\quad V=(-1,-1)",
     'reading': 'Subtract -1 from x, square the difference, multiply by -2, then add -1.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = -1. The inner '
               'difference vanishes, leaving y = -1. Mark (-1, -1).',
               'Move a distance of 1 to either side of -1. The offsets have opposite signs. '
               'Squaring gives 1 on both sides.',
               'Multiply that value by -2 to get -2. Add -1. The points (-2, -3) and (0, -3) have '
               'equal heights.',
               'Double the distance to 2. The vertical change from the vertex quadruples to -8. '
               'Both outer heights are -9.',
               'Draw a smooth curve through the points. The scale -2 is negative, so the vertex '
               'gives a maximum.',
               'Even the maximum lies below zero. The graph has no real roots.'],
     'answer': 'The maximum is -1 at x = -1. The axis of symmetry is x = -1.',
     'check': 'Compare the output list [-9, -3, -1, -3, -9] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 10: {'title': 'A half-step grid',
      'question': 'Graph y = 0.5 × (x − 0.5)² + 1 around the vertex.',
      'notation': r"y=a(x-h)^2+k",
      'substitution': r"y=0.5(x-0.5)^2+1,\quad V=(0.5,1)",
      'reading': 'Subtract 0.5 from x, square the difference, multiply by 0.5, then add 1.',
      'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 0.5. The inner '
                'difference vanishes, leaving y = 1. Mark (0.5, 1).',
                'Move a distance of 0.5 to either side of 0.5. The offsets have opposite signs. '
                'Squaring gives 0.25 on both sides.',
                'Multiply that value by 0.5 to get 0.125. Add 1. The points (0, 1.125) and (1, '
                '1.125) have equal heights.',
                'Double the distance to 1. The vertical change from the vertex quadruples to 0.5. '
                'Both outer heights are 1.5.',
                'Draw a smooth curve through the points. The scale 0.5 is positive, so the vertex '
                'gives a minimum.',
                'The half-unit input step makes the central symmetry easier to see.'],
      'answer': 'The minimum is 1 at x = 0.5. The axis of symmetry is x = 0.5.',
      'check': 'Compare the output list [1.5, 1.125, 1, 1.125, 1.5] with its reverse. The values '
               'agree at matching distances from the vertex.'},
 11: {'title': 'An idealized arc',
      'question': 'A toy height model uses seconds and meters on 0 ≤ x ≤ 6. Graph y = -1 × (x − '
                  '3)² + 9 around the vertex.',
      'notation': r"y=a(x-h)^2+k",
      'substitution': r"y=-1(x-3)^2+9,\quad V=(3,9)",
      'reading': 'Subtract 3 from x, square the difference, multiply by -1, then add 9.',
      'steps': ['Put time (s) on the horizontal axis and height (m) on the vertical axis. Set x = '
                '3. The inner difference vanishes, leaving y = 9. Mark (3, 9).',
                'Move a distance of 1.5 to either side of 3. The offsets have opposite signs. '
                'Squaring gives 2.25 on both sides.',
                'Multiply that value by -1 to get -2.25. Add 9. The points (1.5, 6.75) and (4.5, '
                '6.75) have equal heights.',
                'Double the distance to 3. The vertical change from the vertex quadruples to -9. '
                'Both outer heights are 0.',
                'Draw a smooth curve through the points. The scale -1 is negative, so the vertex '
                'gives a maximum.',
                'The highest point is 9 m at 3 seconds. Only the segment above ground applies.'],
      'answer': 'The maximum is 9 at x = 3. The axis of symmetry is x = 3.',
      'check': 'Compare the output list [0, 6.75, 9, 6.75, 0] with its reverse. The values agree '
               'at matching distances from the vertex.'},
 12: {'title': 'Calibration loss',
      'question': 'Offset from setting 4 incurs a squared penalty. Graph y = 1 × (x − 4)² + 0 '
                  'around the vertex.',
      'notation': r"y=a(x-h)^2+k",
      'substitution': r"y=1(x-4)^2+0,\quad V=(4,0)",
      'reading': 'Subtract 4 from x, square the difference, multiply by 1, then add 0.',
      'steps': ['Put setting on the horizontal axis and loss on the vertical axis. Set x = 4. The '
                'inner difference vanishes, leaving y = 0. Mark (4, 0).',
                'Move a distance of 1 to either side of 4. The offsets have opposite signs. '
                'Squaring gives 1 on both sides.',
                'Multiply that value by 1 to get 1. Add 0. The points (3, 1) and (5, 1) have equal '
                'heights.',
                'Double the distance to 2. The vertical change from the vertex quadruples to 4. '
                'Both outer heights are 4.',
                'Draw a smooth curve through the points. The scale 1 is positive, so the vertex '
                'gives a minimum.',
                'Moving the setting away from 4 increases the penalty on either side.'],
      'answer': 'The minimum is 0 at x = 4. The axis of symmetry is x = 4.',
      'check': 'Compare the output list [4, 1, 0, 1, 4] with its reverse. The values agree at '
               'matching distances from the vertex.'},
 13: {'title': 'Cable profile',
      'question': 'Model the height of a hanging cable near its lowest point. Use meters. Graph y '
                  '= 0.5 × (x − 0)² + 2 around the vertex.',
      'notation': r"y=a(x-h)^2+k",
      'substitution': r"y=0.5(x-0)^2+2,\quad V=(0,2)",
      'reading': 'Subtract 0 from x, square the difference, multiply by 0.5, then add 2.',
      'steps': ['Put offset (m) on the horizontal axis and height (m) on the vertical axis. Set x '
                '= 0. The inner difference vanishes, leaving y = 2. Mark (0, 2).',
                'Move a distance of 2 to either side of 0. The offsets have opposite signs. '
                'Squaring gives 4 on both sides.',
                'Multiply that value by 0.5 to get 2. Add 2. The points (-2, 4) and (2, 4) have '
                'equal heights.',
                'Double the distance to 4. The vertical change from the vertex quadruples to 8. '
                'Both outer heights are 10.',
                'Draw a smooth curve through the points. The scale 0.5 is positive, so the vertex '
                'gives a minimum.',
                'The lowest point of this model lies 2 m above the reference level.'],
      'answer': 'The minimum is 2 at x = 0. The axis of symmetry is x = 0.',
      'check': 'Compare the output list [10, 4, 2, 4, 10] with its reverse. The values agree at '
               'matching distances from the vertex.'},
 14: {'title': 'Operating cost',
      'question': 'A shop models cost in dollars near setting 5. Graph y = 2 × (x − 5)² + 10 '
                  'around the vertex.',
      'notation': r"y=a(x-h)^2+k",
      'substitution': r"y=2(x-5)^2+10,\quad V=(5,10)",
      'reading': 'Subtract 5 from x, square the difference, multiply by 2, then add 10.',
      'steps': ['Put setting on the horizontal axis and cost ($) on the vertical axis. Set x = 5. '
                'The inner difference vanishes, leaving y = 10. Mark (5, 10).',
                'Move a distance of 1 to either side of 5. The offsets have opposite signs. '
                'Squaring gives 1 on both sides.',
                'Multiply that value by 2 to get 2. Add 10. The points (4, 12) and (6, 12) have '
                'equal heights.',
                'Double the distance to 2. The vertical change from the vertex quadruples to 8. '
                'Both outer heights are 18.',
                'Draw a smooth curve through the points. The scale 2 is positive, so the vertex '
                'gives a minimum.',
                'A setting of 5 costs $10. The same change up or down costs the same extra '
                'amount.'],
      'answer': 'The minimum is 10 at x = 5. The axis of symmetry is x = 5.',
      'check': 'Compare the output list [18, 12, 10, 12, 18] with its reverse. The values agree at '
               'matching distances from the vertex.'},
 15: {'title': 'A curved canopy',
      'question': 'Model the height of a span from 0 to 8 m. Graph y = -0.25 × (x − 4)² + 4 around '
                  'the vertex.',
      'notation': r"y=a(x-h)^2+k",
      'substitution': r"y=-0.25(x-4)^2+4,\quad V=(4,4)",
      'reading': 'Subtract 4 from x, square the difference, multiply by -0.25, then add 4.',
      'steps': ['Put position (m) on the horizontal axis and height (m) on the vertical axis. Set '
                'x = 4. The inner difference vanishes, leaving y = 4. Mark (4, 4).',
                'Move a distance of 2 to either side of 4. The offsets have opposite signs. '
                'Squaring gives 4 on both sides.',
                'Multiply that value by -0.25 to get -1. Add 4. The points (2, 3) and (6, 3) have '
                'equal heights.',
                'Double the distance to 4. The vertical change from the vertex quadruples to -4. '
                'Both outer heights are 0.',
                'Draw a smooth curve through the points. The scale -0.25 is negative, so the '
                'vertex gives a maximum.',
                'The two supports stand 8 m apart. The center is 4 m above their level.'],
      'answer': 'The maximum is 4 at x = 4. The axis of symmetry is x = 4.',
      'check': 'Compare the output list [0, 3, 4, 3, 0] with its reverse. The values agree at '
               'matching distances from the vertex.'}}
