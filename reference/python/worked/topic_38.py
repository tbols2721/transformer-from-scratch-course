"""38   Fundamental theorem of calculus

General notation
We say “The integral from a to b of f of x with respect to x equals capital F of b minus capital F of a.”

This example
We say “The integral of 2 x from 1 to 3 is 3 squared minus 1 squared, which equals 8.”

OpenStax, Calculus 1, §5.3  The fundamental theorem of calculus
"""

SOURCE = "https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus"

CARD_NOTATION = (
    r"\int_a^b f(x)\,dx=F(b)-F(a)",
    r"\int_1^3 2x\,dx=3^2-1^2=8",
)


# %% 38.01  Subtract endpoint squares
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{1}^{3}(2x)\,dx=9-1=8
# We say “Integrate 2 x from 1 to 3. 9 minus 1 equals 8.”
def example_01():
    """Integrate f(x) = 2x from 1 to 3. Use F(0) = 0."""
    k, d, b, c = 2, 1, 0, 0
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(3) - F(1)
    return result


# %% 38.02  Cross the origin
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{-1}^{2}(3x^2)\,dx=8-(-1)=9
# We say “Integrate 3 x squared from negative 1 to 2. 8 minus negative 1 equals 9.”
def example_02():
    """Integrate f(x) = 3x² from -1 to 2. Use F(0) = 0."""
    k, d, b, c = 3, 2, 0, 0
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(2) - F(-1)
    return result


# %% 38.03  Odd cancellation
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{-2}^{2}(4x^3)\,dx=16-16=0
# We say “Integrate 4 x cubed from negative 2 to 2. 16 minus 16 equals 0.”
def example_03():
    """Integrate f(x) = 4x³ from -2 to 2. Use F(0) = 0."""
    k, d, b, c = 4, 3, 0, 0
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(2) - F(-2)
    return result


# %% 38.04  A constant with offset
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{2}^{5}(4)\,dx=23-11=12
# We say “Integrate 4 from 2 to 5. 23 minus 11 equals 12.”
def example_04():
    """Integrate f(x) = 4 from 2 to 5. Use F(0) = 3."""
    k, d, b, c = 0, 1, 4, 3
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(5) - F(2)
    return result


# %% 38.05  Equal endpoints of F
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{0}^{1}(2x - 1)\,dx=7-7=0
# We say “Integrate 2 x minus 1 from 0 to 1. 7 minus 7 equals 0.”
def example_05():
    """Integrate f(x) = 2x − 1 from 0 to 1. Use F(0) = 7."""
    k, d, b, c = 2, 1, -1, 7
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(1) - F(0)
    return result


# %% 38.06  A falling rate
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{0}^{2}(-2x + 3)\,dx=2-0=2
# We say “Integrate minus 2 x plus 3 from 0 to 2. 2 minus 0 equals 2.”
def example_06():
    """Integrate f(x) = −2x + 3 from 0 to 2. Use F(0) = 0."""
    k, d, b, c = -2, 1, 3, 0
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(2) - F(0)
    return result


# %% 38.07  A zero interval
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{2}^{2}(x^2)\,dx=\frac{11}{3}-\frac{11}{3}=0
# We say “Integrate x squared from 2 to 2. Eleven thirds minus eleven thirds equals 0.”
def example_07():
    """Integrate f(x) = x² from 2 to 2. Use F(0) = 1."""
    k, d, b, c = 1, 2, 0, 1
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(2) - F(2)
    return result


# %% 38.08  Backward integration
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{3}^{1}(2x + 1)\,dx=2-12=-10
# We say “Integrate 2 x plus 1 from 3 to 1. 2 minus 12 equals negative 10.”
def example_08():
    """Integrate f(x) = 2x + 1 from 3 to 1. Use F(0) = 0."""
    k, d, b, c = 2, 1, 1, 0
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(1) - F(3)
    return result


# %% 38.09  Negative bounds
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{-3}^{-1}(x)\,dx=6.5-10.5=-4
# We say “Integrate x from negative 3 to negative 1. 6.5 minus 10.5 equals negative 4.”
def example_09():
    """Integrate f(x) = x from -3 to -1. Use F(0) = 6."""
    k, d, b, c = 1, 1, 0, 6
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(-1) - F(-3)
    return result


# %% 38.10  An even rate
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{-1}^{1}(6x^2 + 3)\,dx=4-(-6)=10
# We say “Integrate 6 x squared plus 3 from negative 1 to 1. 4 minus negative 6 equals 10.”
def example_10():
    """Integrate f(x) = 6x² + 3 from -1 to 1. Use F(0) = -1."""
    k, d, b, c = 6, 2, 3, -1
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(1) - F(-1)
    return result


# %% 38.11  Delivery over a time window
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{1}^{5}(2x + 4)\,dx=52-12=40
# We say “Integrate 2 x plus 4 from 1 to 5. 52 minus 12 equals 40.”
def example_11():
    """A pump delivers f(x) liters per minute at minute x. The tank starts with 7 liters. Integrate f(x) = 2x + 4 from 1 to 5. Use F(0) = 7."""
    k, d, b, c = 2, 1, 4, 7
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(5) - F(1)
    return result


# %% 38.12  Position change
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{0}^{2}(3x^2 + 1)\,dx=22-12=10
# We say “Integrate 3 x squared plus 1 from 0 to 2. 22 minus 12 equals 10.”
def example_12():
    """A cart’s velocity is f(x) m/s at second x. Initial position is 12 m. Integrate f(x) = 3x² + 1 from 0 to 2. Use F(0) = 12."""
    k, d, b, c = 3, 2, 1, 12
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(2) - F(0)
    return result


# %% 38.13  Buffer growth
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{1}^{3}(-2x + 8)\,dx=20-12=8
# We say “Integrate minus 2 x plus 8 from 1 to 3. 20 minus 12 equals 8.”
def example_13():
    """A data buffer gains f(x) MB/s at second x. It initially holds 5 MB. Integrate f(x) = −2x + 8 from 1 to 3. Use F(0) = 5."""
    k, d, b, c = -2, 1, 8, 5
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(3) - F(1)
    return result


# %% 38.14  Work on a cart
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{0}^{4}(x + 2)\,dx=16-0=16
# We say “Integrate x plus 2 from 0 to 4. 16 minus 0 equals 16.”
def example_14():
    """Applied force at distance x meters is f(x) newtons. Set the work counter to zero at the origin. Integrate f(x) = x + 2 from 0 to 4. Use F(0) = 0."""
    k, d, b, c = 1, 1, 2, 0
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(4) - F(0)
    return result


# %% 38.15  Production counter
# General notation  \int_l^h f(x)\,dx=F(h)-F(l)
# We say “The integral from low to high of f of x with respect to x equals capital F at the
# upper limit minus capital F at the lower limit.”
# This example      \int_{2}^{7}(5)\,dx=45-20=25
# We say “Integrate 5 from 2 to 7. 45 minus 20 equals 25.”
def example_15():
    """A meter starts at 10 kg and adds 5 kg per hour. Integrate f(x) = 5 from 2 to 7. Use F(0) = 10."""
    k, d, b, c = 0, 1, 5, 10
    def F(x):
        return k*x**(d+1)/(d+1) + b*x + c
    result = F(7) - F(2)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Subtract endpoint squares',
     'question': 'Integrate f(x) = 2x from 1 to 3. Use F(0) = 0.',
     'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
     'substitution': r"\int_{1}^{3}(2x)\,dx=9-1=8",
     'reading': 'The accumulated change from 1 to 3 equals F at 3 minus F at 1.',
     'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
               'endpoint form of the fundamental theorem.',
               'Integration reverses the power rule. Increase the power from 1 to 2 and divide 2 '
               'by 2 to obtain 1.',
               'Integrate the constant rate 0 to get 0x. Include the offset 0. Together the terms '
               'give F(x) = x².',
               'Put 3 into F to get 9. Then put 1 into F to get 1. Use the same function both '
               'times.',
               'Subtract the starting reading. 9 − 1 = 8. The common offset disappears.'],
     'answer': 'The accumulated change is 8.',
     'check': 'Add the change to the starting reading. 1 + 8 recovers 9, the end reading.'},
 2: {'title': 'Cross the origin',
     'question': 'Integrate f(x) = 3x² from -1 to 2. Use F(0) = 0.',
     'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
     'substitution': r"\int_{-1}^{2}(3x^2)\,dx=8-(-1)=9",
     'reading': 'The accumulated change from -1 to 2 equals F at 2 minus F at -1.',
     'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
               'endpoint form of the fundamental theorem.',
               'Integration reverses the power rule. Increase the power from 2 to 3 and divide 3 '
               'by 3 to obtain 1.',
               'Integrate the constant rate 0 to get 0x. Include the offset 0. Together the terms '
               'give F(x) = x³.',
               'Put 2 into F to get 8. Then put -1 into F to get -1. Use the same function both '
               'times.',
               'Subtract the starting reading. 8 − (-1) = 9. The common offset disappears.'],
     'answer': 'The accumulated change is 9.',
     'check': 'Add the change to the starting reading. -1 + 9 recovers 8, the end reading.'},
 3: {'title': 'Odd cancellation',
     'question': 'Integrate f(x) = 4x³ from -2 to 2. Use F(0) = 0.',
     'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
     'substitution': r"\int_{-2}^{2}(4x^3)\,dx=16-16=0",
     'reading': 'The accumulated change from -2 to 2 equals F at 2 minus F at -2.',
     'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
               'endpoint form of the fundamental theorem.',
               'Integration reverses the power rule. Increase the power from 3 to 4 and divide 4 '
               'by 4 to obtain 1.',
               'Integrate the constant rate 0 to get 0x. Include the offset 0. Together the terms '
               'give F(x) = x⁴.',
               'Put 2 into F to get 16. Then put -2 into F to get 16. Use the same function both '
               'times.',
               'Subtract the starting reading. 16 − 16 = 0. The common offset disappears.'],
     'answer': 'The accumulated change is 0.',
     'check': 'Add the change to the starting reading. 16 + 0 recovers 16, the end reading.'},
 4: {'title': 'A constant with offset',
     'question': 'Integrate f(x) = 4 from 2 to 5. Use F(0) = 3.',
     'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
     'substitution': r"\int_{2}^{5}(4)\,dx=23-11=12",
     'reading': 'The accumulated change from 2 to 5 equals F at 5 minus F at 2.',
     'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
               'endpoint form of the fundamental theorem.',
               'Only a constant rate remains. Multiplying that rate by x gives a function whose '
               'derivative is the rate.',
               'Integrate the constant rate 4 to get 4x. Include the offset 3. Together the terms '
               'give F(x) = 4x + 3.',
               'Put 5 into F to get 23. Then put 2 into F to get 11. Use the same function both '
               'times.',
               'Subtract the starting reading. 23 − 11 = 12. The common offset disappears.'],
     'answer': 'The accumulated change is 12.',
     'check': 'Add the change to the starting reading. 11 + 12 recovers 23, the end reading.'},
 5: {'title': 'Equal endpoints of F',
     'question': 'Integrate f(x) = 2x − 1 from 0 to 1. Use F(0) = 7.',
     'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
     'substitution': r"\int_{0}^{1}(2x - 1)\,dx=7-7=0",
     'reading': 'The accumulated change from 0 to 1 equals F at 1 minus F at 0.',
     'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
               'endpoint form of the fundamental theorem.',
               'Integration reverses the power rule. Increase the power from 1 to 2 and divide 2 '
               'by 2 to obtain 1.',
               'Integrate the constant rate -1 to get (-1)x. Include the offset 7. Together the '
               'terms give F(x) = x² − x + 7.',
               'Put 1 into F to get 7. Then put 0 into F to get 7. Use the same function both '
               'times.',
               'Subtract the starting reading. 7 − 7 = 0. The common offset disappears.'],
     'answer': 'The accumulated change is 0.',
     'check': 'Add the change to the starting reading. 7 + 0 recovers 7, the end reading.'},
 6: {'title': 'A falling rate',
     'question': 'Integrate f(x) = −2x + 3 from 0 to 2. Use F(0) = 0.',
     'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
     'substitution': r"\int_{0}^{2}(-2x + 3)\,dx=2-0=2",
     'reading': 'The accumulated change from 0 to 2 equals F at 2 minus F at 0.',
     'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
               'endpoint form of the fundamental theorem.',
               'Integration reverses the power rule. Increase the power from 1 to 2 and divide -2 '
               'by 2 to obtain -1.',
               'Integrate the constant rate 3 to get 3x. Include the offset 0. Together the terms '
               'give F(x) = −x² + 3x.',
               'Put 2 into F to get 2. Then put 0 into F to get 0. Use the same function both '
               'times.',
               'Subtract the starting reading. 2 − 0 = 2. The common offset disappears.'],
     'answer': 'The accumulated change is 2.',
     'check': 'Add the change to the starting reading. 0 + 2 recovers 2, the end reading.'},
 7: {'title': 'A zero interval',
     'question': 'Integrate f(x) = x² from 2 to 2. Use F(0) = 1.',
     'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
     'substitution': r"\int_{2}^{2}(x^2)\,dx=\frac{11}{3}-\frac{11}{3}=0",
     'reading': 'The accumulated change from 2 to 2 equals F at 2 minus F at 2.',
     'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
               'endpoint form of the fundamental theorem.',
               'Integration reverses the power rule. Increase the power from 2 to 3 and divide 1 '
               'by 3 to obtain 0.333333.',
               'Integrate the constant rate 0 to get 0x. Include the offset 1. Together the terms '
               'give F(x) = 1/3x³ + 1.',
               'Put 2 into F to get 3.66667. Then put 2 into F to get 3.66667. Use the same '
               'function both times.',
               'Subtract the starting reading. 3.66667 − 3.66667 = 0. The common offset '
               'disappears.'],
     'answer': 'The accumulated change is 0.',
     'check': 'Add the change to the starting reading. 3.66667 + 0 recovers 3.66667, the end '
              'reading.'},
 8: {'title': 'Backward integration',
     'question': 'Integrate f(x) = 2x + 1 from 3 to 1. Use F(0) = 0.',
     'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
     'substitution': r"\int_{3}^{1}(2x + 1)\,dx=2-12=-10",
     'reading': 'The accumulated change from 3 to 1 equals F at 1 minus F at 3.',
     'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
               'endpoint form of the fundamental theorem.',
               'Integration reverses the power rule. Increase the power from 1 to 2 and divide 2 '
               'by 2 to obtain 1.',
               'Integrate the constant rate 1 to get 1x. Include the offset 0. Together the terms '
               'give F(x) = x² + x.',
               'Put 1 into F to get 2. Then put 3 into F to get 12. Use the same function both '
               'times.',
               'Subtract the starting reading. 2 − 12 = -10. The common offset disappears.'],
     'answer': 'The accumulated change is -10.',
     'check': 'Add the change to the starting reading. 12 + (-10) recovers 2, the end reading.'},
 9: {'title': 'Negative bounds',
     'question': 'Integrate f(x) = x from -3 to -1. Use F(0) = 6.',
     'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
     'substitution': r"\int_{-3}^{-1}(x)\,dx=6.5-10.5=-4",
     'reading': 'The accumulated change from -3 to -1 equals F at -1 minus F at -3.',
     'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
               'endpoint form of the fundamental theorem.',
               'Integration reverses the power rule. Increase the power from 1 to 2 and divide 1 '
               'by 2 to obtain 0.5.',
               'Integrate the constant rate 0 to get 0x. Include the offset 6. Together the terms '
               'give F(x) = 1/2x² + 6.',
               'Put -1 into F to get 6.5. Then put -3 into F to get 10.5. Use the same function '
               'both times.',
               'Subtract the starting reading. 6.5 − 10.5 = -4. The common offset disappears.'],
     'answer': 'The accumulated change is -4.',
     'check': 'Add the change to the starting reading. 10.5 + (-4) recovers 6.5, the end reading.'},
 10: {'title': 'An even rate',
      'question': 'Integrate f(x) = 6x² + 3 from -1 to 1. Use F(0) = -1.',
      'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
      'substitution': r"\int_{-1}^{1}(6x^2 + 3)\,dx=4-(-6)=10",
      'reading': 'The accumulated change from -1 to 1 equals F at 1 minus F at -1.',
      'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
                'endpoint form of the fundamental theorem.',
                'Integration reverses the power rule. Increase the power from 2 to 3 and divide 6 '
                'by 3 to obtain 2.',
                'Integrate the constant rate 3 to get 3x. Include the offset -1. Together the '
                'terms give F(x) = 2x³ + 3x − 1.',
                'Put 1 into F to get 4. Then put -1 into F to get -6. Use the same function both '
                'times.',
                'Subtract the starting reading. 4 − (-6) = 10. The common offset disappears.'],
      'answer': 'The accumulated change is 10.',
      'check': 'Add the change to the starting reading. -6 + 10 recovers 4, the end reading.'},
 11: {'title': 'Delivery over a time window',
      'question': 'A pump delivers f(x) liters per minute at minute x. The tank starts with 7 '
                  'liters. Integrate f(x) = 2x + 4 from 1 to 5. Use F(0) = 7.',
      'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
      'substitution': r"\int_{1}^{5}(2x + 4)\,dx=52-12=40",
      'reading': 'The accumulated change from 1 to 5 equals F at 5 minus F at 1.',
      'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
                'endpoint form of the fundamental theorem.',
                'Integration reverses the power rule. Increase the power from 1 to 2 and divide 2 '
                'by 2 to obtain 1.',
                'Integrate the constant rate 4 to get 4x. Include the offset 7. Together the terms '
                'give F(x) = x² + 4x + 7.',
                'Put 5 into F to get 52. Then put 1 into F to get 12. Use the same function both '
                'times.',
                'Subtract the starting reading. 52 − 12 = 40. The common offset disappears.'],
      'answer': 'The accumulated change is 40 L.',
      'check': 'Add the change to the starting reading. 12 + 40 recovers 52, the end reading.'},
 12: {'title': 'Position change',
      'question': 'A cart’s velocity is f(x) m/s at second x. Initial position is 12 m. Integrate '
                  'f(x) = 3x² + 1 from 0 to 2. Use F(0) = 12.',
      'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
      'substitution': r"\int_{0}^{2}(3x^2 + 1)\,dx=22-12=10",
      'reading': 'The accumulated change from 0 to 2 equals F at 2 minus F at 0.',
      'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
                'endpoint form of the fundamental theorem.',
                'Integration reverses the power rule. Increase the power from 2 to 3 and divide 3 '
                'by 3 to obtain 1.',
                'Integrate the constant rate 1 to get 1x. Include the offset 12. Together the '
                'terms give F(x) = x³ + x + 12.',
                'Put 2 into F to get 22. Then put 0 into F to get 12. Use the same function both '
                'times.',
                'Subtract the starting reading. 22 − 12 = 10. The common offset disappears.'],
      'answer': 'The accumulated change is 10 m.',
      'check': 'Add the change to the starting reading. 12 + 10 recovers 22, the end reading.'},
 13: {'title': 'Buffer growth',
      'question': 'A data buffer gains f(x) MB/s at second x. It initially holds 5 MB. Integrate '
                  'f(x) = −2x + 8 from 1 to 3. Use F(0) = 5.',
      'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
      'substitution': r"\int_{1}^{3}(-2x + 8)\,dx=20-12=8",
      'reading': 'The accumulated change from 1 to 3 equals F at 3 minus F at 1.',
      'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
                'endpoint form of the fundamental theorem.',
                'Integration reverses the power rule. Increase the power from 1 to 2 and divide -2 '
                'by 2 to obtain -1.',
                'Integrate the constant rate 8 to get 8x. Include the offset 5. Together the terms '
                'give F(x) = −x² + 8x + 5.',
                'Put 3 into F to get 20. Then put 1 into F to get 12. Use the same function both '
                'times.',
                'Subtract the starting reading. 20 − 12 = 8. The common offset disappears.'],
      'answer': 'The accumulated change is 8 MB.',
      'check': 'Add the change to the starting reading. 12 + 8 recovers 20, the end reading.'},
 14: {'title': 'Work on a cart',
      'question': 'Applied force at distance x meters is f(x) newtons. Set the work counter to '
                  'zero at the origin. Integrate f(x) = x + 2 from 0 to 4. Use F(0) = 0.',
      'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
      'substitution': r"\int_{0}^{4}(x + 2)\,dx=16-0=16",
      'reading': 'The accumulated change from 0 to 4 equals F at 4 minus F at 0.',
      'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
                'endpoint form of the fundamental theorem.',
                'Integration reverses the power rule. Increase the power from 1 to 2 and divide 1 '
                'by 2 to obtain 0.5.',
                'Integrate the constant rate 2 to get 2x. Include the offset 0. Together the terms '
                'give F(x) = 1/2x² + 2x.',
                'Put 4 into F to get 16. Then put 0 into F to get 0. Use the same function both '
                'times.',
                'Subtract the starting reading. 16 − 0 = 16. The common offset disappears.'],
      'answer': 'The accumulated change is 16 J.',
      'check': 'Add the change to the starting reading. 0 + 16 recovers 16, the end reading.'},
 15: {'title': 'Production counter',
      'question': 'A meter starts at 10 kg and adds 5 kg per hour. Integrate f(x) = 5 from 2 to 7. '
                  'Use F(0) = 10.',
      'notation': r"\int_l^h f(x)\,dx=F(h)-F(l)",
      'substitution': r"\int_{2}^{7}(5)\,dx=45-20=25",
      'reading': 'The accumulated change from 2 to 7 equals F at 7 minus F at 2.',
      'steps': ['The rate is a polynomial, continuous throughout the interval. We may use the '
                'endpoint form of the fundamental theorem.',
                'Only a constant rate remains. Multiplying that rate by x gives a function whose '
                'derivative is the rate.',
                'Integrate the constant rate 5 to get 5x. Include the offset 10. Together the '
                'terms give F(x) = 5x + 10.',
                'Put 7 into F to get 45. Then put 2 into F to get 20. Use the same function both '
                'times.',
                'Subtract the starting reading. 45 − 20 = 25. The common offset disappears.'],
      'answer': 'The accumulated change is 25 kg.',
      'check': 'Add the change to the starting reading. 20 + 25 recovers 45, the end reading.'}}
