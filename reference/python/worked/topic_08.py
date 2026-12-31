"""08   Product notation

General notation
We say “Multiply x sub i for i from one through n.”

This example
We say “P sub 3 equals x sub 1 times x sub 2 times x sub 3. Two times 3 times 4 equals 24.”

Levin, Discrete Mathematics, Describing Sequences
"""

SOURCE = "https://discrete.openmathbooks.org/dmoi3/sec_seq_intro.html"

CARD_NOTATION = (
    r"\prod_{i=1}^{n}x_i",
    r"P_3=x_1x_2x_3=2\cdot 3\cdot 4=24",
)


# %% 08.01  Three positive entries
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{3} x_i=3\cdot 1\cdot 4=12
# We say “Multiply x sub i from i equals 1 through 3. 3 times 1 times 4 equals 12.”
def example_01():
    """Find the product of [3, 1, 4]."""
    xs = [3, 1, 4]
    result = 1
    for x in xs:
        result *= x
    return result


# %% 08.02  One negative entry
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{3} x_i=(-2)\cdot 3\cdot 4=-24
# We say “Multiply x sub i from i equals 1 through 3. negative 2 times 3 times 4 equals
# negative 24.”
def example_02():
    """Find the product of [-2, 3, 4]."""
    xs = [-2, 3, 4]
    result = 1
    for x in xs:
        result *= x
    return result


# %% 08.03  Two negative entries
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{2} x_i=(-3)\cdot (-2)=6
# We say “Multiply x sub i from i equals 1 through 2. negative 3 times negative 2 equals 6.”
def example_03():
    """Find the product of [-3, -2]."""
    xs = [-3, -2]
    result = 1
    for x in xs:
        result *= x
    return result


# %% 08.04  A zero entry
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{3} x_i=0\cdot 5\cdot 2=0
# We say “Multiply x sub i from i equals 1 through 3. 0 times 5 times 2 equals 0.”
def example_04():
    """Find the product of [0, 5, 2]."""
    xs = [0, 5, 2]
    result = 1
    for x in xs:
        result *= x
    return result


# %% 08.05  Fractional entries
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{3} x_i=0.5\cdot 0.25\cdot 2=0.25
# We say “Multiply x sub i from i equals 1 through 3. 0.5 times 0.25 times 2 equals 0.25.”
def example_05():
    """Find the product of [0.5, 0.25, 2]."""
    xs = [0.5, 0.25, 2]
    result = 1
    for x in xs:
        result *= x
    return result


# %% 08.06  One entry
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{1} x_i=7=7
# We say “Multiply x sub i from i equals 1 through 1. 7 equals 7.”
def example_06():
    """Find the product of [7]."""
    xs = [7]
    result = 1
    for x in xs:
        result *= x
    return result


# %% 08.07  The empty case
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{0} x_i=1
# We say “No factors are multiplied. The empty product equals one.”
def example_07():
    """Find the product of []."""
    xs = []
    result = 1
    for x in xs:
        result *= x
    return result


# %% 08.08  Opposite signs
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{4} x_i=4\cdot 1\cdot (-4)\cdot 1=-16
# We say “Multiply x sub i from i equals 1 through 4. 4 times 1 times negative 4 times 1
# equals negative 16.”
def example_08():
    """Find the product of [4, 1, -4, 1]."""
    xs = [4, 1, -4, 1]
    result = 1
    for x in xs:
        result *= x
    return result


# %% 08.09  Five successive integers
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{5} x_i=1\cdot 2\cdot 3\cdot 4\cdot 5=120
# We say “Multiply x sub i from i equals 1 through 5. 1 times 2 times 3 times 4 times 5
# equals 120.”
def example_09():
    """Find the product of [1, 2, 3, 4, 5]."""
    xs = [1, 2, 3, 4, 5]
    result = 1
    for x in xs:
        result *= x
    return result


# %% 08.10  Decimal inputs
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{3} x_i=0.1\cdot 0.2\cdot 0.3=0.006
# We say “Multiply x sub i from i equals 1 through 3. 0.1 times 0.2 times 0.3 equals 0.006.”
def example_10():
    """Find the product of [0.1, 0.2, 0.3]."""
    xs = [0.1, 0.2, 0.3]
    result = 1
    for x in xs:
        result *= x
    return result


# %% 08.11  Storage bins
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{3} x_i=4\cdot 3\cdot 5=60
# We say “Multiply x sub i from i equals 1 through 3. 4 times 3 times 5 equals 60.”
def example_11():
    """Four racks have three levels each and five bins per level. Find the product of [4, 3, 5]."""
    xs = [4, 3, 5]
    result = 1
    for x in xs:
        result *= x
    return result


# %% 08.12  Three filters
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{3} x_i=0.9\cdot 0.8\cdot 0.5=0.36
# We say “Multiply x sub i from i equals 1 through 3. 0.9 times 0.8 times 0.5 equals 0.36.”
def example_12():
    """Three filters transmit 90%, 80% and 50% of incoming light. Each acts on what passes the last filter. Find the product of [0.9, 0.8, 0.5]."""
    xs = [0.9, 0.8, 0.5]
    result = 1
    for x in xs:
        result *= x
    return result


# %% 08.13  Test configurations
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{4} x_i=2\cdot 2\cdot 2\cdot 2=16
# We say “Multiply x sub i from i equals 1 through 4. 2 times 2 times 2 times 2 equals 16.”
def example_13():
    """Four switches each have two independent settings. Find the product of [2, 2, 2, 2]."""
    xs = [2, 2, 2, 2]
    result = 1
    for x in xs:
        result *= x
    return result


# %% 08.14  Two increases
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{2} x_i=1.1\cdot 1.2=1.32
# We say “Multiply x sub i from i equals 1 through 2. 1.1 times 1.2 equals 1.32.”
def example_14():
    """An index rises 10% and then 20%. The two growth factors are given. Find the product of [1.1, 1.2]."""
    xs = [1.1, 1.2]
    result = 1
    for x in xs:
        result *= x
    return result


# %% 08.15  Floor plan
# General notation  \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# This example      \prod_{i=1}^{2} x_i=6\cdot 8=48
# We say “Multiply x sub i from i equals 1 through 2. 6 times 8 equals 48.”
def example_15():
    """A rectangular floor measures 6 m by 8 m. Find the product of [6, 8]."""
    xs = [6, 8]
    result = 1
    for x in xs:
        result *= x
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Three positive entries',
     'question': 'Find the product of [3, 1, 4].',
     'notation': r"\prod_{i=1}^{n}x_i",
     'substitution': r"\prod_{i=1}^{3} x_i=3\cdot 1\cdot 4=12",
     'reading': 'Take the product of x sub i for i from one through 3.',
     'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are 3 '
               'inputs.',
               'Position 1 selects xs[0] = 3. Compute 1 × 3 = 3. Keep this as the running product.',
               'Continue from that stored value. 3 × 1 = 3. 3 × 4 = 12.',
               'The last allowed position is 3. Stop before reading index 3 in Python.',
               'Put 1 at count zero. The dot after one update is at height 3. The last dot records '
               'the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The product is 12.',
     'check': 'Split after one entry. The two block results combine as 3 × 4 = 12.'},
 2: {'title': 'One negative entry',
     'question': 'Find the product of [-2, 3, 4].',
     'notation': r"\prod_{i=1}^{n}x_i",
     'substitution': r"\prod_{i=1}^{3} x_i=(-2)\cdot 3\cdot 4=-24",
     'reading': 'Take the product of x sub i for i from one through 3.',
     'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are 3 '
               'inputs.',
               'Position 1 selects xs[0] = -2. Compute 1 × (-2) = -2. Keep this as the running '
               'product.',
               'Continue from that stored value. -2 × 3 = -6. -6 × 4 = -24.',
               'Each negative factor reverses the sign. Count the sign reversals.',
               'Put 1 at count zero. The dot after one update is at height -2. The last dot '
               'records the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The product is -24.',
     'check': 'Split after one entry. The two block results combine as -2 × 12 = -24.'},
 3: {'title': 'Two negative entries',
     'question': 'Find the product of [-3, -2].',
     'notation': r"\prod_{i=1}^{n}x_i",
     'substitution': r"\prod_{i=1}^{2} x_i=(-3)\cdot (-2)=6",
     'reading': 'Take the product of x sub i for i from one through 2.',
     'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are 2 '
               'inputs.',
               'Position 1 selects xs[0] = -3. Compute 1 × (-3) = -3. Keep this as the running '
               'product.',
               'Continue from that stored value. -3 × (-2) = 6.',
               'Each negative factor reverses the sign. Count the sign reversals.',
               'Put 1 at count zero. The dot after one update is at height -3. The last dot '
               'records the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The product is 6.',
     'check': 'Split after one entry. The two block results combine as -3 × (-2) = 6.'},
 4: {'title': 'A zero entry',
     'question': 'Find the product of [0, 5, 2].',
     'notation': r"\prod_{i=1}^{n}x_i",
     'substitution': r"\prod_{i=1}^{3} x_i=0\cdot 5\cdot 2=0",
     'reading': 'Take the product of x sub i for i from one through 3.',
     'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are 3 '
               'inputs.',
               'Position 1 selects xs[0] = 0. Compute 1 × 0 = 0. Keep this as the running product.',
               'Continue from that stored value. 0 × 5 = 0. 0 × 2 = 0.',
               'A zero factor fixes all later products at zero.',
               'Put 1 at count zero. The dot after one update is at height 0. The last dot records '
               'the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The product is 0.',
     'check': 'Split after one entry. The two block results combine as 0 × 10 = 0.'},
 5: {'title': 'Fractional entries',
     'question': 'Find the product of [0.5, 0.25, 2].',
     'notation': r"\prod_{i=1}^{n}x_i",
     'substitution': r"\prod_{i=1}^{3} x_i=0.5\cdot 0.25\cdot 2=0.25",
     'reading': 'Take the product of x sub i for i from one through 3.',
     'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are 3 '
               'inputs.',
               'Position 1 selects xs[0] = 0.5. Compute 1 × 0.5 = 0.5. Keep this as the running '
               'product.',
               'Continue from that stored value. 0.5 × 0.25 = 0.125. 0.125 × 2 = 0.25.',
               'The last allowed position is 3. Stop before reading index 3 in Python.',
               'Put 1 at count zero. The dot after one update is at height 0.5. The last dot '
               'records the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The product is 0.25.',
     'check': 'Split after one entry. The two block results combine as 0.5 × 0.5 = 0.25.'},
 6: {'title': 'One entry',
     'question': 'Find the product of [7].',
     'notation': r"\prod_{i=1}^{n}x_i",
     'substitution': r"\prod_{i=1}^{1} x_i=7=7",
     'reading': 'Take the product of x sub i for i from one through 1.',
     'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are 1 '
               'inputs.',
               'Position 1 selects xs[0] = 7. Compute 1 × 7 = 7. Keep this as the running product.',
               'There is no second item. The inclusive upper index 1 has already been visited.',
               'The last allowed position is 1. Stop before reading index 1 in Python.',
               'Put 1 at count zero. The dot after one update is at height 7. The last dot records '
               'the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The product is 7.',
     'check': 'Split after 0 entries. The two block results combine as 1 × 7 = 7.'},
 7: {'title': 'The empty case',
     'question': 'Find the product of [].',
     'notation': r"\prod_{i=1}^{n}x_i",
     'substitution': r"\prod_{i=1}^{0} x_i=1",
     'reading': 'Take the empty product.',
     'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are 0 '
               'inputs.',
               'The lower index is 1. The upper index is 0. There is no position to visit.',
               'Skip the update. Accessing xs[0] would fail because there is no element there.',
               'Keep the identity. This makes joining an empty block to any other block leave the '
               'result unchanged.',
               'Put 1 at count zero. There are no updates, so the graph contains only that '
               'starting point.'],
     'answer': 'The product is 1.',
     'check': 'Split after 0 entries. The two block results combine as 1 × 1 = 1.'},
 8: {'title': 'Opposite signs',
     'question': 'Find the product of [4, 1, -4, 1].',
     'notation': r"\prod_{i=1}^{n}x_i",
     'substitution': r"\prod_{i=1}^{4} x_i=4\cdot 1\cdot (-4)\cdot 1=-16",
     'reading': 'Take the product of x sub i for i from one through 4.',
     'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are 4 '
               'inputs.',
               'Position 1 selects xs[0] = 4. Compute 1 × 4 = 4. Keep this as the running product.',
               'Continue from that stored value. 4 × 1 = 4. 4 × (-4) = -16. -16 × 1 = -16.',
               'Each negative factor reverses the sign. Count the sign reversals.',
               'Put 1 at count zero. The dot after one update is at height 4. The last dot records '
               'the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The product is -16.',
     'check': 'Split after 2 entries. The two block results combine as 4 × (-4) = -16.'},
 9: {'title': 'Five successive integers',
     'question': 'Find the product of [1, 2, 3, 4, 5].',
     'notation': r"\prod_{i=1}^{n}x_i",
     'substitution': r"\prod_{i=1}^{5} x_i=1\cdot 2\cdot 3\cdot 4\cdot 5=120",
     'reading': 'Take the product of x sub i for i from one through 5.',
     'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are 5 '
               'inputs.',
               'Position 1 selects xs[0] = 1. Compute 1 × 1 = 1. Keep this as the running product.',
               'Continue from that stored value. 1 × 2 = 2. 2 × 3 = 6. 6 × 4 = 24. 24 × 5 = 120.',
               'The last allowed position is 5. Stop before reading index 5 in Python.',
               'Put 1 at count zero. The dot after one update is at height 1. The last dot records '
               'the accumulated result. Only whole counts represent loop states.'],
     'answer': 'The product is 120.',
     'check': 'Split after 2 entries. The two block results combine as 2 × 60 = 120.'},
 10: {'title': 'Decimal inputs',
      'question': 'Find the product of [0.1, 0.2, 0.3].',
      'notation': r"\prod_{i=1}^{n}x_i",
      'substitution': r"\prod_{i=1}^{3} x_i=0.1\cdot 0.2\cdot 0.3=0.006",
      'reading': 'Take the product of x sub i for i from one through 3.',
      'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are '
                '3 inputs.',
                'Position 1 selects xs[0] = 0.1. Compute 1 × 0.1 = 0.1. Keep this as the running '
                'product.',
                'Continue from that stored value. 0.1 × 0.2 = 0.02. 0.02 × 0.3 = 0.006.',
                'The last allowed position is 3. Stop before reading index 3 in Python.',
                'Put 1 at count zero. The dot after one update is at height 0.1. The last dot '
                'records the accumulated result. Only whole counts represent loop states.'],
      'answer': 'The product is 0.006.',
      'check': 'Split after one entry. The two block results combine as 0.1 × 0.06 = 0.006.'},
 11: {'title': 'Storage bins',
      'question': 'Four racks have three levels each and five bins per level. Find the product of '
                  '[4, 3, 5].',
      'notation': r"\prod_{i=1}^{n}x_i",
      'substitution': r"\prod_{i=1}^{3} x_i=4\cdot 3\cdot 5=60",
      'reading': 'Take the product of x sub i for i from one through 3.',
      'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are '
                '3 inputs.',
                'Position 1 selects xs[0] = 4. Compute 1 × 4 = 4. Keep this as the running '
                'product.',
                'Continue from that stored value. 4 × 3 = 12. 12 × 5 = 60.',
                'The last allowed position is 3. Stop before reading index 3 in Python.',
                'Put 1 at count zero. The dot after one update is at height 4. The last dot '
                'records the accumulated result. Only whole counts represent loop states.'],
      'answer': 'The product is 60 bins.',
      'check': 'Split after one entry. The two block results combine as 4 × 15 = 60.'},
 12: {'title': 'Three filters',
      'question': 'Three filters transmit 90%, 80% and 50% of incoming light. Each acts on what '
                  'passes the last filter. Find the product of [0.9, 0.8, 0.5].',
      'notation': r"\prod_{i=1}^{n}x_i",
      'substitution': r"\prod_{i=1}^{3} x_i=0.9\cdot 0.8\cdot 0.5=0.36",
      'reading': 'Take the product of x sub i for i from one through 3.',
      'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are '
                '3 inputs.',
                'Position 1 selects xs[0] = 0.9. Compute 1 × 0.9 = 0.9. Keep this as the running '
                'product.',
                'Continue from that stored value. 0.9 × 0.8 = 0.72. 0.72 × 0.5 = 0.36.',
                'The last allowed position is 3. Stop before reading index 3 in Python.',
                'Put 1 at count zero. The dot after one update is at height 0.9. The last dot '
                'records the accumulated result. Only whole counts represent loop states.'],
      'answer': 'The product is 0.36 of the initial light.',
      'check': 'Split after one entry. The two block results combine as 0.9 × 0.4 = 0.36.'},
 13: {'title': 'Test configurations',
      'question': 'Four switches each have two independent settings. Find the product of [2, 2, 2, '
                  '2].',
      'notation': r"\prod_{i=1}^{n}x_i",
      'substitution': r"\prod_{i=1}^{4} x_i=2\cdot 2\cdot 2\cdot 2=16",
      'reading': 'Take the product of x sub i for i from one through 4.',
      'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are '
                '4 inputs.',
                'Position 1 selects xs[0] = 2. Compute 1 × 2 = 2. Keep this as the running '
                'product.',
                'Continue from that stored value. 2 × 2 = 4. 4 × 2 = 8. 8 × 2 = 16.',
                'The last allowed position is 4. Stop before reading index 4 in Python.',
                'Put 1 at count zero. The dot after one update is at height 2. The last dot '
                'records the accumulated result. Only whole counts represent loop states.'],
      'answer': 'The product is 16 configurations.',
      'check': 'Split after 2 entries. The two block results combine as 4 × 4 = 16.'},
 14: {'title': 'Two increases',
      'question': 'An index rises 10% and then 20%. The two growth factors are given. Find the '
                  'product of [1.1, 1.2].',
      'notation': r"\prod_{i=1}^{n}x_i",
      'substitution': r"\prod_{i=1}^{2} x_i=1.1\cdot 1.2=1.32",
      'reading': 'Take the product of x sub i for i from one through 2.',
      'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are '
                '2 inputs.',
                'Position 1 selects xs[0] = 1.1. Compute 1 × 1.1 = 1.1. Keep this as the running '
                'product.',
                'Continue from that stored value. 1.1 × 1.2 = 1.32.',
                'The last allowed position is 2. Stop before reading index 2 in Python.',
                'Put 1 at count zero. The dot after one update is at height 1.1. The last dot '
                'records the accumulated result. Only whole counts represent loop states.'],
      'answer': 'The product is 1.32 times the initial value.',
      'check': 'Split after one entry. The two block results combine as 1.1 × 1.2 = 1.32.'},
 15: {'title': 'Floor plan',
      'question': 'A rectangular floor measures 6 m by 8 m. Find the product of [6, 8].',
      'notation': r"\prod_{i=1}^{n}x_i",
      'substitution': r"\prod_{i=1}^{2} x_i=6\cdot 8=48",
      'reading': 'Take the product of x sub i for i from one through 2.',
      'steps': ['Start with 1. It is the identity for this operation because x × 1 = x. There are '
                '2 inputs.',
                'Position 1 selects xs[0] = 6. Compute 1 × 6 = 6. Keep this as the running '
                'product.',
                'Continue from that stored value. 6 × 8 = 48.',
                'The last allowed position is 2. Stop before reading index 2 in Python.',
                'Put 1 at count zero. The dot after one update is at height 6. The last dot '
                'records the accumulated result. Only whole counts represent loop states.'],
      'answer': 'The product is 48 m².',
      'check': 'Split after one entry. The two block results combine as 6 × 8 = 48.'}}
