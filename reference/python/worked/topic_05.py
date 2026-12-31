"""05   Radical notation

General notation
We say “The nth root of x equals x raised to the power one over n.”

This example
We say “The cube root of 27 equals 27 raised to one third, which equals 3.”

OpenStax, Algebra and Trigonometry 2e, §1.3  Radicals and rational exponents
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-3-radicals-and-rational-exponents"

CARD_NOTATION = (
    r"\sqrt[n]{x}=x^{1/n}",
    r"\sqrt[3]{27}=27^{1/3}=3",
)


# %% 05.01  Positive square root
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[2]{9}=3
# We say “The square root of 9 equals 3.”
def example_01():
    """Find the real root of order 2 of 9."""
    import math
    x, k = 9, 2
    result = math.copysign(abs(x)**(1/k), x)
    return result


# %% 05.02  A perfect cube
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[3]{27}=3
# We say “The cube root of 27 equals 3.”
def example_02():
    """Find the real root of order 3 of 27."""
    import math
    x, k = 27, 3
    result = math.copysign(abs(x)**(1/k), x)
    return result


# %% 05.03  Fourth root
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[4]{16}=2
# We say “The fourth root of 16 equals 2.”
def example_03():
    """Find the real root of order 4 of 16."""
    import math
    x, k = 16, 4
    result = math.copysign(abs(x)**(1/k), x)
    return result


# %% 05.04  Root of zero
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[2]{0}=0
# We say “The square root of 0 equals 0.”
def example_04():
    """Find the real root of order 2 of 0."""
    import math
    x, k = 0, 2
    result = math.copysign(abs(x)**(1/k), x)
    return result


# %% 05.05  Seventh root of one
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[7]{1}=1
# We say “The seventh root of 1 equals 1.”
def example_05():
    """Find the real root of order 7 of 1."""
    import math
    x, k = 1, 7
    result = math.copysign(abs(x)**(1/k), x)
    return result


# %% 05.06  A fraction below one
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[2]{0.25}=0.5
# We say “The square root of 0.25 equals 0.5.”
def example_06():
    """Find the real root of order 2 of 0.25."""
    import math
    x, k = 0.25, 2
    result = math.copysign(abs(x)**(1/k), x)
    return result


# %% 05.07  A negative radicand
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[3]{-8}=-2
# We say “The cube root of negative 8 equals negative 2.”
def example_07():
    """Find the real root of order 3 of -8."""
    import math
    x, k = -8, 3
    result = math.copysign(abs(x)**(1/k), x)
    return result


# %% 05.08  An irrational length
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[2]{2}\approx 1.41421
# We say “The square root of 2 is about 1.41421.”
def example_08():
    """Find the real root of order 2 of 2."""
    import math
    x, k = 2, 2
    result = math.copysign(abs(x)**(1/k), x)
    return result


# %% 05.09  Choose the principal root
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[2]{81}=9
# We say “The square root of 81 equals 9.”
def example_09():
    """Find the real root of order 2 of 81."""
    import math
    x, k = 81, 2
    result = math.copysign(abs(x)**(1/k), x)
    return result


# %% 05.10  Fifth root
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[5]{32}=2
# We say “The fifth root of 32 equals 2.”
def example_10():
    """Find the real root of order 5 of 32."""
    import math
    x, k = 32, 5
    result = math.copysign(abs(x)**(1/k), x)
    return result


# %% 05.11  Garden fence
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[2]{144}=12
# We say “The square root of 144 equals 12.”
def example_11():
    """A square garden has area 144 m². Find one side. Find the real root of order 2 of 144."""
    import math
    x, k = 144, 2
    result = math.copysign(abs(x)**(1/k), x)
    return result


# %% 05.12  Shipping cube
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[3]{125}=5
# We say “The cube root of 125 equals 5.”
def example_12():
    """A cube encloses 125 L, or 125 cubic decimeters. Find an edge. Find the real root of order 3 of 125."""
    import math
    x, k = 125, 3
    result = math.copysign(abs(x)**(1/k), x)
    return result


# %% 05.13  Attention scale
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[2]{64}=8
# We say “The square root of 64 equals 8.”
def example_13():
    """A query and a key each contain 64 features. Find the square-root divisor. Find the real root of order 2 of 64."""
    import math
    x, k = 64, 2
    result = math.copysign(abs(x)**(1/k), x)
    return result


# %% 05.14  Two growth periods
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[2]{1.21}=1.1
# We say “The square root of 1.21 equals 1.1.”
def example_14():
    """A quantity grows by the same factor twice. Its final size is 1.21 times the original. Find one factor. Find the real root of order 2 of 1.21."""
    import math
    x, k = 1.21, 2
    result = math.copysign(abs(x)**(1/k), x)
    return result


# %% 05.15  Four identical stages
# General notation  r=\sqrt[n]{x},\quad r^n=x
# We say “r is the nth root of x. Raising r to the nth power gives x.”
# This example      r=\sqrt[4]{16}=2
# We say “The fourth root of 16 equals 2.”
def example_15():
    """Four identical amplifiers multiply a signal by 16 in total. Assume positive gain. Find each gain. Find the real root of order 4 of 16."""
    import math
    x, k = 16, 4
    result = math.copysign(abs(x)**(1/k), x)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Positive square root',
     'question': 'Find the real root of order 2 of 9.',
     'notation': r"r=\sqrt[n]{x},\quad r^n=x",
     'substitution': r"r=\sqrt[2]{9}=3",
     'reading': 'Take the root with index 2 of 9.',
     'steps': ['Call the answer r. We want r multiplied by itself in a product of 2 factors to '
               'give 9.',
               'An even index selects the nonnegative root. Both signs may solve the power '
               'equation.',
               'Apply exponent 1/2 to the magnitude 9. This gives approximately 3.',
               'Multiply the candidate repeatedly. The successive powers are 3, 9.',
               'Read this graph in reverse. Find height 9 on the vertical axis. Move across to the '
               'marked point and read the candidate root 3 below it.'],
     'answer': 'The root is approximately 3.',
     'check': 'The final power recovers 9 to the displayed precision. A rounded decimal can '
              'introduce a small residual.'},
 2: {'title': 'A perfect cube',
     'question': 'Find the real root of order 3 of 27.',
     'notation': r"r=\sqrt[n]{x},\quad r^n=x",
     'substitution': r"r=\sqrt[3]{27}=3",
     'reading': 'Take the root with index 3 of 27.',
     'steps': ['Call the answer r. We want r multiplied by itself in a product of 3 factors to '
               'give 27.',
               'An odd power preserves the sign. The answer must be positive.',
               'Apply exponent 1/3 to the magnitude 27. This gives approximately 3.',
               'Multiply the candidate repeatedly. The successive powers are 3, 9, 27.',
               'Read this graph in reverse. Find height 27 on the vertical axis. Move across to '
               'the marked point and read the candidate root 3 below it.'],
     'answer': 'The root is approximately 3.',
     'check': 'The final power recovers 27 to the displayed precision. A rounded decimal can '
              'introduce a small residual.'},
 3: {'title': 'Fourth root',
     'question': 'Find the real root of order 4 of 16.',
     'notation': r"r=\sqrt[n]{x},\quad r^n=x",
     'substitution': r"r=\sqrt[4]{16}=2",
     'reading': 'Take the root with index 4 of 16.',
     'steps': ['Call the answer r. We want r multiplied by itself in a product of 4 factors to '
               'give 16.',
               'An even index selects the nonnegative root. Both signs may solve the power '
               'equation.',
               'Apply exponent 1/4 to the magnitude 16. This gives approximately 2.',
               'Multiply the candidate repeatedly. The successive powers are 2, 4, 8, 16.',
               'Read this graph in reverse. Find height 16 on the vertical axis. Move across to '
               'the marked point and read the candidate root 2 below it.'],
     'answer': 'The root is approximately 2.',
     'check': 'The final power recovers 16 to the displayed precision. A rounded decimal can '
              'introduce a small residual.'},
 4: {'title': 'Root of zero',
     'question': 'Find the real root of order 2 of 0.',
     'notation': r"r=\sqrt[n]{x},\quad r^n=x",
     'substitution': r"r=\sqrt[2]{0}=0",
     'reading': 'Take the root with index 2 of 0.',
     'steps': ['Call the answer r. We want r multiplied by itself in a product of 2 factors to '
               'give 0.',
               'An even index selects the nonnegative root. Both signs may solve the power '
               'equation.',
               'Apply exponent 1/2 to the magnitude 0. This gives approximately 0.',
               'Multiply the candidate repeatedly. The successive powers are 0, 0.',
               'Read this graph in reverse. Find height 0 on the vertical axis. Move across to the '
               'marked point and read the candidate root 0 below it.'],
     'answer': 'The root is approximately 0.',
     'check': 'The final power recovers 0 to the displayed precision. A rounded decimal can '
              'introduce a small residual.'},
 5: {'title': 'Seventh root of one',
     'question': 'Find the real root of order 7 of 1.',
     'notation': r"r=\sqrt[n]{x},\quad r^n=x",
     'substitution': r"r=\sqrt[7]{1}=1",
     'reading': 'Take the root with index 7 of 1.',
     'steps': ['Call the answer r. We want r multiplied by itself in a product of 7 factors to '
               'give 1.',
               'An odd power preserves the sign. The answer must be positive.',
               'Apply exponent 1/7 to the magnitude 1. This gives approximately 1.',
               'Multiply the candidate repeatedly. The successive powers are 1, 1, 1, 1, 1, 1, 1.',
               'Read this graph in reverse. Find height 1 on the vertical axis. Move across to the '
               'marked point and read the candidate root 1 below it.'],
     'answer': 'The root is approximately 1.',
     'check': 'The final power recovers 1 to the displayed precision. A rounded decimal can '
              'introduce a small residual.'},
 6: {'title': 'A fraction below one',
     'question': 'Find the real root of order 2 of 0.25.',
     'notation': r"r=\sqrt[n]{x},\quad r^n=x",
     'substitution': r"r=\sqrt[2]{0.25}=0.5",
     'reading': 'Take the root with index 2 of 0.25.',
     'steps': ['Call the answer r. We want r multiplied by itself in a product of 2 factors to '
               'give 0.25.',
               'An even index selects the nonnegative root. Both signs may solve the power '
               'equation.',
               'Apply exponent 1/2 to the magnitude 0.25. This gives approximately 0.5.',
               'Multiply the candidate repeatedly. The successive powers are 0.5, 0.25.',
               'Read this graph in reverse. Find height 0.25 on the vertical axis. Move across to '
               'the marked point and read the candidate root 0.5 below it.'],
     'answer': 'The root is approximately 0.5.',
     'check': 'The final power recovers 0.25 to the displayed precision. A rounded decimal can '
              'introduce a small residual.'},
 7: {'title': 'A negative radicand',
     'question': 'Find the real root of order 3 of -8.',
     'notation': r"r=\sqrt[n]{x},\quad r^n=x",
     'substitution': r"r=\sqrt[3]{-8}=-2",
     'reading': 'Take the root with index 3 of -8.',
     'steps': ['Call the answer r. We want r multiplied by itself in a product of 3 factors to '
               'give -8.',
               'An odd power preserves the sign. The answer must be negative.',
               'Apply exponent 1/3 to the magnitude 8. This gives approximately 2. Restore the '
               'negative sign.',
               'Multiply the candidate repeatedly. The successive powers are -2, 4, -8.',
               'Read this graph in reverse. Find height -8 on the vertical axis. Move across to '
               'the marked point and read the candidate root -2 below it.'],
     'answer': 'The root is approximately -2.',
     'check': 'The final power recovers -8 to the displayed precision. A rounded decimal can '
              'introduce a small residual.'},
 8: {'title': 'An irrational length',
     'question': 'Find the real root of order 2 of 2.',
     'notation': r"r=\sqrt[n]{x},\quad r^n=x",
     'substitution': r"r=\sqrt[2]{2}\approx 1.41421",
     'reading': 'Take the root with index 2 of 2.',
     'steps': ['Call the answer r. We want r multiplied by itself in a product of 2 factors to '
               'give 2.',
               'An even index selects the nonnegative root. Both signs may solve the power '
               'equation.',
               'Apply exponent 1/2 to the magnitude 2. This gives approximately 1.41421.',
               'Multiply the candidate repeatedly. The successive powers are 1.41421, 2.',
               'Read this graph in reverse. Find height 2 on the vertical axis. Move across to the '
               'marked point and read the candidate root 1.41421 below it.'],
     'answer': 'The root is approximately 1.41421.',
     'check': 'The final power recovers 2 to the displayed precision. A rounded decimal can '
              'introduce a small residual.'},
 9: {'title': 'Choose the principal root',
     'question': 'Find the real root of order 2 of 81.',
     'notation': r"r=\sqrt[n]{x},\quad r^n=x",
     'substitution': r"r=\sqrt[2]{81}=9",
     'reading': 'Take the root with index 2 of 81.',
     'steps': ['Call the answer r. We want r multiplied by itself in a product of 2 factors to '
               'give 81.',
               'An even index selects the nonnegative root. Both signs may solve the power '
               'equation.',
               'Apply exponent 1/2 to the magnitude 81. This gives approximately 9.',
               'Multiply the candidate repeatedly. The successive powers are 9, 81.',
               'Read this graph in reverse. Find height 81 on the vertical axis. Move across to '
               'the marked point and read the candidate root 9 below it.'],
     'answer': 'The root is approximately 9.',
     'check': 'The final power recovers 81 to the displayed precision. A rounded decimal can '
              'introduce a small residual.'},
 10: {'title': 'Fifth root',
      'question': 'Find the real root of order 5 of 32.',
      'notation': r"r=\sqrt[n]{x},\quad r^n=x",
      'substitution': r"r=\sqrt[5]{32}=2",
      'reading': 'Take the root with index 5 of 32.',
      'steps': ['Call the answer r. We want r multiplied by itself in a product of 5 factors to '
                'give 32.',
                'An odd power preserves the sign. The answer must be positive.',
                'Apply exponent 1/5 to the magnitude 32. This gives approximately 2.',
                'Multiply the candidate repeatedly. The successive powers are 2, 4, 8, 16, 32.',
                'Read this graph in reverse. Find height 32 on the vertical axis. Move across to '
                'the marked point and read the candidate root 2 below it.'],
      'answer': 'The root is approximately 2.',
      'check': 'The final power recovers 32 to the displayed precision. A rounded decimal can '
               'introduce a small residual.'},
 11: {'title': 'Garden fence',
      'question': 'A square garden has area 144 m². Find one side. Find the real root of order 2 '
                  'of 144.',
      'notation': r"r=\sqrt[n]{x},\quad r^n=x",
      'substitution': r"r=\sqrt[2]{144}=12",
      'reading': 'Take the root with index 2 of 144.',
      'steps': ['Call the answer r. We want r multiplied by itself in a product of 2 factors to '
                'give 144.',
                'An even index selects the nonnegative root. Both signs may solve the power '
                'equation.',
                'Apply exponent 1/2 to the magnitude 144. This gives approximately 12.',
                'Multiply the candidate repeatedly. The successive powers are 12, 144.',
                'Read this graph in reverse. Find height 144 on the vertical axis. Move across to '
                'the marked point and read the candidate root 12 below it.'],
      'answer': 'The root is approximately 12 m.',
      'check': 'The final power recovers 144 to the displayed precision. A rounded decimal can '
               'introduce a small residual.'},
 12: {'title': 'Shipping cube',
      'question': 'A cube encloses 125 L, or 125 cubic decimeters. Find an edge. Find the real '
                  'root of order 3 of 125.',
      'notation': r"r=\sqrt[n]{x},\quad r^n=x",
      'substitution': r"r=\sqrt[3]{125}=5",
      'reading': 'Take the root with index 3 of 125.',
      'steps': ['Call the answer r. We want r multiplied by itself in a product of 3 factors to '
                'give 125.',
                'An odd power preserves the sign. The answer must be positive.',
                'Apply exponent 1/3 to the magnitude 125. This gives approximately 5.',
                'Multiply the candidate repeatedly. The successive powers are 5, 25, 125.',
                'Read this graph in reverse. Find height 125 on the vertical axis. Move across to '
                'the marked point and read the candidate root 5 below it.'],
      'answer': 'The root is approximately 5 dm.',
      'check': 'The final power recovers 125 to the displayed precision. A rounded decimal can '
               'introduce a small residual.'},
 13: {'title': 'Attention scale',
      'question': 'A query and a key each contain 64 features. Find the square-root divisor. Find '
                  'the real root of order 2 of 64.',
      'notation': r"r=\sqrt[n]{x},\quad r^n=x",
      'substitution': r"r=\sqrt[2]{64}=8",
      'reading': 'Take the root with index 2 of 64.',
      'steps': ['Call the answer r. We want r multiplied by itself in a product of 2 factors to '
                'give 64.',
                'An even index selects the nonnegative root. Both signs may solve the power '
                'equation.',
                'Apply exponent 1/2 to the magnitude 64. This gives approximately 8.',
                'Multiply the candidate repeatedly. The successive powers are 8, 64.',
                'Read this graph in reverse. Find height 64 on the vertical axis. Move across to '
                'the marked point and read the candidate root 8 below it.'],
      'answer': 'The root is approximately 8 as the divisor.',
      'check': 'The final power recovers 64 to the displayed precision. A rounded decimal can '
               'introduce a small residual.'},
 14: {'title': 'Two growth periods',
      'question': 'A quantity grows by the same factor twice. Its final size is 1.21 times the '
                  'original. Find one factor. Find the real root of order 2 of 1.21.',
      'notation': r"r=\sqrt[n]{x},\quad r^n=x",
      'substitution': r"r=\sqrt[2]{1.21}=1.1",
      'reading': 'Take the root with index 2 of 1.21.',
      'steps': ['Call the answer r. We want r multiplied by itself in a product of 2 factors to '
                'give 1.21.',
                'An even index selects the nonnegative root. Both signs may solve the power '
                'equation.',
                'Apply exponent 1/2 to the magnitude 1.21. This gives approximately 1.1.',
                'Multiply the candidate repeatedly. The successive powers are 1.1, 1.21.',
                'Read this graph in reverse. Find height 1.21 on the vertical axis. Move across to '
                'the marked point and read the candidate root 1.1 below it.'],
      'answer': 'The root is approximately 1.1 per period.',
      'check': 'The final power recovers 1.21 to the displayed precision. A rounded decimal can '
               'introduce a small residual.'},
 15: {'title': 'Four identical stages',
      'question': 'Four identical amplifiers multiply a signal by 16 in total. Assume positive '
                  'gain. Find each gain. Find the real root of order 4 of 16.',
      'notation': r"r=\sqrt[n]{x},\quad r^n=x",
      'substitution': r"r=\sqrt[4]{16}=2",
      'reading': 'Take the root with index 4 of 16.',
      'steps': ['Call the answer r. We want r multiplied by itself in a product of 4 factors to '
                'give 16.',
                'An even index selects the nonnegative root. Both signs may solve the power '
                'equation.',
                'Apply exponent 1/4 to the magnitude 16. This gives approximately 2.',
                'Multiply the candidate repeatedly. The successive powers are 2, 4, 8, 16.',
                'Read this graph in reverse. Find height 16 on the vertical axis. Move across to '
                'the marked point and read the candidate root 2 below it.'],
      'answer': 'The root is approximately 2 times per stage.',
      'check': 'The final power recovers 16 to the displayed precision. A rounded decimal can '
               'introduce a small residual.'}}
