"""14   Scalar times a vector

General notation
We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of v.”

This example
We say “Vector u equals 2 times (2, 1). Its components are 2 times 2 and 2 times 1, giving (4, 2).”

Goodfellow, Bengio & Courville, Deep Learning, §2.1
"""

SOURCE = "https://www.deeplearningbook.org/contents/linear_algebra.html"

CARD_NOTATION = (
    r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
    r"\mathbf{u}=2(2,1)=(2\cdot 2,2\cdot 1)=(4,2)",
)


# %% 14.01  Two positive coordinates
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=2\,(2,1)=(4,2)
# We say “Vector u equals 2 times the vector (2, 1). The result is (4, 2).”
def example_01():
    """Scale [2, 1] by 2."""
    v, s = [2, 1], 2
    result = [s*x for x in v]
    return result


# %% 14.02  A negative first coordinate
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=(-1)\,(-2,3)=(2,-3)
# We say “Vector u equals negative 1 times the vector (negative 2, 3). The result is (2,
# negative 3).”
def example_02():
    """Scale [-2, 3] by -1."""
    v, s = [-2, 3], -1
    result = [s*x for x in v]
    return result


# %% 14.03  One zero coordinate
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=0\,(0,5)=(0,0)
# We say “Vector u equals 0 times the vector (0, 5). The result is (0, 0).”
def example_03():
    """Scale [0, 5] by 0."""
    v, s = [0, 5], 0
    result = [s*x for x in v]
    return result


# %% 14.04  A three-four pair
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=0.5\,(3,4)=(1.5,2)
# We say “Vector u equals 0.5 times the vector (3, 4). The result is (1.5, 2).”
def example_04():
    """Scale [3, 4] by 0.5."""
    v, s = [3, 4], 0.5
    result = [s*x for x in v]
    return result


# %% 14.05  Three signed coordinates
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=3\,(1,-1,2)=(3,-3,6)
# We say “Vector u equals 3 times the vector (1, negative 1, 2). The result is (3, negative
# 3, 6).”
def example_05():
    """Scale [1, -1, 2] by 3."""
    v, s = [1, -1, 2], 3
    result = [s*x for x in v]
    return result


# %% 14.06  The zero vector
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=(-4)\,(0,0)=(0,0)
# We say “Vector u equals negative 4 times the vector (0, 0). The result is (0, 0).”
def example_06():
    """Scale [0, 0] by -4."""
    v, s = [0, 0], -4
    result = [s*x for x in v]
    return result


# %% 14.07  Fractional coordinates
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=2\,(0.5,1.5)=(1,3)
# We say “Vector u equals 2 times the vector (0.5, 1.5). The result is (1, 3).”
def example_07():
    """Scale [0.5, 1.5] by 2."""
    v, s = [0.5, 1.5], 2
    result = [s*x for x in v]
    return result


# %% 14.08  Two negative coordinates
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=(-0.5)\,(-3,-4)=(1.5,2)
# We say “Vector u equals negative 0.5 times the vector (negative 3, negative 4). The result
# is (1.5, 2).”
def example_08():
    """Scale [-3, -4] by -0.5."""
    v, s = [-3, -4], -0.5
    result = [s*x for x in v]
    return result


# %% 14.09  Four coordinates
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=0.25\,(2,2,2,2)=(0.5,0.5,0.5,0.5)
# We say “Vector u equals 0.25 times the vector (2, 2, 2, 2). The result is (0.5, 0.5, 0.5,
# 0.5).”
def example_09():
    """Scale [2, 2, 2, 2] by 0.25."""
    v, s = [2, 2, 2, 2], 0.25
    result = [s*x for x in v]
    return result


# %% 14.10  Width one
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=1\,(5)=(5)
# We say “Vector u equals 1 times the vector (5). The result is (5).”
def example_10():
    """Scale [5] by 1."""
    v, s = [5], 1
    result = [s*x for x in v]
    return result


# %% 14.11  Double a recipe
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=2\,(3,4)=(6,8)
# We say “Vector u equals 2 times the vector (3, 4). The result is (6, 8).”
def example_11():
    """Scale flour and sugar quantities for two batches. Scale [3, 4] by 2."""
    v, s = [3, 4], 2
    result = [s*x for x in v]
    return result


# %% 14.12  Three servers
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=3\,(2,5)=(6,15)
# We say “Vector u equals 3 times the vector (2, 5). The result is (6, 15).”
def example_12():
    """Each identical server reserves CPU cores and memory in GB. Scale both resource totals. Scale [2, 5] by 3."""
    v, s = [2, 5], 3
    result = [s*x for x in v]
    return result


# %% 14.13  Half a shipment
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=0.5\,(6,1,2)=(3,0.5,1)
# We say “Vector u equals 0.5 times the vector (6, 1, 2). The result is (3, 0.5, 1).”
def example_13():
    """Take half of each amount of three divisible goods. Scale [6, 1, 2] by 0.5."""
    v, s = [6, 1, 2], 0.5
    result = [s*x for x in v]
    return result


# %% 14.14  Four shifts
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=4\,(4,2)=(16,8)
# We say “Vector u equals 4 times the vector (4, 2). The result is (16, 8).”
def example_14():
    """Each shift processes two task types. Scale the counts to four shifts. Scale [4, 2] by 4."""
    v, s = [4, 2], 4
    result = [s*x for x in v]
    return result


# %% 14.15  Undo a move
# General notation  \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of
# v.”
# This example      \mathbf{u}=(-1)\,(1,-2,2)=(-1,2,-2)
# We say “Vector u equals negative 1 times the vector (1, negative 2, 2). The result is
# (negative 1, 2, negative 2).”
def example_15():
    """Reverse a three-axis displacement by multiplying by negative one. Scale [1, -2, 2] by -1."""
    v, s = [1, -2, 2], -1
    result = [s*x for x in v]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Two positive coordinates',
     'question': 'Scale [2, 1] by 2.',
     'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
     'substitution': r"\mathbf{u}=2\,(2,1)=(4,2)",
     'reading': 'Multiply every coordinate of the vector by the scalar 2.',
     'steps': ['There are 2 coordinates. One scalar is reused at every position.',
               'The first coordinate has Python index 0. Compute 2 × 2 = 4.',
               'Continue in order. 1 × 2 = 2.',
               'Collect these products in order. The output has the same width. Positive scaling '
               'preserves the direction of a nonzero vector.',
               'Both vectors start at the origin. Locate the input endpoint [2, 1], then locate '
               'the result [4, 2]. A zero vector appears as a point at the origin.'],
     'answer': 'The result is [4, 2].',
     'check': 'The coordinate sum is 6. Distributing the scale gives 2 × 3 = 6.'},
 2: {'title': 'A negative first coordinate',
     'question': 'Scale [-2, 3] by -1.',
     'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
     'substitution': r"\mathbf{u}=(-1)\,(-2,3)=(2,-3)",
     'reading': 'Multiply every coordinate of the vector by the scalar -1.',
     'steps': ['There are 2 coordinates. One scalar is reused at every position.',
               'The first coordinate has Python index 0. Compute (-2) × (-1) = 2.',
               'Continue in order. 3 × (-1) = -3.',
               'Collect these products in order. The output has the same width. The factor '
               'reverses every nonzero sign.',
               'Both vectors start at the origin. Locate the input endpoint [-2, 3], then locate '
               'the result [2, -3]. A zero vector appears as a point at the origin.'],
     'answer': 'The result is [2, -3].',
     'check': 'The coordinate sum is -1. Distributing the scale gives -1 × 1 = -1.'},
 3: {'title': 'One zero coordinate',
     'question': 'Scale [0, 5] by 0.',
     'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
     'substitution': r"\mathbf{u}=0\,(0,5)=(0,0)",
     'reading': 'Multiply every coordinate of the vector by the scalar 0.',
     'steps': ['There are 2 coordinates. One scalar is reused at every position.',
               'The first coordinate has Python index 0. Compute 0 × 0 = 0.',
               'Continue in order. 5 × 0 = 0.',
               'Collect these products in order. The output has the same width. Every entry '
               'becomes zero.',
               'Both vectors start at the origin. Locate the input endpoint [0, 5], then locate '
               'the result [0, 0]. A zero vector appears as a point at the origin.'],
     'answer': 'The result is [0, 0].',
     'check': 'The coordinate sum is 0. Distributing the scale gives 0 × 5 = 0.'},
 4: {'title': 'A three-four pair',
     'question': 'Scale [3, 4] by 0.5.',
     'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
     'substitution': r"\mathbf{u}=0.5\,(3,4)=(1.5,2)",
     'reading': 'Multiply every coordinate of the vector by the scalar 0.5.',
     'steps': ['There are 2 coordinates. One scalar is reused at every position.',
               'The first coordinate has Python index 0. Compute 3 × 0.5 = 1.5.',
               'Continue in order. 4 × 0.5 = 2.',
               'Collect these products in order. The output has the same width. Positive scaling '
               'preserves the direction of a nonzero vector.',
               'Both vectors start at the origin. Locate the input endpoint [3, 4], then locate '
               'the result [1.5, 2]. A zero vector appears as a point at the origin.'],
     'answer': 'The result is [1.5, 2].',
     'check': 'The coordinate sum is 3.5. Distributing the scale gives 0.5 × 7 = 3.5.'},
 5: {'title': 'Three signed coordinates',
     'question': 'Scale [1, -1, 2] by 3.',
     'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
     'substitution': r"\mathbf{u}=3\,(1,-1,2)=(3,-3,6)",
     'reading': 'Multiply every coordinate of the vector by the scalar 3.',
     'steps': ['There are 3 coordinates. One scalar is reused at every position.',
               'The first coordinate has Python index 0. Compute 1 × 3 = 3.',
               'Continue in order. (-1) × 3 = -3. 2 × 3 = 6.',
               'Collect these products in order. The output has the same width. Positive scaling '
               'preserves the direction of a nonzero vector.',
               'Read the first bar at position 1. Its height is 3. Each position gives a separate '
               'output coordinate. A zero height lies on the baseline.'],
     'answer': 'The result is [3, -3, 6].',
     'check': 'The coordinate sum is 6. Distributing the scale gives 3 × 2 = 6.'},
 6: {'title': 'The zero vector',
     'question': 'Scale [0, 0] by -4.',
     'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
     'substitution': r"\mathbf{u}=(-4)\,(0,0)=(0,0)",
     'reading': 'Multiply every coordinate of the vector by the scalar -4.',
     'steps': ['There are 2 coordinates. One scalar is reused at every position.',
               'The first coordinate has Python index 0. Compute 0 × (-4) = 0.',
               'Continue in order. 0 × (-4) = 0.',
               'Collect these products in order. The output has the same width. The factor '
               'reverses every nonzero sign.',
               'Both vectors start at the origin. Locate the input endpoint [0, 0], then locate '
               'the result [0, 0]. A zero vector appears as a point at the origin.'],
     'answer': 'The result is [0, 0].',
     'check': 'The coordinate sum is 0. Distributing the scale gives -4 × 0 = 0.'},
 7: {'title': 'Fractional coordinates',
     'question': 'Scale [0.5, 1.5] by 2.',
     'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
     'substitution': r"\mathbf{u}=2\,(0.5,1.5)=(1,3)",
     'reading': 'Multiply every coordinate of the vector by the scalar 2.',
     'steps': ['There are 2 coordinates. One scalar is reused at every position.',
               'The first coordinate has Python index 0. Compute 0.5 × 2 = 1.',
               'Continue in order. 1.5 × 2 = 3.',
               'Collect these products in order. The output has the same width. Positive scaling '
               'preserves the direction of a nonzero vector.',
               'Both vectors start at the origin. Locate the input endpoint [0.5, 1.5], then '
               'locate the result [1, 3]. A zero vector appears as a point at the origin.'],
     'answer': 'The result is [1, 3].',
     'check': 'The coordinate sum is 4. Distributing the scale gives 2 × 2 = 4.'},
 8: {'title': 'Two negative coordinates',
     'question': 'Scale [-3, -4] by -0.5.',
     'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
     'substitution': r"\mathbf{u}=(-0.5)\,(-3,-4)=(1.5,2)",
     'reading': 'Multiply every coordinate of the vector by the scalar -0.5.',
     'steps': ['There are 2 coordinates. One scalar is reused at every position.',
               'The first coordinate has Python index 0. Compute (-3) × (-0.5) = 1.5.',
               'Continue in order. (-4) × (-0.5) = 2.',
               'Collect these products in order. The output has the same width. The factor '
               'reverses every nonzero sign.',
               'Both vectors start at the origin. Locate the input endpoint [-3, -4], then locate '
               'the result [1.5, 2]. A zero vector appears as a point at the origin.'],
     'answer': 'The result is [1.5, 2].',
     'check': 'The coordinate sum is 3.5. Distributing the scale gives -0.5 × (-7) = 3.5.'},
 9: {'title': 'Four coordinates',
     'question': 'Scale [2, 2, 2, 2] by 0.25.',
     'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
     'substitution': r"\mathbf{u}=0.25\,(2,2,2,2)=(0.5,0.5,0.5,0.5)",
     'reading': 'Multiply every coordinate of the vector by the scalar 0.25.',
     'steps': ['There are 4 coordinates. One scalar is reused at every position.',
               'The first coordinate has Python index 0. Compute 2 × 0.25 = 0.5.',
               'Continue in order. 2 × 0.25 = 0.5. 2 × 0.25 = 0.5. 2 × 0.25 = 0.5.',
               'Collect these products in order. The output has the same width. Positive scaling '
               'preserves the direction of a nonzero vector.',
               'Read the first bar at position 1. Its height is 0.5. Each position gives a '
               'separate output coordinate. A zero height lies on the baseline.'],
     'answer': 'The result is [0.5, 0.5, 0.5, 0.5].',
     'check': 'The coordinate sum is 2. Distributing the scale gives 0.25 × 8 = 2.'},
 10: {'title': 'Width one',
      'question': 'Scale [5] by 1.',
      'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
      'substitution': r"\mathbf{u}=1\,(5)=(5)",
      'reading': 'Multiply every coordinate of the vector by the scalar 1.',
      'steps': ['There are 1 coordinates. One scalar is reused at every position.',
                'The first coordinate has Python index 0. Compute 5 × 1 = 5.',
                'Width one leaves no further pairs. The sole coordinate already accounts for the '
                'whole input.',
                'Collect these products in order. The output has the same width. Positive scaling '
                'preserves the direction of a nonzero vector.',
                'Read the first bar at position 1. Its height is 5. Each position gives a separate '
                'output coordinate. A zero height lies on the baseline.'],
      'answer': 'The result is [5].',
      'check': 'The coordinate sum is 5. Distributing the scale gives 1 × 5 = 5.'},
 11: {'title': 'Double a recipe',
      'question': 'Scale flour and sugar quantities for two batches. Scale [3, 4] by 2.',
      'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
      'substitution': r"\mathbf{u}=2\,(3,4)=(6,8)",
      'reading': 'Multiply every coordinate of the vector by the scalar 2.',
      'steps': ['There are 2 coordinates. One scalar is reused at every position.',
                'The first coordinate has Python index 0. Compute 3 × 2 = 6.',
                'Continue in order. 4 × 2 = 8.',
                'Collect these products in order. The output has the same width. Positive scaling '
                'preserves the direction of a nonzero vector.',
                'Read the first bar at position 1. Its height is 6. Each position gives a separate '
                'output coordinate. A zero height lies on the baseline.'],
      'answer': 'The result is [6, 8] cups.',
      'check': 'The coordinate sum is 14. Distributing the scale gives 2 × 7 = 14.'},
 12: {'title': 'Three servers',
      'question': 'Each identical server reserves CPU cores and memory in GB. Scale both resource '
                  'totals. Scale [2, 5] by 3.',
      'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
      'substitution': r"\mathbf{u}=3\,(2,5)=(6,15)",
      'reading': 'Multiply every coordinate of the vector by the scalar 3.',
      'steps': ['There are 2 coordinates. One scalar is reused at every position.',
                'The first coordinate has Python index 0. Compute 2 × 3 = 6.',
                'Continue in order. 5 × 3 = 15.',
                'Collect these products in order. The output has the same width. Positive scaling '
                'preserves the direction of a nonzero vector.',
                'Read the first bar at position 1. Its height is 6. Each position gives a separate '
                'output coordinate. A zero height lies on the baseline.'],
      'answer': 'The result is [6, 15] in cores and GB.',
      'check': 'The coordinate sum is 21. Distributing the scale gives 3 × 7 = 21.'},
 13: {'title': 'Half a shipment',
      'question': 'Take half of each amount of three divisible goods. Scale [6, 1, 2] by 0.5.',
      'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
      'substitution': r"\mathbf{u}=0.5\,(6,1,2)=(3,0.5,1)",
      'reading': 'Multiply every coordinate of the vector by the scalar 0.5.',
      'steps': ['There are 3 coordinates. One scalar is reused at every position.',
                'The first coordinate has Python index 0. Compute 6 × 0.5 = 3.',
                'Continue in order. 1 × 0.5 = 0.5. 2 × 0.5 = 1.',
                'Collect these products in order. The output has the same width. Positive scaling '
                'preserves the direction of a nonzero vector.',
                'Read the first bar at position 1. Its height is 3. Each position gives a separate '
                'output coordinate. A zero height lies on the baseline.'],
      'answer': 'The result is [3, 0.5, 1] kg.',
      'check': 'The coordinate sum is 4.5. Distributing the scale gives 0.5 × 9 = 4.5.'},
 14: {'title': 'Four shifts',
      'question': 'Each shift processes two task types. Scale the counts to four shifts. Scale [4, '
                  '2] by 4.',
      'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
      'substitution': r"\mathbf{u}=4\,(4,2)=(16,8)",
      'reading': 'Multiply every coordinate of the vector by the scalar 4.',
      'steps': ['There are 2 coordinates. One scalar is reused at every position.',
                'The first coordinate has Python index 0. Compute 4 × 4 = 16.',
                'Continue in order. 2 × 4 = 8.',
                'Collect these products in order. The output has the same width. Positive scaling '
                'preserves the direction of a nonzero vector.',
                'Read the first bar at position 1. Its height is 16. Each position gives a '
                'separate output coordinate. A zero height lies on the baseline.'],
      'answer': 'The result is [16, 8] tasks.',
      'check': 'The coordinate sum is 24. Distributing the scale gives 4 × 6 = 24.'},
 15: {'title': 'Undo a move',
      'question': 'Reverse a three-axis displacement by multiplying by negative one. Scale [1, -2, '
                  '2] by -1.',
      'notation': r"\mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c",
      'substitution': r"\mathbf{u}=(-1)\,(1,-2,2)=(-1,2,-2)",
      'reading': 'Multiply every coordinate of the vector by the scalar -1.',
      'steps': ['There are 3 coordinates. One scalar is reused at every position.',
                'The first coordinate has Python index 0. Compute 1 × (-1) = -1.',
                'Continue in order. (-2) × (-1) = 2. 2 × (-1) = -2.',
                'Collect these products in order. The output has the same width. The factor '
                'reverses every nonzero sign.',
                'Read the first bar at position 1. Its height is -1. Each position gives a '
                'separate output coordinate. A zero height lies on the baseline.'],
      'answer': 'The result is [-1, 2, -2] m.',
      'check': 'The coordinate sum is -1. Distributing the scale gives -1 × 1 = -1.'}}
