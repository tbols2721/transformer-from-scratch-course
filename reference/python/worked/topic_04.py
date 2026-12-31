"""04   Powers and exponents

General notation
We say “X to the power n equals the product of n copies of x.”

This example
We say “Two to the fourth power equals 2 times 2 times 2 times 2, which equals 16.”

OpenStax, Algebra and Trigonometry 2e, §1.2  Exponents and scientific notation
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-2-exponents-and-scientific-notation"

CARD_NOTATION = (
    r"x^n=x\cdot x\cdots x",
    r"2^4=2\cdot 2\cdot 2\cdot 2=16",
)


# %% 04.01  Three factors
# General notation  x^n=\prod_{i=1}^n x
# We say “x to the power n is the product of x for i from 1 through n.”
# This example      2^{3}=2\cdot 2\cdot 2=8
# We say “2 to the power 3 equals 2 times 2 times 2 equals 8.”
def example_01():
    """Evaluate 2 raised to 3."""
    base, exponent = 2, 3
    result = base ** exponent
    return result


# %% 04.02  Even power of a negative
# General notation  x^n=\prod_{i=1}^n x
# We say “x to the power n is the product of x for i from 1 through n.”
# This example      (-2)^{4}=(-2)\cdot (-2)\cdot (-2)\cdot (-2)=16
# We say “negative 2 to the power 4 equals negative 2 times negative 2 times negative 2
# times negative 2 equals 16.”
def example_02():
    """Evaluate (-2) raised to 4."""
    base, exponent = -2, 4
    result = base ** exponent
    return result


# %% 04.03  Odd power of a negative
# General notation  x^n=\prod_{i=1}^n x
# We say “x to the power n is the product of x for i from 1 through n.”
# This example      (-2)^{3}=(-2)\cdot (-2)\cdot (-2)=-8
# We say “negative 2 to the power 3 equals negative 2 times negative 2 times negative 2
# equals negative 8.”
def example_03():
    """Evaluate (-2) raised to 3."""
    base, exponent = -2, 3
    result = base ** exponent
    return result


# %% 04.04  Exponent zero
# General notation  x^0=1,\quad x\ne 0
# We say “For nonzero x, x to the power zero equals one.”
# This example      7^{0}=1
# We say “7 to the power 0 equals 1.”
def example_04():
    """Evaluate 7 raised to 0."""
    base, exponent = 7, 0
    result = base ** exponent
    return result


# %% 04.05  Zero base
# General notation  x^n=\prod_{i=1}^n x
# We say “x to the power n is the product of x for i from 1 through n.”
# This example      0^{3}=0\cdot 0\cdot 0=0
# We say “0 to the power 3 equals 0 times 0 times 0 equals 0.”
def example_05():
    """Evaluate 0 raised to 3."""
    base, exponent = 0, 3
    result = base ** exponent
    return result


# %% 04.06  Repeated shrinkage
# General notation  x^n=\prod_{i=1}^n x
# We say “x to the power n is the product of x for i from 1 through n.”
# This example      0.5^{3}=0.5\cdot 0.5\cdot 0.5=0.125
# We say “0.5 to the power 3 equals 0.5 times 0.5 times 0.5 equals 0.125.”
def example_06():
    """Evaluate 0.5 raised to 3."""
    base, exponent = 0.5, 3
    result = base ** exponent
    return result


# %% 04.07  Reciprocal power
# General notation  x^{-m}=1/x^m
# We say “x to the power negative m equals one divided by x to the power m.”
# This example      10^{-2}=\frac{1}{10\cdot 10}=0.01
# We say “10 to the power negative 2 equals one divided by the product of 10 times 10 equals
# 0.01.”
def example_07():
    """Evaluate 10 raised to -2."""
    base, exponent = 10, -2
    result = base ** exponent
    return result


# %% 04.08  Negative base and exponent
# General notation  x^{-m}=1/x^m
# We say “x to the power negative m equals one divided by x to the power m.”
# This example      (-3)^{-2}=\frac{1}{(-3)\cdot (-3)}\approx 0.111111
# We say “negative 3 to the power negative 2 equals one divided by the product of negative 3
# times negative 3 is about 0.111111.”
def example_08():
    """Evaluate (-3) raised to -2."""
    base, exponent = -3, -2
    result = base ** exponent
    return result


# %% 04.09  Fixed at one
# General notation  x^n=\prod_{i=1}^n x
# We say “x to the power n is the product of x for i from 1 through n.”
# This example      1^{5}=1\cdot 1\cdot 1\cdot 1\cdot 1=1
# We say “1 to the power 5 equals 1 times 1 times 1 times 1 times 1 equals 1.”
def example_09():
    """Evaluate 1 raised to 5."""
    base, exponent = 1, 5
    result = base ** exponent
    return result


# %% 04.10  One factor
# General notation  x^n=\prod_{i=1}^n x
# We say “x to the power n is the product of x for i from 1 through n.”
# This example      4^{1}=4=4
# We say “4 to the power 1 equals 4.”
def example_10():
    """Evaluate 4 raised to 1."""
    base, exponent = 4, 1
    result = base ** exponent
    return result


# %% 04.11  Binary patterns
# General notation  x^n=\prod_{i=1}^n x
# We say “x to the power n is the product of x for i from 1 through n.”
# This example      2^{8}=2\cdot 2\cdot 2\cdot 2\cdot 2\cdot 2\cdot 2\cdot 2=256
# We say “2 to the power 8 equals 2 times 2 times 2 times 2 times 2 times 2 times 2 times 2
# equals 256.”
def example_11():
    """Eight independent bit positions each have two choices. Count the possible strings. Evaluate 2 raised to 8."""
    base, exponent = 2, 8
    result = base ** exponent
    return result


# %% 04.12  Cube volume
# General notation  x^n=\prod_{i=1}^n x
# We say “x to the power n is the product of x for i from 1 through n.”
# This example      3^{3}=3\cdot 3\cdot 3=27
# We say “3 to the power 3 equals 3 times 3 times 3 equals 27.”
def example_12():
    """A cube has three perpendicular edges of 3 cm. Multiply the three lengths. Evaluate 3 raised to 3."""
    base, exponent = 3, 3
    result = base ** exponent
    return result


# %% 04.13  Square display
# General notation  x^n=\prod_{i=1}^n x
# We say “x to the power n is the product of x for i from 1 through n.”
# This example      5^{2}=5\cdot 5=25
# We say “5 to the power 2 equals 5 times 5 equals 25.”
def example_13():
    """A square grid has 5 pixels on each side. Count all pixels. Evaluate 5 raised to 2."""
    base, exponent = 5, 2
    result = base ** exponent
    return result


# %% 04.14  Repeated growth
# General notation  x^n=\prod_{i=1}^n x
# We say “x to the power n is the product of x for i from 1 through n.”
# This example      1.1^{3}=1.1\cdot 1.1\cdot 1.1=1.331
# We say “1.1 to the power 3 equals 1.1 times 1.1 times 1.1 equals 1.331.”
def example_14():
    """An index starts at 1 and rises by 10% each period for three periods. Evaluate 1.1 raised to 3."""
    base, exponent = 1.1, 3
    result = base ** exponent
    return result


# %% 04.15  Repeated halving
# General notation  x^n=\prod_{i=1}^n x
# We say “x to the power n is the product of x for i from 1 through n.”
# This example      0.5^{4}=0.5\cdot 0.5\cdot 0.5\cdot 0.5=0.0625
# We say “0.5 to the power 4 equals 0.5 times 0.5 times 0.5 times 0.5 equals 0.0625.”
def example_15():
    """Each of four filters passes half its input. Find the fraction that remains. Evaluate 0.5 raised to 4."""
    base, exponent = 0.5, 4
    result = base ** exponent
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Three factors',
     'question': 'Evaluate 2 raised to 3.',
     'notation': r"x^n=\prod_{i=1}^n x",
     'substitution': r"2^{3}=2\cdot 2\cdot 2=8",
     'reading': 'The base is 2. Raise it to the power 3.',
     'steps': ['The base is the whole quantity 2. Use the same base at every multiplication.',
               'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
               'exponent asks for 3 factors.',
               'Read these running products in order, starting before the first multiplication. 1 '
               '→ 2 → 4 → 8.',
               'The exponent is positive. Keep the last product after exactly 3 multiplications.',
               'Read the dots at integer exponents only. Find exponent 3 and read its height 8. '
               'Moving one place right multiplies the current height by the base.'],
     'answer': 'The power is 8.',
     'check': 'Increase the exponent by one. The adjacent power is 16, which is also 8 × 2.'},
 2: {'title': 'Even power of a negative',
     'question': 'Evaluate (-2) raised to 4.',
     'notation': r"x^n=\prod_{i=1}^n x",
     'substitution': r"(-2)^{4}=(-2)\cdot (-2)\cdot (-2)\cdot (-2)=16",
     'reading': 'The base is -2. Raise it to the power 4.',
     'steps': ['The base is the whole quantity (-2). Parentheses keep the negative sign inside the '
               'power.',
               'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
               'exponent asks for 4 factors.',
               'Read these running products in order, starting before the first multiplication. 1 '
               '→ -2 → 4 → -8 → 16.',
               'The exponent is positive. Keep the last product after exactly 4 multiplications.',
               'Read the dots at integer exponents only. Find exponent 4 and read its height 16. '
               'Moving one place right multiplies the current height by the base.'],
     'answer': 'The power is 16.',
     'check': 'Increase the exponent by one. The adjacent power is -32, which is also 16 × (-2).'},
 3: {'title': 'Odd power of a negative',
     'question': 'Evaluate (-2) raised to 3.',
     'notation': r"x^n=\prod_{i=1}^n x",
     'substitution': r"(-2)^{3}=(-2)\cdot (-2)\cdot (-2)=-8",
     'reading': 'The base is -2. Raise it to the power 3.',
     'steps': ['The base is the whole quantity (-2). Parentheses keep the negative sign inside the '
               'power.',
               'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
               'exponent asks for 3 factors.',
               'Read these running products in order, starting before the first multiplication. 1 '
               '→ -2 → 4 → -8.',
               'The exponent is positive. Keep the last product after exactly 3 multiplications.',
               'Read the dots at integer exponents only. Find exponent 3 and read its height -8. '
               'Moving one place right multiplies the current height by the base.'],
     'answer': 'The power is -8.',
     'check': 'Increase the exponent by one. The adjacent power is 16, which is also -8 × (-2).'},
 4: {'title': 'Exponent zero',
     'question': 'Evaluate 7 raised to 0.',
     'notation': r"x^0=1,\quad x\ne 0",
     'substitution': r"7^{0}=1",
     'reading': 'The base is 7. Raise it to the power 0.',
     'steps': ['The base is the whole quantity 7. Use the same base at every multiplication.',
               'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
               'exponent asks for 0 factors.',
               'Read these running products in order, starting before the first multiplication. 1.',
               'No factors were requested. The empty product leaves the initial 1 unchanged.',
               'Read the dots at integer exponents only. Find exponent 0 and read its height 1. '
               'Moving one place right multiplies the current height by the base.'],
     'answer': 'The power is 1.',
     'check': 'Increase the exponent by one. The adjacent power is 7, which is also 1 × 7.'},
 5: {'title': 'Zero base',
     'question': 'Evaluate 0 raised to 3.',
     'notation': r"x^n=\prod_{i=1}^n x",
     'substitution': r"0^{3}=0\cdot 0\cdot 0=0",
     'reading': 'The base is 0. Raise it to the power 3.',
     'steps': ['The base is the whole quantity 0. Use the same base at every multiplication.',
               'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
               'exponent asks for 3 factors.',
               'Read these running products in order, starting before the first multiplication. 1 '
               '→ 0 → 0 → 0.',
               'The exponent is positive. Keep the last product after exactly 3 multiplications.',
               'Read the dots at integer exponents only. Find exponent 3 and read its height 0. '
               'Zero raised to zero is outside this example.'],
     'answer': 'The power is 0.',
     'check': 'Increase the exponent by one. The adjacent power is 0, which is also 0 × 0.'},
 6: {'title': 'Repeated shrinkage',
     'question': 'Evaluate 0.5 raised to 3.',
     'notation': r"x^n=\prod_{i=1}^n x",
     'substitution': r"0.5^{3}=0.5\cdot 0.5\cdot 0.5=0.125",
     'reading': 'The base is 0.5. Raise it to the power 3.',
     'steps': ['The base is the whole quantity 0.5. Use the same base at every multiplication.',
               'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
               'exponent asks for 3 factors.',
               'Read these running products in order, starting before the first multiplication. 1 '
               '→ 0.5 → 0.25 → 0.125.',
               'The exponent is positive. Keep the last product after exactly 3 multiplications.',
               'Read the dots at integer exponents only. Find exponent 3 and read its height '
               '0.125. Moving one place right multiplies the current height by the base.'],
     'answer': 'The power is 0.125.',
     'check': 'Increase the exponent by one. The adjacent power is 0.0625, which is also 0.125 × '
              '0.5.'},
 7: {'title': 'Reciprocal power',
     'question': 'Evaluate 10 raised to -2.',
     'notation': r"x^{-m}=1/x^m",
     'substitution': r"10^{-2}=\frac{1}{10\cdot 10}=0.01",
     'reading': 'The base is 10. Raise it to the power -2.',
     'steps': ['The base is the whole quantity 10. Use the same base at every multiplication.',
               'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
               'exponent asks for 2 factors.',
               'Read these running products in order, starting before the first multiplication. 1 '
               '→ 10 → 100.',
               'The exponent is negative. Take the reciprocal of 100. The denominator must be '
               'nonzero.',
               'Read the dots at integer exponents only. Find exponent -2 and read its height '
               '0.01. Moving one place right multiplies the current height by the base.'],
     'answer': 'The power is 0.01.',
     'check': 'Increase the exponent by one. The adjacent power is 0.1, which is also 0.01 × 10.'},
 8: {'title': 'Negative base and exponent',
     'question': 'Evaluate (-3) raised to -2.',
     'notation': r"x^{-m}=1/x^m",
     'substitution': r"(-3)^{-2}=\frac{1}{(-3)\cdot (-3)}\approx 0.111111",
     'reading': 'The base is -3. Raise it to the power -2.',
     'steps': ['The base is the whole quantity (-3). Parentheses keep the negative sign inside the '
               'power.',
               'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
               'exponent asks for 2 factors.',
               'Read these running products in order, starting before the first multiplication. 1 '
               '→ -3 → 9.',
               'The exponent is negative. Take the reciprocal of 9. The denominator must be '
               'nonzero.',
               'Read the dots at integer exponents only. Find exponent -2 and read its height '
               '0.111111. Moving one place right multiplies the current height by the base.'],
     'answer': 'The power is 0.111111.',
     'check': 'Increase the exponent by one. The adjacent power is -0.333333, which is also '
              '0.111111 × (-3).'},
 9: {'title': 'Fixed at one',
     'question': 'Evaluate 1 raised to 5.',
     'notation': r"x^n=\prod_{i=1}^n x",
     'substitution': r"1^{5}=1\cdot 1\cdot 1\cdot 1\cdot 1=1",
     'reading': 'The base is 1. Raise it to the power 5.',
     'steps': ['The base is the whole quantity 1. Use the same base at every multiplication.',
               'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
               'exponent asks for 5 factors.',
               'Read these running products in order, starting before the first multiplication. 1 '
               '→ 1 → 1 → 1 → 1 → 1.',
               'The exponent is positive. Keep the last product after exactly 5 multiplications.',
               'Read the dots at integer exponents only. Find exponent 5 and read its height 1. '
               'Moving one place right multiplies the current height by the base.'],
     'answer': 'The power is 1.',
     'check': 'Increase the exponent by one. The adjacent power is 1, which is also 1 × 1.'},
 10: {'title': 'One factor',
      'question': 'Evaluate 4 raised to 1.',
      'notation': r"x^n=\prod_{i=1}^n x",
      'substitution': r"4^{1}=4=4",
      'reading': 'The base is 4. Raise it to the power 1.',
      'steps': ['The base is the whole quantity 4. Use the same base at every multiplication.',
                'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
                'exponent asks for 1 factors.',
                'Read these running products in order, starting before the first multiplication. 1 '
                '→ 4.',
                'The exponent is positive. Keep the last product after exactly 1 multiplications.',
                'Read the dots at integer exponents only. Find exponent 1 and read its height 4. '
                'Moving one place right multiplies the current height by the base.'],
      'answer': 'The power is 4.',
      'check': 'Increase the exponent by one. The adjacent power is 16, which is also 4 × 4.'},
 11: {'title': 'Binary patterns',
      'question': 'Eight independent bit positions each have two choices. Count the possible '
                  'strings. Evaluate 2 raised to 8.',
      'notation': r"x^n=\prod_{i=1}^n x",
      'substitution': r"2^{8}=2\cdot 2\cdot 2\cdot 2\cdot 2\cdot 2\cdot 2\cdot 2=256",
      'reading': 'The base is 2. Raise it to the power 8.',
      'steps': ['The base is the whole quantity 2. Use the same base at every multiplication.',
                'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
                'exponent asks for 8 factors.',
                'Read these running products in order, starting before the first multiplication. 1 '
                '→ 2 → 4 → 8 → 16 → 32 → 64 → 128 → 256.',
                'The exponent is positive. Keep the last product after exactly 8 multiplications.',
                'Read the dots at integer exponents only. Find exponent 8 and read its height 256. '
                'Moving one place right multiplies the current height by the base.'],
      'answer': 'The power is 256 strings.',
      'check': 'Increase the exponent by one. The adjacent power is 512, which is also 256 × 2.'},
 12: {'title': 'Cube volume',
      'question': 'A cube has three perpendicular edges of 3 cm. Multiply the three lengths. '
                  'Evaluate 3 raised to 3.',
      'notation': r"x^n=\prod_{i=1}^n x",
      'substitution': r"3^{3}=3\cdot 3\cdot 3=27",
      'reading': 'The base is 3. Raise it to the power 3.',
      'steps': ['The base is the whole quantity 3. Use the same base at every multiplication.',
                'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
                'exponent asks for 3 factors.',
                'Read these running products in order, starting before the first multiplication. 1 '
                '→ 3 → 9 → 27.',
                'The exponent is positive. Keep the last product after exactly 3 multiplications.',
                'Read the dots at integer exponents only. Find exponent 3 and read its height 27. '
                'Moving one place right multiplies the current height by the base.'],
      'answer': 'The power is 27 cm³.',
      'check': 'Increase the exponent by one. The adjacent power is 81, which is also 27 × 3.'},
 13: {'title': 'Square display',
      'question': 'A square grid has 5 pixels on each side. Count all pixels. Evaluate 5 raised to '
                  '2.',
      'notation': r"x^n=\prod_{i=1}^n x",
      'substitution': r"5^{2}=5\cdot 5=25",
      'reading': 'The base is 5. Raise it to the power 2.',
      'steps': ['The base is the whole quantity 5. Use the same base at every multiplication.',
                'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
                'exponent asks for 2 factors.',
                'Read these running products in order, starting before the first multiplication. 1 '
                '→ 5 → 25.',
                'The exponent is positive. Keep the last product after exactly 2 multiplications.',
                'Read the dots at integer exponents only. Find exponent 2 and read its height 25. '
                'Moving one place right multiplies the current height by the base.'],
      'answer': 'The power is 25 pixels.',
      'check': 'Increase the exponent by one. The adjacent power is 125, which is also 25 × 5.'},
 14: {'title': 'Repeated growth',
      'question': 'An index starts at 1 and rises by 10% each period for three periods. Evaluate '
                  '1.1 raised to 3.',
      'notation': r"x^n=\prod_{i=1}^n x",
      'substitution': r"1.1^{3}=1.1\cdot 1.1\cdot 1.1=1.331",
      'reading': 'The base is 1.1. Raise it to the power 3.',
      'steps': ['The base is the whole quantity 1.1. Use the same base at every multiplication.',
                'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
                'exponent asks for 3 factors.',
                'Read these running products in order, starting before the first multiplication. 1 '
                '→ 1.1 → 1.21 → 1.331.',
                'The exponent is positive. Keep the last product after exactly 3 multiplications.',
                'Read the dots at integer exponents only. Find exponent 3 and read its height '
                '1.331. Moving one place right multiplies the current height by the base.'],
      'answer': 'The power is 1.331 times the start.',
      'check': 'Increase the exponent by one. The adjacent power is 1.4641, which is also 1.331 × '
               '1.1.'},
 15: {'title': 'Repeated halving',
      'question': 'Each of four filters passes half its input. Find the fraction that remains. '
                  'Evaluate 0.5 raised to 4.',
      'notation': r"x^n=\prod_{i=1}^n x",
      'substitution': r"0.5^{4}=0.5\cdot 0.5\cdot 0.5\cdot 0.5=0.0625",
      'reading': 'The base is 0.5. Raise it to the power 4.',
      'steps': ['The base is the whole quantity 0.5. Use the same base at every multiplication.',
                'Begin with 1. Multiplication by 1 leaves a number unchanged. The magnitude of the '
                'exponent asks for 4 factors.',
                'Read these running products in order, starting before the first multiplication. 1 '
                '→ 0.5 → 0.25 → 0.125 → 0.0625.',
                'The exponent is positive. Keep the last product after exactly 4 multiplications.',
                'Read the dots at integer exponents only. Find exponent 4 and read its height '
                '0.0625. Moving one place right multiplies the current height by the base.'],
      'answer': 'The power is 0.0625 of the input.',
      'check': 'Increase the exponent by one. The adjacent power is 0.03125, which is also 0.0625 '
               '× 0.5.'}}
