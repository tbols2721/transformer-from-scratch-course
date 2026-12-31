"""29   Limits

General notation
We say “The limit of f of x as x approaches a is L.”

This example
We say “As x approaches 1, the limit of (x squared minus 1) over (x minus 1) equals the limit of x plus 1. Both equal 2.”

OpenStax, Calculus 1, §2.2  The limit of a function
"""

SOURCE = "https://openstax.org/books/calculus-volume-1/pages/2-2-the-limit-of-a-function"

CARD_NOTATION = (
    r"\lim_{x\to a} f(x)=L",
    r"\lim_{x\to1}(x^2-1)/(x-1)=\lim_{x\to1}(x+1)=2",
)


# %% 29.01  A removable hole
# General notation  \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# This example      \lim_{x\to 2}\left(\frac{x^2-4}{x-2}\right)=2\cdot 2+0=4
# We say “As x approaches 2, take the limit of (x squared minus 4) divided by (x minus 2).
# This gives 2 times 2 plus 0 equals 4.”
def example_01():
    """Find the limit of (x² − 4) / (x − 2) as x approaches 2."""
    a, b = 2, 0
    # Evaluate the continuous extension at the hole.
    result = a + a + b
    return result


# %% 29.02  A negative center
# General notation  \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# This example      \lim_{x\to -1}\left(\frac{x^2-1}{x-(-1)}\right)=2\cdot (-1)+0=-2
# We say “As x approaches negative 1, take the limit of (x squared minus 1) divided by (x
# minus negative 1). This gives 2 times negative 1 plus 0 equals negative 2.”
def example_02():
    """Find the limit of (x² − 1) / (x − (-1)) as x approaches -1."""
    a, b = -1, 0
    # Evaluate the continuous extension at the hole.
    result = a + a + b
    return result


# %% 29.03  Approach zero
# General notation  \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# This example      \lim_{x\to 0}\left(\frac{x^2-0}{x-0}\right)=2\cdot 0+0=0
# We say “As x approaches 0, take the limit of (x squared minus 0) divided by (x minus 0).
# This gives 2 times 0 plus 0 equals 0.”
def example_03():
    """Find the limit of (x² − 0) / (x − 0) as x approaches 0."""
    a, b = 0, 0
    # Evaluate the continuous extension at the hole.
    result = a + a + b
    return result


# %% 29.04  A vertical shift
# General notation  \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# This example      \lim_{x\to 3}\left(\frac{x^2-9}{x-3}-4\right)=2\cdot 3+(-4)=2
# We say “As x approaches 3, take the limit of (x squared minus 9) divided by (x minus 3)
# minus 4. This gives 2 times 3 plus negative 4 equals 2.”
def example_04():
    """Find the limit of (x² − 9) / (x − 3) − 4 as x approaches 3."""
    a, b = 3, -4
    # Evaluate the continuous extension at the hole.
    result = a + a + b
    return result


# %% 29.05  A fractional center
# General notation  \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# This example      \lim_{x\to 0.5}\left(\frac{x^2-0.25}{x-0.5}\right)=2\cdot 0.5+0=1
# We say “As x approaches 0.5, take the limit of (x squared minus 0.25) divided by (x minus
# 0.5). This gives 2 times 0.5 plus 0 equals 1.”
def example_05():
    """Find the limit of (x² − 0.25) / (x − 0.5) as x approaches 0.5."""
    a, b = 0.5, 0
    # Evaluate the continuous extension at the hole.
    result = a + a + b
    return result


# %% 29.06  A shifted hole
# General notation  \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# This example      \lim_{x\to -2}\left(\frac{x^2-4}{x-(-2)}+3\right)=2\cdot (-2)+3=-1
# We say “As x approaches negative 2, take the limit of (x squared minus 4) divided by (x
# minus negative 2) plus 3. This gives 2 times negative 2 plus 3 equals negative 1.”
def example_06():
    """Find the limit of (x² − 4) / (x − (-2)) + 3 as x approaches -2."""
    a, b = -2, 3
    # Evaluate the continuous extension at the hole.
    result = a + a + b
    return result


# %% 29.07  Larger input
# General notation  \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# This example      \lim_{x\to 4}\left(\frac{x^2-16}{x-4}+1\right)=2\cdot 4+1=9
# We say “As x approaches 4, take the limit of (x squared minus 16) divided by (x minus 4)
# plus 1. This gives 2 times 4 plus 1 equals 9.”
def example_07():
    """Find the limit of (x² − 16) / (x − 4) + 1 as x approaches 4."""
    a, b = 4, 1
    # Evaluate the continuous extension at the hole.
    result = a + a + b
    return result


# %% 29.08  A zero limit
# General notation  \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# This example      \lim_{x\to 1}\left(\frac{x^2-1}{x-1}-2\right)=2\cdot 1+(-2)=0
# We say “As x approaches 1, take the limit of (x squared minus 1) divided by (x minus 1)
# minus 2. This gives 2 times 1 plus negative 2 equals 0.”
def example_08():
    """Find the limit of (x² − 1) / (x − 1) − 2 as x approaches 1."""
    a, b = 1, -2
    # Evaluate the continuous extension at the hole.
    result = a + a + b
    return result


# %% 29.09  Separate the constant
# General notation  \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# This example      \lim_{x\to 2}\left(\frac{x^2-4}{x-2}+3\right)=2\cdot 2+3=7
# We say “As x approaches 2, take the limit of (x squared minus 4) divided by (x minus 2)
# plus 3. This gives 2 times 2 plus 3 equals 7.”
def example_09():
    """Find the limit of (x² − 4) / (x − 2) + 3 as x approaches 2."""
    a, b = 2, 3
    # Evaluate the continuous extension at the hole.
    result = a + a + b
    return result


# %% 29.10  A jump at zero
# General notation  \lim_{x\to a} f(x)=L\ \Longleftrightarrow\ L_-=L_+=L
# We say “The limit as x approaches a equals L if and only if the left and right limits both
# equal L.”
# This example      \lim_{x\to0^-}f(x)=-2\ne 2=\lim_{x\to0^+}f(x)
# We say “As x approaches zero from the left, f approaches negative 2. From the right it
# approaches 2. The two limits differ.”
def example_10():
    """Let f(x) = −2 for x < 0 and 2 otherwise. Does a two-sided limit exist at zero?"""
    def f(x):
        return -2 if x < 0 else 2
    result = [f(-0.01), f(0.01)]
    return result


# %% 29.11  Growing square
# General notation  \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# This example      \lim_{x\to 3}\left(\frac{x^2-9}{x-3}\right)=2\cdot 3+0=6
# We say “As x approaches 3, take the limit of (x squared minus 9) divided by (x minus 3).
# This gives 2 times 3 plus 0 equals 6.”
def example_11():
    """A square has side x cm. Find the limiting area gained per extra centimeter near side 3. Find the limit of (x² − 9) / (x − 3) as x approaches 3."""
    a, b = 3, 0
    # Evaluate the continuous extension at the hole.
    result = a + a + b
    return result


# %% 29.12  Queue model
# General notation  \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# This example      \lim_{x\to 5}\left(\frac{x^2-25}{x-5}+2\right)=2\cdot 5+2=12
# We say “As x approaches 5, take the limit of (x squared minus 25) divided by (x minus 5)
# plus 2. This gives 2 times 5 plus 2 equals 12.”
def example_12():
    """A delay model is x² + 2x ms for a continuous load index x. Find its local rate near 5. Find the limit of (x² − 25) / (x − 5) + 2 as x approaches 5."""
    a, b = 5, 2
    # Evaluate the continuous extension at the hole.
    result = a + a + b
    return result


# %% 29.13  Cart position
# General notation  \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# This example      \lim_{x\to 2}\left(\frac{x^2-4}{x-2}+4\right)=2\cdot 2+4=8
# We say “As x approaches 2, take the limit of (x squared minus 4) divided by (x minus 2)
# plus 4. This gives 2 times 2 plus 4 equals 8.”
def example_13():
    """Position is x² + 4x meters at x seconds. Find the velocity at 2 s. Find the limit of (x² − 4) / (x − 2) + 4 as x approaches 2."""
    a, b = 2, 4
    # Evaluate the continuous extension at the hole.
    result = a + a + b
    return result


# %% 29.14  Storage model
# General notation  \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# This example      \lim_{x\to 4}\left(\frac{x^2-16}{x-4}+1\right)=2\cdot 4+1=9
# We say “As x approaches 4, take the limit of (x squared minus 16) divided by (x minus 4)
# plus 1. This gives 2 times 4 plus 1 equals 9.”
def example_14():
    """A cache uses x² + x MB at scale x. Find its local rate at 4. Find the limit of (x² − 16) / (x − 4) + 1 as x approaches 4."""
    a, b = 4, 1
    # Evaluate the continuous extension at the hole.
    result = a + a + b
    return result


# %% 29.15  Square image
# General notation  \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# This example      \lim_{x\to 6}\left(\frac{x^2-36}{x-6}\right)=2\cdot 6+0=12
# We say “As x approaches 6, take the limit of (x squared minus 36) divided by (x minus 6).
# This gives 2 times 6 plus 0 equals 12.”
def example_15():
    """A square image has area x² in square inches. Find the local area change per inch of side at 6 inches. Find the limit of (x² − 36) / (x − 6) as x approaches 6."""
    a, b = 6, 0
    # Evaluate the continuous extension at the hole.
    result = a + a + b
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'A removable hole',
     'question': 'Find the limit of (x² − 4) / (x − 2) as x approaches 2.',
     'notation': r"\lim_{x\to a} f(x)=L",
     'substitution': r"\lim_{x\to 2}\left(\frac{x^2-4}{x-2}\right)=2\cdot 2+0=4",
     'reading': 'Let x tend to 2 from both sides. Find the height the outputs approach.',
     'steps': ['Substitution gives zero divided by zero in the fraction. The hollow point marks '
               'that missing value. Nearby x values can still be used.',
               'Use the difference of squares. Replace x² − 4 by (x − 2)(x + 2). Multiplying back '
               'cancels the cross terms.',
               'For x different from 2, divide out the common factor x − 2. The remaining '
               'expression is x + 2.',
               'This line is continuous. Its value at the center is 2 + 2 + 0 = 4. That determines '
               'the limit.'],
     'answer': 'The limit is 4.',
     'check': 'At x = 1.99 and 2.01, the simplified outputs are 3.99 and 4.01. Their midpoint is '
              '4.'},
 2: {'title': 'A negative center',
     'question': 'Find the limit of (x² − 1) / (x − (-1)) as x approaches -1.',
     'notation': r"\lim_{x\to a} f(x)=L",
     'substitution': r"\lim_{x\to -1}\left(\frac{x^2-1}{x-(-1)}\right)=2\cdot (-1)+0=-2",
     'reading': 'Let x tend to -1 from both sides. Find the height the outputs approach.',
     'steps': ['Substitution gives zero divided by zero in the fraction. The hollow point marks '
               'that missing value. Nearby x values can still be used.',
               'Use the difference of squares. Replace x² − 1 by (x − (-1))(x + (-1)). Multiplying '
               'back cancels the cross terms.',
               'For x different from -1, divide out the common factor x − (-1). The remaining '
               'expression is x − 1.',
               'This line is continuous. Its value at the center is -1 + (-1) + 0 = -2. That '
               'determines the limit.'],
     'answer': 'The limit is -2.',
     'check': 'At x = -1.01 and -0.99, the simplified outputs are -2.01 and -1.99. Their midpoint '
              'is -2.'},
 3: {'title': 'Approach zero',
     'question': 'Find the limit of (x² − 0) / (x − 0) as x approaches 0.',
     'notation': r"\lim_{x\to a} f(x)=L",
     'substitution': r"\lim_{x\to 0}\left(\frac{x^2-0}{x-0}\right)=2\cdot 0+0=0",
     'reading': 'Let x tend to 0 from both sides. Find the height the outputs approach.',
     'steps': ['Substitution gives zero divided by zero in the fraction. The hollow point marks '
               'that missing value. Nearby x values can still be used.',
               'Use the difference of squares. Replace x² − 0 by (x − 0)(x + 0). Multiplying back '
               'cancels the cross terms.',
               'For x different from 0, divide out the common factor x − 0. The remaining '
               'expression is x.',
               'This line is continuous. Its value at the center is 0 + 0 + 0 = 0. That determines '
               'the limit.'],
     'answer': 'The limit is 0.',
     'check': 'At x = -0.01 and 0.01, the simplified outputs are -0.01 and 0.01. Their midpoint is '
              '0.'},
 4: {'title': 'A vertical shift',
     'question': 'Find the limit of (x² − 9) / (x − 3) − 4 as x approaches 3.',
     'notation': r"\lim_{x\to a} f(x)=L",
     'substitution': r"\lim_{x\to 3}\left(\frac{x^2-9}{x-3}-4\right)=2\cdot 3+(-4)=2",
     'reading': 'Let x tend to 3 from both sides. Find the height the outputs approach.',
     'steps': ['Substitution gives zero divided by zero in the fraction. The hollow point marks '
               'that missing value. Nearby x values can still be used.',
               'Use the difference of squares. Replace x² − 9 by (x − 3)(x + 3). Multiplying back '
               'cancels the cross terms.',
               'For x different from 3, divide out the common factor x − 3. The remaining '
               'expression is x − 1.',
               'This line is continuous. Its value at the center is 3 + 3 + (-4) = 2. That '
               'determines the limit.'],
     'answer': 'The limit is 2.',
     'check': 'At x = 2.99 and 3.01, the simplified outputs are 1.99 and 2.01. Their midpoint is '
              '2.'},
 5: {'title': 'A fractional center',
     'question': 'Find the limit of (x² − 0.25) / (x − 0.5) as x approaches 0.5.',
     'notation': r"\lim_{x\to a} f(x)=L",
     'substitution': r"\lim_{x\to 0.5}\left(\frac{x^2-0.25}{x-0.5}\right)=2\cdot 0.5+0=1",
     'reading': 'Let x tend to 0.5 from both sides. Find the height the outputs approach.',
     'steps': ['Substitution gives zero divided by zero in the fraction. The hollow point marks '
               'that missing value. Nearby x values can still be used.',
               'Use the difference of squares. Replace x² − 0.25 by (x − 0.5)(x + 0.5). '
               'Multiplying back cancels the cross terms.',
               'For x different from 0.5, divide out the common factor x − 0.5. The remaining '
               'expression is x + 0.5.',
               'This line is continuous. Its value at the center is 0.5 + 0.5 + 0 = 1. That '
               'determines the limit.'],
     'answer': 'The limit is 1.',
     'check': 'At x = 0.49 and 0.51, the simplified outputs are 0.99 and 1.01. Their midpoint is '
              '1.'},
 6: {'title': 'A shifted hole',
     'question': 'Find the limit of (x² − 4) / (x − (-2)) + 3 as x approaches -2.',
     'notation': r"\lim_{x\to a} f(x)=L",
     'substitution': r"\lim_{x\to -2}\left(\frac{x^2-4}{x-(-2)}+3\right)=2\cdot (-2)+3=-1",
     'reading': 'Let x tend to -2 from both sides. Find the height the outputs approach.',
     'steps': ['Substitution gives zero divided by zero in the fraction. The hollow point marks '
               'that missing value. Nearby x values can still be used.',
               'Use the difference of squares. Replace x² − 4 by (x − (-2))(x + (-2)). Multiplying '
               'back cancels the cross terms.',
               'For x different from -2, divide out the common factor x − (-2). The remaining '
               'expression is x + 1.',
               'This line is continuous. Its value at the center is -2 + (-2) + 3 = -1. That '
               'determines the limit.'],
     'answer': 'The limit is -1.',
     'check': 'At x = -2.01 and -1.99, the simplified outputs are -1.01 and -0.99. Their midpoint '
              'is -1.'},
 7: {'title': 'Larger input',
     'question': 'Find the limit of (x² − 16) / (x − 4) + 1 as x approaches 4.',
     'notation': r"\lim_{x\to a} f(x)=L",
     'substitution': r"\lim_{x\to 4}\left(\frac{x^2-16}{x-4}+1\right)=2\cdot 4+1=9",
     'reading': 'Let x tend to 4 from both sides. Find the height the outputs approach.',
     'steps': ['Substitution gives zero divided by zero in the fraction. The hollow point marks '
               'that missing value. Nearby x values can still be used.',
               'Use the difference of squares. Replace x² − 16 by (x − 4)(x + 4). Multiplying back '
               'cancels the cross terms.',
               'For x different from 4, divide out the common factor x − 4. The remaining '
               'expression is x + 5.',
               'This line is continuous. Its value at the center is 4 + 4 + 1 = 9. That determines '
               'the limit.'],
     'answer': 'The limit is 9.',
     'check': 'At x = 3.99 and 4.01, the simplified outputs are 8.99 and 9.01. Their midpoint is '
              '9.'},
 8: {'title': 'A zero limit',
     'question': 'Find the limit of (x² − 1) / (x − 1) − 2 as x approaches 1.',
     'notation': r"\lim_{x\to a} f(x)=L",
     'substitution': r"\lim_{x\to 1}\left(\frac{x^2-1}{x-1}-2\right)=2\cdot 1+(-2)=0",
     'reading': 'Let x tend to 1 from both sides. Find the height the outputs approach.',
     'steps': ['Substitution gives zero divided by zero in the fraction. The hollow point marks '
               'that missing value. Nearby x values can still be used.',
               'Use the difference of squares. Replace x² − 1 by (x − 1)(x + 1). Multiplying back '
               'cancels the cross terms.',
               'For x different from 1, divide out the common factor x − 1. The remaining '
               'expression is x − 1.',
               'This line is continuous. Its value at the center is 1 + 1 + (-2) = 0. That '
               'determines the limit.'],
     'answer': 'The limit is 0.',
     'check': 'At x = 0.99 and 1.01, the simplified outputs are -0.01 and 0.01. Their midpoint is '
              '0.'},
 9: {'title': 'Separate the constant',
     'question': 'Find the limit of (x² − 4) / (x − 2) + 3 as x approaches 2.',
     'notation': r"\lim_{x\to a} f(x)=L",
     'substitution': r"\lim_{x\to 2}\left(\frac{x^2-4}{x-2}+3\right)=2\cdot 2+3=7",
     'reading': 'Let x tend to 2 from both sides. Find the height the outputs approach.',
     'steps': ['Substitution gives zero divided by zero in the fraction. The hollow point marks '
               'that missing value. Nearby x values can still be used.',
               'Use the difference of squares. Replace x² − 4 by (x − 2)(x + 2). Multiplying back '
               'cancels the cross terms.',
               'For x different from 2, divide out the common factor x − 2. The remaining '
               'expression is x + 5.',
               'This line is continuous. Its value at the center is 2 + 2 + 3 = 7. That determines '
               'the limit.'],
     'answer': 'The limit is 7.',
     'check': 'At x = 1.99 and 2.01, the simplified outputs are 6.99 and 7.01. Their midpoint is '
              '7.'},
 10: {'title': 'A jump at zero',
      'question': 'Let f(x) = −2 for x < 0 and 2 otherwise. Does a two-sided limit exist at zero?',
      'notation': r"\lim_{x\to a} f(x)=L\ \Longleftrightarrow\ L_-=L_+=L",
      'substitution': r"\lim_{x\to0^-}f(x)=-2\ne 2=\lim_{x\to0^+}f(x)",
      'reading': 'The limit of f of x as x approaches zero must agree from both sides.',
      'steps': ['Choose a negative x close to zero. Every negative input uses the first branch, so '
                'f(−0.01) = −2.',
                'Move closer while staying negative. The rule is constant there. The left limit is '
                '−2, regardless of the step size.',
                'Repeat from the right. Every positive input has value 2. The filled point at zero '
                'also has value 2, by the definition.',
                'A single limiting value cannot equal both −2 and 2. An open circle on the left '
                'branch shows the excluded endpoint.'],
      'answer': 'There is no two-sided limit.',
      'check': 'The two constant branches prove disagreement. Sampling alone would only suggest a '
               'jump.'},
 11: {'title': 'Growing square',
      'question': 'A square has side x cm. Find the limiting area gained per extra centimeter near '
                  'side 3. Find the limit of (x² − 9) / (x − 3) as x approaches 3.',
      'notation': r"\lim_{x\to a} f(x)=L",
      'substitution': r"\lim_{x\to 3}\left(\frac{x^2-9}{x-3}\right)=2\cdot 3+0=6",
      'reading': 'Let x tend to 3 from both sides. Find the height the outputs approach.',
      'steps': ['Average change equals change in output divided by change in input. The linear '
                'term adds a constant rate of 0.',
                'Substitution gives zero divided by zero in the fraction. The hollow point marks '
                'that missing value. Nearby x values can still be used.',
                'Use the difference of squares. Replace x² − 9 by (x − 3)(x + 3). Multiplying back '
                'cancels the cross terms.',
                'For x different from 3, divide out the common factor x − 3. The remaining '
                'expression is x + 3.',
                'This line is continuous. Its value at the center is 3 + 3 + 0 = 6. That '
                'determines the limit.'],
      'answer': 'The limit is 6 cm² per cm.',
      'check': 'At x = 2.99 and 3.01, the simplified outputs are 5.99 and 6.01. Their midpoint is '
               '6.'},
 12: {'title': 'Queue model',
      'question': 'A delay model is x² + 2x ms for a continuous load index x. Find its local rate '
                  'near 5. Find the limit of (x² − 25) / (x − 5) + 2 as x approaches 5.',
      'notation': r"\lim_{x\to a} f(x)=L",
      'substitution': r"\lim_{x\to 5}\left(\frac{x^2-25}{x-5}+2\right)=2\cdot 5+2=12",
      'reading': 'Let x tend to 5 from both sides. Find the height the outputs approach.',
      'steps': ['Average change equals change in output divided by change in input. The linear '
                'term adds a constant rate of 2.',
                'Substitution gives zero divided by zero in the fraction. The hollow point marks '
                'that missing value. Nearby x values can still be used.',
                'Use the difference of squares. Replace x² − 25 by (x − 5)(x + 5). Multiplying '
                'back cancels the cross terms.',
                'For x different from 5, divide out the common factor x − 5. The remaining '
                'expression is x + 7.',
                'This line is continuous. Its value at the center is 5 + 5 + 2 = 12. That '
                'determines the limit.'],
      'answer': 'The limit is 12 ms per load unit.',
      'check': 'At x = 4.99 and 5.01, the simplified outputs are 11.99 and 12.01. Their midpoint '
               'is 12.'},
 13: {'title': 'Cart position',
      'question': 'Position is x² + 4x meters at x seconds. Find the velocity at 2 s. Find the '
                  'limit of (x² − 4) / (x − 2) + 4 as x approaches 2.',
      'notation': r"\lim_{x\to a} f(x)=L",
      'substitution': r"\lim_{x\to 2}\left(\frac{x^2-4}{x-2}+4\right)=2\cdot 2+4=8",
      'reading': 'Let x tend to 2 from both sides. Find the height the outputs approach.',
      'steps': ['Average change equals change in output divided by change in input. The linear '
                'term adds a constant rate of 4.',
                'Substitution gives zero divided by zero in the fraction. The hollow point marks '
                'that missing value. Nearby x values can still be used.',
                'Use the difference of squares. Replace x² − 4 by (x − 2)(x + 2). Multiplying back '
                'cancels the cross terms.',
                'For x different from 2, divide out the common factor x − 2. The remaining '
                'expression is x + 6.',
                'This line is continuous. Its value at the center is 2 + 2 + 4 = 8. That '
                'determines the limit.'],
      'answer': 'The limit is 8 m/s.',
      'check': 'At x = 1.99 and 2.01, the simplified outputs are 7.99 and 8.01. Their midpoint is '
               '8.'},
 14: {'title': 'Storage model',
      'question': 'A cache uses x² + x MB at scale x. Find its local rate at 4. Find the limit of '
                  '(x² − 16) / (x − 4) + 1 as x approaches 4.',
      'notation': r"\lim_{x\to a} f(x)=L",
      'substitution': r"\lim_{x\to 4}\left(\frac{x^2-16}{x-4}+1\right)=2\cdot 4+1=9",
      'reading': 'Let x tend to 4 from both sides. Find the height the outputs approach.',
      'steps': ['Average change equals change in output divided by change in input. The linear '
                'term adds a constant rate of 1.',
                'Substitution gives zero divided by zero in the fraction. The hollow point marks '
                'that missing value. Nearby x values can still be used.',
                'Use the difference of squares. Replace x² − 16 by (x − 4)(x + 4). Multiplying '
                'back cancels the cross terms.',
                'For x different from 4, divide out the common factor x − 4. The remaining '
                'expression is x + 5.',
                'This line is continuous. Its value at the center is 4 + 4 + 1 = 9. That '
                'determines the limit.'],
      'answer': 'The limit is 9 MB per scale unit.',
      'check': 'At x = 3.99 and 4.01, the simplified outputs are 8.99 and 9.01. Their midpoint is '
               '9.'},
 15: {'title': 'Square image',
      'question': 'A square image has area x² in square inches. Find the local area change per '
                  'inch of side at 6 inches. Find the limit of (x² − 36) / (x − 6) as x approaches '
                  '6.',
      'notation': r"\lim_{x\to a} f(x)=L",
      'substitution': r"\lim_{x\to 6}\left(\frac{x^2-36}{x-6}\right)=2\cdot 6+0=12",
      'reading': 'Let x tend to 6 from both sides. Find the height the outputs approach.',
      'steps': ['Average change equals change in output divided by change in input. The linear '
                'term adds a constant rate of 0.',
                'Substitution gives zero divided by zero in the fraction. The hollow point marks '
                'that missing value. Nearby x values can still be used.',
                'Use the difference of squares. Replace x² − 36 by (x − 6)(x + 6). Multiplying '
                'back cancels the cross terms.',
                'For x different from 6, divide out the common factor x − 6. The remaining '
                'expression is x + 6.',
                'This line is continuous. Its value at the center is 6 + 6 + 0 = 12. That '
                'determines the limit.'],
      'answer': 'The limit is 12 in² per inch.',
      'check': 'At x = 5.99 and 6.01, the simplified outputs are 11.99 and 12.01. Their midpoint '
               'is 12.'}}
