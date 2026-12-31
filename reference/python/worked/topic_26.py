"""26   Scaled attention scores

General notation
We say “S sub i j equals query i dot key j divided by the square root of d sub k.”

This example
We say “The score is (1 times 3 plus 2 times 1) over the square root of 2. That gives 5 over the square root of 2.”

Vaswani et al., Attention Is All You Need (2017), §3.2.1, Eq. (1)
"""

SOURCE = "https://arxiv.org/pdf/1706.03762#page=4"

CARD_NOTATION = (
    r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
    r"s=(1\cdot3+2\cdot1)/\sqrt{2}=5/\sqrt{2}",
)


# %% 26.01  Width one
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{3\cdot 2}{\sqrt{1}}=6
# We say “The score equals the quantity 3 times 2, divided by the square root of 1. The
# score equals 6.”
def example_01():
    """Use query [3] and key [2]. Find their scaled score."""
    import math
    q, k = [3], [2]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# %% 26.02  Perpendicular axes
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{1\cdot 0+0\cdot 1}{\sqrt{2}}=0
# We say “The score equals the quantity 1 times 0 plus 0 times 1, divided by the square root
# of 2. The score equals 0.”
def example_02():
    """Use query [1, 0] and key [0, 1]. Find their scaled score."""
    import math
    q, k = [1, 0], [0, 1]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# %% 26.03  Cancellation
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{1\cdot 1+1\cdot (-1)}{\sqrt{2}}=0
# We say “The score equals the quantity 1 times 1 plus 1 times negative 1, divided by the
# square root of 2. The score equals 0.”
def example_03():
    """Use query [1, 1] and key [1, -1]. Find their scaled score."""
    import math
    q, k = [1, 1], [1, -1]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# %% 26.04  Opposite directions
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{2\cdot (-2)+1\cdot (-1)}{\sqrt{2}}\approx -3.53553
# We say “The score equals the quantity 2 times negative 2 plus 1 times negative 1, divided
# by the square root of 2. The score is about negative 3.53553.”
def example_04():
    """Use query [2, 1] and key [-2, -1]. Find their scaled score."""
    import math
    q, k = [2, 1], [-2, -1]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# %% 26.05  A zero query
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{0\cdot 1+0\cdot 2+0\cdot 3}{\sqrt{3}}=0
# We say “The score equals the quantity 0 times 1 plus 0 times 2 plus 0 times 3, divided by
# the square root of 3. The score equals 0.”
def example_05():
    """Use query [0, 0, 0] and key [1, 2, 3]. Find their scaled score."""
    import math
    q, k = [0, 0, 0], [1, 2, 3]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# %% 26.06  Four matching slots
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{1\cdot 1+1\cdot 1+1\cdot 1+1\cdot 1}{\sqrt{4}}=2
# We say “The score equals the quantity 1 times 1 plus 1 times 1 plus 1 times 1 plus 1 times
# 1, divided by the square root of 4. The score equals 2.”
def example_06():
    """Use query [1, 1, 1, 1] and key [1, 1, 1, 1]. Find their scaled score."""
    import math
    q, k = [1, 1, 1, 1], [1, 1, 1, 1]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# %% 26.07  Three signed products
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{2\cdot (-1)+(-1)\cdot 2+3\cdot 2}{\sqrt{3}}\approx 1.1547
# We say “The score equals the quantity 2 times negative 1 plus negative 1 times 2 plus 3
# times 2, divided by the square root of 3. The score is about 1.1547.”
def example_07():
    """Use query [2, -1, 3] and key [-1, 2, 2]. Find their scaled score."""
    import math
    q, k = [2, -1, 3], [-1, 2, 2]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# %% 26.08  Half-size query
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{0.5\cdot 2+0.5\cdot (-1)}{\sqrt{2}}\approx 0.353553
# We say “The score equals the quantity 0.5 times 2 plus 0.5 times negative 1, divided by
# the square root of 2. The score is about 0.353553.”
def example_08():
    """Use query [0.5, 0.5] and key [2, -1]. Find their scaled score."""
    import math
    q, k = [0.5, 0.5], [2, -1]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# %% 26.09  Padding with zeros
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{2\cdot 2+0\cdot 1+0\cdot 1+0\cdot 1}{\sqrt{4}}=2
# We say “The score equals the quantity 2 times 2 plus 0 times 1 plus 0 times 1 plus 0 times
# 1, divided by the square root of 4. The score equals 2.”
def example_09():
    """Use query [2, 0, 0, 0] and key [2, 1, 1, 1]. Find their scaled score."""
    import math
    q, k = [2, 0, 0, 0], [2, 1, 1, 1]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# %% 26.10  Same dot, narrower key
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{2\cdot 2+0\cdot 1}{\sqrt{2}}\approx 2.82843
# We say “The score equals the quantity 2 times 2 plus 0 times 1, divided by the square root
# of 2. The score is about 2.82843.”
def example_10():
    """Use query [2, 0] and key [2, 1]. Find their scaled score."""
    import math
    q, k = [2, 0], [2, 1]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# %% 26.11  Retrieving a note
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{1\cdot 3+2\cdot 1}{\sqrt{2}}\approx 3.53553
# We say “The score equals the quantity 1 times 3 plus 2 times 1, divided by the square root
# of 2. The score is about 3.53553.”
def example_11():
    """A toy search head compares a question vector with the key for one note. Use query [1, 2] and key [3, 1]. Find their scaled score."""
    import math
    q, k = [1, 2], [3, 1]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# %% 26.12  Matching a caption
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{1\cdot 0+0\cdot 1+(-1)\cdot 2}{\sqrt{3}}\approx -1.1547
# We say “The score equals the quantity 1 times 0 plus 0 times 1 plus negative 1 times 2,
# divided by the square root of 3. The score is about negative 1.1547.”
def example_12():
    """Compare a video query with a candidate caption key in a simplified model. Use query [1, 0, -1] and key [0, 1, 2]. Find their scaled score."""
    import math
    q, k = [1, 0, -1], [0, 1, 2]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# %% 26.13  Finding a code fragment
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{1\cdot 1+1\cdot (-1)+0\cdot 2+1\cdot 0}{\sqrt{4}}=0
# We say “The score equals the quantity 1 times 1 plus 1 times negative 1 plus 0 times 2
# plus 1 times 0, divided by the square root of 4. The score equals 0.”
def example_13():
    """An editor model compares its query with a stored code key. Use query [1, 1, 0, 1] and key [1, -1, 2, 0]. Find their scaled score."""
    import math
    q, k = [1, 1, 0, 1], [1, -1, 2, 0]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# %% 26.14  Linking two events
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{0.5\cdot 2+(-1)\cdot (-2)}{\sqrt{2}}\approx 2.12132
# We say “The score equals the quantity 0.5 times 2 plus negative 1 times negative 2,
# divided by the square root of 2. The score is about 2.12132.”
def example_14():
    """A toy timeline model scores a prior event against a current query. Use query [0.5, -1] and key [2, -2]. Find their scaled score."""
    import math
    q, k = [0.5, -1], [2, -2]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# %% 26.15  Looking up a product
# General notation  s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub k.”
# This example      s=\frac{0\cdot 3+2\cdot 1+1\cdot 2}{\sqrt{3}}\approx 2.3094
# We say “The score equals the quantity 0 times 3 plus 2 times 1 plus 1 times 2, divided by
# the square root of 3. The score is about 2.3094.”
def example_15():
    """A search system compares a request with a single catalog key. Use query [0, 2, 1] and key [3, 1, 2]. Find their scaled score."""
    import math
    q, k = [0, 2, 1], [3, 1, 2]
    products = [a*b for a, b in zip(q, k, strict=True)]
    result = sum(products) / math.sqrt(len(q))
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Width one',
     'question': 'Use query [3] and key [2]. Find their scaled score.',
     'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
     'substitution': r"s=\frac{3\cdot 2}{\sqrt{1}}=6",
     'reading': 'The score equals the sum of the coordinate products divided by the square root of '
                '1.',
     'steps': ['Both vectors contain one entry. Count all features, including zero entries, to get '
               'the width used for scaling.',
               'The first pair gives 3 × 2 = 6. The coordinate products are [6]. Each bar '
               'represents one product.',
               'Add the signed products from left to right. The successive totals are [6]. A width '
               'of one gives no scaling.',
               'The positive square root of 1 is about 1. Divide 6 by this factor only after '
               'summing. Keep full precision for the division.'],
     'answer': 'The scaled score is approximately 6. This is a score before softmax.',
     'check': 'Multiply the unrounded score by the square root of 1. The product returns to 6. The '
              'positive divisor preserves the sign.'},
 2: {'title': 'Perpendicular axes',
     'question': 'Use query [1, 0] and key [0, 1]. Find their scaled score.',
     'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
     'substitution': r"s=\frac{1\cdot 0+0\cdot 1}{\sqrt{2}}=0",
     'reading': 'The score equals the sum of the coordinate products divided by the square root of '
                '2.',
     'steps': ['Both vectors contain 2 entries. Count all features, including zero entries, to get '
               'the width used for scaling.',
               'The first pair gives 1 × 0 = 0. The coordinate products are [0, 0]. Each bar '
               'represents one product.',
               'Add the signed products from left to right. The successive totals are [0, 0]. Each '
               'product vanishes separately.',
               'The positive square root of 2 is about 1.41421. Divide 0 by this factor only after '
               'summing. Keep full precision for the division.'],
     'answer': 'The scaled score is approximately 0. This is a score before softmax.',
     'check': 'Multiply the unrounded score by the square root of 2. The product returns to 0. The '
              'positive divisor preserves the sign.'},
 3: {'title': 'Cancellation',
     'question': 'Use query [1, 1] and key [1, -1]. Find their scaled score.',
     'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
     'substitution': r"s=\frac{1\cdot 1+1\cdot (-1)}{\sqrt{2}}=0",
     'reading': 'The score equals the sum of the coordinate products divided by the square root of '
                '2.',
     'steps': ['Both vectors contain 2 entries. Count all features, including zero entries, to get '
               'the width used for scaling.',
               'The first pair gives 1 × 1 = 1. The coordinate products are [1, -1]. Each bar '
               'represents one product.',
               'Add the signed products from left to right. The successive totals are [1, 0]. The '
               'two contributions cancel.',
               'The positive square root of 2 is about 1.41421. Divide 0 by this factor only after '
               'summing. Keep full precision for the division.'],
     'answer': 'The scaled score is approximately 0. This is a score before softmax.',
     'check': 'Multiply the unrounded score by the square root of 2. The product returns to 0. The '
              'positive divisor preserves the sign.'},
 4: {'title': 'Opposite directions',
     'question': 'Use query [2, 1] and key [-2, -1]. Find their scaled score.',
     'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
     'substitution': r"s=\frac{2\cdot (-2)+1\cdot (-1)}{\sqrt{2}}\approx -3.53553",
     'reading': 'The score equals the sum of the coordinate products divided by the square root of '
                '2.',
     'steps': ['Both vectors contain 2 entries. Count all features, including zero entries, to get '
               'the width used for scaling.',
               'The first pair gives 2 × (-2) = -4. The coordinate products are [-4, -1]. Each bar '
               'represents one product.',
               'Add the signed products from left to right. The successive totals are [-4, -5]. '
               'Every product points against the match.',
               'The positive square root of 2 is about 1.41421. Divide -5 by this factor only '
               'after summing. Keep full precision for the division.'],
     'answer': 'The scaled score is approximately -3.53553. This is a score before softmax.',
     'check': 'Multiply the unrounded score by the square root of 2. The product returns to -5. '
              'The positive divisor preserves the sign.'},
 5: {'title': 'A zero query',
     'question': 'Use query [0, 0, 0] and key [1, 2, 3]. Find their scaled score.',
     'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
     'substitution': r"s=\frac{0\cdot 1+0\cdot 2+0\cdot 3}{\sqrt{3}}=0",
     'reading': 'The score equals the sum of the coordinate products divided by the square root of '
                '3.',
     'steps': ['Both vectors contain 3 entries. Count all features, including zero entries, to get '
               'the width used for scaling.',
               'The first pair gives 0 × 1 = 0. The coordinate products are [0, 0, 0]. Each bar '
               'represents one product.',
               'Add the signed products from left to right. The successive totals are [0, 0, 0]. A '
               'zero query scores every finite key at zero.',
               'The positive square root of 3 is about 1.73205. Divide 0 by this factor only after '
               'summing. Keep full precision for the division.'],
     'answer': 'The scaled score is approximately 0. This is a score before softmax.',
     'check': 'Multiply the unrounded score by the square root of 3. The product returns to 0. The '
              'positive divisor preserves the sign.'},
 6: {'title': 'Four matching slots',
     'question': 'Use query [1, 1, 1, 1] and key [1, 1, 1, 1]. Find their scaled score.',
     'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
     'substitution': r"s=\frac{1\cdot 1+1\cdot 1+1\cdot 1+1\cdot 1}{\sqrt{4}}=2",
     'reading': 'The score equals the sum of the coordinate products divided by the square root of '
                '4.',
     'steps': ['Both vectors contain 4 entries. Count all features, including zero entries, to get '
               'the width used for scaling.',
               'The first pair gives 1 × 1 = 1. The coordinate products are [1, 1, 1, 1]. Each bar '
               'represents one product.',
               'Add the signed products from left to right. The successive totals are [1, 2, 3, '
               '4]. Here the raw dot grows with the width.',
               'The positive square root of 4 is about 2. Divide 4 by this factor only after '
               'summing. Keep full precision for the division.'],
     'answer': 'The scaled score is approximately 2. This is a score before softmax.',
     'check': 'Multiply the unrounded score by the square root of 4. The product returns to 4. The '
              'positive divisor preserves the sign.'},
 7: {'title': 'Three signed products',
     'question': 'Use query [2, -1, 3] and key [-1, 2, 2]. Find their scaled score.',
     'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
     'substitution': r"s=\frac{2\cdot (-1)+(-1)\cdot 2+3\cdot 2}{\sqrt{3}}\approx 1.1547",
     'reading': 'The score equals the sum of the coordinate products divided by the square root of '
                '3.',
     'steps': ['Both vectors contain 3 entries. Count all features, including zero entries, to get '
               'the width used for scaling.',
               'The first pair gives 2 × (-1) = -2. The coordinate products are [-2, -2, 6]. Each '
               'bar represents one product.',
               'Add the signed products from left to right. The successive totals are [-2, -4, 2]. '
               'Both negative terms offset part of the positive term.',
               'The positive square root of 3 is about 1.73205. Divide 2 by this factor only after '
               'summing. Keep full precision for the division.'],
     'answer': 'The scaled score is approximately 1.1547. This is a score before softmax.',
     'check': 'Multiply the unrounded score by the square root of 3. The product returns to 2. The '
              'positive divisor preserves the sign.'},
 8: {'title': 'Half-size query',
     'question': 'Use query [0.5, 0.5] and key [2, -1]. Find their scaled score.',
     'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
     'substitution': r"s=\frac{0.5\cdot 2+0.5\cdot (-1)}{\sqrt{2}}\approx 0.353553",
     'reading': 'The score equals the sum of the coordinate products divided by the square root of '
                '2.',
     'steps': ['Both vectors contain 2 entries. Count all features, including zero entries, to get '
               'the width used for scaling.',
               'The first pair gives 0.5 × 2 = 1. The coordinate products are [1, -0.5]. Each bar '
               'represents one product.',
               'Add the signed products from left to right. The successive totals are [1, 0.5]. '
               'Halving a query halves its score with the same key.',
               'The positive square root of 2 is about 1.41421. Divide 0.5 by this factor only '
               'after summing. Keep full precision for the division.'],
     'answer': 'The scaled score is approximately 0.353553. This is a score before softmax.',
     'check': 'Multiply the unrounded score by the square root of 2. The product returns to 0.5. '
              'The positive divisor preserves the sign.'},
 9: {'title': 'Padding with zeros',
     'question': 'Use query [2, 0, 0, 0] and key [2, 1, 1, 1]. Find their scaled score.',
     'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
     'substitution': r"s=\frac{2\cdot 2+0\cdot 1+0\cdot 1+0\cdot 1}{\sqrt{4}}=2",
     'reading': 'The score equals the sum of the coordinate products divided by the square root of '
                '4.',
     'steps': ['Both vectors contain 4 entries. Count all features, including zero entries, to get '
               'the width used for scaling.',
               'The first pair gives 2 × 2 = 4. The coordinate products are [4, 0, 0, 0]. Each bar '
               'represents one product.',
               'Add the signed products from left to right. The successive totals are [4, 4, 4, '
               '4]. Compare case 10. Adding zero products changes the divisor.',
               'The positive square root of 4 is about 2. Divide 4 by this factor only after '
               'summing. Keep full precision for the division.'],
     'answer': 'The scaled score is approximately 2. This is a score before softmax.',
     'check': 'Multiply the unrounded score by the square root of 4. The product returns to 4. The '
              'positive divisor preserves the sign.'},
 10: {'title': 'Same dot, narrower key',
      'question': 'Use query [2, 0] and key [2, 1]. Find their scaled score.',
      'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
      'substitution': r"s=\frac{2\cdot 2+0\cdot 1}{\sqrt{2}}\approx 2.82843",
      'reading': 'The score equals the sum of the coordinate products divided by the square root '
                 'of 2.',
      'steps': ['Both vectors contain 2 entries. Count all features, including zero entries, to '
                'get the width used for scaling.',
                'The first pair gives 2 × 2 = 4. The coordinate products are [4, 0]. Each bar '
                'represents one product.',
                'Add the signed products from left to right. The successive totals are [4, 4]. '
                'Compare case 9. The raw dot stays four.',
                'The positive square root of 2 is about 1.41421. Divide 4 by this factor only '
                'after summing. Keep full precision for the division.'],
      'answer': 'The scaled score is approximately 2.82843. This is a score before softmax.',
      'check': 'Multiply the unrounded score by the square root of 2. The product returns to 4. '
               'The positive divisor preserves the sign.'},
 11: {'title': 'Retrieving a note',
      'question': 'A toy search head compares a question vector with the key for one note. Use '
                  'query [1, 2] and key [3, 1]. Find their scaled score.',
      'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
      'substitution': r"s=\frac{1\cdot 3+2\cdot 1}{\sqrt{2}}\approx 3.53553",
      'reading': 'The score equals the sum of the coordinate products divided by the square root '
                 'of 2.',
      'steps': ['Both vectors contain 2 entries. Count all features, including zero entries, to '
                'get the width used for scaling.',
                'The first pair gives 1 × 3 = 3. The coordinate products are [3, 2]. Each bar '
                'represents one product.',
                'Add the signed products from left to right. The successive totals are [3, 5]. '
                'This score will compete with scores for other keys.',
                'The positive square root of 2 is about 1.41421. Divide 5 by this factor only '
                'after summing. Keep full precision for the division.'],
      'answer': 'The scaled score for this note is approximately 3.53553. This is a score before '
                'softmax.',
      'check': 'Multiply the unrounded score by the square root of 2. The product returns to 5. '
               'The positive divisor preserves the sign.'},
 12: {'title': 'Matching a caption',
      'question': 'Compare a video query with a candidate caption key in a simplified model. Use '
                  'query [1, 0, -1] and key [0, 1, 2]. Find their scaled score.',
      'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
      'substitution': r"s=\frac{1\cdot 0+0\cdot 1+(-1)\cdot 2}{\sqrt{3}}\approx -1.1547",
      'reading': 'The score equals the sum of the coordinate products divided by the square root '
                 'of 3.',
      'steps': ['Both vectors contain 3 entries. Count all features, including zero entries, to '
                'get the width used for scaling.',
                'The first pair gives 1 × 0 = 0. The coordinate products are [0, 0, -2]. Each bar '
                'represents one product.',
                'Add the signed products from left to right. The successive totals are [0, 0, -2]. '
                'This score will compete with scores for other keys.',
                'The positive square root of 3 is about 1.73205. Divide -2 by this factor only '
                'after summing. Keep full precision for the division.'],
      'answer': 'The scaled score for this caption is approximately -1.1547. This is a score '
                'before softmax.',
      'check': 'Multiply the unrounded score by the square root of 3. The product returns to -2. '
               'The positive divisor preserves the sign.'},
 13: {'title': 'Finding a code fragment',
      'question': 'An editor model compares its query with a stored code key. Use query [1, 1, 0, '
                  '1] and key [1, -1, 2, 0]. Find their scaled score.',
      'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
      'substitution': r"s=\frac{1\cdot 1+1\cdot (-1)+0\cdot 2+1\cdot 0}{\sqrt{4}}=0",
      'reading': 'The score equals the sum of the coordinate products divided by the square root '
                 'of 4.',
      'steps': ['Both vectors contain 4 entries. Count all features, including zero entries, to '
                'get the width used for scaling.',
                'The first pair gives 1 × 1 = 1. The coordinate products are [1, -1, 0, 0]. Each '
                'bar represents one product.',
                'Add the signed products from left to right. The successive totals are [1, 0, 0, '
                '0]. This score will compete with scores for other keys.',
                'The positive square root of 4 is about 2. Divide 0 by this factor only after '
                'summing. Keep full precision for the division.'],
      'answer': 'The scaled score for this fragment is approximately 0. This is a score before '
                'softmax.',
      'check': 'Multiply the unrounded score by the square root of 4. The product returns to 0. '
               'The positive divisor preserves the sign.'},
 14: {'title': 'Linking two events',
      'question': 'A toy timeline model scores a prior event against a current query. Use query '
                  '[0.5, -1] and key [2, -2]. Find their scaled score.',
      'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
      'substitution': r"s=\frac{0.5\cdot 2+(-1)\cdot (-2)}{\sqrt{2}}\approx 2.12132",
      'reading': 'The score equals the sum of the coordinate products divided by the square root '
                 'of 2.',
      'steps': ['Both vectors contain 2 entries. Count all features, including zero entries, to '
                'get the width used for scaling.',
                'The first pair gives 0.5 × 2 = 1. The coordinate products are [1, 2]. Each bar '
                'represents one product.',
                'Add the signed products from left to right. The successive totals are [1, 3]. '
                'This score will compete with scores for other keys.',
                'The positive square root of 2 is about 1.41421. Divide 3 by this factor only '
                'after summing. Keep full precision for the division.'],
      'answer': 'The scaled score for this event is approximately 2.12132. This is a score before '
                'softmax.',
      'check': 'Multiply the unrounded score by the square root of 2. The product returns to 3. '
               'The positive divisor preserves the sign.'},
 15: {'title': 'Looking up a product',
      'question': 'A search system compares a request with a single catalog key. Use query [0, 2, '
                  '1] and key [3, 1, 2]. Find their scaled score.',
      'notation': r"s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}",
      'substitution': r"s=\frac{0\cdot 3+2\cdot 1+1\cdot 2}{\sqrt{3}}\approx 2.3094",
      'reading': 'The score equals the sum of the coordinate products divided by the square root '
                 'of 3.',
      'steps': ['Both vectors contain 3 entries. Count all features, including zero entries, to '
                'get the width used for scaling.',
                'The first pair gives 0 × 3 = 0. The coordinate products are [0, 2, 2]. Each bar '
                'represents one product.',
                'Add the signed products from left to right. The successive totals are [0, 2, 4]. '
                'This score will compete with scores for other keys.',
                'The positive square root of 3 is about 1.73205. Divide 4 by this factor only '
                'after summing. Keep full precision for the division.'],
      'answer': 'The scaled score for this product is approximately 2.3094. This is a score before '
                'softmax.',
      'check': 'Multiply the unrounded score by the square root of 3. The product returns to 4. '
               'The positive divisor preserves the sign.'}}
