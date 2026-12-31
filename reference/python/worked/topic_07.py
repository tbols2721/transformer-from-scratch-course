"""07   Sigma notation

General notation
We say “Sum x sub i as i goes from one through n.”

This example
We say “S sub 3 equals x sub 1 plus x sub 2 plus x sub 3. Three plus 1 plus 4 equals 8.”

Levin, Discrete Mathematics, Describing Sequences
"""

SOURCE = "https://discrete.openmathbooks.org/dmoi3/sec_seq_intro.html"

CARD_NOTATION = (
    r"\sum_{i=1}^{n}x_i",
    r"S_3=x_1+x_2+x_3=3+1+4=8",
)


# %% 07.01  Three positive entries
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{3} x_i=3+1+4=8
# We say “Sum x sub i from i equals 1 through 3. 3 plus 1 plus 4 equals 8.”
def example_01():
    """Find the sum of [3, 1, 4]."""
    xs = [3, 1, 4]
    result = 0
    for x in xs:
        result += x
    return result


# %% 07.02  One negative entry
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{3} x_i=(-2)+3+4=5
# We say “Sum x sub i from i equals 1 through 3. negative 2 plus 3 plus 4 equals 5.”
def example_02():
    """Find the sum of [-2, 3, 4]."""
    xs = [-2, 3, 4]
    result = 0
    for x in xs:
        result += x
    return result


# %% 07.03  Two negative entries
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{2} x_i=(-3)+(-2)=-5
# We say “Sum x sub i from i equals 1 through 2. negative 3 plus negative 2 equals negative
# 5.”
def example_03():
    """Find the sum of [-3, -2]."""
    xs = [-3, -2]
    result = 0
    for x in xs:
        result += x
    return result


# %% 07.04  A zero entry
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{3} x_i=0+5+2=7
# We say “Sum x sub i from i equals 1 through 3. 0 plus 5 plus 2 equals 7.”
def example_04():
    """Find the sum of [0, 5, 2]."""
    xs = [0, 5, 2]
    result = 0
    for x in xs:
        result += x
    return result


# %% 07.05  Fractional entries
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{3} x_i=0.5+0.25+2=2.75
# We say “Sum x sub i from i equals 1 through 3. 0.5 plus 0.25 plus 2 equals 2.75.”
def example_05():
    """Find the sum of [0.5, 0.25, 2]."""
    xs = [0.5, 0.25, 2]
    result = 0
    for x in xs:
        result += x
    return result


# %% 07.06  One entry
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{1} x_i=7=7
# We say “Sum x sub i from i equals 1 through 1. 7 equals 7.”
def example_06():
    """Find the sum of [7]."""
    xs = [7]
    result = 0
    for x in xs:
        result += x
    return result


# %% 07.07  The empty case
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{0} x_i=0
# We say “No terms are added. The empty sum equals zero.”
def example_07():
    """Find the sum of []."""
    xs = []
    result = 0
    for x in xs:
        result += x
    return result


# %% 07.08  Opposite signs
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{4} x_i=4+1+(-4)+1=2
# We say “Sum x sub i from i equals 1 through 4. 4 plus 1 plus negative 4 plus 1 equals 2.”
def example_08():
    """Find the sum of [4, 1, -4, 1]."""
    xs = [4, 1, -4, 1]
    result = 0
    for x in xs:
        result += x
    return result


# %% 07.09  Five successive integers
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{5} x_i=1+2+3+4+5=15
# We say “Sum x sub i from i equals 1 through 5. 1 plus 2 plus 3 plus 4 plus 5 equals 15.”
def example_09():
    """Find the sum of [1, 2, 3, 4, 5]."""
    xs = [1, 2, 3, 4, 5]
    result = 0
    for x in xs:
        result += x
    return result


# %% 07.10  Decimal inputs
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{3} x_i=0.1+0.2+0.3=0.6
# We say “Sum x sub i from i equals 1 through 3. 0.1 plus 0.2 plus 0.3 equals 0.6.”
def example_10():
    """Find the sum of [0.1, 0.2, 0.3]."""
    xs = [0.1, 0.2, 0.3]
    result = 0
    for x in xs:
        result += x
    return result


# %% 07.11  Network traffic
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{3} x_i=120+95+85=300
# We say “Sum x sub i from i equals 1 through 3. 120 plus 95 plus 85 equals 300.”
def example_11():
    """A logger records successive nonoverlapping volumes in MB. Find the sum of [120, 95, 85]."""
    xs = [120, 95, 85]
    result = 0
    for x in xs:
        result += x
    return result


# %% 07.12  Time on task
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{4} x_i=3+7+4+6=20
# We say “Sum x sub i from i equals 1 through 4. 3 plus 7 plus 4 plus 6 equals 20.”
def example_12():
    """Four tasks run sequentially. Their durations are in minutes. Find the sum of [3, 7, 4, 6]."""
    xs = [3, 7, 4, 6]
    result = 0
    for x in xs:
        result += x
    return result


# %% 07.13  Inventory changes
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{4} x_i=15+(-4)+9+(-3)=17
# We say “Sum x sub i from i equals 1 through 4. 15 plus negative 4 plus 9 plus negative 3
# equals 17.”
def example_13():
    """Receipts are positive and shipments are negative. Compute the net change. Find the sum of [15, -4, 9, -3]."""
    xs = [15, -4, 9, -3]
    result = 0
    for x in xs:
        result += x
    return result


# %% 07.14  Cable length
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{3} x_i=0.75+1.25+2=4
# We say “Sum x sub i from i equals 1 through 3. 0.75 plus 1.25 plus 2 equals 4.”
def example_14():
    """Join three cables end to end. Ignore connector length. Find the sum of [0.75, 1.25, 2]."""
    xs = [0.75, 1.25, 2]
    result = 0
    for x in xs:
        result += x
    return result


# %% 07.15  Storage use
# General notation  \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# This example      \sum_{i=1}^{4} x_i=8+12+16+4=40
# We say “Sum x sub i from i equals 1 through 4. 8 plus 12 plus 16 plus 4 equals 40.”
def example_15():
    """Four folders have disjoint files. Sizes are in GB. Find the sum of [8, 12, 16, 4]."""
    xs = [8, 12, 16, 4]
    result = 0
    for x in xs:
        result += x
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Three positive entries',
     'question': 'Find the sum of [3, 1, 4].',
     'notation': r"\sum_{i=1}^{n}x_i",
     'substitution': r"\sum_{i=1}^{3} x_i=3+1+4=8",
     'reading': 'Take the sum of x sub i for i from one through 3.',
     'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are 3 '
               'inputs.',
               'Position 1 selects xs[0] = 3. Compute 0 + 3 = 3. Keep this as the running sum.',
               'Continue from that stored value. 3 + 1 = 4. 4 + 4 = 8.',
               'The last allowed position is 3. Stop before reading index 3 in Python.',
               'Put 0 at count zero. The dot after one update is at height 3. The last dot records '
               'the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The sum is 8.',
     'check': 'Split after one entry. The two block results combine as 3 + 5 = 8.'},
 2: {'title': 'One negative entry',
     'question': 'Find the sum of [-2, 3, 4].',
     'notation': r"\sum_{i=1}^{n}x_i",
     'substitution': r"\sum_{i=1}^{3} x_i=(-2)+3+4=5",
     'reading': 'Take the sum of x sub i for i from one through 3.',
     'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are 3 '
               'inputs.',
               'Position 1 selects xs[0] = -2. Compute 0 + (-2) = -2. Keep this as the running '
               'sum.',
               'Continue from that stored value. -2 + 3 = 1. 1 + 4 = 5.',
               'Each negative term removes its magnitude from the total.',
               'Put 0 at count zero. The dot after one update is at height -2. The last dot '
               'records the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The sum is 5.',
     'check': 'Split after one entry. The two block results combine as -2 + 7 = 5.'},
 3: {'title': 'Two negative entries',
     'question': 'Find the sum of [-3, -2].',
     'notation': r"\sum_{i=1}^{n}x_i",
     'substitution': r"\sum_{i=1}^{2} x_i=(-3)+(-2)=-5",
     'reading': 'Take the sum of x sub i for i from one through 2.',
     'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are 2 '
               'inputs.',
               'Position 1 selects xs[0] = -3. Compute 0 + (-3) = -3. Keep this as the running '
               'sum.',
               'Continue from that stored value. -3 + (-2) = -5.',
               'Each negative term removes its magnitude from the total.',
               'Put 0 at count zero. The dot after one update is at height -3. The last dot '
               'records the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The sum is -5.',
     'check': 'Split after one entry. The two block results combine as -3 + (-2) = -5.'},
 4: {'title': 'A zero entry',
     'question': 'Find the sum of [0, 5, 2].',
     'notation': r"\sum_{i=1}^{n}x_i",
     'substitution': r"\sum_{i=1}^{3} x_i=0+5+2=7",
     'reading': 'Take the sum of x sub i for i from one through 3.',
     'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are 3 '
               'inputs.',
               'Position 1 selects xs[0] = 0. Compute 0 + 0 = 0. Keep this as the running sum.',
               'Continue from that stored value. 0 + 5 = 5. 5 + 2 = 7.',
               'The last allowed position is 3. Stop before reading index 3 in Python.',
               'Put 0 at count zero. The dot after one update is at height 0. The last dot records '
               'the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The sum is 7.',
     'check': 'Split after one entry. The two block results combine as 0 + 7 = 7.'},
 5: {'title': 'Fractional entries',
     'question': 'Find the sum of [0.5, 0.25, 2].',
     'notation': r"\sum_{i=1}^{n}x_i",
     'substitution': r"\sum_{i=1}^{3} x_i=0.5+0.25+2=2.75",
     'reading': 'Take the sum of x sub i for i from one through 3.',
     'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are 3 '
               'inputs.',
               'Position 1 selects xs[0] = 0.5. Compute 0 + 0.5 = 0.5. Keep this as the running '
               'sum.',
               'Continue from that stored value. 0.5 + 0.25 = 0.75. 0.75 + 2 = 2.75.',
               'The last allowed position is 3. Stop before reading index 3 in Python.',
               'Put 0 at count zero. The dot after one update is at height 0.5. The last dot '
               'records the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The sum is 2.75.',
     'check': 'Split after one entry. The two block results combine as 0.5 + 2.25 = 2.75.'},
 6: {'title': 'One entry',
     'question': 'Find the sum of [7].',
     'notation': r"\sum_{i=1}^{n}x_i",
     'substitution': r"\sum_{i=1}^{1} x_i=7=7",
     'reading': 'Take the sum of x sub i for i from one through 1.',
     'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are 1 '
               'inputs.',
               'Position 1 selects xs[0] = 7. Compute 0 + 7 = 7. Keep this as the running sum.',
               'There is no second item. The inclusive upper index 1 has already been visited.',
               'The last allowed position is 1. Stop before reading index 1 in Python.',
               'Put 0 at count zero. The dot after one update is at height 7. The last dot records '
               'the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The sum is 7.',
     'check': 'Split after 0 entries. The two block results combine as 0 + 7 = 7.'},
 7: {'title': 'The empty case',
     'question': 'Find the sum of [].',
     'notation': r"\sum_{i=1}^{n}x_i",
     'substitution': r"\sum_{i=1}^{0} x_i=0",
     'reading': 'Take the empty sum.',
     'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are 0 '
               'inputs.',
               'The lower index is 1. The upper index is 0. There is no position to visit.',
               'Skip the update. Accessing xs[0] would fail because there is no element there.',
               'Keep the identity. This makes joining an empty block to any other block leave the '
               'result unchanged.',
               'Put 0 at count zero. There are no updates, so the graph contains only that '
               'starting point.'],
     'answer': 'The sum is 0.',
     'check': 'Split after 0 entries. The two block results combine as 0 + 0 = 0.'},
 8: {'title': 'Opposite signs',
     'question': 'Find the sum of [4, 1, -4, 1].',
     'notation': r"\sum_{i=1}^{n}x_i",
     'substitution': r"\sum_{i=1}^{4} x_i=4+1+(-4)+1=2",
     'reading': 'Take the sum of x sub i for i from one through 4.',
     'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are 4 '
               'inputs.',
               'Position 1 selects xs[0] = 4. Compute 0 + 4 = 4. Keep this as the running sum.',
               'Continue from that stored value. 4 + 1 = 5. 5 + (-4) = 1. 1 + 1 = 2.',
               'Each negative term removes its magnitude from the total.',
               'Put 0 at count zero. The dot after one update is at height 4. The last dot records '
               'the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The sum is 2.',
     'check': 'Split after 2 entries. The two block results combine as 5 + (-3) = 2.'},
 9: {'title': 'Five successive integers',
     'question': 'Find the sum of [1, 2, 3, 4, 5].',
     'notation': r"\sum_{i=1}^{n}x_i",
     'substitution': r"\sum_{i=1}^{5} x_i=1+2+3+4+5=15",
     'reading': 'Take the sum of x sub i for i from one through 5.',
     'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are 5 '
               'inputs.',
               'Position 1 selects xs[0] = 1. Compute 0 + 1 = 1. Keep this as the running sum.',
               'Continue from that stored value. 1 + 2 = 3. 3 + 3 = 6. 6 + 4 = 10. 10 + 5 = 15.',
               'The last allowed position is 5. Stop before reading index 5 in Python.',
               'Put 0 at count zero. The dot after one update is at height 1. The last dot records '
               'the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The sum is 15.',
     'check': 'Split after 2 entries. The two block results combine as 3 + 12 = 15.'},
 10: {'title': 'Decimal inputs',
      'question': 'Find the sum of [0.1, 0.2, 0.3].',
      'notation': r"\sum_{i=1}^{n}x_i",
      'substitution': r"\sum_{i=1}^{3} x_i=0.1+0.2+0.3=0.6",
      'reading': 'Take the sum of x sub i for i from one through 3.',
      'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are '
                '3 inputs.',
                'Position 1 selects xs[0] = 0.1. Compute 0 + 0.1 = 0.1. Keep this as the running '
                'sum.',
                'Continue from that stored value. 0.1 + 0.2 = 0.3. 0.3 + 0.3 = 0.6.',
                'The last allowed position is 3. Stop before reading index 3 in Python.',
                'Put 0 at count zero. The dot after one update is at height 0.1. The last dot '
                'records the accumulated result. Only whole counts represent loop states.'],
      'answer': 'The sum is 0.6.',
      'check': 'Split after one entry. The two block results combine as 0.1 + 0.5 = 0.6.'},
 11: {'title': 'Network traffic',
      'question': 'A logger records successive nonoverlapping volumes in MB. Find the sum of [120, '
                  '95, 85].',
      'notation': r"\sum_{i=1}^{n}x_i",
      'substitution': r"\sum_{i=1}^{3} x_i=120+95+85=300",
      'reading': 'Take the sum of x sub i for i from one through 3.',
      'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are '
                '3 inputs.',
                'Position 1 selects xs[0] = 120. Compute 0 + 120 = 120. Keep this as the running '
                'sum.',
                'Continue from that stored value. 120 + 95 = 215. 215 + 85 = 300.',
                'The last allowed position is 3. Stop before reading index 3 in Python.',
                'Put 0 at count zero. The dot after one update is at height 120. The last dot '
                'records the accumulated result. Only whole counts represent loop states.'],
      'answer': 'The sum is 300 MB.',
      'check': 'Split after one entry. The two block results combine as 120 + 180 = 300.'},
 12: {'title': 'Time on task',
      'question': 'Four tasks run sequentially. Their durations are in minutes. Find the sum of '
                  '[3, 7, 4, 6].',
      'notation': r"\sum_{i=1}^{n}x_i",
      'substitution': r"\sum_{i=1}^{4} x_i=3+7+4+6=20",
      'reading': 'Take the sum of x sub i for i from one through 4.',
      'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are '
                '4 inputs.',
                'Position 1 selects xs[0] = 3. Compute 0 + 3 = 3. Keep this as the running sum.',
                'Continue from that stored value. 3 + 7 = 10. 10 + 4 = 14. 14 + 6 = 20.',
                'The last allowed position is 4. Stop before reading index 4 in Python.',
                'Put 0 at count zero. The dot after one update is at height 3. The last dot '
                'records the accumulated result. Only whole counts represent loop states.'],
      'answer': 'The sum is 20 minutes.',
      'check': 'Split after 2 entries. The two block results combine as 10 + 10 = 20.'},
 13: {'title': 'Inventory changes',
      'question': 'Receipts are positive and shipments are negative. Compute the net change. Find '
                  'the sum of [15, -4, 9, -3].',
      'notation': r"\sum_{i=1}^{n}x_i",
      'substitution': r"\sum_{i=1}^{4} x_i=15+(-4)+9+(-3)=17",
      'reading': 'Take the sum of x sub i for i from one through 4.',
      'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are '
                '4 inputs.',
                'Position 1 selects xs[0] = 15. Compute 0 + 15 = 15. Keep this as the running sum.',
                'Continue from that stored value. 15 + (-4) = 11. 11 + 9 = 20. 20 + (-3) = 17.',
                'Each negative term removes its magnitude from the total.',
                'Put 0 at count zero. The dot after one update is at height 15. The last dot '
                'records the accumulated result. Only whole counts represent loop states.'],
      'answer': 'The sum is 17 items.',
      'check': 'Split after 2 entries. The two block results combine as 11 + 6 = 17.'},
 14: {'title': 'Cable length',
      'question': 'Join three cables end to end. Ignore connector length. Find the sum of [0.75, '
                  '1.25, 2].',
      'notation': r"\sum_{i=1}^{n}x_i",
      'substitution': r"\sum_{i=1}^{3} x_i=0.75+1.25+2=4",
      'reading': 'Take the sum of x sub i for i from one through 3.',
      'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are '
                '3 inputs.',
                'Position 1 selects xs[0] = 0.75. Compute 0 + 0.75 = 0.75. Keep this as the '
                'running sum.',
                'Continue from that stored value. 0.75 + 1.25 = 2. 2 + 2 = 4.',
                'The last allowed position is 3. Stop before reading index 3 in Python.',
                'Put 0 at count zero. The dot after one update is at height 0.75. The last dot '
                'records the accumulated result. Only whole counts represent loop states.'],
      'answer': 'The sum is 4 m.',
      'check': 'Split after one entry. The two block results combine as 0.75 + 3.25 = 4.'},
 15: {'title': 'Storage use',
      'question': 'Four folders have disjoint files. Sizes are in GB. Find the sum of [8, 12, 16, '
                  '4].',
      'notation': r"\sum_{i=1}^{n}x_i",
      'substitution': r"\sum_{i=1}^{4} x_i=8+12+16+4=40",
      'reading': 'Take the sum of x sub i for i from one through 4.',
      'steps': ['Start with 0. It is the identity for this operation because x + 0 = x. There are '
                '4 inputs.',
                'Position 1 selects xs[0] = 8. Compute 0 + 8 = 8. Keep this as the running sum.',
                'Continue from that stored value. 8 + 12 = 20. 20 + 16 = 36. 36 + 4 = 40.',
                'The last allowed position is 4. Stop before reading index 4 in Python.',
                'Put 0 at count zero. The dot after one update is at height 8. The last dot '
                'records the accumulated result. Only whole counts represent loop states.'],
      'answer': 'The sum is 40 GB.',
      'check': 'Split after 2 entries. The two block results combine as 20 + 20 = 40.'}}
