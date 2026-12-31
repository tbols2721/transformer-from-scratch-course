"""48   Exponential growth and decay

General notation
We say “Y sub t equals the starting amount A times r raised to t.”

This example
We say “Y sub t equals 2 times 0.5 to the power t. At step 4 this gives 2 times 0.5 to the fourth power, or 0.125.”

OpenStax, Algebra and Trigonometry 2e, §6.1  Exponential functions
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-1-exponential-functions"

CARD_NOTATION = (
    r"y_t=A\,r^t",
    r"y_t=2(0.5)^t,\quad y_4=2(0.5)^4=0.125",
)


# %% 48.01  Doubling
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{3}=1(2)^{3}=8
# We say “Y sub 3 equals 1 times 2 to the power 3. That equals 8.”
def example_01():
    """Graph y = 1 × 2^t from t = 0 through 3."""
    a, r = 1, 2
    result = [a*r**t for t in range(4)]
    return result


# %% 48.02  Halving
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{4}=2(0.5)^{4}=0.125
# We say “Y sub 4 equals 2 times 0.5 to the power 4. That equals 0.125.”
def example_02():
    """Graph y = 2 × 0.5^t from t = 0 through 4."""
    a, r = 2, 0.5
    result = [a*r**t for t in range(5)]
    return result


# %% 48.03  Tripling
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{3}=3(3)^{3}=81
# We say “Y sub 3 equals 3 times 3 to the power 3. That equals 81.”
def example_03():
    """Graph y = 3 × 3^t from t = 0 through 3."""
    a, r = 3, 3
    result = [a*r**t for t in range(4)]
    return result


# %% 48.04  A constant multiplier of one
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{4}=5(1)^{4}=5
# We say “Y sub 4 equals 5 times 1 to the power 4. That equals 5.”
def example_04():
    """Graph y = 5 × 1^t from t = 0 through 4."""
    a, r = 5, 1
    result = [a*r**t for t in range(5)]
    return result


# %% 48.05  Ten percent growth
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{5}=1(1.1)^{5}=1.61051
# We say “Y sub 5 equals 1 times 1.1 to the power 5. That equals 1.61051.”
def example_05():
    """Graph y = 1 × 1.1^t from t = 0 through 5."""
    a, r = 1, 1.1
    result = [a*r**t for t in range(6)]
    return result


# %% 48.06  Negative starting value
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{3}=-2(2)^{3}=-16
# We say “Y sub 3 equals negative 2 times 2 to the power 3. That equals negative 16.”
def example_06():
    """Graph y = -2 × 2^t from t = 0 through 3."""
    a, r = -2, 2
    result = [a*r**t for t in range(4)]
    return result


# %% 48.07  A negative value approaching zero
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{3}=-4(0.5)^{3}=-0.5
# We say “Y sub 3 equals negative 4 times 0.5 to the power 3. That equals negative 0.5.”
def example_07():
    """Graph y = -4 × 0.5^t from t = 0 through 3."""
    a, r = -4, 0.5
    result = [a*r**t for t in range(4)]
    return result


# %% 48.08  A fractional starting point
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{4}=0.25(2)^{4}=4
# We say “Y sub 4 equals 0.25 times 2 to the power 4. That equals 4.”
def example_08():
    """Graph y = 0.25 × 2^t from t = 0 through 4."""
    a, r = 0.25, 2
    result = [a*r**t for t in range(5)]
    return result


# %% 48.09  One third at a time
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{3}=9(1/3)^{3}\approx 0.333333
# We say “Y sub 3 equals 9 times one third to the power 3. That is about 0.333333.”
def example_09():
    """Graph y = 9 × (1/3)^t from t = 0 through 3."""
    a, r = 9, 1/3
    result = [a*r**t for t in range(4)]
    return result


# %% 48.10  Fifty percent growth
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{4}=4(1.5)^{4}=20.25
# We say “Y sub 4 equals 4 times 1.5 to the power 4. That equals 20.25.”
def example_10():
    """Graph y = 4 × 1.5^t from t = 0 through 4."""
    a, r = 4, 1.5
    result = [a*r**t for t in range(5)]
    return result


# %% 48.11  Replicated files
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{4}=20(2)^{4}=320
# We say “Y sub 4 equals 20 times 2 to the power 4. That equals 320.”
def example_11():
    """Twenty files double in count at each round. Graph y = 20 × 2^t from t = 0 through 4."""
    a, r = 20, 2
    result = [a*r**t for t in range(5)]
    return result


# %% 48.12  Equipment value
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{3}=500(0.9)^{3}=364.5
# We say “Y sub 3 equals 500 times 0.9 to the power 3. That equals 364.5.”
def example_12():
    """An item starts at $500 and retains 90% each year. Graph y = 500 × 0.9^t from t = 0 through 3."""
    a, r = 500, 0.9
    result = [a*r**t for t in range(4)]
    return result


# %% 48.13  Production index
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{4}=100(1.05)^{4}\approx 121.551
# We say “Y sub 4 equals 100 times 1.05 to the power 4. That is about 121.551.”
def example_13():
    """An index begins at 100 and grows by 5% per year. Graph y = 100 × 1.05^t from t = 0 through 4."""
    a, r = 100, 1.05
    result = [a*r**t for t in range(5)]
    return result


# %% 48.14  Layer transmission
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{3}=80(0.5)^{3}=10
# We say “Y sub 3 equals 80 times 0.5 to the power 3. That equals 10.”
def example_14():
    """Light starts at 80% of reference intensity. Each layer passes half. Graph y = 80 × 0.5^t from t = 0 through 3."""
    a, r = 80, 0.5
    result = [a*r**t for t in range(4)]
    return result


# %% 48.15  Expanding tasks
# General notation  y_t=A\,r^t
# We say “Y sub t equals the starting amount A times r raised to t.”
# This example      y_{3}=4(3)^{3}=108
# We say “Y sub 3 equals 4 times 3 to the power 3. That equals 108.”
def example_15():
    """Four tasks each generate three tasks at the next stage. Graph y = 4 × 3^t from t = 0 through 3."""
    a, r = 4, 3
    result = [a*r**t for t in range(4)]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Doubling',
     'question': 'Graph y = 1 × 2^t from t = 0 through 3.',
     'notation': r"y_t=A\,r^t",
     'substitution': r"y_{3}=1(2)^{3}=8",
     'reading': 'Y equals 1 times 2 raised to the power t.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. Begin at time zero. A '
               'nonzero base to power zero is one, so y starts at 1.',
               'Multiply the previous output by 2 for each step. The first two updates give 2 and '
               '4. The magnitude grows.',
               'Use equal horizontal intervals. Plot the ordered heights [1, 2, 4, 8] above the '
               'integers from zero to 3.',
               'The rule accepts real inputs because the base is positive. Sample between the '
               'integers to show the continuous curve.'],
     'answer': 'At step 3, the value is approximately 8.',
     'check': 'Divide the last output by the preceding one. 8 / 4 is approximately 2. Use '
              'unrounded numbers for this check.'},
 2: {'title': 'Halving',
     'question': 'Graph y = 2 × 0.5^t from t = 0 through 4.',
     'notation': r"y_t=A\,r^t",
     'substitution': r"y_{4}=2(0.5)^{4}=0.125",
     'reading': 'Y equals 2 times 0.5 raised to the power t.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. Begin at time zero. A '
               'nonzero base to power zero is one, so y starts at 2.',
               'Multiply the previous output by 0.5 for each step. The first two updates give 1 '
               'and 0.5. The magnitude shrinks.',
               'Use equal horizontal intervals. Plot the ordered heights [2, 1, 0.5, 0.25, 0.125] '
               'above the integers from zero to 4.',
               'The rule accepts real inputs because the base is positive. Sample between the '
               'integers to show the continuous curve.'],
     'answer': 'At step 4, the value is approximately 0.125.',
     'check': 'Divide the last output by the preceding one. 0.125 / 0.25 is approximately 0.5. Use '
              'unrounded numbers for this check.'},
 3: {'title': 'Tripling',
     'question': 'Graph y = 3 × 3^t from t = 0 through 3.',
     'notation': r"y_t=A\,r^t",
     'substitution': r"y_{3}=3(3)^{3}=81",
     'reading': 'Y equals 3 times 3 raised to the power t.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. Begin at time zero. A '
               'nonzero base to power zero is one, so y starts at 3.',
               'Multiply the previous output by 3 for each step. The first two updates give 9 and '
               '27. The magnitude grows.',
               'Use equal horizontal intervals. Plot the ordered heights [3, 9, 27, 81] above the '
               'integers from zero to 3.',
               'The rule accepts real inputs because the base is positive. Sample between the '
               'integers to show the continuous curve.'],
     'answer': 'At step 3, the value is approximately 81.',
     'check': 'Divide the last output by the preceding one. 81 / 27 is approximately 3. Use '
              'unrounded numbers for this check.'},
 4: {'title': 'A constant multiplier of one',
     'question': 'Graph y = 5 × 1^t from t = 0 through 4.',
     'notation': r"y_t=A\,r^t",
     'substitution': r"y_{4}=5(1)^{4}=5",
     'reading': 'Y equals 5 times 1 raised to the power t.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. Begin at time zero. A '
               'nonzero base to power zero is one, so y starts at 5.',
               'Multiply the previous output by 1 for each step. The first two updates give 5 and '
               '5. The magnitude stays fixed.',
               'Use equal horizontal intervals. Plot the ordered heights [5, 5, 5, 5, 5] above the '
               'integers from zero to 4.',
               'The rule accepts real inputs because the base is positive. Sample between the '
               'integers to show the continuous curve.'],
     'answer': 'At step 4, the value is approximately 5.',
     'check': 'Divide the last output by the preceding one. 5 / 5 is approximately 1. Use '
              'unrounded numbers for this check.'},
 5: {'title': 'Ten percent growth',
     'question': 'Graph y = 1 × 1.1^t from t = 0 through 5.',
     'notation': r"y_t=A\,r^t",
     'substitution': r"y_{5}=1(1.1)^{5}=1.61051",
     'reading': 'Y equals 1 times 1.1 raised to the power t.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. Begin at time zero. A '
               'nonzero base to power zero is one, so y starts at 1.',
               'Multiply the previous output by 1.1 for each step. The first two updates give 1.1 '
               'and 1.21. The magnitude grows.',
               'Use equal horizontal intervals. Plot the ordered heights [1, 1.1, 1.21, 1.331, '
               '1.4641, 1.61051] above the integers from zero to 5.',
               'The rule accepts real inputs because the base is positive. Sample between the '
               'integers to show the continuous curve.'],
     'answer': 'At step 5, the value is approximately 1.61051.',
     'check': 'Divide the last output by the preceding one. 1.61051 / 1.4641 is approximately 1.1. '
              'Use unrounded numbers for this check.'},
 6: {'title': 'Negative starting value',
     'question': 'Graph y = -2 × 2^t from t = 0 through 3.',
     'notation': r"y_t=A\,r^t",
     'substitution': r"y_{3}=-2(2)^{3}=-16",
     'reading': 'Y equals -2 times 2 raised to the power t.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. Begin at time zero. A '
               'nonzero base to power zero is one, so y starts at -2.',
               'Multiply the previous output by 2 for each step. The first two updates give -4 and '
               '-8. The magnitude grows.',
               'Use equal horizontal intervals. Plot the ordered heights [-2, -4, -8, -16] above '
               'the integers from zero to 3.',
               'The rule accepts real inputs because the base is positive. Sample between the '
               'integers to show the continuous curve.'],
     'answer': 'At step 3, the value is approximately -16.',
     'check': 'Divide the last output by the preceding one. -16 / (-8) is approximately 2. Use '
              'unrounded numbers for this check.'},
 7: {'title': 'A negative value approaching zero',
     'question': 'Graph y = -4 × 0.5^t from t = 0 through 3.',
     'notation': r"y_t=A\,r^t",
     'substitution': r"y_{3}=-4(0.5)^{3}=-0.5",
     'reading': 'Y equals -4 times 0.5 raised to the power t.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. Begin at time zero. A '
               'nonzero base to power zero is one, so y starts at -4.',
               'Multiply the previous output by 0.5 for each step. The first two updates give -2 '
               'and -1. The magnitude shrinks.',
               'Use equal horizontal intervals. Plot the ordered heights [-4, -2, -1, -0.5] above '
               'the integers from zero to 3.',
               'The rule accepts real inputs because the base is positive. Sample between the '
               'integers to show the continuous curve.'],
     'answer': 'At step 3, the value is approximately -0.5.',
     'check': 'Divide the last output by the preceding one. -0.5 / (-1) is approximately 0.5. Use '
              'unrounded numbers for this check.'},
 8: {'title': 'A fractional starting point',
     'question': 'Graph y = 0.25 × 2^t from t = 0 through 4.',
     'notation': r"y_t=A\,r^t",
     'substitution': r"y_{4}=0.25(2)^{4}=4",
     'reading': 'Y equals 0.25 times 2 raised to the power t.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. Begin at time zero. A '
               'nonzero base to power zero is one, so y starts at 0.25.',
               'Multiply the previous output by 2 for each step. The first two updates give 0.5 '
               'and 1. The magnitude grows.',
               'Use equal horizontal intervals. Plot the ordered heights [0.25, 0.5, 1, 2, 4] '
               'above the integers from zero to 4.',
               'The rule accepts real inputs because the base is positive. Sample between the '
               'integers to show the continuous curve.'],
     'answer': 'At step 4, the value is approximately 4.',
     'check': 'Divide the last output by the preceding one. 4 / 2 is approximately 2. Use '
              'unrounded numbers for this check.'},
 9: {'title': 'One third at a time',
     'question': 'Graph y = 9 × (1/3)^t from t = 0 through 3.',
     'notation': r"y_t=A\,r^t",
     'substitution': r"y_{3}=9(1/3)^{3}\approx 0.333333",
     'reading': 'Y equals 9 times one third raised to the power t.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. Begin at time zero. A '
               'nonzero base to power zero is one, so y starts at 9.',
               'Multiply the previous output by 1/3 for each step. The first two updates give '
               '3 and 1. The magnitude shrinks.',
               'Use equal horizontal intervals. Plot the ordered heights [9, 3, 1, 0.333333] above '
               'the integers from zero to 3.',
               'The rule accepts real inputs because the base is positive. Sample between the '
               'integers to show the continuous curve.'],
     'answer': 'At step 3, the value is approximately 0.333333.',
     'check': 'Divide the last output by the preceding one. 0.333333 / 1 is approximately '
              '0.333333. Use unrounded numbers for this check.'},
 10: {'title': 'Fifty percent growth',
      'question': 'Graph y = 4 × 1.5^t from t = 0 through 4.',
      'notation': r"y_t=A\,r^t",
      'substitution': r"y_{4}=4(1.5)^{4}=20.25",
      'reading': 'Y equals 4 times 1.5 raised to the power t.',
      'steps': ['Put t on the horizontal axis and y on the vertical axis. Begin at time zero. A '
                'nonzero base to power zero is one, so y starts at 4.',
                'Multiply the previous output by 1.5 for each step. The first two updates give 6 '
                'and 9. The magnitude grows.',
                'Use equal horizontal intervals. Plot the ordered heights [4, 6, 9, 13.5, 20.25] '
                'above the integers from zero to 4.',
                'The rule accepts real inputs because the base is positive. Sample between the '
                'integers to show the continuous curve.'],
      'answer': 'At step 4, the value is approximately 20.25.',
      'check': 'Divide the last output by the preceding one. 20.25 / 13.5 is approximately 1.5. '
               'Use unrounded numbers for this check.'},
 11: {'title': 'Replicated files',
      'question': 'Twenty files double in count at each round. Graph y = 20 × 2^t from t = 0 '
                  'through 4.',
      'notation': r"y_t=A\,r^t",
      'substitution': r"y_{4}=20(2)^{4}=320",
      'reading': 'Y equals 20 times 2 raised to the power t.',
      'steps': ['Put round on the horizontal axis and copies on the vertical axis. Begin at time '
                'zero. A nonzero base to power zero is one, so y starts at 20.',
                'Multiply the previous output by 2 for each step. The first two updates give 40 '
                'and 80. The magnitude grows.',
                'Use equal horizontal intervals. Plot the ordered heights [20, 40, 80, 160, 320] '
                'above the integers from zero to 4.',
                'Use separate stems. This model gives values at whole steps. The stem height '
                'represents the total at that step.'],
      'answer': 'At step 4, the value is approximately 320 copies.',
      'check': 'Divide the last output by the preceding one. 320 / 160 is approximately 2. Use '
               'unrounded numbers for this check.'},
 12: {'title': 'Equipment value',
      'question': 'An item starts at $500 and retains 90% each year. Graph y = 500 × 0.9^t from t '
                  '= 0 through 3.',
      'notation': r"y_t=A\,r^t",
      'substitution': r"y_{3}=500(0.9)^{3}=364.5",
      'reading': 'Y equals 500 times 0.9 raised to the power t.',
      'steps': ['Put year on the horizontal axis and value ($) on the vertical axis. Begin at time '
                'zero. A nonzero base to power zero is one, so y starts at 500.',
                'Multiply the previous output by 0.9 for each step. The first two updates give 450 '
                'and 405. The magnitude shrinks.',
                'Use equal horizontal intervals. Plot the ordered heights [500, 450, 405, 364.5] '
                'above the integers from zero to 3.',
                'Use separate stems. This model gives values at whole steps. The stem height '
                'represents the total at that step.'],
      'answer': 'At step 3, the value is approximately 364.5 dollars.',
      'check': 'Divide the last output by the preceding one. 364.5 / 405 is approximately 0.9. Use '
               'unrounded numbers for this check.'},
 13: {'title': 'Production index',
      'question': 'An index begins at 100 and grows by 5% per year. Graph y = 100 × 1.05^t from t '
                  '= 0 through 4.',
      'notation': r"y_t=A\,r^t",
      'substitution': r"y_{4}=100(1.05)^{4}\approx 121.551",
      'reading': 'Y equals 100 times 1.05 raised to the power t.',
      'steps': ['Put year on the horizontal axis and index on the vertical axis. Begin at time '
                'zero. A nonzero base to power zero is one, so y starts at 100.',
                'Multiply the previous output by 1.05 for each step. The first two updates give '
                '105 and 110.25. The magnitude grows.',
                'Use equal horizontal intervals. Plot the ordered heights [100, 105, 110.25, '
                '115.763, 121.551] above the integers from zero to 4.',
                'Use separate stems. This model gives values at whole steps. The stem height '
                'represents the total at that step.'],
      'answer': 'At step 4, the value is approximately 121.551 index points.',
      'check': 'Divide the last output by the preceding one. 121.551 / 115.763 is approximately '
               '1.05. Use unrounded numbers for this check.'},
 14: {'title': 'Layer transmission',
      'question': 'Light starts at 80% of reference intensity. Each layer passes half. Graph y = '
                  '80 × 0.5^t from t = 0 through 3.',
      'notation': r"y_t=A\,r^t",
      'substitution': r"y_{3}=80(0.5)^{3}=10",
      'reading': 'Y equals 80 times 0.5 raised to the power t.',
      'steps': ['Put layer on the horizontal axis and light (%) on the vertical axis. Begin at '
                'time zero. A nonzero base to power zero is one, so y starts at 80.',
                'Multiply the previous output by 0.5 for each step. The first two updates give 40 '
                'and 20. The magnitude shrinks.',
                'Use equal horizontal intervals. Plot the ordered heights [80, 40, 20, 10] above '
                'the integers from zero to 3.',
                'Use separate stems. This model gives values at whole steps. The stem height '
                'represents the total at that step.'],
      'answer': 'At step 3, the value is approximately 10 percent of reference intensity.',
      'check': 'Divide the last output by the preceding one. 10 / 20 is approximately 0.5. Use '
               'unrounded numbers for this check.'},
 15: {'title': 'Expanding tasks',
      'question': 'Four tasks each generate three tasks at the next stage. Graph y = 4 × 3^t from '
                  't = 0 through 3.',
      'notation': r"y_t=A\,r^t",
      'substitution': r"y_{3}=4(3)^{3}=108",
      'reading': 'Y equals 4 times 3 raised to the power t.',
      'steps': ['Put stage on the horizontal axis and tasks on the vertical axis. Begin at time '
                'zero. A nonzero base to power zero is one, so y starts at 4.',
                'Multiply the previous output by 3 for each step. The first two updates give 12 '
                'and 36. The magnitude grows.',
                'Use equal horizontal intervals. Plot the ordered heights [4, 12, 36, 108] above '
                'the integers from zero to 3.',
                'Use separate stems. This model gives values at whole steps. The stem height '
                'represents the total at that step.'],
      'answer': 'At step 3, the value is approximately 108 tasks.',
      'check': 'Divide the last output by the preceding one. 108 / 36 is approximately 3. Use '
               'unrounded numbers for this check.'}}
