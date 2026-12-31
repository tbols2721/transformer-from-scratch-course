"""50   Intersections of two lines

General notation
We say “M one times x plus b one equals m two times x plus b two.”

This example
We say “x equals 4 minus x. Twice x equals 4, so the intersection is (2, 2).”

OpenStax, Algebra and Trigonometry 2e, §11.1  Systems of linear equations two variables
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/11-1-systems-of-linear-equations-two-variables"

CARD_NOTATION = (
    r"m_1x+b_1=m_2x+b_2",
    r"x=4-x\quad\Longrightarrow\quad 2x=4,\quad (x,y)=(2,2)",
)


# %% 50.01  Opposite slopes
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      x=-x+4\quad\Longrightarrow\quad (x,y)=(2,2)
# We say “Set the two rules equal. x equals negative x plus 4. The lines meet at (2, 2).”
def example_01():
    """Compare y = x and y = −x + 4."""
    m, b, r, c = 1, 0, -1, 4
    x = (c-b)/(m-r)
    result = (x, m*x+b)
    return result


# %% 50.02  An output target
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      2x+1=7\quad\Longrightarrow\quad (x,y)=(3,7)
# We say “Set the two rules equal. 2 x plus 1 equals 7. The lines meet at (3, 7).”
def example_02():
    """Compare y = 2x + 1 and y = 7."""
    m, b, r, c = 2, 1, 0, 7
    x = (c-b)/(m-r)
    result = (x, m*x+b)
    return result


# %% 50.03  Parallel lines
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      x+2=x-3\quad\Longrightarrow\quad \emptyset
# We say “Solving would require that x plus 2 equals x minus 3. There is no intersection.”
def example_03():
    """Compare y = x + 2 and y = x − 3."""
    m, b, r, c = 1, 2, 1, -3
    result = "all" if m == r and b == c else "none"
    return result


# %% 50.04  The same line twice
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      0.5x+1=0.5x+1\quad\Longrightarrow\quad x\in\mathbb{R}
# We say “Set the two rules equal. 0.5 x plus 1 equals 0.5 x plus 1. Every real input
# works.”
def example_04():
    """Compare y = 0.5x + 1 and y = 0.5x + 1."""
    m, b, r, c = 0.5, 1, 0.5, 1
    result = "all" if m == r and b == c else "none"
    return result


# %% 50.05  A shared origin
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      x=3x\quad\Longrightarrow\quad (x,y)=(0,0)
# We say “Set the two rules equal. x equals 3 x. The lines meet at (0, 0).”
def example_05():
    """Compare y = x and y = 3x."""
    m, b, r, c = 1, 0, 3, 0
    x = (c-b)/(m-r)
    result = (x, m*x+b)
    return result


# %% 50.06  Meet at a negative input
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      -x-2=x+2\quad\Longrightarrow\quad (x,y)=(-2,0)
# We say “Set the two rules equal. negative x minus 2 equals x plus 2. The lines meet at
# (negative 2, 0).”
def example_06():
    """Compare y = −x − 2 and y = x + 2."""
    m, b, r, c = -1, -2, 1, 2
    x = (c-b)/(m-r)
    result = (x, m*x+b)
    return result


# %% 50.07  Fractional slopes
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      0.5x+2=-0.5x+3\quad\Longrightarrow\quad (x,y)=(1,2.5)
# We say “Set the two rules equal. 0.5 x plus 2 equals negative 0.5 x plus 3. The lines meet
# at (1, 2.5).”
def example_07():
    """Compare y = 0.5x + 2 and y = -0.5x + 3."""
    m, b, r, c = 0.5, 2, -0.5, 3
    x = (c-b)/(m-r)
    result = (x, m*x+b)
    return result


# %% 50.08  A fractional crossing
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      3x-1=-x+1\quad\Longrightarrow\quad (x,y)=(0.5,0.5)
# We say “Set the two rules equal. 3 x minus 1 equals negative x plus 1. The lines meet at
# (0.5, 0.5).”
def example_08():
    """Compare y = 3x − 1 and y = −x + 1."""
    m, b, r, c = 3, -1, -1, 1
    x = (c-b)/(m-r)
    result = (x, m*x+b)
    return result


# %% 50.09  Two constant heights
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      2=1\quad\Longrightarrow\quad \emptyset
# We say “Solving would require that 2 equals 1. There is no intersection.”
def example_09():
    """Compare y = 2 and y = 1."""
    m, b, r, c = 0, 2, 0, 1
    result = "all" if m == r and b == c else "none"
    return result


# %% 50.10  Both lines descend
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      -2x+3=-x+1\quad\Longrightarrow\quad (x,y)=(2,-1)
# We say “Set the two rules equal. negative 2 x plus 3 equals negative x plus 1. The lines
# meet at (2, negative 1).”
def example_10():
    """Compare y = -2x + 3 and y = −x + 1."""
    m, b, r, c = -2, 3, -1, 1
    x = (c-b)/(m-r)
    result = (x, m*x+b)
    return result


# %% 50.11  Rental plans
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      2x+8=4x\quad\Longrightarrow\quad (x,y)=(4,16)
# We say “Set the two rules equal. 2 x plus 8 equals 4 x. The lines meet at (4, 16).”
def example_11():
    """Compare $8 plus $2 per hour with $4 per hour. Compare y = 2x + 8 and y = 4x."""
    m, b, r, c = 2, 8, 4, 0
    x = (c-b)/(m-r)
    result = (x, m*x+b)
    return result


# %% 50.12  Two savers
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      3x=x+10\quad\Longrightarrow\quad (x,y)=(5,15)
# We say “Set the two rules equal. 3 x equals x plus 10. The lines meet at (5, 15).”
def example_12():
    """One saves $3 weekly. Another starts with $10 and saves $1 weekly. Compare y = 3x and y = x + 10."""
    m, b, r, c = 3, 0, 1, 10
    x = (c-b)/(m-r)
    result = (x, m*x+b)
    return result


# %% 50.13  Tank levels
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      -2x+20=x+2\quad\Longrightarrow\quad (x,y)=(6,8)
# We say “Set the two rules equal. negative 2 x plus 20 equals x plus 2. The lines meet at
# (6, 8).”
def example_13():
    """One tank loses 2 L per minute from 20 L. Another gains 1 L per minute from 2 L. Compare y = -2x + 20 and y = x + 2."""
    m, b, r, c = -2, 20, 1, 2
    x = (c-b)/(m-r)
    result = (x, m*x+b)
    return result


# %% 50.14  Two taxi fares
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      5x+5=3x+15\quad\Longrightarrow\quad (x,y)=(5,30)
# We say “Set the two rules equal. 5 x plus 5 equals 3 x plus 15. The lines meet at (5,
# 30).”
def example_14():
    """Compare a $5 fee plus $5 per km with $15 plus $3 per km. Compare y = 5x + 5 and y = 3x + 15."""
    m, b, r, c = 5, 5, 3, 15
    x = (c-b)/(m-r)
    result = (x, m*x+b)
    return result


# %% 50.15  Break-even sales
# General notation  m_1x+b_1=m_2x+b_2
# We say “M one times x plus b one equals m two times x plus b two.”
# This example      12x=8x+20\quad\Longrightarrow\quad (x,y)=(5,60)
# We say “Set the two rules equal. 12 x equals 8 x plus 20. The lines meet at (5, 60).”
def example_15():
    """Each item earns $12 in revenue and costs $8. Include a $20 setup cost. Compare y = 12x and y = 8x + 20."""
    m, b, r, c = 12, 0, 8, 20
    x = (c-b)/(m-r)
    result = (x, m*x+b)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Opposite slopes',
     'question': 'Compare y = x and y = −x + 4.',
     'notation': r"m_1x+b_1=m_2x+b_2",
     'substitution': r"x=-x+4\quad\Longrightarrow\quad (x,y)=(2,2)",
     'reading': 'Set 1 times x equal to -1 times x plus 4. Solve for a common input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Draw y = x in teal. Start '
               'at 0 and change the height by 1 for each step to the right.',
               'Draw y = −x + 4 as a dashed line. Start at 4 and use slope -1. At a meeting point '
               'both heights agree.',
               'Set the expressions equal. Subtract (-1)x and subtract 0 on both sides. The '
               'remaining equation is 2x = 4.',
               'Divide both sides by 2. This gives x = 4 / 2 = 2. Substitute into the teal rule to '
               'get y = 2 + 0 = 2.'],
     'answer': 'The intersection is (2, 2). ',
     'check': 'Test the dashed rule independently. -1 × 2 + 4 = 2. The unequal slopes allow only '
              'one crossing.'},
 2: {'title': 'An output target',
     'question': 'Compare y = 2x + 1 and y = 7.',
     'notation': r"m_1x+b_1=m_2x+b_2",
     'substitution': r"2x+1=7\quad\Longrightarrow\quad (x,y)=(3,7)",
     'reading': 'Set 2 times x plus 1 equal to 7. Solve for a common input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Draw y = 2x + 1 in teal. '
               'Start at 1 and change the height by 2 for each step to the right.',
               'Draw y = 7 as a dashed line. Start at 7 and use slope 0. At a meeting point both '
               'heights agree.',
               'Set the expressions equal. Subtract 0x and subtract 1 on both sides. The remaining '
               'equation is 2x = 6.',
               'Divide both sides by 2. This gives x = 6 / 2 = 3. Substitute into the teal rule to '
               'get y = 6 + 1 = 7.'],
     'answer': 'The intersection is (3, 7). ',
     'check': 'Test the dashed rule independently. 0 × 3 + 7 = 7. The unequal slopes allow only '
              'one crossing.'},
 3: {'title': 'Parallel lines',
     'question': 'Compare y = x + 2 and y = x − 3.',
     'notation': r"m_1x+b_1=m_2x+b_2",
     'substitution': r"x+2=x-3\quad\Longrightarrow\quad \emptyset",
     'reading': 'Set 1 times x plus 2 equal to 1 times x minus 3. Solve for a common input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Draw y = x + 2 in teal. '
               'Start at 2 and change the height by 1 for each step to the right.',
               'Draw y = x − 3 as a dashed line. Start at -3 and use slope 1. At a meeting point '
               'both heights agree.',
               'Set the expressions equal. Subtract 1x and subtract 2 on both sides. The remaining '
               'equation is 0x = -5.',
               'The coefficient of x is zero. Division by zero is undefined. Compare the constants '
               'instead. There is no value of x that makes zero equal -5.'],
     'answer': 'The lines are parallel and distinct. No input produces equal heights.',
     'check': 'The signed vertical gap is constant. At x = 0 it is 5. At x = 1 it remains 5 '
              'because the slopes cancel.'},
 4: {'title': 'The same line twice',
     'question': 'Compare y = 0.5x + 1 and y = 0.5x + 1.',
     'notation': r"m_1x+b_1=m_2x+b_2",
     'substitution': r"0.5x+1=0.5x+1\quad\Longrightarrow\quad x\in\mathbb{R}",
     'reading': 'Set 0.5 times x plus 1 equal to 0.5 times x plus 1. Solve for a common input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Draw y = 0.5x + 1 in '
               'teal. Start at 1 and change the height by 0.5 for each step to the right.',
               'Draw y = 0.5x + 1 as a dashed line. Start at 1 and use slope 0.5. At a meeting '
               'point both heights agree.',
               'Set the expressions equal. Subtract 0.5x and subtract 1 on both sides. The '
               'remaining equation is 0x = 0.',
               'The coefficient of x is zero. Division by zero is undefined. Compare the constants '
               'instead. Every input satisfies 0 = 0.'],
     'answer': 'The lines coincide. Every point on the line is shared.',
     'check': 'The signed vertical gap is constant. At x = 0 it is 0. At x = 1 it remains 0 '
              'because the slopes cancel.'},
 5: {'title': 'A shared origin',
     'question': 'Compare y = x and y = 3x.',
     'notation': r"m_1x+b_1=m_2x+b_2",
     'substitution': r"x=3x\quad\Longrightarrow\quad (x,y)=(0,0)",
     'reading': 'Set 1 times x equal to 3 times x. Solve for a common input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Draw y = x in teal. Start '
               'at 0 and change the height by 1 for each step to the right.',
               'Draw y = 3x as a dashed line. Start at 0 and use slope 3. At a meeting point both '
               'heights agree.',
               'Set the expressions equal. Subtract 3x and subtract 0 on both sides. The remaining '
               'equation is -2x = 0.',
               'Divide both sides by -2. This gives x = 0 / (-2) = 0. Substitute into the teal '
               'rule to get y = 0 + 0 = 0.'],
     'answer': 'The intersection is (0, 0). ',
     'check': 'Test the dashed rule independently. 3 × 0 + 0 = 0. The unequal slopes allow only '
              'one crossing.'},
 6: {'title': 'Meet at a negative input',
     'question': 'Compare y = −x − 2 and y = x + 2.',
     'notation': r"m_1x+b_1=m_2x+b_2",
     'substitution': r"-x-2=x+2\quad\Longrightarrow\quad (x,y)=(-2,0)",
     'reading': 'Set -1 times x minus 2 equal to 1 times x plus 2. Solve for a common input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Draw y = −x − 2 in teal. '
               'Start at -2 and change the height by -1 for each step to the right.',
               'Draw y = x + 2 as a dashed line. Start at 2 and use slope 1. At a meeting point '
               'both heights agree.',
               'Set the expressions equal. Subtract 1x and subtract (-2) on both sides. The '
               'remaining equation is -2x = 4.',
               'Divide both sides by -2. This gives x = 4 / (-2) = -2. Substitute into the teal '
               'rule to get y = 2 + (-2) = 0.'],
     'answer': 'The intersection is (-2, 0). ',
     'check': 'Test the dashed rule independently. 1 × (-2) + 2 = 0. The unequal slopes allow only '
              'one crossing.'},
 7: {'title': 'Fractional slopes',
     'question': 'Compare y = 0.5x + 2 and y = -0.5x + 3.',
     'notation': r"m_1x+b_1=m_2x+b_2",
     'substitution': r"0.5x+2=-0.5x+3\quad\Longrightarrow\quad (x,y)=(1,2.5)",
     'reading': 'Set 0.5 times x plus 2 equal to -0.5 times x plus 3. Solve for a common input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Draw y = 0.5x + 2 in '
               'teal. Start at 2 and change the height by 0.5 for each step to the right.',
               'Draw y = -0.5x + 3 as a dashed line. Start at 3 and use slope -0.5. At a meeting '
               'point both heights agree.',
               'Set the expressions equal. Subtract (-0.5)x and subtract 2 on both sides. The '
               'remaining equation is 1x = 1.',
               'Divide both sides by 1. This gives x = 1 / 1 = 1. Substitute into the teal rule to '
               'get y = 0.5 + 2 = 2.5.'],
     'answer': 'The intersection is (1, 2.5). ',
     'check': 'Test the dashed rule independently. -0.5 × 1 + 3 = 2.5. The unequal slopes allow '
              'only one crossing.'},
 8: {'title': 'A fractional crossing',
     'question': 'Compare y = 3x − 1 and y = −x + 1.',
     'notation': r"m_1x+b_1=m_2x+b_2",
     'substitution': r"3x-1=-x+1\quad\Longrightarrow\quad (x,y)=(0.5,0.5)",
     'reading': 'Set 3 times x minus 1 equal to -1 times x plus 1. Solve for a common input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Draw y = 3x − 1 in teal. '
               'Start at -1 and change the height by 3 for each step to the right.',
               'Draw y = −x + 1 as a dashed line. Start at 1 and use slope -1. At a meeting point '
               'both heights agree.',
               'Set the expressions equal. Subtract (-1)x and subtract (-1) on both sides. The '
               'remaining equation is 4x = 2.',
               'Divide both sides by 4. This gives x = 2 / 4 = 0.5. Substitute into the teal rule '
               'to get y = 1.5 + (-1) = 0.5.'],
     'answer': 'The intersection is (0.5, 0.5). ',
     'check': 'Test the dashed rule independently. -1 × 0.5 + 1 = 0.5. The unequal slopes allow '
              'only one crossing.'},
 9: {'title': 'Two constant heights',
     'question': 'Compare y = 2 and y = 1.',
     'notation': r"m_1x+b_1=m_2x+b_2",
     'substitution': r"2=1\quad\Longrightarrow\quad \emptyset",
     'reading': 'Set 2 equal to 1. Solve for a common input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Draw y = 2 in teal. Start '
               'at 2 and change the height by 0 for each step to the right.',
               'Draw y = 1 as a dashed line. Start at 1 and use slope 0. At a meeting point both '
               'heights agree.',
               'Set the expressions equal. Subtract 0x and subtract 2 on both sides. The remaining '
               'equation is 0x = -1.',
               'The coefficient of x is zero. Division by zero is undefined. Compare the constants '
               'instead. There is no value of x that makes zero equal -1.'],
     'answer': 'The lines are parallel and distinct. No input produces equal heights.',
     'check': 'The signed vertical gap is constant. At x = 0 it is 1. At x = 1 it remains 1 '
              'because the slopes cancel.'},
 10: {'title': 'Both lines descend',
      'question': 'Compare y = -2x + 3 and y = −x + 1.',
      'notation': r"m_1x+b_1=m_2x+b_2",
      'substitution': r"-2x+3=-x+1\quad\Longrightarrow\quad (x,y)=(2,-1)",
      'reading': 'Set -2 times x plus 3 equal to -1 times x plus 1. Solve for a common input.',
      'steps': ['Put x on the horizontal axis and y on the vertical axis. Draw y = -2x + 3 in '
                'teal. Start at 3 and change the height by -2 for each step to the right.',
                'Draw y = −x + 1 as a dashed line. Start at 1 and use slope -1. At a meeting point '
                'both heights agree.',
                'Set the expressions equal. Subtract (-1)x and subtract 3 on both sides. The '
                'remaining equation is -1x = -2.',
                'Divide both sides by -1. This gives x = -2 / (-1) = 2. Substitute into the teal '
                'rule to get y = -4 + 3 = -1.'],
      'answer': 'The intersection is (2, -1). ',
      'check': 'Test the dashed rule independently. -1 × 2 + 1 = -1. The unequal slopes allow only '
               'one crossing.'},
 11: {'title': 'Rental plans',
      'question': 'Compare $8 plus $2 per hour with $4 per hour. Compare y = 2x + 8 and y = 4x.',
      'notation': r"m_1x+b_1=m_2x+b_2",
      'substitution': r"2x+8=4x\quad\Longrightarrow\quad (x,y)=(4,16)",
      'reading': 'Set 2 times x plus 8 equal to 4 times x. Solve for a common input.',
      'steps': ['Put hours on the horizontal axis and cost ($) on the vertical axis. Draw y = 2x + '
                '8 in teal. Start at 8 and change the height by 2 for each step to the right.',
                'Draw y = 4x as a dashed line. Start at 0 and use slope 4. At a meeting point both '
                'heights agree.',
                'Set the expressions equal. Subtract 4x and subtract 8 on both sides. The '
                'remaining equation is -2x = -8.',
                'Divide both sides by -2. This gives x = -8 / (-2) = 4. Substitute into the teal '
                'rule to get y = 8 + 8 = 16.'],
      'answer': 'The intersection is (4, 16). Both plans cost $16 for 4 hours.',
      'check': 'Test the dashed rule independently. 4 × 4 + 0 = 16. The unequal slopes allow only '
               'one crossing.'},
 12: {'title': 'Two savers',
      'question': 'One saves $3 weekly. Another starts with $10 and saves $1 weekly. Compare y = '
                  '3x and y = x + 10.',
      'notation': r"m_1x+b_1=m_2x+b_2",
      'substitution': r"3x=x+10\quad\Longrightarrow\quad (x,y)=(5,15)",
      'reading': 'Set 3 times x equal to 1 times x plus 10. Solve for a common input.',
      'steps': ['Put weeks on the horizontal axis and savings ($) on the vertical axis. Draw y = '
                '3x in teal. Start at 0 and change the height by 3 for each step to the right.',
                'Draw y = x + 10 as a dashed line. Start at 10 and use slope 1. At a meeting point '
                'both heights agree.',
                'Set the expressions equal. Subtract 1x and subtract 0 on both sides. The '
                'remaining equation is 2x = 10.',
                'Divide both sides by 2. This gives x = 10 / 2 = 5. Substitute into the teal rule '
                'to get y = 15 + 0 = 15.'],
      'answer': 'The intersection is (5, 15). After 5 weeks both have $15.',
      'check': 'Test the dashed rule independently. 1 × 5 + 10 = 15. The unequal slopes allow only '
               'one crossing.'},
 13: {'title': 'Tank levels',
      'question': 'One tank loses 2 L per minute from 20 L. Another gains 1 L per minute from 2 L. '
                  'Compare y = -2x + 20 and y = x + 2.',
      'notation': r"m_1x+b_1=m_2x+b_2",
      'substitution': r"-2x+20=x+2\quad\Longrightarrow\quad (x,y)=(6,8)",
      'reading': 'Set -2 times x plus 20 equal to 1 times x plus 2. Solve for a common input.',
      'steps': ['Put time (min) on the horizontal axis and volume (L) on the vertical axis. Draw y '
                '= -2x + 20 in teal. Start at 20 and change the height by -2 for each step to the '
                'right.',
                'Draw y = x + 2 as a dashed line. Start at 2 and use slope 1. At a meeting point '
                'both heights agree.',
                'Set the expressions equal. Subtract 1x and subtract 20 on both sides. The '
                'remaining equation is -3x = -18.',
                'Divide both sides by -3. This gives x = -18 / (-3) = 6. Substitute into the teal '
                'rule to get y = -12 + 20 = 8.'],
      'answer': 'The intersection is (6, 8). At minute 6 each tank holds 8 L.',
      'check': 'Test the dashed rule independently. 1 × 6 + 2 = 8. The unequal slopes allow only '
               'one crossing.'},
 14: {'title': 'Two taxi fares',
      'question': 'Compare a $5 fee plus $5 per km with $15 plus $3 per km. Compare y = 5x + 5 and '
                  'y = 3x + 15.',
      'notation': r"m_1x+b_1=m_2x+b_2",
      'substitution': r"5x+5=3x+15\quad\Longrightarrow\quad (x,y)=(5,30)",
      'reading': 'Set 5 times x plus 5 equal to 3 times x plus 15. Solve for a common input.',
      'steps': ['Put distance (km) on the horizontal axis and cost ($) on the vertical axis. Draw '
                'y = 5x + 5 in teal. Start at 5 and change the height by 5 for each step to the '
                'right.',
                'Draw y = 3x + 15 as a dashed line. Start at 15 and use slope 3. At a meeting '
                'point both heights agree.',
                'Set the expressions equal. Subtract 3x and subtract 5 on both sides. The '
                'remaining equation is 2x = 10.',
                'Divide both sides by 2. This gives x = 10 / 2 = 5. Substitute into the teal rule '
                'to get y = 25 + 5 = 30.'],
      'answer': 'The intersection is (5, 30). Each trip costs $30 at 5 km.',
      'check': 'Test the dashed rule independently. 3 × 5 + 15 = 30. The unequal slopes allow only '
               'one crossing.'},
 15: {'title': 'Break-even sales',
      'question': 'Each item earns $12 in revenue and costs $8. Include a $20 setup cost. Compare '
                  'y = 12x and y = 8x + 20.',
      'notation': r"m_1x+b_1=m_2x+b_2",
      'substitution': r"12x=8x+20\quad\Longrightarrow\quad (x,y)=(5,60)",
      'reading': 'Set 12 times x equal to 8 times x plus 20. Solve for a common input.',
      'steps': ['Put items on the horizontal axis and amount ($) on the vertical axis. Draw y = '
                '12x in teal. Start at 0 and change the height by 12 for each step to the right.',
                'Draw y = 8x + 20 as a dashed line. Start at 20 and use slope 8. At a meeting '
                'point both heights agree.',
                'Set the expressions equal. Subtract 8x and subtract 0 on both sides. The '
                'remaining equation is 4x = 20.',
                'Divide both sides by 4. This gives x = 20 / 4 = 5. Substitute into the teal rule '
                'to get y = 60 + 0 = 60.'],
      'answer': 'The intersection is (5, 60). Five items give $60 of revenue and $60 of cost.',
      'check': 'Test the dashed rule independently. 8 × 5 + 20 = 60. The unequal slopes allow only '
               'one crossing.'}}
