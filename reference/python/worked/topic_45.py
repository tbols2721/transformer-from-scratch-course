"""45   Lines through two points

General notation
We say “M equals y two minus y one, divided by x two minus x one.”

This example
We say “Slope m equals (6 minus 0) divided by (3 minus 0), or 2. The line is y equals 2 x.”

OpenStax, Algebra and Trigonometry 2e, §4.1  Linear functions
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-1-linear-functions"

CARD_NOTATION = (
    r"m=\frac{y_2-y_1}{x_2-x_1}",
    r"m=(6-0)/(3-0)=2,\quad y=2x",
)


# %% 45.01  A line through zero
# General notation  m=\frac{y_2-y_1}{x_2-x_1}
# We say “Slope m equals the difference y two minus y one divided by the difference x two
# minus x one.”
# This example      m=\frac{6-0}{3-0}=2,\quad y=2x
# We say “The slope is (6 minus 0) divided by (3 minus 0). This equals 2. The line is y
# equals 2 x.”
def example_01():
    """Find the line through (0, 0) and (3, 6)."""
    x1, y1 = 0, 0
    x2, y2 = 3, 6
    m = (y2 - y1) / (x2 - x1)
    result = (m, y1 - m*x1)
    return result


# %% 45.02  A negative slope
# General notation  m=\frac{y_2-y_1}{x_2-x_1}
# We say “Slope m equals the difference y two minus y one divided by the difference x two
# minus x one.”
# This example      m=\frac{-2-4}{2-(-1)}=-2,\quad y=-2x+2
# We say “The slope is (negative 2 minus 4) divided by (2 minus negative 1). This equals
# negative 2. The line is y equals negative 2 x plus 2.”
def example_02():
    """Find the line through (-1, 4) and (2, -2)."""
    x1, y1 = -1, 4
    x2, y2 = 2, -2
    m = (y2 - y1) / (x2 - x1)
    result = (m, y1 - m*x1)
    return result


# %% 45.03  Horizontal line
# General notation  m=\frac{y_2-y_1}{x_2-x_1}
# We say “Slope m equals the difference y two minus y one divided by the difference x two
# minus x one.”
# This example      m=\frac{3-3}{6-2}=0,\quad y=3
# We say “The slope is (3 minus 3) divided by (6 minus 2). This equals 0. The line is y
# equals 3.”
def example_03():
    """Find the line through (2, 3) and (6, 3)."""
    x1, y1 = 2, 3
    x2, y2 = 6, 3
    m = (y2 - y1) / (x2 - x1)
    result = (m, y1 - m*x1)
    return result


# %% 45.04  Vertical line
# General notation  x_1=x_2,\quad y_1\ne y_2\quad\Longrightarrow\quad x=x_1
# We say “If the two x coordinates agree and the y coordinates differ, the line is vertical.
# Its equation is x equals x one.”
# This example      2-2=0\quad\Longrightarrow\quad x=2
# We say “Two minus two equals zero. The line is vertical, with equation x equals 2.”
def example_04():
    """Plot (2, 1) and (2, 5). Can one slope describe their line?"""
    run, rise = 2 - 2, 5 - 1
    result = rise / run if run else None
    return result


# %% 45.05  Read points in reverse
# General notation  m=\frac{y_2-y_1}{x_2-x_1}
# We say “Slope m equals the difference y two minus y one divided by the difference x two
# minus x one.”
# This example      m=\frac{-1-1}{0-4}=0.5,\quad y=0.5x-1
# We say “The slope is (negative 1 minus 1) divided by (0 minus 4). This equals 0.5. The
# line is y equals 0.5 x minus 1.”
def example_05():
    """Find the line through (4, 1) and (0, -1)."""
    x1, y1 = 4, 1
    x2, y2 = 0, -1
    m = (y2 - y1) / (x2 - x1)
    result = (m, y1 - m*x1)
    return result


# %% 45.06  Two negative inputs
# General notation  m=\frac{y_2-y_1}{x_2-x_1}
# We say “Slope m equals the difference y two minus y one divided by the difference x two
# minus x one.”
# This example      m=\frac{3-(-1)}{-1-(-3)}=2,\quad y=2x+5
# We say “The slope is (3 minus negative 1) divided by (negative 1 minus negative 3). This
# equals 2. The line is y equals 2 x plus 5.”
def example_06():
    """Find the line through (-3, -1) and (-1, 3)."""
    x1, y1 = -3, -1
    x2, y2 = -1, 3
    m = (y2 - y1) / (x2 - x1)
    result = (m, y1 - m*x1)
    return result


# %% 45.07  One half per unit
# General notation  m=\frac{y_2-y_1}{x_2-x_1}
# We say “Slope m equals the difference y two minus y one divided by the difference x two
# minus x one.”
# This example      m=\frac{6-5}{3-1}=0.5,\quad y=0.5x+4.5
# We say “The slope is (6 minus 5) divided by (3 minus 1). This equals 0.5. The line is y
# equals 0.5 x plus 4.5.”
def example_07():
    """Find the line through (1, 5) and (3, 6)."""
    x1, y1 = 1, 5
    x2, y2 = 3, 6
    m = (y2 - y1) / (x2 - x1)
    result = (m, y1 - m*x1)
    return result


# %% 45.08  Cross the horizontal axis
# General notation  m=\frac{y_2-y_1}{x_2-x_1}
# We say “Slope m equals the difference y two minus y one divided by the difference x two
# minus x one.”
# This example      m=\frac{0-(-2)}{2-0}=1,\quad y=x-2
# We say “The slope is (0 minus negative 2) divided by (2 minus 0). This equals 1. The line
# is y equals x minus 2.”
def example_08():
    """Find the line through (0, -2) and (2, 0)."""
    x1, y1 = 0, -2
    x2, y2 = 2, 0
    m = (y2 - y1) / (x2 - x1)
    result = (m, y1 - m*x1)
    return result


# %% 45.09  A shallow descending line
# General notation  m=\frac{y_2-y_1}{x_2-x_1}
# We say “Slope m equals the difference y two minus y one divided by the difference x two
# minus x one.”
# This example      m=\frac{1-3}{2-(-2)}=-0.5,\quad y=-0.5x+2
# We say “The slope is (1 minus 3) divided by (2 minus negative 2). This equals negative
# 0.5. The line is y equals negative 0.5 x plus 2.”
def example_09():
    """Find the line through (-2, 3) and (2, 1)."""
    x1, y1 = -2, 3
    x2, y2 = 2, 1
    m = (y2 - y1) / (x2 - x1)
    result = (m, y1 - m*x1)
    return result


# %% 45.10  Fractional coordinates
# General notation  m=\frac{y_2-y_1}{x_2-x_1}
# We say “Slope m equals the difference y two minus y one divided by the difference x two
# minus x one.”
# This example      m=\frac{4.5-1.5}{1.5-0.5}=3,\quad y=3x
# We say “The slope is (4.5 minus 1.5) divided by (1.5 minus 0.5). This equals 3. The line
# is y equals 3 x.”
def example_10():
    """Find the line through (0.5, 1.5) and (1.5, 4.5)."""
    x1, y1 = 0.5, 1.5
    x2, y2 = 1.5, 4.5
    m = (y2 - y1) / (x2 - x1)
    result = (m, y1 - m*x1)
    return result


# %% 45.11  A cart on a track
# General notation  m=\frac{y_2-y_1}{x_2-x_1}
# We say “Slope m equals the difference y two minus y one divided by the difference x two
# minus x one.”
# This example      m=\frac{26-10}{6-2}=4,\quad y=4x+2
# We say “The slope is (26 minus 10) divided by (6 minus 2). This equals 4. The line is y
# equals 4 x plus 2.”
def example_11():
    """Use elapsed seconds and position in meters. Find the line through (2, 10) and (6, 26)."""
    x1, y1 = 2, 10
    x2, y2 = 6, 26
    m = (y2 - y1) / (x2 - x1)
    result = (m, y1 - m*x1)
    return result


# %% 45.12  A draining tank
# General notation  m=\frac{y_2-y_1}{x_2-x_1}
# We say “Slope m equals the difference y two minus y one divided by the difference x two
# minus x one.”
# This example      m=\frac{20-44}{5-1}=-6,\quad y=-6x+50
# We say “The slope is (20 minus 44) divided by (5 minus 1). This equals negative 6. The
# line is y equals negative 6 x plus 50.”
def example_12():
    """Use minutes and liters remaining. Find the line through (1, 44) and (5, 20)."""
    x1, y1 = 1, 44
    x2, y2 = 5, 20
    m = (y2 - y1) / (x2 - x1)
    result = (m, y1 - m*x1)
    return result


# %% 45.13  Unit pricing
# General notation  m=\frac{y_2-y_1}{x_2-x_1}
# We say “Slope m equals the difference y two minus y one divided by the difference x two
# minus x one.”
# This example      m=\frac{18-8}{30-10}=0.5,\quad y=0.5x+3
# We say “The slope is (18 minus 8) divided by (30 minus 10). This equals 0.5. The line is y
# equals 0.5 x plus 3.”
def example_13():
    """Use quantity and total cost in dollars. Assume one fixed fee. Find the line through (10, 8) and (30, 18)."""
    x1, y1 = 10, 8
    x2, y2 = 30, 18
    m = (y2 - y1) / (x2 - x1)
    result = (m, y1 - m*x1)
    return result


# %% 45.14  A thermostat log
# General notation  m=\frac{y_2-y_1}{x_2-x_1}
# We say “Slope m equals the difference y two minus y one divided by the difference x two
# minus x one.”
# This example      m=\frac{20-20}{3-0}=0,\quad y=20
# We say “The slope is (20 minus 20) divided by (3 minus 0). This equals 0. The line is y
# equals 20.”
def example_14():
    """Use elapsed hours and a steady temperature in °C. Find the line through (0, 20) and (3, 20)."""
    x1, y1 = 0, 20
    x2, y2 = 3, 20
    m = (y2 - y1) / (x2 - x1)
    result = (m, y1 - m*x1)
    return result


# %% 45.15  Transfer rate
# General notation  m=\frac{y_2-y_1}{x_2-x_1}
# We say “Slope m equals the difference y two minus y one divided by the difference x two
# minus x one.”
# This example      m=\frac{200-80}{5-2}=40,\quad y=40x
# We say “The slope is (200 minus 80) divided by (5 minus 2). This equals 40. The line is y
# equals 40 x.”
def example_15():
    """Use elapsed seconds and total MB transferred. Find the line through (2, 80) and (5, 200)."""
    x1, y1 = 2, 80
    x2, y2 = 5, 200
    m = (y2 - y1) / (x2 - x1)
    result = (m, y1 - m*x1)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'A line through zero',
     'question': 'Find the line through (0, 0) and (3, 6).',
     'notation': r"m=\frac{y_2-y_1}{x_2-x_1}",
     'substitution': r"m=\frac{6-0}{3-0}=2,\quad y=2x",
     'reading': 'The slope is the change in y divided by the change in x, from the first point to '
                'the second.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Plot both points. Move '
               'horizontally first. The run is 3 − 0 = 3.',
               'Now move vertically to the other point. The rise is 6 − 0 = 6. Use the same point '
               'order for both differences.',
               'Divide in this order. The slope m = 6 / 3 = 2. This measures the change for one '
               'input unit.',
               'Use y = mx + b at the first point. Subtract the slope term to obtain b = 0 − 0 = '
               '0. Draw the straight line through the points.'],
     'answer': 'The line is y = 2x. The vertical intercept is (0, 0).',
     'check': 'Test the second point. 2 × 3 + 0 = 6 + 0 = 6.'},
 2: {'title': 'A negative slope',
     'question': 'Find the line through (-1, 4) and (2, -2).',
     'notation': r"m=\frac{y_2-y_1}{x_2-x_1}",
     'substitution': r"m=\frac{-2-4}{2-(-1)}=-2,\quad y=-2x+2",
     'reading': 'The slope is the change in y divided by the change in x, from the first point to '
                'the second.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Plot both points. Move '
               'horizontally first. The run is 2 − (-1) = 3.',
               'Now move vertically to the other point. The rise is -2 − 4 = -6. Use the same '
               'point order for both differences.',
               'Divide in this order. The slope m = -6 / 3 = -2. This measures the change for one '
               'input unit.',
               'Use y = mx + b at the first point. Subtract the slope term to obtain b = 4 − 2 = '
               '2. Draw the straight line through the points.'],
     'answer': 'The line is y = -2x + 2. The vertical intercept is (0, 2).',
     'check': 'Test the second point. -2 × 2 + 2 = -4 + 2 = -2.'},
 3: {'title': 'Horizontal line',
     'question': 'Find the line through (2, 3) and (6, 3).',
     'notation': r"m=\frac{y_2-y_1}{x_2-x_1}",
     'substitution': r"m=\frac{3-3}{6-2}=0,\quad y=3",
     'reading': 'The slope is the change in y divided by the change in x, from the first point to '
                'the second.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Plot both points. Move '
               'horizontally first. The run is 6 − 2 = 4.',
               'Now move vertically to the other point. The rise is 3 − 3 = 0. A horizontal line '
               'has a zero rise.',
               'Divide in this order. The slope m = 0 / 4 = 0. This measures the change for one '
               'input unit.',
               'Use y = mx + b at the first point. Subtract the slope term to obtain b = 3 − 0 = '
               '3. Draw the straight line through the points.'],
     'answer': 'The line is y = 3. The vertical intercept is (0, 3).',
     'check': 'Test the second point. 0 × 6 + 3 = 0 + 3 = 3.'},
 4: {'title': 'Vertical line',
     'question': 'Plot (2, 1) and (2, 5). Can one slope describe their line?',
     'notation': r"x_1=x_2,\quad y_1\ne y_2\quad\Longrightarrow\quad x=x_1",
     'substitution': r"2-2=0\quad\Longrightarrow\quad x=2",
     'reading': 'X equals two for both points.',
     'steps': ['Use x horizontally and y vertically. Find 2 on the horizontal axis and keep that '
               'coordinate fixed.',
               'Place the lower point at y = 1. Move four vertical units to y = 5. The horizontal '
               'change is 2 − 2 = 0.',
               'The quotient for slope would be 4 / 0. Division by zero is undefined. Draw a '
               'vertical line through x = 2.',
               'One x value now has multiple y values. A function of x can assign only one output '
               'to x = 2.'],
     'answer': 'The line is x = 2. Its slope is undefined.',
     'check': 'Swap the order of the points. The rise becomes −4, but the horizontal change is '
              'still zero.'},
 5: {'title': 'Read points in reverse',
     'question': 'Find the line through (4, 1) and (0, -1).',
     'notation': r"m=\frac{y_2-y_1}{x_2-x_1}",
     'substitution': r"m=\frac{-1-1}{0-4}=0.5,\quad y=0.5x-1",
     'reading': 'The slope is the change in y divided by the change in x, from the first point to '
                'the second.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Plot both points. Move '
               'horizontally first. The run is 0 − 4 = -4.',
               'Now move vertically to the other point. The rise is -1 − 1 = -2. Moving left '
               'reverses the sign of the run.',
               'Divide in this order. The slope m = -2 / (-4) = 0.5. This measures the change for '
               'one input unit.',
               'Use y = mx + b at the first point. Subtract the slope term to obtain b = 1 − 2 = '
               '-1. Draw the straight line through the points.'],
     'answer': 'The line is y = 0.5x − 1. The vertical intercept is (0, -1).',
     'check': 'Test the second point. 0.5 × 0 + (-1) = 0 + (-1) = -1.'},
 6: {'title': 'Two negative inputs',
     'question': 'Find the line through (-3, -1) and (-1, 3).',
     'notation': r"m=\frac{y_2-y_1}{x_2-x_1}",
     'substitution': r"m=\frac{3-(-1)}{-1-(-3)}=2,\quad y=2x+5",
     'reading': 'The slope is the change in y divided by the change in x, from the first point to '
                'the second.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Plot both points. Move '
               'horizontally first. The run is -1 − (-3) = 2.',
               'Now move vertically to the other point. The rise is 3 − (-1) = 4. Use the same '
               'point order for both differences.',
               'Divide in this order. The slope m = 4 / 2 = 2. This measures the change for one '
               'input unit.',
               'Use y = mx + b at the first point. Subtract the slope term to obtain b = -1 − (-6) '
               '= 5. Draw the straight line through the points.'],
     'answer': 'The line is y = 2x + 5. The vertical intercept is (0, 5).',
     'check': 'Test the second point. 2 × (-1) + 5 = -2 + 5 = 3.'},
 7: {'title': 'One half per unit',
     'question': 'Find the line through (1, 5) and (3, 6).',
     'notation': r"m=\frac{y_2-y_1}{x_2-x_1}",
     'substitution': r"m=\frac{6-5}{3-1}=0.5,\quad y=0.5x+4.5",
     'reading': 'The slope is the change in y divided by the change in x, from the first point to '
                'the second.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Plot both points. Move '
               'horizontally first. The run is 3 − 1 = 2.',
               'Now move vertically to the other point. The rise is 6 − 5 = 1. Use the same point '
               'order for both differences.',
               'Divide in this order. The slope m = 1 / 2 = 0.5. This measures the change for one '
               'input unit.',
               'Use y = mx + b at the first point. Subtract the slope term to obtain b = 5 − 0.5 = '
               '4.5. Draw the straight line through the points.'],
     'answer': 'The line is y = 0.5x + 4.5. The vertical intercept is (0, 4.5).',
     'check': 'Test the second point. 0.5 × 3 + 4.5 = 1.5 + 4.5 = 6.'},
 8: {'title': 'Cross the horizontal axis',
     'question': 'Find the line through (0, -2) and (2, 0).',
     'notation': r"m=\frac{y_2-y_1}{x_2-x_1}",
     'substitution': r"m=\frac{0-(-2)}{2-0}=1,\quad y=x-2",
     'reading': 'The slope is the change in y divided by the change in x, from the first point to '
                'the second.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Plot both points. Move '
               'horizontally first. The run is 2 − 0 = 2.',
               'Now move vertically to the other point. The rise is 0 − (-2) = 2. Use the same '
               'point order for both differences.',
               'Divide in this order. The slope m = 2 / 2 = 1. This measures the change for one '
               'input unit.',
               'Use y = mx + b at the first point. Subtract the slope term to obtain b = -2 − 0 = '
               '-2. Draw the straight line through the points.'],
     'answer': 'The line is y = x − 2. The vertical intercept is (0, -2).',
     'check': 'Test the second point. 1 × 2 + (-2) = 2 + (-2) = 0.'},
 9: {'title': 'A shallow descending line',
     'question': 'Find the line through (-2, 3) and (2, 1).',
     'notation': r"m=\frac{y_2-y_1}{x_2-x_1}",
     'substitution': r"m=\frac{1-3}{2-(-2)}=-0.5,\quad y=-0.5x+2",
     'reading': 'The slope is the change in y divided by the change in x, from the first point to '
                'the second.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Plot both points. Move '
               'horizontally first. The run is 2 − (-2) = 4.',
               'Now move vertically to the other point. The rise is 1 − 3 = -2. Use the same point '
               'order for both differences.',
               'Divide in this order. The slope m = -2 / 4 = -0.5. This measures the change for '
               'one input unit.',
               'Use y = mx + b at the first point. Subtract the slope term to obtain b = 3 − 1 = '
               '2. Draw the straight line through the points.'],
     'answer': 'The line is y = -0.5x + 2. The vertical intercept is (0, 2).',
     'check': 'Test the second point. -0.5 × 2 + 2 = -1 + 2 = 1.'},
 10: {'title': 'Fractional coordinates',
      'question': 'Find the line through (0.5, 1.5) and (1.5, 4.5).',
      'notation': r"m=\frac{y_2-y_1}{x_2-x_1}",
      'substitution': r"m=\frac{4.5-1.5}{1.5-0.5}=3,\quad y=3x",
      'reading': 'The slope is the change in y divided by the change in x, from the first point to '
                 'the second.',
      'steps': ['Put x on the horizontal axis and y on the vertical axis. Plot both points. Move '
                'horizontally first. The run is 1.5 − 0.5 = 1.0.',
                'Now move vertically to the other point. The rise is 4.5 − 1.5 = 3.0. Use the same '
                'point order for both differences.',
                'Divide in this order. The slope m = 3.0 / 1 = 3. This measures the change for one '
                'input unit.',
                'Use y = mx + b at the first point. Subtract the slope term to obtain b = 1.5 − '
                '1.5 = 0. Draw the straight line through the points.'],
      'answer': 'The line is y = 3x. The vertical intercept is (0, 0).',
      'check': 'Test the second point. 3 × 1.5 + 0 = 4.5 + 0 = 4.5.'},
 11: {'title': 'A cart on a track',
      'question': 'Use elapsed seconds and position in meters. Find the line through (2, 10) and '
                  '(6, 26).',
      'notation': r"m=\frac{y_2-y_1}{x_2-x_1}",
      'substitution': r"m=\frac{26-10}{6-2}=4,\quad y=4x+2",
      'reading': 'The slope is the change in y divided by the change in x, from the first point to '
                 'the second.',
      'steps': ['Put time (s) on the horizontal axis and position (m) on the vertical axis. Plot '
                'both points. Move horizontally first. The run is 6 − 2 = 4.',
                'Now move vertically to the other point. The rise is 26 − 10 = 16. The intercept '
                'is the modeled starting position.',
                'Divide in this order. The slope m = 16 / 4 = 4 m/s. This measures the change for '
                'one input unit.',
                'Use y = mx + b at the first point. Subtract the slope term to obtain b = 10 − 8 = '
                '2. Draw the straight line through the points.'],
      'answer': 'The line is y = 4x + 2. The vertical intercept is (0, 2).',
      'check': 'Test the second point. 4 × 6 + 2 = 24 + 2 = 26.'},
 12: {'title': 'A draining tank',
      'question': 'Use minutes and liters remaining. Find the line through (1, 44) and (5, 20).',
      'notation': r"m=\frac{y_2-y_1}{x_2-x_1}",
      'substitution': r"m=\frac{20-44}{5-1}=-6,\quad y=-6x+50",
      'reading': 'The slope is the change in y divided by the change in x, from the first point to '
                 'the second.',
      'steps': ['Put time (min) on the horizontal axis and volume (L) on the vertical axis. Plot '
                'both points. Move horizontally first. The run is 5 − 1 = 4.',
                'Now move vertically to the other point. The rise is 20 − 44 = -24. A negative '
                'rate means water leaves the tank. Stop the model at zero liters.',
                'Divide in this order. The slope m = -24 / 4 = -6 L/min. This measures the change '
                'for one input unit.',
                'Use y = mx + b at the first point. Subtract the slope term to obtain b = 44 − '
                '(-6) = 50. Draw the straight line through the points.'],
      'answer': 'The line is y = -6x + 50. The vertical intercept is (0, 50).',
      'check': 'Test the second point. -6 × 5 + 50 = -30 + 50 = 20.'},
 13: {'title': 'Unit pricing',
      'question': 'Use quantity and total cost in dollars. Assume one fixed fee. Find the line '
                  'through (10, 8) and (30, 18).',
      'notation': r"m=\frac{y_2-y_1}{x_2-x_1}",
      'substitution': r"m=\frac{18-8}{30-10}=0.5,\quad y=0.5x+3",
      'reading': 'The slope is the change in y divided by the change in x, from the first point to '
                 'the second.',
      'steps': ['Put units on the horizontal axis and cost ($) on the vertical axis. Plot both '
                'points. Move horizontally first. The run is 30 − 10 = 20.',
                'Now move vertically to the other point. The rise is 18 − 8 = 10. The intercept is '
                'the fee before the first item.',
                'Divide in this order. The slope m = 10 / 20 = 0.5 dollars per unit. This measures '
                'the change for one input unit.',
                'Use y = mx + b at the first point. Subtract the slope term to obtain b = 8 − 5 = '
                '3. Draw the straight line through the points.'],
      'answer': 'The line is y = 0.5x + 3. The vertical intercept is (0, 3).',
      'check': 'Test the second point. 0.5 × 30 + 3 = 15 + 3 = 18.'},
 14: {'title': 'A thermostat log',
      'question': 'Use elapsed hours and a steady temperature in °C. Find the line through (0, 20) '
                  'and (3, 20).',
      'notation': r"m=\frac{y_2-y_1}{x_2-x_1}",
      'substitution': r"m=\frac{20-20}{3-0}=0,\quad y=20",
      'reading': 'The slope is the change in y divided by the change in x, from the first point to '
                 'the second.',
      'steps': ['Put time (h) on the horizontal axis and temp. (°C) on the vertical axis. Plot '
                'both points. Move horizontally first. The run is 3 − 0 = 3.',
                'Now move vertically to the other point. The rise is 20 − 20 = 0. A zero slope is '
                'consistent with constant temperature.',
                'Divide in this order. The slope m = 0 / 3 = 0 °C per hour. This measures the '
                'change for one input unit.',
                'Use y = mx + b at the first point. Subtract the slope term to obtain b = 20 − 0 = '
                '20. Draw the straight line through the points.'],
      'answer': 'The line is y = 20. The vertical intercept is (0, 20).',
      'check': 'Test the second point. 0 × 3 + 20 = 0 + 20 = 20.'},
 15: {'title': 'Transfer rate',
      'question': 'Use elapsed seconds and total MB transferred. Find the line through (2, 80) and '
                  '(5, 200).',
      'notation': r"m=\frac{y_2-y_1}{x_2-x_1}",
      'substitution': r"m=\frac{200-80}{5-2}=40,\quad y=40x",
      'reading': 'The slope is the change in y divided by the change in x, from the first point to '
                 'the second.',
      'steps': ['Put time (s) on the horizontal axis and data (MB) on the vertical axis. Plot both '
                'points. Move horizontally first. The run is 5 − 2 = 3.',
                'Now move vertically to the other point. The rise is 200 − 80 = 120. The slope '
                'measures average transfer speed over this interval.',
                'Divide in this order. The slope m = 120 / 3 = 40 MB/s. This measures the change '
                'for one input unit.',
                'Use y = mx + b at the first point. Subtract the slope term to obtain b = 80 − 80 '
                '= 0. Draw the straight line through the points.'],
      'answer': 'The line is y = 40x. The vertical intercept is (0, 0).',
      'check': 'Test the second point. 40 × 5 + 0 = 200 + 0 = 200.'}}
