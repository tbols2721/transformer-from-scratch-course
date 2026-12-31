"""17   Euclidean norm

General notation
We say “The two-norm of v equals the square root of the sum of its squared coordinates.”

This example
We say “The length of (3, 4) equals the square root of 3 squared plus 4 squared, which equals 5.”

Goodfellow, Bengio & Courville, Deep Learning, §2.5
"""

SOURCE = "https://www.deeplearningbook.org/contents/linear_algebra.html"

CARD_NOTATION = (
    r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
    r"\Vert (3,4)\Vert_2=\sqrt{3^2+4^2}=5",
)


# %% 17.01  Two positive coordinates
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (2,1)\Vert_2=\sqrt{2^2+1^2}\approx 2.23607
# We say “The length of (2, 1) is the square root of the sum of 2 squared plus 1 squared.
# The length is about 2.23607.”
def example_01():
    """Find the length of [2, 1]."""
    import math
    v = [2, 1]
    result = math.sqrt(sum(x*x for x in v))
    return result


# %% 17.02  A negative first coordinate
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (-2,3)\Vert_2=\sqrt{(-2)^2+3^2}\approx 3.60555
# We say “The length of (negative 2, 3) is the square root of the sum of negative 2 squared
# plus 3 squared. The length is about 3.60555.”
def example_02():
    """Find the length of [-2, 3]."""
    import math
    v = [-2, 3]
    result = math.sqrt(sum(x*x for x in v))
    return result


# %% 17.03  One zero coordinate
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (0,5)\Vert_2=\sqrt{0^2+5^2}=5
# We say “The length of (0, 5) is the square root of the sum of 0 squared plus 5 squared.
# The length equals 5.”
def example_03():
    """Find the length of [0, 5]."""
    import math
    v = [0, 5]
    result = math.sqrt(sum(x*x for x in v))
    return result


# %% 17.04  A three-four pair
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (3,4)\Vert_2=\sqrt{3^2+4^2}=5
# We say “The length of (3, 4) is the square root of the sum of 3 squared plus 4 squared.
# The length equals 5.”
def example_04():
    """Find the length of [3, 4]."""
    import math
    v = [3, 4]
    result = math.sqrt(sum(x*x for x in v))
    return result


# %% 17.05  Three signed coordinates
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (1,-1,2)\Vert_2=\sqrt{1^2+(-1)^2+2^2}\approx 2.44949
# We say “The length of (1, negative 1, 2) is the square root of the sum of 1 squared plus
# negative 1 squared plus 2 squared. The length is about 2.44949.”
def example_05():
    """Find the length of [1, -1, 2]."""
    import math
    v = [1, -1, 2]
    result = math.sqrt(sum(x*x for x in v))
    return result


# %% 17.06  The zero vector
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (0,0)\Vert_2=\sqrt{0^2+0^2}=0
# We say “The length of (0, 0) is the square root of the sum of 0 squared plus 0 squared.
# The length equals 0.”
def example_06():
    """Find the length of [0, 0]."""
    import math
    v = [0, 0]
    result = math.sqrt(sum(x*x for x in v))
    return result


# %% 17.07  Fractional coordinates
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (0.5,1.5)\Vert_2=\sqrt{0.5^2+1.5^2}\approx 1.58114
# We say “The length of (0.5, 1.5) is the square root of the sum of 0.5 squared plus 1.5
# squared. The length is about 1.58114.”
def example_07():
    """Find the length of [0.5, 1.5]."""
    import math
    v = [0.5, 1.5]
    result = math.sqrt(sum(x*x for x in v))
    return result


# %% 17.08  Two negative coordinates
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (-3,-4)\Vert_2=\sqrt{(-3)^2+(-4)^2}=5
# We say “The length of (negative 3, negative 4) is the square root of the sum of negative 3
# squared plus negative 4 squared. The length equals 5.”
def example_08():
    """Find the length of [-3, -4]."""
    import math
    v = [-3, -4]
    result = math.sqrt(sum(x*x for x in v))
    return result


# %% 17.09  Four coordinates
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (2,2,2,2)\Vert_2=\sqrt{2^2+2^2+2^2+2^2}=4
# We say “The length of (2, 2, 2, 2) is the square root of the sum of 2 squared plus 2
# squared plus 2 squared plus 2 squared. The length equals 4.”
def example_09():
    """Find the length of [2, 2, 2, 2]."""
    import math
    v = [2, 2, 2, 2]
    result = math.sqrt(sum(x*x for x in v))
    return result


# %% 17.10  Width one
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (5)\Vert_2=\sqrt{5^2}=5
# We say “The length of (5) is the square root of the sum of 5 squared. The length equals
# 5.”
def example_10():
    """Find the length of [5]."""
    import math
    v = [5]
    result = math.sqrt(sum(x*x for x in v))
    return result


# %% 17.11  Shortest walk
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (3,4)\Vert_2=\sqrt{3^2+4^2}=5
# We say “The length of (3, 4) is the square root of the sum of 3 squared plus 4 squared.
# The length equals 5.”
def example_11():
    """Walk 3 m east and 4 m north. Find straight-line displacement. Find the length of [3, 4]."""
    import math
    v = [3, 4]
    result = math.sqrt(sum(x*x for x in v))
    return result


# %% 17.12  Image offset
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (6,8)\Vert_2=\sqrt{6^2+8^2}=10
# We say “The length of (6, 8) is the square root of the sum of 6 squared plus 8 squared.
# The length equals 10.”
def example_12():
    """A cursor moves 6 pixels across and 8 down. Find the diagonal distance. Find the length of [6, 8]."""
    import math
    v = [6, 8]
    result = math.sqrt(sum(x*x for x in v))
    return result


# %% 17.13  Room diagonal
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (2,3,6)\Vert_2=\sqrt{2^2+3^2+6^2}=7
# We say “The length of (2, 3, 6) is the square root of the sum of 2 squared plus 3 squared
# plus 6 squared. The length equals 7.”
def example_13():
    """The perpendicular sides of a room are 2, 3 and 6 meters. Find the length of [2, 3, 6]."""
    import math
    v = [2, 3, 6]
    result = math.sqrt(sum(x*x for x in v))
    return result


# %% 17.14  Ramp length
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (5,12)\Vert_2=\sqrt{5^2+12^2}=13
# We say “The length of (5, 12) is the square root of the sum of 5 squared plus 12 squared.
# The length equals 13.”
def example_14():
    """A ramp rises 5 ft over 12 horizontal feet. Find its length. Find the length of [5, 12]."""
    import math
    v = [5, 12]
    result = math.sqrt(sum(x*x for x in v))
    return result


# %% 17.15  Residual magnitude
# General notation  \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum from c equals 1 through D of
# the square of v sub c.”
# This example      \Vert (1,-2,2)\Vert_2=\sqrt{1^2+(-2)^2+2^2}=3
# We say “The length of (1, negative 2, 2) is the square root of the sum of 1 squared plus
# negative 2 squared plus 2 squared. The length equals 3.”
def example_15():
    """Three signed measurement errors share the same units. Find their combined Euclidean norm. Find the length of [1, -2, 2]."""
    import math
    v = [1, -2, 2]
    result = math.sqrt(sum(x*x for x in v))
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Two positive coordinates',
     'question': 'Find the length of [2, 1].',
     'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
     'substitution': r"\Vert (2,1)\Vert_2=\sqrt{2^2+1^2}\approx 2.23607",
     'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 2 × 2 = 4.',
               'Continue in order. 1 × 1 = 1.',
               'Add the products. The running totals are [4, 5]. Take the square root because we '
               'computed a squared length.',
               'The segment from the origin to [2, 1] has length 2.23607. Use the same scale on '
               'both axes.'],
     'answer': 'The result is 2.23607.',
     'check': 'Squaring the unrounded length gives 5. The length must be at least the largest '
              'absolute entry, 2.'},
 2: {'title': 'A negative first coordinate',
     'question': 'Find the length of [-2, 3].',
     'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
     'substitution': r"\Vert (-2,3)\Vert_2=\sqrt{(-2)^2+3^2}\approx 3.60555",
     'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute (-2) × (-2) = 4.',
               'Continue in order. 3 × 3 = 9.',
               'Add the products. The running totals are [4, 13]. Take the square root because we '
               'computed a squared length.',
               'The segment from the origin to [-2, 3] has length 3.60555. Use the same scale on '
               'both axes.'],
     'answer': 'The result is 3.60555.',
     'check': 'Squaring the unrounded length gives 13. The length must be at least the largest '
              'absolute entry, 3.'},
 3: {'title': 'One zero coordinate',
     'question': 'Find the length of [0, 5].',
     'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
     'substitution': r"\Vert (0,5)\Vert_2=\sqrt{0^2+5^2}=5",
     'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 0 × 0 = 0.',
               'Continue in order. 5 × 5 = 25.',
               'Add the products. The running totals are [0, 25]. Take the square root because we '
               'computed a squared length.',
               'The segment from the origin to [0, 5] has length 5. Use the same scale on both '
               'axes.'],
     'answer': 'The result is 5.',
     'check': 'Squaring the unrounded length gives 25. The length must be at least the largest '
              'absolute entry, 5.'},
 4: {'title': 'A three-four pair',
     'question': 'Find the length of [3, 4].',
     'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
     'substitution': r"\Vert (3,4)\Vert_2=\sqrt{3^2+4^2}=5",
     'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 3 × 3 = 9.',
               'Continue in order. 4 × 4 = 16.',
               'Add the products. The running totals are [9, 25]. Take the square root because we '
               'computed a squared length.',
               'The segment from the origin to [3, 4] has length 5. Use the same scale on both '
               'axes.'],
     'answer': 'The result is 5.',
     'check': 'Squaring the unrounded length gives 25. The length must be at least the largest '
              'absolute entry, 4.'},
 5: {'title': 'Three signed coordinates',
     'question': 'Find the length of [1, -1, 2].',
     'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
     'substitution': r"\Vert (1,-1,2)\Vert_2=\sqrt{1^2+(-1)^2+2^2}\approx 2.44949",
     'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
     'steps': ['There are 3 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 1 × 1 = 1.',
               'Continue in order. (-1) × (-1) = 1. 2 × 2 = 4.',
               'Add the products. The running totals are [1, 2, 6]. Take the square root because '
               'we computed a squared length.',
               'Read the first bar at position 1. Its height is 1. Each bar gives a squared '
               'component. Add all heights before taking the square root.'],
     'answer': 'The result is 2.44949.',
     'check': 'Squaring the unrounded length gives 6. The length must be at least the largest '
              'absolute entry, 2.'},
 6: {'title': 'The zero vector',
     'question': 'Find the length of [0, 0].',
     'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
     'substitution': r"\Vert (0,0)\Vert_2=\sqrt{0^2+0^2}=0",
     'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 0 × 0 = 0.',
               'Continue in order. 0 × 0 = 0.',
               'Add the products. The running totals are [0, 0]. Take the square root because we '
               'computed a squared length.',
               'Both coordinates vanish. The endpoint lies at the origin. A segment of length zero '
               'appears as a dot.'],
     'answer': 'The result is 0.',
     'check': 'Squaring the unrounded length gives 0. The length must be at least the largest '
              'absolute entry, 0.'},
 7: {'title': 'Fractional coordinates',
     'question': 'Find the length of [0.5, 1.5].',
     'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
     'substitution': r"\Vert (0.5,1.5)\Vert_2=\sqrt{0.5^2+1.5^2}\approx 1.58114",
     'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 0.5 × 0.5 = 0.25.',
               'Continue in order. 1.5 × 1.5 = 2.25.',
               'Add the products. The running totals are [0.25, 2.5]. Take the square root because '
               'we computed a squared length.',
               'The segment from the origin to [0.5, 1.5] has length 1.58114. Use the same scale '
               'on both axes.'],
     'answer': 'The result is 1.58114.',
     'check': 'Squaring the unrounded length gives 2.5. The length must be at least the largest '
              'absolute entry, 1.5.'},
 8: {'title': 'Two negative coordinates',
     'question': 'Find the length of [-3, -4].',
     'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
     'substitution': r"\Vert (-3,-4)\Vert_2=\sqrt{(-3)^2+(-4)^2}=5",
     'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
     'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute (-3) × (-3) = 9.',
               'Continue in order. (-4) × (-4) = 16.',
               'Add the products. The running totals are [9, 25]. Take the square root because we '
               'computed a squared length.',
               'The segment from the origin to [-3, -4] has length 5. Use the same scale on both '
               'axes.'],
     'answer': 'The result is 5.',
     'check': 'Squaring the unrounded length gives 25. The length must be at least the largest '
              'absolute entry, 4.'},
 9: {'title': 'Four coordinates',
     'question': 'Find the length of [2, 2, 2, 2].',
     'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
     'substitution': r"\Vert (2,2,2,2)\Vert_2=\sqrt{2^2+2^2+2^2+2^2}=4",
     'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
     'steps': ['There are 4 coordinates. Pair entries only at the same position. Check that the '
               'widths agree.',
               'The first coordinate has Python index 0. Compute 2 × 2 = 4.',
               'Continue in order. 2 × 2 = 4. 2 × 2 = 4. 2 × 2 = 4.',
               'Add the products. The running totals are [4, 8, 12, 16]. Take the square root '
               'because we computed a squared length.',
               'Read the first bar at position 1. Its height is 4. Each bar gives a squared '
               'component. Add all heights before taking the square root.'],
     'answer': 'The result is 4.',
     'check': 'Squaring the unrounded length gives 16. The length must be at least the largest '
              'absolute entry, 2.'},
 10: {'title': 'Width one',
      'question': 'Find the length of [5].',
      'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
      'substitution': r"\Vert (5)\Vert_2=\sqrt{5^2}=5",
      'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
      'steps': ['There are 1 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 5 × 5 = 25.',
                'Width one leaves no further pairs. The sole coordinate already accounts for the '
                'whole input.',
                'Add the products. The running totals are [25]. Take the square root because we '
                'computed a squared length.',
                'Read the first bar at position 1. Its height is 25. Each bar gives a squared '
                'component. Add all heights before taking the square root.'],
      'answer': 'The result is 5.',
      'check': 'Squaring the unrounded length gives 25. The length must be at least the largest '
               'absolute entry, 5.'},
 11: {'title': 'Shortest walk',
      'question': 'Walk 3 m east and 4 m north. Find straight-line displacement. Find the length '
                  'of [3, 4].',
      'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
      'substitution': r"\Vert (3,4)\Vert_2=\sqrt{3^2+4^2}=5",
      'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
      'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 3 × 3 = 9.',
                'Continue in order. 4 × 4 = 16.',
                'Add the products. The running totals are [9, 25]. Take the square root because we '
                'computed a squared length.',
                'The segment from the origin to [3, 4] has length 5. Use the same scale on both '
                'axes.'],
      'answer': 'The result is 5 m.',
      'check': 'Squaring the unrounded length gives 25. The length must be at least the largest '
               'absolute entry, 4.'},
 12: {'title': 'Image offset',
      'question': 'A cursor moves 6 pixels across and 8 down. Find the diagonal distance. Find the '
                  'length of [6, 8].',
      'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
      'substitution': r"\Vert (6,8)\Vert_2=\sqrt{6^2+8^2}=10",
      'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
      'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 6 × 6 = 36.',
                'Continue in order. 8 × 8 = 64.',
                'Add the products. The running totals are [36, 100]. Take the square root because '
                'we computed a squared length.',
                'The segment from the origin to [6, 8] has length 10. Use the same scale on both '
                'axes.'],
      'answer': 'The result is 10 pixels.',
      'check': 'Squaring the unrounded length gives 100. The length must be at least the largest '
               'absolute entry, 8.'},
 13: {'title': 'Room diagonal',
      'question': 'The perpendicular sides of a room are 2, 3 and 6 meters. Find the length of [2, '
                  '3, 6].',
      'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
      'substitution': r"\Vert (2,3,6)\Vert_2=\sqrt{2^2+3^2+6^2}=7",
      'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
      'steps': ['There are 3 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 2 × 2 = 4.',
                'Continue in order. 3 × 3 = 9. 6 × 6 = 36.',
                'Add the products. The running totals are [4, 13, 49]. Take the square root '
                'because we computed a squared length.',
                'Read the first bar at position 1. Its height is 4. Each bar gives a squared '
                'component. Add all heights before taking the square root.'],
      'answer': 'The result is 7 m.',
      'check': 'Squaring the unrounded length gives 49. The length must be at least the largest '
               'absolute entry, 6.'},
 14: {'title': 'Ramp length',
      'question': 'A ramp rises 5 ft over 12 horizontal feet. Find its length. Find the length of '
                  '[5, 12].',
      'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
      'substitution': r"\Vert (5,12)\Vert_2=\sqrt{5^2+12^2}=13",
      'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
      'steps': ['There are 2 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 5 × 5 = 25.',
                'Continue in order. 12 × 12 = 144.',
                'Add the products. The running totals are [25, 169]. Take the square root because '
                'we computed a squared length.',
                'The segment from the origin to [5, 12] has length 13. Use the same scale on both '
                'axes.'],
      'answer': 'The result is 13 ft.',
      'check': 'Squaring the unrounded length gives 169. The length must be at least the largest '
               'absolute entry, 12.'},
 15: {'title': 'Residual magnitude',
      'question': 'Three signed measurement errors share the same units. Find their combined '
                  'Euclidean norm. Find the length of [1, -2, 2].',
      'notation': r"\Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}",
      'substitution': r"\Vert (1,-2,2)\Vert_2=\sqrt{1^2+(-2)^2+2^2}=3",
      'reading': 'Square each coordinate, add the squares, then take the nonnegative square root.',
      'steps': ['There are 3 coordinates. Pair entries only at the same position. Check that the '
                'widths agree.',
                'The first coordinate has Python index 0. Compute 1 × 1 = 1.',
                'Continue in order. (-2) × (-2) = 4. 2 × 2 = 4.',
                'Add the products. The running totals are [1, 5, 9]. Take the square root because '
                'we computed a squared length.',
                'Read the first bar at position 1. Its height is 1. Each bar gives a squared '
                'component. Add all heights before taking the square root.'],
      'answer': 'The result is 3 mm.',
      'check': 'Squaring the unrounded length gives 9. The length must be at least the largest '
               'absolute entry, 2.'}}
