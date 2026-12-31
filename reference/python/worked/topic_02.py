"""02   Function notation

General notation
We say “The function f maps capital X to capital Y. Each input x maps to f of x.”

This example
We say “f of x equals x squared. f of negative 3 equals the square of negative 3, which is 9. f of 3 is also 9.”

Levin, Discrete Mathematics, Functions
"""

SOURCE = "https://discrete.openmathbooks.org/dmoi4/sec_structures-functions.html"

CARD_NOTATION = (
    r"f:X\to Y,\qquad x\mapsto f(x)",
    r"f(x)=x^2,\quad f(-3)=(-3)^2=9=f(3)",
)


# %% 02.01  Square a positive input
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(3)=1\cdot 3^2+0\cdot 3+0=9
# We say “f of 3 equals 1 times the square of 3 plus 0 times 3 plus 0. The result equals 9.”
def example_01():
    """Evaluate f(3) for f(x) = x²."""
    x = 3
    result = 1 * x**2 + 0 * x + 0
    return result


# %% 02.02  Square a negative input
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(-3)=1\cdot (-3)^2+0\cdot (-3)+0=9
# We say “f of negative 3 equals 1 times the square of negative 3 plus 0 times negative 3
# plus 0. The result equals 9.”
def example_02():
    """Evaluate f(-3) for f(x) = x²."""
    x = -3
    result = 1 * x**2 + 0 * x + 0
    return result


# %% 02.03  Scale and shift
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(4)=0\cdot 4^2+2\cdot 4+3=11
# We say “f of 4 equals 0 times the square of 4 plus 2 times 4 plus 3. The result equals
# 11.”
def example_03():
    """Evaluate f(4) for f(x) = 2x + 3."""
    x = 4
    result = 0 * x**2 + 2 * x + 3
    return result


# %% 02.04  A constant output
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(-2)=0\cdot (-2)^2+0\cdot (-2)+7=7
# We say “f of negative 2 equals 0 times the square of negative 2 plus 0 times negative 2
# plus 7. The result equals 7.”
def example_04():
    """Evaluate f(-2) for f(x) = 7."""
    x = -2
    result = 0 * x**2 + 0 * x + 7
    return result


# %% 02.05  A repeated root
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(1)=1\cdot 1^2+(-2)\cdot 1+1=0
# We say “f of 1 equals 1 times the square of 1 plus negative 2 times 1 plus 1. The result
# equals 0.”
def example_05():
    """Evaluate f(1) for f(x) = x² − 2x + 1."""
    x = 1
    result = 1 * x**2 + -2 * x + 1
    return result


# %% 02.06  An inverted parabola
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(2)=(-1)\cdot 2^2+0\cdot 2+4=0
# We say “f of 2 equals negative 1 times the square of 2 plus 0 times 2 plus 4. The result
# equals 0.”
def example_06():
    """Evaluate f(2) for f(x) = −x² + 4."""
    x = 2
    result = -1 * x**2 + 0 * x + 4
    return result


# %% 02.07  Two moving terms
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(-2)=2\cdot (-2)^2+1\cdot (-2)+0=6
# We say “f of negative 2 equals 2 times the square of negative 2 plus 1 times negative 2
# plus 0. The result equals 6.”
def example_07():
    """Evaluate f(-2) for f(x) = 2x² + x."""
    x = -2
    result = 2 * x**2 + 1 * x + 0
    return result


# %% 02.08  Two negative signs
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(-1)=0\cdot (-1)^2+(-3)\cdot (-1)+1=4
# We say “f of negative 1 equals 0 times the square of negative 1 plus negative 3 times
# negative 1 plus 1. The result equals 4.”
def example_08():
    """Evaluate f(-1) for f(x) = −3x + 1."""
    x = -1
    result = 0 * x**2 + -3 * x + 1
    return result


# %% 02.09  Input zero
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(0)=1\cdot 0^2+0\cdot 0+1=1
# We say “f of 0 equals 1 times the square of 0 plus 0 times 0 plus 1. The result equals 1.”
def example_09():
    """Evaluate f(0) for f(x) = x² + 1."""
    x = 0
    result = 1 * x**2 + 0 * x + 1
    return result


# %% 02.10  A fractional input
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(0.5)=1\cdot 0.5^2+(-1)\cdot 0.5+(-2)=-2.25
# We say “f of 0.5 equals 1 times the square of 0.5 plus negative 1 times 0.5 plus negative
# 2. The result equals negative 2.25.”
def example_10():
    """Evaluate f(0.5) for f(x) = x² − x − 2."""
    x = 0.5
    result = 1 * x**2 + -1 * x + -2
    return result


# %% 02.11  Floor tiles
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(6)=1\cdot 6^2+0\cdot 6+0=36
# We say “f of 6 equals 1 times the square of 6 plus 0 times 6 plus 0. The result equals
# 36.”
def example_11():
    """A square floor has side 6 m. Its area is side times side. Evaluate f(6) for f(x) = x²."""
    x = 6
    result = 1 * x**2 + 0 * x + 0
    return result


# %% 02.12  Temperature display
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(20)=0\cdot 20^2+1.8\cdot 20+32=68
# We say “f of 20 equals 0 times the square of 20 plus 1.8 times 20 plus 32. The result
# equals 68.”
def example_12():
    """A display converts Celsius to Fahrenheit. Multiply by 1.8 and add 32. The input is 20 °C. Evaluate f(20) for f(x) = 1.8x + 32."""
    x = 20
    result = 0 * x**2 + 1.8 * x + 32
    return result


# %% 02.13  Delivery quote
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(3)=0\cdot 3^2+4\cdot 3+9=21
# We say “f of 3 equals 0 times the square of 3 plus 4 times 3 plus 9. The result equals
# 21.”
def example_13():
    """A delivery costs 9 dollars plus 4 dollars per box. Ship 3 boxes. Evaluate f(3) for f(x) = 4x + 9."""
    x = 3
    result = 0 * x**2 + 4 * x + 9
    return result


# %% 02.14  Audio length
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(7)=0\cdot 7^2+60\cdot 7+0=420
# We say “f of 7 equals 0 times the square of 7 plus 60 times 7 plus 0. The result equals
# 420.”
def example_14():
    """An audio file lasts 7 minutes. Each minute has 60 seconds. Evaluate f(7) for f(x) = 60x."""
    x = 7
    result = 0 * x**2 + 60 * x + 0
    return result


# %% 02.15  Two square panels
# General notation  f(x)=ax^2+bx+c
# We say “f of x equals a times x squared, plus b times x, plus c.”
# This example      f(5)=2\cdot 5^2+0\cdot 5+0=50
# We say “f of 5 equals 2 times the square of 5 plus 0 times 5 plus 0. The result equals
# 50.”
def example_15():
    """Two square panels each have side 5 cm. Find their combined area. Evaluate f(5) for f(x) = 2x²."""
    x = 5
    result = 2 * x**2 + 0 * x + 0
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Square a positive input',
     'question': 'Evaluate f(3) for f(x) = x².',
     'notation': r"f(x)=ax^2+bx+c",
     'substitution': r"f(3)=1\cdot 3^2+0\cdot 3+0=9",
     'reading': 'F of 3 is the output when every x in the rule is replaced by 3.',
     'steps': ['Identify the input x = 3. The numbers 1, 0 and 0 are fixed coefficients. A zero '
               'coefficient removes that term.',
               'Square the input before using the first coefficient. 3 × 3 = 9. Multiplying by 1 '
               'gives 9.',
               'The linear term uses the original input. Compute 0 × 3 = 0.',
               'Add the two variable terms to get 9. Now add the fixed offset 0 once.',
               'Find 3 on the horizontal axis. Move vertically to the marked point. Read across to '
               'the output axis at 9. This pair belongs to the graph.'],
     'answer': 'f(3) = 9.',
     'check': 'Factor out x from the first two terms. (1 × 3 + 0) × 3 + 0 gives 9 again.'},
 2: {'title': 'Square a negative input',
     'question': 'Evaluate f(-3) for f(x) = x².',
     'notation': r"f(x)=ax^2+bx+c",
     'substitution': r"f(-3)=1\cdot (-3)^2+0\cdot (-3)+0=9",
     'reading': 'F of -3 is the output when every x in the rule is replaced by -3.',
     'steps': ['Identify the input x = -3. The numbers 1, 0 and 0 are fixed coefficients. A zero '
               'coefficient removes that term.',
               'Square the input before using the first coefficient. (-3) × (-3) = 9. Multiplying '
               'by 1 gives 9.',
               'The linear term uses the original input. Compute 0 × (-3) = 0.',
               'Add the two variable terms to get 9. Now add the fixed offset 0 once.',
               'Find -3 on the horizontal axis. Move vertically to the marked point. Read across '
               'to the output axis at 9. This pair belongs to the graph.'],
     'answer': 'f(-3) = 9.',
     'check': 'Factor out x from the first two terms. (1 × (-3) + 0) × (-3) + 0 gives 9 again.'},
 3: {'title': 'Scale and shift',
     'question': 'Evaluate f(4) for f(x) = 2x + 3.',
     'notation': r"f(x)=ax^2+bx+c",
     'substitution': r"f(4)=0\cdot 4^2+2\cdot 4+3=11",
     'reading': 'F of 4 is the output when every x in the rule is replaced by 4.',
     'steps': ['Identify the input x = 4. The numbers 0, 2 and 3 are fixed coefficients. A zero '
               'coefficient removes that term.',
               'Square the input before using the first coefficient. 4 × 4 = 16. Multiplying by 0 '
               'gives 0.',
               'The linear term uses the original input. Compute 2 × 4 = 8.',
               'Add the two variable terms to get 8. Now add the fixed offset 3 once.',
               'Find 4 on the horizontal axis. Move vertically to the marked point. Read across to '
               'the output axis at 11. This pair belongs to the graph.'],
     'answer': 'f(4) = 11.',
     'check': 'Factor out x from the first two terms. (0 × 4 + 2) × 4 + 3 gives 11 again.'},
 4: {'title': 'A constant output',
     'question': 'Evaluate f(-2) for f(x) = 7.',
     'notation': r"f(x)=ax^2+bx+c",
     'substitution': r"f(-2)=0\cdot (-2)^2+0\cdot (-2)+7=7",
     'reading': 'F of -2 is the output when every x in the rule is replaced by -2.',
     'steps': ['Identify the input x = -2. The numbers 0, 0 and 7 are fixed coefficients. A zero '
               'coefficient removes that term.',
               'Square the input before using the first coefficient. (-2) × (-2) = 4. Multiplying '
               'by 0 gives 0.',
               'The linear term uses the original input. Compute 0 × (-2) = 0.',
               'Add the two variable terms to get 0. Now add the fixed offset 7 once.',
               'Find -2 on the horizontal axis. Move vertically to the marked point. Read across '
               'to the output axis at 7. This pair belongs to the graph.'],
     'answer': 'f(-2) = 7.',
     'check': 'Factor out x from the first two terms. (0 × (-2) + 0) × (-2) + 7 gives 7 again.'},
 5: {'title': 'A repeated root',
     'question': 'Evaluate f(1) for f(x) = x² − 2x + 1.',
     'notation': r"f(x)=ax^2+bx+c",
     'substitution': r"f(1)=1\cdot 1^2+(-2)\cdot 1+1=0",
     'reading': 'F of 1 is the output when every x in the rule is replaced by 1.',
     'steps': ['Identify the input x = 1. The numbers 1, -2 and 1 are fixed coefficients. A zero '
               'coefficient removes that term.',
               'Square the input before using the first coefficient. 1 × 1 = 1. Multiplying by 1 '
               'gives 1.',
               'The linear term uses the original input. Compute (-2) × 1 = -2.',
               'Add the two variable terms to get -1. Now add the fixed offset 1 once.',
               'Find 1 on the horizontal axis. Move vertically to the marked point. Read across to '
               'the output axis at 0. This pair belongs to the graph.'],
     'answer': 'f(1) = 0.',
     'check': 'Factor out x from the first two terms. (1 × 1 + (-2)) × 1 + 1 gives 0 again.'},
 6: {'title': 'An inverted parabola',
     'question': 'Evaluate f(2) for f(x) = −x² + 4.',
     'notation': r"f(x)=ax^2+bx+c",
     'substitution': r"f(2)=(-1)\cdot 2^2+0\cdot 2+4=0",
     'reading': 'F of 2 is the output when every x in the rule is replaced by 2.',
     'steps': ['Identify the input x = 2. The numbers -1, 0 and 4 are fixed coefficients. A zero '
               'coefficient removes that term.',
               'Square the input before using the first coefficient. 2 × 2 = 4. Multiplying by -1 '
               'gives -4.',
               'The linear term uses the original input. Compute 0 × 2 = 0.',
               'Add the two variable terms to get -4. Now add the fixed offset 4 once.',
               'Find 2 on the horizontal axis. Move vertically to the marked point. Read across to '
               'the output axis at 0. This pair belongs to the graph.'],
     'answer': 'f(2) = 0.',
     'check': 'Factor out x from the first two terms. (-1 × 2 + 0) × 2 + 4 gives 0 again.'},
 7: {'title': 'Two moving terms',
     'question': 'Evaluate f(-2) for f(x) = 2x² + x.',
     'notation': r"f(x)=ax^2+bx+c",
     'substitution': r"f(-2)=2\cdot (-2)^2+1\cdot (-2)+0=6",
     'reading': 'F of -2 is the output when every x in the rule is replaced by -2.',
     'steps': ['Identify the input x = -2. The numbers 2, 1 and 0 are fixed coefficients. A zero '
               'coefficient removes that term.',
               'Square the input before using the first coefficient. (-2) × (-2) = 4. Multiplying '
               'by 2 gives 8.',
               'The linear term uses the original input. Compute 1 × (-2) = -2.',
               'Add the two variable terms to get 6. Now add the fixed offset 0 once.',
               'Find -2 on the horizontal axis. Move vertically to the marked point. Read across '
               'to the output axis at 6. This pair belongs to the graph.'],
     'answer': 'f(-2) = 6.',
     'check': 'Factor out x from the first two terms. (2 × (-2) + 1) × (-2) + 0 gives 6 again.'},
 8: {'title': 'Two negative signs',
     'question': 'Evaluate f(-1) for f(x) = −3x + 1.',
     'notation': r"f(x)=ax^2+bx+c",
     'substitution': r"f(-1)=0\cdot (-1)^2+(-3)\cdot (-1)+1=4",
     'reading': 'F of -1 is the output when every x in the rule is replaced by -1.',
     'steps': ['Identify the input x = -1. The numbers 0, -3 and 1 are fixed coefficients. A zero '
               'coefficient removes that term.',
               'Square the input before using the first coefficient. (-1) × (-1) = 1. Multiplying '
               'by 0 gives 0.',
               'The linear term uses the original input. Compute (-3) × (-1) = 3.',
               'Add the two variable terms to get 3. Now add the fixed offset 1 once.',
               'Find -1 on the horizontal axis. Move vertically to the marked point. Read across '
               'to the output axis at 4. This pair belongs to the graph.'],
     'answer': 'f(-1) = 4.',
     'check': 'Factor out x from the first two terms. (0 × (-1) + (-3)) × (-1) + 1 gives 4 again.'},
 9: {'title': 'Input zero',
     'question': 'Evaluate f(0) for f(x) = x² + 1.',
     'notation': r"f(x)=ax^2+bx+c",
     'substitution': r"f(0)=1\cdot 0^2+0\cdot 0+1=1",
     'reading': 'F of 0 is the output when every x in the rule is replaced by 0.',
     'steps': ['Identify the input x = 0. The numbers 1, 0 and 1 are fixed coefficients. A zero '
               'coefficient removes that term.',
               'Square the input before using the first coefficient. 0 × 0 = 0. Multiplying by 1 '
               'gives 0.',
               'The linear term uses the original input. Compute 0 × 0 = 0.',
               'Add the two variable terms to get 0. Now add the fixed offset 1 once.',
               'Find 0 on the horizontal axis. Move vertically to the marked point. Read across to '
               'the output axis at 1. This pair belongs to the graph.'],
     'answer': 'f(0) = 1.',
     'check': 'Factor out x from the first two terms. (1 × 0 + 0) × 0 + 1 gives 1 again.'},
 10: {'title': 'A fractional input',
      'question': 'Evaluate f(0.5) for f(x) = x² − x − 2.',
      'notation': r"f(x)=ax^2+bx+c",
      'substitution': r"f(0.5)=1\cdot 0.5^2+(-1)\cdot 0.5+(-2)=-2.25",
      'reading': 'F of 0.5 is the output when every x in the rule is replaced by 0.5.',
      'steps': ['Identify the input x = 0.5. The numbers 1, -1 and -2 are fixed coefficients. A '
                'zero coefficient removes that term.',
                'Square the input before using the first coefficient. 0.5 × 0.5 = 0.25. '
                'Multiplying by 1 gives 0.25.',
                'The linear term uses the original input. Compute (-1) × 0.5 = -0.5.',
                'Add the two variable terms to get -0.25. Now add the fixed offset -2 once.',
                'Find 0.5 on the horizontal axis. Move vertically to the marked point. Read across '
                'to the output axis at -2.25. This pair belongs to the graph.'],
      'answer': 'f(0.5) = -2.25.',
      'check': 'Factor out x from the first two terms. (1 × 0.5 + (-1)) × 0.5 + (-2) gives -2.25 '
               'again.'},
 11: {'title': 'Floor tiles',
      'question': 'A square floor has side 6 m. Its area is side times side. Evaluate f(6) for '
                  'f(x) = x².',
      'notation': r"f(x)=ax^2+bx+c",
      'substitution': r"f(6)=1\cdot 6^2+0\cdot 6+0=36",
      'reading': 'F of 6 is the output when every x in the rule is replaced by 6.',
      'steps': ['Identify the input x = 6. The numbers 1, 0 and 0 are fixed coefficients. A zero '
                'coefficient removes that term.',
                'Square the input before using the first coefficient. 6 × 6 = 36. Multiplying by 1 '
                'gives 36.',
                'The linear term uses the original input. Compute 0 × 6 = 0.',
                'Add the two variable terms to get 36. Now add the fixed offset 0 once.',
                'Find 6 on the horizontal axis. Move vertically to the marked point. Read across '
                'to the output axis at 36. This pair belongs to the graph.'],
      'answer': 'f(6) = 36 m².',
      'check': 'Factor out x from the first two terms. (1 × 6 + 0) × 6 + 0 gives 36 again.'},
 12: {'title': 'Temperature display',
      'question': 'A display converts Celsius to Fahrenheit. Multiply by 1.8 and add 32. The input '
                  'is 20 °C. Evaluate f(20) for f(x) = 1.8x + 32.',
      'notation': r"f(x)=ax^2+bx+c",
      'substitution': r"f(20)=0\cdot 20^2+1.8\cdot 20+32=68",
      'reading': 'F of 20 is the output when every x in the rule is replaced by 20.',
      'steps': ['Identify the input x = 20. The numbers 0, 1.8 and 32 are fixed coefficients. A '
                'zero coefficient removes that term.',
                'Square the input before using the first coefficient. 20 × 20 = 400. Multiplying '
                'by 0 gives 0.',
                'The linear term uses the original input. Compute 1.8 × 20 = 36.',
                'Add the two variable terms to get 36. Now add the fixed offset 32 once.',
                'Find 20 on the horizontal axis. Move vertically to the marked point. Read across '
                'to the output axis at 68. This pair belongs to the graph.'],
      'answer': 'f(20) = 68 °F.',
      'check': 'Factor out x from the first two terms. (0 × 20 + 1.8) × 20 + 32 gives 68 again.'},
 13: {'title': 'Delivery quote',
      'question': 'A delivery costs 9 dollars plus 4 dollars per box. Ship 3 boxes. Evaluate f(3) '
                  'for f(x) = 4x + 9.',
      'notation': r"f(x)=ax^2+bx+c",
      'substitution': r"f(3)=0\cdot 3^2+4\cdot 3+9=21",
      'reading': 'F of 3 is the output when every x in the rule is replaced by 3.',
      'steps': ['Identify the input x = 3. The numbers 0, 4 and 9 are fixed coefficients. A zero '
                'coefficient removes that term.',
                'Square the input before using the first coefficient. 3 × 3 = 9. Multiplying by 0 '
                'gives 0.',
                'The linear term uses the original input. Compute 4 × 3 = 12.',
                'Add the two variable terms to get 12. Now add the fixed offset 9 once.',
                'Find 3 on the horizontal axis. Move vertically to the marked point. Read across '
                'to the output axis at 21. This pair belongs to the graph.'],
      'answer': 'f(3) = 21 dollars.',
      'check': 'Factor out x from the first two terms. (0 × 3 + 4) × 3 + 9 gives 21 again.'},
 14: {'title': 'Audio length',
      'question': 'An audio file lasts 7 minutes. Each minute has 60 seconds. Evaluate f(7) for '
                  'f(x) = 60x.',
      'notation': r"f(x)=ax^2+bx+c",
      'substitution': r"f(7)=0\cdot 7^2+60\cdot 7+0=420",
      'reading': 'F of 7 is the output when every x in the rule is replaced by 7.',
      'steps': ['Identify the input x = 7. The numbers 0, 60 and 0 are fixed coefficients. A zero '
                'coefficient removes that term.',
                'Square the input before using the first coefficient. 7 × 7 = 49. Multiplying by 0 '
                'gives 0.',
                'The linear term uses the original input. Compute 60 × 7 = 420.',
                'Add the two variable terms to get 420. Now add the fixed offset 0 once.',
                'Find 7 on the horizontal axis. Move vertically to the marked point. Read across '
                'to the output axis at 420. This pair belongs to the graph.'],
      'answer': 'f(7) = 420 seconds.',
      'check': 'Factor out x from the first two terms. (0 × 7 + 60) × 7 + 0 gives 420 again.'},
 15: {'title': 'Two square panels',
      'question': 'Two square panels each have side 5 cm. Find their combined area. Evaluate f(5) '
                  'for f(x) = 2x².',
      'notation': r"f(x)=ax^2+bx+c",
      'substitution': r"f(5)=2\cdot 5^2+0\cdot 5+0=50",
      'reading': 'F of 5 is the output when every x in the rule is replaced by 5.',
      'steps': ['Identify the input x = 5. The numbers 2, 0 and 0 are fixed coefficients. A zero '
                'coefficient removes that term.',
                'Square the input before using the first coefficient. 5 × 5 = 25. Multiplying by 2 '
                'gives 50.',
                'The linear term uses the original input. Compute 0 × 5 = 0.',
                'Add the two variable terms to get 50. Now add the fixed offset 0 once.',
                'Find 5 on the horizontal axis. Move vertically to the marked point. Read across '
                'to the output axis at 50. This pair belongs to the graph.'],
      'answer': 'f(5) = 50 cm².',
      'check': 'Factor out x from the first two terms. (2 × 5 + 0) × 5 + 0 gives 50 again.'}}
