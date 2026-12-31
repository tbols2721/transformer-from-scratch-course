"""06   Exponential and logarithm

General notation
We say “The number e raised to x equals y if and only if the natural log of y equals x.”

This example
We say “y is e to the power negative 2, about 0.135335. The natural log of e to the power negative 2 is negative 2.”

OpenStax, Algebra and Trigonometry 2e, §6.3  Logarithmic functions
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-3-logarithmic-functions"

CARD_NOTATION = (
    r"e^x=y\quad\Longleftrightarrow\quad \ln y=x",
    r"y=e^{-2}\approx 0.135335,\quad \ln(e^{-2})=-2",
)


# %% 06.01  Undo a cube
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      2^x=8\quad\Longrightarrow\quad x=\log_{2}(8)=3
# We say “2 to the power x equals 8. The logarithm of 8 to base 2 equals 3.”
def example_01():
    """Find the exponent that takes base 2 to 8."""
    import math
    base, target = 2, 8
    result = math.log(target) / math.log(base)
    return result


# %% 06.02  Count powers of ten
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      10^x=100\quad\Longrightarrow\quad x=\log_{10}(100)=2
# We say “10 to the power x equals 100. The logarithm of 100 to base 10 equals 2.”
def example_02():
    """Find the exponent that takes base 10 to 100."""
    import math
    base, target = 10, 100
    result = math.log(target) / math.log(base)
    return result


# %% 06.03  Logarithm of one
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      3^x=1\quad\Longrightarrow\quad x=\log_{3}(1)=0
# We say “3 to the power x equals 1. The logarithm of 1 to base 3 equals 0.”
def example_03():
    """Find the exponent that takes base 3 to 1."""
    import math
    base, target = 3, 1
    result = math.log(target) / math.log(base)
    return result


# %% 06.04  A negative exponent
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      2^x=0.25\quad\Longrightarrow\quad x=\log_{2}(0.25)=-2
# We say “2 to the power x equals 0.25. The logarithm of 0.25 to base 2 equals negative 2.”
def example_04():
    """Find the exponent that takes base 2 to 0.25."""
    import math
    base, target = 2, 0.25
    result = math.log(target) / math.log(base)
    return result


# %% 06.05  Natural logarithm
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      e^x=e^2\quad\Longrightarrow\quad x=\log_{e}(e^2)=2
# We say “e to the power x equals e squared. The logarithm of e squared to base e equals 2.”
def example_05():
    """Find the exponent that takes base e to 7.38906."""
    import math
    base, target = 2.718281828459045, 7.3890560989306495
    result = math.log(target) / math.log(base)
    return result


# %% 06.06  A hundredth
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      10^x=0.01\quad\Longrightarrow\quad x=\log_{10}(0.01)=-2
# We say “10 to the power x equals 0.01. The logarithm of 0.01 to base 10 equals negative
# 2.”
def example_06():
    """Find the exponent that takes base 10 to 0.01."""
    import math
    base, target = 10, 0.01
    result = math.log(target) / math.log(base)
    return result


# %% 06.07  Base below one
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      0.5^x=8\quad\Longrightarrow\quad x=\log_{0.5}(8)=-3
# We say “0.5 to the power x equals 8. The logarithm of 8 to base 0.5 equals negative 3.”
def example_07():
    """Find the exponent that takes base 0.5 to 8."""
    import math
    base, target = 0.5, 8
    result = math.log(target) / math.log(base)
    return result


# %% 06.08  A fractional exponent
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      4^x=2\quad\Longrightarrow\quad x=\log_{4}(2)=0.5
# We say “4 to the power x equals 2. The logarithm of 2 to base 4 equals 0.5.”
def example_08():
    """Find the exponent that takes base 4 to 2."""
    import math
    base, target = 4, 2
    result = math.log(target) / math.log(base)
    return result


# %% 06.09  Natural log below zero
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      e^x=0.5\quad\Longrightarrow\quad x=\log_{e}(0.5)\approx -0.693147
# We say “e to the power x equals 0.5. The logarithm of 0.5 to base e is about negative
# 0.693147.”
def example_09():
    """Find the exponent that takes base e to 0.5."""
    import math
    base, target = 2.718281828459045, 0.5
    result = math.log(target) / math.log(base)
    return result


# %% 06.10  Three factors of five
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      5^x=125\quad\Longrightarrow\quad x=\log_{5}(125)=3
# We say “5 to the power x equals 125. The logarithm of 125 to base 5 equals 3.”
def example_10():
    """Find the exponent that takes base 5 to 125."""
    import math
    base, target = 5, 125
    result = math.log(target) / math.log(base)
    return result


# %% 06.11  Binary address width
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      2^x=1024\quad\Longrightarrow\quad x=\log_{2}(1024)=10
# We say “2 to the power x equals 1024. The logarithm of 1024 to base 2 equals 10.”
def example_11():
    """Each bit doubles the number of available labels. Find the width for 1,024 labels. Find the exponent that takes base 2 to 1024."""
    import math
    base, target = 2, 1024
    result = math.log(target) / math.log(base)
    return result


# %% 06.12  Decimal scale
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      10^x=1000\quad\Longrightarrow\quad x=\log_{10}(1000)=3
# We say “10 to the power x equals 1000. The logarithm of 1000 to base 10 equals 3.”
def example_12():
    """An instrument spans a ratio of 1,000. Count its factors of ten. Find the exponent that takes base 10 to 1000."""
    import math
    base, target = 10, 1000
    result = math.log(target) / math.log(base)
    return result


# %% 06.13  Doubling a collection
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      2^x=16\quad\Longrightarrow\quad x=\log_{2}(16)=4
# We say “2 to the power x equals 16. The logarithm of 16 to base 2 equals 4.”
def example_13():
    """A collection grows from 12 to 192 items by doubling. The ratio is 192 / 12 = 16. Find the exponent that takes base 2 to 16."""
    import math
    base, target = 2, 16
    result = math.log(target) / math.log(base)
    return result


# %% 06.14  Growth periods
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      1.1^x=1.21\quad\Longrightarrow\quad x=\log_{1.1}(1.21)=2
# We say “1.1 to the power x equals 1.21. The logarithm of 1.21 to base 1.1 equals 2.”
def example_14():
    """A system grows by 10% each period. Count the periods needed for a factor of 1.21. Find the exponent that takes base 1.1 to 1.21."""
    import math
    base, target = 1.1, 1.21
    result = math.log(target) / math.log(base)
    return result


# %% 06.15  Layered filters
# General notation  a^x=b\quad\Longleftrightarrow\quad x=\log_a b
# We say “a to the power x equals b if and only if x is the logarithm of b to base a.”
# This example      0.5^x=0.125\quad\Longrightarrow\quad x=\log_{0.5}(0.125)=3
# We say “0.5 to the power x equals 0.125. The logarithm of 0.125 to base 0.5 equals 3.”
def example_15():
    """Each layer transmits half the incoming light. Find the count for one eighth of the input. Find the exponent that takes base 0.5 to 0.125."""
    import math
    base, target = 0.5, 0.125
    result = math.log(target) / math.log(base)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Undo a cube',
     'question': 'Find the exponent that takes base 2 to 8.',
     'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
     'substitution': r"2^x=8\quad\Longrightarrow\quad x=\log_{2}(8)=3",
     'reading': 'The logarithm of 8 to base 2 is the exponent we seek.',
     'steps': ['Write the question as 2 raised to x equals 8. The base is positive and differs '
               'from 1. The target is positive.',
               'Take natural logs on both sides. The power rule gives x × ln(2) = ln(8).',
               'Evaluate the two logs separately. The target gives 2.07944. The base gives '
               '0.693147.',
               'Divide by the nonzero base logarithm. The ratio 2.07944 / 0.693147 is '
               'approximately 3.',
               'Follow the horizontal guide at height 8 to the exponential curve. Project the '
               'crossing onto the exponent axis. That coordinate is about 3.'],
     'answer': 'The exponent is approximately 3.',
     'check': 'Raise 2 to this exponent. The result returns to 8. Full precision is used before '
              'display.'},
 2: {'title': 'Count powers of ten',
     'question': 'Find the exponent that takes base 10 to 100.',
     'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
     'substitution': r"10^x=100\quad\Longrightarrow\quad x=\log_{10}(100)=2",
     'reading': 'The logarithm of 100 to base 10 is the exponent we seek.',
     'steps': ['Write the question as 10 raised to x equals 100. The base is positive and differs '
               'from 1. The target is positive.',
               'Take natural logs on both sides. The power rule gives x × ln(10) = ln(100).',
               'Evaluate the two logs separately. The target gives 4.60517. The base gives '
               '2.30259.',
               'Divide by the nonzero base logarithm. The ratio 4.60517 / 2.30259 is approximately '
               '2.',
               'Follow the horizontal guide at height 100 to the exponential curve. Project the '
               'crossing onto the exponent axis. That coordinate is about 2.'],
     'answer': 'The exponent is approximately 2.',
     'check': 'Raise 10 to this exponent. The result returns to 100. Full precision is used before '
              'display.'},
 3: {'title': 'Logarithm of one',
     'question': 'Find the exponent that takes base 3 to 1.',
     'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
     'substitution': r"3^x=1\quad\Longrightarrow\quad x=\log_{3}(1)=0",
     'reading': 'The logarithm of 1 to base 3 is the exponent we seek.',
     'steps': ['Write the question as 3 raised to x equals 1. The base is positive and differs '
               'from 1. The target is positive.',
               'Take natural logs on both sides. The power rule gives x × ln(3) = ln(1).',
               'Evaluate the two logs separately. The target gives 0. The base gives 1.09861.',
               'Divide by the nonzero base logarithm. The ratio 0 / 1.09861 is approximately 0.',
               'Follow the horizontal guide at height 1 to the exponential curve. Project the '
               'crossing onto the exponent axis. That coordinate is about 0.'],
     'answer': 'The exponent is approximately 0.',
     'check': 'Raise 3 to this exponent. The result returns to 1. Full precision is used before '
              'display.'},
 4: {'title': 'A negative exponent',
     'question': 'Find the exponent that takes base 2 to 0.25.',
     'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
     'substitution': r"2^x=0.25\quad\Longrightarrow\quad x=\log_{2}(0.25)=-2",
     'reading': 'The logarithm of 0.25 to base 2 is the exponent we seek.',
     'steps': ['Write the question as 2 raised to x equals 0.25. The base is positive and differs '
               'from 1. The target is positive.',
               'Take natural logs on both sides. The power rule gives x × ln(2) = ln(0.25).',
               'Evaluate the two logs separately. The target gives -1.38629. The base gives '
               '0.693147.',
               'Divide by the nonzero base logarithm. The ratio -1.38629 / 0.693147 is '
               'approximately -2.',
               'Follow the horizontal guide at height 0.25 to the exponential curve. Project the '
               'crossing onto the exponent axis. That coordinate is about -2.'],
     'answer': 'The exponent is approximately -2.',
     'check': 'Raise 2 to this exponent. The result returns to 0.25. Full precision is used before '
              'display.'},
 5: {'title': 'Natural logarithm',
     'question': 'Find the exponent that takes base e to 7.38906.',
     'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
     'substitution': r"e^x=e^2\quad\Longrightarrow\quad x=\log_{e}(e^2)=2",
     'reading': 'The logarithm of 7.38906 to base e is the exponent we seek.',
     'steps': ['Write the question as e raised to x equals 7.38906. The base is positive and '
               'differs from 1. The target is positive.',
               'Take natural logs on both sides. The power rule gives x × ln(e) = ln(7.38906).',
               'Evaluate the two logs separately. The target gives 2. The base gives 1.',
               'Divide by the nonzero base logarithm. The ratio 2 / 1 is approximately 2.',
               'Follow the horizontal guide at height 7.38906 to the exponential curve. Project '
               'the crossing onto the exponent axis. That coordinate is about 2.'],
     'answer': 'The exponent is approximately 2.',
     'check': 'Raise e to this exponent. The result returns to 7.38906. Full precision is used '
              'before display.'},
 6: {'title': 'A hundredth',
     'question': 'Find the exponent that takes base 10 to 0.01.',
     'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
     'substitution': r"10^x=0.01\quad\Longrightarrow\quad x=\log_{10}(0.01)=-2",
     'reading': 'The logarithm of 0.01 to base 10 is the exponent we seek.',
     'steps': ['Write the question as 10 raised to x equals 0.01. The base is positive and differs '
               'from 1. The target is positive.',
               'Take natural logs on both sides. The power rule gives x × ln(10) = ln(0.01).',
               'Evaluate the two logs separately. The target gives -4.60517. The base gives '
               '2.30259.',
               'Divide by the nonzero base logarithm. The ratio -4.60517 / 2.30259 is '
               'approximately -2.',
               'Follow the horizontal guide at height 0.01 to the exponential curve. Project the '
               'crossing onto the exponent axis. That coordinate is about -2.'],
     'answer': 'The exponent is approximately -2.',
     'check': 'Raise 10 to this exponent. The result returns to 0.01. Full precision is used '
              'before display.'},
 7: {'title': 'Base below one',
     'question': 'Find the exponent that takes base 0.5 to 8.',
     'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
     'substitution': r"0.5^x=8\quad\Longrightarrow\quad x=\log_{0.5}(8)=-3",
     'reading': 'The logarithm of 8 to base 0.5 is the exponent we seek.',
     'steps': ['Write the question as 0.5 raised to x equals 8. The base is positive and differs '
               'from 1. The target is positive.',
               'Take natural logs on both sides. The power rule gives x × ln(0.5) = ln(8).',
               'Evaluate the two logs separately. The target gives 2.07944. The base gives '
               '-0.693147.',
               'Divide by the nonzero base logarithm. The ratio 2.07944 / (-0.693147) is '
               'approximately -3.',
               'Follow the horizontal guide at height 8 to the exponential curve. Project the '
               'crossing onto the exponent axis. That coordinate is about -3.'],
     'answer': 'The exponent is approximately -3.',
     'check': 'Raise 0.5 to this exponent. The result returns to 8. Full precision is used before '
              'display.'},
 8: {'title': 'A fractional exponent',
     'question': 'Find the exponent that takes base 4 to 2.',
     'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
     'substitution': r"4^x=2\quad\Longrightarrow\quad x=\log_{4}(2)=0.5",
     'reading': 'The logarithm of 2 to base 4 is the exponent we seek.',
     'steps': ['Write the question as 4 raised to x equals 2. The base is positive and differs '
               'from 1. The target is positive.',
               'Take natural logs on both sides. The power rule gives x × ln(4) = ln(2).',
               'Evaluate the two logs separately. The target gives 0.693147. The base gives '
               '1.38629.',
               'Divide by the nonzero base logarithm. The ratio 0.693147 / 1.38629 is '
               'approximately 0.5.',
               'Follow the horizontal guide at height 2 to the exponential curve. Project the '
               'crossing onto the exponent axis. That coordinate is about 0.5.'],
     'answer': 'The exponent is approximately 0.5.',
     'check': 'Raise 4 to this exponent. The result returns to 2. Full precision is used before '
              'display.'},
 9: {'title': 'Natural log below zero',
     'question': 'Find the exponent that takes base e to 0.5.',
     'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
     'substitution': r"e^x=0.5\quad\Longrightarrow\quad x=\log_{e}(0.5)\approx -0.693147",
     'reading': 'The logarithm of 0.5 to base e is the exponent we seek.',
     'steps': ['Write the question as e raised to x equals 0.5. The base is positive and differs '
               'from 1. The target is positive.',
               'Take natural logs on both sides. The power rule gives x × ln(e) = ln(0.5).',
               'Evaluate the two logs separately. The target gives -0.693147. The base gives 1.',
               'Divide by the nonzero base logarithm. The ratio -0.693147 / 1 is approximately '
               '-0.693147.',
               'Follow the horizontal guide at height 0.5 to the exponential curve. Project the '
               'crossing onto the exponent axis. That coordinate is about -0.693147.'],
     'answer': 'The exponent is approximately -0.693147.',
     'check': 'Raise e to this exponent. The result returns to 0.5. Full precision is used before '
              'display.'},
 10: {'title': 'Three factors of five',
      'question': 'Find the exponent that takes base 5 to 125.',
      'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
      'substitution': r"5^x=125\quad\Longrightarrow\quad x=\log_{5}(125)=3",
      'reading': 'The logarithm of 125 to base 5 is the exponent we seek.',
      'steps': ['Write the question as 5 raised to x equals 125. The base is positive and differs '
                'from 1. The target is positive.',
                'Take natural logs on both sides. The power rule gives x × ln(5) = ln(125).',
                'Evaluate the two logs separately. The target gives 4.82831. The base gives '
                '1.60944.',
                'Divide by the nonzero base logarithm. The ratio 4.82831 / 1.60944 is '
                'approximately 3.',
                'Follow the horizontal guide at height 125 to the exponential curve. Project the '
                'crossing onto the exponent axis. That coordinate is about 3.'],
      'answer': 'The exponent is approximately 3.',
      'check': 'Raise 5 to this exponent. The result returns to 125. Full precision is used before '
               'display.'},
 11: {'title': 'Binary address width',
      'question': 'Each bit doubles the number of available labels. Find the width for 1,024 '
                  'labels. Find the exponent that takes base 2 to 1024.',
      'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
      'substitution': r"2^x=1024\quad\Longrightarrow\quad x=\log_{2}(1024)=10",
      'reading': 'The logarithm of 1024 to base 2 is the exponent we seek.',
      'steps': ['Write the question as 2 raised to x equals 1024. The base is positive and differs '
                'from 1. The target is positive.',
                'Take natural logs on both sides. The power rule gives x × ln(2) = ln(1024).',
                'Evaluate the two logs separately. The target gives 6.93147. The base gives '
                '0.693147.',
                'Divide by the nonzero base logarithm. The ratio 6.93147 / 0.693147 is '
                'approximately 10.',
                'Follow the horizontal guide at height 1024 to the exponential curve. Project the '
                'crossing onto the exponent axis. That coordinate is about 10.'],
      'answer': 'The exponent is approximately 10 bits.',
      'check': 'Raise 2 to this exponent. The result returns to 1024. Full precision is used '
               'before display.'},
 12: {'title': 'Decimal scale',
      'question': 'An instrument spans a ratio of 1,000. Count its factors of ten. Find the '
                  'exponent that takes base 10 to 1000.',
      'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
      'substitution': r"10^x=1000\quad\Longrightarrow\quad x=\log_{10}(1000)=3",
      'reading': 'The logarithm of 1000 to base 10 is the exponent we seek.',
      'steps': ['Write the question as 10 raised to x equals 1000. The base is positive and '
                'differs from 1. The target is positive.',
                'Take natural logs on both sides. The power rule gives x × ln(10) = ln(1000).',
                'Evaluate the two logs separately. The target gives 6.90776. The base gives '
                '2.30259.',
                'Divide by the nonzero base logarithm. The ratio 6.90776 / 2.30259 is '
                'approximately 3.',
                'Follow the horizontal guide at height 1000 to the exponential curve. Project the '
                'crossing onto the exponent axis. That coordinate is about 3.'],
      'answer': 'The exponent is approximately 3 decades.',
      'check': 'Raise 10 to this exponent. The result returns to 1000. Full precision is used '
               'before display.'},
 13: {'title': 'Doubling a collection',
      'question': 'A collection grows from 12 to 192 items by doubling. The ratio is 192 / 12 = '
                  '16. Find the exponent that takes base 2 to 16.',
      'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
      'substitution': r"2^x=16\quad\Longrightarrow\quad x=\log_{2}(16)=4",
      'reading': 'The logarithm of 16 to base 2 is the exponent we seek.',
      'steps': ['Write the question as 2 raised to x equals 16. The base is positive and differs '
                'from 1. The target is positive.',
                'Take natural logs on both sides. The power rule gives x × ln(2) = ln(16).',
                'Evaluate the two logs separately. The target gives 2.77259. The base gives '
                '0.693147.',
                'Divide by the nonzero base logarithm. The ratio 2.77259 / 0.693147 is '
                'approximately 4.',
                'Follow the horizontal guide at height 16 to the exponential curve. Project the '
                'crossing onto the exponent axis. That coordinate is about 4.'],
      'answer': 'The exponent is approximately 4 doublings.',
      'check': 'Raise 2 to this exponent. The result returns to 16. Full precision is used before '
               'display.'},
 14: {'title': 'Growth periods',
      'question': 'A system grows by 10% each period. Count the periods needed for a factor of '
                  '1.21. Find the exponent that takes base 1.1 to 1.21.',
      'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
      'substitution': r"1.1^x=1.21\quad\Longrightarrow\quad x=\log_{1.1}(1.21)=2",
      'reading': 'The logarithm of 1.21 to base 1.1 is the exponent we seek.',
      'steps': ['Write the question as 1.1 raised to x equals 1.21. The base is positive and '
                'differs from 1. The target is positive.',
                'Take natural logs on both sides. The power rule gives x × ln(1.1) = ln(1.21).',
                'Evaluate the two logs separately. The target gives 0.19062. The base gives '
                '0.0953102.',
                'Divide by the nonzero base logarithm. The ratio 0.19062 / 0.0953102 is '
                'approximately 2.',
                'Follow the horizontal guide at height 1.21 to the exponential curve. Project the '
                'crossing onto the exponent axis. That coordinate is about 2.'],
      'answer': 'The exponent is approximately 2 periods.',
      'check': 'Raise 1.1 to this exponent. The result returns to 1.21. Full precision is used '
               'before display.'},
 15: {'title': 'Layered filters',
      'question': 'Each layer transmits half the incoming light. Find the count for one eighth of '
                  'the input. Find the exponent that takes base 0.5 to 0.125.',
      'notation': r"a^x=b\quad\Longleftrightarrow\quad x=\log_a b",
      'substitution': r"0.5^x=0.125\quad\Longrightarrow\quad x=\log_{0.5}(0.125)=3",
      'reading': 'The logarithm of 0.125 to base 0.5 is the exponent we seek.',
      'steps': ['Write the question as 0.5 raised to x equals 0.125. The base is positive and '
                'differs from 1. The target is positive.',
                'Take natural logs on both sides. The power rule gives x × ln(0.5) = ln(0.125).',
                'Evaluate the two logs separately. The target gives -2.07944. The base gives '
                '-0.693147.',
                'Divide by the nonzero base logarithm. The ratio -2.07944 / (-0.693147) is '
                'approximately 3.',
                'Follow the horizontal guide at height 0.125 to the exponential curve. Project the '
                'crossing onto the exponent axis. That coordinate is about 3.'],
      'answer': 'The exponent is approximately 3 layers.',
      'check': 'Raise 0.5 to this exponent. The result returns to 0.125. Full precision is used '
               'before display.'}}
