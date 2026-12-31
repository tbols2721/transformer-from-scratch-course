"""51   Piecewise functions

General notation
We say “Use the first rule when x is less than h. Use the second rule when x is greater than or equal to h.”

This example
We say “f of x equals negative 1 below zero and 1 at or above zero. The value at zero is 1.”

OpenStax, Algebra and Trigonometry 2e, §3.2  Domain and range
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-2-domain-and-range"

CARD_NOTATION = (
    r"x<h\quad\mathrm{or}\quad x\geq h",
    r"f(x)=-1\ (x<0),\quad f(x)=1\ (x\geq0),\quad f(0)=1",
)


# %% 51.01  A jump at zero
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=-1\ (x<0),\quad f(x)=1\ (x\geq 0),\quad f(0)=1
# We say “For x less than 0, use negative 1. For x greater than or equal to 0, use 1. So f
# of 0 equals 1.”
def example_01():
    """Use -1 for x < 0 and 1 for x ≥ 0."""
    h, m, b, r, c = 0, 0, -1, 0, 1
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# %% 51.02  Build the absolute value
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=-x\ (x<0),\quad f(x)=x\ (x\geq 0),\quad f(0)=0
# We say “For x less than 0, use negative x. For x greater than or equal to 0, use x. So f
# of 0 equals 0.”
def example_02():
    """Use −x for x < 0 and x for x ≥ 0."""
    h, m, b, r, c = 0, -1, 0, 1, 0
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# %% 51.03  Step up at one
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=x\ (x<1),\quad f(x)=3\ (x\geq 1),\quad f(1)=3
# We say “For x less than 1, use x. For x greater than or equal to 1, use 3. So f of 1
# equals 3.”
def example_03():
    """Use x for x < 1 and 3 for x ≥ 1."""
    h, m, b, r, c = 1, 1, 0, 0, 3
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# %% 51.04  Join two pieces
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=2\ (x<-1),\quad f(x)=-x+1\ (x\geq -1),\quad f(-1)=2
# We say “For x less than negative 1, use 2. For x greater than or equal to negative 1, use
# negative x plus 1. So f of negative 1 equals 2.”
def example_04():
    """Use 2 for x < -1 and −x + 1 for x ≥ -1."""
    h, m, b, r, c = -1, 0, 2, -1, 1
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# %% 51.05  A change of slope
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=2x\ (x<2),\quad f(x)=x+2\ (x\geq 2),\quad f(2)=4
# We say “For x less than 2, use 2 x. For x greater than or equal to 2, use x plus 2. So f
# of 2 equals 4.”
def example_05():
    """Use 2x for x < 2 and x + 2 for x ≥ 2."""
    h, m, b, r, c = 2, 2, 0, 1, 2
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# %% 51.06  A peak
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=x+2\ (x<0),\quad f(x)=-x+2\ (x\geq 0),\quad f(0)=2
# We say “For x less than 0, use x plus 2. For x greater than or equal to 0, use negative x
# plus 2. So f of 0 equals 2.”
def example_06():
    """Use x + 2 for x < 0 and −x + 2 for x ≥ 0."""
    h, m, b, r, c = 0, 1, 2, -1, 2
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# %% 51.07  Parallel segments
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=x\ (x<-2),\quad f(x)=x+1\ (x\geq -2),\quad f(-2)=-1
# We say “For x less than negative 2, use x. For x greater than or equal to negative 2, use
# x plus 1. So f of negative 2 equals negative 1.”
def example_07():
    """Use x for x < -2 and x + 1 for x ≥ -2."""
    h, m, b, r, c = -2, 1, 0, 1, 1
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# %% 51.08  A half-unit cutoff
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=1\ (x<0.5),\quad f(x)=0\ (x\geq 0.5),\quad f(0.5)=0
# We say “For x less than 0.5, use 1. For x greater than or equal to 0.5, use 0. So f of 0.5
# equals 0.”
def example_08():
    """Use 1 for x < 0.5 and 0 for x ≥ 0.5."""
    h, m, b, r, c = 0.5, 0, 1, 0, 0
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# %% 51.09  Step down
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=-x+4\ (x<3),\quad f(x)=0\ (x\geq 3),\quad f(3)=0
# We say “For x less than 3, use negative x plus 4. For x greater than or equal to 3, use 0.
# So f of 3 equals 0.”
def example_09():
    """Use −x + 4 for x < 3 and 0 for x ≥ 3."""
    h, m, b, r, c = 3, -1, 4, 0, 0
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# %% 51.10  A flat second branch
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=2x-1\ (x<0),\quad f(x)=-1\ (x\geq 0),\quad f(0)=-1
# We say “For x less than 0, use 2 x minus 1. For x greater than or equal to 0, use negative
# 1. So f of 0 equals negative 1.”
def example_10():
    """Use 2x − 1 for x < 0 and -1 for x ≥ 0."""
    h, m, b, r, c = 0, 2, -1, 0, -1
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# %% 51.11  Entry price
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=5\ (x<3),\quad f(x)=8\ (x\geq 3),\quad f(3)=8
# We say “For x less than 3, use 5. For x greater than or equal to 3, use 8. So f of 3
# equals 8.”
def example_11():
    """An entry costs $5 for less than 3 hours and $8 from 3 hours onward. Use 5 for x < 3 and 8 for x ≥ 3."""
    h, m, b, r, c = 3, 0, 5, 0, 8
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# %% 51.12  Hourly billing
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=2x\ (x<4),\quad f(x)=x+4\ (x\geq 4),\quad f(4)=8
# We say “For x less than 4, use 2 x. For x greater than or equal to 4, use x plus 4. So f
# of 4 equals 8.”
def example_12():
    """Charge $2 per hour for the first 4 hours and $1 for each further hour. Use 2x for x < 4 and x + 4 for x ≥ 4."""
    h, m, b, r, c = 4, 2, 0, 1, 4
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# %% 51.13  Delivery radius
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=0\ (x<5),\quad f(x)=2x-10\ (x\geq 5),\quad f(5)=0
# We say “For x less than 5, use 0. For x greater than or equal to 5, use 2 x minus 10. So f
# of 5 equals 0.”
def example_13():
    """Delivery is free for 5 km. Charge $2 per additional km. Use 0 for x < 5 and 2x − 10 for x ≥ 5."""
    h, m, b, r, c = 5, 0, 0, 2, -10
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# %% 51.14  Tank cutoff
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=-2x+8\ (x<4),\quad f(x)=0\ (x\geq 4),\quad f(4)=0
# We say “For x less than 4, use negative 2 x plus 8. For x greater than or equal to 4, use
# 0. So f of 4 equals 0.”
def example_14():
    """A tank starts at 8 L and drains 2 L per minute until empty. Use -2x + 8 for x < 4 and 0 for x ≥ 4."""
    h, m, b, r, c = 4, -2, 8, 0, 0
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# %% 51.15  Robot stop
# General notation  f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)
# We say “f of x equals L of x for x less than h, and R of x for x greater than or equal to
# h.”
# This example      f(x)=x\ (x<2),\quad f(x)=2\ (x\geq 2),\quad f(2)=2
# We say “For x less than 2, use x. For x greater than or equal to 2, use 2. So f of 2
# equals 2.”
def example_15():
    """A robot moves 1 m per second for 2 seconds, then stops. Use x for x < 2 and 2 for x ≥ 2."""
    h, m, b, r, c = 2, 1, 0, 0, 2
    xs = [h-1, h, h+1]
    result = [m*x+b if x < h else r*x+c for x in xs]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'A jump at zero',
     'question': 'Use -1 for x < 0 and 1 for x ≥ 0.',
     'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
     'substitution': r"f(x)=-1\ (x<0),\quad f(x)=1\ (x\geq 0),\quad f(0)=1",
     'reading': 'The first rule stops just before 0. The second rule includes 0.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Place the cutoff at 0. '
               'Test a point one unit to its left. The first rule gives (-1, -1).',
               'Extend that segment toward x = 0. Its height approaches -1. The strict inequality '
               'excludes the endpoint from the first piece.',
               'At equality use the second rule. Compute 0 × 0 + 1 = 1. Put a solid dot at (0, 1).',
               'Test one unit farther right. Mark (1, 1) and draw the second piece. Keep the left '
               'endpoint open. Leave the vertical gap empty.'],
     'answer': 'f(0) = 1. The signed jump is 1 − (-1) = 2.',
     'check': 'At -0.01 the first rule gives -1. At 0.01 the second gives 1. Inspect both sides '
              'separately.'},
 2: {'title': 'Build the absolute value',
     'question': 'Use −x for x < 0 and x for x ≥ 0.',
     'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
     'substitution': r"f(x)=-x\ (x<0),\quad f(x)=x\ (x\geq 0),\quad f(0)=0",
     'reading': 'The first rule stops just before 0. The second rule includes 0.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Place the cutoff at 0. '
               'Test a point one unit to its left. The first rule gives (-1, 1).',
               'Extend that segment toward x = 0. Its height approaches 0. The strict inequality '
               'excludes the endpoint from the first piece.',
               'At equality use the second rule. Compute 1 × 0 + 0 = 0. Put a solid dot at (0, 0).',
               'Test one unit farther right. Mark (1, 1) and draw the second piece. The solid dot '
               'fills the common endpoint.'],
     'answer': 'f(0) = 0. The pieces meet continuously.',
     'check': 'At -0.01 the first rule gives 0.01. At 0.01 the second gives 0.01. Inspect both '
              'sides separately.'},
 3: {'title': 'Step up at one',
     'question': 'Use x for x < 1 and 3 for x ≥ 1.',
     'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
     'substitution': r"f(x)=x\ (x<1),\quad f(x)=3\ (x\geq 1),\quad f(1)=3",
     'reading': 'The first rule stops just before 1. The second rule includes 1.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Place the cutoff at 1. '
               'Test a point one unit to its left. The first rule gives (0, 0).',
               'Extend that segment toward x = 1. Its height approaches 1. The strict inequality '
               'excludes the endpoint from the first piece.',
               'At equality use the second rule. Compute 0 × 1 + 3 = 3. Put a solid dot at (1, 3).',
               'Test one unit farther right. Mark (2, 3) and draw the second piece. Keep the left '
               'endpoint open. Leave the vertical gap empty.'],
     'answer': 'f(1) = 3. The signed jump is 3 − 1 = 2.',
     'check': 'At 0.99 the first rule gives 0.99. At 1.01 the second gives 3. Inspect both sides '
              'separately.'},
 4: {'title': 'Join two pieces',
     'question': 'Use 2 for x < -1 and −x + 1 for x ≥ -1.',
     'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
     'substitution': r"f(x)=2\ (x<-1),\quad f(x)=-x+1\ (x\geq -1),\quad f(-1)=2",
     'reading': 'The first rule stops just before -1. The second rule includes -1.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Place the cutoff at -1. '
               'Test a point one unit to its left. The first rule gives (-2, 2).',
               'Extend that segment toward x = -1. Its height approaches 2. The strict inequality '
               'excludes the endpoint from the first piece.',
               'At equality use the second rule. Compute -1 × (-1) + 1 = 2. Put a solid dot at '
               '(-1, 2).',
               'Test one unit farther right. Mark (0, 1) and draw the second piece. The solid dot '
               'fills the common endpoint.'],
     'answer': 'f(-1) = 2. The pieces meet continuously.',
     'check': 'At -1.01 the first rule gives 2. At -0.99 the second gives 1.99. Inspect both sides '
              'separately.'},
 5: {'title': 'A change of slope',
     'question': 'Use 2x for x < 2 and x + 2 for x ≥ 2.',
     'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
     'substitution': r"f(x)=2x\ (x<2),\quad f(x)=x+2\ (x\geq 2),\quad f(2)=4",
     'reading': 'The first rule stops just before 2. The second rule includes 2.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Place the cutoff at 2. '
               'Test a point one unit to its left. The first rule gives (1, 2).',
               'Extend that segment toward x = 2. Its height approaches 4. The strict inequality '
               'excludes the endpoint from the first piece.',
               'At equality use the second rule. Compute 1 × 2 + 2 = 4. Put a solid dot at (2, 4).',
               'Test one unit farther right. Mark (3, 5) and draw the second piece. The solid dot '
               'fills the common endpoint.'],
     'answer': 'f(2) = 4. The pieces meet continuously.',
     'check': 'At 1.99 the first rule gives 3.98. At 2.01 the second gives 4.01. Inspect both '
              'sides separately.'},
 6: {'title': 'A peak',
     'question': 'Use x + 2 for x < 0 and −x + 2 for x ≥ 0.',
     'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
     'substitution': r"f(x)=x+2\ (x<0),\quad f(x)=-x+2\ (x\geq 0),\quad f(0)=2",
     'reading': 'The first rule stops just before 0. The second rule includes 0.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Place the cutoff at 0. '
               'Test a point one unit to its left. The first rule gives (-1, 1).',
               'Extend that segment toward x = 0. Its height approaches 2. The strict inequality '
               'excludes the endpoint from the first piece.',
               'At equality use the second rule. Compute -1 × 0 + 2 = 2. Put a solid dot at (0, '
               '2).',
               'Test one unit farther right. Mark (1, 1) and draw the second piece. The solid dot '
               'fills the common endpoint.'],
     'answer': 'f(0) = 2. The pieces meet continuously.',
     'check': 'At -0.01 the first rule gives 1.99. At 0.01 the second gives 1.99. Inspect both '
              'sides separately.'},
 7: {'title': 'Parallel segments',
     'question': 'Use x for x < -2 and x + 1 for x ≥ -2.',
     'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
     'substitution': r"f(x)=x\ (x<-2),\quad f(x)=x+1\ (x\geq -2),\quad f(-2)=-1",
     'reading': 'The first rule stops just before -2. The second rule includes -2.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Place the cutoff at -2. '
               'Test a point one unit to its left. The first rule gives (-3, -3).',
               'Extend that segment toward x = -2. Its height approaches -2. The strict inequality '
               'excludes the endpoint from the first piece.',
               'At equality use the second rule. Compute 1 × (-2) + 1 = -1. Put a solid dot at '
               '(-2, -1).',
               'Test one unit farther right. Mark (-1, 0) and draw the second piece. Keep the left '
               'endpoint open. Leave the vertical gap empty.'],
     'answer': 'f(-2) = -1. The signed jump is -1 − (-2) = 1.',
     'check': 'At -2.01 the first rule gives -2.01. At -1.99 the second gives -0.99. Inspect both '
              'sides separately.'},
 8: {'title': 'A half-unit cutoff',
     'question': 'Use 1 for x < 0.5 and 0 for x ≥ 0.5.',
     'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
     'substitution': r"f(x)=1\ (x<0.5),\quad f(x)=0\ (x\geq 0.5),\quad f(0.5)=0",
     'reading': 'The first rule stops just before 0.5. The second rule includes 0.5.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Place the cutoff at 0.5. '
               'Test a point one unit to its left. The first rule gives (-0.5, 1).',
               'Extend that segment toward x = 0.5. Its height approaches 1. The strict inequality '
               'excludes the endpoint from the first piece.',
               'At equality use the second rule. Compute 0 × 0.5 + 0 = 0. Put a solid dot at (0.5, '
               '0).',
               'Test one unit farther right. Mark (1.5, 0) and draw the second piece. Keep the '
               'left endpoint open. Leave the vertical gap empty.'],
     'answer': 'f(0.5) = 0. The signed jump is 0 − 1 = -1.',
     'check': 'At 0.49 the first rule gives 1. At 0.51 the second gives 0. Inspect both sides '
              'separately.'},
 9: {'title': 'Step down',
     'question': 'Use −x + 4 for x < 3 and 0 for x ≥ 3.',
     'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
     'substitution': r"f(x)=-x+4\ (x<3),\quad f(x)=0\ (x\geq 3),\quad f(3)=0",
     'reading': 'The first rule stops just before 3. The second rule includes 3.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Place the cutoff at 3. '
               'Test a point one unit to its left. The first rule gives (2, 2).',
               'Extend that segment toward x = 3. Its height approaches 1. The strict inequality '
               'excludes the endpoint from the first piece.',
               'At equality use the second rule. Compute 0 × 3 + 0 = 0. Put a solid dot at (3, 0).',
               'Test one unit farther right. Mark (4, 0) and draw the second piece. Keep the left '
               'endpoint open. Leave the vertical gap empty.'],
     'answer': 'f(3) = 0. The signed jump is 0 − 1 = -1.',
     'check': 'At 2.99 the first rule gives 1.01. At 3.01 the second gives 0. Inspect both sides '
              'separately.'},
 10: {'title': 'A flat second branch',
      'question': 'Use 2x − 1 for x < 0 and -1 for x ≥ 0.',
      'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
      'substitution': r"f(x)=2x-1\ (x<0),\quad f(x)=-1\ (x\geq 0),\quad f(0)=-1",
      'reading': 'The first rule stops just before 0. The second rule includes 0.',
      'steps': ['Put x on the horizontal axis and y on the vertical axis. Place the cutoff at 0. '
                'Test a point one unit to its left. The first rule gives (-1, -3).',
                'Extend that segment toward x = 0. Its height approaches -1. The strict inequality '
                'excludes the endpoint from the first piece.',
                'At equality use the second rule. Compute 0 × 0 + (-1) = -1. Put a solid dot at '
                '(0, -1).',
                'Test one unit farther right. Mark (1, -1) and draw the second piece. The solid '
                'dot fills the common endpoint.'],
      'answer': 'f(0) = -1. The pieces meet continuously.',
      'check': 'At -0.01 the first rule gives -1.02. At 0.01 the second gives -1. Inspect both '
               'sides separately.'},
 11: {'title': 'Entry price',
      'question': 'An entry costs $5 for less than 3 hours and $8 from 3 hours onward. Use 5 for x '
                  '< 3 and 8 for x ≥ 3.',
      'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
      'substitution': r"f(x)=5\ (x<3),\quad f(x)=8\ (x\geq 3),\quad f(3)=8",
      'reading': 'The first rule stops just before 3. The second rule includes 3.',
      'steps': ['Put time (h) on the horizontal axis and price ($) on the vertical axis. Place the '
                'cutoff at 3. Test a point one unit to its left. The first rule gives (2, 5).',
                'Extend that segment toward x = 3. Its height approaches 5. The strict inequality '
                'excludes the endpoint from the first piece.',
                'At equality use the second rule. Compute 0 × 3 + 8 = 8. Put a solid dot at (3, '
                '8).',
                'Test one unit farther right. Mark (4, 8) and draw the second piece. Keep the left '
                'endpoint open. Leave the vertical gap empty.'],
      'answer': 'f(3) = 8. The signed jump is 8 − 5 = 3.',
      'check': 'At 2.99 the first rule gives 5. At 3.01 the second gives 8. Inspect both sides '
               'separately.'},
 12: {'title': 'Hourly billing',
      'question': 'Charge $2 per hour for the first 4 hours and $1 for each further hour. Use 2x '
                  'for x < 4 and x + 4 for x ≥ 4.',
      'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
      'substitution': r"f(x)=2x\ (x<4),\quad f(x)=x+4\ (x\geq 4),\quad f(4)=8",
      'reading': 'The first rule stops just before 4. The second rule includes 4.',
      'steps': ['Put time (h) on the horizontal axis and cost ($) on the vertical axis. Place the '
                'cutoff at 4. Test a point one unit to its left. The first rule gives (3, 6).',
                'Extend that segment toward x = 4. Its height approaches 8. The strict inequality '
                'excludes the endpoint from the first piece.',
                'At equality use the second rule. Compute 1 × 4 + 4 = 8. Put a solid dot at (4, '
                '8).',
                'Test one unit farther right. Mark (5, 9) and draw the second piece. The solid dot '
                'fills the common endpoint.'],
      'answer': 'f(4) = 8. The pieces meet continuously.',
      'check': 'At 3.99 the first rule gives 7.98. At 4.01 the second gives 8.01. Inspect both '
               'sides separately.'},
 13: {'title': 'Delivery radius',
      'question': 'Delivery is free for 5 km. Charge $2 per additional km. Use 0 for x < 5 and 2x '
                  '− 10 for x ≥ 5.',
      'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
      'substitution': r"f(x)=0\ (x<5),\quad f(x)=2x-10\ (x\geq 5),\quad f(5)=0",
      'reading': 'The first rule stops just before 5. The second rule includes 5.',
      'steps': ['Put distance (km) on the horizontal axis and fee ($) on the vertical axis. Place '
                'the cutoff at 5. Test a point one unit to its left. The first rule gives (4, 0).',
                'Extend that segment toward x = 5. Its height approaches 0. The strict inequality '
                'excludes the endpoint from the first piece.',
                'At equality use the second rule. Compute 2 × 5 + (-10) = 0. Put a solid dot at '
                '(5, 0).',
                'Test one unit farther right. Mark (6, 2) and draw the second piece. The solid dot '
                'fills the common endpoint.'],
      'answer': 'f(5) = 0. The pieces meet continuously.',
      'check': 'At 4.99 the first rule gives 0. At 5.01 the second gives 0.02. Inspect both sides '
               'separately.'},
 14: {'title': 'Tank cutoff',
      'question': 'A tank starts at 8 L and drains 2 L per minute until empty. Use -2x + 8 for x < '
                  '4 and 0 for x ≥ 4.',
      'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
      'substitution': r"f(x)=-2x+8\ (x<4),\quad f(x)=0\ (x\geq 4),\quad f(4)=0",
      'reading': 'The first rule stops just before 4. The second rule includes 4.',
      'steps': ['Put time (min) on the horizontal axis and volume (L) on the vertical axis. Place '
                'the cutoff at 4. Test a point one unit to its left. The first rule gives (3, 2).',
                'Extend that segment toward x = 4. Its height approaches 0. The strict inequality '
                'excludes the endpoint from the first piece.',
                'At equality use the second rule. Compute 0 × 4 + 0 = 0. Put a solid dot at (4, '
                '0).',
                'Test one unit farther right. Mark (5, 0) and draw the second piece. The solid dot '
                'fills the common endpoint.'],
      'answer': 'f(4) = 0. The pieces meet continuously.',
      'check': 'At 3.99 the first rule gives 0.02. At 4.01 the second gives 0. Inspect both sides '
               'separately.'},
 15: {'title': 'Robot stop',
      'question': 'A robot moves 1 m per second for 2 seconds, then stops. Use x for x < 2 and 2 '
                  'for x ≥ 2.',
      'notation': r"f(x)=L(x)\ (x<h),\quad f(x)=R(x)\ (x\geq h)",
      'substitution': r"f(x)=x\ (x<2),\quad f(x)=2\ (x\geq 2),\quad f(2)=2",
      'reading': 'The first rule stops just before 2. The second rule includes 2.',
      'steps': ['Put time (s) on the horizontal axis and distance (m) on the vertical axis. Place '
                'the cutoff at 2. Test a point one unit to its left. The first rule gives (1, 1).',
                'Extend that segment toward x = 2. Its height approaches 2. The strict inequality '
                'excludes the endpoint from the first piece.',
                'At equality use the second rule. Compute 0 × 2 + 2 = 2. Put a solid dot at (2, '
                '2).',
                'Test one unit farther right. Mark (3, 2) and draw the second piece. The solid dot '
                'fills the common endpoint.'],
      'answer': 'f(2) = 2. The pieces meet continuously.',
      'check': 'At 1.99 the first rule gives 1.99. At 2.01 the second gives 2. Inspect both sides '
               'separately.'}}
