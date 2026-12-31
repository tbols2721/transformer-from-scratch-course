"""46   Shifts, stretches and reflections

General notation
We say “Y equals a times the absolute value of the quantity x minus h, plus k.”

This example
We say “y equals negative 2 times the absolute value of (x minus 1) plus 3. At 1 the absolute value is zero, so f of 1 is 3.”

OpenStax, Algebra and Trigonometry 2e, §3.5  Transformation of functions
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-5-transformation-of-functions"

CARD_NOTATION = (
    r"y=a\,|x-h|+k",
    r"y=-2|x-1|+3,\quad f(1)=-2|1-1|+3=3",
)


# %% 46.01  Distance from zero
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=1|x-0|+0,\quad V=(0,0)
# We say “y equals 1 times the absolute value of (x minus 0) plus 0. The vertex is (0, 0).”
def example_01():
    """Graph y = 1 × |x − 0| + 0 around the vertex."""
    a, h, k, d = 1, 0, 0, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# %% 46.02  Move right
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=1|x-2|+0,\quad V=(2,0)
# We say “y equals 1 times the absolute value of (x minus 2) plus 0. The vertex is (2, 0).”
def example_02():
    """Graph y = 1 × |x − 2| + 0 around the vertex."""
    a, h, k, d = 1, 2, 0, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# %% 46.03  Move left
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=1|x-(-2)|+0,\quad V=(-2,0)
# We say “y equals 1 times the absolute value of (x minus negative 2) plus 0. The vertex is
# (negative 2, 0).”
def example_03():
    """Graph y = 1 × |x − (-2)| + 0 around the vertex."""
    a, h, k, d = 1, -2, 0, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# %% 46.04  Lift the vertex
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=1|x-0|+3,\quad V=(0,3)
# We say “y equals 1 times the absolute value of (x minus 0) plus 3. The vertex is (0, 3).”
def example_04():
    """Graph y = 1 × |x − 0| + 3 around the vertex."""
    a, h, k, d = 1, 0, 3, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# %% 46.05  Lower the vertex
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=1|x-0|+(-2),\quad V=(0,-2)
# We say “y equals 1 times the absolute value of (x minus 0) plus negative 2. The vertex is
# (0, negative 2).”
def example_05():
    """Graph y = 1 × |x − 0| + (-2) around the vertex."""
    a, h, k, d = 1, 0, -2, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# %% 46.06  Stretch vertically
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=2|x-0|+0,\quad V=(0,0)
# We say “y equals 2 times the absolute value of (x minus 0) plus 0. The vertex is (0, 0).”
def example_06():
    """Graph y = 2 × |x − 0| + 0 around the vertex."""
    a, h, k, d = 2, 0, 0, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# %% 46.07  Compress vertically
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=0.5|x-0|+0,\quad V=(0,0)
# We say “y equals 0.5 times the absolute value of (x minus 0) plus 0. The vertex is (0,
# 0).”
def example_07():
    """Graph y = 0.5 × |x − 0| + 0 around the vertex."""
    a, h, k, d = 0.5, 0, 0, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# %% 46.08  Reflect vertically
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=-1|x-0|+0,\quad V=(0,0)
# We say “y equals negative 1 times the absolute value of (x minus 0) plus 0. The vertex is
# (0, 0).”
def example_08():
    """Graph y = -1 × |x − 0| + 0 around the vertex."""
    a, h, k, d = -1, 0, 0, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# %% 46.09  Reflect and translate
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=-2|x-1|+3,\quad V=(1,3)
# We say “y equals negative 2 times the absolute value of (x minus 1) plus 3. The vertex is
# (1, 3).”
def example_09():
    """Graph y = -2 × |x − 1| + 3 around the vertex."""
    a, h, k, d = -2, 1, 3, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# %% 46.10  Combine two changes
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=0.5|x-(-2)|+1,\quad V=(-2,1)
# We say “y equals 0.5 times the absolute value of (x minus negative 2) plus 1. The vertex
# is (negative 2, 1).”
def example_10():
    """Graph y = 0.5 × |x − (-2)| + 1 around the vertex."""
    a, h, k, d = 0.5, -2, 1, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# %% 46.11  Distance to a station
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=1|x-5|+0,\quad V=(5,0)
# We say “y equals 1 times the absolute value of (x minus 5) plus 0. The vertex is (5, 0).”
def example_11():
    """A station sits at road marker 5 km. Graph the distance from each marker. Graph y = 1 × |x − 5| + 0 around the vertex."""
    a, h, k, d = 1, 5, 0, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# %% 46.12  Pickup fee
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=2|x-4|+3,\quad V=(4,3)
# We say “y equals 2 times the absolute value of (x minus 4) plus 3. The vertex is (4, 3).”
def example_12():
    """Pay $3 plus $2 per hour away from hour 4, early or late. Graph y = 2 × |x − 4| + 3 around the vertex."""
    a, h, k, d = 2, 4, 3, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# %% 46.13  Temperature error
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=1|x-20|+0,\quad V=(20,0)
# We say “y equals 1 times the absolute value of (x minus 20) plus 0. The vertex is (20,
# 0).”
def example_13():
    """A room thermostat measures the absolute distance from 20 °C. Graph y = 1 × |x − 20| + 0 around the vertex."""
    a, h, k, d = 1, 20, 0, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# %% 46.14  A moving platform
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=-1|x-5|+5,\quad V=(5,5)
# We say “y equals negative 1 times the absolute value of (x minus 5) plus 5. The vertex is
# (5, 5).”
def example_14():
    """A lift climbs at 1 m/s until second 5, then descends at 1 m/s. Graph y = -1 × |x − 5| + 5 around the vertex."""
    a, h, k, d = -1, 5, 5, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# %% 46.15  Timing penalty
# General notation  y=a\,|x-h|+k
# We say “Y equals a times the absolute value of the quantity x minus h, plus k.”
# This example      y=0.5|x-8|+1,\quad V=(8,1)
# We say “y equals 0.5 times the absolute value of (x minus 8) plus 1. The vertex is (8,
# 1).”
def example_15():
    """A game charges $1 plus $0.50 per minute away from minute 8. Graph y = 0.5 × |x − 8| + 1 around the vertex."""
    a, h, k, d = 0.5, 8, 1, 1
    xs = [h + r*d for r in (-2, -1, 0, 1, 2)]
    result = [a*abs(x-h) + k for x in xs]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Distance from zero',
     'question': 'Graph y = 1 × |x − 0| + 0 around the vertex.',
     'notation': r"y=a\,|x-h|+k",
     'substitution': r"y=1|x-0|+0,\quad V=(0,0)",
     'reading': 'Subtract 0 from x, take its absolute value, multiply by 1, then add 0.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 0. The inner '
               'difference vanishes, leaving y = 0. Mark (0, 0).',
               'Move a distance of 1 to either side of 0. The offsets have opposite signs. Taking '
               'absolute values gives 1 on both sides.',
               'Multiply that value by 1 to get 1. Add 0. The points (-1, 1) and (1, 1) have equal '
               'heights.',
               'Double the distance to 2. The vertical change from the vertex doubles to 2. Both '
               'outer heights are 2.',
               'Draw two straight rays meeting at the vertex. The scale 1 is positive, so the '
               'vertex gives a minimum.',
               'Since a = 1 and both shifts vanish, the reference graph needs no translation.'],
     'answer': 'The minimum is 0 at x = 0. The axis of symmetry is x = 0.',
     'check': 'Compare the output list [2, 1, 0, 1, 2] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 2: {'title': 'Move right',
     'question': 'Graph y = 1 × |x − 2| + 0 around the vertex.',
     'notation': r"y=a\,|x-h|+k",
     'substitution': r"y=1|x-2|+0,\quad V=(2,0)",
     'reading': 'Subtract 2 from x, take its absolute value, multiply by 1, then add 0.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 2. The inner '
               'difference vanishes, leaving y = 0. Mark (2, 0).',
               'Move a distance of 1 to either side of 2. The offsets have opposite signs. Taking '
               'absolute values gives 1 on both sides.',
               'Multiply that value by 1 to get 1. Add 0. The points (1, 1) and (3, 1) have equal '
               'heights.',
               'Double the distance to 2. The vertical change from the vertex doubles to 2. Both '
               'outer heights are 2.',
               'Draw two straight rays meeting at the vertex. The scale 1 is positive, so the '
               'vertex gives a minimum.',
               'The expression x − 2 becomes zero two units to the right of the origin.'],
     'answer': 'The minimum is 0 at x = 2. The axis of symmetry is x = 2.',
     'check': 'Compare the output list [2, 1, 0, 1, 2] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 3: {'title': 'Move left',
     'question': 'Graph y = 1 × |x − (-2)| + 0 around the vertex.',
     'notation': r"y=a\,|x-h|+k",
     'substitution': r"y=1|x-(-2)|+0,\quad V=(-2,0)",
     'reading': 'Subtract -2 from x, take its absolute value, multiply by 1, then add 0.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = -2. The inner '
               'difference vanishes, leaving y = 0. Mark (-2, 0).',
               'Move a distance of 1 to either side of -2. The offsets have opposite signs. Taking '
               'absolute values gives 1 on both sides.',
               'Multiply that value by 1 to get 1. Add 0. The points (-3, 1) and (-1, 1) have '
               'equal heights.',
               'Double the distance to 2. The vertical change from the vertex doubles to 2. Both '
               'outer heights are 2.',
               'Draw two straight rays meeting at the vertex. The scale 1 is positive, so the '
               'vertex gives a minimum.',
               'Subtracting a negative number adds its magnitude. The center lies left of zero.'],
     'answer': 'The minimum is 0 at x = -2. The axis of symmetry is x = -2.',
     'check': 'Compare the output list [2, 1, 0, 1, 2] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 4: {'title': 'Lift the vertex',
     'question': 'Graph y = 1 × |x − 0| + 3 around the vertex.',
     'notation': r"y=a\,|x-h|+k",
     'substitution': r"y=1|x-0|+3,\quad V=(0,3)",
     'reading': 'Subtract 0 from x, take its absolute value, multiply by 1, then add 3.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 0. The inner '
               'difference vanishes, leaving y = 3. Mark (0, 3).',
               'Move a distance of 1 to either side of 0. The offsets have opposite signs. Taking '
               'absolute values gives 1 on both sides.',
               'Multiply that value by 1 to get 1. Add 3. The points (-1, 4) and (1, 4) have equal '
               'heights.',
               'Double the distance to 2. The vertical change from the vertex doubles to 2. Both '
               'outer heights are 5.',
               'Draw two straight rays meeting at the vertex. The scale 1 is positive, so the '
               'vertex gives a minimum.',
               'Compare the output at zero to the vertex height. Reading the sign outside the rule '
               'matters.'],
     'answer': 'The minimum is 3 at x = 0. The axis of symmetry is x = 0.',
     'check': 'Compare the output list [5, 4, 3, 4, 5] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 5: {'title': 'Lower the vertex',
     'question': 'Graph y = 1 × |x − 0| + (-2) around the vertex.',
     'notation': r"y=a\,|x-h|+k",
     'substitution': r"y=1|x-0|+(-2),\quad V=(0,-2)",
     'reading': 'Subtract 0 from x, take its absolute value, multiply by 1, then add -2.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 0. The inner '
               'difference vanishes, leaving y = -2. Mark (0, -2).',
               'Move a distance of 1 to either side of 0. The offsets have opposite signs. Taking '
               'absolute values gives 1 on both sides.',
               'Multiply that value by 1 to get 1. Add -2. The points (-1, -1) and (1, -1) have '
               'equal heights.',
               'Double the distance to 2. The vertical change from the vertex doubles to 2. Both '
               'outer heights are 0.',
               'Draw two straight rays meeting at the vertex. The scale 1 is positive, so the '
               'vertex gives a minimum.',
               'Keep the vertical offset outside the nonlinear operation so it shifts every point '
               'equally.'],
     'answer': 'The minimum is -2 at x = 0. The axis of symmetry is x = 0.',
     'check': 'Compare the output list [0, -1, -2, -1, 0] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 6: {'title': 'Stretch vertically',
     'question': 'Graph y = 2 × |x − 0| + 0 around the vertex.',
     'notation': r"y=a\,|x-h|+k",
     'substitution': r"y=2|x-0|+0,\quad V=(0,0)",
     'reading': 'Subtract 0 from x, take its absolute value, multiply by 2, then add 0.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 0. The inner '
               'difference vanishes, leaving y = 0. Mark (0, 0).',
               'Move a distance of 1 to either side of 0. The offsets have opposite signs. Taking '
               'absolute values gives 1 on both sides.',
               'Multiply that value by 2 to get 2. Add 0. The points (-1, 2) and (1, 2) have equal '
               'heights.',
               'Double the distance to 2. The vertical change from the vertex doubles to 4. Both '
               'outer heights are 4.',
               'Draw two straight rays meeting at the vertex. The scale 2 is positive, so the '
               'vertex gives a minimum.',
               'The scale controls the vertical response to a horizontal displacement.'],
     'answer': 'The minimum is 0 at x = 0. The axis of symmetry is x = 0.',
     'check': 'Compare the output list [4, 2, 0, 2, 4] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 7: {'title': 'Compress vertically',
     'question': 'Graph y = 0.5 × |x − 0| + 0 around the vertex.',
     'notation': r"y=a\,|x-h|+k",
     'substitution': r"y=0.5|x-0|+0,\quad V=(0,0)",
     'reading': 'Subtract 0 from x, take its absolute value, multiply by 0.5, then add 0.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 0. The inner '
               'difference vanishes, leaving y = 0. Mark (0, 0).',
               'Move a distance of 1 to either side of 0. The offsets have opposite signs. Taking '
               'absolute values gives 1 on both sides.',
               'Multiply that value by 0.5 to get 0.5. Add 0. The points (-1, 0.5) and (1, 0.5) '
               'have equal heights.',
               'Double the distance to 2. The vertical change from the vertex doubles to 1. Both '
               'outer heights are 1.',
               'Draw two straight rays meeting at the vertex. The scale 0.5 is positive, so the '
               'vertex gives a minimum.',
               'Compare the points one step from the center. They have exactly the same height.'],
     'answer': 'The minimum is 0 at x = 0. The axis of symmetry is x = 0.',
     'check': 'Compare the output list [1, 0.5, 0, 0.5, 1] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 8: {'title': 'Reflect vertically',
     'question': 'Graph y = -1 × |x − 0| + 0 around the vertex.',
     'notation': r"y=a\,|x-h|+k",
     'substitution': r"y=-1|x-0|+0,\quad V=(0,0)",
     'reading': 'Subtract 0 from x, take its absolute value, multiply by -1, then add 0.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 0. The inner '
               'difference vanishes, leaving y = 0. Mark (0, 0).',
               'Move a distance of 1 to either side of 0. The offsets have opposite signs. Taking '
               'absolute values gives 1 on both sides.',
               'Multiply that value by -1 to get -1. Add 0. The points (-1, -1) and (1, -1) have '
               'equal heights.',
               'Double the distance to 2. The vertical change from the vertex doubles to -2. Both '
               'outer heights are -2.',
               'Draw two straight rays meeting at the vertex. The scale -1 is negative, so the '
               'vertex gives a maximum.',
               'A horizontal line may meet both sides of this curve at different inputs.'],
     'answer': 'The maximum is 0 at x = 0. The axis of symmetry is x = 0.',
     'check': 'Compare the output list [-2, -1, 0, -1, -2] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 9: {'title': 'Reflect and translate',
     'question': 'Graph y = -2 × |x − 1| + 3 around the vertex.',
     'notation': r"y=a\,|x-h|+k",
     'substitution': r"y=-2|x-1|+3,\quad V=(1,3)",
     'reading': 'Subtract 1 from x, take its absolute value, multiply by -2, then add 3.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = 1. The inner '
               'difference vanishes, leaving y = 3. Mark (1, 3).',
               'Move a distance of 1 to either side of 1. The offsets have opposite signs. Taking '
               'absolute values gives 1 on both sides.',
               'Multiply that value by -2 to get -2. Add 3. The points (0, 1) and (2, 1) have '
               'equal heights.',
               'Double the distance to 2. The vertical change from the vertex doubles to -4. Both '
               'outer heights are -1.',
               'Draw two straight rays meeting at the vertex. The scale -2 is negative, so the '
               'vertex gives a maximum.',
               'The axis of symmetry passes through the vertex, even when the scale is negative.'],
     'answer': 'The maximum is 3 at x = 1. The axis of symmetry is x = 1.',
     'check': 'Compare the output list [-1, 1, 3, 1, -1] with its reverse. The values agree at '
              'matching distances from the vertex.'},
 10: {'title': 'Combine two changes',
      'question': 'Graph y = 0.5 × |x − (-2)| + 1 around the vertex.',
      'notation': r"y=a\,|x-h|+k",
      'substitution': r"y=0.5|x-(-2)|+1,\quad V=(-2,1)",
      'reading': 'Subtract -2 from x, take its absolute value, multiply by 0.5, then add 1.',
      'steps': ['Put x on the horizontal axis and y on the vertical axis. Set x = -2. The inner '
                'difference vanishes, leaving y = 1. Mark (-2, 1).',
                'Move a distance of 1 to either side of -2. The offsets have opposite signs. '
                'Taking absolute values gives 1 on both sides.',
                'Multiply that value by 0.5 to get 0.5. Add 1. The points (-3, 1.5) and (-1, 1.5) '
                'have equal heights.',
                'Double the distance to 2. The vertical change from the vertex doubles to 1. Both '
                'outer heights are 2.',
                'Draw two straight rays meeting at the vertex. The scale 0.5 is positive, so the '
                'vertex gives a minimum.',
                'The half-unit multiplier compresses the height differences measured from the '
                'shifted vertex.'],
      'answer': 'The minimum is 1 at x = -2. The axis of symmetry is x = -2.',
      'check': 'Compare the output list [2, 1.5, 1, 1.5, 2] with its reverse. The values agree at '
               'matching distances from the vertex.'},
 11: {'title': 'Distance to a station',
      'question': 'A station sits at road marker 5 km. Graph the distance from each marker. Graph '
                  'y = 1 × |x − 5| + 0 around the vertex.',
      'notation': r"y=a\,|x-h|+k",
      'substitution': r"y=1|x-5|+0,\quad V=(5,0)",
      'reading': 'Subtract 5 from x, take its absolute value, multiply by 1, then add 0.',
      'steps': ['Put position (km) on the horizontal axis and gap (km) on the vertical axis. Set x '
                '= 5. The inner difference vanishes, leaving y = 0. Mark (5, 0).',
                'Move a distance of 1 to either side of 5. The offsets have opposite signs. Taking '
                'absolute values gives 1 on both sides.',
                'Multiply that value by 1 to get 1. Add 0. The points (4, 1) and (6, 1) have equal '
                'heights.',
                'Double the distance to 2. The vertical change from the vertex doubles to 2. Both '
                'outer heights are 2.',
                'Draw two straight rays meeting at the vertex. The scale 1 is positive, so the '
                'vertex gives a minimum.',
                'The distance is zero at the station itself.'],
      'answer': 'The minimum is 0 at x = 5. The axis of symmetry is x = 5.',
      'check': 'Compare the output list [2, 1, 0, 1, 2] with its reverse. The values agree at '
               'matching distances from the vertex.'},
 12: {'title': 'Pickup fee',
      'question': 'Pay $3 plus $2 per hour away from hour 4, early or late. Graph y = 2 × |x − 4| '
                  '+ 3 around the vertex.',
      'notation': r"y=a\,|x-h|+k",
      'substitution': r"y=2|x-4|+3,\quad V=(4,3)",
      'reading': 'Subtract 4 from x, take its absolute value, multiply by 2, then add 3.',
      'steps': ['Put time (h) on the horizontal axis and fee ($) on the vertical axis. Set x = 4. '
                'The inner difference vanishes, leaving y = 3. Mark (4, 3).',
                'Move a distance of 1 to either side of 4. The offsets have opposite signs. Taking '
                'absolute values gives 1 on both sides.',
                'Multiply that value by 2 to get 2. Add 3. The points (3, 5) and (5, 5) have equal '
                'heights.',
                'Double the distance to 2. The vertical change from the vertex doubles to 4. Both '
                'outer heights are 7.',
                'Draw two straight rays meeting at the vertex. The scale 2 is positive, so the '
                'vertex gives a minimum.',
                'An arrival one hour early costs exactly as much as one hour late.'],
      'answer': 'The minimum is 3 at x = 4. The axis of symmetry is x = 4.',
      'check': 'Compare the output list [7, 5, 3, 5, 7] with its reverse. The values agree at '
               'matching distances from the vertex.'},
 13: {'title': 'Temperature error',
      'question': 'A room thermostat measures the absolute distance from 20 °C. Graph y = 1 × |x − '
                  '20| + 0 around the vertex.',
      'notation': r"y=a\,|x-h|+k",
      'substitution': r"y=1|x-20|+0,\quad V=(20,0)",
      'reading': 'Subtract 20 from x, take its absolute value, multiply by 1, then add 0.',
      'steps': ['Put temp. (°C) on the horizontal axis and error (°C) on the vertical axis. Set x '
                '= 20. The inner difference vanishes, leaving y = 0. Mark (20, 0).',
                'Move a distance of 1 to either side of 20. The offsets have opposite signs. '
                'Taking absolute values gives 1 on both sides.',
                'Multiply that value by 1 to get 1. Add 0. The points (19, 1) and (21, 1) have '
                'equal heights.',
                'Double the distance to 2. The vertical change from the vertex doubles to 2. Both '
                'outer heights are 2.',
                'Draw two straight rays meeting at the vertex. The scale 1 is positive, so the '
                'vertex gives a minimum.',
                'A reading of 19 °C gives the same error as 21 °C.'],
      'answer': 'The minimum is 0 at x = 20. The axis of symmetry is x = 20.',
      'check': 'Compare the output list [2, 1, 0, 1, 2] with its reverse. The values agree at '
               'matching distances from the vertex.'},
 14: {'title': 'A moving platform',
      'question': 'A lift climbs at 1 m/s until second 5, then descends at 1 m/s. Graph y = -1 × '
                  '|x − 5| + 5 around the vertex.',
      'notation': r"y=a\,|x-h|+k",
      'substitution': r"y=-1|x-5|+5,\quad V=(5,5)",
      'reading': 'Subtract 5 from x, take its absolute value, multiply by -1, then add 5.',
      'steps': ['Put time (s) on the horizontal axis and height (m) on the vertical axis. Set x = '
                '5. The inner difference vanishes, leaving y = 5. Mark (5, 5).',
                'Move a distance of 1 to either side of 5. The offsets have opposite signs. Taking '
                'absolute values gives 1 on both sides.',
                'Multiply that value by -1 to get -1. Add 5. The points (4, 4) and (6, 4) have '
                'equal heights.',
                'Double the distance to 2. The vertical change from the vertex doubles to -2. Both '
                'outer heights are 3.',
                'Draw two straight rays meeting at the vertex. The scale -1 is negative, so the '
                'vertex gives a maximum.',
                'The highest point is 5 m. Restrict the physical motion to seconds 0 through 10.'],
      'answer': 'The maximum is 5 at x = 5. The axis of symmetry is x = 5.',
      'check': 'Compare the output list [3, 4, 5, 4, 3] with its reverse. The values agree at '
               'matching distances from the vertex.'},
 15: {'title': 'Timing penalty',
      'question': 'A game charges $1 plus $0.50 per minute away from minute 8. Graph y = 0.5 × |x '
                  '− 8| + 1 around the vertex.',
      'notation': r"y=a\,|x-h|+k",
      'substitution': r"y=0.5|x-8|+1,\quad V=(8,1)",
      'reading': 'Subtract 8 from x, take its absolute value, multiply by 0.5, then add 1.',
      'steps': ['Put time (min) on the horizontal axis and cost ($) on the vertical axis. Set x = '
                '8. The inner difference vanishes, leaving y = 1. Mark (8, 1).',
                'Move a distance of 1 to either side of 8. The offsets have opposite signs. Taking '
                'absolute values gives 1 on both sides.',
                'Multiply that value by 0.5 to get 0.5. Add 1. The points (7, 1.5) and (9, 1.5) '
                'have equal heights.',
                'Double the distance to 2. The vertical change from the vertex doubles to 1. Both '
                'outer heights are 2.',
                'Draw two straight rays meeting at the vertex. The scale 0.5 is positive, so the '
                'vertex gives a minimum.',
                'A one-minute timing error adds fifty cents to the base cost.'],
      'answer': 'The minimum is 1 at x = 8. The axis of symmetry is x = 8.',
      'check': 'Compare the output list [2, 1.5, 1, 1.5, 2] with its reverse. The values agree at '
               'matching distances from the vertex.'}}
