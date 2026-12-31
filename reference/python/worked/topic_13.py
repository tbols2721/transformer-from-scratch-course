"""13   Tensor axes

General notation
We say “X is a real tensor of shape B by T by D.”

This example
We say “X has shape 2 by 2 by 2. X sub 2 comma 1 comma 2 equals 2.”

Goodfellow, Bengio & Courville, Deep Learning, §2.1
"""

SOURCE = "https://www.deeplearningbook.org/contents/linear_algebra.html"

CARD_NOTATION = (
    r"X\in\mathbb{R}^{B\times T\times D}",
    r"X\in\mathbb{R}^{2\times2\times2},\quad X_{2,1,2}=2",
)


# %% 13.01  First slot
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 2\times 2},\quad X_{1,1,1}=1
# We say “Tensor X has shape 2 by 2 by 2. The entry at batch 1, row 1, column 1 equals 1.”
def example_01():
    """Read position [1, 1, 1] in [[[1, 2], [3, 4]], [[11, 12], [13, 14]]]."""
    data = [[[1, 2], [3, 4]],
            [[11, 12], [13, 14]]]
    result = data[0][0][0]
    return result


# %% 13.02  Second column
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 2\times 2},\quad X_{1,1,2}=3
# We say “Tensor X has shape 2 by 2 by 2. The entry at batch 1, row 1, column 2 equals 3.”
def example_02():
    """Read position [1, 1, 2] in [[[2, 3], [4, 5]], [[12, 13], [14, 15]]]."""
    data = [[[2, 3], [4, 5]],
            [[12, 13], [14, 15]]]
    result = data[0][0][1]
    return result


# %% 13.03  Second row
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 2\times 2},\quad X_{1,2,1}=5
# We say “Tensor X has shape 2 by 2 by 2. The entry at batch 1, row 2, column 1 equals 5.”
def example_03():
    """Read position [1, 2, 1] in [[[3, 4], [5, 6]], [[13, 14], [15, 16]]]."""
    data = [[[3, 4], [5, 6]],
            [[13, 14], [15, 16]]]
    result = data[0][1][0]
    return result


# %% 13.04  Two changing axes
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 2\times 2},\quad X_{2,2,2}=17
# We say “Tensor X has shape 2 by 2 by 2. The entry at batch 2, row 2, column 2 equals 17.”
def example_04():
    """Read position [2, 2, 2] in [[[4, 5], [6, 7]], [[14, 15], [16, 17]]]."""
    data = [[[4, 5], [6, 7]],
            [[14, 15], [16, 17]]]
    result = data[1][1][1]
    return result


# %% 13.05  Last column
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 2\times 3},\quad X_{1,2,3}=10
# We say “Tensor X has shape 2 by 2 by 3. The entry at batch 1, row 2, column 3 equals 10.”
def example_05():
    """Read position [1, 2, 3] in [[[5, 6, 7], [8, 9, 10]], [[15, 16, 17], [18, 19, 20]]]."""
    data = [[[5, 6, 7], [8, 9, 10]],
            [[15, 16, 17], [18, 19, 20]]]
    result = data[0][1][2]
    return result


# %% 13.06  One row
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 1\times 3},\quad X_{2,1,3}=18
# We say “Tensor X has shape 2 by 1 by 3. The entry at batch 2, row 1, column 3 equals 18.”
def example_06():
    """Read position [2, 1, 3] in [[[6, 7, 8]], [[16, 17, 18]]]."""
    data = [[[6, 7, 8]],
            [[16, 17, 18]]]
    result = data[1][0][2]
    return result


# %% 13.07  Third row
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 3\times 2},\quad X_{2,3,2}=22
# We say “Tensor X has shape 2 by 3 by 2. The entry at batch 2, row 3, column 2 equals 22.”
def example_07():
    """Read position [2, 3, 2] in [[[7, 8], [9, 10], [11, 12]], [[17, 18], [19, 20], [21, 22]]]."""
    data = [[[7, 8], [9, 10], [11, 12]],
            [[17, 18], [19, 20], [21, 22]]]
    result = data[1][2][1]
    return result


# %% 13.08  Lower right corner
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 3\times 3},\quad X_{1,3,3}=16
# We say “Tensor X has shape 2 by 3 by 3. The entry at batch 1, row 3, column 3 equals 16.”
def example_08():
    """Read position [1, 3, 3] in [[[8, 9, 10], [11, 12, 13], [14, 15, 16]], [[18, 19, 20], [21, 22, 23], [24, 25, 26]]]."""
    data = [[[8, 9, 10], [11, 12, 13], [14, 15, 16]],
            [[18, 19, 20], [21, 22, 23], [24, 25, 26]]]
    result = data[0][2][2]
    return result


# %% 13.09  One cell per table
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 1\times 1},\quad X_{2,1,1}=19
# We say “Tensor X has shape 2 by 1 by 1. The entry at batch 2, row 1, column 1 equals 19.”
def example_09():
    """Read position [2, 1, 1] in [[[9]], [[19]]]."""
    data = [[[9]],
            [[19]]]
    result = data[1][0][0]
    return result


# %% 13.10  One column
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 3\times 1},\quad X_{2,3,1}=22
# We say “Tensor X has shape 2 by 3 by 1. The entry at batch 2, row 3, column 1 equals 22.”
def example_10():
    """Read position [2, 3, 1] in [[[10], [11], [12]], [[20], [21], [22]]]."""
    data = [[[10], [11], [12]],
            [[20], [21], [22]]]
    result = data[1][2][0]
    return result


# %% 13.11  Cooling log
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 2\times 2},\quad X_{2,2,1}=23
# We say “Tensor X has shape 2 by 2 by 2. The entry at batch 2, row 2, column 1 equals 23.”
def example_11():
    """Axis order is day, server, sensor. Read position [2, 2, 1] in [[[11, 12], [13, 14]], [[21, 22], [23, 24]]]."""
    data = [[[11, 12], [13, 14]],
            [[21, 22], [23, 24]]]
    result = data[1][1][0]
    return result


# %% 13.12  Warehouse ledger
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 2\times 3},\quad X_{1,1,3}=14
# We say “Tensor X has shape 2 by 2 by 3. The entry at batch 1, row 1, column 3 equals 14.”
def example_12():
    """Axis order is site, shelf, bin. Read position [1, 1, 3] in [[[12, 13, 14], [15, 16, 17]], [[22, 23, 24], [25, 26, 27]]]."""
    data = [[[12, 13, 14], [15, 16, 17]],
            [[22, 23, 24], [25, 26, 27]]]
    result = data[0][0][2]
    return result


# %% 13.13  Image sample
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 3\times 2},\quad X_{1,3,2}=18
# We say “Tensor X has shape 2 by 3 by 2. The entry at batch 1, row 3, column 2 equals 18.”
def example_13():
    """Axis order is frame, row, column. Read position [1, 3, 2] in [[[13, 14], [15, 16], [17, 18]], [[23, 24], [25, 26], [27, 28]]]."""
    data = [[[13, 14], [15, 16], [17, 18]],
            [[23, 24], [25, 26], [27, 28]]]
    result = data[0][2][1]
    return result


# %% 13.14  Model input
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 2\times 3},\quad X_{2,2,3}=29
# We say “Tensor X has shape 2 by 2 by 3. The entry at batch 2, row 2, column 3 equals 29.”
def example_14():
    """Axis order is sequence, position, feature. Read position [2, 2, 3] in [[[14, 15, 16], [17, 18, 19]], [[24, 25, 26], [27, 28, 29]]]."""
    data = [[[14, 15, 16], [17, 18, 19]],
            [[24, 25, 26], [27, 28, 29]]]
    result = data[1][1][2]
    return result


# %% 13.15  Test results
# General notation  X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}
# We say “X is a real tensor of shape B by T by D. Read X sub b comma t comma c as batch b,
# position t, feature c.”
# This example      X\in\mathbb{R}^{2\times 3\times 2},\quad X_{1,3,1}=19
# We say “Tensor X has shape 2 by 3 by 2. The entry at batch 1, row 3, column 1 equals 19.”
def example_15():
    """Axis order is batch, machine, run. Read position [1, 3, 1] in [[[15, 16], [17, 18], [19, 20]], [[25, 26], [27, 28], [29, 30]]]."""
    data = [[[15, 16], [17, 18], [19, 20]],
            [[25, 26], [27, 28], [29, 30]]]
    result = data[0][2][0]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'First slot',
     'question': 'Read position [1, 1, 1] in [[[1, 2], [3, 4]], [[11, 12], [13, 14]]].',
     'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
     'substitution': r"X\in\mathbb{R}^{2\times 2\times 2},\quad X_{1,1,1}=1",
     'reading': 'Read table 1, row 1, column 1. The positions start at one.',
     'steps': ['The selected table has 2 rows and 2 columns. Select table 1 with index 0. This '
               'leaves [[1, 2], [3, 4]].',
               'Select row 1. Subtract one to obtain Python index 0. That row holds [1, 2].',
               'Select column 1 inside that row. Its Python index is 0. The chosen number is 1.',
               'The full lookup is data[0][0][0]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 1 from the top and column 1 from the left. Their crossing is the '
               'highlighted cell. The displayed slice fixes the first axis.'],
     'answer': 'The requested reading is 1.',
     'check': 'Read down column 1 instead. The column is [1, 3]. Its entry at position 1 is 1.'},
 2: {'title': 'Second column',
     'question': 'Read position [1, 1, 2] in [[[2, 3], [4, 5]], [[12, 13], [14, 15]]].',
     'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
     'substitution': r"X\in\mathbb{R}^{2\times 2\times 2},\quad X_{1,1,2}=3",
     'reading': 'Read table 1, row 1, column 2. The positions start at one.',
     'steps': ['The selected table has 2 rows and 2 columns. Select table 1 with index 0. This '
               'leaves [[2, 3], [4, 5]].',
               'Select row 1. Subtract one to obtain Python index 0. That row holds [2, 3].',
               'Select column 2 inside that row. Its Python index is 1. The chosen number is 3.',
               'The full lookup is data[0][0][1]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 1 from the top and column 2 from the left. Their crossing is the '
               'highlighted cell. The displayed slice fixes the first axis.'],
     'answer': 'The requested reading is 3.',
     'check': 'Read down column 2 instead. The column is [3, 5]. Its entry at position 1 is 3.'},
 3: {'title': 'Second row',
     'question': 'Read position [1, 2, 1] in [[[3, 4], [5, 6]], [[13, 14], [15, 16]]].',
     'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
     'substitution': r"X\in\mathbb{R}^{2\times 2\times 2},\quad X_{1,2,1}=5",
     'reading': 'Read table 1, row 2, column 1. The positions start at one.',
     'steps': ['The selected table has 2 rows and 2 columns. Select table 1 with index 0. This '
               'leaves [[3, 4], [5, 6]].',
               'Select row 2. Subtract one to obtain Python index 1. That row holds [5, 6].',
               'Select column 1 inside that row. Its Python index is 0. The chosen number is 5.',
               'The full lookup is data[0][1][0]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 2 from the top and column 1 from the left. Their crossing is the '
               'highlighted cell. The displayed slice fixes the first axis.'],
     'answer': 'The requested reading is 5.',
     'check': 'Read down column 1 instead. The column is [3, 5]. Its entry at position 2 is 5.'},
 4: {'title': 'Two changing axes',
     'question': 'Read position [2, 2, 2] in [[[4, 5], [6, 7]], [[14, 15], [16, 17]]].',
     'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
     'substitution': r"X\in\mathbb{R}^{2\times 2\times 2},\quad X_{2,2,2}=17",
     'reading': 'Read table 2, row 2, column 2. The positions start at one.',
     'steps': ['The selected table has 2 rows and 2 columns. Select table 2 with index 1. This '
               'leaves [[14, 15], [16, 17]].',
               'Select row 2. Subtract one to obtain Python index 1. That row holds [16, 17].',
               'Select column 2 inside that row. Its Python index is 1. The chosen number is 17.',
               'The full lookup is data[1][1][1]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 2 from the top and column 2 from the left. Their crossing is the '
               'highlighted cell. The displayed slice fixes the first axis.'],
     'answer': 'The requested reading is 17.',
     'check': 'Read down column 2 instead. The column is [15, 17]. Its entry at position 2 is 17.'},
 5: {'title': 'Last column',
     'question': 'Read position [1, 2, 3] in [[[5, 6, 7], [8, 9, 10]], [[15, 16, 17], [18, 19, '
                 '20]]].',
     'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
     'substitution': r"X\in\mathbb{R}^{2\times 2\times 3},\quad X_{1,2,3}=10",
     'reading': 'Read table 1, row 2, column 3. The positions start at one.',
     'steps': ['The selected table has 2 rows and 3 columns. Select table 1 with index 0. This '
               'leaves [[5, 6, 7], [8, 9, 10]].',
               'Select row 2. Subtract one to obtain Python index 1. That row holds [8, 9, 10].',
               'Select column 3 inside that row. Its Python index is 2. The chosen number is 10.',
               'The full lookup is data[0][1][2]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 2 from the top and column 3 from the left. Their crossing is the '
               'highlighted cell. The displayed slice fixes the first axis.'],
     'answer': 'The requested reading is 10.',
     'check': 'Read down column 3 instead. The column is [7, 10]. Its entry at position 2 is 10.'},
 6: {'title': 'One row',
     'question': 'Read position [2, 1, 3] in [[[6, 7, 8]], [[16, 17, 18]]].',
     'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
     'substitution': r"X\in\mathbb{R}^{2\times 1\times 3},\quad X_{2,1,3}=18",
     'reading': 'Read table 2, row 1, column 3. The positions start at one.',
     'steps': ['The selected table has one row and 3 columns. Select table 2 with index 1. This '
               'leaves [[16, 17, 18]].',
               'Select row 1. Subtract one to obtain Python index 0. That row holds [16, 17, 18].',
               'Select column 3 inside that row. Its Python index is 2. The chosen number is 18.',
               'The full lookup is data[1][0][2]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 1 from the top and column 3 from the left. Their crossing is the '
               'highlighted cell. The displayed slice fixes the first axis.'],
     'answer': 'The requested reading is 18.',
     'check': 'Read down column 3 instead. The column is [18]. Its entry at position 1 is 18.'},
 7: {'title': 'Third row',
     'question': 'Read position [2, 3, 2] in [[[7, 8], [9, 10], [11, 12]], [[17, 18], [19, 20], '
                 '[21, 22]]].',
     'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
     'substitution': r"X\in\mathbb{R}^{2\times 3\times 2},\quad X_{2,3,2}=22",
     'reading': 'Read table 2, row 3, column 2. The positions start at one.',
     'steps': ['The selected table has 3 rows and 2 columns. Select table 2 with index 1. This '
               'leaves [[17, 18], [19, 20], [21, 22]].',
               'Select row 3. Subtract one to obtain Python index 2. That row holds [21, 22].',
               'Select column 2 inside that row. Its Python index is 1. The chosen number is 22.',
               'The full lookup is data[1][2][1]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 3 from the top and column 2 from the left. Their crossing is the '
               'highlighted cell. The displayed slice fixes the first axis.'],
     'answer': 'The requested reading is 22.',
     'check': 'Read down column 2 instead. The column is [18, 20, 22]. Its entry at position 3 is '
              '22.'},
 8: {'title': 'Lower right corner',
     'question': 'Read position [1, 3, 3] in [[[8, 9, 10], [11, 12, 13], [14, 15, 16]], [[18, 19, '
                 '20], [21, 22, 23], [24, 25, 26]]].',
     'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
     'substitution': r"X\in\mathbb{R}^{2\times 3\times 3},\quad X_{1,3,3}=16",
     'reading': 'Read table 1, row 3, column 3. The positions start at one.',
     'steps': ['The selected table has 3 rows and 3 columns. Select table 1 with index 0. This '
               'leaves [[8, 9, 10], [11, 12, 13], [14, 15, 16]].',
               'Select row 3. Subtract one to obtain Python index 2. That row holds [14, 15, 16].',
               'Select column 3 inside that row. Its Python index is 2. The chosen number is 16.',
               'The full lookup is data[0][2][2]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 3 from the top and column 3 from the left. Their crossing is the '
               'highlighted cell. The displayed slice fixes the first axis.'],
     'answer': 'The requested reading is 16.',
     'check': 'Read down column 3 instead. The column is [10, 13, 16]. Its entry at position 3 is '
              '16.'},
 9: {'title': 'One cell per table',
     'question': 'Read position [2, 1, 1] in [[[9]], [[19]]].',
     'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
     'substitution': r"X\in\mathbb{R}^{2\times 1\times 1},\quad X_{2,1,1}=19",
     'reading': 'Read table 2, row 1, column 1. The positions start at one.',
     'steps': ['The selected table has one row and one column. Select table 2 with index 1. This '
               'leaves [[19]].',
               'Select row 1. Subtract one to obtain Python index 0. That row holds [19].',
               'Select column 1 inside that row. Its Python index is 0. The chosen number is 19.',
               'The full lookup is data[1][0][0]. Every pair of brackets consumes one axis. The '
               'result is a scalar.',
               'Find row 1 from the top and column 1 from the left. Their crossing is the '
               'highlighted cell. The displayed slice fixes the first axis.'],
     'answer': 'The requested reading is 19.',
     'check': 'Read down column 1 instead. The column is [19]. Its entry at position 1 is 19.'},
 10: {'title': 'One column',
      'question': 'Read position [2, 3, 1] in [[[10], [11], [12]], [[20], [21], [22]]].',
      'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
      'substitution': r"X\in\mathbb{R}^{2\times 3\times 1},\quad X_{2,3,1}=22",
      'reading': 'Read table 2, row 3, column 1. The positions start at one.',
      'steps': ['The selected table has 3 rows and one column. Select table 2 with index 1. This '
                'leaves [[20], [21], [22]].',
                'Select row 3. Subtract one to obtain Python index 2. That row holds [22].',
                'Select column 1 inside that row. Its Python index is 0. The chosen number is 22.',
                'The full lookup is data[1][2][0]. Every pair of brackets consumes one axis. The '
                'result is a scalar.',
                'Find row 3 from the top and column 1 from the left. Their crossing is the '
                'highlighted cell. The displayed slice fixes the first axis.'],
      'answer': 'The requested reading is 22.',
      'check': 'Read down column 1 instead. The column is [20, 21, 22]. Its entry at position 3 is '
               '22.'},
 11: {'title': 'Cooling log',
      'question': 'Axis order is day, server, sensor. Read position [2, 2, 1] in [[[11, 12], [13, '
                  '14]], [[21, 22], [23, 24]]].',
      'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
      'substitution': r"X\in\mathbb{R}^{2\times 2\times 2},\quad X_{2,2,1}=23",
      'reading': 'Read table 2, row 2, column 1. The positions start at one.',
      'steps': ['The selected table has 2 rows and 2 columns. Select table 2 with index 1. This '
                'leaves [[21, 22], [23, 24]].',
                'Select row 2. Subtract one to obtain Python index 1. That row holds [23, 24].',
                'Select column 1 inside that row. Its Python index is 0. The chosen number is 23.',
                'The full lookup is data[1][1][0]. Every pair of brackets consumes one axis. The '
                'result is a scalar.',
                'Find row 2 from the top and column 1 from the left. Their crossing is the '
                'highlighted cell. The displayed slice fixes the first axis.'],
      'answer': 'The requested reading is 23 °C.',
      'check': 'Read down column 1 instead. The column is [21, 23]. Its entry at position 2 is '
               '23.'},
 12: {'title': 'Warehouse ledger',
      'question': 'Axis order is site, shelf, bin. Read position [1, 1, 3] in [[[12, 13, 14], [15, '
                  '16, 17]], [[22, 23, 24], [25, 26, 27]]].',
      'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
      'substitution': r"X\in\mathbb{R}^{2\times 2\times 3},\quad X_{1,1,3}=14",
      'reading': 'Read table 1, row 1, column 3. The positions start at one.',
      'steps': ['The selected table has 2 rows and 3 columns. Select table 1 with index 0. This '
                'leaves [[12, 13, 14], [15, 16, 17]].',
                'Select row 1. Subtract one to obtain Python index 0. That row holds [12, 13, 14].',
                'Select column 3 inside that row. Its Python index is 2. The chosen number is 14.',
                'The full lookup is data[0][0][2]. Every pair of brackets consumes one axis. The '
                'result is a scalar.',
                'Find row 1 from the top and column 3 from the left. Their crossing is the '
                'highlighted cell. The displayed slice fixes the first axis.'],
      'answer': 'The requested reading is 14 boxes.',
      'check': 'Read down column 3 instead. The column is [14, 17]. Its entry at position 1 is '
               '14.'},
 13: {'title': 'Image sample',
      'question': 'Axis order is frame, row, column. Read position [1, 3, 2] in [[[13, 14], [15, '
                  '16], [17, 18]], [[23, 24], [25, 26], [27, 28]]].',
      'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
      'substitution': r"X\in\mathbb{R}^{2\times 3\times 2},\quad X_{1,3,2}=18",
      'reading': 'Read table 1, row 3, column 2. The positions start at one.',
      'steps': ['The selected table has 3 rows and 2 columns. Select table 1 with index 0. This '
                'leaves [[13, 14], [15, 16], [17, 18]].',
                'Select row 3. Subtract one to obtain Python index 2. That row holds [17, 18].',
                'Select column 2 inside that row. Its Python index is 1. The chosen number is 18.',
                'The full lookup is data[0][2][1]. Every pair of brackets consumes one axis. The '
                'result is a scalar.',
                'Find row 3 from the top and column 2 from the left. Their crossing is the '
                'highlighted cell. The displayed slice fixes the first axis.'],
      'answer': 'The requested reading is 18 intensity units.',
      'check': 'Read down column 2 instead. The column is [14, 16, 18]. Its entry at position 3 is '
               '18.'},
 14: {'title': 'Model input',
      'question': 'Axis order is sequence, position, feature. Read position [2, 2, 3] in [[[14, '
                  '15, 16], [17, 18, 19]], [[24, 25, 26], [27, 28, 29]]].',
      'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
      'substitution': r"X\in\mathbb{R}^{2\times 2\times 3},\quad X_{2,2,3}=29",
      'reading': 'Read table 2, row 2, column 3. The positions start at one.',
      'steps': ['The selected table has 2 rows and 3 columns. Select table 2 with index 1. This '
                'leaves [[24, 25, 26], [27, 28, 29]].',
                'Select row 2. Subtract one to obtain Python index 1. That row holds [27, 28, 29].',
                'Select column 3 inside that row. Its Python index is 2. The chosen number is 29.',
                'The full lookup is data[1][1][2]. Every pair of brackets consumes one axis. The '
                'result is a scalar.',
                'Find row 2 from the top and column 3 from the left. Their crossing is the '
                'highlighted cell. The displayed slice fixes the first axis.'],
      'answer': 'The requested reading is 29 feature units.',
      'check': 'Read down column 3 instead. The column is [26, 29]. Its entry at position 2 is '
               '29.'},
 15: {'title': 'Test results',
      'question': 'Axis order is batch, machine, run. Read position [1, 3, 1] in [[[15, 16], [17, '
                  '18], [19, 20]], [[25, 26], [27, 28], [29, 30]]].',
      'notation': r"X\in\mathbb{R}^{B\times T\times D},\quad X_{b,t,c}",
      'substitution': r"X\in\mathbb{R}^{2\times 3\times 2},\quad X_{1,3,1}=19",
      'reading': 'Read table 1, row 3, column 1. The positions start at one.',
      'steps': ['The selected table has 3 rows and 2 columns. Select table 1 with index 0. This '
                'leaves [[15, 16], [17, 18], [19, 20]].',
                'Select row 3. Subtract one to obtain Python index 2. That row holds [19, 20].',
                'Select column 1 inside that row. Its Python index is 0. The chosen number is 19.',
                'The full lookup is data[0][2][0]. Every pair of brackets consumes one axis. The '
                'result is a scalar.',
                'Find row 3 from the top and column 1 from the left. Their crossing is the '
                'highlighted cell. The displayed slice fixes the first axis.'],
      'answer': 'The requested reading is 19 seconds.',
      'check': 'Read down column 1 instead. The column is [15, 17, 19]. Its entry at position 3 is '
               '19.'}}
