"""19   Transpose

General notation
We say “K transpose at row c, column i equals K at row i, column c.”

This example
We say “Transpose the rows (2, 5, 8) and (3, 6, 9). The new rows are (2, 3), (5, 6) and (8, 9).”

Goodfellow, Bengio & Courville, Deep Learning, §2.1
"""

SOURCE = "https://www.deeplearningbook.org/contents/linear_algebra.html"

CARD_NOTATION = (
    r"(K^\top)_{ci}=K_{ic}",
    r"[(2,5,8),(3,6,9)]^\top=[(2,3),(5,6),(8,9)]",
)


# %% 19.01  Wide input
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(-3,-2,-1),(0,1,2)]^\top=[(-3,0),(-2,1),(-1,2)]
# We say “Transpose the matrix with rows (negative 3, negative 2, negative 1) and (0, 1, 2).
# The result has rows (negative 3, 0) and (negative 2, 1) and (negative 1, 2).”
def example_01():
    """Transpose [[-3, -2, -1], [0, 1, 2]]."""
    A = [[-3, -2, -1], [0, 1, 2]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# %% 19.02  Tall input
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(-2,-1),(0,1),(2,3)]^\top=[(-2,0,2),(-1,1,3)]
# We say “Transpose the matrix with rows (negative 2, negative 1) and (0, 1) and (2, 3). The
# result has rows (negative 2, 0, 2) and (negative 1, 1, 3).”
def example_02():
    """Transpose [[-2, -1], [0, 1], [2, 3]]."""
    A = [[-2, -1], [0, 1], [2, 3]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# %% 19.03  Square input
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(-1,0),(1,2)]^\top=[(-1,1),(0,2)]
# We say “Transpose the matrix with rows (negative 1, 0) and (1, 2). The result has rows
# (negative 1, 1) and (0, 2).”
def example_03():
    """Transpose [[-1, 0], [1, 2]]."""
    A = [[-1, 0], [1, 2]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# %% 19.04  One row
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(0,1,2,3)]^\top=[(0),(1),(2),(3)]
# We say “Transpose the matrix with row (0, 1, 2, 3). The result has rows (0) and (1) and
# (2) and (3).”
def example_04():
    """Transpose [[0, 1, 2, 3]]."""
    A = [[0, 1, 2, 3]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# %% 19.05  One column
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(1),(2),(3),(4)]^\top=[(1,2,3,4)]
# We say “Transpose the matrix with rows (1) and (2) and (3) and (4). The result has row (1,
# 2, 3, 4).”
def example_05():
    """Transpose [[1], [2], [3], [4]]."""
    A = [[1], [2], [3], [4]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# %% 19.06  One entry
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(2)]^\top=[(2)]
# We say “Transpose the matrix with row (2). The result has row (2).”
def example_06():
    """Transpose [[2]]."""
    A = [[2]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# %% 19.07  Three by three
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(3,4,5),(6,7,8),(9,10,11)]^\top=[(3,6,9),(4,7,10),(5,8,11)]
# We say “Transpose the matrix with rows (3, 4, 5) and (6, 7, 8) and (9, 10, 11). The result
# has rows (3, 6, 9) and (4, 7, 10) and (5, 8, 11).”
def example_07():
    """Transpose [[3, 4, 5], [6, 7, 8], [9, 10, 11]]."""
    A = [[3, 4, 5], [6, 7, 8], [9, 10, 11]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# %% 19.08  Symmetric input
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(2,3),(3,4)]^\top=[(2,3),(3,4)]
# We say “Transpose the matrix with rows (2, 3) and (3, 4). The result has rows (2, 3) and
# (3, 4).”
def example_08():
    """Transpose [[2, 3], [3, 4]]."""
    A = [[2, 3], [3, 4]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# %% 19.09  Sparse input
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(0,0,1),(1,0,0)]^\top=[(0,1),(0,0),(1,0)]
# We say “Transpose the matrix with rows (0, 0, 1) and (1, 0, 0). The result has rows (0, 1)
# and (0, 0) and (1, 0).”
def example_09():
    """Transpose [[0, 0, 1], [1, 0, 0]]."""
    A = [[0, 0, 1], [1, 0, 0]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# %% 19.10  Index exchange
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(6,7),(8,9),(10,11)]^\top=[(6,8,10),(7,9,11)]
# We say “Transpose the matrix with rows (6, 7) and (8, 9) and (10, 11). The result has rows
# (6, 8, 10) and (7, 9, 11).”
def example_10():
    """Transpose [[6, 7], [8, 9], [10, 11]]."""
    A = [[6, 7], [8, 9], [10, 11]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# %% 19.11  Sensor history
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(2,3,4),(5,6,7)]^\top=[(2,5),(3,6),(4,7)]
# We say “Transpose the matrix with rows (2, 3, 4) and (5, 6, 7). The result has rows (2, 5)
# and (3, 6) and (4, 7).”
def example_11():
    """Rows are sensors. Columns are successive minutes. Group the values by minute. Transpose [[2, 3, 4], [5, 6, 7]]."""
    A = [[2, 3, 4], [5, 6, 7]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# %% 19.12  Regional totals
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(2,3),(4,5),(6,7)]^\top=[(2,4,6),(3,5,7)]
# We say “Transpose the matrix with rows (2, 3) and (4, 5) and (6, 7). The result has rows
# (2, 4, 6) and (3, 5, 7).”
def example_12():
    """Rows are stores. Columns are departments. Compare all stores for each department. Transpose [[2, 3], [4, 5], [6, 7]]."""
    A = [[2, 3], [4, 5], [6, 7]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# %% 19.13  Image coordinates
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(2,3),(4,5)]^\top=[(2,4),(3,5)]
# We say “Transpose the matrix with rows (2, 3) and (4, 5). The result has rows (2, 4) and
# (3, 5).”
def example_13():
    """An image tile has row and column axes. Reflect it across the main diagonal. Transpose [[2, 3], [4, 5]]."""
    A = [[2, 3], [4, 5]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# %% 19.14  Machine load
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(2,3,4),(5,6,7),(8,9,10)]^\top=[(2,5,8),(3,6,9),(4,7,10)]
# We say “Transpose the matrix with rows (2, 3, 4) and (5, 6, 7) and (8, 9, 10). The result
# has rows (2, 5, 8) and (3, 6, 9) and (4, 7, 10).”
def example_14():
    """Rows are time slots. Columns are machines. Show one row per machine. Transpose [[2, 3, 4], [5, 6, 7], [8, 9, 10]]."""
    A = [[2, 3, 4], [5, 6, 7], [8, 9, 10]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# %% 19.15  Key table
# General notation  (A^\top)_{j,i}=A_{i,j}
# We say “The entry of A transpose in row j, column i equals the entry of A in row i, column
# j.”
# This example      [(2,3,4),(5,6,7)]^\top=[(2,5),(3,6),(4,7)]
# We say “Transpose the matrix with rows (2, 3, 4) and (5, 6, 7). The result has rows (2, 5)
# and (3, 6) and (4, 7).”
def example_15():
    """Rows are source positions. Columns are key features. Put each key in a column for a query product. Transpose [[2, 3, 4], [5, 6, 7]]."""
    A = [[2, 3, 4], [5, 6, 7]]
    result = [list(col) for col in zip(*A, strict=True)]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Wide input',
     'question': 'Transpose [[-3, -2, -1], [0, 1, 2]].',
     'notation': r"(A^\top)_{j,i}=A_{i,j}",
     'substitution': r"[(-3,-2,-1),(0,1,2)]^\top=[(-3,0),(-2,1),(-1,2)]",
     'reading': 'Exchange the two axes of a 2 by 3 table.',
     'steps': ['The original has 2 rows of width 3. Its transpose has 3 rows of width 2. No entry '
               'is discarded.',
               'Read column 1 from top to bottom. Write [-3, 0] from left to right as output row '
               '1.',
               'Track one number. Original row 2, column 1 contains 0. It moves to row 1, column '
               '2.',
               'Use each remaining column as one new row. They give [[-2, 1], [-1, 2]].',
               'Find the highlighted entry in the output at row 1, column 2. It came from row 2, '
               'column 1 of the input.'],
     'answer': 'The transpose is [[-3, 0], [-2, 1], [-1, 2]].',
     'check': 'Both tables contain 6 entries. Reading the new columns in order reconstructs [[-3, '
              '-2, -1], [0, 1, 2]].'},
 2: {'title': 'Tall input',
     'question': 'Transpose [[-2, -1], [0, 1], [2, 3]].',
     'notation': r"(A^\top)_{j,i}=A_{i,j}",
     'substitution': r"[(-2,-1),(0,1),(2,3)]^\top=[(-2,0,2),(-1,1,3)]",
     'reading': 'Exchange the two axes of a 3 by 2 table.',
     'steps': ['The original has 3 rows of width 2. Its transpose has 2 rows of width 3. No entry '
               'is discarded.',
               'Read column 1 from top to bottom. Write [-2, 0, 2] from left to right as output '
               'row 1.',
               'Track one number. Original row 3, column 1 contains 2. It moves to row 1, column '
               '3.',
               'Use each remaining column as one new row. They give [[-1, 1, 3]].',
               'Find the highlighted entry in the output at row 1, column 3. It came from row 3, '
               'column 1 of the input.'],
     'answer': 'The transpose is [[-2, 0, 2], [-1, 1, 3]].',
     'check': 'Both tables contain 6 entries. Reading the new columns in order reconstructs [[-2, '
              '-1], [0, 1], [2, 3]].'},
 3: {'title': 'Square input',
     'question': 'Transpose [[-1, 0], [1, 2]].',
     'notation': r"(A^\top)_{j,i}=A_{i,j}",
     'substitution': r"[(-1,0),(1,2)]^\top=[(-1,1),(0,2)]",
     'reading': 'Exchange the two axes of a 2 by 2 table.',
     'steps': ['The original has 2 rows of width 2. Its transpose has 2 rows of width 2. No entry '
               'is discarded.',
               'Read column 1 from top to bottom. Write [-1, 1] from left to right as output row '
               '1.',
               'Track one number. Original row 2, column 1 contains 1. It moves to row 1, column '
               '2.',
               'Use each remaining column as one new row. They give [[0, 2]].',
               'Find the highlighted entry in the output at row 1, column 2. It came from row 2, '
               'column 1 of the input.'],
     'answer': 'The transpose is [[-1, 1], [0, 2]].',
     'check': 'Both tables contain 4 entries. Reading the new columns in order reconstructs [[-1, '
              '0], [1, 2]].'},
 4: {'title': 'One row',
     'question': 'Transpose [[0, 1, 2, 3]].',
     'notation': r"(A^\top)_{j,i}=A_{i,j}",
     'substitution': r"[(0,1,2,3)]^\top=[(0),(1),(2),(3)]",
     'reading': 'Exchange the two axes of a 1 by 4 table.',
     'steps': ['The original has one row of width 4. Its transpose has 4 rows of width 1. No entry '
               'is discarded.',
               'Read column 1 from top to bottom. Write [0] from left to right as output row 1.',
               'Track one number. Original row 1, column 4 contains 3. It moves to row 4, column '
               '1.',
               'Use each remaining column as one new row. They give [[1], [2], [3]].',
               'Find the highlighted entry in the output at row 4, column 1. It came from row 1, '
               'column 4 of the input.'],
     'answer': 'The transpose is [[0], [1], [2], [3]].',
     'check': 'Both tables contain 4 entries. Reading the new columns in order reconstructs [[0, '
              '1, 2, 3]].'},
 5: {'title': 'One column',
     'question': 'Transpose [[1], [2], [3], [4]].',
     'notation': r"(A^\top)_{j,i}=A_{i,j}",
     'substitution': r"[(1),(2),(3),(4)]^\top=[(1,2,3,4)]",
     'reading': 'Exchange the two axes of a 4 by 1 table.',
     'steps': ['The original has 4 rows of width 1. Its transpose has one row of width 4. No entry '
               'is discarded.',
               'Read column 1 from top to bottom. Write [1, 2, 3, 4] from left to right as output '
               'row 1.',
               'Track one number. Original row 4, column 1 contains 4. It moves to row 1, column '
               '4.',
               'The original has one column. All entries now sit in a single output row.',
               'Find the highlighted entry in the output at row 1, column 4. It came from row 4, '
               'column 1 of the input.'],
     'answer': 'The transpose is [[1, 2, 3, 4]].',
     'check': 'Both tables contain 4 entries. Reading the new columns in order reconstructs [[1], '
              '[2], [3], [4]].'},
 6: {'title': 'One entry',
     'question': 'Transpose [[2]].',
     'notation': r"(A^\top)_{j,i}=A_{i,j}",
     'substitution': r"[(2)]^\top=[(2)]",
     'reading': 'Exchange the two axes of a 1 by 1 table.',
     'steps': ['The original has one row of width 1. Its transpose has one row of width 1. No '
               'entry is discarded.',
               'Read column 1 from top to bottom. Write [2] from left to right as output row 1.',
               'Track one number. Original row 1, column 1 contains 2. It moves to row 1, column '
               '1.',
               'The original has one column. All entries now sit in a single output row.',
               'Find the highlighted entry in the output at row 1, column 1. It came from row 1, '
               'column 1 of the input.'],
     'answer': 'The transpose is [[2]].',
     'check': 'Both tables contain one entry. Reading the new columns in order reconstructs '
              '[[2]].'},
 7: {'title': 'Three by three',
     'question': 'Transpose [[3, 4, 5], [6, 7, 8], [9, 10, 11]].',
     'notation': r"(A^\top)_{j,i}=A_{i,j}",
     'substitution': r"[(3,4,5),(6,7,8),(9,10,11)]^\top=[(3,6,9),(4,7,10),(5,8,11)]",
     'reading': 'Exchange the two axes of a 3 by 3 table.',
     'steps': ['The original has 3 rows of width 3. Its transpose has 3 rows of width 3. No entry '
               'is discarded.',
               'Read column 1 from top to bottom. Write [3, 6, 9] from left to right as output row '
               '1.',
               'Track one number. Original row 3, column 1 contains 9. It moves to row 1, column '
               '3.',
               'Use each remaining column as one new row. They give [[4, 7, 10], [5, 8, 11]].',
               'Find the highlighted entry in the output at row 1, column 3. It came from row 3, '
               'column 1 of the input.'],
     'answer': 'The transpose is [[3, 6, 9], [4, 7, 10], [5, 8, 11]].',
     'check': 'Both tables contain 9 entries. Reading the new columns in order reconstructs [[3, '
              '4, 5], [6, 7, 8], [9, 10, 11]].'},
 8: {'title': 'Symmetric input',
     'question': 'Transpose [[2, 3], [3, 4]].',
     'notation': r"(A^\top)_{j,i}=A_{i,j}",
     'substitution': r"[(2,3),(3,4)]^\top=[(2,3),(3,4)]",
     'reading': 'Exchange the two axes of a 2 by 2 table.',
     'steps': ['The original has 2 rows of width 2. Its transpose has 2 rows of width 2. No entry '
               'is discarded.',
               'Read column 1 from top to bottom. Write [2, 3] from left to right as output row 1.',
               'Track one number. Original row 2, column 1 contains 3. It moves to row 1, column '
               '2.',
               'Use each remaining column as one new row. They give [[3, 4]].',
               'Find the highlighted entry in the output at row 1, column 2. It came from row 2, '
               'column 1 of the input.'],
     'answer': 'The transpose is [[2, 3], [3, 4]].',
     'check': 'Both tables contain 4 entries. Reading the new columns in order reconstructs [[2, '
              '3], [3, 4]].'},
 9: {'title': 'Sparse input',
     'question': 'Transpose [[0, 0, 1], [1, 0, 0]].',
     'notation': r"(A^\top)_{j,i}=A_{i,j}",
     'substitution': r"[(0,0,1),(1,0,0)]^\top=[(0,1),(0,0),(1,0)]",
     'reading': 'Exchange the two axes of a 2 by 3 table.',
     'steps': ['The original has 2 rows of width 3. Its transpose has 3 rows of width 2. No entry '
               'is discarded.',
               'Read column 1 from top to bottom. Write [0, 1] from left to right as output row 1.',
               'Track one number. Original row 2, column 1 contains 1. It moves to row 1, column '
               '2.',
               'Use each remaining column as one new row. They give [[0, 0], [1, 0]].',
               'Find the highlighted entry in the output at row 1, column 2. It came from row 2, '
               'column 1 of the input.'],
     'answer': 'The transpose is [[0, 1], [0, 0], [1, 0]].',
     'check': 'Both tables contain 6 entries. Reading the new columns in order reconstructs [[0, '
              '0, 1], [1, 0, 0]].'},
 10: {'title': 'Index exchange',
      'question': 'Transpose [[6, 7], [8, 9], [10, 11]].',
      'notation': r"(A^\top)_{j,i}=A_{i,j}",
      'substitution': r"[(6,7),(8,9),(10,11)]^\top=[(6,8,10),(7,9,11)]",
      'reading': 'Exchange the two axes of a 3 by 2 table.',
      'steps': ['The original has 3 rows of width 2. Its transpose has 2 rows of width 3. No entry '
                'is discarded.',
                'Read column 1 from top to bottom. Write [6, 8, 10] from left to right as output '
                'row 1.',
                'Track one number. Original row 3, column 1 contains 10. It moves to row 1, column '
                '3.',
                'Use each remaining column as one new row. They give [[7, 9, 11]].',
                'Find the highlighted entry in the output at row 1, column 3. It came from row 3, '
                'column 1 of the input.'],
      'answer': 'The transpose is [[6, 8, 10], [7, 9, 11]].',
      'check': 'Both tables contain 6 entries. Reading the new columns in order reconstructs [[6, '
               '7], [8, 9], [10, 11]].'},
 11: {'title': 'Sensor history',
      'question': 'Rows are sensors. Columns are successive minutes. Group the values by minute. '
                  'Transpose [[2, 3, 4], [5, 6, 7]].',
      'notation': r"(A^\top)_{j,i}=A_{i,j}",
      'substitution': r"[(2,3,4),(5,6,7)]^\top=[(2,5),(3,6),(4,7)]",
      'reading': 'Exchange the two axes of a 2 by 3 table.',
      'steps': ['The original has 2 rows of width 3. Its transpose has 3 rows of width 2. No entry '
                'is discarded.',
                'Read column 1 from top to bottom. Write [2, 5] from left to right as output row '
                '1.',
                'Track one number. Original row 2, column 1 contains 5. It moves to row 1, column '
                '2.',
                'Use each remaining column as one new row. They give [[3, 6], [4, 7]].',
                'Find the highlighted entry in the output at row 1, column 2. It came from row 2, '
                'column 1 of the input.'],
      'answer': 'The transpose is [[2, 5], [3, 6], [4, 7]]. Each output column corresponds to one '
                'sensor.',
      'check': 'Both tables contain 6 entries. Reading the new columns in order reconstructs [[2, '
               '3, 4], [5, 6, 7]].'},
 12: {'title': 'Regional totals',
      'question': 'Rows are stores. Columns are departments. Compare all stores for each '
                  'department. Transpose [[2, 3], [4, 5], [6, 7]].',
      'notation': r"(A^\top)_{j,i}=A_{i,j}",
      'substitution': r"[(2,3),(4,5),(6,7)]^\top=[(2,4,6),(3,5,7)]",
      'reading': 'Exchange the two axes of a 3 by 2 table.',
      'steps': ['The original has 3 rows of width 2. Its transpose has 2 rows of width 3. No entry '
                'is discarded.',
                'Read column 1 from top to bottom. Write [2, 4, 6] from left to right as output '
                'row 1.',
                'Track one number. Original row 3, column 1 contains 6. It moves to row 1, column '
                '3.',
                'Use each remaining column as one new row. They give [[3, 5, 7]].',
                'Find the highlighted entry in the output at row 1, column 3. It came from row 3, '
                'column 1 of the input.'],
      'answer': 'The transpose is [[2, 4, 6], [3, 5, 7]]. Each output column corresponds to one '
                'store.',
      'check': 'Both tables contain 6 entries. Reading the new columns in order reconstructs [[2, '
               '3], [4, 5], [6, 7]].'},
 13: {'title': 'Image coordinates',
      'question': 'An image tile has row and column axes. Reflect it across the main diagonal. '
                  'Transpose [[2, 3], [4, 5]].',
      'notation': r"(A^\top)_{j,i}=A_{i,j}",
      'substitution': r"[(2,3),(4,5)]^\top=[(2,4),(3,5)]",
      'reading': 'Exchange the two axes of a 2 by 2 table.',
      'steps': ['The original has 2 rows of width 2. Its transpose has 2 rows of width 2. No entry '
                'is discarded.',
                'Read column 1 from top to bottom. Write [2, 4] from left to right as output row '
                '1.',
                'Track one number. Original row 2, column 1 contains 4. It moves to row 1, column '
                '2.',
                'Use each remaining column as one new row. They give [[3, 5]].',
                'Find the highlighted entry in the output at row 1, column 2. It came from row 2, '
                'column 1 of the input.'],
      'answer': 'The transpose is [[2, 4], [3, 5]]. Each output column corresponds to one row.',
      'check': 'Both tables contain 4 entries. Reading the new columns in order reconstructs [[2, '
               '3], [4, 5]].'},
 14: {'title': 'Machine load',
      'question': 'Rows are time slots. Columns are machines. Show one row per machine. Transpose '
                  '[[2, 3, 4], [5, 6, 7], [8, 9, 10]].',
      'notation': r"(A^\top)_{j,i}=A_{i,j}",
      'substitution': r"[(2,3,4),(5,6,7),(8,9,10)]^\top=[(2,5,8),(3,6,9),(4,7,10)]",
      'reading': 'Exchange the two axes of a 3 by 3 table.',
      'steps': ['The original has 3 rows of width 3. Its transpose has 3 rows of width 3. No entry '
                'is discarded.',
                'Read column 1 from top to bottom. Write [2, 5, 8] from left to right as output '
                'row 1.',
                'Track one number. Original row 3, column 1 contains 8. It moves to row 1, column '
                '3.',
                'Use each remaining column as one new row. They give [[3, 6, 9], [4, 7, 10]].',
                'Find the highlighted entry in the output at row 1, column 3. It came from row 3, '
                'column 1 of the input.'],
      'answer': 'The transpose is [[2, 5, 8], [3, 6, 9], [4, 7, 10]]. Each output column '
                'corresponds to one time slot.',
      'check': 'Both tables contain 9 entries. Reading the new columns in order reconstructs [[2, '
               '3, 4], [5, 6, 7], [8, 9, 10]].'},
 15: {'title': 'Key table',
      'question': 'Rows are source positions. Columns are key features. Put each key in a column '
                  'for a query product. Transpose [[2, 3, 4], [5, 6, 7]].',
      'notation': r"(A^\top)_{j,i}=A_{i,j}",
      'substitution': r"[(2,3,4),(5,6,7)]^\top=[(2,5),(3,6),(4,7)]",
      'reading': 'Exchange the two axes of a 2 by 3 table.',
      'steps': ['The original has 2 rows of width 3. Its transpose has 3 rows of width 2. No entry '
                'is discarded.',
                'Read column 1 from top to bottom. Write [2, 5] from left to right as output row '
                '1.',
                'Track one number. Original row 2, column 1 contains 5. It moves to row 1, column '
                '2.',
                'Use each remaining column as one new row. They give [[3, 6], [4, 7]].',
                'Find the highlighted entry in the output at row 1, column 2. It came from row 2, '
                'column 1 of the input.'],
      'answer': 'The transpose is [[2, 5], [3, 6], [4, 7]]. Each output column corresponds to one '
                'position.',
      'check': 'Both tables contain 6 entries. Reading the new columns in order reconstructs [[2, '
               '3, 4], [5, 6, 7]].'}}
