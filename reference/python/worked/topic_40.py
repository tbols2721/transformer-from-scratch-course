"""40   Taylor series

General notation
We say “F of x equals the sum from n equals zero to infinity of the nth derivative of f at a divided by n factorial, times the quantity x minus a raised to n.”

This example
We say “T sub 5 at 1 equals 1 plus 1 plus the reciprocals of 2 factorial through 5 factorial. The result is about 2.71667.”

OpenStax, Calculus 2, §6.3  Taylor and maclaurin series
"""

SOURCE = "https://openstax.org/books/calculus-volume-2/pages/6-3-taylor-and-maclaurin-series"

CARD_NOTATION = (
    r"f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}(x-a)^n",
    r"T_5(1)=1+1+1/2!+1/3!+1/4!+1/5!\approx 2.71667",
)


# %% 40.01  Linear approximation
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{1}(1)=e^{0}\sum_{k=0}^{1}\frac{(1-0)^k}{k!}=2
# We say “T sub 1 of 1 equals e to the power 0 times the sum from k equals 0 through 1 of (1
# minus 0) raised to k, divided by k factorial. The estimate equals 2.”
def example_01():
    """Estimate exp(1) with a degree-1 Taylor polynomial centered at 0."""
    import math
    x, a, degree = 1, 0, 1
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# %% 40.02  Add curvature
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{2}(1)=e^{0}\sum_{k=0}^{2}\frac{(1-0)^k}{k!}=2.5
# We say “T sub 2 of 1 equals e to the power 0 times the sum from k equals 0 through 2 of (1
# minus 0) raised to k, divided by k factorial. The estimate equals 2.5.”
def example_02():
    """Estimate exp(1) with a degree-2 Taylor polynomial centered at 0."""
    import math
    x, a, degree = 1, 0, 2
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# %% 40.03  Degree four
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{4}(1)=e^{0}\sum_{k=0}^{4}\frac{(1-0)^k}{k!}\approx 2.70833
# We say “T sub 4 of 1 equals e to the power 0 times the sum from k equals 0 through 4 of (1
# minus 0) raised to k, divided by k factorial. The estimate is about 2.70833.”
def example_03():
    """Estimate exp(1) with a degree-4 Taylor polynomial centered at 0."""
    import math
    x, a, degree = 1, 0, 4
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# %% 40.04  At the center
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{4}(0)=e^{0}\sum_{k=0}^{4}\frac{(0-0)^k}{k!}=1
# We say “T sub 4 of 0 equals e to the power 0 times the sum from k equals 0 through 4 of (0
# minus 0) raised to k, divided by k factorial. The estimate equals 1.”
def example_04():
    """Estimate exp(0) with a degree-4 Taylor polynomial centered at 0."""
    import math
    x, a, degree = 0, 0, 4
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# %% 40.05  Alternating corrections
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{3}(-1)=e^{0}\sum_{k=0}^{3}\frac{(-1-0)^k}{k!}\approx 0.333333
# We say “T sub 3 of negative 1 equals e to the power 0 times the sum from k equals 0
# through 3 of (negative 1 minus 0) raised to k, divided by k factorial. The estimate is
# about 0.333333.”
def example_05():
    """Estimate exp(-1) with a degree-3 Taylor polynomial centered at 0."""
    import math
    x, a, degree = -1, 0, 3
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# %% 40.06  Five corrections
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{5}(-1)=e^{0}\sum_{k=0}^{5}\frac{(-1-0)^k}{k!}\approx 0.366667
# We say “T sub 5 of negative 1 equals e to the power 0 times the sum from k equals 0
# through 5 of (negative 1 minus 0) raised to k, divided by k factorial. The estimate is
# about 0.366667.”
def example_06():
    """Estimate exp(-1) with a degree-5 Taylor polynomial centered at 0."""
    import math
    x, a, degree = -1, 0, 5
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# %% 40.07  Small displacement
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{2}(0.1)=e^{0}\sum_{k=0}^{2}\frac{(0.1-0)^k}{k!}=1.105
# We say “T sub 2 of 0.1 equals e to the power 0 times the sum from k equals 0 through 2 of
# (0.1 minus 0) raised to k, divided by k factorial. The estimate equals 1.105.”
def example_07():
    """Estimate exp(0.1) with a degree-2 Taylor polynomial centered at 0."""
    import math
    x, a, degree = 0.1, 0, 2
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# %% 40.08  Move the center
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{2}(1.1)=e^{1}\sum_{k=0}^{2}\frac{(1.1-1)^k}{k!}\approx 3.0037
# We say “T sub 2 of 1.1 equals e to the power 1 times the sum from k equals 0 through 2 of
# (1.1 minus 1) raised to k, divided by k factorial. The estimate is about 3.0037.”
def example_08():
    """Estimate exp(1.1) with a degree-2 Taylor polynomial centered at 1."""
    import math
    x, a, degree = 1.1, 1, 2
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# %% 40.09  Farther from zero
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{3}(2)=e^{0}\sum_{k=0}^{3}\frac{(2-0)^k}{k!}\approx 6.33333
# We say “T sub 3 of 2 equals e to the power 0 times the sum from k equals 0 through 3 of (2
# minus 0) raised to k, divided by k factorial. The estimate is about 6.33333.”
def example_09():
    """Estimate exp(2) with a degree-3 Taylor polynomial centered at 0."""
    import math
    x, a, degree = 2, 0, 3
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# %% 40.10  Shorter expansion distance
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{3}(2)=e^{1}\sum_{k=0}^{3}\frac{(2-1)^k}{k!}\approx 7.24875
# We say “T sub 3 of 2 equals e to the power 1 times the sum from k equals 0 through 3 of (2
# minus 1) raised to k, divided by k factorial. The estimate is about 7.24875.”
def example_10():
    """Estimate exp(2) with a degree-3 Taylor polynomial centered at 1."""
    import math
    x, a, degree = 2, 1, 3
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# %% 40.11  Growth multiplier
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{2}(0.05)=e^{0}\sum_{k=0}^{2}\frac{(0.05-0)^k}{k!}=1.05125
# We say “T sub 2 of 0.05 equals e to the power 0 times the sum from k equals 0 through 2 of
# (0.05 minus 0) raised to k, divided by k factorial. The estimate equals 1.05125.”
def example_11():
    """A continuous growth model has accumulated exponent 0.05. Estimate its multiplier. Estimate exp(0.05) with a degree-2 Taylor polynomial centered at 0."""
    import math
    x, a, degree = 0.05, 0, 2
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# %% 40.12  Signal attenuation
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{3}(-0.2)=e^{0}\sum_{k=0}^{3}\frac{(-0.2-0)^k}{k!}\approx 0.818667
# We say “T sub 3 of negative 0.2 equals e to the power 0 times the sum from k equals 0
# through 3 of (negative 0.2 minus 0) raised to k, divided by k factorial. The estimate is
# about 0.818667.”
def example_12():
    """A signal has decay exponent −0.2. Estimate its remaining fraction. Estimate exp(-0.2) with a degree-3 Taylor polynomial centered at 0."""
    import math
    x, a, degree = -0.2, 0, 3
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# %% 40.13  Softmax numerator
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{3}(0.3)=e^{0}\sum_{k=0}^{3}\frac{(0.3-0)^k}{k!}=1.3495
# We say “T sub 3 of 0.3 equals e to the power 0 times the sum from k equals 0 through 3 of
# (0.3 minus 0) raised to k, divided by k factorial. The estimate equals 1.3495.”
def example_13():
    """A toy class score is 0.3. Approximate its unnormalized exponential. Estimate exp(0.3) with a degree-3 Taylor polynomial centered at 0."""
    import math
    x, a, degree = 0.3, 0, 3
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# %% 40.14  Cooling model
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{4}(-0.5)=e^{0}\sum_{k=0}^{4}\frac{(-0.5-0)^k}{k!}\approx 0.606771
# We say “T sub 4 of negative 0.5 equals e to the power 0 times the sum from k equals 0
# through 4 of (negative 0.5 minus 0) raised to k, divided by k factorial. The estimate is
# about 0.606771.”
def example_14():
    """The temperature gap above room temperature decays by a factor exp(−0.5). Estimate the fraction left. Estimate exp(-0.5) with a degree-4 Taylor polynomial centered at 0."""
    import math
    x, a, degree = -0.5, 0, 4
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# %% 40.15  Small calibration shift
# General notation  T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}
# We say “T sub N of x equals e to the power a times the sum from k equals zero through N of
# the quantity x minus a to the power k divided by k factorial.”
# This example      T_{2}(0.01)=e^{0}\sum_{k=0}^{2}\frac{(0.01-0)^k}{k!}=1.01005
# We say “T sub 2 of 0.01 equals e to the power 0 times the sum from k equals 0 through 2 of
# (0.01 minus 0) raised to k, divided by k factorial. The estimate equals 1.01005.”
def example_15():
    """A sensor model multiplies its reading by exp(0.01). Estimate this factor. Estimate exp(0.01) with a degree-2 Taylor polynomial centered at 0."""
    import math
    x, a, degree = 0.01, 0, 2
    term = result = math.exp(a)
    for k in range(1, degree + 1):
        term *= (x-a)/k
        result += term
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Linear approximation',
     'question': 'Estimate exp(1) with a degree-1 Taylor polynomial centered at 0.',
     'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
     'substitution': r"T_{1}(1)=e^{0}\sum_{k=0}^{1}\frac{(1-0)^k}{k!}=2",
     'reading': 'Add the exponential terms of degrees zero through 1, centered at 0.',
     'steps': ['Use the signed offset t = x − a. Here 1 − 0 gives 1. The graph compares the '
               'polynomial and exponential.',
               'Every derivative of exp at the center is exp(0), approximately 1. This is also the '
               'degree-zero term because 0! = 1.',
               'To increase the degree by one, multiply the previous term by t and divide by the '
               'new degree. The first new term is 1 × 1 / 1 = 1.',
               'Continue through degree 1. The 2 signed terms are approximately [1, 1]. Keep full '
               'precision until the end.',
               'Add the terms to get 2. A finite polynomial is an approximation. The omitted terms '
               'account for any difference.'],
     'answer': 'The polynomial gives about 2.',
     'check': 'Compare with exp(1) ≈ 2.71828. The absolute error is about 0.718282.'},
 2: {'title': 'Add curvature',
     'question': 'Estimate exp(1) with a degree-2 Taylor polynomial centered at 0.',
     'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
     'substitution': r"T_{2}(1)=e^{0}\sum_{k=0}^{2}\frac{(1-0)^k}{k!}=2.5",
     'reading': 'Add the exponential terms of degrees zero through 2, centered at 0.',
     'steps': ['Use the signed offset t = x − a. Here 1 − 0 gives 1. The graph compares the '
               'polynomial and exponential.',
               'Every derivative of exp at the center is exp(0), approximately 1. This is also the '
               'degree-zero term because 0! = 1.',
               'To increase the degree by one, multiply the previous term by t and divide by the '
               'new degree. The first new term is 1 × 1 / 1 = 1.',
               'Continue through degree 2. The 3 signed terms are approximately [1, 1, 0.5]. Keep '
               'full precision until the end.',
               'Add the terms to get 2.5. A finite polynomial is an approximation. The omitted '
               'terms account for any difference.'],
     'answer': 'The polynomial gives about 2.5.',
     'check': 'Compare with exp(1) ≈ 2.71828. The absolute error is about 0.218282.'},
 3: {'title': 'Degree four',
     'question': 'Estimate exp(1) with a degree-4 Taylor polynomial centered at 0.',
     'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
     'substitution': r"T_{4}(1)=e^{0}\sum_{k=0}^{4}\frac{(1-0)^k}{k!}\approx 2.70833",
     'reading': 'Add the exponential terms of degrees zero through 4, centered at 0.',
     'steps': ['Use the signed offset t = x − a. Here 1 − 0 gives 1. The graph compares the '
               'polynomial and exponential.',
               'Every derivative of exp at the center is exp(0), approximately 1. This is also the '
               'degree-zero term because 0! = 1.',
               'To increase the degree by one, multiply the previous term by t and divide by the '
               'new degree. The first new term is 1 × 1 / 1 = 1.',
               'Continue through degree 4. The 5 signed terms are approximately [1, 1, 0.5, '
               '0.166667, 0.0416667]. Keep full precision until the end.',
               'Add the terms to get 2.70833. A finite polynomial is an approximation. The omitted '
               'terms account for any difference.'],
     'answer': 'The polynomial gives about 2.70833.',
     'check': 'Compare with exp(1) ≈ 2.71828. The absolute error is about 0.0099485.'},
 4: {'title': 'At the center',
     'question': 'Estimate exp(0) with a degree-4 Taylor polynomial centered at 0.',
     'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
     'substitution': r"T_{4}(0)=e^{0}\sum_{k=0}^{4}\frac{(0-0)^k}{k!}=1",
     'reading': 'Add the exponential terms of degrees zero through 4, centered at 0.',
     'steps': ['Use the signed offset t = x − a. Here 0 − 0 gives 0. The graph compares the '
               'polynomial and exponential.',
               'Every derivative of exp at the center is exp(0), approximately 1. This is also the '
               'degree-zero term because 0! = 1.',
               'To increase the degree by one, multiply the previous term by t and divide by the '
               'new degree. The first new term is 1 × 0 / 1 = 0.',
               'Continue through degree 4. The 5 signed terms are approximately [1, 0, 0, 0, 0]. '
               'Keep full precision until the end.',
               'Add the terms to get 1. A finite polynomial is an approximation. The omitted terms '
               'account for any difference.'],
     'answer': 'The polynomial gives about 1.',
     'check': 'Compare with exp(0) ≈ 1. The absolute error is about 0.'},
 5: {'title': 'Alternating corrections',
     'question': 'Estimate exp(-1) with a degree-3 Taylor polynomial centered at 0.',
     'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
     'substitution': r"T_{3}(-1)=e^{0}\sum_{k=0}^{3}\frac{(-1-0)^k}{k!}\approx 0.333333",
     'reading': 'Add the exponential terms of degrees zero through 3, centered at 0.',
     'steps': ['Use the signed offset t = x − a. Here -1 − 0 gives -1. The graph compares the '
               'polynomial and exponential.',
               'Every derivative of exp at the center is exp(0), approximately 1. This is also the '
               'degree-zero term because 0! = 1.',
               'To increase the degree by one, multiply the previous term by t and divide by the '
               'new degree. The first new term is 1 × (-1) / 1 = -1.',
               'Continue through degree 3. The 4 signed terms are approximately [1, -1, 0.5, '
               '-0.166667]. Keep full precision until the end.',
               'Add the terms to get 0.333333. A finite polynomial is an approximation. The '
               'omitted terms account for any difference.'],
     'answer': 'The polynomial gives about 0.333333.',
     'check': 'Compare with exp(-1) ≈ 0.367879. The absolute error is about 0.0345461.'},
 6: {'title': 'Five corrections',
     'question': 'Estimate exp(-1) with a degree-5 Taylor polynomial centered at 0.',
     'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
     'substitution': r"T_{5}(-1)=e^{0}\sum_{k=0}^{5}\frac{(-1-0)^k}{k!}\approx 0.366667",
     'reading': 'Add the exponential terms of degrees zero through 5, centered at 0.',
     'steps': ['Use the signed offset t = x − a. Here -1 − 0 gives -1. The graph compares the '
               'polynomial and exponential.',
               'Every derivative of exp at the center is exp(0), approximately 1. This is also the '
               'degree-zero term because 0! = 1.',
               'To increase the degree by one, multiply the previous term by t and divide by the '
               'new degree. The first new term is 1 × (-1) / 1 = -1.',
               'Continue through degree 5. The 6 signed terms are approximately [1, -1, 0.5, '
               '-0.166667, 0.0416667, -0.00833333]. Keep full precision until the end.',
               'Add the terms to get 0.366667. A finite polynomial is an approximation. The '
               'omitted terms account for any difference.'],
     'answer': 'The polynomial gives about 0.366667.',
     'check': 'Compare with exp(-1) ≈ 0.367879. The absolute error is about 0.00121277.'},
 7: {'title': 'Small displacement',
     'question': 'Estimate exp(0.1) with a degree-2 Taylor polynomial centered at 0.',
     'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
     'substitution': r"T_{2}(0.1)=e^{0}\sum_{k=0}^{2}\frac{(0.1-0)^k}{k!}=1.105",
     'reading': 'Add the exponential terms of degrees zero through 2, centered at 0.',
     'steps': ['Use the signed offset t = x − a. Here 0.1 − 0 gives 0.1. The graph compares the '
               'polynomial and exponential.',
               'Every derivative of exp at the center is exp(0), approximately 1. This is also the '
               'degree-zero term because 0! = 1.',
               'To increase the degree by one, multiply the previous term by t and divide by the '
               'new degree. The first new term is 1 × 0.1 / 1 = 0.1.',
               'Continue through degree 2. The 3 signed terms are approximately [1, 0.1, 0.005]. '
               'Keep full precision until the end.',
               'Add the terms to get 1.105. A finite polynomial is an approximation. The omitted '
               'terms account for any difference.'],
     'answer': 'The polynomial gives about 1.105.',
     'check': 'Compare with exp(0.1) ≈ 1.10517. The absolute error is about 0.000170918.'},
 8: {'title': 'Move the center',
     'question': 'Estimate exp(1.1) with a degree-2 Taylor polynomial centered at 1.',
     'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
     'substitution': r"T_{2}(1.1)=e^{1}\sum_{k=0}^{2}\frac{(1.1-1)^k}{k!}\approx 3.0037",
     'reading': 'Add the exponential terms of degrees zero through 2, centered at 1.',
     'steps': ['Use the signed offset t = x − a. Here 1.1 − 1 gives 0.1. The graph compares the '
               'polynomial and exponential.',
               'Every derivative of exp at the center is exp(1), approximately 2.71828. This is '
               'also the degree-zero term because 0! = 1.',
               'To increase the degree by one, multiply the previous term by t and divide by the '
               'new degree. The first new term is 2.71828 × 0.1 / 1 = 0.271828.',
               'Continue through degree 2. The 3 signed terms are approximately [2.71828, '
               '0.271828, 0.0135914]. Keep full precision until the end.',
               'Add the terms to get 3.0037. A finite polynomial is an approximation. The omitted '
               'terms account for any difference.'],
     'answer': 'The polynomial gives about 3.0037.',
     'check': 'Compare with exp(1.1) ≈ 3.00417. The absolute error is about 0.000464603.'},
 9: {'title': 'Farther from zero',
     'question': 'Estimate exp(2) with a degree-3 Taylor polynomial centered at 0.',
     'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
     'substitution': r"T_{3}(2)=e^{0}\sum_{k=0}^{3}\frac{(2-0)^k}{k!}\approx 6.33333",
     'reading': 'Add the exponential terms of degrees zero through 3, centered at 0.',
     'steps': ['Use the signed offset t = x − a. Here 2 − 0 gives 2. The graph compares the '
               'polynomial and exponential.',
               'Every derivative of exp at the center is exp(0), approximately 1. This is also the '
               'degree-zero term because 0! = 1.',
               'To increase the degree by one, multiply the previous term by t and divide by the '
               'new degree. The first new term is 1 × 2 / 1 = 2.',
               'Continue through degree 3. The 4 signed terms are approximately [1, 2, 2, '
               '1.33333]. Keep full precision until the end.',
               'Add the terms to get 6.33333. A finite polynomial is an approximation. The omitted '
               'terms account for any difference.'],
     'answer': 'The polynomial gives about 6.33333.',
     'check': 'Compare with exp(2) ≈ 7.38906. The absolute error is about 1.05572.'},
 10: {'title': 'Shorter expansion distance',
      'question': 'Estimate exp(2) with a degree-3 Taylor polynomial centered at 1.',
      'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
      'substitution': r"T_{3}(2)=e^{1}\sum_{k=0}^{3}\frac{(2-1)^k}{k!}\approx 7.24875",
      'reading': 'Add the exponential terms of degrees zero through 3, centered at 1.',
      'steps': ['Use the signed offset t = x − a. Here 2 − 1 gives 1. The graph compares the '
                'polynomial and exponential.',
                'Every derivative of exp at the center is exp(1), approximately 2.71828. This is '
                'also the degree-zero term because 0! = 1.',
                'To increase the degree by one, multiply the previous term by t and divide by the '
                'new degree. The first new term is 2.71828 × 1 / 1 = 2.71828.',
                'Continue through degree 3. The 4 signed terms are approximately [2.71828, '
                '2.71828, 1.35914, 0.453047]. Keep full precision until the end.',
                'Add the terms to get 7.24875. A finite polynomial is an approximation. The '
                'omitted terms account for any difference.'],
      'answer': 'The polynomial gives about 7.24875.',
      'check': 'Compare with exp(2) ≈ 7.38906. The absolute error is about 0.140305.'},
 11: {'title': 'Growth multiplier',
      'question': 'A continuous growth model has accumulated exponent 0.05. Estimate its '
                  'multiplier. Estimate exp(0.05) with a degree-2 Taylor polynomial centered at 0.',
      'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
      'substitution': r"T_{2}(0.05)=e^{0}\sum_{k=0}^{2}\frac{(0.05-0)^k}{k!}=1.05125",
      'reading': 'Add the exponential terms of degrees zero through 2, centered at 0.',
      'steps': ['Use the signed offset t = x − a. Here 0.05 − 0 gives 0.05. The graph compares the '
                'polynomial and exponential.',
                'Every derivative of exp at the center is exp(0), approximately 1. This is also '
                'the degree-zero term because 0! = 1.',
                'To increase the degree by one, multiply the previous term by t and divide by the '
                'new degree. The first new term is 1 × 0.05 / 1 = 0.05.',
                'Continue through degree 2. The 3 signed terms are approximately [1, 0.05, '
                '0.00125]. Keep full precision until the end.',
                'Add the terms to get 1.05125. A finite polynomial is an approximation. The '
                'omitted terms account for any difference.'],
      'answer': 'The polynomial gives about 1.05125 times the start.',
      'check': 'Compare with exp(0.05) ≈ 1.05127. The absolute error is about 2.10964e-05.'},
 12: {'title': 'Signal attenuation',
      'question': 'A signal has decay exponent −0.2. Estimate its remaining fraction. Estimate '
                  'exp(-0.2) with a degree-3 Taylor polynomial centered at 0.',
      'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
      'substitution': r"T_{3}(-0.2)=e^{0}\sum_{k=0}^{3}\frac{(-0.2-0)^k}{k!}\approx 0.818667",
      'reading': 'Add the exponential terms of degrees zero through 3, centered at 0.',
      'steps': ['Use the signed offset t = x − a. Here -0.2 − 0 gives -0.2. The graph compares the '
                'polynomial and exponential.',
                'Every derivative of exp at the center is exp(0), approximately 1. This is also '
                'the degree-zero term because 0! = 1.',
                'To increase the degree by one, multiply the previous term by t and divide by the '
                'new degree. The first new term is 1 × (-0.2) / 1 = -0.2.',
                'Continue through degree 3. The 4 signed terms are approximately [1, -0.2, 0.02, '
                '-0.00133333]. Keep full precision until the end.',
                'Add the terms to get 0.818667. A finite polynomial is an approximation. The '
                'omitted terms account for any difference.'],
      'answer': 'The polynomial gives about 0.818667 of the input.',
      'check': 'Compare with exp(-0.2) ≈ 0.818731. The absolute error is about 6.40864e-05.'},
 13: {'title': 'Softmax numerator',
      'question': 'A toy class score is 0.3. Approximate its unnormalized exponential. Estimate '
                  'exp(0.3) with a degree-3 Taylor polynomial centered at 0.',
      'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
      'substitution': r"T_{3}(0.3)=e^{0}\sum_{k=0}^{3}\frac{(0.3-0)^k}{k!}=1.3495",
      'reading': 'Add the exponential terms of degrees zero through 3, centered at 0.',
      'steps': ['Use the signed offset t = x − a. Here 0.3 − 0 gives 0.3. The graph compares the '
                'polynomial and exponential.',
                'Every derivative of exp at the center is exp(0), approximately 1. This is also '
                'the degree-zero term because 0! = 1.',
                'To increase the degree by one, multiply the previous term by t and divide by the '
                'new degree. The first new term is 1 × 0.3 / 1 = 0.3.',
                'Continue through degree 3. The 4 signed terms are approximately [1, 0.3, 0.045, '
                '0.0045]. Keep full precision until the end.',
                'Add the terms to get 1.3495. A finite polynomial is an approximation. The omitted '
                'terms account for any difference.'],
      'answer': 'The polynomial gives about 1.3495 before normalization.',
      'check': 'Compare with exp(0.3) ≈ 1.34986. The absolute error is about 0.000358808.'},
 14: {'title': 'Cooling model',
      'question': 'The temperature gap above room temperature decays by a factor exp(−0.5). '
                  'Estimate the fraction left. Estimate exp(-0.5) with a degree-4 Taylor '
                  'polynomial centered at 0.',
      'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
      'substitution': r"T_{4}(-0.5)=e^{0}\sum_{k=0}^{4}\frac{(-0.5-0)^k}{k!}\approx 0.606771",
      'reading': 'Add the exponential terms of degrees zero through 4, centered at 0.',
      'steps': ['Use the signed offset t = x − a. Here -0.5 − 0 gives -0.5. The graph compares the '
                'polynomial and exponential.',
                'Every derivative of exp at the center is exp(0), approximately 1. This is also '
                'the degree-zero term because 0! = 1.',
                'To increase the degree by one, multiply the previous term by t and divide by the '
                'new degree. The first new term is 1 × (-0.5) / 1 = -0.5.',
                'Continue through degree 4. The 5 signed terms are approximately [1, -0.5, 0.125, '
                '-0.0208333, 0.00260417]. Keep full precision until the end.',
                'Add the terms to get 0.606771. A finite polynomial is an approximation. The '
                'omitted terms account for any difference.'],
      'answer': 'The polynomial gives about 0.606771 of the initial gap.',
      'check': 'Compare with exp(-0.5) ≈ 0.606531. The absolute error is about 0.000240174.'},
 15: {'title': 'Small calibration shift',
      'question': 'A sensor model multiplies its reading by exp(0.01). Estimate this factor. '
                  'Estimate exp(0.01) with a degree-2 Taylor polynomial centered at 0.',
      'notation': r"T_N(x)=e^a\sum_{k=0}^{N}\frac{(x-a)^k}{k!}",
      'substitution': r"T_{2}(0.01)=e^{0}\sum_{k=0}^{2}\frac{(0.01-0)^k}{k!}=1.01005",
      'reading': 'Add the exponential terms of degrees zero through 2, centered at 0.',
      'steps': ['Use the signed offset t = x − a. Here 0.01 − 0 gives 0.01. The graph compares the '
                'polynomial and exponential.',
                'Every derivative of exp at the center is exp(0), approximately 1. This is also '
                'the degree-zero term because 0! = 1.',
                'To increase the degree by one, multiply the previous term by t and divide by the '
                'new degree. The first new term is 1 × 0.01 / 1 = 0.01.',
                'Continue through degree 2. The 3 signed terms are approximately [1, 0.01, 5e-05]. '
                'Keep full precision until the end.',
                'Add the terms to get 1.01005. A finite polynomial is an approximation. The '
                'omitted terms account for any difference.'],
      'answer': 'The polynomial gives about 1.01005 times the reading.',
      'check': 'Compare with exp(0.01) ≈ 1.01005. The absolute error is about 1.67084e-07.'}}
