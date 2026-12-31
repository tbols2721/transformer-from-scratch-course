"""12   Vectors

General notation
We say “Vector v has coordinates v one through v sub D and belongs to real D-dimensional space.”

This example
We say “The vector (1, 1) plus (2, 1) has entries 1 plus 2 and 1 plus 1. The sum is (3, 2).”

Goodfellow, Bengio & Courville, Deep Learning, §2.1
"""

SOURCE = "https://www.deeplearningbook.org/contents/linear_algebra.html"

CARD_NOTATION = (
    r"\mathbf{v}=(v_1,v_2,\ldots,v_D)\in\mathbb{R}^D",
    r"(1,1)+(2,1)=(1+2,1+1)=(3,2)",
)


# %% 12.01  Two positive coordinates
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (2,1)+(1,2)=(3,3)
# We say “The vector (2, 1) plus the vector (1, 2) equals (3, 3).”
def example_01():
    """Add [2, 1] and [1, 2]."""
    a, b = [2, 1], [1, 2]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# %% 12.02  A negative first coordinate
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (-2,3)+(3,2)=(1,5)
# We say “The vector (negative 2, 3) plus the vector (3, 2) equals (1, 5).”
def example_02():
    """Add [-2, 3] and [3, 2]."""
    a, b = [-2, 3], [3, 2]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# %% 12.03  One zero coordinate
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (0,5)+(1,0)=(1,5)
# We say “The vector (0, 5) plus the vector (1, 0) equals (1, 5).”
def example_03():
    """Add [0, 5] and [1, 0]."""
    a, b = [0, 5], [1, 0]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# %% 12.04  A three-four pair
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (3,4)+(-3,-4)=(0,0)
# We say “The vector (3, 4) plus the vector (negative 3, negative 4) equals (0, 0).”
def example_04():
    """Add [3, 4] and [-3, -4]."""
    a, b = [3, 4], [-3, -4]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# %% 12.05  Three signed coordinates
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (1,-1,2)+(-1,1,2)=(0,0,4)
# We say “The vector (1, negative 1, 2) plus the vector (negative 1, 1, 2) equals (0, 0,
# 4).”
def example_05():
    """Add [1, -1, 2] and [-1, 1, 2]."""
    a, b = [1, -1, 2], [-1, 1, 2]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# %% 12.06  The zero vector
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (0,0)+(5,0)=(5,0)
# We say “The vector (0, 0) plus the vector (5, 0) equals (5, 0).”
def example_06():
    """Add [0, 0] and [5, 0]."""
    a, b = [0, 0], [5, 0]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# %% 12.07  Fractional coordinates
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (0.5,1.5)+(2,0.5)=(2.5,2)
# We say “The vector (0.5, 1.5) plus the vector (2, 0.5) equals (2.5, 2).”
def example_07():
    """Add [0.5, 1.5] and [2, 0.5]."""
    a, b = [0.5, 1.5], [2, 0.5]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# %% 12.08  Two negative coordinates
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (-3,-4)+(-1,-2)=(-4,-6)
# We say “The vector (negative 3, negative 4) plus the vector (negative 1, negative 2)
# equals (negative 4, negative 6).”
def example_08():
    """Add [-3, -4] and [-1, -2]."""
    a, b = [-3, -4], [-1, -2]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# %% 12.09  Four coordinates
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (2,2,2,2)+(1,0,-1,2)=(3,2,1,4)
# We say “The vector (2, 2, 2, 2) plus the vector (1, 0, negative 1, 2) equals (3, 2, 1,
# 4).”
def example_09():
    """Add [2, 2, 2, 2] and [1, 0, -1, 2]."""
    a, b = [2, 2, 2, 2], [1, 0, -1, 2]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# %% 12.10  Width one
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (5)+(-2)=(3)
# We say “The vector (5) plus the vector (negative 2) equals (3).”
def example_10():
    """Add [5] and [-2]."""
    a, b = [5], [-2]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# %% 12.11  Two walks
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (3,4)+(2,1)=(5,5)
# We say “The vector (3, 4) plus the vector (2, 1) equals (5, 5).”
def example_11():
    """Combine two displacements in east and north order. Add [3, 4] and [2, 1]."""
    a, b = [3, 4], [2, 1]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# %% 12.12  Two inventories
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (2,5)+(3,4)=(5,9)
# We say “The vector (2, 5) plus the vector (3, 4) equals (5, 9).”
def example_12():
    """Add quantities of pens and pads in two boxes. Add [2, 5] and [3, 4]."""
    a, b = [2, 5], [3, 4]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# %% 12.13  Three color channels
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (6,1,2)+(1,2,3)=(7,3,5)
# We say “The vector (6, 1, 2) plus the vector (1, 2, 3) equals (7, 3, 5).”
def example_13():
    """Add two small light signals in red, green and blue order. Assume linear response. Add [6, 1, 2] and [1, 2, 3]."""
    a, b = [6, 1, 2], [1, 2, 3]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# %% 12.14  Daily traffic
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (4,2)+(5,3)=(9,5)
# We say “The vector (4, 2) plus the vector (5, 3) equals (9, 5).”
def example_14():
    """Combine inbound and outbound measurements from two days in that order. Add [4, 2] and [5, 3]."""
    a, b = [4, 2], [5, 3]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# %% 12.15  Position correction
# General notation  \mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c
# We say “Vector w equals u plus v. For each coordinate c, w sub c equals u sub c plus v sub
# c.”
# This example      (1,-2,2)+(2,1,-1)=(3,-1,1)
# We say “The vector (1, negative 2, 2) plus the vector (2, 1, negative 1) equals (3,
# negative 1, 1).”
def example_15():
    """Add a survey correction to a three-axis position in x, y, z order. Add [1, -2, 2] and [2, 1, -1]."""
    a, b = [1, -2, 2], [2, 1, -1]
    result = [x + y for x, y in zip(a, b, strict=True)]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Two positive coordinates',
     'question': 'Add [2, 1] and [1, 2].',
     'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
     'substitution': r"(2,1)+(1,2)=(3,3)",
     'reading': 'Add the two vectors coordinate by coordinate.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 2 + 1 = 3.',
               'Continue in order. 1 + 2 = 3.',
               'Keep the results in the same order. Each coordinate has its own meaning. Adding '
               'across coordinates would erase that information.',
               'Both vectors start at the origin. Locate the input endpoint [2, 1], then locate '
               'the result [3, 3]. A zero vector appears as a point at the origin.'],
     'answer': 'The result is [3, 3].',
     'check': 'Subtract [1, 2] coordinate by coordinate from the answer to recover [2, 1].'},
 2: {'title': 'A negative first coordinate',
     'question': 'Add [-2, 3] and [3, 2].',
     'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
     'substitution': r"(-2,3)+(3,2)=(1,5)",
     'reading': 'Add the two vectors coordinate by coordinate.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute (-2) + 3 = 1.',
               'Continue in order. 3 + 2 = 5.',
               'Keep the results in the same order. Each coordinate has its own meaning. Adding '
               'across coordinates would erase that information.',
               'Both vectors start at the origin. Locate the input endpoint [-2, 3], then locate '
               'the result [1, 5]. A zero vector appears as a point at the origin.'],
     'answer': 'The result is [1, 5].',
     'check': 'Subtract [3, 2] coordinate by coordinate from the answer to recover [-2, 3].'},
 3: {'title': 'One zero coordinate',
     'question': 'Add [0, 5] and [1, 0].',
     'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
     'substitution': r"(0,5)+(1,0)=(1,5)",
     'reading': 'Add the two vectors coordinate by coordinate.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 0 + 1 = 1.',
               'Continue in order. 5 + 0 = 5.',
               'Keep the results in the same order. Each coordinate has its own meaning. Adding '
               'across coordinates would erase that information.',
               'Both vectors start at the origin. Locate the input endpoint [0, 5], then locate '
               'the result [1, 5]. A zero vector appears as a point at the origin.'],
     'answer': 'The result is [1, 5].',
     'check': 'Subtract [1, 0] coordinate by coordinate from the answer to recover [0, 5].'},
 4: {'title': 'A three-four pair',
     'question': 'Add [3, 4] and [-3, -4].',
     'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
     'substitution': r"(3,4)+(-3,-4)=(0,0)",
     'reading': 'Add the two vectors coordinate by coordinate.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 3 + (-3) = 0.',
               'Continue in order. 4 + (-4) = 0.',
               'Keep the results in the same order. Each coordinate has its own meaning. Adding '
               'across coordinates would erase that information.',
               'Both vectors start at the origin. Locate the input endpoint [3, 4], then locate '
               'the result [0, 0]. A zero vector appears as a point at the origin.'],
     'answer': 'The result is [0, 0].',
     'check': 'Subtract [-3, -4] coordinate by coordinate from the answer to recover [3, 4].'},
 5: {'title': 'Three signed coordinates',
     'question': 'Add [1, -1, 2] and [-1, 1, 2].',
     'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
     'substitution': r"(1,-1,2)+(-1,1,2)=(0,0,4)",
     'reading': 'Add the two vectors coordinate by coordinate.',
     'steps': ['There are 3 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 1 + (-1) = 0.',
               'Continue in order. (-1) + 1 = 0. 2 + 2 = 4.',
               'Keep the results in the same order. Each coordinate has its own meaning. Adding '
               'across coordinates would erase that information.',
               'Read the first bar at position 1. Its height is 0. Each position gives a separate '
               'output coordinate. A zero height lies on the baseline.'],
     'answer': 'The result is [0, 0, 4].',
     'check': 'Subtract [-1, 1, 2] coordinate by coordinate from the answer to recover [1, -1, '
              '2].'},
 6: {'title': 'The zero vector',
     'question': 'Add [0, 0] and [5, 0].',
     'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
     'substitution': r"(0,0)+(5,0)=(5,0)",
     'reading': 'Add the two vectors coordinate by coordinate.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 0 + 5 = 5.',
               'Continue in order. 0 + 0 = 0.',
               'Keep the results in the same order. Each coordinate has its own meaning. Adding '
               'across coordinates would erase that information.',
               'Both vectors start at the origin. Locate the input endpoint [0, 0], then locate '
               'the result [5, 0]. A zero vector appears as a point at the origin.'],
     'answer': 'The result is [5, 0].',
     'check': 'Subtract [5, 0] coordinate by coordinate from the answer to recover [0, 0].'},
 7: {'title': 'Fractional coordinates',
     'question': 'Add [0.5, 1.5] and [2, 0.5].',
     'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
     'substitution': r"(0.5,1.5)+(2,0.5)=(2.5,2)",
     'reading': 'Add the two vectors coordinate by coordinate.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 0.5 + 2 = 2.5.',
               'Continue in order. 1.5 + 0.5 = 2.',
               'Keep the results in the same order. Each coordinate has its own meaning. Adding '
               'across coordinates would erase that information.',
               'Both vectors start at the origin. Locate the input endpoint [0.5, 1.5], then '
               'locate the result [2.5, 2]. A zero vector appears as a point at the origin.'],
     'answer': 'The result is [2.5, 2].',
     'check': 'Subtract [2, 0.5] coordinate by coordinate from the answer to recover [0.5, 1.5].'},
 8: {'title': 'Two negative coordinates',
     'question': 'Add [-3, -4] and [-1, -2].',
     'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
     'substitution': r"(-3,-4)+(-1,-2)=(-4,-6)",
     'reading': 'Add the two vectors coordinate by coordinate.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute (-3) + (-1) = -4.',
               'Continue in order. (-4) + (-2) = -6.',
               'Keep the results in the same order. Each coordinate has its own meaning. Adding '
               'across coordinates would erase that information.',
               'Both vectors start at the origin. Locate the input endpoint [-3, -4], then locate '
               'the result [-4, -6]. A zero vector appears as a point at the origin.'],
     'answer': 'The result is [-4, -6].',
     'check': 'Subtract [-1, -2] coordinate by coordinate from the answer to recover [-3, -4].'},
 9: {'title': 'Four coordinates',
     'question': 'Add [2, 2, 2, 2] and [1, 0, -1, 2].',
     'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
     'substitution': r"(2,2,2,2)+(1,0,-1,2)=(3,2,1,4)",
     'reading': 'Add the two vectors coordinate by coordinate.',
     'steps': ['There are 4 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 2 + 1 = 3.',
               'Continue in order. 2 + 0 = 2. 2 + (-1) = 1. 2 + 2 = 4.',
               'Keep the results in the same order. Each coordinate has its own meaning. Adding '
               'across coordinates would erase that information.',
               'Read the first bar at position 1. Its height is 3. Each position gives a separate '
               'output coordinate. A zero height lies on the baseline.'],
     'answer': 'The result is [3, 2, 1, 4].',
     'check': 'Subtract [1, 0, -1, 2] coordinate by coordinate from the answer to recover [2, 2, '
              '2, 2].'},
 10: {'title': 'Width one',
      'question': 'Add [5] and [-2].',
      'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
      'substitution': r"(5)+(-2)=(3)",
      'reading': 'Add the two vectors coordinate by coordinate.',
      'steps': ['There are 1 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 5 + (-2) = 3.',
                'Width one leaves no further pairs. The sole coordinate already accounts for the '
                'whole input.',
                'Keep the results in the same order. Each coordinate has its own meaning. Adding '
                'across coordinates would erase that information.',
                'Read the first bar at position 1. Its height is 3. Each position gives a separate '
                'output coordinate. A zero height lies on the baseline.'],
      'answer': 'The result is [3].',
      'check': 'Subtract [-2] coordinate by coordinate from the answer to recover [5].'},
 11: {'title': 'Two walks',
      'question': 'Combine two displacements in east and north order. Add [3, 4] and [2, 1].',
      'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
      'substitution': r"(3,4)+(2,1)=(5,5)",
      'reading': 'Add the two vectors coordinate by coordinate.',
      'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 3 + 2 = 5.',
                'Continue in order. 4 + 1 = 5.',
                'Keep the results in the same order. Each coordinate has its own meaning. Adding '
                'across coordinates would erase that information.',
                'Both vectors start at the origin. Locate the input endpoint [3, 4], then locate '
                'the result [5, 5]. A zero vector appears as a point at the origin.'],
      'answer': 'The result is [5, 5] m.',
      'check': 'Subtract [2, 1] coordinate by coordinate from the answer to recover [3, 4].'},
 12: {'title': 'Two inventories',
      'question': 'Add quantities of pens and pads in two boxes. Add [2, 5] and [3, 4].',
      'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
      'substitution': r"(2,5)+(3,4)=(5,9)",
      'reading': 'Add the two vectors coordinate by coordinate.',
      'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 2 + 3 = 5.',
                'Continue in order. 5 + 4 = 9.',
                'Keep the results in the same order. Each coordinate has its own meaning. Adding '
                'across coordinates would erase that information.',
                'Read the first bar at position 1. Its height is 5. Each position gives a separate '
                'output coordinate. A zero height lies on the baseline.'],
      'answer': 'The result is [5, 9] items.',
      'check': 'Subtract [3, 4] coordinate by coordinate from the answer to recover [2, 5].'},
 13: {'title': 'Three color channels',
      'question': 'Add two small light signals in red, green and blue order. Assume linear '
                  'response. Add [6, 1, 2] and [1, 2, 3].',
      'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
      'substitution': r"(6,1,2)+(1,2,3)=(7,3,5)",
      'reading': 'Add the two vectors coordinate by coordinate.',
      'steps': ['There are 3 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 6 + 1 = 7.',
                'Continue in order. 1 + 2 = 3. 2 + 3 = 5.',
                'Keep the results in the same order. Each coordinate has its own meaning. Adding '
                'across coordinates would erase that information.',
                'Read the first bar at position 1. Its height is 7. Each position gives a separate '
                'output coordinate. A zero height lies on the baseline.'],
      'answer': 'The result is [7, 3, 5] signal units.',
      'check': 'Subtract [1, 2, 3] coordinate by coordinate from the answer to recover [6, 1, 2].'},
 14: {'title': 'Daily traffic',
      'question': 'Combine inbound and outbound measurements from two days in that order. Add [4, '
                  '2] and [5, 3].',
      'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
      'substitution': r"(4,2)+(5,3)=(9,5)",
      'reading': 'Add the two vectors coordinate by coordinate.',
      'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 4 + 5 = 9.',
                'Continue in order. 2 + 3 = 5.',
                'Keep the results in the same order. Each coordinate has its own meaning. Adding '
                'across coordinates would erase that information.',
                'Read the first bar at position 1. Its height is 9. Each position gives a separate '
                'output coordinate. A zero height lies on the baseline.'],
      'answer': 'The result is [9, 5] GB.',
      'check': 'Subtract [5, 3] coordinate by coordinate from the answer to recover [4, 2].'},
 15: {'title': 'Position correction',
      'question': 'Add a survey correction to a three-axis position in x, y, z order. Add [1, -2, '
                  '2] and [2, 1, -1].',
      'notation': r"\mathbf{w}=\mathbf{u}+\mathbf{v},\quad w_c=u_c+v_c",
      'substitution': r"(1,-2,2)+(2,1,-1)=(3,-1,1)",
      'reading': 'Add the two vectors coordinate by coordinate.',
      'steps': ['There are 3 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 1 + 2 = 3.',
                'Continue in order. (-2) + 1 = -1. 2 + (-1) = 1.',
                'Keep the results in the same order. Each coordinate has its own meaning. Adding '
                'across coordinates would erase that information.',
                'Read the first bar at position 1. Its height is 3. Each position gives a separate '
                'output coordinate. A zero height lies on the baseline.'],
      'answer': 'The result is [3, -1, 1] cm.',
      'check': 'Subtract [2, 1, -1] coordinate by coordinate from the answer to recover [1, -2, '
               '2].'}}
