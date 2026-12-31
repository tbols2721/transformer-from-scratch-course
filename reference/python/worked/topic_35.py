"""35   Indefinite integral

General notation
We say “The indefinite integral of f of x with respect to x equals capital F of x plus C.”

This example
We say “Capital F of 2 is 2 squared plus C. Four plus zero equals 4. Four plus 3 equals 7.”

OpenStax, Calculus 1, §4.10  Antiderivatives
"""

SOURCE = "https://openstax.org/books/calculus-volume-1/pages/4-10-antiderivatives"

CARD_NOTATION = (
    r"\int f(x)\,dx=F(x)+C",
    r"F(2)=2^2+C,\quad 4+0=4,\quad 4+3=7",
)


# %% 35.01  Integrate a linear term
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(3)=\frac{2(3)^{2}}{2}+0\cdot 3+0=9
# We say “Capital F of 3 equals 2 times (3) raised to 2, divided by 2, plus 0 times 3 plus
# 0. This equals 9.”
def example_01():
    """Given F′(x) = 2x and F(0) = 0, find F(3)."""
    k, d, b, c, x = 2, 1, 0, 0, 3
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# %% 35.02  Undo a cubic derivative
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(2)=\frac{3(2)^{3}}{3}+0\cdot 2+0=8
# We say “Capital F of 2 equals 3 times (2) raised to 3, divided by 3, plus 0 times 2 plus
# 0. This equals 8.”
def example_02():
    """Given F′(x) = 3x² and F(0) = 0, find F(2)."""
    k, d, b, c, x = 3, 2, 0, 0, 2
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# %% 35.03  Negative evaluation point
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(-1)=\frac{4(-1)^{4}}{4}+0\cdot (-1)+1=2
# We say “Capital F of negative 1 equals 4 times (negative 1) raised to 4, divided by 4,
# plus 0 times negative 1 plus 1. This equals 2.”
def example_03():
    """Given F′(x) = 4x³ and F(0) = 1, find F(-1)."""
    k, d, b, c, x = 4, 3, 0, 1, -1
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# %% 35.04  A constant rate
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(3)=\frac{0(3)^{2}}{2}+5\cdot 3+2=17
# We say “Capital F of 3 equals 0 times (3) raised to 2, divided by 2, plus 5 times 3 plus
# 2. This equals 17.”
def example_04():
    """Given F′(x) = 5 and F(0) = 2, find F(3)."""
    k, d, b, c, x = 0, 1, 5, 2, 3
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# %% 35.05  Negative coefficient
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(2)=\frac{-2(2)^{2}}{2}+0\cdot 2+3=-1
# We say “Capital F of 2 equals negative 2 times (2) raised to 2, divided by 2, plus 0 times
# 2 plus 3. This equals negative 1.”
def example_05():
    """Given F′(x) = −2x and F(0) = 3, find F(2)."""
    k, d, b, c, x = -2, 1, 0, 3, 2
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# %% 35.06  Combine two terms
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(-1)=\frac{6(-1)^{3}}{3}+4\cdot (-1)+(-2)=-8
# We say “Capital F of negative 1 equals 6 times (negative 1) raised to 3, divided by 3,
# plus 4 times negative 1 plus negative 2. This equals negative 8.”
def example_06():
    """Given F′(x) = 6x² + 4 and F(0) = -2, find F(-1)."""
    k, d, b, c, x = 6, 2, 4, -2, -1
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# %% 35.07  Fifth power
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(1)=\frac{5(1)^{5}}{5}+(-1)\cdot 1+1=1
# We say “Capital F of 1 equals 5 times (1) raised to 5, divided by 5, plus negative 1 times
# 1 plus 1. This equals 1.”
def example_07():
    """Given F′(x) = 5x⁴ − 1 and F(0) = 1, find F(1)."""
    k, d, b, c, x = 5, 4, -1, 1, 1
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# %% 35.08  A fractional coefficient
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(2)=\frac{1(2)^{2}}{2}+1\cdot 2+0=4
# We say “Capital F of 2 equals 1 times (2) raised to 2, divided by 2, plus 1 times 2 plus
# 0. This equals 4.”
def example_08():
    """Given F′(x) = x + 1 and F(0) = 0, find F(2)."""
    k, d, b, c, x = 1, 1, 1, 0, 2
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# %% 35.09  Read the initial value
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(0)=\frac{2(0)^{2}}{2}+0\cdot 0+5=5
# We say “Capital F of 0 equals 2 times (0) raised to 2, divided by 2, plus 0 times 0 plus
# 5. This equals 5.”
def example_09():
    """Given F′(x) = 2x and F(0) = 5, find F(0)."""
    k, d, b, c, x = 2, 1, 0, 5, 0
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# %% 35.10  A negative constant
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(3)=\frac{1(3)^{3}}{3}+0\cdot 3+(-3)=6
# We say “Capital F of 3 equals 1 times (3) raised to 3, divided by 3, plus 0 times 3 plus
# negative 3. This equals 6.”
def example_10():
    """Given F′(x) = x² and F(0) = -3, find F(3)."""
    k, d, b, c, x = 1, 2, 0, -3, 3
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# %% 35.11  Tank content
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(4)=\frac{2(4)^{2}}{2}+1\cdot 4+5=25
# We say “Capital F of 4 equals 2 times (4) raised to 2, divided by 2, plus 1 times 4 plus
# 5. This equals 25.”
def example_11():
    """Water enters at f(x) liters per minute after x minutes. Given F′(x) = 2x + 1 and F(0) = 5, find F(4)."""
    k, d, b, c, x = 2, 1, 1, 5, 4
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# %% 35.12  Conveyor count
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(6)=\frac{0(6)^{2}}{2}+3\cdot 6+10=28
# We say “Capital F of 6 equals 0 times (6) raised to 2, divided by 2, plus 3 times 6 plus
# 10. This equals 28.”
def example_12():
    """An ideal conveyor processes an average of three items per second. Use continuous time in seconds. Given F′(x) = 3 and F(0) = 10, find F(6)."""
    k, d, b, c, x = 0, 1, 3, 10, 6
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# %% 35.13  Travel distance
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(2)=\frac{3(2)^{3}}{3}+0\cdot 2+0=8
# We say “Capital F of 2 equals 3 times (2) raised to 3, divided by 3, plus 0 times 2 plus
# 0. This equals 8.”
def example_13():
    """A cart moves at f(x) meters per second after x seconds. Given F′(x) = 3x² and F(0) = 0, find F(2)."""
    k, d, b, c, x = 3, 2, 0, 0, 2
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# %% 35.14  Stored energy
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(3)=\frac{-1(3)^{2}}{2}+4\cdot 3+20=27.5
# We say “Capital F of 3 equals negative 1 times (3) raised to 2, divided by 2, plus 4 times
# 3 plus 20. This equals 27.5.”
def example_14():
    """A device receives net power f(x) watts at x seconds. Given F′(x) = −x + 4 and F(0) = 20, find F(3)."""
    k, d, b, c, x = -1, 1, 4, 20, 3
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# %% 35.15  Total output
# General notation  F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C
# We say “If F prime of x is k times x to the power d plus b, then F of t is k times t to
# the power d plus one, divided by d plus one, plus b t plus C.”
# This example      F(2)=\frac{2(2)^{2}}{2}+5\cdot 2+12=26
# We say “Capital F of 2 equals 2 times (2) raised to 2, divided by 2, plus 5 times 2 plus
# 12. This equals 26.”
def example_15():
    """A process produces f(x) kg per hour after x hours. Given F′(x) = 2x + 5 and F(0) = 12, find F(2)."""
    k, d, b, c, x = 2, 1, 5, 12, 2
    result = k*x**(d+1)/(d+1) + b*x + c
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Integrate a linear term',
     'question': 'Given F′(x) = 2x and F(0) = 0, find F(3).',
     'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
     'substitution': r"F(3)=\frac{2(3)^{2}}{2}+0\cdot 3+0=9",
     'reading': 'Find an antiderivative of 2x, use the starting value 0, then evaluate at 3.',
     'steps': ['Integration reverses the power rule. Increase the power from 1 to 2 and divide 2 '
               'by 2 to obtain 1.',
               'The constant rate contributes 0 times x. Combining terms gives the base function '
               'x².',
               'Every possible antiderivative differs by a constant. At x = 0 the base terms '
               'vanish, so the required constant is 0.',
               'At x = 3, the power contribution is 9 and the linear contribution is 0. Add these '
               'and then the initial value.'],
     'answer': 'F(3) = 9.',
     'check': 'Differentiate the answer as a function of x. The linear slope is 0, and the offset '
              'vanishes. The rate is 2x.'},
 2: {'title': 'Undo a cubic derivative',
     'question': 'Given F′(x) = 3x² and F(0) = 0, find F(2).',
     'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
     'substitution': r"F(2)=\frac{3(2)^{3}}{3}+0\cdot 2+0=8",
     'reading': 'Find an antiderivative of 3x², use the starting value 0, then evaluate at 2.',
     'steps': ['Integration reverses the power rule. Increase the power from 2 to 3 and divide 3 '
               'by 3 to obtain 1.',
               'The constant rate contributes 0 times x. Combining terms gives the base function '
               'x³.',
               'Every possible antiderivative differs by a constant. At x = 0 the base terms '
               'vanish, so the required constant is 0.',
               'At x = 2, the power contribution is 8 and the linear contribution is 0. Add these '
               'and then the initial value.'],
     'answer': 'F(2) = 8.',
     'check': 'Differentiate the answer as a function of x. The linear slope is 0, and the offset '
              'vanishes. The rate is 3x².'},
 3: {'title': 'Negative evaluation point',
     'question': 'Given F′(x) = 4x³ and F(0) = 1, find F(-1).',
     'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
     'substitution': r"F(-1)=\frac{4(-1)^{4}}{4}+0\cdot (-1)+1=2",
     'reading': 'Find an antiderivative of 4x³, use the starting value 1, then evaluate at -1.',
     'steps': ['Integration reverses the power rule. Increase the power from 3 to 4 and divide 4 '
               'by 4 to obtain 1.',
               'The constant rate contributes 0 times x. Combining terms gives the base function '
               'x⁴.',
               'Every possible antiderivative differs by a constant. At x = 0 the base terms '
               'vanish, so the required constant is 1.',
               'At x = -1, the power contribution is 1 and the linear contribution is 0. Add these '
               'and then the initial value.'],
     'answer': 'F(-1) = 2.',
     'check': 'Differentiate the answer as a function of x. The linear slope is 0, and the offset '
              'vanishes. The rate is 4x³.'},
 4: {'title': 'A constant rate',
     'question': 'Given F′(x) = 5 and F(0) = 2, find F(3).',
     'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
     'substitution': r"F(3)=\frac{0(3)^{2}}{2}+5\cdot 3+2=17",
     'reading': 'Find an antiderivative of 5, use the starting value 2, then evaluate at 3.',
     'steps': ['Only a constant rate remains. Multiplying that rate by x gives a function whose '
               'derivative is the rate.',
               'The constant rate contributes 5 times x. Combining terms gives the base function '
               '5x.',
               'Every possible antiderivative differs by a constant. At x = 0 the base terms '
               'vanish, so the required constant is 2.',
               'At x = 3, the power contribution is 0 and the linear contribution is 15. Add these '
               'and then the initial value.'],
     'answer': 'F(3) = 17.',
     'check': 'Differentiate the answer as a function of x. The linear slope is 5, and the offset '
              'vanishes. The rate is 5.'},
 5: {'title': 'Negative coefficient',
     'question': 'Given F′(x) = −2x and F(0) = 3, find F(2).',
     'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
     'substitution': r"F(2)=\frac{-2(2)^{2}}{2}+0\cdot 2+3=-1",
     'reading': 'Find an antiderivative of −2x, use the starting value 3, then evaluate at 2.',
     'steps': ['Integration reverses the power rule. Increase the power from 1 to 2 and divide -2 '
               'by 2 to obtain -1.',
               'The constant rate contributes 0 times x. Combining terms gives the base function '
               '−x².',
               'Every possible antiderivative differs by a constant. At x = 0 the base terms '
               'vanish, so the required constant is 3.',
               'At x = 2, the power contribution is -4 and the linear contribution is 0. Add these '
               'and then the initial value.'],
     'answer': 'F(2) = -1.',
     'check': 'Differentiate the answer as a function of x. The linear slope is 0, and the offset '
              'vanishes. The rate is −2x.'},
 6: {'title': 'Combine two terms',
     'question': 'Given F′(x) = 6x² + 4 and F(0) = -2, find F(-1).',
     'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
     'substitution': r"F(-1)=\frac{6(-1)^{3}}{3}+4\cdot (-1)+(-2)=-8",
     'reading': 'Find an antiderivative of 6x² + 4, use the starting value -2, then evaluate at '
                '-1.',
     'steps': ['Integration reverses the power rule. Increase the power from 2 to 3 and divide 6 '
               'by 3 to obtain 2.',
               'The constant rate contributes 4 times x. Combining terms gives the base function '
               '2x³ + 4x.',
               'Every possible antiderivative differs by a constant. At x = 0 the base terms '
               'vanish, so the required constant is -2.',
               'At x = -1, the power contribution is -2 and the linear contribution is -4. Add '
               'these and then the initial value.'],
     'answer': 'F(-1) = -8.',
     'check': 'Differentiate the answer as a function of x. The linear slope is 4, and the offset '
              'vanishes. The rate is 6x² + 4.'},
 7: {'title': 'Fifth power',
     'question': 'Given F′(x) = 5x⁴ − 1 and F(0) = 1, find F(1).',
     'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
     'substitution': r"F(1)=\frac{5(1)^{5}}{5}+(-1)\cdot 1+1=1",
     'reading': 'Find an antiderivative of 5x⁴ − 1, use the starting value 1, then evaluate at 1.',
     'steps': ['Integration reverses the power rule. Increase the power from 4 to 5 and divide 5 '
               'by 5 to obtain 1.',
               'The constant rate contributes -1 times x. Combining terms gives the base function '
               'x⁵ − x.',
               'Every possible antiderivative differs by a constant. At x = 0 the base terms '
               'vanish, so the required constant is 1.',
               'At x = 1, the power contribution is 1 and the linear contribution is -1. Add these '
               'and then the initial value.'],
     'answer': 'F(1) = 1.',
     'check': 'Differentiate the answer as a function of x. The linear slope is -1, and the offset '
              'vanishes. The rate is 5x⁴ − 1.'},
 8: {'title': 'A fractional coefficient',
     'question': 'Given F′(x) = x + 1 and F(0) = 0, find F(2).',
     'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
     'substitution': r"F(2)=\frac{1(2)^{2}}{2}+1\cdot 2+0=4",
     'reading': 'Find an antiderivative of x + 1, use the starting value 0, then evaluate at 2.',
     'steps': ['Integration reverses the power rule. Increase the power from 1 to 2 and divide 1 '
               'by 2 to obtain 0.5.',
               'The constant rate contributes 1 times x. Combining terms gives the base function '
               '1/2x² + x.',
               'Every possible antiderivative differs by a constant. At x = 0 the base terms '
               'vanish, so the required constant is 0.',
               'At x = 2, the power contribution is 2 and the linear contribution is 2. Add these '
               'and then the initial value.'],
     'answer': 'F(2) = 4.',
     'check': 'Differentiate the answer as a function of x. The linear slope is 1, and the offset '
              'vanishes. The rate is x + 1.'},
 9: {'title': 'Read the initial value',
     'question': 'Given F′(x) = 2x and F(0) = 5, find F(0).',
     'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
     'substitution': r"F(0)=\frac{2(0)^{2}}{2}+0\cdot 0+5=5",
     'reading': 'Find an antiderivative of 2x, use the starting value 5, then evaluate at 0.',
     'steps': ['Integration reverses the power rule. Increase the power from 1 to 2 and divide 2 '
               'by 2 to obtain 1.',
               'The constant rate contributes 0 times x. Combining terms gives the base function '
               'x².',
               'Every possible antiderivative differs by a constant. At x = 0 the base terms '
               'vanish, so the required constant is 5.',
               'At x = 0, the power contribution is 0 and the linear contribution is 0. Add these '
               'and then the initial value.'],
     'answer': 'F(0) = 5.',
     'check': 'Differentiate the answer as a function of x. The linear slope is 0, and the offset '
              'vanishes. The rate is 2x.'},
 10: {'title': 'A negative constant',
      'question': 'Given F′(x) = x² and F(0) = -3, find F(3).',
      'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
      'substitution': r"F(3)=\frac{1(3)^{3}}{3}+0\cdot 3+(-3)=6",
      'reading': 'Find an antiderivative of x², use the starting value -3, then evaluate at 3.',
      'steps': ['Integration reverses the power rule. Increase the power from 2 to 3 and divide 1 '
                'by 3 to obtain 0.333333.',
                'The constant rate contributes 0 times x. Combining terms gives the base function '
                '1/3x³.',
                'Every possible antiderivative differs by a constant. At x = 0 the base terms '
                'vanish, so the required constant is -3.',
                'At x = 3, the power contribution is 9 and the linear contribution is 0. Add these '
                'and then the initial value.'],
      'answer': 'F(3) = 6.',
      'check': 'Differentiate the answer as a function of x. The linear slope is 0, and the offset '
               'vanishes. The rate is x².'},
 11: {'title': 'Tank content',
      'question': 'Water enters at f(x) liters per minute after x minutes. Given F′(x) = 2x + 1 '
                  'and F(0) = 5, find F(4).',
      'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
      'substitution': r"F(4)=\frac{2(4)^{2}}{2}+1\cdot 4+5=25",
      'reading': 'Find an antiderivative of 2x + 1, use the starting value 5, then evaluate at 4.',
      'steps': ['Integration reverses the power rule. Increase the power from 1 to 2 and divide 2 '
                'by 2 to obtain 1.',
                'The constant rate contributes 1 times x. Combining terms gives the base function '
                'x² + x.',
                'Every possible antiderivative differs by a constant. At x = 0 the base terms '
                'vanish, so the required constant is 5.',
                'At x = 4, the power contribution is 16 and the linear contribution is 4. Add '
                'these and then the initial value.'],
      'answer': 'F(4) = 25 L.',
      'check': 'Differentiate the answer as a function of x. The linear slope is 1, and the offset '
               'vanishes. The rate is 2x + 1.'},
 12: {'title': 'Conveyor count',
      'question': 'An ideal conveyor processes an average of three items per second. Use '
                  'continuous time in seconds. Given F′(x) = 3 and F(0) = 10, find F(6).',
      'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
      'substitution': r"F(6)=\frac{0(6)^{2}}{2}+3\cdot 6+10=28",
      'reading': 'Find an antiderivative of 3, use the starting value 10, then evaluate at 6.',
      'steps': ['Only a constant rate remains. Multiplying that rate by x gives a function whose '
                'derivative is the rate.',
                'The constant rate contributes 3 times x. Combining terms gives the base function '
                '3x.',
                'Every possible antiderivative differs by a constant. At x = 0 the base terms '
                'vanish, so the required constant is 10.',
                'At x = 6, the power contribution is 0 and the linear contribution is 18. Add '
                'these and then the initial value.'],
      'answer': 'F(6) = 28 items.',
      'check': 'Differentiate the answer as a function of x. The linear slope is 3, and the offset '
               'vanishes. The rate is 3.'},
 13: {'title': 'Travel distance',
      'question': 'A cart moves at f(x) meters per second after x seconds. Given F′(x) = 3x² and '
                  'F(0) = 0, find F(2).',
      'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
      'substitution': r"F(2)=\frac{3(2)^{3}}{3}+0\cdot 2+0=8",
      'reading': 'Find an antiderivative of 3x², use the starting value 0, then evaluate at 2.',
      'steps': ['Integration reverses the power rule. Increase the power from 2 to 3 and divide 3 '
                'by 3 to obtain 1.',
                'The constant rate contributes 0 times x. Combining terms gives the base function '
                'x³.',
                'Every possible antiderivative differs by a constant. At x = 0 the base terms '
                'vanish, so the required constant is 0.',
                'At x = 2, the power contribution is 8 and the linear contribution is 0. Add these '
                'and then the initial value.'],
      'answer': 'F(2) = 8 m.',
      'check': 'Differentiate the answer as a function of x. The linear slope is 0, and the offset '
               'vanishes. The rate is 3x².'},
 14: {'title': 'Stored energy',
      'question': 'A device receives net power f(x) watts at x seconds. Given F′(x) = −x + 4 and '
                  'F(0) = 20, find F(3).',
      'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
      'substitution': r"F(3)=\frac{-1(3)^{2}}{2}+4\cdot 3+20=27.5",
      'reading': 'Find an antiderivative of −x + 4, use the starting value 20, then evaluate at 3.',
      'steps': ['Integration reverses the power rule. Increase the power from 1 to 2 and divide -1 '
                'by 2 to obtain -0.5.',
                'The constant rate contributes 4 times x. Combining terms gives the base function '
                '−1/2x² + 4x.',
                'Every possible antiderivative differs by a constant. At x = 0 the base terms '
                'vanish, so the required constant is 20.',
                'At x = 3, the power contribution is -4.5 and the linear contribution is 12. Add '
                'these and then the initial value.'],
      'answer': 'F(3) = 27.5 J.',
      'check': 'Differentiate the answer as a function of x. The linear slope is 4, and the offset '
               'vanishes. The rate is −x + 4.'},
 15: {'title': 'Total output',
      'question': 'A process produces f(x) kg per hour after x hours. Given F′(x) = 2x + 5 and '
                  'F(0) = 12, find F(2).',
      'notation': r"F'(x)=kx^d+b,\quad F(t)=\frac{k t^{d+1}}{d+1}+bt+C",
      'substitution': r"F(2)=\frac{2(2)^{2}}{2}+5\cdot 2+12=26",
      'reading': 'Find an antiderivative of 2x + 5, use the starting value 12, then evaluate at 2.',
      'steps': ['Integration reverses the power rule. Increase the power from 1 to 2 and divide 2 '
                'by 2 to obtain 1.',
                'The constant rate contributes 5 times x. Combining terms gives the base function '
                'x² + 5x.',
                'Every possible antiderivative differs by a constant. At x = 0 the base terms '
                'vanish, so the required constant is 12.',
                'At x = 2, the power contribution is 4 and the linear contribution is 10. Add '
                'these and then the initial value.'],
      'answer': 'F(2) = 26 kg.',
      'check': 'Differentiate the answer as a function of x. The linear slope is 5, and the offset '
               'vanishes. The rate is 2x + 5.'}}
