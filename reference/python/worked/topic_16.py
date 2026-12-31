"""16   Dot product

General notation
We say “A dot b equals the sum of matching coordinate products. It also equals the length of a times the length of b times the cosine of theta.”

This example
We say “The vector (2, 1) dot (1, 2) equals 2 times 1 plus 1 times 2, which equals 4.”

OpenStax, Calculus 3, §2.3  The dot product
"""

SOURCE = "https://openstax.org/books/calculus-volume-3/pages/2-3-the-dot-product"

CARD_NOTATION = (
    r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c=\Vert\mathbf{a}\Vert\,\Vert\mathbf{b}\Vert\cos\theta",
    r"(2,1)\cdot(1,2)=2\cdot1+1\cdot2=4",
)


# %% 16.01  Two positive coordinates
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (2,1)\cdot (1,2)=2\cdot 1+1\cdot 2=4
# We say “(2, 1) dot (1, 2) equals 2 times 1 plus 1 times 2. The dot product equals 4.”
def example_01():
    """Find the dot product of [2, 1] and [1, 2]."""
    a, b = [2, 1], [1, 2]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# %% 16.02  A negative first coordinate
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (-2,3)\cdot (3,2)=(-2)\cdot 3+3\cdot 2=0
# We say “(negative 2, 3) dot (3, 2) equals negative 2 times 3 plus 3 times 2. The dot
# product equals 0.”
def example_02():
    """Find the dot product of [-2, 3] and [3, 2]."""
    a, b = [-2, 3], [3, 2]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# %% 16.03  One zero coordinate
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (0,5)\cdot (1,0)=0\cdot 1+5\cdot 0=0
# We say “(0, 5) dot (1, 0) equals 0 times 1 plus 5 times 0. The dot product equals 0.”
def example_03():
    """Find the dot product of [0, 5] and [1, 0]."""
    a, b = [0, 5], [1, 0]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# %% 16.04  A three-four pair
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (3,4)\cdot (-3,-4)=3\cdot (-3)+4\cdot (-4)=-25
# We say “(3, 4) dot (negative 3, negative 4) equals 3 times negative 3 plus 4 times
# negative 4. The dot product equals negative 25.”
def example_04():
    """Find the dot product of [3, 4] and [-3, -4]."""
    a, b = [3, 4], [-3, -4]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# %% 16.05  Three signed coordinates
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (1,-1,2)\cdot (-1,1,2)=1\cdot (-1)+(-1)\cdot 1+2\cdot 2=2
# We say “(1, negative 1, 2) dot (negative 1, 1, 2) equals 1 times negative 1 plus negative
# 1 times 1 plus 2 times 2. The dot product equals 2.”
def example_05():
    """Find the dot product of [1, -1, 2] and [-1, 1, 2]."""
    a, b = [1, -1, 2], [-1, 1, 2]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# %% 16.06  The zero vector
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (0,0)\cdot (5,0)=0\cdot 5+0\cdot 0=0
# We say “(0, 0) dot (5, 0) equals 0 times 5 plus 0 times 0. The dot product equals 0.”
def example_06():
    """Find the dot product of [0, 0] and [5, 0]."""
    a, b = [0, 0], [5, 0]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# %% 16.07  Fractional coordinates
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (0.5,1.5)\cdot (2,0.5)=0.5\cdot 2+1.5\cdot 0.5=1.75
# We say “(0.5, 1.5) dot (2, 0.5) equals 0.5 times 2 plus 1.5 times 0.5. The dot product
# equals 1.75.”
def example_07():
    """Find the dot product of [0.5, 1.5] and [2, 0.5]."""
    a, b = [0.5, 1.5], [2, 0.5]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# %% 16.08  Two negative coordinates
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (-3,-4)\cdot (-1,-2)=(-3)\cdot (-1)+(-4)\cdot (-2)=11
# We say “(negative 3, negative 4) dot (negative 1, negative 2) equals negative 3 times
# negative 1 plus negative 4 times negative 2. The dot product equals 11.”
def example_08():
    """Find the dot product of [-3, -4] and [-1, -2]."""
    a, b = [-3, -4], [-1, -2]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# %% 16.09  Four coordinates
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (2,2,2,2)\cdot (1,0,-1,2)=2\cdot 1+2\cdot 0+2\cdot (-1)+2\cdot 2=4
# We say “(2, 2, 2, 2) dot (1, 0, negative 1, 2) equals 2 times 1 plus 2 times 0 plus 2
# times negative 1 plus 2 times 2. The dot product equals 4.”
def example_09():
    """Find the dot product of [2, 2, 2, 2] and [1, 0, -1, 2]."""
    a, b = [2, 2, 2, 2], [1, 0, -1, 2]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# %% 16.10  Width one
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (5)\cdot (-2)=5\cdot (-2)=-10
# We say “(5) dot (negative 2) equals 5 times negative 2. The dot product equals negative
# 10.”
def example_10():
    """Find the dot product of [5] and [-2]."""
    a, b = [5], [-2]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# %% 16.11  Shopping bill
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (3,4)\cdot (2,1)=3\cdot 2+4\cdot 1=10
# We say “(3, 4) dot (2, 1) equals 3 times 2 plus 4 times 1. The dot product equals 10.”
def example_11():
    """Quantities are 3 and 4. Unit prices are $2 and $1 in the same order. Find the dot product of [3, 4] and [2, 1]."""
    a, b = [3, 4], [2, 1]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# %% 16.12  Compute charge
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (2,5)\cdot (3,4)=2\cdot 3+5\cdot 4=26
# We say “(2, 5) dot (3, 4) equals 2 times 3 plus 5 times 4. The dot product equals 26.”
def example_12():
    """Two jobs run for 2 and 5 hours. Their hourly prices are $3 and $4. Find the dot product of [2, 5] and [3, 4]."""
    a, b = [2, 5], [3, 4]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# %% 16.13  Package mass
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (6,1,2)\cdot (1,2,3)=6\cdot 1+1\cdot 2+2\cdot 3=14
# We say “(6, 1, 2) dot (1, 2, 3) equals 6 times 1 plus 1 times 2 plus 2 times 3. The dot
# product equals 14.”
def example_13():
    """Three item counts are paired with their masses per item in kg. Find the dot product of [6, 1, 2] and [1, 2, 3]."""
    a, b = [6, 1, 2], [1, 2, 3]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# %% 16.14  Production time
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (4,2)\cdot (5,3)=4\cdot 5+2\cdot 3=26
# We say “(4, 2) dot (5, 3) equals 4 times 5 plus 2 times 3. The dot product equals 26.”
def example_14():
    """Part counts are paired with minutes per part. Process them sequentially. Find the dot product of [4, 2] and [5, 3]."""
    a, b = [4, 2], [5, 3]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# %% 16.15  A sensor score
# General notation  \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c
# We say “Vector a dot vector b equals the sum from c equals 1 through D of a sub c times b
# sub c.”
# This example      (1,-2,2)\cdot (2,1,-1)=1\cdot 2+(-2)\cdot 1+2\cdot (-1)=-2
# We say “(1, negative 2, 2) dot (2, 1, negative 1) equals 1 times 2 plus negative 2 times 1
# plus 2 times negative 1. The dot product equals negative 2.”
def example_15():
    """Signed sensor features are paired with fixed weights in a toy detector. Find the dot product of [1, -2, 2] and [2, 1, -1]."""
    a, b = [1, -2, 2], [2, 1, -1]
    result = sum(x*y for x, y in zip(a, b, strict=True))
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Two positive coordinates',
     'question': 'Find the dot product of [2, 1] and [1, 2].',
     'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
     'substitution': r"(2,1)\cdot (1,2)=2\cdot 1+1\cdot 2=4",
     'reading': 'Take the dot product by adding the products of matching coordinates.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 2 × 1 = 2.',
               'Continue in order. 1 × 2 = 2.',
               'Add the products. The running totals are [2, 4]. One scalar remains. Its sign is '
               'positive.',
               'Each slot on the horizontal axis is one pair of coordinates. The first product is '
               '2. Read negative bars downward and combine all the signed heights.'],
     'answer': 'The result is 4.',
     'check': 'Group the positive products and negative products separately. 4 + 0 = 4.'},
 2: {'title': 'A negative first coordinate',
     'question': 'Find the dot product of [-2, 3] and [3, 2].',
     'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
     'substitution': r"(-2,3)\cdot (3,2)=(-2)\cdot 3+3\cdot 2=0",
     'reading': 'Take the dot product by adding the products of matching coordinates.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute (-2) × 3 = -6.',
               'Continue in order. 3 × 2 = 6.',
               'Add the products. The running totals are [-6, 0]. One scalar remains. Its sign is '
               'zero.',
               'Each slot on the horizontal axis is one pair of coordinates. The first product is '
               '-6. Read negative bars downward and combine all the signed heights.'],
     'answer': 'The result is 0.',
     'check': 'Group the positive products and negative products separately. 6 + (-6) = 0.'},
 3: {'title': 'One zero coordinate',
     'question': 'Find the dot product of [0, 5] and [1, 0].',
     'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
     'substitution': r"(0,5)\cdot (1,0)=0\cdot 1+5\cdot 0=0",
     'reading': 'Take the dot product by adding the products of matching coordinates.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 0 × 1 = 0.',
               'Continue in order. 5 × 0 = 0.',
               'Add the products. The running totals are [0, 0]. One scalar remains. Its sign is '
               'zero.',
               'Each slot on the horizontal axis is one pair of coordinates. The first product is '
               '0. Read negative bars downward and combine all the signed heights.'],
     'answer': 'The result is 0.',
     'check': 'Group the positive products and negative products separately. 0 + 0 = 0.'},
 4: {'title': 'A three-four pair',
     'question': 'Find the dot product of [3, 4] and [-3, -4].',
     'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
     'substitution': r"(3,4)\cdot (-3,-4)=3\cdot (-3)+4\cdot (-4)=-25",
     'reading': 'Take the dot product by adding the products of matching coordinates.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 3 × (-3) = -9.',
               'Continue in order. 4 × (-4) = -16.',
               'Add the products. The running totals are [-9, -25]. One scalar remains. Its sign '
               'is negative.',
               'Each slot on the horizontal axis is one pair of coordinates. The first product is '
               '-9. Read negative bars downward and combine all the signed heights.'],
     'answer': 'The result is -25.',
     'check': 'Group the positive products and negative products separately. 0 + (-25) = -25.'},
 5: {'title': 'Three signed coordinates',
     'question': 'Find the dot product of [1, -1, 2] and [-1, 1, 2].',
     'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
     'substitution': r"(1,-1,2)\cdot (-1,1,2)=1\cdot (-1)+(-1)\cdot 1+2\cdot 2=2",
     'reading': 'Take the dot product by adding the products of matching coordinates.',
     'steps': ['There are 3 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 1 × (-1) = -1.',
               'Continue in order. (-1) × 1 = -1. 2 × 2 = 4.',
               'Add the products. The running totals are [-1, -2, 2]. One scalar remains. Its sign '
               'is positive.',
               'Each slot on the horizontal axis is one pair of coordinates. The first product is '
               '-1. Read negative bars downward and combine all the signed heights.'],
     'answer': 'The result is 2.',
     'check': 'Group the positive products and negative products separately. 4 + (-2) = 2.'},
 6: {'title': 'The zero vector',
     'question': 'Find the dot product of [0, 0] and [5, 0].',
     'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
     'substitution': r"(0,0)\cdot (5,0)=0\cdot 5+0\cdot 0=0",
     'reading': 'Take the dot product by adding the products of matching coordinates.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 0 × 5 = 0.',
               'Continue in order. 0 × 0 = 0.',
               'Add the products. The running totals are [0, 0]. One scalar remains. Its sign is '
               'zero.',
               'Each slot on the horizontal axis is one pair of coordinates. The first product is '
               '0. Read negative bars downward and combine all the signed heights.'],
     'answer': 'The result is 0.',
     'check': 'Group the positive products and negative products separately. 0 + 0 = 0.'},
 7: {'title': 'Fractional coordinates',
     'question': 'Find the dot product of [0.5, 1.5] and [2, 0.5].',
     'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
     'substitution': r"(0.5,1.5)\cdot (2,0.5)=0.5\cdot 2+1.5\cdot 0.5=1.75",
     'reading': 'Take the dot product by adding the products of matching coordinates.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 0.5 × 2 = 1.',
               'Continue in order. 1.5 × 0.5 = 0.75.',
               'Add the products. The running totals are [1, 1.75]. One scalar remains. Its sign '
               'is positive.',
               'Each slot on the horizontal axis is one pair of coordinates. The first product is '
               '1. Read negative bars downward and combine all the signed heights.'],
     'answer': 'The result is 1.75.',
     'check': 'Group the positive products and negative products separately. 1.75 + 0 = 1.75.'},
 8: {'title': 'Two negative coordinates',
     'question': 'Find the dot product of [-3, -4] and [-1, -2].',
     'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
     'substitution': r"(-3,-4)\cdot (-1,-2)=(-3)\cdot (-1)+(-4)\cdot (-2)=11",
     'reading': 'Take the dot product by adding the products of matching coordinates.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute (-3) × (-1) = 3.',
               'Continue in order. (-4) × (-2) = 8.',
               'Add the products. The running totals are [3, 11]. One scalar remains. Its sign is '
               'positive.',
               'Each slot on the horizontal axis is one pair of coordinates. The first product is '
               '3. Read negative bars downward and combine all the signed heights.'],
     'answer': 'The result is 11.',
     'check': 'Group the positive products and negative products separately. 11 + 0 = 11.'},
 9: {'title': 'Four coordinates',
     'question': 'Find the dot product of [2, 2, 2, 2] and [1, 0, -1, 2].',
     'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
     'substitution': r"(2,2,2,2)\cdot (1,0,-1,2)=2\cdot 1+2\cdot 0+2\cdot (-1)+2\cdot 2=4",
     'reading': 'Take the dot product by adding the products of matching coordinates.',
     'steps': ['There are 4 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 2 × 1 = 2.',
               'Continue in order. 2 × 0 = 0. 2 × (-1) = -2. 2 × 2 = 4.',
               'Add the products. The running totals are [2, 2, 0, 4]. One scalar remains. Its '
               'sign is positive.',
               'Each slot on the horizontal axis is one pair of coordinates. The first product is '
               '2. Read negative bars downward and combine all the signed heights.'],
     'answer': 'The result is 4.',
     'check': 'Group the positive products and negative products separately. 6 + (-2) = 4.'},
 10: {'title': 'Width one',
      'question': 'Find the dot product of [5] and [-2].',
      'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
      'substitution': r"(5)\cdot (-2)=5\cdot (-2)=-10",
      'reading': 'Take the dot product by adding the products of matching coordinates.',
      'steps': ['There are 1 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 5 × (-2) = -10.',
                'Width one leaves no further pairs. The sole coordinate already accounts for the '
                'whole input.',
                'Add the products. The running totals are [-10]. One scalar remains. Its sign is '
                'negative.',
                'Each slot on the horizontal axis is one pair of coordinates. The first product is '
                '-10. Read negative bars downward and combine all the signed heights.'],
      'answer': 'The result is -10.',
      'check': 'Group the positive products and negative products separately. 0 + (-10) = -10.'},
 11: {'title': 'Shopping bill',
      'question': 'Quantities are 3 and 4. Unit prices are $2 and $1 in the same order. Find the '
                  'dot product of [3, 4] and [2, 1].',
      'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
      'substitution': r"(3,4)\cdot (2,1)=3\cdot 2+4\cdot 1=10",
      'reading': 'Take the dot product by adding the products of matching coordinates.',
      'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 3 × 2 = 6.',
                'Continue in order. 4 × 1 = 4.',
                'Add the products. The running totals are [6, 10]. One scalar remains. Its sign is '
                'positive.',
                'Each slot on the horizontal axis is one pair of coordinates. The first product is '
                '6. Read negative bars downward and combine all the signed heights.'],
      'answer': 'The result is 10 dollars.',
      'check': 'Group the positive products and negative products separately. 10 + 0 = 10.'},
 12: {'title': 'Compute charge',
      'question': 'Two jobs run for 2 and 5 hours. Their hourly prices are $3 and $4. Find the dot '
                  'product of [2, 5] and [3, 4].',
      'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
      'substitution': r"(2,5)\cdot (3,4)=2\cdot 3+5\cdot 4=26",
      'reading': 'Take the dot product by adding the products of matching coordinates.',
      'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 2 × 3 = 6.',
                'Continue in order. 5 × 4 = 20.',
                'Add the products. The running totals are [6, 26]. One scalar remains. Its sign is '
                'positive.',
                'Each slot on the horizontal axis is one pair of coordinates. The first product is '
                '6. Read negative bars downward and combine all the signed heights.'],
      'answer': 'The result is 26 dollars.',
      'check': 'Group the positive products and negative products separately. 26 + 0 = 26.'},
 13: {'title': 'Package mass',
      'question': 'Three item counts are paired with their masses per item in kg. Find the dot '
                  'product of [6, 1, 2] and [1, 2, 3].',
      'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
      'substitution': r"(6,1,2)\cdot (1,2,3)=6\cdot 1+1\cdot 2+2\cdot 3=14",
      'reading': 'Take the dot product by adding the products of matching coordinates.',
      'steps': ['There are 3 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 6 × 1 = 6.',
                'Continue in order. 1 × 2 = 2. 2 × 3 = 6.',
                'Add the products. The running totals are [6, 8, 14]. One scalar remains. Its sign '
                'is positive.',
                'Each slot on the horizontal axis is one pair of coordinates. The first product is '
                '6. Read negative bars downward and combine all the signed heights.'],
      'answer': 'The result is 14 kg.',
      'check': 'Group the positive products and negative products separately. 14 + 0 = 14.'},
 14: {'title': 'Production time',
      'question': 'Part counts are paired with minutes per part. Process them sequentially. Find '
                  'the dot product of [4, 2] and [5, 3].',
      'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
      'substitution': r"(4,2)\cdot (5,3)=4\cdot 5+2\cdot 3=26",
      'reading': 'Take the dot product by adding the products of matching coordinates.',
      'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 4 × 5 = 20.',
                'Continue in order. 2 × 3 = 6.',
                'Add the products. The running totals are [20, 26]. One scalar remains. Its sign '
                'is positive.',
                'Each slot on the horizontal axis is one pair of coordinates. The first product is '
                '20. Read negative bars downward and combine all the signed heights.'],
      'answer': 'The result is 26 minutes.',
      'check': 'Group the positive products and negative products separately. 26 + 0 = 26.'},
 15: {'title': 'A sensor score',
      'question': 'Signed sensor features are paired with fixed weights in a toy detector. Find '
                  'the dot product of [1, -2, 2] and [2, 1, -1].',
      'notation': r"\mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c",
      'substitution': r"(1,-2,2)\cdot (2,1,-1)=1\cdot 2+(-2)\cdot 1+2\cdot (-1)=-2",
      'reading': 'Take the dot product by adding the products of matching coordinates.',
      'steps': ['There are 3 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 1 × 2 = 2.',
                'Continue in order. (-2) × 1 = -2. 2 × (-1) = -2.',
                'Add the products. The running totals are [2, 0, -2]. One scalar remains. Its sign '
                'is negative.',
                'Each slot on the horizontal axis is one pair of coordinates. The first product is '
                '2. Read negative bars downward and combine all the signed heights.'],
      'answer': 'The result is -2 score units.',
      'check': 'Group the positive products and negative products separately. 2 + (-4) = -2.'}}
