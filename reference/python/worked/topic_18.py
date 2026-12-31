"""18   Matrix notation

General notation
We say “A is the m by n matrix with entries a sub i j.”

This example
We say “A is a 2 by 3 matrix. The entry in row 2, column 1 equals 3.”

Goodfellow, Bengio & Courville, Deep Learning, §2.1
"""

SOURCE = "https://www.deeplearningbook.org/contents/linear_algebra.html"

CARD_NOTATION = (
    r"A=[a_{ij}]_{m\times n}",
    r"A\in\mathbb{R}^{2\times3},\quad A_{2,1}=3",
)


# %% 18.01  First slot
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{2\times 2},\quad A_{1,1}=1
# We say “Matrix A has shape 2 by 2. The entry at row 1, column 1 equals 1.”
def example_01():
    """Read position [1, 1] in [[1, 2], [3, 4]]."""
    data = [[1, 2], [3, 4]]
    result = data[0][0]
    return result


# %% 18.02  Second column
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{2\times 2},\quad A_{1,2}=3
# We say “Matrix A has shape 2 by 2. The entry at row 1, column 2 equals 3.”
def example_02():
    """Read position [1, 2] in [[2, 3], [4, 5]]."""
    data = [[2, 3], [4, 5]]
    result = data[0][1]
    return result


# %% 18.03  Second row
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{2\times 2},\quad A_{2,1}=5
# We say “Matrix A has shape 2 by 2. The entry at row 2, column 1 equals 5.”
def example_03():
    """Read position [2, 1] in [[3, 4], [5, 6]]."""
    data = [[3, 4], [5, 6]]
    result = data[1][0]
    return result


# %% 18.04  Two changing axes
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{2\times 2},\quad A_{2,2}=7
# We say “Matrix A has shape 2 by 2. The entry at row 2, column 2 equals 7.”
def example_04():
    """Read position [2, 2] in [[4, 5], [6, 7]]."""
    data = [[4, 5], [6, 7]]
    result = data[1][1]
    return result


# %% 18.05  Last column
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{2\times 3},\quad A_{2,3}=10
# We say “Matrix A has shape 2 by 3. The entry at row 2, column 3 equals 10.”
def example_05():
    """Read position [2, 3] in [[5, 6, 7], [8, 9, 10]]."""
    data = [[5, 6, 7], [8, 9, 10]]
    result = data[1][2]
    return result


# %% 18.06  One row
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{1\times 3},\quad A_{1,3}=8
# We say “Matrix A has shape 1 by 3. The entry at row 1, column 3 equals 8.”
def example_06():
    """Read position [1, 3] in [[6, 7, 8]]."""
    data = [[6, 7, 8]]
    result = data[0][2]
    return result


# %% 18.07  Third row
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{3\times 2},\quad A_{3,2}=12
# We say “Matrix A has shape 3 by 2. The entry at row 3, column 2 equals 12.”
def example_07():
    """Read position [3, 2] in [[7, 8], [9, 10], [11, 12]]."""
    data = [[7, 8], [9, 10], [11, 12]]
    result = data[2][1]
    return result


# %% 18.08  Lower right corner
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{3\times 3},\quad A_{3,3}=16
# We say “Matrix A has shape 3 by 3. The entry at row 3, column 3 equals 16.”
def example_08():
    """Read position [3, 3] in [[8, 9, 10], [11, 12, 13], [14, 15, 16]]."""
    data = [[8, 9, 10], [11, 12, 13], [14, 15, 16]]
    result = data[2][2]
    return result


# %% 18.09  One cell per table
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{1\times 1},\quad A_{1,1}=9
# We say “Matrix A has shape 1 by 1. The entry at row 1, column 1 equals 9.”
def example_09():
    """Read position [1, 1] in [[9]]."""
    data = [[9]]
    result = data[0][0]
    return result


# %% 18.10  One column
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{3\times 1},\quad A_{3,1}=12
# We say “Matrix A has shape 3 by 1. The entry at row 3, column 1 equals 12.”
def example_10():
    """Read position [3, 1] in [[10], [11], [12]]."""
    data = [[10], [11], [12]]
    result = data[2][0]
    return result


# %% 18.11  Freight ledger
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{2\times 2},\quad A_{2,1}=13
# We say “Matrix A has shape 2 by 2. The entry at row 2, column 1 equals 13.”
def example_11():
    """Axis order is route, truck. Read position [2, 1] in [[11, 12], [13, 14]]."""
    data = [[11, 12], [13, 14]]
    result = data[1][0]
    return result


# %% 18.12  Keyboard map
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{2\times 3},\quad A_{1,3}=14
# We say “Matrix A has shape 2 by 3. The entry at row 1, column 3 equals 14.”
def example_12():
    """Axis order is row, key. Read position [1, 3] in [[12, 13, 14], [15, 16, 17]]."""
    data = [[12, 13, 14], [15, 16, 17]]
    result = data[0][2]
    return result


# %% 18.13  Camera grid
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{3\times 2},\quad A_{3,2}=18
# We say “Matrix A has shape 3 by 2. The entry at row 3, column 2 equals 18.”
def example_13():
    """Axis order is row, column. Read position [3, 2] in [[13, 14], [15, 16], [17, 18]]."""
    data = [[13, 14], [15, 16], [17, 18]]
    result = data[2][1]
    return result


# %% 18.14  Class records
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{2\times 3},\quad A_{2,3}=19
# We say “Matrix A has shape 2 by 3. The entry at row 2, column 3 equals 19.”
def example_14():
    """Axis order is student, assessment. Read position [2, 3] in [[14, 15, 16], [17, 18, 19]]."""
    data = [[14, 15, 16], [17, 18, 19]]
    result = data[1][2]
    return result


# %% 18.15  Rack inventory
# General notation  A\in\mathbb{R}^{m\times n},\quad A_{r,c}
# We say “A is a real matrix with m rows and n columns. A sub r comma c is the entry in row
# r, column c.”
# This example      A\in\mathbb{R}^{3\times 2},\quad A_{3,1}=19
# We say “Matrix A has shape 3 by 2. The entry at row 3, column 1 equals 19.”
def example_15():
    """Axis order is rack, shelf. Read position [3, 1] in [[15, 16], [17, 18], [19, 20]]."""
    data = [[15, 16], [17, 18], [19, 20]]
    result = data[2][0]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'First slot',
     'question': 'Read position [1, 1] in [[1, 2], [3, 4]].',
     'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
     'substitution': r"A\in\mathbb{R}^{2\times 2},\quad A_{1,1}=1",
     'reading': 'Read row 1, column 1. The positions start at one.',
     'steps': ['The selected table has 2 rows and 2 columns. Read the outer list as a list of '
               'rows.',
               'Select row 1. Subtract one to obtain Python index 0. That row holds [1, 2].',
               'Select column 1 inside that row. Its Python index is 0. The chosen number is 1.',
               'The full lookup is data[0][0]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 1 from the top and column 1 from the left. Their crossing is the '
               'highlighted cell. Reading the coordinates in reverse can select a different entry '
               'or leave the table.'],
     'answer': 'The requested reading is 1.',
     'check': 'Read down column 1 instead. The column is [1, 3]. Its entry at position 1 is 1.'},
 2: {'title': 'Second column',
     'question': 'Read position [1, 2] in [[2, 3], [4, 5]].',
     'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
     'substitution': r"A\in\mathbb{R}^{2\times 2},\quad A_{1,2}=3",
     'reading': 'Read row 1, column 2. The positions start at one.',
     'steps': ['The selected table has 2 rows and 2 columns. Read the outer list as a list of '
               'rows.',
               'Select row 1. Subtract one to obtain Python index 0. That row holds [2, 3].',
               'Select column 2 inside that row. Its Python index is 1. The chosen number is 3.',
               'The full lookup is data[0][1]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 1 from the top and column 2 from the left. Their crossing is the '
               'highlighted cell. Reading the coordinates in reverse can select a different entry '
               'or leave the table.'],
     'answer': 'The requested reading is 3.',
     'check': 'Read down column 2 instead. The column is [3, 5]. Its entry at position 1 is 3.'},
 3: {'title': 'Second row',
     'question': 'Read position [2, 1] in [[3, 4], [5, 6]].',
     'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
     'substitution': r"A\in\mathbb{R}^{2\times 2},\quad A_{2,1}=5",
     'reading': 'Read row 2, column 1. The positions start at one.',
     'steps': ['The selected table has 2 rows and 2 columns. Read the outer list as a list of '
               'rows.',
               'Select row 2. Subtract one to obtain Python index 1. That row holds [5, 6].',
               'Select column 1 inside that row. Its Python index is 0. The chosen number is 5.',
               'The full lookup is data[1][0]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 2 from the top and column 1 from the left. Their crossing is the '
               'highlighted cell. Reading the coordinates in reverse can select a different entry '
               'or leave the table.'],
     'answer': 'The requested reading is 5.',
     'check': 'Read down column 1 instead. The column is [3, 5]. Its entry at position 2 is 5.'},
 4: {'title': 'Two changing axes',
     'question': 'Read position [2, 2] in [[4, 5], [6, 7]].',
     'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
     'substitution': r"A\in\mathbb{R}^{2\times 2},\quad A_{2,2}=7",
     'reading': 'Read row 2, column 2. The positions start at one.',
     'steps': ['The selected table has 2 rows and 2 columns. Read the outer list as a list of '
               'rows.',
               'Select row 2. Subtract one to obtain Python index 1. That row holds [6, 7].',
               'Select column 2 inside that row. Its Python index is 1. The chosen number is 7.',
               'The full lookup is data[1][1]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 2 from the top and column 2 from the left. Their crossing is the '
               'highlighted cell. Reading the coordinates in reverse can select a different entry '
               'or leave the table.'],
     'answer': 'The requested reading is 7.',
     'check': 'Read down column 2 instead. The column is [5, 7]. Its entry at position 2 is 7.'},
 5: {'title': 'Last column',
     'question': 'Read position [2, 3] in [[5, 6, 7], [8, 9, 10]].',
     'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
     'substitution': r"A\in\mathbb{R}^{2\times 3},\quad A_{2,3}=10",
     'reading': 'Read row 2, column 3. The positions start at one.',
     'steps': ['The selected table has 2 rows and 3 columns. Read the outer list as a list of '
               'rows.',
               'Select row 2. Subtract one to obtain Python index 1. That row holds [8, 9, 10].',
               'Select column 3 inside that row. Its Python index is 2. The chosen number is 10.',
               'The full lookup is data[1][2]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 2 from the top and column 3 from the left. Their crossing is the '
               'highlighted cell. Reading the coordinates in reverse can select a different entry '
               'or leave the table.'],
     'answer': 'The requested reading is 10.',
     'check': 'Read down column 3 instead. The column is [7, 10]. Its entry at position 2 is 10.'},
 6: {'title': 'One row',
     'question': 'Read position [1, 3] in [[6, 7, 8]].',
     'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
     'substitution': r"A\in\mathbb{R}^{1\times 3},\quad A_{1,3}=8",
     'reading': 'Read row 1, column 3. The positions start at one.',
     'steps': ['The selected table has one row and 3 columns. Read the outer list as a list of '
               'rows.',
               'Select row 1. Subtract one to obtain Python index 0. That row holds [6, 7, 8].',
               'Select column 3 inside that row. Its Python index is 2. The chosen number is 8.',
               'The full lookup is data[0][2]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 1 from the top and column 3 from the left. Their crossing is the '
               'highlighted cell. Reading the coordinates in reverse can select a different entry '
               'or leave the table.'],
     'answer': 'The requested reading is 8.',
     'check': 'Read down column 3 instead. The column is [8]. Its entry at position 1 is 8.'},
 7: {'title': 'Third row',
     'question': 'Read position [3, 2] in [[7, 8], [9, 10], [11, 12]].',
     'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
     'substitution': r"A\in\mathbb{R}^{3\times 2},\quad A_{3,2}=12",
     'reading': 'Read row 3, column 2. The positions start at one.',
     'steps': ['The selected table has 3 rows and 2 columns. Read the outer list as a list of '
               'rows.',
               'Select row 3. Subtract one to obtain Python index 2. That row holds [11, 12].',
               'Select column 2 inside that row. Its Python index is 1. The chosen number is 12.',
               'The full lookup is data[2][1]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 3 from the top and column 2 from the left. Their crossing is the '
               'highlighted cell. Reading the coordinates in reverse can select a different entry '
               'or leave the table.'],
     'answer': 'The requested reading is 12.',
     'check': 'Read down column 2 instead. The column is [8, 10, 12]. Its entry at position 3 is '
              '12.'},
 8: {'title': 'Lower right corner',
     'question': 'Read position [3, 3] in [[8, 9, 10], [11, 12, 13], [14, 15, 16]].',
     'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
     'substitution': r"A\in\mathbb{R}^{3\times 3},\quad A_{3,3}=16",
     'reading': 'Read row 3, column 3. The positions start at one.',
     'steps': ['The selected table has 3 rows and 3 columns. Read the outer list as a list of '
               'rows.',
               'Select row 3. Subtract one to obtain Python index 2. That row holds [14, 15, 16].',
               'Select column 3 inside that row. Its Python index is 2. The chosen number is 16.',
               'The full lookup is data[2][2]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 3 from the top and column 3 from the left. Their crossing is the '
               'highlighted cell. Reading the coordinates in reverse can select a different entry '
               'or leave the table.'],
     'answer': 'The requested reading is 16.',
     'check': 'Read down column 3 instead. The column is [10, 13, 16]. Its entry at position 3 is '
              '16.'},
 9: {'title': 'One cell per table',
     'question': 'Read position [1, 1] in [[9]].',
     'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
     'substitution': r"A\in\mathbb{R}^{1\times 1},\quad A_{1,1}=9",
     'reading': 'Read row 1, column 1. The positions start at one.',
     'steps': ['The selected table has one row and one column. Read the outer list as a list of '
               'rows.',
               'Select row 1. Subtract one to obtain Python index 0. That row holds [9].',
               'Select column 1 inside that row. Its Python index is 0. The chosen number is 9.',
               'The full lookup is data[0][0]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 1 from the top and column 1 from the left. Their crossing is the '
               'highlighted cell. Reading the coordinates in reverse can select a different entry '
               'or leave the table.'],
     'answer': 'The requested reading is 9.',
     'check': 'Read down column 1 instead. The column is [9]. Its entry at position 1 is 9.'},
 10: {'title': 'One column',
      'question': 'Read position [3, 1] in [[10], [11], [12]].',
      'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
      'substitution': r"A\in\mathbb{R}^{3\times 1},\quad A_{3,1}=12",
      'reading': 'Read row 3, column 1. The positions start at one.',
      'steps': ['The selected table has 3 rows and one column. Read the outer list as a list of '
                'rows.',
                'Select row 3. Subtract one to obtain Python index 2. That row holds [12].',
                'Select column 1 inside that row. Its Python index is 0. The chosen number is 12.',
                'The full lookup is data[2][0]. Every pair of brackets consumes one axis. The '
                'result is a scalar.',
                'Find row 3 from the top and column 1 from the left. Their crossing is the '
                'highlighted cell. Reading the coordinates in reverse can select a different entry '
                'or leave the table.'],
      'answer': 'The requested reading is 12.',
      'check': 'Read down column 1 instead. The column is [10, 11, 12]. Its entry at position 3 is '
               '12.'},
 11: {'title': 'Freight ledger',
      'question': 'Axis order is route, truck. Read position [2, 1] in [[11, 12], [13, 14]].',
      'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
      'substitution': r"A\in\mathbb{R}^{2\times 2},\quad A_{2,1}=13",
      'reading': 'Read row 2, column 1. The positions start at one.',
      'steps': ['The selected table has 2 rows and 2 columns. Read the outer list as a list of '
                'rows.',
                'Select row 2. Subtract one to obtain Python index 1. That row holds [13, 14].',
                'Select column 1 inside that row. Its Python index is 0. The chosen number is 13.',
                'The full lookup is data[1][0]. Every pair of brackets consumes one axis. The '
                'result is a scalar.',
                'Find row 2 from the top and column 1 from the left. Their crossing is the '
                'highlighted cell. Reading the coordinates in reverse can select a different entry '
                'or leave the table.'],
      'answer': 'The requested reading is 13 crates.',
      'check': 'Read down column 1 instead. The column is [11, 13]. Its entry at position 2 is '
               '13.'},
 12: {'title': 'Keyboard map',
      'question': 'Axis order is row, key. Read position [1, 3] in [[12, 13, 14], [15, 16, 17]].',
      'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
      'substitution': r"A\in\mathbb{R}^{2\times 3},\quad A_{1,3}=14",
      'reading': 'Read row 1, column 3. The positions start at one.',
      'steps': ['The selected table has 2 rows and 3 columns. Read the outer list as a list of '
                'rows.',
                'Select row 1. Subtract one to obtain Python index 0. That row holds [12, 13, 14].',
                'Select column 3 inside that row. Its Python index is 2. The chosen number is 14.',
                'The full lookup is data[0][2]. Every pair of brackets consumes one axis. The '
                'result is a scalar.',
                'Find row 1 from the top and column 3 from the left. Their crossing is the '
                'highlighted cell. Reading the coordinates in reverse can select a different entry '
                'or leave the table.'],
      'answer': 'The requested reading is 14 scan code units.',
      'check': 'Read down column 3 instead. The column is [14, 17]. Its entry at position 1 is '
               '14.'},
 13: {'title': 'Camera grid',
      'question': 'Axis order is row, column. Read position [3, 2] in [[13, 14], [15, 16], [17, '
                  '18]].',
      'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
      'substitution': r"A\in\mathbb{R}^{3\times 2},\quad A_{3,2}=18",
      'reading': 'Read row 3, column 2. The positions start at one.',
      'steps': ['The selected table has 3 rows and 2 columns. Read the outer list as a list of '
                'rows.',
                'Select row 3. Subtract one to obtain Python index 2. That row holds [17, 18].',
                'Select column 2 inside that row. Its Python index is 1. The chosen number is 18.',
                'The full lookup is data[2][1]. Every pair of brackets consumes one axis. The '
                'result is a scalar.',
                'Find row 3 from the top and column 2 from the left. Their crossing is the '
                'highlighted cell. Reading the coordinates in reverse can select a different entry '
                'or leave the table.'],
      'answer': 'The requested reading is 18 light units.',
      'check': 'Read down column 2 instead. The column is [14, 16, 18]. Its entry at position 3 is '
               '18.'},
 14: {'title': 'Class records',
      'question': 'Axis order is student, assessment. Read position [2, 3] in [[14, 15, 16], [17, '
                  '18, 19]].',
      'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
      'substitution': r"A\in\mathbb{R}^{2\times 3},\quad A_{2,3}=19",
      'reading': 'Read row 2, column 3. The positions start at one.',
      'steps': ['The selected table has 2 rows and 3 columns. Read the outer list as a list of '
                'rows.',
                'Select row 2. Subtract one to obtain Python index 1. That row holds [17, 18, 19].',
                'Select column 3 inside that row. Its Python index is 2. The chosen number is 19.',
                'The full lookup is data[1][2]. Every pair of brackets consumes one axis. The '
                'result is a scalar.',
                'Find row 2 from the top and column 3 from the left. Their crossing is the '
                'highlighted cell. Reading the coordinates in reverse can select a different entry '
                'or leave the table.'],
      'answer': 'The requested reading is 19 points.',
      'check': 'Read down column 3 instead. The column is [16, 19]. Its entry at position 2 is '
               '19.'},
 15: {'title': 'Rack inventory',
      'question': 'Axis order is rack, shelf. Read position [3, 1] in [[15, 16], [17, 18], [19, '
                  '20]].',
      'notation': r"A\in\mathbb{R}^{m\times n},\quad A_{r,c}",
      'substitution': r"A\in\mathbb{R}^{3\times 2},\quad A_{3,1}=19",
      'reading': 'Read row 3, column 1. The positions start at one.',
      'steps': ['The selected table has 3 rows and 2 columns. Read the outer list as a list of '
                'rows.',
                'Select row 3. Subtract one to obtain Python index 2. That row holds [19, 20].',
                'Select column 1 inside that row. Its Python index is 0. The chosen number is 19.',
                'The full lookup is data[2][0]. Every pair of brackets consumes one axis. The '
                'result is a scalar.',
                'Find row 3 from the top and column 1 from the left. Their crossing is the '
                'highlighted cell. Reading the coordinates in reverse can select a different entry '
                'or leave the table.'],
      'answer': 'The requested reading is 19 drives.',
      'check': 'Read down column 1 instead. The column is [15, 17, 19]. Its entry at position 3 is '
               '19.'}}
