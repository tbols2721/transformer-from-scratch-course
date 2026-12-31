"""20   Matrix multiplication

General notation
We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”

This example
We say “C sub 1 comma 1 equals 2 times 1 plus 1 times 2, which is 4. The product has rows (4, 13) and (6, 15).”

Goodfellow, Bengio & Courville, Deep Learning, §2.2
"""

SOURCE = "https://www.deeplearningbook.org/contents/linear_algebra.html"

CARD_NOTATION = (
    r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
    r"C_{1,1}=2\cdot1+1\cdot2=4,\quad C=[(4,13),(6,15)]",
)


# %% 20.01  One dot product
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=1\cdot 3+2\cdot 4=11,\quad C=[(11)]
# We say “C sub 1 comma 1 equals 1 times 3 plus 2 times 4 equals 11. The product has row
# (11).”
def example_01():
    """Multiply A = [[1, 2]] by B = [[3], [4]]."""
    A, B = [[1, 2]], [[3], [4]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# %% 20.02  An outer product
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=1\cdot 3=3,\quad C=[(3,4),(6,8)]
# We say “C sub 1 comma 1 equals 1 times 3 equals 3. The product has rows (3, 4) and (6,
# 8).”
def example_02():
    """Multiply A = [[1], [2]] by B = [[3, 4]]."""
    A, B = [[1], [2]], [[3, 4]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# %% 20.03  Identity on the left
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=1\cdot 2+0\cdot 4=2,\quad C=[(2,3),(4,5)]
# We say “C sub 1 comma 1 equals 1 times 2 plus 0 times 4 equals 2. The product has rows (2,
# 3) and (4, 5).”
def example_03():
    """Multiply A = [[1, 0], [0, 1]] by B = [[2, 3], [4, 5]]."""
    A, B = [[1, 0], [0, 1]], [[2, 3], [4, 5]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# %% 20.04  Swap columns
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=1\cdot 0+3\cdot 1=3,\quad C=[(3,1),(1,4)]
# We say “C sub 1 comma 1 equals 1 times 0 plus 3 times 1 equals 3. The product has rows (3,
# 1) and (1, 4).”
def example_04():
    """Multiply A = [[1, 3], [4, 1]] by B = [[0, 1], [1, 0]]."""
    A, B = [[1, 3], [4, 1]], [[0, 1], [1, 0]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# %% 20.05  A shared width of three
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=1\cdot 1+2\cdot 2+3\cdot 3=14,\quad C=[(14,7)]
# We say “C sub 1 comma 1 equals 1 times 1 plus 2 times 2 plus 3 times 3 equals 14. The
# product has row (14, 7).”
def example_05():
    """Multiply A = [[1, 2, 3]] by B = [[1, 2], [2, 1], [3, 1]]."""
    A, B = [[1, 2, 3]], [[1, 2], [2, 1], [3, 1]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# %% 20.06  Signed rows
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=2\cdot 0+1\cdot 3=3,\quad C=[(3),(-3)]
# We say “C sub 1 comma 1 equals 2 times 0 plus 1 times 3 equals 3. The product has rows (3)
# and (negative 3).”
def example_06():
    """Multiply A = [[2, 1], [1, -1]] by B = [[0], [3]]."""
    A, B = [[2, 1], [1, -1]], [[0], [3]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# %% 20.07  Cancellation
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=1\cdot 2+(-2)\cdot 1=0,\quad C=[(0)]
# We say “C sub 1 comma 1 equals 1 times 2 plus negative 2 times 1 equals 0. The product has
# row (0).”
def example_07():
    """Multiply A = [[1, -2]] by B = [[2], [1]]."""
    A, B = [[1, -2]], [[2], [1]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# %% 20.08  Scale two rows
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=2\cdot 1+0\cdot 3=2,\quad C=[(2,4),(9,12)]
# We say “C sub 1 comma 1 equals 2 times 1 plus 0 times 3 equals 2. The product has rows (2,
# 4) and (9, 12).”
def example_08():
    """Multiply A = [[2, 0], [0, 3]] by B = [[1, 2], [3, 4]]."""
    A, B = [[2, 0], [0, 3]], [[1, 2], [3, 4]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# %% 20.09  Average two rows
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=0.5\cdot 3+0.5\cdot 1=2,\quad C=[(2,5)]
# We say “C sub 1 comma 1 equals 0.5 times 3 plus 0.5 times 1 equals 2. The product has row
# (2, 5).”
def example_09():
    """Multiply A = [[0.5, 0.5]] by B = [[3, 6], [1, 4]]."""
    A, B = [[0.5, 0.5]], [[3, 6], [1, 4]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# %% 20.10  Combine transformations
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=1\cdot 1+1\cdot 2=3,\quad C=[(3,1),(2,1)]
# We say “C sub 1 comma 1 equals 1 times 1 plus 1 times 2 equals 3. The product has rows (3,
# 1) and (2, 1).”
def example_10():
    """Multiply A = [[1, 1], [0, 1]] by B = [[1, 0], [2, 1]]."""
    A, B = [[1, 1], [0, 1]], [[1, 0], [2, 1]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# %% 20.11  Order totals
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=2\cdot 4+1\cdot 5=13,\quad C=[(13),(19)]
# We say “C sub 1 comma 1 equals 2 times 4 plus 1 times 5 equals 13. The product has rows
# (13) and (19).”
def example_11():
    """Each row of A counts two products in an order. B lists their prices in dollars. Compute each bill. Multiply A = [[2, 1], [1, 3]] by B = [[4], [5]]."""
    A, B = [[2, 1], [1, 3]], [[4], [5]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# %% 20.12  Workshop supplies
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=3\cdot 2+1\cdot 1=7,\quad C=[(7,15),(6,14)]
# We say “C sub 1 comma 1 equals 3 times 2 plus 1 times 1 equals 7. The product has rows (7,
# 15) and (6, 14).”
def example_12():
    """Rows of A count two kits per workshop. B gives bolts and clips needed per kit. Find both totals. Multiply A = [[3, 1], [2, 2]] by B = [[2, 4], [1, 3]]."""
    A, B = [[3, 1], [2, 2]], [[2, 4], [1, 3]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# %% 20.13  Attention pooling
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=0.25\cdot 2+0.75\cdot 4=3.5,\quad C=[(3.5,7.5)]
# We say “C sub 1 comma 1 equals 0.25 times 2 plus 0.75 times 4 equals 3.5. The product has
# row (3.5, 7.5).”
def example_13():
    """A gives one set of weights. Rows of B contain the source features. Find the weighted feature row. Multiply A = [[0.25, 0.75]] by B = [[2, 6], [4, 8]]."""
    A, B = [[0.25, 0.75]], [[2, 6], [4, 8]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# %% 20.14  Staff scheduling
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=1\cdot 1+2\cdot 2+1\cdot 0=5,\quad C=[(5,5)]
# We say “C sub 1 comma 1 equals 1 times 1 plus 2 times 2 plus 1 times 0 equals 5. The
# product has row (5, 5).”
def example_14():
    """A counts staff by role. Rows of B give hours per person over two shifts. Find total hours per shift. Multiply A = [[1, 2, 1]] by B = [[1, 3], [2, 0], [0, 2]]."""
    A, B = [[1, 2, 1]], [[1, 3], [2, 0], [0, 2]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# %% 20.15  Feature projection
# General notation  C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times B sub r j.”
# This example      C_{1,1}=1\cdot 1+2\cdot 0=1,\quad C=[(1,4),(2,2)]
# We say “C sub 1 comma 1 equals 1 times 1 plus 2 times 0 equals 1. The product has rows (1,
# 4) and (2, 2).”
def example_15():
    """Two inputs each have two features. B keeps the first feature and doubles the second. Multiply A = [[1, 2], [2, 1]] by B = [[1, 0], [0, 2]]."""
    A, B = [[1, 2], [2, 1]], [[1, 0], [0, 2]]
    cols = list(zip(*B))
    result = [[sum(x*y for x, y in zip(row, col))
               for col in cols] for row in A]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'One dot product',
     'question': 'Multiply A = [[1, 2]] by B = [[3], [4]].',
     'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
     'substitution': r"C_{1,1}=1\cdot 3+2\cdot 4=11,\quad C=[(11)]",
     'reading': 'Multiply a 1 by 2 table by a 2 by 1 table.',
     'steps': ['Each row of A has 2 entries. B has 2 rows. These inner dimensions match, so each '
               'cell uses 2 products.',
               'Keep the outer dimensions. Allocate one row and one column. For the first cell '
               'select [1, 2] from A and [3, 4] down B.',
               'Pair matching slots. 1 × 3 + 2 × 4 = 11. This is row 1, column 1.',
               'The output shape is 1 by 1. Store the single result in a row, then put that row '
               'inside the output table.',
               'The highlighted cell shows 11. Count the output rows and columns. Each cell '
               'represents one complete dot product across the shared dimension.'],
     'answer': 'The product is [[11]].',
     'check': 'Check the sum of the first output row. Weight the row sums of B, [3, 4], by [1, 2]. '
              'The total is 11.'},
 2: {'title': 'An outer product',
     'question': 'Multiply A = [[1], [2]] by B = [[3, 4]].',
     'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
     'substitution': r"C_{1,1}=1\cdot 3=3,\quad C=[(3,4),(6,8)]",
     'reading': 'Multiply a 2 by 1 table by a 1 by 2 table.',
     'steps': ['Each row of A has one entry. B has one row. These inner dimensions match, so each '
               'cell uses one product.',
               'Keep the outer dimensions. Allocate 2 rows and 2 columns. For the first cell '
               'select [1] from A and [3] down B.',
               'Pair matching slots. 1 × 3 = 3. This is row 1, column 1.',
               'Reset the total at every new cell. (1,2) = 4 = 4.  (2,1) = 6 = 6.  (2,2) = 8 = 8.',
               'The highlighted cell shows 3. Count the output rows and columns. Each cell '
               'represents one complete dot product across the shared dimension.'],
     'answer': 'The product is [[3, 4], [6, 8]].',
     'check': 'Check the sum of the first output row. Weight the row sums of B, [7], by [1]. The '
              'total is 7.'},
 3: {'title': 'Identity on the left',
     'question': 'Multiply A = [[1, 0], [0, 1]] by B = [[2, 3], [4, 5]].',
     'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
     'substitution': r"C_{1,1}=1\cdot 2+0\cdot 4=2,\quad C=[(2,3),(4,5)]",
     'reading': 'Multiply a 2 by 2 table by a 2 by 2 table.',
     'steps': ['Each row of A has 2 entries. B has 2 rows. These inner dimensions match, so each '
               'cell uses 2 products.',
               'Keep the outer dimensions. Allocate 2 rows and 2 columns. For the first cell '
               'select [1, 0] from A and [2, 4] down B.',
               'Pair matching slots. 1 × 2 + 0 × 4 = 2. This is row 1, column 1.',
               'Reset the total at every new cell. (1,2) = 3 + 0 = 3.  (2,1) = 0 + 4 = 4.  (2,2) = '
               '0 + 5 = 5.',
               'The highlighted cell shows 2. Count the output rows and columns. Each cell '
               'represents one complete dot product across the shared dimension.'],
     'answer': 'The product is [[2, 3], [4, 5]].',
     'check': 'Check the sum of the first output row. Weight the row sums of B, [5, 9], by [1, 0]. '
              'The total is 5.'},
 4: {'title': 'Swap columns',
     'question': 'Multiply A = [[1, 3], [4, 1]] by B = [[0, 1], [1, 0]].',
     'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
     'substitution': r"C_{1,1}=1\cdot 0+3\cdot 1=3,\quad C=[(3,1),(1,4)]",
     'reading': 'Multiply a 2 by 2 table by a 2 by 2 table.',
     'steps': ['Each row of A has 2 entries. B has 2 rows. These inner dimensions match, so each '
               'cell uses 2 products.',
               'Keep the outer dimensions. Allocate 2 rows and 2 columns. For the first cell '
               'select [1, 3] from A and [0, 1] down B.',
               'Pair matching slots. 1 × 0 + 3 × 1 = 3. This is row 1, column 1.',
               'Reset the total at every new cell. (1,2) = 1 + 0 = 1.  (2,1) = 0 + 1 = 1.  (2,2) = '
               '4 + 0 = 4.',
               'The highlighted cell shows 3. Count the output rows and columns. Each cell '
               'represents one complete dot product across the shared dimension.'],
     'answer': 'The product is [[3, 1], [1, 4]].',
     'check': 'Check the sum of the first output row. Weight the row sums of B, [1, 1], by [1, 3]. '
              'The total is 4.'},
 5: {'title': 'A shared width of three',
     'question': 'Multiply A = [[1, 2, 3]] by B = [[1, 2], [2, 1], [3, 1]].',
     'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
     'substitution': r"C_{1,1}=1\cdot 1+2\cdot 2+3\cdot 3=14,\quad C=[(14,7)]",
     'reading': 'Multiply a 1 by 3 table by a 3 by 2 table.',
     'steps': ['Each row of A has 3 entries. B has 3 rows. These inner dimensions match, so each '
               'cell uses 3 products.',
               'Keep the outer dimensions. Allocate one row and 2 columns. For the first cell '
               'select [1, 2, 3] from A and [1, 2, 3] down B.',
               'Pair matching slots. 1 × 1 + 2 × 2 + 3 × 3 = 14. This is row 1, column 1.',
               'Reset the total at every new cell. (1,2) = 2 + 2 + 3 = 7.',
               'The highlighted cell shows 14. Count the output rows and columns. Each cell '
               'represents one complete dot product across the shared dimension.'],
     'answer': 'The product is [[14, 7]].',
     'check': 'Check the sum of the first output row. Weight the row sums of B, [3, 3, 4], by [1, '
              '2, 3]. The total is 21.'},
 6: {'title': 'Signed rows',
     'question': 'Multiply A = [[2, 1], [1, -1]] by B = [[0], [3]].',
     'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
     'substitution': r"C_{1,1}=2\cdot 0+1\cdot 3=3,\quad C=[(3),(-3)]",
     'reading': 'Multiply a 2 by 2 table by a 2 by 1 table.',
     'steps': ['Each row of A has 2 entries. B has 2 rows. These inner dimensions match, so each '
               'cell uses 2 products.',
               'Keep the outer dimensions. Allocate 2 rows and one column. For the first cell '
               'select [2, 1] from A and [0, 3] down B.',
               'Pair matching slots. 2 × 0 + 1 × 3 = 3. This is row 1, column 1.',
               'Reset the total at every new cell. (2,1) = 0 + (-3) = -3.',
               'The highlighted cell shows 3. Count the output rows and columns. Each cell '
               'represents one complete dot product across the shared dimension.'],
     'answer': 'The product is [[3], [-3]].',
     'check': 'Check the sum of the first output row. Weight the row sums of B, [0, 3], by [2, 1]. '
              'The total is 3.'},
 7: {'title': 'Cancellation',
     'question': 'Multiply A = [[1, -2]] by B = [[2], [1]].',
     'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
     'substitution': r"C_{1,1}=1\cdot 2+(-2)\cdot 1=0,\quad C=[(0)]",
     'reading': 'Multiply a 1 by 2 table by a 2 by 1 table.',
     'steps': ['Each row of A has 2 entries. B has 2 rows. These inner dimensions match, so each '
               'cell uses 2 products.',
               'Keep the outer dimensions. Allocate one row and one column. For the first cell '
               'select [1, -2] from A and [2, 1] down B.',
               'Pair matching slots. 1 × 2 + (-2) × 1 = 0. This is row 1, column 1.',
               'The output shape is 1 by 1. Store the single result in a row, then put that row '
               'inside the output table.',
               'The highlighted cell shows 0. Count the output rows and columns. Each cell '
               'represents one complete dot product across the shared dimension.'],
     'answer': 'The product is [[0]].',
     'check': 'Check the sum of the first output row. Weight the row sums of B, [2, 1], by [1, '
              '-2]. The total is 0.'},
 8: {'title': 'Scale two rows',
     'question': 'Multiply A = [[2, 0], [0, 3]] by B = [[1, 2], [3, 4]].',
     'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
     'substitution': r"C_{1,1}=2\cdot 1+0\cdot 3=2,\quad C=[(2,4),(9,12)]",
     'reading': 'Multiply a 2 by 2 table by a 2 by 2 table.',
     'steps': ['Each row of A has 2 entries. B has 2 rows. These inner dimensions match, so each '
               'cell uses 2 products.',
               'Keep the outer dimensions. Allocate 2 rows and 2 columns. For the first cell '
               'select [2, 0] from A and [1, 3] down B.',
               'Pair matching slots. 2 × 1 + 0 × 3 = 2. This is row 1, column 1.',
               'Reset the total at every new cell. (1,2) = 4 + 0 = 4.  (2,1) = 0 + 9 = 9.  (2,2) = '
               '0 + 12 = 12.',
               'The highlighted cell shows 2. Count the output rows and columns. Each cell '
               'represents one complete dot product across the shared dimension.'],
     'answer': 'The product is [[2, 4], [9, 12]].',
     'check': 'Check the sum of the first output row. Weight the row sums of B, [3, 7], by [2, 0]. '
              'The total is 6.'},
 9: {'title': 'Average two rows',
     'question': 'Multiply A = [[0.5, 0.5]] by B = [[3, 6], [1, 4]].',
     'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
     'substitution': r"C_{1,1}=0.5\cdot 3+0.5\cdot 1=2,\quad C=[(2,5)]",
     'reading': 'Multiply a 1 by 2 table by a 2 by 2 table.',
     'steps': ['Each row of A has 2 entries. B has 2 rows. These inner dimensions match, so each '
               'cell uses 2 products.',
               'Keep the outer dimensions. Allocate one row and 2 columns. For the first cell '
               'select [0.5, 0.5] from A and [3, 1] down B.',
               'Pair matching slots. 0.5 × 3 + 0.5 × 1 = 2. This is row 1, column 1.',
               'Reset the total at every new cell. (1,2) = 3 + 2 = 5.',
               'The highlighted cell shows 2. Count the output rows and columns. Each cell '
               'represents one complete dot product across the shared dimension.'],
     'answer': 'The product is [[2.0, 5.0]].',
     'check': 'Check the sum of the first output row. Weight the row sums of B, [9, 5], by [0.5, '
              '0.5]. The total is 7.'},
 10: {'title': 'Combine transformations',
      'question': 'Multiply A = [[1, 1], [0, 1]] by B = [[1, 0], [2, 1]].',
      'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
      'substitution': r"C_{1,1}=1\cdot 1+1\cdot 2=3,\quad C=[(3,1),(2,1)]",
      'reading': 'Multiply a 2 by 2 table by a 2 by 2 table.',
      'steps': ['Each row of A has 2 entries. B has 2 rows. These inner dimensions match, so each '
                'cell uses 2 products.',
                'Keep the outer dimensions. Allocate 2 rows and 2 columns. For the first cell '
                'select [1, 1] from A and [1, 2] down B.',
                'Pair matching slots. 1 × 1 + 1 × 2 = 3. This is row 1, column 1.',
                'Reset the total at every new cell. (1,2) = 0 + 1 = 1.  (2,1) = 0 + 2 = 2.  (2,2) '
                '= 0 + 1 = 1.',
                'The highlighted cell shows 3. Count the output rows and columns. Each cell '
                'represents one complete dot product across the shared dimension.'],
      'answer': 'The product is [[3, 1], [2, 1]].',
      'check': 'Check the sum of the first output row. Weight the row sums of B, [1, 3], by [1, '
               '1]. The total is 4.'},
 11: {'title': 'Order totals',
      'question': 'Each row of A counts two products in an order. B lists their prices in dollars. '
                  'Compute each bill. Multiply A = [[2, 1], [1, 3]] by B = [[4], [5]].',
      'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
      'substitution': r"C_{1,1}=2\cdot 4+1\cdot 5=13,\quad C=[(13),(19)]",
      'reading': 'Multiply a 2 by 2 table by a 2 by 1 table.',
      'steps': ['Each row of A has 2 entries. B has 2 rows. These inner dimensions match, so each '
                'cell uses 2 products.',
                'Keep the outer dimensions. Allocate 2 rows and one column. For the first cell '
                'select [2, 1] from A and [4, 5] down B.',
                'Pair matching slots. 2 × 4 + 1 × 5 = 13. This is row 1, column 1.',
                'Reset the total at every new cell. (2,1) = 4 + 15 = 19.',
                'The highlighted cell shows 13. Count the output rows and columns. Each cell '
                'represents one complete dot product across the shared dimension.'],
      'answer': 'The product is [[13], [19]] dollars.',
      'check': 'Check the sum of the first output row. Weight the row sums of B, [4, 5], by [2, '
               '1]. The total is 13.'},
 12: {'title': 'Workshop supplies',
      'question': 'Rows of A count two kits per workshop. B gives bolts and clips needed per kit. '
                  'Find both totals. Multiply A = [[3, 1], [2, 2]] by B = [[2, 4], [1, 3]].',
      'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
      'substitution': r"C_{1,1}=3\cdot 2+1\cdot 1=7,\quad C=[(7,15),(6,14)]",
      'reading': 'Multiply a 2 by 2 table by a 2 by 2 table.',
      'steps': ['Each row of A has 2 entries. B has 2 rows. These inner dimensions match, so each '
                'cell uses 2 products.',
                'Keep the outer dimensions. Allocate 2 rows and 2 columns. For the first cell '
                'select [3, 1] from A and [2, 1] down B.',
                'Pair matching slots. 3 × 2 + 1 × 1 = 7. This is row 1, column 1.',
                'Reset the total at every new cell. (1,2) = 12 + 3 = 15.  (2,1) = 4 + 2 = 6.  '
                '(2,2) = 8 + 6 = 14.',
                'The highlighted cell shows 7. Count the output rows and columns. Each cell '
                'represents one complete dot product across the shared dimension.'],
      'answer': 'The product is [[7, 15], [6, 14]] items.',
      'check': 'Check the sum of the first output row. Weight the row sums of B, [6, 4], by [3, '
               '1]. The total is 22.'},
 13: {'title': 'Attention pooling',
      'question': 'A gives one set of weights. Rows of B contain the source features. Find the '
                  'weighted feature row. Multiply A = [[0.25, 0.75]] by B = [[2, 6], [4, 8]].',
      'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
      'substitution': r"C_{1,1}=0.25\cdot 2+0.75\cdot 4=3.5,\quad C=[(3.5,7.5)]",
      'reading': 'Multiply a 1 by 2 table by a 2 by 2 table.',
      'steps': ['Each row of A has 2 entries. B has 2 rows. These inner dimensions match, so each '
                'cell uses 2 products.',
                'Keep the outer dimensions. Allocate one row and 2 columns. For the first cell '
                'select [0.25, 0.75] from A and [2, 4] down B.',
                'Pair matching slots. 0.25 × 2 + 0.75 × 4 = 3.5. This is row 1, column 1.',
                'Reset the total at every new cell. (1,2) = 1.5 + 6 = 7.5.',
                'The highlighted cell shows 3.5. Count the output rows and columns. Each cell '
                'represents one complete dot product across the shared dimension.'],
      'answer': 'The product is [[3.5, 7.5]] feature units.',
      'check': 'Check the sum of the first output row. Weight the row sums of B, [8, 12], by '
               '[0.25, 0.75]. The total is 11.'},
 14: {'title': 'Staff scheduling',
      'question': 'A counts staff by role. Rows of B give hours per person over two shifts. Find '
                  'total hours per shift. Multiply A = [[1, 2, 1]] by B = [[1, 3], [2, 0], [0, '
                  '2]].',
      'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
      'substitution': r"C_{1,1}=1\cdot 1+2\cdot 2+1\cdot 0=5,\quad C=[(5,5)]",
      'reading': 'Multiply a 1 by 3 table by a 3 by 2 table.',
      'steps': ['Each row of A has 3 entries. B has 3 rows. These inner dimensions match, so each '
                'cell uses 3 products.',
                'Keep the outer dimensions. Allocate one row and 2 columns. For the first cell '
                'select [1, 2, 1] from A and [1, 2, 0] down B.',
                'Pair matching slots. 1 × 1 + 2 × 2 + 1 × 0 = 5. This is row 1, column 1.',
                'Reset the total at every new cell. (1,2) = 3 + 0 + 2 = 5.',
                'The highlighted cell shows 5. Count the output rows and columns. Each cell '
                'represents one complete dot product across the shared dimension.'],
      'answer': 'The product is [[5, 5]] hours.',
      'check': 'Check the sum of the first output row. Weight the row sums of B, [4, 2, 2], by [1, '
               '2, 1]. The total is 10.'},
 15: {'title': 'Feature projection',
      'question': 'Two inputs each have two features. B keeps the first feature and doubles the '
                  'second. Multiply A = [[1, 2], [2, 1]] by B = [[1, 0], [0, 2]].',
      'notation': r"C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}",
      'substitution': r"C_{1,1}=1\cdot 1+2\cdot 0=1,\quad C=[(1,4),(2,2)]",
      'reading': 'Multiply a 2 by 2 table by a 2 by 2 table.',
      'steps': ['Each row of A has 2 entries. B has 2 rows. These inner dimensions match, so each '
                'cell uses 2 products.',
                'Keep the outer dimensions. Allocate 2 rows and 2 columns. For the first cell '
                'select [1, 2] from A and [1, 0] down B.',
                'Pair matching slots. 1 × 1 + 2 × 0 = 1. This is row 1, column 1.',
                'Reset the total at every new cell. (1,2) = 0 + 4 = 4.  (2,1) = 2 + 0 = 2.  (2,2) '
                '= 0 + 2 = 2.',
                'The highlighted cell shows 1. Count the output rows and columns. Each cell '
                'represents one complete dot product across the shared dimension.'],
      'answer': 'The product is [[1, 4], [2, 2]] feature units.',
      'check': 'Check the sum of the first output row. Weight the row sums of B, [1, 2], by [1, '
               '2]. The total is 5.'}}
