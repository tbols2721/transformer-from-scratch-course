"""03   Slope and intercept

General notation
We say “Y equals m times x plus b.”

This example
We say “y equals 2 x plus 1. The first three points are (0, 1), (1, 3) and (2, 5).”

OpenStax, Algebra and Trigonometry 2e, §4.1  Linear functions
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-1-linear-functions"

CARD_NOTATION = (
    r"y=mx+b",
    r"y=2x+1,\quad (0,1),\ (1,3),\ (2,5)",
)


# %% 03.01  Rising line
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=2\cdot 3+1=7
# We say “y equals 2 times 3 plus 1. That equals 7.”
def example_01():
    """Find y when x = 3, m = 2 and b = 1."""
    m, x, b = 2, 3, 1
    result = m * x + b
    return result


# %% 03.02  Falling line
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=(-2)\cdot 3+7=1
# We say “y equals negative 2 times 3 plus 7. That equals 1.”
def example_02():
    """Find y when x = 3, m = -2 and b = 7."""
    m, x, b = -2, 3, 7
    result = m * x + b
    return result


# %% 03.03  No change
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=0\cdot 10+4=4
# We say “y equals 0 times 10 plus 4. That equals 4.”
def example_03():
    """Find y when x = 10, m = 0 and b = 4."""
    m, x, b = 0, 10, 4
    result = m * x + b
    return result


# %% 03.04  Through the origin
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=3\cdot (-2)+0=-6
# We say “y equals 3 times negative 2 plus 0. That equals negative 6.”
def example_04():
    """Find y when x = -2, m = 3 and b = 0."""
    m, x, b = 3, -2, 0
    result = m * x + b
    return result


# %% 03.05  A fractional slope
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=0.5\cdot 6+(-1)=2
# We say “y equals 0.5 times 6 plus negative 1. That equals 2.”
def example_05():
    """Find y when x = 6, m = 0.5 and b = -1."""
    m, x, b = 0.5, 6, -1
    result = m * x + b
    return result


# %% 03.06  Read the intercept
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=1\cdot 0+5=5
# We say “y equals 1 times 0 plus 5. That equals 5.”
def example_06():
    """Find y when x = 0, m = 1 and b = 5."""
    m, x, b = 1, 0, 5
    result = m * x + b
    return result


# %% 03.07  Negative input and slope
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=(-1)\cdot (-4)+(-3)=1
# We say “y equals negative 1 times negative 4 plus negative 3. That equals 1.”
def example_07():
    """Find y when x = -4, m = -1 and b = -3."""
    m, x, b = -1, -4, -3
    result = m * x + b
    return result


# %% 03.08  A half-unit change
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=0.25\cdot 2+1=1.5
# We say “y equals 0.25 times 2 plus 1. That equals 1.5.”
def example_08():
    """Find y when x = 2, m = 0.25 and b = 1."""
    m, x, b = 0.25, 2, 1
    result = m * x + b
    return result


# %% 03.09  Find a zero
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=4\cdot 2+(-8)=0
# We say “y equals 4 times 2 plus negative 8. That equals 0.”
def example_09():
    """Find y when x = 2, m = 4 and b = -8."""
    m, x, b = 4, 2, -8
    result = m * x + b
    return result


# %% 03.10  Move to the left
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=(-0.5)\cdot (-2)+1=2
# We say “y equals negative 0.5 times negative 2 plus 1. That equals 2.”
def example_10():
    """Find y when x = -2, m = -0.5 and b = 1."""
    m, x, b = -0.5, -2, 1
    result = m * x + b
    return result


# %% 03.11  Taxi fare
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=3\cdot 6+5=23
# We say “y equals 3 times 6 plus 5. That equals 23.”
def example_11():
    """The base fare is $5. Each mile adds $3. Travel 6 miles. Find y when x = 6, m = 3 and b = 5."""
    m, x, b = 3, 6, 5
    result = m * x + b
    return result


# %% 03.12  Draining a tank
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=(-2)\cdot 9+40=22
# We say “y equals negative 2 times 9 plus 40. That equals 22.”
def example_12():
    """A 40 L tank loses 2 L each minute for 9 minutes. Find y when x = 9, m = -2 and b = 40."""
    m, x, b = -2, 9, 40
    result = m * x + b
    return result


# %% 03.13  File transfer
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=60\cdot 3+12=192
# We say “y equals 60 times 3 plus 12. That equals 192.”
def example_13():
    """A transfer has copied 12 MB. It adds 60 MB each second for 3 seconds. Find y when x = 3, m = 60 and b = 12."""
    m, x, b = 60, 3, 12
    result = m * x + b
    return result


# %% 03.14  Print bill
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=0.08\cdot 150+12=24
# We say “y equals 0.08 times 150 plus 12. That equals 24.”
def example_14():
    """A print shop charges $12 plus $0.08 per page for 150 pages. Find y when x = 150, m = 0.08 and b = 12."""
    m, x, b = 0.08, 150, 12
    result = m * x + b
    return result


# %% 03.15  Protocol overhead
# General notation  y=mx+b
# We say “Y equals m times x plus b.”
# This example      y=4\cdot 7+8=36
# We say “y equals 4 times 7 plus 8. That equals 36.”
def example_15():
    """A message has an 8-byte header and seven 4-byte records. Find y when x = 7, m = 4 and b = 8."""
    m, x, b = 4, 7, 8
    result = m * x + b
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Rising line',
     'question': 'Find y when x = 3, m = 2 and b = 1.',
     'notation': r"y=mx+b",
     'substitution': r"y=2\cdot 3+1=7",
     'reading': 'Y equals 2 times 3, plus 1.',
     'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = 1.',
               'The slope is the change per input unit. Here it is 2. The line rises as x grows.',
               'The displacement from zero is 3. Multiply before adding. The change is 2 × 3 = 6.',
               'Combine the start and change. 1 + 6 = 7. The intercept is counted once, regardless '
               'of x.',
               'Mark the starting point (0, 1). Move to input 3 and read the height. The vertical '
               'difference from the start is 6.'],
     'answer': 'At x = 3, y = 7.',
     'check': 'One more input unit gives 9. Its difference from 7 is 2, the slope.'},
 2: {'title': 'Falling line',
     'question': 'Find y when x = 3, m = -2 and b = 7.',
     'notation': r"y=mx+b",
     'substitution': r"y=(-2)\cdot 3+7=1",
     'reading': 'Y equals -2 times 3, plus 7.',
     'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = 7.',
               'The slope is the change per input unit. Here it is -2. The line falls as x grows.',
               'The displacement from zero is 3. Multiply before adding. The change is (-2) × 3 = '
               '-6.',
               'Combine the start and change. 7 + (-6) = 1. The intercept is counted once, '
               'regardless of x.',
               'Mark the starting point (0, 7). Move to input 3 and read the height. The vertical '
               'difference from the start is -6.'],
     'answer': 'At x = 3, y = 1.',
     'check': 'One more input unit gives -1. Its difference from 1 is -2, the slope.'},
 3: {'title': 'No change',
     'question': 'Find y when x = 10, m = 0 and b = 4.',
     'notation': r"y=mx+b",
     'substitution': r"y=0\cdot 10+4=4",
     'reading': 'Y equals 0 times 10, plus 4.',
     'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = 4.',
               'The slope is the change per input unit. Here it is 0. The height stays fixed.',
               'The displacement from zero is 10. Multiply before adding. The change is 0 × 10 = '
               '0.',
               'Combine the start and change. 4 + 0 = 4. The intercept is counted once, regardless '
               'of x.',
               'Mark the starting point (0, 4). Move to input 10 and read the height. The vertical '
               'difference from the start is 0.'],
     'answer': 'At x = 10, y = 4.',
     'check': 'One more input unit gives 4. Its difference from 4 is 0, the slope.'},
 4: {'title': 'Through the origin',
     'question': 'Find y when x = -2, m = 3 and b = 0.',
     'notation': r"y=mx+b",
     'substitution': r"y=3\cdot (-2)+0=-6",
     'reading': 'Y equals 3 times -2, plus 0.',
     'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = 0.',
               'The slope is the change per input unit. Here it is 3. The line rises as x grows.',
               'The displacement from zero is -2. Multiply before adding. The change is 3 × (-2) = '
               '-6.',
               'Combine the start and change. 0 + (-6) = -6. The intercept is counted once, '
               'regardless of x.',
               'Mark the starting point (0, 0). Move to input -2 and read the height. The vertical '
               'difference from the start is -6.'],
     'answer': 'At x = -2, y = -6.',
     'check': 'One more input unit gives -3. Its difference from -6 is 3, the slope.'},
 5: {'title': 'A fractional slope',
     'question': 'Find y when x = 6, m = 0.5 and b = -1.',
     'notation': r"y=mx+b",
     'substitution': r"y=0.5\cdot 6+(-1)=2",
     'reading': 'Y equals 0.5 times 6, plus -1.',
     'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = -1.',
               'The slope is the change per input unit. Here it is 0.5. The line rises as x grows.',
               'The displacement from zero is 6. Multiply before adding. The change is 0.5 × 6 = '
               '3.',
               'Combine the start and change. -1 + 3 = 2. The intercept is counted once, '
               'regardless of x.',
               'Mark the starting point (0, -1). Move to input 6 and read the height. The vertical '
               'difference from the start is 3.'],
     'answer': 'At x = 6, y = 2.',
     'check': 'One more input unit gives 2.5. Its difference from 2 is 0.5, the slope.'},
 6: {'title': 'Read the intercept',
     'question': 'Find y when x = 0, m = 1 and b = 5.',
     'notation': r"y=mx+b",
     'substitution': r"y=1\cdot 0+5=5",
     'reading': 'Y equals 1 times 0, plus 5.',
     'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = 5.',
               'The slope is the change per input unit. Here it is 1. The line rises as x grows.',
               'The displacement from zero is 0. Multiply before adding. The change is 1 × 0 = 0.',
               'Combine the start and change. 5 + 0 = 5. The intercept is counted once, regardless '
               'of x.',
               'Mark the starting point (0, 5). Move to input 0 and read the height. The vertical '
               'difference from the start is 0.'],
     'answer': 'At x = 0, y = 5.',
     'check': 'One more input unit gives 6. Its difference from 5 is 1, the slope.'},
 7: {'title': 'Negative input and slope',
     'question': 'Find y when x = -4, m = -1 and b = -3.',
     'notation': r"y=mx+b",
     'substitution': r"y=(-1)\cdot (-4)+(-3)=1",
     'reading': 'Y equals -1 times -4, plus -3.',
     'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = -3.',
               'The slope is the change per input unit. Here it is -1. The line falls as x grows.',
               'The displacement from zero is -4. Multiply before adding. The change is (-1) × '
               '(-4) = 4.',
               'Combine the start and change. -3 + 4 = 1. The intercept is counted once, '
               'regardless of x.',
               'Mark the starting point (0, -3). Move to input -4 and read the height. The '
               'vertical difference from the start is 4.'],
     'answer': 'At x = -4, y = 1.',
     'check': 'One more input unit gives 0. Its difference from 1 is -1, the slope.'},
 8: {'title': 'A half-unit change',
     'question': 'Find y when x = 2, m = 0.25 and b = 1.',
     'notation': r"y=mx+b",
     'substitution': r"y=0.25\cdot 2+1=1.5",
     'reading': 'Y equals 0.25 times 2, plus 1.',
     'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = 1.',
               'The slope is the change per input unit. Here it is 0.25. The line rises as x '
               'grows.',
               'The displacement from zero is 2. Multiply before adding. The change is 0.25 × 2 = '
               '0.5.',
               'Combine the start and change. 1 + 0.5 = 1.5. The intercept is counted once, '
               'regardless of x.',
               'Mark the starting point (0, 1). Move to input 2 and read the height. The vertical '
               'difference from the start is 0.5.'],
     'answer': 'At x = 2, y = 1.5.',
     'check': 'One more input unit gives 1.75. Its difference from 1.5 is 0.25, the slope.'},
 9: {'title': 'Find a zero',
     'question': 'Find y when x = 2, m = 4 and b = -8.',
     'notation': r"y=mx+b",
     'substitution': r"y=4\cdot 2+(-8)=0",
     'reading': 'Y equals 4 times 2, plus -8.',
     'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = -8.',
               'The slope is the change per input unit. Here it is 4. The line rises as x grows.',
               'The displacement from zero is 2. Multiply before adding. The change is 4 × 2 = 8.',
               'Combine the start and change. -8 + 8 = 0. The intercept is counted once, '
               'regardless of x.',
               'Mark the starting point (0, -8). Move to input 2 and read the height. The vertical '
               'difference from the start is 8.'],
     'answer': 'At x = 2, y = 0.',
     'check': 'One more input unit gives 4. Its difference from 0 is 4, the slope.'},
 10: {'title': 'Move to the left',
      'question': 'Find y when x = -2, m = -0.5 and b = 1.',
      'notation': r"y=mx+b",
      'substitution': r"y=(-0.5)\cdot (-2)+1=2",
      'reading': 'Y equals -0.5 times -2, plus 1.',
      'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = 1.',
                'The slope is the change per input unit. Here it is -0.5. The line falls as x '
                'grows.',
                'The displacement from zero is -2. Multiply before adding. The change is (-0.5) × '
                '(-2) = 1.',
                'Combine the start and change. 1 + 1 = 2. The intercept is counted once, '
                'regardless of x.',
                'Mark the starting point (0, 1). Move to input -2 and read the height. The '
                'vertical difference from the start is 1.'],
      'answer': 'At x = -2, y = 2.',
      'check': 'One more input unit gives 1.5. Its difference from 2 is -0.5, the slope.'},
 11: {'title': 'Taxi fare',
      'question': 'The base fare is $5. Each mile adds $3. Travel 6 miles. Find y when x = 6, m = '
                  '3 and b = 5.',
      'notation': r"y=mx+b",
      'substitution': r"y=3\cdot 6+5=23",
      'reading': 'Y equals 3 times 6, plus 5.',
      'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = 5 '
                'dollars.',
                'The slope is the change per input unit. Here it is 3. The line rises as x grows.',
                'The displacement from zero is 6. Multiply before adding. The change is 3 × 6 = '
                '18.',
                'Combine the start and change. 5 + 18 = 23. The intercept is counted once, '
                'regardless of x.',
                'Mark the starting point (0, 5). Move to input 6 and read the height. The vertical '
                'difference from the start is 18.'],
      'answer': 'At x = 6, y = 23 dollars.',
      'check': 'One more input unit gives 26. Its difference from 23 is 3, the slope.'},
 12: {'title': 'Draining a tank',
      'question': 'A 40 L tank loses 2 L each minute for 9 minutes. Find y when x = 9, m = -2 and '
                  'b = 40.',
      'notation': r"y=mx+b",
      'substitution': r"y=(-2)\cdot 9+40=22",
      'reading': 'Y equals -2 times 9, plus 40.',
      'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = 40 L.',
                'The slope is the change per input unit. Here it is -2. The line falls as x grows.',
                'The displacement from zero is 9. Multiply before adding. The change is (-2) × 9 = '
                '-18.',
                'Combine the start and change. 40 + (-18) = 22. The intercept is counted once, '
                'regardless of x.',
                'Mark the starting point (0, 40). Move to input 9 and read the height. The '
                'vertical difference from the start is -18.'],
      'answer': 'At x = 9, y = 22 L.',
      'check': 'One more input unit gives 20. Its difference from 22 is -2, the slope.'},
 13: {'title': 'File transfer',
      'question': 'A transfer has copied 12 MB. It adds 60 MB each second for 3 seconds. Find y '
                  'when x = 3, m = 60 and b = 12.',
      'notation': r"y=mx+b",
      'substitution': r"y=60\cdot 3+12=192",
      'reading': 'Y equals 60 times 3, plus 12.',
      'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = 12 MB.',
                'The slope is the change per input unit. Here it is 60. The line rises as x grows.',
                'The displacement from zero is 3. Multiply before adding. The change is 60 × 3 = '
                '180.',
                'Combine the start and change. 12 + 180 = 192. The intercept is counted once, '
                'regardless of x.',
                'Mark the starting point (0, 12). Move to input 3 and read the height. The '
                'vertical difference from the start is 180.'],
      'answer': 'At x = 3, y = 192 MB.',
      'check': 'One more input unit gives 252. Its difference from 192 is 60, the slope.'},
 14: {'title': 'Print bill',
      'question': 'A print shop charges $12 plus $0.08 per page for 150 pages. Find y when x = '
                  '150, m = 0.08 and b = 12.',
      'notation': r"y=mx+b",
      'substitution': r"y=0.08\cdot 150+12=24",
      'reading': 'Y equals 0.08 times 150, plus 12.',
      'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = 12 '
                'dollars.',
                'The slope is the change per input unit. Here it is 0.08. The line rises as x '
                'grows.',
                'The displacement from zero is 150. Multiply before adding. The change is 0.08 × '
                '150 = 12.',
                'Combine the start and change. 12 + 12 = 24. The intercept is counted once, '
                'regardless of x.',
                'Mark the starting point (0, 12). Move to input 150 and read the height. The '
                'vertical difference from the start is 12.'],
      'answer': 'At x = 150, y = 24 dollars.',
      'check': 'One more input unit gives 24.08. Its difference from 24 is 0.08, the slope.'},
 15: {'title': 'Protocol overhead',
      'question': 'A message has an 8-byte header and seven 4-byte records. Find y when x = 7, m = '
                  '4 and b = 8.',
      'notation': r"y=mx+b",
      'substitution': r"y=4\cdot 7+8=36",
      'reading': 'Y equals 4 times 7, plus 8.',
      'steps': ['Start at x = 0. The slope term is then zero, so the starting height is b = 8 '
                'bytes.',
                'The slope is the change per input unit. Here it is 4. The line rises as x grows.',
                'The displacement from zero is 7. Multiply before adding. The change is 4 × 7 = '
                '28.',
                'Combine the start and change. 8 + 28 = 36. The intercept is counted once, '
                'regardless of x.',
                'Mark the starting point (0, 8). Move to input 7 and read the height. The vertical '
                'difference from the start is 28.'],
      'answer': 'At x = 7, y = 36 bytes.',
      'check': 'One more input unit gives 40. Its difference from 36 is 4, the slope.'}}
