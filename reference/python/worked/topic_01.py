"""01   Set-builder notation

General notation
We say “Capital S is the set of all real numbers x such that x is greater than two.”

This example
We say “From the set 1, 2, 2.5 and 3, take each x greater than 2. The resulting set contains 2.5 and 3.”

Levin, Discrete Mathematics, Sets
"""

SOURCE = "https://discrete.openmathbooks.org/dmoi4/sec_structures-sets.html"

CARD_NOTATION = (
    r"S=\{x\in\mathbb{R}\mid x>2\}",
    r"\{x\in\{1,2,2.5,3\}\mid x>2\}=\{2.5,3\}",
)


# %% 01.01  Strict lower bound
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid -2\leq x\leq 3,\ x>0\}=\{1,2,3\}
# We say “S contains the integers from negative 2 through 3 for which x is greater than 0.
# Its members are 1, 2, 3.”
def example_01():
    """Work in the finite set below. From [-2, -1, 0, 1, 2, 3], keep each x that is greater than 0."""
    xs = [-2, -1, 0, 1, 2, 3]
    result = sorted({x for x in xs if x > 0})
    return result


# %% 01.02  Strict upper bound
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid -3\leq x\leq 2,\ x<-1\}=\{-3,-2\}
# We say “S contains the integers from negative 3 through 2 for which x is less than
# negative 1. Its members are negative 3, negative 2.”
def example_02():
    """Work in the finite set below. From [-3, -2, -1, 0, 1, 2], keep each x that is less than -1."""
    xs = [-3, -2, -1, 0, 1, 2]
    result = sorted({x for x in xs if x < -1})
    return result


# %% 01.03  Include the lower endpoint
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid 0\leq x\leq 4,\ x\geq 2\}=\{2,3,4\}
# We say “S contains the integers from 0 through 4 for which x is at least 2. Its members
# are 2, 3, 4.”
def example_03():
    """Work in the finite set below. From [0, 1, 2, 3, 4], keep each x that is at least 2."""
    xs = [0, 1, 2, 3, 4]
    result = sorted({x for x in xs if x >= 2})
    return result


# %% 01.04  Include the upper endpoint
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid -2\leq x\leq 2,\ x\leq 0\}=\{-2,-1,0\}
# We say “S contains the integers from negative 2 through 2 for which x is at most 0. Its
# members are negative 2, negative 1, 0.”
def example_04():
    """Work in the finite set below. From [-2, -1, 0, 1, 2], keep each x that is at most 0."""
    xs = [-2, -1, 0, 1, 2]
    result = sorted({x for x in xs if x <= 0})
    return result


# %% 01.05  Exclude one value
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid 1\leq x\leq 5,\ x\neq 3\}=\{1,2,4,5\}
# We say “S contains the integers from 1 through 5 for which x is unequal to 3. Its members
# are 1, 2, 4, 5.”
def example_05():
    """Work in the finite set below. From [1, 2, 3, 4, 5], keep each x that is different from 3."""
    xs = [1, 2, 3, 4, 5]
    result = sorted({x for x in xs if x != 3})
    return result


# %% 01.06  An empty set
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid 2\leq x\leq 6,\ x>7\}=\emptyset
# We say “S contains the integers from 2 through 6 for which x is greater than 7. The set is
# empty.”
def example_06():
    """Work in the finite set below. From [2, 3, 4, 5, 6], keep each x that is greater than 7."""
    xs = [2, 3, 4, 5, 6]
    result = sorted({x for x in xs if x > 7})
    return result


# %% 01.07  Keep the whole domain
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid 1\leq x\leq 4,\ x\geq 1\}=\{1,2,3,4\}
# We say “S contains the integers from 1 through 4 for which x is at least 1. Its members
# are 1, 2, 3, 4.”
def example_07():
    """Work in the finite set below. From [1, 2, 3, 4], keep each x that is at least 1."""
    xs = [1, 2, 3, 4]
    result = sorted({x for x in xs if x >= 1})
    return result


# %% 01.08  Divisibility
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid -3\leq x\leq 3,\ 2\mid x\}=\{-2,0,2\}
# We say “S contains the integers from negative 3 through 3 for which x is even. Its members
# are negative 2, 0, 2.”
def example_08():
    """Work in the finite set below. From [-3, -2, -1, 0, 1, 2, 3], keep each x that is divisible by two."""
    xs = [-3, -2, -1, 0, 1, 2, 3]
    result = sorted({x for x in xs if x % 2 == 0})
    return result


# %% 01.09  Distance from zero
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid -2\leq x\leq 2,\ |x|<2\}=\{-1,0,1\}
# We say “S contains the integers from negative 2 through 2 for which the absolute value of
# x is below 2. Its members are negative 1, 0, 1.”
def example_09():
    """Work in the finite set below. From [-2, -1, 0, 1, 2], keep each x that has absolute value less than 2."""
    xs = [-2, -1, 0, 1, 2]
    result = sorted({x for x in xs if abs(x) < 2})
    return result


# %% 01.10  Two square roots
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid -3\leq x\leq 3,\ x^2=1\}=\{-1,1\}
# We say “S contains the integers from negative 3 through 3 for which x squared equals 1.
# Its members are negative 1, 1.”
def example_10():
    """Work in the finite set below. From [-3, -2, -1, 0, 1, 2, 3], keep each x that has square 1."""
    xs = [-3, -2, -1, 0, 1, 2, 3]
    result = sorted({x for x in xs if x**2 == 1})
    return result


# %% 01.11  Slow network replies
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid 8\leq x\leq 12,\ x>10\}=\{11,12\}
# We say “S contains the integers from 8 through 12 for which x is greater than 10. Its
# members are 11, 12.”
def example_11():
    """A monitor records round-trip times in milliseconds. Flag delays above 10 ms. From [8, 9, 10, 11, 12], keep each x that is greater than 10."""
    xs = [8, 9, 10, 11, 12]
    result = sorted({x for x in xs if x > 10})
    return result


# %% 01.12  Visible log entries
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid 1\leq x\leq 6,\ x\leq 4\}=\{1,2,3,4\}
# We say “S contains the integers from 1 through 6 for which x is at most 4. Its members are
# 1, 2, 3, 4.”
def example_12():
    """A replay has reached event 4. Event numbers are listed below. From [1, 2, 3, 4, 5, 6], keep each x that is at most 4."""
    xs = [1, 2, 3, 4, 5, 6]
    result = sorted({x for x in xs if x <= 4})
    return result


# %% 01.13  Boxes on a shelf
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid 4\leq x\leq 8,\ x\geq 6\}=\{6,7,8\}
# We say “S contains the integers from 4 through 8 for which x is at least 6. Its members
# are 6, 7, 8.”
def example_13():
    """Each box has a mass in kilograms. Select boxes at or above 6 kg. From [4, 5, 6, 7, 8], keep each x that is at least 6."""
    xs = [4, 5, 6, 7, 8]
    result = sorted({x for x in xs if x >= 6})
    return result


# %% 01.14  Even test runs
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid 1\leq x\leq 8,\ 2\mid x\}=\{2,4,6,8\}
# We say “S contains the integers from 1 through 8 for which x is even. Its members are 2,
# 4, 6, 8.”
def example_14():
    """A team sends even-numbered test runs to a second machine. From [1, 2, 3, 4, 5, 6, 7, 8], keep each x that is divisible by two."""
    xs = [1, 2, 3, 4, 5, 6, 7, 8]
    result = sorted({x for x in xs if x % 2 == 0})
    return result


# %% 01.15  Alignment tolerance
# General notation  S=\{x\in D\mid P(x)\}
# We say “S is the set of all x in D such that the condition P of x holds.”
# This example      S=\{x\in\mathbb{Z}\mid -3\leq x\leq 3,\ |x|<2\}=\{-1,0,1\}
# We say “S contains the integers from negative 3 through 3 for which the absolute value of
# x is below 2. Its members are negative 1, 0, 1.”
def example_15():
    """An inspector accepts signed errors strictly within 2 mm of zero. From [-3, -2, -1, 0, 1, 2, 3], keep each x that has absolute value less than 2."""
    xs = [-3, -2, -1, 0, 1, 2, 3]
    result = sorted({x for x in xs if abs(x) < 2})
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Strict lower bound',
     'question': 'Work in the finite set below. From [-2, -1, 0, 1, 2, 3], keep each x that is '
                 'greater than 0.',
     'notation': r"S=\{x\in D\mid P(x)\}",
     'substitution': r"S=\{x\in\mathbb{Z}\mid -2\leq x\leq 3,\ x>0\}=\{1,2,3\}",
     'reading': 'The set of all x in this sample such that x is greater than 0.',
     'steps': ['The braces in set notation collect the passing values. Here we only test the '
               'integers from -2 through 3.',
               'Try the first candidate. Substitute -2 for x. The test (-2) > 0 is False, so we '
               'discard -2.',
               'Check the edge separately. For x = 0, the test 0 > 0 is False. Use the condition '
               'exactly as written.',
               'Apply the same rule to the remaining candidates. The rejected values are [-2, -1, '
               '0]. An empty list means none were rejected.',
               'Place the 6 candidates along a number line. Fill a circle exactly when the test '
               'passes. Count the filled circles to recover 3.'],
     'answer': 'The accepted values are [1, 2, 3].',
     'check': '3 selected + 3 rejected = 6 candidates. No candidate was counted twice.'},
 2: {'title': 'Strict upper bound',
     'question': 'Work in the finite set below. From [-3, -2, -1, 0, 1, 2], keep each x that is '
                 'less than -1.',
     'notation': r"S=\{x\in D\mid P(x)\}",
     'substitution': r"S=\{x\in\mathbb{Z}\mid -3\leq x\leq 2,\ x<-1\}=\{-3,-2\}",
     'reading': 'The set of all x in this sample such that x is less than -1.',
     'steps': ['The braces in set notation collect the passing values. Here we only test the '
               'integers from -3 through 2.',
               'Try the first candidate. Substitute -3 for x. The test (-3) < -1 is True, so we '
               'keep -3.',
               'Check the edge separately. For x = -1, the test (-1) < -1 is False. Use the '
               'condition exactly as written.',
               'Apply the same rule to the remaining candidates. The rejected values are [-1, 0, '
               '1, 2]. An empty list means none were rejected.',
               'Place the 6 candidates along a number line. Fill a circle exactly when the test '
               'passes. Count the filled circles to recover 2.'],
     'answer': 'The accepted values are [-3, -2].',
     'check': '2 selected + 4 rejected = 6 candidates. No candidate was counted twice.'},
 3: {'title': 'Include the lower endpoint',
     'question': 'Work in the finite set below. From [0, 1, 2, 3, 4], keep each x that is at least '
                 '2.',
     'notation': r"S=\{x\in D\mid P(x)\}",
     'substitution': r"S=\{x\in\mathbb{Z}\mid 0\leq x\leq 4,\ x\geq 2\}=\{2,3,4\}",
     'reading': 'The set of all x in this sample such that x is at least 2.',
     'steps': ['The braces in set notation collect the passing values. Here we only test the '
               'integers from 0 through 4.',
               'Try the first candidate. Substitute 0 for x. The test 0 >= 2 is False, so we '
               'discard 0.',
               'Check the edge separately. For x = 2, the test 2 >= 2 is True. Equality is '
               'allowed.',
               'Apply the same rule to the remaining candidates. The rejected values are [0, 1]. '
               'An empty list means none were rejected.',
               'Place the 5 candidates along a number line. Fill a circle exactly when the test '
               'passes. Count the filled circles to recover 3.'],
     'answer': 'The accepted values are [2, 3, 4].',
     'check': '3 selected + 2 rejected = 5 candidates. No candidate was counted twice.'},
 4: {'title': 'Include the upper endpoint',
     'question': 'Work in the finite set below. From [-2, -1, 0, 1, 2], keep each x that is at '
                 'most 0.',
     'notation': r"S=\{x\in D\mid P(x)\}",
     'substitution': r"S=\{x\in\mathbb{Z}\mid -2\leq x\leq 2,\ x\leq 0\}=\{-2,-1,0\}",
     'reading': 'The set of all x in this sample such that x is at most 0.',
     'steps': ['The braces in set notation collect the passing values. Here we only test the '
               'integers from -2 through 2.',
               'Try the first candidate. Substitute -2 for x. The test (-2) <= 0 is True, so we '
               'keep -2.',
               'Check the edge separately. For x = 0, the test 0 <= 0 is True. Equality is '
               'allowed.',
               'Apply the same rule to the remaining candidates. The rejected values are [1, 2]. '
               'An empty list means none were rejected.',
               'Place the 5 candidates along a number line. Fill a circle exactly when the test '
               'passes. Count the filled circles to recover 3.'],
     'answer': 'The accepted values are [-2, -1, 0].',
     'check': '3 selected + 2 rejected = 5 candidates. No candidate was counted twice.'},
 5: {'title': 'Exclude one value',
     'question': 'Work in the finite set below. From [1, 2, 3, 4, 5], keep each x that is '
                 'different from 3.',
     'notation': r"S=\{x\in D\mid P(x)\}",
     'substitution': r"S=\{x\in\mathbb{Z}\mid 1\leq x\leq 5,\ x\neq 3\}=\{1,2,4,5\}",
     'reading': 'The set of all x in this sample such that x is different from 3.',
     'steps': ['The braces in set notation collect the passing values. Here we only test the '
               'integers from 1 through 5.',
               'Try the first candidate. Substitute 1 for x. The test 1 != 3 is True, so we keep '
               '1.',
               'Check the edge separately. For x = 3, the test 3 != 3 is False. Use the condition '
               'exactly as written.',
               'Apply the same rule to the remaining candidates. The rejected values are [3]. An '
               'empty list means none were rejected.',
               'Place the 5 candidates along a number line. Fill a circle exactly when the test '
               'passes. Count the filled circles to recover 4.'],
     'answer': 'The accepted values are [1, 2, 4, 5].',
     'check': '4 selected + 1 rejected = 5 candidates. No candidate was counted twice.'},
 6: {'title': 'An empty set',
     'question': 'Work in the finite set below. From [2, 3, 4, 5, 6], keep each x that is greater '
                 'than 7.',
     'notation': r"S=\{x\in D\mid P(x)\}",
     'substitution': r"S=\{x\in\mathbb{Z}\mid 2\leq x\leq 6,\ x>7\}=\emptyset",
     'reading': 'The set of all x in this sample such that x is greater than 7.',
     'steps': ['The braces in set notation collect the passing values. Here we only test the '
               'integers from 2 through 6.',
               'Try the first candidate. Substitute 2 for x. The test 2 > 7 is False, so we '
               'discard 2.',
               'Check the edge separately. For x = 6, the test 6 > 7 is False. Use the condition '
               'exactly as written.',
               'Apply the same rule to the remaining candidates. The rejected values are [2, 3, 4, '
               '5, 6]. An empty list means none were rejected.',
               'Place the 5 candidates along a number line. Fill a circle exactly when the test '
               'passes. Count the filled circles to recover 0.'],
     'answer': 'The selected set is empty. No input passes the test.',
     'check': '0 selected + 5 rejected = 5 candidates. No candidate was counted twice.'},
 7: {'title': 'Keep the whole domain',
     'question': 'Work in the finite set below. From [1, 2, 3, 4], keep each x that is at least 1.',
     'notation': r"S=\{x\in D\mid P(x)\}",
     'substitution': r"S=\{x\in\mathbb{Z}\mid 1\leq x\leq 4,\ x\geq 1\}=\{1,2,3,4\}",
     'reading': 'The set of all x in this sample such that x is at least 1.',
     'steps': ['The braces in set notation collect the passing values. Here we only test the '
               'integers from 1 through 4.',
               'Try the first candidate. Substitute 1 for x. The test 1 >= 1 is True, so we keep '
               '1.',
               'Check the edge separately. For x = 1, the test 1 >= 1 is True. Equality is '
               'allowed.',
               'Apply the same rule to the remaining candidates. The rejected values are []. An '
               'empty list means none were rejected.',
               'Place the 4 candidates along a number line. Fill a circle exactly when the test '
               'passes. Count the filled circles to recover 4.'],
     'answer': 'The accepted values are [1, 2, 3, 4].',
     'check': '4 selected + 0 rejected = 4 candidates. No candidate was counted twice.'},
 8: {'title': 'Divisibility',
     'question': 'Work in the finite set below. From [-3, -2, -1, 0, 1, 2, 3], keep each x that is '
                 'divisible by two.',
     'notation': r"S=\{x\in D\mid P(x)\}",
     'substitution': r"S=\{x\in\mathbb{Z}\mid -3\leq x\leq 3,\ 2\mid x\}=\{-2,0,2\}",
     'reading': 'The set of all x in this sample such that x is divisible by two.',
     'steps': ['The braces in set notation collect the passing values. Here we only test the '
               'integers from -3 through 3.',
               'Try the first candidate. Substitute -3 for x. The test (-3) % 2 == 0 is False, so '
               'we discard -3.',
               'Check the edge separately. For x = 2, the test 2 % 2 == 0 is True. Use the '
               'condition exactly as written.',
               'Apply the same rule to the remaining candidates. The rejected values are [-3, -1, '
               '1, 3]. An empty list means none were rejected.',
               'Place the 7 candidates along a number line. Fill a circle exactly when the test '
               'passes. Count the filled circles to recover 3.'],
     'answer': 'The accepted values are [-2, 0, 2].',
     'check': '3 selected + 4 rejected = 7 candidates. No candidate was counted twice.'},
 9: {'title': 'Distance from zero',
     'question': 'Work in the finite set below. From [-2, -1, 0, 1, 2], keep each x that has '
                 'absolute value less than 2.',
     'notation': r"S=\{x\in D\mid P(x)\}",
     'substitution': r"S=\{x\in\mathbb{Z}\mid -2\leq x\leq 2,\ |x|<2\}=\{-1,0,1\}",
     'reading': 'The set of all x in this sample such that x has absolute value less than 2.',
     'steps': ['The braces in set notation collect the passing values. Here we only test the '
               'integers from -2 through 2.',
               'Try the first candidate. Substitute -2 for x. The test abs((-2)) < 2 is False, so '
               'we discard -2.',
               'Check the edge separately. For x = 2, the test abs(2) < 2 is False. Use the '
               'condition exactly as written.',
               'Apply the same rule to the remaining candidates. The rejected values are [-2, 2]. '
               'An empty list means none were rejected.',
               'Place the 5 candidates along a number line. Fill a circle exactly when the test '
               'passes. Count the filled circles to recover 3.'],
     'answer': 'The accepted values are [-1, 0, 1].',
     'check': '3 selected + 2 rejected = 5 candidates. No candidate was counted twice.'},
 10: {'title': 'Two square roots',
      'question': 'Work in the finite set below. From [-3, -2, -1, 0, 1, 2, 3], keep each x that '
                  'has square 1.',
      'notation': r"S=\{x\in D\mid P(x)\}",
      'substitution': r"S=\{x\in\mathbb{Z}\mid -3\leq x\leq 3,\ x^2=1\}=\{-1,1\}",
      'reading': 'The set of all x in this sample such that x has square 1.',
      'steps': ['The braces in set notation collect the passing values. Here we only test the '
                'integers from -3 through 3.',
                'Try the first candidate. Substitute -3 for x. The test (-3)**2 == 1 is False, so '
                'we discard -3.',
                'Check the edge separately. For x = 1, the test 1**2 == 1 is True. Use the '
                'condition exactly as written.',
                'Apply the same rule to the remaining candidates. The rejected values are [-3, -2, '
                '0, 2, 3]. An empty list means none were rejected.',
                'Place the 7 candidates along a number line. Fill a circle exactly when the test '
                'passes. Count the filled circles to recover 2.'],
      'answer': 'The accepted values are [-1, 1].',
      'check': '2 selected + 5 rejected = 7 candidates. No candidate was counted twice.'},
 11: {'title': 'Slow network replies',
      'question': 'A monitor records round-trip times in milliseconds. Flag delays above 10 ms. '
                  'From [8, 9, 10, 11, 12], keep each x that is greater than 10.',
      'notation': r"S=\{x\in D\mid P(x)\}",
      'substitution': r"S=\{x\in\mathbb{Z}\mid 8\leq x\leq 12,\ x>10\}=\{11,12\}",
      'reading': 'The set of all x in this sample such that x is greater than 10.',
      'steps': ['The braces in set notation collect the passing values. Here we only test the '
                'integers from 8 through 12.',
                'Try the first candidate. Substitute 8 for x. The test 8 > 10 is False, so we '
                'discard 8.',
                'Check the edge separately. For x = 10, the test 10 > 10 is False. Use the '
                'condition exactly as written.',
                'Apply the same rule to the remaining candidates. The rejected values are [8, 9, '
                '10]. An empty list means none were rejected.',
                'Place the 5 candidates along a number line. Fill a circle exactly when the test '
                'passes. Count the filled circles to recover 2.'],
      'answer': 'The accepted values are [11, 12] (ms).',
      'check': '2 selected + 3 rejected = 5 candidates. No candidate was counted twice.'},
 12: {'title': 'Visible log entries',
      'question': 'A replay has reached event 4. Event numbers are listed below. From [1, 2, 3, 4, '
                  '5, 6], keep each x that is at most 4.',
      'notation': r"S=\{x\in D\mid P(x)\}",
      'substitution': r"S=\{x\in\mathbb{Z}\mid 1\leq x\leq 6,\ x\leq 4\}=\{1,2,3,4\}",
      'reading': 'The set of all x in this sample such that x is at most 4.',
      'steps': ['The braces in set notation collect the passing values. Here we only test the '
                'integers from 1 through 6.',
                'Try the first candidate. Substitute 1 for x. The test 1 <= 4 is True, so we keep '
                '1.',
                'Check the edge separately. For x = 4, the test 4 <= 4 is True. Equality is '
                'allowed.',
                'Apply the same rule to the remaining candidates. The rejected values are [5, 6]. '
                'An empty list means none were rejected.',
                'Place the 6 candidates along a number line. Fill a circle exactly when the test '
                'passes. Count the filled circles to recover 4.'],
      'answer': 'The accepted values are [1, 2, 3, 4] (event IDs).',
      'check': '4 selected + 2 rejected = 6 candidates. No candidate was counted twice.'},
 13: {'title': 'Boxes on a shelf',
      'question': 'Each box has a mass in kilograms. Select boxes at or above 6 kg. From [4, 5, 6, '
                  '7, 8], keep each x that is at least 6.',
      'notation': r"S=\{x\in D\mid P(x)\}",
      'substitution': r"S=\{x\in\mathbb{Z}\mid 4\leq x\leq 8,\ x\geq 6\}=\{6,7,8\}",
      'reading': 'The set of all x in this sample such that x is at least 6.',
      'steps': ['The braces in set notation collect the passing values. Here we only test the '
                'integers from 4 through 8.',
                'Try the first candidate. Substitute 4 for x. The test 4 >= 6 is False, so we '
                'discard 4.',
                'Check the edge separately. For x = 6, the test 6 >= 6 is True. Equality is '
                'allowed.',
                'Apply the same rule to the remaining candidates. The rejected values are [4, 5]. '
                'An empty list means none were rejected.',
                'Place the 5 candidates along a number line. Fill a circle exactly when the test '
                'passes. Count the filled circles to recover 3.'],
      'answer': 'The accepted values are [6, 7, 8] (kg).',
      'check': '3 selected + 2 rejected = 5 candidates. No candidate was counted twice.'},
 14: {'title': 'Even test runs',
      'question': 'A team sends even-numbered test runs to a second machine. From [1, 2, 3, 4, 5, '
                  '6, 7, 8], keep each x that is divisible by two.',
      'notation': r"S=\{x\in D\mid P(x)\}",
      'substitution': r"S=\{x\in\mathbb{Z}\mid 1\leq x\leq 8,\ 2\mid x\}=\{2,4,6,8\}",
      'reading': 'The set of all x in this sample such that x is divisible by two.',
      'steps': ['The braces in set notation collect the passing values. Here we only test the '
                'integers from 1 through 8.',
                'Try the first candidate. Substitute 1 for x. The test 1 % 2 == 0 is False, so we '
                'discard 1.',
                'Check the edge separately. For x = 2, the test 2 % 2 == 0 is True. Use the '
                'condition exactly as written.',
                'Apply the same rule to the remaining candidates. The rejected values are [1, 3, '
                '5, 7]. An empty list means none were rejected.',
                'Place the 8 candidates along a number line. Fill a circle exactly when the test '
                'passes. Count the filled circles to recover 4.'],
      'answer': 'The accepted values are [2, 4, 6, 8] (run IDs).',
      'check': '4 selected + 4 rejected = 8 candidates. No candidate was counted twice.'},
 15: {'title': 'Alignment tolerance',
      'question': 'An inspector accepts signed errors strictly within 2 mm of zero. From [-3, -2, '
                  '-1, 0, 1, 2, 3], keep each x that has absolute value less than 2.',
      'notation': r"S=\{x\in D\mid P(x)\}",
      'substitution': r"S=\{x\in\mathbb{Z}\mid -3\leq x\leq 3,\ |x|<2\}=\{-1,0,1\}",
      'reading': 'The set of all x in this sample such that x has absolute value less than 2.',
      'steps': ['The braces in set notation collect the passing values. Here we only test the '
                'integers from -3 through 3.',
                'Try the first candidate. Substitute -3 for x. The test abs((-3)) < 2 is False, so '
                'we discard -3.',
                'Check the edge separately. For x = 2, the test abs(2) < 2 is False. Use the '
                'condition exactly as written.',
                'Apply the same rule to the remaining candidates. The rejected values are [-3, -2, '
                '2, 3]. An empty list means none were rejected.',
                'Place the 7 candidates along a number line. Fill a circle exactly when the test '
                'passes. Count the filled circles to recover 3.'],
      'answer': 'The accepted values are [-1, 0, 1] (mm).',
      'check': '3 selected + 4 rejected = 7 candidates. No candidate was counted twice.'}}
