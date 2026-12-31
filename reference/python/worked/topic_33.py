"""33   Chain rule

General notation
We say “The derivative of f of g of x equals f prime evaluated at g of x times g prime of x.”

This example
We say “The derivative of f composed with g at 2 is 2 times the quantity 3 times 2, multiplied by 3. The product equals 36.”

OpenStax, Calculus 1, §3.6  The chain rule
"""

SOURCE = "https://openstax.org/books/calculus-volume-1/pages/3-6-the-chain-rule"

CARD_NOTATION = (
    r"\frac{d}{dx}f(g(x))=f'(g(x))\,g'(x)",
    r"(f\circ g)'(2)=2(3\cdot2)\cdot3=36",
)


# %% 33.01  Triple then square
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=2}=2(3\cdot 2+0)^{1}\cdot 3=36
# We say “At x equals 2, d y over d x equals 2 times the quantity (3 times 2 plus 0) raised
# to 1, times 3. The derivative equals 36.”
def example_01():
    """Set u = 3x. For y = u^2, find dy/dx at x = 2."""
    m, b, k, x = 3, 0, 2, 2
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# %% 33.02  Reverse and square
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=2}=2((-2)\cdot 2+1)^{1}\cdot (-2)=12
# We say “At x equals 2, d y over d x equals 2 times the quantity (negative 2 times 2 plus
# 1) raised to 1, times negative 2. The derivative equals 12.”
def example_02():
    """Set u = −2x + 1. For y = u^2, find dy/dx at x = 2."""
    m, b, k, x = -2, 1, 2, 2
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# %% 33.03  Zero inner output
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=4}=2(1\cdot 4+(-4))^{1}\cdot 1=0
# We say “At x equals 4, d y over d x equals 2 times the quantity (1 times 4 plus negative
# 4) raised to 1, times 1. The derivative equals 0.”
def example_03():
    """Set u = x − 4. For y = u^2, find dy/dx at x = 4."""
    m, b, k, x = 1, -4, 2, 4
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# %% 33.04  Cube a shifted input
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=1}=3(2\cdot 1+1)^{2}\cdot 2=54
# We say “At x equals 1, d y over d x equals 3 times the quantity (2 times 1 plus 1) raised
# to 2, times 2. The derivative equals 54.”
def example_04():
    """Set u = 2x + 1. For y = u^3, find dy/dx at x = 1."""
    m, b, k, x = 2, 1, 3, 1
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# %% 33.05  Constant inner rule
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=5}=2(0\cdot 5+3)^{1}\cdot 0=0
# We say “At x equals 5, d y over d x equals 2 times the quantity (0 times 5 plus 3) raised
# to 1, times 0. The derivative equals 0.”
def example_05():
    """Set u = 3. For y = u^2, find dy/dx at x = 5."""
    m, b, k, x = 0, 3, 2, 5
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# %% 33.06  Half-scale input
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=2}=2(0.5\cdot 2+1)^{1}\cdot 0.5=2
# We say “At x equals 2, d y over d x equals 2 times the quantity (0.5 times 2 plus 1)
# raised to 1, times 0.5. The derivative equals 2.”
def example_06():
    """Set u = 0.5x + 1. For y = u^2, find dy/dx at x = 2."""
    m, b, k, x = 0.5, 1, 2, 2
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# %% 33.07  Identity outer rule
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=-3}=1(3\cdot (-3)+2)^{0}\cdot 3=3
# We say “At x equals negative 3, d y over d x equals 1 times the quantity (3 times negative
# 3 plus 2) raised to 0, times 3. The derivative equals 3.”
def example_07():
    """Set u = 3x + 2. For y = u^1, find dy/dx at x = -3."""
    m, b, k, x = 3, 2, 1, -3
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# %% 33.08  Fourth power
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=-1}=4(2\cdot (-1)+0)^{3}\cdot 2=-64
# We say “At x equals negative 1, d y over d x equals 4 times the quantity (2 times negative
# 1 plus 0) raised to 3, times 2. The derivative equals negative 64.”
def example_08():
    """Set u = 2x. For y = u^4, find dy/dx at x = -1."""
    m, b, k, x = 2, 0, 4, -1
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# %% 33.09  Reverse then cube
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=0}=3((-1)\cdot 0+2)^{2}\cdot (-1)=-12
# We say “At x equals 0, d y over d x equals 3 times the quantity (negative 1 times 0 plus
# 2) raised to 2, times negative 1. The derivative equals negative 12.”
def example_09():
    """Set u = −x + 2. For y = u^3, find dy/dx at x = 0."""
    m, b, k, x = -1, 2, 3, 0
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# %% 33.10  A flat cubic
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=0.5}=3(2\cdot 0.5+(-1))^{2}\cdot 2=0
# We say “At x equals 0.5, d y over d x equals 3 times the quantity (2 times 0.5 plus
# negative 1) raised to 2, times 2. The derivative equals 0.”
def example_10():
    """Set u = 2x − 1. For y = u^3, find dy/dx at x = 0.5."""
    m, b, k, x = 2, -1, 3, 0.5
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# %% 33.11  Growing floor plan
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=2}=2(2\cdot 2+3)^{1}\cdot 2=28
# We say “At x equals 2, d y over d x equals 2 times the quantity (2 times 2 plus 3) raised
# to 1, times 2. The derivative equals 28.”
def example_11():
    """A square’s side starts at 3 m and grows by 2 m per year. Find its area growth rate. Set u = 2x + 3. For y = u^2, find dy/dx at x = 2."""
    m, b, k, x = 2, 3, 2, 2
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# %% 33.12  Expanding cube
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=1}=3(1\cdot 1+2)^{2}\cdot 1=27
# We say “At x equals 1, d y over d x equals 3 times the quantity (1 times 1 plus 2) raised
# to 2, times 1. The derivative equals 27.”
def example_12():
    """A cube’s edge starts at 2 cm and increases by 1 cm per second. Find the volume rate. Set u = x + 2. For y = u^3, find dy/dx at x = 1."""
    m, b, k, x = 1, 2, 3, 1
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# %% 33.13  Squared prediction loss
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=1}=2(3\cdot 1+(-5))^{1}\cdot 3=-12
# We say “At x equals 1, d y over d x equals 2 times the quantity (3 times 1 plus negative
# 5) raised to 1, times 3. The derivative equals negative 12.”
def example_13():
    """A model predicts 3x against target 5. Find loss sensitivity to weight x. Set u = 3x − 5. For y = u^2, find dy/dx at x = 1."""
    m, b, k, x = 3, -5, 2, 1
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# %% 33.14  Sensor power index
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=6}=2(0.5\cdot 6+1)^{1}\cdot 0.5=4
# We say “At x equals 6, d y over d x equals 2 times the quantity (0.5 times 6 plus 1)
# raised to 1, times 0.5. The derivative equals 4.”
def example_14():
    """A toy device converts input x to 0.5x + 1 and squares this reading. Find the local gain. Set u = 0.5x + 1. For y = u^2, find dy/dx at x = 6."""
    m, b, k, x = 0.5, 1, 2, 6
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# %% 33.15  Square print
# General notation  u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m
# We say “Set u equal to m x plus b. The derivative of u to the power k with respect to x
# equals k times u to the power k minus one, times m.”
# This example      \left.\frac{dy}{dx}\right|_{x=3}=2(2\cdot 3+1)^{1}\cdot 2=28
# We say “At x equals 3, d y over d x equals 2 times the quantity (2 times 3 plus 1) raised
# to 1, times 2. The derivative equals 28.”
def example_15():
    """A square’s side in inches is 2x + 1 for scale setting x. How fast does its area change? Set u = 2x + 1. For y = u^2, find dy/dx at x = 3."""
    m, b, k, x = 2, 1, 2, 3
    u = m*x + b
    result = k * u**(k-1) * m
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Triple then square',
     'question': 'Set u = 3x. For y = u^2, find dy/dx at x = 2.',
     'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
     'substitution': r"\left.\frac{dy}{dx}\right|_{x=2}=2(3\cdot 2+0)^{1}\cdot 3=36",
     'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                'u times the derivative of u with respect to x.',
     'steps': ['Compute the intermediate value first. Substitute 2 into the inner rule. 3 × 2 + 0 '
               '= 6.',
               'The inner rule is a line of slope 3. The offset 0 changes its height but '
               'contributes zero to this derivative.',
               'The power rule says the outer slope is 2 times u to power 1. Use u = 6 here. This '
               'gives 12.',
               'A small change in x passes through both rates. Multiply 12 × 3 = 36. The '
               'intermediate units cancel.'],
     'answer': 'The derivative is 36.',
     'check': 'The dashed tangent at x = 2 passes through y = 36. A 0.001 step predicts an output '
              'change of about 0.036 to first order.'},
 2: {'title': 'Reverse and square',
     'question': 'Set u = −2x + 1. For y = u^2, find dy/dx at x = 2.',
     'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
     'substitution': r"\left.\frac{dy}{dx}\right|_{x=2}=2((-2)\cdot 2+1)^{1}\cdot (-2)=12",
     'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                'u times the derivative of u with respect to x.',
     'steps': ['Compute the intermediate value first. Substitute 2 into the inner rule. -2 × 2 + 1 '
               '= -3.',
               'The inner rule is a line of slope -2. The offset 1 changes its height but '
               'contributes zero to this derivative.',
               'The power rule says the outer slope is 2 times u to power 1. Use u = -3 here. This '
               'gives -6.',
               'A small change in x passes through both rates. Multiply -6 × (-2) = 12. The '
               'intermediate units cancel.'],
     'answer': 'The derivative is 12.',
     'check': 'The dashed tangent at x = 2 passes through y = 9. A 0.001 step predicts an output '
              'change of about 0.012 to first order.'},
 3: {'title': 'Zero inner output',
     'question': 'Set u = x − 4. For y = u^2, find dy/dx at x = 4.',
     'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
     'substitution': r"\left.\frac{dy}{dx}\right|_{x=4}=2(1\cdot 4+(-4))^{1}\cdot 1=0",
     'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                'u times the derivative of u with respect to x.',
     'steps': ['Compute the intermediate value first. Substitute 4 into the inner rule. 1 × 4 + '
               '(-4) = 0.',
               'The inner rule is a line of slope 1. The offset -4 changes its height but '
               'contributes zero to this derivative.',
               'The power rule says the outer slope is 2 times u to power 1. Use u = 0 here. This '
               'gives 0.',
               'A small change in x passes through both rates. Multiply 0 × 1 = 0. The '
               'intermediate units cancel.'],
     'answer': 'The derivative is 0.',
     'check': 'The dashed tangent at x = 4 passes through y = 0. A 0.001 step predicts an output '
              'change of about 0 to first order.'},
 4: {'title': 'Cube a shifted input',
     'question': 'Set u = 2x + 1. For y = u^3, find dy/dx at x = 1.',
     'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
     'substitution': r"\left.\frac{dy}{dx}\right|_{x=1}=3(2\cdot 1+1)^{2}\cdot 2=54",
     'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                'u times the derivative of u with respect to x.',
     'steps': ['Compute the intermediate value first. Substitute 1 into the inner rule. 2 × 1 + 1 '
               '= 3.',
               'The inner rule is a line of slope 2. The offset 1 changes its height but '
               'contributes zero to this derivative.',
               'The power rule says the outer slope is 3 times u to power 2. Use u = 3 here. This '
               'gives 27.',
               'A small change in x passes through both rates. Multiply 27 × 2 = 54. The '
               'intermediate units cancel.'],
     'answer': 'The derivative is 54.',
     'check': 'The dashed tangent at x = 1 passes through y = 27. A 0.001 step predicts an output '
              'change of about 0.054 to first order.'},
 5: {'title': 'Constant inner rule',
     'question': 'Set u = 3. For y = u^2, find dy/dx at x = 5.',
     'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
     'substitution': r"\left.\frac{dy}{dx}\right|_{x=5}=2(0\cdot 5+3)^{1}\cdot 0=0",
     'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                'u times the derivative of u with respect to x.',
     'steps': ['Compute the intermediate value first. Substitute 5 into the inner rule. 0 × 5 + 3 '
               '= 3.',
               'The inner rule is a line of slope 0. The offset 3 changes its height but '
               'contributes zero to this derivative.',
               'The power rule says the outer slope is 2 times u to power 1. Use u = 3 here. This '
               'gives 6.',
               'A small change in x passes through both rates. Multiply 6 × 0 = 0. The '
               'intermediate units cancel.'],
     'answer': 'The derivative is 0.',
     'check': 'The dashed tangent at x = 5 passes through y = 9. A 0.001 step predicts an output '
              'change of about 0 to first order.'},
 6: {'title': 'Half-scale input',
     'question': 'Set u = 0.5x + 1. For y = u^2, find dy/dx at x = 2.',
     'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
     'substitution': r"\left.\frac{dy}{dx}\right|_{x=2}=2(0.5\cdot 2+1)^{1}\cdot 0.5=2",
     'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                'u times the derivative of u with respect to x.',
     'steps': ['Compute the intermediate value first. Substitute 2 into the inner rule. 0.5 × 2 + '
               '1 = 2.',
               'The inner rule is a line of slope 0.5. The offset 1 changes its height but '
               'contributes zero to this derivative.',
               'The power rule says the outer slope is 2 times u to power 1. Use u = 2 here. This '
               'gives 4.',
               'A small change in x passes through both rates. Multiply 4 × 0.5 = 2. The '
               'intermediate units cancel.'],
     'answer': 'The derivative is 2.',
     'check': 'The dashed tangent at x = 2 passes through y = 4. A 0.001 step predicts an output '
              'change of about 0.002 to first order.'},
 7: {'title': 'Identity outer rule',
     'question': 'Set u = 3x + 2. For y = u^1, find dy/dx at x = -3.',
     'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
     'substitution': r"\left.\frac{dy}{dx}\right|_{x=-3}=1(3\cdot (-3)+2)^{0}\cdot 3=3",
     'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                'u times the derivative of u with respect to x.',
     'steps': ['Compute the intermediate value first. Substitute -3 into the inner rule. 3 × (-3) '
               '+ 2 = -7.',
               'The inner rule is a line of slope 3. The offset 2 changes its height but '
               'contributes zero to this derivative.',
               'The power rule says the outer slope is 1 times u to power 0. Use u = -7 here. This '
               'gives 1.',
               'A small change in x passes through both rates. Multiply 1 × 3 = 3. The '
               'intermediate units cancel.'],
     'answer': 'The derivative is 3.',
     'check': 'The dashed tangent at x = -3 passes through y = -7. A 0.001 step predicts an output '
              'change of about 0.003 to first order.'},
 8: {'title': 'Fourth power',
     'question': 'Set u = 2x. For y = u^4, find dy/dx at x = -1.',
     'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
     'substitution': r"\left.\frac{dy}{dx}\right|_{x=-1}=4(2\cdot (-1)+0)^{3}\cdot 2=-64",
     'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                'u times the derivative of u with respect to x.',
     'steps': ['Compute the intermediate value first. Substitute -1 into the inner rule. 2 × (-1) '
               '+ 0 = -2.',
               'The inner rule is a line of slope 2. The offset 0 changes its height but '
               'contributes zero to this derivative.',
               'The power rule says the outer slope is 4 times u to power 3. Use u = -2 here. This '
               'gives -32.',
               'A small change in x passes through both rates. Multiply -32 × 2 = -64. The '
               'intermediate units cancel.'],
     'answer': 'The derivative is -64.',
     'check': 'The dashed tangent at x = -1 passes through y = 16. A 0.001 step predicts an output '
              'change of about -0.064 to first order.'},
 9: {'title': 'Reverse then cube',
     'question': 'Set u = −x + 2. For y = u^3, find dy/dx at x = 0.',
     'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
     'substitution': r"\left.\frac{dy}{dx}\right|_{x=0}=3((-1)\cdot 0+2)^{2}\cdot (-1)=-12",
     'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                'u times the derivative of u with respect to x.',
     'steps': ['Compute the intermediate value first. Substitute 0 into the inner rule. -1 × 0 + 2 '
               '= 2.',
               'The inner rule is a line of slope -1. The offset 2 changes its height but '
               'contributes zero to this derivative.',
               'The power rule says the outer slope is 3 times u to power 2. Use u = 2 here. This '
               'gives 12.',
               'A small change in x passes through both rates. Multiply 12 × (-1) = -12. The '
               'intermediate units cancel.'],
     'answer': 'The derivative is -12.',
     'check': 'The dashed tangent at x = 0 passes through y = 8. A 0.001 step predicts an output '
              'change of about -0.012 to first order.'},
 10: {'title': 'A flat cubic',
      'question': 'Set u = 2x − 1. For y = u^3, find dy/dx at x = 0.5.',
      'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
      'substitution': r"\left.\frac{dy}{dx}\right|_{x=0.5}=3(2\cdot 0.5+(-1))^{2}\cdot 2=0",
      'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                 'u times the derivative of u with respect to x.',
      'steps': ['Compute the intermediate value first. Substitute 0.5 into the inner rule. 2 × 0.5 '
                '+ (-1) = 0.',
                'The inner rule is a line of slope 2. The offset -1 changes its height but '
                'contributes zero to this derivative.',
                'The power rule says the outer slope is 3 times u to power 2. Use u = 0 here. This '
                'gives 0.',
                'A small change in x passes through both rates. Multiply 0 × 2 = 0. The '
                'intermediate units cancel.'],
      'answer': 'The derivative is 0.',
      'check': 'The dashed tangent at x = 0.5 passes through y = 0. A 0.001 step predicts an '
               'output change of about 0 to first order.'},
 11: {'title': 'Growing floor plan',
      'question': 'A square’s side starts at 3 m and grows by 2 m per year. Find its area growth '
                  'rate. Set u = 2x + 3. For y = u^2, find dy/dx at x = 2.',
      'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
      'substitution': r"\left.\frac{dy}{dx}\right|_{x=2}=2(2\cdot 2+3)^{1}\cdot 2=28",
      'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                 'u times the derivative of u with respect to x.',
      'steps': ['Compute the intermediate value first. Substitute 2 into the inner rule. 2 × 2 + 3 '
                '= 7.',
                'The inner rule is a line of slope 2. The offset 3 changes its height but '
                'contributes zero to this derivative.',
                'The power rule says the outer slope is 2 times u to power 1. Use u = 7 here. This '
                'gives 14.',
                'A small change in x passes through both rates. Multiply 14 × 2 = 28. The '
                'intermediate units cancel.'],
      'answer': 'The derivative is 28 m² per year.',
      'check': 'The dashed tangent at x = 2 passes through y = 49. A 0.001 step predicts an output '
               'change of about 0.028 to first order.'},
 12: {'title': 'Expanding cube',
      'question': 'A cube’s edge starts at 2 cm and increases by 1 cm per second. Find the volume '
                  'rate. Set u = x + 2. For y = u^3, find dy/dx at x = 1.',
      'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
      'substitution': r"\left.\frac{dy}{dx}\right|_{x=1}=3(1\cdot 1+2)^{2}\cdot 1=27",
      'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                 'u times the derivative of u with respect to x.',
      'steps': ['Compute the intermediate value first. Substitute 1 into the inner rule. 1 × 1 + 2 '
                '= 3.',
                'The inner rule is a line of slope 1. The offset 2 changes its height but '
                'contributes zero to this derivative.',
                'The power rule says the outer slope is 3 times u to power 2. Use u = 3 here. This '
                'gives 27.',
                'A small change in x passes through both rates. Multiply 27 × 1 = 27. The '
                'intermediate units cancel.'],
      'answer': 'The derivative is 27 cm³/s.',
      'check': 'The dashed tangent at x = 1 passes through y = 27. A 0.001 step predicts an output '
               'change of about 0.027 to first order.'},
 13: {'title': 'Squared prediction loss',
      'question': 'A model predicts 3x against target 5. Find loss sensitivity to weight x. Set u '
                  '= 3x − 5. For y = u^2, find dy/dx at x = 1.',
      'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
      'substitution': r"\left.\frac{dy}{dx}\right|_{x=1}=2(3\cdot 1+(-5))^{1}\cdot 3=-12",
      'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                 'u times the derivative of u with respect to x.',
      'steps': ['Compute the intermediate value first. Substitute 1 into the inner rule. 3 × 1 + '
                '(-5) = -2.',
                'The inner rule is a line of slope 3. The offset -5 changes its height but '
                'contributes zero to this derivative.',
                'The power rule says the outer slope is 2 times u to power 1. Use u = -2 here. '
                'This gives -4.',
                'A small change in x passes through both rates. Multiply -4 × 3 = -12. The '
                'intermediate units cancel.'],
      'answer': 'The derivative is -12 per weight unit.',
      'check': 'The dashed tangent at x = 1 passes through y = 4. A 0.001 step predicts an output '
               'change of about -0.012 to first order.'},
 14: {'title': 'Sensor power index',
      'question': 'A toy device converts input x to 0.5x + 1 and squares this reading. Find the '
                  'local gain. Set u = 0.5x + 1. For y = u^2, find dy/dx at x = 6.',
      'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
      'substitution': r"\left.\frac{dy}{dx}\right|_{x=6}=2(0.5\cdot 6+1)^{1}\cdot 0.5=4",
      'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                 'u times the derivative of u with respect to x.',
      'steps': ['Compute the intermediate value first. Substitute 6 into the inner rule. 0.5 × 6 + '
                '1 = 4.',
                'The inner rule is a line of slope 0.5. The offset 1 changes its height but '
                'contributes zero to this derivative.',
                'The power rule says the outer slope is 2 times u to power 1. Use u = 4 here. This '
                'gives 8.',
                'A small change in x passes through both rates. Multiply 8 × 0.5 = 4. The '
                'intermediate units cancel.'],
      'answer': 'The derivative is 4 per input unit.',
      'check': 'The dashed tangent at x = 6 passes through y = 16. A 0.001 step predicts an output '
               'change of about 0.004 to first order.'},
 15: {'title': 'Square print',
      'question': 'A square’s side in inches is 2x + 1 for scale setting x. How fast does its area '
                  'change? Set u = 2x + 1. For y = u^2, find dy/dx at x = 3.',
      'notation': r"u=mx+b,\quad \frac{d}{dx}u^k=ku^{k-1}m",
      'substitution': r"\left.\frac{dy}{dx}\right|_{x=3}=2(2\cdot 3+1)^{1}\cdot 2=28",
      'reading': 'The derivative of y with respect to x equals the derivative of y with respect to '
                 'u times the derivative of u with respect to x.',
      'steps': ['Compute the intermediate value first. Substitute 3 into the inner rule. 2 × 3 + 1 '
                '= 7.',
                'The inner rule is a line of slope 2. The offset 1 changes its height but '
                'contributes zero to this derivative.',
                'The power rule says the outer slope is 2 times u to power 1. Use u = 7 here. This '
                'gives 14.',
                'A small change in x passes through both rates. Multiply 14 × 2 = 28. The '
                'intermediate units cancel.'],
      'answer': 'The derivative is 28 in² per setting.',
      'check': 'The dashed tangent at x = 3 passes through y = 49. A 0.001 step predicts an output '
               'change of about 0.028 to first order.'}}
