"""36   Definite integral

General notation
We say “The integral from a to b of f of x with respect to x.”

This example
We say “Integrate x from negative 1 to 1. The width is 1 minus negative 1. Multiply by the average of negative 1 and 1 to get zero.”

OpenStax, Calculus 1, §5.2  The definite integral
"""

SOURCE = "https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral"

CARD_NOTATION = (
    r"\int_a^b f(x)\,dx",
    r"\int_{-1}^1 x\,dx=(1-(-1))(-1+1)/2=0",
)


# %% 36.01  Rectangle
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{1}^{5}(3)\,dx=(5-1)\frac{3+3}{2}=12
# We say “Integrate 3 from 1 to 5. Multiply (5 minus 1) by the average of 3 and 3. The
# integral equals 12.”
def example_01():
    """Integrate f(x) = 3 from 1 to 5."""
    m, b, start, stop = 0, 3, 1, 5
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# %% 36.02  Triangle
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{0}^{3}(2x)\,dx=(3-0)\frac{0+6}{2}=9
# We say “Integrate 2 x from 0 to 3. Multiply (3 minus 0) by the average of 0 and 6. The
# integral equals 9.”
def example_02():
    """Integrate f(x) = 2x from 0 to 3."""
    m, b, start, stop = 2, 0, 0, 3
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# %% 36.03  Cancellation at zero
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{-2}^{2}(x)\,dx=(2-(-2))\frac{-2+2}{2}=0
# We say “Integrate x from negative 2 to 2. Multiply (2 minus negative 2) by the average of
# negative 2 and 2. The integral equals 0.”
def example_03():
    """Integrate f(x) = x from -2 to 2."""
    m, b, start, stop = 1, 0, -2, 2
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# %% 36.04  Descending line
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{0}^{2}(-x+3)\,dx=(2-0)\frac{3+1}{2}=4
# We say “Integrate negative x plus 3 from 0 to 2. Multiply (2 minus 0) by the average of 3
# and 1. The integral equals 4.”
def example_04():
    """Integrate f(x) = −x + 3 from 0 to 2."""
    m, b, start, stop = -1, 3, 0, 2
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# %% 36.05  Negative region
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{1}^{4}(-2)\,dx=(4-1)\frac{-2+(-2)}{2}=-6
# We say “Integrate negative 2 from 1 to 4. Multiply (4 minus 1) by the average of negative
# 2 and negative 2. The integral equals negative 6.”
def example_05():
    """Integrate f(x) = −2 from 1 to 4."""
    m, b, start, stop = 0, -2, 1, 4
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# %% 36.06  Crossing the axis
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{0}^{3}(x-1)\,dx=(3-0)\frac{-1+2}{2}=1.5
# We say “Integrate x minus 1 from 0 to 3. Multiply (3 minus 0) by the average of negative 1
# and 2. The integral equals 1.5.”
def example_06():
    """Integrate f(x) = x − 1 from 0 to 3."""
    m, b, start, stop = 1, -1, 0, 3
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# %% 36.07  Zero width
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{2}^{2}(2x+1)\,dx=(2-2)\frac{5+5}{2}=0
# We say “Integrate 2 x plus 1 from 2 to 2. Multiply (2 minus 2) by the average of 5 and 5.
# The integral equals 0.”
def example_07():
    """Integrate f(x) = 2x + 1 from 2 to 2."""
    m, b, start, stop = 2, 1, 2, 2
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# %% 36.08  Reversed bounds
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{3}^{1}(x)\,dx=(1-3)\frac{3+1}{2}=-4
# We say “Integrate x from 3 to 1. Multiply (1 minus 3) by the average of 3 and 1. The
# integral equals negative 4.”
def example_08():
    """Integrate f(x) = x from 3 to 1."""
    m, b, start, stop = 1, 0, 3, 1
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# %% 36.09  A signed trapezoid
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{-1}^{1}(-2x+1)\,dx=(1-(-1))\frac{3+(-1)}{2}=2
# We say “Integrate negative 2 x plus 1 from negative 1 to 1. Multiply (1 minus negative 1)
# by the average of 3 and negative 1. The integral equals 2.”
def example_09():
    """Integrate f(x) = −2x + 1 from -1 to 1."""
    m, b, start, stop = -2, 1, -1, 1
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# %% 36.10  Fractional slope
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{1}^{4}(0.5x+1)\,dx=(4-1)\frac{1.5+3}{2}=6.75
# We say “Integrate 0.5 x plus 1 from 1 to 4. Multiply (4 minus 1) by the average of 1.5 and
# 3. The integral equals 6.75.”
def example_10():
    """Integrate f(x) = 0.5x + 1 from 1 to 4."""
    m, b, start, stop = 0.5, 1, 1, 4
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# %% 36.11  Rising download rate
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{0}^{4}(2x+1)\,dx=(4-0)\frac{1+9}{2}=20
# We say “Integrate 2 x plus 1 from 0 to 4. Multiply (4 minus 0) by the average of 1 and 9.
# The integral equals 20.”
def example_11():
    """A link transfers f(x) MB per second at second x. Find the volume. Integrate f(x) = 2x + 1 from 0 to 4."""
    m, b, start, stop = 2, 1, 0, 4
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# %% 36.12  Steady pump
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{1}^{6}(12)\,dx=(6-1)\frac{12+12}{2}=60
# We say “Integrate 12 from 1 to 6. Multiply (6 minus 1) by the average of 12 and 12. The
# integral equals 60.”
def example_12():
    """A pump delivers 12 liters per minute. Use elapsed minutes. Integrate f(x) = 12 from 1 to 6."""
    m, b, start, stop = 0, 12, 1, 6
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# %% 36.13  Cooling rate
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{0}^{3}(-x+5)\,dx=(3-0)\frac{5+2}{2}=10.5
# We say “Integrate negative x plus 5 from 0 to 3. Multiply (3 minus 0) by the average of 5
# and 2. The integral equals 10.5.”
def example_13():
    """A heat exchanger removes f(x) joules per second at second x. Find the energy removed. Integrate f(x) = −x + 5 from 0 to 3."""
    m, b, start, stop = -1, 5, 0, 3
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# %% 36.14  Stretching a spring
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{1}^{3}(2x)\,dx=(3-1)\frac{2+6}{2}=8
# We say “Integrate 2 x from 1 to 3. Multiply (3 minus 1) by the average of 2 and 6. The
# integral equals 8.”
def example_14():
    """A model uses force f(x) newtons at extension x meters. Find the work applied. Integrate f(x) = 2x from 1 to 3."""
    m, b, start, stop = 2, 0, 1, 3
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# %% 36.15  Net inventory flow
# General notation  f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}
# We say “When f of x equals m x plus b, its integral from low to high equals the width
# (high minus low) times the average of the endpoint values.”
# This example      \int_{0}^{5}(x-2)\,dx=(5-0)\frac{-2+3}{2}=2.5
# We say “Integrate x minus 2 from 0 to 5. Multiply (5 minus 0) by the average of negative 2
# and 3. The integral equals 2.5.”
def example_15():
    """Flow f(x) in kg per hour can be negative. Find the net stock change over the interval. Integrate f(x) = x − 2 from 0 to 5."""
    m, b, start, stop = 1, -2, 0, 5
    left = m*start + b
    right = m*stop + b
    result = (stop-start)*(left+right)/2
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Rectangle',
     'question': 'Integrate f(x) = 3 from 1 to 5.',
     'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
     'substitution': r"\int_{1}^{5}(3)\,dx=(5-1)\frac{3+3}{2}=12",
     'reading': 'Take the signed integral from 1 to 5 of f of x with respect to x.',
     'steps': ['Subtract in endpoint order. The signed width is 5 − 1 = 4. Area below zero '
               'subtracts from the total.',
               'Evaluate the line at each endpoint. The starting value is 0 × 1 + 3 = 3. The final '
               'value is 0 × 5 + 3 = 3.',
               'For a straight line the mean height is exactly the average of these two values. (3 '
               '+ 3) / 2 = 3.',
               'Multiply mean height by the signed width. 3 × 4 = 12. This is the exact trapezoid '
               'rule for a line.'],
     'answer': 'The signed integral is 12.',
     'check': 'At the midpoint 3 the line has height 3. This must equal the average height for an '
              'affine function.'},
 2: {'title': 'Triangle',
     'question': 'Integrate f(x) = 2x from 0 to 3.',
     'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
     'substitution': r"\int_{0}^{3}(2x)\,dx=(3-0)\frac{0+6}{2}=9",
     'reading': 'Take the signed integral from 0 to 3 of f of x with respect to x.',
     'steps': ['Subtract in endpoint order. The signed width is 3 − 0 = 3. Area below zero '
               'subtracts from the total.',
               'Evaluate the line at each endpoint. The starting value is 2 × 0 + 0 = 0. The final '
               'value is 2 × 3 + 0 = 6.',
               'For a straight line the mean height is exactly the average of these two values. (0 '
               '+ 6) / 2 = 3.',
               'Multiply mean height by the signed width. 3 × 3 = 9. This is the exact trapezoid '
               'rule for a line.'],
     'answer': 'The signed integral is 9.',
     'check': 'At the midpoint 1.5 the line has height 3. This must equal the average height for '
              'an affine function.'},
 3: {'title': 'Cancellation at zero',
     'question': 'Integrate f(x) = x from -2 to 2.',
     'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
     'substitution': r"\int_{-2}^{2}(x)\,dx=(2-(-2))\frac{-2+2}{2}=0",
     'reading': 'Take the signed integral from -2 to 2 of f of x with respect to x.',
     'steps': ['Subtract in endpoint order. The signed width is 2 − (-2) = 4. Area below zero '
               'subtracts from the total.',
               'Evaluate the line at each endpoint. The starting value is 1 × (-2) + 0 = -2. The '
               'final value is 1 × 2 + 0 = 2.',
               'For a straight line the mean height is exactly the average of these two values. '
               '(-2 + 2) / 2 = 0.',
               'Multiply mean height by the signed width. 0 × 4 = 0. This is the exact trapezoid '
               'rule for a line.'],
     'answer': 'The signed integral is 0.',
     'check': 'At the midpoint 0 the line has height 0. This must equal the average height for an '
              'affine function.'},
 4: {'title': 'Descending line',
     'question': 'Integrate f(x) = −x + 3 from 0 to 2.',
     'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
     'substitution': r"\int_{0}^{2}(-x+3)\,dx=(2-0)\frac{3+1}{2}=4",
     'reading': 'Take the signed integral from 0 to 2 of f of x with respect to x.',
     'steps': ['Subtract in endpoint order. The signed width is 2 − 0 = 2. Area below zero '
               'subtracts from the total.',
               'Evaluate the line at each endpoint. The starting value is -1 × 0 + 3 = 3. The '
               'final value is -1 × 2 + 3 = 1.',
               'For a straight line the mean height is exactly the average of these two values. (3 '
               '+ 1) / 2 = 2.',
               'Multiply mean height by the signed width. 2 × 2 = 4. This is the exact trapezoid '
               'rule for a line.'],
     'answer': 'The signed integral is 4.',
     'check': 'At the midpoint 1 the line has height 2. This must equal the average height for an '
              'affine function.'},
 5: {'title': 'Negative region',
     'question': 'Integrate f(x) = −2 from 1 to 4.',
     'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
     'substitution': r"\int_{1}^{4}(-2)\,dx=(4-1)\frac{-2+(-2)}{2}=-6",
     'reading': 'Take the signed integral from 1 to 4 of f of x with respect to x.',
     'steps': ['Subtract in endpoint order. The signed width is 4 − 1 = 3. Area below zero '
               'subtracts from the total.',
               'Evaluate the line at each endpoint. The starting value is 0 × 1 + (-2) = -2. The '
               'final value is 0 × 4 + (-2) = -2.',
               'For a straight line the mean height is exactly the average of these two values. '
               '(-2 + (-2)) / 2 = -2.',
               'Multiply mean height by the signed width. -2 × 3 = -6. This is the exact trapezoid '
               'rule for a line.'],
     'answer': 'The signed integral is -6.',
     'check': 'At the midpoint 2.5 the line has height -2. This must equal the average height for '
              'an affine function.'},
 6: {'title': 'Crossing the axis',
     'question': 'Integrate f(x) = x − 1 from 0 to 3.',
     'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
     'substitution': r"\int_{0}^{3}(x-1)\,dx=(3-0)\frac{-1+2}{2}=1.5",
     'reading': 'Take the signed integral from 0 to 3 of f of x with respect to x.',
     'steps': ['Subtract in endpoint order. The signed width is 3 − 0 = 3. Area below zero '
               'subtracts from the total.',
               'Evaluate the line at each endpoint. The starting value is 1 × 0 + (-1) = -1. The '
               'final value is 1 × 3 + (-1) = 2.',
               'For a straight line the mean height is exactly the average of these two values. '
               '(-1 + 2) / 2 = 0.5.',
               'Multiply mean height by the signed width. 0.5 × 3 = 1.5. This is the exact '
               'trapezoid rule for a line.'],
     'answer': 'The signed integral is 1.5.',
     'check': 'At the midpoint 1.5 the line has height 0.5. This must equal the average height for '
              'an affine function.'},
 7: {'title': 'Zero width',
     'question': 'Integrate f(x) = 2x + 1 from 2 to 2.',
     'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
     'substitution': r"\int_{2}^{2}(2x+1)\,dx=(2-2)\frac{5+5}{2}=0",
     'reading': 'Take the signed integral from 2 to 2 of f of x with respect to x.',
     'steps': ['Subtract in endpoint order. The signed width is 2 − 2 = 0. Equal endpoints leave '
               'no area.',
               'Evaluate the line at each endpoint. The starting value is 2 × 2 + 1 = 5. The final '
               'value is 2 × 2 + 1 = 5.',
               'For a straight line the mean height is exactly the average of these two values. (5 '
               '+ 5) / 2 = 5.',
               'Multiply mean height by the signed width. 5 × 0 = 0. This is the exact trapezoid '
               'rule for a line.'],
     'answer': 'The signed integral is 0.',
     'check': 'At the midpoint 2 the line has height 5. This must equal the average height for an '
              'affine function.'},
 8: {'title': 'Reversed bounds',
     'question': 'Integrate f(x) = x from 3 to 1.',
     'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
     'substitution': r"\int_{3}^{1}(x)\,dx=(1-3)\frac{3+1}{2}=-4",
     'reading': 'Take the signed integral from 3 to 1 of f of x with respect to x.',
     'steps': ['Subtract in endpoint order. The signed width is 1 − 3 = -2. Reversing bounds '
               'reverses the sign.',
               'Evaluate the line at each endpoint. The starting value is 1 × 3 + 0 = 3. The final '
               'value is 1 × 1 + 0 = 1.',
               'For a straight line the mean height is exactly the average of these two values. (3 '
               '+ 1) / 2 = 2.',
               'Multiply mean height by the signed width. 2 × (-2) = -4. This is the exact '
               'trapezoid rule for a line.'],
     'answer': 'The signed integral is -4.',
     'check': 'At the midpoint 2 the line has height 2. This must equal the average height for an '
              'affine function.'},
 9: {'title': 'A signed trapezoid',
     'question': 'Integrate f(x) = −2x + 1 from -1 to 1.',
     'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
     'substitution': r"\int_{-1}^{1}(-2x+1)\,dx=(1-(-1))\frac{3+(-1)}{2}=2",
     'reading': 'Take the signed integral from -1 to 1 of f of x with respect to x.',
     'steps': ['Subtract in endpoint order. The signed width is 1 − (-1) = 2. Area below zero '
               'subtracts from the total.',
               'Evaluate the line at each endpoint. The starting value is -2 × (-1) + 1 = 3. The '
               'final value is -2 × 1 + 1 = -1.',
               'For a straight line the mean height is exactly the average of these two values. (3 '
               '+ (-1)) / 2 = 1.',
               'Multiply mean height by the signed width. 1 × 2 = 2. This is the exact trapezoid '
               'rule for a line.'],
     'answer': 'The signed integral is 2.',
     'check': 'At the midpoint 0 the line has height 1. This must equal the average height for an '
              'affine function.'},
 10: {'title': 'Fractional slope',
      'question': 'Integrate f(x) = 0.5x + 1 from 1 to 4.',
      'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
      'substitution': r"\int_{1}^{4}(0.5x+1)\,dx=(4-1)\frac{1.5+3}{2}=6.75",
      'reading': 'Take the signed integral from 1 to 4 of f of x with respect to x.',
      'steps': ['Subtract in endpoint order. The signed width is 4 − 1 = 3. Area below zero '
                'subtracts from the total.',
                'Evaluate the line at each endpoint. The starting value is 0.5 × 1 + 1 = 1.5. The '
                'final value is 0.5 × 4 + 1 = 3.',
                'For a straight line the mean height is exactly the average of these two values. '
                '(1.5 + 3) / 2 = 2.25.',
                'Multiply mean height by the signed width. 2.25 × 3 = 6.75. This is the exact '
                'trapezoid rule for a line.'],
      'answer': 'The signed integral is 6.75.',
      'check': 'At the midpoint 2.5 the line has height 2.25. This must equal the average height '
               'for an affine function.'},
 11: {'title': 'Rising download rate',
      'question': 'A link transfers f(x) MB per second at second x. Find the volume. Integrate '
                  'f(x) = 2x + 1 from 0 to 4.',
      'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
      'substitution': r"\int_{0}^{4}(2x+1)\,dx=(4-0)\frac{1+9}{2}=20",
      'reading': 'Take the signed integral from 0 to 4 of f of x with respect to x.',
      'steps': ['Subtract in endpoint order. The signed width is 4 − 0 = 4. Area below zero '
                'subtracts from the total.',
                'Evaluate the line at each endpoint. The starting value is 2 × 0 + 1 = 1. The '
                'final value is 2 × 4 + 1 = 9.',
                'For a straight line the mean height is exactly the average of these two values. '
                '(1 + 9) / 2 = 5.',
                'Multiply mean height by the signed width. 5 × 4 = 20. This is the exact trapezoid '
                'rule for a line.'],
      'answer': 'The signed integral is 20 MB.',
      'check': 'At the midpoint 2 the line has height 5. This must equal the average height for an '
               'affine function.'},
 12: {'title': 'Steady pump',
      'question': 'A pump delivers 12 liters per minute. Use elapsed minutes. Integrate f(x) = 12 '
                  'from 1 to 6.',
      'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
      'substitution': r"\int_{1}^{6}(12)\,dx=(6-1)\frac{12+12}{2}=60",
      'reading': 'Take the signed integral from 1 to 6 of f of x with respect to x.',
      'steps': ['Subtract in endpoint order. The signed width is 6 − 1 = 5. Area below zero '
                'subtracts from the total.',
                'Evaluate the line at each endpoint. The starting value is 0 × 1 + 12 = 12. The '
                'final value is 0 × 6 + 12 = 12.',
                'For a straight line the mean height is exactly the average of these two values. '
                '(12 + 12) / 2 = 12.',
                'Multiply mean height by the signed width. 12 × 5 = 60. This is the exact '
                'trapezoid rule for a line.'],
      'answer': 'The signed integral is 60 L.',
      'check': 'At the midpoint 3.5 the line has height 12. This must equal the average height for '
               'an affine function.'},
 13: {'title': 'Cooling rate',
      'question': 'A heat exchanger removes f(x) joules per second at second x. Find the energy '
                  'removed. Integrate f(x) = −x + 5 from 0 to 3.',
      'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
      'substitution': r"\int_{0}^{3}(-x+5)\,dx=(3-0)\frac{5+2}{2}=10.5",
      'reading': 'Take the signed integral from 0 to 3 of f of x with respect to x.',
      'steps': ['Subtract in endpoint order. The signed width is 3 − 0 = 3. Area below zero '
                'subtracts from the total.',
                'Evaluate the line at each endpoint. The starting value is -1 × 0 + 5 = 5. The '
                'final value is -1 × 3 + 5 = 2.',
                'For a straight line the mean height is exactly the average of these two values. '
                '(5 + 2) / 2 = 3.5.',
                'Multiply mean height by the signed width. 3.5 × 3 = 10.5. This is the exact '
                'trapezoid rule for a line.'],
      'answer': 'The signed integral is 10.5 J.',
      'check': 'At the midpoint 1.5 the line has height 3.5. This must equal the average height '
               'for an affine function.'},
 14: {'title': 'Stretching a spring',
      'question': 'A model uses force f(x) newtons at extension x meters. Find the work applied. '
                  'Integrate f(x) = 2x from 1 to 3.',
      'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
      'substitution': r"\int_{1}^{3}(2x)\,dx=(3-1)\frac{2+6}{2}=8",
      'reading': 'Take the signed integral from 1 to 3 of f of x with respect to x.',
      'steps': ['Subtract in endpoint order. The signed width is 3 − 1 = 2. Area below zero '
                'subtracts from the total.',
                'Evaluate the line at each endpoint. The starting value is 2 × 1 + 0 = 2. The '
                'final value is 2 × 3 + 0 = 6.',
                'For a straight line the mean height is exactly the average of these two values. '
                '(2 + 6) / 2 = 4.',
                'Multiply mean height by the signed width. 4 × 2 = 8. This is the exact trapezoid '
                'rule for a line.'],
      'answer': 'The signed integral is 8 J.',
      'check': 'At the midpoint 2 the line has height 4. This must equal the average height for an '
               'affine function.'},
 15: {'title': 'Net inventory flow',
      'question': 'Flow f(x) in kg per hour can be negative. Find the net stock change over the '
                  'interval. Integrate f(x) = x − 2 from 0 to 5.',
      'notation': r"f(x)=mx+b,\quad\int_l^h f(x)\,dx=(h-l)\frac{f(l)+f(h)}{2}",
      'substitution': r"\int_{0}^{5}(x-2)\,dx=(5-0)\frac{-2+3}{2}=2.5",
      'reading': 'Take the signed integral from 0 to 5 of f of x with respect to x.',
      'steps': ['Subtract in endpoint order. The signed width is 5 − 0 = 5. Area below zero '
                'subtracts from the total.',
                'Evaluate the line at each endpoint. The starting value is 1 × 0 + (-2) = -2. The '
                'final value is 1 × 5 + (-2) = 3.',
                'For a straight line the mean height is exactly the average of these two values. '
                '(-2 + 3) / 2 = 0.5.',
                'Multiply mean height by the signed width. 0.5 × 5 = 2.5. This is the exact '
                'trapezoid rule for a line.'],
      'answer': 'The signed integral is 2.5 kg.',
      'check': 'At the midpoint 2.5 the line has height 0.5. This must equal the average height '
               'for an affine function.'}}
