"""44   Function tables

General notation
We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”

This example
We say “f of x is x squared. At negative 2, the output is 4, so the point is (negative 2, 4).”

OpenStax, Algebra and Trigonometry 2e, §3.1  Functions and function notation
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-1-functions-and-function-notation"

CARD_NOTATION = (
    r"(x_i,y_i)=(x_i,f(x_i))",
    r"f(x)=x^2,\quad (-2,f(-2))=(-2,4)",
)


# %% 44.01  The identity line
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=x,\quad f(-2)=(-2)=-2,\quad P_1=(-2,-2)
# We say “f of x equals x. At x equals negative 2, negative 2 gives negative 2. Plot the
# point (negative 2, negative 2).”
def example_01():
    """Tabulate f(x) = x at [-2, -1, 0, 1, 2]."""
    xs = [-2, -1, 0, 1, 2]
    result = [x for x in xs]
    return result


# %% 44.02  Double and shift
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=2x+1,\quad f(-1)=2(-1)+1=-1,\quad P_1=(-1,-1)
# We say “f of x equals 2 times x plus 1. At x equals negative 1, 2 times negative 1 plus 1
# gives negative 1. Plot the point (negative 1, negative 1).”
def example_02():
    """Tabulate f(x) = 2 × x+1 at [-1, 0, 1, 2]."""
    xs = [-1, 0, 1, 2]
    result = [2*x+1 for x in xs]
    return result


# %% 44.03  A decreasing line
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=5-2x,\quad f(0)=5-2(0)=5,\quad P_1=(0,5)
# We say “f of x equals 5 minus 2 times x. At x equals 0, 5 minus 2 times 0 gives 5. Plot
# the point (0, 5).”
def example_03():
    """Tabulate f(x) = 5-2 × x at [0, 1, 2, 3]."""
    xs = [0, 1, 2, 3]
    result = [5-2*x for x in xs]
    return result


# %% 44.04  Symmetric squares
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=x^2,\quad f(-2)=(-2)^2=4,\quad P_1=(-2,4)
# We say “f of x equals x squared. At x equals negative 2, negative 2 squared gives 4. Plot
# the point (negative 2, 4).”
def example_04():
    """Tabulate f(x) = x² at [-2, -1, 0, 1, 2]."""
    xs = [-2, -1, 0, 1, 2]
    result = [x**2 for x in xs]
    return result


# %% 44.05  Cubes across zero
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=x^3,\quad f(-2)=(-2)^3=-8,\quad P_1=(-2,-8)
# We say “f of x equals x cubed. At x equals negative 2, negative 2 cubed gives negative 8.
# Plot the point (negative 2, negative 8).”
def example_05():
    """Tabulate f(x) = x³ at [-2, -1, 0, 1, 2]."""
    xs = [-2, -1, 0, 1, 2]
    result = [x**3 for x in xs]
    return result


# %% 44.06  Fold negative inputs
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=|x|,\quad f(-3)=|(-3)|=3,\quad P_1=(-3,3)
# We say “f of x equals the absolute value of x. At x equals negative 3, the absolute value
# of negative 3 gives 3. Plot the point (negative 3, 3).”
def example_06():
    """Tabulate f(x) = |x| at [-3, -1, 0, 1, 3]."""
    xs = [-3, -1, 0, 1, 3]
    result = [abs(x) for x in xs]
    return result


# %% 44.07  Square-root landmarks
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=\sqrt{x},\quad f(0)=\sqrt{(0)}=0,\quad P_1=(0,0)
# We say “f of x equals the square root of x. At x equals 0, the square root of 0 gives 0.
# Plot the point (0, 0).”
def example_07():
    """Tabulate f(x) = √x at [0, 1, 4, 9, 16]."""
    import math
    xs = [0, 1, 4, 9, 16]
    result = [math.sqrt(x) for x in xs]
    return result


# %% 44.08  A reciprocal table
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=\frac{1}{x},\quad f(1)=\frac{1}{(1)}=1,\quad P_1=(1,1)
# We say “f of x equals 1 divided by x. At x equals 1, 1 divided by 1 gives 1. Plot the
# point (1, 1).”
def example_08():
    """Tabulate f(x) = 1/x at [1, 2, 4, 8]."""
    xs = [1, 2, 4, 8]
    result = [1/x for x in xs]
    return result


# %% 44.09  A constant rule
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=3,\quad f(0)=3,\quad P_1=(0,3)
# We say “f of x equals 3. At x equals 0, 3 gives 3. Plot the point (0, 3).”
def example_09():
    """Tabulate f(x) = 3 at [0, 1, 2, 3]."""
    xs = [0, 1, 2, 3]
    result = [3 for x in xs]
    return result


# %% 44.10  Double each step
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=2^{x},\quad f(-2)=2^{(-2)}=0.25,\quad P_1=(-2,0.25)
# We say “f of x equals 2 to the power x. At x equals negative 2, 2 to the power negative 2
# gives 0.25. Plot the point (negative 2, 0.25).”
def example_10():
    """Tabulate f(x) = 2^x at [-2, -1, 0, 1, 2]."""
    xs = [-2, -1, 0, 1, 2]
    result = [2**x for x in xs]
    return result


# %% 44.11  Admission tickets
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=3x,\quad f(0)=3(0)=0,\quad P_1=(0,0)
# We say “f of x equals 3 times x. At x equals 0, 3 times 0 gives 0. Plot the point (0, 0).”
def example_11():
    """Each ticket costs $3. Use whole ticket counts. Tabulate f(x) = 3 × x at [0, 1, 2, 3, 4]."""
    xs = [0, 1, 2, 3, 4]
    result = [3*x for x in xs]
    return result


# %% 44.12  Square plots
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=x^2,\quad f(1)=(1)^2=1,\quad P_1=(1,1)
# We say “f of x equals x squared. At x equals 1, 1 squared gives 1. Plot the point (1, 1).”
def example_12():
    """A square plot has side x meters. Calculate its area. Tabulate f(x) = x² at [1, 2, 3, 4]."""
    xs = [1, 2, 3, 4]
    result = [x**2 for x in xs]
    return result


# %% 44.13  Water remaining
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=12-2x,\quad f(0)=12-2(0)=12,\quad P_1=(0,12)
# We say “f of x equals 12 minus 2 times x. At x equals 0, 12 minus 2 times 0 gives 12. Plot
# the point (0, 12).”
def example_13():
    """Start with 12 L. A tap drains 2 L per minute. Tabulate f(x) = 12-2 × x at [0, 1, 2, 3, 4]."""
    xs = [0, 1, 2, 3, 4]
    result = [12-2*x for x in xs]
    return result


# %% 44.14  Sharing work
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=\frac{60}{x},\quad f(1)=\frac{60}{(1)}=60,\quad P_1=(1,60)
# We say “f of x equals 60 divided by x. At x equals 1, 60 divided by 1 gives 60. Plot the
# point (1, 60).”
def example_14():
    """A divisible job requires 60 worker-hours. Assume equal productivity and no overhead. Tabulate f(x) = 60/x at [1, 2, 3, 4, 6]."""
    xs = [1, 2, 3, 4, 6]
    result = [60/x for x in xs]
    return result


# %% 44.15  Two scales
# General notation  (x_i,y_i)=(x_i,f(x_i))
# We say “The point x sub i, y sub i is the point x sub i, f of x sub i.”
# This example      f(x)=32+1.8x,\quad f(0)=32+1.8(0)=32,\quad P_1=(0,32)
# We say “f of x equals 32 plus 1.8 times x. At x equals 0, 32 plus 1.8 times 0 gives 32.
# Plot the point (0, 32).”
def example_15():
    """Convert temperatures from Celsius to Fahrenheit. Tabulate f(x) = 32+1.8 × x at [0, 5, 10, 15]."""
    xs = [0, 5, 10, 15]
    result = [32+1.8*x for x in xs]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'The identity line',
     'question': 'Tabulate f(x) = x at [-2, -1, 0, 1, 2].',
     'notation': r"(x_i,y_i)=(x_i,f(x_i))",
     'substitution': r"f(x)=x,\quad f(-2)=(-2)=-2,\quad P_1=(-2,-2)",
     'reading': 'For each input, keep x.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use the actual input '
               'values [-2, -1, 0, 1, 2] to space the points.',
               'The first input is -2. Replace x in the rule to get (-2) = -2. Put a dot at (-2, '
               '-2).',
               'For the next input, (-1) = -1. Repeat in order. The complete output column is [-2, '
               '-1, 0, 1, 2].',
               'Pair each output with its own input. Equal input and output put each point on the '
               'line y = x.'],
     'answer': 'The ordered pairs are (-2, -2), (-1, -1), (0, 0), (1, 1), (2, 2).',
     'check': 'Trace vertically from 2 to the last point and then horizontally to 2. Each input '
              'reaches exactly one output.'},
 2: {'title': 'Double and shift',
     'question': 'Tabulate f(x) = 2 × x+1 at [-1, 0, 1, 2].',
     'notation': r"(x_i,y_i)=(x_i,f(x_i))",
     'substitution': r"f(x)=2x+1,\quad f(-1)=2(-1)+1=-1,\quad P_1=(-1,-1)",
     'reading': 'For each input, double x and add one.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use the actual input '
               'values [-1, 0, 1, 2] to space the points.',
               'The first input is -1. Replace x in the rule to get 2 × (-1)+1 = -1. Put a dot at '
               '(-1, -1).',
               'For the next input, 2 × 0+1 = 1. Repeat in order. The complete output column is '
               '[-1, 1, 3, 5].',
               'Pair each output with its own input. Every increase of 1 in x adds 2 to the '
               'output.'],
     'answer': 'The ordered pairs are (-1, -1), (0, 1), (1, 3), (2, 5).',
     'check': 'Trace vertically from 2 to the last point and then horizontally to 5. Each input '
              'reaches exactly one output.'},
 3: {'title': 'A decreasing line',
     'question': 'Tabulate f(x) = 5-2 × x at [0, 1, 2, 3].',
     'notation': r"(x_i,y_i)=(x_i,f(x_i))",
     'substitution': r"f(x)=5-2x,\quad f(0)=5-2(0)=5,\quad P_1=(0,5)",
     'reading': 'For each input, subtract twice x from five.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use the actual input '
               'values [0, 1, 2, 3] to space the points.',
               'The first input is 0. Replace x in the rule to get 5-2 × 0 = 5. Put a dot at (0, '
               '5).',
               'For the next input, 5-2 × 1 = 3. Repeat in order. The complete output column is '
               '[5, 3, 1, -1].',
               'Pair each output with its own input. Here a positive step in x lowers y. The line '
               'crosses zero between 2 and 3.'],
     'answer': 'The ordered pairs are (0, 5), (1, 3), (2, 1), (3, -1).',
     'check': 'Trace vertically from 3 to the last point and then horizontally to -1. Each input '
              'reaches exactly one output.'},
 4: {'title': 'Symmetric squares',
     'question': 'Tabulate f(x) = x² at [-2, -1, 0, 1, 2].',
     'notation': r"(x_i,y_i)=(x_i,f(x_i))",
     'substitution': r"f(x)=x^2,\quad f(-2)=(-2)^2=4,\quad P_1=(-2,4)",
     'reading': 'For each input, square x.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use the actual input '
               'values [-2, -1, 0, 1, 2] to space the points.',
               'The first input is -2. Replace x in the rule to get (-2)² = 4. Put a dot at (-2, '
               '4).',
               'For the next input, (-1)² = 1. Repeat in order. The complete output column is [4, '
               '1, 0, 1, 4].',
               'Pair each output with its own input. The outputs at −2 and 2 agree. That symmetry '
               'explains the two arms.'],
     'answer': 'The ordered pairs are (-2, 4), (-1, 1), (0, 0), (1, 1), (2, 4).',
     'check': 'Trace vertically from 2 to the last point and then horizontally to 4. Each input '
              'reaches exactly one output.'},
 5: {'title': 'Cubes across zero',
     'question': 'Tabulate f(x) = x³ at [-2, -1, 0, 1, 2].',
     'notation': r"(x_i,y_i)=(x_i,f(x_i))",
     'substitution': r"f(x)=x^3,\quad f(-2)=(-2)^3=-8,\quad P_1=(-2,-8)",
     'reading': 'For each input, cube x.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use the actual input '
               'values [-2, -1, 0, 1, 2] to space the points.',
               'The first input is -2. Replace x in the rule to get (-2)³ = -8. Put a dot at (-2, '
               '-8).',
               'For the next input, (-1)³ = -1. Repeat in order. The complete output column is '
               '[-8, -1, 0, 1, 8].',
               'Pair each output with its own input. A negative input has a negative cube. Follow '
               'the change of sign at zero.'],
     'answer': 'The ordered pairs are (-2, -8), (-1, -1), (0, 0), (1, 1), (2, 8).',
     'check': 'Trace vertically from 2 to the last point and then horizontally to 8. Each input '
              'reaches exactly one output.'},
 6: {'title': 'Fold negative inputs',
     'question': 'Tabulate f(x) = |x| at [-3, -1, 0, 1, 3].',
     'notation': r"(x_i,y_i)=(x_i,f(x_i))",
     'substitution': r"f(x)=|x|,\quad f(-3)=|(-3)|=3,\quad P_1=(-3,3)",
     'reading': 'For each input, take the absolute value of x.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use the actual input '
               'values [-3, -1, 0, 1, 3] to space the points.',
               'The first input is -3. Replace x in the rule to get |(-3)| = 3. Put a dot at (-3, '
               '3).',
               'For the next input, |(-1)| = 1. Repeat in order. The complete output column is [3, '
               '1, 0, 1, 3].',
               'Pair each output with its own input. Inputs −3 and 3 have the same distance from '
               'zero. The graph folds upward.'],
     'answer': 'The ordered pairs are (-3, 3), (-1, 1), (0, 0), (1, 1), (3, 3).',
     'check': 'Trace vertically from 3 to the last point and then horizontally to 3. Each input '
              'reaches exactly one output.'},
 7: {'title': 'Square-root landmarks',
     'question': 'Tabulate f(x) = √x at [0, 1, 4, 9, 16].',
     'notation': r"(x_i,y_i)=(x_i,f(x_i))",
     'substitution': r"f(x)=\sqrt{x},\quad f(0)=\sqrt{(0)}=0,\quad P_1=(0,0)",
     'reading': 'For each input, take the nonnegative square root of x.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use the actual input '
               'values [0, 1, 4, 9, 16] to space the points.',
               'The first input is 0. Replace x in the rule to get √0 = 0. Put a dot at (0, 0).',
               'For the next input, √1 = 1. Repeat in order. The complete output column is [0, 1, '
               '2, 3, 4].',
               'Pair each output with its own input. Perfect squares give exact integer outputs. '
               'Negative x would leave the real domain.'],
     'answer': 'The ordered pairs are (0, 0), (1, 1), (4, 2), (9, 3), (16, 4).',
     'check': 'Trace vertically from 16 to the last point and then horizontally to 4. Each input '
              'reaches exactly one output.'},
 8: {'title': 'A reciprocal table',
     'question': 'Tabulate f(x) = 1/x at [1, 2, 4, 8].',
     'notation': r"(x_i,y_i)=(x_i,f(x_i))",
     'substitution': r"f(x)=\frac{1}{x},\quad f(1)=\frac{1}{(1)}=1,\quad P_1=(1,1)",
     'reading': 'For each input, divide one by x.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use the actual input '
               'values [1, 2, 4, 8] to space the points.',
               'The first input is 1. Replace x in the rule to get 1/1 = 1. Put a dot at (1, 1).',
               'For the next input, 1/2 = 0.5. Repeat in order. The complete output column is [1, '
               '0.5, 0.25, 0.125].',
               'Pair each output with its own input. Each doubling of the input halves the output. '
               'Zero cannot be a denominator.'],
     'answer': 'The ordered pairs are (1, 1), (2, 0.5), (4, 0.25), (8, 0.125).',
     'check': 'Trace vertically from 8 to the last point and then horizontally to 0.125. Each '
              'input reaches exactly one output.'},
 9: {'title': 'A constant rule',
     'question': 'Tabulate f(x) = 3 at [0, 1, 2, 3].',
     'notation': r"(x_i,y_i)=(x_i,f(x_i))",
     'substitution': r"f(x)=3,\quad f(0)=3,\quad P_1=(0,3)",
     'reading': 'For each input, return three.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Use the actual input '
               'values [0, 1, 2, 3] to space the points.',
               'The first input is 0. Replace x in the rule to get 3 = 3. Put a dot at (0, 3).',
               'For the next input, 3 = 3. Repeat in order. The complete output column is [3, 3, '
               '3, 3].',
               'Pair each output with its own input. All the points share a height. The graph is '
               'horizontal.'],
     'answer': 'The ordered pairs are (0, 3), (1, 3), (2, 3), (3, 3).',
     'check': 'Trace vertically from 3 to the last point and then horizontally to 3. Each input '
              'reaches exactly one output.'},
 10: {'title': 'Double each step',
      'question': 'Tabulate f(x) = 2^x at [-2, -1, 0, 1, 2].',
      'notation': r"(x_i,y_i)=(x_i,f(x_i))",
      'substitution': r"f(x)=2^{x},\quad f(-2)=2^{(-2)}=0.25,\quad P_1=(-2,0.25)",
      'reading': 'For each input, raise two to the power x.',
      'steps': ['Put x on the horizontal axis and y on the vertical axis. Use the actual input '
                'values [-2, -1, 0, 1, 2] to space the points.',
                'The first input is -2. Replace x in the rule to get 2^(-2) = 0.25. Put a dot at '
                '(-2, 0.25).',
                'For the next input, 2^(-1) = 0.5. Repeat in order. The complete output column is '
                '[0.25, 0.5, 1, 2, 4].',
                'Pair each output with its own input. Every step of one doubles the previous '
                'value, including steps from negative x.'],
      'answer': 'The ordered pairs are (-2, 0.25), (-1, 0.5), (0, 1), (1, 2), (2, 4).',
      'check': 'Trace vertically from 2 to the last point and then horizontally to 4. Each input '
               'reaches exactly one output.'},
 11: {'title': 'Admission tickets',
      'question': 'Each ticket costs $3. Use whole ticket counts. Tabulate f(x) = 3 × x at [0, 1, '
                  '2, 3, 4].',
      'notation': r"(x_i,y_i)=(x_i,f(x_i))",
      'substitution': r"f(x)=3x,\quad f(0)=3(0)=0,\quad P_1=(0,0)",
      'reading': 'For each input, triple the ticket count.',
      'steps': ['Put tickets on the horizontal axis and cost ($) on the vertical axis. Use the '
                'actual input values [0, 1, 2, 3, 4] to space the points.',
                'The first input is 0. Replace x in the rule to get 3 × 0 = 0. Put a dot at (0, '
                '0).',
                'For the next input, 3 × 1 = 3. Repeat in order. The complete output column is [0, '
                '3, 6, 9, 12].',
                'Pair each output with its own input. Use dots alone. Fractional tickets have no '
                'role in this sale.'],
      'answer': 'The ordered pairs are (0, 0), (1, 3), (2, 6), (3, 9), (4, 12).',
      'check': 'Trace vertically from 4 to the last point and then horizontally to 12. Each input '
               'reaches exactly one output.'},
 12: {'title': 'Square plots',
      'question': 'A square plot has side x meters. Calculate its area. Tabulate f(x) = x² at [1, '
                  '2, 3, 4].',
      'notation': r"(x_i,y_i)=(x_i,f(x_i))",
      'substitution': r"f(x)=x^2,\quad f(1)=(1)^2=1,\quad P_1=(1,1)",
      'reading': 'For each input, square the side length.',
      'steps': ['Put side (m) on the horizontal axis and area (m²) on the vertical axis. Use the '
                'actual input values [1, 2, 3, 4] to space the points.',
                'The first input is 1. Replace x in the rule to get 1² = 1. Put a dot at (1, 1).',
                'For the next input, 2² = 4. Repeat in order. The complete output column is [1, 4, '
                '9, 16].',
                'Pair each output with its own input. The area grows by 3, 5 and 7 square meters '
                'in successive steps. A straight line would miss this.'],
      'answer': 'The ordered pairs are (1, 1), (2, 4), (3, 9), (4, 16).',
      'check': 'Trace vertically from 4 to the last point and then horizontally to 16. Each input '
               'reaches exactly one output.'},
 13: {'title': 'Water remaining',
      'question': 'Start with 12 L. A tap drains 2 L per minute. Tabulate f(x) = 12-2 × x at [0, '
                  '1, 2, 3, 4].',
      'notation': r"(x_i,y_i)=(x_i,f(x_i))",
      'substitution': r"f(x)=12-2x,\quad f(0)=12-2(0)=12,\quad P_1=(0,12)",
      'reading': 'For each input, subtract twice the elapsed minutes from twelve.',
      'steps': ['Put time (min) on the horizontal axis and volume (L) on the vertical axis. Use '
                'the actual input values [0, 1, 2, 3, 4] to space the points.',
                'The first input is 0. Replace x in the rule to get 12-2 × 0 = 12. Put a dot at '
                '(0, 12).',
                'For the next input, 12-2 × 1 = 10. Repeat in order. The complete output column is '
                '[12, 10, 8, 6, 4].',
                'Pair each output with its own input. The graph can continue to minute 6. Stop '
                'when the tank empties.'],
      'answer': 'The ordered pairs are (0, 12), (1, 10), (2, 8), (3, 6), (4, 4).',
      'check': 'Trace vertically from 4 to the last point and then horizontally to 4. Each input '
               'reaches exactly one output.'},
 14: {'title': 'Sharing work',
      'question': 'A divisible job requires 60 worker-hours. Assume equal productivity and no '
                  'overhead. Tabulate f(x) = 60/x at [1, 2, 3, 4, 6].',
      'notation': r"(x_i,y_i)=(x_i,f(x_i))",
      'substitution': r"f(x)=\frac{60}{x},\quad f(1)=\frac{60}{(1)}=60,\quad P_1=(1,60)",
      'reading': 'For each input, divide sixty by the worker count.',
      'steps': ['Put workers on the horizontal axis and time (h) on the vertical axis. Use the '
                'actual input values [1, 2, 3, 4, 6] to space the points.',
                'The first input is 1. Replace x in the rule to get 60/1 = 60. Put a dot at (1, '
                '60).',
                'For the next input, 60/2 = 30. Repeat in order. The complete output column is '
                '[60, 30, 20, 15, 10].',
                'Pair each output with its own input. Leave the points separate. This model counts '
                'whole workers. Doubling the crew halves the duration.'],
      'answer': 'The ordered pairs are (1, 60), (2, 30), (3, 20), (4, 15), (6, 10).',
      'check': 'Trace vertically from 6 to the last point and then horizontally to 10. Each input '
               'reaches exactly one output.'},
 15: {'title': 'Two scales',
      'question': 'Convert temperatures from Celsius to Fahrenheit. Tabulate f(x) = 32+1.8 × x at '
                  '[0, 5, 10, 15].',
      'notation': r"(x_i,y_i)=(x_i,f(x_i))",
      'substitution': r"f(x)=32+1.8x,\quad f(0)=32+1.8(0)=32,\quad P_1=(0,32)",
      'reading': 'For each input, multiply the Celsius reading by one point eight and add '
                 'thirty-two.',
      'steps': ['Put temp. (°C) on the horizontal axis and temp. (°F) on the vertical axis. Use '
                'the actual input values [0, 5, 10, 15] to space the points.',
                'The first input is 0. Replace x in the rule to get 32+1.8 × 0 = 32. Put a dot at '
                '(0, 32).',
                'For the next input, 32+1.8 × 5 = 41. Repeat in order. The complete output column '
                'is [32, 41, 50, 59].',
                'Pair each output with its own input. Each 5 °C increment adds 9 °F. The graph has '
                'a nonzero vertical intercept.'],
      'answer': 'The ordered pairs are (0, 32), (5, 41), (10, 50), (15, 59).',
      'check': 'Trace vertically from 15 to the last point and then horizontally to 59. Each input '
               'reaches exactly one output.'}}
