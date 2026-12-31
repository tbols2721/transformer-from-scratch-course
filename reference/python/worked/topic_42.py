"""42   Fourier series

General notation
We say “S sub capital N of x equals a sub zero over two plus the sum, for n from one through capital N, of a sub n times cosine of n x plus b sub n times sine of n x.”

This example
We say “S sub 2 at pi over 4 is sine of pi over 4 plus 0.5 times sine of pi over 2. The result is about 1.20711.”

NIST Digital Library of Mathematical Functions, §1.8(i), Eq. (1.8.1) and §1.8(ii)
"""

SOURCE = "https://dlmf.nist.gov/1.8"

CARD_NOTATION = (
    r"S_N(x)=\frac{a_0}{2}+\sum_{n=1}^N(a_n\cos(nx)+b_n\sin(nx))",
    r"S_2(\pi/4)=\sin(\pi/4)+0.5\sin(\pi/2)\approx1.20711",
)


# %% 42.01  Cosine at zero
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(0)=\cos(0)=1
# We say “S sub 2 at 0 equals cosine of (0). The height equals 1.”
def example_01():
    """Evaluate cos(x) at x = 0π radians."""
    from math import pi, cos, sin
    x = 0*pi
    first = 1*cos(x) + 0*sin(x)
    second = 0*cos(2*x) + 0*sin(2*x)
    result = 0 + first + second
    return result


# %% 42.02  Sine at a quarter turn
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(\pi/2)=\sin(\pi/2)=1
# We say “S sub 2 at pi over 2 equals sine of (pi over 2). The height equals 1.”
def example_02():
    """Evaluate sin(x) at x = 0.5π radians."""
    from math import pi, cos, sin
    x = 0.5*pi
    first = 0*cos(x) + 1*sin(x)
    second = 0*cos(2*x) + 0*sin(2*x)
    result = 0 + first + second
    return result


# %% 42.03  Shifted cosine
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(\pi)=1+\cos(\pi)=0
# We say “S sub 2 at pi equals 1 plus cosine of (pi). The height equals 0.”
def example_03():
    """Evaluate 1 + cos(x) at x = 1π radians."""
    from math import pi, cos, sin
    x = 1*pi
    first = 1*cos(x) + 0*sin(x)
    second = 0*cos(2*x) + 0*sin(2*x)
    result = 1 + first + second
    return result


# %% 42.04  Two cosine cycles
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(\pi/2)=\cos(\pi)=-1
# We say “S sub 2 at pi over 2 equals cosine of (pi). The height equals negative 1.”
def example_04():
    """Evaluate cos(2x) at x = 0.5π radians."""
    from math import pi, cos, sin
    x = 0.5*pi
    first = 0*cos(x) + 0*sin(x)
    second = 1*cos(2*x) + 0*sin(2*x)
    result = 0 + first + second
    return result


# %% 42.05  Two sine cycles
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(\pi/4)=\sin(\pi/2)=1
# We say “S sub 2 at pi over 4 equals sine of (pi over 2). The height equals 1.”
def example_05():
    """Evaluate sin(2x) at x = 0.25π radians."""
    from math import pi, cos, sin
    x = 0.25*pi
    first = 0*cos(x) + 0*sin(x)
    second = 0*cos(2*x) + 1*sin(2*x)
    result = 0 + first + second
    return result


# %% 42.06  Combine two sine waves
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(\pi/4)=\sin(\pi/4)+0.5\sin(\pi/2)\approx 1.20711
# We say “S sub 2 at pi over 4 equals sine of (pi over 4) plus 0.5 sine of (pi over 2). The
# height is about 1.20711.”
def example_06():
    """Evaluate sin(x) + 0.5sin(2x) at x = 0.25π radians."""
    from math import pi, cos, sin
    x = 0.25*pi
    first = 0*cos(x) + 1*sin(x)
    second = 0*cos(2*x) + 0.5*sin(2*x)
    result = 0 + first + second
    return result


# %% 42.07  Harmonics cancel
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(0)=\cos(0)-\cos(0)=0
# We say “S sub 2 at 0 equals cosine of (0) minus cosine of (0). The height equals 0.”
def example_07():
    """Evaluate cos(x) − cos(2x) at x = 0π radians."""
    from math import pi, cos, sin
    x = 0*pi
    first = 1*cos(x) + 0*sin(x)
    second = -1*cos(2*x) + 0*sin(2*x)
    result = 0 + first + second
    return result


# %% 42.08  Pure mean
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(\pi)=2
# We say “S sub 2 at pi equals 2.”
def example_08():
    """Evaluate 2 at x = 1π radians."""
    from math import pi, cos, sin
    x = 1*pi
    first = 0*cos(x) + 0*sin(x)
    second = 0*cos(2*x) + 0*sin(2*x)
    result = 2 + first + second
    return result


# %% 42.09  Signed angle
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(-\pi/4)=\cos(-\pi/4)+\sin(-\pi/4)=0
# We say “S sub 2 at negative pi over 4 equals cosine of (negative pi over 4) plus sine of
# (negative pi over 4). The height equals 0.”
def example_09():
    """Evaluate cos(x) + sin(x) at x = -0.25π radians."""
    from math import pi, cos, sin
    x = -0.25*pi
    first = 1*cos(x) + 1*sin(x)
    second = 0*cos(2*x) + 0*sin(2*x)
    result = 0 + first + second
    return result


# %% 42.10  One full turn
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(2\pi)=1+\sin(2\pi)+0.5\cos(4\pi)=1.5
# We say “S sub 2 at 2 pi equals 1 plus sine of (2 pi) plus 0.5 cosine of (4 pi). The height
# equals 1.5.”
def example_10():
    """Evaluate 1 + sin(x) + 0.5cos(2x) at x = 2π radians."""
    from math import pi, cos, sin
    x = 2*pi
    first = 0*cos(x) + 1*sin(x)
    second = 0.5*cos(2*x) + 0*sin(2*x)
    result = 1 + first + second
    return result


# %% 42.11  Daily temperature
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(\pi/2)=20+4\cos(\pi/2)+\cos(\pi)=19
# We say “S sub 2 at pi over 2 equals 20 plus 4 cosine of (pi over 2) plus cosine of (pi).
# The height equals 19.”
def example_11():
    """A toy weather curve uses one turn per 24 hours. Evaluate it 6 hours into the cycle. Evaluate 20 + 4cos(x) + cos(2x) at x = 0.5π radians."""
    from math import pi, cos, sin
    x = 0.5*pi
    first = 4*cos(x) + 0*sin(x)
    second = 1*cos(2*x) + 0*sin(2*x)
    result = 20 + first + second
    return result


# %% 42.12  Daily requests
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(\pi/4)=100+20\sin(\pi/4)+10\sin(\pi/2)\approx 124.142
# We say “S sub 2 at pi over 4 equals 100 plus 20 sine of (pi over 4) plus 10 sine of (pi
# over 2). The height is about 124.142.”
def example_12():
    """A traffic model uses one turn per day. Estimate the rate after 3 hours. Evaluate 100 + 20sin(x) + 10sin(2x) at x = 0.25π radians."""
    from math import pi, cos, sin
    x = 0.25*pi
    first = 0*cos(x) + 20*sin(x)
    second = 0*cos(2*x) + 10*sin(2*x)
    result = 100 + first + second
    return result


# %% 42.13  Wheel wobble
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(\pi)=5+2\cos(\pi)-\cos(2\pi)=2
# We say “S sub 2 at pi equals 5 plus 2 cosine of (pi) minus cosine of (2 pi). The height
# equals 2.”
def example_13():
    """A displacement gauge follows a wheel through a half turn. Evaluate 5 + 2cos(x) − cos(2x) at x = 1π radians."""
    from math import pi, cos, sin
    x = 1*pi
    first = 2*cos(x) + 0*sin(x)
    second = -1*cos(2*x) + 0*sin(2*x)
    result = 5 + first + second
    return result


# %% 42.14  Tide model
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(3\pi/2)=10+\cos(3\pi/2)+2\sin(3\pi/2)=8
# We say “S sub 2 at 3 pi over 2 equals 10 plus cosine of (3 pi over 2) plus 2 sine of (3 pi
# over 2). The height equals 8.”
def example_14():
    """A toy water-level model has completed three quarters of a cycle. Evaluate 10 + cos(x) + 2sin(x) at x = 1.5π radians."""
    from math import pi, cos, sin
    x = 1.5*pi
    first = 1*cos(x) + 2*sin(x)
    second = 0*cos(2*x) + 0*sin(2*x)
    result = 10 + first + second
    return result


# %% 42.15  Power demand
# General notation  S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)
# We say “S sub 2 of x equals c plus the sum from n equals 1 through 2 of a sub n times
# cosine of n x plus b sub n times sine of n x.”
# This example      S_2(0)=50+8\sin(0)+2\cos(0)=52
# We say “S sub 2 at 0 equals 50 plus 8 sine of (0) plus 2 cosine of (0). The height equals
# 52.”
def example_15():
    """Read a periodic demand model at the start of its cycle. Evaluate 50 + 8sin(x) + 2cos(2x) at x = 0π radians."""
    from math import pi, cos, sin
    x = 0*pi
    first = 0*cos(x) + 8*sin(x)
    second = 2*cos(2*x) + 0*sin(2*x)
    result = 50 + first + second
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Cosine at zero',
     'question': 'Evaluate cos(x) at x = 0π radians.',
     'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
     'substitution': r"S_2(0)=\cos(0)=1",
     'reading': 'Start at the mean 0. Add the contributions at the fundamental frequency and twice '
                'that frequency.',
     'steps': ['One cycle spans 2π radians. The input equals 0 turns. Its angle in radians is '
               'approximately 0.',
               'The constant term is 0. In the reference convention this is a sub zero divided by '
               'two, so a sub zero is 0. Missing wave terms have weight zero.',
               'The first wave uses x. Compute 1 × 1 + 0 × 0 ≈ 1. The factors after the '
               'multiplication signs are cosine and sine.',
               'Double the angle before taking cosine and sine again. The second contribution is 0 '
               '× 1 + 0 × 0 ≈ 0.',
               'Add the mean and the two signed contributions. 0 + 1 + 0 ≈ 1. The marked point '
               'lies on the combined curve.'],
     'answer': 'The value is approximately 1.',
     'check': 'Advance one full turn. The same formula at x = 2π gives 1 again. Floating-point '
              'trig values can include small residuals.'},
 2: {'title': 'Sine at a quarter turn',
     'question': 'Evaluate sin(x) at x = 0.5π radians.',
     'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
     'substitution': r"S_2(\pi/2)=\sin(\pi/2)=1",
     'reading': 'Start at the mean 0. Add the contributions at the fundamental frequency and twice '
                'that frequency.',
     'steps': ['One cycle spans 2π radians. The input equals 0.25 turns. Its angle in radians is '
               'approximately 1.5708.',
               'The constant term is 0. In the reference convention this is a sub zero divided by '
               'two, so a sub zero is 0. Missing wave terms have weight zero.',
               'The first wave uses x. Compute 0 × 0 + 1 × 1 ≈ 1. The factors after the '
               'multiplication signs are cosine and sine.',
               'Double the angle before taking cosine and sine again. The second contribution is 0 '
               '× (-1) + 0 × 0 ≈ 0.',
               'Add the mean and the two signed contributions. 0 + 1 + 0 ≈ 1. The marked point '
               'lies on the combined curve.'],
     'answer': 'The value is approximately 1.',
     'check': 'Advance one full turn. The same formula at x = 2.5π gives 1 again. Floating-point '
              'trig values can include small residuals.'},
 3: {'title': 'Shifted cosine',
     'question': 'Evaluate 1 + cos(x) at x = 1π radians.',
     'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
     'substitution': r"S_2(\pi)=1+\cos(\pi)=0",
     'reading': 'Start at the mean 1. Add the contributions at the fundamental frequency and twice '
                'that frequency.',
     'steps': ['One cycle spans 2π radians. The input equals 0.5 turns. Its angle in radians is '
               'approximately 3.14159.',
               'The constant term is 1. In the reference convention this is a sub zero divided by '
               'two, so a sub zero is 2. Missing wave terms have weight zero.',
               'The first wave uses x. Compute 1 × (-1) + 0 × 0 ≈ -1. The factors after the '
               'multiplication signs are cosine and sine.',
               'Double the angle before taking cosine and sine again. The second contribution is 0 '
               '× 1 + 0 × (0) ≈ 0.',
               'Add the mean and the two signed contributions. 1 + (-1) + 0 ≈ 0. The marked point '
               'lies on the combined curve.'],
     'answer': 'The value is approximately 0.',
     'check': 'Advance one full turn. The same formula at x = 3π gives 0 again. Floating-point '
              'trig values can include small residuals.'},
 4: {'title': 'Two cosine cycles',
     'question': 'Evaluate cos(2x) at x = 0.5π radians.',
     'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
     'substitution': r"S_2(\pi/2)=\cos(\pi)=-1",
     'reading': 'Start at the mean 0. Add the contributions at the fundamental frequency and twice '
                'that frequency.',
     'steps': ['One cycle spans 2π radians. The input equals 0.25 turns. Its angle in radians is '
               'approximately 1.5708.',
               'The constant term is 0. In the reference convention this is a sub zero divided by '
               'two, so a sub zero is 0. Missing wave terms have weight zero.',
               'The first wave uses x. Compute 0 × 0 + 0 × 1 ≈ 0. The factors after the '
               'multiplication signs are cosine and sine.',
               'Double the angle before taking cosine and sine again. The second contribution is 1 '
               '× (-1) + 0 × 0 ≈ -1.',
               'Add the mean and the two signed contributions. 0 + 0 + (-1) ≈ -1. The marked point '
               'lies on the combined curve.'],
     'answer': 'The value is approximately -1.',
     'check': 'Advance one full turn. The same formula at x = 2.5π gives -1 again. Floating-point '
              'trig values can include small residuals.'},
 5: {'title': 'Two sine cycles',
     'question': 'Evaluate sin(2x) at x = 0.25π radians.',
     'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
     'substitution': r"S_2(\pi/4)=\sin(\pi/2)=1",
     'reading': 'Start at the mean 0. Add the contributions at the fundamental frequency and twice '
                'that frequency.',
     'steps': ['One cycle spans 2π radians. The input equals 0.125 turns. Its angle in radians is '
               'approximately 0.785398.',
               'The constant term is 0. In the reference convention this is a sub zero divided by '
               'two, so a sub zero is 0. Missing wave terms have weight zero.',
               'The first wave uses x. Compute 0 × 0.707107 + 0 × 0.707107 ≈ 0. The factors after '
               'the multiplication signs are cosine and sine.',
               'Double the angle before taking cosine and sine again. The second contribution is 0 '
               '× 0 + 1 × 1 ≈ 1.',
               'Add the mean and the two signed contributions. 0 + 0 + 1 ≈ 1. The marked point '
               'lies on the combined curve.'],
     'answer': 'The value is approximately 1.',
     'check': 'Advance one full turn. The same formula at x = 2.25π gives 1 again. Floating-point '
              'trig values can include small residuals.'},
 6: {'title': 'Combine two sine waves',
     'question': 'Evaluate sin(x) + 0.5sin(2x) at x = 0.25π radians.',
     'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
     'substitution': r"S_2(\pi/4)=\sin(\pi/4)+0.5\sin(\pi/2)\approx 1.20711",
     'reading': 'Start at the mean 0. Add the contributions at the fundamental frequency and twice '
                'that frequency.',
     'steps': ['One cycle spans 2π radians. The input equals 0.125 turns. Its angle in radians is '
               'approximately 0.785398.',
               'The constant term is 0. In the reference convention this is a sub zero divided by '
               'two, so a sub zero is 0. Missing wave terms have weight zero.',
               'The first wave uses x. Compute 0 × 0.707107 + 1 × 0.707107 ≈ 0.707107. The factors '
               'after the multiplication signs are cosine and sine.',
               'Double the angle before taking cosine and sine again. The second contribution is 0 '
               '× 0 + 0.5 × 1 ≈ 0.5.',
               'Add the mean and the two signed contributions. 0 + 0.707107 + 0.5 ≈ 1.20711. The '
               'marked point lies on the combined curve.'],
     'answer': 'The value is approximately 1.20711.',
     'check': 'Advance one full turn. The same formula at x = 2.25π gives 1.20711 again. '
              'Floating-point trig values can include small residuals.'},
 7: {'title': 'Harmonics cancel',
     'question': 'Evaluate cos(x) − cos(2x) at x = 0π radians.',
     'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
     'substitution': r"S_2(0)=\cos(0)-\cos(0)=0",
     'reading': 'Start at the mean 0. Add the contributions at the fundamental frequency and twice '
                'that frequency.',
     'steps': ['One cycle spans 2π radians. The input equals 0 turns. Its angle in radians is '
               'approximately 0.',
               'The constant term is 0. In the reference convention this is a sub zero divided by '
               'two, so a sub zero is 0. Missing wave terms have weight zero.',
               'The first wave uses x. Compute 1 × 1 + 0 × 0 ≈ 1. The factors after the '
               'multiplication signs are cosine and sine.',
               'Double the angle before taking cosine and sine again. The second contribution is '
               '-1 × 1 + 0 × 0 ≈ -1.',
               'Add the mean and the two signed contributions. 0 + 1 + (-1) ≈ 0. The marked point '
               'lies on the combined curve.'],
     'answer': 'The value is approximately 0.',
     'check': 'Advance one full turn. The same formula at x = 2π gives 0 again. Floating-point '
              'trig values can include small residuals.'},
 8: {'title': 'Pure mean',
     'question': 'Evaluate 2 at x = 1π radians.',
     'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
     'substitution': r"S_2(\pi)=2",
     'reading': 'Start at the mean 2. Add the contributions at the fundamental frequency and twice '
                'that frequency.',
     'steps': ['One cycle spans 2π radians. The input equals 0.5 turns. Its angle in radians is '
               'approximately 3.14159.',
               'The constant term is 2. In the reference convention this is a sub zero divided by '
               'two, so a sub zero is 4. Missing wave terms have weight zero.',
               'The first wave uses x. Compute 0 × (-1) + 0 × 0 ≈ 0. The factors after the '
               'multiplication signs are cosine and sine.',
               'Double the angle before taking cosine and sine again. The second contribution is 0 '
               '× 1 + 0 × (0) ≈ 0.',
               'Add the mean and the two signed contributions. 2 + 0 + 0 ≈ 2. The marked point '
               'lies on the combined curve.'],
     'answer': 'The value is approximately 2.',
     'check': 'Advance one full turn. The same formula at x = 3π gives 2 again. Floating-point '
              'trig values can include small residuals.'},
 9: {'title': 'Signed angle',
     'question': 'Evaluate cos(x) + sin(x) at x = -0.25π radians.',
     'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
     'substitution': r"S_2(-\pi/4)=\cos(-\pi/4)+\sin(-\pi/4)=0",
     'reading': 'Start at the mean 0. Add the contributions at the fundamental frequency and twice '
                'that frequency.',
     'steps': ['One cycle spans 2π radians. The input equals -0.125 turns. Its angle in radians is '
               'approximately -0.785398.',
               'The constant term is 0. In the reference convention this is a sub zero divided by '
               'two, so a sub zero is 0. Missing wave terms have weight zero.',
               'The first wave uses x. Compute 1 × 0.707107 + 1 × (-0.707107) ≈ 0. The factors '
               'after the multiplication signs are cosine and sine.',
               'Double the angle before taking cosine and sine again. The second contribution is 0 '
               '× 0 + 0 × (-1) ≈ 0.',
               'Add the mean and the two signed contributions. 0 + 0 + 0 ≈ 0. The marked point '
               'lies on the combined curve.'],
     'answer': 'The value is approximately 0.',
     'check': 'Advance one full turn. The same formula at x = 1.75π gives 0 again. Floating-point '
              'trig values can include small residuals.'},
 10: {'title': 'One full turn',
      'question': 'Evaluate 1 + sin(x) + 0.5cos(2x) at x = 2π radians.',
      'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
      'substitution': r"S_2(2\pi)=1+\sin(2\pi)+0.5\cos(4\pi)=1.5",
      'reading': 'Start at the mean 1. Add the contributions at the fundamental frequency and '
                 'twice that frequency.',
      'steps': ['One cycle spans 2π radians. The input equals 1 turns. Its angle in radians is '
                'approximately 6.28319.',
                'The constant term is 1. In the reference convention this is a sub zero divided by '
                'two, so a sub zero is 2. Missing wave terms have weight zero.',
                'The first wave uses x. Compute 0 × 1 + 1 × (0) ≈ 0. The factors after the '
                'multiplication signs are cosine and sine.',
                'Double the angle before taking cosine and sine again. The second contribution is '
                '0.5 × 1 + 0 × (0) ≈ 0.5.',
                'Add the mean and the two signed contributions. 1 + (0) + 0.5 ≈ 1.5. The marked '
                'point lies on the combined curve.'],
      'answer': 'The value is approximately 1.5.',
      'check': 'Advance one full turn. The same formula at x = 4π gives 1.5 again. Floating-point '
               'trig values can include small residuals.'},
 11: {'title': 'Daily temperature',
      'question': 'A toy weather curve uses one turn per 24 hours. Evaluate it 6 hours into the '
                  'cycle. Evaluate 20 + 4cos(x) + cos(2x) at x = 0.5π radians.',
      'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
      'substitution': r"S_2(\pi/2)=20+4\cos(\pi/2)+\cos(\pi)=19",
      'reading': 'Start at the mean 20. Add the contributions at the fundamental frequency and '
                 'twice that frequency.',
      'steps': ['One cycle spans 2π radians. The input equals 0.25 turns. Its angle in radians is '
                'approximately 1.5708.',
                'The constant term is 20. In the reference convention this is a sub zero divided '
                'by two, so a sub zero is 40. Missing wave terms have weight zero.',
                'The first wave uses x. Compute 4 × 0 + 0 × 1 ≈ 0. The factors after the '
                'multiplication signs are cosine and sine.',
                'Double the angle before taking cosine and sine again. The second contribution is '
                '1 × (-1) + 0 × 0 ≈ -1.',
                'Add the mean and the two signed contributions. 20 + 0 + (-1) ≈ 19. The marked '
                'point lies on the combined curve.'],
      'answer': 'The value is approximately 19 °C.',
      'check': 'Advance one full turn. The same formula at x = 2.5π gives 19 again. Floating-point '
               'trig values can include small residuals.'},
 12: {'title': 'Daily requests',
      'question': 'A traffic model uses one turn per day. Estimate the rate after 3 hours. '
                  'Evaluate 100 + 20sin(x) + 10sin(2x) at x = 0.25π radians.',
      'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
      'substitution': r"S_2(\pi/4)=100+20\sin(\pi/4)+10\sin(\pi/2)\approx 124.142",
      'reading': 'Start at the mean 100. Add the contributions at the fundamental frequency and '
                 'twice that frequency.',
      'steps': ['One cycle spans 2π radians. The input equals 0.125 turns. Its angle in radians is '
                'approximately 0.785398.',
                'The constant term is 100. In the reference convention this is a sub zero divided '
                'by two, so a sub zero is 200. Missing wave terms have weight zero.',
                'The first wave uses x. Compute 0 × 0.707107 + 20 × 0.707107 ≈ 14.1421. The '
                'factors after the multiplication signs are cosine and sine.',
                'Double the angle before taking cosine and sine again. The second contribution is '
                '0 × 0 + 10 × 1 ≈ 10.',
                'Add the mean and the two signed contributions. 100 + 14.1421 + 10 ≈ 124.142. The '
                'marked point lies on the combined curve.'],
      'answer': 'The value is approximately 124.142 requests/s.',
      'check': 'Advance one full turn. The same formula at x = 2.25π gives 124.142 again. '
               'Floating-point trig values can include small residuals.'},
 13: {'title': 'Wheel wobble',
      'question': 'A displacement gauge follows a wheel through a half turn. Evaluate 5 + 2cos(x) '
                  '− cos(2x) at x = 1π radians.',
      'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
      'substitution': r"S_2(\pi)=5+2\cos(\pi)-\cos(2\pi)=2",
      'reading': 'Start at the mean 5. Add the contributions at the fundamental frequency and '
                 'twice that frequency.',
      'steps': ['One cycle spans 2π radians. The input equals 0.5 turns. Its angle in radians is '
                'approximately 3.14159.',
                'The constant term is 5. In the reference convention this is a sub zero divided by '
                'two, so a sub zero is 10. Missing wave terms have weight zero.',
                'The first wave uses x. Compute 2 × (-1) + 0 × 0 ≈ -2. The factors after the '
                'multiplication signs are cosine and sine.',
                'Double the angle before taking cosine and sine again. The second contribution is '
                '-1 × 1 + 0 × (0) ≈ -1.',
                'Add the mean and the two signed contributions. 5 + (-2) + (-1) ≈ 2. The marked '
                'point lies on the combined curve.'],
      'answer': 'The value is approximately 2 mm.',
      'check': 'Advance one full turn. The same formula at x = 3π gives 2 again. Floating-point '
               'trig values can include small residuals.'},
 14: {'title': 'Tide model',
      'question': 'A toy water-level model has completed three quarters of a cycle. Evaluate 10 + '
                  'cos(x) + 2sin(x) at x = 1.5π radians.',
      'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
      'substitution': r"S_2(3\pi/2)=10+\cos(3\pi/2)+2\sin(3\pi/2)=8",
      'reading': 'Start at the mean 10. Add the contributions at the fundamental frequency and '
                 'twice that frequency.',
      'steps': ['One cycle spans 2π radians. The input equals 0.75 turns. Its angle in radians is '
                'approximately 4.71239.',
                'The constant term is 10. In the reference convention this is a sub zero divided '
                'by two, so a sub zero is 20. Missing wave terms have weight zero.',
                'The first wave uses x. Compute 1 × (0) + 2 × (-1) ≈ -2. The factors after the '
                'multiplication signs are cosine and sine.',
                'Double the angle before taking cosine and sine again. The second contribution is '
                '0 × (-1) + 0 × 0 ≈ 0.',
                'Add the mean and the two signed contributions. 10 + (-2) + 0 ≈ 8. The marked '
                'point lies on the combined curve.'],
      'answer': 'The value is approximately 8 m.',
      'check': 'Advance one full turn. The same formula at x = 3.5π gives 8 again. Floating-point '
               'trig values can include small residuals.'},
 15: {'title': 'Power demand',
      'question': 'Read a periodic demand model at the start of its cycle. Evaluate 50 + 8sin(x) + '
                  '2cos(2x) at x = 0π radians.',
      'notation': r"S_2(x)=c+\sum_{n=1}^{2}(a_n\cos nx+b_n\sin nx)",
      'substitution': r"S_2(0)=50+8\sin(0)+2\cos(0)=52",
      'reading': 'Start at the mean 50. Add the contributions at the fundamental frequency and '
                 'twice that frequency.',
      'steps': ['One cycle spans 2π radians. The input equals 0 turns. Its angle in radians is '
                'approximately 0.',
                'The constant term is 50. In the reference convention this is a sub zero divided '
                'by two, so a sub zero is 100. Missing wave terms have weight zero.',
                'The first wave uses x. Compute 0 × 1 + 8 × 0 ≈ 0. The factors after the '
                'multiplication signs are cosine and sine.',
                'Double the angle before taking cosine and sine again. The second contribution is '
                '2 × 1 + 0 × 0 ≈ 2.',
                'Add the mean and the two signed contributions. 50 + 0 + 2 ≈ 52. The marked point '
                'lies on the combined curve.'],
      'answer': 'The value is approximately 52 kW.',
      'check': 'Advance one full turn. The same formula at x = 2π gives 52 again. Floating-point '
               'trig values can include small residuals.'}}
